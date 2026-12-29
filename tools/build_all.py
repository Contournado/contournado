#!/usr/bin/env python3
"""Build every area in turn, in the contournado-tools image; run on the host from the top of the repository:

    python3 tools/build_all.py [--ship] [--only us-aa,us-bb] [--countries fr,de] [--list]

The countries go by "rank" (country/<cc>/country.json), each country's districts in its "order", and a large district in
parts (tools/build.py --plan). One part at a time is built, sent to its country's release as soon as it is done
(--ship, tools/ship.py), and removed here. A part that is released (country/<cc>/released/), waiting in out/, or has no
line (work/empty.txt) is passed over, so the queue goes on where it stopped. A part that fails is said, kept in
work/failed.txt, and passed over; three failures in a row stop the queue. The queue waits while less than MIN_FREE_GB is
free, and stops after the current part when work/stop exists.

Where the work goes: CONTOURNADO_WORK and CONTOURNADO_OUT (work/ and out/ here if not set). CONTOURNADO_PLANET: a local
copy of Mapterhorn's planet.pmtiles. WORKERS, CPUS, and MEMORY limit the build; it runs at the lowest priority.
"""
import glob, json, os, shutil, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.path.abspath(os.environ.get("CONTOURNADO_WORK") or os.path.join(ROOT, "work"))
OUT = os.path.abspath(os.environ.get("CONTOURNADO_OUT") or os.path.join(ROOT, "out"))
PLANET = os.environ.get("CONTOURNADO_PLANET")
MIN_FREE_GB = float(os.environ.get("MIN_FREE_GB", "12"))
WORKERS, CPUS, MEMORY = os.environ.get("WORKERS", "10"), os.environ.get("CPUS"), os.environ.get("MEMORY")
DOCKER = os.environ.get("DOCKER", "sudo -n docker").split()
PAGES_EVERY = 3600          # seconds between two updates of the web pages


def say(*a):
    print(time.strftime("%Y-%m-%d %H:%M:%S"), *a, flush=True)


def lines(name):
    p = os.path.join(WORK, name)
    return open(p).read().split() if os.path.isfile(p) else []


def note(name, word):
    with open(os.path.join(WORK, name), "a") as fh:
        fh.write(word + "\n")


def order(only=None):
    """Every country folder's districts: countries by "rank", districts in their "order"; "later" ones and countries
    that are "offline" (taken down, not to be built again) are left out."""
    found = [json.load(open(f)) for f in glob.glob(os.path.join(ROOT, "country", "*", "country.json"))]
    return [(c["prefix"], c["prefix"] + "-" + a) for c in sorted(found, key=lambda c: (c.get("rank", 9999), c["name"]))
            if (not only or c["prefix"] in only) and not c.get("offline") for a in c["order"]]


def released(cc):
    """The codes of a country's released parts, and of the districts they are parts of when it was built before parts
    were built one by one (the United States and Canada: a district released is whole, unless it is in "by_part")."""
    out = set()
    later = set(json.load(open(os.path.join(ROOT, "country", cc, "country.json"))).get("by_part", []))
    for f in glob.glob(os.path.join(ROOT, "country", cc, "released", "*.json")):
        m = json.load(open(f))
        out.add(m["code"])
        if cc in ("us", "ca") and m.get("part_of") and m["part_of"]["code"].split("-", 1)[1] not in later:
            out.add(m["part_of"]["code"])
    return out


def image(*args, quiet=False):
    """tools/build.py in the image; its output, and whether it went well."""
    cmd = DOCKER + ["run", "--rm", "--name", os.environ.get("CONTAINER", "contour-build") + ("-plan" if quiet else ""), "-u", "%d:%d" % (os.getuid(), os.getgid()), "--cpu-shares", "64"]
    if CPUS:
        cmd += ["--cpus", CPUS]
    if MEMORY:
        cmd += ["--memory", MEMORY, "--memory-swap", MEMORY]
    cmd += ["-e", "WORKERS=" + WORKERS, "-e", "CONTOURNADO_WORK=/w", "-e", "CONTOURNADO_OUT=/o", "-v", WORK + ":/w", "-v", OUT + ":/o", "-v", ROOT + ":/work:ro"]
    if PLANET:
        cmd += ["-e", "CONTOURNADO_PLANET=/planet/" + os.path.basename(PLANET), "-v", os.path.dirname(os.path.abspath(PLANET)) + ":/planet:ro"]
    for k in ("MAX_BLOCKS", "LIMIT"):
        if os.environ.get(k):
            cmd += ["-e", k + "=" + os.environ[k]]
    err = os.path.join(WORK, "stderr.plan" if quiet else "stderr.build")
    with open(err, "w") as fh:
        r = subprocess.Popen(cmd + ["contournado-tools", "nice", "-n", "19", "python3", "-I", "-u", "tools/build.py", *args], stdout=subprocess.PIPE,
                             stderr=fh, text=True, errors="replace")
        out = []
        for l in r.stdout:
            out.append(l)
            if not quiet:
                print("   ", l.rstrip(), flush=True)
        r.wait()
    if r.returncode != 0:
        for l in open(err, errors="replace").read().replace("\r", "\n").strip().splitlines()[-6:]:
            print("   !", l[-300:], flush=True)
    return "".join(out), r.returncode == 0


