#!/usr/bin/env python3
"""Writes the HTML pages of Perennial from one source.   python3 build.py

The pages it writes are complete, so they can also be edited by hand. Calendar
topics stand in assets/js/calendar-data.js, drawings in img/plate-*.svg.
"""
import html
import re
from datetime import date
from pathlib import Path

HERE = Path(__file__).parent

# ---------------------------------------------------------------- facts
PHONE, PHONE_LINK = '01632 960142', '+441632960142'
EMAIL = 'hello@perennial.example.com'
STREET, TOWN = 'The Seed Loft, 7 Quarry Yard', 'Ludlow, Shropshire'

STAGES = [
    dict(id='root', name='Root', weeks='Weeks 1 and 2', price='£950', note='fixed', total='£950 so far',
         head='We listen before we make anything',
         text='Two of us spend a day behind your counter or in your glasshouse. We read last year’s orders and ring ten of your customers to ask why they came back.',
         gets=['A plan of four pages, in plain words', 'The three products worth pushing this year', 'A list of things you can stop doing']),
    dict(id='shoot', name='Shoot', weeks='Weeks 3 to 6', price='£2,400', note='fixed', total='£3,350 so far',
         head='The parts people can see and touch',
         text='A day of photography at your place, new words for what you sell, and one page that takes an order or a booking. Bought one by one, the same work costs £2,920.',
         gets=['Photos and texts for your ten best products', 'One shop or booking page that works on a phone', 'Labels and signs, ready for the printer']),
    dict(id='bud', name='Bud', weeks='Weeks 7 and 8', price='£1,150', note='fixed', total='£4,500 so far',
         head='The first campaign, tried on a few people',
         text='We write the first campaign from your trade calendar and send it to 200 of your customers. We ring five of them, change what they did not understand, and only then prepare the rest.',
         gets=['Three emails and six posts, written and dated', 'The result of the test, on one page', 'A folder with every file, open for you']),
    dict(id='bloom', name='Bloom', weeks='From week 9', price='£680', note='a month', total='£4,500 before it, then month by month',
         head='One campaign a month, and the next one in bud',
         text='The first campaign goes out to everybody. While it is open, we write the next. You see the numbers on the first Monday of the month, and one of us visits every quarter.',
         gets=['One campaign a month from your calendar', 'One page of numbers: sold, booked, left the list', 'No fixed term. Stop with 30 days’ notice']),
]

# name, price, unit, text
SERVICES = [
    ('A plan for the year', '£950', 'fixed', 'A day with you, ten calls to your customers, four pages. This is the Root stage, and you can stop after it.'),
    ('Shop and booking pages', 'from £1,600', 'per page', 'One page that sells, books or takes a deposit. We use the shop system you already have.'),
    ('Labels, signs and packaging', 'from £700', 'per set', 'Plant labels, price signs, bread bags, wine labels. We sit with the printer so that you do not have to.'),
    ('Photography', '£620', 'a day', 'At your place, in the light you have. You get at least 40 finished pictures and all rights to them.'),
    ('Campaigns, month by month', '£680', 'a month', 'Emails, posts and signs for one topic from the calendar. This is the Bloom stage.'),
    ('Open days and tastings', 'from £850', 'per event', 'Booking, signs from the main road, a plan for rain, and a letter to everyone who came.'),
]

CASES = [
    dict(name='Hollowbrook Plants', what='Garden shop, Bromyard', img='garden-shop', w=1400, h=1000,
         alt='Rows of small succulents in white pots on a wooden table outside a plant shop',
         head='The table by the door that nobody walked past again',
         text='The succulent table sold well in April and stood still from June. We put three prices on one sign and wrote a short letter every second Thursday, each about one place in the house: the dark hall, the hot windowsill, the shelf above the bath.',
         facts=[('Before', '£310 a week from that table, June to August 2024'), ('After', '£540 a week, June to August 2025'), ('Our work', 'Sign, seven letters, one day of photography')]),
    dict(name='Cobnut Bakehouse', what='Bakery, Tenbury Wells', img='rye-loaves', w=1000, h=1200,
         alt='Three dark rye loaves crusted with flour and seeds, with ears of wheat',
         head='A Tuesday loaf with your name on the bag',
         text='Saturday had a queue and Tuesday had leftovers. Instead of a discount we made a subscription: one loaf, every Tuesday, paid by the month.',
         facts=[('Before', '40 loaves a week left over'), ('After', '6 a week, and 64 households signed up in ten weeks'), ('Our work', 'Sign, booking page, three letters')]),
    dict(name='Withy Bank', what='Vineyard, near Ledbury', img='grapes', w=1000, h=1250,
         alt='A bunch of white grapes among vine leaves',
         head='Tours sold before the first grape was picked',
         text='The vineyard sold tour places at the gate and lost whole weekends to the weather. We put all dates on sale in May, on one page, with a clear line about rain.',
         facts=[('Before', '90 of 240 places booked in advance'), ('After', '212 of 240 booked before harvest'), ('Our work', 'Booking page, road signs, five letters')]),
]

TEAM = [
    ('Imogen Achebe', 'Founder, planning', 'Ran the shop floor of a plant nursery for eleven years. Comes to your first day and writes the plan.'),
    ('Rafi Lindqvist', 'Words', 'Labels, letters and shop texts. Reads everything aloud before it leaves the building.'),
    ('Wen Castellanos', 'Design', 'Signs, packaging and pages. Trained as a letterpress printer and still owns the press.'),
    ('Priya Morgan', 'Photography', 'Two cameras, a golf umbrella and a dark board. At your bakery by six if the bread is.'),
    ('Dafydd Okoro', 'Websites and numbers', 'Builds the booking pages and writes the one page of numbers on the first Monday.'),
]
# where each flower hangs in img/plate-parts.svg#spray (1660 x 560): x, y, tilt, mirrored
SPRAY = [(185, 372, -6, 1), (490, 335, 4, -1), (798, 366, -3, 1), (1100, 318, 7, -1), (1412, 348, -5, 1)]

# the plant of the process plate (1000 x 1360): x, y, half width, mirrored, tilt
FLOWERS = [(330, 440, 112, -1, -6), (612, 392, 118, 1, 5), (372, 215, 108, -1, -10), (664, 268, 108, 1, 8), (545, 95, 92, -1, -4)]
SPIKE = 'M522 935C518 890 519 856 512 800 504 744 486 663 478 600 470 537 458 475 462 420 466 365 477 312 500 270 523 228 562 192 600 170 638 148 688 136 730 135 772 134 817 148 850 165 883 182 917 227 930 240'
# notes on the plate: stage, dot x, dot y, elbow x, text x, text y, anchor, name, meaning
NOTES = [
    (1, 700, 884, 720, 735, 790, 'start', 'First leaves', 'a plan, 4 pages'),
    (1, 872, 1198, 900, 1000, 1355, 'end', 'Root tips', 'ten talks with customers'),
    (1, 300, 1075, 292, 40, 820, 'start', 'Old roots', 'last year’s orders'),
    (2, 250, 700, 285, 40, 585, 'start', 'Leaves', 'photos and texts'),
    (2, 474, 600, 560, 575, 480, 'start', 'Spike', 'one page that sells'),
    (2, 742, 700, 775, 790, 590, 'start', 'Leaf edge', 'labels, signs'),
    (3, 612, 430, 680, 600, 520, 'start', 'Buds', 'three emails, six posts'),
    (3, 905, 340, 905, 1000, 400, 'end', 'Youngest buds', 'sent to 200 first'),
    (4, 250, 470, 190, 40, 572, 'start', 'Open flowers', 'this month’s campaign'),
    (4, 905, 340, 905, 1000, 400, 'end', 'Buds', 'next month’s'),
    (4, 872, 1198, 900, 1000, 1355, 'end', 'Root tips', 'new regular customers'),
]

