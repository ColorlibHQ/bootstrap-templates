#!/usr/bin/env python3
"""Writes the pages of the Interstate template.

    python3 build.py

Facts that appear on more than one page (cities, rates, terminals, people, jobs)
live in this file, once. The page bodies are in BODIES near the end; a {{ ... }}
in them is a Python expression that uses the names above. The same facts go to
assets/js/data.js for the scripts.
"""

import json
import math
import pathlib
import re

HERE = pathlib.Path(__file__).parent

# ----------------------------------------------------------------- company ---

NAME = "Interstate"
PHONE = "(816) 555-0140"
EMAIL = "dispatch@example.com"

TERMINALS = {
    "kc":  dict(city="Kansas City", st="MO", street="2840 Levee Road", zip="64120", phone="(816) 555-0140",
                hours="Open 24 hours, every day", trucks=58, note="Head office, main shop and the dispatch desk"),
    "col": dict(city="Columbus", st="OH", street="1175 Alum Crossing Drive", zip="43207", phone="(614) 555-0162",
                hours="Monday to Saturday, 5 am to 10 pm", trucks=36, note="Cross-dock, storage, air and ocean desk"),
    "dal": dict(city="Dallas", st="TX", street="4410 Mesquite Yard Road", zip="75217", phone="(214) 555-0118",
                hours="Monday to Saturday, 5 am to 10 pm", trucks=32, note="Reefer wash-out and trailer shop"),
    "slc": dict(city="Salt Lake City", st="UT", street="965 West Depot Loop", zip="84104", phone="(801) 555-0175",
                hours="Monday to Friday, 6 am to 8 pm", trucks=22, note="Flatbed yard, chains and tarps"),
}

# ------------------------------------------------------------ rates and miles ---

CITIES = {
    "atl": ("Atlanta", "GA", 33.75, -84.39), "clt": ("Charlotte", "NC", 35.23, -80.84),
    "chi": ("Chicago", "IL", 41.88, -87.63), "col": ("Columbus", "OH", 39.96, -83.00),
    "dal": ("Dallas", "TX", 32.78, -96.80),  "den": ("Denver", "CO", 39.74, -104.99),
    "hou": ("Houston", "TX", 29.76, -95.37), "kc":  ("Kansas City", "MO", 39.10, -94.58),
    "lax": ("Los Angeles", "CA", 34.05, -118.24), "mem": ("Memphis", "TN", 35.15, -90.05),
    "ewr": ("Newark", "NJ", 40.74, -74.17),  "phx": ("Phoenix", "AZ", 33.45, -112.07),
    "slc": ("Salt Lake City", "UT", 40.76, -111.89), "sea": ("Seattle", "WA", 47.61, -122.33),
}
EQUIPMENT = {
    "van":     dict(name="Dry van", rate=2.30, max=44000),
    "reefer":  dict(name="Reefer", rate=2.75, max=42500),
    "flatbed": dict(name="Flatbed", rate=2.95, max=47000),
}
RATE = dict(roadFactor=1.17, heavyFrom=35000, heavyRate=0.12, minimum=850, spread=0.08, partialUnder=10000,
            mphFast=55, mphSlow=47, driveHours=11, restHours=10, breakAfter=8, breakHours=0.5, pickupHour=12, dockCloses=16)
AIR = {"next": dict(name="Next day", rate=2.10), "two": dict(name="Two day", rate=1.45), "eco": dict(name="Three to five days", rate=0.95)}
AIR_RULES = dict(divisor=194, minimum=180)
FEES = [[50, 28], [100, 22], [None, 17]]  # loads in the step, dollars a load
CREW = {2: 165, 3: 225, 4: 290}  # movers: dollars an hour, truck included
HOMES = {
    "studio": dict(name="Studio", lb=2000, crew=2, hours=[3, 4]),
    "one":    dict(name="1 bedroom", lb=3500, crew=2, hours=[4, 6]),
    "two":    dict(name="2 bedrooms", lb=5500, crew=3, hours=[5, 7]),
    "three":  dict(name="3 bedrooms", lb=8000, crew=4, hours=[7, 9]),
    "four":   dict(name="4 bedrooms", lb=11000, crew=4, hours=[9, 11]),
    "office": dict(name="Office, 10 desks", lb=4500, crew=3, hours=[4, 6]),
}


def money(n): return f"${n:,.0f}"


def city(c): return f"{CITIES[c][0]}, {CITIES[c][1]}"


def miles(a, b):
    """Straight line on the globe, plus 17% for the bends in the road, to the nearest 10."""
    (_, _, la1, lo1), (_, _, la2, lo2) = CITIES[a], CITIES[b]
    p1, p2, dl = math.radians(la1), math.radians(la2), math.radians(lo2 - lo1)
    h = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return int(math.floor(2 * 3958.8 * math.asin(math.sqrt(h)) * RATE["roadFactor"] / 10 + .5) * 10)


def shifts(mi, mph):
    """One driver: 11 hours of driving at most, a 30-minute break, then 10 hours off."""
    left, out = mi / mph, []
    while left > 1e-6:
        d = min(left, RATE["driveHours"])
        out.append(["drive", round(d, 2)])
        left -= d
        if left > 1e-6:
            out.append(["rest", RATE["restHours"]])
    return out


