#!/usr/bin/env python3
"""Make the website's country pages, its sitemap, and the country folders' READMEs from what is released:

    python3 tools/site.py                   (the pages, in every language that is ready)
    python3 tools/site.py --strings fr      (what is to be translated into French: text/fr.json; see tools/words.py)

For every country with released areas (country/<cc>/released/*.json): site/country/<cc>/index.html, its areas in
alphabetical order with each file's size and download link, with the search-engine markup (title, description,
canonical link, Open Graph and Twitter tags, and JSON-LD: breadcrumb, page, and the country's Dataset); on the front
page (site/index.html) the countries in alphabetical order between the <!-- countries --> marks, and, in the JSON-LD
Dataset of the contour lines, its dateModified (the latest "made" date) and the list of country Datasets; and
site/sitemap.xml, every index.html and examples/*.html with its last change from git (today if the file has
uncommitted changes). The look is the front page's own. Commit and push site/ to publish (the Website workflow sends
site/ to GitHub Pages, contournado.com).
"""
import datetime, glob, html, json, os, re, subprocess, sys, unicodedata, zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import words as W
from words import T, N

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
REPO = "Contournado/contournado"
KINDS = (("-contours.pmtiles", "Vector tiles"), ("-contours.gpkg.zip", "GeoPackage"), ("-elevation.pmtiles", "Elevation"))
E = html.escape
BASE = "https://contournado.com"
SAMPLES = "https://contournado.github.io/samples/"      # the live maps' tiles, a repository of its own: a GitHub Pages site may be 1 GB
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
    return W.number("%.1f GB" % (n / 1e9)) if n >= 1e9 else "%d MB" % max(1, round(n / 1e6))


def countries():
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, "country", "*", "country.json"))):
        c = json.load(open(f))
        rows = [json.load(open(p)) for p in glob.glob(os.path.join(os.path.dirname(f), "released", "*.json"))]
        if rows and not c.get("offline"):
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
    return T("the whole country") if a == "area" else T("{n} " + (a if n != 1 else re.sub(r"s$", "", a)), n=n)


def tag_of(r, tag):
    """The release an area's files are in: the country's (tag), unless its record names another (a release holds 1,000 files)."""
    return r.get("release") or tag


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
    tag = tag_of(r, tag)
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
    also = "".join('<a href="../%s/">%s</a> · ' % (E(o["prefix"]), T("{country} contour lines", country=E(N(place(o)["short"])))) for o in [o for o in every if o is not c][:5])
    today = datetime.date.today().isoformat()
    own = W.entry(c["prefix"])
    own = own if own.get("when") in (None, str(n)) else {}
    f = {"total": size(total)}
    title = T("{country} contour lines: free download", country=N(p["short"])) if c.get("areas") == "area" else T("{country} contour lines: free download by " + p["by"], country=N(p["short"]))
    desc = html.unescape(prose(own["lead"], f)) + " " + T("Free to download and use, as vector tiles and GeoPackages. CC BY 4.0.") if own.get("lead") else (
        T("Free contour lines for {country}, {total} in all: vector tiles, GeoPackages, and elevation. CC BY 4.0.", country=the(c["prefix"]), total=size(total)) if c.get("areas") == "area" else
        T("Free contour lines for {count} of {country}, {total} in all: vector tiles, GeoPackages, and elevation for each area. CC BY 4.0.", count=count(n, c), country=the(c["prefix"]), total=size(total)))
    ld, og, alt, url = jsonld(c, p, n, total, made, title, desc, today)
    tag = c["release"]
    rows = []
    for r in c["rows"]:
        by = {k: next((f for f in r.get("files", []) if f["name"].endswith(k)), None) for k, _ in KINDS}
        cells = "".join('<td>%s</td>' % ('<a href="%s">%s</a>' % (E(link(tag_of(r, tag), f["name"])), size(f.get("bytes", 0))) if f else "")
                        for f in by.values())
        rows.append('<tr data-q="%s"><td>%s <span class="code">%s</span></td>%s<td>%s</td></tr>'
                    % (E((r["name"] + " " + r["code"]).lower()),
                       '<a href="%s/">%s</a>' % (mine[whole(r)]["slug"], E(N(r["name"]))) if whole(r) in mine else E(N(r["name"])), E(r["code"]), cells, E(r.get("made", ""))))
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
  <p class="back"><a href="/">Contournado</a> › <a href="/countries/">%(countries)s</a></p>
  <h1>%(name)s</h1>
  <p class="tag">%(lead)s</p>
  <a class="btn" href="https://github.com/%(repo)s/releases/tag/%(tag)s">%(all)s</a>
  <a class="btn alt" href="%(list)s">%(machine)s</a>
</header>
<main>
  <p>%(body)s</p>
  <p><input class="find" type="search" placeholder="%(type)s" aria-label="%(find)s" oninput="var q=this.value.toLowerCase();document.querySelectorAll('tr[data-q]').forEach(function(r){r.hidden=r.dataset.q.indexOf(q)<0})"></p>
  <div class="scroll"><table>
    <tr>%(heads)s</tr>
    %(rows)s
  </table></div>
  <p>%(donate)s</p>
  <p>%(license)s %(terms)s</p>
  <p>%(more)s %(also)s<a href="/#hillshade">%(hillshade)s</a> · <a href="/examples/">%(examples)s</a> · <a href="/examples/serving.html">%(serving)s</a> · <a href="/#faq">%(faq)s</a></p>
