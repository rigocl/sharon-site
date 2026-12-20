#!/usr/bin/env python3
"""Build ../mlk-weekend-2027.html: MLK weekend 2027 indoor water parks and 8+ bedroom rentals.

Park and house data live in this file. extras.json adds per-house cross-site
links, prices, availability notes and amenity corrections. Photos are in img/
as <key>-<n>.jpg; the first is the card's main photo.
Run: python3 build_report.py
"""
import html, json, pathlib



HERE = pathlib.Path(__file__).parent
# Published at /mlk-weekend-2027.html (the URL that was shared), beside this folder.
OUT = HERE.parent / "mlk-weekend-2027.html"
IMG = HERE.name + "/img"
AVAIL = json.loads((HERE / "avail.json").read_text())
OPEN = {a["existing"]: a for a in AVAIL if a.get("existing")}
EXTRAS = json.loads((HERE / "extras.json").read_text()) if (HERE / "extras.json").exists() else {}

AMEN = ["Hot tub", "Sauna", "Indoor pool", "Game room", "Fireplace", "Theater", "Gym", "EV charger", "Kid gear"]

PARKS = [
 dict(key="gw-ct", name="Great Wolf Lodge Mashantucket", place="Mashantucket, CT", drive="about 1h30 from Sharon",
      url="https://www.greatwolf.com/connecticut/water-park", size="91,000 sq ft, 84°F",
      feats={"Wave pool": True, "Lazy river": True, "Slides": "7, incl. bowl and family raft", "Kids area": True},
      hours="Not published for MLK weekend", pass_="From $40", pass_url="https://www.greatwolf.com/connecticut/daypass",
      note="Largest and newest park on the list (opened May 2025). Reviewers mention crowding.",
      houses=[
  dict(key="norwich", name="Mansion Near Casinos", town="Norwich, CT", drive=18, br="9-10", baths="4+", sleeps=14, rating="9.4/10",
       url="https://www.vrbo.com/1173466", site="VRBO",
       a={"Hot tub": "In enclosed sunroom", "Game room": "Billiards room", "Kid gear": "Toys"},
       notes="1896 mansion, gourmet kitchen, in-ground outdoor pool (closed in winter). Title says 9 BR, header says 10."),
  dict(key="stonington", name="Waterfront Compound, 6BR Home + 4 Cottages", town="Stonington, CT", drive=25, br="10 (6 + 4 cottages)", baths="6+", sleeps=24, rating="8.8/10",
       url="https://www.vrbo.com/2879739", site="VRBO",
       a={"EV charger": True},
       notes="12 acres on Wequetequock Cove. Deck dines 18. Kayaks and paddleboards. Dog-friendly. Main house alone is 6 BR."),
      ],
      near=[
  dict(key="ferncrest", miss="31 min drive", name="Magnificent Ferncrest", town="Groton (Eastern Point), CT", drive=31, br=8, baths="5.5", sleeps=20, rating="—",
       url="https://www.vrbo.com/2487892", site="VRBO", a={"Game room": "Pool table, big TV, video games"},
       notes="Two blocks from Eastern Point Beach. Kitchen dines 8-10 plus semi-formal dining room. Screened porch, tower room. No parties."),
      ]),
 dict(key="finsup", name="Fins Up! at Margaritaville Cape Cod", place="Hyannis, MA", drive="about 1h15 from Sharon",
      url="https://margaritavilleresorts.com/margaritaville-resort-cape-cod/waterpark", size="30,000 sq ft",
      feats={"Wave pool": True, "Lazy river": True, "Slides": "Twisting slides (48 in. minimum)", "Kids area": True},
      hours="Sat 10am-8 or 9pm (pages differ), Sun 10am-8pm, Mon 3-8pm", pass_="Daily passes sold; spectators need one too",
      pass_url="https://www.margaritavilleresorts.com/margaritaville-resort-cape-cod/waterpark/daily-park-passes",
      note="Life jackets not provided; towels $8.50. Cape houses are often summer-only, so check winter rules.",
      houses=[
  dict(key="bursley", name="Bursley Manor", town="West Barnstable, MA", drive=10, br=8, baths=7.5, sleeps="16+", rating="4.94 (48)",
       url="https://www.airbnb.com/rooms/43767400", site="Airbnb",
       a={"Hot tub": True, "Sauna": "Plus cold plunge"},
       notes="Restored 1670 farmhouse, apartment wing and carriage house. 2 kitchens, 5 lounges, fire pits. Pets welcome."),
  dict(key="sandwich", name="Cape Cod Estate: 2 Homes + Game Barn", town="Sandwich, MA", drive=25, br=9, baths=5, sleeps=20, rating="10/10",
       url="https://www.vrbo.com/4045283", site="VRBO",
       a={"Hot tub": True, "Game room": "Barn: pool table, foosball, arcade, big TV", "Fireplace": True},
       notes="Clay tennis court. Outdoor pool May-Sep only."),
  dict(key="anchor", name="Anchor to Windward", town="Osterville, MA", drive=13, br="8 (two houses)", baths=7.5, sleeps=20, rating="—",
       url="https://www.vrbo.com/4891132", site="VRBO",
       a={"Hot tub": "7-person", "Game room": "Billiards, wet bar"},
       notes="Waterfront with private beach and deep-water dock."),
  dict(key="yarmouth", name="Waterfront 9BR + Guest House", town="West Yarmouth, MA", drive=11, br="10", baths="10+", sleeps=26, rating="9.2/10",
       url="https://www.vrbo.com/4406061", site="VRBO",
       a={"Hot tub": True},
       notes="On Lewis Bay beach. Pet-friendly. Page gives 10 BR in header, 9 + 2 in text."),
  dict(key="seacaptain", name="Sea Captain's Estate", town="Centerville, MA", drive=9, br=8, baths=4.5, sleeps=20, rating="—",
       url="https://www.vrbo.com/2617684", site="VRBO",
       a={},
       notes="5,600 sq ft on 1.37 acres. Pickleball court. Heated outdoor pool (summer). $255 booking fees."),
  dict(key="pearl", name="The Pearl at Sesuit Neck", town="Dennis, MA", drive=24, br=9, baths=5.5, sleeps="—", rating="—",
       url="https://www.vrbo.com/2445116", site="VRBO",
       a={"Game room": "Ping-pong", "Fireplace": True},
       notes="Two halves, each with kitchen and laundry. Dining seats 12. Pool mid-May to mid-Oct."),
  dict(key="hyannis9", name="Walk to Beaches & Ferries, 9BR", town="Hyannis, MA", drive=7, br=9, baths=4, sleeps=20, rating="—",
       url="https://www.vrbo.com/3978746", site="VRBO",
       a={},
       notes="Main house, in-law wing and cottage. 2 kitchens, fire pit."),
      ],
      near=[
  dict(key="copperbeech", miss="37 min drive", name="Copper Beech House", town="Falmouth, MA", drive=37, br=9, baths=6, sleeps=18, rating="—",
       url="https://vrbo.com/2460320", site="VRBO", a={}, notes="2 kitchens, bocce court, dining room with two table sets."),
  dict(key="greywhale", miss="7 bedrooms", name="Grey Whale", town="Cotuit, MA", drive="~15", br=7, baths=5, sleeps=24, rating="3.8",
       url="https://www.weneedavacation.com/Cape-Cod/Cotuit-Vacation-Rental-34400", site="WeNeedaVacation",
       a={"Sauna": True, "Fireplace": True}, price="Off-season $3,400-$6,400 (page)", notes="Main house plus guest house. Kitchen seats 16. 3-night minimum."),
      ]),
 dict(key="kahuna", name="Kahuna Laguna", place="North Conway, NH", drive="about 2h45 from Sharon",
      url="https://www.kahunalaguna.com/", size="Small",
      feats={"Wave pool": None, "Lazy river": False, "Slides": "Slide tower with tipping bucket", "Kids area": True},
      hours="Open every day of the year", pass_="Day visitors welcome; price not published", pass_url="https://www.kahunalaguna.com/",
      note="Smallest park, but the most and best-equipped houses. Ski season: plan for snow driving.",
      houses=[
  dict(key="campconway", name="Camp Conway, 9BR Lodge", town="Conway, NH", drive=12, br=9, baths=3, sleeps=16, rating="9.6/10",
       url="https://www.vrbo.com/2949690", site="VRBO",
       a={"Sauna": True, "Indoor pool": "Private, heated", "Game room": True, "Fireplace": True},
       notes="Only house in the report with a heated indoor pool. Fire pit. Pet-friendly."),
  dict(key="seavey", name="Seavey Compound (2 homes)", town="North Conway, NH", drive=3, br=10, baths=6, sleeps=26, rating="4.93",
       url="https://www.airbnb.com/rooms/1315560777596560577", site="Airbnb",
       a={"Hot tub": "Two", "Game room": True},
       notes="Renovated 2026. 2 kitchens, 2 living rooms, fenced yards, parking for 10. Walk to town. Dogs OK."),
  dict(key="village20", name="Sleeps 20, In Village, 10 Bath", town="North Conway, NH", drive=3, br=9, baths=10, sleeps="16-20", rating="10/10",
       url="https://www.vrbo.com/4783789", site="VRBO",
       a={"Hot tub": True, "Game room": "Arcade", "Kid gear": "Toddler play area"},
       notes="Walk to Cranmore. Two living rooms. Noise monitors."),
  dict(key="klodge", name="K-Lodge", town="North Conway, NH", drive=4, br=9, baths=4.5, sleeps=22, rating="—",
       url="https://www.vrbo.com/126107", site="VRBO",
       a={"Hot tub": True, "Game room": "Pool table, pub-style lower level", "Fireplace": "Wood stove + gas"},
       notes="Families only. Parking for 8. Under a mile from Cranmore."),
  dict(key="locust", name="Locust Lodge #2 + #3", town="North Conway, NH", drive="walk", br="12 (two homes)", baths=10, sleeps=28, rating="10/10",
       url="https://www.vrbo.com/4766177", site="VRBO",
       a={"Hot tub": "Two", "Game room": "Two: pool, foosball, shuffleboard"},
       notes="3-7 min WALK to Kahuna Laguna. Booked together. Renter must be over 25."),
  dict(key="retreat", name="Large White Mountain Retreat", town="Intervale, NH", drive=7, br=10, baths="—", sleeps=24, rating="10/10",
       url="https://www.vrbo.com/2186093", site="VRBO",
       a={"Hot tub": True, "Game room": "Arcade"},
       notes="Open-plan kitchen, dining and lounge."),
  dict(key="pinebrook", name="Pine Brook Lodge", town="North Conway, NH", drive=3, br=9, baths=5, sleeps="16+", rating="5.0 (147)",
       url="https://www.airbnb.com/rooms/11928500", site="Airbnb",
       a={},
       notes="Airbnb Guest Favourite, top 1%. Highest review count in the report."),
  dict(key="wmescape", name="White Mountains Escape (2 townhouses)", town="North Conway, NH", drive=3, br=8, baths="—", sleeps=20, rating="—",
       url="https://www.vrbo.com/4322285", site="VRBO",
       a={"Fireplace": "Stone, in each house"},
       notes="Across from Cranmore. No parties; 2 cars per unit; $1,000 hold. Pool summer only."),
  dict(key="skier", name="NH Skier's Paradise", town="Bartlett / Glen, NH", drive="14-24", br=8, baths=4, sleeps=22, rating="9.4/10 · 4.68 (202)",
       url="https://www.vrbo.com/4991109ha", site="VRBO",
       a={"Game room": "Pool table, foosball"},
       notes="Title mentions a sauna; description does not. Pet-friendly."),
  dict(key="wolfville", name="Historic Wolfville Mountain Home", town="Bartlett, NH", drive=24, br=11, baths="—", sleeps=25, rating="—",
       url="https://www.vrbo.com/2283553", site="VRBO",
       a={"Game room": "Entertainment room", "Kid gear": "Two 10-bed bunk rooms"},
       notes="Mt. Washington views. Oversized dining room. No pets."),
  dict(key="saco", name="Saco River House", town="Conway, NH", drive=12, br=8, baths=4, sleeps=16, rating="—",
       url="https://www.findrentals.com/mount-washington-valley/p117222", site="FindRentals",
       a={"Hot tub": True, "Game room": "Pool table"},
       notes="3-night minimum. No refunds. Private river access."),
      ],
      near=[
  dict(key="winsor", miss="6 bedrooms", name="Winsor Lodge", town="Conway, NH", drive="~12", br=6, baths="—", sleeps=16, rating="—",
       url="https://www.vrbo.com/2853105", site="VRBO", a={"Hot tub": True, "Sauna": True, "Game room": "Arcade, bar"},
       notes="On the Saco River, 280 East Side Road."),
  dict(key="applebrook", miss="75 min drive", name="Applebrook", town="Jefferson, NH", drive=75, br=11, baths="—", sleeps="—", rating="4.85",
       url="https://www.airbnb.com/rooms/44891816", site="Airbnb", a={}, notes="5 minutes from Santa's Village, far from Kahuna Laguna."),
      ]),
 dict(key="danvers", name="Water Park of New England", place="Danvers, MA", drive="about 1h from Sharon",
      url="https://waterparknewengland.com/attractions/", size="65,000 sq ft",
      feats={"Wave pool": "Toddler wave pool only", "Lazy river": True, "Slides": "4 body and raft slides", "Kids area": True},
      hours="Sat-Sun 11am-7pm; MLK Monday not published", pass_="$30-$40; sells out, book ahead",
      pass_url="https://waterparknewengland.ltibooking.com/categories/day-tickets",
      note="Closest to Sharon. Indoor and outdoor hot tubs at the park. Few big houses nearby.",
      houses=[
  dict(key="smiths", name="Spacious Home 9BR/5BA, Smiths Point", town="Manchester-by-the-Sea, MA", drive=28, br=9, baths=5, sleeps=19, rating="—",
       url="https://www.vrbo.com/618638", site="VRBO",
       a={"Game room": "Bumper pool table", "Fireplace": "Wood-burning", "Kid gear": "High chairs, 3 Pack and Plays, gates"},
       notes="Steps from Singing Beach. Parking for 6. Pool summer only."),
      ],
      near=[
  dict(key="cranberry", miss="36 min drive", name="Cranberry Hill, 22-Acre Estate", town="East Gloucester, MA", drive=36, br=9, baths="—", sleeps=22, rating="—",
       url="https://www.vrbo.com/4621757", site="VRBO",
       a={"Game room": "Pool table", "Gym": "Squat rack, Peloton, yoga studio", "Fireplace": True, "Kid gear": "Bunk room"},
       notes="Ocean views. Two dishwashers, double oven, butler's kitchen. Dining room seats all 22. No events."),
  dict(key="salisbury", miss="37 min drive", name="Historic Oceanfront Mansion", town="Salisbury, MA", drive=37, br=8, baths="—", sleeps=21, rating="9.8/10",
       url="https://www.vrbo.com/232482ha", site="VRBO", a={"Game room": "Arcade"}, notes="1 minute walk to Salisbury Beach. Garage parking. 11 beds."),
      ]),
 dict(key="gw-ma", name="Great Wolf Lodge New England", place="Fitchburg, MA", drive="about 1h15 from Sharon",
      url="https://www.greatwolf.com/new-england/water-park", size="68,000 sq ft, 84°F",
      feats={"Wave pool": True, "Lazy river": True, "Slides": "6, incl. 6-storey tornado", "Kids area": True},
      hours="Not published for MLK weekend", pass_="From $40", pass_url="https://www.greatwolf.com/new-england/daypass",
      note="No 8+ bedroom house within 30 minutes.",
      houses=[],
      near=[
  dict(key="castle", miss="39 min drive", name="Gothic Castle, Sunridge Farm", town="Rindge, NH", drive=39, br=8, baths=5.5, sleeps=22, rating="10/10",
       url="https://www.vrbo.com/240837", site="VRBO",
       a={"Hot tub": True, "Game room": "Pro pool table, ping-pong, foosball, darts, bar", "Gym": True, "Fireplace": "Four", "Kid gear": "Play floor, trampoline, treehouse"},
       price="From $1,600/night (FindRentals page)", links=[{"site":"FindRentals","url":"https://www.findrentals.com/find/p62400"}],
       notes="11,000 sq ft on 500 acres with cross-country ski trails, sledding and skating. 3-night minimum on MLK weekend. Renter 30+."),
      ]),
]

