#!/usr/bin/env python3
"""The country folders of the world outside the United States and Canada, and the outlines of their districts:

    world.py countries [ISO3 ...]     country/<cc>/country.json and work/src/<cc>.gpkg for every country, or for these
    world.py missed [fill]            land that no country's outlines cover (from Natural Earth's land and islands); with
                                      "fill" the islands go to their country's <cc>-rest, or to a folder of their own
    world.py disputed                 folders of their own for lands that govern themselves, or that have a claim to, and
                                      that geoBoundaries has only as parts of another country
    world.py tidy LAND.shp CC ...    puts each piece of land that is in no district where it belongs
    world.py borders CC AREAS.tsv LAND.shp   better outlines for a country whose file is very coarse, from OpenStreetMap: AREAS.tsv
                                      is what tools/borders.cpp prints, LAND.shp the land polygons of osmdata.openstreetmap.de

Run inside the contournado-tools image. The outlines are geoBoundaries' (gbOpen): first-level districts (ADM1), kept in
work/geob/<ISO3>-ADM1.geojson and -ADM0.geojson with the two indexes adm1.json and adm0.json; the elevation sources are
Mapterhorn's list, work/geob/attribution.json; the land is Natural Earth 10m, work/ne/.

  - A country whose districts are small on average (under SMALL km2), or that has none, is one area, <cc>-all.
  - What a country's own outline has and its districts do not (a district missing from the file, islands) is an area too,
    <cc>-rest.
  - Lines are every 10 m ("interval_m"). Where the outline's license is share-alike, the GeoPackages are not cut along it
    ("cut": false), so that nothing of the outline is in them.
  - The order: Europe, Central America with the rest of North America, Oceania, South America, Asia, Africa, Antarctica.
"""
import glob, json, math, os, re, shutil, sys, unicodedata
from concurrent.futures import ProcessPoolExecutor

from osgeo import gdal, ogr, osr

ogr.UseExceptions()
gdal.SetConfigOption("OGR_GEOJSON_MAX_OBJ_SIZE", "0")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.environ.get("CONTOURNADO_WORK") or os.path.join(ROOT, "work")
COUNTRY = os.environ.get("CONTOURNADO_COUNTRY") or os.path.join(ROOT, "country")
GEOB, NE = os.path.join(WORK, "geob"), os.path.join(WORK, "ne")
SMALL = 1000.0                  # km2: districts smaller than this on average are not worth a file each
SIMPLIFY = 0.0002               # degrees
SLIVER = 0.05                   # degrees: differences between two outlines of one country thinner than twice this are not land
SKIP = {"USA", "CAN"}
OURS_US = {"VIR": "vi", "GUM": "gu", "ASM": "as", "MNP": "mp"}      # areas of the us folder
FIRST = ["Europe", "Central America", "Oceania", "South America", "Asia", "Africa", "Antarctica"]
LAST_IN_REGION = {"RUS"}
ISO2 = {"SYR": "sy", "XKX": "xk", "FRA": "fr", "NOR": "no"}
# Mapterhorn's names of sources do not all begin with the country's code
SOURCE = {"aalv": "lv", "aatw": "tw", "isr10": "il", "swissalti3d": "ch", "tinitaly": "it", "dkfaroe": "fo", "dkgreenland": "gl",
          "nlcaribischa": "bq", "nlcaribischb": "bq", "nlcaribischc": "bq", "nosvalbard": "sj", "glo30": "", "uk": "gb"}
# districts that another country's folder holds
DROP = {("CHN", "Taiwan Province")}
NAMES = {"BOL": "Bolivia", "VEN": "Venezuela", "IRN": "Iran", "FSM": "Micronesia", "PRK": "North Korea", "KOR": "South Korea",
         "LAO": "Laos", "MDA": "Moldova", "TZA": "Tanzania", "RUS": "Russia", "SYR": "Syria", "VNM": "Vietnam", "BRN": "Brunei",
         "COD": "Democratic Republic of the Congo", "COG": "Republic of the Congo", "FLK": "Falkland Islands", "PSE": "Palestine",
         "GBR": "United Kingdom", "ATA": "Antarctica", "VAT": "Vatican City", "BES": "Bonaire, Sint Eustatius, and Saba",
         "TUR": "Turkey", "CZE": "Czechia"}


def region(x):
    if x["boundaryISO"] == "ATA":
        return "Antarctica"
    c = x["Continent"]
    if c == "Latin America and the Caribbean":
        return "South America" if x["UNSDG-subregion"] == "South America" else "Central America"
    return "Central America" if c == "Northern America" else c


def clean(s):
    """A name without the damage some files have: UTF-8 read as Latin-1, all capitals."""
    s = re.sub(r"\s+", " ", s or "").strip()
    try:
        s = s.encode("latin-1").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        pass
    return s.title() if s.isupper() and len(s) > 3 else s


KIND = {"region", "regions", "district", "districts", "province", "provincia", "departamento", "departement", "prefecture", "county", "governorate", "voivodeship",
        "municipality", "special", "administrative", "autonomous", "autonoma", "oblast", "state", "de", "del", "of", "la", "el", "los", "las", "the", "and", "y", "du", "des"}


