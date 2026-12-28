#!/usr/bin/env python3
"""Verso: writes all HTML pages. Run: python3 build.py

Facts that appear on more than one page (prices, projects, people, questions)
stand first, then the header, the footer, the figures and the text of each page.
The page numbers at the foot of each spread and in the contents are counted here.
"""
import re
from html import escape
from pathlib import Path

# ------------------------------------------------------------------ facts

FIRM = {
    "phone": "414-555-0142",
    "tel": "+14145550142",
    "email": "office@verso.example.com",
    "street": "210 Foundry Row, third floor",
    "city": "Milwaukee, WI 53204",
    "hours": [("Monday to Thursday", "8:00 am to 5:00 pm"), ("Friday", "8:00 am to 1:00 pm")],
    "since": 2011,
}

SECTORS = [("metalworking", "Metalworking"), ("food", "Food and drink"), ("wood", "Wood and furniture"), ("wholesale", "Wholesale")]
TOPICS = [("pricing", "Pricing"), ("operations", "Operations"), ("succession", "Succession")]

PACKAGES = {
    "review": {"name": "The Review", "price": "$18,500", "sub": "One fixed price, six weeks", "weeks": 6},
    "year": {"name": "The Year", "price": "$5,400", "sub": "A month, for twelve months", "weeks": 52},
}

# id, name, role, since, photo, text, reach
TEAM = [
    ("anders-solheim", "Anders Solheim", "Founding partner, operations", 2011,
     "Thirteen years in an iron foundry, the last six as plant manager. Still walks a floor before opening a spreadsheet.", "0143"),
    ("adaeze-nwosu", "Adaeze Nwosu", "Partner, pricing", 2016,
     "Set prices for a paper wholesaler with 9,000 items before joining. Has written more than fifty price letters.", "0144"),
    ("joy-villanueva", "Joy Villanueva", "Succession", 2018,
     "Accountant and trained family mediator. Runs the meetings nobody in the family wants to run.", "0145"),
    ("matteo-ferrante", "Matteo Ferrante", "Consultant, operations", 2020,
     "Production planner from a sheet metal shop. Spends most weeks on a client’s floor.", "0146"),
    ("leila-haddad", "Leila Haddad", "Consultant, succession and finance", 2022,
     "Came from the business side of a bank, so knows what the bank will ask.", "0147"),
    ("kenji-arakawa", "Kenji Arakawa", "Analyst, pricing", 2024,
     "Turns ten years of invoices into one page that a family can argue about.", "0148"),
]

P = dict
PROJECTS = [
    P(id="tollefsen", name="Tollefsen Castings", sector="metalworking", topic="pricing", place="Racine, WI", people=84, year=2023, pack="review",
      lead="adaeze-nwosu", photo="foundry-hall", alt="Wide foundry hall with rows of round molds in the floor and metal being poured at the far end",
      measure="Operating profit in four quarters", was="$754k", now="$1,431k", change="+90%",
      line="A 5% price rise that cost 4% of the tonnage",
      text=["Tollefsen pours gray iron for pump and valve makers. Scrap iron and power had gone up for two years. The price list had not, because the last rise, in 2018, had cost a customer the family still talks about.",
            "We sorted a year of orders by weight. Jobs under 100 lb earned a gross margin of 9%, jobs over a ton 41%. So the letter that went out in April 2023 did not ask the same of everybody: 15% more on the smallest jobs, nothing on the largest, 5% on average. Of 214 customers, nine left."]),
    P(id="marchetti", name="Marchetti & Daughters", sector="food", topic="succession", place="Cicero, IL", people=46, year=2022, pack="year",
      lead="joy-villanueva", photo="pasta", alt="Hands breaking an egg over a heap of flour, with fresh ravioli and a pasta machine on the table",
      measure="Decisions a month that wait for the founder", was="61", now="7", change="−89%",
      line="Three sisters, one chair, and a father who signed everything",
      text=["The three daughters ran the pasta plant. Their father signed for it: 61 decisions a month, from flour contracts to a new door for the cold store.",
            "We wrote all 61 on cards and moved them in five batches, purchasing first. In month nine the sisters voted on who would lead, by secret ballot, at their own request. The founder kept what he cared about most, the recipe for the egg dough, and now comes in on Tuesdays to make it."]),
    P(id="dunmore", name="Dunmore Fastener Supply", sector="wholesale", topic="operations", place="Green Bay, WI", people=62, year=2024, pack="year",
      lead="matteo-ferrante", photo="rack-hall", alt="White steel racks in a bright hall, cartons on the lower level, most of the upper level empty",
      measure="Value of stock on the shelves", was="$4.1M", now="$2.9M", change="−29%",
      line="Four thousand kinds of bolt that nobody had bought in two years",
      text=["Dunmore kept 14,200 items, and the sales team was proud of every one. Of those, 3,900 had not sold in two years. They filled a third of the building, and the family was about to rent another.",
            "We set one rule: an item that has not moved in 24 months needs a name beside it, a customer or a salesperson, or it goes. Most went. The share of orders shipped complete on the same day stayed at 97%, and the second building was never rented."]),
    P(id="birchline", name="Birchline Furniture", sector="wood", topic="succession", place="Holland, MI", people=112, year=2021, pack="year",
      lead="joy-villanueva", photo="work-table", alt="Plain wooden table on trestles with a round stool, in low window light",
      measure="Shares held by the next generation", was="0%", now="60%", change="+60 pts",
      line="Two cousins bought the company without emptying it",
      text=["The two owners, brothers-in-law, wanted to stop at 65. The cousins who would follow had salaries, not savings. An outside buyer had made an offer and planned to close the plant.",
            "Leila Haddad built the numbers the bank would ask for, and we built the calendar: 20% of the shares each year for three years, paid from profit, with a floor under the cash. The bank agreed at the second meeting. The last 40% is due to change hands once the loan is paid."]),
    P(id="pallister", name="Pallister Sheet Metal", sector="metalworking", topic="operations", place="Waukesha, WI", people=71, year=2022, pack="year",
      lead="anders-solheim", photo="machine-lever", alt="Two hands on the lever and the wheel of a machine tool, in green light",
      measure="Orders delivered on the day promised", was="68%", now="94%", change="+26 pts",
      line="The promise came from sales, the date from nowhere",
      text=["Pallister had good welders, new presses and a third of its orders late. We followed 40 late jobs backwards. In 31 of them, the date had been given to the customer before anyone had looked at the press schedule.",
            "Now sales sees the load on the two presses before promising anything, on one sheet that is printed each morning. It took a month to agree on the sheet and eight more to trust it."]),
    P(id="tran", name="Tran Packaging Supply", sector="wholesale", topic="pricing", place="St. Paul, MN", people=29, year=2024, pack="review",
      lead="adaeze-nwosu", photo=None, alt=None,
      measure="Gross margin", was="21.4%", now="25.2%", change="+3.8 pts",
      line="Every discount had a reason, and nobody had added them up",
      text=["On paper Tran sold at list price less 8%. In the bank account it was list price less 20%. Year-end rebates, free freight and late payment took the rest, each agreed by someone different.",
            "We put all four on one line per customer. The list prices stayed as they were. Freight became free above $600, and rebates now have to be earned with volume. Three weeks of awkward phone calls, no lost accounts."]),
    P(id="ostergaard", name="Ostergaard Cabinet Works", sector="wood", topic="operations", place="Sheboygan, WI", people=38, year=2023, pack="review",
      lead="matteo-ferrante", photo="oak-kitchen", alt="Fitted kitchen with oak drawers, white wall units and four wooden stools at the island",
      measure="Days from order to delivery", was="47", now="19", change="−60%",
      line="Six days of work, spread over seven weeks",
      text=["A kitchen took Ostergaard 47 days. We walked with one order from saw to truck and timed it: six days of work, 41 days of waiting, most of them in front of the paint booth.",
            "Nobody works faster now. The office releases one week of orders at a time instead of all of them, and the booth decides the pace. The floor is half empty, which made people nervous until the first month of invoices."]),
    P(id="kettle-hill", name="Kettle Hill Dairy", sector="food", topic="pricing", place="Eau Claire, WI", people=31, year=2022, pack="review",
      lead="kenji-arakawa", photo="cheese", alt="Three wheels of cheese with a brown rind, two of them cut open, in front of a stone wall",
      measure="Products sold below cost", was="14", now="2", change="−12",
      line="The best seller was losing eleven cents a tub",
      text=["Kettle Hill made 63 products and knew the cost of a gallon of milk. It did not know the cost of a small tub with a printed lid. Fourteen products lost money, and one of them was the best seller.",
            "Five were dropped and seven got a new price or a larger tub. The two that still lose money are the school milk and the county fair butter. The family keeps them on purpose and now knows what they cost: $9,300 a year."]),
    P(id="adeyemi", name="Adeyemi Tool & Die", sector="metalworking", topic="succession", place="Rockford, IL", people=57, year=2024, pack="year",
      lead="anders-solheim", photo="lathe", alt="Machinist in an orange jacket and safety glasses setting up a lathe in a bright workshop",
      measure="Customers who only call the owner", was="23", now="4", change="−83%",
      line="The company was one cell phone",
      text=["The owner knew every die by its number and every buyer by first name. Twenty-three customers called nobody else. A buyer had looked at the firm twice and walked away for that reason alone.",
            "Each customer got a second person, introduced in the customer’s own plant, not by email. The owner handed over the phone in month ten. It rang for a week. The firm is still in the family, and it could now be sold, which is a different feeling."]),
    P(id="corrigan", name="Corrigan Restaurant Supply", sector="wholesale", topic="succession", place="Des Moines, IA", people=44, year=2023, pack="year",
      lead="joy-villanueva", photo=None, alt=None,
      measure="Relatives paid without a job description", was="5", now="0", change="−5",
      line="Everybody knew, and nobody had said it aloud",
      text=["Five relatives were on the payroll without a role that anyone could describe. Two were good at things the company needed. The staff had opinions about the other three.",
            "We wrote down the jobs first and the names second. Two relatives applied and got real jobs at the usual pay. Two retired with a dinner and an agreed pension. One left, and now runs a cafe that buys from Corrigan at list price."]),
    P(id="sundar", name="Sundar Tea & Spice", sector="food", topic="operations", place="Milwaukee, WI", people=26, year=2024, pack="review",
      lead="matteo-ferrante", photo="tea-spoons", alt="Spoons filled with different dried teas and herbs on a gray stone surface",
      measure="Orders packed per person and hour", was="11", now="19", change="+73%",
      line="The shelves followed the alphabet, the orders did not",
      text=["Sundar stored 480 teas and spices from A to Z. It looked tidy, and a packer walked seven miles a day. Two thirds of all orders were made up of the same 60 items.",
            "Those 60 now stand within reach of the bench. The rest kept the alphabet. The move took one weekend, some tape and lunch for eleven people. Turmeric is still where it always was, because everybody insisted."]),
    P(id="halvorsen", name="Halvorsen Wire & Mesh", sector="metalworking", topic="operations", place="La Crosse, WI", people=90, year=2024, pack="review",
      lead="anders-solheim", photo=None, alt=None,
      measure="Scrap as a share of wire bought", was="8.6%", now="3.9%", change="−4.7 pts",
      line="The scrap bin had no owner until it had a scale",
      text=["Halvorsen knew its scrap to the ton, once a year, when the dealer’s invoice came. By then nobody could say which machine it came from.",
            "We put a scale under each bin and a sheet beside it. In the second week it was plain that two of eleven machines made half the scrap, both at the change of shift. New settings cards for those two did most of the rest."]),
]

# Quarter, operating profit in thousand dollars, tons poured (average of 2022 = 100)
TOLLEFSEN = [
    ("Q1", 2022, 231, 101), ("Q2", 2022, 214, 100), ("Q3", 2022, 196, 100), ("Q4", 2022, 176, 99),
    ("Q1", 2023, 168, 100), ("Q2", 2023, 205, 97), ("Q3", 2023, 311, 95), ("Q4", 2023, 342, 95),
    ("Q1", 2024, 349, 96), ("Q2", 2024, 364, 95), ("Q3", 2024, 358, 97), ("Q4", 2024, 360, 96),
]
assert sum(r[2] for r in TOLLEFSEN[1:5]) == 754 and sum(r[2] for r in TOLLEFSEN[8:]) == 1431

# Projects finished in each year
YEARS = [(2011, 2), (2012, 4), (2013, 5), (2014, 5), (2015, 6), (2016, 6), (2017, 7), (2018, 8), (2019, 9), (2020, 6), (2021, 8), (2022, 9), (2023, 10), (2024, 11), (2025, 12)]
TOTAL = sum(n for _, n in YEARS)
assert TOTAL == 108 and TOTAL - 12 == 96

