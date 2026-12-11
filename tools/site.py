#!/usr/bin/env python3
"""Make the website's country pages from what is released:

    python3 tools/site.py

For every country with released areas (country/<cc>/released/*.json): site/country/<cc>/index.html, its areas in
alphabetical order with each file's size and download link; and on the front page (site/index.html, between the
<!-- countries --> marks) the countries in alphabetical order. The look is the front page's own. Commit and push
site/ to publish (the Website workflow sends site/ to GitHub Pages, contournado.com).
"""
import glob, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
REPO = "Contournado/contournado"
KINDS = (("-contours.pmtiles", "Vector tiles"), ("-contours.gpkg.zip", "GeoPackage"), ("-elevation.pmtiles", "Elevation"))
E = html.escape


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


def link(tag, name):
    return "https://github.com/%s/releases/download/%s/%s" % (REPO, tag, name)


def summary(c):
    areas = {(r.get("part_of") or {}).get("code") or r["code"] for r in c["rows"]}
    total = sum(f.get("bytes", 0) for r in c["rows"] for f in r.get("files", []))
    made = max(r.get("made", "") for r in c["rows"])
    return len(areas), total, made


def page(c, style):
    n, total, made = summary(c)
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
<title>%(name)s: contour lines, free to download | Contournado</title>
<meta name="description" content="Free contour lines of %(name)s, for each of its %(areas)s: vector tiles, GeoPackages and elevation. CC BY 4.0.">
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
  <p class="tag">Contour lines for %(count)d %(areas)s, %(total)s in all. Updated %(made)s.</p>
  <a class="btn" href="https://github.com/%(repo)s/releases/tag/%(tag)s">All files on GitHub</a>
  <a class="btn alt" href="%(list)s">The list, for programs (%(cc)s.json)</a>
</header>
<main>
  <p>Each %(one)s has its vector tiles, its GeoPackage and the elevation the lines were made from. Large ones come in pieces.</p>
  <p><input class="find" type="search" placeholder="Type to find one" aria-label="Find an area" oninput="var q=this.value.toLowerCase();document.querySelectorAll('tr[data-q]').forEach(function(r){r.hidden=r.dataset.q.indexOf(q)<0})"></p>
  <div class="scroll"><table>
    <tr><th>Area</th><th>Vector tiles</th><th>GeoPackage</th><th>Elevation</th><th>Made</th></tr>
    %(rows)s
  </table></div>
  <p>Contour lines: CC BY 4.0, with credit: <em>Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data</em>. The elevation files keep their sources' terms, listed in each area's description (.json).</p>
</main>
<footer><p>Contournado · data CC BY 4.0 · code GPL-3.0 · <a href="https://github.com/%(repo)s">GitHub</a></p></footer>
</body>
</html>
""" % {"name": E(c["name"]), "areas": E(c.get("areas", "areas")), "one": "area", "count": n, "total": size(total), "made": E(made),
       "style": style, "repo": REPO, "tag": E(tag), "list": E(link(tag, c["prefix"] + ".json")), "cc": E(c["prefix"]),
       "rows": "\n    ".join(rows)}


def main():
    front = os.path.join(SITE, "index.html")
    text = open(front, encoding="utf-8").read()
    style = re.search(r"<style>(.*?)</style>", text, re.S).group(1)
    cards = []
    for c in countries():
        d = os.path.join(SITE, "country", c["prefix"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(page(c, style))
        n, total, made = summary(c)
        cards.append('<a class="card" href="country/%s/"><h3>%s</h3><p>%d %s · %s · updated %s</p></a>'
                     % (E(c["prefix"]), E(c["name"]), n, E(c.get("areas", "areas")), size(total), E(made)))
    block = ('<!-- countries -->\n  <h2 id="download">Download</h2>\n  <p>Choose a country, then its state, province or territory. '
             'Programs can read the same from the catalog, <a href="https://github.com/%s/releases/download/catalog/countries.json">countries.json</a>, '
             'and each country\'s own list.</p>\n  <div class="cards">\n    %s\n  </div>\n  <!-- /countries -->' % (REPO, "\n    ".join(cards)))
    if "<!-- countries -->" in text:
        text = re.sub(r"<!-- countries -->.*?<!-- /countries -->", lambda m: block, text, flags=re.S)
    else:
        text = text.replace("<main>\n", "<main>\n  " + block + "\n", 1)
    with open(front, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("site: %d countries" % len(cards))


if __name__ == "__main__":
    main()
