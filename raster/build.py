#!/usr/bin/env python3
"""Writes the HTML pages and assets/js/data.js from the data below.

    python3 build.py

For the repository only: it is left out of the demo and of the download.
Projects, products, prices, opening hours and people are written down once, here.
"""
import json
import re
from html import escape as esc
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# ------------------------------------------------------------------ data

DISCIPLINES = [
    dict(id='identity', name='Identity', plural='Identities', price='£18,000', time='10 to 14 weeks',
         text='A name set properly, a system of parts, and rules short enough that people follow them.',
         gets='Wordmark, type, colour, stationery, signs, a 24-page manual'),
    dict(id='books', name='Books', plural='Books', price='£9,500', time='4 to 6 months',
         text='From a box of photographs to a bound copy. We edit, set, choose the paper and pass the sheets on press.',
         gets='Dummy, typesetting, reproduction, print supervision'),
    dict(id='exhibitions', name='Exhibitions', plural='Exhibitions', price='£24,000', time='5 to 9 months',
         text='What people read standing up: walls, captions, plans, the poster outside and the ticket in the pocket.',
         gets='Graphic scheme, artwork, samples at full size, installation'),
    dict(id='signage', name='Signage', plural='Signage', price='£28,000', time='8 to 16 months',
         text='We walk the building with someone who has never been there and draw signs for the places where they stop.',
         gets='Route study, sign schedule, drawings for the maker, site checks'),
]
DNAME = {d['id']: d['name'] for d in DISCIPLINES}

# w and h are the real size in millimetres; the pages show every piece in its own proportions.
PROJECTS = [
    dict(slug='eastwater-ferry', name='Eastwater Ferry', d='signage', year=2026, w=1200, h=800, place='New York', span=6,
         client='Eastwater Ferry Company', kind='Pier sign, enamelled steel',
         alt='Yellow sign with a black figure 4 as tall as the panel, an arrow and two destinations',
         text='Four piers, two boats and a crowd that decides in ten seconds. The pier number is as tall as the sign allows, so it can be read from the water. Times are on loose plates that the crew changes by hand.'),
    dict(slug='nocturne', name='Nocturne', d='identity', year=2026, w=594, h=841, place='London', span=3,
         client='Orrery Hall', kind='Season poster, one of six',
         alt='Blue poster with twenty moons going from new to full and back, and the word Nocturne',
         text='Twenty late concerts between October and March, one for each phase of the moon as we drew it. The same twenty discs become the tickets, the programme and the row of lamps over the stage door.'),
    dict(slug='weight', name='Weight', d='exhibitions', year=2025, w=1016, h=1524, place='London', span=3,
         client='Brannock Gallery', kind='Street poster',
         alt='White poster with the word weight seven times, from hairline thin to very heavy',
         text='An exhibition about things that press down: anvils, paperweights, a safe door. The title gains weight line by line. Inside, each room is set one step heavier than the room before.'),
    dict(slug='halden-baths', name='Halden Baths', d='signage', year=2025, w=900, h=1200, place='London', span=3,
         client='Halden Baths Trust', kind='Depth panel, glazed tile', page='portfolio-single.html',
         alt='Red tiled panel with the depth 1.8 in white tiles above a black arrow pointing down',
         text='A public swimming pool from 1934 gets signs made of the only material that never minded the water: its own tile.'),
    dict(slug='quarter', name='Quarter', d='identity', year=2024, w=640, h=640, place='New York', span=3,
         client='Quarter Chess Club', kind='Playing board, silkscreen on ply',
         alt='Black and white pattern of quarter circles on a chessboard, three of them red',
         text='One quarter circle, turned four ways on eight by eight squares. The pattern is the board, the wrapping paper and the floor of the club room. No two boards in the club are turned alike.'),
    dict(slug='low-water', name='Low Water', d='books', year=2024, w=210, h=270, place='London', span=3,
         client='Esi Marlowe', kind='Book, 160 pages, cloth spine',
         alt='Green book cover with white bands that part a red disc, titled Low Water',
         text='Forty photographs of the same mile of estuary, taken at forty low tides. The pages are arranged by the height of the water and not by date, so the book slowly runs dry.'),
    dict(slug='loud-paper', name='Loud Paper', d='identity', year=2025, w=420, h=594, place='New York', span=3,
         client='Loud Paper print fair', kind='Poster, two inks',
         alt='Poster with a red L and a blue P printed over each other, dark where they overlap',
         text='A fair for forty small presses. The whole identity uses two inks and gets the third for nothing where they overlap. Exhibitors receive the two plates and print their own version.'),
    dict(slug='night-shift', name='Night Shift', d='exhibitions', year=2023, w=3000, h=2000, place='London', span=6, ext='jpg',
         client='Dockside Hall', kind='Billboard',
         alt='Photograph of a dark hall with lit panels and three people, across it the words Night Shift in red',
         text='Portraits of forty-two people who work while the city sleeps, on lit panels in an unlit hall. Captions are printed at 28 point so that nobody has to use a phone as a torch. The show stayed open until two in the morning.'),
    dict(slug='radio-ashdown', name='Radio Ashdown', d='identity', year=2023, w=500, h=700, place='London', span=3,
         client='Radio Ashdown', kind='Studio door panel',
         alt='Black panel of thin red lines that swell to form a large letter R',
         text='A village station with one transmitter on a hill. The lines run level until the signal passes through and lifts them into a letter. Each presenter has their own.'),
    dict(slug='ten-chairs', name='Ten Chairs', d='exhibitions', year=2022, w=594, h=841, place='London', span=3,
         client='Brannock Gallery', kind='Exhibition poster',
         alt='Red poster titled Ten Chairs with ten chairs in profile, nine black and one white',
         text='An exhibition about sitting still. Nine chairs were behind a line on the floor and one could be used. The poster tells you which.'),
    dict(slug='slab', name='Slab', d='books', year=2022, w=240, h=300, place='New York', span=3, ext='jpg',
         client='Wen Castellane', kind='Book, 208 pages, open spine',
         alt='Book cover with a black and white tower block under the word Slab in red',
         text='Eighteen years of tower blocks, photographed on the day the scaffolding came off. The spine is left open so that every spread lies as flat as the facades.'),
    dict(slug='names-of-winds', name='Names of Winds', d='books', year=2024, w=148, h=210, place='New York', span=3,
         client='Aurel Finch-Adeyemi', kind='Book, 112 pages, paperback',
         alt='Sky blue book cover with a field of black arrows that turn around a point, one of them white',
         text='Forty-nine winds that somebody took the trouble to name. Every entry is set in the direction its wind blows, so the reader turns the book and not only the pages.'),
]
P = {p['slug']: p for p in PROJECTS}

SIZES = {'A3': '297 × 420 mm', 'A2': '420 × 594 mm', 'A1': '594 × 841 mm'}
PRODUCTS = [
    dict(id='two', group='posters', name='Two', art='poster-two', prices={'A3': 18, 'A2': 32, 'A1': 54},
         alt='Black poster with a cropped red figure 2', text='The second of everything is the interesting one. One ink on black paper.'),
    dict(id='say', group='posters', name='Say', art='poster-shorter', prices={'A3': 18, 'A2': 32, 'A1': 54},
         alt='Yellow poster, five lines of advice that get shorter and larger', text='Our advice to clients, and to ourselves. Hangs behind both front doors.'),
    dict(id='and', group='posters', name='And', art='poster-and', prices={'A3': 18, 'A2': 32, 'A1': 54},
         alt='Red poster with a white ampersand cut off by the left edge', text='The hardest-working character in the case. Printed in one pass.'),
    dict(id='nocturne', group='posters', name='Nocturne', art='nocturne', prices={'A3': 22, 'A2': 38, 'A1': 62},
         alt=P['nocturne']['alt'], text='The season poster for Orrery Hall, without the dates on the back.'),
    dict(id='columns', group='posters', name='Twelve Columns', art='poster-columns', prices={'A3': 18, 'A2': 32, 'A1': 54},
         alt='White poster with twelve upright bars of different heights, one of them red', text='The grid under this studio, stood on its end. Column eight is out of line.'),
    dict(id='chairs', group='posters', name='Ten Chairs', art='ten-chairs', prices={'A3': 22, 'A2': 38, 'A1': 62},
         alt=P['ten-chairs']['alt'], text='Reprinted from the original plates after the gallery ran out.'),
    dict(id='low-water', group='books', name='Low Water', art='low-water', prices={'210 × 270 mm': 38}, alt=P['low-water']['alt'],
         text='Photographs by Esi Marlowe. 160 pages, forty plates, cloth spine.'),
    dict(id='slab', group='books', name='Slab', art='slab', ext='jpg', prices={'240 × 300 mm': 45}, alt=P['slab']['alt'],
         text='Photographs by Wen Castellane. 208 pages, open spine, lies flat.'),
    dict(id='winds', group='books', name='Names of Winds', art='names-of-winds', prices={'148 × 210 mm': 24}, alt=P['names-of-winds']['alt'],
         text='By Aurel Finch-Adeyemi. 112 pages, forty-nine winds, paperback.'),
    dict(id='halden-tile', group='specimens', name='Halden Tile', art='specimen-tile', prices={'210 × 297 mm': 9},
         alt='Red specimen showing an alphabet made of small white tiles', text='The forty characters drawn for Halden Baths, with a sheet of squared paper to draw your own.'),
    dict(id='eastwater', group='specimens', name='Eastwater Numerals', art='specimen-numerals', prices={'210 × 297 mm': 9},
         alt='Yellow specimen filled with the black figures 1 to 0', text='Ten figures made to be read from a moving boat. 24 pages, two weights.'),
]
POSTAGE, POSTAGE_FREE = 6, 90