def code_of(name):
    """A district's name as a code: without the words for its kind, if something is left ("Region de Aysen" -> aysen)."""
    words = [slug(w) for w in re.split(r"[\s\-'’]+", name)]
    keep = [w for w in words if w and w not in KIND]
    return "".join(keep or words)[:28]


def slug(s):
    s = unicodedata.normalize("NFKD", s.replace("ß", "ss").replace("ø", "o").replace("Ø", "O").replace("ł", "l").replace("Ł", "L").replace("đ", "d").replace("Đ", "D").replace("ı", "i"))
    return re.sub(r"[^a-z0-9]", "", s.encode("ascii", "ignore").decode().lower())


def km2(g):
    """About the area: the degrees at the latitude of each part's middle."""
    t = 0.0
    for i in range(g.GetGeometryCount()):
        p = g.GetGeometryRef(i)
        _, _, s, n = p.GetEnvelope()
        t += p.GetArea() * 111.32 ** 2 * math.cos(math.radians((s + n) / 2))
    return t


def polygons(g):
    """Only the polygons of a geometry, as a multipolygon."""
    out = ogr.Geometry(ogr.wkbMultiPolygon)
    def add(x):
        t = ogr.GT_Flatten(x.GetGeometryType())
        if t == ogr.wkbPolygon:
            out.AddGeometry(x)
        elif t in (ogr.wkbMultiPolygon, ogr.wkbGeometryCollection):
            for i in range(x.GetGeometryCount()):
                add(x.GetGeometryRef(i))
    add(g)
    return out


def read(path):
    ds = ogr.Open(path)
    out = []
    for f in ds.GetLayer(0):
        g = f.GetGeometryRef()
        if g is None:
            continue
        g = g.Clone()
        g.FlattenTo2D()
        t = g.Simplify(SIMPLIFY)                # first of all: some files draw a coast every few meters
        g = t if t is not None and not t.IsEmpty() else g
        out.append((dict(f.items()), polygons(g if g.IsValid() else g.MakeValid())))
    return out


def union(gs):
    m = ogr.Geometry(ogr.wkbMultiPolygon)
    for g in gs:
        for i in range(g.GetGeometryCount()):
            m.AddGeometry(g.GetGeometryRef(i))
    return polygons(m.UnaryUnion())


def left_over(whole, parts):
    """What the country's outline has and its districts do not: islands none touches, and holes wider than a sliver."""
    coarse = [polygons(g.Simplify(0.002).MakeValid()) for g in parts]
    near = union([g if g.GetGeometryCount() else p for g, p in zip(coarse, parts)]).Buffer(0.005, 2)
    out = ogr.Geometry(ogr.wkbMultiPolygon)
    for i in range(whole.GetGeometryCount()):
        p = whole.GetGeometryRef(i)
        if not p.Intersects(near):
            out.AddGeometry(p)
            continue
        d = p.Difference(near)
        core = d.Buffer(-SLIVER, 2)
        if core is None or core.IsEmpty():
            continue
        back = polygons(polygons(core.Buffer(SLIVER * 1.3, 2)).Intersection(p))
        for k in range(back.GetGeometryCount()):
            out.AddGeometry(back.GetGeometryRef(k))
    return polygons(out.UnaryUnion()) if out.GetGeometryCount() else out


def index(level):
    return {x["boundaryISO"]: x for x in json.load(open(os.path.join(GEOB, level + ".json")))}


def iso2():
    out = {}
    ds = ogr.Open("/vsizip/" + os.path.join(NE, "ne_10m_admin_0_map_units.zip"))
    for f in ds.GetLayer(0):
        a, b = f.GetField("ISO_A3_EH"), f.GetField("ISO_A2_EH")
        if a and b and a != "-99" and b != "-99":
            out.setdefault(a, b.lower())
    out.update(ISO2)
    # smaller ones that Natural Earth has no unit for
    for a, b in {"BES": "bq", "BLM": "bl", "GLP": "gp", "MTQ": "mq", "GUF": "gf", "REU": "re", "MYT": "yt", "TKL": "tk", "GIB": "gi", "SPM": "pm",
                 "SHN": "sh", "VAT": "va", "TUV": "tv", "MCO": "mc"}.items():
        out.setdefault(a, b)
    return out


def sources(cc):
    rows, seen = [], set()
    for x in json.load(open(os.path.join(GEOB, "attribution.json"))):
        s = x["source"]
        at = SOURCE.get(s, SOURCE.get(s[:2], s[:2]))
        key = (x["producer"], x["license"])
        if at == cc and key not in seen:
            seen.add(key)
            rows.append({"name": "%s, %s" % (x["producer"], x["name"]), "license": x["license"], "url": x["website"],
                         "note": "%g m elevation where Mapterhorn has it" % x["resolution"]})
    rows.append({"name": "Copernicus GLO-30", "license": "Copernicus full, free and open license",
                 "note": "30 m elevation elsewhere: produced using Copernicus WorldDEM-30 (c) DLR e.V. 2010-2014 and (c) Airbus Defence and Space GmbH "
                         "2014-2018 provided under COPERNICUS by the European Union and ESA"})
    return rows


