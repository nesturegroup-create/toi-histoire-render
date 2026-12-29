#!/usr/bin/env python3
"""Bake every place a project film uses, once, so render workers only draw frames.

Usage: python tools/bake_sets.py projects/<slug>
Places are read from the film file: scene('place', ...) and go(..., 'place', ...)
calls, plus any place names listed in projects/<slug>/places.txt (one per line).
Baked light goes to the engine cache (~/.cache/toi-histoire or $KAHANI_CACHE).
"""
import os
import re
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "engine", "scripts")
sys.path.insert(0, SCRIPTS)


def places_for(project):
    src = open(os.path.join(project, "film.py"), encoding="utf-8").read()
    found = set(re.findall(r"(?:scene|go)\([^)]*?'([a-z][a-z0-9_]*)'", src))
    # keep only names that are real set modules or project-local set files
    sets_dir = os.path.join(SCRIPTS, "sets")
    known = {f[:-3] for f in os.listdir(sets_dir) if f.endswith(".py")}
    known |= {f[:-3] for f in os.listdir(project) if f.endswith(".py")}
    places = sorted(found & known)
    extra = os.path.join(project, "places.txt")
    if os.path.exists(extra):
        places = sorted(set(places) | {ln.strip() for ln in open(extra) if ln.strip()})
    return places


def main():
    project = os.path.abspath(sys.argv[1])
    sys.path.insert(0, project)
    from engine.studio import ensure

    places = places_for(project)
    print("places:", ", ".join(places) or "(none found)")
    for place in places:
        t0 = time.time()
        ensure(place)
        print(f"baked {place} in {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