OFFICES = [
    dict(id='london', name='London', tz='Europe/London', open='09:30', close='18:00',
         address=['Unit 4, Tanner Yard', 'Peckham', 'London SE15'], phone='020 7946 0147', tel='+442079460147', email='london@example.com',
         photo='london', photo_alt='Brick building in London with sash windows and a row of parked scooters',
         note='Ring the bell marked Framer. The studio is up the stairs and past the frames.'),
    dict(id='new-york', name='New York', tz='America/New_York', open='09:00', close='17:30',
         address=['Third floor, 210 Harbor Row', 'Brooklyn', 'New York 11231'], phone='(718) 555-0147', tel='+17185550147', email='newyork@example.com',
         photo='new-york', photo_alt='New York street seen from above with long shadows across the road markings',
         note='The lift stops at two. Walk the last flight and follow the smell of ink.'),
]

PARTNERS = [
    dict(name='Idris Quayle', role='Partner, books', office='London', img='person-1', alt='Portrait of Idris Quayle, with short hair and a grey beard, looking to the side',
         text='Trained as a compositor. Still measures in points and gets the paper merchant to send offcuts.'),
    dict(name='Noor Haddad', role='Partner, exhibitions', office='New York', img='person-2', alt='Portrait of Noor Haddad, dark hair tied back, facing the camera',
         text='Opened the New York office in 2018 with one table, two chairs and a hospital to finish.'),
    dict(name='Maren Achterberg', role='Partner, signage', office='London', img='person-3', alt='Portrait of Maren Achterberg, with curly hair and glasses, smiling',
         text='Walks every building twice: once with the architect and once with somebody who is late.'),
]
TEAM = [
    ('Tomasz Fairweather', 'Typesetting, books', 'London'), ('Oluchi Brandt', 'Signage, site work', 'London'), ('Leila Moss', 'Production, shop', 'London'),
    ('Kenji Albright', 'Identity', 'New York'), ('Rafael Duarte', 'Exhibitions', 'New York'), ('Sunniva Pell', 'Type design', 'New York'),
]

# ------------------------------------------------------- tile alphabet
# Five by seven tiles, as in the Halden Baths project. One string per row, # is a filled tile.
_RAW = """
A .###. #...# #...# ##### #...# #...# #...#
B ####. #...# #...# ####. #...# #...# ####.
C .#### #.... #.... #.... #.... #.... .####
D ####. #...# #...# #...# #...# #...# ####.
E ##### #.... #.... ####. #.... #.... #####
F ##### #.... #.... ####. #.... #.... #....
G .#### #.... #.... #.### #...# #...# .####
H #...# #...# #...# ##### #...# #...# #...#
I ### .#. .#. .#. .#. .#. ###
J ..### ...#. ...#. ...#. ...#. #..#. .##..
K #...# #..#. #.#.. ##... #.#.. #..#. #...#
L #.... #.... #.... #.... #.... #.... #####
M #...# ##.## #.#.# #.#.# #...# #...# #...#
N #...# ##..# ##..# #.#.# #..## #..## #...#
O .###. #...# #...# #...# #...# #...# .###.
P ####. #...# #...# ####. #.... #.... #....
Q .###. #...# #...# #...# #.#.# #..#. .##.#
R ####. #...# #...# ####. #.#.. #..#. #...#
S .#### #.... #.... .###. ....# ....# ####.
T ##### ..#.. ..#.. ..#.. ..#.. ..#.. ..#..
U #...# #...# #...# #...# #...# #...# .###.
V #...# #...# #...# #...# #...# .#.#. ..#..
W #...# #...# #...# #.#.# #.#.# ##.## #...#
X #...# #...# .#.#. ..#.. .#.#. #...# #...#
Y #...# #...# .#.#. ..#.. ..#.. ..#.. ..#..
Z ##### ....# ...#. ..#.. .#... #.... #####
0 .###. #...# #...# #...# #...# #...# .###.
1 .#. ##. .#. .#. .#. .#. ###
2 ####. ....# ....# .###. #.... #.... #####
3 ####. ....# ....# .###. ....# ....# ####.
4 #..#. #..#. #..#. ##### ...#. ...#. ...#.
5 ##### #.... #.... ####. ....# ....# ####.
6 .###. #.... #.... ####. #...# #...# .###.
7 ##### ....# ....# ...#. ..#.. ..#.. ..#..
8 .###. #...# #...# .###. #...# #...# .###.
9 .###. #...# #...# .#### ....# ....# .###.
. . . . . . . #
! # # # # # . #
? ####. ....# ....# .###. .#... ..... .#...
> ..#.. ...#. ....# ##### ....# ...#. ..#..
"""
TILES = {}
for _l in _RAW.strip().split('\n'):
    _k, *_rows = _l.split(' ')
    TILES[_k] = _rows
TILES[' '] = ['..'] * 7


def cells(text):
    """Filled tiles of a word as (column, row), and its width in tiles."""
    out, x = [], 0
    for ch in text.upper():
        rows = TILES.get(ch)
        if not rows:
            continue
        for r, row in enumerate(rows):
            out += [(x + c, r) for c, v in enumerate(row) if v == '#']
        x += len(rows[0]) + 1
    return out, max(0, x - 1)

# ------------------------------------------------------------------ parts

SECTION = {'page-title': 'Page title',
 'poster-title': 'First screen: the name, the colour field and the picture',
 'size-title': 'Paper sizes',
 'work-title': 'Selected work',
 'halden-title': 'The case study in short',
 'offer-title': 'What we make, with prices',
 'shop-title': 'Three posters from the shop',
 'talk-title': 'Both offices with local time (assets/js/data.js holds the hours)',
 'Projects': 'Filters and projects. Every project here also has an entry in assets/js/data.js',
 'workDialogTitle': 'Project dialog, filled from assets/js/data.js',
 'Summary': 'Summary and facts',
 'brief-title': 'The problem',
 'set-title': 'Word setter: type a word, see it in tiles',
 'signs-title': 'Three signs, drawn to scale',
 'plan-title': 'Floor plan',
 'schedule-title': 'Table of all signs',
 'after-title': 'Quote',
 'Next project': 'Link to the next project',
 'posters-title': 'Posters. Prices also stand in assets/js/data.js',
 'books-title': 'Books. Prices also stand in assets/js/data.js',
 'specimens-title': 'Type specimens. Prices also stand in assets/js/data.js',
 'terms-title': 'Post and returns',
 'how-title': 'How a job goes',
 'people-title': 'Partners and team',
 'no-title': 'What we say no to',
 'years-title': 'History',
 'jobs-title': 'Work here',
 'london-title': 'London',
 'new-york-title': 'New York',
 'hours-title': 'Chart of the hours, drawn from assets/js/data.js',
 'write-title': 'Contact form',
 'How to find the offices': 'Pictures of both offices',
 'ts-title': 'Type sizes',
 'colour-title': 'Colours',
 'prose-title': 'Running text',
 'btn-title': 'Buttons',
 'form-title': 'Form',
 'table-title': 'Table',
 'acc-title': 'Questions that open and close'}

NAV = [('index.html', 'Home'), ('portfolio.html', 'Work'), ('products.html', 'Shop'), ('about.html', 'About'), ('contact.html', 'Contact')]
FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpath fill='%23fb255b' d='M0 0h32v32H0z'/%3E%3Cpath fill='%23111' d='M8 5h17v6H15v4h8v6h-8v11H8z'/%3E%3C/svg%3E"
ARROW = '<svg class="arrow" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 10.4h15L10.6 4H15l8 8-8 8h-4.400l6.400-6.400H2z"/></svg>'.replace('4.400', '4.4').replace('6.400', '6.4')


def ind(s, by):
    pad = ' ' * by
    return '\n'.join(pad + l if l.strip() else '' for l in s.strip('\n').split('\n'))


def pic(name, w, h, alt, cls='', lazy=True, prio=False):
    c = f' class="{cls}"' if cls else ''
    extra = ' loading="lazy" decoding="async"' if lazy else (' fetchpriority="high"' if prio else '')
    return (f'<picture>\n  <source srcset="img/{name}.avif" type="image/avif">\n'
            f'  <img{c} src="img/{name}.jpg" width="{w}" height="{h}" alt="{esc(alt)}"{extra}>\n</picture>')


def cover(p, cls='cover', lazy=True, alt=None):
    """A cover in its real proportions. Works for projects."""
    alt = p['alt'] if alt is None else alt
    if p.get('ext') == 'jpg':
        w = 960 if p['slug'] == 'slab' else 1440
        return pic(f'covers/{p["slug"]}', w, round(w * p['h'] / p['w']), alt, cls, lazy)
    extra = ' loading="lazy" decoding="async"' if lazy else ''
    return f'<img class="{cls}" src="img/covers/{p["slug"]}.svg" width="{p["w"]}" height="{p["h"]}" alt="{esc(alt)}"{extra}>'