FAQ = [
    ("fees", "Fees and contracts", [
        ("what-does-it-cost", "What does it cost?", ["The Review is $18,500 for six weeks and one subject. The Year is $5,400 a month for twelve months and covers all three. Both prices include travel within Wisconsin, Illinois, Minnesota, Iowa and Michigan."]),
        ("when-do-we-pay", "When do we pay?", ["For the Review, half at the start and half after the final meeting. For the Year, one invoice at the end of each month, due in 30 days."]),
        ("share-of-the-gain", "Do you work for a share of the gain?", ["No. We would start to like quick gains better than lasting ones, and you would start to wonder which advice is for you."]),
        ("can-we-stop", "Can we stop early?", ["The Year can be stopped by either side with 30 days’ notice, without a reason. It has happened six times since 2011. A Review is short enough that nobody has asked."]),
    ]),
    ("pricing", "Pricing", [
        ("lose-customers", "Will we lose customers if we raise prices?", ["Probably a few. What matters is how many you can afford to lose. With a gross margin of 28% and a rise of 5%, the profit is the same until 15.2% of the volume has gone. The <a href=\"index.html#pricing-check\">pricing check</a> does the sum for your own figures."]),
        ("who-tells-customers", "Who tells our customers?", ["You do. We write the letter with you and prepare your sales team for the calls, but it goes out under your name."]),
        ("what-data", "What data do you need?", ["Twelve months of invoices with item, customer, quantity and price, in any format your software can export. Most clients need about two hours to pull it."]),
    ]),
    ("operations", "Operations", [
        ("stop-the-floor", "Do you stop production to study it?", ["No. We follow real orders through the plant on normal days. The people doing the work are asked first, on their shift, and that includes the night shift."]),
        ("new-software", "Will you tell us to buy new software?", ["Rarely. In nine out of ten projects a printed sheet solved it. If you do need software, we help you write down what it must do, and we take no commission from anyone."]),
        ("cut-jobs", "Is this about cutting jobs?", ["No. We decline projects whose aim is fewer people. When a floor runs better, our clients have mostly used the time to take on more work."]),
    ]),
    ("succession", "Succession", [
        ("when-to-start", "When should we start?", ["Five years before the date you have in mind, if you can choose. A handover of decisions takes about a year. A handover of shares that is paid from profit takes three to five."]),
        ("no-successor", "What if none of the children want it?", ["Then it is good to know now. We have helped families sell to their managers and to a competitor they respected. The first step is the same: a company that runs without its owner."]),
        ("lawyer-or-tax", "Do you replace our lawyer or tax adviser?", ["No. We bring order to the question, then sit at the table with the lawyer and the accountant you already trust. We do not give legal or tax advice."]),
        ("family-argument", "We argue. Can you still help?", ["Yes. Joy Villanueva is a trained mediator and speaks with each person alone first. If a meeting is not going to help, Joy says so and calls it off."]),
    ]),
]

NOTES = [
    ("2026-09-22", "September 22, 2026", "The second name on every account", "Anders Solheim", "Succession", [
        "Ask your ten largest customers who they would call if you were on a boat for a month. If most of them say they would wait, you do not have a company yet. You have a very good job.",
        "The repair is dull and works. Pick a second person for each account. Drive there together. Let the second person answer the next question, even if you know the answer and they need a day. After three visits, take your cell number off your card."]),
    ("2026-07-14", "July 14, 2026", "Write the price letter before you agree on the price", "Adaeze Nwosu", "Pricing", [
        "A price letter has to say what goes up, by how much, from when and why, in fewer than 200 words. If you cannot write it, the decision is not finished.",
        "We draft it in the first week of a Review, with blanks where the numbers go. It is surprising how often the argument in the room is about the second sentence and not about the percentage."]),
    ("2026-05-05", "May 5, 2026", "Count the days, not the hours", "Matteo Ferrante", "Operations", [
        "Most shops measure how long a job takes in hours. Your customer waits in days. Take one finished order and write down each day it spent in the building, then mark the days on which somebody touched it.",
        "In the last five workshops where we did this, between one day in five and one in nine was marked. The rest was waiting. No machine you can buy shortens a day on which nobody touched the job."]),
    ("2026-03-24", "March 24, 2026", "Pay the family like everybody else", "Joy Villanueva", "Succession", [
        "A relative who earns too little is owed something, and everyone at dinner feels it. A relative who earns too much is a rumor on the shop floor. Look up what the job pays elsewhere, and pay that.",
        "What is left over for being an owner is called a dividend. It has its own date and its own form, and the two should never meet on one payslip."]),
    ("2026-02-10", "February 10, 2026", "What your bank reads first", "Leila Haddad", "Succession", [
        "I spent nine years on the other side of that table. The first page we read was the cash forecast, then the list of the five largest customers, then the owner’s age.",
        "If the owner is past 60 and the file says nothing about who comes next, the question is already in the room. One page with names and years answers it better than any promise."]),
    ("2026-01-13", "January 13, 2026", "An hour with a scale", "Kenji Arakawa", "Operations", [
        "Put a scale under the scrap bin and write the weight on a card at the end of each shift. Do nothing else for two weeks. Do not hold a meeting.",
        "At Halvorsen the figures began to fall in week two, before anyone had changed a setting. People like to know the score."]),
]

ROLES = [
    ("consultant", "Consultant, operations", "Full time, 40 hours", "$88,000 to $104,000", [
        "You spend three days a week in clients’ plants, follow orders through the floor and find out where they wait.",
        "You run the Monday meeting at two or three clients and leave behind something they can keep up without you.",
        "You write one page at the end of each month that an owner reads to the end."],
     ["Five years or more in a plant or warehouse, at least two of them planning or leading a shift",
      "You explain a chart to a welder and to a banker, and both nod",
      "Driver’s license, and willingness to be away one or two nights a week",
      "Spanish is a help, a degree is not required"]),
    ("analyst", "Analyst, pricing", "Full time or 32 hours", "$64,000 to $74,000", [
        "You turn years of invoices into a picture of who pays what, and why.",
        "You check every figure that leaves the office. If it is wrong on page one, nobody reads page two.",
        "You join client meetings from the first month, first to listen and by the third to present."],
     ["You are at ease with large tables, in SQL, Python or very good spreadsheets",
      "You notice when a number cannot be true",
      "Some time in sales, purchasing or a shop is worth more to us than a degree in statistics",
      "First job? Fine, if you can show us something you have worked out"]),
]

# ------------------------------------------------------------------ lookups

HERE = Path(__file__).parent
BY = {p["id"]: p for p in PROJECTS}
SEC, TOP = dict(SECTORS), dict(TOPICS)
WHO = {t[0]: t for t in TEAM}

# ------------------------------------------------------------------ page numbers

NUM = 1            # the cover is page 1, the first spread is 2 and 3
START = {}         # anchor -> page number, filled in the first run


def mark(key):
    START[key] = NUM + 1


def two_numbers():
    global NUM
    a = NUM + 1
    NUM += 2
    return a, a + 1


def spread(left, right, name, key=None, lc="", rc="", sid="", cls=""):
    """Two pages side by side. lc / rc: extra classes (papers) of the two pages."""
    if key:
        mark(key)
    a, b = two_numbers()
    i = f' id="{sid}"' if sid else ""
    lf = "" if "pg-photo" in lc else f'<p class="folio folio-l mb-0"><span><b class="fn-l">{a}</b>Verso</span></p>'
    rf = "" if "pg-photo" in rc else f'<p class="folio folio-r mb-0"><span>{name}<b class="fn-r">{b}</b></span></p>'
    if "pg-photo" in rc:
        lc += " pg-only"
    return f"""<section class="spread {cls}"{i}>
<div class="pg pg-l {lc}">
{left}
{lf}
</div>
<div class="pg pg-r {rc}">
{right}
{rf}
</div>
</section>
"""


def folio(name):
    a, b = two_numbers()
    return f'<p class="folio mb-0"><span><b class="fn-l">{a}</b>Verso</span><span>{name}<b class="fn-r">{b}</b></span></p>'


def wide(body, name, key=None, cls="", sid="", tag="section"):
    if key:
        mark(key)
    i = f' id="{sid}"' if sid else ""
    return f"""<{tag} class="wide {cls}"{i}>
{body}
{folio(name)}
</{tag}>
"""


# ------------------------------------------------------------------ small parts

ARROW = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.75" aria-hidden="true"><path d="M1 8h13M9 3l5 5-5 5"/></svg>'
PLUS = '<svg class="plus" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M2 8h12"/><path class="v" d="M8 2v12"/></svg>'


def shift(p):
    return f'<span class="shift"><span class="was">{p["was"]}</span>{ARROW}<span class="visually-hidden">to</span><span>{p["now"]}</span></span>'


SIZES = {"foundry-hall": (2000, 1200), "meeting-room": (1800, 1100), "table-notes": (1600, 1200), "anders-solheim": (1200, 1600)}


def pic(name, alt, sizes="100vw", eager=False, cls=""):
    w, h = SIZES.get(name, (800, 1000) if name in WHO else (1600, 1067))
    src = f"img/{name}-800.avif 800w, img/{name}.avif {w}w" if w > 1000 else f"img/{name}.avif"
    sz = f' sizes="{sizes}"' if w > 1000 else ""
    load = ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f"""<picture{c}>
<source type="image/avif" srcset="{src}"{sz}>
<img src="img/{name}.jpg" alt="{escape(alt)}" width="{w}" height="{h}"{load}>
</picture>"""


def table(head, rows, caption, right=(), foot=None):
    th = "".join(f'<th scope="col"{" class=" + chr(34) + "r" + chr(34) if i in right else ""}>{h}</th>' for i, h in enumerate(head))

    def tr(r, cls=""):
        cells = "".join(
            f'<th scope="row">{c}</th>' if i == 0 else f'<td{" class=" + chr(34) + "r" + chr(34) if i in right else ""}>{c}</td>' for i, c in enumerate(r))
        return f"<tr{cls}>{cells}</tr>"
    body = "\n".join(tr(r) for r in rows)
    if foot:
        body += "\n" + tr(foot, ' class="sum"')
    return f"""<div class="scroll">
<table class="data">
<caption>{caption}</caption>
<thead>
<tr>{th}</tr>
</thead>
<tbody>
{body}
</tbody>
</table>
</div>"""


def as_table(inner, label="The figures as a table"):
    return f"""<details class="asTable">
<summary>{label}</summary>
{inner}
</details>"""


# ------------------------------------------------------------------ the large chart

def tollefsen_svg(w, h, narrow):
    """Quarterly profit as columns, tons poured below on its own zero-based scale."""
    big = 24 if narrow else 38
    L, R = 34, w
    top, base = (96, h - 142) if narrow else (104, h - 150)
    step = (R - L) / 12
    bw = step - (4 if narrow else 8)
    y = lambda v: base - v / 400 * (base - top)
    o = [f'<svg class="chart {"c-narrow" if narrow else "c-wide"}" viewBox="0 0 {w} {h}" preserveAspectRatio="xMinYMin" role="img" aria-label="Columns of operating profit by quarter. In the four quarters before the price letter of April 2023 the profit was 754 thousand dollars, in 2024 it was 1,431 thousand. The tons poured fell by about 4 percent.">']
    for v in (0, 100, 200, 300, 400):
        o.append(f'<path class="{"base" if v == 0 else "grid"}" d="M{L} {y(v):.1f}H{R}"/>')
        o.append(f'<text x="0" y="{y(v) + 4:.1f}">{v}</text>')
    x = lambda i: L + step * i + (step - bw) / 2
    for i, (q, yr, v, t) in enumerate(TOLLEFSEN):
        c = "f-mark" if i >= 5 else "f-ctx"
        o.append(f'<g data-tip="${v},000|{q} {yr}, operating profit"><rect class="cbar {c}" style="--i:{i}" x="{x(i):.1f}" y="{y(v):.1f}" width="{bw:.1f}" height="{base - y(v):.1f}"/><rect class="hit" x="{L + step * i:.1f}" y="{top}" width="{step:.1f}" height="{base - top}"/></g>')
        o.append(f'<text x="{x(i) + bw / 2:.1f}" y="{base + 18}" text-anchor="middle">{q if not narrow else q[1]}</text>')
    for k, yr in enumerate((2022, 2023, 2024)):
        o.append(f'<text class="tx-ink" x="{x(k * 4):.1f}" y="{base + 37}">{yr}</text>')
    # The letter
    ex = L + step * 5
    o.append(f'<path class="s-mark" stroke-width="1.5" d="M{ex:.1f} 4V{base}"/>')
    lines = ["April 2023: a letter to", "214 customers, prices", "up 5% on average"]
    for n, s in enumerate(lines):
        o.append(f'<text class="tx-ink" x="{ex - 10:.1f}" y="{16 + n * 17}" text-anchor="end">{s}</text>')
    # The two sums, with a rule over the quarters they add up
    yb, ya = y(231) - 16, y(364) - 16
    o.append(f'<path class="s-ink" d="M{x(1):.1f} {yb:.1f}H{x(4) + bw:.1f}"/><path class="s-ink" d="M{x(8):.1f} {ya:.1f}H{x(11) + bw:.1f}"/>')
    o.append(f'<text class="tx-big" x="{x(1) - 1:.1f}" y="{yb - 12:.1f}">$754,000</text>')
    o.append(f'<text x="{x(1):.1f}" y="{yb - 12 - big:.1f}">{"the year before" if narrow else "in the four quarters before"}</text>')
    o.append(f'<text class="tx-big" x="{R - (step - bw) / 2:.1f}" y="{ya - (30 if narrow else 12):.1f}" text-anchor="end">$1,431,000</text>')
    o.append(f'<text x="{R - (step - bw) / 2:.1f}" y="{ya - 10:.1f}" text-anchor="end">in 2024</text>' if narrow else f'<text x="{R - (step - bw) / 2:.1f}" y="{ya - 12 - big:.1f}" text-anchor="end">in 2024</text>')
    # Tons, scale from zero so the small drop looks small
    t0, th = h - 6, 44
    ty = lambda v: t0 - v / 100 * th
    pts = " ".join(f"{L + step * (i + .5):.1f},{ty(r[3]):.1f}" for i, r in enumerate(TOLLEFSEN))
    o.append(f'<text class="tx-ink" x="{x(0):.1f}" y="{t0 - th - 14}">Tons poured{", average of 2022 = 100" if not narrow else " (2022 = 100)"}</text>')
    o.append(f'<path class="base" d="M{L} {t0}H{R}"/><text x="0" y="{t0 + 4}">0</text>')
    o.append(f'<polygon class="wash" points="{L + step * .5:.1f},{t0} {pts} {L + step * 11.5:.1f},{t0}"/><polyline class="s-ctx" points="{pts}"/>')
    o.append(f'<text class="tx-ink" x="{R - 2}" y="{ty(96) - 9:.1f}" text-anchor="end">96</text>')
    o.append("</svg>")
    return "\n".join(o)