# a cropped drawing needs the full size of its symbol
LEAF = 'width="420" height="1200"'

# ---------------------------------------------------------------- small helpers
# ids of the old version of this template, so that links to them still land
esc = lambda s: html.escape(s, quote=True)
slug = lambda s: re.sub(r'[^a-z]+', '-', s.lower()).strip('-')
MONTHS = 'January February March April May June July August September October November December'.split()
def nice(iso):
    d = date.fromisoformat(iso)
    return f'{d.day} {MONTHS[d.month - 1]} {d.year}'

def indent(text, n):
    pad = ' ' * n
    return '\n'.join(pad + line if line.strip() else '' for line in text.strip('\n').split('\n'))

def plate(cls, vb, use, label=None, size=''):
    a = f'role="img" aria-label="{esc(label)}"' if label else 'aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="{vb}" {a}><use href="{use}"{size and ' ' + size}/></svg>'

# file: width of the large and the small AVIF
PHOTO = {'garden-shop': (1400, 960), 'rye-loaves': (1000, 600), 'grapes': (1000, 600), 'seedlings': (1500, 960), 'three-pots': (1200, 900)}

def picture(name, w, h, alt, sizes, eager=False):
    """The browser takes the small or the large AVIF, by the width of the place"""
    lazy = '' if eager else ' loading="lazy"'
    large, small = PHOTO[name]
    return (f'<picture><source srcset="img/{name}-small.avif {small}w, img/{name}.avif {large}w" sizes="{sizes}" type="image/avif">'
            f'<img src="img/{name}.jpg" alt="{esc(alt)}" width="{w}" height="{h}"{lazy}></picture>')

ICON_SUN = '<svg class="theme-icon-light" width="20" height="20" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" aria-hidden="true"><circle cx="8" cy="8" r="3.25"/><path d="M8 1v1.5M8 13.5V15M15 8h-1.5M2.5 8H1m11.95-4.95-1.06 1.06M4.11 11.89l-1.06 1.06m0-9.9 1.06 1.06m7.78 7.78 1.06 1.06"/></svg>'
ICON_MOON = '<svg class="theme-icon-dark" width="20" height="20" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" aria-hidden="true"><path d="M13.5 9.6A5.9 5.9 0 0 1 6.4 2.5a5.9 5.9 0 1 0 7.1 7.1Z"/></svg>'
FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%2332113b'/%3E%3Cg fill='%23f4f1f9'%3E%3Cellipse cx='16' cy='8.5' rx='4' ry='6'/%3E%3Cellipse cx='11' cy='23' rx='3.6' ry='5.6' transform='rotate(28 11 23)'/%3E%3Cellipse cx='21' cy='23' rx='3.6' ry='5.6' transform='rotate(-28 21 23)'/%3E%3Cellipse cx='8.6' cy='14.5' rx='6.4' ry='5.4'/%3E%3Cellipse cx='23.4' cy='14.5' rx='6.4' ry='5.4'/%3E%3C/g%3E%3Cpath d='M16 14l3.4 6-3.4 3.6-3.4-3.6z' fill='%237a3f86'/%3E%3Ccircle cx='16' cy='14.4' r='2.2' fill='%238cc152'/%3E%3C/svg%3E"

NAV = [('Process', 'process'), ('Services', 'services'), ('Calendar', 'calendar'), ('Work', 'work'), ('About', 'about'), ('Journal', 'blog'), ('Contact', 'contact')]

def page(file, title, desc, main, home=False, preload='', body_class=''):
    here = '' if home else 'index.html'
    items = []
    for name, target in NAV:
        href = 'blog.html' if (name == 'Journal' and not home) else f'{here}#{target}'
        cur = ' aria-current="page"' if (name == 'Journal' and file == 'blog.html') else ''
        items.append(f'<li class="nav-item"><a class="nav-link" href="{href}"{cur}>{name}</a></li>')
    nav = '\n'.join('              ' + i for i in items)
    top = '#page-top' if home else 'index.html'
    return f'''<!doctype html>
<html lang="en-GB" data-bs-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
  <meta name="theme-color" content="#f4f1f9" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#140c18" media="(prefers-color-scheme: dark)">
  <link rel="icon" href="{FAVICON}">
  <link rel="preload" as="font" type="font/woff2" href="assets/fonts/bodoni-moda-latin-opsz-normal.woff2" crossorigin>
  <link rel="preload" as="font" type="font/woff2" href="assets/fonts/instrument-sans-latin-wght-normal.woff2" crossorigin>{preload}
  <!-- Bootstrap 6, bundled in assets/vendor/bootstrap6. The import map tells the scripts where to find it. -->
  <link rel="stylesheet" href="assets/vendor/bootstrap6/css/bootstrap.min.css">
  <script type="importmap">{{"imports": {{"bootstrap": "./assets/vendor/bootstrap6/js/bootstrap.bundle.min.js"}}}}</script>
  <link rel="stylesheet" href="assets/css/base.css">
  <link rel="stylesheet" href="assets/css/style.css">
</head>
<body{f' class="{body_class}"' if body_class else ''}>
  <a class="skip visually-hidden-focusable btn-solid theme-primary" href="#main">Skip to main content</a>

  <!-- Header: menu, phone, light and dark -->
  <header class="site-header" id="page-top">
    <nav class="navbar xl:navbar-expand" aria-label="Main">
      <div class="bar">
        <a class="wordmark" href="{top}">Perennial</a>

        <dialog class="drawer drawer-end" tabindex="-1" id="navDrawer" aria-labelledby="navDrawerLabel">
          <div class="drawer-header">
            <h2 class="drawer-title" id="navDrawerLabel">Perennial</h2>
            <button type="button" class="btn-icon" data-bs-dismiss="drawer" aria-label="Close menu">
              <svg width="20" height="20" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" aria-hidden="true"><path d="m3 3 10 10M13 3 3 13"/></svg>
            </button>
          </div>
          <div class="drawer-body">
            <ul class="nav navbar-nav">
{nav}
            </ul>
            <p class="menu-phone"><a href="tel:{PHONE_LINK}">{PHONE}</a></p>
          </div>
        </dialog>

        <div class="bar-tools">
          <a class="bar-phone" href="tel:{PHONE_LINK}">{PHONE}</a>
          <button class="btn-icon" type="button" id="themeToggle" aria-label="Dark mode">
            {ICON_SUN}
            {ICON_MOON}
          </button>
          <button class="btn-icon navbar-toggler" type="button" data-bs-toggle="drawer" data-bs-target="#navDrawer" aria-controls="navDrawer" aria-label="Open menu">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true"><path d="M3 8h18M3 16h12"/></svg>
          </button>
        </div>
      </div>
    </nav>
  </header>

  <main id="main">
{indent(main, 4)}
  </main>

  <!-- Footer -->
  <footer class="site-footer night">
    <div class="wrap footer-grid">
      <div class="footer-text">
        <p class="footer-name">Perennial</p>
        <p>Marketing for people who grow,<br>bake and make things.</p>
        <ul class="footer-links">
          <li><a href="{here}#process">Process and prices</a></li>
          <li><a href="{here}#calendar">Trade calendar</a></li>
          <li><a href="{here}#work">Work</a></li>
          <li><a href="blog.html">Journal</a></li>
          <li><a href="{here}#contact">Contact</a></li>
        </ul>
        <p class="footer-small">© <span data-year>2026</span> Perennial Marketing, {STREET}, Ludlow. The clients and figures on this site are invented.</p>
      </div>
      <svg class="footer-roots" viewBox="0 940 1000 420" aria-hidden="true"><use href="img/plate-plant.svg#roots" width="1000" height="1360"/></svg>
    </div>
  </footer>

  <script type="module" src="assets/js/main.js"></script>
</body>
</html>
'''

