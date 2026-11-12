#!/usr/bin/env python3
"""Regenerate talkmap/org-locations.js from the `location` field of _talks/*.md.

Usage (from the repo root):  python3 scripts/build_talkmap.py

Uses only the Python standard library. Locations are geocoded with OpenStreetMap
Nominatim (max 1 request/second) and cached in scripts/talkmap_geocache.json, so
only new locations cause network requests. Commit the cache and the output.
"""
import glob, json, os, re, sys, time, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "scripts", "talkmap_geocache.json")
OUT = os.path.join(ROOT, "talkmap", "org-locations.js")
UA = "johnsonlab-github-io-talkmap/1.0 (https://johnsonlab.github.io)"


def front_matter(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    fm = {}
    for line in (m.group(1) if m else "").splitlines():
        k, _, v = line.partition(":")
        if v.strip():
            fm[k.strip()] = v.strip().strip("\"'")
    return fm


def normalize(loc):
    loc = loc.strip().rstrip(".")
    loc = re.sub(r"\bU\.S\.A\b\.?", "USA", loc)
    loc = re.sub(r"\bU\.K\b\.?", "UK", loc)
    return loc


def geocode(loc, cache):
    if loc in cache:
        return cache[loc]
    url = "https://nominatim.openstreetmap.org/search?format=json&limit=1&q=" + urllib.parse.quote(loc)
    time.sleep(1.1)
    try:
        r = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30))
    except Exception as e:
        print("  geocode error for %r: %s" % (loc, e), file=sys.stderr)
        return None
    cache[loc] = [float(r[0]["lat"]), float(r[0]["lon"])] if r else None
    return cache[loc]


def main():
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    points, missing = [], []
    for path in sorted(glob.glob(os.path.join(ROOT, "_talks", "*.md"))):
        fm = front_matter(path)
        if "location" not in fm:
            continue
        loc = normalize(fm["location"])
        ll = geocode(loc, cache)
        if not ll:
            missing.append((os.path.basename(path), loc))
            continue
        title = fm.get("title", "").replace("*", "").strip()
        desc = "%s<br />%s; %s (%s)" % (title, fm.get("venue", ""), fm["location"].rstrip("."), fm.get("date", "")[:4])
        points.append([desc, ll[0], ll[1]])
    json.dump(cache, open(CACHE, "w"), indent=1, sort_keys=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("var addressPoints = " + json.dumps(points, indent=2, ensure_ascii=False) + ";\n")
    print("wrote %d points to %s" % (len(points), os.path.relpath(OUT, ROOT)))
    for name, loc in missing:
        print("  NOT FOUND:", name, loc)


if __name__ == "__main__":
    main()
