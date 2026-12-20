#!/usr/bin/env python3
"""VRBO dated search per park through headless Chromium, reusing the profile that
passed VRBO's human check in a visible window. Parses result cards, keeps 8+
bedrooms, routes each card's town to the park (town-level OSRM). JSON lines out."""
import html, json, pathlib, re, subprocess, sys, time, urllib.parse, urllib.request

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
RAW = pathlib.Path("/tmp/trip/vrs"); RAW.mkdir(exist_ok=True)
PARKS = {  # destination string, park lon/lat
    "gw-ct": ("Mashantucket, Connecticut", (-71.9551541, 41.4716821)),
    "finsup": ("Hyannis, Massachusetts", (-70.3108161, 41.6739608)),
    "kahuna": ("North Conway, New Hampshire", (-71.1213752, 44.0412027)),
    "danvers": ("Danvers, Massachusetts", (-70.9703007, 42.5970161)),
    "gw-ma": ("Fitchburg, Massachusetts", (-71.8538049, 42.5465321)),
}
GEO = {}

def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "trip-research-script/1.0"}), timeout=30))

def town_drive(town, state, park):
    q = f"{town}, {state}"
    if q not in GEO:
        f = get("https://photon.komoot.io/api/?limit=1&q=" + urllib.parse.quote(q))["features"]
        GEO[q] = f[0]["geometry"]["coordinates"] if f else None
        time.sleep(0.5)
    c = GEO[q]
    if not c: return None
    r = get(f"https://router.project-osrm.org/route/v1/driving/{c[0]},{c[1]};{park[0]},{park[1]}?overview=false")
    return round(r["routes"][0]["duration"] / 60, 1)

def render(url, out):
    with open(out, "w") as f:
        subprocess.run(["timeout", "120", "chromium", "--headless=new", "--disable-gpu", "--user-data-dir=/tmp/trip/vrbo-prof",
                        f"--user-agent={UA}", "--window-size=1400,6000", "--virtual-time-budget=35000", "--dump-dom", url],
                       stdout=f, stderr=subprocess.DEVNULL)
    return pathlib.Path(out).read_text()

def clean(x):
    x = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", x, flags=re.S)
    x = re.sub(r"<[^>]+>", "|", x)
    return re.sub(r"(\|\s*)+", "|", re.sub(r"\s+", " ", html.unescape(x).replace("\xa0", " ")))

def parse(page):
    parts = page.split('data-stid="open-product-information"')
    cards, prev = [], 0
    for i in range(len(parts) - 1):
        hrefs = re.findall(r'href="(/[0-9]{5,9}(?:ha|vb)?)\?', parts[i])
        title = re.search(r"More information about (.*?), opens", parts[i + 1][:600])
        if not hrefs or not title: continue
        text = clean(parts[i])
        seg = text[text.rfind("Photo gallery for "):] if "Photo gallery for " in text else text[-2500:]
        br = re.search(r"(\d+) bedrooms?", seg)
        loc = re.search(r"\|([^|]+?), [0-9.]+ mi from ([^|]+)\|", seg)
        price = re.search(r"(\$[0-9,]+) for (\d+) nights", seg)
        rating = re.search(r"\|([0-9.]+) out of 10\|", seg)
        nrev = re.search(r"\((\d+) reviews?\)", seg)
        amen = re.search(r"\|((?:[A-Z][^|,]{2,30}(?:, )?){1,6})\|[0-9.]+\|[0-9.]+ out of 10", seg)
        cards.append(dict(id=hrefs[-1].strip("/"), title=html.unescape(title.group(1)),
                          town=loc.group(1).strip() if loc else None,
                          bedrooms=int(br.group(1)) if br else None,
                          price=f"{price.group(1)} for {price.group(2)} nights" if price else None,
                          rating=(f"{rating.group(1)}/10" + (f" ({nrev.group(1)})" if nrev else "")) if rating else None,
                          amenities=amen.group(1) if amen else None))
    return cards

for key, (dest, park) in PARKS.items():
    state = dest.split(", ")[1]
    for end in ("2027-01-18", "2027-01-19"):
        q = dict(destination=dest, startDate="2027-01-16", endDate=end, adults=16, minBedrooms=8, sort="RECOMMENDED")
        url = "https://www.vrbo.com/search?" + urllib.parse.urlencode(q)
        page = render(url, RAW / f"{key}_{end[-2:]}.html")
        if "Bot or Not" in page:
            print(f"# {key} {end}: BOT CHECK", file=sys.stderr, flush=True); continue
        cards = parse(page)
        keep = [c for c in cards if (c["bedrooms"] or 0) >= 8]
        for c in keep:
            try: c["drive_min"] = town_drive(c["town"], state, park) if c["town"] else None
            except Exception: c["drive_min"] = None
            c.update(park=key, checkout=end, url=f"https://www.vrbo.com/{c['id']}?startDate=2027-01-16&endDate={end}&adults=16")
            print(json.dumps(c), flush=True)
        print(f"# {key} {end}: {len(cards)} cards, {len(keep)} with 8+ BR", file=sys.stderr, flush=True)
        time.sleep(4)