# ---------------------------------------------------------------- pieces of the home page
def opening():
    words = 'Marketing<br> for people<br> who grow<br> things.'
    return f'''
<!-- First screen. The headline stands twice: once in ink, once in paper colour and cut to the shape of the flower. -->
<section class="opening" aria-labelledby="title">
  <div class="opening-stage">
    <h1 class="opening-title" id="title">{words}</h1>
    {plate('opening-flower plate', '0 0 1250 1096', 'img/plate-flower.svg#flower', 'Engraved drawing of a moth orchid, seen from the front')}
    <p class="opening-title opening-cut" aria-hidden="true">{words}</p>
    <svg class="opening-notes" viewBox="0 0 1250 1096" aria-hidden="true">
      <path d="M716 120H842M1010 194V74"/><circle cx="716" cy="120" r="4"/><circle cx="1010" cy="194" r="4"/>
      <text x="852" y="125">Dorsal sepal</text><text x="1010" y="60" text-anchor="middle">Petal</text>
    </svg>
    <div class="opening-text">
      <p>Perennial is five people in Ludlow. We plan and make campaigns, shop pages, labels and letters for nurseries, garden shops, bakeries, vineyards and other small makers.</p>
      <p class="opening-acts">
        <a class="btn-solid theme-primary btn-lg" href="#contact">Talk to us</a>
        <a class="leader" href="#calendar">See the year for your trade</a>
      </p>
    </div>
  </div>
</section>'''

def plant(cls):
    """the whole plant, stage by stage"""
    P = 'img/plate-plant.svg'
    u = lambda i, c='': f'<use{f" class={chr(34)}{c}{chr(34)}" if c else ""} href="{P}#{i}" width="1000" height="1360"/>'
    o = [f'<g class="{cls}">']
    o.append(f'  <g class="gr-spike">{u("spike")}</g>')
    for i, (x, y, r, m, t) in enumerate(FLOWERS, 1):
        w, h = r * 2.24, r * 2.24 * 420 / 460
        o.append(f'  <g class="gr-stalk" style="--n: {i}">{u(f"stalk{i}")}</g>')
        o.append(f'  <g transform="translate({x} {y})"><g class="gr-bud" style="--n: {i}"><use href="img/plate-parts.svg#bud" x="-26" y="-5" width="52" height="78"/></g>'
                 f'<g class="gr-flower" style="--n: {i}"><use href="{P}#{"bloom" if i == 2 else "bloom-turned"}" transform="rotate({t}) scale({m} 1)" x="{-w/2:.1f}" y="{-h*233/420:.1f}" width="{w:.1f}" height="{h:.1f}"/></g></g>')
    for i in range(1, 5):
        o.append(f'  <g class="gr-tip" style="--n: {i}">{u(f"bud{i}")}</g>')
    o.append(f'  {u("roots")}')
    o.append(f'  <g class="gr-leaves">{u("leaves")}</g>')
    o.append(f'  {u("seedling")}')
    o.append('</g>')
    return '\n'.join(o)

def process():
    tabs = '\n'.join(f'''    <li role="presentation"><a class="stage-tab" id="tab-{s['id']}" href="#stage-{s['id']}" data-stage="{i}"><span class="stage-name">{s['name']}</span> <span class="stage-weeks">{s['weeks']}</span></a></li>''' for i, s in enumerate(STAGES, 1))
    panels = []
    for i, s in enumerate(STAGES, 1):
        gets = '\n'.join(f'      <li>{g}</li>' for g in s['gets'])
        nxt = f'\n    <button class="leader stage-next" type="button" data-stage="{i+1}" hidden>Next: {STAGES[i]["name"]}</button>' if i < 4 else '\n    <a class="leader" href="#contact">Start with a talk, it is free</a>'
        panels.append(f'''  <article class="stage-panel" id="stage-{s['id']}" aria-labelledby="tab-{s['id']}">
    <h3><span class="stage-of">{s['name']}. </span>{s['head']}</h3>
    <p>{s['text']}</p>
    <h4>What you get</h4>
    <ul>
{gets}
    </ul>
    <p class="stage-price"><strong>{s['price']}</strong> {s['note']}<span>{s['total']}</span></p>{nxt}
  </article>''')
    notes, key, num = [], [], {}
    for st, x, y, ex, tx, ty, an, n, m in NOTES:
        k = num[st] = num.get(st, 0) + 1
        notes.append(f'''      <g class="note" data-for="{st}"><path d="M{x} {y}L{ex} {ty - (30 if ty < y else 42)}"/><circle cx="{x}" cy="{y}" r="5"/><text x="{tx}" y="{ty}" text-anchor="{an}"><tspan class="note-name">{n}</tspan><tspan x="{tx}" dy="1.25em">{m}</tspan></text><g class="note-number"><circle cx="{x}" cy="{y}" r="34"/><text x="{x}" y="{y + 15}" text-anchor="middle">{k}</text></g></g>''')
        key.append(f'''  <li data-for="{st}"><span aria-hidden="true">{k}</span><strong>{n}:</strong> {m}</li>''')
    notes, key = '\n'.join(notes), '\n'.join(key)
    return f'''
<!-- Process. data-stage on .growth says how far the plant has grown. -->
<section class="night process" id="process" aria-labelledby="h-process">
  <div class="wrap">
    <h2 id="h-process">Eight weeks from root to flower</h2>
    <div class="growth" data-stage="4">
      <ol class="stage-tabs">
{indent(tabs, 4)}
      </ol>
      <svg class="growth-plate plate" viewBox="0 -10 1000 1430" role="img" aria-label="Drawing of an orchid plant that grows with the chosen stage">
        <defs>
          <mask id="spike-mask" maskUnits="userSpaceOnUse" x="0" y="0" width="1000" height="1360"><path class="gr-reveal" d="{SPIKE}" pathLength="1"/></mask>
        </defs>
        <path class="ground" d="M0 938H1000"/>
{indent(plant('ghost'), 8)}
{indent(plant('grown'), 8)}
        <g class="notes" aria-hidden="true">
{indent(notes, 4)}
        </g>
      </svg>
      <!-- The labels once more as text: numbered under the drawing on small screens -->
      <ul class="growth-key">
{indent(key, 6)}
      </ul>
      <div class="stage-panels">
{indent(chr(10).join(panels), 6)}
      </div>
    </div>
    <p class="process-foot">Prices are for shops and makers with up to 20 staff, without VAT. Print and postage are charged at cost. You can stop after any stage and keep everything we made.</p>
  </div>
</section>'''

