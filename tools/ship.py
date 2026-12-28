#!/usr/bin/env python3
"""Send a built area (out/<code>/) to its country's release and remove it here:

    python3 tools/ship.py ca-nl-newfoundland
    python3 tools/ship.py --lists ca              (only publish the country's list and the catalog again)
    python3 tools/ship.py --pages ca              (make the web pages again, and commit and push them)

Every country has its own release, named in country/<cc>/country.json under "release" (us-v1, ca-v1, ...;
CONTOURNADO_TAG overrides it). Each file is uploaded there, then GitHub's copy is checked against the file's size and
SHA-256. Only when every file checks:

  - the area's .json is kept in country/<cc>/released/ (the record of what is in the release);
  - the country's list, <cc>.json in its release, is published again: every area of the country, each file with its
    size, SHA-256 and url;
  - the catalog, countries.json in the release "catalog", is published again: every country, with its release, its
    list's url, how many areas it has and their size;
  - out/<code>/ is removed.

The website's pages and the country folders' READMEs (tools/site.py) are made, committed, and pushed by --pages, which
tools/build_all.py asks for once an hour: the country's folder, country/README.md, and site/, nothing else.

Anything that fails leaves the files where they are. The first release, us-v1 (once v1), also holds states.json, the
list Counterbind (then named MeshFu) 0.99.1.1 and older read through releases/latest; it is frozen and not changed here.
Needs the GitHub CLI (gh), signed in with the right to write to REPO.
"""
import glob, hashlib, json, os, shutil, subprocess, sys, tempfile, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.environ.get("CONTOURNADO_OUT") or os.path.join(ROOT, "out")
WORK = os.environ.get("CONTOURNADO_WORK") or os.path.join(ROOT, "work")
REPO = os.environ.get("CONTOURNADO_REPO", "Contournado/contournado")
CATALOG = "catalog"
LICENSE = "Contour lines: CC BY 4.0; elevation: as its sources"
CREDIT = "Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data"


def say(*a):
    print(time.strftime("%Y-%m-%d %H:%M:%S"), *a, flush=True)


def gh(*args, check=True):
    r = subprocess.run(["gh", *args], capture_output=True, text=True)
    if check and r.returncode != 0:
        raise SystemExit("gh %s failed: %s" % (" ".join(args[:3]), (r.stderr or "")[-300:]))
    return r


def countries():
    """{cc: country.json, with "folder" (its path)}, from country/<cc>/."""
    out = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "country", "*", "country.json"))):
        c = json.load(open(f))
        c["folder"] = os.path.dirname(f)
        out[c["prefix"]] = c
    return out


def tag_of(c):
    return os.environ.get("CONTOURNADO_TAG") or c["release"]


FULL = 990               # GitHub takes 1,000 files in a release; a few places are left for the lists


def room(c, names):
    """The release that takes an area's files: the country's own, or when that is full the next one: ru-v1, ru-v1b, ru-v1c.
    An area that is there already stays where it is."""
    first = tag_of(c)
    tags = [first] + [first + x for x in "bcdefghijklmnopqrstuvwxyz"]
    for tag in tags:
        have = assets(tag)
        if have is None or len(set(have) | set(names)) <= FULL or set(names) <= set(have):
            return tag
    raise SystemExit("%s: every release is full" % c["name"])


def url(tag, name):
    return "https://github.com/%s/releases/download/%s/%s" % (REPO, tag, name)


def assets(tag):
    r = gh("api", "repos/%s/releases/tags/%s" % (REPO, tag), check=False)
    if r.returncode != 0:
        return None
    return {a["name"]: a for a in json.loads(r.stdout)["assets"]}


def release(tag, title, notes):
    """Make the release if it is missing. Never marked latest: us-v1 stays latest for Counterbind (then named MeshFu) 0.99.1.1's states.json."""
    if assets(tag) is None:
        say("making the release", tag)
        gh("release", "create", tag, "--repo", REPO, "--title", title, "--notes", notes, "--latest=false")


def upload(tag, path):
    for attempt in range(4):                     # GitHub answers 500 now and then: tried again after a pause
        r = gh("release", "upload", tag, "--repo", REPO, "--clobber", path, check=False)
        if r.returncode == 0:
            return
        say("  %s: upload failed (%s), trying again" % (os.path.basename(path), (r.stderr or "").strip()[:80]))
        time.sleep(30 * (attempt + 1))
    raise SystemExit("%s: upload failed four times; the files are kept" % os.path.basename(path))