def codes(rows):
    """A short code for each district: its ISO 3166-2 one where every district of the country has a good one, else its name."""
    iso = [re.fullmatch(r"[A-Z]{2}-([A-Z0-9]{1,3})", (p.get("shapeISO") or "").strip()) for p, _ in rows]
    got = [m.group(1).lower() if m else None for m in iso]
    if None in got or len(set(got)) != len(got):
        got = [code_of(clean(p.get("shapeName"))) for p, _ in rows]
        for i, g in enumerate(got):
            if not g or got.count(g) > 1:
                got[i] = (g or "area") + "x%d" % (i + 1)
    return got


def country(job):
    iso, a0, a1, cc, rank = job
    name = NAMES.get(iso) or clean(a0["boundaryName"])
    whole = union([g for _, g in read(os.path.join(GEOB, iso + "-ADM0.geojson"))])
    rows = read(os.path.join(GEOB, iso + "-ADM1.geojson")) if a1 else []
    rows = [(p, g) for p, g in rows if (iso, clean(p.get("shapeName"))) not in DROP and g.GetGeometryCount()]
    mean = sum(km2(g) for _, g in rows) / len(rows) if rows else 0
    if len(rows) < 2 or mean < SMALL:
        areas, used, kind = [("all", name, whole)], a0, "area"
        if rows:                                      # islands that only the districts' file has
            more = left_over(union([g for _, g in rows]), [whole])
            if more.GetGeometryCount():
                areas = [("all", name, union([whole, more]))]
    else:
        areas, used, kind = [(c, clean(p.get("shapeName")), g) for c, (p, g) in zip(codes(rows), rows)], a1, "districts"
        rest = left_over(whole, [g for _, g in rows])
        if km2(rest) > km2(whole) / 2:                # a file with only some of the districts
            areas, used, kind = [("all", name, whole)], a0, "area"
        elif rest.GetGeometryCount() and km2(rest) > 0.2:
            areas.append(("rest", "Other parts of " + name, rest))
    path = os.path.join(WORK, "src", cc + ".gpkg")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.exists(path):
        os.remove(path)
    srs = osr.SpatialReference(); srs.ImportFromEPSG(4326); srs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    ds = ogr.GetDriverByName("GPKG").CreateDataSource(path)
    lyr = ds.CreateLayer("areas", srs, ogr.wkbMultiPolygon)
    for f in ("code", "name"):
        lyr.CreateField(ogr.FieldDefn(f, ogr.OFTString))
    size = {}
    for c, n, g in areas:
        size[c] = round(km2(g), 1)
        f = ogr.Feature(lyr.GetLayerDefn()); f.SetField("code", c); f.SetField("name", n); f.SetGeometry(g); lyr.CreateFeature(f)
    ds = None
    lic = used["boundaryLicense"]
    alike = bool(re.search(r"share ?-?alike|open database|ODbL", lic, re.I))
    out = {"rank": rank, "name": name, "prefix": cc, "areas": "area" if kind == "area" else "districts", "release": cc + "-v1", "interval_m": 10}
    if alike:
        out["cut"] = False
    out["outline"] = {"url": used["gjDownloadURL"], "made_by": "tools/world.py", "code_field": "code", "name_field": "name",
                      "codes": {c: c for c, _, _ in areas},
                      "credit": {"name": "%s, through geoBoundaries" % clean(used["boundarySource"]), "license": lic}}
    out["sources"] = sources(cc)
    out["license_note"] = "Credit also the elevation sources listed. Elevation: as its sources."
    out["order"] = [c for c, n, _ in sorted(areas, key=lambda a: (a[0] == "rest", slug(a[1])))]
    d = os.path.join(COUNTRY, cc)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "country.json"), "w") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    return "%s %s %s: %d %s, mean %.0f km2%s%s" % (iso, cc, name, len(areas), kind, mean, ", rest %.1f km2" % size["rest"] if "rest" in size else "", ", not cut" if alike else "")


def jobs():
    a0, a1, two = index("adm0"), index("adm1"), iso2()
    order = sorted((x for x in a0.values() if x["boundaryISO"] not in SKIP and x["boundaryISO"] not in OURS_US),
                   key=lambda x: (FIRST.index(region(x)), x["boundaryISO"] in LAST_IN_REGION, slug(NAMES.get(x["boundaryISO"]) or x["boundaryName"])))
    for i, x in enumerate(order):
        iso = x["boundaryISO"]
        if iso not in two:
            print("no two-letter code for", iso); continue
        yield iso, x, a1.get(iso), two[iso], 100 * (FIRST.index(region(x)) + 1) + i


def polys(g):
    g = polygons(g)
    return [g.GetGeometryRef(i).Clone() for i in range(g.GetGeometryCount())]


def layer(path, name=None):
    ds = ogr.Open(path)
    lyr = ds.GetLayer(name) if name else ds.GetLayer(0)
    return [(dict(f.items()), f.GetGeometryRef().Clone()) for f in lyr]