def services():
    rows = '\n'.join(f'''      <li class="service">
        <h3>{n}</h3>
        <p>{t}</p>
        <p class="service-price"><strong>{p}</strong> {u}</p>
      </li>''' for n, p, u, t in SERVICES)
    return f'''
<!-- Services: one leaf, six leader lines -->
<section class="services" id="services" aria-labelledby="h-services">
  <div class="wrap services-grid">
    {plate('services-leaf plate', '70 10 268 1190', 'img/plate-parts.svg#leaf', 'Drawing of a single orchid leaf with its parallel veins', LEAF)}
    <svg class="services-leaf-flat plate" viewBox="0 0 1190 268" aria-hidden="true"><use href="img/plate-parts.svg#leaf" {LEAF} transform="translate(1200 -70) rotate(90)"/></svg>
    <div class="services-main">
      <h2 id="h-services">One plant or a single leaf</h2>
      <p class="lead-in">Most clients take the four stages above. Each part is also for sale on its own.</p>
      <ul class="service-list">
{rows}
      </ul>
    </div>
  </div>
</section>'''

def calendar():
    trades = [('garden-shop', 'Garden shop'), ('bakery', 'Bakery'), ('vineyard', 'Vineyard'), ('florist', 'Florist'), ('cheese', 'Cheese maker')]
    radios = '\n'.join(f'''        <label class="trade"><input type="radio" name="trade" value="{v}"{' checked' if i == 0 else ''}><span>{n}</span></label>''' for i, (v, n) in enumerate(trades))
    return f'''
<!-- Calendar. The topics stand in assets/js/calendar-data.js, main.js works out the dates. -->
<section class="tinted calendar" id="calendar" aria-labelledby="h-calendar">
  <div class="wrap">
    <div class="calendar-head">
      <h2 id="h-calendar">A year of topics for your trade</h2>
      <p class="lead-in">The next twelve months, with one topic each. The line shows the lead time: when a shop without an agency should start, and when the campaign goes out.</p>
    </div>
    <form class="calendar-form" id="calendarForm" action="index.html">
      <fieldset class="trades">
        <legend class="visually-hidden">Your trade</legend>
{radios}
      </fieldset>
      <div class="year" id="year">
        <noscript><p>The calendar needs JavaScript. Ring us on {PHONE} and we will post you the printed one.</p></noscript>
      </div>
      <div class="calendar-foot">
        <p class="calendar-status" id="calendarStatus" role="status"></p>
        <div class="calendar-acts">
          <button class="btn-solid theme-primary btn-lg" type="submit" id="calendarSave">Download as calendar file</button>
          <a class="leader" href="#contact" id="calendarAsk">Ask us to run this year</a>
        </div>
        <p class="form-text">The .ics file is made in your browser and opens in the usual calendar programs. Each month gives two entries: start, and goes out.</p>
      </div>
    </form>
  </div>
</section>'''