e = html.escape
GA = """<script async src="https://www.googletagmanager.com/gtag/js?id=G-R87ZSQXB4N"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag("js",new Date());gtag("config","G-R87ZSQXB4N");</script>"""

def img(key, cls="hero"):
    ims = sorted(p.name for p in (HERE / "img").glob(f"{key}-*.jpg"))
    if not ims:
        return f'<div class="{cls} ph">No photo available</div>'
    main = f'<img class="{cls} main" loading="lazy" src="{IMG}/{ims[0]}" alt="">'
    thumbs = "".join(f'<img loading="lazy" src="{IMG}/{u}" alt="" onclick="swap(this)">' for u in ims[1:5])
    return main + (f'<div class="thumbs">{thumbs}</div>' if thumbs else "")

def chip(label, val):
    if val is True: return f'<span class="chip y">✓ {e(label)}</span>'
    if val is False: return f'<span class="chip n">✗ {e(label)}</span>'
    if val is None: return f'<span class="chip u">? {e(label)}</span>'
    return f'<span class="chip y" title="{e(str(val))}">✓ {e(label)}: {e(str(val))}</span>'

AIRBNB_NOTE = ("Airbnb, checked 2026-12-20: “Those dates are not available” for Jan 16-18 and Jan 16-19, "
               "although the calendar does not block those days. Likely a check-in day or minimum-stay rule; ask the host.")

