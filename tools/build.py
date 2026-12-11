"""Build Contournado files for states, inside the contournado-tools image:

    docker run --rm -u "$(id -u):$(id -g)" -v "$PWD:/work" contournado-tools python3 -I tools/build.py us-vt us-nh

For each state (US code us-xx) it writes out/<code>/:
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
import gzip, hashlib, json, math, os, shutil, struct, subprocess, sys, time, urllib.request, zipfile
from concurrent.futures import ProcessPoolExecutor
from io import BytesIO

from osgeo import ogr, osr
from PIL import Image

ogr.UseExceptions()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.environ.get("CONTOURNADO_WORK") or os.path.join(ROOT, "work")
OUT = os.environ.get("CONTOURNADO_OUT") or os.path.join(ROOT, "out")
MAPTERHORN = "https://download.mapterhorn.com/planet.pmtiles"
FT = 0.3048
INTERVAL_FT = 20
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
    w, e, s, n = geom.GetEnvelope()
    x0, y0 = lonlat_to_tile(z, w, n)
    x1, y1 = lonlat_to_tile(z, e, s)
    return {(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1) if geom.Intersects(box_geom(*tile_box(z, x, y)))}


WORLD = PX << DEM


def world_to_lonlat(X, Y):
    return X / WORLD * 360 - 180, math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * Y / WORLD))))


# ---------- sources ----------

def fetch(url, path):
    if not os.path.exists(path):
        say("fetching", url)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        urllib.request.urlretrieve(url, path + ".part")
        os.replace(path + ".part", path)
    return path


def outline(code):
    """The outline (EPSG:4326 geometry) and name of a state, province or territory, from its country's outline source."""
    c = country(code)
    o = c["outline"]
    src = os.path.join(WORK, "src", c["folder"] + ".gpkg")
    if not os.path.exists(src):
        got = fetch(o["url"], os.path.join(WORK, "src", c["folder"], os.path.basename(o["url"])))
        cmd = ["ogr2ogr", "--config", "OGR_GEOJSON_MAX_OBJ_SIZE", "0", "-f", "GPKG", "-t_srs", "EPSG:4326", "-nln", "areas"]
        if o.get("simplify"):
            cmd += ["-simplify", str(o["simplify"])]
        subprocess.run(cmd + [src[:-5] + ".part.gpkg", ("/vsizip/" + got) if o.get("zip") else got], check=True)
        os.replace(src[:-5] + ".part.gpkg", src)
    short = code.split("-")[1]
    ds = ogr.Open(src)                       # kept while the layer is used (GDAL frees the layer with it)
    lyr = ds.GetLayer("areas")
    lyr.SetAttributeFilter("%s = '%s'" % (o["code_field"], (o.get("codes") or {}).get(short, short.upper()).replace("'", "")))
    f = lyr.GetNextFeature()
    if not f:
        raise SystemExit("no area " + code)
    return f.GetGeometryRef().Clone(), f.GetField(o["name_field"])


def write_geojson(geom, path):
    with open(path, "w") as fh:
        json.dump({"type": "FeatureCollection", "features": [{"type": "Feature", "properties": {}, "geometry": json.loads(geom.ExportToJson())}]}, fh)


# ---------- blocks ----------

def block_file(bx, by):
    return os.path.join(WORK, "blocks", "%d-%d-%d.bin" % (BLOCK, bx, by))


def make_block(args):
    elev, bx, by = args
    path = block_file(bx, by)
    if os.path.exists(path):
        return path
    pm = PMTiles(elev)
    side = PER + 2
    tx0, ty0 = bx * PER - 1, by * PER - 1
    grid = Image.new("RGB", (side * PX, side * PX))
    for ty in range(ty0, ty0 + side):
        for tx in range(tx0, tx0 + side):
            b = pm.get(DEM, tx, ty)
            if b:
                grid.paste(Image.open(BytesIO(b)).convert("RGB"), ((tx - tx0) * PX, (ty - ty0) * PX))
    raw = path + ".rgb"
    with open(raw, "wb") as fh:
        fh.write(grid.tobytes())
    del grid
    lo, hi = PX, PX + PER * PX
    subprocess.run(["contours", raw, str(side * PX), str(side * PX), repr(INTERVAL_FT * FT), str(TOLERANCE), path + ".part",
                    str(tx0 * PX), str(ty0 * PX), str(lo), str(lo), str(hi), str(hi)], check=True, stderr=subprocess.DEVNULL)
    os.remove(raw)
    if not os.path.exists(path + ".part"):
        open(path + ".part", "wb").close()
    os.replace(path + ".part", path)
    return path


def read_block(path):
    """(feet, [(lon, lat), ...]) of a block's lines, in the order of the file."""
    with open(path, "rb") as fh:
        b = fh.read()
    i = 0
    while i < len(b):
        step, count = struct.unpack_from("<iI", b, i); i += 8
        xy = struct.unpack_from("<%dd" % (count * 2), b, i); i += count * 16
        yield step * INTERVAL_FT, [world_to_lonlat(xy[k], xy[k + 1]) for k in range(0, count * 2, 2)]


