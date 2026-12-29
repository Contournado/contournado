"""Build Contournado files for states, inside the contournado-tools image:

    docker run --rm -u "$(id -u):$(id -g)" -v "$PWD:/work" contournado-tools python3 -I tools/build.py us-vt us-nh

Every administrative district (US code us-xx) is cut into parts first when it is large (at most MAX_BLOCKS blocks a
part), and each part is built by itself, so the disk holds the work of one part at a time:

    build.py --plan fr-bre          the parts of a district, one code a line
    build.py --only de-by-2 de-by   one part of it
    build.py --next=a-b,c-d ...     afterwards, drop the blocks that none of these parts needs

For each part (or whole district) it writes out/<code>/:
  <code>-contours.pmtiles   contour lines as vector tiles (layer "contours": ele feet, ele_m, idx), zoom 9 to 14
  <code>-contours.gpkg      the same lines for GIS (layer "contours", EPSG:4326), whole blocks touching the state
  <code>-elevation.pmtiles  Mapterhorn's elevation (Terrarium WebP, 512 px), zoom 0 to 12, the state and a margin
  <code>.json               what is in the files, their sizes and SHA-256, and the sources

How the lines meet across state lines: the lines are made per block (a tile of zoom 10) from the elevation tiles of
the block and a ring of tiles around it, and cut exactly at the block's edge (tools/contours.cpp), so neighbouring
blocks end their lines at the same points. Blocks are kept in work/blocks and shared by every state that touches
them. The vector tiles of a state are made from the blocks under it and a ring of blocks around it, with nothing
dropped for crowding, so a tile on a state line comes out the same in both states' files. The files are cut on the
tile grid, not along the state line: tiles on the line are in both.
"""
import base64, gzip, hashlib, json, math, os, shutil, struct, subprocess, sys, time, urllib.request, zipfile
from concurrent.futures import ProcessPoolExecutor
from io import BytesIO

from osgeo import ogr, osr
from PIL import Image

ogr.UseExceptions()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.environ.get("CONTOURNADO_WORK") or os.path.join(ROOT, "work")
OUT = os.environ.get("CONTOURNADO_OUT") or os.path.join(ROOT, "out")
MAPTERHORN = "https://download.mapterhorn.com/planet.pmtiles"
PLANET = os.environ.get("CONTOURNADO_PLANET") or MAPTERHORN    # a local copy of it, when there is one
FT = 0.3048
INTERVAL_FT = 20           # lines every 20 ft; a country with "interval_m" in its country.json: every so many meters
BLOCK = 10      # zoom of a block
DEM = 12        # zoom of the elevation tiles (512 px)
PX = 512
PER = 1 << (DEM - BLOCK)   # elevation tiles per block side
MINZOOM, MAXZOOM = 9, 14
TOLERANCE = 0.25           # px of the elevation tiles (about 3.5 m at 45 degrees)
WORKERS = int(os.environ.get("WORKERS", "10"))


# every country has its folder, country/<two-letter code>/ (country/us/, country/ca/, ...), with country.json: where its
# outlines come from, the credit its elevation needs, how its large areas are cut, the order they are built in, and
# the release its files go to
COUNTRIES = os.path.join(ROOT, "country")


def countries():
    out = {}
    for d in sorted(os.listdir(COUNTRIES)) if os.path.isdir(COUNTRIES) else []:
        f = os.path.join(COUNTRIES, d, "country.json")
        if os.path.isfile(f):
            c = json.load(open(f))
            c["folder"] = d
            out[c["prefix"]] = c
    return out


def country(code):
    c = countries().get(code.split("-")[0])
    if not c:
        raise SystemExit("no country folder for " + code)
    return c


class Lines:
    """The spacing of a country's lines: every 20 ft (index lines every 100, main lines every 500), or, with
    "interval_m": 10 in its country.json, every 10 m (index 50, main 250). ele is always feet and ele_m meters."""
    def __init__(self, code):
        m = country(code).get("interval_m")
        self.metric = bool(m)
        self.step = m or INTERVAL_FT
        self.meters = float(m) if m else INTERVAL_FT * FT       # between two lines
        self.unit = "m" if m else "ft"
        self.index, self.main = self.step * 5, self.step * 25
        self.prefix = "m%d-" % m if m else ""                    # block files of the two kinds are kept apart

    def props(self, v):
        """(minzoom, {ele, ele_m, idx}) of a line of height v, in the country's unit."""
        z = MINZOOM if v % self.main == 0 else 11 if v % self.index == 0 else 13
        ft, m = (round(v / FT), v) if self.metric else (v, round(v * FT, 1))
        return z, {"ele": ft, "ele_m": m, "idx": v % self.index == 0}