def tollefsen_figure(title):
    rows = [(f"{q} {y}", f"${v},000", t) for q, y, v, t in TOLLEFSEN]
    t = table(["Quarter", "Operating profit", "Tons poured"], rows, "Tollefsen Castings. Tons: average of 2022 = 100. Price letter in April 2023.", right=(1, 2))
    return f"""<figure class="fig">
<figcaption>
<p class="fg-title">{title}</p>
<p class="fg-sub">Tollefsen Castings, Racine. Operating profit by quarter, in thousand dollars</p>
</figcaption>
{tollefsen_svg(640, 476, False)}
{tollefsen_svg(350, 450, True)}
{as_table(t)}
</figure>"""


# ------------------------------------------------------------------ figures for the three subjects

def fig_pocket():
    steps = [("List price", 100, 0, 100, "s", "100.00"), ("Order discount", 8, 92, 8, "", "−8.00"), ("Year-end rebate", 4.5, 87.5, 4.5, "", "−4.50"),
             ("Freight we paid", 5.5, 82, 5.5, "", "−5.50"), ("Late payment", 2, 80, 2, "", "−2.00"), ("What arrived", 80, 0, 80, "m", "80.00")]
    rows = "\n".join(f'<tr{" class=" + chr(34) + "total" + chr(34) if n == "What arrived" else ""}><th scope="row">{n}</th><td><span class="bar {c}" style="--a:{a};--w:{w}"></span></td><td class="v">{v}</td></tr>' for n, _, a, w, c, v in steps)
    return f"""<figure>
<figcaption>
<p class="fg-title">What was left of a $100 list price</p>
<p class="fg-sub">Tran Packaging Supply, average of 2023, in dollars</p>
</figcaption>
<table class="bars">
<thead class="visually-hidden">
<tr><th scope="col">Step</th><th scope="col">Bar</th><th scope="col">Dollars</th></tr>
</thead>
<tbody>
{rows}
</tbody>
</table>
<p class="cap">Four discounts, agreed by four people. A year after the review, $84.10 arrived.</p>
</figure>"""


def fig_days():
    def row(label, total, touched):
        cells = "".join('<i class="m"></i>' if i in touched else "<i></i>" for i in range(total))
        return f"""<div class="sq-row">
<p><b>{label}</b></p>
<div class="squares" aria-hidden="true">{cells}</div>
</div>"""
    return f"""<figure>
<figcaption>
<p class="fg-title">One kitchen, one square for each day in the building</p>
<p class="fg-sub">Ostergaard Cabinet Works, 2023 and a year later</p>
</figcaption>
{row("Before: 47 days, 6 of them with work", 47, {1, 9, 10, 24, 38, 45})}
{row("After: 19 days, 6 of them with work", 19, {1, 4, 5, 10, 14, 17})}
<p class="keys"><span><span class="key m"></span>Somebody worked on it</span><span><span class="key s"></span>It waited</span></p>
</figure>"""


def fig_relay():
    rows = [("Purchasing", 2), ("Hiring", 4), ("Prices", 6), ("Bank and credit", 8), ("Large machines", 10), ("Egg dough recipe", 12)]
    out = []
    for n, m in rows:
        run = f'<i style="--n:{m}"></i>' + (f'<i class="m" style="--n:{12 - m}"></i>' if m < 12 else "")
        out.append(f'<tr><th scope="row">{n}</th><td><span class="run" aria-hidden="true">{run}</span></td><td class="v">{"Month " + str(m + 1) if m < 12 else "Stays"}</td></tr>')
    rows = "\n".join(out)
    return f"""<figure>
<figcaption>
<p class="fg-title">Who decides, month by month</p>
<p class="fg-sub">Marchetti &amp; Daughters, the year of the handover</p>
</figcaption>
<table class="bars relay">
<thead class="visually-hidden">
<tr><th scope="col">Decision</th><th scope="col">Twelve months</th><th scope="col">Daughters decide from</th></tr>
</thead>
<tbody>
{rows}
</tbody>
</table>
<p class="keys"><span><span class="key s"></span>The founder decides</span><span><span class="key m"></span>The daughters decide</span></p>
</figure>"""


# ------------------------------------------------------------------ frame

FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpath fill='%230f3a2c' d='M0 0h32v32H0z'/%3E%3Cpath fill='%23f2a62c' d='M19 7h7v19h-7z'/%3E%3Cpath fill='%23f3f4ee' d='M6 17h7v9H6z'/%3E%3C/svg%3E"

NAV = [("projects-gallery.html", "Work"), ("index.html#services", "Services"), ("firm.html", "Firm"), ("notes.html", "Notes"), ("contact.html", "Contact")]
SECTION_OF = {"projects.html": "Work", "projects-gallery.html": "Work", "projects-table.html": "Work", "project.html": "Work", "clients.html": "Work",
              "firm.html": "Firm", "partner.html": "Firm", "jobs.html": "Firm", "notes.html": "Notes", "note.html": "Notes", "contact.html": "Contact"}

TOC = [("index.html", "Opening", "index"), ("index.html#capabilities", "Pricing, operations, succession", "subjects"), ("index.html#pricing-check", "Pricing check", "check"),
       ("index.html#services", "Two packages and their prices", "packages"), ("projects.html", "Twelve projects, to read", "projects"),
       ("projects-gallery.html", "Twelve projects, to look at", "projects-gallery"), ("projects-table.html", "Twelve projects, to compare", "projects-table"),
       ("project.html", "One full case: Tollefsen Castings", "project"), ("clients.html", "Clients", "clients"), ("firm.html", "The firm", "firm"),
       ("partner.html", "Anders Solheim", "partner"), ("notes.html", "Notes", "notes"), ("note.html", "How much volume can a price rise cost?", "note"),
       ("faq.html", "Questions", "faq"), ("jobs.html", "Jobs", "jobs"), ("contact.html", "Contact", "contact"), ("style.html", "Style page", "style")]


def toc_list(current):
    rows = []
    for href, label, key in TOC:
        cur = ' aria-current="page"' if href == current else ""
        rows.append(f'<li><a href="{href}"{cur}><span>{label}</span><span><span class="visually-hidden">page </span>{START.get(key, 0)}</span></a></li>')
    return '<ul class="toc-list">\n' + "\n".join(rows) + "\n</ul>"


def page(file, title, desc, running, body, preload=""):
    nav = "\n".join(f'<li><a href="{h}"{" aria-current=" + chr(34) + "true" + chr(34) if SECTION_OF.get(file) == l else ""}>{l}</a></li>' for h, l in NAV)
    pre = f'\n<link rel="preload" as="image" type="image/avif" href="img/{preload}.avif" media="(min-width: 1000px)">' if preload else ""
    hours = "<br>".join(f"{d}, {t}" for d, t in FIRM["hours"])
    html = f"""<!doctype html>
<html lang="en" data-bs-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#f3f4ee" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0b1613" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{FAVICON}">
<link rel="preload" as="font" type="font/woff2" href="assets/fonts/newsreader-latin-opsz-normal.woff2" crossorigin>{pre}
<!-- Bootstrap 6, bundled in assets/vendor/bootstrap6. The import map tells the scripts where to find it. -->
<link rel="stylesheet" href="assets/vendor/bootstrap6/css/bootstrap.min.css">
<script type="importmap">{{"imports": {{"bootstrap": "./assets/vendor/bootstrap6/js/bootstrap.bundle.min.js"}}}}</script>
<link rel="stylesheet" href="assets/css/base.css">
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
<a class="skip visually-hidden-focusable btn-solid theme-primary" href="#main">Skip to main content</a>

<header class="site-header" id="top">
<div class="hd-l">
<a class="wordmark" href="index.html" aria-label="Verso, home">Verso</a>
<span class="running">{running}</span>
<a class="hd-tel" href="tel:{FIRM['tel']}">{FIRM['phone']}</a>
</div>
<div class="hd-r on-green">
<nav aria-label="Main">
<ul class="hd-nav">
{nav}
</ul>
</nav>
<div class="hd-tools">
<button class="hd-btn" type="button" data-bs-toggle="drawer" data-bs-target="#contents" aria-controls="contents">
<svg width="18" height="18" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M1 4h16M1 9h16M1 14h10"/></svg>
Contents
</button>
<button class="hd-btn" type="button" id="themeToggle" aria-label="Dark mode">
<svg class="theme-icon-light" width="18" height="18" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" aria-hidden="true"><circle cx="8" cy="8" r="3.25"/><path d="M8 1v1.5M8 13.5V15M15 8h-1.5M2.5 8H1m11.95-4.95-1.06 1.06M4.11 11.89l-1.06 1.06m0-9.9 1.06 1.06m7.78 7.78 1.06 1.06"/></svg>
<svg class="theme-icon-dark" width="18" height="18" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round" aria-hidden="true"><path d="M13.5 9.6A5.9 5.9 0 0 1 6.4 2.5a5.9 5.9 0 1 0 7.1 7.1Z"/></svg>
</button>
</div>
</div>
</header>

<dialog class="drawer drawer-end toc on-green" tabindex="-1" id="contents" aria-labelledby="contentsLabel">
<div class="drawer-header">
<h2 class="drawer-title" id="contentsLabel">Contents</h2>
<button type="button" class="hd-btn" data-bs-dismiss="drawer" aria-label="Close contents">
<svg width="20" height="20" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" aria-hidden="true"><path d="m3 3 10 10M13 3 3 13"/></svg>
</button>
</div>
<div class="drawer-body">
<nav aria-label="Contents">
{toc_list(file)}
</nav>
</div>
</dialog>

<main id="main" tabindex="-1">
{body}
</main>

<footer class="site-footer on-green">
<div class="ft-top">
<div>
<p class="t3 mb-0" style="max-width: 20em">Tell us about the firm in five lines. A partner answers within two working days.</p>
<p class="mb-0 mt-8"><a class="btn-solid theme-primary btn-lg-p" href="contact.html">Write to us</a></p>
</div>
<div class="ft-cols">
<address class="ft-addr mb-0">
<b>Verso</b><br>
{FIRM['street']}<br>
{FIRM['city']}<br>
<a href="tel:{FIRM['tel']}">{FIRM['phone']}</a><br>
<a href="mailto:{FIRM['email']}">{FIRM['email']}</a><br>
{hours}
</address>
<ul>
<li><a href="projects-gallery.html">Work</a></li>
<li><a href="index.html#services">Packages and prices</a></li>
<li><a href="index.html#pricing-check">Pricing check</a></li>
<li><a href="clients.html">Clients</a></li>
<li><a href="faq.html">Questions</a></li>
<li><a href="jobs.html">Jobs</a></li>
</ul>
</div>
</div>
<p class="big-mark" aria-hidden="true">Verso</p>
<div class="ft-end">
<p>© <span data-year>2026</span> Verso. The firm, its clients and all figures are invented for this template.</p>
<p>{running}</p>
</div>
</footer>

<script type="module" src="assets/js/main.js"></script>
</body>
</html>
"""
    (HERE / file).write_text(indent(notes(html)), encoding="utf-8")


VOID = {"area", "base", "br", "col", "hr", "img", "input", "link", "meta", "source", "path", "circle", "rect"}


def notes(html):
    """Puts a comment before each section, named after its heading."""
    html = html.replace('</div><div class="filters"', '</div>\n<div class="filters"')
    lines, out = html.split("\n"), []
    plain = lambda t: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()
    for i, line in enumerate(lines):
        s, name = line.strip(), None
        if s.startswith("<header class=\"site-header"):
            name = "Header"
        elif s.startswith("<footer class=\"site-footer"):
            name = "Footer"
        elif s.startswith("<dialog"):
            name = "Contents: opens from the header, the main menu on phones"
        elif s.startswith('<div class="filters"'):
            name = "Filters: shared by the three project lists"
        elif s.startswith(("<section", '<article class="story')) or re.match(r'<div class="opener', s):
            rest = "\n".join(lines[i:i + 400])
            h = re.search(r"<h[12][^>]*>(.*?)</h[12]>", rest, re.S)
            nxt = re.search(r"\n\s*<(?:section|article class=\"story)", rest)
            lab = re.search(r'aria-label="([^"]+)"', s)
            name = lab[1] if lab else plain(h[1]) if h and not (nxt and nxt.start() < h.start()) else "Quotation" if "<blockquote" in rest[:nxt.start() if nxt else None] else "Photograph"
        if name:
            if out and out[-1].strip():
                out.append("")
            out.append(f"<!-- {name} -->")
        out.append(line)
    return "\n".join(out)