def work():
    out = []
    for i, c in enumerate(CASES, 1):
        facts = '\n'.join(f'          <div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in c['facts'])
        out.append(f'''    <article class="case case-{i}">
      <figure>
        {picture(c['img'], c['w'], c['h'], c['alt'], '(min-width: 1100px) 65vw, (min-width: 700px) 58vw, 92vw' if i == 1 else '(min-width: 1100px) 38vw, (min-width: 700px) 47vw, 92vw')}
        <figcaption><strong>{c['name']}</strong><span>{c['what']}</span></figcaption>
      </figure>
      <div class="case-text">
        <h3>{c['head']}</h3>
        <p>{c['text']}</p>
        <dl>
{facts}
        </dl>
      </div>
    </article>''')
    return f'''
<!-- Work: three clients, photo and result side by side -->
<section class="work" id="work" aria-labelledby="h-work">
  <div class="wrap">
    <h2 id="h-work">Three that flowered</h2>
{chr(10).join(out)}
  </div>
</section>'''

def clients():
    return f'''
<!-- Clients: the seed pod, what a client keeps, two quotes -->
<section class="night keep" id="clients" aria-labelledby="h-clients">
  <div class="wrap keep-grid">
    {plate('keep-pod plate', '0 0 400 900', 'img/plate-parts.svg#pod', 'Drawing of an orchid seed pod, split open, with seed like dust falling out')}
    <div class="keep-main">
      <h2 id="h-clients">What you keep when the flowers drop</h2>
      <p class="lead-in">A pod holds next year. When we stop working together, everything stays with you.</p>
      <ul class="keep-list">
        <li>Your customer list, in your name from the first day</li>
        <li>All pictures and texts, with every right to use them</li>
        <li>The open files of labels, signs and pages</li>
        <li>Your year plan, with notes on what to repeat</li>
      </ul>
      <figure class="quote">
        <blockquote><p>We left after fourteen months because we could do it ourselves by then. Imogen said that had been the idea.</p></blockquote>
        <figcaption>Bettina Osei, Cobnut Bakehouse</figcaption>
      </figure>
      <figure class="quote">
        <blockquote><p>They told us to spend nothing on advertising until the gate had a sign. The sign cost £240. It was the best money of that year.</p></blockquote>
        <figcaption>Huw Tamura, Withy Bank vineyard</figcaption>
      </figure>
    </div>
  </div>
</section>'''

def about():
    fl = []
    for (x, y, t, m), k in zip(SPRAY, ('bloom-turned', 'bloom-turned', 'bloom', 'bloom-turned', 'bloom-turned')):
        fl.append(f'      <g transform="translate({x} {y})"><use href="img/plate-plant.svg#{k}" transform="rotate({t}) scale({m} 1)" x="-156" y="-158" width="312" height="284.9"/></g>')
    ppl = '\n'.join(f'''      <li class="person" style="--x: {SPRAY[i][0]}">
        <svg class="person-flower plate" viewBox="0 0 460 420" aria-hidden="true"><use href="img/plate-plant.svg#{'bloom' if i == 2 else 'bloom-turned'}"/></svg>
        <h3>{n}</h3>
        <p class="person-role">{r}</p>
        <p>{t}</p>
      </li>''' for i, (n, r, t) in enumerate(TEAM))
    return f'''
<!-- About: five people under five flowers. The same flowers stand beside the names on small screens. -->
<section class="about" id="about" aria-labelledby="h-about">
  <div class="wrap about-head">
    <h2 id="h-about">Five flowers on one stem</h2>
    <div class="about-text">
      <p>Imogen started Perennial in 2017 above a seed merchant’s store. We have stayed at five on purpose: the people you meet on the first day are the people who do the work.</p>
      <p>We take on ten clients at a time, all within two hours of Ludlow by car, and never two shops that share the same customers. We do not work for chains, and we do not buy advertising for you. If you need that, we know whom to ring.</p>
    </div>
  </div>
  <div class="stem">
    <svg class="stem-plate plate" viewBox="-40 0 1700 560" aria-hidden="true">
      <use href="img/plate-parts.svg#spray" width="1660" height="560"/>
{chr(10).join(fl)}
    </svg>
    <ul class="people">
{ppl}
    </ul>
  </div>
</section>'''

def row(p, h='h3'):
    return f'''<li class="post-row" data-topic="{p['topic']}">
  <time datetime="{p['date']}">{nice(p['date'])}</time>
  <div>
    <{h}><a href="{p['file']}">{p['title']}</a></{h}>
    <p>{p['lede']}</p>
  </div>
  <p class="post-meta"><span>{TOPICS[p['topic']]}</span> <span>{p['minutes']} min read</span></p>
</li>'''

def journal():
    rows = '\n'.join(row(p) for p in POSTS[:3])
    return f'''
<!-- Journal: the three newest pieces -->
<section class="journal" id="blog" aria-labelledby="h-blog">
  <div class="wrap">
    <div class="journal-head">
      <h2 id="h-blog">From the journal</h2>
      <a class="leader" href="blog.html">All {len(POSTS)} pieces</a>
    </div>
    <ol class="post-list">
{indent(rows, 6)}
    </ol>
  </div>
</section>'''

def contact():
    P = 'img/plate-plant.svg'
    solid = '\n'.join(indent(l, 0) for l in plant('whole').split('\n'))
    return f'''
<!-- Contact: form, address, and the plant that stands on the footer -->
<section class="contact" id="contact" aria-labelledby="h-contact">
  <div class="wrap contact-grid">
    <div class="contact-main">
      <h2 id="h-contact">Tell us what you grow</h2>
      <p class="lead-in">The first talk is free and takes half an hour. Imogen or Rafi will ring you back within two working days.</p>
      <form class="contact-form" id="contactForm" data-demo-form data-bs-validate novalidate>
        <div class="form-field">
          <label class="form-label" for="name">Your name</label>
          <input class="form-control" id="name" name="name" autocomplete="name" required>
          <div class="invalid-feedback">Please tell us your name.</div>
        </div>
        <div class="form-field">
          <label class="form-label" for="business">Shop or business <span>(optional)</span></label>
          <input class="form-control" id="business" name="business" autocomplete="organization">
        </div>
        <div class="form-field">
          <label class="form-label" for="email">Email</label>
          <input class="form-control" id="email" name="email" type="email" autocomplete="email" required>
          <div class="invalid-feedback">Please check the email address, for example name@example.com.</div>
        </div>
        <div class="form-field">
          <label class="form-label" for="phone">Phone <span>(optional)</span></label>
          <input class="form-control" id="phone" name="phone" type="tel" autocomplete="tel">
        </div>
        <div class="form-field">
          <label class="form-label" for="trade">Your trade</label>
          <select class="form-control form-control-caret" id="trade" name="trade" required>
            <option value="">Please choose</option>
            <option value="garden-shop">Garden shop or nursery</option>
            <option value="bakery">Bakery</option>
            <option value="vineyard">Vineyard</option>
            <option value="florist">Florist</option>
            <option value="cheese">Cheese or dairy</option>
            <option value="other">Something else</option>
          </select>
          <div class="invalid-feedback">Please choose the trade that comes closest.</div>
        </div>
        <div class="form-field">
          <label class="form-label" for="subject">Where would you start?</label>
          <select class="form-control form-control-caret" id="subject" name="subject">
            <option>I am not sure yet</option>
            <option>Root: the plan, £950</option>
            <option>All four stages</option>
            <option>One campaign a month</option>
            <option>A single job from the list</option>
          </select>
        </div>
        <div class="form-field field-wide">
          <label class="form-label" for="message">What do you sell, and what stands still?</label>
          <textarea class="form-control" id="message" name="message" rows="5" required minlength="10"></textarea>
          <div class="invalid-feedback">A sentence or two is enough.</div>
        </div>
        <div class="field-wide contact-send">
          <button class="btn-solid theme-primary btn-lg" type="submit" data-done-text="Demo: nothing was sent">Send to Perennial</button>
          <p class="form-text">We use your details to answer you and for nothing else.</p>
        </div>
      </form>
    </div>
    <div class="contact-side">
      <address>
        <p><a class="big-link" href="tel:{PHONE_LINK}">{PHONE}</a></p>
        <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <p>{STREET}<br>{TOWN}</p>
        <p>Monday to Thursday, 9 to 5<br>Friday, 9 to 1</p>
      </address>
      <svg class="contact-plant plate" viewBox="0 -10 1000 950" aria-hidden="true">
{indent(solid, 8)}
      </svg>
    </div>
  </div>
</section>'''

# ---------------------------------------------------------------- journal posts
# Newest first. The body is plain HTML. TOPICS sets the filter on blog.html.
TOPICS = {'planning': 'Planning', 'words': 'Words', 'shop-floor': 'Shop floor', 'photography': 'Photography'}

POSTS = [
    dict(
        file='blog-vineyard-rain.html', topic='photography', date='2026-10-13', author='Priya Morgan', minutes=2,
        title='A vineyard in the rain',
        lede='We had one day, eleven places booked and a wet hill. The pictures from that day are the ones the client still uses.',
        plate='bud',
        body='''
<p>Withy Bank had booked me for the second Tuesday in September. By eight in the morning the far side of the valley was gone. We could have moved the day. Harvest was starting, so we did not.</p>
<h2 id="light">Rain gives you soft light for free</h2>
<p>Sun on leaves makes hard white spots and black holes. Under cloud the grapes keep their real colour, and the drops show that somebody was standing there. I put the camera under a golf umbrella clamped to a post and worked close: hands, crates, one row.</p>
<h2 id="list">What we skipped, and what we did instead</h2>
<ul>
  <li>No wide view of the hill. We had one from June.</li>
  <li>No portraits outside. We moved to the barn door, where people stand anyway when it rains.</li>
  <li>Ten minutes on the boots by the wall. That picture has been on the tour page ever since, above the words “Tours go out in all weathers”.</li>
</ul>
<h2 id="ask">One question before you book a photographer</h2>
<p>Ask what they will do if it rains. If the answer is “come back another day”, ask who pays for that day. With us it is included once a year, because an English vineyard needs it.</p>
'''),
    dict(
        file='blog-tuesday-loaves.html', topic='shop-floor', date='2026-09-01', author='Imogen Achebe', minutes=2,
        title='What to do with a slow Tuesday',
        lede='Cobnut Bakehouse sold out on Saturdays and fed its pigs on Tuesdays. The answer was not a discount.',
        plate='leaf',
        body='''
<p>Forty loaves a week were left over, nearly all of them on one day. The first idea in the room was half price after three o’clock. We asked to wait a week and counted who came in on Tuesdays instead.</p>
<h2 id="who">Who comes on a Tuesday</h2>
<p>Mostly the same thirty people. They live within walking distance, they buy one loaf, and they come on Tuesday because Saturday has a queue. A lower price would have paid them for something they already did.</p>
<h2 id="offer">An appointment beats an offer</h2>
<p>So Tuesday became the day of the bread subscription: one loaf, paid by the month, with your name on the bag. No discount. It took one sign on the counter, one page and three emails to people who had ordered a cake before.</p>
<p>Sixty-four households signed up in ten weeks. The bakery now knows on Monday evening how much to bake, and six loaves a week are left over instead of forty.</p>
<h2 id="yours">Try it with your own slow day</h2>
<p>Stand at the till for one slow day and write down who comes and why. Then ask what would make that day theirs. If the only answer you find is a lower price, keep counting for another week.</p>
'''),
    dict(
        file='blog-latin-names.html', topic='words', date='2026-07-21', author='Rafi Lindqvist', minutes=2,
        title='Latin names sell, if you explain them once',
        lede='A plant label has room for about thirty words. Here is how we spend them.',
        plate='leaf',
        body='''
<p>Growers like the Latin name because it is exact. Customers like the English one because they can say it at the till. Most labels pick a side. Ours carry both, in a fixed order.</p>
<h2 id="order">The order on the label</h2>
<ol>
  <li><strong>The name people say.</strong> Large. “Lamb’s ear”.</li>
  <li><strong>What it does for them.</strong> “Soft silver leaves, happy in poor dry soil.”</li>
  <li><strong>The Latin name.</strong> Small, on its own line. <span lang="la">Stachys byzantina</span>.</li>
  <li><strong>What it wants.</strong> Sun, water, final height. Three facts, always in the same place.</li>
  <li><strong>The price.</strong></li>
</ol>
<h2 id="once">Explain one word</h2>
<p>Many Latin names hide a useful word. <span lang="la">Repens</span> creeps. <span lang="la">Odorata</span> is scented. <span lang="la">Vulgaris</span> only means common. Explain one of them on the sign above the table and customers will read the rest of the table with it. They also tell the person next to them, which no label can do.</p>
<h2 id="skip">What we leave out</h2>
<p>“Stunning”, “perfect for any garden” and every sentence that would fit the next plant too. If you can swap two labels and nobody notices, both need another go.</p>
'''),
    dict(
        file='blog-small-list.html', topic='planning', date='2026-06-16', author='Dafydd Okoro', minutes=2,
        title='Two hundred names are enough',
        lede='Clients apologise for their small email list. A small list that opens your letters is worth more than a large one that does not.',
        plate='roots',
        body='''
<p>Last spring we sent the same offer for two clients in the same week. One wrote to 6,100 addresses collected over nine years through a prize draw. The other wrote to 212 people who had bought a fruit tree. The second letter sold more trees.</p>
<h2 id="how">Where good names come from</h2>
<ul>
  <li>A card at the till: “Shall we tell you when the tomatoes are in?” One reason, one promise.</li>
  <li>The last step of an online order, with the box left empty for the customer to tick.</li>
  <li>A sheet of paper at every open day.</li>
</ul>
<h2 id="tidy">Tidy it once a year</h2>
<p>Each January we write to everybody who has not opened a letter for twelve months. One line: “Do you still want to hear from us?” Those who do not answer come off. The list gets shorter, the letters arrive more reliably, and the numbers start to mean something.</p>
<h2 id="law">Ask first</h2>
<p>Only write to people who said yes, and take them off on the day they ask. It is the law in the UK, and it is also why they open the letter.</p>
'''),
    dict(
        file='blog-single.html', topic='planning', date='2026-05-12', author='Imogen Achebe', minutes=6,
        title='Start Christmas when the tomatoes go in',
        lede='Most small campaigns do not fail because the idea is poor. They start three weeks too late. This is how we count backwards.',
        plate='roots', long=True,
        body='''
<p>In May a nursery is at its loudest. Trolleys jam in the gate, somebody is always holding a hose, and nobody wants to talk about wreaths. That is the week I ring our clients to talk about wreaths.</p>
<p>I ran the shop floor of a plant nursery for eleven years before I started Perennial. Every one of those years we planned Christmas in October. Every year the labels came on the day we needed them, or the day after. We were not lazy. We counted from the wrong end.</p>

<h2 id="backwards">Count from the day people buy</h2>
<p>Growers already know how to do this. If you want a tomato plant with its first flowers on the bench in the second week of May, you sow in March. You do not start from the day you have time to sow.</p>
<p>A campaign works the same way. Begin with the day the customer pays. Then subtract each piece of work, one after the other, with its real length. Here is the count for a wreath evening on the first Friday in December.</p>

<div class="table-responsive">
<table class="table count-table">
  <caption>Counting back from a wreath evening in the first week of December</caption>
  <thead><tr><th scope="col">Piece of work</th><th scope="col">Takes</th><th scope="col">Must start</th></tr></thead>
  <tbody>
    <tr><th scope="row">Booking is open</th><td>4 weeks</td><td>First week of November</td></tr>
    <tr><th scope="row">Letters written, checked and tested</th><td>1 week</td><td>Last week of October</td></tr>
    <tr><th scope="row">Sign and cards at the printer</th><td>2 weeks</td><td>Second week of October</td></tr>
    <tr><th scope="row">Booking page built and tried on a phone</th><td>2 weeks</td><td>Last week of September</td></tr>
    <tr><th scope="row">Photographs of last year’s wreaths found, or new ones taken</th><td>1 week</td><td>Third week of September</td></tr>
    <tr><th scope="row">Price, places and dates decided</th><td>1 week</td><td>Second week of September</td></tr>
  </tbody>
</table>
</div>

<p>Eleven weeks for one evening with twelve chairs. None of the steps is long. They simply stand in a queue, and the printer does not move faster because you are late.</p>

<h2 id="slow">Three things that always take longer</h2>
<h3>The photograph you do not have</h3>
<p>You cannot take a picture of a wreath in September, or of a full bench of bedding plants in January. The picture for this year’s campaign has to be taken during last year’s. We keep a list on the wall of the studio with one line for each client: <em>what must Priya photograph before it is gone?</em></p>
<h3>The decision about the price</h3>
<p>Everything waits for it: the sign, the page, the letter. Decide the price first, even if you round it. In our experience nobody has ever lost a sale because the price was fixed too early.</p>
<h3>The second pair of eyes</h3>
<p>Give the letter to somebody who does not work with you. Ask one question: “What would you do now?” If they do not say “book”, the letter is not finished. Allow two days for this, because it is a favour and favours are slow.</p>

<figure class="wide-figure">
  <picture><source srcset="img/seedlings-small.avif 960w, img/seedlings.avif 1500w" sizes="(min-width: 1100px) 60vw, 92vw" type="image/avif"><img src="img/seedlings.jpg" alt="Young pepper and tomato seedlings in round black pots, seen from above" width="1500" height="900" loading="lazy"></picture>
  <figcaption>Peppers and tomatoes, four weeks after sowing. When these stand on the sales bench, the wreath evening goes on the list.</figcaption>
</figure>

<h2 id="three-dates">Write down three dates, not thirty</h2>
<p>You do not need a planning tool. For each campaign, write three dates on the calendar that already hangs in your office:</p>
<ol>
  <li><strong>The start.</strong> The day the first piece of work begins.</li>
  <li><strong>The point of no return.</strong> The day things go to the printer. After it you may only correct mistakes.</li>
  <li><strong>The day it goes out.</strong></li>
</ol>
<p>If the start is already behind you, make the campaign smaller. Drop the printed cards, keep the letter. A small thing on time beats a large thing on the day after.</p>

<h2 id="one-a-month">One a month is plenty</h2>
<p>A shop with four people can carry one campaign a month, and only if the next one is being written while the present one is out. That is all our <a href="index.html#calendar">trade calendar</a> does. It lists twelve topics for a year and draws the lead time in front of each. Choose your trade, take the file into your own calendar, and delete the months you do not want.</p>
<p>Then go and water the tomatoes. The wreaths can wait until Thursday, and you will know which Thursday.</p>
'''),
    dict(
        file='blog-photograph-bread.html', topic='photography', date='2026-04-21', author='Priya Morgan', minutes=2,
        title='Photograph bread before nine',
        lede='You need a window, a dark board and ten minutes. A phone will do.',
        plate='bud',
        body='''
<p>Bread looks best in the first hours, when the crust is still tight and the flour has not rubbed off. That is also when a bakery has no time at all. So we make it a habit that fits between two trays.</p>
<h2 id="place">Choose one place and keep it</h2>
<p>Find the window that faces away from the sun. Put a dark board next to it, about an arm’s length from the glass. Leave it there. Nobody builds a set at six in the morning, but everybody can put a loaf on a board.</p>
<h2 id="angle">Two pictures of each loaf</h2>
<ul>
  <li><strong>From the side,</strong> at the height of the loaf, light coming from the left. This one shows the crust.</li>
  <li><strong>From above,</strong> cut once, with the knife out of the picture. This one shows the crumb.</li>
</ul>
<p>Switch off the lamp over the counter. Two kinds of light turn flour yellow on one side and blue on the other, and no app puts that right.</p>
<h2 id="props">One thing beside it, no more</h2>
<p>An ear of wheat, a cloth, a little flour. If you add the jam, the picture is about jam.</p>
'''),
    dict(
        file='blog-price-on-the-sign.html', topic='shop-floor', date='2026-03-24', author='Wen Castellanos', minutes=2,
        title='Put the price on the sign',
        lede='The most expensive word in a small shop is “ask”.',
        plate='leaf',
        body='''
<p>On an ordinary Thursday we counted visitors at a garden table with no prices. Out of fifty people who picked something up, four asked what it cost. Nineteen turned the pot over to look for a sticker and put it back.</p>
<h2 id="next">The next day</h2>
<p>We wrote one sign: “Any pot on this table: £6, £9 or £14, by size.” Nothing else changed. Twelve of the first fifty people bought a pot, against five the day before. It was one table in one shop, so take the number as a hint and count your own.</p>
<h2 id="how">How to write it</h2>
<ul>
  <li>Three prices on one table at most. More than three and people start to calculate.</li>
  <li>Figures as large as the name of the plant. Small figures look like an apology.</li>
  <li>The sign stands at the height of the hand, not of the eye. People look at what they touch.</li>
</ul>
<h2 id="dear">If it is expensive, say why</h2>
<p>A £48 olive tree needs one more line: “Nine years old. Two winters outside in Shropshire.” That is a reason. “Premium quality” is not.</p>
'''),
    dict(
        file='blog-mothers-day.html', topic='words', date='2026-02-10', author='Rafi Lindqvist', minutes=2,
        title='What to send before Mother’s Day, and what to skip',
        lede='Three letters are enough. The fourth one is where people leave the list.',
        plate='bloom',
        photo=('three-pots', 'Three black pots of cut ranunculus on grass by a wooden wall: pink, orange and purple, and white', 1200, 720, 'Three pots, three prices. That is the whole second letter.'),
        body='''
<p>Every shop with flowers, cake or candles writes to its customers in the same three weeks. You will not be louder than the others. You can be shorter and more useful.</p>
<h2 id="letters">Three letters</h2>
<ol>
  <li><strong>Three weeks before: a way out.</strong> “Would you rather not hear from us about Mother’s Day? Click here and we will write again in April.” For some people this is the kindest letter of the year.</li>
  <li><strong>Ten days before: the choice.</strong> Three things, three prices, the last order day. No story.</li>
  <li><strong>Two days before the last order day: the reminder.</strong> Two lines, sent before lunch.</li>
</ol>
<h2 id="skip">What to skip</h2>
<p>Skip the discount. Nobody wants to have saved money on this present. Skip the poem as well. And skip the letter on the Sunday itself: it only reaches people who have forgotten, and it makes them feel worse.</p>
<h2 id="after">The letter after</h2>
<p>On Tuesday write to those who bought: how to keep the plant alive, or how to freeze the cake. No offer in it. It is the most opened letter we send all spring.</p>
'''),
]

# ---------------------------------------------------------------- journal pages
def blog():
    chips = '\n'.join(f'        <label class="trade"><input type="radio" name="topic" value="{k}"{" checked" if not k else ""}><span>{n}</span></label>' for k, n in [('', 'All')] + list(TOPICS.items()))
    rows = '\n'.join(row(p, 'h2') for p in POSTS)
    return f'''
<!-- Page title with the flower spray -->
<section class="blog-top" aria-labelledby="title">
  <div class="wrap">
    <h1 id="title">Journal</h1>
    <p class="lead-in">Notes from shops, glasshouses and bakeries. We write one when we have learned something, which is most months.</p>
    <svg class="blog-spray plate" viewBox="640 0 1080 560" aria-hidden="true">
      <use href="img/plate-parts.svg#spray" width="1660" height="560"/>
      <g transform="translate(798 366)"><use href="img/plate-plant.svg#bloom" transform="rotate(-3)" x="-156" y="-158" width="312" height="284.9"/></g>
      <g transform="translate(1100 318)"><use href="img/plate-plant.svg#bloom-turned" transform="rotate(7) scale(-1 1)" x="-156" y="-158" width="312" height="284.9"/></g>
      <g transform="translate(1412 348)"><use href="img/plate-plant.svg#bloom-turned" transform="rotate(-5)" x="-156" y="-158" width="312" height="284.9"/></g>
    </svg>
  </div>
</section>
<!-- List of all pieces. data-topic on each row feeds the filter in assets/js/main.js. -->
<section class="blog-body" aria-label="All pieces">
  <div class="wrap">
    <form class="blog-filter" id="blogFilter" action="blog.html" role="search">
      <fieldset class="trades">
        <legend class="visually-hidden">Topic</legend>
{chips}
      </fieldset>
      <div class="blog-search">
        <label class="form-label" for="q">Search the journal</label>
        <input class="form-control" id="q" name="q" type="search" autocomplete="off" placeholder="bread, price, letter">
      </div>
    </form>
    <p class="blog-count" id="blogCount" role="status">{len(POSTS)} pieces</p>
    <ol class="post-list" id="postList">
{indent(rows, 6)}
    </ol>
    <div class="blog-empty" id="blogEmpty" hidden>
      <p>Nothing has come up for that yet.</p>
      <button class="btn-solid theme-primary" type="button" id="blogReset">Show all pieces</button>
    </div>
  </div>
</section>'''

PLATES = {
    'roots': ('60 944 900 400', 'img/plate-plant.svg#roots', 'width="1000" height="1360"'),
    'leaf': ('70 10 268 1190', 'img/plate-parts.svg#leaf', LEAF),
    'bud': ('1440 25 230 230', 'img/plate-parts.svg#spray', 'width="1660" height="560"'),
    'bloom': ('0 0 460 420', 'img/plate-plant.svg#bloom', ''),
}

def post(i):
    p = POSTS[i]
    vb, href, size = PLATES[p['plate']]
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', p['body'])
    toc = '\n'.join(f'        <li><a href="#{a}">{t}</a></li>' for a, t in heads)
    photo = ''
    if p.get('photo'):
        n, alt, w, h, cap = p['photo']
        photo = f'''
    <figure class="post-photo">
      {picture(n, w, h, alt, '(min-width: 1000px) 56rem, 92vw', True)}
      <figcaption>{cap}</figcaption>
    </figure>'''
    newer = POSTS[i - 1] if i else None
    older = POSTS[i + 1] if i + 1 < len(POSTS) else None
    nav = ''.join(f'\n    <a class="post-near" href="{q["file"]}"><span>{lab}</span>{q["title"]}</a>' for q, lab in ((older, 'Earlier'), (newer, 'Later')) if q)
    role = next(r for n, r, _ in TEAM if n == p['author'])
    return f'''
<!-- Article: title, contents list, text, and links to the next pieces -->
<article class="post post-{p['plate']}">
  <header class="wrap post-head">
    <p class="post-kind"><a href="blog.html?topic={p['topic']}">{TOPICS[p['topic']]}</a> <time datetime="{p['date']}">{nice(p['date'])}</time> <span>{p['minutes']} min read</span></p>
    <h1>{p['title']}</h1>
    <p class="post-lede">{p['lede']}</p>
    <svg class="post-plate plate" viewBox="{vb}" aria-hidden="true"><use href="{href}"{' ' + size if size else ''}/></svg>
  </header>
  <div class="wrap post-grid">
    <aside class="post-aside">
      <p class="post-author"><strong>{p['author']}</strong><br>{role}</p>
      <nav aria-label="In this piece">
        <ol class="toc">
{toc}
        </ol>
      </nav>
      <button class="leader" type="button" data-copy-link>Copy the link</button>
      <span class="visually-hidden" role="status" data-copy-status></span>
    </aside>
    <div class="post-body">{photo}
{indent(p['body'], 6)}
    </div>
  </div>
  <nav class="wrap post-nav" aria-label="More from the journal">{nav}
  </nav>
</article>'''

def missing():
    return f'''
<!-- Page not found -->
<section class="missing" aria-labelledby="title">
  <div class="wrap">
    <h1 id="title">Nothing grows here</h1>
    <div class="missing-text">
      <p class="lead-in">There is no page at this address. It may have been moved, or the link lost a letter on the way.</p>
      <p class="opening-acts"><a class="btn-solid theme-primary btn-lg" href="index.html">Go to the front page</a> <a class="leader" href="blog.html">Read the journal</a></p>
    </div>
    {plate('missing-pod plate', '0 0 400 900', 'img/plate-parts.svg#pod')}
  </div>
</section>'''

# ---------------------------------------------------------------- write
def save(name, text):
    (HERE / name).write_text(text, encoding='utf-8')
    print(name)

save('index.html', page('index.html', 'Perennial | Marketing for growers, garden shops and food makers in Ludlow',
     'Five people in Ludlow who plan and make campaigns, shop pages, labels and letters for growers, garden shops, bakeries and vineyards. See stages and prices.',
     '\n'.join([opening(), process(), services(), calendar(), work(), clients(), about(), journal(), contact()]), home=True,
     preload='\n  <link rel="preload" as="image" href="img/flower-shape.svg" type="image/svg+xml" crossorigin>'))
save('blog.html', page('blog.html', 'Journal | Perennial, marketing for growers and makers',
     'Short pieces on planning, words, shop floors and photography for garden shops, bakeries, vineyards and florists. Filter by topic or search.', blog()))
DESC = {
    'blog-single.html': 'Small campaigns start three weeks too late. How to count back from the day people buy, with a full example: a wreath evening in December.',
    'blog-vineyard-rain.html': 'What to photograph when it rains on the only day you booked: soft light, close work and a barn door. Notes from a wet morning at a vineyard.',
    'blog-tuesday-loaves.html': 'A bakery sold out on Saturdays and had forty loaves left on Tuesdays. Why a subscription worked better than a discount.',
    'blog-latin-names.html': 'A plant label has room for about thirty words. The order we use, why both names belong on it, and which phrases to leave out.',
    'blog-small-list.html': 'A list of 212 customers sold more trees than one of 6,100. Where good names come from, and how to tidy an email list once a year.',
    'blog-photograph-bread.html': 'How to photograph bread with a phone: one window, one dark board, two angles, and ten minutes between two trays.',
    'blog-price-on-the-sign.html': 'We counted fifty visitors at a table without prices, then put up one sign. What changed, and how to write a price sign that works.',
    'blog-mothers-day.html': 'Three letters before Mother’s Day are enough: a way out, the choice and the reminder. When to send them and what to leave out.',
}
for n, p in enumerate(POSTS):
    save(p['file'], page(p['file'], f'{p["title"]} | Perennial', DESC[p['file']], post(n)))
save('404.html', page('404.html', 'Page not found | Perennial', 'There is no page at this address. Go to the front page of Perennial, marketing for growers and makers in Ludlow, or read the journal.', missing()))