def say(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


# ---------- PMTiles v3, reading (local files) ----------

def varint(b, i):
    v = s = 0
    while True:
        c = b[i]; i += 1
        v |= (c & 0x7F) << s; s += 7
        if c < 0x80:
            return v, i


def tile_id(z, x, y):
    acc = ((1 << (2 * z)) - 1) // 3
    s = 1 << (z - 1) if z else 0
    while s > 0:
        rx = 1 if x & s else 0
        ry = 1 if y & s else 0
        acc += s * s * ((3 * rx) ^ ry)
        x &= s - 1; y &= s - 1
        if ry == 0:
            if rx == 1:
                x, y = s - 1 - x, s - 1 - y
            x, y = y, x
        s >>= 1
    return acc


class PMTiles:
    def __init__(self, path):
        self.f = open(path, "rb")
        h = self.f.read(127)
        if h[:7] != b"PMTiles" or h[7] != 3:
            raise ValueError("not PMTiles v3: " + path)
        (self.root_off, self.root_len, _, _, self.leaf_off, _, self.data_off, _, _, _, _) = struct.unpack("<11Q", h[8:96])
        self.icomp = h[97]
        self.dirs = {}

    def _dir(self, off, length):
        key = (off, length)
        if key not in self.dirs:
            self.f.seek(off)
            b = self.f.read(length)
            if self.icomp == 2:
                b = gzip.decompress(b)
            n, i = varint(b, 0)
            ids, runs, lens, offs = [], [], [], []
            last = 0
            for _ in range(n):
                d, i = varint(b, i); last += d; ids.append(last)
            for _ in range(n):
                r, i = varint(b, i); runs.append(r)
            for _ in range(n):
                l, i = varint(b, i); lens.append(l)
            for k in range(n):
                o, i = varint(b, i)
                offs.append(offs[k - 1] + lens[k - 1] if o == 0 and k > 0 else o - 1)
            if len(self.dirs) > 512:
                self.dirs.clear()
            self.dirs[key] = (ids, runs, lens, offs)
        return self.dirs[key]

    def get(self, z, x, y):
        t = tile_id(z, x, y)
        off, length = self.root_off, self.root_len
        for _ in range(4):
            ids, runs, lens, offs = self._dir(off, length)
            lo, hi = 0, len(ids) - 1
            k = -1
            while lo <= hi:
                m = (lo + hi) // 2
                if ids[m] <= t:
                    k = m; lo = m + 1
                else:
                    hi = m - 1
            if k < 0:
                return None
            if runs[k] == 0:
                off, length = self.leaf_off + offs[k], lens[k]
                continue
            if t < ids[k] + runs[k]:
                self.f.seek(self.data_off + offs[k])
                return self.f.read(lens[k])
            return None
        return None


# ---------- geometry ----------

def tile_box(z, x, y):
    """(west, south, east, north) of a tile."""
    n = 1 << z
    def lat(yy):
        return math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * yy / n))))
    return x / n * 360 - 180, lat(y + 1), (x + 1) / n * 360 - 180, lat(y)