def touched(job):
    """The zoom-10 tiles that a file's polygons touch."""
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    from build import tiles_touching
    out = set()
    for _, g in layer(*job):
        for p in polys(g):
            out |= tiles_touching(p, 10)
    return out


# lands of their own that geoBoundaries does not have: Natural Earth's unit -> (code, name, region)
OWN = {"Svalbard Islands": ("sj", "Svalbard and Jan Mayen", "Europe"), "Jan Mayen Island": ("sj", "Svalbard and Jan Mayen", "Europe"),
       "Saint-Martin": ("mf", "Saint Martin", "Central America"), "Clipperton Island": ("cp", "Clipperton Island", "Central America"),
       "Navassa Island": ("um", "United States Minor Outlying Islands", "Oceania"),
       "South Georgia and the Islands": ("gs", "South Georgia and the South Sandwich Islands", "South America"),
       "British Indian Ocean Territory": ("io", "British Indian Ocean Territory", "Asia"),
       "French Southern and Antarctic Lands": ("tf", "French Southern and Antarctic Lands", "Africa"),
       "Heard I. and McDonald Islands": ("hm", "Heard Island and McDonald Islands", "Oceania"), "Bouvet Island": ("bv", "Bouvet Island", "Africa")}
OWN.update({n: OWN["Navassa Island"] for n in ("Wake Atoll", "Midway Islands", "Palmyra Atoll", "Johnston Atoll", "Jarvis Island", "Howland Island",
                                                "Baker Island", "Kingman Reef")})
PART = {"Ashmore and Cartier Islands": "au", "Coral Sea Islands": "au", "Hong Kong": "cn", "Macao": "cn", "Scotland": "gb", "England": "gb", "Wales": "gb",
        "Northern Ireland": "gb", "\u00c5land Islands": "fi", "Aland Islands": "fi", "Caribbean Netherlands": "bq"}
NOT_OURS = {"Canada", "United States", "Antarctica", "Alaska", "Spratly Islands", "Paracel Islands", "Scarborough Reef", "Bajo Nuevo Bank (Petrel Islands)", "Serranilla Bank"}


# lands with a dispute over whose they are, that geoBoundaries has inside another country: they get a folder of their own as
# well, from Natural Earth. {code: (Natural Earth's name for the breakaway, name, the country that also has it)}
# The codes that begin with x are free for private use in ISO 3166; eh is Western Sahara's own.
DISPUTED = {"eh": ("W. Sahara", "Western Sahara", "ma"), "xa": ("Abkhazia", "Abkhazia", "ge"), "xc": ("N. Cyprus", "Northern Cyprus", "cy"),
            "xo": ("South Ossetia", "South Ossetia", "ge"), "xs": ("Somaliland", "Somaliland", "so"), "xt": ("Transnistria", "Transnistria", "md")}


def disputed():
    lands = layer("/vsizip/" + os.path.join(NE, "ne_10m_admin_0_disputed_areas.zip"))
    srs = osr.SpatialReference(); srs.ImportFromEPSG(4326); srs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    for cc, (unit, name, other) in DISPUTED.items():
        g = union([polygons(g if g.IsValid() else g.MakeValid()) for p, g in lands if p.get("BRK_NAME") == unit])
        path = os.path.join(WORK, "src", cc + ".gpkg")
        if os.path.exists(path):
            os.remove(path)
        ds = ogr.GetDriverByName("GPKG").CreateDataSource(path)
        lyr = ds.CreateLayer("areas", srs, ogr.wkbMultiPolygon)
        for f in ("code", "name"):
            lyr.CreateField(ogr.FieldDefn(f, ogr.OFTString))
        f = ogr.Feature(lyr.GetLayerDefn()); f.SetField("code", "all"); f.SetField("name", name); f.SetGeometry(g); lyr.CreateFeature(f)
        f = lyr = ds = None
        c = {"rank": json.load(open(os.path.join(COUNTRY, other, "country.json")))["rank"] + 0.5, "name": name, "prefix": cc, "areas": "area",
             "release": cc + "-v1", "interval_m": 10, "also_in": other,
             "outline": {"url": "https://www.naturalearthdata.com/", "made_by": "tools/world.py", "code_field": "code", "name_field": "name",
                         "codes": {"all": "all"}, "credit": {"name": "Natural Earth", "license": "Public domain"}},
             "sources": sources(other), "license_note": "Credit also the elevation sources listed. Elevation: as its sources.", "order": ["all"]}
        os.makedirs(os.path.join(COUNTRY, cc), exist_ok=True)
        with open(os.path.join(COUNTRY, cc, "country.json"), "w") as fh:
            json.dump(c, fh, indent=1, ensure_ascii=False); fh.write("\n")
        print("%s %s: %.0f km2" % (cc, name, km2(g)))


