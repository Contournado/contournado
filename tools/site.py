#!/usr/bin/env python3
"""Make the website's country pages, its sitemap, and the country folders' READMEs from what is released:

    python3 tools/site.py

For every country with released areas (country/<cc>/released/*.json): site/country/<cc>/index.html, its areas in
alphabetical order with each file's size and download link, with the search-engine markup (title, description,
canonical link, Open Graph and Twitter tags, and JSON-LD: breadcrumb, page, and the country's Dataset); on the front
page (site/index.html) the countries in alphabetical order between the <!-- countries --> marks, and, in the JSON-LD
Dataset of the contour lines, its dateModified (the latest "made" date) and the list of country Datasets; and
site/sitemap.xml, every index.html and examples/*.html with its last change from git (today if the file has
uncommitted changes). The look is the front page's own. Commit and push site/ to publish (the Website workflow sends
site/ to GitHub Pages, contournado.com).
"""
import datetime, glob, html, json, os, re, subprocess, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
REPO = "Contournado/contournado"
KINDS = (("-contours.pmtiles", "Vector tiles"), ("-contours.gpkg.zip", "GeoPackage"), ("-elevation.pmtiles", "Elevation"))
E = html.escape
BASE = "https://contournado.com"
ORG_ID = "https://incognati.com/#organization"
LICENSE = "https://creativecommons.org/licenses/by/4.0/"
MAPTERHORN = {"@type": "CreativeWork", "name": "Mapterhorn terrain tiles", "url": "https://mapterhorn.com/attribution",
              "creator": {"@type": "Organization", "name": "Mapterhorn", "url": "https://mapterhorn.com/"}}
# Wording the data cannot give, by country code. A country not in the table gets its name, no "the", no Wikidata link,
# its first area as the example, and its sources and outline credit from country.json as the elevation sources.
#   short: the name in titles; by: the kind of area in "by state" (default: the singular of areas in country.json); the: "of the X"; wikidata: id of the country; example: code of the area shown as the
#   example download; credit: added to the credit line of the Dataset; based_on: the sources, as schema.org works.
PLACES = {
    "us": {"short": "United States", "by": "state", "the": True, "wikidata": "Q30", "example": "us-vt", "credit": " (USGS 3DEP)",
           "based_on": [{"@type": "CreativeWork", "name": "USGS 3D Elevation Program (3DEP)", "url": "https://www.usgs.gov/3d-elevation-program",
                         "creator": {"@type": "Organization", "name": "U.S. Geological Survey"}},
                        {"@type": "CreativeWork", "name": "U.S. Census Bureau cartographic boundary files (state outlines)",
                         "creator": {"@type": "Organization", "name": "U.S. Census Bureau"}}]},
    "ca": {"short": "Canada", "wikidata": "Q16", "credit": " (Natural Resources Canada; Copernicus)",
           "based_on": [{"@type": "CreativeWork", "name": "Natural Resources Canada elevation data (Open Government Licence - Canada)",
                         "creator": {"@type": "Organization", "name": "Natural Resources Canada"}},
                        {"@type": "CreativeWork", "name": "Copernicus GLO-30 digital elevation model"}]},
}
KEYWORDS = ["contour lines", "contours", "elevation", "topography", "vector tiles", "PMTiles", "GeoPackage", "MapLibre", "QGIS",
            "open data"]
MEASURE = ("Contour lines computed per block (a tile of zoom 10) from the elevation of the block and a ring of tiles around it, "
           "using Mapterhorn elevation tiles, and cut exactly at the block's edge so neighboring districts meet without seams.")


def size(n):
    return "%.1f GB" % (n / 1e9) if n >= 1e9 else "%d MB" % max(1, round(n / 1e6))


def countries():
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, "country", "*", "country.json"))):
        c = json.load(open(f))
        rows = [json.load(open(p)) for p in glob.glob(os.path.join(os.path.dirname(f), "released", "*.json"))]
        if rows:
            # pieces of an area (Eastern Montana) sort with the area they are part of
            c["rows"] = sorted(rows, key=lambda r: (((r.get("part_of") or {}).get("name") or r["name"]).lower(), r["name"].lower(), r["code"]))
            out.append(c)
    return sorted(out, key=lambda c: c["name"].lower())


def whole(r):
    """The code of the district a released file set is, or is a part of."""
    return (r.get("part_of") or {}).get("code") or r["code"]


def count(n, c):
    """"13 districts", "1 district", and for a country that is one file set, "the whole country"."""
    a = c.get("areas", "areas")
    return "the whole country" if a == "area" else "%d %s" % (n, a if n != 1 else re.sub(r"s$", "", a))


def link(tag, name):
    return "https://github.com/%s/releases/download/%s/%s" % (REPO, tag, name)


def summary(c):
    areas = {(r.get("part_of") or {}).get("code") or r["code"] for r in c["rows"]}
    total = sum(f.get("bytes", 0) for r in c["rows"] for f in r.get("files", []))
    made = max(r.get("made", "") for r in c["rows"])
    return len(areas), total, made


def place(c):
    """The wording for a country's page: its table entry in PLACES, with defaults from country.json."""
    t = PLACES.get(c["prefix"], {})
    short = t.get("short", c["name"])
    # "states and territories" -> "state or territory"
    by = t.get("by") or " or ".join(re.sub(r"ies$", "y", w) if w.endswith("ies") else w.rstrip("s") for w in c.get("areas", "areas").split(" and "))
    ex = next((r for r in c["rows"] if r["code"] == t.get("example")), c["rows"][0])
    based = t.get("based_on") or [{"@type": "CreativeWork", "name": x["name"]}
                                  for x in c.get("sources", []) + [c.get("outline", {}).get("credit")] if x]
    return {"short": short, "of": ("the " if t.get("the") else "") + short, "by": by, "wikidata": t.get("wikidata"),
            "example": ex, "credit": t.get("credit", ""), "based_on": [MAPTERHORN] + based}


def downloads(tag, r, label):
    code = r["code"]
    return [{"@type": "DataDownload", "name": "%s: contour lines, vector tiles" % label, "contentUrl": link(tag, code + "-contours.pmtiles"),
             "encodingFormat": "application/vnd.pmtiles", "description": "PMTiles holding Mapbox Vector Tiles, layer contours, zoom 9 to 14"},
            {"@type": "DataDownload", "name": "%s: contour lines, GeoPackage" % label, "contentUrl": link(tag, code + "-contours.gpkg.zip"),
             "encodingFormat": "application/zip", "description": "Zipped GeoPackage, layer contours, EPSG:4326"},
            {"@type": "DataDownload", "name": "%s: elevation tiles" % label, "contentUrl": link(tag, code + "-elevation.pmtiles"),
             "encodingFormat": "application/vnd.pmtiles", "description": "Mapterhorn Terrarium elevation tiles as WebP, 512 px, zoom 0 to 12"}]


