#!/usr/bin/env python3
"""Build every state in turn, in the contournado-tools image; run on the host from the top of the repository:

    python3 tools/build_all.py [--ship] [--from us-xx] [--only us-aa,us-bb]

A state already built (waiting in out/) or shipped (work/done.txt) is passed over, so the queue
goes on where it stopped. It stops at the first state that fails, and when less than MIN_FREE_GB is free.
With --ship each area is sent to its country's release as soon as it is built (tools/ship.py) and its files removed
here.
"""
import glob, json, os, shutil, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIN_FREE_GB = float(os.environ.get("MIN_FREE_GB", "12"))
DOCKER = os.environ.get("DOCKER", "sudo -n docker").split()
DONE = os.path.join(ROOT, "work", "done.txt")


def say(*a):
    print(time.strftime("%Y-%m-%d %H:%M:%S"), *a, flush=True)


def order():
    """Every country folder's areas: countries by "rank", areas in their "order"; "later" ones are left out."""
    found = [json.load(open(f)) for f in glob.glob(os.path.join(ROOT, "country", "*", "country.json"))]
    out = []
    for c in sorted(found, key=lambda c: (c.get("rank", 99), c["name"])):        # countries by their "rank"
        out += [c["prefix"] + "-" + a for a in c["order"]]
    return out


def done(c):
    """Built and shipped (work/done.txt), or built and waiting in out/."""
    if os.path.isfile(DONE) and c in open(DONE).read().split():
        return True
    return any(m["code"] == c or m.get("part_of", {}).get("code") == c for m in built())


def built():
    out = []
    for d in glob.glob(os.path.join(ROOT, "out", "*", "*.json")):
        try:
            out.append(json.load(open(d)))
        except ValueError:
            pass
    return out


def main():
    a = sys.argv[1:]
    ship = "--ship" in a
    todo = order()
    if "--only" in a:
        todo = a[a.index("--only") + 1].split(",")
    if "--from" in a:
        todo = todo[todo.index(a[a.index("--from") + 1]):]
    for i, c in enumerate(todo):
        if done(c):
            continue
        free = shutil.disk_usage(ROOT).free / 1e9
        if free < MIN_FREE_GB:
            say("stopping: %.1f GB free" % free)
            return 1
        say("building", c)
        nxt = ",".join(todo[i + 1:i + 4])
        rc = subprocess.run(DOCKER + ["run", "--rm", "-u", "%d:%d" % (os.getuid(), os.getgid()), "-e", "WORKERS=" + os.environ.get("WORKERS", "10"),
                                      "-v", ROOT + ":/work", "contournado-tools", "python3", "-I", "tools/build.py", "--next=" + nxt, c]).returncode
        if rc != 0:
            say("stopping: %s failed (%d)" % (c, rc))
            return 1
        if ship:
            for m in built():
                if m["code"] == c or m.get("part_of", {}).get("code") == c:
                    if subprocess.run([sys.executable, os.path.join(ROOT, "tools", "ship.py"), m["code"]]).returncode != 0:
                        say("stopping: shipping %s failed; its files are kept" % m["code"])
                        return 1
            with open(DONE, "a") as fh:
                fh.write(c + "\n")
    say("queue finished")
    return 0


if __name__ == "__main__":
    sys.exit(main())
