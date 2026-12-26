#!/usr/bin/env python3
"""tools/worldmap.json: the shapes of the flat world map on the front page, one for each country folder, and
site/img/globe.json: the same for the globe. Run inside the
contournado-tools image, after a country folder is added:

    worldmap.py

The outlines are Natural Earth's (public domain), work/ne/; the projection is Equal Earth, which keeps the areas true, with
its edge at 169 degrees west, in the Bering Strait. tools/site.py puts the shapes on the page, with their links."""
import json, math, os, sys

from osgeo import ogr

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import world as W

WIDE, EDGE, MIDDLE = 2000, -169, 11
APART = 12.5                                          # between the middles of two dots, which have a radius of 6
A = (1.340264, -0.081106, 0.000893, 0.003796)
SCALE = WIDE / (2 * 2.7066299836960748)
HIGH = round(2 * 1.3173627591574133 * SCALE)
COLORS = 6
LAST = ("xa", "xo", "xt")                             # drawn over the countries that also have them
OF = {"VI": "us", "GU": "us", "AS": "us", "MP": "us", "PR": "us", "SX": "mf", "HK": "cn", "MO": "cn", "AX": "fi", "NF": "au", "CX": "au", "CC": "au"}
NAMED = {"Northern Cyprus": "xc", "Cyprus U.N. Buffer Zone": "cy", "Somaliland": "xs", "Dhekelia": "cy", "Akrotiri": "cy", "Baikonur": "kz",
         "Siachen Glacier": "in", "USNB Guantanamo Bay": "cu", "Southern Patagonian Ice Field": "ar", "Brazilian Island": "br", "Bir Tawil": None}


def xy(lon, lat):
    t = math.asin(math.sqrt(3) / 2 * math.sin(math.radians(lat)))
    x = 2 * math.sqrt(3) * math.radians(lon - MIDDLE) * math.cos(t) / (3 * (9 * A[3] * t ** 8 + 7 * A[2] * t ** 6 + 3 * A[1] * t ** 2 + A[0]))
    y = A[3] * t ** 9 + A[2] * t ** 7 + A[1] * t ** 3 + A[0] * t
    return WIDE / 2 + x * SCALE, HIGH / 2 - y * SCALE


def box(w, e):
    r = ogr.Geometry(ogr.wkbLinearRing)
    for p in ((w, -90), (e, -90), (e, 90), (w, 90), (w, -90)):
        r.AddPoint_2D(*p)
    g = ogr.Geometry(ogr.wkbPolygon); g.AddGeometry(r)
    return g


def shifted(g):
    """What lies west of the map's edge, moved to its east end, and joined to the rest there."""
    east, west = W.polygons(g.Intersection(box(EDGE, 180))), W.polygons(g.Intersection(box(-180, EDGE)))
    m = ogr.Geometry(ogr.wkbMultiPolygon)
    for src, off in ((east, 0), (west, 360)):
        for i in range(src.GetGeometryCount()):
            p = ogr.Geometry(ogr.wkbPolygon)
            for k in range(src.GetGeometryRef(i).GetGeometryCount()):
                r = ogr.Geometry(ogr.wkbLinearRing)
                for q in src.GetGeometryRef(i).GetGeometryRef(k).GetPoints():
                    r.AddPoint_2D(q[0] + off, q[1])
                p.AddGeometry(r)
            m.AddGeometry(p)
    return W.polygons(m.Buffer(0.0005, 1))


def path(g):
    """The outline in whole units of the map, each point as the step from the one before; islands of under 2 units are left out."""
    out, big = [], None
    for i in range(g.GetGeometryCount()):
        for k in range(g.GetGeometryRef(i).GetGeometryCount()):
            pts = []
            for q in g.GetGeometryRef(i).GetGeometryRef(k).GetPoints():
                p = tuple(round(v) for v in xy(q[0], q[1]))
                if not pts or p != pts[-1]:
                    pts.append(p)
            size = max(max(p[0] for p in pts) - min(p[0] for p in pts), max(p[1] for p in pts) - min(p[1] for p in pts))
            if k == 0 and (big is None or size > big[0]):
                big = (size, pts)
            if len(pts) > 3 and size > 2:
                steps = ["%d %d" % (b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:-1])]
                out.append("M%d %dl%sz" % (pts[0][0], pts[0][1], " ".join(steps).replace(" -", "-")))
    return "".join(out), big


def rings(g):
    """The outline for the globe, in hundredths of a degree, each point as the step from the one before: finer where the
    country is small."""
    parts = [g.GetGeometryRef(i) for i in range(g.GetGeometryCount())]
    span = lambda p: (lambda e: max(e[1] - e[0], e[3] - e[2]))(p.GetEnvelope())
    big = max(map(span, parts))
    g = W.polygons(g.SimplifyPreserveTopology(max(0.004, min(0.06, big / 60))))
    out = []
    for i in range(g.GetGeometryCount()):
        p = g.GetGeometryRef(i)
        if span(p) < min(0.25, big / 12):
            continue
        shape = []
        for k in range(p.GetGeometryCount()):
            q = [(round(a[0] * 100), round(a[1] * 100)) for a in p.GetGeometryRef(k).GetPoints()][:-1]
            area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(q, q[1:] + q[:1]))
            if (area > 0) == (k == 0):
                q.reverse()
            q = [a for a in q if a[1] > -8900]        # Antarctica's outline goes by way of the pole, on a flat map
            q = [a for a, b in zip(q, q[-1:] + q) if a != b]
            if len(q) > 2:
                shape.append(" ".join("%d %d" % (a[0] - b[0], a[1] - b[1]) for a, b in zip(q, [(0, 0)] + q)).replace(" -", "-"))
        if shape:
            out.append(shape)
    e = max(parts, key=lambda p: p.GetArea()).GetEnvelope()
    return {"s": out, "at": [round((e[0] + e[1]) / 2, 2), round((e[2] + e[3]) / 2, 2)], "wide": round(big, 2)}