</main>
%(foot)s
</body>
</html>
""" % {"name": E(N(c["name"])), "countries": T("Countries"), "repo": REPO, "tag": E(tag), "list": E(link(tag, c["prefix"] + ".json")),
       "lead": prose(own["lead"], f) if own.get("lead") else status(c["prefix"]) + T("Contour lines for {count}, {total} in all.", count=E(count(n, c)), total=size(total)),
       "all": T("All files on GitHub"), "machine": T("File list for programs ({file})", file=E(c["prefix"]) + ".json"),
       "body": "</p>\n  <p>".join([prose(x, f) for x in own.get("body", [])] + [
           T("There are three files for each area: vector tiles for web maps and apps, a GeoPackage for GIS programs, and the elevation the lines were made from.") + (" " + T("Large areas come in pieces.") if any(r.get("part_of") for r in c["rows"]) and not own else "") + " " +
           (T("The lines are {step} apart, with every {index} marked, and have their heights in meters and in feet.", step=T("{n} meters", n=c["interval_m"]), index=T("{n} meters", n=5 * c["interval_m"])) if c.get("interval_m") else
            T("The lines are {step} apart, with every {index} marked, and have their heights in feet and in meters.", step=T("{n} feet", n=20), index=T("{n} feet", n=100))) + " " + T("Last updated {date}.", date=E(made))]),
       "type": T("Type to find one"), "find": T("Find an area"), "heads": "".join("<th>%s</th>" % T(x) for x in ("Area",) + tuple(k for _, k in KINDS) + ("Made",)),
       "donate": donate(), "license": license_line(), "terms": T("The elevation files keep the terms of their sources, which are listed in each area's description (.json)."), "more": T("More:"),
       "hillshade": T("hillshade"), "examples": T("examples of the layers over common maps"), "serving": T("hosting the files and cutting your own area"), "faq": T("questions and answers"),
       "foot": foot(), "style": style, "rows": "\n    ".join(rows), "title": E(title), "desc": E(desc), "url": url, "og": og, "alt": E(alt), "ld": ld, "also": also}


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
          **{c: "sovereignty disputed" for c in ("eh", "ps", "tw", "xa", "xc", "xk", "xo", "xs")},
          "xt": "Occupied Moldova",
          "nu": "self-governing, in free association with New Zealand", "um": "territories of the United States"}
# places people look for that are in another list, as their source has them
WITHIN = {"Åland Islands": "fi", "American Samoa": "us", "Christmas Island": "au", "Cocos (Keeling) Islands": "au", "Guam": "us", "Hong Kong": "cn",
          "Macau": "cn", "Norfolk Island": "au", "Northern Mariana Islands": "us", "Puerto Rico": "us", "Sint Maarten": "mf",
          "United States Virgin Islands": "us", "Crimea": "ua"}


def plain(name):
    """A name as it is put in order: without accents."""
    return unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower()


def world_map(every):
    """The front page's map of the world: a released country leads to its page, another to its line in the list."""
    w = json.load(open(os.path.join(ROOT, "tools", "worldmap.json")))
    done = {c["prefix"]: c for c in every}
    shapes = []
    for cc, x in sorted(w["lands"].items(), key=lambda l: "dot" in l[1]):          # the small ones on top
        about = json.load(open(os.path.join(ROOT, "country", cc, "country.json")))
        name = N(about["name"])
        if cc in done:
            n, total, _ = summary(done[cc])
            to, say, more = "/country/%s/" % cc, "%s: %s, %s" % (name, count(n, done[cc]), size(total)), ' class="c%d"' % x["c"]
        else:
            to, say, more = "/countries/#%s" % cc, T("{name}: not released yet", name=name), ' class="h%d" tabindex="-1"' % x["c"]
        if about.get("offline"):
            to, say = "/country/%s/" % cc, "%s: %s" % (name, T(about["offline"]))
        shapes.append('<a data-cc="%s" href="%s"%s aria-label="%s"><title>%s</title>%s%s</a>' % (
            cc, to, more, E(say), E(say), '<path d="%s"/>' % x["d"] if x["d"] else "", '<circle cx="%d" cy="%d" r="6"/>' % tuple(x["dot"]) if "dot" in x else ""))
    page = """<!-- map -->
  <section class="world" aria-label="@@Map of the world@@">
    <div class="maps"><button type="button" data-map="globe" aria-pressed="true">@@Globe@@</button><button type="button" data-map="flat" aria-pressed="false">@@Flat map@@</button></div>
    <script>(function (w) { let k = null; try { k = localStorage.getItem('map'); } catch (e) { } w.classList.add('js'); if (k !== 'flat') w.classList.add('round'); else w.querySelectorAll('[data-map]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.map === k))); })(document.querySelector('.world'));</script>
    <div class="ball"><canvas id="globe" tabindex="0" role="img" aria-label="@@A globe of the countries. Drag it, or use the arrow keys, to turn it. The flat map and the Countries page have the same links.@@"></canvas>
      <div class="turn"><button type="button" data-globe="in" aria-label="@@Zoom in@@">+</button><button type="button" data-globe="out" aria-label="@@Zoom out@@">−</button><button type="button" data-globe="up" aria-label="@@Turn north up@@" title="@@North up@@">N</button></div></div>
    <div class="slide"><svg viewBox="-4 -4 %d %d" role="group" aria-label="@@Choose a country on the map@@">
    <defs>%s</defs>
    <path class="sea" d="%s"/>
    %s
    </svg></div>
    <p id="where">@@Click on the map to go to that country. Shaded means it is in progress and on track to be completed.@@</p>
  </section>
  <!-- /map -->""" % (w["size"][0] + 8, w["size"][1] + 8, "".join(
        '<pattern id="h%d" class="c%d" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7"/><path d="M0 0V7"/></pattern>' % (i, i)
        for i in sorted({x["c"] for x in w["lands"].values()})), w["edge"], "\n    ".join(shapes))
    return re.sub(r"@@(.*?)@@", lambda m: T(m[1]), page)


def offline():
    """{cc: country.json} of the countries that are taken down ("offline": the sentence that says so on their page)."""
    found = (json.load(open(f)) for f in glob.glob(os.path.join(ROOT, "country", "*", "country.json")))
    return {c["prefix"]: c for c in found if c.get("offline")}


