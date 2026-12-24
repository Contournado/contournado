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
import datetime, glob, html, json, os, re, subprocess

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
            {"@type": "ListItem", "position": 2, "name": p["short"], "item": url}]},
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


def page(c, style, every):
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
                    % (E((r["name"] + " " + r["code"]).lower()), E(r["name"]), E(r["code"]), cells, E(r.get("made", ""))))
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
  <p class="back"><a href="../../">Contournado</a></p>
  <h1>%(name)s</h1>
  <p class="tag">Contour lines for %(count)s, %(total)s in all. Updated %(made)s.</p>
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
       "spacing": "The lines are every %d meters, with every %d meters marked, and each line has its height in meters and in feet. " % (c["interval_m"], 5 * c["interval_m"]) if c.get("interval_m") else ""}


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


def git_date(path):
    """The date of the last commit that changed path, or today when it has uncommitted changes or git has nothing."""
    today = datetime.date.today().isoformat()
    try:
        git = lambda *a: subprocess.run(("git", "-C", ROOT) + a, capture_output=True, text=True, check=True).stdout.strip()
        if git("status", "--porcelain", "--", path):
            return today
        return git("log", "-1", "--format=%cs", "--", path) or today
    except (OSError, subprocess.CalledProcessError):
        return today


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
    body = "".join("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n  </url>\n" % (E(u), git_date(f)) for u, f in urls)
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
    style = re.sub(r"  \.faq [^\n]*\n", "", style)  # the front page's question-and-answer styles, not used on country pages
    cards = []
    every = countries()
    for c in every:
        d = os.path.join(SITE, "country", c["prefix"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(page(c, style, every))
        with open(os.path.join(ROOT, "country", c["prefix"], "README.md"), "w", encoding="utf-8") as fh:
            fh.write(readme(c))
        n, total, made = summary(c)
        cards.append('<a class="card" href="country/%s/"><h3>%s</h3><p>%s · %s · updated %s</p></a>'
                     % (E(c["prefix"]), E(c["name"]), E(count(n, c)), size(total), E(made)))
    block = ('<!-- countries -->\n  <h2 id="download">Download</h2>\n  <p>Choose a country, then its administrative district. '
             'Programs can read the same from the catalog, <a href="https://github.com/%s/releases/download/catalog/countries.json">countries.json</a>, '
             'and each country\'s own list.</p>\n  <div class="cards">\n    %s\n  </div>\n  <!-- /countries -->' % (REPO, "\n    ".join(cards)))
    if "<!-- countries -->" in text:
        text = re.sub(r"<!-- countries -->.*?<!-- /countries -->", lambda m: block, text, flags=re.S)
    else:
        text = text.replace("<main>\n", "<main>\n  " + block + "\n", 1)
    text = front_dataset(text, every)
    with open(front, "w", encoding="utf-8") as fh:
        fh.write(text)
    with open(os.path.join(ROOT, "country", "README.md"), "w", encoding="utf-8") as fh:
        fh.write(index_readme(every))
    print("site: %d countries, %d pages in the sitemap" % (len(cards), sitemap()))


if __name__ == "__main__":
    main()
