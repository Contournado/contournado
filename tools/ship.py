#!/usr/bin/env python3
"""Send a built state (out/<code>/) to the release and remove it here:

    python3 tools/ship.py us-vt

Each file is uploaded to the release (REPO, tag TAG; made if missing), then GitHub's copy is checked against the
file's size and SHA-256. Only when every file checks is states.json (the list of every state shipped) uploaded again,
the state's .json kept in <country folder>/released/, and out/<code>/ removed. Anything that fails leaves the files where they are.
Needs the GitHub CLI (gh), signed in with the right to write to REPO.
"""
import glob, json, os, shutil, subprocess, sys, tempfile, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.environ.get("CONTOURNADO_REPO", "Contournado/contournado")
TAG = os.environ.get("CONTOURNADO_TAG", "v1")
NOTES = ("An expanding dataset of contour lines, starting with North America and growing outward, by state and province. Each state has its vector tiles (-contours.pmtiles), a "
         "GeoPackage (-contours.gpkg.zip), the elevation they were made from (-elevation.pmtiles) and a description "
         "(.json); states.json lists them all. States are added as they are built.\n\nContour lines: CC BY 4.0, credit "
         "\"Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data (USGS 3DEP)\". "
         "Elevation: Mapterhorn's tiles, from USGS 3DEP (public domain) in the United States.")


def say(*a):
    print(time.strftime("%Y-%m-%d %H:%M:%S"), *a, flush=True)


def gh(*args, check=True, capture=True):
    r = subprocess.run(["gh", *args], capture_output=capture, text=True)
    if check and r.returncode != 0:
        raise SystemExit("gh %s failed: %s" % (" ".join(args[:3]), (r.stderr or "")[-300:]))
    return r


def assets():
    r = gh("api", "repos/%s/releases/tags/%s" % (REPO, TAG), check=False)
    if r.returncode != 0:
        return None
    return {a["name"]: a for a in json.loads(r.stdout)["assets"]}


def main(code):
    folder = os.path.join(ROOT, "out", code)
    meta_path = os.path.join(folder, code + ".json")
    if not os.path.isfile(meta_path):
        raise SystemExit("%s is not built (no %s)" % (code, meta_path))
    meta = json.load(open(meta_path))
    if assets() is None:
        say("making the release", TAG)
        gh("release", "create", TAG, "--repo", REPO, "--title", "Contour lines", "--notes", NOTES, "--latest")
    files = [os.path.join(folder, f["name"]) for f in meta["files"]] + [meta_path]
    say("uploading", code, "(%.0f MB)" % (sum(os.path.getsize(p) for p in files) / 1e6))
    for p in files:                       # one at a time, tried again after a pause: GitHub answers 500 now and then
        for attempt in range(4):
            r = gh("release", "upload", TAG, "--repo", REPO, "--clobber", p, check=False)
            if r.returncode == 0:
                break
            say("  %s: upload failed (%s), trying again" % (os.path.basename(p), (r.stderr or "").strip()[:80]))
            time.sleep(30 * (attempt + 1))
        else:
            raise SystemExit("%s: upload failed four times; the files are kept" % os.path.basename(p))
    have = assets()
    import hashlib
    for p in files:
        a = have.get(os.path.basename(p))
        want = None
        for f in meta["files"]:
            if f["name"] == os.path.basename(p):
                want = f["sha256"]
        if want is None:
            h = hashlib.sha256(open(p, "rb").read()); want = h.hexdigest()
        if not a or a["size"] != os.path.getsize(p) or (a.get("digest") and a["digest"] != "sha256:" + want):
            raise SystemExit("%s: GitHub's copy does not match; the files are kept" % os.path.basename(p))
    say("checked: GitHub's copies match")

    folder_of = {json.load(open(f))["prefix"]: os.path.dirname(f) for f in glob.glob(os.path.join(ROOT, "*", "country.json"))}
    released = os.path.join(folder_of[code.split("-")[0]], "released")
    os.makedirs(released, exist_ok=True)
    shutil.copyfile(meta_path, os.path.join(released, code + ".json"))      # the record of what is in the release
    rows = []
    for p in sorted(glob.glob(os.path.join(ROOT, "*", "released", "*.json"))):
        m = json.load(open(p))
        rows.append({k: m[k] for k in ("code", "name", "bounds", "made", "files", "part_of") if k in m})
    tmp = tempfile.mkdtemp()
    try:
        lst = os.path.join(tmp, "states.json")
        with open(lst, "w") as fh:
            json.dump({"made": time.strftime("%Y-%m-%d"), "release": TAG, "license": "Contour lines: CC BY 4.0; elevation: as its sources",
                       "download": "https://github.com/%s/releases/download/%s/" % (REPO, TAG), "states": rows}, fh, indent=1)
        gh("release", "upload", TAG, "--repo", REPO, "--clobber", lst)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    shutil.rmtree(folder)
    say("shipped", code, "and removed it here;", len(rows), "in the release")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    main(sys.argv[1])