def dims(p):
    return f'{p["w"]} × {p["h"]} mm'


def tiles(words, cols, cls='', grid=True, label=None):
    """Words set in the Halden tile alphabet, one per line, as an SVG."""
    rows, path = 1, ''
    for w in words:
        for x, y in cells(w)[0]:
            path += f'M{x + .03:.2f} {rows + y + .03:.2f}h.94v.94h-.94z'
        rows += 8
    g = ''
    if grid:
        g = '<path class="tile-grid" d="' + ''.join(f'M{x} 0v{rows}' for x in range(cols + 1)) + ''.join(f'M0 {y}h{cols}' for y in range(1, rows)) + '"/>'
    a = f'role="img" aria-label="{esc(label)}"' if label else 'aria-hidden="true"'
    return f'<svg class="tiles {cls}".strip() viewBox="0 0 {cols} {rows}" {a}>{g}<path fill="currentColor" d="{path}"/></svg>'.replace('".strip()', '"').replace('tiles "', 'tiles"')


def header(active):
    links = ''
    for href, name in NAV:
        cur = ' active" aria-current="page' if href == active else ''
        links += f'            <li class="nav-item"><a class="nav-link{cur}" href="{href}">{name}</a></li>\n'
    return f'''<a class="skip visually-hidden-focusable" href="#main">Skip to main content</a>

<div class="page-grid" aria-hidden="true">{'<i></i>' * 12}</div>

<header class="site-header">
  <nav class="navbar lg:navbar-expand" aria-label="Main">
    <a class="navbar-brand" href="index.html">Raster</a>
    <p class="site-tag">Graphic design studio<br>London and New York</p>
    <dialog class="drawer drawer-end nav-drawer" tabindex="-1" id="navDrawer" aria-labelledby="navDrawerLabel">
      <div class="drawer-header">
        <h2 class="drawer-title" id="navDrawerLabel">Menu</h2>
        <button type="button" class="btn-plain ms-auto" data-bs-dismiss="drawer">Close</button>
      </div>
      <div class="drawer-body">
        <ul class="nav navbar-nav">
{links.rstrip()}
        </ul>
      </div>
    </dialog>
    <div class="site-tools">
      <button class="btn-plain" type="button" id="themeToggle" aria-label="Dark mode"><span class="mode-dot" aria-hidden="true"></span></button>
      <button class="btn-plain" type="button" data-bs-toggle="drawer" data-bs-target="#basket" aria-controls="basket">Basket <span data-basket-count>0</span></button>
      <button class="btn-plain navbar-toggler" type="button" data-bs-toggle="drawer" data-bs-target="#navDrawer" aria-controls="navDrawer">Menu</button>
    </div>
  </nav>
</header>
'''


def footer():
    off = ''
    for o in OFFICES:
        off += f'''    <div class="span-3 mid-6">
      <h2 class="cap-title">{o['name']}</h2>
      <address>{'<br>'.join(o['address'])}</address>
      <p><a href="tel:{o['tel']}">{o['phone']}</a><br><a href="mailto:{o['email']}">{o['email']}</a></p>
    </div>
'''
    return f'''<footer class="site-footer">
  <div class="g">
{off.rstrip()}
    <nav class="span-3 mid-6" aria-label="Footer">
      <h2 class="cap-title">Pages</h2>
      <ul class="plain">
        <li><a href="portfolio.html">Work</a></li>
        <li><a href="products.html">Shop</a></li>
        <li><a href="about.html">About</a></li>
        <li><a href="contact.html">Contact</a></li>
        <li><a href="typography.html">Style sheet</a></li>
      </ul>
    </nav>
    <div class="span-3 mid-6">
      <h2 class="cap-title">Colophon</h2>
      <p>Set in Archivo, in one family from hairline to heavy. Printed on nothing.</p>
      <p>© <span data-year>2026</span> Raster</p>
    </div>
  </div>
  <p class="foot-word" aria-hidden="true">Raster</p>
</footer>

<dialog class="drawer drawer-end basket" tabindex="-1" id="basket" aria-labelledby="basketLabel">
  <div class="drawer-header">
    <h2 class="drawer-title" id="basketLabel">Basket</h2>
    <button type="button" class="btn-plain ms-auto" data-bs-dismiss="drawer">Close</button>
  </div>
  <div class="drawer-body">
    <p class="basket-empty" data-basket-empty>Nothing in here yet. <a href="products.html">Go to the shop</a></p>
    <ul class="basket-lines" data-basket-lines></ul>
  </div>
  <div class="basket-foot" data-basket-foot hidden>
    <dl class="sums">
      <div><dt>Goods</dt><dd data-basket-goods>£0</dd></div>
      <div><dt>Postage</dt><dd data-basket-postage>£{POSTAGE}</dd></div>
      <div class="sum-total"><dt>Total</dt><dd data-basket-total>£0</dd></div>
    </dl>
    <p class="small" data-basket-hint></p>
    <button class="btn-solid theme-primary btn-wide" type="button" data-basket-checkout>Check out</button>
    <p class="basket-note" data-basket-note role="status"></p>
  </div>
  <p class="visually-hidden" data-basket-live role="status"></p>
</dialog>
'''


FLAT = {'html', 'head', 'body', 'main', 'article'}
VOID = {'meta', 'link', 'img', 'input', 'br', 'source', 'hr'}


def tidy(html):
    """Two spaces per level, long drawings on lines of their own, a comment before each section."""
    html = re.sub(r'(<svg[^>]*>)(?=<path class="tile-grid"|<path fill="#\w+" d="M0 0h)(.*?)(</svg>)',
                  lambda m: '\n' + m[1] + '\n' + m[2].replace('/><', '/>\n<') + '\n' + m[3] + '\n', html)
    html = html.replace('</g><g transform', '</g>\n<g transform').replace('<g class="plan-dots"><g', '<g class="plan-dots">\n<g').replace('</g></g>', '</g>\n</g>')
    out, depth = [], 0
    for line in html.split('\n'):
        line = line.strip()
        tags = [(c, n.lower()) for c, n, a in re.findall(r'<(/?)([a-zA-Z][\w-]*)((?:"[^"]*"|[^">])*)>', line) if not a.endswith('/') and n.lower() not in VOID | FLAT]
        lead = len(re.match(r'(?:</[\w-]+>\s*)*', line)[0].split('</')) - 1 if not re.match(r'</(%s)>' % '|'.join(FLAT), line) else 0
        pad = '  ' * max(0, depth - lead)
        note = None
        if m := re.match(r'<(section|nav|dialog|header|footer|figure)\b([^>]*)>', line):
            name = re.search(r'aria-label(?:ledby)?="([^"]*)"', m[2])
            note = {'site-header': 'Header, the same on every page', 'site-footer': 'Footer, the same on every page', 'g case-photo': 'Large photograph', 'case-head': 'Title in tiles. For a title of your own, put plain text in the h1 and change its class to mega'}.get((re.search(r'class="(g case-photo|[\w-]+)', m[2]) or [0, ''])[1])
            if 'id="basket"' in m[2]:
                note = 'Basket, the same on every page, filled by assets/js/main.js'
            note = note or (SECTION.get(name[1]) if name else None)
        if note:
            out.append(f'{pad}<!-- {note} -->')
        out.append(pad + line if line else '')
        depth += sum(-1 if c else 1 for c, _ in tags)
    assert depth == 0, depth
    return '\n'.join(out)


