#!/usr/bin/env python3
"""The statistics on a district's web page, and its map. Inside the tools image (docker/Dockerfile):

    facts.py ways us [vt,nh]     roads, trails, tracks, streams, railways, and named peaks, from OpenStreetMap
    facts.py terrain us-vt ...   highest, lowest, and mean elevation of a part, and its peaks' heights, from the
                                 elevation file of the part (out/<part>/ or its release)
    facts.py area us [vt,nh]     everything together: country/<cc>/facts/<code>.json and site/img/map/<code>.jpg

"ways" and "terrain" leave their results in work/facts/; "area" needs both, and gets the rest itself:
  Wikidata (CC0)             capital, population, and the names and heights of the highest and lowest points
  geoBoundaries, or the "subdivisions" of country.json    the subdivisions
  the district's outline     area, extent, and neighbors

What is taken from Wikidata is checked against the map: a capital must lie in the district, and the highest and the
lowest point must agree with the measured elevation; what does not agree is left out.
"""
import glob, json, math, os, re, subprocess, sys, time, unicodedata, urllib.parse
from concurrent.futures import ProcessPoolExecutor
from io import BytesIO

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
import numpy as np
from osgeo import gdal, ogr, osr
from PIL import Image, ImageDraw, ImageFont

gdal.UseExceptions()
FACTS = os.path.join(B.WORK, "facts")
GEOFABRIK = "https://download.geofabrik.de/index-v1-nogeom.json"
SPARQL = "https://query.wikidata.org/sparql"
SUBDIVISIONS = "https://www.geoboundaries.org/api/current/gbOpen/%s/ADM2/"
RELEASE = "https://github.com/Contournado/contournado/releases/download/%s/%s"
WAYS = ("roads", "trails", "tracks", "streams", "rail")
AGREE = 15                 # meters a height may differ from the measured one, and 1.5% more


def cache(*p):
    p = os.path.join(FACTS, *p)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    return p


def load(path):
    return json.load(open(path)) if os.path.exists(path) else None


def save(path, d, **kw):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + ".part", "w", encoding="utf-8") as fh:
        json.dump(d, fh, ensure_ascii=False, **kw)
    os.replace(path + ".part", path)


def codes_of(cc, only):
    c = B.country(cc)
    have = [s for s in c["order"] + c.get("later", []) if not only or s in only]
    return ["%s-%s" % (cc, s) for s in have]


def srs():
    s = osr.SpatialReference()
    s.ImportFromEPSG(4326)
    s.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    return s


def raster(geoms, w, s, step, W, H):
    """uint16 array, rows from the south: 1 for the first geometry, 2 for the second, ..."""
    ds = ogr.GetDriverByName("Memory").CreateDataSource("")
    lyr = ds.CreateLayer("a", srs())
    lyr.CreateField(ogr.FieldDefn("n", ogr.OFTInteger))
    for i, g in enumerate(geoms, 1):
        f = ogr.Feature(lyr.GetLayerDefn())
        f.SetField("n", i)
        f.SetGeometry(g)
        lyr.CreateFeature(f)
    r = gdal.GetDriverByName("MEM").Create("", W, H, 1, gdal.GDT_UInt16)
    r.SetProjection(srs().ExportToWkt())
    r.SetGeoTransform((w, step, 0, s, 0, step))
    gdal.RasterizeLayer(r, [1], lyr, options=["ATTRIBUTE=n"])
    return r.ReadAsArray()


# ---------- OpenStreetMap ----------

def extracts(cc, codes):
    """[(url, codes)]: the smallest Geofabrik extracts that hold the districts: one for each district, or the country's."""
    path = B.fetch(GEOFABRIK, cache("geofabrik.json"))
    props = [f["properties"] for f in json.load(open(path))["features"]]
    by2 = {i: p["urls"]["pbf"] for p in props for i in p.get("iso3166-2", [])}
    own = {c: by2.get(c.upper()) for c in codes}
    if cc in ("us", "ca"):
        return [(u, [c]) for c, u in own.items() if u]
    whole = [p for p in props if cc.upper() in p.get("iso3166-1:alpha2", [])]
    whole.sort(key=lambda p: len(p["iso3166-1:alpha2"]))
    return [(whole[0]["urls"]["pbf"], codes)] if whole else []