def lonlat_to_tile(z, lon, lat):
    n = 1 << z
    x = int((lon + 180) / 360 * n)
    y = int((1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n)
    return min(max(x, 0), n - 1), min(max(y, 0), n - 1)


def box_geom(w, s, e, n):
    r = ogr.Geometry(ogr.wkbLinearRing)
    for x, y in ((w, s), (e, s), (e, n), (w, n), (w, s)):
        r.AddPoint_2D(x, y)
    p = ogr.Geometry(ogr.wkbPolygon)
    p.AddGeometry(r)
    return p


def margin_area(touching, z=BLOCK, pad=0.1):
    """Where the elevation file reaches: the tiles an area touches, each widened by pad degrees, merged. It covers all
    of the area buffered by pad (every point near the area is near a tile the area touches) and costs little however
    ragged the outline is; buffering the outline itself took more than 10 GB for Newfoundland's coast (19,194 parts,
    347,000 points) and was stopped by the kernel."""
    m = ogr.Geometry(ogr.wkbMultiPolygon)
    for x, y in touching:
        w, s, e, n = tile_box(z, x, y)
        m.AddGeometry(box_geom(w - pad, s - pad, e + pad, n + pad))
    return m.UnionCascaded()


def tiles_touching(geom, z):
    """The tiles of a zoom that a geometry touches, found from the world down, the geometry cut to each quarter."""
    out = set()

    def down(g, k, x, y):
        box = box_geom(*tile_box(k, x, y))
        if not g.Intersects(box):
            return
        if k == z:
            out.add((x, y))
            return
        if g.Contains(box):
            m = 1 << (z - k)
            out.update((x * m + i, y * m + j) for i in range(m) for j in range(m))
            return
        c = g.Intersection(box) if k >= 3 else g
        for dx in (0, 1):
            for dy in (0, 1):
                down(c if c is not None and not c.IsEmpty() else g, k + 1, 2 * x + dx, 2 * y + dy)
    down(geom, 0, 0, 0)
    return out


WORLD = PX << DEM


def world_to_lonlat(X, Y):
    return X / WORLD * 360 - 180, math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * Y / WORLD))))


# ---------- sources ----------

def fetch(url, path):
    if not os.path.exists(path):
        say("fetching", url)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "map-tools/1.0"}), timeout=300) as r, open(path + ".part-" + os.uname().nodename, "wb") as fh:
            shutil.copyfileobj(r, fh, 1 << 20)
        os.replace(path + ".part-" + os.uname().nodename, path)
    return path


def simplify(path, by):
    """Simplify the outlines of a GeoPackage, island by island: as one shape, Nunavut's 62,542 took more than 40 minutes,
    this way 20 seconds."""
    ds = ogr.Open(path, 1)
    lyr = ds.GetLayer("areas")
    lyr.StartTransaction()
    for f in lyr:
        g, m = f.GetGeometryRef(), ogr.Geometry(ogr.wkbMultiPolygon)
        for p in ([g.GetGeometryRef(i) for i in range(g.GetGeometryCount())] if g.GetGeometryName() == "MULTIPOLYGON" else [g]):
            q = p.SimplifyPreserveTopology(by)
            if q is not None and not q.IsEmpty():
                m.AddGeometry(q)
        f.SetGeometry(m)
        lyr.SetFeature(f)
    lyr.CommitTransaction()


def outline(code):
    """The outline (EPSG:4326 geometry) and name of a state, province or territory, from its country's outline source."""
    c = country(code)
    o = c["outline"]
    src = os.path.join(WORK, "src", c["folder"] + ".gpkg")
    if not os.path.exists(src):
        if o.get("made_by"):
            raise SystemExit("%s is missing: make it with %s" % (src, o["made_by"]))
        got = fetch(o["url"], os.path.join(WORK, "src", c["folder"], os.path.basename(o["url"])))
        cmd = ["ogr2ogr", "--config", "OGR_GEOJSON_MAX_OBJ_SIZE", "0", "-f", "GPKG", "-t_srs", "EPSG:4326", "-nln", "areas"]
        subprocess.run(cmd + [src[:-5] + ".part.gpkg", ("/vsizip/" + got) if o.get("zip") else got], check=True)
        if o.get("simplify"):
            simplify(src[:-5] + ".part.gpkg", o["simplify"])
        os.replace(src[:-5] + ".part.gpkg", src)
    short = code.split("-")[1]
    ds = ogr.Open(src)                       # kept while the layer is used (GDAL frees the layer with it)
    lyr = ds.GetLayer("areas")
    lyr.SetAttributeFilter("%s = '%s'" % (o["code_field"], (o.get("codes") or {}).get(short, short.upper()).replace("'", "")))
    f = lyr.GetNextFeature()
    if not f:
        raise SystemExit("no area " + code)
    name = (c.get("names") or {}).get(short) or f.GetField(o["name_field"])
    g = f.GetGeometryRef().Clone()
    return (g if g.IsValid() else g.MakeValid()), name


def write_geojson(geom, path):
    with open(path, "w") as fh:
        json.dump({"type": "FeatureCollection", "features": [{"type": "Feature", "properties": {}, "geometry": json.loads(geom.ExportToJson())}]}, fh)


