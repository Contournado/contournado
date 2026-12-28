#!/usr/bin/env python3
"""The statistics on a district's web page, and its map. Inside the tools image (docker/Dockerfile):

    facts.py ways us [vt,nh]     roads, trails, tracks, streams, railways, and named peaks, from OpenStreetMap
    facts.py terrain us-vt ...   highest, lowest, and mean elevation of a part, and its highest places, from the
                                 elevation file of the part (out/<part>/ or its release)
    facts.py area us [vt,nh]     everything together: country/<cc>/facts/<code>.json and site/img/map/<code>.jpg
    facts.py auto [fr,de]        all three, for every district that is released whole and has no facts yet

"ways" and "terrain" leave their results in work/facts/; "area" needs both, and gets the rest itself:
  Wikidata (CC0)             capital, population, and the names and heights of the highest and lowest points
  geoBoundaries, or the "subdivisions" of country.json    the subdivisions
  the district's outline     area, extent, and neighbors

What is taken from Wikidata is checked against the map: a capital must lie in the district, and the highest and the
lowest point must agree with the measured elevation; what does not agree is left out.
"""
import csv, glob, html, io, json, math, os, re, subprocess, sys, time, unicodedata, urllib.parse, zipfile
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


def release_of(part):
    """The release a part's files are in: its record names it when it is not the country's first."""
    try:
        got = json.load(open(os.path.join(B.ROOT, "country", part.split("-")[0], "released", part + ".json"))).get("release")
    except FileNotFoundError:
        got = None
    return got or B.country(part)["release"]


WAYS = ("roads", "trails", "tracks", "streams", "rail")
TOPS = 6000                # of the highest squares of a part, how many are kept to find the summits in
AGREE = 15                 # meters a height may differ from the measured one, and 1.5% more


def cache(*p):
    p = os.path.join(FACTS, *p)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    return p


def load(path):
    return json.load(open(path)) if os.path.exists(path) else None


def save(path, d, **kw):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + ".part-" + os.uname().nodename, "w", encoding="utf-8") as fh:
        json.dump(d, fh, ensure_ascii=False, **kw)
    os.replace(path + ".part-" + os.uname().nodename, path)