def ways(cc, only):
    codes = [c for c in codes_of(cc, only) if not os.path.exists(cache("ways", c + ".json"))]
    for url, some in extracts(cc, codes):
        if not some:
            continue
        t0 = time.time()
        pbf = cache("osm", os.path.basename(url))
        if not os.path.exists(pbf):
            subprocess.run(["curl", "-sfL", "--retry", "5", "-C", "-", "-A", "map-tools/1.0", "-o", pbf + ".part", url], check=True)
            os.replace(pbf + ".part", pbf)
        geoms = [B.outline(c)[0] for c in some]
        env = [g.GetEnvelope() for g in geoms]
        w, e, s, n = min(x[0] for x in env), max(x[1] for x in env), min(x[2] for x in env), max(x[3] for x in env)
        step = max(0.001, math.sqrt((e - w) * (n - s) / 2.5e8))
        W, H = int((e - w) / step) + 1, int((n - s) / step) + 1
        grid = cache("tmp", some[0] + ".grid")
        with open(grid, "wb") as fh:
            fh.write(b"%.9f %.9f %.12f %d %d\n" % (w, s, step, W, H))
            raster(geoms, w, s, step, W, H).astype("<u2").tofile(fh)
        got = json.loads(subprocess.run(["ways", pbf, grid], check=True, stdout=subprocess.PIPE).stdout)
        os.remove(grid)
        stamp = time.strftime("%Y-%m-%d", time.gmtime(os.path.getmtime(pbf)))
        for i, c in enumerate(some, 1):
            m = got["meters"].get(str(i), {})
            save(cache("ways", c + ".json"), {"date": stamp, "km": {k: round(m.get(k, 0) / 1000, 1) for k in WAYS},
                                               "peaks": [p[1:] for p in got["peaks"] if p[0] == i]})
        os.remove(pbf)
        B.say("ways", some[0] if len(some) == 1 else "%s, %d districts" % (cc, len(some)), "%.0f s" % (time.time() - t0))


# ---------- the elevation ----------

def tile_heights(data):
    a = np.asarray(Image.open(BytesIO(data)).convert("RGB")).astype(np.float32)
    return a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768


_open = {}