def indent(html):
    """Indents by nesting. Relies on one block element per line in the text above."""
    out, depth = [], 0
    for line in html.split("\n"):
        s = line.strip()
        if not s:
            if out and out[-1]:
                out.append("")
            continue
        tags = re.findall(r"<(/?)([a-zA-Z][a-zA-Z0-9]*)\b[^>]*?(/?)>", re.sub(r'"[^"]*"', '""', s))
        delta, low = 0, 0
        for close, name, selfc in tags:
            if name.lower() in VOID or selfc or name.lower() == "html":
                continue
            delta += -1 if close else 1
            low = min(low, delta)
        out.append("  " * max(depth + low, 0) + s)
        depth += delta
    return "\n".join(out).rstrip() + "\n"


# ------------------------------------------------------------------ home

def p_index():
    out = [spread(
        """<h1 class="t1">We help family firms raise a price, clear the shop floor and hand over the keys.</h1>
<p class="lead-p">Verso works with family-owned manufacturers and wholesalers of 25 to 120 people, from Milwaukee, since 2011.</p>
<div class="acts">
<a class="btn-solid theme-primary btn-lg-p" href="contact.html">Book a first conversation</a>
<a class="go" href="#pricing-check">Check a price rise</a>
</div>""",
        tollefsen_figure("One letter raised prices by 5%. The foundry lost 4% of its tonnage and earned $677,000 more a year."),
        "One client, one price letter", "index", rc="on-green", cls="opening")]

    out.append(spread(
        pic("table-notes", "Four people at a long wooden table in the sun, writing notes, a notebook lying open", "(min-width: 1000px) 50vw, 100vw"),
        """<h2 class="t2">To the owner</h2>
<div class="stack mt-10">
<p class="lead-p">You probably know what should be done. The price list is four years old. The hall is full, and the orders are late. One of the children is ready, or none of them is.</p>
<p class="prose-p">What is hard is doing it from the inside, with a brother-in-law in sales and forty people watching. That is the work we do. We come in for six weeks or for a year, we put the figures on the table, and we stay until the uncomfortable part is over.</p>
<p class="prose-p">We are six people, and we have all worked in firms like yours. We take on about twelve projects a year. Everything we have measured is printed in this report, and so is what did not hold.</p>
</div>
<div class="sign">
<p><b>Anders Solheim</b>Founding partner</p>
<p><b>Adaeze Nwosu</b>Partner</p>
</div>
<p class="mb-0 mt-4"><a class="go" href="firm.html">About the firm</a></p>""",
        "To the owner", lc="pg-photo", sid="experiance"))

    def subject(h, text, fig, link):
        return f"""<div class="subject">
<div>
<h3 class="t2">{h}</h3>
<p class="prose-p">{text}</p>
<p class="mb-0 mt-3"><a class="go" href="{link}">Projects in {h.lower()}</a></p>
</div>
{fig}
</div>"""
    out.append(wide(f"""<h2 class="visually-hidden">What we do</h2>
<div id="skills">
{subject("Pricing", "Most family firms do not have a price problem. They have a discount problem that nobody has added up. We follow the money from the list to the bank account, decide with you what to ask of whom, and write the letter.", fig_pocket(), "projects.html?topic=pricing")}
{subject("Operations", "Your customer waits in days, so we count days. We walk with real orders from the first cut to the truck, find out where they stand still, and change the rule that keeps them there. It is rarely a machine.", fig_days(), "projects.html?topic=operations")}
{subject("Succession", "A company changes hands twice: first the decisions, then the shares. We start with the decisions, move them in small batches with dates, and leave the lawyers a family that has already agreed.", fig_relay(), "projects.html?topic=succession")}
</div>""", "What we do", "subjects", sid="capabilities"))

    out.append(p_check())

    mark("work")
    out.append(f"""<section id="work">
<figure class="bleed">
{pic("foundry-hall", BY["tollefsen"]["alt"])}
<figcaption class="cap">A foundry hall during pouring. At Tollefsen Castings, a letter of 132 words changed more than the last furnace did. <a href="project.html">Read the full case</a></figcaption>
</figure>
<div class="wide flat">
<h2 class="t2" style="max-width: 13em">What changed, measured one year after we left</h2>
{ledger(["marchetti", "ostergaard", "pallister", "dunmore", "tran"])}
<p class="mb-0 mt-4"><a class="go" href="projects-gallery.html">All twelve projects</a></p>
{folio("Work")}
</div>
</section>
""")

    def pack(k, rows, btn, solid):
        p = PACKAGES[k]
        dl = "\n".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in rows)
        return f"""<h3 class="t3">{p['name']}</h3>
<p class="num price mb-0">{p['price']}</p>
<p class="price-sub">{p['sub']}</p>
<dl class="terms">
{dl}
</dl>
<a class="{'btn-solid theme-primary' if solid else 'btn-outline theme-secondary'} btn-lg-p" href="contact.html?about={k}">{btn}</a>"""
    out.append(spread(
        f"""<div class="pack-head">
<h2 class="t2">Two ways to work with us, two prices</h2>
</div>
{pack("review", [("Subject", "One of the three: pricing, operations or succession"), ("On site", "Six days, with two of us"), ("You get", "The figures on one page, a decision, and the letter, sheet or calendar that puts it to work"), ("Afterwards", "We come back once, a year later, and measure"), ("Payment", "Half at the start, half after the final meeting"), ("Travel", "Included in WI, IL, MN, IA and MI")], "Ask about a Review", False)}""",
        f"""<div class="pack-head">
<p class="lead-p">Not sure which? Start with a Review. If you then want the Year within three months, we take half of the Review off its price.</p>
</div>
{pack("year", [("Subject", "All three, in the order your firm needs them"), ("On site", "Two days a month with a partner, more in the first three"), ("You get", "What a Review gives, plus somebody in the room while it is being done"), ("Afterwards", "We come back once, a year later, and measure"), ("Payment", "Monthly. Either side can stop with 30 days’ notice"), ("Travel", "Included in WI, IL, MN, IA and MI")], "Ask about a Year", True)}""",
        "Packages and prices", "packages", rc="on-green", cls="pack", sid="services"))

    out.append(f"""<section class="on-amber">
{wide('''<figure>
<blockquote class="quote">
<p>“They did not tell us anything about our family that we did not know. They told us on which day we would deal with it.”</p>
<footer>Rosa Marchetti, Marchetti &amp; Daughters, Cicero. <a href="projects.html#marchetti">Read the project</a></footer>
</blockquote>
</figure>''', "A client", tag="div")}
</section>
""")
    page("index.html", "Verso | Pricing, operations and succession for family firms",
         "Verso helps family-owned manufacturers and wholesalers in the Midwest with pricing, operations and succession. Two packages with fixed prices.",
         "Review of the work since 2011", "\n".join(out))


def ledger(ids):
    rows = []
    for i in ids:
        p = BY[i]
        href = "project.html" if i == "tollefsen" else f"projects.html#{i}"
        rows.append(f'<li><a href="{href}"><span><span class="t3">{p["name"].replace("&", "&amp;")}</span><br><span class="what">{TOP[p["topic"]]}, {p["place"]}</span></span><span>{p["measure"]}</span><span class="val">{shift(p)}</span></a></li>')
    return '<ul class="ledger">\n' + "\n".join(rows) + "\n</ul>"


def p_check():
    def q(i, label, unit_before, unit_after, val, hint, err, rng=None, money=False):
        r = f'\n<input type="range" min="{rng[0]}" max="{rng[1]}" step="{rng[2]}" value="{val}" data-for="{i}" aria-label="{label}, slider">' if rng else ""
        return f"""<div class="q-row">
<label for="{i}">{label}</label>
<span class="unit">{unit_before}<input class="form-control{' w-money' if money else ''}" id="{i}" name="{i}" type="text" inputmode="{'numeric' if money else 'decimal'}" autocomplete="off" value="{val}" aria-describedby="{i}-hint {i}-err">{unit_after}</span>{r}
<p class="form-text" id="{i}-hint">{hint}</p>
<p class="invalid-feedback" id="{i}-err" hidden>{err}</p>
</div>"""
    left = f"""<h2 class="t2">How much volume can a price rise cost you?</h2>
<p class="lead-p mt-8">Four figures from your last annual accounts are enough. The example is Tollefsen Castings in 2023.</p>
<form class="check-form" id="priceForm" novalidate>
{q("turnover", "Turnover a year", "$", "", "18,400,000", "Sales without tax. You can type 18.4m.", "Enter a turnover between 1 and 1,000,000,000, for example 2,500,000.", money=True)}
{q("margin", "Gross margin", "", "%", "28", "Sales less material, purchased goods and other costs that move with volume, as a share of sales.", "Enter a margin between 1 and 95.")}
{q("price", "Price change", "", "%", "5", "Use a minus for a price cut.", "Enter a change between −30 and 30.", (-15, 20, 0.5))}
{q("loss", "Volume you expect to lose", "", "%", "4", "Use a minus if you expect to gain volume.", "Enter a figure between −100 and 90.", (-30, 50, 0.5))}
<div class="acts mt-0">
<button class="btn-outline theme-secondary" type="reset">Back to the example</button>
<a class="go" id="priceSend" href="contact.html?about=review">Send us these figures</a>
</div>
</form>"""
    right = f"""<div class="answers" id="priceOut">
<div>
<p class="mb-0" id="gainLabel">Profit goes up by</p>
<div class="answer mt-2"><output class="num" id="gain" for="turnover margin price loss">$677,100</output></div>
<p class="mb-0 mt-3">a year, if everything else stays the same.</p>
</div>
<figure class="fig">
<figcaption>
<p class="fg-title" id="beText">At a price rise of 5%, you can lose 15.2% of your volume before you are worse off.</p>
<p class="fg-sub">Change in gross profit for each share of volume lost</p>
</figcaption>
<div id="priceChart"></div>
<noscript><p class="cap">The chart and the sums need JavaScript.</p></noscript>
<details class="asTable">
<summary>The line as a table</summary>
<div class="scroll" id="priceTable"></div>
</details>
</figure>
<div>
<h3 class="t4">The sum behind it</h3>
<ol class="formula" id="formula" aria-label="Formula with your figures">
<li><span>Gross profit today</span><b>$5,152,000</b><span>Turnover × margin</span></li>
<li><span>Gross profit afterwards</span><b>$5,829,100</b><span>Turnover × (margin + price change) × (1 − volume lost)</span></li>
<li><span>Break-even volume loss</span><b>15.2%</b><span>Price change ÷ (margin + price change)</span></li>
</ol>
<p class="note mt-3">Fixed costs are left out because they do not move with a price. If lost volume lets you save a shift or a truck, the result is better than shown.</p>
</div>
</div>
<p class="visually-hidden" role="status" id="priceSay"></p>"""
    return spread(left, right, "Pricing check", "check", lc="on-tint", rc="on-green", sid="pricing-check", cls="sums")


# ------------------------------------------------------------------ project lists

VIEWS = [("projects.html", "To read"), ("projects-gallery.html", "To look at"), ("projects-table.html", "To compare")]


def filters(file):
    def group(name, legend, items):
        n = lambda k: sum(1 for p in PROJECTS if p[name] == k)
        btns = [f'<button class="pick" type="button" data-filter="{name}" data-value="" aria-pressed="true">All</button>']
        btns += [f'<button class="pick" type="button" data-filter="{name}" data-value="{k}" aria-pressed="false">{v}<span>{n(k)}</span></button>' for k, v in items]
        return f"<fieldset>\n<legend>{legend}</legend>\n" + "\n".join(btns) + "\n</fieldset>"
    views = "\n".join(f'<li><a href="{h}" data-view{" aria-current=" + chr(34) + "page" + chr(34) if h == file else ""}>{l}</a></li>' for h, l in VIEWS)
    return f"""<div class="filters" id="filters">
<div class="filter-top">
<nav aria-label="Ways to see the projects">
<ul class="views">
{views}
</ul>
</nav>
<p class="count"><span id="count" role="status">All 12 projects</span><button type="button" id="clearFilters" hidden>Show all</button></p>
</div>
<div class="filter-sets">
{group("sector", "Sector", SECTORS)}
{group("topic", "Subject", TOPICS)}
</div>
</div>"""


EMPTY = """<div class="empty wide" id="empty" hidden>
<p class="t3 mb-0">No project here matches both.</p>
<p class="prose-p mt-3">We print only projects whose owners agreed. Take one filter away, or <a href="contact.html">ask us</a> what we have done in your trade.</p>
</div>"""


def opener(h1, lead, extra=""):
    return f"""<div class="opener">
<h1 class="t1">{h1}</h1>
<p class="lead-p">{lead}</p>{extra}
</div>"""


def attrs(p):
    return f'data-project data-sector="{p["sector"]}" data-topic="{p["topic"]}"'