def offline_page(c, style):
    """A country that is taken down: its name and the reason, nothing else."""
    name, url, i = N(c["name"]), "%s/country/%s/" % (BASE, c["prefix"]), c.get("picture")
    contact = "\n  <p>%s</p>" % T(c["contact"]) if c.get("contact") else ""
    picture = ('<figure class="stamp"><img src="%s" width="%d" height="%d" alt="%s"><figcaption>%s</figcaption></figure>'
               % (i["src"], i["width"], i["height"], E(T(i["alt"])), E(T(i["credit"])))) if i else ""
    if c.get("occupied"):
        picture += "\n  <h2 id=\"occupied\">%s</h2>\n  <ul>%s</ul>" % (E(T("Occupied Ukraine")), "".join("<li>%s</li>" % E(T(x)) for x in c["occupied"]))
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s | Contournado</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>%s
  header.page { padding: 2.5em 1.2em 2em; } .back { margin: 0 0 1em; }
  .stamp { max-width: 640px; margin: 1.5em auto; text-align: center; } .stamp img { width: 100%%; height: auto; } .stamp figcaption { color: var(--soft); font-size: 0.9em; margin-top: 0.5em; }
</style>
</head>
<body>
<header class="page">
  <p class="back"><a href="/countries/">%s</a></p>
  <h1>%s</h1>
  <p class="tag">%s</p>%s
</header>
<main>%s</main>
%s
</body>
</html>
""" % (E(name), E(T(c["offline"])), url, style, T("Countries"), E(name), E(T(c["offline"])), contact, picture, foot().replace("<footer>", '<footer class="noaddress">'))


def countries_page(every, all_, style):
    done = {c["prefix"]: c for c in every}
    names, off = {}, set()
    for f in glob.glob(os.path.join(ROOT, "country", "*", "country.json")):
        c = json.load(open(f))
        names[c["prefix"]] = N(c["name"])
        if c.get("offline"):
            off.add(c["prefix"])
    items = []
    for cc, name in names.items():
        note = '<span class="what">%s</span>' % E(T(STATUS[cc])) if cc in STATUS else ""
        if cc in done:
            n, total, _ = summary(done[cc])
            items.append((plain(name), '<a href="/country/%s/">%s</a>%s<span class="size">%s · %s</span>' % (cc, E(name), note, E(count(n, done[cc])), size(total)), cc))
        else:
            items.append((plain(name), '%s%s<span class="size">%s</span>' % ('<a href="/country/%s/">%s</a>' % (cc, E(name)) if cc in off else E(name), note, T("Offline") if cc in off else T("Not released yet")), cc))
    for name, cc in WITHIN.items():
        own = next((d for d in all_.get(cc, {}).values() if plain(d["facts"]["name"]) == plain(name)), None)
        to = "/country/%s/" % cc + (own["slug"] + "/" if own and own["slug"] else "")
        see = '<a href="%s">%s</a>' % (to, E(names[cc])) if cc in done or cc in off else E(names[cc])
        items.append((plain(N(name)), '%s<span class="size">%s</span>' % ('<a href="%s">%s</a>' % (to, E(N(name))) if own else E(N(name)), T("See {country}", country=see)), ""))
    letters = {}
    for key, html_, cc in sorted(items):
        letters.setdefault(key[0].upper(), []).append((html_, cc))
    url = BASE + "/countries/"
    title = T("Countries A to Z: free contour lines")
    desc = T("Every country and territory in alphabetical order, with the ones whose contour lines can be downloaded now. Free, CC BY 4.0.")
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
  .az li[hidden] { display: none; } .what, .size { color: var(--soft); font-size: 0.9em; } .size { margin-inline-start: auto; }
  section h2 { margin: 1.4em 0 0.2em; }
</style>
</head>
<body>
<header class="page">
  <p class="back"><a href="/">Contournado</a></p>
  <h1>%(heading)s</h1>
  <p class="tag">%(tag)s</p>
</header>
<main>
  <p><input class="find" type="search" placeholder="%(type)s" aria-label="%(find)s" id="find"></p>
  <nav class="letters" aria-label="%(abc)s">%(letters)s</nav>
  %(sections)s
</main>
%(foot)s
<script>
  document.getElementById('find').addEventListener('input', function () {
    const bare = t => t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(), q = bare(this.value.trim());
    document.querySelectorAll('.az li').forEach(li => { li.hidden = !li.dataset.q.includes(q); });
    document.querySelectorAll('main section').forEach(s => { s.hidden = !s.querySelector('li:not([hidden])'); });
  });
</script>
</body>
</html>
""" % {"title": E(title), "desc": E(desc), "url": url, "base": BASE, "ld": ld, "style": style, "heading": T("Countries"), "foot": foot(), "type": T("Type to find one"), "find": T("Find a country"), "abc": T("Letters"),
       "tag": T("Every country and territory, A to Z. Contour lines for {n} can be downloaded now; the others are added as they are finished.", n=len(every)),
       "letters": "".join('<a href="#%s">%s</a>' % (x, x) for x in sorted(letters)),
       "sections": "\n  ".join('<section id="%s"><h2>%s</h2><ul class="az">\n    %s\n  </ul></section>' % (
           x, x, "\n    ".join('<li%s data-q="%s">%s</li>' % (' id="%s"' % cc if cc else "", E(plain(re.sub(r"<[^>]+>", " ", h).split(T("Not released yet"))[0].split(T("Offline"))[0])), h) for h, cc in letters[x])) for x in sorted(letters))}


# ---------- the districts' pages ----------

MI, FT, KM2 = 1.609344, 0.3048, 2.58998811


def slug(name):
    s = unicodedata.normalize("NFKD", name.replace("ß", "ss").replace("ø", "o").replace("Ø", "O").replace("ł", "l").replace("Ł", "L").replace("đ", "d").replace("Đ", "D")
                              .replace("æ", "ae").replace("Æ", "Ae").replace("ı", "i").replace("ð", "d").replace("þ", "th")).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"['\u2019]", "", s).lower()).strip("-")


def status(cc):
    return E(T(STATUS[cc][0].upper() + STATUS[cc][1:] + ".") + " ") if cc in STATUS else ""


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
    return W.number(format(round(v, digits) if digits else int(round(v)), ","))


def two(us, metric):
    """A value in both units; the page's switch shows one of them."""
    return '<span class="us">%s</span><span class="me">%s</span>' % (us, metric)


def few(v):
    """Digits for a small or a large number: 0.42, 3.1, 1,234."""
    return num(v, 2) if v < 1 else num(v, 1) if v < 100 else num(v)


