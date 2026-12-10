#!/usr/bin/env python3
"""Build every state in turn, in the contournado-tools image; run on the host from the top of the repository:

    python3 tools/queue.py [--ship] [--from us-xx] [--only us-aa,us-bb]

A state already built (out/<code>.json, or its pieces) or shipped (shipped/<code>.json) is passed over, so the queue
goes on where it stopped. It stops at the first state that fails, and when less than MIN_FREE_GB is free.
With --ship each state is sent to the release as soon as it is built (tools/ship.py) and its files removed here.
"""
import os, shutil, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDER = ("vt nh me ma ri ct ny nj pa de md dc va wv nc sc ga fl al ms tn ky oh in mi il wi mn ia mo ar la tx ok ks ne sd nd "
         "mt wy co nm az ut nv id or wa ca hi pr").split()
STATES = ["us-" + c for c in ORDER]
PIECED = {"us-ca": ["north", "south"], "us-mt": ["west", "east"], "us-tx": ["north", "south", "west"]}
MIN_FREE_GB = float(os.environ.get("MIN_FREE_GB", "12"))
DOCKER = os.environ.get("DOCKER", "sudo -n docker").split()


def say(*a):
    print(time.strftime("%Y-%m-%d %H:%M:%S"), *a, flush=True)


def codes(c):
    return [c + "-" + p for p in PIECED[c]] if c in PIECED else [c]


def done(c):
    """Built (waiting in out/) or shipped, every piece of it."""
    return all(os.path.exists(os.path.join(ROOT, "out", x, x + ".json")) or os.path.exists(os.path.join(ROOT, "shipped", x + ".json")) for x in codes(c))


def main():
    a = sys.argv[1:]
    ship = "--ship" in a
    todo = STATES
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
            for x in codes(c):
                if subprocess.run([sys.executable, os.path.join(ROOT, "tools", "ship.py"), x]).returncode != 0:
                    say("stopping: shipping %s failed; its files are kept" % x)
                    return 1
    say("queue finished")
    return 0


if __name__ == "__main__":
    sys.exit(main())