def jsonld(c, p, n, total, made, title, desc, today):
    cc, tag = c["prefix"], c["release"]
    url = "%s/country/%s/" % (BASE, cc)
    org, site, img = {"@id": ORG_ID}, {"@id": BASE + "/#website"}, {"@id": url + "#primaryimage"}
    alt = "Contournado: %scontour lines, on a cream background with brown contour lines." % (p["short"] + " " if cc in ("us", "ca") else "")
    og = "%s/img/og/%s.png" % (BASE, cc if os.path.exists(os.path.join(SITE, "img", "og", cc + ".png")) else "home")
    keywords = KEYWORDS + (["North America"] if cc in ("us", "ca") else []) + [p["short"]]
    m = c.get("interval_m")
    where = {"@type": "Place", "name": c["name"]}
    if p["wikidata"]:
        where["sameAs"] = "https://www.wikidata.org/wiki/" + p["wikidata"]
    graph = [
        {"@type": "Organization", "@id": ORG_ID, "name": "Incognati", "url": "https://incognati.com/", "email": "incognati@incognati.com"},
        {"@type": "ImageObject", "@id": url + "#primaryimage", "url": og, "contentUrl": og, "width": 1200, "height": 630, "caption": alt,
         "encodingFormat": "image/png"},
        {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": "Contournado", "inLanguage": "en-US", "publisher": org},
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Contournado", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Countries", "item": BASE + "/countries/"},
            {"@type": "ListItem", "position": 3, "name": p["short"], "item": url}]},
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc, "inLanguage": "en-US",
         "isPartOf": site, "publisher": org, "primaryImageOfPage": img, "image": img, "dateModified": today,
         "breadcrumb": {"@id": url + "#breadcrumb"}, "about": {"@id": url + "#dataset"}, "mainEntity": {"@id": url + "#dataset"}},
        {"@type": "Dataset", "@id": url + "#dataset", "name": "Contour lines of " + c["name"],
         "description": "Contour lines for %s of %s, %s in all. Each area has its vector tiles (PMTiles), its GeoPackage, and the elevation "
                        "the lines were made from. Large areas come in pieces. Updated %s." % (count(n, c), c["name"], size(total), made),
         "url": url, "identifier": "https://github.com/%s/releases/tag/%s" % (REPO, tag), "keywords": keywords, "license": LICENSE,
         "isAccessibleForFree": True, "creator": org, "publisher": org, "spatialCoverage": where,
         "variableMeasured": [
             {"@type": "PropertyValue", "name": "ele", "description": "Height of the line in feet" + ("" if m else " (a multiple of 20)"), "unitText": "ft"},
             {"@type": "PropertyValue", "name": "ele_m", "description": "Height of the line in meters" + (" (a multiple of %d)" % m if m else ", to a tenth"), "unitText": "m"},
             {"@type": "PropertyValue", "name": "idx", "description": "True on index lines, every " + ("%d meters" % (5 * m) if m else "100 feet")}],
         "measurementTechnique": MEASURE, "dateModified": made, "inLanguage": "en-US",
         "citation": CREDIT + p["credit"], "isPartOf": {"@id": BASE + "/#contours"},
         "includedInDataCatalog": {"@type": "DataCatalog", "@id": BASE + "/#catalog", "url": BASE + "/", "name": "Contournado"},
         "isBasedOn": p["based_on"],
         "distribution": [{"@type": "DataDownload", "name": "List of every area and file (%s.json)" % c["prefix"],
                           "contentUrl": link(tag, c["prefix"] + ".json"), "encodingFormat": "application/json",
                           "description": "Every area, every file with its size, SHA-256, and url"}]
                         + downloads(tag, p["example"], "%s (example area)" % p["example"]["name"]),
         "version": tag.rsplit("-", 1)[-1]}]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":")), og, alt, url


def page(c, style, every, mine):
    n, total, made = summary(c)
    p = place(c)
    # links to the other countries' pages (the first few, in alphabetical order)
    also = "".join('<a href="../%s/">%s contour lines</a> · ' % (E(o["prefix"]), E(place(o)["short"])) for o in [o for o in every if o is not c][:5])
    today = datetime.date.today().isoformat()
    title = "%s contour lines: free download%s" % (p["short"], "" if c.get("areas") == "area" else " by " + p["by"])
    desc = ("Free contour lines for %s%s, %s in all: vector tiles, GeoPackages, and elevation%s. CC BY 4.0."
            % ("" if c.get("areas") == "area" else count(n, c) + " of ", p["of"], size(total), "" if c.get("areas") == "area" else " for each area"))
    ld, og, alt, url = jsonld(c, p, n, total, made, title, desc, today)
    tag = c["release"]
    rows = []
    for r in c["rows"]:
        by = {k: next((f for f in r.get("files", []) if f["name"].endswith(k)), None) for k, _ in KINDS}
        cells = "".join('<td>%s</td>' % ('<a href="%s">%s</a>' % (E(link(tag, f["name"])), size(f.get("bytes", 0))) if f else "")
                        for f in by.values())
        rows.append('<tr data-q="%s"><td>%s <span class="code">%s</span></td>%s<td>%s</td></tr>'
                    % (E((r["name"] + " " + r["code"]).lower()),
                       '<a href="%s/">%s</a>' % (mine[whole(r)]["slug"], E(r["name"])) if whole(r) in mine else E(r["name"]), E(r["code"]), cells, E(r.get("made", ""))))
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="%(url)s">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Contournado">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(url)s">
<meta property="og:locale" content="en_US">
<meta property="og:image" content="%(og)s">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="%(alt)s">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="%(title)s">
<meta name="twitter:description" content="%(desc)s">
<meta name="twitter:image" content="%(og)s">
<meta name="twitter:image:alt" content="%(alt)s">
<meta name="theme-color" content="#f6f1e9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#1c1915" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-48.png" type="image/png" sizes="48x48">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<script type="application/ld+json">
%(ld)s
</script>
<style>%(style)s
  header.page { padding: 2.5em 1.2em 2em; }
  .back { margin: 0 0 1em; } .code { color: var(--soft); font-size: 0.85em; }
  .find { width: 100%%; max-width: 24em; padding: 0.55em 0.7em; font: inherit; border: 1px solid var(--line); border-radius: 8px; background: var(--card); color: var(--ink); }
  .scroll { overflow-x: auto; }
</style>
</head>
<body>
<header class="page">
  <p class="back"><a href="../../">Contournado</a> › <a href="/countries/">Countries</a></p>
  <h1>%(name)s</h1>
  <p class="tag">%(status)sContour lines for %(count)s, %(total)s in all. Updated %(made)s.</p>
  <a class="btn" href="https://github.com/%(repo)s/releases/tag/%(tag)s">All files on GitHub</a>
  <a class="btn alt" href="%(list)s">The list, for programs (%(cc)s.json)</a>
</header>
<main>
  <p>Each %(one)s has its vector tiles, its GeoPackage and the elevation the lines were made from. %(spacing)sLarge ones come in pieces.</p>
  <p><input class="find" type="search" placeholder="Type to find one" aria-label="Find an area" oninput="var q=this.value.toLowerCase();document.querySelectorAll('tr[data-q]').forEach(function(r){r.hidden=r.dataset.q.indexOf(q)<0})"></p>
  <div class="scroll"><table>
    <tr><th>Area</th><th>Vector tiles</th><th>GeoPackage</th><th>Elevation</th><th>Made</th></tr>
    %(rows)s
  </table></div>
  <p>We believe fundamental information about the Earth should be free. If Contournado has been useful to you, please support the work with a donation on <a href="https://ko-fi.com/X3U521F6CP" target="_blank" rel="noopener">Ko-fi</a>.</p>
  <p>Contour lines: CC BY 4.0, with credit: <em>Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data</em>. The elevation files keep their sources' terms, listed in each area's description (.json).</p>
  <p>Also: %(also)s<a href="../../#hillshade">hillshade</a> · <a href="../../examples/">examples of the layers over common maps</a> · <a href="../../examples/serving.html">hosting the files and cutting your own area</a> · <a href="../../#faq">questions and answers</a>.</p>