def offers_html(offers):
    short = lambda v: v.split(" for ")[0] if v else v
    offers = [{**o, "p2": short(o.get("p2")), "p3": short(o.get("p3"))} for o in offers]
    rows = "".join(f'<tr><td><a href="{e(o["url"])}" target="_blank">{e(o["site"])}</a></td><td>{e(o.get("p2") or "not offered")}</td><td>{e(o.get("p3") or "not offered")}</td></tr>' for o in offers)
    return f'<table class="offers"><tr><th></th><th>2 nights (16-18)</th><th>3 nights (16-19)</th></tr>{rows}</table>'

def avail_card(a):
    if a.get("existing"):
        h = next(x for p in PARKS for x in p["houses"] + p["near"] if x["key"] == a["existing"])
        a = {**h, **a, "key": h["key"], "photos": h["key"], "notes": (a.get("note", "") + " " + h["notes"]).strip()}
    drive = f'{a["drive"]} min' if not str(a["drive"]).endswith("walk") else "walking distance"
    chips = "".join(chip(k, a["a"][k]) for k in AMEN if k in a["a"])
    return f'''<article class="card open">{img(a.get("photos") or a["key"])}
<div class="body"><h4>{e(a["name"])}</h4><div class="sub">{e(str(a["town"]))} · 🚗 {e(drive)} to park</div>
<div class="stats"><b>{e(str(a["br"]))}</b> bedrooms · <b>{e(str(a["baths"]))}</b> baths · sleeps <b>{e(str(a["sleeps"]))}</b> · ★ {e(str(a["rating"]))}</div>
{offers_html(a["offers"])}<div class="chips">{chips}</div><p>{e(a["notes"])}</p></div></article>'''