def save(tag, paths):
    """A copy of our own before anything is uploaded: to <target>/<release>/, where the file work/keep names the target, a
    folder or an rsync address. Without that file, no copy is made. Without the copy, nothing is uploaded."""
    try:
        target = open(os.path.join(WORK, "keep")).read().strip()
    except FileNotFoundError:
        return
    for attempt in range(4):
        r = subprocess.run(["rsync", "-a", "--mkpath", "--timeout=120", *paths, "%s/%s/" % (target, tag)], capture_output=True, text=True)
        if r.returncode == 0:
            say("saved our own copy")
            return
        say("  our own copy failed (%s), trying again" % (r.stderr or "").strip()[:80])
        time.sleep(30 * (attempt + 1))
    raise SystemExit("our own copy failed four times; not uploaded, the files are kept")


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def check(tag, paths, want=None):
    """GitHub's copies match the files' sizes and SHA-256 (want: {name: sha256} known already)."""
    have = assets(tag) or {}
    for p in paths:
        name = os.path.basename(p)
        a, digest = have.get(name), (want or {}).get(name) or sha(p)
        if not a or a["size"] != os.path.getsize(p) or (a.get("digest") and a["digest"] != "sha256:" + digest):
            raise SystemExit("%s: GitHub's copy does not match; the files are kept" % name)


def areas(c):
    """The country's released areas, each file with its url, in alphabetical order."""
    rows = []
    for p in glob.glob(os.path.join(c["folder"], "released", "*.json")):
        m = json.load(open(p))
        row = {k: m[k] for k in ("code", "name", "bounds", "made", "files", "part_of") if k in m}
        row["files"] = [dict(f, url=url(m.get("release") or tag_of(c), f["name"])) for f in row.get("files", [])]
        rows.append(row)
    return sorted(rows, key=lambda r: (((r.get("part_of") or {}).get("name") or r["name"]).lower(), r["name"].lower(), r["code"]))


def notes(c):
    return ("Contour lines of %s, one file set for each of its %s (large ones in pieces): vector tiles (-contours.pmtiles), a "
            "GeoPackage (-contours.gpkg.zip), the elevation they were made from (-elevation.pmtiles) and a description "
            "(.json). %s.json lists them all; the catalog (https://github.com/%s/releases/tag/%s) lists every country. "
            "Areas are added as they are built.\n\nContour lines: CC BY 4.0, credit \"%s\". Elevation: as its sources, "
            "listed in each description." % (c["name"], c.get("areas", "areas"), c["prefix"], REPO, CATALOG, CREDIT))


def publish_lists(cc):
    """The country's list in its release, then the catalog of every country."""
    every = countries()
    c = every[cc]
    tmp = tempfile.mkdtemp()
    try:
        rows = areas(c)
        lst = os.path.join(tmp, cc + ".json")
        with open(lst, "w") as fh:
            json.dump({"made": time.strftime("%Y-%m-%d"), "country": cc, "name": c["name"], "areas_are": c.get("areas", ""),
                       "release": tag_of(c), "license": LICENSE, "download": url(tag_of(c), ""), "areas": rows}, fh, indent=1)
        release(tag_of(c), "Contour lines: " + c["name"], notes(c))
        upload(tag_of(c), lst)
        entries = []
        for code, k in sorted(every.items(), key=lambda kv: kv[1]["name"].lower()):
            got = areas(k)
            if not got:
                continue
            entries.append({"code": code, "name": k["name"], "release": tag_of(k), "catalog": code + ".json",
                            "url": url(tag_of(k), code + ".json"), "areas": k.get("areas", ""), "count": len(got),
                            "bytes": sum(f.get("bytes", 0) for r in got for f in r["files"]),
                            "made": max((r.get("made", "") for r in got), default="")})
        cat = os.path.join(tmp, "countries.json")
        with open(cat, "w") as fh:
            json.dump(entries, fh, indent=1)
        release(CATALOG, "Catalog", "Every country's list of contour lines: countries.json, and in each country's release "
                "its own list (<code>.json) with every area and file. Contour lines: CC BY 4.0, credit \"%s\"." % CREDIT)
        upload(CATALOG, cat)
        check(CATALOG, [cat])
        check(tag_of(c), [lst])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    say("lists published:", cc + ".json", "and countries.json")