def height(m):
    side = lambda v: "above" if v >= 0.5 else "below" if v <= -0.5 else ""
    say = lambda v, u: T("{height} %s sea level" % side(v), height="%s %s" % (num(abs(v)), u)) if side(v) else T("sea level")
    return two(say(m / FT, "ft"), say(m, "m"))


def square(km2):
    return two(few(km2 / KM2) + " sq mi", few(km2) + " km²")


def length(km):
    return two(num(km / MI) + " mi", num(km) + " km")


def place_link(at):
    return '<a href="https://www.openstreetmap.org/?mlat=%s&amp;mlon=%s#map=14/%s/%s" rel="noopener">%.4f° %s, %.4f° %s</a>' % (
        at[1], at[0], at[1], at[0], abs(at[1]), "N" if at[1] >= 0 else "S", abs(at[0]), "E" if at[0] >= 0 else "W")


words = W.join


def pick(code, *texts):
    """One of several ways to say the same, always the same one for a district."""
    return texts[zlib.crc32(code.encode()) % len(texts)]


def prose(text, f, us=None):
    """The text of a district (text/<language>/<cc>.txt) with its figures in both units, or, for a description or a title,
    in one: us is True or False."""
    both = (lambda a, b: a if us else b) if us is not None else two
    ft = lambda v: T("{n} foot" if round(v) == 1 else "{n} feet", n=num(v))
    m = lambda v: T("{n} meter" if round(v) == 1 else "{n} meters", n=num(v))
    mi = lambda v: T("{n} miles", n=num(v))
    km = lambda v: T("{n} kilometers", n=num(v))
    sea = lambda v: both(ft(v / FT), m(v)) if v >= 0 else both(T("{height} below sea level", height=ft(-v / FT)), T("{height} below sea level", height=m(-v)))

    def one(x):
        k, _, v = x[1].partition(":")
        if v:
            a, _, b = v.partition("|")
            a = float(a)
            return both(ft(a), m(float(b or a * FT))) if k == "ft" else both(mi(a), km(float(b or a * MI)))
        if k in ("roads", "trails"):
            return both(mi(f["km"][k] / MI), km(f["km"][k]))
        if k == "ew":
            return both(mi(f["extent_km"][1] / MI), km(f["extent_km"][1]))
        if k == "count":
            return num(f["towns"]["count"])
        if k == "total":
            return f["total"]
        return sea({"high": lambda: f["high"]["m"], "low": lambda: f["low"]["m"], "mean": lambda: f["mean_m"]}[k]() if k in ("high", "low", "mean") else f["summits"][int(k[1:]) - 1]["m"])
    return re.sub(r"\{([a-z0-9:.|]+)\}", one, E(text, quote=False))


SINGULAR = {"counties": "county", "parishes": "parish", "municipios": "municipio", "boroughs": "borough", "districts": "district", "islands": "island",
            "municipalities": "municipality", "independent cities": "independent city", "planning regions": "planning region", "economic regions": "economic region"}


NONE = "Information not available"          # T(NONE) where it is shown


def references(f, c):
    """[(key, HTML)]: where the figures of a district come from, in the order they are numbered."""
    cc, o = c["prefix"], c.get("outline", {}).get("credit", {})
    a = lambda url, text: '<a href="%s" rel="noopener">%s</a>' % (E(url), E(text))
    geob = "https://www.geoboundaries.org/"
    out = [("wikidata", "Wikidata, %s. CC0." % a("https://www.wikidata.org/wiki/" + f["wikidata"], "%s (%s)" % (f["name"], f["wikidata"])))] if f.get("wikidata") else []
    if "usgs" in (f["high"].get("from"), f["low"].get("from")):
        out.append(("usgs", T("U.S. Geological Survey, {work}. Public domain.").replace("{work}", "%s") % a("https://www.usgs.gov/educational-resources/highest-and-lowest-elevations", "Highest and Lowest Elevations")))
    if f["high"].get("from") == "yearbook":
        out.append(("yearbook", T("Statistics Canada, {work}, for the name of the highest point.").replace("{work}", "%s") % a("https://www66.statcan.gc.ca/eng/1990/199000310021_Tables.pdf", "Canada Year Book 1990, table 1.2, Principal heights in each province and territory")))
    if f.get("towns") or cc in ("us", "ca"):
        out.append(("people", {"us": T("U.S. Census Bureau, {work}. Public domain.").replace("{work}", "%s") % a("https://www.census.gov/programs-surveys/popest.html", "Population Estimates Program, July 1, 2025"),
                               "ca": T("Statistics Canada, {work}. Statistics Canada Open Licence.").replace("{work}", "%s") % a("https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=9810000201", "2021 Census of Population, table 98-10-0002-01")}.get(cc, "")))
    out.append(("outline", T("U.S. Census Bureau, {work}. Public domain.").replace("{work}", "%s") % a("https://www.census.gov/geographies/mapping-files/time-series/geo/cartographic-boundary.html", "Cartographic Boundary Files, 2024") if cc == "us"
                else "%s. %s." % (a(o.get("url") or geob, o.get("name", "geoBoundaries").rstrip(".")), E(str(o.get("license", "")).rstrip(".")))))
    if cc == "us" and any(n[2] != cc for n in f.get("neighbors", [])):
        out.append(("geob", "geoBoundaries, %s." % a(geob, T("outlines of the neighboring countries' districts"))))
    if cc != "us" and f.get("subdivisions"):
        out.append(("subs", "geoBoundaries, %s." % a(geob, T("second-level divisions (ADM2)"))))
    out.append(("height", T("Measured from the elevation data in this download: {source}.", source=a("https://mapterhorn.com/attribution", T("Mapterhorn and its sources")))))
    if f.get("km"):
        out.append(("osm", T("© {who}, data of {date}. Open Database License.", who=a("https://www.openstreetmap.org/copyright", T("OpenStreetMap contributors")), date=E(f["osm_date"]))))
    return [x for x in out if x[1]]


_names = {}


def country_name(cc):
    if cc not in _names:
        _names[cc] = PLACES.get(cc, {}).get("short") or json.load(open(os.path.join(ROOT, "country", cc, "country.json"), encoding="utf-8"))["name"]
    return N(_names[cc])