</main>
<footer><p>Contournado · data CC BY 4.0 · code GPL-3.0 · <a href="/about/">About</a> · <a href="https://github.com/%(repo)s">GitHub</a></p></footer>
</body>
</html>
""" % {"name": E(c["name"]), "areas": E(c.get("areas", "areas")), "one": "area", "count": E(count(n, c)), "total": size(total), "made": E(made),
       "style": style, "repo": REPO, "tag": E(tag), "list": E(link(tag, c["prefix"] + ".json")), "cc": E(c["prefix"]),
       "rows": "\n    ".join(rows), "title": E(title), "desc": E(desc), "url": url, "og": og, "alt": E(alt), "ld": ld, "also": also,
       "status": status(c["prefix"]),
       "spacing": "The lines are every %d meters, with every %d meters marked, and each line has its height in meters and in feet. " % (c["interval_m"], 5 * c["interval_m"]) if c.get("interval_m") else ""}


# ---------- the list of all countries ----------

# what a territory with a list of its own is, and of which country
FRANCE, UK, NL = "France", "United Kingdom", "Netherlands"
STATUS = {**{c: "overseas department of " + FRANCE for c in ("gp", "mq", "gf", "re", "yt")},
          **{c: "overseas collectivity of " + FRANCE for c in ("pm", "pf", "wf", "bl")},
          "mf": "the island: Saint Martin, an overseas collectivity of France, and Sint Maarten, a country in the Kingdom of the Netherlands",
          "nc": "territory of " + FRANCE, "tf": "overseas territory of " + FRANCE, "cp": "overseas possession of " + FRANCE,
          **{c: "British overseas territory" for c in ("ai", "bm", "io", "vg", "ky", "fk", "gi", "ms", "pn", "gs", "tc")},
          "sh": "with Ascension and Tristan da Cunha, a British overseas territory",
          **{c: "British Crown dependency" for c in ("gg", "je", "im")},
          "aw": "country in the Kingdom of the Netherlands", "cw": "country in the Kingdom of the Netherlands",
          "bq": "special municipalities of the Netherlands",
          "gl": "self-governing part of the Kingdom of Denmark", "fo": "self-governing part of the Kingdom of Denmark",
          "sj": "part of Norway", "bv": "dependency of Norway", "hm": "external territory of Australia",
          "tk": "territory of New Zealand", "ck": "self-governing, in free association with New Zealand",
          **{c: "sovereignty disputed" for c in ("eh", "ps", "tw", "xa", "xc", "xk", "xo", "xs", "xt")},
          "nu": "self-governing, in free association with New Zealand", "um": "territories of the United States"}
# places people look for that are in another list, as their source has them
WITHIN = {"Åland Islands": "fi", "American Samoa": "us", "Christmas Island": "au", "Cocos (Keeling) Islands": "au", "Guam": "us", "Hong Kong": "cn",
          "Macau": "cn", "Norfolk Island": "au", "Northern Mariana Islands": "us", "Puerto Rico": "us", "Sint Maarten": "mf",
          "United States Virgin Islands": "us"}


def plain(name):
    """A name as it is put in order: without accents."""
    return unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower()


def world_map(every):
    """The front page's map of the world: a released country leads to its page, another to its line in the list."""
    w = json.load(open(os.path.join(ROOT, "tools", "worldmap.json")))
    done = {c["prefix"]: c for c in every}
    shapes = []
    for cc, x in sorted(w["lands"].items(), key=lambda l: "dot" in l[1]):          # the small ones on top
        name = json.load(open(os.path.join(ROOT, "country", cc, "country.json")))["name"]
        if cc in done:
            n, total, _ = summary(done[cc])
            to, say, more = "/country/%s/" % cc, "%s: %s, %s" % (name, count(n, done[cc]), size(total)), ' class="c%d"' % x["c"]
        else:
            to, say, more = "/countries/#%s" % cc, "%s: not released yet" % name, ' class="h%d" tabindex="-1"' % x["c"]
        shapes.append('<a data-cc="%s" href="%s"%s aria-label="%s"><title>%s</title>%s%s</a>' % (
            cc, to, more, E(say), E(say), '<path d="%s"/>' % x["d"] if x["d"] else "", '<circle cx="%d" cy="%d" r="6"/>' % tuple(x["dot"]) if "dot" in x else ""))
    return """<!-- map -->
  <section class="world" aria-label="Map of the world">
    <div class="maps"><button type="button" data-map="globe" aria-pressed="true">Globe</button><button type="button" data-map="flat" aria-pressed="false">Flat map</button></div>
    <script>(function (w) { let k = null; try { k = localStorage.getItem('map'); } catch (e) { } w.classList.add('js'); if (k !== 'flat') w.classList.add('round'); else w.querySelectorAll('[data-map]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.map === k))); })(document.querySelector('.world'));</script>
    <div class="ball"><canvas id="globe" tabindex="0" role="img" aria-label="A globe of the countries. Drag it, or use the arrow keys, to turn it. The flat map and the Countries page have the same links."></canvas>
      <div class="turn"><button type="button" data-globe="in" aria-label="Zoom in">+</button><button type="button" data-globe="out" aria-label="Zoom out">−</button><button type="button" data-globe="up" aria-label="Turn north up" title="North up">N</button></div></div>
    <div class="slide"><svg viewBox="-4 -4 %d %d" role="group" aria-label="Choose a country on the map">
    <defs>%s</defs>
    <path class="sea" d="%s"/>
    %s
    </svg></div>
    <p id="where">Click on the map to go to that country. Shaded means it is in progress and on track to be completed.</p>
  </section>
  <!-- /map -->""" % (w["size"][0] + 8, w["size"][1] + 8, "".join(
        '<pattern id="h%d" class="c%d" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7"/><path d="M0 0V7"/></pattern>' % (i, i)
        for i in sorted({x["c"] for x in w["lands"].values()})), w["edge"], "\n    ".join(shapes))