def page(file, title, desc, body, cls=''):
    c = f' class="{cls}"' if cls else ''
    assert 80 <= len(desc) <= 155, (file, len(desc))
    html = f'''<!doctype html>
<html lang="en" data-bs-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#fb255b">
<link rel="icon" href="{FAVICON}">
<link rel="preload" href="assets/fonts/archivo-latin-variable.woff2" as="font" type="font/woff2" crossorigin>
<script>try{{var m=localStorage.getItem('bs6-theme');document.documentElement.dataset.bsTheme=m||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light')}}catch(e){{}}</script>
<link rel="stylesheet" href="assets/vendor/bootstrap6/css/bootstrap.min.css">
<link rel="stylesheet" href="assets/css/base.css">
<link rel="stylesheet" href="assets/css/style.css">
<script type="importmap">{{"imports": {{"bootstrap": "./assets/vendor/bootstrap6/js/bootstrap.bundle.min.js"}}}}</script>
</head>
<body{c}>

{header(file)}
<main id="main">

{body.strip(chr(10))}

</main>

{footer()}
<script type="module" src="assets/js/main.js"></script>
</body>
</html>
'''
    html = tidy(html)
    (ROOT / file).write_text(html)
    print(file, len(html) // 1024, 'KB')


def work_href(p):
    return p.get('page') or f'portfolio.html?work={p["slug"]}'


def work_fig(slug, cls, lazy=True):
    p = P[slug]
    return f'''<li class="{cls}">
  <a class="work-link" href="{work_href(p)}">
{ind(cover(p, lazy=lazy, alt=''), 4)}
    <span class="work-title">{p['name']}</span>
    <span class="work-meta"><span>{DNAME[p['d']]}</span> <span>{p['year']}</span> <span>{dims(p)}</span></span>
  </a>
</li>'''


# ------------------------------------------------------------------ home

def home():
    rows = ''
    for d in DISCIPLINES:
        count = sum(p['d'] == d['id'] for p in PROJECTS)
        rows += f'''    <li>
      <a class="offer g" href="portfolio.html?discipline={d['id']}">
        <span class="offer-name span-5">{d['plural']}</span>
        <span class="span-4 offer-text">{d['text']}</span>
        <span class="span-2 offer-facts">From {d['price']}<br>{d['time']}</span>
        <span class="span-1 offer-go">{count} <span class="offer-unit">projects</span> {ARROW}</span>
      </a>
    </li>
'''
    shop = ''
    for pid, size in (('two', 'A1'), ('say', 'A2'), ('chairs', 'A3')):
        x = next(p for p in PRODUCTS if p['id'] == pid)
        shop += f'''      <li class="scale-{size.lower()}">
        <a href="products.html#{pid}">
          <img class="cover" src="img/covers/{x['art']}.svg" width="594" height="841" alt="{esc(x['alt'])}" loading="lazy" decoding="async">
          <span class="cap"><b>{x['name']}</b> {size}, £{x['prices'][size]}</span>
        </a>
      </li>
'''
    offs = ''
    for o in OFFICES:
        offs += f'''    <div class="span-6 office-line" data-office="{o['id']}">
      <h3>{o['name']} <span data-time>--:--</span></h3>
      <p data-status>Monday to Friday, {o['open']} to {o['close']}</p>
      <p><a href="mailto:{o['email']}">{o['email']}</a><br><a href="tel:{o['tel']}">{o['phone']}</a></p>
    </div>
'''
    body = f'''
<section class="poster" aria-labelledby="poster-title">
  <div class="page-grid" aria-hidden="true">{'<i></i>' * 12}</div>
  <h1 class="poster-word" id="poster-title" aria-label="Raster"><span aria-hidden="true">Ras<br><span class="line-two">ter</span></span></h1>
  <p class="poster-cap poster-cap-1">Graphic design studio. <br>Since 2011.</p>
  <p class="poster-cap poster-cap-2">Identities, books, exhibitions and signage.</p>
  <div class="poster-photo">
{ind(pic('hero', 1100, 1467, 'Black and white portrait of a person looking up into the light', lazy=False, prio=True), 4)}
    <p class="poster-word poster-word-white" aria-hidden="true">Ras<br><span class="line-two">ter</span></p>
    <p class="poster-cap poster-cap-3">Offices in London<br>and New York</p>
    <a class="poster-cap poster-cap-4" href="#work">See the work</a>
  </div>
</section>

<section class="g band" aria-labelledby="size-title">
  <h2 class="display span-8" id="size-title">First we decide how big it is.</h2>
  <div class="span-3 from-10 lead-col">
    <p>A ticket is held at arm’s length. A pier sign is read from a moving boat. Almost everything else about a piece of design follows from that distance, so size is the first thing we agree with you, before type and long before colour.</p>
    <p>That is also why every piece on this site is shown in its real proportions, with its measurements beside it.</p>
  </div>
  <figure class="iso span-9" aria-label="Paper sizes from A2 to A6 nested inside a sheet of A1, with what the studio prints on each">
    <div class="iso-sheet">
      <div class="iso-a2"><b>A2</b><span>Concert poster</span></div>
      <div class="iso-a3"><b>A3</b><span>Exhibition plan</span></div>
      <div class="iso-a4"><b>A4</b><span>Type specimen</span></div>
      <div class="iso-a5"><b>A5</b><span>Programme</span></div>
      <div class="iso-a6"><b>A6</b><span>Ticket</span></div>
      <div class="iso-a7"></div>
    </div>
  </figure>
  <p class="span-3 cap iso-note">One sheet of A1, 594 × 841 mm, folded in half until it is a ticket. Each size keeps the proportions of the one before.</p>
</section>

<section class="band" id="work" aria-labelledby="work-title">
  <div class="g">
    <h2 class="display span-8" id="work-title">Selected work</h2>
    <p class="span-3 from-10 more"><a href="portfolio.html">All {len(PROJECTS)} projects {ARROW}</a></p>
  </div>
  <ul class="g wall">
{ind(work_fig('eastwater-ferry', 'span-7'), 4)}
{ind(work_fig('weight', 'span-3 from-9 mid-6'), 4)}
{ind(work_fig('low-water', 'span-3 from-2 mid-6'), 4)}
{ind(work_fig('quarter', 'span-3 from-5 mid-6 drop'), 4)}
{ind(work_fig('nocturne', 'span-4 from-9 mid-6'), 4)}
{ind(work_fig('night-shift', 'span-6 from-1 rise'), 4)}
{ind(work_fig('loud-paper', 'span-3 from-8 mid-6'), 4)}
  </ul>
</section>

<section class="field-ink" aria-labelledby="halden-title">
  <div class="g band">
    <div class="span-8">{tiles(['Halden', 'Baths'], 36)}</div>
    <div class="span-3 from-10 end">
      <h2 class="h-mid" id="halden-title">Signs made of the pool’s own tile</h2>
      <p>Halden Baths opened in 1934 and closed for repairs in 2022. We drew an alphabet on its 50 mm tile, so the same tilers who mended the walls could build the signs.</p>
      <p class="more"><a href="portfolio-single.html">Read the case {ARROW}</a></p>
    </div>
  </div>
</section>

<section class="band" aria-labelledby="offer-title">
  <div class="g">
    <h2 class="display span-8" id="offer-title">Four things we make</h2>
    <p class="span-3 from-10 cap end">Prices are for our work and leave out printing and making, which we quote from three suppliers.</p>
  </div>
  <ul class="offers">
{rows.rstrip()}
  </ul>
</section>

<section class="g band" aria-labelledby="shop-title">
  <div class="span-4 shop-intro">
    <h2 class="display" id="shop-title">Shop</h2>
    <p>Posters in three sizes, the books we have designed and two type specimens. Drawn here to scale with each other.</p>
    <p class="more"><a href="products.html">Go to the shop {ARROW}</a></p>
  </div>
  <div class="span-8">
    <ul class="scale-row">
{shop.rstrip()}
    </ul>
  </div>
</section>

<section class="band" aria-labelledby="talk-title">
  <div class="g">
    <h2 class="display span-9" id="talk-title">Tell us how far away people will be standing.</h2>
    <p class="span-3 cap end">Write to whichever office is awake. Both read everything.</p>
  </div>
  <div class="g office-lines">
{offs.rstrip()}
  </div>
</section>
'''
    page('index.html', 'Raster, graphic design studio in London and New York',
         'Raster designs identities, books, exhibitions and signage from offices in London and New York. See the work, the prices and the shop.', body, 'is-home')


# ------------------------------------------------------------------ work

def portfolio():
    items = ''
    for i, p in enumerate(PROJECTS):
        mid = 'mid-12' if p['span'] == 6 else 'mid-6'
        items += f'''    <li class="work-item span-{p['span']} {mid}" data-slug="{p['slug']}" data-discipline="{p['d']}">
      <a class="work-link" href="{work_href(p)}">
        <span class="work-cover">
{ind(cover(p, lazy=i > 2, alt=''), 10)}
        </span>
        <span class="work-title">{p['name']}</span>
        <span class="work-meta"><span>{DNAME[p['d']]}</span> <span>{p['year']}</span> <span>{dims(p)}</span></span>
      </a>
    </li>
'''
    years = sorted({p['year'] for p in PROJECTS}, reverse=True)
    btn = lambda k, v, t, on=False: f'<button type="button" class="pick" data-{k}="{v}" aria-pressed="{"true" if on else "false"}">{t}</button>'
    disc = ''.join('\n        ' + btn('set-discipline', d['id'], d['name']) for d in DISCIPLINES)
    yrs = ''.join('\n        ' + btn('set-year', y, y) for y in years)
    first = PROJECTS[0]
    body = f'''
<section class="g page-head" aria-labelledby="page-title">
  <h1 class="mega span-10" id="page-title">Work</h1>
  <p class="span-2 mega-count" aria-hidden="true" data-work-number>{len(PROJECTS)}</p>
</section>

<section aria-label="Projects">
  <div class="g filters">
    <div class="span-5 filter" role="group" aria-label="Discipline">
      <span class="filter-name" aria-hidden="true">Discipline</span>
      <div class="picks">
        {btn('set-discipline', 'all', 'All', True)}{disc}
      </div>
    </div>
    <div class="span-5 filter" role="group" aria-label="Year">
      <span class="filter-name" aria-hidden="true">Year</span>
      <div class="picks">
        {btn('set-year', 'all', 'All', True)}{yrs}
      </div>
    </div>
    <div class="span-2 filter" role="group" aria-label="View">
      <span class="filter-name" aria-hidden="true">View</span>
      <div class="picks">
        {btn('set-view', 'grid', 'Grid', True)}
        {btn('set-view', 'index', 'Index')}
      </div>
    </div>
  </div>
  <p class="visually-hidden" role="status" data-work-status></p>

  <div class="work" data-work data-view="grid">
    <ul class="g work-list">
{items.rstrip()}
    <li class="work-yours span-6" data-work-yours>
      <a href="contact.html">
        <span class="work-title">Space for yours</span>
        <span>We take on about ten projects a year. Tell us the size {ARROW}</span>
      </a>
    </li>
    </ul>
    <div class="work-preview" data-work-preview aria-hidden="true">
      <img src="img/covers/{first['slug']}.svg" width="{first['w']}" height="{first['h']}" alt="">
      <p class="cap"></p>
    </div>
  </div>
  <div class="g work-none" data-work-none hidden>
    <p class="display span-9">Nothing under that heading.</p>
    <p class="span-3 end"><button type="button" class="btn-solid theme-primary" data-work-clear>Show all {len(PROJECTS)} projects</button></p>
  </div>
</section>

<dialog class="dialog work-dialog" id="workDialog" tabindex="-1" aria-labelledby="workDialogTitle">
  <div class="work-dialog-art" data-dialog-art></div>
  <div class="work-dialog-text">
    <button type="button" class="btn-plain work-dialog-close" data-bs-dismiss="dialog">Close</button>
    <h2 class="h-big" id="workDialogTitle" data-dialog-title></h2>
    <p class="lead-text" data-dialog-text></p>
    <dl class="facts" data-dialog-facts></dl>
    <p class="more"><a href="contact.html" data-dialog-ask>Ask about something similar {ARROW}</a></p>
    <div class="work-dialog-nav">
      <button type="button" class="btn-outline theme-inverse" data-dialog-step="-1">Previous</button>
      <button type="button" class="btn-outline theme-inverse" data-dialog-step="1">Next</button>
    </div>
  </div>
</dialog>
'''
    page('portfolio.html', 'Work: identities, books, exhibitions, signage. Raster',
         f'{len(PROJECTS)} projects by Raster, from pier signs to paperbacks. Filter by discipline and year, or read them as an index with sizes.', body)


# ------------------------------------------------------------------ case study

SCHEDULE = [
    ('Fascia letters', '6000 × 850 mm', '120 × 17', 1, 'Street front'),
    ('Direction sign', '1800 × 450 mm', '36 × 9', 14, 'Hall and corridors'),
    ('Depth panel', '900 × 1200 mm', '18 × 24', 8, 'Pool sides'),
    ('Room sign', '450 × 450 mm', '9 × 9', 26, 'Doors'),
    ('Fire and safety', 'By regulation', 'Enamel plate', 15, 'All rooms'),
]


def mini(word, cols, rows, fg, bg, x0=1, y0=1, label=''):
    c, _ = cells(word)
    path = ''.join(f'M{x + x0 + .03:.2f} {y + y0 + .03:.2f}h.94v.94h-.94z' for x, y in c)
    g = ''.join(f'M{x} 0v{rows}' for x in range(1, cols)) + ''.join(f'M0 {y}h{cols}' for y in range(1, rows))
    return f'<svg viewBox="0 0 {cols} {rows}" role="img" aria-label="{label}"><path fill="{bg}" d="M0 0h{cols}v{rows}H0z"/><path class="tile-grid" d="{g}"/><path fill="{fg}" d="{path}"/></svg>'


def plan():
    pts = [(1, 60, 235), (2, 175, 235), (3, 175, 90), (4, 420, 190), (5, 790, 190)]
    lanes = ''.join(f'<path d="M280 {y}h390"/>' for y in (118, 156, 194, 232, 270))
    dots = ''.join(f'<g transform="translate({x} {y})"><path class="plan-dot" d="M-17-17h34v34h-34z"/><text y="6">{n}</text></g>' for n, x, y in pts)
    return f'''<svg class="plan" viewBox="0 0 900 380" role="img" aria-label="Floor plan of the baths with five marked places: entrance, ticket hall, changing rooms, main pool and learner pool">
  <path class="plan-wall" d="M20 20h860v340H20zM240 20v90M240 160v60M240 270v90M700 20v110M700 200v160M20 170h100M190 170h50"/>
  <path class="plan-water" d="M280 80h390v228H280zM735 100h110v180H735z"/>
  <g class="plan-lane">{lanes}</g>
  <path class="plan-gap" d="M20 215v45"/>
  <g class="plan-dots">{dots}</g>
</svg>'''


def single():
    p = P['halden-baths']
    rows = ''.join(f'''          <tr>
            <th scope="row">{n}</th>
            <td data-cell="Size">{s}</td>
            <td data-cell="Tiles">{t}</td>
            <td data-cell="Where">{w}</td>
            <td data-cell="Number" class="num">{c}</td>
          </tr>
''' for n, s, t, c, w in SCHEDULE)
    total = sum(r[3] for r in SCHEDULE)
    assert total == 64
    nxt = P['eastwater-ferry']
    body = f'''
<article>
<header class="case-head">
  <h1 class="case-title">{tiles(['Halden', 'Baths'], 36, label='Halden Baths')}</h1>
</header>

<section class="g band case-intro" aria-label="Summary">
  <p class="lead-big span-7">A swimming pool from 1934 gets {total} new signs, built by its own tilers out of its own tile. They are red because everything else in the room is blue.</p>
  <dl class="facts span-4 from-9">
    <div><dt>Client</dt><dd>{p['client']}</dd></div>
    <div><dt>Place</dt><dd>South London</dd></div>
    <div><dt>Discipline</dt><dd><a href="portfolio.html?discipline=signage">Signage</a></dd></div>
    <div><dt>Time</dt><dd>March 2024 to June 2025</dd></div>
    <div><dt>Unit</dt><dd>One tile, 50 × 50 mm</dd></div>
    <div><dt>Team</dt><dd>Maren Achterberg, Oluchi Brandt, Sunniva Pell</dd></div>
  </dl>
</section>

<figure class="g case-photo">
  <div class="span-9 from-1">
{ind(pic('pool', 1600, 1067, 'Corner of an indoor pool with pale tiles, a handrail and a lifebuoy, blue water below', lazy=False), 4)}
  </div>
  <figcaption class="span-3 cap end">The learner pool on our first visit. Pale blue walls, blue water, blue light. Any blue sign would have been one more wall.</figcaption>
</figure>

<section class="g band" aria-labelledby="brief-title">
  <h2 class="display span-6" id="brief-title">What was wrong with the old signs</h2>
  <div class="span-5 from-8 prose-col">
    <p>They fell off. Over ninety years the baths had tried painted wood, plastic letters and printed film. Steam lifted all of them within a few winters, and by the time the building closed in 2022 the staff were writing the depths on paper and laminating it.</p>
    <p>The walls were the one thing that had held. The trust was already paying a team of tilers to repair them, so we asked what the signs would look like if the tilers made those too.</p>
    <p>That gave us the format. Every sign is a whole number of tiles wide and high, nothing is cut, and any broken piece can be replaced from the box in the plant room.</p>
  </div>
</section>

<section class="field-hot" aria-labelledby="set-title">
  <div class="g band setter" data-setter>
    <h2 class="display span-8" id="set-title">Forty characters, five by seven</h2>
    <form class="span-4 end" data-setter-form>
      <label for="setterInput">Set your own word</label>
      <input class="form-control" id="setterInput" type="text" maxlength="12" value="Deep end" autocomplete="off" spellcheck="false" aria-describedby="setterFacts">
    </form>
    <div class="span-12 setter-out" data-setter-out>{tiles(['Deep end'], 45)}</div>
    <p class="span-8" id="setterFacts" data-setter-facts role="status">{cells("Deep end")[1] * .05:.2f} m wide and 0.35 m high, made of {len(cells("Deep end")[0])} tiles.</p>
    <p class="span-4">Letters, figures and . ! ? &gt; are in the set. The alphabet is sold as a <a href="products.html#halden-tile">specimen in the shop</a>.</p>
  </div>
</section>

<section class="g band" aria-labelledby="signs-title">
  <h2 class="display span-7" id="signs-title">Three sizes do all the work</h2>
  <p class="span-4 from-9 end">Drawn here to scale with each other. The depth panel is as wide as a doorway, because a child in the water should be able to read it without glasses.</p>
  <ul class="sign-row span-12">
    <li class="sign-wide">{mini('Pool >', 36, 9, '#f6f5f2', '#fb255b', 2, label='Direction sign, Pool with an arrow to the right')}<p class="cap"><b>Direction sign</b> 1800 × 450 mm</p></li>
    <li class="sign-tall"><img src="img/covers/halden-baths.svg" width="900" height="1200" alt="Depth panel, 1.8 metres" loading="lazy" decoding="async"><p class="cap"><b>Depth panel</b> 900 × 1200 mm</p></li>
    <li class="sign-square">{mini('6', 9, 9, '#f6f5f2', '#111111', 2, 1, 'Room sign with the figure 6')}<p class="cap"><b>Room sign</b> 450 × 450 mm</p></li>
  </ul>
</section>

<section class="band" aria-labelledby="plan-title">
  <div class="g">
    <h2 class="display span-8" id="plan-title">Where people stopped</h2>
    <p class="span-4 end">We followed thirty visitors who had never been inside and marked each place where they slowed down. Those five places got the signs first.</p>
  </div>
  <div class="g plan-wrap">
    <div class="span-8">
{ind(plan(), 6)}
    </div>
    <ol class="plan-key span-4">
      <li><b>Entrance.</b> Two identical doors. The fascia now ends in an arrow over the one that opens.</li>
      <li><b>Ticket hall.</b> Everybody asked where to pay. The sign is behind the desk and faces the door.</li>
      <li><b>Changing rooms.</b> Numbers and not names, so they can be reassigned on busy days.</li>
      <li><b>Main pool.</b> 25 metres, 0.9 m to 1.8 m deep. Six depth panels, three on each side.</li>
      <li><b>Learner pool.</b> 0.6 m to 0.9 m deep. Two panels, hung at the eye level of a six-year-old.</li>
    </ol>
  </div>
</section>

<section class="g band" aria-labelledby="schedule-title">
  <h2 class="h-big span-4" id="schedule-title">Sign schedule</h2>
  <div class="span-8">
    <div class="table-responsive">
      <table class="table md:table-stacked">
        <thead>
          <tr><th scope="col">Type</th><th scope="col">Size</th><th scope="col">Tiles</th><th scope="col">Where</th><th scope="col" class="num">Number</th></tr>
        </thead>
        <tbody>
{rows.rstrip()}
          <tr class="table-total">
            <th scope="row">All signs</th>
            <td></td>
            <td></td>
            <td></td>
            <td data-cell="Number" class="num">{total}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</section>

<section class="g band" aria-labelledby="after-title">
  <h2 class="h-big span-4" id="after-title">One year on</h2>
  <blockquote class="quote span-8">
    <p>We have lost four tiles since we opened. The caretaker put new ones in before breakfast. Nobody has asked me how deep the water is since June.</p>
    <footer class="cap">Priya Osei, pool manager, Halden Baths Trust</footer>
  </blockquote>
</section>
</article>

<nav class="next-case" aria-label="Next project">
  <a class="g" href="{work_href(nxt)}">
    <span class="span-2 cap">Next project</span>
    <span class="span-6 display">{nxt['name']}</span>
    <span class="span-4 next-art"><img src="img/covers/{nxt['slug']}.svg" width="{nxt['w']}" height="{nxt['h']}" alt="" loading="lazy" decoding="async"></span>
  </a>
</nav>
'''
    page('portfolio-single.html', 'Halden Baths, signage made of tile. Raster',
         f'How Raster drew an alphabet on a 50 mm tile and built {total} signs for a 1934 swimming pool, with the plan and the full schedule.', body)


# ------------------------------------------------------------------ shop

def product_poster(x):
    opts = ''
    for i, (s, price) in enumerate(x['prices'].items()):
        opts += f'''          <label class="btn-check btn-outline theme-inverse" for="{x['id']}-{s}"><input type="radio" name="{x['id']}-format" id="{x['id']}-{s}" value="{s}" autocomplete="off"{' checked' if s == 'A2' else ''}>{s}</label>
'''
    return f'''    <li class="product span-4 mid-6" id="{x['id']}" data-product="{x['id']}" data-format="A2">
      <div class="stage"><img src="img/covers/{x['art']}.svg" width="594" height="841" alt="{esc(x['alt'])}" loading="lazy" decoding="async"></div>
      <h3 class="product-name">{x['name']} <span data-price>£{x['prices']['A2']}</span></h3>
      <p>{x['text']}</p>
      <fieldset>
        <legend class="cap">Format: <span data-size>{SIZES['A2']}</span></legend>
        <div class="formats">
{opts.rstrip()}
        </div>
      </fieldset>
      <button type="button" class="btn-solid theme-primary btn-wide" data-add>Add to basket<span class="visually-hidden">: {x['name']}</span></button>
    </li>
'''


def product_book(x):
    size, price = next(iter(x['prices'].items()))
    ext = x.get('ext', 'svg')
    w, h = [int(v) for v in size.replace(' mm', '').split(' × ')]
    img = f'<img src="img/covers/{x["art"]}.svg" width="{w}" height="{h}" alt="{esc(x["alt"])}" loading="lazy" decoding="async">' if ext == 'svg' else \
        f'<picture><source srcset="img/covers/{x["art"]}.avif" type="image/avif"><img src="img/covers/{x["art"]}.jpg" width="960" height="1200" alt="{esc(x["alt"])}" loading="lazy" decoding="async"></picture>'
    return f'''    <li class="book g" id="{x['id']}" data-product="{x['id']}" data-format="{size}">
      <div class="span-2 from-1 book-art size-{w}">{img}</div>
      <h3 class="span-4 h-big">{x['name']}</h3>
      <p class="span-3">{x['text']}<br>{size}</p>
      <p class="span-1 book-price" data-price>£{price}</p>
      <div class="span-2 book-add"><button type="button" class="btn-solid theme-primary btn-wide" data-add>Add to basket<span class="visually-hidden">: {x['name']}</span></button></div>
    </li>
'''


def products():
    posters = ''.join(product_poster(x) for x in PRODUCTS if x['group'] == 'posters')
    books = ''.join(product_book(x) for x in PRODUCTS if x['group'] == 'books')
    specs = ''.join(product_book(x) for x in PRODUCTS if x['group'] == 'specimens')
    body = f'''
<section class="field-hot shop-head" aria-labelledby="page-title">
  <div class="g">
    <h1 class="mega span-8" id="page-title">Shop</h1>
    <div class="span-4 end shop-notes">
      <p>Printed in the same two workshops that print our client work, and packed on Thursdays by Leila Moss.</p>
      <ul class="plain">
        <li><a href="#posters">Posters, from £18</a></li>
        <li><a href="#books">Books, from £24</a></li>
        <li><a href="#specimens">Type specimens, £9</a></li>
      </ul>
    </div>
  </div>
</section>

<section class="band" id="posters" aria-labelledby="posters-title">
  <div class="g">
    <h2 class="display span-8" id="posters-title">Posters</h2>
    <p class="span-4 end">Six designs, three formats. Choose one and the poster changes size against the sheet: the empty outline is always A1.</p>
  </div>
  <ul class="g products">
{posters.rstrip()}
  </ul>
</section>

<section class="band" id="books" aria-labelledby="books-title">
  <div class="g">
    <h2 class="display span-8" id="books-title">Books</h2>
    <p class="span-4 end">Books we designed for other people. We keep a few cartons of each.</p>
  </div>
  <ul class="books">
{books.rstrip()}
  </ul>
</section>

<section class="band" id="specimens" aria-labelledby="specimens-title">
  <div class="g">
    <h2 class="display span-9" id="specimens-title">Type specimens</h2>
  </div>
  <ul class="books">
{specs.rstrip()}
  </ul>
</section>

<section class="g band terms" aria-labelledby="terms-title">
  <h2 class="h-big span-4" id="terms-title">Post and returns</h2>
  <dl class="facts span-8">
    <div><dt>Postage</dt><dd>£{POSTAGE} for any order in the UK or the US, nothing from £{POSTAGE_FREE}. US orders leave from Brooklyn and are charged in pounds.</dd></div>
    <div><dt>Packing</dt><dd>A3 goes flat between boards. A2 and A1 are rolled, with the print on the outside so that it lies down when you open it.</dd></div>
    <div><dt>Time</dt><dd>Posted on the next Thursday. A1 is printed to order and takes a week longer.</dd></div>
    <div><dt>Returns</dt><dd>30 days, for any reason. If a corner arrived bent, keep the print and tell us; we send another.</dd></div>
  </dl>
</section>
'''
    page('products.html', 'Shop: posters, books and type specimens. Raster',
         'Posters in A3, A2 and A1 from £18, books designed by the studio and two type specimens. Choose a format and see it to scale.', body)


# ------------------------------------------------------------------ about

def about():
    years = [
        (2011, 'One room', 'Idris Quayle and Maren Achterberg rent the room above a picture framer in Peckham and buy a proofing press for less than the van that moved it.'),
        (2014, 'First signs', 'A library asks for a poster about where things are. It turns out to need signs. We learn how to read a floor plan.'),
        (2018, 'Second table', 'Noor Haddad opens the New York office to finish the signs of a hospital, and stays.'),
        (2021, 'The shop', 'Too many good press sheets in the plan chest. We number them and sell them.'),
        (2025, 'Halden Baths', 'Sixty-four signs made of tile. The job we now show first when someone asks what we mean by format.'),
    ]
    yrs = ''.join(f'''    <li class="g year">
      <span class="year-n span-5">{y}</span>
      <h3 class="span-2">{t}</h3>
      <p class="span-4 from-9">{x}</p>
    </li>
''' for y, t, x in years)
    steps = [
        ('Measure', 'Week one', 'We visit, with a tape and a camera. You get two pages: who reads this, from how far away, for how long, and the size that follows.'),
        ('Draw one thing', 'Weeks two to four', 'One proposal and not three. If it is wrong we find out why together, which is quicker than choosing the least bad of a set.'),
        ('Make it at full size', 'Before you decide', 'Nothing is approved on a screen. Posters go on a wall across the street, books are bound blank, signs are taped up in the corridor.'),
        ('Stand at the press', 'On the day', 'One of us is there when it is printed, fired or installed. The rest of the studio hears about it at length.'),
    ]
    stp = ''.join(f'''    <li class="step span-3 mid-6">
      <p class="cap">{w}</p>
      <h3 class="h-mid">{t}</h3>
      <p>{x}</p>
    </li>
''' for t, w, x in steps)
    ppl = ''.join(f'''    <li class="span-4 mid-6 person">
{ind(pic(x['img'], 720, 900, x['alt']), 6)}
      <h3 class="h-mid">{x['name']}</h3>
      <p class="cap">{x['role']}, {x['office']}</p>
      <p>{x['text']}</p>
    </li>
''' for x in PARTNERS)
    team = ''.join(f'''      <li><b>{n}</b><span>{r}</span><span>{o}</span></li>
''' for n, r, o in TEAM)
    body = f'''
<section class="about-head" aria-labelledby="page-title">
  <div class="g">
    <h1 class="huge span-12" id="page-title">Nine people, two tables.</h1>
  </div>
  <div class="g about-top">
    <div class="span-8 about-photo">
{ind(pic('studio', 1600, 1067, 'Work table with colour samples in small trays, wrapped models on a cutting mat and hands holding a pencil', lazy=False, prio=True), 6)}
    </div>
    <div class="span-4 field-hot about-note">
      <p class="lead-text">Raster is a graphic design studio. We make identities, books, exhibitions and signage for people who will have to live with them.</p>
      <p>There is one large table in London and one in New York. Whatever is on the table is what the whole office is working on.</p>
    </div>
  </div>
</section>

<section class="band" aria-labelledby="how-title">
  <div class="g"><h2 class="display span-9" id="how-title">How a job goes</h2></div>
  <ol class="g steps">
{stp.rstrip()}
  </ol>
</section>

<section class="band" aria-labelledby="people-title">
  <div class="g">
    <h2 class="display span-8" id="people-title">Who you will meet</h2>
    <p class="span-4 end">A partner leads every project and stays until it is finished. There are no account managers.</p>
  </div>
  <ul class="g people">
{ppl.rstrip()}
  </ul>
  <div class="g">
    <ul class="team span-12">
{team.rstrip()}
    </ul>
  </div>
</section>

<section class="field-ink" aria-labelledby="no-title">
  <div class="g band">
    <h2 class="display span-5" id="no-title">We say no to</h2>
    <ul class="noes span-7">
      <li>Free pitches. We will show you old work and talk for an hour instead.</li>
      <li>Logos on their own. A mark without a use has no size.</li>
      <li>Anything due in under four weeks.</li>
      <li>Gambling, tobacco and party politics.</li>
    </ul>
  </div>
</section>

<section class="band" aria-labelledby="years-title">
  <div class="g"><h2 class="display span-9" id="years-title">Since 2011</h2></div>
  <ol class="years">
{yrs.rstrip()}
  </ol>
</section>

<section class="g band" aria-labelledby="jobs-title">
  <h2 class="h-big span-4" id="jobs-title">Work here</h2>
  <div class="span-5">
    <p class="lead-text">Two paid placements a year, one in each office, three months each. Send three pieces of work and the size of each, in millimetres.</p>
    <p class="more"><a href="contact.html">Write to us {ARROW}</a></p>
  </div>
</section>
'''
    page('about.html', 'About: nine people, two tables. Raster',
         'Nine people in London and New York who make identities, books, exhibitions and signage. How a job goes, who you meet and what we turn down.', body)


# ------------------------------------------------------------------ contact

def contact():
    offs = ''
    for o in OFFICES:
        offs += f'''  <section class="office" data-office="{o['id']}" aria-labelledby="{o['id']}-title">
    <div class="office-top">
      <h2 class="h-big" id="{o['id']}-title">{o['name']}</h2>
      <p class="office-status" data-status>Monday to Friday, {o['open']} to {o['close']}</p>
    </div>
    <p class="clock"><time data-time>--:--</time></p>
    <div class="office-info">
      <address>{'<br>'.join(o['address'])}</address>
      <p><a href="tel:{o['tel']}">{o['phone']}</a><br><a href="mailto:{o['email']}">{o['email']}</a></p>
      <p>Monday to Friday<br>{o['open']} to {o['close']}</p>
    </div>
  </section>
'''
    pics = ''
    for i, o in enumerate(OFFICES):
        pics += f'''  <figure class="span-4{' from-7' if i else ''} mid-6">
{ind(pic(o['photo'], 900, 1125, o['photo_alt']), 4)}
    <figcaption class="cap"><b>{o['name']}</b> {o['note']}</figcaption>
  </figure>
'''
    opts = ''.join(f'\n          <option value="{d["id"]}">{d["plural"]}, from {d["price"]}</option>' for d in DISCIPLINES)
    ticks = ''.join(f'<span style="--h:{h}">{h:02d}</span>' for h in range(0, 24, 3))
    body = f'''
<h1 class="visually-hidden">Contact Raster in London and New York</h1>
<div class="offices">
{offs.rstrip()}
</div>

<section class="g band" aria-labelledby="hours-title">
  <h2 class="h-big span-4" id="hours-title">When both are open</h2>
  <div class="span-8 hours" data-hours>
    <div class="hours-axis" aria-hidden="true">{ticks}</div>
    <div class="hours-row"><span class="hours-name">London</span><span class="hours-track"><i data-bar="london" style="--a:9.5;--b:18"></i></span></div>
    <div class="hours-row"><span class="hours-name">New York</span><span class="hours-track"><i data-bar="new-york" style="--a:14;--b:22.5"></i></span></div>
    <span class="hours-now" data-now aria-hidden="true" hidden></span>
    <p data-overlap>Both offices are open from 14:00 to 18:00 in London, which is 09:00 to 13:00 in New York.</p>
    <p class="cap">The scale shows London time. Both offices close on public holidays.</p>
  </div>
</section>

<section class="g band" id="write" aria-labelledby="write-title">
  <div class="span-4">
    <h2 class="display" id="write-title">Write to us</h2>
    <p>Three lines are enough. Somebody answers within two working days, usually with a question about size.</p>
  </div>
  <form class="span-7 from-6 form" data-demo-form data-bs-validate novalidate>
    <div class="form-field">
      <label class="form-label" for="cName">Your name</label>
      <input class="form-control" id="cName" name="name" type="text" autocomplete="name" required>
      <div class="invalid-feedback">Please tell us your name.</div>
    </div>
    <div class="form-field">
      <label class="form-label" for="cEmail">Email</label>
      <input class="form-control" id="cEmail" name="email" type="email" autocomplete="email" required>
      <div class="invalid-feedback">We need a full address, such as name@example.com.</div>
    </div>
    <div class="form-field">
      <label class="form-label" for="cWhat">What is it?</label>
      <select class="form-control form-control-caret" id="cWhat" name="discipline" required>
          <option value="">Choose one</option>{opts}
          <option value="shop">A question about a shop order</option>
          <option value="other">Something else</option>
      </select>
      <div class="invalid-feedback">Choose the nearest one, or something else.</div>
    </div>
    <div class="form-field">
      <label class="form-label" for="cSize">How big is it, if you know?</label>
      <input class="form-control" id="cSize" name="size" type="text" autocomplete="off" placeholder="A poster, a book, eleven floors">
    </div>
    <fieldset class="form-wide">
      <legend class="form-label">Which office?</legend>
      <div class="formats">
        <label class="btn-check btn-outline theme-inverse" for="oLondon"><input type="radio" name="office" id="oLondon" value="london" checked>London</label>
        <label class="btn-check btn-outline theme-inverse" for="oNewYork"><input type="radio" name="office" id="oNewYork" value="new-york">New York</label>
      </div>
    </fieldset>
    <div class="form-field form-wide">
      <label class="form-label" for="cText">Message</label>
      <textarea class="form-control" id="cText" name="message" rows="5" minlength="20" required></textarea>
      <div class="invalid-feedback">A sentence or two, please: at least 20 characters.</div>
    </div>
    <div class="form-wide">
      <button class="btn-solid theme-primary btn-large" type="submit" data-done-text="Demo: nothing was sent">Send</button>
    </div>
  </form>
</section>

<section class="g band contact-pics" aria-label="How to find the offices">
{pics.rstrip()}
</section>
'''
    page('contact.html', 'Contact: London and New York. Raster',
         'Local time and opening hours of both Raster offices, London and New York, with addresses, phone numbers and a form for new work.', body)


# ------------------------------------------------------------------ style sheet

def typography():
    sizes = [('Mega', 'mega', 'Work', 'Page names, one word'), ('Huge', 'huge', 'Two tables', 'Page names, a sentence'), ('Display', 'display', 'How a job goes', 'Section headings'),
             ('Big', 'h-big', 'Post and returns', 'Smaller sections, books'), ('Middle', 'h-mid', 'Stand at the press', 'Steps, people'), ('Lead', 'lead-text', 'Size is the first thing we agree with you.', 'First paragraph'),
             ('Text', '', 'A ticket is held at arm’s length. A pier sign is read from a moving boat.', 'Everything else'), ('Caption', 'cap', '1200 × 800 mm, enamelled steel', 'Measurements, notes')]
    scale = ''.join(f'''    <li class="g">
      <p class="span-2 cap"><b>{n}</b>{'<br><code>.' + c + '</code>' if c else ''}<br>{u}</p>
      <p class="span-10 scale-sample{' ' + c if c else ''}">{t}</p>
    </li>
''' for n, c, t, u in sizes)
    colours = [('Hot', '--hot', 'oklch(64% 0.24 15)', 'sw-hot'), ('Ink', '--ink', '#111111', 'sw-ink'), ('Paper', '--paper', '#f6f5f2', 'sw-paper')]
    sw = ''.join(f'''    <li class="span-4 {c}"><b>{n}</b><code>{v}</code><code>{x}</code></li>
''' for n, v, x, c in colours)
    prow = ''.join(f'''            <tr><th scope="row">{d['plural']}</th><td data-cell="From">{d['price']}</td><td data-cell="Time">{d['time']}</td><td data-cell="Includes">{d['gets']}</td></tr>
''' for d in DISCIPLINES)
    body = f'''
<section class="g page-head" aria-labelledby="page-title">
  <h1 class="huge span-12" id="page-title">Style sheet</h1>
  <p class="lead-text span-5">The parts this site is built from. Copy any of them into a new page.</p>
</section>

<section class="band" aria-labelledby="ts-title">
  <div class="g"><h2 class="display span-9" id="ts-title">Type</h2></div>
  <ul class="scale">
{scale.rstrip()}
  </ul>
</section>

<section class="band" aria-labelledby="colour-title">
  <div class="g"><h2 class="display span-9" id="colour-title">Colour</h2></div>
  <ul class="g swatches">
{sw.rstrip()}
  </ul>
  <p class="g"><span class="span-6">Text on the hot colour is always ink. White is kept for letters taller than a thumb. All three are set at the top of <code>assets/css/style.css</code>.</span></p>
</section>

<section class="g band" aria-labelledby="prose-title">
  <h2 class="h-big span-4" id="prose-title">Running text</h2>
  <div class="span-6 prose-col">
    <h3>A heading inside a text</h3>
    <p>Lines stay under seventy characters. <a href="portfolio.html">Links are underlined</a>, <strong>strong words</strong> are heavier and <em>stressed words</em> lean. Paragraphs are separated by a space, never by an indent.</p>
    <ul>
      <li>Lists use a short rule in place of a bullet.</li>
      <li>They are for things, not for sentences cut in pieces.</li>
    </ul>
    <ol>
      <li>Measure.</li>
      <li>Draw one thing.</li>
      <li>Make it at full size.</li>
    </ol>
    <blockquote class="quote quote-small"><p>Nobody has asked me how deep the water is since June.</p><footer class="cap">Priya Osei, Halden Baths Trust</footer></blockquote>
  </div>
</section>

<section class="g band" aria-labelledby="btn-title">
  <h2 class="h-big span-4" id="btn-title">Buttons</h2>
  <div class="span-8 samples">
    <button type="button" class="btn-solid theme-primary" data-bs-toggle="drawer" data-bs-target="#basket">Open the basket</button>
    <a class="btn-solid theme-inverse" href="portfolio.html">See the work</a>
    <a class="btn-outline theme-inverse" href="products.html">Go to the shop</a>
    <button type="button" class="btn-solid theme-primary" disabled>Sold out</button>
    <span class="more"><a href="about.html">Text link with arrow {ARROW}</a></span>
  </div>
</section>

<section class="g band" aria-labelledby="form-title">
  <h2 class="h-big span-4" id="form-title">Form</h2>
  <form class="span-8 form" data-demo-form data-bs-validate novalidate>
    <div class="form-field">
      <label class="form-label" for="tName">Name</label>
      <input class="form-control" id="tName" type="text" autocomplete="name" required>
      <div class="invalid-feedback">Please tell us your name.</div>
    </div>
    <div class="form-field">
      <label class="form-label" for="tSize">Format</label>
      <select class="form-control form-control-caret" id="tSize">
        <option>A3</option>
        <option selected>A2</option>
        <option>A1</option>
      </select>
    </div>
    <div class="check-line form-wide">
      <input class="check" type="checkbox" id="tCheck" required>
      <label for="tCheck">I have measured it twice</label>
    </div>
    <div class="form-wide"><button class="btn-solid theme-primary" type="submit" data-done-text="Demo: nothing was sent">Try the form</button></div>
  </form>
</section>

<section class="g band" aria-labelledby="table-title">
  <h2 class="h-big span-4" id="table-title">Table</h2>
  <div class="span-8">
    <div class="table-responsive">
      <table class="table md:table-stacked">
        <thead><tr><th scope="col">Work</th><th scope="col">From</th><th scope="col">Time</th><th scope="col">Includes</th></tr></thead>
        <tbody>
{prow.rstrip()}
        </tbody>
      </table>
    </div>
  </div>
</section>

<section class="g band" aria-labelledby="acc-title">
  <h2 class="h-big span-4" id="acc-title">Questions</h2>
  <div class="span-8 accordion">
    <details class="accordion-item" open>
      <summary class="accordion-header">Do you print as well?<span class="accordion-icon" aria-hidden="true"></span></summary>
      <div class="accordion-body">No. We get three quotes, recommend one and stand next to the press. You pay the printer directly.</div>
    </details>
    <details class="accordion-item">
      <summary class="accordion-header">Who owns the drawings?<span class="accordion-icon" aria-hidden="true"></span></summary>
      <div class="accordion-body">You do, once the last invoice is paid. We keep the right to show the work.</div>
    </details>
    <details class="accordion-item">
      <summary class="accordion-header">Can we start with something small?<span class="accordion-icon" aria-hidden="true"></span></summary>
      <div class="accordion-body">Yes. A ticket is 105 × 148 mm and has started several long friendships.</div>
    </details>
  </div>
</section>
'''
    page('typography.html', 'Style sheet: type, colour, buttons, forms. Raster',
         'The type scale, colours, buttons, form fields, table and accordion used on this site, ready to copy into a new page of your own.', body)


def notfound():
    body = f'''
<section class="field-hot lost" aria-labelledby="page-title">
  <div class="g">
    <h1 class="display span-7" id="page-title">This page was trimmed off.</h1>
    <div class="span-4 from-9">
      <p>It was outside the crop marks, or the address has a typing error in it. The rest of the sheet is fine.</p>
      <p class="lost-links"><a class="btn-solid theme-ink" href="index.html">Back to the start</a> <a class="btn-solid theme-ink" href="portfolio.html">See the work</a></p>
    </div>
  </div>
  <p class="lost-number" aria-hidden="true">404</p>
</section>
'''
    page('404.html', 'Page not found. Raster', 'This page does not exist, or not any more. Go back to the start of the Raster site or straight to the work of the studio.', body)


def js(v, by=0):
    """JavaScript as a person would write it: plain keys, short objects on one line."""
    if isinstance(v, dict):
        items = [f"{k if re.fullmatch(r'[A-Za-z_]+[0-9]?', k) else json.dumps(k, ensure_ascii=False)}: {js(x, by + 2)}" for k, x in v.items()]
        one = '{ ' + ', '.join(items) + ' }'
        return one if len(one) < 110 and '\n' not in one else '{\n' + ',\n'.join(' ' * (by + 2) + i for i in items) + '\n' + ' ' * by + '}'
    if isinstance(v, list):
        return '[\n' + ',\n'.join(' ' * (by + 2) + js(x, by + 2) for x in v) + '\n' + ' ' * by + ']'
    return json.dumps(v, ensure_ascii=False)


def data_js():
    projects = [{k: v for k, v in dict(slug=p['slug'], name=p['name'], discipline=DNAME[p['d']], id=p['d'], year=p['year'], size=dims(p), w=p['w'], h=p['h'], place=p['place'],
                                       client=p['client'], kind=p['kind'], text=p['text'], alt=p['alt'], src=f'img/covers/{p["slug"]}.{p.get("ext", "svg")}', page=p.get('page')).items() if v is not None} for p in PROJECTS]
    prods = {x['id']: dict(name=x['name'], src=f'img/covers/{x["art"]}.{x.get("ext", "svg")}', prices=x['prices']) for x in PRODUCTS}
    offices = [{k: o[k] for k in ('id', 'name', 'tz', 'open', 'close')} for o in OFFICES]
    alphabet = ',\n'.join(f'  {json.dumps(k)}: [\n' + ',\n'.join(f"    '{r}'" for r in rows) + '\n  ]' for k, rows in TILES.items())
    (ROOT / 'assets/js/data.js').write_text(f'''/* What the scripts need to know. The same names, sizes and prices also stand in the
   pages, so change both: README.md says where. */

/* One entry per project in portfolio.html, in the same order.
   slug  the data-slug of the project in the page, and the end of its address
   id    the discipline as the filter button spells it (data-set-discipline)
   w, h  proportions of the picture
   page  only for a project with a page of its own; the others open in the dialog */
export const PROJECTS = {js(projects)}

/* One entry per product in products.html. The key is its data-product.
   Prices in pounds, one per format. */
export const PRODUCTS = {js(prods)}

/* The three poster formats */
export const SIZES = {js(SIZES)}

/* Postage in pounds, and the order value from which it is free */
export const POSTAGE = {POSTAGE}
export const POSTAGE_FREE = {POSTAGE_FREE}

/* Opening hours, Monday to Friday, in the local time of each office */
export const OFFICES = {js(offices)}

/* The Halden tile alphabet. One string per row, # is a filled tile. */
export const TILES = {{
{alphabet}
}}
''')


if __name__ == '__main__':
    data_js()
    home(); portfolio(); single(); products(); about(); contact(); typography(); notfound()