def main(code):
    folder = os.path.join(OUT, code)
    meta_path = os.path.join(folder, code + ".json")
    if not os.path.isfile(meta_path):
        raise SystemExit("%s is not built (no %s)" % (code, meta_path))
    meta = json.load(open(meta_path))
    cc = code.split("-")[0]
    c = countries().get(cc)
    if not c:
        raise SystemExit("no folder country/%s/" % cc)
    if c.get("offline"):
        raise SystemExit("%s is offline; nothing is released" % c["name"])
    files = [os.path.join(folder, f["name"]) for f in meta["files"]] + [meta_path]
    tag = room(c, [os.path.basename(p) for p in files])
    more = tag != tag_of(c)
    release(tag, "Contour lines: " + c["name"] + (", more files (%s)" % tag if more else ""), notes(c))
    save(tag, files)
    say("uploading", code, "to", tag, "(%.0f MB)" % (sum(os.path.getsize(p) for p in files) / 1e6))
    for p in files:
        upload(tag, p)
    check(tag, files, {f["name"]: f["sha256"] for f in meta["files"]})
    say("checked: GitHub's copies match")
    released = os.path.join(c["folder"], "released")
    os.makedirs(released, exist_ok=True)
    if more:                                     # the record says which release, when it is not the country's first
        with open(os.path.join(released, code + ".json"), "w") as fh:
            json.dump(dict(meta, release=tag), fh, indent=1)
    else:
        shutil.copyfile(meta_path, os.path.join(released, code + ".json"))
    publish_lists(cc)
    # the elevation is measured for the district's web page (tools/facts.py auto); it is left where that finds it, unless
    # many are waiting there already: then it is downloaded again
    keep = os.path.join(WORK, "facts", "elevation")
    if os.path.isdir(keep) and len(os.listdir(keep)) < 40:
        for p in files:
            if p.endswith("-elevation.pmtiles"):
                shutil.move(p, os.path.join(keep, os.path.basename(p)))
    shutil.rmtree(folder)
    say("shipped", code, "to", tag, "and removed it here")


def publish_pages(cc):
    """Make the pages, then commit and push the country's folder (its README and released/) and the website (site/),
    nothing else. A failure here is said; the areas are shipped all the same."""
    name = countries()[cc]["name"]
    git = lambda *a: subprocess.run(["git", "-C", ROOT, *a], capture_output=True, text=True)
    # the newest pages first, so that these are made from them and by their own tools
    if git("-c", "user.name=arugulax", "-c", "user.email=arugulax@users.noreply.github.com", "pull", "-q", "--rebase", "origin", "main").returncode != 0:
        git("rebase", "--abort")
    if subprocess.run([sys.executable, os.path.join(ROOT, "tools", "site.py")]).returncode != 0:
        say("  the pages could not be made")
        return
    paths = [os.path.join("country", cc), os.path.join("country", "README.md"), "site"]
    git("add", "--", *paths)
    if git("diff", "--cached", "--quiet", "--", *paths).returncode != 0:
        n = len(glob.glob(os.path.join(ROOT, "country", cc, "released", "*.json")))
        r = git("-c", "user.name=arugulax", "-c", "user.email=arugulax@users.noreply.github.com", "commit", "-q",
                "-m", "%s: %d areas released; the country's README and web page made again" % (name, n), "--", *paths)
        if r.returncode != 0:
            say("  the pages were not committed:", (r.stderr or r.stdout).strip()[:200])
            return
    for attempt in range(3):
        r = git("push", "-q", "origin", "HEAD:main")
        if r.returncode == 0:
            say("  README and web page pushed")
            return
        git("-c", "user.name=arugulax", "-c", "user.email=arugulax@users.noreply.github.com", "pull", "-q", "--rebase", "origin", "main")
        time.sleep(10)
    say("  the pages were committed but not pushed:", (r.stderr or "").strip()[:200])


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--lists":
        publish_lists(sys.argv[2])
    elif len(sys.argv) == 3 and sys.argv[1] == "--pages":
        publish_pages(sys.argv[2])
    elif len(sys.argv) == 2 and not sys.argv[1].startswith("-"):
        main(sys.argv[1])
    else:
        print(__doc__)
        sys.exit(2)