def open_section():
    out = ""
    for p in PARKS:
        cards = [a for a in AVAIL if a["park"] == p["key"]]
        if not cards: continue
        out += f'<h3>{e(p["name"])} <span class="sub">({len(cards)})</span></h3><div class="grid">{"".join(avail_card(a) for a in cards)}</div>'
    return f'''<section id="open"><div class="openhead"><h2>✅ Open on your dates</h2>
<p>Houses with 8+ bedrooms within 30 minutes of a park that Airbnb or VRBO offered for Sat Jan 16 - Mon Jan 18, 2027 (or Jan 16-19) in a dated search on 2026-12-20. Totals include the fees the site showed, before taxes. Prices and availability change; check before booking.</p></div>{out}</section>'''

def house(h):
    x = EXTRAS.get(h["key"], {})
    h = {**h, **{k: v for k, v in x.items() if k in ("rating", "baths", "sleeps", "price")}}
    a = {**h["a"], **x.get("a", {})}
    links = [dict(site=h["site"], url=h["url"])] + h.get("links", []) + x.get("links", [])
    seen, uniq = set(), []
    for l in links:
        if l["url"] not in seen: seen.add(l["url"]); uniq.append(l)
    lk = " ".join(f'<a class="btn" href="{e(l["url"])}" target="_blank">{e(l["site"])}</a>' for l in uniq)
    chips = "".join(chip(k, a[k]) for k in AMEN if k in a)
    missing = [k for k in AMEN if k not in a]
    drive = f'{h["drive"]} min' if not str(h["drive"]).endswith("walk") else "walking distance"
    badge = f'<span class="badge">Missed cutoff: {e(h["miss"])}</span>' if h.get("miss") else ""
    price = f'<div class="price">💲 {e(h["price"])}</div>' if h.get("price") else '<div class="price none">💲 No price published without dates</div>'
    avail = f'<div class="avail">⚠ {e(AIRBNB_NOTE)}</div>' if x.get("avail") == "airbnb" else ""
    if h["key"] in OPEN:
        o = OPEN[h["key"]]["offers"]
        avail = '<div class="isopen">✅ Open Jan 16-18: ' + " · ".join(f'{e(x["site"])} {e(x.get("p2") or (x.get("p3") or "") + " (3 nights)")}' for x in o) + "</div>"
    return f'''<article class="card{' miss' if badge else ''}">{badge}{img(h["key"])}
<div class="body"><h4>{e(h["name"])}</h4><div class="sub">{e(h["town"])} · 🚗 {e(drive)} to park</div>
<div class="stats"><b>{e(str(h["br"]))}</b> bedrooms · <b>{e(str(h["baths"]))}</b> baths · sleeps <b>{e(str(h["sleeps"]))}</b> · ★ {e(str(h["rating"]))}</div>
{price}{avail}<div class="chips">{chips}</div>
<div class="nl">Not listed: {e(", ".join(missing)) or "none"}</div>
<p>{e(h["notes"])}</p><div class="links">{lk}</div></div></article>'''