def the(cc):
    """The country in a sentence: "the United States"."""
    return T("the {country}", country=country_name(cc)) if PLACES.get(cc, {}).get("the") else country_name(cc)


def borders(f, cc, all_):
    """(districts of the same country, [(country, its districts)]) that a district borders on land, as links where they
    have a page; a country without districts of its own here stands alone."""
    home, abroad = [], {}
    for code, name, other in f.get("neighbors", []):
        t = (all_.get(other) or {}).get(code)
        label = '<a href="/country/%s/%s/">%s</a>' % (E(other), t["slug"], E(N(name))) if t else E(N(name))
        if other == cc:
            home.append(label)
        else:
            v = abroad.setdefault('<a href="/country/%s/">%s</a>' % (E(other), E(the(other))) if other in all_ else E(the(other)), [])
            if not code.endswith("-all"):
                v.append(label)
    return home, sorted(abroad.items(), key=lambda x: re.sub(r"<[^>]*>", "", x[0]))


def fact_rows(f, c, all_):
    number = {k: i for i, (k, _) in enumerate(references(f, c), 1)}
    rows = []

    def add(label, value, *keys):
        marks = "".join('<sup><a href="#ref-%d">[%d]</a></sup>' % (number[k], number[k]) for k in keys if k in number) if value else ""
        rows.append('<tr><th scope="row">%s</th><td>%s%s</td></tr>' % (label, value or '<span class="none">%s</span>' % T(NONE), marks))

    caps, t, k = f.get("capital"), f.get("towns"), f.get("km") or {}
    add(T("Capital") if not caps or len(caps) == 1 else T("Capitals"), E(words(caps)) + (T(", outside the area") if f.get("capital_outside") else "") if caps else "", "wikidata")
    add(T("Subdivisions"), E(words([T("{n} " + (SINGULAR.get(kind, kind) if len(n) == 1 else kind), n=num(len(n))) for kind, n in f["subdivisions"]])) if f.get("subdivisions") else "",
        "outline" if c["prefix"] == "us" else "subs")
    home, abroad = borders(f, c["prefix"], all_)
    ref_borders = ["outline"] + (["geob"] if "geob" in number else [])
    if not alone(c):
        add(T("Borders within {country}", country=E(the(c["prefix"]))), words(home) if home else T("None"), "outline")
    add(T("Borders with other countries"), "; ".join("%s (%s)" % (k[0].upper() + k[1:] if k[0] != "<" else re.sub(r">(\w)", lambda m: ">" + m[1].upper(), k, count=1), words(v)) if v else k for k, v in abroad) if abroad else T("None"), *ref_borders)
    office = "people" if "people" in number else "wikidata"
    add(T("Municipalities"), num(t["count"]) if t and not t.get("partly") else "", office)
    add(T("Largest municipality"), T("{name}, {n} people", name=E(t["largest"][1]), n=num(t["largest"][0])) if t else "", office)
    if t and t["count"] > 1:
        more = t.get("as_small", [])
        n, one = num(t["smallest"][0]), t["smallest"][0] == 1
        all4 = E(words([t["smallest"][1]] + more))
        add(T("Smallest municipality") if not more else T("Smallest municipalities"),
            T("{count} with {n} person each" if one else "{count} with {n} people each", count=len(more) + 1, n=n) if len(more) >= 4 else
            T("{name}, {n} person each" if one else "{name}, {n} people each", name=all4, n=n) if more else
            T("{name}, {n} person" if one else "{name}, {n} people", name=all4, n=n), office)
    elif not t:
        add(T("Smallest municipality"), "")
    add(T("Population"), num(f["population"]) + (" (%s)" % f["population_year"] if f.get("population_year") else "") if f.get("population") else "", office)
    d = f.get("density_km2")
    add(T("Population density"), two(T("{n} per sq mi", n=few(d * KM2)), T("{n} per km²", n=few(d))) if d else "", office, "outline")
    add(T("Land area") if "land_km2" in f else T("Area // how large it is"), square(f["area_km2"]), "outline")
    if f.get("water_km2"):
        add(T("Water area"), square(f["water_km2"]), "outline")
    for key, label in (("high", T("Highest point")), ("low", T("Lowest point"))):
        d = f[key]
        add(label, (E(d["name"]) + ", " if d.get("name") else "") + height(d["m"]) + (" · " + place_link(d["at"]) if key == "high" and d.get("at") else ""),
            *([d["from"]] if d.get("from") else ["osm"] if d.get("name") else []), "height")
    add(T("Mean elevation"), height(f["mean_m"]), "height")
    if f.get("extent_km"):
        ns, ew = f["extent_km"]
        add(T("Extent"), two(*(T("{a} north to south, {b} west to east", a=a, b=b) for a, b in ((num(ns / MI) + " mi", num(ew / MI) + " mi"), (num(ns) + " km", num(ew) + " km")))), "outline")
    for key, what in (("roads", "roads"), ("trails", "trails"), ("tracks", "farm and forest tracks"), ("streams", "rivers and streams"), ("rail", "railways")):
        add(two(T("Documented miles of " + what), T("Documented kilometers of " + what)), two(num(k[key] / MI), num(k[key])) if k else "", "osm")
    add(T("Named peaks"), num(f["named_peaks"]) if k else "", "osm")
    return "\n    ".join(rows)