def countries_page(every, all_, style):
    done = {c["prefix"]: c for c in every}
    names = {}
    for f in glob.glob(os.path.join(ROOT, "country", "*", "country.json")):
        c = json.load(open(f))
        names[c["prefix"]] = c["name"]
    items = []
    for cc, name in names.items():
        note = '<span class="what">%s</span>' % E(STATUS[cc]) if cc in STATUS else ""
        if cc in done:
            n, total, _ = summary(done[cc])
            items.append((plain(name), '<a href="/country/%s/">%s</a>%s<span class="size">%s · %s</span>' % (cc, E(name), note, E(count(n, done[cc])), size(total)), cc))
        else:
            items.append((plain(name), '%s%s<span class="size">Not released yet</span>' % (E(name), note), cc))
    for name, cc in WITHIN.items():
        own = next((d for d in all_.get(cc, {}).values() if plain(d["facts"]["name"]) == plain(name)), None)
        to = "/country/%s/" % cc + (own["slug"] + "/" if own and own["slug"] else "")
        see = '<a href="%s">%s</a>' % (to, E(names[cc])) if cc in done else E(names[cc])
        items.append((plain(name), '%s<span class="size">See %s</span>' % ('<a href="%s">%s</a>' % (to, E(name)) if own else E(name), see), ""))
    letters = {}
    for key, html_, cc in sorted(items):
        letters.setdefault(key[0].upper(), []).append((html_, cc))
    url = BASE + "/countries/"
    title = "Countries A to Z: free contour lines"
    desc = "Every country and territory in alphabetical order, with the ones whose contour lines can be downloaded now. Free, CC BY 4.0."
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Contournado", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Countries", "item": url}]},
        {"@type": "CollectionPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc, "inLanguage": "en-US",
         "isPartOf": {"@id": BASE + "/#website"}, "breadcrumb": {"@id": url + "#breadcrumb"},
         "mainEntity": {"@type": "ItemList", "itemListElement": [
             {"@type": "ListItem", "position": i + 1, "name": c["name"], "url": "%s/country/%s/" % (BASE, c["prefix"])}
             for i, c in enumerate(sorted(every, key=lambda c: plain(c["name"])))]}}]}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="%(url)s">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Contournado">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(url)s">
<meta property="og:locale" content="en_US">
<meta property="og:image" content="%(base)s/img/og/home.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f6f1e9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#1c1915" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-48.png" type="image/png" sizes="48x48">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<script type="application/ld+json">
%(ld)s
</script>
<style>%(style)s
  header.page { padding: 2.5em 1.2em 2em; } .back { margin: 0 0 1em; }
  .find { width: 100%%; max-width: 24em; padding: 0.55em 0.7em; font: inherit; border: 1px solid var(--line); border-radius: 8px; background: var(--card); color: var(--ink); box-sizing: border-box; }
  .letters { display: flex; flex-wrap: wrap; gap: 0.2em; } .letters a { padding: 0.3em 0.55em; text-decoration: none; font-weight: 600; }
  .az { list-style: none; margin: 0; padding: 0; } .az li { display: flex; flex-wrap: wrap; gap: 0 0.7em; align-items: baseline; padding: 0.4em 0; border-bottom: 1px solid var(--line); }
  .az li:target { background: var(--card); outline: 2px solid var(--brown); outline-offset: 0.2em; scroll-margin-top: 6em; }
  .az li[hidden] { display: none; } .what, .size { color: var(--soft); font-size: 0.9em; } .size { margin-left: auto; }
  section h2 { margin: 1.4em 0 0.2em; }
</style>
</head>
<body>
<header class="page">
  <p class="back"><a href="/">Contournado</a></p>
  <h1>Countries</h1>
  <p class="tag">Every country and territory, A to Z. Contour lines for %(ready)d can be downloaded now; the others are added as they are finished.</p>
</header>
<main>
  <p><input class="find" type="search" placeholder="Type to find one" aria-label="Find a country" id="find"></p>
  <nav class="letters" aria-label="Letters">%(letters)s</nav>
  %(sections)s
</main>
<footer><p>Contournado · data CC BY 4.0 · code GPL-3.0 · <a href="/about/">About</a> · <a href="https://github.com/%(repo)s">GitHub</a></p></footer>
<script>
  document.getElementById('find').addEventListener('input', function () {
    const bare = t => t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(), q = bare(this.value.trim());
    document.querySelectorAll('.az li').forEach(li => { li.hidden = !li.dataset.q.includes(q); });
    document.querySelectorAll('main section').forEach(s => { s.hidden = !s.querySelector('li:not([hidden])'); });
  });
</script>
</body>
</html>
""" % {"title": E(title), "desc": E(desc), "url": url, "base": BASE, "ld": ld, "style": style, "ready": len(every), "repo": REPO,
       "letters": "".join('<a href="#%s">%s</a>' % (x, x) for x in sorted(letters)),
       "sections": "\n  ".join('<section id="%s"><h2>%s</h2><ul class="az">\n    %s\n  </ul></section>' % (
           x, x, "\n    ".join('<li%s data-q="%s">%s</li>' % (' id="%s"' % cc if cc else "", E(plain(re.sub(r"<[^>]+>", " ", h).split("Not released")[0])), h) for h, cc in letters[x])) for x in sorted(letters))}


# ---------- the districts' pages ----------

MI, FT, KM2 = 1.609344, 0.3048, 2.58998811


def slug(name):
    s = unicodedata.normalize("NFKD", name.replace("ß", "ss").replace("ø", "o").replace("Ø", "O").replace("ł", "l").replace("Ł", "L").replace("đ", "d").replace("Đ", "D")
                              .replace("æ", "ae").replace("Æ", "Ae").replace("ı", "i").replace("ð", "d").replace("þ", "th")).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"['\u2019]", "", s).lower()).strip("-")


def status(cc):
    return E(STATUS[cc][0].upper() + STATUS[cc][1:] + ". ") if cc in STATUS else ""


def alone(c):
    """A country that is one area: what a district has on a page of its own is on the country's page."""
    return c.get("areas") == "area"


def districts(c):
    """{code: {"facts", "slug", "rows"}}: the districts of a country that are released whole and have their statistics."""
    out, parts = {}, {}
    for r in c["rows"]:
        parts.setdefault((r.get("part_of") or {}).get("code") or r["code"], []).append(r)
    for code, rows in parts.items():
        f = os.path.join(ROOT, "country", c["prefix"], "facts", code + ".json")
        if os.path.exists(f) and os.path.exists(os.path.join(SITE, "img", "map", code + ".jpg")):
            out[code] = {"facts": json.load(open(f, encoding="utf-8")), "rows": rows}
    names = [slug(d["facts"]["name"]) for d in out.values()]
    for code, d in out.items():
        s = slug(d["facts"]["name"])
        d["slug"] = "" if alone(c) else s if s and names.count(s) == 1 else code
    return out


def num(v, digits=0):
    return format(round(v, digits) if digits else int(round(v)), ",")


def two(us, metric):
    """A value in both units; the page's switch shows one of them."""
    return '<span class="us">%s</span><span class="me">%s</span>' % (us, metric)


def few(v):
    """Digits for a small or a large number: 0.42, 3.1, 1,234."""
    return num(v, 2) if v < 1 else num(v, 1) if v < 100 else num(v)


def height(m):
    side = lambda v: "above" if v >= 0.5 else "below" if v <= -0.5 else ""
    say = lambda v, u: "%s %s %s sea level" % (num(abs(v)), u, side(v)) if side(v) else "sea level"
    return two(say(m / FT, "ft"), say(m, "m"))


def square(km2):
    return two(few(km2 / KM2) + " sq mi", few(km2) + " km²")


def length(km):
    return two(num(km / MI) + " mi", num(km) + " km")


def place_link(at):
    return '<a href="https://www.openstreetmap.org/?mlat=%s&amp;mlon=%s#map=14/%s/%s" rel="noopener">%.4f° %s, %.4f° %s</a>' % (
        at[1], at[0], at[1], at[0], abs(at[1]), "N" if at[1] >= 0 else "S", abs(at[0]), "E" if at[0] >= 0 else "W")