def nm(p):
    return p["name"].replace("&", "&amp;")


def p_two():
    mark("projects")
    items = []
    plain = {"dunmore": "on-green", "tran": "on-tint", "corrigan": "on-amber", "halvorsen": "on-green"}
    for n, p in enumerate(PROJECTS):
        texts = "\n".join(f'<p class="prose-p">{t}</p>' for t in p["text"])
        more = '\n<p class="mb-0 mt-3"><a class="go" href="project.html">Read the full case</a></p>' if p["id"] == "tollefsen" else ""
        i = p["id"]
        small = f'<p class="story-n mb-0">{shift(p)}</p>\n<p class="measure">{p["measure"]}</p>\n'
        if i in plain:
            side = f'''<div class="story-side story-big {plain[i]}">
<p class="num big mb-0">{shift(p)}</p>
<p class="measure">{p['measure']}, measured a year after we left</p>
</div>'''
            small = ""
        else:
            side = f'<div class="story-side pg-photo">\n{pic(p["photo"], p["alt"], "(min-width: 1000px) 50vw, 100vw")}\n</div>'
        items.append(f"""<article class="story{' flip' if n % 2 else ''}" id="{i}" {attrs(p)}>
{side}
<div class="story-text">
<h2 class="t2">{nm(p)}</h2>
<p class="facts">{SEC[p['sector']]}, {p['place']}, {p['people']} people<br>{TOP[p['topic']]}, {PACKAGES[p['pack']]['name']}, {p['year']}. Led by {WHO[p['lead']][1]}</p>
{small}<p class="lead-p">{p['line']}</p>
{texts}{more}
</div>
</article>""")
    body = opener("Twelve projects, told in full", "In each of them somebody had known the answer for years. The stories are about what it took to act on it.") + filters("projects.html") + "\n" + "\n".join(items) + EMPTY + f'<div class="wide flat">{folio("Work, to read")}</div>'
    page("projects.html", "Twelve projects to read | Verso", "Twelve projects with family-owned manufacturers and wholesalers, told in full: what was wrong, what we changed and what was measured a year later.", "Work, to read", body)


def p_three():
    mark("projects-gallery")
    order = ["tollefsen", "marchetti", "halvorsen", "birchline", "dunmore", "corrigan", "kettle-hill", "pallister", "ostergaard", "adeyemi", "tran", "sundar"]
    flat = {"halvorsen": "on-green", "corrigan": "on-amber", "tran": "on-green"}
    items = []
    for k, i in enumerate(order):
        p = BY[i]
        href = "project.html" if i == "tollefsen" else f"projects.html#{i}"
        top = pic(p["photo"], p["alt"], "(min-width: 1100px) 30vw, (min-width: 640px) 45vw, 90vw", eager=k < 3) if i not in flat else f'<span class="plate-n {flat[i]}"><span class="num">{shift(p)}</span><small>{p["measure"]}</small></span>'
        items.append(f"""<a class="plate" href="{href}" {attrs(p)}>
{top}
<h2 class="t3">{nm(p)}</h2>
<p>{p['line']}</p>
<p class="meta">{TOP[p['topic']]}, {p['place']}, {p['year']}</p>
</a>""")
    body = opener("Twelve firms, seen from the floor", "Twelve firms between 26 and 112 people. Choose a picture to read what happened there.") + filters("projects-gallery.html") + "\n" + '<div class="plates">\n' + "\n".join(items) + "\n</div>\n" + EMPTY + f'<div class="wide flat">{folio("Work, to look at")}</div>'
    page("projects-gallery.html", "Twelve projects to look at | Verso", "Our projects in pictures: foundries, food makers, furniture workshops and warehouses in the Midwest. Filter them by sector and by subject.", "Work, to look at", body)


def p_four():
    mark("projects-table")
    cols = [("name", "Client", ""), ("sector", "Sector", ""), ("topic", "Subject", ""), ("place", "Place", ""), ("people", "People", "r"), ("finished", "Year", "r"), ("weeks", "Weeks", "r"),
            ("measure", "Measured", ""), ("was", "Before", "r"), ("now", "A year later", "r"), ("change", "Change", "r")]
    sort_svg = '<svg viewBox="0 0 10 14" aria-hidden="true"><path class="up" d="m5 0 4 5H1z"/><path class="dn" d="m5 14 4-5H1z"/></svg>'
    plain = ("measure", "was", "now", "change")
    head = []
    for k, l, r in cols:
        c = f' class="{r}"' if r else ""
        inner = f'<span class="sorter">{l}</span>' if k in plain else f'<button class="sorter" type="button" data-sort="{k}">{l}{sort_svg}</button>'
        head.append(f'<th role="columnheader" scope="col"{c}>{inner}</th>')
    rows = []
    for p in PROJECTS:
        w = PACKAGES[p["pack"]]["weeks"]
        href = "project.html" if p["id"] == "tollefsen" else f"projects.html#{p['id']}"
        rows.append(f"""<tr role="row" {attrs(p)} data-name="{nm(p)}" data-place="{p['place']}" data-people="{p['people']}" data-finished="{p['year']}" data-weeks="{w}">
<th role="rowheader" scope="row"><a href="{href}">{nm(p)}</a></th>
<td role="cell">{SEC[p['sector']]}</td>
<td role="cell">{TOP[p['topic']]}</td>
<td role="cell" class="nowrap">{p['place']}</td>
<td role="cell" class="r" data-label="People">{p['people']}<span class="meter" style="--w:{p['people']}" aria-hidden="true"></span></td>
<td role="cell" class="r" data-label="Year">{p['year']}</td>
<td role="cell" class="r" data-label="Weeks">{w}</td>
<td role="cell" class="what">{p['measure']}</td>
<td role="cell" class="r" data-label="Before">{p['was']}</td>
<td role="cell" class="r" data-label="A year later"><b>{p['now']}</b></td>
<td role="cell" class="r" data-label="Change">{p['change']}</td>
</tr>""")
    body = opener("Twelve projects, one line each", "Sort by anything with arrows. The order and the filters stay in the address, so you can send the table to your brother.") + filters("projects-table.html") + f"""
<div class="tb">
<table class="data dense" id="projectTable" role="table">
<caption class="visually-hidden">Projects with sector, subject, size, duration and result</caption>
<thead role="rowgroup">
<tr role="row">
{chr(10).join(head)}
</tr>
</thead>
<tbody role="rowgroup">
{chr(10).join(rows)}
</tbody>
</table>
<p class="note mt-8">“A year later” is measured twelve months after the last day of the project, by the client’s own books. Thousands and millions are dollars. Points are percentage points.</p>
</div>
{EMPTY}
<div class="wide flat">{folio("Work, to compare")}</div>"""
    page("projects-table.html", "Twelve projects to compare | Verso", "A sortable table of twelve projects with sector, subject, place, size, duration, the figure before, the figure a year later and the change.", "Work, to compare", body)


def p_single():
    p = BY["tollefsen"]
    out = [spread(f"""<h1 class="t1">The price letter that Tollefsen had put off since 2018</h1>
<p class="lead-p mt-10">A foundry of 84 people in Racine raised its prices by 5% on average, not by 5% for everyone.</p>
<dl class="brief mt-10">
<div><dt>Client</dt><dd>Tollefsen Castings, gray iron for pumps and valves</dd></div>
<div><dt>Owners</dt><dd>Third generation, two cousins</dd></div>
<div><dt>Subject</dt><dd>Pricing</dd></div>
<div><dt>Package</dt><dd>The Review, six weeks, $18,500</dd></div>
<div><dt>When</dt><dd>February and March 2023, measured through 2024</dd></div>
<div><dt>Who</dt><dd>Adaeze Nwosu and Matteo Ferrante</dd></div>
</dl>""", pic("foundry-hall", p["alt"], "(min-width: 1000px) 50vw, 100vw", eager=True), "One full case", "project", rc="pg-photo", cls="opening")]

    sizes = [("Under 100 lb", 11, 9, 15), ("100 to 400 lb", 23, 19, 8), ("400 lb to 1 ton", 38, 29, 4), ("Over 1 ton", 28, 41, 0)]
    rows = "\n".join(f'<tr><th scope="row">{n}</th><td><span class="bar" style="--w:{m * 2}"></span></td><td class="v">{m}%</td></tr>' for n, s, m, r in sizes)
    rows2 = "\n".join(f'<tr><th scope="row">{n}</th><td><span class="bar m" style="--w:{r * 5}{"; --least: 0px" if not r else ""}"></span></td><td class="v">{"+" + str(r) + "%" if r else "0%"}</td></tr>' for n, s, m, r in sizes)
    out.append(wide(f"""<div class="two">
<div>
<h2 class="t2">Small castings were paid for by large ones</h2>
</div>
<div>
<p class="lead-p">Everyone at Tollefsen believed that small orders were good business, because the price per pound is high.</p>
<p class="prose-p mt-8">It is high, and the setup is the same as for a ton. Once the hours for patterns, cores and cleaning were put where they belong, the jobs under 100 lb, 11% of sales, earned a gross margin of 9%. The large ones earned 41%. The firm’s average of 28% hid both.</p>
<p class="prose-p">The cousins had planned to add 5% to every line. The two figures side by side changed that in one meeting.</p>
</div>
</div>
<div class="two far">
<figure>
<figcaption>
<p class="fg-title">What the jobs earned</p>
<p class="fg-sub">Gross margin by weight of the job, 2022</p>
</figcaption>
<table class="bars">
<thead class="visually-hidden"><tr><th scope="col">Weight</th><th scope="col">Bar</th><th scope="col">Gross margin</th></tr></thead>
<tbody>
{rows}
</tbody>
</table>
</figure>
<figure>
<figcaption>
<p class="fg-title">What the letter asked for</p>
<p class="fg-sub">Price change by weight of the job, April 2023</p>
</figcaption>
<table class="bars">
<thead class="visually-hidden"><tr><th scope="col">Weight</th><th scope="col">Bar</th><th scope="col">Price change</th></tr></thead>
<tbody>
{rows2}
</tbody>
</table>
<p class="cap">Weighted by sales, this comes to 5%. The two charts have different scales.</p>
</figure>
</div>""", "What we found"))

    weeks = [("Week 1", "Read the invoices", "Twelve months, 6,100 lines, 214 customers. Two afternoons with the pattern shop to learn what a setup takes."),
             ("Week 2", "Put the hours where they belong", "Core making and cleaning moved from overhead to the jobs that cause them. The foreman corrected us twice and was right both times."),
             ("Week 3", "Draft the letter", "Before any decision on the figures. The first version had 410 words, the one that went out 132."),
             ("Week 4", "Decide", "One meeting, three hours, the two charts above on the wall."),
             ("Week 5", "Prepare the calls", "Sales made a list of the 34 customers who would ring. We practiced the first two minutes of the call until it was boring."),
             ("Week 6", "Hand over", "A price sheet with one rule: no discount without a second signature. The letter went to the printer.")]
    wk = "\n".join(f'<tr><th scope="row">{a}</th><td><b>{b}</b>{c}</td></tr>' for a, b, c in weeks)
    out.append(spread(f"""<h2 class="t2">Six weeks</h2>
<table class="weeks">
<tbody>
{wk}
</tbody>
</table>""", """<h2 class="t2">The letter</h2>
<div class="stack mt-10" style="--gap: 1.1em">
<p class="prose-p">Dear Ms. Whitlock,</p>
<p class="prose-p">From May 1, our prices for castings under one ton will go up. Jobs over one ton stay as they are.</p>
<p class="prose-p">You buy mostly between 100 and 400 pounds. For you, the change is 8%. The enclosed sheet lists each of your items with its old and its new price.</p>
<p class="prose-p">The reason is simple. A small casting takes as much setting up as a large one, and for years we did not charge for it. We would rather tell you than let the quality or the dates slip.</p>
<p class="prose-p">If you can order two months at once, most of your items move into the next weight class and cost less than today. We have marked them on the sheet.</p>
<p class="prose-p">Please call me. I will be at my desk all week.</p>
<p class="prose-p">Erik Tollefsen</p>
</div>
<p class="cap mt-8">Printed with permission. The customer’s name has been changed.</p>""", "Six weeks and a letter", lc="on-tint", rc="on-green"))

    out.append(wide(f"""<div class="two">
<div>
<h2 class="t2">Nine customers left. The profit nearly doubled.</h2>
<p class="prose-p mt-10">Of 214 customers, 171 paid the new price without a word. Thirty-four called and settled on something between, most of them by ordering larger lots, which was the point. Nine went elsewhere. Together they had bought 4% of the tonnage and 1% of the profit.</p>
<p class="prose-p">With a margin of 28%, a rise of 5% would have paid off even if 15.2% of the volume had gone. The cousins knew that number before the letter went out. They say it helped them sleep in April.</p>
<h3 class="t4 mt-12">What did not work</h3>
<p class="prose-p mt-2">The rule of the second signature was ignored for the whole of the summer. It holds now, because the person who signs second also sees the margin.</p>
<p class="mb-0 mt-4"><a class="go" href="index.html#pricing-check">Do this sum for your firm</a></p>
</div>
{tollefsen_figure("Operating profit rose from $754,000 to $1,431,000")}
</div>
<div class="split" role="img" aria-label="Of 214 customers, 171 accepted the letter as sent, 34 negotiated and 9 left">
<span style="--n:171"><b>171</b>accepted</span>
<span style="--n:34"><b>34</b>settled</span>
<span style="--n:9"><b>9</b>left</span>
</div>""", "What came of it"))
    out.append(f"""<section class="on-amber">
{wide('''<figure>
<blockquote class="quote">
<p>“We had been afraid of nine phone calls for five years.”</p>
<footer>Erik Tollefsen, Tollefsen Castings</footer>
</blockquote>
</figure>
<p class="mb-0 mt-8"><a class="go" href="projects.html#tran">Next in pricing: Tran Packaging Supply</a></p>''', "In the client’s words", tag="div")}
</section>""")
    page("project.html", "Tollefsen Castings: a 5% price rise | Verso", "How a foundry of 84 people in Racine raised its prices by 5% on average, lost nine of 214 customers and nearly doubled its operating profit.", "One full case", "\n".join(out), preload="foundry-hall")