def arrival(mi, mph):
    """Day number after pickup; day 0 is the day of pickup, wheels rolling at noon."""
    h = RATE["pickupHour"]
    for kind, n in shifts(mi, mph):
        h += n + (RATE["breakHours"] if kind == "drive" and n > RATE["breakAfter"] else 0)
    day = int(h // 24)
    return day + 1 if h % 24 > RATE["dockCloses"] else day  # docks take freight until 4 pm


DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def weekday(day):
    """Name of the delivery day for a load that leaves on a Monday; docks are closed at weekends."""
    return DAYS[day] if day < 5 else "the next Monday"


def days_text(mi):
    a, b = arrival(mi, RATE["mphFast"]), arrival(mi, RATE["mphSlow"])
    return f"{b} day{'s' if b > 1 else ''}" if a == b else f"{a} to {b} days"


def estimate(a, b, eq="van", lb=32000):
    mi = miles(a, b)
    per = EQUIPMENT[eq]["rate"] + (RATE["heavyRate"] if lb > RATE["heavyFrom"] else 0)
    mid = max(RATE["minimum"], mi * per)
    r = lambda x: int(math.floor(x / 10 + .5) * 10)
    return dict(mi=mi, per=per, lo=r(mid * (1 - RATE["spread"])), hi=r(mid * (1 + RATE["spread"])),
                a=arrival(mi, RATE["mphFast"]), b=arrival(mi, RATE["mphSlow"]))


# ----------------------------------------------------------------- services ---

SERVICES = [  # number, page, name, short line, price line
    ("10", "trucking.html", "Trucking", "Full truckloads by dry van, reefer and flatbed, on our own trucks.", f"from ${EQUIPMENT['van']['rate']:.2f} a mile"),
    ("20", "freight-management.html", "Freight management", "We plan, book and audit every load you ship, ours or not.", f"from ${FEES[-1][1]} a load"),
    ("30", "shipping.html", "Shipping and tracking", "Pickup slots, paperwork and a live answer to “where is it?”", "included"),
    ("40", "air.html", "Air freight", "When a line is down and the part has to be there tomorrow.", f"from ${AIR['eco']['rate']:.2f} a pound"),
    ("50", "marine.html", "Ocean freight", "Containers booked, cleared and trucked from four ports.", "$150 a booking"),
    ("60", "moving.html", "Moving and storage", "Homes and offices, packed by the crew that unloads them.", f"from ${CREW[2]} an hour"),
]
SHIELDS = {  # our own shapes, one for each service
    "10": ("M9 7h46q3 0 3 3v23c0 13-12 20-26 26C18 53 6 46 6 33V10q0-3 3-3Z", 38),
    "20": ("M19 7h26q2.5 0 4 2.2L60 29.5q1.5 2.5 0 5L49 54.8Q47.5 57 45 57H19q-2.5 0-4-2.2L4 34.5q-1.5-2.5 0-5L15 9.2Q16.5 7 19 7Z", 41),
    "30": ("M8 11h33q2.5 0 4 1.8L59 30q1.7 2 0 4L45 51.2Q43.5 53 41 53H8q-3 0-3-3V14q0-3 3-3Z", 41),
    "40": ("M28 7q4-5 8 0l23 42q3 8-5 8H10q-8 0-5-8Z", 49),
    "50": ("M9 7h46q3 0 3 3v38c-8 9-15-3-26 5-11 8-18-4-26 2V10q0-3 3-3Z", 37),
    "60": ("M29 6q3-2.2 6 0l22 16q2 1.5 2 4v28q0 3-3 3H8q-3 0-3-3V26q0-2.5 2-4Z", 46),
}


def shield(n, cls=""):
    d, y = SHIELDS[n]
    return (f'<svg class="shield {cls}" viewBox="0 0 64 64" aria-hidden="true"><path d="{d}"/>'
            f'<text x="{27 if n == "30" else 32}" y="{y}" text-anchor="middle">{n}</text></svg>').replace(' "', '"')


# ----------------------------------------------------------------- people ---

PEOPLE = {
    "ruth": dict(name="Ruth Kowalczyk", role="Founder and president", at="kc", phone="(816) 555-0141",
                 ask="Contracts over a year, and anything that three other people could not solve.", alt="Ruth Kowalczyk, short grey hair, smiling over a turned-up coat collar"),
    "andre": dict(name="Andre Whitlock", role="Director of operations", at="kc", phone="(816) 555-0142",
                  ask="New lanes, dedicated trucks, and how many loads we can take in your busy season.", alt="Andre Whitlock outdoors in a grey T-shirt, smiling"),
    "daniela": dict(name="Daniela Reyes", role="Night dispatch manager", at="kc", phone="(816) 555-0143",
                    ask="Anything that happens between 6 pm and 6 am.", alt="Daniela Reyes in a black top in front of a pale wall, smiling"),
    "hector": dict(name="Hector Salinas", role="Safety and compliance", at="dal", phone="(214) 555-0119",
                   ask="Insurance certificates, permits, and logbook questions from our drivers.", alt="Hector Salinas in glasses and a plaid shirt, seated by a brick wall"),
    "nadia": dict(name="Nadia Rahman", role="Air and ocean desk", at="col", phone="(614) 555-0163",
                  ask="Cut-off times, customs papers and containers stuck at a port.", alt="Nadia Rahman in a coral sweater, leaning on an office counter"),
    "owen": dict(name="Owen Mercer", role="Shop foreman", at="kc", phone="(816) 555-0144",
                 ask="Trailer specs, reefer units, and whether your freight will fit.", alt="Owen Mercer working underneath a vehicle in the shop"),
    "keisha": dict(name="Keisha Boyd", role="Driver recruiting", at="col", phone="(614) 555-0164",
                   ask="Pay, home time and what the first 90 days look like.", alt="Keisha Boyd in a white top, smiling"),
    "tomas": dict(name="Tomas Lindqvist", role="Rates and claims", at="slc", phone="(801) 555-0176",
                  ask="A quote that looks wrong, an invoice line, or a damaged pallet.", alt="Tomas Lindqvist in a dark hooded jacket, smiling"),
}

# ------------------------------------------------------------------- jobs ---

JOBS = [
    dict(id="regional-kc", title="Regional dry van driver", at="kc", role="Driver", pay="62 cents a mile", home="Home every weekend",
         intro="You run dry van freight from Kansas City to Chicago, Dallas, Memphis and Denver, and you sleep in your own bed from Friday night to Sunday night. The average week is 2,150 miles.",
         does=["Drive an assigned tractor, not a different one each week", "Do a walk-around at the start and end of each shift, and write up what you find", "Send photos of the signed delivery papers before you leave the dock", "Call dispatch when you are going to be late, before you are late"],
         needs=["Class A CDL and a current medical card", "One year of tractor-trailer work in the last three", "No more than two moving violations in three years"]),
    dict(id="reefer-dal", title="Reefer driver", at="dal", role="Driver", pay="66 cents a mile", home="Out 10 days, home 3",
         intro="You haul produce, dairy and frozen food out of Dallas, mostly to Chicago, Atlanta and Columbus. Loads are pre-cooled before you hook up, and the wash-out bay is in our yard.",
         does=["Check and note the box temperature at pickup, every stop and delivery", "Refuse a load that is warmer than its papers say, and call us", "Keep the reefer unit fuelled", "Plan your rest so that early-morning appointments work"],
         needs=["Class A CDL and a current medical card", "Six months with refrigerated freight", "Comfortable with night driving"]),
    dict(id="flatbed-slc", title="Flatbed driver", at="slc", role="Driver", pay="70 cents a mile, plus $60 for each tarped load", home="Home every weekend",
         intro="You move steel, lumber and machinery from Salt Lake City across the mountain states. The work is heavier than van freight and it pays more for that reason.",
         does=["Secure and tarp your own loads", "Stop and check straps within the first 50 miles", "Chain up when the pass requires it", "Talk to crane and forklift crews on site"],
         needs=["Class A CDL and a current medical card", "One year of flatbed work, or our five-day securement course", "Able to lift a 70 lb tarp"]),
    dict(id="local-col", title="Local city driver", at="col", role="Driver", pay="$29.50 an hour", home="Home every night",
         intro="You make eight to twelve stops a day in and around Columbus, and you bring ocean containers from the rail yard to our cross-dock.",
         does=["Run a day cab on a planned route, starting at 5:30 am", "Use a liftgate and a pallet jack", "Collect signatures and photos at each stop"],
         needs=["Class A CDL and a current medical card", "Patience for tight docks and city traffic"]),
    dict(id="dispatch-kc", title="Night dispatcher", at="kc", role="Office", pay="$58,000 to $66,000 a year", home="Four nights on, three off",
         intro="From 6 pm to 6 am you are the voice that 40 to 60 drivers and a few worried customers hear. You work next to Daniela Reyes, who runs the night desk.",
         does=["Find a way round closed roads and tell the customer before they ask", "Match drivers with hours left to the loads that need them", "Hand over to the day desk in writing"],
         needs=["Two years in dispatch, a call center or emergency services", "Clear English on the phone; Spanish helps", "Calm at 3 am"]),
    dict(id="diesel-kc", title="Diesel technician", at="kc", role="Shop", pay="$31 to $39 an hour", home="Day or evening shift",
         intro="Our main shop looks after 148 tractors. You get a bay of your own, a paid tool allowance of $1,200 a year and a foreman who still turns wrenches.",
         does=["Scheduled service, brakes, engines and electrical faults", "Annual inspections", "Help drivers by phone when something fails on the road"],
         needs=["Three years on heavy trucks", "Your own hand tools", "Inspector qualification, or willing to earn it in the first year"]),
    dict(id="trailer-dal", title="Trailer and reefer technician", at="dal", role="Shop", pay="$29 to $36 an hour", home="Monday to Friday",
         intro="You keep trailers on the road and refrigeration units cold. Dallas looks after all 104 of our reefers.",
         does=["Service refrigeration units and trace leaks", "Repair floors, doors, lights and landing gear", "Test every unit before the summer season"],
         needs=["Two years with trailers or refrigeration", "Certificate for handling refrigerants"]),
    dict(id="dock-col", title="Dock and forklift operator", at="col", role="Warehouse", pay="$21.50 an hour", home="Evening shift, 2 pm to 10 pm",
         intro="You move freight between trailers at our Columbus cross-dock, 26 doors, about 40 trailers a night.",
         does=["Load and unload with a stand-up or sit-down forklift", "Check counts against the papers and photograph damage", "Block and brace mixed loads"],
         needs=["One year on a forklift", "Steel-toe boots; we supply the rest"]),
    dict(id="rates-slc", title="Freight rates coordinator", at="slc", role="Office", pay="$52,000 to $60,000 a year", home="Monday to Friday, days",
         intro="You turn the estimate on this website into a firm price, usually within the hour, together with Tomas Lindqvist.",
         does=["Price lanes and answer customers in plain words", "Watch fuel and update the published rates each quarter", "Check invoices that a customer has questioned"],
         needs=["Two years in freight pricing, billing or brokerage", "Good with spreadsheets, better with people"]),
]

# ------------------------------------------------------------------ pieces ---

ARROW = '<svg class="arrow" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12h16M12 4.5 19.5 12 12 19.5"/></svg>'
CARET = '<svg class="caret" viewBox="0 0 16 16" aria-hidden="true"><path d="m3 6 5 5 5-5"/></svg>'
LOGO = ('<svg class="logo-mark" viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="7"/>'
        '<path d="M16.5 6h7L31 34H9Z"/><path class="logo-lane" d="M20 8.5v4M20 17v5M20 27v6.5"/></svg>')

SMALL = {  # width, height, width of the small version (0: none)
    "truck-hero": (2000, 1333, 1000), "trailer-dusk": (2000, 1209, 1000), "reefer-dawn": (1600, 1000, 800), "van-storm": (1600, 900, 800),
    "lowboy": (1400, 790, 800), "port": (1600, 900, 800), "cranes-dusk": (1600, 1000, 800), "air-pallet": (1200, 900, 800),
    "plane": (1330, 1260, 700), "box": (1200, 771, 800), "room": (1400, 800, 800), "racks": (1400, 900, 800),
    "night-road": (1800, 1100, 900), "desert-road": (1800, 1000, 900),
}


def pic(name, alt, cls="", eager=False, sizes="100vw"):
    w, h, sm = SMALL.get(name, (720, 900, 0))
    srcset = f'img/{name}-sm.avif {sm}w, img/{name}.avif {w}w' if sm else f'img/{name}.avif'
    s = f' sizes="{sizes}"' if sm else ""
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return (f'<picture{c}>\n  <source type="image/avif" srcset="{srcset}"{s}>\n'
            f'  <img src="img/{name}.jpg" alt="{alt}" width="{w}" height="{h}" {load}>\n</picture>')


def tel(p): return "tel:+1" + re.sub(r"\D", "", p)


def phone(p, cls=""): return f'<a class="{("num " + cls).strip()}" href="{tel(p)}">{p}</a>'


def city_options(selected):
    return "\n".join(f'<option value="{k}"{" selected" if k == selected else ""}>{city(k)}</option>' for k in sorted(CITIES, key=lambda k: CITIES[k][0]))


def rate_tool(uid, a="kc", b="atl", eq="van", lb=32000, wide=False):
    e = estimate(a, b, eq, lb)
    when = weekday(e["a"]) + (f" or {weekday(e['b'])}" if weekday(e["a"]) != weekday(e["b"]) else "")
    radios = "\n".join(
        f'      <label class="seg"><input type="radio" name="equip" value="{k}"{" checked" if k == eq else ""}><span>{v["name"]}</span></label>' for k, v in EQUIPMENT.items())
    ind = lambda s, n: s.replace("\n", "\n" + " " * n)
    log = f"""
  <div class="rate-log">
    <p class="rate-log-title">The driver’s hours on this lane</p>
    <div class="log" data-out="log">{log_strip(e["mi"])}</div>
    <p class="log-key"><span class="key-drive">Driving, 11 hours at most</span><span class="key-rest">Off duty, 10 hours</span></p>
  </div>""" if wide else ""
    return f"""<form class="rate{' rate-wide' if wide else ''}" data-rate-tool novalidate>
  <div class="rate-fields">
    <div class="rate-from">
      <label for="{uid}From">From</label>
      <select class="form-control form-control-caret" id="{uid}From" name="from">
        {ind(city_options(a), 8)}
      </select>
    </div>
    <button class="rate-swap" type="button" data-swap aria-label="Swap the two cities"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 8h15M15 4l4 4-4 4M20 16H5M9 12l-4 4 4 4"/></svg></button>
    <div class="rate-to">
      <label for="{uid}To">To</label>
      <select class="form-control form-control-caret" id="{uid}To" name="to">
        {ind(city_options(b), 8)}
      </select>
    </div>
    <div class="rate-weight">
      <label for="{uid}Lb">Weight in pounds</label>
      <input class="form-control num" id="{uid}Lb" name="weight" type="number" inputmode="numeric" min="1" max="47000" step="100" value="{lb}" aria-describedby="{uid}Msg">
    </div>
    <fieldset class="rate-equip">
      <legend>Equipment</legend>
      <div class="segs">
{radios}
      </div>
    </fieldset>
    <p class="rate-msg" id="{uid}Msg" data-out="msg" aria-live="polite">Loaded at noon on a Monday, one driver, legal hours.</p>
  </div>
  <div class="rate-out" role="status">
    <p class="rate-label">Estimate, fuel included</p>
    <p class="rate-price num" data-out="price">{money(e["lo"])} to {money(e["hi"])}</p>
    <dl class="rate-facts">
      <div><dt>Distance</dt><dd class="num" data-out="miles">{e["mi"]:,} miles</dd></div>
      <div><dt>Leaves Monday, arrives</dt><dd data-out="when">{when}</dd></div>
    </dl>
    <a class="btn-solid theme-signal" data-out="link" href="contact.html?topic=rate&amp;from={a}&amp;to={b}&amp;equip={eq}&amp;weight={lb}#write">Ask for a firm price</a>
  </div>{log}
</form>"""


def log_strip(mi):
    seg = shifts(mi, (RATE["mphFast"] + RATE["mphSlow"]) / 2)
    total = sum(n for _, n in seg)
    return "".join(f'<span class="log-{k}" style="flex-grow:{n / total * 100:.1f}"><b>{n:.0f} h</b></span>' for k, n in seg)


# -------------------------------------------------------------------- map ---

OUTLINE = [(-124.7,48.4),(-124.1,46.9),(-124,46.2),(-124.1,44.6),(-124.5,42.8),(-124.2,42),(-124.1,41),(-124.4,40.4),(-123.8,39.3),(-123,38.3),(-122.5,37.7),(-122.4,37.1),(-121.9,36.6),(-121.3,35.7),(-120.6,34.6),(-119.2,34.1),(-118.4,33.8),(-117.3,33),(-117.1,32.5),(-114.7,32.7),(-114.8,32.5),(-111.1,31.3),(-108.2,31.3),(-108.2,31.8),(-106.5,31.8),(-105,30.7),(-104.5,29.6),(-103.2,29),(-102.7,29.7),(-101.4,29.8),(-100.3,28.3),(-99.5,27.5),(-99.1,26.4),(-97.4,25.9),(-97.2,27.6),(-96.4,28.4),(-95,29.1),(-93.8,29.7),(-92.3,29.5),(-91.3,29.3),(-90.2,29.1),(-89.2,29),(-89.6,30.2),(-88,30.2),(-86.5,30.4),(-85.3,29.7),(-84,30.1),(-82.8,29),(-82.7,27.7),(-81.8,26.1),(-81.1,25.2),(-80.4,25.2),(-80.1,26.8),(-80.6,28.4),(-81.4,30.4),(-81,32),(-79.4,33),(-78,33.9),(-76.5,34.7),(-75.6,35.3),(-76,36.9),(-75.2,38),(-75.1,38.8),(-74,39.9),(-74,40.6),(-72,41),(-71,41.5),(-70,41.7),(-70.7,42.6),(-70.5,43.3),(-69,44.1),(-67,44.8),(-67.8,45.7),(-67.8,47.1),(-69,47.4),(-70.3,46.2),(-71.4,45.2),(-74.7,45),(-76.3,44.2),(-76.5,43.5),(-79,43.3),(-78.9,42.8),(-81.3,41.8),(-82.7,41.5),(-83.4,42),(-82.5,43),(-83.4,43.9),(-83.3,45),(-84.7,45.8),(-86,44.8),(-86.5,43.6),(-86.3,42.4),(-87.2,41.7),(-87.8,42.3),(-87.9,43.3),(-87.2,44.9),(-88,44.6),(-87,45.7),(-84.8,46),(-84.6,46.5),(-87.4,46.5),(-88.4,47.4),(-90.4,46.6),(-92,46.7),(-89.6,48),(-93,48.6),(-95.2,49),(-104,49),(-114,49),(-123,49),(-122.4,47.4),(-123.2,48.1)]
ROADS = [("sea","slc"),("slc","den"),("slc","lax"),("lax","phx"),("phx","dal"),("den","kc"),("kc","dal"),("kc","chi"),("kc","mem"),("dal","hou"),("dal","mem"),("mem","atl"),("atl","clt"),("clt","col"),("col","chi"),("col","ewr"),("clt","ewr"),("mem","col"),("hou","atl"),("kc","col")]
LABEL = {  # middle of the name, measured from the city, placed where the fewest lines pass
    "atl": (53, 15), "clt": (65, 9), "chi": (-4, -14), "col": (60, -46), "dal": (-70, 43), "den": (-52, 30), "hou": (-1, 27),
    "kc": (-1, -53), "lax": (-19, 36), "mem": (14, 33), "ewr": (47, 9), "phx": (-1, 27), "slc": (-125, 10), "sea": (53, 0)}


def albers(lon, lat):
    r = math.radians
    p1, p2, p0, l0 = r(29.5), r(45.5), r(37.5), r(-96)
    n = (math.sin(p1) + math.sin(p2)) / 2
    c = math.cos(p1) ** 2 + 2 * n * math.sin(p1)
    rho = lambda p: math.sqrt(c - 2 * n * math.sin(p)) / n
    t = n * (r(lon) - l0)
    return 500 + 1270 * rho(r(lat)) * math.sin(t), 318 - 1270 * (rho(p0) - rho(r(lat)) * math.cos(t))


XY = {k: tuple(round(v, 1) for v in albers(c[3], c[2])) for k, c in CITIES.items()}


def network_map(title, frm=None):
    pts = [albers(*p) for p in OUTLINE]
    out = [f'<svg class="netmap" viewBox="0 0 1000 640" role="img" aria-label="{title}" data-map>']
    out.append('  <path class="land" d="M' + "L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + 'Z"/>')
    out.append('  <path class="roads" d="' + "".join(f"M{XY[a][0]} {XY[a][1]}L{XY[b][0]} {XY[b][1]}" for a, b in ROADS) + '"/>')
    lanes = "".join(f"M{XY[frm][0]} {XY[frm][1]}L{XY[k][0]} {XY[k][1]}" for k in CITIES if k != frm) if frm else ""
    out.append(f'  <path class="lanes" d="{lanes}" data-lanes/>')
    for k, (x, y) in XY.items():
        dx, dy = LABEL[k]
        t = k in TERMINALS
        out.append(f'  <g class="stop{" is-terminal" if t else ""}{" is-on" if k == frm else ""}" data-stop="{k}" transform="translate({x} {y})">'
                   + ('<rect x="-13" y="-13" width="26" height="26" rx="5" transform="rotate(45)"/>' if t else '<circle r="7"/>')
                   + f'<text x="{dx}" y="{dy}" text-anchor="middle">{CITIES[k][0]}</text></g>')
    return "\n".join(out + ["</svg>"])


SIGN_STOPS = {"kc": ["chi", "dal", "den", "atl", "ewr", "lax"], "col": ["chi", "clt", "ewr", "atl", "kc", "hou"],
              "dal": ["hou", "mem", "atl", "chi", "phx", "ewr"], "slc": ["den", "lax", "phx", "sea", "kc", "chi"]}


def mileage_rows(frm):
    rows = sorted(SIGN_STOPS[frm], key=lambda k: miles(frm, k))
    return "\n".join(f'<li><span>{CITIES[k][0]}</span><b class="num">{miles(frm, k):,}</b><small>{days_text(miles(frm, k))}</small></li>' for k in rows)


def lookup(uid, level="h2", heading="Where is my load?", start=""):
    return f"""<div class="lookup" data-lookup{f' data-start="{start}"' if start else ""}>
  <div class="lookup-ask">
    <{level} class="t-2">{heading}</{level}>
    <form data-lookup-form novalidate>
      <label for="{uid}No">Load number, as printed on your bill of lading</label>
      <div class="ask-row">
        <input class="form-control num" id="{uid}No" name="load" type="text" placeholder="TR-000000" autocomplete="off" autocapitalize="characters" spellcheck="false" maxlength="24">
        <button class="btn-solid theme-asphalt" type="submit">Find it</button>
      </div>
    </form>
    <p class="lookup-try">No number at hand? Look at one of these:</p>
    <ul class="samples">
      <li><button type="button" data-load="TR-481207"><b class="num">TR-481207</b> on the road</button></li>
      <li><button type="button" data-load="TR-481155"><b class="num">TR-481155</b> held up by wind</button></li>
      <li><button type="button" data-load="TR-479830"><b class="num">TR-479830</b> at the port</button></li>
      <li><button type="button" data-load="TR-480966"><b class="num">TR-480966</b> delivered</button></li>
    </ul>
  </div>
  <div class="lookup-out" data-lookup-out aria-live="polite">
    <p class="lookup-empty">The route, the last stop and the next one appear here.</p>
  </div>
</div>"""


def job_rows():
    out = []
    for j in JOBS:
        t = TERMINALS[j["at"]]
        out.append(f"""<li class="job" data-at="{j['at']}" data-role="{j['role']}">
  <a href="job-post.html?job={j['id']}">
    <span class="job-title">{j['title']}</span>
    <span class="job-at">{t['city']}, {t['st']}</span>
    <span class="job-pay">{j['pay']}</span>
    <span class="job-home">{j['home']}</span>
    {ARROW}
  </a>
</li>""")
    return "\n".join(out)


def person_card(k, extra=""):
    p = PEOPLE[k]
    t = TERMINALS[p["at"]]
    return f"""<article class="person person-{k}">
  {pic("p-" + k, p["alt"]).replace(chr(10), chr(10) + "  ")}
  <h2>{p["name"]}</h2>
  <p class="person-role">{p["role"]}, {t["city"]}</p>
  <p class="person-ask"><b>Call about:</b> {p["ask"][0].lower() + p["ask"][1:] if not p["ask"].startswith("Insurance certificates") else "insurance" + p["ask"][9:]}</p>
  <p class="person-links">{phone(p["phone"])}{extra}</p>
</article>"""


# ---------------------------------------------------------- service pages ---

def svc_head(n, title, lede, photo, cls=""):
    """Photo with a guide sign standing over its lower edge."""
    return f"""<section class="svc-head {cls}">
  <div class="svc-photo">
    {photo.replace(chr(10), chr(10) + "    ")}
  </div>
  <div class="container">
    <div class="sign">
      <p class="exit-tab">Exit <b>{n}</b></p>
      {shield(n)}
      <h1>{title}</h1>
    </div>
    <p class="lede lede-wide">{lede}</p>
  </div>
</section>""".replace('svc-head "', 'svc-head"')


def trailer(kind):
    """Side view to scale: 12 units are one foot."""
    wheels = "".join(f'<circle cx="{x}" cy="176" r="19"/><circle class="hub" cx="{x}" cy="176" r="8"/>' for x in ((548, 590) if kind != "flatbed" else (500, 542)))
    leg = '<path d="M150 150v38M142 188h16"/>'
    if kind == "flatbed":
        load = "".join(f'<rect class="load" x="{x}" y="{y}" width="150" height="28" rx="2"/>' for x in (40, 200, 360) for y in (98, 68))
        body = load + "".join(f'<path class="strap" d="M{x} 66v66"/>' for x in (75, 155, 235, 315, 395, 475)) + '<rect class="deck" x="4" y="130" width="576" height="14"/>'
        end, label, high = 580, "48 ft deck", ""
    else:
        ribs = "".join(f'<path class="rib" d="M{x} 26v116"/>' for x in range(52, 636, 48))
        unit = '<rect class="unit" x="-14" y="34" width="18" height="56" rx="3"/>' if kind == "reefer" else ""
        body = f'<rect class="box" x="4" y="22" width="636" height="124" rx="3"/>{ribs}{unit}'
        end, label = 640, "53 ft"
        high = '<path class="dim" d="M664 24v120M656 24h16M656 144h16"/><text x="676" y="91">' + ("110 in" if kind == "van" else "104 in") + "</text>"
    return (f'<svg class="trailer" viewBox="-24 0 770 240" aria-hidden="true"><g class="gear">{wheels}{leg}</g>{body}'
            f'<path class="dim" d="M4 214h{end - 4}M4 206v16M{end} 206v16"/><text class="mid" x="{(end + 4) / 2}" y="236" text-anchor="middle">{label}</text>{high}</svg>')


def container_box(length, high, label):
    w = length * 9
    h = high * 9
    ribs = "".join(f'<path d="M{x} {112 - h}v{h - 4}"/>' for x in range(20, int(w), 14))
    return f'<svg class="cbox" viewBox="0 0 380 120" aria-hidden="true"><rect x="4" y="{110 - h}" width="{w}" height="{h}" rx="2"/>{ribs}<text x="{w + 14}" y="105">{label}</text></svg>'


def lane_rows(pairs):
    out = []
    for a, b, eq in pairs:
        e = estimate(a, b, eq)
        out.append(f"""<tr><th scope="row">{CITIES[a][0]} to {CITIES[b][0]}</th><td>{EQUIPMENT[eq]["name"]}</td><td class="num">{e["mi"]:,}</td><td class="num">{money(e["lo"])} to {money(e["hi"])}</td><td>{days_text(e["mi"])}</td></tr>""")
    return "\n".join(out)


def fee(n):
    left, total = n, 0
    for size, price in FEES:
        part = left if size is None else min(left, size)
        total, left = total + part * price, left - part
    return total


def qa(id_, q, a):
    return f"""<details id="{id_}">
  <summary><span>{q}</span></summary>
  <div class="faq-a"><p>{a}</p></div>
</details>"""


def field(id_, label, control, error, extra=""):
    return f"""<div class="form-field{' ' + extra if extra else ''}">
  <label class="form-label" for="{id_}">{label}</label>
  {control}
  <div class="invalid-feedback">{error}</div>
</div>"""


# ------------------------------------------------------------------- shell ---

COMPANY = [("about.html", "About us"), ("our-people.html", "Our people"), ("career.html", "Careers"), ("blog.html", "Road notes"), ("faq.html", "Questions")]


def cur(page, href): return ' aria-current="page"' if page == href else ""


def header(page):
    svc = "\n".join(f"""              <a class="menu-item svc-item" href="{p}"{cur(page, p)}>{shield(n)}<span><b>{name}</b><small>{price}</small></span></a>""" for n, p, name, _, price in SERVICES)
    com = "\n".join(f'              <a class="menu-item" href="{p}"{cur(page, p)}>{n}</a>' for p, n in COMPANY)
    dsvc = "\n".join(f'        <li><a href="{p}"{cur(page, p)}>{shield(n)}{name}</a></li>' for n, p, name, _, _ in SERVICES)
    dcom = "\n".join(f'        <li><a href="{p}"{cur(page, p)}>{n}</a></li>' for p, n in COMPANY + [("contact.html", "Contact")])
    in_svc = " is-here" if page in [s[1] for s in SERVICES] + ["service.html"] else ""
    in_com = " is-here" if page in [c[0] for c in COMPANY] + ["about-member.html", "job-post.html", "blog-single.html"] else ""
    return f"""<!-- Header, the same on every page -->
<header class="site-header">
  <div class="container site-bar">
    <a class="wordmark" href="index.html">{LOGO}{NAME}</a>
    <nav class="main-nav" aria-label="Main">
      <ul>
        <li>
          <button class="top-link{in_svc}" type="button" data-bs-toggle="menu" aria-expanded="false">Services {CARET}</button>
          <div class="menu svc-menu">
{svc}
            <a class="menu-item svc-all" href="service.html"{cur(page, "service.html")}>Compare all services {ARROW}</a>
          </div>
        </li>
        <li><a class="top-link" href="trucking.html#rates">Rates</a></li>
        <li><a class="top-link" href="shipping.html#track">Track a load</a></li>
        <li>
          <button class="top-link{in_com}" type="button" data-bs-toggle="menu" aria-expanded="false">Company {CARET}</button>
          <div class="menu">
{com}
          </div>
        </li>
        <li><a class="top-link" href="contact.html"{cur(page, "contact.html")}>Contact</a></li>
      </ul>
    </nav>
    <a class="bar-phone num" href="{tel(PHONE)}"><small>Dispatch, day and night</small>{PHONE}</a>
    <button class="bar-btn" type="button" id="themeToggle" aria-label="Dark mode">
      <svg class="theme-icon-light" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M19 5l-2 2M7 17l-2 2"/></svg>
      <svg class="theme-icon-dark" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4 8.5 8.5 0 1 0 20 14.5Z"/></svg>
    </button>
    <button class="bar-btn bar-menu" type="button" data-bs-toggle="drawer" data-bs-target="#siteMenu" aria-controls="siteMenu" aria-label="Open the menu">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>
    </button>
  </div>
</header>

<!-- Menu on phones -->
<dialog class="drawer drawer-end site-drawer" id="siteMenu" tabindex="-1" aria-labelledby="siteMenuTitle">
  <div class="drawer-header">
    <h2 class="drawer-title" id="siteMenuTitle">Menu</h2>
    <button class="btn-close" type="button" data-bs-dismiss="drawer" aria-label="Close the menu"></button>
  </div>
  <div class="drawer-body">
    <nav aria-label="All pages">
      <ul class="drawer-svc">
{dsvc}
      </ul>
      <ul class="drawer-com">
        <li><a href="service.html"{cur(page, "service.html")}>Compare all services</a></li>
        <li><a href="trucking.html#rates">Rates</a></li>
        <li><a href="shipping.html#track">Track a load</a></li>
{dcom}
      </ul>
    </nav>
    <a class="btn-solid theme-signal btn-lg" href="{tel(PHONE)}">Call dispatch {PHONE}</a>
  </div>
</dialog>
"""


def footer(page):
    terms = "\n".join(f"""      <li>
        <b>{t["city"]}</b>
        <span>{t["street"]}<br>{t["city"]}, {t["st"]} {t["zip"]}</span>
        {phone(t["phone"])}
      </li>""" for t in TERMINALS.values())
    svc = "\n".join(f'        <li><a href="{p}"{cur(page, p)}>{name}</a></li>' for _, p, name, _, _ in SERVICES)
    com = "\n".join(f'        <li><a href="{p}"{cur(page, p)}>{n}</a></li>' for p, n in COMPANY + [("contact.html", "Contact")])
    return f"""<!-- Footer, the same on every page -->
<footer class="site-footer">
  <div class="container">
    <ul class="foot-terminals">
{terms}
    </ul>
    <div class="foot-links">
      <a class="wordmark" href="index.html">{LOGO}{NAME}</a>
      <ul>
{svc}
      </ul>
      <ul>
{com}
      </ul>
      <ul>
        <li><a href="index2.html"{cur(page, "index2.html")}>Photo home page</a></li>
        <li><a href="typography.html"{cur(page, "typography.html")}>Style page</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      </ul>
    </div>
    <p class="foot-legal">© <span data-year>2026</span> {NAME}. Rates on this site are estimates until a dispatcher confirms them in writing.</p>
  </div>
</footer>"""


FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%3E%3Crect width='40' height='40' rx='7' fill='%23006747'/%3E"
           "%3Cpath d='M16.5 6h7L31 34H9Z' fill='%23fff'/%3E%3Cpath d='M20 8.5v4M20 17v5M20 27v6.5' stroke='%23006747' stroke-width='2.6'/%3E%3C/svg%3E")

PAGES = {  # page: title, description, body class
    "index.html": ("Interstate — Truckload Freight in 48 States", "Dry van, reefer and flatbed truckloads on our own 148 trucks. See a lane rate and a delivery day in seconds, or find out where your load is right now.", "home"),
    "index2.html": ("Book a Truck — Interstate", "Tell us what has to move and where. A dispatcher answers with a firm truckload price within the hour, day or night, from four terminals across the country.", "home-photo"),
    "about.html": ("About Us — Interstate", "A family-run truckload carrier from Kansas City: one van in 1991, 148 trucks and four terminals today. How we work, what we run and what we turn down.", ""),
    "our-people.html": ("Our People — Interstate", "The eight people to call at Interstate, what each of them can decide, and their direct phone numbers in Kansas City, Columbus, Dallas and Utah.", ""),
    "about-member.html": ("Daniela Reyes, Night Dispatch — Interstate", "Daniela Reyes runs the night dispatch desk in Kansas City. Read what happens to your load between 6 pm and 6 am, and how to reach the desk directly.", ""),
    "service.html": ("Six Ways to Ship — Interstate", "Compare trucking, freight management, air, ocean, tracking and moving side by side: what each one suits, what it costs and how long it takes.", ""),
    "trucking.html": ("Trucking: Dry Van, Reefer, Flatbed — Interstate", "Truckload rates by the mile, trailer dimensions and weight limits for dry van, reefer and flatbed, and an estimate for any lane between 14 cities.", ""),
    "freight-management.html": ("Freight Management — Interstate", "We plan, book and audit your freight for a fixed fee per load, with no share of the savings. See the fee for your volume and a sample monthly report.", ""),
    "shipping.html": ("Shipping and Tracking — Interstate", "Look up a load by number, book a pickup slot and see which papers a driver needs. Waiting time and gate hours at four terminals, in plain words.", ""),
    "air.html": ("Air Freight — Interstate", "Next-day, two-day and economy air freight inside the United States. Work out the chargeable weight of your boxes and see the price and the cut-off times.", ""),
    "marine.html": ("Ocean Freight and Drayage — Interstate", "Containers booked, cleared and trucked from Newark, Houston, Los Angeles and Seattle. Container sizes, sailing times and the papers you need by date.", ""),
    "moving.html": ("Moving and Storage — Interstate", "Home and office moves with a fixed crew. Pick your home size to see the crew, the hours and the price of a local move, and what storage costs a month.", ""),
    "career.html": ("Careers: Drivers, Shop, Office — Interstate", "Open jobs for drivers, technicians, dispatchers and dock staff at four terminals. Filter by place and role, and see pay and home time before you apply.", ""),
    "job-post.html": ("Open Job — Interstate", "Read what the job is, what it pays and when you are home, then apply in five fields. A person from recruiting calls back within two working days.", ""),
    "faq.html": ("Questions and Answers — Interstate", "Search the answers our dispatchers give every day: rates, detention, appointments, tracking, insurance, damage claims and what we do not haul.", ""),
    "blog.html": ("Road Notes — Interstate", "Short, practical notes from our dispatch desk, shop and drivers: driving hours, reefer loading, wind, chain rules and how to write a pickup number.", ""),
    "blog-single.html": ("Why a Friday Pickup Delivers on Monday — Interstate", "Hours-of-service rules explained with one real lane: how eleven driving hours, ten hours of rest and a closed dock turn 800 miles into three days.", ""),
    "contact.html": ("Contact — Interstate", "Call dispatch at any hour or write to the right desk. Addresses, phone numbers and gate hours for Kansas City, Columbus, Dallas and Salt Lake City.", ""),
    "typography.html": ("Style Page — Interstate", "Colors, type sizes, buttons, forms, tables, signs and shields used on this website, shown with real content and the class names you need to reuse them.", ""),
    "404.html": ("Wrong Exit — Interstate", "This page does not exist or has moved. Go back to the home page, look up a load, get a truckload rate, or call our dispatch desk at any hour.", ""),
}


def shell(page, body):
    title, desc, cls = PAGES[page]
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#17191a">
  <link rel="icon" href="{FAVICON}">
  <script>try {{ document.documentElement.dataset.bsTheme = localStorage.getItem('bs6-theme') || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light') }} catch {{ document.documentElement.dataset.bsTheme = 'light' }}</script>
  <link rel="preload" href="assets/fonts/overpass-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="assets/vendor/bootstrap6/css/bootstrap.min.css">
  <link rel="stylesheet" href="assets/css/base.css">
  <link rel="stylesheet" href="assets/css/style.css">
  <script type="importmap">{{"imports": {{"bootstrap": "./assets/vendor/bootstrap6/js/bootstrap.bundle.min.js"}}}}</script>
  <script type="module" src="assets/js/main.js"></script>
</head>
<body{f' class="{cls}"' if cls else ""}>
<a class="skip visually-hidden-focusable" href="#main">Skip to the content</a>

{header(page)}
<main id="main">
{body.strip(chr(10))}
</main>

{footer(page)}
</body>
</html>
"""


def fill(text, ns):
    """Replace {{ expression }} and keep the indentation of its line."""
    def one(m):
        line = text[text.rfind("\n", 0, m.start()) + 1:m.start()]
        pad = re.match(r"\s*", line).group()
        return str(eval(m.group(1).strip(), ns)).replace("\n", "\n" + pad)
    return re.sub(r"\{\{(.+?)\}\}", one, text, flags=re.S)


def notes(html):
    """A comment with the heading in front of every section, so the .html files are easy to edit by hand."""
    def one(m):
        if html[:m.start()].endswith("-->"):  # has its own
            return m[0]
        rest = html[m.end():]
        end = re.search(r"\n" + m[1] + r"</" + m[2], rest)
        part = rest[:end.start()] if end else rest
        h = re.search(r"<h[12][^>]*>(.*?)</h[12]>", part, re.S) or re.search(r"<legend[^>]*>(.*?)</legend>", part, re.S)
        label = re.search(r'aria-label="([^"]+)"', m[0] if h else m[0] + part)
        text = label[1] if label else re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h[1])).strip() if h else "Quote" if "<blockquote" in part else "Photo" if "<img" in part else "Phone number"
        text = text.replace("&nbsp;", " ")
        return f"\n\n{m[1]}<!-- {text} -->\n{m[0].lstrip(chr(10))}"
    return re.sub(r"\n+( {2,4})<(section|header|figure|nav)\b[^\n]*", one, html)


def stack(html):
    """Tables marked .stack become label and value lines on a phone: write the labels and the roles they need."""
    def one(m):
        t = m.group()
        heads = [re.sub(r"<.+?>", "", h) for h in re.findall(r'<th scope="col"[^>]*>(.*?)</th>', t)]

        def row(r):
            i = iter(heads[1:])
            return re.sub(r"<td", lambda _: f'<td role="cell" data-label="{next(i)}"', r.group())
        t = re.sub(r"<tr>(?:(?!</tr>).)*</tr>", row, t, flags=re.S)
        for a, b in (("<table", '<table role="table"'), ("<thead", '<thead role="rowgroup"'), ("<tbody", '<tbody role="rowgroup"'), ("<tr", '<tr role="row"'),
                     ('<th scope="col"', '<th role="columnheader" scope="col"'), ('<th scope="row"', '<th role="rowheader" scope="row"')):
            t = t.replace(a, b)
        return t
    return re.sub(r'<table class="[^"]*\bstack\b[^"]*">.*?</table>', one, html, flags=re.S)


# ------------------------------------------------------------- page bodies ---

BODIES = {}

BODIES["index.html"] = r'''  <section class="roadside on-dark" id="main-carousel">
    {{ pic("truck-hero", "A blue tractor pulls a loaded flatbed trailer along a wet two-lane highway at sunset", "roadside-photo", eager=True) }}
    <div class="container roadside-in">
      <div class="post-sign">
        <div class="sign">
          <p class="exit-tab">Exit <b>10</b></p>
          <h1>Truckload freight to 48 states</h1>
          <p>148 trucks of our own, four terminals, and a dispatcher who picks up at 3 am.</p>
        </div>
      </div>
      <div class="roadside-rate" id="rate">
        <h2 class="visually-hidden">Lane rate estimate</h2>
        {{ rate_tool("home") }}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container two">
      <div class="c4 sticky">
        <h2 class="t-2">Pick your exit</h2>
        <p class="lede mt-6">Most of what we do is road freight. When a load needs a plane, a ship or a moving crew, the same dispatcher books it.</p>
        <a class="text-link" href="service.html">Compare all six {{ ARROW }}</a>
      </div>
      <ul class="exits c8">
        {{ "\n".join(f'<li><a href="{p}">{shield(n)}<span class="exit-name">{name}</span><span class="exit-line">{line}</span><span class="exit-price num">{price}</span>{ARROW}</a></li>' for n, p, name, line, price in SERVICES) }}
      </ul>
    </div>
  </section>

  <section class="asphalt on-dark net" id="fast" data-mileage>
    <div class="container net-in">
      <h2 class="t-2">How far, how soon</h2>
      <fieldset class="net-terminals">
        <legend>Miles and delivery days for a truck that leaves at noon from</legend>
        {{ "\n".join(f'<label class="pill"><input type="radio" name="terminal" value="{k}"{" checked" if k == "kc" else ""}><span>{t["city"]}</span></label>' for k, t in TERMINALS.items()) }}
      </fieldset>
      <div class="sign net-sign" aria-live="polite">
        <p class="exit-tab">From <b data-mileage-from>Kansas City</b></p>
        <ul class="mileage" data-mileage-list>
          {{ mileage_rows("kc") }}
        </ul>
      </div>
      <div class="net-map">
        {{ network_map("Map of the United States with our four terminals and the 14 cities in the rate tool", "kc") }}
      </div>
    </div>
  </section>

  <section class="section" id="trackable">
    <div class="container">
      {{ lookup("home").replace("data-lookup>", 'data-lookup data-start="TR-481155">', 1) }}
    </div>
  </section>

  <section class="extras">
    <div class="extras-photo">
      {{ pic("van-storm", "A white tractor and dry van trailer on an empty highway below dark mountains and storm light", "photo") }}
    </div>
    <div class="extras-text">
      <h2 class="t-2">What else can be on the invoice</h2>
      <p class="lede lede-wide mt-5 mb-7">Six things, and you hear about them before they cost you money. Fuel is already in the rate.</p>
      <table class="sheet">
        <thead><tr><th scope="col">Charge</th><th scope="col" class="end">Price</th></tr></thead>
        <tbody>
          <tr><th scope="row">Waiting at the dock<small>after two free hours</small></th><td class="num end">$60 an hour</td></tr>
          <tr><th scope="row">Overnight wait<small>when the dock cannot take us that day</small></th><td class="num end">$300</td></tr>
          <tr><th scope="row">Extra stop</th><td class="num end">$100</td></tr>
          <tr><th scope="row">Tarps on a flatbed</th><td class="num end">$125</td></tr>
          <tr><th scope="row">Truck sent and not used</th><td class="num end">$250</td></tr>
          <tr><th scope="row">Hired unloaders<small>with the receipt</small></th><td class="num end">at cost</td></tr>
        </tbody>
      </table>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <figure class="words" id="testimonial-carousel">
        <blockquote>
          <p>“We ship fresh fruit, so a late truck costs us the whole load. The driver calls when a road is closed, and gives us the new time before we have to ask.”</p>
        </blockquote>
        <figcaption><b>Priya Nadkarni</b>, shipping manager at a berry packer near Dallas. Two reefers a week since 2023.</figcaption>
      </figure>
    </div>
  </section>

  <section class="hire on-dark">
    {{ pic("night-road", "A two-lane highway at night with light trails and yellow warning signs", "hire-photo") }}
    <div class="container hire-in">
      <p class="diamond"><b>Drivers<br>wanted<br>ahead</b></p>
      <div>
        <h2 class="t-2">Home every weekend, 62 cents a mile</h2>
        <p class="lede mt-5 mb-7">Nine open jobs behind the wheel, in the shop and on the night desk. Pay and home time are on every one of them.</p>
        <a class="btn-solid theme-signal btn-lg" href="career.html">See the open jobs</a>
      </div>
    </div>
  </section>
'''

BODIES["index2.html"] = r'''  <section class="book on-dark" id="main-carousel">
    {{ pic("trailer-dusk", "The side of a white trailer behind a tractor, pink with evening light", "book-photo", eager=True) }}
    <div class="container book-in">
      <form class="book-form" id="quote" data-demo-form data-bs-validate novalidate aria-labelledby="bookTitle">
        <h2 class="t-3" id="bookTitle">Tell us about the load</h2>
        <div class="book-grid">
          {{ field("bkFrom", "Pickup city", '<input class="form-control" id="bkFrom" name="from" type="text" required placeholder="Topeka, KS">', "Enter the city and state where we load.") }}
          {{ field("bkTo", "Delivery city", '<input class="form-control" id="bkTo" name="to" type="text" required placeholder="Memphis, TN">', "Enter the city and state where we unload.") }}
          {{ field("bkDate", "Pickup day", '<input class="form-control" id="bkDate" name="date" type="date" required>', "Pick a day. You can change it later.") }}
          {{ field("bkEquip", "Equipment", '<select class="form-control form-control-caret" id="bkEquip" name="equip"><option>Dry van</option><option>Reefer</option><option>Flatbed</option><option>Not sure yet</option></select>', "") }}
          {{ field("bkWhat", "What is it, and how heavy?", '<input class="form-control" id="bkWhat" name="freight" type="text" required placeholder="24 pallets of bottled water, 41,000 lb">', "Describe the freight in a few words, with its weight.", "span-2") }}
          {{ field("bkTel", "Phone for the answer", '<input class="form-control" id="bkTel" name="tel" type="tel" required autocomplete="tel" pattern="[0-9 +\\(\\)\\-]{10,}" placeholder="(785) 555-0123">', "Enter a phone number with its area code.", "span-2") }}
        </div>
        <button class="btn-solid theme-signal btn-lg" type="submit" data-done-text="Demo: nothing was sent">Get a firm price within the hour</button>
        <p class="small">Only want a rough figure? <a href="trucking.html#rates">Use the rate tool</a>.</p>
      </form>
      <h1>We have the truck. What’s the&nbsp;load?</h1>
    </div>
  </section>

  <section class="kinds on-dark" aria-label="Our three trailer types">
    <a class="kind" href="trucking.html?equip=van#rates">
      {{ pic("van-storm", "A white tractor with a dry van trailer below dark mountains", sizes="(width >= 1024px) 50vw, 100vw") }}
      <span><b>Dry van</b> 44,000 lb, 26 pallets<br><span class="num">$2.30 a mile</span></span>
    </a>
    <a class="kind" href="trucking.html?equip=reefer#rates">
      {{ pic("reefer-dawn", "A dark tractor with a polished refrigerated trailer on an open lot at dawn", sizes="(width >= 1024px) 50vw, 100vw") }}
      <span><b>Reefer</b> −10 to 65 °F, 42,500 lb<br><span class="num">$2.75 a mile</span></span>
    </a>
    <a class="kind" href="trucking.html?equip=flatbed#rates">
      {{ pic("lowboy", "An orange tractor carrying a yellow excavator on an open trailer", sizes="(width >= 1024px) 50vw, 100vw") }}
      <span><b>Flatbed</b> steel, lumber, machines<br><span class="num">$2.95 a mile</span></span>
    </a>
  </section>

  <section class="section">
    <div class="container two">
      <h2 class="t-1 c5">After you press the button</h2>
      <ol class="steps c6 off7">
        <li id="fast"><h3>Within 60 minutes: a price</h3><p>A dispatcher calls or writes with one number. It includes fuel, and it is good for 48 hours.</p></li>
        <li><h3>The same day: a truck</h3><p>You get the tractor and trailer number, the driver’s first name and a load number to follow.</p></li>
        <li id="trackable"><h3>On the road: no silence</h3><p>We call if the delivery moves by more than 30 minutes. If you hear nothing, the load is on time.</p></li>
        <li><h3>At the dock: the paper</h3><p>The signed delivery paper reaches your inbox before the truck has left the yard.</p></li>
      </ol>
    </div>
  </section>

  <section class="wide-photo on-dark" id="reliable">
    {{ pic("desert-road", "An empty two-lane road runs through desert toward sunlit mountains", "wide-img") }}
    <div class="container">
      <h2 class="t-1">148 tractors, 412 trailers, no middleman</h2>
      <p class="lede lede-wide">When you book a truck here, you get one of ours, with a driver on our payroll. If we have no truck for your lane, we say so.</p>
      <a class="btn-solid theme-signal btn-lg" href="about.html">Read about the company</a>
    </div>
  </section>

  <section class="section">
    <div class="container mosaic">
      <h2 class="t-2">And when a truck is not enough</h2>
      <a class="tile tile-a" href="marine.html">{{ pic("cranes-dusk", "Port cranes in silhouette behind a lit pier at dusk", "photo", sizes="(width >= 1024px) 58vw, 100vw") }}<span><b>Ocean freight</b> containers from four ports</span></a>
      <a class="tile tile-b" href="air.html">{{ pic("air-pallet", "A netted air cargo pallet inside a yellow loading lift", "photo", sizes="(width >= 1024px) 40vw, 100vw") }}<span><b>Air freight</b> the part that cannot wait</span></a>
      <a class="tile tile-c" href="moving.html">{{ pic("room", "A bright living room with a sofa, a chest of drawers and a lamp", "photo", sizes="(width >= 1024px) 40vw, 100vw") }}<span><b>Moving</b> one crew, both ends</span></a>
      <a class="tile tile-d" href="shipping.html#track">{{ pic("racks", "Wrapped pallets stacked on high warehouse racks", "photo", sizes="(width >= 1024px) 58vw, 100vw") }}<span><b>Tracking</b> look up a load right now</span></a>
    </div>
  </section>

  <section class="callband">
    <div class="container">
      <p>Rather talk? Someone is awake.</p>
      <a class="num" href="tel:+18165550140">(816) 555-0140</a>
    </div>
  </section>
'''

BODIES["about.html"] = r'''  <header class="page-head about-head container">
    <h1 class="t-hero"><span>One van in 1991.</span> <span>148 trucks now.</span></h1>
  </header>

  <!-- Photo across the page -->
  <div class="about-photo">
    {{ pic("reefer-dawn", "One of our tractors with a refrigerated trailer, parked on an open lot at dawn", "photo r21", eager=True) }}
  </div>

  <!-- How the company grew -->
  <section class="section">
    <div class="container two">
      <div class="c5">
        <p class="lede">Ruth Kowalczyk bought a used dry van to haul flour from Kansas City to Chicago. The bakery is still a customer.</p>
      </div>
      <div class="c6 off7">
        <p>The company grew one lane at a time. Each new terminal opened because a customer asked for it: Columbus for a furniture maker, Dallas for a dairy, Salt Lake City for a steel yard that could not find anyone who liked mountains.</p>
        <p>The family still owns all of it. That means a slow year is ours to sit out, and nobody has to fill trucks at a price that makes a driver skip sleep.</p>
        <p>We own the trucks and employ the drivers. We do not sell your load on to another carrier without telling you who it is.</p>
        <a class="text-link" href="our-people.html">Meet the people to call {{ ARROW }}</a>
      </div>
    </div>
  </section>

  <section class="section-close" id="historyCarousel">
    <div class="container">
      <h2 class="t-2 mb-9">The road so far</h2>
      <ol class="markers">
        <li><b class="marker"><i>Mile</i>1991</b><p>One tractor, one dry van, one lane: Kansas City to Chicago.</p></li>
        <li><b class="marker"><i>Mile</i>1998</b><p>Columbus opens, with a cross-dock and 9 trucks.</p></li>
        <li><b class="marker"><i>Mile</i>2004</b><p>Dallas opens. The first 20 reefers arrive.</p></li>
        <li><b class="marker"><i>Mile</i>2011</b><p>Salt Lake City opens for flatbed work.</p></li>
        <li><b class="marker"><i>Mile</i>2017</b><p>The air and ocean desk starts, for customers who import.</p></li>
        <li><b class="marker"><i>Mile</i>2024</b><p>Our last tractor without collision braking is sold.</p></li>
      </ol>
    </div>
  </section>

  <section class="asphalt on-dark section">
    <div class="container two">
      <div class="c5 sticky">
        <h2 class="t-2">What we run, and where it sleeps</h2>
        <p class="lede mt-6 quiet">Tractors are four years old on average and leave the fleet at seven.</p>
      </div>
      <div class="c6 off7">
        <table class="sheet sheet-dark mb-9">
          <caption>Tractors by terminal</caption>
          <thead><tr><th scope="col">Terminal</th><th scope="col">What it does</th><th scope="col" class="end">Tractors</th></tr></thead>
          <tbody>
            {{ "\n".join(f'<tr><th scope="row">{t["city"]}</th><td>{t["note"]}</td><td class="num end">{t["trucks"]}</td></tr>' for t in TERMINALS.values()) }}
            <tr class="total"><th scope="row">All four</th><td></td><td class="num end">148</td></tr>
          </tbody>
        </table>
        <table class="sheet sheet-dark">
          <caption>Trailers by type</caption>
          <thead><tr><th scope="col">Type</th><th scope="col" class="end">Trailers</th></tr></thead>
          <tbody>
            <tr><th scope="row">Dry van, 53 ft</th><td class="num end">236</td></tr>
            <tr><th scope="row">Reefer, 53 ft</th><td class="num end">104</td></tr>
            <tr><th scope="row">Flatbed and step deck, 48 ft</th><td class="num end">72</td></tr>
            <tr class="total"><th scope="row">All trailers</th><td class="num end">412</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container two">
      <h2 class="t-2 c4">What we turn down</h2>
      <div class="c7 off6">
        <dl class="rules">
          <div><dt>Lanes that need a driver to break the hours rules</dt><dd>If a delivery time cannot be met legally, we offer a later one or a second driver.</dd></div>
          <div><dt>Hazardous materials, livestock and tank loads</dt><dd>We do not have the permits or the trailers. We will tell you who to look for.</dd></div>
          <div><dt>Loads over 47,000 pounds without a permit</dt><dd>Heavier machines can move with a permit; ask the Salt Lake City yard.</dd></div>
          <div><dt>Prices that only work if nothing goes wrong</dt><dd>Something always goes wrong. We quote for the trip as it is.</dd></div>
        </dl>
      </div>
    </div>
  </section>
'''

BODIES["our-people.html"] = r'''  <header class="page-head container two">
    <h1 class="t-hero c8">Eight people who pick up</h1>
    <p class="lede c4">These are direct lines. Call the person who can decide, and skip the switchboard.</p>
  </header>
  <!-- The eight people, one <article> for each -->
  <section class="container people pb-12">
    {{ "\n".join(person_card(k, ' <a href="about-member.html">A night with Daniela</a>' if k == "daniela" else "") for k in ["ruth", "andre", "daniela", "hector", "nadia", "owen", "keisha", "tomas"]) }}
  </section>
  <section class="callband">
    <div class="container">
      <p>Not sure who? The dispatch desk is open day and night.</p>
      <a class="num" href="tel:+18165550140">(816) 555-0140</a>
    </div>
  </section>
'''

BODIES["about-member.html"] = r'''  <article>
    <header class="member container">
      <div class="member-photo" id="memberPhoto">{{ pic("p-daniela", PEOPLE["daniela"]["alt"], "photo", eager=True) }}</div>
      <div class="member-text">
        <h1 class="t-hero" id="memberName">Daniela Reyes</h1>
        <p class="lede">Runs the night dispatch desk in Kansas City. If your freight is moving at 3 am, Daniela knows where.</p>
        <dl class="member-facts">
          <div><dt>Desk</dt><dd>6 pm to 6 am, Kansas City</dd></div>
          <div><dt>Direct line</dt><dd>{{ phone(PEOPLE["daniela"]["phone"]) }}</dd></div>
          <div><dt>Here since</dt><dd>2013, first as a driver</dd></div>
          <div><dt>Speaks</dt><dd>English and Spanish</dd></div>
        </dl>
      </div>
    </header>

    <section class="asphalt on-dark section">
      <div class="container two">
        <div class="c5 sticky">
          <h2 class="t-2">One night on the desk</h2>
          <p class="lede mt-6 quiet">A Tuesday in October, 54 trucks out, rain from Omaha to St. Louis.</p>
        </div>
        <ol class="night c6 off7">
          <li><time class="num">6:00 pm</time><div><h3>Handover</h3><p>The day desk leaves a written list: nine loads that need watching and one customer who wants a call whatever happens.</p></div></li>
          <li><time class="num">9:20 pm</time><div><h3>A driver runs short of hours</h3><p>A two-hour wait at a dock in Memphis used up the evening. A second driver meets the truck at a rest stop and takes the trailer on.</p></div></li>
          <li><time class="num">12:45 am</time><div><h3>I-70 closes near Columbia</h3><p>Six trucks are sent south on US 54. Four customers get a new arrival time before the closure is on the news.</p></div></li>
          <li><time class="num">3:10 am</time><div><h3>A reefer alarm</h3><p>The box reads 41 °F and should read 34. The shop talks the driver through a restart by phone. Back at 34 by 3:50.</p></div></li>
          <li><time class="num">6:00 am</time><div><h3>Handover again</h3><p>53 loads on time. The list for the day desk has one line.</p></div></li>
        </ol>
      </div>
    </section>

    <section class="section">
      <div class="container two">
        <blockquote class="member-quote c7">
          <p>“I drove for four years, so I know what a good call sounds like from the cab. Short, with one plan in it, and no blame.”</p>
        </blockquote>
        <div class="c4 off8 a-end">
          <p>One chair on the night desk is open. Daniela trains every new dispatcher in person, for six weeks.</p>
          <a class="text-link" href="job-post.html?job=dispatch-kc">Read about the night dispatcher job {{ ARROW }}</a>
          <a class="text-link" href="our-people.html">Everyone else to call {{ ARROW }}</a>
        </div>
      </div>
    </section>
  </article>
'''

BODIES["service.html"] = r'''  <header class="page-head container">
    <h1 class="t-hero">Six ways to ship it</h1>
    <p class="lede lede-wide">Most freight should go by truck. These are the exceptions, and what each way costs you in days and dollars.</p>
  </header>
  <section class="container pb-12">
    <div class="scroll-x" tabindex="0" role="region" aria-label="Comparison of services">
      <table class="sheet compare stack">
        <thead><tr><th scope="col">Service</th><th scope="col">Good for</th><th scope="col">How long</th><th scope="col">Smallest job</th><th scope="col">Price</th></tr></thead>
        <tbody>
          {{ "\n".join(f'<tr><th scope="row"><a href="{p}">{shield(n)}{name}</a></th><td>{good}</td><td>{time}</td><td>{small}</td><td class="num">{price}</td></tr>' for (n, p, name, _, price), (good, time, small) in zip(SERVICES, [("Pallets, produce, steel: anything that fills a trailer", "1 to 3 days on most lanes, 5 from coast to coast", "One truck; small loads may share"), ("Companies that ship 20 loads a month or more", "30 days side by side, then month to month", "20 loads a month"), ("Every load we carry", "Position every 15 minutes", "One load"), ("Spare parts, samples, a stopped machine", "Next day to 5 days", "One box"), ("Imports and exports by the container", "5 to 20 days at sea", "One container"), ("Homes from a studio up, offices over a weekend", "3 to 11 hours in town", "Three hours")])) }}
        </tbody>
      </table>
    </div>
  </section>

  <section class="signs">
    <div class="container">
      <h2 class="t-2">Still at the junction?</h2>
      <ul class="junction">
        <li class="sign"><p>It fits on three pallets and has to be there tomorrow</p><a href="air.html">Air freight {{ ARROW }}</a></li>
        <li class="sign"><p>It fills more than half a trailer</p><a href="trucking.html">Trucking {{ ARROW }}</a></li>
        <li class="sign"><p>It is on a ship, or it should be</p><a href="marine.html">Ocean freight {{ ARROW }}</a></li>
        <li class="sign"><p>Three people in your office do nothing but book trucks</p><a href="freight-management.html">Freight management {{ ARROW }}</a></li>
      </ul>
    </div>
  </section>

  <section class="section">
    <div class="container two">
      <div class="c4">
        <h2 class="t-2">Where our own trucks go</h2>
        <p class="lede mt-6">Green diamonds are terminals. The lines are lanes we drive at least three times a week.</p>
        <p>We deliver to all 48 states on the mainland. Outside these 14 cities, a dispatcher gives you the miles.</p>
        <a class="text-link" href="trucking.html#rates">Price a lane {{ ARROW }}</a>
      </div>
      <div class="c8">
        {{ network_map("Map of the lanes between our four terminals and ten other cities") }}
      </div>
    </div>
  </section>
'''

BODIES["trucking.html"] = r'''  {{ svc_head("10", "Trucking", "Dry van, reefer and flatbed, one shipper to a truck. The driver who loads it is the driver who delivers it.", pic("truck-hero", "A blue tractor pulls a loaded flatbed trailer along a wet highway at sunset", "photo", eager=True)) }}

  <section class="section" id="rates">
    <div class="container">
      <div class="two mb-8">
        <h2 class="t-2 c6">What your lane costs</h2>
        <p class="c5 off8 a-end">A fixed rate per mile with fuel in it, times the miles. We add and take off 8% because docks, seasons and return loads differ. A dispatcher makes it one number.</p>
      </div>
      {{ rate_tool("lane", "dal", "ewr", "reefer", 38000, wide=True) }}
    </div>
  </section>

  <section class="trailers">
    <div class="container">
      <h2 class="t-2">Three trailers, drawn to scale</h2>
      <article class="trailer-row">
        <div class="trailer-draw">{{ trailer("van") }}</div>
        <div>
          <h3 class="t-3">Dry van</h3>
          <p>Boxed and palletized freight that only has to stay dry.</p>
          <dl class="specs"><div><dt>Inside</dt><dd>52 ft 6 in × 101 in × 110 in</dd></div><div><dt>Freight</dt><dd>up to 44,000 lb, 26 pallets</dd></div><div><dt>Rate</dt><dd class="num">$2.30 a mile</dd></div></dl>
          <a class="text-link" href="#rates" data-pick-trailer="van">Price a dry van {{ ARROW }}</a>
        </div>
      </article>
      <article class="trailer-row">
        <div class="trailer-draw">{{ trailer("reefer") }}</div>
        <div>
          <h3 class="t-3">Reefer</h3>
          <p>Produce, dairy, frozen food and medicine, with the temperature on record for the whole trip.</p>
          <dl class="specs"><div><dt>Inside</dt><dd>52 ft × 98 in × 104 in</dd></div><div><dt>Freight</dt><dd>up to 42,500 lb, −10 to 65 °F</dd></div><div><dt>Rate</dt><dd class="num">$2.75 a mile</dd></div></dl>
          <a class="text-link" href="#rates" data-pick-trailer="reefer">Price a reefer {{ ARROW }}</a>
        </div>
      </article>
      <article class="trailer-row">
        <div class="trailer-draw">{{ trailer("flatbed") }}</div>
        <div>
          <h3 class="t-3">Flatbed</h3>
          <p>Steel, lumber and machines that go on from the side or by crane. Eight of the 72 are step decks for taller loads.</p>
          <dl class="specs"><div><dt>Deck</dt><dd>48 ft × 102 in, freight up to 8 ft 6 in high</dd></div><div><dt>Freight</dt><dd>up to 47,000 lb</dd></div><div><dt>Rate</dt><dd class="num">$2.95 a mile, tarps $125</dd></div></dl>
          <a class="text-link" href="#rates" data-pick-trailer="flatbed">Price a flatbed {{ ARROW }}</a>
        </div>
      </article>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <h2 class="t-2 mb-7">Lanes people ask for</h2>
      <div class="scroll-x" tabindex="0" role="region" aria-label="Sample lanes">
        <table class="sheet stack">
          <caption>For 32,000 pounds, fuel included. Days are counted from a pickup at noon.</caption>
          <thead><tr><th scope="col">Lane</th><th scope="col">Trailer</th><th scope="col">Miles</th><th scope="col">Estimate</th><th scope="col">Delivery after</th></tr></thead>
          <tbody>
            {{ lane_rows([("kc", "chi", "van"), ("dal", "atl", "reefer"), ("col", "ewr", "van"), ("slc", "sea", "flatbed"), ("kc", "lax", "reefer"), ("hou", "dal", "flatbed")]) }}
          </tbody>
        </table>
      </div>
      <p class="mt-7">Loads over 35,000 pounds cost 12 cents more a mile. The minimum for a truck is $850. <a href="faq.html?q=detention">Waiting time and other extras</a> are in the questions.</p>
    </div>
  </section>
'''

BODIES["freight-management.html"] = r'''  {{ svc_head("20", "Freight management", "Hand us your shipping list. We choose the carrier, book it, watch it and check the invoice, whether the truck is ours or not.", pic("racks", "Wrapped pallets on high racks in a warehouse", "photo", eager=True), "is-flipped") }}

  <section class="section">
    <div class="container">
      <form class="fee" data-fee>
        <div>
          <h2 class="t-2">A fee per load, and nothing hidden behind it</h2>
          <p class="lede mt-5 mb-7">We do not take a share of the savings, because then we would like your old prices to look high.</p>
          <label for="feeLoads">Your volume: <output data-out="loads" for="feeLoads">120 loads a month</output></label>
          <input class="fee-range" id="feeLoads" name="loads" type="range" min="20" max="300" step="5" value="120">
          <p class="fee-ends num" aria-hidden="true"><span>20</span><span>300</span></p>
        </div>
        <div class="fee-out" role="status">
          <p class="fee-sum num" data-out="fee">{{ money(fee(120)) }}</p>
          <p>a month, <span data-out="each">${{ f"{fee(120) / 120:.2f}" }} a load on average</span></p>
          <table class="sheet sheet-dark">
            <thead><tr><th scope="col">Loads in the month</th><th scope="col" class="end">Fee for each</th></tr></thead>
            <tbody><tr><td>1 to 50</td><td class="num end">$28</td></tr><tr><td>51 to 150</td><td class="num end">$22</td></tr><tr><td>151 and up</td><td class="num end">$17</td></tr></tbody>
          </table>
        </div>
      </form>
    </div>
  </section>

  <section class="report-band">
    <div class="container two">
      <div class="c4">
        <h2 class="t-2">The page you get on the first of the month</h2>
        <p class="mt-6">One sheet, in the same order every time. This sample is from a customer with about 120 loads a month: bottled sauces, two plants, nine states.</p>
        <p>Late loads are listed with the reason, also when the reason is us.</p>
      </div>
      <figure class="report c7 off6">
        <figcaption class="report-head"><b>October 2026</b><span class="num">124 loads</span></figcaption>
        <table class="sheet stack">
          <thead><tr><th scope="col">Lane</th><th scope="col" class="end">Loads</th><th scope="col" class="end">On time</th><th scope="col">Cost a mile</th></tr></thead>
          <tbody>
            {{ "\n".join(f'<tr><th scope="row">{l}</th><td class="num end">{n}</td><td class="num end">{o}</td><td><span class="bar" style="--w:{c / 3 * 100:.0f}%"><i></i><b class="num">${c:.2f}</b></span></td></tr>' for l, n, o, c in [("Kansas City to Chicago", 41, 41, 2.21), ("Kansas City to Dallas", 33, 32, 2.24), ("Memphis to Atlanta", 28, 26, 2.46), ("Memphis to Charlotte", 22, 22, 2.38)]) }}
          </tbody>
        </table>
        <p class="report-note"><b>Late, 3 loads.</b> Two waited for a repair at our Dallas shop. One receiver closed early. Invoices corrected: 5, worth $1,140 to you.</p>
      </figure>
    </div>
  </section>

  <section class="section">
    <div class="container two">
      <h2 class="t-2 c4">The first 30 days</h2>
      <ol class="steps c7 off6">
        <li><h3>Week 1: we read</h3><p>Send three months of invoices as they are. We find your ten busiest lanes and what they really cost.</p></li>
        <li><h3>Week 2: we price</h3><p>You see the plan next to today’s numbers. If it is not better, you owe nothing.</p></li>
        <li><h3>Weeks 3 and 4: we run beside you</h3><p>Your team keeps booking. We book the same loads on paper, and you compare.</p></li>
        <li><h3>Day 31: you decide</h3><p>Month to month after that. Leave with 30 days’ notice and take the data with you.</p></li>
      </ol>
    </div>
  </section>
'''

BODIES["shipping.html"] = r'''  <section class="track-head">
    <div class="container">
      <div class="sign track-sign">
        <p class="exit-tab">Exit <b>30</b></p>
        {{ shield("30") }}
        <h1>Shipping and tracking</h1>
      </div>
      <div id="track">
        {{ lookup("ship", heading="Look up a load", start="TR-481207") }}
      </div>
    </div>
  </section>

  <section class="paper-band">
    <div class="container two">
      <div class="c5">
        <h2 class="t-2">Five things the driver needs on paper</h2>
        <p class="lede mt-6">When one is missing, the truck waits. Most calls from a dock at 7 am are about number 2.</p>
        <ol class="paper-notes">
          <li><b>Ship from and ship to.</b> Street addresses, not mailing addresses.</li>
          <li><b>Pickup number.</b> The one your warehouse asks for at the gate.</li>
          <li><b>Pieces and weight.</b> Pallets and pounds, as loaded.</li>
          <li><b>Seal number.</b> Written down while the driver watches.</li>
          <li><b>Signatures.</b> Yours at pickup, theirs at delivery, both with a time.</li>
        </ol>
      </div>
      <figure class="paper c6 off7">
        <div class="paper-top"><b>Bill of lading</b><span class="num">TR-481207</span></div>
        <div class="paper-row"><div><small>Ship from</small>Prairie Mills, 610 Grain Street, Kansas City, MO <i>1</i></div><div><small>Ship to</small>Peachtree Grocers, 88 Depot Avenue, Atlanta, GA <i>1</i></div></div>
        <div class="paper-row"><div><small>Pickup number</small><span class="num">PU 77-4102</span> <i>2</i></div><div><small>Delivery appointment</small><span class="num">8:00 am, dock 14</span></div></div>
        <div class="paper-row"><div><small>Pieces and weight</small><span class="num">22 pallets, 31,400 lb</span> <i>3</i></div><div><small>Freight</small>Packaged cereal</div></div>
        <div class="paper-row"><div><small>Trailer</small><span class="num">V-0318</span></div><div><small>Seal</small><span class="num">20481</span> <i>4</i></div></div>
        <div class="paper-row paper-sign"><div><small>Shipper</small><em>L. Amador</em> <i>5</i></div><div><small>Receiver</small></div></div>
        <figcaption>A sample. The names are invented, the boxes are the ones on our real form.</figcaption>
      </figure>
    </div>
  </section>

  <section class="section">
    <div class="container two">
      <div class="c5">
        <h2 class="t-2">The first two hours at the dock are free</h2>
        <p class="mt-6">The clock starts at the appointment, or when the truck checks in if it is late. After two hours we charge $60 an hour, in steps of 15 minutes, and we call you when it starts.</p>
      </div>
      <figure class="clock c6 off7">
        <div class="clock-bar"><span class="clock-free">Free</span><span class="clock-paid">$60 an hour</span></div>
        <div class="clock-marks num" aria-hidden="true"><span>0 h</span><span>1 h</span><span>2 h</span><span>3 h</span><span>4 h</span></div>
        <figcaption>A four-hour stop costs $120. If the dock cannot take us that day at all, the overnight wait is $300.</figcaption>
      </figure>
    </div>
  </section>

  <section class="section-close">
    <div class="container">
      <h2 class="t-2 mb-7">Bringing freight to us</h2>
      <div class="scroll-x" tabindex="0" role="region" aria-label="Terminal hours">
        <table class="sheet stack">
          <caption>Gate hours for drop-off and pickup. Book a slot by phone; without one you wait for the next free door.</caption>
          <thead><tr><th scope="col">Terminal</th><th scope="col">Address</th><th scope="col">Hours</th><th scope="col">Phone</th></tr></thead>
          <tbody>
            {{ "\n".join(f'<tr><th scope="row">{t["city"]}</th><td>{t["street"]}, {t["st"]} {t["zip"]}</td><td>{t["hours"]}</td><td>{phone(t["phone"])}</td></tr>' for t in TERMINALS.values()) }}
          </tbody>
        </table>
      </div>
    </div>
  </section>
'''

BODIES["air.html"] = r'''  {{ svc_head("40", "Air freight", "For the bearing that stopped the line, the samples for tomorrow’s meeting, and anything that costs more to wait for than to fly.", pic("plane", "An airliner seen straight from below, its wing lit orange by a low sun", "photo", eager=True, sizes="(width >= 1024px) 42rem, 100vw"), "is-sky") }}

  <section class="section">
    <div class="container two">
      <div class="c5">
        <h2 class="t-2">Planes charge for room, not only weight</h2>
        <p class="lede mt-6">A box of pillows pays for the space it takes.</p>
        <p>Airlines compare two numbers and bill the higher one: the weight on the scale, and length × width × height in inches divided by 194. Measure the outside of the box, bulges included.</p>
        <p>The prices are for airport to door inside the mainland United States, with pickup within 50 miles of our terminals. The minimum is $180.</p>
      </div>
      <form class="calc c6 off7" data-air novalidate>
        <div class="calc-fields">
          <div><label for="airN">Boxes</label><input class="form-control num" id="airN" name="pieces" type="number" inputmode="numeric" min="1" value="4"></div>
          <div><label for="airW">Pounds each</label><input class="form-control num" id="airW" name="weight" type="number" inputmode="decimal" min="1" value="35"></div>
          <div><label for="airL">Length, in</label><input class="form-control num" id="airL" name="long" type="number" inputmode="decimal" min="1" value="24"></div>
          <div><label for="airB">Width, in</label><input class="form-control num" id="airB" name="wide" type="number" inputmode="decimal" min="1" value="20"></div>
          <div><label for="airH">Height, in</label><input class="form-control num" id="airH" name="high" type="number" inputmode="decimal" min="1" value="18"></div>
        </div>
        <div class="calc-out" role="status">
          <p class="calc-big"><span>You pay for</span> <b class="num" data-out="chargeable">179 lb</b></p>
          <p data-out="basis">Charged by size: the boxes take the room of 179 lb and weigh 140 lb.</p>
          <dl class="specs">
            <div><dt>Next day</dt><dd class="num" data-out="next">$376</dd></div>
            <div><dt>Two days</dt><dd class="num" data-out="two">$260</dd></div>
            <div><dt>Three to five days</dt><dd class="num" data-out="eco">$180</dd></div>
          </dl>
        </div>
      </form>
    </div>
  </section>

  <section class="cutoff asphalt on-dark">
    <div class="cutoff-photo">{{ pic("air-pallet", "A netted cargo pallet waits in a yellow lift at an air cargo terminal", "photo", sizes="(width >= 1024px) 50vw, 100vw") }}</div>
    <div class="cutoff-text">
      <h2 class="t-2">Call by 2 pm, fly tonight</h2>
      <p class="lede mt-5 mb-7">Local time, Monday to Friday. The freight has to be ready when we call at your door.</p>
      <table class="sheet sheet-dark">
        <thead><tr><th scope="col">Pickup near</th><th scope="col">Booked by</th><th scope="col">Ready by</th></tr></thead>
        <tbody>
          <tr><th scope="row">Kansas City</th><td class="num">2:00 pm</td><td class="num">5:00 pm</td></tr>
          <tr><th scope="row">Columbus</th><td class="num">2:00 pm</td><td class="num">5:30 pm</td></tr>
          <tr><th scope="row">Dallas</th><td class="num">2:30 pm</td><td class="num">6:00 pm</td></tr>
          <tr><th scope="row">Salt Lake City</th><td class="num">2:00 pm</td><td class="num">4:30 pm</td></tr>
        </tbody>
      </table>
      <p class="mt-6">Nadia Rahman runs the air desk: {{ phone(PEOPLE["nadia"]["phone"]) }}. At night, call dispatch.</p>
    </div>
  </section>

  <section class="section">
    <div class="container two">
      <h2 class="t-2 c5">What cannot fly, or needs a word first</h2>
      <dl class="rules c6 off7">
        <div><dt>Loose lithium batteries</dt><dd>They travel by truck. Batteries inside a device can fly with the right label.</dd></div>
        <div><dt>Paint, fuel, aerosols and other flammables</dt><dd>By truck, with a carrier that has the permits. That is not us.</dd></div>
        <div><dt>One piece over 300 pounds or 80 inches</dt><dd>It flies, but not on every plane. Allow one extra day.</dd></div>
        <div><dt>A first shipment from your company</dt><dd>Airlines must know the shipper. We visit once, check an ID, and it is done for good.</dd></div>
      </dl>
    </div>
  </section>
'''

BODIES["marine.html"] = r'''  {{ svc_head("50", "Ocean freight", "We book the sailing, file the customs papers and put the container behind one of our own trucks at the port.", pic("cranes-dusk", "Port cranes in silhouette behind a lit pier at dusk", "photo", eager=True), "is-tall") }}

  <section class="section">
    <div class="container">
      <div class="two mb-8">
        <h2 class="t-2 c7">Which box do you need?</h2>
        <p class="c4 off8 a-end">Heavy freight fills a container by weight long before it is full. The limits below are what may go on the road here, not what the ship allows.</p>
      </div>
      <ul class="boxes">
        <li>{{ container_box(20, 8.5, "20 ft") }}<h3>20-foot standard</h3><p>1,170 cubic feet, 10 pallets, 38,000 lb. For tiles, metal and machines.</p></li>
        <li>{{ container_box(40, 8.5, "") }}<h3>40-foot standard</h3><p>2,390 cubic feet, 20 pallets, 44,000 lb. For furniture and boxed goods.</p></li>
        <li>{{ container_box(40, 9.5, "") }}<h3>40-foot high cube</h3><p>2,690 cubic feet, 20 pallets, 44,000 lb. One foot taller, usually for the same price.</p></li>
        <li>{{ container_box(40, 9.5, "").replace('class="cbox"', 'class="cbox is-cold"') }}<h3>40-foot reefer</h3><p>2,300 cubic feet, 20 pallets, 42,500 lb. From −10 to 65 °F, plugged in all the way.</p></li>
      </ul>
    </div>
  </section>

  <section class="asphalt on-dark section">
    <div class="container two">
      <div class="c5">
        <h2 class="t-2">Papers, counted back from the sailing</h2>
        <p class="lede mt-6 quiet">For an import. A late line on this list costs more than a late truck.</p>
        <p class="mt-6">Our charges: $150 to book, $165 for the customs entry. Freight, duty and port fees are passed on with the original invoice.</p>
      </div>
      <ol class="night c6 off7">
        <li><time>21 days before</time><div><h3>Booking</h3><p>Ship, date and container size. Peak months, August to October, need 35 days.</p></div></li>
        <li><time>7 days before</time><div><h3>Commercial invoice and packing list</h3><p>With the tariff code for every item. We check it before customs does.</p></div></li>
        <li><time>3 days before</time><div><h3>Importer security filing</h3><p>Customs must have it 24 hours before the container is loaded. We send it two days earlier.</p></div></li>
        <li><time>On arrival</time><div><h3>Customs entry</h3><p>Most containers are released in a day. An inspection takes three to seven.</p></div></li>
        <li><time>Within 4 days</time><div><h3>Truck pickup</h3><p>After that, most terminals charge storage by the day. We book the slot before the ship is in.</p></div></li>
      </ol>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <h2 class="t-2 mb-7">Four ports, our own trucks</h2>
      <div class="scroll-x" tabindex="0" role="region" aria-label="Ports and sailing times">
        <table class="sheet stack">
          <caption>Usual days at sea, port to port. Miles are from the port city.</caption>
          <thead><tr><th scope="col">Port</th><th scope="col">Sails to</th><th scope="col">Days at sea</th><th scope="col">Our terminal</th><th scope="col" class="end">Miles</th></tr></thead>
          <tbody>
            {{ "\n".join(f'<tr><th scope="row">{city(p)}</th><td>{s}</td><td>{d}</td><td>{CITIES[t][0]}</td><td class="num end">{miles(p, t):,}</td></tr>' for p, s, d, t in [("ewr", "Rotterdam, Antwerp", "11 to 14", "col"), ("hou", "Santos, Veracruz", "5 to 20", "dal"), ("lax", "Shanghai, Ho Chi Minh City", "15 to 20", "slc"), ("sea", "Busan, Yokohama", "11 to 14", "slc")]) }}
          </tbody>
        </table>
      </div>
    </div>
  </section>
  <figure class="port-photo">
    {{ pic("port", "A container port from above: stacks of colored containers, yard cranes and ships", "photo r21") }}
    <figcaption><div class="container">A container is easy to lose sight of here. Ours have a truck booked before the ship is in.</div></figcaption>
  </figure>
'''

BODIES["moving.html"] = r'''  {{ svc_head("60", "Moving and storage", "The crew that wraps your table also carries it into the new place. Homes from a studio up, and offices that must open on Monday.", pic("room", "A bright, empty-walled living room with a sofa, a chest of drawers, a plant and a lamp", "photo", eager=True), "is-flipped") }}

  <section class="section">
    <div class="container">
      <form class="move" data-move>
        <fieldset>
          <legend class="t-2">How much is there to carry?</legend>
          <div class="move-sizes">
            {{ "\n".join(f'<label class="size"><input type="radio" name="home" value="{k}"{" checked" if k == "two" else ""}><span>{h["name"]}</span></label>' for k, h in HOMES.items()) }}
          </div>
          <div class="truck-fill" data-out="fill" style="--fill:{{ round(HOMES["two"]["lb"] / 12000, 3) }}" aria-hidden="true"><i></i><b></b></div>
          <p class="quiet">Your things in a 26-foot moving truck, <span data-out="weight">about 5,500 lb</span>.</p>
        </fieldset>
        <div class="move-out" role="status">
          <p class="rate-label">A local move, under 100 miles</p>
          <p class="rate-price num" data-out="price">$1,125 to $1,575</p>
          <dl class="rate-facts">
            <div><dt>Crew</dt><dd data-out="crew">3 movers and a truck</dd></div>
            <div><dt>Time</dt><dd data-out="hours">5 to 7 hours</dd></div>
            <div><dt>Price</dt><dd class="num" data-out="hourly">$225 an hour</dd></div>
          </dl>
          <a class="btn-solid theme-signal" href="contact.html?topic=moving#write">Ask for a visit</a>
        </div>
      </form>
      <p class="mt-6">Three hours is the minimum. Longer moves are priced by weight and miles after a visit or a video call, and the price then is the price you pay.</p>
    </div>
  </section>

  <section class="section-close">
    <div class="container two">
      <div class="c6">
        {{ pic("box", "One person hands a taped cardboard box to another", "photo r43", sizes="(width >= 1024px) 50vw, 100vw") }}
      </div>
      <div class="c5 off8">
        <h2 class="t-2">Packing day</h2>
        <dl class="rules mt-7">
          <div><dt>We pack</dt><dd>A two-bedroom home takes two people one day: $620 with boxes, paper and tape.</dd></div>
          <div><dt>You pack</dt><dd>We drop off boxes a week ahead at $3 each and take the empty ones back.</dd></div>
          <div><dt>Kept out of the truck</dt><dd>Passports, medicine, jewelry, plants and gas bottles go with you.</dd></div>
        </dl>
      </div>
    </div>
  </section>

  <section class="storage">
    <div class="container two">
      <h2 class="t-1 c7">$95 a month for a vault</h2>
      <div class="c4 off8 a-end">
        <p>A wooden vault holds about one and a half rooms and is sealed in front of you. Storage is at the Columbus and Kansas City terminals. Two days’ notice to get it back, no fixed term.</p>
        <a class="text-link" href="contact.html?topic=moving#write">Reserve a vault {{ ARROW }}</a>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container two">
      <h2 class="t-2 c4">Moving an office over a weekend</h2>
      <ol class="steps c7 off6">
        <li><h3>Friday, 5 pm</h3><p>People label their desk and go home. We take screens, chairs and files first.</p></li>
        <li><h3>Saturday</h3><p>Desks and shelves come apart, travel, and go up again by the floor plan.</p></li>
        <li><h3>Sunday, noon</h3><p>You walk through with the crew lead. Whatever is in the wrong place moves again.</p></li>
        <li><h3>Monday, 8 am</h3><p>Two movers stay for the morning, for the things nobody thought of.</p></li>
      </ol>
    </div>
  </section>
'''

BODIES["career.html"] = r'''  <header class="career-head on-dark">
    {{ pic("night-road", "A two-lane highway at night with light trails and yellow warning signs", "hire-photo", eager=True) }}
    <div class="container">
      <h1 class="t-hero">Good work, home&nbsp;on&nbsp;Friday</h1>
      <p class="lede lede-wide">Nine open jobs at four terminals. The pay is in the list, because you would ask anyway.</p>
    </div>
  </header>

  <section class="section" id="jobs">
    <div class="container">
      <form class="job-filter" data-job-filter>
        <h2 class="t-2" data-job-count aria-live="polite">9 open jobs</h2>
        <div><label for="jobAt">Terminal</label>
          <select class="form-control form-control-caret" id="jobAt" name="at">
            <option value="">All four</option>
            {{ "\n".join(f'<option value="{k}">{t["city"]}, {t["st"]}</option>' for k, t in TERMINALS.items()) }}
          </select></div>
        <div><label for="jobRole">Kind of work</label>
          <select class="form-control form-control-caret" id="jobRole" name="role">
            <option value="">Any</option>
            {{ "\n".join(f'<option>{r}</option>' for r in dict.fromkeys(j["role"] for j in JOBS)) }}
          </select></div>
        <button class="btn-outline theme-asphalt" type="button" data-job-reset>Show all</button>
      </form>
      <ul class="jobs">
        {{ job_rows() }}
      </ul>
      <div class="job-none" data-job-none hidden>
        <p class="t-3"><b>Nothing open there right now.</b></p>
        <p>Keisha Boyd keeps a list and calls when that changes: {{ phone(PEOPLE["keisha"]["phone"]) }}.</p>
        <button class="btn-solid theme-asphalt" type="button" data-job-reset>Show all nine jobs</button>
      </div>
    </div>
  </section>

  <section class="asphalt on-dark section">
    <div class="container two">
      <h2 class="t-2 c4">What comes with every job</h2>
      <dl class="perks c7 off6">
        <div><dt class="num">Day 1</dt><dd>Health insurance. We pay 80% for you and 60% for your family.</dd></div>
        <div><dt class="num">4%</dt><dd>of your pay matched in the retirement plan, after 90 days.</dd></div>
        <div><dt class="num">15 days</dt><dd>of paid leave in the first year, 20 after three years.</dd></div>
        <div><dt class="num">$0</dt><dd>for tolls, scales, parking or a clean uniform. We pay those.</dd></div>
      </dl>
    </div>
  </section>

  <section class="section">
    <div class="container two">
      <div class="c4 sticky">
        <h2 class="t-2">Your first 90 days behind the wheel</h2>
        <p class="lede mt-6">You are paid from the first morning, orientation included.</p>
      </div>
      <ol class="steps c7 off6">
        <li><h3>Days 1 to 3: at the terminal</h3><p>Paperwork, a road test, the logbook system and a truck that fits you. We pay $220 a day.</p></li>
        <li><h3>Weeks 1 to 4: with a trainer</h3><p>Someone with five years here rides along until you both sign that you are ready.</p></li>
        <li><h3>Weeks 5 to 12: your own lanes</h3><p>Shorter runs first. Your dispatcher calls every Friday to ask what did not work.</p></li>
        <li><h3>Day 90: a straight talk</h3><p>Pay, lanes, home time. If a promise was not kept, this is where we fix it.</p></li>
      </ol>
    </div>
  </section>
'''

BODIES["job-post.html"] = r'''  <article data-job>
    <header class="page-head container">
      <a class="text-link" href="career.html">All open jobs {{ ARROW }}</a>
      <h1 class="t-hero" data-j="title">{{ JOBS[0]["title"] }}</h1>
    </header>
    <!-- Pay, place and hours. main.js fills in the job from the address -->
    <div class="job-facts asphalt">
      <dl class="container">
        <div><dt>Terminal</dt><dd data-j="place">Kansas City, MO</dd></div>
        <div><dt>Pay</dt><dd data-j="pay">{{ JOBS[0]["pay"] }}</dd></div>
        <div><dt>Time at home</dt><dd data-j="home">{{ JOBS[0]["home"] }}</dd></div>
      </dl>
    </div>
    <!-- The work, what you bring, and the form -->
    <section class="section">
      <div class="container two">
        <div class="c6">
          <p class="lede lede-wide" data-j="intro">{{ JOBS[0]["intro"] }}</p>
          <h2 class="t-3 mt-9">What you do</h2>
          <ul class="ticks" data-j="does">
            {{ "\n".join(f"<li>{x}</li>" for x in JOBS[0]["does"]) }}
          </ul>
          <h2 class="t-3 mt-9">What you bring</h2>
          <ul class="ticks" data-j="needs">
            {{ "\n".join(f"<li>{x}</li>" for x in JOBS[0]["needs"]) }}
          </ul>
          <p class="mt-9">Health insurance from day 1, 4% retirement match and 15 days of paid leave come with every job. Questions first? Call Keisha Boyd at {{ phone(PEOPLE["keisha"]["phone"]) }}.</p>
        </div>
        <form class="apply c5 off8" id="apply" data-demo-form data-bs-validate novalidate>
          <h2 class="t-3">Apply in five fields</h2>
          {{ field("apName", "Your name", '<input class="form-control" id="apName" name="name" type="text" required autocomplete="name">', "Enter your name.") }}
          {{ field("apTel", "Phone", '<input class="form-control" id="apTel" name="tel" type="tel" required autocomplete="tel" pattern="[0-9 +\\(\\)\\-]{10,}">', "Enter a phone number with its area code.") }}
          {{ field("apMail", "Email", '<input class="form-control" id="apMail" name="email" type="email" required autocomplete="email">', "Enter an email address such as name@example.com.") }}
          <div data-cdl>
            {{ field("apCdl", "Class A license", '<select class="form-control form-control-caret" id="apCdl" name="cdl" required><option value="">Choose one</option><option>Yes, one year or more</option><option>Yes, less than a year</option><option>Not yet</option></select>', "Choose an answer. “Not yet” is fine, we train.") }}
          </div>
          {{ field("apSay", "Anything we should know (optional)", '<textarea class="form-control" id="apSay" name="message" rows="4"></textarea>', "") }}
          <button class="btn-solid theme-signal btn-lg" type="submit" data-done-text="Demo: nothing was sent">Send it</button>
          <p class="small quiet mb-0">Someone from recruiting calls within two working days.</p>
        </form>
      </div>
    </section>
  </article>
'''

BODIES["faq.html"] = r'''  <header class="faq-head">
    <div class="container">
      <form class="sign" role="search" data-faq-search>
        <p class="exit-tab" data-faq-count aria-live="polite">14 answers</p>
        <h1>Ask before you exit</h1>
        <label class="visually-hidden" for="faqQ">Search the questions</label>
        <input class="form-control" id="faqQ" name="q" type="search" placeholder="Try “late” or “insurance”" autocomplete="off">
      </form>
      <p class="faq-try">Asked every day: <button type="button" data-faq-try="detention">detention</button> <button type="button" data-faq-try="damage">damage</button> <button type="button" data-faq-try="cancel">cancel</button> <button type="button" data-faq-try="temperature">temperature</button></p>
    </div>
  </header>

  <div class="container faq-list">
    <section class="faq" id="accordion">
      <h2 class="t-3">Rates and booking</h2>
      <div>
        {{ qa("firm", "Is the price on the website firm?", "No. The tool multiplies miles by our published rate and shows a range of 8% either way. A dispatcher turns it into one firm price within the hour, and that price is good for 48 hours.") }}
        {{ qa("fuel", "Is fuel included?", "Yes. Dry van is $2.30 a mile, reefer $2.75 and flatbed $2.95, fuel included. Loads over 35,000 pounds cost 12 cents more a mile. The minimum for a truck is $850.") }}
        {{ qa("cancel", "What if I have to cancel?", "Cancel up to four hours before pickup and you pay nothing. If the truck is already on its way or at your gate, the charge is $250.") }}
        {{ qa("pay", "How do I pay?", "Companies with approved credit get an invoice with 30 days to pay. For a first load we ask for a card or a bank transfer. Moving jobs are paid on the day.") }}
      </div>
    </section>
    <section class="faq">
      <h2 class="t-3">Pickup and delivery</h2>
      <div>
        {{ qa("detention", "What is detention, and what does it cost?", "Detention is waiting time at a dock. The first two hours are free at every stop. After that it is $60 an hour, counted in quarter hours. We call you when the clock starts, so you can call the dock.") }}
        {{ qa("weekend", "Do you deliver at night and on weekends?", "Our trucks run every day. Most docks do not, so the rate tool counts on docks that take freight until 4 pm, Monday to Friday. If your receiver is open longer, tell us and the delivery day may move forward.") }}
        {{ qa("tarps", "Do you tarp flatbed loads?", "Yes, for $125 a load. The driver brings the tarps, straps and corner protectors. For freight taller than 8 ft 6 in, ask for a step deck.") }}
        {{ qa("temperature", "Can I set the temperature in a reefer?", "Any setting from −10 to 65 °F. We cool the box before pickup and record the temperature for the whole trip. You get the record with the delivery paper.") }}
        {{ qa("no", "What do you not haul?", "Hazardous materials, livestock and liquids in bulk. We also decline deliveries that cannot be made within the legal driving hours.") }}
      </div>
    </section>
    <section class="faq">
      <h2 class="t-3">Tracking and papers</h2>
      <div>
        {{ qa("track", "How do I follow my load?", 'Enter the load number on the <a href="shipping.html#track">tracking page</a>. It starts with TR and has six digits. The position is renewed every 15 minutes.') }}
        {{ qa("late", "Will you tell me when a truck is late?", "Yes. If the arrival moves by more than 30 minutes, a dispatcher calls you with the reason and the new time. That includes nights.") }}
        {{ qa("pod", "When do I get the signed delivery paper?", "Within an hour of delivery, by email, as a photo. The original stays with us for seven years.") }}
      </div>
    </section>
    <section class="faq">
      <h2 class="t-3">Insurance and claims</h2>
      <div>
        {{ qa("insurance", "How is my freight insured?", "Cargo is covered up to $250,000 a load, and liability up to $1 million. Hector Salinas sends a certificate the same day: (214) 555-0119. For freight worth more, we arrange extra cover for one trip.") }}
        {{ qa("damage", "What do I do if something is damaged?", "Write it on the delivery paper before you sign, and take photos. Then call Tomas Lindqvist at (801) 555-0176. You have nine months to file a claim. We confirm it within 30 days and most are paid within 60.") }}
      </div>
    </section>
    <div class="faq-none" data-faq-none hidden>
      <p class="t-3"><b>No answer with “<span data-faq-word></span>” in it.</b></p>
      <p>Ask a person instead. The dispatch desk is open day and night: {{ phone(PHONE) }}, or <a href="contact.html?topic=other#write">write to us</a>.</p>
    </div>
  </div>
'''

BODIES["blog.html"] = r'''  <header class="page-head container">
    <h1 class="t-hero">Road notes</h1>
  </header>

  <!-- The newest note, with its photo -->
  <article class="lead-note" id="blog-post-carousel">
    <a class="lead-photo" href="blog-single.html" tabindex="-1" aria-hidden="true">{{ pic("desert-road", "", "photo", eager=True, sizes="(width >= 1024px) 60vw, 100vw") }}</a>
    <div class="lead-text">
      <p><time datetime="2026-10-14">October 14, 2026</time>, by Andre Whitlock</p>
      <h2 class="t-2"><a href="blog-single.html">Why a Friday pickup delivers on Monday</a></h2>
      <p>Eleven hours, ten hours, and a dock that closes at four. The three numbers that decide when your freight arrives, on one real lane.</p>
      <a class="text-link" href="blog-single.html">Read it, three minutes {{ ARROW }}</a>
    </div>
  </article>

  <section class="section">
    <div class="container">
      <form class="note-filter" data-note-filter>
        <h2 class="t-2">Short ones</h2>
        <fieldset>
          <legend class="visually-hidden">Show notes about</legend>
          {{ "\n".join(f'<label class="pill"><input type="radio" name="topic" value="{v}"{" checked" if not v else ""}><span>{n}</span></label>' for v, n in [("", "All"), ("dock", "At the dock"), ("road", "On the road"), ("shop", "From the shop")]) }}
        </fieldset>
      </form>
      <div class="notes">
        <article class="note" data-topic="dock">
          <h3>Write the pickup number twice</h3>
          <p>Once in the booking, once in the subject line. Last quarter 31 trucks stood at a gate because the number was in an attachment that the guard could not open. The average wait was 50 minutes.</p>
          <p class="note-by"><time datetime="2026-11-18">November 18, 2026</time>, Daniela Reyes</p>
        </article>
        <article class="note" data-topic="road">
          <h3>When we stop for wind</h3>
          <p>An empty dry van is a sail. At gusts of 50 miles an hour we park empty and light trailers. At 60 we park everything. Wyoming and eastern Oregon cost us about twelve truck days each winter, and we plan for them.</p>
          <p class="note-by"><time datetime="2026-11-04">November 4, 2026</time>, Hector Salinas</p>
        </article>
        <article class="note" data-topic="road">
          <h3>Four passes, four chain rules</h3>
          <p>Our flatbed drivers in Salt Lake City carry chains from October 1 to April 30. Each state has its own dates and its own idea of how many. The list hangs next to the coffee machine, and we send it to customers who load in the mountains.</p>
          <p class="note-by"><time datetime="2026-10-01">October 1, 2026</time>, Tomas Lindqvist</p>
        </article>
        <article class="note" data-topic="shop">
          <h3>A reefer keeps cold, it does not make cold</h3>
          <p>The unit on the trailer holds a temperature. It cannot pull 40,000 pounds of warm lettuce down to 34 °F in one night. Cool the freight first, then load. If the pulp reads more than four degrees over the set point, our driver will call you before closing the doors.</p>
          <p class="note-by"><time datetime="2026-09-02">September 2, 2026</time>, Owen Mercer</p>
        </article>
        <article class="note" data-topic="dock">
          <h3>26 pallets, or 24 and a clean floor?</h3>
          <p>A 53-foot dry van takes 26 pallets if you turn half of them sideways. That needs ten more minutes and a good forklift driver. With 24, all of them face the same way and unloading is quicker. For a receiver who charges for time, 24 is often cheaper.</p>
          <p class="note-by"><time datetime="2026-07-22">July 22, 2026</time>, Andre Whitlock</p>
        </article>
      </div>
    </div>
  </section>
'''

BODIES["blog-single.html"] = r'''  <article>
    <header class="page-head container">
      <a class="text-link" href="blog.html">All road notes {{ ARROW }}</a>
      <h1 class="t-hero">Why a Friday pickup delivers on Monday</h1>
      <p class="post-by"><img src="img/p-andre.jpg" alt="" width="56" height="70"><span><b>Andre Whitlock</b>, director of operations<br><time datetime="2026-10-14">October 14, 2026</time></span></p>
    </header>
    <!-- The text of the note -->
    <div class="post container">
      <p class="lede lede-wide">Kansas City to Atlanta is 790 miles. A car does it in a long day. So why does your freight, loaded on Friday at noon, reach the dock on Monday morning?</p>
      <p>Nobody forgot it, and the driver is not slow. Three numbers decide the answer, and none of them is the speed limit.</p>

      <h2>Eleven hours of driving</h2>
      <p>A truck driver in the United States may drive 11 hours after 10 hours off duty. Those 11 hours must fit inside a window of 14, which starts with the first work of the day. Waiting at your dock counts. After 8 hours of driving there is a break of at least 30 minutes.</p>
      <p>With hills, traffic and fuel stops, we count on 47 to 55 miles an hour. In one shift that is 520 to 600 miles. Atlanta is 790.</p>

      <h2>Ten hours of rest</h2>
      <p>So the driver has to stop. Here is the trip, to scale, at an average of 51 miles an hour.</p>
      <figure class="post-log">
        <div class="log">{{ log_strip(miles("kc", "atl")) }}</div>
        <div class="post-marks num" aria-hidden="true"><span>Fri noon</span><span>Fri 11:30 pm</span><span><i>Sat </i>9:30 am</span><span>Sat 2 pm</span></div>
        <figcaption>Solid green is driving. The striped part is ten hours off duty near Paducah, Kentucky.</figcaption>
      </figure>
      <p>The truck is in Atlanta on Saturday at about 2 pm. That is as fast as one driver can legally be.</p>

      <h2>A dock that closes at four</h2>
      <p>Most receivers take freight from Monday to Friday, until 4 pm. The truck arrives on a Saturday, so it waits. The delivery is on Monday at 6 am, and on paper your freight took three days.</p>
      <p>Load the same truck on Monday at noon and it is unloaded on Tuesday afternoon. Same road, same driver, one day.</p>

      <h2>What you can do about it</h2>
      <div class="scroll-x" tabindex="0" role="region" aria-label="Ways to deliver sooner">
        <table class="sheet">
          <thead><tr><th scope="col">If you</th><th scope="col">it arrives</th><th scope="col">and costs</th></tr></thead>
          <tbody>
            <tr><th scope="row">Load on Thursday at noon</th><td>Friday, before 4 pm</td><td>nothing extra</td></tr>
            <tr><th scope="row">Find a receiver who works on Saturday</th><td>Saturday afternoon</td><td>whatever they charge</td></tr>
            <tr><th scope="row">Ask for a second driver as well</th><td>Saturday, before breakfast</td><td>about 45% more</td></tr>
          </tbody>
        </table>
      </div>
      <p>The cheapest line is the first one. If a load can be ready one day earlier, it often arrives three days earlier.</p>
      <p>The <a href="trucking.html?from=kc&amp;to=atl#rates">rate tool</a> uses these same rules. Pick your own lane and look at the strip below the price.</p>
    </div>
    <nav class="post-next asphalt on-dark" aria-label="More to read">
      <div class="container">
        <a href="trucking.html#rates"><small>Try it</small><span>The hours on your own lane {{ ARROW }}</span></a>
        <a href="faq.html#detention"><small>Related</small><span>What waiting time costs {{ ARROW }}</span></a>
      </div>
    </nav>
  </article>
'''

BODIES["contact.html"] = r'''  <header class="contact-head container two">
    <h1 class="t-hero c7">Call. We’re up.</h1>
    <div class="c5 a-end">
      <p class="lede mb-4">The dispatch desk answers day and night, on holidays too.</p>
      <a class="contact-tel num" href="tel:+18165550140">(816) 555-0140</a>
    </div>
  </header>

  <section class="terminals" id="mainContact">
    <div class="container">
      <h2 class="visually-hidden">Terminals</h2>
      <ul>
        {{ "\n".join(f'<li><div class="sign"><h3>{t["city"]}</h3></div><p><b>{t["note"]}</b></p><p>{t["street"]}<br>{t["city"]}, {t["st"]} {t["zip"]}</p><p>{t["hours"]}</p>{phone(t["phone"])}</li>' for t in TERMINALS.values()) }}
      </ul>
    </div>
  </section>

  <section class="section" id="write">
    <div class="container two">
      <div class="c5">
        <h2 class="t-2">Or write, and the right desk answers</h2>
        <table class="sheet mt-8">
          <caption>How long it takes</caption>
          <tbody>
            <tr><th scope="row">A firm price</th><td class="end">within the hour</td></tr>
            <tr><th scope="row">A question about a load</th><td class="end">15 minutes</td></tr>
            <tr><th scope="row">An insurance certificate</th><td class="end">the same day</td></tr>
            <tr><th scope="row">A damage claim</th><td class="end">one working day</td></tr>
          </tbody>
        </table>
        <p class="mt-7">Email works as well: <a href="mailto:{{ EMAIL }}">{{ EMAIL }}</a></p>
      </div>
      <form class="apply c6 off7" id="contactForm" data-contact data-demo-form data-bs-validate novalidate>
        {{ field("cTopic", "What is it about?", '<select class="form-control form-control-caret" id="cTopic" name="topic"><option value="rate">A firm price for a load</option><option value="load">A load on the road</option><option value="moving">Moving or storage</option><option value="claim">Damage or an invoice</option><option value="other">Something else</option></select>', "") }}
        {{ field("cName", "Your name", '<input class="form-control" id="cName" name="name" type="text" required autocomplete="name">', "Enter your name.") }}
        {{ field("cMail", "Email", '<input class="form-control" id="cMail" name="email" type="email" required autocomplete="email">', "Enter an email address such as name@example.com.") }}
        {{ field("cTel", "Phone (optional, but faster)", '<input class="form-control" id="cTel" name="tel" type="tel" autocomplete="tel">', "") }}
        {{ field("cMsg", "Message", '<textarea class="form-control" id="cMsg" name="message" rows="6" required></textarea>', "Write a line or two about what you need.") }}
        <button class="btn-solid theme-signal btn-lg" type="submit" data-done-text="Demo: nothing was sent">Send</button>
      </form>
    </div>
  </section>
'''

BODIES["typography.html"] = r'''  <header class="page-head container">
    <h1 class="t-hero">Signs, type and parts</h1>
    <p class="lede lede-wide">Everything on this website is made from the pieces on this page. Class names are next to each piece.</p>
  </header>

  <section class="container pb-12">
    <h2 class="t-2 mb-7">Colors</h2>
    <ul class="swatches">
      <li style="--c:#006747;--t:#fff"><b>Interstate green</b><span class="num">#006747</span><span>--green. Signs, checked fields, focus.</span></li>
      <li style="--c:#ffcd00;--t:#17191a"><b>Signal yellow</b><span class="num">#FFCD00</span><span>--signal. The one button that matters. Black text only.</span></li>
      <li style="--c:#17191a;--t:#fff"><b>Asphalt</b><span class="num">#17191A</span><span>--asphalt. Header, footer, text.</span></li>
      <li style="--c:#edeae2;--t:#17191a"><b>Concrete</b><span class="num">#EDEAE2</span><span>--concrete. The page by day.</span></li>
      <li style="--c:#fbfaf6;--t:#17191a"><b>Chalk</b><span class="num">#FBFAF6</span><span>--chalk. Panels and fields.</span></li>
    </ul>
  </section>

  <section class="container pb-12">
    <h2 class="t-2 mb-7">Type</h2>
    <dl class="type-list">
      <div><dt class="num">.t-hero</dt><dd class="t-hero">Kansas City</dd></div>
      <div><dt class="num">.t-1</dt><dd class="t-1">Next three exits</dd></div>
      <div><dt class="num">.t-2</dt><dd class="t-2">Weigh station open</dd></div>
      <div><dt class="num">.t-3</dt><dd class="t-3">Bridge may ice before road</dd></div>
      <div><dt class="num">.lede</dt><dd class="lede lede-wide">Overpass was drawn after the lettering on American road signs, which has to be read at 65 miles an hour.</dd></div>
      <div><dt class="num">p</dt><dd><p>Running text is Overpass at 17 pixels and stays under 66 characters a line. A <a href="about.html">link</a> has an underline, <strong>strong text</strong> is bold, and a <mark>search hit</mark> is yellow.</p></dd></div>
      <div><dt class="num">.num</dt><dd class="num">1,270 miles · $2.30 · TR-481207</dd></div>
    </dl>
  </section>

  <section class="container pb-12 two">
    <div class="c6">
      <h2 class="t-2 mb-10">Signs</h2>
      <div class="sign mt-12">
        <p class="exit-tab">Exit <b>20</b></p>
        <ul class="mileage">
          <li><span>Columbus</span><b class="num">{{ miles("kc", "col") }}</b><small>{{ days_text(miles("kc", "col")) }}</small></li>
          <li><span>Newark</span><b class="num">{{ f'{miles("kc", "ewr"):,}' }}</b><small>{{ days_text(miles("kc", "ewr")) }}</small></li>
        </ul>
      </div>
      <p class="mt-5 small quiet">.sign with .exit-tab and .mileage inside</p>
    </div>
    <div class="c5 off8">
      <h2 class="t-2 mb-7">Shields and lines</h2>
      <p class="shield-row">{{ "".join(shield(n) for n in SHIELDS) }}</p>
      <p class="small quiet">.shield, one shape for each service</p>
      <hr class="lane mt-8">
      <p class="mt-4 small quiet">hr.lane, a lane line between two parts</p>
      <p class="diamond">
        <b>Signal<br>once a<br>page</b>
      </p>
      <p class="small quiet">.diamond, for the loudest thing on a page</p>
    </div>
  </section>

  <section class="container pb-12">
    <h2 class="t-2 mb-7">Buttons</h2>
    <div class="button-row">
      <a class="btn-solid theme-signal btn-lg" href="contact.html">Main action</a>
      <a class="btn-solid theme-signal" href="contact.html">Main, small</a>
      <a class="btn-solid theme-primary" href="contact.html">Second</a>
      <a class="btn-solid theme-asphalt" href="contact.html">Neutral</a>
      <a class="btn-outline theme-asphalt" href="contact.html">Outline</a>
      <button class="btn-solid theme-primary" type="button" disabled>Not now</button>
      <a class="text-link" href="contact.html">Text link {{ ARROW }}</a>
    </div>
    <p class="small quiet">btn-solid or btn-outline, with theme-signal, theme-primary or theme-asphalt</p>
  </section>

  <section class="container two page-end">
    <div class="c5">
      <h2 class="t-2 mb-7">Fields</h2>
      <form class="apply" data-demo-form data-bs-validate novalidate>
        {{ field("sName", "Company", '<input class="form-control" id="sName" name="company" type="text" required autocomplete="organization">', "Enter the name of your company.") }}
        {{ field("sEq", "Equipment", '<select class="form-control form-control-caret" id="sEq" name="equip"><option>Dry van</option><option>Reefer</option><option>Flatbed</option></select>', "") }}
        <div class="form-field"><input class="check" type="checkbox" id="sTarp" name="tarp"><label for="sTarp">Tarps needed</label></div>
        <button class="btn-solid theme-primary" type="submit" data-done-text="Demo: nothing was sent">Send empty to see the error</button>
      </form>
    </div>
    <div class="c6 off7">
      <h2 class="t-2 mb-7">Table</h2>
      <table class="sheet">
        <thead><tr><th scope="col">Trailer</th><th scope="col">Weight limit</th><th scope="col" class="end">Per mile</th></tr></thead>
        <tbody>
          {{ "\n".join(f'<tr><th scope="row">{e["name"]}</th><td class="num">{e["max"]:,} lb</td><td class="num end">${e["rate"]:.2f}</td></tr>' for e in EQUIPMENT.values()) }}
        </tbody>
      </table>
      <p class="mt-5 small quiet">table.sheet, and .sheet-dark on asphalt</p>
    </div>
  </section>
'''

BODIES["404.html"] = r'''  <section class="wrong container">
    <div class="sign">
      <p class="exit-tab">Exit <b>404</b></p>
      <h1>Wrong exit</h1>
      <p>There is no page at this address. Turn around here:</p>
      <ul class="wrong-list">
        <li><a href="index.html">Home {{ ARROW }}</a></li>
        <li><a href="shipping.html#track">Track a load {{ ARROW }}</a></li>
        <li><a href="trucking.html#rates">Get a rate {{ ARROW }}</a></li>
        <li><a href="contact.html">Call or write {{ ARROW }}</a></li>
      </ul>
    </div>
  </section>
'''


if __name__ == "__main__":
    data = dict(cities={k: dict(name=c[0], st=c[1], lat=c[2], lon=c[3], x=XY[k][0], y=XY[k][1]) for k, c in CITIES.items()},
                equipment=EQUIPMENT, rate=RATE, air=AIR, airRules=AIR_RULES, fees=FEES, crew=CREW, homes=HOMES, signStops=SIGN_STOPS,
                terminals={k: dict(city=t["city"], st=t["st"], phone=t["phone"]) for k, t in TERMINALS.items()}, jobs=JOBS)
    js = "/* Cities, rates, terminals and jobs for the scripts. The pages show the same numbers as text: change both. */\n"
    js += "".join(f"export const {k} = {json.dumps(v, ensure_ascii=False, indent=2)}\n\n" for k, v in data.items())
    (HERE / "assets/js/data.js").write_text(js.rstrip() + "\n")
    for page in PAGES:
        body = notes("\n" + fill(BODIES[page], dict(globals()))).lstrip("\n")
        (HERE / page).write_text(stack(shell(page, body)))
    print("built")