def words(items):
    return items[0] if len(items) == 1 else " and ".join(items) if len(items) == 2 else ", ".join(items[:-1]) + ", and " + items[-1]


SINGULAR = {"counties": "county", "parishes": "parish", "municipios": "municipio", "boroughs": "borough", "districts": "district", "islands": "island",
            "municipalities": "municipality", "independent cities": "independent city", "planning regions": "planning region", "economic regions": "economic region"}


NONE = "Information not available"


def references(f, c):
    """[(key, HTML)]: where the figures of a district come from, in the order they are numbered."""
    cc, o = c["prefix"], c.get("outline", {}).get("credit", {})
    a = lambda url, text: '<a href="%s" rel="noopener">%s</a>' % (E(url), E(text))
    geob = "https://www.geoboundaries.org/"
    out = [("wikidata", "Wikidata, %s. CC0." % a("https://www.wikidata.org/wiki/" + f["wikidata"], "%s (%s)" % (f["name"], f["wikidata"])))] if f.get("wikidata") else []
    if "usgs" in (f["high"].get("from"), f["low"].get("from")):
        out.append(("usgs", "U.S. Geological Survey, %s. Public domain." % a("https://www.usgs.gov/educational-resources/highest-and-lowest-elevations", "Highest and Lowest Elevations")))
    if f["high"].get("from") == "yearbook":
        out.append(("yearbook", "Statistics Canada, %s, for the name of the highest point." % a("https://www66.statcan.gc.ca/eng/1990/199000310021_Tables.pdf", "Canada Year Book 1990, table 1.2, Principal heights in each province and territory")))
    if f.get("towns") or cc in ("us", "ca"):
        out.append(("people", {"us": "U.S. Census Bureau, %s. Public domain." % a("https://www.census.gov/programs-surveys/popest.html", "Population Estimates Program, July 1, 2025"),
                               "ca": "Statistics Canada, %s. Statistics Canada Open Licence." % a("https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=9810000201", "2021 Census of Population, table 98-10-0002-01")}.get(cc, "")))
    out.append(("outline", "U.S. Census Bureau, %s. Public domain." % a("https://www.census.gov/geographies/mapping-files/time-series/geo/cartographic-boundary.html", "Cartographic Boundary Files, 2024") if cc == "us"
                else "%s. %s." % (a(o.get("url") or geob, o.get("name", "geoBoundaries").rstrip(".")), E(str(o.get("license", "")).rstrip(".")))))
    if cc == "us" and any(n[2] != cc for n in f.get("neighbors", [])):
        out.append(("geob", "geoBoundaries, %s." % a(geob, "outlines of the neighboring countries' districts")))
    if cc != "us" and f.get("subdivisions"):
        out.append(("subs", "geoBoundaries, %s." % a(geob, "second-level divisions (ADM2)")))
    out.append(("height", "Measured from the elevation data in this download: %s." % a("https://mapterhorn.com/attribution", "Mapterhorn and its sources")))
    if f.get("km"):
        out.append(("osm", "© %s, data of %s. Open Database License." % (a("https://www.openstreetmap.org/copyright", "OpenStreetMap contributors"), E(f["osm_date"]))))
    return [x for x in out if x[1]]


_names = {}


def country_name(cc):
    if cc not in _names:
        _names[cc] = PLACES.get(cc, {}).get("short") or json.load(open(os.path.join(ROOT, "country", cc, "country.json"), encoding="utf-8"))["name"]
    return _names[cc]


def borders(f, cc, all_):
    """(districts of the same country, [(country, its districts)]) that a district borders on land, as links where they
    have a page; a country without districts of its own here stands alone."""
    home, abroad = [], {}
    for code, name, other in f.get("neighbors", []):
        t = (all_.get(other) or {}).get(code)
        label = '<a href="/country/%s/%s/">%s</a>' % (E(other), t["slug"], E(name)) if t else E(name)
        if other == cc:
            home.append(label)
        else:
            v = abroad.setdefault('<a href="/country/%s/">%s</a>' % (E(other), E(country_name(other))) if other in all_ else E(country_name(other)), [])
            if not code.endswith("-all"):
                v.append(label)
    return home, sorted(abroad.items(), key=lambda x: re.sub(r"<[^>]*>", "", x[0]))


def fact_rows(f, c, all_):
    number = {k: i for i, (k, _) in enumerate(references(f, c), 1)}
    rows = []

    def add(label, value, *keys):
        marks = "".join('<sup><a href="#ref-%d">[%d]</a></sup>' % (number[k], number[k]) for k in keys if k in number) if value else ""
        rows.append('<tr><th scope="row">%s</th><td>%s%s</td></tr>' % (label, value or '<span class="none">%s</span>' % NONE, marks))

    caps, t, k = f.get("capital"), f.get("towns"), f.get("km") or {}
    add("Capital" if not caps or len(caps) == 1 else "Capitals", E(words(caps)) + (", outside the area" if f.get("capital_outside") else "") if caps else "", "wikidata")
    add("Subdivisions", E(words(["%s %s" % (num(len(n)), SINGULAR.get(kind, kind) if len(n) == 1 else kind) for kind, n in f["subdivisions"]])) if f.get("subdivisions") else "",
        "outline" if c["prefix"] == "us" else "subs")
    home, abroad = borders(f, c["prefix"], all_)
    ref_borders = ["outline"] + (["geob"] if "geob" in number else [])
    if not alone(c):
        add("Borders within " + ("the " if PLACES.get(c["prefix"], {}).get("the") else "") + E(place(c)["short"]), words(home) if home else "None", "outline")
    add("Borders with other countries", "; ".join("%s (%s)" % (k, words(v)) if v else k for k, v in abroad) if abroad else "None", *ref_borders)
    office = "people" if "people" in number else "wikidata"
    add("Municipalities", num(t["count"]) if t and not t.get("partly") else "", office)
    add("Largest municipality", "%s, %s people" % (E(t["largest"][1]), num(t["largest"][0])) if t else "", office)
    if t and t["count"] > 1:
        more = t.get("as_small", [])
        people = "%s %s" % (num(t["smallest"][0]), "person" if t["smallest"][0] == 1 else "people")
        add("Smallest municipality" if not more else "Smallest municipalities",
            E(words([t["smallest"][1]] + more)) + ", " + people + (" each" if more else "") if len(more) < 4 else "%d with %s each" % (len(more) + 1, people), office)
    elif not t:
        add("Smallest municipality", "")
    add("Population", num(f["population"]) + (" (%s)" % f["population_year"] if f.get("population_year") else "") if f.get("population") else "", office)
    d = f.get("density_km2")
    add("Population density", two(few(d * KM2) + " per sq mi", few(d) + " per km²") if d else "", office, "outline")
    add("Land area" if "land_km2" in f else "Area", square(f["area_km2"]), "outline")
    if f.get("water_km2"):
        add("Water area", square(f["water_km2"]), "outline")
    for key, label in (("high", "Highest point"), ("low", "Lowest point")):
        d = f[key]
        add(label, (E(d["name"]) + ", " if d.get("name") else "") + height(d["m"]) + (" · " + place_link(d["at"]) if key == "high" and d.get("at") else ""),
            *([d["from"]] if d.get("from") else ["osm"] if d.get("name") else []), "height")
    add("Mean elevation", height(f["mean_m"]), "height")
    if f.get("extent_km"):
        ns, ew = f["extent_km"]
        add("Extent", two("%s mi north to south, %s mi west to east" % (num(ns / MI), num(ew / MI)), "%s km north to south, %s km west to east" % (num(ns), num(ew))), "outline")
    for key, what in (("roads", "roads"), ("trails", "trails"), ("tracks", "farm and forest tracks"), ("streams", "rivers and streams"), ("rail", "railways")):
        add(two("Documented miles of " + what, "Documented kilometers of " + what), two(num(k[key] / MI), num(k[key])) if k else "", "osm")
    add("Named peaks", num(f["named_peaks"]) if k else "", "osm")
    return "\n    ".join(rows)