# ---------- blocks ----------

def block_file(bx, by, lines):
    return os.path.join(WORK, "blocks", "%s%d-%d-%d.bin" % (lines.prefix, BLOCK, bx, by))


def make_block(args):
    elev, bx, by, spacing = args
    path = block_file(bx, by, spacing)
    if os.path.exists(path):
        return path
    part = "%s.%d.part" % (path, os.getpid())
    pm = PMTiles(elev)
    side = PER + 2
    tx0, ty0 = bx * PER - 1, by * PER - 1
    grid = Image.new("RGB", (side * PX, side * PX))
    for ty in range(ty0, ty0 + side):
        for tx in range(tx0, tx0 + side):
            b = pm.get(DEM, tx % (1 << DEM), ty) if 0 <= ty < 1 << DEM else None      # the world goes on past the 180th meridian
            if b:
                grid.paste(Image.open(BytesIO(b)).convert("RGB"), ((tx - tx0) * PX, (ty - ty0) * PX))
    raw = part + ".rgb"
    with open(raw, "wb") as fh:
        fh.write(grid.tobytes())
    del grid
    lo, hi = PX, PX + PER * PX
    subprocess.run(["contours", raw, str(side * PX), str(side * PX), repr(spacing.meters), str(TOLERANCE), part,
                    str(tx0 * PX), str(ty0 * PX), str(lo), str(lo), str(hi), str(hi)], check=True, stderr=subprocess.DEVNULL)
    os.remove(raw)
    if not os.path.exists(part):
        open(part, "wb").close()
    os.replace(part, path)
    return path


def read_block(path, spacing):
    """(height in the country's unit, [(lon, lat), ...]) of a block's lines, in the order of the file."""
    with open(path, "rb") as fh:
        b = fh.read()
    i = 0
    while i < len(b):
        step, count = struct.unpack_from("<iI", b, i); i += 8
        xy = struct.unpack_from("<%dd" % (count * 2), b, i); i += count * 16
        yield step * spacing.step, [world_to_lonlat(xy[k], xy[k + 1]) for k in range(0, count * 2, 2)]


# ---------- a state ----------