def tile_stats(args):
    path, x, y, wkb, peaks = args
    if path not in _open:
        _open.clear()
        _open[path] = B.PMTiles(path)
    data = _open[path].get(B.DEM, x, y)
    if data is None:
        return None
    a = tile_heights(data)
    n = a.shape[0]
    w, s, e, nn = B.tile_box(B.DEM, x, y)
    if wkb:
        # the tile's rows are even in Mercator, near enough to even in latitude over a tenth of a degree
        ds = ogr.GetDriverByName("Memory").CreateDataSource("")
        lyr = ds.CreateLayer("a", srs())
        f = ogr.Feature(lyr.GetLayerDefn())
        f.SetGeometry(ogr.CreateGeometryFromWkb(wkb))
        lyr.CreateFeature(f)
        r = gdal.GetDriverByName("MEM").Create("", n, n, 1, gdal.GDT_Byte)
        r.SetProjection(srs().ExportToWkt())
        r.SetGeoTransform((w, (e - w) / n, 0, nn, 0, (s - nn) / n))
        gdal.RasterizeLayer(r, [1], lyr, burn_values=[1])
        inside = r.ReadAsArray() > 0
    else:
        inside = np.ones(a.shape, bool)
    at = lambda i: [round(w + (i % n + 0.5) * (e - w) / n, 5), round(nn + (i // n + 0.5) * (s - nn) / n, 5)]
    tops = []
    for lon, lat, name, ele in peaks:
        i, j = int((lon - w) / (e - w) * n), int((nn - lat) / (nn - s) * n)
        tops.append([round(float(a[max(0, j - 3):j + 4, max(0, i - 3):i + 4].max()), 1), lon, lat, name, ele])
    if not inside.any():
        return None, tops
    # a pixel standing alone more than 30 m over or under all its neighbors is an error in the source, not ground
    p = np.pad(a, 1, mode="edge")
    around = np.stack([p[1 + dy:n + 1 + dy, 1 + dx:n + 1 + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dx or dy])
    good = inside & (a < around.max(0) + 30) & (a > around.min(0) - 30)
    if not good.any():
        return None, tops
    hi = np.where(good, a, -1e9)
    # how much ground there is at each half meter, from the lowest up: the lowest ground is read from it, see lowest()
    km2 = (40075.0167 * math.cos(math.radians((s + nn) / 2)) / (1 << B.DEM) / n) ** 2
    v, count = np.unique(np.floor(a[good] * 2).astype(np.int32), return_counts=True)
    enough = int(np.searchsorted(np.cumsum(count) * km2, 3)) + 1
    low = [[int(k), round(float(c) * km2, 5)] for k, c in zip(v[:enough], count[:enough])]
    area = math.cos(math.radians((s + nn) / 2)) ** 2
    return ([round(float(hi.max()), 2)] + at(int(hi.argmax())), low,
            float(a[good].sum(dtype=np.float64)) * area, int(good.sum()) * area), tops


def terrain(part):
    """Of one part, from its elevation file: work/facts/part/<part>.json."""
    done = cache("part", part + ".json")
    if os.path.exists(done):
        return
    t0 = time.time()
    code = "-".join(part.split("-")[:2])
    name = part + "-elevation.pmtiles"
    path, got = os.path.join(B.OUT, part, name), None
    if not os.path.exists(path):
        path = got = cache("tmp", name)
        subprocess.run(["curl", "-sfL", "--retry", "5", "-A", "map-tools/1.0", "-o", path, RELEASE % (B.country(code)["release"], name)], check=True)
    geom = dict((p, g) for p, _, g in B.pieces(code, *B.outline(code)))[part]
    peaks = {}
    for p in (load(cache("ways", code + ".json")) or {"peaks": []})["peaks"]:
        peaks.setdefault(B.lonlat_to_tile(B.DEM, p[0], p[1]), []).append(p)
    jobs = []

    def down(g, z, x, y):
        """The tiles of the part, each with the piece of the outline in it, or None for one wholly inside."""
        box = B.box_geom(*B.tile_box(z, x, y))
        if g is not None:
            if not g.Intersects(box):
                return
            g = None if g.Contains(box) else g.Intersection(box)
            if g is not None and g.IsEmpty():
                return
        if z == B.DEM:
            jobs.append((path, x, y, bytes(g.ExportToWkb()) if g is not None else None, peaks.get((x, y), [])))
            return
        for d in range(4):
            down(g, z + 1, 2 * x + d % 2, 2 * y + d // 2)
    for x, y in sorted(B.tiles_touching(geom, 6)):
        down(geom, 6, x, y)
    hi, low, total, area, tops = [-1e9], {}, 0, 0, []
    with ProcessPoolExecutor(B.WORKERS) as pool:
        for r in pool.map(tile_stats, jobs, chunksize=16):
            if r is None:
                continue
            tops += r[1]
            if r[0]:
                hi, total, area = max(hi, r[0][0]), total + r[0][2], area + r[0][3]
                for k, km2 in r[0][1]:
                    low[k] = low.get(k, 0) + km2
    tops.sort(key=lambda t: -t[0])
    save(done, {"high": hi, "low": sorted([k, round(v, 5)] for k, v in low.items())[:4000], "sum": total, "weight": area, "peaks": tops[:60]})
    if got:
        os.remove(got)
    B.say("terrain", part, len(jobs), "tiles, %.0f s" % (time.time() - t0))


# ---------- Wikidata ----------

ASK = """SELECT ?code ?item ?itemLabel ?at ?capital ?capitalLabel ?capitalAt ?pop ?popDate ?high ?highLabel ?highEle ?low ?lowLabel ?lowEle WHERE {
  %s
  OPTIONAL { ?item wdt:P625 ?at }
  OPTIONAL { ?item p:P36 ?cs . ?cs a wikibase:BestRank ; ps:P36 ?capital . FILTER NOT EXISTS { ?cs pq:P582 ?end } OPTIONAL { ?capital wdt:P625 ?capitalAt } }
  OPTIONAL { ?item p:P1082 ?ps . ?ps a wikibase:BestRank ; ps:P1082 ?pop . OPTIONAL { ?ps pq:P585 ?popDate } }
  OPTIONAL { ?item wdt:P610 ?high . OPTIONAL { ?high p:P2044/psn:P2044/wikibase:quantityAmount ?highEle } }
  OPTIONAL { ?item wdt:P1589 ?low . OPTIONAL { ?low p:P2044/psn:P2044/wikibase:quantityAmount ?lowEle } }
  FILTER NOT EXISTS { ?item wdt:P576 ?gone }
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en,mul" }
}"""


def point(s):
    m = re.match(r"Point\(([-\d.eE]+) ([-\d.eE]+)\)", s or "")
    return (float(m[1]), float(m[2])) if m else None


def wikidata(cc):
    """{ISO code: facts} of a country (its two letters) and its subdivisions."""
    path = cache("wiki", cc + ".json")
    d = load(path)
    if d is None:
        d = []
        for what in ('?item wdt:P297 "%s" . BIND("%s" AS ?code)' % (cc.upper(), cc.upper()),
                     '?item wdt:P300 ?code . FILTER(STRSTARTS(?code, "%s-"))' % cc.upper()):
            q = urllib.parse.urlencode({"query": ASK % what})
            for tries in range(5):
                r = subprocess.run(["curl", "-sf", "-m", "90", "-G", SPARQL, "-A", "map-tools/1.0", "-H", "Accept: application/sparql-results+json",
                                    "--data", q], capture_output=True)
                if r.returncode == 0:
                    break
                time.sleep(20 * (tries + 1))
            else:
                raise SystemExit("Wikidata does not answer for " + cc)
            d += [{k: v["value"] for k, v in x.items()} for x in json.loads(r.stdout)["results"]["bindings"]]
            time.sleep(2)
        save(path, d)
    out = {}
    for x in d:
        o = out.setdefault(x["code"], {"item": x["item"].rsplit("/", 1)[-1], "name": x.get("itemLabel", ""), "at": point(x.get("at")),
                                       "capitals": {}, "pops": set(), "high": set(), "low": set()})
        if "capital" in x and not re.match(r"Q\d+$", x.get("capitalLabel", "Q0")):
            o["capitals"][x["capitalLabel"]] = point(x.get("capitalAt"))
        if "pop" in x:
            o["pops"].add((x.get("popDate", "")[:10], int(float(x["pop"]))))
        for k in ("high", "low"):
            if k in x and not re.match(r"Q\d+$", x.get(k + "Label", "Q0")):
                o[k].add((x[k + "Label"], float(x[k + "Ele"]) if k + "Ele" in x else None))
    return out


def plain(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\b(state|province|region|county|district|governorate|department|prefecture|oblast|republic|canton|municipality|of|the|city)\b", " ", s)
    return re.sub(r"[^a-z0-9]+", "", s)


def inside(p, geom, pad=0.0):
    if not p:
        return False
    g = ogr.Geometry(ogr.wkbPoint)
    g.AddPoint_2D(*p)
    return geom.Distance(g) <= pad


def match(cc, code, name, geom, wiki):
    """The Wikidata item of a district: by its ISO code, or by its name, and lying where the district is."""
    short = code.split("-", 1)[1]
    if short == "all":
        return wiki.get(cc.upper())
    if short == "rest":
        return None
    env = geom.GetEnvelope()
    near = 0.1 + 0.3 * max(env[1] - env[0], env[3] - env[2])
    o = wiki.get(code.upper())
    if o and (plain(o["name"]) == plain(name) or cc in ("us", "ca")) and (o["at"] is None or inside(o["at"], geom, near)):
        return o
    hits = [o for k, o in wiki.items() if k != cc.upper() and plain(name) and plain(o["name"]) == plain(name) and inside(o["at"], geom, near)]
    return hits[0] if len(hits) == 1 else None


# ---------- subdivisions, area, neighbors ----------

US_KINDS = (("County", "counties"), ("Parish", "parishes"), ("city", "independent cities"), ("Planning Region", "planning regions"),
            ("Municipio", "municipios"), ("Borough", "boroughs"), ("Census Area", "census areas"), ("Municipality", "municipalities"),
            ("District", "districts"), ("Island", "islands"))


def subdivisions(cc, c, geoms):
    """{code: (kind in the plural, [names])}."""
    out = {}
    if cc == "us":
        z = B.fetch("https://www2.census.gov/geo/tiger/GENZ2024/shp/cb_2024_us_county_500k.zip", cache("adm2", "us.zip"))
        ds = ogr.Open("/vsizip/" + z)
        for f in ds.GetLayer(0):
            full, st = f.GetField("NAMELSAD"), "us-" + f.GetField("STUSPS").lower()
            kind = next((p for k, p in US_KINDS if full.endswith(" " + k)), None)
            if st in geoms and kind:
                out.setdefault(st, {}).setdefault(kind, []).append(f.GetField("NAME"))
        # Virginia's cities are apart from its counties, and Baltimore, St. Louis, and Carson City from theirs
        return {k: [[p, sorted(v, key=str.lower)] for p, v in sorted(d.items(), key=lambda x: -len(x[1]))] for k, d in out.items()}
    iso3 = c.get("iso3") or {"ca": "CAN"}.get(cc) or (re.search(r"/gbOpen/([A-Z]{3})/", c["outline"]["url"]) or [None, None])[1]
    if not iso3:
        return {}
    meta = cache("adm2", iso3 + ".meta.json")
    if not os.path.exists(meta):
        r = subprocess.run(["curl", "-sfL", "-m", "60", "--retry", "3", "-A", "map-tools/1.0", SUBDIVISIONS % iso3], capture_output=True)
        try:
            save(meta, json.loads(r.stdout) if r.returncode == 0 else {})
        except ValueError:
            save(meta, {})                       # the country has no second level
    m = load(meta)
    if not m.get("simplifiedGeometryGeoJSON"):
        return {}
    ds = ogr.Open(B.fetch(m["simplifiedGeometryGeoJSON"], cache("adm2", iso3 + ".geojson")))
    kind = (m.get("boundaryCanonical") or "").strip()
    kind = "subdivisions" if not kind or kind.lower() in ("unknown", "nan") else {"Divisions": "census divisions"}.get(kind, kind).lower() if cc == "ca" else kind
    for f in ds.GetLayer(0):
        name, g = f.GetField("shapeName"), f.GetGeometryRef()
        if not name or g is None:
            continue
        p = (g if g.IsValid() else g.MakeValid()).PointOnSurface()
        for code, geom in geoms.items():
            if geom.Intersects(p):
                out.setdefault(code, []).append(name)
                break
    # one subdivision is the district itself again
    return {k: [[kind, sorted(set(v), key=str.lower)]] for k, v in out.items() if len(set(v)) > 1}


def simple(cc):
    """The simplified outlines of a country: [(code, name, geometry)], kept as a file."""
    path = cache("simple", cc + ".json")
    d = load(path)
    if d is None:
        c, d = B.country(cc), []
        for code in codes_of(cc, None):
            try:
                g, name = B.outline(code)
            except SystemExit:
                continue
            d.append([code, name, g.Simplify(0.005).Buffer(0).ExportToWkt()])
        save(path, d)
    return [(a, b, ogr.CreateGeometryFromWkt(g)) for a, b, g in d]


def neighbors(cc, code, geom):
    """[[code, name, country]]: districts, of any country, that share some length of border."""
    out = []
    mine = geom.GetEnvelope()
    for f in glob.glob(os.path.join(B.COUNTRIES, "*", "country.json")):
        other = os.path.basename(os.path.dirname(f))
        if other != cc and not os.path.exists(os.path.join(B.WORK, "src", other + ".gpkg")):
            continue
        for k, name, g in simple(other):
            e = g.GetEnvelope()
            if k == code or k.endswith("-rest") or e[0] > mine[1] + 0.05 or e[1] < mine[0] - 0.05 or e[2] > mine[3] + 0.05 or e[3] < mine[2] - 0.05:
                continue
            # a corner alone (Utah and New Mexico) leaves a length of about the width of the strip
            along = geom.Boundary().Intersection(g.Buffer(0.02))
            if along is not None and along.Length() > 0.09:
                out.append([k, name, other])
    return sorted(out, key=lambda x: (x[2] != cc, x[1].lower()))


def square_km(geom):
    t = srs()
    a = osr.SpatialReference()
    a.ImportFromEPSG(6933)                       # equal area
    g = geom.Clone()
    g.Transform(osr.CoordinateTransformation(t, a))
    return g.GetArea() / 1e6


# ---------- the map ----------

SHADES = ((0, (222, 229, 205)), (0.18, (236, 232, 205)), (0.4, (232, 214, 178)), (0.65, (212, 183, 146)), (0.85, (190, 156, 126)), (1, (240, 234, 228)))
PAPER, INK, BROWN = (246, 241, 233), (58, 48, 40), (122, 74, 36)


def draw_map(code, geom, stats, capital, imperial):
    """site/img/map/<code>.jpg, 1200 x 630: the district's relief with contour lines, its capital, and its highest point."""
    W, H, SS = 1200, 630, 2
    w, e, s, n = geom.GetEnvelope()
    if e - w > 180:                              # across the 180th meridian: the larger side of it
        g = geom.Intersection(B.box_geom(0, -90, 180, 90)), geom.Intersection(B.box_geom(-180, -90, 0, 90))
        geom = max(g, key=lambda x: x.GetArea())
        w, e, s, n = geom.GetEnvelope()
    X = lambda lon: (lon + 180) / 360
    Y = lambda lat: (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2
    x0, x1, y0, y1 = X(w), X(e), Y(min(n, 85)), Y(max(s, -85))
    scale = min(W * 0.93 / (x1 - x0), H * 0.91 / (y1 - y0))            # pixels of the map per world
    ox, oy = (x0 + x1) / 2 - W / 2 / scale, (y0 + y1) / 2 - H / 2 / scale
    z = max(0, min(B.DEM, math.ceil(math.log2(scale * SS / B.PX) - 0.3)))
    full = B.PX << z
    # the tiles of the picture
    tx0, ty0 = int(max(0, ox) * full) // B.PX, int(max(0, oy) * full) // B.PX
    tx1 = int(min(1 - 1e-9, ox + W / scale) * full) // B.PX
    ty1 = int(min(1 - 1e-9, oy + H / scale) * full) // B.PX
    region = cache("tmp", code + ".map.geojson")
    a, b = B.tile_box(z, tx0, ty0), B.tile_box(z, tx1, ty1)
    eps = 1e-6
    B.write_geojson(B.box_geom(a[0] + eps, b[1] + eps, b[2] - eps, a[3] - eps), region)
    src = cache("tmp", code + ".map.pmtiles")
    subprocess.run(["pmtiles", "extract", B.PLANET, src, "--region=" + region, "--minzoom=%d" % z, "--maxzoom=%d" % z], check=True, capture_output=True)
    pm = B.PMTiles(src)
    big = np.zeros(((ty1 - ty0 + 1) * B.PX, (tx1 - tx0 + 1) * B.PX), np.float32)
    for ty in range(ty0, ty1 + 1):
        for tx in range(tx0, tx1 + 1):
            d = pm.get(z, tx, ty)
            if d:
                big[(ty - ty0) * B.PX:(ty - ty0 + 1) * B.PX, (tx - tx0) * B.PX:(tx - tx0 + 1) * B.PX] = tile_heights(d)
    pm.f.close()
    os.remove(src), os.remove(region)
    left, top = (ox * full - tx0 * B.PX), (oy * full - ty0 * B.PX)
    k = full / scale
    ele = np.asarray(Image.fromarray(big).transform((W * SS, H * SS), Image.Transform.AFFINE, (k / SS, 0, left, 0, k / SS, top), Image.Resampling.BILINEAR))
    # the outline, as a mask and as a line
    mask = Image.new("L", (W * SS, H * SS), 0)
    draw = ImageDraw.Draw(mask)
    rings = []

    def walk(g):
        if g.GetGeometryName() == "POLYGON":
            for i in range(g.GetGeometryCount()):
                pts = [((X(p[0]) - ox) * scale * SS, (Y(max(-85, min(85, p[1]))) - oy) * scale * SS) for p in g.GetGeometryRef(i).GetPoints()]
                if len(pts) > 2:
                    draw.polygon(pts, fill=255 if i == 0 else 0)
                    rings.append(pts)
        else:
            for i in range(g.GetGeometryCount()):
                walk(g.GetGeometryRef(i))
    walk(geom)
    m = np.asarray(mask) > 127
    lo, hi = stats["low"][0], stats["high"][0]
    t = np.clip((ele - lo) / max(hi - lo, 1), 0, 1) ** 0.75
    rgb = np.stack([np.interp(t, [x[0] for x in SHADES], [x[1][i] for x in SHADES]) for i in range(3)], -1)
    # shade from the northwest, stronger where the land is flat so that it still shows
    ground = 40075016.7 * math.cos(math.radians((s + n) / 2)) / (scale * SS)
    gy, gx = np.gradient(ele, ground)
    ex = min(12, max(1.5, 0.16 / max(1e-4, float(np.percentile(np.hypot(gx, gy)[m], 90))) if m.any() else 2))
    nx, ny = -gx * ex, -gy * ex
    shade = (-0.5 * nx - 0.5 * ny + 0.7071) / np.sqrt(nx * nx + ny * ny + 1)
    rgb = rgb * np.clip(0.52 + 0.68 * shade, 0.45, 1.12)[..., None]
    # contour lines: about a dozen between the lowest and the highest
    unit = B.FT if imperial else 1
    want = (hi - lo) / unit / 12
    step = min((v for v in (10, 20, 50, 100, 200, 250, 500, 1000, 2000)), key=lambda v: abs(math.log(v / max(want, 1))))
    c = np.floor(ele / unit / step)
    line = np.zeros(c.shape, bool)
    line[:, 1:] |= c[:, 1:] != c[:, :-1]
    line[1:] |= c[1:] != c[:-1]
    rgb[line] = rgb[line] * 0.45 + np.array(BROWN) * 0.55
    rgb = np.where(m[..., None], rgb, rgb * 0.16 + np.array(PAPER) * 0.84)
    im = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8))
    draw = ImageDraw.Draw(im)
    for r in rings:
        draw.line(r + r[:1], fill=INK, width=3)
    # a dot for each place, its name beside the district, and an arrow from the name to the dot
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20 * SS)
    small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14 * SS)
    note = "contournado.com · lines every %s %s" % (format(step, ","), "ft" if imperial else "m")
    draw.text((W * SS - 14 * SS, H * SS - 12 * SS), note, font=small, fill=INK, anchor="rs", stroke_width=2 * SS, stroke_fill=PAPER)
    covered = np.pad(m.astype(np.int32).cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    places = [(capital[0], capital[1])] if capital else []
    if stats.get("high_name"):
        places.append((stats["high_name"], stats["high"][1:]))
    dots = [((X(at[0]) - ox) * scale * SS, (Y(at[1]) - oy) * scale * SS) for _, at in places]
    taken = [(W * SS - 30 * SS - draw.textlength(note, font=small), H * SS - 40 * SS, W * SS, H * SS)]
    arrows = []

    def crosses(a, b):
        side = lambda p, q, r: (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
        return side(*a, b[0]) * side(*a, b[1]) < 0 and side(*b, a[0]) * side(*b, a[1]) < 0

    for (text, _), (x, y) in zip(places, dots):
        tw, th, gap = draw.textlength(text, font=font), 26 * SS, 14 * SS
        best = None
        for ly in range(12 * SS, int(H * SS - th - 12 * SS), 14 * SS):
            for lx in range(14 * SS, int(W * SS - tw - 14 * SS), 14 * SS):
                box = (lx - gap, ly - gap, lx + tw + gap, ly + th + gap)
                if any(box[0] < o[2] and o[0] < box[2] and box[1] < o[3] and o[1] < box[3] for o in taken):
                    continue
                if any(box[0] < dx < box[2] and box[1] < dy < box[3] for dx, dy in dots):
                    continue
                a0, b0, a1, b1 = (int(max(0, v)) for v in box)
                a1, b1 = min(a1, W * SS), min(b1, H * SS)
                over = (covered[b1, a1] - covered[b0, a1] - covered[b1, a0] + covered[b0, a0]) / ((a1 - a0) * (b1 - b0))
                start = (lx - 8 * SS if x < lx else lx + tw + 8 * SS if x > lx + tw else x, ly + th / 2 if x < lx or x > lx + tw else ly + th + 4 * SS if y > ly else ly - 4 * SS)
                far = math.hypot(start[0] - x, start[1] - y)
                if far < 45 * SS or any(crosses((start, (x, y)), o) for o in arrows):
                    continue
                cost = far + 1.5 * abs(start[1] - y) + over * 3000 * SS
                if best is None or cost < best[0]:
                    best = (cost, lx, ly, start, box)
        if best:
            _, lx, ly, start, box = best
            taken.append(box)
            arrows.append((start, (x, y)))
            far = math.hypot(x - start[0], y - start[1])
            ux, uy = (x - start[0]) / far, (y - start[1]) / far
            tip = (x - ux * 11 * SS, y - uy * 11 * SS)
            back = (tip[0] - ux * 13 * SS, tip[1] - uy * 13 * SS)
            head = [tip, (back[0] - uy * 5.5 * SS, back[1] + ux * 5.5 * SS), (back[0] + uy * 5.5 * SS, back[1] - ux * 5.5 * SS)]
            draw.line([start, back], fill=PAPER, width=5 * SS)
            draw.polygon(head, fill=INK, outline=PAPER, width=SS)
            draw.line([start, back], fill=INK, width=2 * SS)
            draw.text((lx, ly), text, font=font, fill=INK, stroke_width=2 * SS, stroke_fill=PAPER)
        r = 5.5 * SS
        draw.ellipse((x - r - 2 * SS, y - r - 2 * SS, x + r + 2 * SS, y + r + 2 * SS), fill=PAPER)
        draw.ellipse((x - r, y - r, x + r, y + r), fill=INK)
    out = os.path.join(B.ROOT, "site", "img", "map", code + ".jpg")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    im.resize((W, H), Image.Resampling.LANCZOS).save(out, quality=82, optimize=True, progressive=True)


# ---------- everything together ----------

def lowest(parts, km2, named):
    """The height of the lowest ground: the first height with some ground at it or under it. A hole in the source (a lake
    has a patch of 0.06 km2 at 0 m) is lower still, so a quarter of a square kilometer is asked for, or more or less
    when that agrees with a named lowest point."""
    bins = {}
    for t in parts:
        for k, v in t["low"]:
            bins[k] = bins.get(k, 0) + v
    out = []
    for need in (0.25, 0.02, 2):
        have = 0
        for k in sorted(bins):
            have += bins[k]
            if have >= min(need, km2 / 1000):
                out.append(k / 2)
                break
    return next((v for v in out if any(agrees(x[1], v) for x in named)), out[0])


def agrees(named, measured):
    return named is not None and abs(named - measured) <= AGREE + 0.015 * abs(measured)


def area(cc, only):
    c = B.country(cc)
    codes = codes_of(cc, only)
    wiki = wikidata(cc)
    subs = subdivisions(cc, c, {k: g for k, _, g in simple(cc)})
    left = []
    for code in codes:
        geom, name = B.outline(code)
        pieces = B.pieces(code, geom, name)
        parts = [p for p, _, _ in pieces]
        empty = load(os.path.join(B.WORK, "empty.json")) or []
        t = [load(cache("part", p + ".json")) for p in parts if p not in empty]
        osm = load(cache("ways", code + ".json"))
        if not t or None in t:
            left.append(code)
            continue
        o = match(cc, code, name, geom, wiki) or {}
        f = {"code": code, "name": name}
        if o:
            f["wikidata"] = o["item"]
        caps = [(k, p) for k, p in o.get("capitals", {}).items() if inside(p, geom, 0.03)]
        if caps and len(caps) == len(o["capitals"]):
            f["capital"] = [k for k, _ in caps]
        km2 = square_km(geom)
        if cc == "us":
            ds = ogr.Open(os.path.join(B.WORK, "src", "us.gpkg"))
            lyr = ds.GetLayer("areas")
            lyr.SetAttributeFilter("STUSPS = '%s'" % code[3:].upper())
            r = lyr.GetNextFeature()
            f["land_km2"], f["water_km2"] = round(r.GetField("ALAND") / 1e6, 1), round(r.GetField("AWATER") / 1e6, 1)
            km2 = f["land_km2"]
        f["area_km2"] = round(km2, 1)
        pops = sorted(o.get("pops", ()))
        if pops and pops[-1][1] > 0:
            f["population"], f["population_year"] = pops[-1][1], pops[-1][0][:4]
            f["density_km2"] = round(pops[-1][1] / km2, 2)
        if subs.get(code):
            f["subdivisions"] = subs[code]
        hi = max(x["high"] for x in t)
        lo = [lowest(t, km2, o.get("low", ()))]
        f["mean_m"] = round(sum(x["sum"] for x in t) / sum(x["weight"] for x in t), 1)
        # the peaks inside the district, by measured height; one named twice is kept once
        peaks, seen = [], set()
        for p in sorted((p for x in t for p in x["peaks"]), key=lambda p: -p[0]):
            if p[3].lower() not in seen and p[0] <= hi[0] + AGREE:
                seen.add(p[3].lower())
                peaks.append({"name": p[3], "m": p[0], "at": [round(p[1], 5), round(p[2], 5)]})
        for key, v in (("high", hi), ("low", lo)):
            named = [x for x in o.get(key, ()) if agrees(x[1], v[0]) or (key == "low" and x[1] in (None, 0) and -25 < v[0] < 5 and re.search(r"Ocean|Sea|Gulf|Bay|Sound|Channel|Strait", x[0]))]
            d = {"m": round(v[0], 1)}
            if v[1:]:
                d["at"] = v[1:]
            named.sort(key=lambda x: abs((x[1] or 0) - v[0]))
            if len({x[0] for x in named}) == 1:
                d["name"] = named[0][0]
                d["m"] = named[0][1] if named[0][1] is not None else 0
                d["from"] = "wikidata"
            elif key == "high" and peaks and peaks[0]["m"] >= v[0] - 3 and math.hypot((peaks[0]["at"][0] - v[1]) * math.cos(math.radians(v[2])), peaks[0]["at"][1] - v[2]) < 0.01:
                d["name"] = peaks[0]["name"]
            f[key] = d
        if osm:
            f["km"], f["osm_date"], f["named_peaks"] = osm["km"], osm["date"], len({p[2].lower() for p in osm["peaks"]})
        f["peaks"] = peaks[:10]
        w, e, s, n = geom.GetEnvelope()
        mid = (s + n) / 2
        if e - w < 180:
            f["extent_km"] = [round((n - s) * 111.2, 1), round((e - w) * 111.32 * math.cos(math.radians(mid)), 1)]
        f["bounds"] = [round(v, 4) for v in (w, s, e, n)]
        f["neighbors"] = neighbors(cc, code, geom.Simplify(0.005).Buffer(0))
        draw_map(code, geom, {"high": hi, "low": lo, "high_name": f["high"].get("name")}, caps[0] if "capital" in f else None, not c.get("interval_m") and cc == "us")
        sample(cc, c, code, geom, pieces, f, caps[0] if "capital" in f else None)
        save(os.path.join(B.COUNTRIES, cc, "facts", code + ".json"), f, indent=1)
        B.say("area", code, name)
    if left:
        B.say("not measured yet:", ", ".join(left))


def sample(cc, c, code, geom, parts, f, capital):
    """site/data/<code>.pmtiles: the released contour tiles of a small place, for the live map: around the highest point,
    or, when that is on the border, the highest named peak or the capital that is not."""
    spots = [(f["high"].get("name"), f["high"]["at"])] + [(p["name"], p["at"]) for p in f["peaks"]] + ([capital] if capital else [])
    clear = [x for x in spots if geom.Contains(B.box_geom(x[1][0] - 0.06, x[1][1] - 0.045, x[1][0] + 0.06, x[1][1] + 0.045))]
    name, (lon, lat) = (clear or spots)[0]
    pt = ogr.Geometry(ogr.wkbPoint)
    pt.AddPoint_2D(lon, lat)
    part = min(parts, key=lambda p: p[2].Distance(pt))[0]
    dx = 0.045 / math.cos(math.radians(lat))
    out = os.path.join(B.ROOT, "site", "data", code + ".pmtiles")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(["pmtiles", "extract", RELEASE % (c["release"], part + "-contours.pmtiles"), out, "--minzoom=11", "--maxzoom=14",
                    "--bbox=%f,%f,%f,%f" % (lon - dx, lat - 0.045, lon + dx, lat + 0.045)], check=True, capture_output=True)
    f["sample"] = {"name": name, "at": [round(lon, 5), round(lat, 5)]}


def main():
    what, a = sys.argv[1], sys.argv[2:]
    only = set(a[1].split(",")) if len(a) > 1 and what != "terrain" else None
    if what == "ways":
        ways(a[0], only)
    elif what == "terrain":
        for p in a:
            terrain(p)
    elif what == "area":
        area(a[0], only)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