def fill(found):
    """The islands no outline touches: to the <cc>-rest area of their country (<cc>-all of one that is a single area)."""
    two = {n: c for n, c in ((p.get("NAME_LONG") or p.get("NAME"), (p.get("ISO_A2_EH") or "-99").lower())
                             for p, _ in layer("/vsizip/" + os.path.join(NE, "ne_10m_admin_0_map_units.zip"))) if c != "-99"}
    to, left = {}, []
    for unit, rows in found.items():
        unit = re.sub(r"^near (.*) \([\d.]+ deg\)$", r"\1", unit)
        rows = [r for r in rows if abs(r[1]) > 0.01 or abs(r[2]) > 0.01]              # Natural Earth's own "Null Island"
        cc = OWN[unit][0] if unit in OWN else PART.get(unit) or two.get(unit)
        if unit in NOT_OURS or not cc or not (unit in OWN or os.path.exists(os.path.join(WORK, "src", cc + ".gpkg"))):
            left.append(unit)
            continue
        to.setdefault(cc, (unit, []))[1].extend(r[3] for r in rows)
    srs = osr.SpatialReference(); srs.ImportFromEPSG(4326); srs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    for cc, (unit, gs) in sorted(to.items()):
        m = ogr.Geometry(ogr.wkbMultiPolygon)
        for g in gs:
            m.AddGeometry(g)
        m = polygons(m.UnaryUnion())
        path, cj = os.path.join(WORK, "src", cc + ".gpkg"), os.path.join(COUNTRY, cc, "country.json")
        new = not os.path.exists(path)
        ds = ogr.GetDriverByName("GPKG").CreateDataSource(path) if new else ogr.Open(path, 1)
        if new:
            _, name, reg = OWN[unit]
            lyr = ds.CreateLayer("areas", srs, ogr.wkbMultiPolygon)
            for f in ("code", "name"):
                lyr.CreateField(ogr.FieldDefn(f, ogr.OFTString))
            c = {"rank": 100 * (FIRST.index(reg) + 1) + 95, "name": name, "prefix": cc, "areas": "area", "release": cc + "-v1", "interval_m": 10,
                 "outline": {"url": "https://www.naturalearthdata.com/", "made_by": "tools/world.py", "code_field": "code", "name_field": "name", "codes": {},
                             "credit": {"name": "Natural Earth", "license": "Public domain"}},
                 "sources": sources(cc), "license_note": "Credit also the elevation sources listed. Elevation: as its sources.", "order": []}
        else:
            lyr, c = ds.GetLayer("areas"), json.load(open(cj))
        code = "all" if new or "all" in c["order"] else "rest"
        lyr.SetAttributeFilter("code = '%s'" % code)
        f = lyr.GetNextFeature()
        if f:
            f.SetGeometry(union([polygons(f.GetGeometryRef()), m])); lyr.SetFeature(f)
        else:
            f = ogr.Feature(lyr.GetLayerDefn()); f.SetField("code", code); f.SetGeometry(m)
            f.SetField("name", c["name"] if code == "all" else "Other parts of " + c["name"]); lyr.CreateFeature(f)
            c["outline"]["codes"][code] = code; c["order"].append(code)
        f = None; lyr = None; ds = None
        if code == "rest" and "Natural Earth" not in json.dumps(c["outline"]):
            c["outline"]["credit"]["name"] += "; small islands from Natural Earth"
        os.makedirs(os.path.dirname(cj), exist_ok=True)
        with open(cj, "w") as fh:
            json.dump(c, fh, indent=1, ensure_ascii=False); fh.write("\n")
        print("  %s: %d islands to %s-%s" % (unit, len(gs), cc, code))
    print("left out:", ", ".join(sorted(set(left))))


def missed(put=False):
    """Natural Earth's land that no outline has: islands none touches, and zoom-10 tiles (about 30 km) of land none touches."""
    from glob import glob
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    from build import tile_box
    files = [(p, "areas") for p in sorted(glob(os.path.join(WORK, "src", "*.gpkg")))]
    zipped = lambda n: "/vsizip/" + os.path.join(NE, n + ".zip")
    units = [(p.get("NAME_LONG") or p.get("NAME"), g) for p, g in layer(zipped("ne_10m_admin_0_map_units"))]
    def who(g):
        n = next((n for n, u in units if u.Intersects(g)), None)
        if n:
            return n
        d, n = min((u.Distance(g), n) for n, u in units)
        return "near %s (%.1f deg)" % (n, d)
    have = land = set()
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", "10"))) as pool:
        have = set() if put else set().union(*pool.map(touched, files))
        land = set() if put else set().union(*pool.map(touched, [(zipped("ne_10m_land"),)]))
    ds = ogr.GetDriverByName("GPKG").CreateDataSource("/vsimem/a.gpkg")
    tree = ds.CreateLayer("a", None, ogr.wkbPolygon)
    tree.StartTransaction()
    for f in files:
        for _, g in layer(*f):
            for p in polys(g):
                o = ogr.Feature(tree.GetLayerDefn()); o.SetGeometry(p); tree.CreateFeature(o)
    tree.CommitTransaction()
    found = {}
    for src in ("ne_10m_land", "ne_10m_minor_islands"):
        for _, g in layer(zipped(src)):
            for p in polys(g):
                near = p.Buffer(0.02, 2)
                w, e, s, n = near.GetEnvelope()
                tree.SetSpatialFilterRect(w, s, e, n)
                if any(near.Intersects(o.GetGeometryRef()) for o in tree):
                    continue
                c = p.Centroid()
                m = ogr.Geometry(ogr.wkbMultiPolygon); m.AddGeometry(p)
                found.setdefault(who(near), []).append((round(km2(m), 1), round(c.GetX(), 2), round(c.GetY(), 2), p))
    print("islands no outline touches:")
    for k, rows in sorted(found.items(), key=lambda r: -sum(x[0] for x in r[1])):
        print("  %s: %d, %.1f km2, largest at %s" % (k, len(rows), sum(r[0] for r in rows), max(r[:3] for r in rows)))
    if put:
        fill(found)
        return
    gaps = {}
    for x, y in land - have:
        w, s, e, n = tile_box(10, x, y)
        if s < -60:
            continue
        gaps.setdefault("%d,%d" % (round((w + e) / 20) * 10, round((s + n) / 20) * 10), []).append((round((w + e) / 2, 1), round((s + n) / 2, 1)))
    print("tiles of land no outline touches (outside Antarctica): %d of %d" % (sum(map(len, gaps.values())), len(land)))
    for k, rows in sorted(gaps.items(), key=lambda r: -len(r[1])):
        print("  %s: %d, such as %s" % (k, len(rows), sorted(rows)[:3]))