def no_line():
    """The parts without a contour line, which are not released (tools/build_all.py)."""
    p = os.path.join(B.WORK, "empty.txt")
    return set(open(p).read().split()) if os.path.exists(p) else set()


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
    path, x, y, wkb = args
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
    if not inside.any():
        return None
    # a pixel standing alone more than 30 m over or under all its neighbors is an error in the source, not ground
    p = np.pad(a, 1, mode="edge")
    around = np.stack([p[1 + dy:n + 1 + dy, 1 + dx:n + 1 + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dx or dy])
    good = inside & (a < around.max(0) + 30) & (a > around.min(0) - 30)
    if not good.any():
        return None
    hi = np.where(good, a, -1e9)
    # how much ground there is at each half meter, from the lowest up: the lowest ground is read from it, see lowest()
    km2 = (40075.0167 * math.cos(math.radians((s + nn) / 2)) / (1 << B.DEM) / n) ** 2
    v, count = np.unique(np.floor(a[good] * 2).astype(np.int32), return_counts=True)
    enough = int(np.searchsorted(np.cumsum(count) * km2, 3)) + 1
    low = [[int(k), round(float(c) * km2, 5)] for k, c in zip(v[:enough], count[:enough])]
    # the highest place in each square of 16 x 16 pixels (about 200 m)
    q = n // 16
    sq = hi[:q * 16, :q * 16].reshape(q, 16, q, 16).transpose(0, 2, 1, 3).reshape(q * q, 256)
    k = sq.argmax(1)
    r, c = np.arange(q * q) // q * 16 + k // 16, np.arange(q * q) % q * 16 + k % 16
    tops = np.stack([sq.max(1), w + (c + 0.5) * (e - w) / n, nn + (r + 0.5) * (s - nn) / n], 1)
    tops = tops[tops[:, 0] > -1e8]
    area = math.cos(math.radians((s + nn) / 2)) ** 2
    return ([round(float(hi.max()), 2)] + at(int(hi.argmax())), low,
            float(a[good].sum(dtype=np.float64)) * area, int(good.sum()) * area, tops)


def terrain(part):
    """Of one part, from its elevation file: work/facts/part/<part>.json."""
    done = cache("part", part + ".json")
    if os.path.exists(done):
        return
    t0 = time.time()
    code = "-".join(part.split("-")[:2])
    name = part + "-elevation.pmtiles"
    path, got = os.path.join(B.OUT, part, name), None
    kept = cache("elevation", name)                      # left here by tools/ship.py
    if os.path.exists(kept):
        path = got = kept
    if not os.path.exists(path):
        path = got = cache("tmp", name)
        subprocess.run(["curl", "-sfL", "--retry", "5", "-A", "map-tools/1.0", "-o", path, RELEASE % (release_of(part), name)], check=True)
    geom = dict((p, g) for p, _, g in B.pieces(code, *B.outline(code)))[part]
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
            jobs.append((path, x, y, bytes(g.ExportToWkb()) if g is not None else None))
            return
        for d in range(4):
            down(g, z + 1, 2 * x + d % 2, 2 * y + d // 2)
    for x, y in sorted(B.tiles_touching(geom, 6)):
        down(geom, 6, x, y)
    hi, low, total, area, tops = [-1e9], {}, 0, 0, np.zeros((0, 3))
    with ProcessPoolExecutor(B.WORKERS) as pool:
        for r in pool.map(tile_stats, jobs, chunksize=16):
            if r is None:
                continue
            hi, total, area = max(hi, r[0]), total + r[2], area + r[3]
            for k, km2 in r[1]:
                low[k] = low.get(k, 0) + km2
            tops = np.concatenate([tops, r[4]])
            if len(tops) > 60000:
                tops = tops[np.argsort(-tops[:, 0], kind="stable")[:TOPS]]
    tops = tops[np.argsort(-tops[:, 0], kind="stable")[:TOPS]]
    save(done, {"high": hi, "low": sorted([k, round(v, 5)] for k, v in low.items())[:4000], "sum": total, "weight": area,
                "tops": [[round(float(h), 1), round(float(a), 5), round(float(b), 5)] for h, a, b in tops]})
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


# Cyrillic and Greek letters as each country writes them in Latin ones on its signs and maps, for the names of peaks
CYRILLIC = dict(zip("абвгдежзийклмнопрстуфхцчшщъыьэюя", "a b v g d e zh z i y k l m n o p r s t u f kh ts ch sh shch - y - e yu ya".replace("-", "").split(" ")))
CYRILLIC.update({"ё": "yo", "і": "i", "ї": "i", "є": "ie", "ґ": "g", "ў": "w", "ђ": "đ", "ј": "j", "љ": "lj", "њ": "nj", "ћ": "ć", "џ": "dž", "ѓ": "gj", "ќ": "kj", "ѕ": "dz", "ѝ": "i"})
SERBIAN = {"ж": "ž", "ч": "č", "ш": "š", "ц": "c", "х": "h", "й": "j"}
LETTERS = {"bg": {"х": "h", "щ": "sht", "ъ": "a", "ь": "y"}, "rs": SERBIAN, "me": SERBIAN, "ba": SERBIAN, "xk": SERBIAN, "mk": {**SERBIAN, "ж": "zh", "ч": "ch", "ш": "sh"},
           "ua": {"г": "h", "и": "y"}, "by": {"г": "h", "ў": "w"}}
GREEK = dict(zip("αβγδεζηθικλμνξοπρσςτυφχψω", "a v g d e z i th i k l m n x o p r s s t y f ch ps o".split()))
GREEK_PAIRS = (("γγ", "ng"), ("γκ", "gk"), ("ου", "ou"), ("μπ", "b"), ("αυ", "av"), ("ευ", "ev"))


def latin(name, cc):
    """The name of a peak as it goes on a page: in Latin letters, without a number or a height that was put into it, or None."""
    name = next((x for x in (x.strip() for x in name.split(";")) if x and not re.fullmatch(r"[A-Z]{0,4}[ -]?[\d.,]+ ?m?", x)), "")
    name = re.sub(r"\s*\(\s*[\d.,]+\s*(m|м)?\.?\s*\)", "", name).strip()
    # "Highest Point in Saskatchewan" is not a name, in Belarusian and Russian neither
    if not name or re.search(r"highest (point|peak)|high ?point$|найвышэйш|высшая точка|найвища точка", name, re.I):
        return None
    if re.search(r"[\u0370-\u03ff\u1f00-\u1fff]", name):
        low = "".join(c for c in unicodedata.normalize("NFD", name) if unicodedata.category(c) != "Mn")
        low = re.sub(r"(?i)(?<=\w)μπ", "mp", low)       # "b" only at the start of a word: Olympos
        for a, b in GREEK_PAIRS:
            low = low.replace(a, b).replace(a.capitalize(), b.capitalize())
        table, name = GREEK, low
    elif re.search(r"[\u0400-\u04ff]", name):
        table = {**CYRILLIC, **LETTERS.get(cc, {})}
    else:
        return name
    out = []
    for i, c in enumerate(name):
        t = table.get(c.lower())
        if t is None:
            out.append(c)
        elif c == c.lower():
            out.append(t)
        else:                                        # a capital, or all of a word in capitals
            out.append(t.upper() if i + 1 < len(name) and name[i + 1].isupper() else t[:1].upper() + t[1:])
    return "".join(out)


def inside(p, geom, pad=0.0):
    if not p:
        return False
    g = ogr.Geometry(ogr.wkbPoint)
    g.AddPoint_2D(*p)
    return geom.Distance(g) <= pad


# points that the measuring gets wrong. A summit on a border is a little outside both outlines: Mount Caubvick and Mont
# D'Iberville are one summit, the highest point of two provinces (Canada Year Book 1990, table 1.2; the height is
# OpenStreetMap's, the year book's is older). What is measured lower than the sea in Ontario is the bed of a lake, and
# in Quebec a mine.
FIXED = {"ca-nl": {"high": {"m": 1652, "at": [-63.71275, 58.88728], "name": "Mount Caubvick", "from": "yearbook"}, "low": {"m": 0, "name": "Atlantic Ocean", "from": "outline"}},
         "ca-qc": {"high": {"m": 1652, "at": [-63.71275, 58.88728], "name": "Mont D'Iberville", "from": "yearbook"}, "low": {"m": 0, "name": "Gulf of Saint Lawrence", "from": "outline"}},
         "ca-on": {"low": {"m": 0, "name": "Hudson Bay", "from": "outline"}},
         "ca-sk": {"high": {"name": "Cypress Hills", "from": "yearbook"}}}

# districts whose folder does not go by the ISO code
ISO = {"be-brusselshoofdstedelijk": "BE-BRU", "be-vlaamsgewest": "BE-VLG", "be-wallonnegewest": "BE-WAL"}


def match(cc, code, name, geom, wiki):
    """The Wikidata item of a district: by its ISO code, or by its name, and lying where the district is."""
    short = code.split("-", 1)[1]
    if short == "all":
        return wiki.get(cc.upper())
    if short == "rest":
        return None
    env = geom.GetEnvelope()
    near = 0.1 + 0.3 * max(env[1] - env[0], env[3] - env[2])
    o = wiki.get(ISO.get(code, code.upper()))
    if o and code in ISO:
        return o
    if o and (plain(o["name"]) == plain(name) or cc in ("us", "ca")) and (o["at"] is None or inside(o["at"], geom, near)):
        return o
    if o and o["at"] and inside(o["at"], geom):      # its code and its place agree: the name is in another language (Tyrol, Tirol)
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
    kind = "subdivisions" if not kind or kind.lower() in ("unknown", "nan") else {"Divisions": "economic regions"}.get(kind, kind).lower() if cc == "ca" else kind
    for f in ds.GetLayer(0):
        name, g = f.GetField("shapeName"), f.GetGeometryRef()
        if not name or g is None:
            continue
        if cc == "ca":                           # two languages in one name, and one name cut off
            name = re.sub(r"Madelei$", "Madeleine", name.split(" / ")[0].replace("--", "–"))
        p = (g if g.IsValid() else g.MakeValid()).PointOnSurface()
        for code, geom in geoms.items():
            if geom.Intersects(p):
                out.setdefault(code, []).append(name)
                break
    # one subdivision is the district itself again
    return {k: [[kind, sorted(set(v), key=str.lower)]] for k, v in out.items() if len(set(v)) > 1}


def town(name):
    """A Census Bureau name without its kind: "Victory town" is Victory."""
    name = re.sub(r" \(balance\)$", "", name)
    if name.startswith(("Louisville/Jefferson", "Nashville-Davidson")):       # one government for the city and its county
        return re.split(r"[/-]", name)[0]
    return re.sub(r" (city and borough|unified government|consolidated government|metropolitan government|metro government|urban county|charter township|city|town|village|borough|township|municipality|plantation|corporation|comunidad|zona urbana)$", "", name)


# the states whose towns or townships are municipalities (elsewhere a township is a part of a county)
TOWN_STATES = {"CT", "ME", "MA", "MI", "MN", "NH", "NJ", "NY", "PA", "RI", "VT", "WI"}
# Statistics Canada's kinds of census subdivision that are not municipalities: reserves, treaty and Cree and Naskapi lands,
# self-government lands, land without a municipality, and districts of a province; and New Brunswick's parishes
NOT_TOWNS = {"IRI", "S-É", "SÉ", "SG", "TL", "TC", "TK", "TI", "VC", "VK", "TAL", "TWL", "NL", "IGD", "NO", "SNO", "SC", "RDA", "SET", "FD", "P",
             "ID", "SA", "CN", "GR"}


STATCAN = "https://geo.statcan.gc.ca/geo_wa/rest/services/2021/Cartographic_boundary_files/MapServer/9/query"
SGC = {"10": "nl", "11": "pe", "12": "ns", "13": "nb", "24": "qc", "35": "on", "46": "mb", "47": "sk", "48": "ab", "59": "bc", "60": "yt", "61": "nt", "62": "nu"}


def municipalities(cc):
    """{code: {"population", "year", "towns": [(people, name, [lon, lat])]}}, from the national statistics office; towns
    from the smallest, none empty. Only for countries whose office lists every municipality."""
    path = cache("towns", cc + ".json")
    out = load(path)
    if out is not None:
        return out
    out = {}
    if cc == "us":
        census = "https://www2.census.gov/"
        year = 2025
        est = B.fetch(census + "programs-surveys/popest/datasets/2020-%d/cities/totals/sub-est%d.csv" % (year, year), cache("census", "sub-est.csv"))
        where, usps = {}, {}
        for k in ("place", "cousubs"):
            z = zipfile.ZipFile(B.fetch(census + "geo/docs/maps-data/data/gazetteer/%d_Gazetteer/%d_Gaz_%s_national.zip" % (year, year, k), cache("census", k + ".zip")))
            for r in csv.DictReader(io.TextIOWrapper(z.open(z.namelist()[0]), "utf-8-sig"), delimiter="|"):
                r = {a.strip(): (b or "").strip() for a, b in r.items() if a}
                where[r["GEOID"]] = [float(r["INTPTLONG"]), float(r["INTPTLAT"])]
                usps[r["GEOID"][:2]] = r["USPS"]
        for r in csv.DictReader(open(est, encoding="latin-1")):
            st = usps[r["STATE"]]
            o = out.setdefault("us-" + st.lower(), {"year": year, "towns": []})
            n = int(r["POPESTIMATE%d" % year])
            if r["SUMLEV"] == "040":
                o["population"] = n
            # "F" is a city that is one with its county, without the towns inside it that govern themselves (Indianapolis)
            active = r["FUNCSTAT"] == "A" or r["FUNCSTAT"] == "F" and r["SUMLEV"] == "162" and "(balance)" in r["NAME"] and st not in TOWN_STATES
            if not active or n < 1 or not (r["SUMLEV"] == "162" or r["SUMLEV"] == "061" and st in TOWN_STATES):
                continue
            at = where.get(r["STATE"] + r["PLACE"] if r["SUMLEV"] == "162" else r["STATE"] + r["COUNTY"] + r["COUSUB"])
            if at:
                o["towns"].append((n, town(r["NAME"]), at))
    elif cc == "ca":
        z = zipfile.ZipFile(B.fetch("https://www150.statcan.gc.ca/n1/tbl/csv/98100002-eng.zip", cache("statcan", "pop.zip")))
        people = {}
        for r in csv.DictReader(io.TextIOWrapper(z.open("98100002.csv"), "utf-8-sig")):
            v = next(v for k, v in r.items() if "Population, 2021" in k)
            people[r["DGUID"]] = int(v) if v.isdigit() else 0
        def ask(where, **more):
            q = urllib.parse.urlencode({"where": where, "outFields": "DGUID,CSDNAME,CSDTYPE", "returnGeometry": "false", "f": "geojson", **more})
            r = subprocess.run(["curl", "-sfG", "-m", "60", "--retry", "3", "-A", "map-tools/1.0", STATCAN, "--data", q], capture_output=True, check=True)
            return json.loads(r.stdout)["features"]

        for pr, short in SGC.items():
            o = out["ca-" + short] = {"year": 2021, "towns": [], "population": people.get("2021A0002" + pr, 0)}
            rows = sorted((people.get(f["properties"]["DGUID"], 0), f["properties"]["CSDNAME"], f["properties"]["DGUID"])
                          for f in ask("PRUID='%s'" % pr) if f["properties"]["CSDTYPE"] not in NOT_TOWNS)
            rows = [r for r in rows if r[0] > 0]
            for k, (n, name, uid) in enumerate(rows):
                at = None
                if k in (0, len(rows) - 1):                 # only these two go on the map
                    g = ogr.CreateGeometryFromJson(json.dumps(ask("DGUID='%s'" % uid, returnGeometry="true", outSR=4326, maxAllowableOffset=0.002)[0]["geometry"]))
                    c = (g if g.IsValid() else g.MakeValid()).PointOnSurface()
                    at = [round(c.GetX(), 5), round(c.GetY(), 5)]
                o["towns"].append((n, name, at))
            o["partly"] = short == "ns"                     # its county municipalities are listed in pieces ("SC")
    for o in out.values():
        o["towns"].sort(key=lambda t: (t[0], t[1]))
    save(path, out)
    return out


# names on the USGS list that are written out here, or that the Board on Geographic Names has changed since
NAMES = {"Mount Frissel on south slope at State line": "Mount Frissell, south slope", "On Ebright Road at Delaware-Pennsylvania State line": "Ebright Azimuth",
         "Tenleytown at Reno Reservoir": "Reno Reservoir, Tenleytown", "Pu'u Wēkiu, Mauna Kea": "Mauna Kea", "Harney Peak": "Black Elk Peak",
         "Clingmans Dome": "Kuwohi"}


def usgs():
    """{state: ((name, meters) of the highest point, of the lowest)}, from the U.S. Geological Survey's list."""
    page = open(B.fetch("https://www.usgs.gov/educational-resources/highest-and-lowest-elevations", cache("usgs", "list.html")), encoding="utf-8", errors="replace").read()
    out = {}
    for row in re.findall(r"<tr.*?</tr>", page, re.S):
        c = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<sup>.*?</sup>|<[^>]+>", "", x, flags=re.S))).strip() for x in re.findall(r"<t[dh].*?</t[dh]>", row, re.S)]
        if len(c) == 7 and re.match(r"[\d,]+$", c[3]):
            feet = lambda v: 0 if v.lower() == "sea level" else int(v.replace(",", ""))
            out[c[0]] = tuple((NAMES.get(n, n), round(feet(v) * B.FT, 2)) for n, v in ((c[1], c[3]), (c[4], c[6])))
    return out


def coarse(g):
    """An outline simplified for finding neighbors: its 400 largest pieces (Nunavut has 62,542 islands)."""
    ps = [g.GetGeometryRef(i) for i in range(g.GetGeometryCount())] if g.GetGeometryName() in ("MULTIPOLYGON", "GEOMETRYCOLLECTION") else [g]
    ps = sorted((p for p in ps if p.GetGeometryName() == "POLYGON"), key=lambda p: -p.GetArea())[:400]
    m = ogr.Geometry(ogr.wkbMultiPolygon)
    for p in ps:
        q = p.Simplify(0.005)
        q = q.Buffer(0) if q is not None and not q.IsEmpty() else p
        q = p if q.IsEmpty() else q              # an islet that simplifying leaves nothing of stays as it is
        for x in ([q.GetGeometryRef(i) for i in range(q.GetGeometryCount())] if q.GetGeometryName() == "MULTIPOLYGON" else [q]):
            m.AddGeometry(x)
    u = m.UnionCascaded()
    return g.Clone() if u is None or u.IsEmpty() else u


def simple(cc):
    """The simplified outlines of a country: [(code, name, geometry)], kept as a file."""
    path = cache("simple", cc + ".json")
    d = load(path)
    if d is None:
        c, d = B.country(cc), []
        o = c["outline"]
        ds = ogr.Open(os.path.join(B.WORK, "src", cc + ".gpkg"))
        have = {f.GetField(o["code_field"]): f for f in ds.GetLayer("areas")}
        for code in codes_of(cc, None):
            short = code.split("-", 1)[1]
            f = have.get((o.get("codes") or {}).get(short, short.upper()))
            if f:
                d.append([code, (c.get("names") or {}).get(short) or f.GetField(o["name_field"]), coarse(f.GetGeometryRef()).ExportToWkt()])
        save(path, d)
    return [(a, b, ogr.CreateGeometryFromWkt(g)) for a, b, g in d]


def country_name(cc):
    return {"us": "United States"}.get(cc) or B.country(cc)["name"]


def neighbors(cc, code, geom):
    """[(code, name, country, geometry)]: districts, of any country, that share some length of border."""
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
                both = geom.Intersection(g)
                if both is not None and both.GetArea() > 0.5 * min(geom.GetArea(), g.GetArea()):
                    continue                         # the same land in another country's folder (Abkhazia is in Georgia's too)
                out.append((k, name, other, g))
    named = {}
    for x in sorted(out, key=lambda x: x[2] != cc):
        named.setdefault(x[1].lower(), x) if x[0].endswith("-all") else named.__setitem__(x[0], x)
    out = [x for x in named.values() if not (x[0].endswith("-all") and any(y[1].lower() == x[1].lower() and y is not x for y in named.values()))]
    return sorted(out, key=lambda x: (x[2] != cc, x[1].lower()))


def lands_nearby(cc, geom, near):
    """[(code, name, country, geometry)]: the small countries and territories that lie in the map of a district and do not
    border it (Saint Pierre and Miquelon, off Newfoundland), the nearest six."""
    w, e, s, n = geom.GetEnvelope()
    if e - w > 180:
        return []
    dx, dy = 0.06 * (e - w), 0.08 * (n - s)
    box, have, out = B.box_geom(w - dx, s - dy, e + dx, n + dy), {x[2] for x in near}, []
    for f in glob.glob(os.path.join(B.COUNTRIES, "*", "country.json")):
        other = os.path.basename(os.path.dirname(f))
        if other == cc or other in have or not os.path.exists(os.path.join(B.WORK, "src", other + ".gpkg")):
            continue
        for k, name, g in simple(other):
            if k.endswith("-all") and box.Contains(g) and not geom.Intersects(g):
                out.append((geom.Distance(g), (k, name, other, g)))
    return [x for _, x in sorted(out, key=lambda x: (x[0], x[1][0]))[:6]]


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


def draw_map(code, geom, hi, lo, places, imperial, near, known=()):
    """site/img/map/<code>.jpg, 1200 x 630: the district's relief with contour lines, places: [(what, name, (lon, lat))],
    and the names of its neighbors where they lie: [(name, country or None, geometry, whether it is a land by itself)]."""
    W, H, SS = 1200, 630, 2
    w, e, s, n = geom.GetEnvelope()
    wrap = e - w > 180                           # across the 180th meridian: the west side of it is drawn on, east of 180
    if wrap:
        w = geom.Intersection(B.box_geom(0, -90, 180, 90)).GetEnvelope()[0]
        e = geom.Intersection(B.box_geom(-180, -90, 0, 90)).GetEnvelope()[1] + 360
    X = lambda lon: (lon + (540 if wrap and lon < 0 else 180)) / 360
    Y = lambda lat: (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2
    x0, x1, y0, y1 = (w + 180) / 360, (e + 180) / 360, Y(min(n, 85)), Y(max(s, -85))
    scale = min(W * 0.82 / (x1 - x0), H * 0.8 / (y1 - y0))              # pixels of the map per world, with room for the neighbors
    ox, oy = (x0 + x1) / 2 - W / 2 / scale, (y0 + y1) / 2 - H / 2 / scale
    z = max(0, min(B.DEM, math.ceil(math.log2(scale * SS / B.PX) - 0.3)))
    full = B.PX << z
    # the tiles of the picture
    tx0, ty0 = int(max(0, ox) * full) // B.PX, int(max(0, oy) * full) // B.PX
    tx1 = int(min(2 if wrap else 1 - 1e-9, ox + W / scale) * full) // B.PX
    ty1 = int(min(1 - 1e-9, oy + H / scale) * full) // B.PX
    region = cache("tmp", code + ".map.geojson")
    a, b = B.tile_box(z, tx0, ty0), B.tile_box(z, tx1, ty1)
    eps = 1e-6
    boxes = ogr.Geometry(ogr.wkbMultiPolygon)
    for lo_, hi_, off in ((-180, 180, 0), (180, 540, 360)):
        l, r = max(a[0], lo_), min(b[2], hi_)
        if l < r:
            boxes.AddGeometry(B.box_geom(l - off + eps, b[1] + eps, r - off - eps, a[3] - eps))
    B.write_geojson(boxes, region)
    src = cache("tmp", code + ".map.pmtiles")
    subprocess.run(["pmtiles", "extract", B.PLANET, src, "--region=" + region, "--minzoom=%d" % z, "--maxzoom=%d" % z], check=True, capture_output=True)
    pm = B.PMTiles(src)
    big = np.zeros(((ty1 - ty0 + 1) * B.PX, (tx1 - tx0 + 1) * B.PX), np.float32)
    for ty in range(ty0, ty1 + 1):
        for tx in range(tx0, tx1 + 1):
            d = pm.get(z, tx % (1 << z), ty)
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
    pixel = lambda p: ((X(p[0]) - ox) * scale * SS, (Y(max(-85, min(85, p[1]))) - oy) * scale * SS)
    left_, right_ = ox * 360 - 180, (ox + W / scale) * 360 - 180
    frame = ogr.Geometry(ogr.wkbMultiPolygon)
    for l, r in ((max(left_, -180), min(right_, 180)), (-180, right_ - 360)):
        if l < r:
            frame.AddGeometry(B.box_geom(l, -85, r, 85))
    around = []                                  # the neighbors, each with a mask of where it is, at an eighth of the size
    for name, country, g, island in near:
        small_mask = Image.new("L", (W * SS // 8, H * SS // 8), 0)
        d = ImageDraw.Draw(small_mask)
        g = g.Intersection(frame)
        for q in ([g.GetGeometryRef(i) for i in range(g.GetGeometryCount())] if g is not None and g.GetGeometryName() != "POLYGON" else [g] if g is not None else []):
            if q.GetGeometryName() == "POLYGON":
                pts = [pixel(p) for p in q.GetGeometryRef(0).GetPoints()]
                draw.line(pts, fill=(178, 160, 142), width=2 * SS)
                d.polygon([(x / 8, y / 8) for x, y in pts], fill=1)
        around.append((name, country, island, np.asarray(small_mask).astype(np.int32)))
    for r in rings:
        draw.line(r + r[:1], fill=INK, width=3)
    # a dot for each place, its name beside the district, and an arrow from the name to the dot
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20 * SS)
    small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14 * SS)
    note = "contournado.com · lines every %s %s" % (format(step, ","), "ft" if imperial else "m")
    have = " ".join(what for what, _, _ in places)
    missing = [w for w in ("capital", "largest municipality", "smallest municipality") if w not in have and w not in known and "only" not in have]
    for i, w in enumerate(reversed(missing)):
        draw.text((14 * SS, H * SS - (12 + 20 * i) * SS), "%s: information not available" % (w[:1].upper() + w[1:]), font=small, fill=INK, anchor="ls", stroke_width=2 * SS, stroke_fill=PAPER)
    draw.text((W * SS - 14 * SS, H * SS - 12 * SS), note, font=small, fill=INK, anchor="rs", stroke_width=2 * SS, stroke_fill=PAPER)
    share = lambda c, a0, b0, a1, b1: (c[b1, a1] - c[b0, a1] - c[b1, a0] + c[b0, a0]) / max(1, (a1 - a0) * (b1 - b0))
    covered = np.pad(m.astype(np.int32).cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    # one place can be two things: Boston is a capital and the largest
    merged = []
    for what, name, at in places:
        same = next((q for q in merged if q[1] and plain(q[1]) == plain(name) and math.hypot(q[2][0] - at[0], q[2][1] - at[1]) < 1.5), None)       # Halifax is large, and its middle far from the city
        if same:
            same[0].append(what)
        else:
            merged.append(([what], name, at))
    places = [((name or "Highest point", " and ".join(what) if name else ""), at) for what, name, at in merged]
    dots = [((X(at[0]) - ox) * scale * SS, (Y(at[1]) - oy) * scale * SS) for _, at in places]
    taken = [(W * SS - 30 * SS - draw.textlength(note, font=small), H * SS - 40 * SS, W * SS, H * SS)] + ([(0, H * SS - (22 + 20 * len(missing)) * SS, 420 * SS, H * SS)] if missing else [])
    # the names of the neighbors, each over its own land
    soft = (128, 108, 90)
    eighth = np.pad(m[::8, ::8].astype(np.int32).cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    for name, country, island, mk in sorted(around, key=lambda a: a[3].sum()):
        if not mk.any():
            continue
        ys, xs = np.nonzero(mk)
        cx, cy = xs.mean() * 8, ys.mean() * 8
        c = np.pad(mk.cumsum(0).cumsum(1), ((1, 0), (1, 0)))
        best = None
        for size in (18,):                       # the same for every neighbor on every map
            f1, f2 = (ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", v * SS) for v in (size, 14))
            ways_ = [[name]] + ([[" ".join(name.split()[:k]), " ".join(name.split()[k:])] for k in range(1, len(name.split()))])
            for text in ways_:
                rows = [(t, f1, size + 5) for t in text] + ([(country, f2, 18)] if country else [])
                tw, th = max(draw.textlength(t, font=f) for t, f, _ in rows), sum(h for _, _, h in rows) * SS
                for by in range(1, int((H * SS - th) / 8) - 1, 2):
                    for bx in range(1, int((W * SS - tw) / 8) - 1, 2):
                        a1, b1 = bx + math.ceil(tw / 8), by + math.ceil(th / 8)
                        if share(eighth, max(0, bx - 1), max(0, by - 1), a1 + 1, b1 + 1) > 0:
                            continue
                        box = (bx * 8, by * 8, bx * 8 + tw, by * 8 + th)
                        if any(box[0] < o[2] and o[0] < box[2] and box[1] < o[3] and o[1] < box[3] for o in taken) or any(
                                box[0] - 20 * SS < dx < box[2] + 20 * SS and box[1] - 20 * SS < dy < box[3] + 20 * SS for dx, dy in dots):
                            continue
                        cost = (1 - share(c, bx, by, a1, b1)) * 4000 * SS + math.hypot((box[0] + box[2]) / 2 - cx, (box[1] + box[3]) / 2 - cy) + (len(text) - 1) * 40 * SS
                        if best is None or cost < best[0]:
                            best = (cost, box, rows, share(c, bx, by, a1, b1))
        # a small island's name is beside it
        if best and (best[3] > 0.15 or island and math.hypot((best[1][0] + best[1][2]) / 2 - cx, (best[1][1] + best[1][3]) / 2 - cy) < 160 * SS):
            _, box, rows, _ = best
            y = box[1]
            for t, f, h in rows:
                draw.text(((box[0] + box[2]) / 2, y), t, font=f, fill=soft, anchor="ma", stroke_width=2 * SS, stroke_fill=PAPER)
                y += h * SS
            taken.append(tuple(v + d for v, d in zip(box, (-6 * SS, -6 * SS, 6 * SS, 6 * SS))))
    arrows = []

    def crosses(a, b):
        side = lambda p, q, r: (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
        return side(*a, b[0]) * side(*a, b[1]) < 0 and side(*b, a[0]) * side(*b, a[1]) < 0

    for (text, _), (x, y) in zip(places, dots):
        name, what = text
        tw, th, gap = max(draw.textlength(name, font=font), draw.textlength(what, font=small)), (44 if what else 26) * SS, 12 * SS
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
                over = share(covered, a0, b0, a1, b1)
                start = (lx - 8 * SS if x < lx else lx + tw + 8 * SS if x > lx + tw else x, ly + 13 * SS if x < lx or x > lx + tw else ly + th + 4 * SS if y > ly else ly - 4 * SS)
                far = math.hypot(start[0] - x, start[1] - y)
                if far < 45 * SS or any(crosses((start, (x, y)), o) for o in arrows) or any(
                        o[0] < start[0] + (x - start[0]) * k / 12 < o[2] and o[1] < start[1] + (y - start[1]) * k / 12 < o[3] for o in taken for k in range(13)):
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
            # the lines of a name to the left of its dot end at the arrow
            for t, fnt, dy in ((name, font, 0), (what, small, 25 * SS)):
                draw.text((lx + tw - draw.textlength(t, font=fnt) if x > lx + tw else lx, ly + dy), t, font=fnt, fill=INK, stroke_width=2 * SS, stroke_fill=PAPER)
        r = 5.5 * SS
        draw.ellipse((x - r - 2 * SS, y - r - 2 * SS, x + r + 2 * SS, y + r + 2 * SS), fill=PAPER)
        draw.ellipse((x - r, y - r, x + r, y + r), fill=INK)
    out = os.path.join(B.ROOT, "site", "img", "map", code + ".jpg")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    im.resize((W, H), Image.Resampling.LANCZOS).save(out, quality=82, optimize=True, progressive=True)


# ---------- everything together ----------

def meters(a, b):
    return math.hypot((a[0] - b[0]) * math.cos(math.radians(a[1])), a[1] - b[1]) * 111195


def same_height(ele, m):
    try:
        return abs(float(ele) - m) <= 5
    except (TypeError, ValueError):
        return False


def summits(parts, peaks, roof=None, many=10, apart=1000):
    """The highest points, none with higher ground of the district within a kilometer, each with the name of the peak that
    OpenStreetMap has there, if any."""
    tops = np.array(sorted((t for p in parts for t in p["tops"] if roof is None or t[0] <= roof), key=lambda t: -t[0]))
    # below the height where a part's list ends, higher ground could be missing from it
    end = max((p["tops"][-1][0] for p in parts if len(p["tops"]) >= TOPS), default=-1e9)
    out = []
    for i, (h, lon, lat) in enumerate(tops):
        if h < end or len(out) == many:
            break
        d = np.hypot((tops[:i, 1] - lon) * math.cos(math.radians(lat)), tops[:i, 2] - lat) * 111195
        if (d < apart).any():
            continue
        near = min(((meters((lon, lat), p), p[2]) for p in peaks if abs(p[1] - lat) < 0.005), default=(1e9, None))
        if near[0] >= 400:                           # a broad summit (Mauna Loa): farther off, when the peak's own height is this one
            near = min(((meters((lon, lat), p), p[2]) for p in peaks if abs(p[1] - lat) < 0.032 and same_height(p[3], h) and p[2] not in [x["name"] for x in out]), default=(1e9, None))
        out.append({"name": near[1] if near[0] < 3500 else None, "m": float(h), "at": [float(lon), float(lat)]})
    return out


def by_name(parts, peaks, tops, name, height, apart=1000):
    """The highest points with the official one first, where OpenStreetMap has the peak of that name: a mine's heap somewhere
    else can be measured as high (Florida's and Michigan's are). Nothing else is higher than the official one."""
    plain = lambda n: re.sub(r"[^a-z]", "", (n or "").lower().split(",")[0])
    found = []
    for p in peaks:
        if plain(p[2]) == plain(name):
            near = [t for x in parts for t in x["tops"] if meters(t[1:], p) < apart and t[0] <= height + 8]
            found.append((abs(max(near)[0] - height), max(near)) if near else (1e9, [height, p[0], p[1]]))
    if not found:
        return tops
    m, lon, lat = min(found, key=lambda x: x[0])[1]      # many mountains share a name: the one whose height agrees
    rest = [x for x in summits(parts, peaks, height, 12) if meters(x["at"], (lon, lat)) >= apart and plain(x["name"]) != plain(name)]
    return [{"name": name, "m": float(m), "at": [float(lon), float(lat)]}] + rest[:9]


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
    offices = municipalities(cc)
    states = usgs() if cc == "us" else {}
    left = []
    for code in codes:
        geom, name = B.outline(code)
        pieces = B.pieces(code, geom, name)
        parts = [p for p, _, _ in pieces]
        empty = no_line()
        t = [load(cache("part", p + ".json")) for p in parts if p not in empty]
        osm = load(cache("ways", code + ".json"))
        if osm:
            osm["peaks"] = [[*p[:2], latin(p[2], cc), *p[3:]] for p in osm["peaks"] if latin(p[2], cc)]
        if not t or None in t:
            left.append(code)
            continue
        o = match(cc, code, name, geom, wiki) or {}
        f = {"code": code, "name": name}
        if o:
            f["wikidata"] = o["item"]
        seats = o.get("capitals", {})
        caps = [(k, p) for k, p in seats.items() if inside(p, geom, 0.03)]
        if caps and len(caps) == len(seats):
            f["capital"] = [k for k, _ in caps]
        else:
            caps, near_by = [], [k for k, p in seats.items() if inside(p, geom, 0.6)]
            whole = [(k, p) for k, p in wiki.get(cc.upper(), {}).get("capitals", {}).items() if inside(p, geom)]
            if near_by and len(near_by) == len(seats):       # governed from a city beside it: Prague, for the region around it
                f["capital"], f["capital_outside"] = near_by, True
            elif not seats and len(whole) == 1 and square_km(geom) < 2000:      # the country's capital, a district by itself
                caps = whole
                f["capital"] = [whole[0][0]]
        if o and plain(o["name"]) != plain(name) and not plain(o["name"]).startswith(plain(name)) and not plain(name).startswith(plain(o["name"])):
            f["also"] = o["name"]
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
        office = offices.get(code) or {}
        if office.get("population"):
            f["population"], f["population_year"] = office["population"], str(office["year"])
            f["density_km2"] = round(office["population"] / km2, 2)
        towns = office.get("towns", [])
        if towns:
            least = [t for t in towns if t[0] == towns[0][0]]
            f["towns"] = {"count": len(towns), "year": office["year"], "largest": towns[-1], "smallest": least[0], "as_small": [t[1] for t in least[1:]]}
            if office.get("partly"):
                f["towns"]["partly"] = True
        if subs.get(code):
            f["subdivisions"] = subs[code]
        hi = max(x["high"] for x in t)
        lo = [lowest(t, km2, o.get("low", ()))]
        f["mean_m"] = round(sum(x["sum"] for x in t) / sum(x["weight"] for x in t), 1)
        # the official highest point, where there is one: what is measured higher than it is across a border that the
        # outline draws a little off (Mount Frissell's summit is in Massachusetts), or is not ground
        official = states.get(name)
        roof = official[0][1] + 3 if official and hi[0] > official[0][1] + 8 else None
        tops = summits(t, osm["peaks"] if osm else [], roof)
        if official:
            tops = by_name(t, osm["peaks"] if osm else [], tops, *official[0])
        if tops and (roof or official):
            hi = [tops[0]["m"]] + tops[0]["at"]
        if official and (abs(hi[0] - official[0][1]) > 12 or abs(lo[0] - official[1][1]) > 12):
            B.say("  ", name, "measured %.0f to %.0f m, officially %.0f to %.0f m" % (lo[0], hi[0], official[1][1], official[0][1]))
        for key, v in (("high", hi), ("low", lo)):
            named = [official[key == "low"]] if official else [x for x in o.get(key, ()) if agrees(x[1], v[0]) or (key == "low" and x[1] in (None, 0) and -25 < v[0] < 5 and re.search(r"Ocean|Sea|Gulf|Bay|Sound|Channel|Strait", x[0]))]
            d = {"m": round(v[0], 1)}
            if v[1:]:
                d["at"] = v[1:]
            named.sort(key=lambda x: abs((x[1] or 0) - v[0]))
            if len({x[0] for x in named}) == 1:
                d["name"] = named[0][0]
                d["m"] = named[0][1] if named[0][1] is not None else 0
                d["from"] = "usgs" if official else "wikidata"
            elif key == "high" and tops and tops[0]["name"]:
                d["name"] = tops[0]["name"]
            fixed = FIXED.get(code, {}).get(key, {})
            f[key] = {**({} if "m" in fixed else d), **fixed}
            if key == "high" and "at" in fixed:
                hi = [fixed["m"]] + fixed["at"]
                tops = [{"name": fixed["name"], "m": fixed["m"], "at": fixed["at"]}] + [x for x in tops if meters(x["at"], fixed["at"]) >= 1000][:9]
            elif "m" in fixed:
                lo[0] = fixed["m"]
        if osm:
            f["km"], f["osm_date"], f["named_peaks"] = osm["km"], osm["date"], len({p[2].lower() for p in osm["peaks"]})
        if tops and f["high"].get("name"):
            tops[0]["name"], tops[0]["m"] = f["high"]["name"], f["high"]["m"]
        named = set()
        for x in tops:                               # two places by one peak: the higher has its name
            if x["name"] in named:
                x["name"] = None
            named.add(x["name"])
        f["summits"] = tops
        w, e, s, n = geom.GetEnvelope()
        mid = (s + n) / 2
        if e - w < 180:
            f["extent_km"] = [round((n - s) * 111.2, 1), round((e - w) * 111.32 * math.cos(math.radians(mid)), 1)]
        f["bounds"] = [round(v, 4) for v in (w, s, e, n)]
        near = neighbors(cc, code, coarse(geom))
        f["neighbors"] = [list(x[:3]) for x in near]
        label = lambda k, name, other: (name, None) if other == cc else (country_name(other), None) if k.endswith("-all") else (name, country_name(other))
        places = [("capital", *caps[0])] if caps and "capital" in f else []
        if "towns" in f:
            t = f["towns"]
            places.append(("largest municipality" if t["count"] > 1 else "only municipality", t["largest"][1], t["largest"][2]))
            if t["count"] > 1:
                places.append(("smallest municipality", t["smallest"][1], t["smallest"][2]))
        places.append(("highest point", f["high"].get("name") or "", hi[1:]))
        draw_map(code, geom, hi[0], lo[0], places, not c.get("interval_m") and cc == "us", [label(*x[:3]) + (x[3], False) for x in near] +
                 [(x[1], None, x[3], True) for x in lands_nearby(cc, geom, near)], ("capital",) if "capital" in f else ())
        sample(cc, c, code, geom, pieces, f, caps[0] if caps and "capital" in f else None)
        save(os.path.join(B.COUNTRIES, cc, "facts", code + ".json"), f, indent=1)
        B.say("area", code, name)
    if left:
        B.say("not measured yet:", ", ".join(left))


def sample(cc, c, code, geom, parts, f, capital):
    """<code>.pmtiles, for the repository Contournado/samples: the released contour tiles of a small place, for the live map: around the highest point,
    or, when that is on the border, the highest named peak or the capital that is not. One zoom level of a small place:
    a GitHub Pages site may be 1 GB, and the world has about 2,900 districts."""
    spots = [(f["high"].get("name"), f["high"]["at"])] + [(p["name"], p["at"]) for p in f["summits"]] + ([capital] if capital else [])
    clear = [x for x in spots if geom.Contains(B.box_geom(x[1][0] - 0.06, x[1][1] - 0.045, x[1][0] + 0.06, x[1][1] + 0.045))]
    name, (lon, lat) = (clear or spots)[0]
    pt = ogr.Geometry(ogr.wkbPoint)
    pt.AddPoint_2D(lon, lat)
    part = min(parts, key=lambda p: p[2].Distance(pt))[0]
    dx = 0.045 / math.cos(math.radians(lat))
    out = os.path.join(os.environ.get("CONTOURNADO_SAMPLES", os.path.join(B.ROOT, "samples")), code + ".pmtiles")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(["pmtiles", "extract", RELEASE % (release_of(part), part + "-contours.pmtiles"), out, "--minzoom=13", "--maxzoom=13",
                    "--bbox=%f,%f,%f,%f" % (lon - dx, lat - 0.045, lon + dx, lat + 0.045)], check=True, capture_output=True)
    f["sample"] = {"name": name, "at": [round(lon, 5), round(lat, 5)]}


def auto(only):
    """For every country, those that are built first first: the parts released since are measured, and the districts that are
    whole get their facts and their map. One country that fails does not stop the others."""
    found = []
    for f in glob.glob(os.path.join(B.ROOT, "country", "*", "released")):
        c = B.country(os.path.basename(os.path.dirname(f)))
        if not only or c["prefix"] in only:
            found.append((c.get("rank", 9999), c["name"], c["prefix"], {os.path.basename(x)[:-5] for x in glob.glob(f + "/*.json")}))
    bad = 0
    for _, _, cc, have in sorted(found):
        try:
            ready, empty = [], no_line()
            for code in codes_of(cc, None):
                if os.path.exists(os.path.join(B.ROOT, "country", cc, "facts", code + ".json")) or not any(p == code or p.startswith(code + "-") for p in have):
                    continue
                parts = [p for p, _, _ in B.pieces(code, *B.outline(code))]
                for p in parts:
                    if p in have:
                        terrain(p)
                if all(p in have or p in empty for p in parts):
                    ready.append(code.split("-", 1)[1])
            if ready:
                ways(cc, ready)
                area(cc, ready)
        except (Exception, SystemExit) as e:
            B.say("  FAILED:", cc, type(e).__name__, str(e)[:300])
            bad += 1
    return bad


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
    elif what == "auto":
        sys.exit(1 if auto(set(a[0].split(",")) if a else None) else 0)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