def district_page(c, code, d, all_, every, style):
    f, rows, tag, cc = d["facts"], d["rows"], c["release"], c["prefix"]
    p = place(c)
    name = f["name"]
    one = alone(c)
    url = "%s/country/%s/%s" % (BASE, cc, "" if one else d["slug"] + "/")
    made = max(r.get("made", "") for r in rows)
    total = sum(x.get("bytes", 0) for r in rows for x in r.get("files", []))
    imperial = not c.get("interval_m") and cc == "us"
    ft = lambda m: "%s ft" % num(m / FT) if imperial else "%s m" % num(m)
    title = "%s contour lines and elevation: free download" % name
    if len(title) < 48:
        title = "%s contour lines, elevation, and facts: free download" % name
    hi = f["high"]
    desc = "Free contour lines for %s: vector tiles, GeoPackage, and elevation, %s. Highest point: %s%s. Area, roads, trails, and peaks." % (
        name if one else name + ", " + p["short"], size(total), hi["name"] + ", " if hi.get("name") else "", ft(hi["m"]))
    img = "%s/img/map/%s.jpg" % (BASE, code)
    shown = ["the capital, " + f["capital"][0]] if f.get("capital") and not f.get("capital_outside") else []
    if f.get("towns"):
        shown += ["the largest municipality, " + f["towns"]["largest"][1], "the smallest, " + f["towns"]["smallest"][1]]
    shown.append("the highest point" + (", " + hi["name"] if hi.get("name") else ""))
    alt = "Relief map of %s with contour lines, showing %s." % (name, "; ".join(shown[:-1]) + ("; and " if len(shown) > 1 else "") + shown[-1])
    # prose, so that the page can be read and not only looked things up in
    say = [] if one else ["%s is %s of %s." % (E(name) + (", also called %s," % E(f["also"]) if f.get("also") else ""), ("a " if p["by"][0] not in "aeiou" else "an ") + p["by"] if " or " not in p["by"] else "part", E(p["of"]))]
    home, abroad = borders(f, cc, all_)
    if home or abroad:
        out = words(["%s (%s)" % (k, words(v)) if v else k for k, v in abroad]) if abroad else ""
        text = ("%s borders " % E(name) if one else "It borders ") + (words(home) + (", and also " if out else "") if home else "") + out
        say.append(text + ".")
    if hi.get("name"):
        say.append("%s land rises from %s%s to %s at %s." % ("Its" if say else "The", height(f["low"]["m"]), " at " + ("the " if re.search(r"Ocean|Sea$|^Gulf|^Bay of|Gulf$|River$", f["low"]["name"]) else "") + E(f["low"]["name"]) if f["low"].get("name") else "", height(hi["m"]), E(hi["name"])))
    else:
        say.append("%s land rises from %s to %s." % ("Its" if say else "The", height(f["low"]["m"]), height(hi["m"])))
    if c.get("interval_m"):
        say.append("The contour lines here are every %d meters, with every %d meters marked, and carry their heights in meters and in feet." % (c["interval_m"], 5 * c["interval_m"]))
    else:
        say.append("The contour lines here are every 20 feet, with every 100 feet marked, and carry their heights in feet and in meters.")
    table = []
    for r in rows:
        by = {k: next((x for x in r.get("files", []) if x["name"].endswith(k)), None) for k, _ in KINDS}
        table.append("<tr><td>%s</td>%s</tr>" % (E(r["name"]), "".join('<td><a href="%s">%s</a></td>' % (E(link(tag, x["name"])), size(x.get("bytes", 0))) if x else "<td></td>" for x in by.values())))
    refs = '<h2 id="references">References</h2>\n  <ol class="refs">\n    %s\n  </ol>' % "\n    ".join('<li id="ref-%d">%s</li>' % (i, h) for i, (_, h) in enumerate(references(f, c), 1))
    ref = {k: '<sup><a href="#ref-%d">[%d]</a></sup>' % (i, i) for i, (k, _) in enumerate(references(f, c), 1)}
    peaks = ""
    if f.get("summits"):
        n = len(f["summits"])
        peaks = """<h2>Highest %s</h2>
  <div class="scroll"><table>
    <tr><th></th><th>Name</th><th>Height above sea level</th><th>Coordinates</th></tr>
    %s
  </table></div>
  <p class="note">Each is at least 1 kilometer (0.6 mile) from any higher ground in %s. Heights are measured from the elevation data, so they can differ from surveyed ones, most on sharp summits, and a mine's heap or a landfill can be among them.%s%s Names: OpenStreetMap%s and %s.%s</p>""" % (
            "%d points" % n if n > 1 else "point",
            "\n    ".join("<tr><td>%d</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (i, E(x["name"]) if x.get("name") else '<span class="none">No name documented</span>',
                                                                                  two(num(x["m"] / FT) + " ft", num(x["m"]) + " m"), place_link(x["at"])) for i, x in enumerate(f["summits"], 1)),
            E(name), ref.get("height", ""), "" if cc in ("us", "ca") else " The outline is simplified, so a summit right on the border can fall outside it.", ref.get("osm", ""), {"usgs": "USGS", "yearbook": "the Canada Year Book"}.get(hi.get("from"), "Wikidata"), ref.get(hi.get("from") or "wikidata", ""))
    subs = "".join("<h2>%s of %s</h2>\n  <p>%s.%s</p>\n  " % (E(kind[:1].upper() + kind[1:]), E(name), E(words(names)), ref.get("outline" if cc == "us" else "subs", "")) for kind, names in f.get("subdivisions", []) if len(names) <= 260)
    live = ""
    if f.get("sample") and os.path.exists(os.path.join(SITE, "data", code + ".pmtiles")):
        at = f["sample"]
        live = """<h2>See the contour lines</h2>
  <p>The released contour lines%s, live: zoom in for every line. The download covers all of %s like this.</p>
  <div id="live" data-at="%s,%s" data-tiles="/data/%s.pmtiles">Loading the map…</div>""" % (" around " + E(at["name"]) if at.get("name") else "", E(name), at["at"][0], at["at"][1], code)
    counted = ("  <p class=\"note\">Documented roads, trails, and tracks are the ones mapped in OpenStreetMap. Roads run from motorways to residential streets, with a divided highway counted once; "
               "driveways and service roads are not counted. Trails are paths, footpaths, bridleways, and cycleways, not sidewalks.</p>\n") if f.get("km") else ""
    if f.get("towns"):
        counted += '  <p class="note">Municipalities are the ones with a government of their own and at least one resident, by population in %s.</p>\n' % f["towns"]["year"]
    org, where = {"@id": ORG_ID}, {"@type": "Place" if one else "AdministrativeArea", "name": name, **({} if one else {"containedInPlace": {"@type": "Country", "name": c["name"]}}),
                                   "geo": {"@type": "GeoShape", "box": "%s %s %s %s" % (f["bounds"][1], f["bounds"][0], f["bounds"][3], f["bounds"][2])}}
    if f.get("wikidata"):
        where["sameAs"] = "https://www.wikidata.org/wiki/" + f["wikidata"]
    graph = [
        {"@type": "Organization", "@id": ORG_ID, "name": "Incognati", "url": "https://incognati.com/", "email": "incognati@incognati.com"},
        {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": "Contournado", "inLanguage": "en-US", "publisher": org},
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Contournado", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Countries", "item": BASE + "/countries/"},
            {"@type": "ListItem", "position": 3, "name": p["short"], "item": "%s/country/%s/" % (BASE, cc)}] + ([] if one else [
            {"@type": "ListItem", "position": 4, "name": name, "item": url}])},
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc, "inLanguage": "en-US", "isPartOf": {"@id": BASE + "/#website"},
         "publisher": org, "primaryImageOfPage": {"@type": "ImageObject", "url": img, "width": 1200, "height": 630, "caption": alt}, "dateModified": made,
         "breadcrumb": {"@id": url + "#breadcrumb"}, "mainEntity": {"@id": url + "#dataset"}},
        {"@type": "Dataset", "@id": url + "#dataset", "name": "Contour lines of " + (name if one else "%s, %s" % (name, p["short"])),
         "description": "Contour lines for %s, as vector tiles (PMTiles) and a GeoPackage, with the elevation they were made from. %s in all." % (name if one else "%s, %s" % (name, c["name"]), size(total)),
         "url": url, "license": LICENSE, "isAccessibleForFree": True, "creator": org, "publisher": org, "spatialCoverage": where, "dateModified": made, "inLanguage": "en-US",
         "keywords": KEYWORDS + ([name] if one else [name, p["short"]]) + ([f["also"]] if f.get("also") else []), "measurementTechnique": MEASURE, "citation": CREDIT + p["credit"], "isBasedOn": p["based_on"],
         "isPartOf": {"@id": BASE + "/#contours" if one else "%s/country/%s/#dataset" % (BASE, cc)}, "image": img,
         "distribution": [x for r in rows for x in downloads(tag, r, r["name"])]}]
    head = {"title": E(title), "desc": E(desc), "url": url, "img": img, "alt": E(alt), "style": style, "units": "us" if imperial else "metric",
            "ld": json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")}
    return """<!DOCTYPE html>
<html lang="en" data-units="%(units)s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="%(url)s">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Contournado">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(url)s">
<meta property="og:locale" content="en_US">
<meta property="og:image" content="%(img)s">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="%(alt)s">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f6f1e9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#1c1915" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-48.png" type="image/png" sizes="48x48">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<script>try { var u = localStorage.getItem('units'); if (u === 'us' || u === 'metric') document.documentElement.dataset.units = u; } catch (e) {}</script>
<script type="application/ld+json">
%(ld)s
</script>
<style>%(style)s
  header.page { padding: 2.5em 1.2em 2em; } .back { margin: 0 0 1em; } .scroll { overflow-x: auto; }
  [data-units="us"] .me, [data-units="metric"] .us { display: none; }
  .map { display: block; width: 100%%; height: auto; border-radius: 10px; border: 1px solid var(--line); }
  .units { display: inline-flex; border: 1.5px solid var(--brown); border-radius: 8px; overflow: hidden; margin: 0.6em 0; }
  .units button { font: inherit; padding: 0.35em 0.9em; border: 0; background: transparent; color: var(--brown); cursor: pointer; }
  .units button[aria-pressed="true"] { background: var(--brown); color: var(--bg); }
  .facts th { text-align: left; font-weight: 600; width: 45%%; } .note, .refs { color: var(--soft); font-size: 0.9em; } .none { color: var(--soft); }
  sup { font-size: 0.7em; line-height: 0; margin-left: 0.15em; } sup a { text-decoration: none; }
  #live { height: 26em; border: 1px solid var(--line); border-radius: 10px; overflow: hidden; display: grid; place-items: center; background: var(--card); color: var(--soft); }
  #live.maplibregl-map { display: block; color: #222; }
</style>
</head>
<body>
""" % head + """<header class="page">
  <p class="back"><a href="/">Contournado</a> › <a href="/countries/">Countries</a>%(up)s</p>
  <h1>%(name)s</h1>
  <p class="tag">%(status)sContour lines, elevation, and facts. Free to download, %(total)s in all.</p>
  <a class="btn" href="#download">Download</a>
</header>
<main>
  <img class="map" src="/img/map/%(code)s.jpg" width="1200" height="630" alt="%(alt)s">
  <p>%(say)s</p>
  <div class="units" role="group" aria-label="Units"><button type="button" data-set-units="us">Imperial</button><button type="button" data-set-units="metric">Metric</button></div>
  <h2>%(name)s in numbers</h2>
  <div class="scroll"><table class="facts">
    %(facts)s
  </table></div>
%(counted)s  %(live)s
  <h2 id="download">Download</h2>
  <div class="scroll"><table>
    <tr><th>Area</th><th>Vector tiles</th><th>GeoPackage</th><th>Elevation</th></tr>
    %(table)s
  </table></div>
  <p>Vector tiles (PMTiles) are for web maps and apps, the GeoPackage is for QGIS and other GIS programs, and the elevation file is what the lines were made from. See <a href="/examples/">examples of the layers over common maps</a>. Made %(made)s.</p>
  %(peaks)s
  %(subs)s<p>We believe fundamental information about the Earth should be free. If Contournado has been useful to you, please support the work with a donation on <a href="https://ko-fi.com/X3U521F6CP" target="_blank" rel="noopener">Ko-fi</a>.</p>
  %(refs)s
  <p class="note">The contour lines are CC BY 4.0, with credit: <em>%(credit)s</em>.</p>
</main>
<footer><p>Contournado · data CC BY 4.0 · code GPL-3.0 · <a href="/about/">About</a> · <a href="https://github.com/%(repo)s">GitHub</a></p></footer>
<script src="/district.js" defer></script>
</body>
</html>
""" % {"up": "" if one else ' › <a href="../">%s</a>' % E(p["short"]), "status": status(cc) if one else "", "name": E(name), "total": size(total), "code": code, "alt": E(alt), "say": " ".join(say), "facts": fact_rows(f, c, all_), "counted": counted,
       "live": live, "table": "\n    ".join(table), "made": E(made), "peaks": peaks, "subs": subs, "refs": refs, "credit": CREDIT, "repo": REPO}


CREDIT = "Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data"


def md(s):
    """Text for a Markdown table cell."""
    return str(s).replace("|", "\\|").replace("\n", " ")


def readme(c):
    """country/<cc>/README.md: what GitHub shows under the folder's files."""
    n, total, made = summary(c)
    tag, cc = c["release"], c["prefix"]
    rows = []
    for r in c["rows"]:
        cells = []
        for k, _ in KINDS:
            f = next((f for f in r.get("files", []) if f["name"].endswith(k)), None)
            cells.append("[%s](%s) (%s)" % (f["name"], link(tag, f["name"]), size(f.get("bytes", 0))) if f else "")
        rows.append("| %s (`%s`) | %s | %s |" % (md(r["name"]), md(r["code"]), " | ".join(cells), md(r.get("made", ""))))
    return """# Contour lines: %(name)s

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [%(tag)s](https://github.com/%(repo)s/releases/tag/%(tag)s)
- The web page: https://contournado.com/country/%(cc)s/
- For programs: [%(cc)s.json](%(list)s), every area and file with its size and SHA-256

%(count)s, %(total)s in all, updated %(made)s, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
%(rows)s

Contour lines: CC BY 4.0, with credit: *%(credit)s*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
""" % {"name": c["name"], "tag": tag, "repo": REPO, "cc": cc, "list": link(tag, cc + ".json"), "count": count(n, c)[:1].upper() + count(n, c)[1:],
       "total": size(total), "made": made, "rows": "\n".join(rows), "credit": CREDIT}


def index_readme(every):
    """country/README.md: the countries, each with its folder, release and page."""
    rows = []
    for c in every:
        n, total, made = summary(c)
        rows.append("| [%s](%s/) | %s | %s | %s | [%s](https://github.com/%s/releases/tag/%s) | https://contournado.com/country/%s/ |"
                    % (c["prefix"], c["prefix"], md(c["name"]), md(count(n, c)), size(total), c["release"], REPO,
                       c["release"], c["prefix"]))
    return """# Countries

Each country has a folder named by its two-letter code, and its own release of contour lines. The files are downloads
from the release (GitHub does not keep files over 100 MB in a repository); each folder's README links every one.

| Folder | Country | Areas | Size | Release | Web page |
|---|---|---|---|---|---|
%s

For programs: the catalog [countries.json](https://github.com/%s/releases/download/catalog/countries.json) lists every
country and where its own list is. This file is made by `tools/site.py`.
""" % ("\n".join(rows), REPO)


def git_dates():
    """{path: date of the last commit that changed it}, today for a file with uncommitted changes, of everything in site/."""
    out = {}
    try:
        git = lambda *a: subprocess.run(("git", "-C", ROOT, "-c", "core.quotepath=off") + a, capture_output=True, text=True, check=True).stdout.splitlines()
        day = ""
        for l in git("log", "--no-renames", "--format=@%cs", "--name-only", "--", "site"):
            if l.startswith("@"):
                day = l[1:]
            elif l:
                out.setdefault(l, day)
        for l in git("status", "--porcelain", "--no-renames", "-uall", "--", "site"):
            out[l[3:].strip('"')] = datetime.date.today().isoformat()
    except (OSError, subprocess.CalledProcessError):
        pass
    return out


def sitemap():
    """site/sitemap.xml: every index.html and examples/*.html (not 404.html, not files starting with _)."""
    urls = []
    for f in glob.glob(os.path.join(SITE, "**", "*.html"), recursive=True):
        rel = os.path.relpath(f, SITE).replace(os.sep, "/")
        name = os.path.basename(rel)
        if name.startswith("_") or not (name == "index.html" or rel.startswith("examples/")):
            continue
        url = BASE + "/" + (rel[:-len("index.html")] if name == "index.html" else rel)
        urls.append((url, f))
    urls.sort(key=lambda u: (u[0] != BASE + "/", u[0]))
    dates, today = git_dates(), datetime.date.today().isoformat()
    body = "".join("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n  </url>\n" % (E(u), dates.get(os.path.relpath(f, ROOT).replace(os.sep, "/"), today)) for u, f in urls)
    with open(os.path.join(SITE, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % body)
    return len(urls)


def front_dataset(text, every):
    """In the front page's JSON-LD Dataset of the contour lines: dateModified and hasPart. Nothing else changes."""
    i = text.find('{"@type":"Dataset","@id":"%s/#contours"' % BASE)
    if i < 0:
        return text
    j = text.find('{"@type":"Dataset"', i + 1)
    seg = text[i:j if j > 0 else len(text)]
    made = max(summary(c)[2] for c in every)
    parts = json.dumps([{"@id": "%s/country/%s/#dataset" % (BASE, c["prefix"])} for c in sorted(every, key=lambda c: (c.get("rank", 1e9), c["name"]))], separators=(",", ":"))
    seg = re.sub(r'"dateModified":"[^"]*"', lambda m: '"dateModified":"%s"' % made, seg, count=1)
    seg = re.sub(r'"hasPart":\[[^\]]*\]', lambda m: '"hasPart":' + parts, seg, count=1)
    return text[:i] + seg + (text[j:] if j > 0 else "")


def main():
    front = os.path.join(SITE, "index.html")
    text = open(front, encoding="utf-8").read()
    style = re.search(r"<style>(.*?)</style>", text, re.S).group(1)
    style = re.sub(r"  \.(faq|world) [^\n]*\n", "", style)  # the front page's question-and-answer styles, not used on country pages
    every = countries()
    all_ = {c["prefix"]: districts(c) for c in every}
    for c in every:
        d = os.path.join(SITE, "country", c["prefix"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as fh:
            mine = all_[c["prefix"]]
            fh.write(district_page(c, *next(iter(mine.items())), all_, every, style) if alone(c) and mine else page(c, style, every, mine))
        for code, x in all_[c["prefix"]].items():
            if alone(c):
                continue
            os.makedirs(os.path.join(d, x["slug"]), exist_ok=True)
            with open(os.path.join(d, x["slug"], "index.html"), "w", encoding="utf-8") as fh:
                fh.write(district_page(c, code, x, all_, every, style))
        with open(os.path.join(ROOT, "country", c["prefix"], "README.md"), "w", encoding="utf-8") as fh:
            fh.write(readme(c))
    os.makedirs(os.path.join(SITE, "countries"), exist_ok=True)
    with open(os.path.join(SITE, "countries", "index.html"), "w", encoding="utf-8") as fh:
        fh.write(countries_page(every, all_, style))
    block = ('<!-- countries -->\n  <h2 id="download">Download</h2>\n  <p>Contour lines for %d countries can be downloaded now, one administrative district at a time, '
             'and more are added as they are finished.</p>\n  <p><a class="btn" href="/countries/">Choose a country</a></p>\n  <p>Programs can read the same from the catalog, '
             '<a href="https://github.com/%s/releases/download/catalog/countries.json">countries.json</a>, and each country\'s own list.</p>\n  <!-- /countries -->' % (len(every), REPO))
    if "<!-- countries -->" in text:
        text = re.sub(r"<!-- countries -->.*?<!-- /countries -->", lambda m: block, text, flags=re.S)
    else:
        text = text.replace("<main>\n", "<main>\n  " + block + "\n", 1)
    text = re.sub(r"<!-- map -->.*?<!-- /map -->", lambda m: world_map(every), text, flags=re.S)
    text = front_dataset(text, every)
    with open(front, "w", encoding="utf-8") as fh:
        fh.write(text)
    with open(os.path.join(ROOT, "country", "README.md"), "w", encoding="utf-8") as fh:
        fh.write(index_readme(every))
    print("site: %d countries, %d pages in the sitemap" % (len(every), sitemap()))


if __name__ == "__main__":
    main()
