#!/usr/bin/env python3
"""Airbnb dated search around each park via headless Chromium.

For each park: search a ~20 mi box, 8+ bedrooms, Jan 16-18 2027 (and Jan 16-19),
parse the embedded JSON, route each result to the park with OSRM.
Prints JSON lines to stdout; saves raw pages to /tmp/trip/abs/.
"""
import base64, json, pathlib, re, subprocess, sys, time, urllib.parse, urllib.request

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
RAW = pathlib.Path("/tmp/trip/abs"); RAW.mkdir(exist_ok=True)
PARKS = {  # lon, lat
    "gw-ct": (-71.9551541, 41.4716821),
    "finsup": (-70.3108161, 41.6739608),
    "kahuna": (-71.1213752, 44.0412027),
    "danvers": (-70.9703007, 42.5970161),
    "gw-ma": (-71.8538049, 42.5465321),
}

def render(url, out):
    with open(out, "w") as f:
        subprocess.run(["timeout", "100", "chromium", "--headless=new", "--disable-gpu", f"--user-agent={UA}",
                        "--window-size=1400,3000", "--virtual-time-budget=30000", "--dump-dom", url],
                       stdout=f, stderr=subprocess.DEVNULL)
    return pathlib.Path(out).read_text()

def walk(o):
    if isinstance(o, dict):
        if "demandStayListing" in o and isinstance(o["demandStayListing"], dict):
            yield o
        for v in o.values(): yield from walk(v)
    elif isinstance(o, list):
        for v in o: yield from walk(v)

def texts(o):
    if isinstance(o, dict):
        for v in o.values(): yield from texts(v)
    elif isinstance(o, list):
        for v in o: yield from texts(v)
    elif isinstance(o, str):
        yield o

def parse(page):
    out = {}
    for m in re.finditer(r'<script[^>]*type="application/json"[^>]*>(.*?)</script>', page, re.S):
        try: data = json.loads(m.group(1))
        except Exception: continue
        for r in walk(data):
            d = r["demandStayListing"]
            lid = base64.b64decode(d["id"]).decode().split(":")[-1]
            c = d["location"]["coordinate"]
            blob = " | ".join(texts(r))
            br = re.search(r"(\d+) bedrooms?", blob)
            price = re.search(r"(\$[0-9,]+) (?:total|for \d+ nights)", blob)
            rating = re.search(r"([0-9.]+) out of 5 average rating, (\d+) reviews?", blob)
            name = d.get("description", {}).get("name", {}).get("localizedStringWithTranslationPreference", "")
            out[lid] = dict(id=lid, name=name, title=r.get("title", ""), lat=c["latitude"], lon=c["longitude"],
                            bedrooms=int(br.group(1)) if br else None, price=price.group(0) if price else None,
                            rating=f"{rating.group(1)} ({rating.group(2)})" if rating else None)
    return out

def drive(lon, lat, park):
    u = f"https://router.project-osrm.org/route/v1/driving/{lon},{lat};{park[0]},{park[1]}?overview=false"
    r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "trip-research-script/1.0"}), timeout=30))
    return round(r["routes"][0]["duration"] / 60, 1)

for key, (lon, lat) in PARKS.items():
    for checkout in ("2027-01-18", "2027-01-19"):
        found = {}
        for off in (0, 18, 36):
            q = dict(checkin="2027-01-16", checkout=checkout, min_bedrooms=8, search_by_map="true",
                     ne_lat=lat + 0.32, ne_lng=lon + 0.42, sw_lat=lat - 0.32, sw_lng=lon - 0.42,
                     items_offset=off, **{"room_types[]": "Entire home/apt"})
            url = "https://www.airbnb.com/s/homes?" + urllib.parse.urlencode(q)
            got = parse(render(url, RAW / f"{key}_{checkout[-2:]}_{off}.html"))
            new = {k: v for k, v in got.items() if k not in found}
            found.update(got)
            time.sleep(3)
            if len(new) < 18: break
        for v in found.values():
            try: v["drive_min"] = drive(v["lon"], v["lat"], (lon, lat))
            except Exception: v["drive_min"] = None
            v.update(park=key, checkout=checkout, url=f"https://www.airbnb.com/rooms/{v['id']}?check_in=2027-01-16&check_out={checkout}")
            print(json.dumps(v), flush=True)
        print(f"# {key} {checkout}: {len(found)} results", file=sys.stderr, flush=True)