# ------------------------------------------------------------------ clients

def p_clients():
    mark("clients")
    rows = []
    for p in sorted(PROJECTS, key=lambda x: x["name"]):
        href = "project.html" if p["id"] == "tollefsen" else f"projects.html#{p['id']}"
        rows.append(f'<li><a class="t3" href="{href}">{nm(p)}</a><span class="meta">{SEC[p["sector"]]}, {p["place"]}</span><span class="dot-track"><i style="--p:{p["people"] / 1.3:.1f}"></i><b style="--p:{p["people"] / 1.3:.1f}">{p["people"]}<span class="visually-hidden"> people</span></b></span></li>')
    body = opener("Firms where the owner still answers the phone", "All our clients are owned by a family. Most have between 25 and 120 people. Twelve of them allowed us to print their names and their figures.") + f"""
<section class="wide flat" aria-label="Clients from A to Z">
<div class="roll-head" aria-hidden="true"><span>Client</span><span>Trade and place</span><span>People employed, scale from 0 to 130</span></div>
<ul class="roll">
{chr(10).join(rows)}
</ul>
{folio("Clients")}
</section>
""" + spread("""<h2 class="t2">Said a year later</h2>
<figure class="mt-12">
<blockquote class="quote quote-s">
<p>“I canceled the second building before we had moved a single box. My accountant sent flowers.”</p>
<footer>Pat Dunmore, Dunmore Fastener Supply</footer>
</blockquote>
</figure>
<figure class="mt-12">
<blockquote class="quote quote-s">
<p>“Matteo stood beside the paint booth for two days and said almost nothing. Then came one question, and I did not like it.”</p>
<footer>Signe Ostergaard, Ostergaard Cabinet Works</footer>
</blockquote>
</figure>""", """<div class="stack" style="--gap: 3rem">
<figure>
<blockquote class="quote quote-s">
<p>“The calendar was the best part. Everybody could be angry with the calendar.”</p>
<footer>Tom Birch, Birchline Furniture</footer>
</blockquote>
</figure>
<figure>
<blockquote class="quote quote-s">
<p>“It was not a comfortable year. I would do it again, five years sooner.”</p>
<footer>Folake Adeyemi, Adeyemi Tool &amp; Die</footer>
</blockquote>
</figure>
<figure>
<blockquote class="quote quote-s">
<p>“They cost less than one of the discounts they found.”</p>
<footer>Linh Tran, Tran Packaging Supply</footer>
</blockquote>
</figure>
</div>""", "Clients", lc="on-green", rc="on-green") + wide("""<div class="two">
<h2 class="t2">Before you ask us</h2>
<div>
<p class="prose-p">We would rather say no at the start than halfway. We are a good fit if one family holds most of the shares, if you make something or move it, and if the person who can decide will be in the room.</p>
<p class="prose-p">We say no to firms in court with themselves, to projects whose aim is to cut jobs, and to two competitors at the same time. If your firm has fewer than 25 people, the <a href="index.html#pricing-check">pricing check</a> and the <a href="notes.html">notes</a> may be all you need, and they are free.</p>
<p class="prose-p">Would you like to talk to a client first? Pat Dunmore, Linh Tran and Folake Adeyemi have offered to take a call. <a href="contact.html?about=reference">Ask for a number</a>.</p>
</div>
</div>""", "Before you ask us")
    page("clients.html", "Clients | Verso", "Twelve family-owned manufacturers and wholesalers of 26 to 112 people who worked with Verso, what they said a year later, and when we say no.", "Clients", body)


# ------------------------------------------------------------------ about

def person(t, big=False):
    i, name, role, since, text, ext = t
    link = '\n<p><a href="partner.html">More about Anders</a></p>' if i == "anders-solheim" else ""
    alt = {"anders-solheim": "Portrait of Anders Solheim with a gray beard, black glasses and a fleece vest, smiling", "adaeze-nwosu": "Portrait of Adaeze Nwosu with short curly hair and a patterned blouse, smiling",
           "joy-villanueva": "Portrait of Joy Villanueva with long dark hair and a light cardigan", "matteo-ferrante": "Portrait of Matteo Ferrante in a wool jacket over a shirt",
           "leila-haddad": "Portrait of Leila Haddad with long dark curls and a dark sweater", "kenji-arakawa": "Portrait of Kenji Arakawa in a dark shirt against a plain wall"}[i]
    return f"""<div class="person">
{pic(i, alt, "(min-width: 1000px) 22vw, 45vw")}
<div>
<h3 class="t3">{name}</h3>
<p class="role">{role}, since {since}</p>
<p>{text}</p>
<p>Direct: <a href="tel:+1414555{ext}">414-555-{ext}</a></p>{link}
</div>
</div>"""


def p_about():
    out = [spread("""<h1 class="t1">Six people who used to do your job</h1>
<p class="lead-p push">Plant manager, price setter, planner, accountant, banker, and one who simply likes invoices. We became consultants late, which we think is the right order.</p>""",
        pic("cartons", "View over a warehouse filled with cartons on yellow shelves", "(min-width: 1000px) 50vw, 100vw", eager=True), "The firm", "firm", rc="pg-photo", cls="opening")]
    bars = "".join(f'<i{" class=" + chr(34) + "m" + chr(34) if y == 2025 else ""} style="--n:{n}">{n if y in (2011, 2019, 2020, 2025) else ""}</i>' for y, n in YEARS)
    xs = "".join(f"<span>{str(y)[2:]}</span>" for y, _ in YEARS)
    out.append(wide(f"""<div class="two">
<h2 class="t2">We have grown by about one project a year, on purpose</h2>
<div>
<p class="prose-p">Anders Solheim left a foundry in 2011 with a notebook and one client, the wholesaler next door. The notebook had a list of everything that consultants had done wrong in that foundry over thirteen years. The first line was “sent someone we had never met.”</p>
<p class="prose-p">So the people who sit at your table in the first meeting are the people who do the work. That limits how many projects we can take, and we have stopped seeing it as a problem.</p>
</div>
</div>
<figure class="mt-12">
<figcaption>
<p class="fg-title">Projects finished in each year, {TOTAL} in all</p>
</figcaption>
<div class="years" aria-hidden="true">{bars}</div>
<div class="years-x" aria-hidden="true">{xs}</div>
{as_table(table(["Year", "Projects finished"], [(y, n) for y, n in YEARS], "Projects finished by Verso in each year", right=(1,), foot=("All", TOTAL)))}
</figure>
<ul class="years-notes">
<li><b>2011</b>Anders Solheim starts alone, with operations as the only subject.</li>
<li><b>2016</b>Adaeze Nwosu joins, and pricing becomes the second subject.</li>
<li><b>2018</b>Joy Villanueva joins, after three clients in one year asked about their children.</li>
<li><b>2020</b>No visits for five months. We finish six projects and answer the phone a lot.</li>
</ul>""", "How we got here"))

    out.append(spread(f"""<h2 class="t2 mb-10">The two partners</h2>
<div class="duo">
{person(TEAM[0])}
{person(TEAM[1])}
</div>""", f"""<h2 class="t2 mb-10">The four who are on your floor most days</h2>
<div class="team">
{chr(10).join(person(t) for t in TEAM[2:])}
</div>""", "People", sid="team"))

    sq = '<i class="c"></i>' * 58 + '<i class="s"></i>' * 9 + '<i class="m"></i>' * 4 + '<i class="o"></i>' * 25
    out.append(f"""<section class="on-green">
{wide(f'''<div class="two">
<div>
<h2 class="t2">Did it last? We go back and look.</h2>
<p class="prose-p mt-10">A year after the last day of each project we return and measure the same figure again, by your books and not by ours. By the end of 2024 we had finished 96 projects. Of the 71 we could measure, the result had held in 58.</p>
<p class="prose-p">In four it had not held at all. Twice the person who carried it had left the firm. Once we had solved the wrong problem. Once we do not know. The 25 that we could not measure had been sold, or had no figures from before.</p>
</div>
<figure>
<figcaption>
<p class="fg-title">96 projects, one square each</p>
<p class="fg-sub">Checked twelve months after the end, projects finished from 2011 to 2024</p>
</figcaption>
<div class="squares mt-4" role="img" aria-label="58 projects held, 9 held in part, 4 did not hold, 25 could not be measured">{sq}</div>
<table class="data mt-4">
<caption class="visually-hidden">Results a year later</caption>
<thead class="visually-hidden"><tr><th scope="col">Result</th><th scope="col">Projects</th></tr></thead>
<tbody>
<tr><th scope="row"><span class="key"></span>Held</th><td class="r">58</td></tr>
<tr><th scope="row"><span class="key s"></span>Held in part</th><td class="r">9</td></tr>
<tr><th scope="row"><span class="key m"></span>Did not hold</th><td class="r">4</td></tr>
<tr><th scope="row"><span class="key" style="background: none; box-shadow: inset 0 0 0 1.5px var(--line)"></span>Could not be measured</th><td class="r">25</td></tr>
</tbody>
</table>
</figure>
</div>''', "A year later", tag="div")}
</section>""")

    out.append(wide("""<div class="two">
<div>
<h2 class="t2">Where our days went in 2025</h2>
<p class="prose-p mt-8">1,020 days with clients or on their figures. Operations takes more days than its share of projects, because walking through a plant cannot be done from a desk.</p>
</div>
<figure>
<figcaption class="visually-hidden">Client days in 2025 by subject</figcaption>
<div class="split mt-0">
<span style="--n:418"><b>418</b>Operations, 41%</span>
<span style="--n:337"><b>337</b>Pricing, 33%</span>
<span style="--n:265"><b>265</b>Succession, 26%</span>
</div>
</figure>
</div>
<div class="two far">
<h2 class="t2">What you can hold us to</h2>
<ul class="rules mt-0">
<li><h3 class="t4">The price does not move</h3><p class="mb-0">If we need longer than planned, that is our time.</p></li>
<li><h3 class="t4">Your figures stay with us</h3><p class="mb-0">We sign a confidentiality agreement before you send the first file. Names are printed only with written permission.</p></li>
<li><h3 class="t4">No commission from anyone</h3><p class="mb-0">Not from software firms, banks, buyers or machine dealers.</p></li>
<li><h3 class="t4">We tell the floor why we are here</h3><p class="mb-0">On the first morning, in five minutes, together with you.</p></li>
</ul>
</div>""", "What you can hold us to"))
    page("firm.html", "The firm: six people since 2011 | Verso", "Six former plant managers, price setters, planners and bankers. How Verso works, what lasted a year later and what did not.", "The firm", "\n".join(out))


def p_me():
    out = [spread(pic("anders-solheim", "Anders Solheim with a gray beard, black glasses and a checked shirt, smiling", "(min-width: 1000px) 50vw, 100vw", eager=True),
        """<h1 class="t1">I was the client first</h1>
<p class="lead-p mt-10">Anders Solheim, founding partner, operations</p>
<div class="stack mt-10" style="--gap: 1.1em">
<p class="prose-p">I spent thirteen years in an iron foundry north of here and ran it for the last six. In that time we had consultants in the house four times. I made coffee for all of them. One was good.</p>
<p class="prose-p">The good one asked to work a night shift before saying anything. At half past three in the morning a crane driver explained to both of us why every Tuesday order was late. I had been the manager for two years, and I had not known.</p>
<p class="prose-p">I still start that way. If you hire us for operations, I will ask for a pair of boots, size 11, and for the shift that nobody visits.</p>
</div>
<div class="acts">
<a class="btn-solid theme-primary btn-lg-p" href="contact.html?about=anders">Write to Anders</a>
<a class="go" href="tel:+14145550143">414-555-0143</a>
</div>""", "Anders Solheim", "partner", lc="pg-photo", cls="partner")]
    out.append(wide("""<div class="two">
<div>
<h2 class="t2">Three questions for the first hour</h2>
<ul class="rules">
<li><h3 class="t4">Which order are you ashamed of?</h3><p class="mb-0">There is always one. It shows more than the average of all the others.</p></li>
<li><h3 class="t4">Who gets the call when something breaks?</h3><p class="mb-0">If the answer is the owner, we have found the first thing to change.</p></li>
<li><h3 class="t4">What did you stop doing that used to work?</h3><p class="mb-0">Half of my best ideas were yours, ten years ago.</p></li>
</ul>
</div>
<div>
<h2 class="t2">So far</h2>
<dl class="log mt-10">
<div><dt>Since 2011</dt><dd><b>Verso, Milwaukee</b>Founder. Operations projects in 60 plants and warehouses.</dd></div>
<div><dt>2005 to 2011</dt><dd><b>Plant manager</b>Gray iron, 140 people, two furnaces, one very old crane.</dd></div>
<div><dt>1998 to 2005</dt><dd><b>Shift lead, then production planner</b>The same foundry. Nights for four years.</dd></div>
<div><dt>1994 to 1998</dt><dd><b>Apprentice and journeyman molder</b>Two small shops, both long closed.</dd></div>
</dl>
</div>
</div>""", "Anders Solheim", cls="on-tint"))
    out.append(wide(f"""<h2 class="t2">Projects led by Anders</h2>
{ledger(["pallister", "halvorsen", "adeyemi"])}""", "Anders Solheim"))
    page("partner.html", "Anders Solheim, founding partner | Verso", "Anders Solheim ran an iron foundry before founding Verso in 2011. The first questions, the working life so far and three projects.", "Anders Solheim", "\n".join(out))