def district_page(c, code, d, all_, every, style):
    f, rows, tag, cc = d["facts"], d["rows"], c["release"], c["prefix"]
    p = place(c)
    name = N(f["name"])
    one = alone(c)
    own = W.entry(code)                              # its text in text/<language>/<cc>.txt, if it has one
    path = "/country/%s/%s" % (cc, "" if one else d["slug"] + "/")
    url = BASE + path
    made = max(r.get("made", "") for r in rows)
    total = sum(x.get("bytes", 0) for r in rows for x in r.get("files", []))
    f = {**f, "total": size(total)}
    imperial = not c.get("interval_m") and cc == "us"
    ft = lambda m: "%s ft" % num(m / FT) if imperial else "%s m" % num(m)
    title = T("{name} contour lines and elevation: free download", name=name)
    if len(title) < 48:
        title = T("{name} contour lines, elevation, and facts: free download", name=name)
    hi = f["high"]
    within = name if one else T("{district}, {country}", district=name, country=country_name(cc))
    if own.get("lead"):
        desc = html.unescape(prose(own["lead"], f, imperial)) + " " + T("Free contour lines, GeoPackage, and elevation for {name}, {total}.", name=name, total=size(total))
    elif hi.get("name"):
        desc = T("Free contour lines for {name}: vector tiles, GeoPackage, and elevation, {total}. Highest point: {peak}, {height}. Area, roads, trails, and peaks.", name=within, total=size(total), peak=hi["name"], height=ft(hi["m"]))
    else:
        desc = T("Free contour lines for {name}: vector tiles, GeoPackage, and elevation, {total}. Highest point: {height}. Area, roads, trails, and peaks.", name=within, total=size(total), height=ft(hi["m"]))
    own_map = "%s/%s" % (W.lang, code)               # a map with its lettering in the language, if there is one
    shot = own_map if W.lang != "en" and os.path.exists(os.path.join(SITE, "img", "map", own_map + ".jpg")) else code
    img = "%s/img/map/%s.jpg" % (BASE, shot)
    shown = [T("the capital, {name}", name=f["capital"][0])] if f.get("capital") and not f.get("capital_outside") else []
    if f.get("towns"):
        shown += [T("the largest municipality, {name}", name=f["towns"]["largest"][1]), T("the smallest, {name}", name=f["towns"]["smallest"][1])]
    shown.append(T("the highest point, {name}", name=hi["name"]) if hi.get("name") else T("the highest point"))
    alt = T("Relief map of {name} with contour lines, showing {places}.", name=name, places="; ".join(shown))
    home, abroad = borders(f, cc, all_)
    if own.get("body"):
        say = [prose(x, f) for x in own["body"]]
    else:                                            # prose, so that the page can be read and not only looked things up in
        say = []
        if not one:
            say.append(T("{name}, also called {other}, is part of {country}.", name=E(name), other=E(f["also"]), country=E(the(cc))) if f.get("also") else T("{name} is part of {country}.", name=E(name), country=E(the(cc))))
        near = home + ["%s (%s)" % (k, words(v)) if v else k for k, v in abroad]
        if near:
            say.append(T("{name} borders {places}.", name=E(name), places=words(near)) if one else T("It borders {places}.", places=words(near)))
        low = f["low"].get("name")
        low = T("the {water}", water=E(low)) if low and re.search(r"Ocean|Sea$|^Gulf|^Bay of|Gulf$|River$", low) else E(low or "")
        fill = {"low": height(f["low"]["m"]), "at": low, "high": height(hi["m"]), "peak": E(hi.get("name") or "")}
        say.append(T("The land rises from {low} at {at} to {high} at {peak}." if low and hi.get("name") else "The land rises from {low} to {high} at {peak}." if hi.get("name") else
                     "The land rises from {low} at {at} to {high}." if low else "The land rises from {low} to {high}.", **fill))
        say = [" ".join(say)]
    table = []
    for r in rows:
        by = {k: next((x for x in r.get("files", []) if x["name"].endswith(k)), None) for k, _ in KINDS}
        table.append("<tr><td>%s</td>%s</tr>" % (E(N(r["name"])), "".join('<td><a href="%s">%s</a></td>' % (E(link(tag_of(r, tag), x["name"])), size(x.get("bytes", 0))) if x else "<td></td>" for x in by.values())))
    refs = '<h2 id="references">%s</h2>\n  <ol class="refs">\n    %s\n  </ol>' % (T("References"), "\n    ".join('<li id="ref-%d">%s</li>' % (i, h) for i, (_, h) in enumerate(references(f, c), 1)))
    ref = {k: '<sup><a href="#ref-%d">[%d]</a></sup>' % (i, i) for i, (k, _) in enumerate(references(f, c), 1)}
    peaks = ""
    if f.get("summits"):
        n = len(f["summits"])
        source = {"usgs": "USGS", "yearbook": T("the Canada Year Book")}.get(hi.get("from"), "Wikidata")
        how = T(pick(code,
                     "A point makes this list if nothing within 1 kilometer (0.6 mile) of it in {name} is higher. We measured the heights in the elevation data{h}, so a sharp summit can come out a little lower than its surveyed height, and a landfill or a mine heap can slip in. The names are from OpenStreetMap{o} and {source}{s}.",
                     "Each of these stands at least 1 kilometer (0.6 mile) from anything higher in {name}. The heights come from our elevation data{h} and may differ a little from surveyed ones, mostly on sharp summits. Now and then a mine heap or a landfill gets in. Names: OpenStreetMap{o} and {source}{s}.",
                     "To keep one mountain from filling the whole table, we only list points at least 1 kilometer (0.6 mile) from higher ground in {name}. Heights are measured in the elevation data{h}, not surveyed, so expect small differences, and the odd landfill or mine heap. OpenStreetMap{o} and {source}{s} supplied the names.",
                     "We looked for the highest ground in the elevation data{h} and skipped anything within 1 kilometer (0.6 mile) of a higher point in {name}. That can catch a mine heap or a landfill, and it can miss a few feet on a sharp summit. The names come from OpenStreetMap{o} and {source}{s}."),
                name=E(name), h=ref.get("height", ""), o=ref.get("osm", ""), source=source, s=ref.get(hi.get("from") or "wikidata", ""))
        if cc not in ("us", "ca"):
            how += " " + T("The outline is simplified, so a summit right on the border can fall outside it.")
        peaks = """<h2>%s</h2>
  %s<div class="scroll"><table>
    <tr><th></th><th>%s</th><th>%s</th><th>%s</th></tr>
    %s
  </table></div>
  <p class="note">%s</p>""" % (
            T("Highest {n} points", n=n) if n > 1 else T("Highest point"), "<p>%s</p>\n  " % prose(own["peaks"], f) if own.get("peaks") else "",
            T("Name"), T("Height above sea level"), T("Coordinates"),
            "\n    ".join("<tr><td>%d</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (i, E(x["name"]) if x.get("name") else '<span class="none">%s</span>' % T("No name documented"),
                                                                                  two(num(x["m"] / FT) + " ft", num(x["m"]) + " m"), place_link(x["at"])) for i, x in enumerate(f["summits"], 1)), how)
    subs = "".join("<h2>%s</h2>\n  <p>%s.%s</p>\n  " % (T(kind[:1].upper() + kind[1:] + " of {name}", name=E(name)), E(words(names)), ref.get("outline" if cc == "us" else "subs", "")) for kind, names in f.get("subdivisions", []) if len(names) <= 260)
    live = ""
    if f.get("sample"):
        at = f["sample"]
        first = prose(own["live"], f) if own.get("live") else T("These are the contour lines around {place}.", place=E(at["name"])) if at.get("name") else T("These are some of the contour lines.")
        live = """<h2>%s</h2>
  <p>%s %s</p>
  <div id="live" data-at="%s,%s" data-tiles="%s%s.pmtiles" data-failed="%s">%s</div>""" % (
            T("See the contour lines"), first, T(pick(code + "live", "Zoom in for every line. The download covers all of {name}.", "It's a small sample. The files below cover the whole of {name}.",
                                                      "You can zoom and look around a little here, and the download has the rest of {name}."), name=E(name)),
            at["at"][0], at["at"][1], SAMPLES, code, E(T("The map could not be loaded.")), T("Loading the map…"))
    counted = '  <p class="note">%s</p>\n' % T(pick(code + "km",
        "The road and trail figures come from OpenStreetMap, which is mapped by volunteers, so the real totals are probably somewhat higher. Roads run from highways down to residential streets, and a divided highway counts once. Driveways and service roads are left out. Trails are footpaths, bridleways, and cycleways. Sidewalks don't count.",
        "“Documented” means that somebody has put it in OpenStreetMap. We count roads from highways to residential streets, divided highways once, and leave out driveways and service roads. Trails are footpaths, bridleways, and cycleways, but not sidewalks.",
        "We added up the roads and trails in OpenStreetMap. For roads that's everything from highways to residential streets, with divided highways counted once and no driveways or service roads. For trails it's footpaths, bridleways, and cycleways, without sidewalks.",
        "Roads and trails are counted from OpenStreetMap, and only what people have mapped there is in the totals. Driveways, service roads, and sidewalks are left out, and a divided highway counts once. Footpaths, bridleways, and cycleways all count as trails.")) if f.get("km") else ""
    if f.get("towns"):
        counted += '  <p class="note">%s</p>\n' % T(pick(code + "towns", "A place counts as a municipality if it has its own government and at least one person living in it. The populations are for {year}.",
                                                         "Municipalities are places with a government of their own and at least one resident. Their populations are for {year}."), year=f["towns"]["year"])
    step, index = (T("{n} meters", n=c["interval_m"]), T("{n} meters", n=5 * c["interval_m"])) if c.get("interval_m") else (T("{n} feet", n=20), T("{n} feet", n=100))
    files = T(pick(code + "files",
        "Take the vector tiles (PMTiles) for a web map or an app, and the GeoPackage for QGIS or other GIS software. The elevation file is the terrain the lines were drawn from, useful if you'd rather draw your own. There's a line every {step}, and every {index} one is marked, so you can make it heavier. Each line has its height in feet and in meters.",
        "The lines are {step} apart, with a marked one every {index}, and each has its height in feet and in meters. The vector tiles (PMTiles) are for web maps and apps. The GeoPackage opens in QGIS and most other GIS programs. The elevation file is what the lines were drawn from.",
        "If you work in QGIS or another GIS program, you want the GeoPackage. For a web map or an app, it's the vector tiles (PMTiles). The elevation file is the terrain itself, for drawing lines of your own. Ours come every {step}, with every {index} marked, and carry their heights in feet and in meters."),
        step=step, index=index) + " " + T('The <a href="/examples/">examples</a> show them on common maps. These files were made on {made}.', made=E(made))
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
  .facts th { text-align: start; font-weight: 600; width: 45%%; } .note, .refs { color: var(--soft); font-size: 0.9em; } .none { color: var(--soft); }
  sup { font-size: 0.7em; line-height: 0; margin-inline-start: 0.15em; } sup a { text-decoration: none; }
  #live { height: 26em; border: 1px solid var(--line); border-radius: 10px; overflow: hidden; display: grid; place-items: center; background: var(--card); color: var(--soft); }
  #live.maplibregl-map { display: block; color: #222; }
