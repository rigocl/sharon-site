#!/usr/bin/env python3
"""Fetch Airbnb listing details (headless Chromium) for the available houses.
Writes avail_ab.json and photos to the report's img/ as ab<id>-<n>.jpg."""
import html, json, pathlib, re, subprocess, sys, time

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
IMG = pathlib.Path("/home/rigo/projects/sharon-site/mlk-weekend-2027/img")
T = "/tmp/trip/dl.tmp"
PICK = [  # park, id
    ("gw-ct", "18222435"), ("gw-ct", "864499748390998339"),
    ("finsup", "1145199407533548279"), ("finsup", "1180522293804520824"), ("finsup", "1031107255893658767"),
    ("finsup", "1124678222265756701"), ("finsup", "51581855"), ("finsup", "1061138246807803327"),
    ("kahuna", "19428317"), ("kahuna", "1592835231419889550"), ("kahuna", "1486134826238159825"),
    ("kahuna", "1490210845158770544"), ("kahuna", "1478547291994459085"),
    ("danvers", "882003832596565558"), ("danvers", "1166141569242122038"),
]
rows = {}
for l in open("/tmp/trip/ab_results.jsonl"):
    r = json.loads(l)
    d = rows.setdefault(r["id"], dict(r, prices={}))
    d["prices"][r["checkout"][-2:]] = r["price"]

def clean(x):
    x = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", x, flags=re.S)
    x = re.sub(r"<[^>]+>", "|", x)
    return re.sub(r"(\|\s*)+", "|", html.unescape(re.sub(r"\s+", " ", x)))

AMEN = {"Hot tub": r"\|Hot tub\||Private hot tub|Shared hot tub", "Sauna": r"\|(Private |Shared )?sauna\|",
        "Indoor pool": r"indoor pool|Private indoor|heated pool", "Game room": r"Pool table|Game console|Arcade|Ping pong|Foosball|Game room",
        "Fireplace": r"Indoor fireplace|fireplace", "Theater": r"Theater room|Movie theater|home theater",
        "Gym": r"\|Gym\||Exercise equipment", "EV charger": r"EV charger", "Kid gear": r"\|Crib\||Pack ’n play|High chair|Children’s"}
out = []
for park, lid in PICK:
    r = rows[lid]
    page_path = f"/tmp/trip/abd_{lid}.html"
    with open(page_path, "w") as f:
        subprocess.run(["timeout", "100", "chromium", "--headless=new", "--disable-gpu", f"--user-agent={UA}",
                        "--virtual-time-budget=25000", "--dump-dom",
                        f"https://www.airbnb.com/rooms/{lid}?check_in=2027-01-16&check_out=2027-01-18&adults=16"],
                       stdout=f, stderr=subprocess.DEVNULL)
    s = open(page_path).read(); t = clean(s)
    def g(p):
        m = re.search(p, t); return m.group(1) if m else None
    br = g(r"\|(\d+) bedrooms?\|"); baths = g(r"\|([0-9.]+) (?:private |shared )?baths?\|"); guests = g(r"\|(\d+\+?) guests?\|")
    rating = re.search(r"Rated ([0-9.]+) out of 5 from (\d+) reviews", t)
    town = g(r"\|Entire (?:home|villa|cabin|place|guesthouse|condo|cottage|townhouse|rental unit) in ([^|]+)\|")
    offers = t[t.find("What this place offers"):t.find("What this place offers") + 6000] if "What this place offers" in t else t
    amen = {k: True for k, p in AMEN.items() if re.search(p, offers, re.I)}
    pics = list(dict.fromkeys(re.findall(r"https://a0\.muscache\.com/im/pictures/(?:hosting/|miso/)?Hosting-[^\"'?\s]+\.(?:jpe?g|webp)", s)))[:5]
    n = 0
    for u in pics:
        subprocess.run(["curl", "-sL", "--max-time", "30", "-A", UA, "-o", T, u + "?im_w=1200"])
        mt = subprocess.run(["file", "-b", "--mime-type", T], capture_output=True, text=True).stdout
        if mt.startswith("image/"):
            n += 1; subprocess.run(["magick", T, "-resize", "1000x1000>", "-quality", "80", str(IMG / f"ab{lid}-{n}.jpg")])
    rec = dict(park=park, key=f"ab{lid}", name=r["name"], town=town, drive=r["drive_min"], br=br, baths=baths, sleeps=guests,
               rating=f"{rating.group(1)} ({rating.group(2)})" if rating else None, a=amen,
               p18=r["prices"].get("18"), p19=r["prices"].get("19"), url=f"https://www.airbnb.com/rooms/{lid}", photos=n)
    out.append(rec)
    print(json.dumps(rec), flush=True)
    time.sleep(2)
json.dump(out, open("/tmp/trip/avail_ab.json", "w"), indent=1)