# ------------------------------------------------------------------ notes

def p_blog():
    items = []
    for d, ds, t, who, topic, body in NOTES:
        paras = "\n".join(f'<p class="prose-p">{b}</p>' for b in body)
        items.append(f"""<li>
<details id="{re.sub('[^a-z]+', '-', t.lower()).strip('-')}">
<summary>
<h3 class="t3">{t}</h3>
<span class="when"><time datetime="{d}">{ds}</time><br>{who}, {topic.lower()}</span>
{PLUS}
</summary>
<div class="body">
{paras}
</div>
</details>
</li>""")
    out = [spread("""<h1 class="t1">Notes</h1>
<p class="lead-p mt-10">One long piece and six short ones, written by the people who do the work.</p>
<div class="far">
<h2 class="t2"><a class="text-decoration-none" style="color: inherit" href="note.html">How much volume can a price rise cost?</a></h2>
<p class="prose-p mt-8">The question comes up in the first hour of every pricing project. There is an exact answer, it fits on one line, and for most firms it is larger than they fear.</p>
<p class="note mt-3">Adaeze Nwosu, <time datetime="2026-06-09">June 9, 2026</time>, three minutes</p>
<p class="mb-0 mt-3"><a class="go" href="note.html">Read the piece</a></p>
</div>""", pic("writing", "Hand in a knitted sleeve writing on a sheet of figures, a cup beside it", "(min-width: 1000px) 50vw, 100vw", eager=True), "Notes", "notes", rc="pg-photo", cls="opening")]
    out.append(wide(f"""<h2 class="t2 mb-10">Short notes, open here</h2>
<ul class="notes">
{chr(10).join(items)}
</ul>""", "Short notes"))
    out.append(f"""<section class="on-tint">
{wide('''<div class="two">
<div>
<h2 class="t2">Four letters a year</h2>
<p class="prose-p mt-8">A new piece, on paper or by email, in March, June, September and December. No other mail.</p>
</div>
<form class="sub" id="letters" data-demo-form data-bs-validate novalidate>
<div class="form-group">
<label class="form-label" for="letterMail">Your email</label>
<div class="sub-row">
<input class="form-control" id="letterMail" name="email" type="email" autocomplete="email" required aria-describedby="letterErr">
<button class="btn-solid theme-primary" type="submit">Subscribe</button>
</div>
<p class="invalid-feedback mb-0" id="letterErr">Enter an address like name@example.com.</p>
</div>
<p class="form-text mb-0">For paper, <a href="contact.html?about=letters">send us your postal address</a>.</p>
</form>
</div>''', "Four letters a year", tag="div")}
</section>""")
    page("notes.html", "Notes on pricing, operations and succession | Verso", "Short, practical notes for owners of family firms: price letters, waiting time on the shop floor, pay for relatives and what a bank reads first.", "Notes", "\n".join(out))


def p_post():
    mark("note")
    margins, rises = [10, 15, 20, 25, 30, 40, 50], [2, 5, 8, 10]
    be = lambda m, p: p / (m + p) * 100
    bars = "\n".join(f'<tr><th scope="row">Margin of {m}%</th><td><span class="bar{" m" if m == 30 else ""}" style="--w:{be(m, 5) * 2.5:.1f}"></span></td><td class="v">{be(m, 5):.1f}%</td></tr>' for m in margins)
    heat = "\n".join(f'<tr><th scope="row">{m}%</th>' + "".join(f'<td{" class=" + chr(34) + "hit-cell" + chr(34) if m == 30 and p == 5 else ""}>{be(m, p):.1f}%</td>' for p in rises) + "</tr>" for m in margins)
    body = f"""<article>
<header class="opener">
<h1 class="t1" style="max-width: 11em">How much volume can a price rise cost?</h1>
<p class="lead-p">Adaeze Nwosu, <time datetime="2026-06-09">June 9, 2026</time></p>
</header>
<div class="article">
<p class="lead-p mb-8" style="font-size: var(--lead)">Every pricing project begins with the same sentence: “If we raise prices, we will lose customers.” It is true. The useful question is how many you could lose and still be no worse off.</p>
<p>Take a wholesaler with a gross margin of 30%. For each $100 of sales, $70 goes to suppliers, and $30 stays to pay for people, rent and trucks. Now add 5% to the price. The goods still cost $70. What stays is $35.</p>
<p>To earn what you earned before, you need fewer sales, because each one brings in more. Thirty divided by thirty-five is 0.857. You can lose one seventh of your volume, 14.3%, and the gross profit is the same as last year.</p>
<aside class="side" aria-label="Formula"><b>As a formula</b><br>Break-even volume loss = price change ÷ (margin + price change). For our wholesaler: 5 ÷ (30 + 5) = 14.3%.</aside>
<h2 class="t3">The thinner the margin, the more room you have</h2>
<p>This surprises people. A firm with thin margins feels fragile, and so it hardly dares to touch its prices. But at a margin of 10%, a rise of 5% lifts what stays by half. A third of the volume could go before it hurts.</p>
<figure>
<figcaption>
<p class="fg-title">Volume you can lose after a price rise of 5%</p>
<p class="fg-sub">Before gross profit falls below today’s, by gross margin</p>
</figcaption>
<table class="bars">
<thead class="visually-hidden"><tr><th scope="col">Gross margin</th><th scope="col">Bar</th><th scope="col">Break-even volume loss</th></tr></thead>
<tbody>
{bars}
</tbody>
</table>
</figure>
<p>With a margin of 50%, the room is smaller, but 9.1% is still a lot of customers. In our own projects the loss has been between nothing and 6%.</p>
<h2 class="t3">It works the other way, too, and that is the painful part</h2>
<p>Give the same wholesaler a discount of 5% instead. Now $25 stays of each sale. To earn the old gross profit it needs 30 ÷ 25, which is 20% more volume. It also has to buy, store, pick and drive that 20%. Ask your sales team when a discount of 5% last brought in a fifth more.</p>
<h2 class="t3">Read your own number here</h2>
<div class="scroll mb-6" tabindex="0" role="region" aria-label="Table of break-even volume losses">
<table class="heat">
<caption class="visually-hidden">Break-even volume loss by gross margin and price rise</caption>
<thead><tr><th scope="col">Gross margin</th>{"".join(f'<th scope="col">+{p}%</th>' for p in rises)}</tr></thead>
<tbody>
{heat}
</tbody>
</table>
</div>
<p>Three warnings. Use the margin after all costs that move with volume, including freight and commission. Do not count on the whole room, because some customers buy the large items that carry the others. And find out who would leave before you decide, by name.</p>
<p>Then write the number at the top of the page for the meeting. “We can lose 14%.” The conversation is a different one after that.</p>
<p><a href="index.html#pricing-check">Try it with your own figures</a> or read <a href="project.html">how a foundry did it</a>.</p>
</div>
<div class="wide flat">
<div class="two">
<p class="t3 mb-0">Also by the pricing team</p>
<p class="mb-0"><a class="t3" href="notes.html#write-the-price-letter-before-you-agree-on-the-price">Write the price letter before you agree on the price</a></p>
</div>
{folio("Volume and price")}
</div>
</article>"""
    page("note.html", "How much volume can a price rise cost? | Verso", "The break-even volume loss after a price rise, explained with one wholesaler, one formula and a table for margins from 10% to 50%.", "Notes", body)


# ------------------------------------------------------------------ questions

def p_faq():
    mark("faq")
    groups = []
    for gid, title, qs in FAQ:
        it = "\n".join(f"""<details class="faq-item" id="{i}">
<summary><h3 class="t4">{q}</h3>{PLUS}</summary>
<div class="body">
{chr(10).join(f"<p>{a}</p>" for a in ans)}
</div>
</details>""" for i, q, ans in qs)
        groups.append(f"""<section class="faq-group" id="{gid}" aria-labelledby="{gid}-h">
<h2 class="t2" id="{gid}-h">{title}</h2>
<div>
{it}
</div>
</section>""")
    n = sum(len(g[2]) for g in FAQ)
    body = opener("Questions owners ask", "Type a word, and the answers that contain it open.", f"""
<form class="find" id="faqForm" role="search">
<label class="visually-hidden" for="faqSearch">Search the questions and answers</label>
<input class="form-control" id="faqSearch" name="q" type="search" placeholder="customers, lawyer, night shift" autocomplete="off" enterkeyhint="search">
<button class="btn-outline theme-secondary" type="reset" id="faqClear" hidden>Clear</button>
</form>
<p class="note mt-3" id="faqCount" role="status">{n} questions in four groups</p>""") + f"""<div class="wide pt-0" id="faqList">
{chr(10).join(groups)}
<div class="empty" id="faqEmpty" hidden>
<p class="t3 mb-0">Nothing here contains that word.</p>
<p class="prose-p mt-3">Then it is a question for a person. Call <a href="tel:{FIRM['tel']}">{FIRM['phone']}</a> or <a href="contact.html">write to us</a>.</p>
</div>
{folio("Questions")}
</div>"""
    page("faq.html", "Questions owners ask | Verso", "Fourteen answers about fees, contracts, price rises, work on the shop floor and handing a family firm to the next generation. With a search.", "Questions", body)


# ------------------------------------------------------------------ jobs

def p_jobs():
    roles = []
    for i, t, hours, pay, does, needs in ROLES:
        li = lambda xs: "\n".join(f"<li>{x}</li>" for x in xs)
        roles.append(f"""<article id="{i}">
<h3 class="t2">{t}</h3>
<p class="price-sub">{pay} a year. {hours}, Milwaukee.</p>
<h4 class="t4 mt-8">What you do</h4>
<ul class="rules-plain mt-3">
{li(does)}
</ul>
<h4 class="t4 mt-8">What you bring</h4>
<ul class="rules-plain mt-3">
{li(needs)}
</ul>
<p class="mb-0 mt-4"><a class="go" href="#apply" data-role="{i}">Apply for this job</a></p>
</article>""")
    opts = "\n".join(f'<option value="{r[0]}">{r[1]}</option>' for r in ROLES)
    out = [spread(f"""<h1 class="t1">Two desks are free, and a pair of boots</h1>
<p class="lead-p push">We are six and would like to be eight. We look for people who have done the work before they advise on it.</p>
<div class="acts"><a class="btn-solid theme-primary btn-lg-p" href="#apply">Apply</a><a class="go" href="#jobs">See the two jobs</a></div>""",
        pic("laptop-machines", "Person at a laptop between racks of test equipment and cables in a production hall", "(min-width: 1000px) 50vw, 100vw", eager=True), "Jobs", "jobs", rc="pg-photo", cls="opening")]
    out.append(spread(roles[0], roles[1], "Jobs", lc="", rc="on-green", sid="jobs").replace('<section class="spread "', '<section aria-label="Open jobs" class="spread"'))
    out.append(wide("""<div class="two">
<h2 class="t2">Good to know</h2>
<dl class="brief">
<div><dt>Vacation</dt><dd>25 days and the public holidays</dd></div>
<div><dt>Health</dt><dd>We pay 85% of the plan for you and your family</dd></div>
<div><dt>Retirement</dt><dd>401(k), we add 5%</dd></div>
<div><dt>Evenings</dt><dd>Hotel nights are planned four weeks ahead and paid back in time off</dd></div>
<div><dt>Learning</dt><dd>One week a year on a client’s shop floor, working and not advising</dd></div>
<div><dt>After you apply</dt><dd>A call within ten working days. Then half a day with us, paid, on a real set of figures. Then a decision within a week</dd></div>
</dl>
</div>""", "Good to know"))
    out.append(f"""<section class="on-tint" id="apply">
{wide(f'''<div class="two">
<div>
<h2 class="t2">Apply</h2>
<p class="prose-p mt-8">No cover letter. Answer one question and attach a resume, or a link to one. We answer everybody.</p>
<p class="note mt-6">Leila Haddad reads every application. Questions: <a href="tel:+14145550147">414-555-0147</a>.</p>
</div>
<form class="fields fields-2" id="applyForm" data-send data-bs-validate novalidate>
<div class="form-group full">
<label class="form-label" for="role">Job</label>
<select class="form-control form-control-caret" id="role" name="role" required aria-describedby="roleErr">
<option value="">Please choose</option>
{opts}
</select>
<p class="invalid-feedback mb-0" id="roleErr">Choose one of the two jobs.</p>
</div>
<div class="form-group">
<label class="form-label" for="aName">Your name</label>
<input class="form-control" id="aName" name="name" type="text" autocomplete="name" required aria-describedby="aNameErr">
<p class="invalid-feedback mb-0" id="aNameErr">Enter your name.</p>
</div>
<div class="form-group">
<label class="form-label" for="aMail">Email</label>
<input class="form-control" id="aMail" name="email" type="email" autocomplete="email" required aria-describedby="aMailErr">
<p class="invalid-feedback mb-0" id="aMailErr">Enter an address like name@example.com.</p>
</div>
<div class="form-group full">
<label class="form-label" for="aStory">Which figure at work did you once not believe, and what did you do?</label>
<textarea class="form-control" id="aStory" name="story" required minlength="40" aria-describedby="aStoryHint aStoryErr"></textarea>
<p class="form-text mb-0" id="aStoryHint">Five to ten sentences are plenty.</p>
<p class="invalid-feedback mb-0" id="aStoryErr">Write at least a sentence or two, 40 characters or more.</p>
</div>
<div class="form-group full">
<label class="form-label" for="aFile">Resume (optional)</label>
<input class="form-control" id="aFile" name="resume" type="file" accept=".pdf,.doc,.docx" aria-describedby="aFileHint">
<p class="form-text mb-0" id="aFileHint">PDF or Word.</p>
</div>
<div class="full">
<button class="btn-solid theme-primary btn-lg-p" type="submit">Send application</button>
<p class="sent mt-3" role="status" hidden>Demo: nothing was sent. On your site, a confirmation would stand here.</p>
</div>
</form>
</div>''', "Apply", tag="div")}
</section>""")
    page("jobs.html", "Jobs: consultant and analyst | Verso", "Two open jobs at Verso in Milwaukee: consultant for operations and analyst for pricing, with pay, hours, what you do and how we choose.", "Jobs", "\n".join(out))