def parts(code):
    out, ok = image("--plan", code, quiet=True)
    return [l.split("\t")[1] for l in out.splitlines() if l.count("\t") == 2] if ok else None


def cut(cc, code, p):
    """A part too large for a release is cut in two from now on (tools/build.py, cut_again): the codes of its halves."""
    d = os.path.join(ROOT, "country", cc, "cut")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, p), "w") as fh:
        fh.write("over 2 GB as one part\n")
    plan = os.path.join(WORK, "plan", code + ".json")
    if os.path.exists(plan):
        os.remove(plan)
    return [x for x in parts(code) or [] if x in (p + "a", p + "b", p + "-1", p + "-2")]


def ship(*args):
    return subprocess.run([sys.executable, os.path.join(ROOT, "tools", "ship.py"), *args]).returncode == 0


def queue(todo):
    """(country, district, part) of everything not done yet, a district planned only when its turn is near."""
    for cc, code in todo:
        have = released(cc)
        if code in have:
            continue
        got = parts(code)
        if got is None:
            say("cutting %s into parts FAILED" % code); note("failed.txt", code)
            continue
        for p in got:
            if p not in have and p not in lines("empty.txt"):
                yield cc, code, p


def main():
    a = sys.argv[1:]
    pick = lambda o: a[a.index(o) + 1].split(",") if o in a else None
    todo = order(pick("--countries"))
    if pick("--only"):
        todo = [(c.split("-")[0], c) for c in pick("--only")]
    if "--list" in a:
        for cc, code in todo:
            print(code, *(parts(code) or ["FAILED"]))
        return 0
    os.makedirs(WORK, exist_ok=True); os.makedirs(OUT, exist_ok=True)
    q, ahead, bad, pages, waiting = queue(todo), [], 0, 0.0, set()
    stop = os.path.join(WORK, "stop")

    def pages_now():
        for cc in sorted(waiting):
            ship("--pages", cc)
        waiting.clear()

    while True:
        while len(ahead) < 3:                       # the next two are known, so that the blocks they share are kept
            n = next(q, None)
            if n is None:
                break
            ahead.append(n)
        if not ahead or os.path.exists(stop):
            pages_now()
            say("stopped, as asked" if ahead else "queue finished")
            return 0
        while min(shutil.disk_usage(d).free for d in (WORK, OUT)) / 1e9 < MIN_FREE_GB:
            say("under %.0f GB free, waiting" % MIN_FREE_GB); time.sleep(600)
        cc, code, p = ahead.pop(0)
        t0, ok = time.time(), True
        if not os.path.isfile(os.path.join(OUT, p, p + ".json")):
            say("building", p)
            out, ok = image("--next=" + ",".join("%s:%s" % (c, x) for _, c, x in ahead), "--only", p, code)
            if ok and "EMPTY " + p in out:
                note("empty.txt", p)
                continue
            if ok and "TOO LARGE " + p in out:
                new = cut(cc, code, p)
                say("%s is too large, cut into %s" % (p, " and ".join(new) or "nothing"))
                ahead[:0] = [(cc, code, x) for x in new]
                if "--ship" in a:                   # the pages' tools must know of the cut; a build alone publishes nothing
                    waiting.add(cc)
                ok = bool(new)
                if ok:
                    continue
        if ok and "--ship" in a:
            ok = ship(p)
            if ok:
                waiting.add(cc)
        if not ok:
            say("%s FAILED" % p); note("failed.txt", p); bad += 1
            if bad >= 3:
                pages_now()
                say("stopping: three failures in a row")
                return 1
            time.sleep(60)
            continue
        bad = 0
        say("%s finished, %.0f s" % (p, time.time() - t0))
        if waiting and (time.time() - pages > PAGES_EVERY or not ahead or ahead[0][0] != cc and time.time() - pages > 900):
            pages_now()
            pages = time.time()


if __name__ == "__main__":
    sys.exit(main())