def park(p):
    chips = "".join(chip(k, v) for k, v in p["feats"].items())
    hs = "".join(house(h) for h in p["houses"]) or '<p class="empty">No house with 8 or more bedrooms within 30 minutes.</p>'
    near = "".join(house(h) for h in p["near"])
    n = len(p["houses"])
    return f'''<section id="{p["key"]}"><div class="park"><div class="pimgs">{img(p["key"], "parkimg")}</div>
<div class="pbody"><h2>{e(p["name"])}</h2><div class="sub">{e(p["place"])} · {e(p["drive"])} · {e(p["size"])}</div>
<div class="chips">{chips}</div>
<p><b>MLK weekend hours:</b> {e(p["hours"])}<br><b>Day pass:</b> <a href="{e(p["pass_url"])}" target="_blank">{e(p["pass_"])}</a></p>
<p class="note">{e(p["note"])}</p><a class="btn" href="{e(p["url"])}" target="_blank">Park website</a></div></div>
<h3>{n} rental{"s" if n != 1 else ""} with 8+ bedrooms within 30 minutes</h3>
<div class="grid">{hs}</div>
{f'<h3 class="mh">Just missed the cutoff ({len(p["near"])})</h3><div class="grid">{near}</div>' if near else ""}</section>'''

nav = f'<a class="navopen" href="#open">✅ Open on your dates <span>{len(AVAIL)}</span></a>' + "".join(f'<a href="#{p["key"]}">{e(p["name"])} <span>{len(p["houses"])}+{len(p["near"])}</span></a>' for p in PARKS)
CSS = """
*{box-sizing:border-box}body{margin:0;font:15px/1.5 system-ui,sans-serif;background:#f4f7fb;color:#1c2733}
header{background:linear-gradient(135deg,#0a6ebd,#17b3c7);color:#fff;padding:40px 24px}
header h1{margin:0 0 6px;font-size:30px}header p{margin:4px 0;opacity:.95;max-width:900px}
nav{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid #dde5ee;display:flex;gap:6px;flex-wrap:wrap;padding:10px 24px}
nav a{padding:6px 12px;border-radius:999px;background:#eef4fa;color:#0a5a99;text-decoration:none;font-weight:600;font-size:14px}
nav a span{background:#0a6ebd;color:#fff;border-radius:999px;padding:0 7px;margin-left:4px;font-size:12px}
main{max-width:1240px;margin:0 auto;padding:24px}section{margin:0 0 48px}
.park{display:grid;grid-template-columns:420px 1fr;background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 2px 10px #0001}
.parkimg{width:100%;height:100%;min-height:260px;object-fit:cover}.pbody{padding:20px 24px}.pbody h2{margin:0}
.sub{color:#5b6b7b;font-size:14px}.note{background:#fff7e0;padding:8px 12px;border-radius:8px}
h3{margin:28px 0 12px}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:18px}
.card{background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 2px 10px #0001;display:flex;flex-direction:column}
.hero{width:100%;height:220px;object-fit:cover;display:block}.ph{display:flex;align-items:center;justify-content:center;background:#dde7f0;color:#789}
.thumbs{display:flex;gap:2px}.thumbs img{width:100%;height:70px;object-fit:cover;display:block}.thumbs img{flex:1;min-width:0;cursor:pointer}.thumbs img:hover{opacity:.8}
.body{padding:14px 16px;display:flex;flex-direction:column;gap:6px;flex:1}.body h4{margin:0;font-size:17px}.body p{margin:0}
.stats b{color:#0a5a99}.chips{display:flex;flex-wrap:wrap;gap:5px}
.chip{font-size:12.5px;padding:2px 9px;border-radius:999px}.y{background:#dcf5e3;color:#14612d}.n{background:#fde2e2;color:#8a1f1f}.u{background:#eceff3;color:#667}
.nl{font-size:12px;color:#8693a0}.links{margin-top:auto;display:flex;gap:6px;flex-wrap:wrap}
.btn{display:inline-block;padding:5px 12px;border-radius:8px;background:#0a6ebd;color:#fff;text-decoration:none;font-size:13px;font-weight:600}
details{margin-top:14px;background:#fff;border-radius:10px;padding:10px 16px}.why{color:#8693a0}.empty{color:#667}
.badge{position:absolute;top:10px;left:10px;background:#e0a800;color:#222;font-weight:700;font-size:12.5px;padding:3px 10px;border-radius:999px;z-index:2}.card{position:relative}.miss{opacity:.93}.mh{color:#8a6d00}.price{font-weight:600;color:#14612d}.price.none{color:#8693a0;font-weight:400}.avail{font-size:12.5px;background:#fff3f3;color:#8a1f1f;padding:6px 9px;border-radius:6px}.pimgs .thumbs img{height:80px}.pimgs{display:flex;flex-direction:column}.parkimg{min-height:220px;max-height:300px}
.offers{width:100%;border-collapse:collapse;font-size:13.5px}.offers th{font-weight:600;color:#5b6b7b;text-align:left;font-size:12px}.offers td,.offers th{padding:3px 6px;border-bottom:1px solid #eef2f6}.offers td:not(:first-child){font-weight:700;color:#14612d}.open{border:2px solid #2fa35a}.openhead{background:#e7f7ec;border-radius:14px;padding:14px 20px;margin-bottom:6px}.openhead h2{margin:0}.isopen{font-size:13px;background:#e7f7ec;color:#14612d;padding:6px 9px;border-radius:6px;font-weight:600}.allh{margin-top:48px}.navopen{background:#e7f7ec!important;color:#14612d!important}
.todo{background:#fff;border-left:4px solid #e0a800;padding:12px 18px;border-radius:8px}
@media(max-width:800px){.park{grid-template-columns:1fr}}
@media print{nav{display:none}.card,.park{break-inside:avoid}}
"""
page = (f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>MLK Weekend 2027: Water Parks and Big Rentals</title><meta name="robots" content="noindex, nofollow">"""
    + GA + f"""<style>{CSS}</style>
<header><h1>MLK Weekend 2027: Indoor Water Parks + 8-Bedroom Rentals</h1>
<p>Saturday 2027-01-16 to Monday 2027-01-18 · from Sharon, MA · parks within about 3 hours · houses with 8+ bedrooms within 30 minutes of the park.</p>
<p>Facts were read on each linked page. Drive times are measured by road without traffic. ✓ = listed on the page · ? = not confirmed · amenities under "Not listed" may still exist.</p></header>
<nav>{nav}</nav><main>
<p class="todo"><b>How to read this:</b> the first section lists houses that were bookable for your dates on 2026-12-20, with prices. The sections after it cover every park and every house found, booked or not.</p>
{open_section()}
<h2 class="allh">All parks and houses</h2>
{"".join(park(p) for p in PARKS)}
<p class="sub">Out of range (about 4 hours): Jay Peak Pump House, VT (FlowRider, 65-ft drop slide) and Kartrite, NY.</p>
</main><script>function swap(t){{const c=t.closest(".card,.pimgs");const m=c.querySelector("img.main");const a=m.src;m.src=t.src;t.src=a;}}</script></html>""")
OUT.write_text(page)
print(OUT)