def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for c in iter(lambda: fh.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def run(cmd):
    """Quietly: pmtiles draws its progress on both outputs. What it said is shown when it fails."""
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace")
    if r.returncode != 0:
        raise SystemExit("%s failed: %s" % (" ".join(cmd[:2]), r.stdout.replace("\r", "\n").strip()[-400:]))


# Large areas are cut into pieces along simple lines, listed in their country's country.json under "pieces":
# {"tx": [[suffix, name, [[west, south, east, north], ...]], ...]}: the part inside any of the boxes. The pieces are
# cut on the tile grid, like states: tiles on a cut are in both.
W, E, S, N = -180, 180, -90, 90
LIMIT = float(os.environ.get("LIMIT", "1.95e9"))          # a release file may be at most 2 GB
GPKG_SHARE = 0.9        # a GeoPackage's size, of the size of its blocks
MAX_BLOCKS = int(os.environ.get("MAX_BLOCKS", "450"))   # a piece of more blocks than this is cut again (about 1 GB a file)


def halves(geom):
    """A piece cut in two across its longer side, at the middle of its blocks: (first, second), north or west first."""
    t = sorted(tiles_touching(geom, BLOCK))
    w, e, s, n = geom.GetEnvelope()
    if (e - w) * math.cos(math.radians((s + n) / 2)) >= (n - s):
        xs = sorted(x for x, _ in t)
        cut = tile_box(BLOCK, xs[len(xs) // 2], 0)[0]
        return geom.Intersection(box_geom(W, S, cut, N)), geom.Intersection(box_geom(cut, S, E, N))
    ys = sorted(y for _, y in t)
    cut = tile_box(BLOCK, 0, ys[len(ys) // 2])[3]
    return geom.Intersection(box_geom(W, cut, E, N)), geom.Intersection(box_geom(W, S, E, cut))


def cut_again(row):
    """A piece whose files came out too large for a release (country/<cc>/cut/<piece> exists, written by
    tools/build_all.py) in its two halves: xx-yy-3 in xx-yy-3a and -3b, any other in -1 and -2; and so on."""
    pcode, title, geom = row
    if not os.path.exists(os.path.join(COUNTRIES, pcode.split("-")[0], "cut", pcode)):
        return [row]
    ends = ("a", "b") if pcode[-1].isdigit() else ("-1", "-2")
    out = []
    for k, (end, h) in enumerate(zip(ends, halves(geom)), 1):
        if h and not h.IsEmpty():
            out += cut_again((pcode + end, title + end if pcode[-1].isdigit() and ", part " in title else "%s, part %d" % (title, k), h))
    return out


def pieces(code, geom, name):
    """(code, name, geometry) of each piece: the listed ones, each cut again in numbered halves while too large."""
    out = []
    listed = country(code).get("pieces", {}).get(code.split("-")[1]) or [("", name, None)]
    for suf, title, boxes in listed:
        g = geom
        if boxes:
            u = ogr.Geometry(ogr.wkbMultiPolygon)
            for b in boxes:
                u.AddGeometry(box_geom(*b))
            g = geom.Intersection(u.UnionCascaded())
        if g is None or g.IsEmpty():
            continue
        w, e, _, _ = g.GetEnvelope()
        # an area on both sides of the 180th meridian: each side by itself, so that no part's bounds run round the world
        todo = [g] if e - w <= 180 else [h for h in (g.Intersection(box_geom(W, S, 0, N)), g.Intersection(box_geom(0, S, E, N))) if h and not h.IsEmpty()]
        parts = []
        while todo:
            p = todo.pop(0)
            if len(tiles_touching(p, BLOCK)) > MAX_BLOCKS:
                todo[:0] = [h for h in halves(p) if h and not h.IsEmpty()]
            else:
                parts.append(p)
        base = code + ("-" + suf if suf else "")
        if len(parts) == 1:
            out.append((base, title, parts[0]))
        else:
            out += [("%s-%d" % (base, k), "%s, part %d" % (title, k), p) for k, p in enumerate(parts, 1)]
    return [q for row in out for q in cut_again(row)]


def plan(code):
    """pieces(), kept in work/plan so that a district is cut once."""
    d = os.path.join(WORK, "plan")
    path = os.path.join(d, code + ".json")
    if not os.path.exists(path):
        geom, name = outline(code)
        rows = [{"code": c, "name": n, "wkb": base64.b64encode(bytes(g.ExportToWkb())).decode()} for c, n, g in pieces(code, geom, name)]
        os.makedirs(d, exist_ok=True)
        with open(path + ".part", "w") as fh:
            json.dump({"name": name, "pieces": rows}, fh)
        os.replace(path + ".part", path)
    got = json.load(open(path))
    return got["name"], [(r["code"], r["name"], ogr.CreateGeometryFromWkb(base64.b64decode(r["wkb"]))) for r in got["pieces"]]


def blocks_of(geom):
    """The blocks a part needs: those under the zoom-9 tiles touching it (the lowest zoom of the tiles needs all of
    them), and a ring around those (tiles reach a little past their edge)."""
    k = 1 << (BLOCK - MINZOOM)
    core = {(x * k + i, y * k + j) for x, y in tiles_touching(geom, MINZOOM) for i in range(k) for j in range(k)}
    top = 1 << BLOCK
    return {((x + dx) % top, y + dy) for x, y in core for dx in (-1, 0, 1) for dy in (-1, 0, 1) if 0 <= y + dy < top}


def sources(code):
    c = country(code)
    return ([{"name": "Mapterhorn", "url": "https://mapterhorn.com/", "note": "elevation tiles, %s; every source: https://mapterhorn.com/attribution/" % MAPTERHORN}]
            + c.get("sources", []) + [dict(c["outline"]["credit"], url=c["outline"]["url"], note="the outline")])


def gpkg_zip(path_zip, lines, clip, spacing, cut=True):
    """The lines inside clip (a polygon) as a zipped GeoPackage. lines: (block box geometry, iterator of (height, pts)).
    cut=False keeps the whole blocks that touch it."""
    import zipfile
    srs = osr.SpatialReference(); srs.ImportFromEPSG(4326); srs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    gp = path_zip[:-4]
    if os.path.exists(gp):
        os.remove(gp)
    ds = ogr.GetDriverByName("GPKG").CreateDataSource(gp)
    lyr = ds.CreateLayer("contours", srs, ogr.wkbMultiLineString, ["SPATIAL_INDEX=YES"])
    for fname, ftype in (("ele", ogr.OFTInteger), ("ele_m", ogr.OFTReal), ("idx", ogr.OFTInteger)):
        lyr.CreateField(ogr.FieldDefn(fname, ftype))
    defn = lyr.GetLayerDefn()
    count = 0
    lyr.StartTransaction()
    for bbox, rows in lines:
        if not bbox.Intersects(clip):
            continue
        whole = not cut or bbox.Within(clip)
        part = None if whole else clip.Intersection(bbox)          # the state within this block, once per block
        for v, pts in rows:
            g = ogr.Geometry(ogr.wkbLineString)
            for x, y in pts:
                g.AddPoint_2D(x, y)
            if not whole:
                g = g.Intersection(part)
                if g is None or g.IsEmpty() or g.GetGeometryType() not in (ogr.wkbLineString, ogr.wkbMultiLineString):
                    continue
            f = ogr.Feature(defn)
            pr = spacing.props(v)[1]
            f.SetField("ele", pr["ele"]); f.SetField("ele_m", float(pr["ele_m"])); f.SetField("idx", int(pr["idx"]))
            f.SetGeometryDirectly(ogr.ForceToMultiLineString(g))
            lyr.CreateFeature(f)
            count += 1
            if count % 50000 == 0:
                lyr.CommitTransaction(); lyr.StartTransaction()
    lyr.CommitTransaction()
    ds = None
    with zipfile.ZipFile(path_zip + ".part", "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        z.write(gp, os.path.basename(gp))
    os.replace(path_zip + ".part", path_zip)
    os.remove(gp)
    return count


def build(code, only=None, elevation=True):
    """Every part of a district, or the one named; the codes of the parts made, or "large" when one would not fit in a
    release. A part without a single line (an atoll lower than the first line) is not made; it is said."""
    name, cut = plan(code)
    if only and only not in [c for c, _, _ in cut]:
        raise SystemExit("%s has no part %s" % (code, only))
    made = [(pc, build_part(code, name, pc, pn, pg, elevation)) for pc, pn, pg in cut if not only or pc == only]
    return "large" if "large" in [m for _, m in made] else [pc for pc, m in made if m]


def block_json(args):
    """A block's lines as GeoJSON, one feature a line, for tippecanoe."""
    path, spacing = args
    out = []
    for v, pts in read_block(path, spacing):
        z, props = spacing.props(v)
        out.append(json.dumps({"type": "Feature", "tippecanoe": {"minzoom": z}, "properties": props,
                               "geometry": {"type": "LineString", "coordinates": [[round(x, 7), round(y, 7)] for x, y in pts]}}, separators=(",", ":")))
    return ("\n".join(out) + "\n").encode() if out else b""


def gpkg_part(gpkg, blocks, wkb, spacing, cut):
    """gpkg_zip() in a process of its own; the number of lines."""
    rows = ((box_geom(*tile_box(BLOCK, bx, by)), read_block(block_file(bx, by, spacing), spacing)) for bx, by in blocks)
    return gpkg_zip(gpkg, rows, ogr.CreateGeometryFromWkb(wkb), spacing, cut)


def build_part(code, name, pcode, pname, pgeom, elevation):
    spacing = Lines(code)
    tmp = os.path.join(WORK, "tmp", pcode)
    shutil.rmtree(tmp, ignore_errors=True)
    for d in (tmp, os.path.join(WORK, "blocks"), os.path.join(WORK, "elev")):
        os.makedirs(d, exist_ok=True)
    t0 = time.time()
    blocks = sorted(blocks_of(pgeom), key=lambda b: (b[1], b[0]))
    say(pcode, pname, len(blocks), "blocks")

    # elevation for those blocks and the tiles around them, cut once from Mapterhorn
    elev = os.path.join(WORK, "elev", pcode + ".pmtiles")
    if not os.path.exists(elev):
        area = ogr.Geometry(ogr.wkbMultiPolygon)
        for bx, by in blocks:
            w, _, _, n = tile_box(DEM, bx * PER - 1, by * PER - 1)
            _, s_, e, _ = tile_box(DEM, bx * PER + PER, by * PER + PER)
            area.AddGeometry(box_geom(max(w, W), s_, min(e, E), n))
            for far, x in ((w < W, (1 << DEM) - 1), (e > E, 0)):
                if far:
                    fw, _, fe, _ = tile_box(DEM, x, by * PER)
                    area.AddGeometry(box_geom(fw, s_, fe, n))
        rgn = os.path.join(tmp, "blocks.geojson")
        write_geojson(area.UnionCascaded(), rgn)
        run(["pmtiles", "extract", PLANET, elev + ".part.pmtiles", "--region=" + rgn, "--maxzoom=%d" % DEM])
        os.replace(elev + ".part.pmtiles", elev)
    say("  elevation %.0f MB, %.0f s" % (os.path.getsize(elev) / 1e6, time.time() - t0))

    todo = [b for b in blocks if not os.path.exists(block_file(*b, spacing))]
    t1 = time.time()
    with ProcessPoolExecutor(WORKERS) as pool:
        for _ in pool.map(make_block, [(elev, bx, by, spacing) for bx, by in todo]):
            pass
    say("  %d blocks made, %.0f s" % (len(todo), time.time() - t1))
    # the lines of the blocks touching the area tell how large its GeoPackage, the largest file, will be: a part that
    # would not fit is given up here, before the long work
    touching = tiles_touching(pgeom, BLOCK)
    heavy = sum(os.path.getsize(block_file(bx, by, spacing)) for bx, by in blocks if (bx, by) in touching)
    if heavy * GPKG_SHARE > LIMIT * 1.1:
        say("  %.1f GB of lines: too large for one file" % (heavy / 1e9))
        shutil.rmtree(tmp, ignore_errors=True)
        os.remove(elev)
        return "large"

    # the vector tiles of every block, the lines streamed to tippecanoe
    t1 = time.time()
    if not any(os.path.getsize(block_file(bx, by, spacing)) for bx, by in blocks):
        say("  no line in", pcode)
        shutil.rmtree(tmp, ignore_errors=True)
        os.remove(elev)
        return False
    # the GeoPackage is written meanwhile, by a process of its own; the blocks go to tippecanoe in their order
    out = os.path.join(OUT, pcode)
    os.makedirs(out, exist_ok=True)
    # "cut": false in country.json: the GeoPackage keeps whole blocks, so that no line of the outline goes into it
    cut = country(code).get("cut", True)
    gpkg = os.path.join(out, pcode + "-contours.gpkg.zip")
    side = ProcessPoolExecutor(1)
    lines = side.submit(gpkg_part, gpkg, [b for b in blocks if b in touching], bytes(pgeom.ExportToWkb()), spacing, cut)
    pool = ProcessPoolExecutor(WORKERS)
    # both pools have their processes before tippecanoe starts: one started later would hold its input open for ever
    pool.submit(block_json, (block_file(*blocks[0], spacing), spacing)).result()
    every = os.path.join(tmp, "every.pmtiles")
    tc = subprocess.Popen(["tippecanoe", "-q", "-f", "-o", every, "-t", tmp, "-l", "contours", "-Z%d" % MINZOOM, "-z%d" % MAXZOOM,
                           "--no-feature-limit", "--no-tile-size-limit", "--no-tile-stats", "-n", "Contournado contours",
                           "-A", "Contours: Contournado (CC BY 4.0), from Mapterhorn elevation"], stdin=subprocess.PIPE)
    for at in range(0, len(blocks), 2 * WORKERS):              # a few at a time, so that few wait in memory
        for text in pool.map(block_json, [(block_file(bx, by, spacing), spacing) for bx, by in blocks[at:at + 2 * WORKERS]]):
            tc.stdin.write(text)
    tc.stdin.close()
    pool.shutdown()
    if tc.wait() != 0:
        raise SystemExit("tippecanoe failed for " + pcode)

    region = os.path.join(tmp, "outline.geojson")
    write_geojson(pgeom, region)
    contours = os.path.join(out, pcode + "-contours.pmtiles")
    run(["pmtiles", "extract", every, contours, "--region=" + region])
    os.remove(every)
    say("  vector tiles, %.0f s" % (time.time() - t1))

    t1 = time.time()
    count = lines.result()
    side.shutdown()
    say("  GeoPackage, %d lines, %.2f of its blocks' size, %.0f s more" % (count, os.path.getsize(gpkg) / max(heavy, 1), time.time() - t1))

    files = [(contours, "contour lines, vector tiles"), (gpkg, "contour lines, GeoPackage (zipped)")]
    if elevation:
        margin = os.path.join(tmp, "margin.geojson")
        write_geojson(margin_area(touching), margin)
        el = os.path.join(out, pcode + "-elevation.pmtiles")
        run(["pmtiles", "extract", elev, el, "--region=" + margin])
        files.append((el, "elevation, Terrarium"))
    rows = [{"name": os.path.basename(p), "what": what, "bytes": os.path.getsize(p), "sha256": sha(p)} for p, what in files]
    big = [r["name"] for r in rows if r["bytes"] > LIMIT]
    w, e, s, n = pgeom.GetEnvelope()
    u = spacing.unit
    tiles = "vector tiles: every tile touching the area (tiles on its edge are also in the neighbour's file, the same); "
    manifest = {
        "code": pcode, "name": pname, "bounds": [round(w, 5), round(s, 5), round(e, 5), round(n, 5)],
        "made": time.strftime("%Y-%m-%d"), "files": rows,
        "contours": {"interval_" + u: spacing.step, "index_every_" + u: spacing.index, "layer": "contours",
                     "fields": {"ele": "feet", "ele_m": "meters", "idx": "true on every fifth line (multiples of %d %s)" % (spacing.index, u)},
                     "zooms": {"%d %s lines" % (spacing.main, u): MINZOOM, "%d %s lines" % (spacing.index, u): 11, "%d %s lines" % (spacing.step, u): 13, "max": MAXZOOM},
                     "cut": tiles + ("GeoPackage: the lines clipped to the area" if cut else "GeoPackage: the lines of every zoom-10 tile touching the area, whole")},
        "sources": sources(code),
        "license": ("Contour lines: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), credit: Contournado (contournado.com). "
                    + country(code).get("license_note", "Elevation: as its sources.")),
    }
    if pcode != code:
        manifest["part_of"] = {"code": code, "name": name}
    if big:
        say("  over 2 GB:", ", ".join(big))
        for d in (tmp, out):
            shutil.rmtree(d, ignore_errors=True)
        os.remove(elev)
        return "large"
    with open(os.path.join(out, pcode + ".json"), "w") as fh:
        json.dump(manifest, fh, indent=1)
    shutil.rmtree(tmp, ignore_errors=True)
    os.remove(elev)
    say("  %s done: %.0f MB, %.0f s" % (pcode, sum(r["bytes"] for r in rows) / 1e6, time.time() - t0))
    return True


def clear_blocks(nxt):
    """Drop the blocks that none of the parts built next needs. nxt: (district, part) pairs."""
    keep = set()
    for code, pcode in nxt:
        spacing = Lines(code)
        for c, _, g in plan(code)[1]:
            if c == pcode:
                keep |= {os.path.basename(block_file(*b, spacing)) for b in blocks_of(g)}
    folder = os.path.join(WORK, "blocks")
    gone = [f for f in os.listdir(folder) if f.endswith(".bin") and f not in keep]
    for f in gone:
        os.remove(os.path.join(folder, f))
    if gone:
        say("  cleared %d blocks no part next needs" % len(gone))


if __name__ == "__main__":
    args, only, nxt = sys.argv[1:], None, None
    if not args:
        print(__doc__)
        sys.exit(2)
    if args[0] == "--plan":
        for c in args[1:]:
            for pc, pn, _ in plan(c.lower())[1]:
                print("%s\t%s\t%s" % (c.lower(), pc, pn))
        sys.exit(0)
    while args and args[0].startswith("--"):
        a = args.pop(0)
        if a == "--only":
            only = args.pop(0)
        elif a.startswith("--next="):                   # district:part,...
            nxt = [tuple(c.split(":")) for c in a[7:].split(",") if c]
        else:
            raise SystemExit("unknown option " + a)
    for c in args:
        made = build(c.lower(), only)
        if made == "large":
            print("TOO LARGE " + str(only or c), flush=True)     # its blocks are kept: its halves are built next
            sys.exit(0 if only else 1)
        if only and not made:
            print("EMPTY " + only, flush=True)
    if nxt is not None:
        clear_blocks(nxt)