</style>
</head>
<body>
""" % head + """<header class="page">
  <p class="back"><a href="/">Contournado</a> › <a href="/countries/">%(countries)s</a>%(up)s</p>
  <h1>%(name)s</h1>
  <p class="tag">%(status)s%(lead)s</p>
  <a class="btn" href="#download">%(get)s</a>
</header>
<main>
  <img class="map" src="/img/map/%(shot)s.jpg" width="1200" height="630" alt="%(alt)s">
  <p>%(say)s</p>
  <div class="units" role="group" aria-label="%(units)s"><button type="button" data-set-units="us">%(imperial)s</button><button type="button" data-set-units="metric">%(metric)s</button></div>
  <h2>%(numbers)s</h2>
  <div class="scroll"><table class="facts">
    %(facts)s
  </table></div>
%(counted)s  %(live)s
  <h2 id="download">%(download)s</h2>
  <div class="scroll"><table>
    <tr>%(heads)s</tr>
    %(table)s
  </table></div>
  <p>%(files)s</p>
  %(peaks)s
  %(subs)s<p>%(donate)s</p>
  %(refs)s
  <p class="note">%(license)s</p>
</main>
%(foot)s
<script src="/district.js" defer></script>
</body>
</html>
""" % {"up": "" if one else ' › <a href="../">%s</a>' % E(country_name(cc)), "countries": T("Countries"), "status": status(cc) if one else "", "name": E(name),
       "lead": prose(own["lead"], f) if own.get("lead") else T("Contour lines, elevation, and facts."), "get": T("Download, {total}", total=size(total)), "shot": shot, "alt": E(alt),
       "say": "</p>\n  <p>".join(say), "units": T("Units"), "imperial": T("Imperial"), "metric": T("Metric"), "numbers": T("{name} in numbers", name=E(name)), "facts": fact_rows(f, c, all_),
       "counted": counted, "live": live, "download": T("Download"), "heads": "".join("<th>%s</th>" % T(x) for x in ("Area",) + tuple(k for _, k in KINDS)), "table": "\n    ".join(table),
       "files": files, "peaks": peaks, "subs": subs, "donate": donate(), "refs": refs, "license": license_line(), "foot": foot()}


def donate():
    return T('We believe fundamental information about the Earth should be free. If Contournado has been useful to you, please support the work with a donation on <a href="https://ko-fi.com/X3U521F6CP" target="_blank" rel="noopener">Ko-fi</a>.')


def license_line():
    return T("The contour lines are free to use under CC BY 4.0. Please give credit: {credit}.", credit="<em>%s</em>" % CREDIT)


def foot():
    return '<footer><p>%s · <a href="/about/">%s</a> · <a href="https://github.com/%s">GitHub</a></p></footer>' % (T("Contournado · data CC BY 4.0 · code GPL-3.0"), T("About"), REPO)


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
            cells.append("[%s](%s) (%s)" % (f["name"], link(tag_of(r, tag), f["name"]), size(f.get("bytes", 0))) if f else "")
        rows.append("| %s (`%s`) | %s | %s |" % (md(r["name"]), md(r["code"]), " | ".join(cells), md(r.get("made", ""))))
    more = "".join(", and [%s](https://github.com/%s/releases/tag/%s)" % (t, REPO, t) for t in sorted({tag_of(r, tag) for r in c["rows"]} - {tag}))
    return """# Contour lines: %(name)s

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [%(tag)s](https://github.com/%(repo)s/releases/tag/%(tag)s)%(more)s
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
""" % {"name": c["name"], "tag": tag, "more": more, "repo": REPO, "cc": cc, "list": link(tag, cc + ".json"), "count": count(n, c)[:1].upper() + count(n, c)[1:],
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
        if name.startswith("_") or not (name == "index.html" or re.match(r"([a-z]{2}/)?examples/", rel)):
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


PAGES = ("index.html", "about/index.html", "examples/*.html")    # written by hand, in English


def save(rel, page):
    out = os.path.join(SITE, rel)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(page)


def block(every):
    return ('<!-- countries -->\n  <h2 id="download">%s</h2>\n  <p>%s</p>\n  <p><a class="btn" href="/countries/">%s</a></p>\n  <p>%s</p>\n  <!-- /countries -->' % (
        T("Download"), T("Contour lines for {n} countries can be downloaded now, one administrative district at a time, and more are added as they are finished.", n=len(every)), T("Choose a country"),
        T('Programs can read the same from the catalog, <a href="{url}">countries.json</a>, and each country\'s own list.', url="https://github.com/%s/releases/download/catalog/countries.json" % REPO)))


def make(code, codes, every, all_):
    """Every page in one language. In English the hand-written pages are kept as they are, but for the parts made here."""
    W.lang = code
    text = open(os.path.join(SITE, "index.html"), encoding="utf-8").read()
    style = re.search(r"<style>(.*?)</style>", text, re.S).group(1)
    style = re.sub(r"  \.(faq|world) [^\n]*\n", "", style)  # the front page's question-and-answer styles, not used on country pages
    pages = {}                                       # {address: how it is made}
    for c in every:
        mine, home = all_[c["prefix"]], "/country/%s/" % c["prefix"]
        if alone(c) and mine:
            pages[home] = lambda c=c, mine=mine: district_page(c, *next(iter(mine.items())), all_, every, style)
            continue
        pages[home] = lambda c=c, mine=mine: page(c, style, every, mine)
        for area, x in mine.items():
            pages[home + x["slug"] + "/"] = lambda c=c, area=area, x=x: district_page(c, area, x, all_, every, style)
    for c in offline().values():
        pages["/country/%s/" % c["prefix"]] = lambda c=c: offline_page(c, style)
    pages["/countries/"] = lambda: countries_page(every, all_, style)
    for g in PAGES:
        for f in glob.glob(os.path.join(SITE, g)):
            rel = os.path.relpath(f, SITE).replace(os.sep, "/")

            def hand(f=f, rel=rel):
                t = open(f, encoding="utf-8").read()
                if code != "en" or COLLECT:          # their markup for search engines is English: left out of a translation
                    u = W.translated(re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", t, flags=re.S))
                    t = u if code != "en" else t
                if rel == "index.html":
                    t = re.sub(r"<!-- countries -->.*?<!-- /countries -->", lambda m: block(every), t, flags=re.S)
                    t = re.sub(r"<!-- map -->.*?<!-- /map -->", lambda m: world_map(every), t, flags=re.S)
                    t = front_dataset(t, every)
                return t
            pages["/" + (rel[:-len("index.html")] if os.path.basename(rel) == "index.html" else rel)] = hand
    for path, how in pages.items():
        rel = W.address(path, code)[1:]
        save(rel + ("index.html" if path.endswith("/") else ""), W.finish(how(), path, codes, pages))


COLLECT = False


def main():
    global COLLECT
    every = countries()
    all_ = {c["prefix"]: districts(c) for c in every}
    if sys.argv[1:2] == ["--strings"] and len(sys.argv) == 3:
        COLLECT = True
        make("en", W.languages(), every, all_)
        for part, (done, n) in W.write(sys.argv[2]).items():
            print("text/%s.json: %d of %d %s translated" % (sys.argv[2], done, n, part))
        return
    codes = W.languages()
    for code in codes:
        make(code, codes, every, all_)
    W.lang = "en"
    for c in every:
        with open(os.path.join(ROOT, "country", c["prefix"], "README.md"), "w", encoding="utf-8") as fh:
            fh.write(readme(c))
    with open(os.path.join(ROOT, "country", "README.md"), "w", encoding="utf-8") as fh:
        fh.write(index_readme(every))
    print("site: %d countries, %d pages in the sitemap%s" % (len(every), sitemap(), ", languages: " + ", ".join(codes) if len(codes) > 1 else ""))


if __name__ == "__main__":
    main()