# ------------------------------------------------------------------ contact

def p_contact():
    hours = "\n".join(f"<div><dt>{d}</dt><dd>{t}</dd></div>" for d, t in FIRM["hours"])
    out = [spread(f"""<h1 class="t1">Start with five lines</h1>
<p class="lead-p mt-10">What you make, how many people you are, and what keeps coming up at dinner. The first conversation takes an hour, by phone or at your place, and costs nothing.</p>
<dl class="brief mt-10">
<div><dt>Phone</dt><dd><a href="tel:{FIRM['tel']}">{FIRM['phone']}</a></dd></div>
<div><dt>Email</dt><dd><a href="mailto:{FIRM['email']}">{FIRM['email']}</a></dd></div>
<div><dt>Office</dt><dd>{FIRM['street']}, {FIRM['city']}</dd></div>
{hours}
</dl>""", f"""<form class="fields fields-2" id="contactForm" data-send data-bs-validate novalidate>
<div class="form-group full">
<label class="form-label" for="about">What is it about?</label>
<select class="form-control form-control-caret" id="about" name="about">
<option value="open">I do not know yet</option>
<option value="review">The Review, $18,500</option>
<option value="year">The Year, $5,400 a month</option>
<option value="pricing">Pricing</option>
<option value="operations">Operations</option>
<option value="succession">Succession</option>
<option value="reference">Talking to one of your clients</option>
<option value="anders">A message for Anders Solheim</option>
<option value="letters">The four letters a year, on paper</option>
</select>
</div>
<div class="form-group">
<label class="form-label" for="cName">Your name</label>
<input class="form-control" id="cName" name="name" type="text" autocomplete="name" required aria-describedby="cNameErr">
<p class="invalid-feedback mb-0" id="cNameErr">Enter your name.</p>
</div>
<div class="form-group">
<label class="form-label" for="cFirm">Firm and place</label>
<input class="form-control" id="cFirm" name="organization" type="text" autocomplete="organization" required aria-describedby="cFirmErr">
<p class="invalid-feedback mb-0" id="cFirmErr">Enter the name of the firm.</p>
</div>
<div class="form-group">
<label class="form-label" for="cMail">Email</label>
<input class="form-control" id="cMail" name="email" type="email" autocomplete="email" required aria-describedby="cMailErr">
<p class="invalid-feedback mb-0" id="cMailErr">Enter an address like name@example.com.</p>
</div>
<div class="form-group">
<label class="form-label" for="cTel">Phone (optional)</label>
<input class="form-control" id="cTel" name="tel" type="tel" autocomplete="tel" inputmode="tel">
</div>
<div class="form-group full">
<label class="form-label" for="cText">Your five lines</label>
<textarea class="form-control" id="cText" name="message" rows="7" required aria-describedby="cTextErr"></textarea>
<p class="invalid-feedback mb-0" id="cTextErr">Write a line or two about the firm.</p>
</div>
<fieldset class="full">
<legend>How should we answer?</legend>
<div class="opts">
<div class="form-field"><input class="radio" type="radio" name="reply" id="rMail" value="email" checked><label for="rMail">By email</label></div>
<div class="form-field"><input class="radio" type="radio" name="reply" id="rTel" value="phone"><label for="rTel">By phone, in the evening</label></div>
</div>
</fieldset>
<div class="full">
<button class="btn-solid theme-primary btn-lg-p" type="submit">Send</button>
<p class="sent mt-3" role="status" hidden>Demo: nothing was sent. On your site, a confirmation would stand here.</p>
</div>
</form>""", "Contact", "contact", rc="on-green")]
    out.append(wide("""<div class="two">
<h2 class="t2">What happens next</h2>
<table class="weeks mt-0">
<tbody>
<tr><th scope="row">2 days</th><td><b>A partner answers</b>Anders or Adaeze, in person. If we are the wrong people, we say so and name someone better.</td></tr>
<tr><th scope="row">2 weeks</th><td><b>The first conversation</b>An hour. Nobody brings slides. Bring whoever would have to agree.</td></tr>
<tr><th scope="row">3 weeks</th><td><b>One page from us</b>What we would do, with whom, from when, and which of the two prices applies.</td></tr>
</tbody>
</table>
</div>""", "What happens next"))
    out.append(spread(pic("meeting-room", "Long table with red chairs in a room with concrete ceiling and tall windows", "(min-width: 1000px) 50vw, 100vw"),
        """<h2 class="t2">Coming to us</h2>
<div class="stack mt-10" style="--gap: 1.1em">
<p class="prose-p">Foundry Row runs along the river, south of the rail bridge. Number 210 is the brick building with the green doors. Ring at Verso and take the freight elevator to the third floor. It is slow and it is step-free.</p>
<p class="prose-p">Two parking spaces in the yard are ours. From the train station it is a walk of fifteen minutes, or five by cab.</p>
<p class="prose-p">Most owners prefer that we come to them, in a car without a logo. Tell us if your people should not know yet.</p>
</div>""", "Coming to us", lc="pg-photo", rc="on-tint"))
    page("contact.html", "Contact | Verso, Milwaukee", "Write or call Verso in Milwaukee. The first conversation takes an hour and costs nothing, and a partner answers within two working days.", "Contact", "\n".join(out))


# ------------------------------------------------------------------ style page and 404

def p_style():
    mark("style")
    sw = lambda c, n, t, ink: f'<div class="swatch" style="background: {c}; color: {ink}"><b>{n}</b>{t}</div>'
    body = opener("Style page", "Type, colors and parts of this template, ready to copy.") + wide(f"""<h2 class="t2">Colors</h2>
<div class="swatches">
{sw("#f3f4ee", "Chalk", "--paper", "#14291f")}
{sw("#e6eae0", "Chalk, darker", "--paper-2", "#14291f")}
{sw("#14291f", "Ink", "--ink", "#f3f4ee")}
{sw("#0f3a2c", "Bottle green", ".on-green", "#f0f2e8")}
{sw("#f2a62c", "Amber", "--brand, .on-amber", "#14291f")}
{sw("#c27803", "Amber for charts on chalk", "--mark", "#ffffff").replace("#ffffff", "#0a1410")}
{sw("#2d6b53", "Chart green", "--ctx", "#ffffff")}
</div>
<p class="note mt-8">Amber is the one signal color. It marks the point of a chart and the main button, and nothing else. In charts it always comes with a label, so nothing depends on seeing the color.</p>""", "Colors", cls="flat") + wide("""<h2 class="t2 mb-10">Type</h2>
<div class="specimen"><code>.t1 h1</code><p class="t1 mb-0">Hand over the keys</p></div>
<div class="specimen"><code>.t2 h2</code><p class="t2 mb-0">Where our days went in 2025</p></div>
<div class="specimen"><code>.t3 h3</code><p class="t3 mb-0">Every discount had a reason, and nobody had added them up</p></div>
<div class="specimen"><code>.t4</code><p class="t4 mb-0">The price does not move</p></div>
<div class="specimen"><code>.lead-p</code><p class="lead-p">You probably know what should be done. The price list is four years old.</p></div>
<div class="specimen"><code>.prose-p</code><p class="prose-p">Newsreader is set light at large sizes and regular in running text. It changes its shapes with the size, which is why the headings look fine and the text stays sturdy. <a href="note.html">This is a link in running text.</a></p></div>
<div class="specimen"><code>.note</code><p class="note">Hanken Grotesk is used for small text, figures, tables, forms and buttons.</p></div>
<div class="specimen"><code>.num</code><p class="num price mt-0 mb-0">$18,500</p></div>""", "Type") + spread("""<h2 class="t2">Buttons on chalk</h2>
<div class="acts"><button class="btn-solid theme-primary btn-lg-p" type="button" data-demo>Main action</button><button class="btn-outline theme-secondary btn-lg-p" type="button" data-demo>Second action</button><a class="go" href="#main">Text link</a></div>
<h2 class="t2 mt-12">A form</h2>
<form class="fields mt-6" data-demo-form data-bs-validate novalidate>
<div class="form-group"><label class="form-label" for="sName">Name</label><input class="form-control" id="sName" name="name" type="text" autocomplete="name" required aria-describedby="sNameErr"><p class="invalid-feedback mb-0" id="sNameErr">Enter your name.</p></div>
<div class="form-group"><label class="form-label" for="sTopic">Subject</label><select class="form-control form-control-caret" id="sTopic" name="topic"><option>Pricing</option><option>Operations</option><option>Succession</option></select></div>
<div class="form-field"><input class="check" type="checkbox" id="sCopy" name="copy"><label for="sCopy">Send me a copy</label></div>
<div><button class="btn-solid theme-primary" type="submit">Send</button></div>
</form>""", f"""<h2 class="t2">Buttons on green</h2>
<div class="acts"><button class="btn-solid theme-primary btn-lg-p" type="button" data-demo>Main action</button><button class="btn-outline theme-secondary btn-lg-p" type="button" data-demo>Second action</button><a class="go" href="#main">Text link</a></div>
<div class="mt-12">
{fig_pocket()}
</div>""", "Buttons, form, figure", rc="on-green") + wide(f"""<h2 class="t2 mb-6">Table and ledger</h2>
{table(["Package", "Price", "Weeks"], [("The Review", "$18,500", 6), ("The Year", "$5,400 a month", 52)], "The two packages", right=(1, 2))}
{ledger(["marchetti", "ostergaard"])}
<div class="on-amber mt-12 p-8">
<blockquote class="quote"><p>“One amber spread per page is enough.”</p></blockquote>
</div>""", "Table, ledger, quotation")
    page("style.html", "Style page | Verso", "Colors, type sizes, buttons, form fields, tables, figures and the spread layout used in the Verso template, ready to copy.", "Style page", body)


def p_404():
    links = [("index.html", "Opening", "index"), ("projects-gallery.html", "Twelve projects", "projects-gallery"), ("index.html#pricing-check", "Pricing check", "check"), ("faq.html", "Questions", "faq"), ("contact.html", "Contact", "contact")]
    li = "\n".join(f'<li><a href="{h}"><span>{l}</span><span><span class="visually-hidden">page </span>{START.get(k, 0)}</span></a></li>' for h, l, k in links)
    body = f"""<section class="spread opening">
<div class="pg pg-l on-amber">
<h1 class="t1">This page is not in the report.</h1>
<p class="lead-p push">It may have been moved, or the address has a typing error.</p>
<p class="folio folio-l mb-0"><span><b class="fn-l">404</b>Verso</span></p>
</div>
<div class="pg pg-r">
<h2 class="t2 mb-6">These pages are</h2>
<ul class="toc-list">
{li}
</ul>
<p class="folio folio-r mb-0"><span>Not found<b class="fn-r">405</b></span></p>
</div>
</section>"""
    page("404.html", "Page not found | Verso", "This page does not exist. Go to the projects, the pricing check, the questions or the contact page of Verso instead.", "Not found", body)


def run():
    global NUM
    NUM = 1
    for f in (p_index, p_two, p_three, p_four, p_single, p_clients, p_about, p_me, p_blog, p_post, p_faq, p_jobs, p_contact, p_style, p_404):
        f()


run()   # counts the pages
run()   # writes them with the right numbers in the contents
print(f"15 pages written, {NUM} numbered pages")