# Countries whose districts keep the codes they have: Belgium's are released, and Slovenia's two regions are made of its
# municipalities. Which of OpenStreetMap's areas goes to which district is told by where it lies.
KEPT = {"be": {"brusselshoofdstedelijk": "Brussels", "vlaamsgewest": "Flanders", "wallonnegewest": "Wallonia"},
        "si": {"vzhodna": "Eastern Slovenia", "zahodnaslovenija": "Western Slovenia"}}
WHOLE = ("cn",)                                      # what the old outlines had besides belongs to neighbors
CALLED = {"CN-HK": "Hong Kong", "CN-MO": "Macau", "CN-XZ": "Tibet", "LY-MI": "Misrata", "LY-SU": "Surman", "TD-BG": "Bahr el Gazel", "TD-EE": "Ennedi-Est"}


def borders(cc, tsv, land):
    """The outlines of a country's districts again, with their names and codes, from OpenStreetMap's borders cut at the coast.
    The outlines before are kept in work/src-before/."""
    gpkg, before = os.path.join(WORK, "src", cc + ".gpkg"), os.path.join(WORK, "src-before", cc + ".gpkg")
    if not os.path.exists(before):
        os.makedirs(os.path.dirname(before), exist_ok=True)
        shutil.copyfile(gpkg, before)
    old = {}
    ds = ogr.Open(before)
    for f in ds.GetLayer("areas"):
        old[f.GetField("code")] = (f.GetField("name"), polygons(f.GetGeometryRef().Clone().MakeValid()))
    ds = None
    coast = ogr.Open(land)
    tiles = coast.GetLayer(0)
    parts, names = {}, {}
    for l in open(tsv, encoding="utf-8"):
        rel, iso, name, english, wkb = l.rstrip("\n").split("\t")
        if iso[:2].lower() != cc:
            print("  not used:", rel, iso, name, english)
            continue
        g = ogr.CreateGeometryFromWkb(bytes.fromhex(wkb))
        g = polygons(g if g.IsValid() else g.MakeValid())
        if cc in KEPT:
            over = {k: km2(polygons(g.Intersection(o))) for k, (_, o) in old.items() if g.Intersects(o)}
            code = max(over, key=over.get)
            names[code] = KEPT[cc][code]
            if over[code] < 0.8 * sum(over.values()):
                print("  between two:", name, {k: round(v) for k, v in over.items()})
        else:
            code = iso[3:].lower()
            if code in parts:
                raise SystemExit("two areas have the code " + iso)
            names[code] = CALLED.get(iso) or re.sub(r"^(District|Province|State) of | (Province|District|Region|Municipality|Autonomous Region)$", "", english or name).strip()
        tiles.SetSpatialFilter(g)
        ready, cut = g.CreatePreparedGeometry(), []
        for t in tiles:                              # most islands lie wholly inside
            t = t.GetGeometryRef()
            if ready.Intersects(t):
                cut.append(polygons(t.Clone() if ready.Contains(t) else g.Intersection(t)))
        parts.setdefault(code, []).append(union([c for c in cut if c.GetGeometryCount()]))
    new = {}
    for k, v in parts.items():
        t = union(v).Simplify(SIMPLIFY)
        new[k] = polygons(t if t.IsValid() else t.MakeValid())
    everything = union(list(new.values()))
    was = union([g for _, g in old.values()])
    # with coarse copies: widening the whole coast of Scotland took more than 8 GB
    rough = lambda g: polygons(g.Simplify(0.005).MakeValid())
    for word, d in (("only before", rough(was).Difference(rough(everything).Buffer(0.02, 2))), ("only now", rough(everything).Difference(rough(was).Buffer(0.02, 2)))):
        d = polygons(d)
        big = sorted(((km2(m), m.GetEnvelope()) for m in (union([polygons(d.GetGeometryRef(i))]) for i in range(d.GetGeometryCount()))), key=lambda x: -x[0])
        print("  %s: %.0f km2; largest %s" % (word, sum(x[0] for x in big), [(round(a), [round(x, 1) for x in e]) for a, e in big[:4]]))
    if "rest" in old:                                # its islands that are still in no district
        more = ogr.Geometry(ogr.wkbMultiPolygon)
        for i in range(old["rest"][1].GetGeometryCount()):
            q = old["rest"][1].GetGeometryRef(i)
            if not q.Buffer(0.02, 2).Intersects(everything):
                more.AddGeometry(q)
        if more.GetGeometryCount() and cc not in WHOLE:
            new["rest"], names["rest"] = more, old["rest"][0]
    ds = ogr.GetDriverByName("GPKG").CreateDataSource(gpkg + ".part.gpkg")
    srs = osr.SpatialReference(); srs.ImportFromEPSG(4326); srs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    lyr = ds.CreateLayer("areas", srs, ogr.wkbMultiPolygon)
    for f in ("code", "name"):
        lyr.CreateField(ogr.FieldDefn(f, ogr.OFTString))
    for k, g in new.items():
        f = ogr.Feature(lyr.GetLayerDefn()); f.SetField("code", k); f.SetField("name", names[k]); f.SetGeometry(g); lyr.CreateFeature(f)
        over = {n: km2(polygons(g.Intersection(o))) for n, o in old.values() if g.Intersects(o)}
        print("  %-24s %-30s %8.0f km2, before: %s" % (k, names[k], km2(g), ", ".join("%s %.0f" % x for x in sorted(over.items(), key=lambda x: -x[1])[:2])))
    ds = None
    os.replace(gpkg + ".part.gpkg", gpkg)
    for f in glob.glob(os.path.join(WORK, "plan", cc + "-*.json")) + glob.glob(os.path.join(WORK, "facts", "simple", cc + ".json")):
        os.remove(f)                                 # made from the outlines before (tools/build.py, tools/facts.py)
    path = os.path.join(COUNTRY, cc, "country.json")
    c = json.load(open(path))
    c["cut"] = False
    c["order"] = sorted(new, key=lambda k: (k == "rest", slug(names[k])))
    c["outline"].update({"url": "https://www.openstreetmap.org/copyright", "codes": {k: k for k in new},
                         "credit": {"name": "OpenStreetMap contributors", "license": "Open Data Commons Open Database License 1.0"}})
    with open(path, "w") as fh:
        json.dump(c, fh, indent=1, ensure_ascii=False)
        fh.write("\n")