def main():
    lands, unknown = {}, []
    for p, g in W.layer("/vsizip/" + os.path.join(W.NE, "ne_10m_admin_0_map_units.zip")):
        name, iso = p.get("NAME_LONG") or p.get("NAME"), p.get("ISO_A2_EH") or "-99"
        cc = NAMED[name] if name in NAMED else W.OWN[name][0] if name in W.OWN else W.PART.get(name) or OF.get(iso) or (iso.lower() if iso != "-99" else None)
        if cc and os.path.isdir(os.path.join(W.COUNTRY, cc)):
            lands.setdefault(cc, []).append(W.polygons(g if g.IsValid() else g.MakeValid()))
        else:
            unknown.append("%s (%s)" % (name, iso))
    for p, g in W.layer("/vsizip/" + os.path.join(W.NE, "ne_10m_admin_0_disputed_areas.zip")):
        cc = next((c for c, d in W.DISPUTED.items() if d[0] == p.get("BRK_NAME") and c in LAST), None)
        if cc:
            lands.setdefault(cc, []).append(W.polygons(g if g.IsValid() else g.MakeValid()))
    # Natural Earth draws Crimea, which Russia occupies, as Russian; it is Ukraine's
    crimea = W.union([W.polygons(g if g.IsValid() else g.MakeValid()) for p, g in W.layer("/vsizip/" + os.path.join(W.NE, "ne_10m_admin_0_disputed_areas.zip"))
                      if "Crimea" in (p.get("BRK_NAME") or "", p.get("NAME_LONG") or "", p.get("NAME") or "")])
    if crimea is None or crimea.IsEmpty():
        sys.exit("Crimea is not in the disputed areas' file")
    lands["ua"].append(crimea)
    lands["ru"] = [W.polygons(g.Difference(crimea.Buffer(0.001))) for g in lands["ru"]]
    out, rough, globe = {}, {}, {}
    for cc in sorted(lands, key=lambda c: (c in LAST, c)):
        g = shifted(W.union(lands[cc]))
        rough[cc] = W.polygons(g.SimplifyPreserveTopology(0.12))
        d, big = path(rough[cc])
        globe[cc] = rings(g)
        out[cc] = {"d": d}
        if big[0] < 15:                               # too small to click: a dot as well
            xs, ys = [p[0] for p in big[1]], [p[1] for p in big[1]]
            out[cc]["dot"] = [round((min(xs) + max(xs)) / 2), round((min(ys) + max(ys)) / 2)]
    # one of six colors each, never a neighbor's: the countries with the most neighbors choose first, the least used color
    near = {cc: set() for cc in rough}
    for a in rough:
        ea, wide = rough[a].GetEnvelope(), rough[a].Buffer(0.3, 1)
        for b in rough:
            eb = rough[b].GetEnvelope()
            if a < b and ea[0] < eb[1] + 1 and eb[0] < ea[1] + 1 and ea[2] < eb[3] + 1 and eb[2] < ea[3] + 1 and wide.Intersects(rough[b]):
                near[a].add(b); near[b].add(a)
    used = [0] * COLORS
    for cc in sorted(near, key=lambda c: (-len(near[c]), c)):
        taken = [out[n].get("c") for n in near[cc]]
        c = min(range(COLORS), key=lambda i: (taken.count(i), used[i]))
        used[c] += 1
        out[cc]["c"] = c
        if c in taken:
            print("  same color as a neighbor:", cc)
    dots = [v["dot"] for v in out.values() if "dot" in v]
    for _ in range(300):                              # crowded dots are moved apart, so that each can be clicked
        for i, a in enumerate(dots):
            for b in dots[:i]:
                dx, dy = a[0] - b[0], a[1] - b[1]
                d = math.hypot(dx, dy)
                if d < APART:
                    dx, dy = (dx / d, dy / d) if d else (1, 0)
                    a[0] += dx * (APART - d) / 4; a[1] += dy * (APART - d) / 4
                    b[0] -= dx * (APART - d) / 4; b[1] -= dy * (APART - d) / 4
    for a in dots:
        a[:] = [round(v) for v in a]
    edge = [xy(MIDDLE - 180, v) for v in range(-90, 91, 5)] + [xy(MIDDLE + 180, v) for v in range(90, -91, -5)]
    with open(os.path.join(W.ROOT, "tools", "worldmap.json"), "w") as fh:
        json.dump({"size": [WIDE, HIGH], "edge": "M" + "L".join("%d %d" % (round(x), round(y)) for x, y in edge) + "z", "lands": out}, fh, separators=(",", ":"))
    with open(os.path.join(W.ROOT, "site", "img", "globe.json"), "w") as fh:
        json.dump(globe, fh, separators=(",", ":"))
    have = {c for c in os.listdir(W.COUNTRY) if os.path.isdir(os.path.join(W.COUNTRY, c))}
    print(len(out), "lands,", sum(len(v["d"]) for v in out.values()), "characters,", sum("dot" in v for v in out.values()), "dots; without a shape:", sorted(have - set(out)), "unplaced:", unknown)


if __name__ == "__main__":
    main()