def minzoom(feet):
    return MINZOOM if feet % 500 == 0 else 11 if feet % 100 == 0 else 13


# ---------- a state ----------

def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for c in iter(lambda: fh.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def run(cmd):
    subprocess.run(cmd, check=True)


# Large areas are cut into pieces along simple lines, listed in their country's country.json under "pieces":
# {"tx": [[suffix, name, [[west, south, east, north], ...]], ...]}: the part inside any of the boxes. The pieces are
# cut on the tile grid, like states: tiles on a cut are in both.
W, E, S, N = -180, 180, -90, 90
LIMIT = 1.95e9          # a release file may be at most 2 GB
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
        parts, todo = [], [g]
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
    return out


def sources(code):
    c = country(code)
    return ([{"name": "Mapterhorn", "url": "https://mapterhorn.com/", "note": "elevation tiles, %s; every source: https://mapterhorn.com/attribution/" % MAPTERHORN}]
            + c.get("sources", []) + [dict(c["outline"]["credit"], url=c["outline"]["url"], note="the outline")])


def gpkg_zip(path_zip, lines, clip):
    """The lines inside clip (a polygon) as a zipped GeoPackage. lines: (block box geometry, iterator of (feet, pts))."""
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
        whole = bbox.Within(clip)
        part = None if whole else clip.Intersection(bbox)          # the state within this block, once per block
        for feet, pts in rows:
            g = ogr.Geometry(ogr.wkbLineString)
            for x, y in pts:
                g.AddPoint_2D(x, y)
            if not whole:
                g = g.Intersection(part)
                if g is None or g.IsEmpty() or g.GetGeometryType() not in (ogr.wkbLineString, ogr.wkbMultiLineString):
                    continue
            f = ogr.Feature(defn)
            f.SetField("ele", feet); f.SetField("ele_m", round(feet * FT, 1)); f.SetField("idx", 1 if feet % 100 == 0 else 0)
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


def build(code, elevation=True):
    geom, name = outline(code)
    tmp = os.path.join(WORK, "tmp", code)
    os.makedirs(tmp, exist_ok=True)
    os.makedirs(os.path.join(WORK, "blocks"), exist_ok=True)
    os.makedirs(os.path.join(WORK, "elev"), exist_ok=True)
    say(code, name)

    # the blocks: those under the zoom-9 tiles touching the state (the lowest zoom of the tiles needs all of them),
    # and a ring around those (tiles reach a little past their edge)
    k = 1 << (BLOCK - MINZOOM)
    core = {(x * k + i, y * k + j) for x, y in tiles_touching(geom, MINZOOM) for i in range(k) for j in range(k)}
    blocks = sorted({(x + dx, y + dy) for x, y in core for dx in (-1, 0, 1) for dy in (-1, 0, 1)}, key=lambda b: (b[1], b[0]))
    say(len(blocks), "blocks")

    # elevation for those blocks and the tiles around them, cut once from Mapterhorn
    elev = os.path.join(WORK, "elev", code + ".pmtiles")
    if not os.path.exists(elev):
        say("elevation from Mapterhorn")
        area = ogr.Geometry(ogr.wkbMultiPolygon)
        for bx, by in blocks:
            w, _, _, n = tile_box(DEM, bx * PER - 1, by * PER - 1)
            _, s_, e, _ = tile_box(DEM, bx * PER + PER, by * PER + PER)
            area.AddGeometry(box_geom(w, s_, e, n))
        os.makedirs(os.path.join(WORK, "tmp", code), exist_ok=True)
        rgn = os.path.join(WORK, "tmp", code, "blocks.geojson")
        write_geojson(area.UnionCascaded(), rgn)
        run(["pmtiles", "extract", MAPTERHORN, elev + ".part.pmtiles", "--region=" + rgn, "--maxzoom=%d" % DEM])
        os.replace(elev + ".part.pmtiles", elev)

    todo = [b for b in blocks if not os.path.exists(block_file(*b))]
    say(len(todo), "blocks to make")
    t0 = time.time()
    with ProcessPoolExecutor(WORKERS) as pool:
        for i, _ in enumerate(pool.map(make_block, [(elev, bx, by) for bx, by in todo]), 1):
            if i % 25 == 0 or i == len(todo):
                say("  %d/%d blocks, %.0f s" % (i, len(todo), time.time() - t0))

    # the vector tiles of every block, the lines streamed to tippecanoe
    say("vector tiles")
    every = os.path.join(tmp, "every.pmtiles")
    if os.path.exists(every):
        os.remove(every)
    tc = subprocess.Popen(["tippecanoe", "-q", "-f", "-o", every, "-t", tmp, "-l", "contours", "-Z%d" % MINZOOM, "-z%d" % MAXZOOM,
                           "--no-feature-limit", "--no-tile-size-limit", "--no-tile-stats", "-n", "Contournado contours",
                           "-A", "Contours: Contournado (CC BY 4.0), from Mapterhorn elevation (USGS 3DEP)"], stdin=subprocess.PIPE)
    for bx, by in blocks:
        buf = []
        for feet, pts in read_block(block_file(bx, by)):
            buf.append(json.dumps({"type": "Feature", "tippecanoe": {"minzoom": minzoom(feet)}, "properties": {"ele": feet, "ele_m": round(feet * FT, 1), "idx": feet % 100 == 0},
                                   "geometry": {"type": "LineString", "coordinates": [[round(x, 7), round(y, 7)] for x, y in pts]}}, separators=(",", ":")))
        if buf:
            tc.stdin.write(("\n".join(buf) + "\n").encode())
    tc.stdin.close()
    if tc.wait() != 0:
        raise SystemExit("tippecanoe failed for " + code)

    made = []
    cut = pieces(code, geom, name)
    say("pieces:", ", ".join(c for c, _, _ in cut))
    for pcode, pname, pgeom in cut:
        out = os.path.join(OUT, pcode)
        os.makedirs(out, exist_ok=True)
        say(pcode, pname)
        region = os.path.join(tmp, pcode + "-outline.geojson")
        write_geojson(pgeom, region)
        contours = os.path.join(out, pcode + "-contours.pmtiles")
        run(["pmtiles", "extract", every, contours, "--region=" + region])

        say("  GeoPackage")
        touching = tiles_touching(pgeom, BLOCK)
        lines = ((box_geom(*tile_box(BLOCK, bx, by)), read_block(block_file(bx, by))) for bx, by in blocks if (bx, by) in touching)
        gpkg = os.path.join(out, pcode + "-contours.gpkg.zip")
        count = gpkg_zip(gpkg, lines, pgeom)
        say("  %d lines" % count)

        files = [(contours, "contour lines, vector tiles"), (gpkg, "contour lines, GeoPackage (zipped)")]
        if elevation:
            margin = os.path.join(tmp, pcode + "-margin.geojson")
            write_geojson(margin_area(touching), margin)
            el = os.path.join(out, pcode + "-elevation.pmtiles")
            run(["pmtiles", "extract", elev, el, "--region=" + margin])
            files.append((el, "elevation, Terrarium"))
        rows = [{"name": os.path.basename(p), "what": what, "bytes": os.path.getsize(p), "sha256": sha(p)} for p, what in files]
        big = [r["name"] for r in rows if r["bytes"] > LIMIT]
        w, e, s, n = pgeom.GetEnvelope()
        manifest = {
            "code": pcode, "name": pname, "bounds": [round(w, 5), round(s, 5), round(e, 5), round(n, 5)],
            "made": time.strftime("%Y-%m-%d"), "files": rows,
            "contours": {"interval_ft": INTERVAL_FT, "index_every_ft": 100, "layer": "contours",
                         "fields": {"ele": "feet", "ele_m": "meters", "idx": "true on every fifth line (multiples of 100 ft)"},
                         "zooms": {"500 ft lines": MINZOOM, "100 ft lines": 11, "20 ft lines": 13, "max": MAXZOOM},
                         "cut": "vector tiles: every tile touching the area (tiles on its edge are also in the neighbour's file, the same); GeoPackage: the lines clipped to the area"},
            "sources": sources(code),
            "license": ("Contour lines: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), credit: Contournado (contournado.com). "
                        + country(code).get("license_note", "Elevation: as its sources.")),
        }
        if pcode != code:
            manifest["part_of"] = {"code": code, "name": name}
        with open(os.path.join(out, pcode + ".json"), "w") as fh:
            json.dump(manifest, fh, indent=1)
        for r in rows:
            say("  %s %.1f MB" % (r["name"], r["bytes"] / 1e6))
        if big:
            raise SystemExit("%s: over 2 GB, needs cutting into pieces: %s" % (pcode, ", ".join(big)))
        made.append(pcode)

    # the work of this state: its elevation and tiles go; blocks stay for neighbours (tools/build_all.py clears them)
    shutil.rmtree(tmp, ignore_errors=True)
    os.remove(elev)
    return made


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    args = sys.argv[1:]
    nxt = []
    if args and args[0].startswith("--next="):          # the states built next: blocks none of them needs are cleared
        nxt = [c for c in args.pop(0)[7:].split(",") if c]
    for c in args:
        build(c.lower())
    if nxt is not None and "--next=" in " ".join(sys.argv):
        keep = set()
        for c in nxt:
            g, _ = outline(c)
            k = 1 << (BLOCK - MINZOOM)
            core = {(x * k + i, y * k + j) for x, y in tiles_touching(g, MINZOOM) for i in range(k) for j in range(k)}
            keep |= {(x + dx, y + dy) for x, y in core for dx in (-1, 0, 1) for dy in (-1, 0, 1)}
        folder = os.path.join(WORK, "blocks")
        gone = 0
        for f in os.listdir(folder):
            if f.endswith(".bin"):
                _, bx, by = map(int, f[:-4].split("-"))
                if (bx, by) not in keep:
                    os.remove(os.path.join(folder, f)); gone += 1
        say("cleared %d blocks no state next needs" % gone)