BOTH = {("il", "sy"), ("jp", "ru"), ("np", "in")}    # land that two countries claim stays with both
WET = ("ru",)                        # outlines that reach out to sea, already under OpenStreetMap's license


def tidy(cc, land):
    """Puts the pieces of a country's "rest" where they belong: what lies in another country goes, sea goes, what touches
    a district joins it (a glacier, a lake, a stretch of coast its file left out), and only islands by themselves stay."""
    gpkg = os.path.join(WORK, "src", cc + ".gpkg")
    old = {}
    ds = ogr.Open(gpkg)
    for f in ds.GetLayer("areas"):
        g = f.GetGeometryRef().Clone()
        old[f.GetField("code")] = (f.GetField("name"), polygons(g if g.IsValid() else g.MakeValid()))
    ds = None
    if "rest" not in old:
        return cc + ": no rest"
    rest = old["rest"][1]
    pieces = [rest.GetGeometryRef(i).Clone() for i in range(rest.GetGeometryCount())]
    lds = ogr.Open(land); tiles, dry, said = lds.GetLayer(0), [], []
    if cc not in WET:                                # a look only: the land polygons decide whether a piece is sea
        for g in list(pieces):
            a = km2(g)
            if a > 20:
                e = g.GetEnvelope(); tiles.SetSpatialFilterRect(e[0], e[2], e[1], e[3]); ready, on = g.CreatePreparedGeometry(), 0
                for t in tiles:
                    t = t.GetGeometryRef()
                    if ready.Intersects(t):
                        on += km2(t) if ready.Contains(t) else km2(polygons(g.Intersection(t)))
                if on < a / 4:
                    pieces.remove(g)
                    said.append("%.0f km2 is water" % a)
    else:
        for g in pieces:
            e = g.GetEnvelope(); tiles.SetSpatialFilterRect(e[0], e[2], e[1], e[3]); ready = g.CreatePreparedGeometry()
            for t in tiles:
                t = t.GetGeometryRef()
                if ready.Intersects(t):
                    dry.append(polygons(t.Clone() if ready.Contains(t) else g.Intersection(t)))
        dry = union([d for d in dry if d.GetGeometryCount()]).Simplify(SIMPLIFY)
        dry = polygons(dry if dry.IsValid() else dry.MakeValid())
        pieces = [dry.GetGeometryRef(i).Clone() for i in range(dry.GetGeometryCount())]
    box = lambda g: g.GetEnvelope()
    near = lambda a, b: a[0] < b[1] and a[1] > b[0] and a[2] < b[3] and a[3] > b[2]
    others = []
    big = [box(g) for g in pieces if km2(g) > 20]
    for path in sorted(glob.glob(os.path.join(WORK, "src", "??.gpkg"))):
        o = os.path.basename(path)[:2]
        if o == cc or o in ("us", "ca"):
            continue
        ods = ogr.Open(path)
        for f in ods.GetLayer("areas"):
            g = f.GetGeometryRef(); b = box(g)
            if f.GetField("code") != "rest" and any(near(b, x) for x in big):
                g = g.Simplify(0.002); others.append((o, box(g), g if g.IsValid() else g.MakeValid()))
    stay, join = [], {}
    own = {k: (box(g), g, g.CreatePreparedGeometry()) for k, (_, g) in old.items() if k != "rest"}
    for g in pieces:
        a, b = km2(g), box(g)
        if a > 20:
            hit = {}
            for o, ob, og in others:
                if near(b, ob) and og.Intersects(g):
                    hit[o] = hit.get(o, 0) + km2(polygons(og.Intersection(g)))
            o = max(hit, key=hit.get) if hit else None
            if o and hit[o] > a / 2:
                if (cc, o) in BOTH or (o, cc) in BOTH:
                    stay.append(g)
                    said.append("%.0f km2 stays, claimed by %s too" % (a, o))
                    continue
                said.append("%.0f km2 is in %s" % (a, o))
                continue
        w = g.Buffer(0.002, 2); wb = box(w); touch = {}
        for k, (kb, kg, ready) in own.items():
            if near(wb, kb) and ready.Intersects(w):
                touch[k] = km2(polygons(w.Intersection(kg)))
        if touch and max(touch.values()) > 0:
            k = max(touch, key=touch.get)
            join.setdefault(k, []).append(g)
            if a > 50:
                said.append("%.0f km2 joins %s" % (a, old[k][0]))
        else:
            stay.append(g)
    new = {k: v for k, v in old.items() if k != "rest"}
    for k, gs in join.items():                       # widened by a hair, so that no crack is left between the two
        new[k] = (old[k][0], polygons(union([old[k][1]] + [polygons(g.Buffer(0.0005, 2)) for g in gs])))
    if stay:
        new["rest"] = (old["rest"][0], union([polygons(g) for g in stay]))
    os.makedirs(os.path.join(WORK, "src-before"), exist_ok=True)
    kept = os.path.join(WORK, "src-before", cc + ".gpkg")
    if not os.path.exists(kept):
        shutil.copy(gpkg, kept)
    ds = ogr.GetDriverByName("GPKG").CreateDataSource(gpkg + ".part.gpkg")
    srs = osr.SpatialReference(); srs.ImportFromEPSG(4326); srs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    lyr = ds.CreateLayer("areas", srs, ogr.wkbMultiPolygon)
    for f in ("code", "name"):
        lyr.CreateField(ogr.FieldDefn(f, ogr.OFTString))
    for k, (n, g) in new.items():
        f = ogr.Feature(lyr.GetLayerDefn()); f.SetField("code", k); f.SetField("name", n); f.SetGeometry(g); lyr.CreateFeature(f)
    ds = None
    os.replace(gpkg + ".part.gpkg", gpkg)
    for f in glob.glob(os.path.join(WORK, "plan", cc + "-*.json")) + glob.glob(os.path.join(WORK, "facts", "simple", cc + ".json")):
        os.remove(f)
    if "rest" not in new:
        path = os.path.join(COUNTRY, cc, "country.json")
        c = json.load(open(path))
        c["order"] = [k for k in c["order"] if k != "rest"]
        c["outline"]["codes"].pop("rest", None)
        with open(path, "w") as fh:
            json.dump(c, fh, indent=1, ensure_ascii=False)
            fh.write("\n")
    return "%s: %d pieces, %.0f km2; now %d, %.0f km2; %s" % (cc, rest.GetGeometryCount(), km2(rest), len(stay), sum(map(km2, stay)), "; ".join(said))


if __name__ == "__main__":
    if sys.argv[1:2] == ["countries"]:
        want = set(sys.argv[2:])
        todo = [j for j in jobs() if not want or j[0] in want]
        with ProcessPoolExecutor(int(os.environ.get("WORKERS", "10"))) as pool:
            for j, r in [(j, pool.submit(country, j)) for j in todo]:
                try:
                    print(r.result(), flush=True)
                except Exception as e:
                    print("FAILED", j[0], repr(e)[:200], flush=True)
    elif sys.argv[1:2] == ["missed"]:
        missed(sys.argv[2:] == ["fill"])
    elif sys.argv[1:2] == ["disputed"]:
        disputed()
    elif sys.argv[1:2] == ["borders"]:
        borders(*sys.argv[2:5])
    elif sys.argv[1:2] == ["tidy"]:
        with ProcessPoolExecutor(int(os.environ.get("WORKERS", "5"))) as pool:
            for r in [pool.submit(tidy, c, sys.argv[2]) for c in sys.argv[3:]]:
                print(r.result(), flush=True)
    else:
        print(__doc__); sys.exit(2)
