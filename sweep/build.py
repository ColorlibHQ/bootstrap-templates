"""Writes the HTML pages of Sweep. Run: python3 build.py"""
import html
import math
import pathlib
import re

ROOT = pathlib.Path(__file__).parent
KIT = pathlib.Path('/private/tmp/claude-501/s/639809493121/scratchpad/bs6/work2/sweep/npm')
LU = next(KIT.glob('lucide-static-*/')) / 'package/icons'
BI = next(KIT.glob('bootstrap-icons-*/')) / 'package/icons'


def lu(name, cls='icon'):
    s = (LU / f'{name}.svg').read_text()
    inner = re.sub(r'\s+', ' ', re.search(r'<svg[^>]*>(.*)</svg>', s, re.S).group(1)).strip()
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{inner}</svg>'


def bi(name):
    s = (BI / f'{name}.svg').read_text()
    inner = re.sub(r'\s+', ' ', re.search(r'<svg[^>]*>(.*)</svg>', s, re.S).group(1)).strip()
    return f'<svg class="brand-icon" viewBox="0 0 16 16" aria-hidden="true">{inner}</svg>'


def mark():
    """The pinwheel of the logo: one blade, turned three times."""
    def tri(pts, r):
        d = ''
        for i, p in enumerate(pts):
            a, b = pts[i - 1], pts[(i + 1) % 3]
            def step(q):
                l = math.dist(p, q)
                return p[0] + (q[0] - p[0]) * r / l, p[1] + (q[1] - p[1]) * r / l
            s, e = step(a), step(b)
            d += f"{'L' if i else 'M'}{s[0]:.1f} {s[1]:.1f}Q{p[0]:.1f} {p[1]:.1f} {e[0]:.1f} {e[1]:.1f}"
        return d + 'Z'
    blade = tri([(3, 1), (46, -34), (46, 35)], 5) + tri([(11, 1.4), (37.5, -18.5), (37.5, 15)], 3.5) + tri([(4, .6), (34, -12), (34, 10)], 3)
    turns = ''.join(f'<path fill-rule="evenodd" transform="rotate({t})" d="{blade}"/>' for t in (0, 120, 240))
    return f'<svg class="logo-mark" viewBox="-40 -48 90 96" aria-hidden="true">{turns}</svg>'


LOGO = mark() + '<span>Sweep</span>'
PREV, NEXT = lu('chevron-left'), lu('chevron-right')


def pic(name, alt, w, h, lazy=True, extra=''):
    load = ' loading="lazy" decoding="async"' if lazy else ''
    return (f'<picture{extra}><source type="image/avif" srcset="img/{name}.avif">'
            f'<img src="img/{name}.jpg" width="{w}" height="{h}" alt="{html.escape(alt)}"{load}></picture>')


# ------------------------------------------------------------------ shared data
NAV = [('main-slider', 'Home', 'home'), ('services-wrapper', 'Services', 'service'), ('portfolio-wrapper', 'Portfolio', 'portfolio'),
       ('aboutus-wrapper', 'About', 'about'), ('team-wrapper', 'Team', 'team'), ('client-wrapper', 'Clients', 'client'),
       ('blog-wrapper', 'Blog', 'blog'), ('contact-wrapper', 'Contact', 'contact')]
SOCIAL = {'bluesky': ('Bluesky', 'https://bsky.app/', '#1479bd'), 'facebook': ('Facebook', 'https://www.facebook.com/', '#4a72b8'),
          'dribbble': ('Dribbble', 'https://dribbble.com/', '#c0527f'), 'pinterest': ('Pinterest', 'https://www.pinterest.com/', '#d8463f'),
          'instagram': ('Instagram', 'https://www.instagram.com/', 'transparent'), 'behance': ('Behance', 'https://www.behance.net/', '#43749b'),
          'whatsapp': ('WhatsApp', 'https://www.whatsapp.com/', '#1c8a4d')}


def social(which=None, who=''):
    li = ''.join(f'<li><a href="{SOCIAL[k][1]}" style="--tile: {SOCIAL[k][2]}" aria-label="{who}{SOCIAL[k][0]}">{bi(k)}</a></li>'
                 for k in (which or SOCIAL))
    return f'<ul class="social">{li}</ul>'


SERVICES = [
    ('gem', 'Web Development', 'Shops, booking pages and small tools that load fast and stay easy to repair.'),
    ('lightbulb', 'Creative Ideas', 'Not sure what to say? We bring three directions and you pick one.'),
    ('flask-conical', 'Pro Solutions', 'Slow or broken site? We find the cause before we send you a price.'),
    ('pencil', 'Web Design', 'Every page is drawn for you first, for a phone and for a wide screen.'),
    ('send', 'UI/UX Design', 'Menus, forms and checkouts, tried out by five people who never saw them.'),
    ('star', 'Design to HTML', 'Send a Figma, Sketch or PSD file and get clean, finished pages back.'),
    ('heart', 'Branding', 'A name, a mark, two typefaces and rules that fit on a single page.'),
    ('image', 'Illustration', 'Drawings and icons made for your pages, so nobody else has the same.')]

W, R, L = 'portfolio1.html', 'portfolio2.html', 'portfolio3.html'
WORK = [
    ('shop-app', W, 'Wrenfield shop app', 'Design, Develop', 'Two phones with a clothes shop: a rust jacket and a grid of knitwear'),
    ('review-desk', R, 'Reelhouse review desk', 'Design, Develop', 'Dark dashboard with a film still, open notes and a sound wave'),
    ('hill-site', L, 'Lowcloud website', 'Design, Develop', 'Laptop on a wooden table with a weather page for a mountain'),
    ('hill-app', L, 'Lowcloud hill app', 'Design, Develop', 'Two phones with the forecast for one summit and a list of summits'),
    ('kit', R, 'Reelhouse interface kit', 'Design', 'Tilted sheet of buttons, fields, sound waves and an upload bar'),
    ('shop-site', W, 'Wrenfield web shop', 'Design, Develop', 'Desktop screen with the start page of a clothes shop'),
    ('player', R, 'Reelhouse on the phone', 'Design, Develop', 'Phone playing a film, with a note about the sound below'),
    ('alerts', L, 'Lowcloud warnings', 'Design, Words', 'Three cards that warn of wind and cloud and announce a clear day'),
    ('tags', W, 'Wrenfield swing tags', 'Branding', 'Rust-colored swing tag on a pile of knitted jumpers'),
    ('titles', R, 'The Long Crossing titles', 'Design', 'Film title over a wide grey beach with small figures')]

TEAM = [
    ('andre', 'Andre Miles', 'Founder', 'Person with glasses and a black jumper, laughing', ['bluesky', 'facebook', 'dribbble', 'instagram']),
    ('nico', 'Nico Ferrante', 'Designer', 'Person with black glasses and a grey T-shirt, arms crossed', ['bluesky', 'dribbble', 'behance', 'instagram']),
    ('elise', 'Elise Roth', 'Photographer', 'Person with long red curls holding a camera', ['bluesky', 'facebook', 'pinterest', 'instagram']),
    ('simon', 'Simon Keller', 'Programmer', 'Person in a brown three-piece suit and a red patterned tie', ['bluesky', 'facebook', 'dribbble', 'instagram'])]

G = 'fill="#8cc63f"'
CLIENTS = [
    ('Eddlestone', '<path fill="#7ab800" d="M32 4a26 26 0 0 1 9 50.400L38 62l-6-8A25 25 0 0 1 32 4"/><path fill="none" stroke="#fff" stroke-width="6" d="M21 31h22c0-15-22-15-22 0 0 13 15 14 21 7"/>'),
    ('Stackwell', '<path fill="#f08a00" d="M18 6h28v28H18z"/><path fill="#d96a00" d="M6 28h22v28H6z"/><path fill="#ffb84d" d="M32 38h26v18H32z"/>'),
    ('Fourways', '<path fill="#6a9a2d" d="M4 6h34v14H18v8H4z"/><path fill="#17294d" d="M42 6h18v32H46V24h-4z"/><path fill="#e8630a" d="M26 44h34v14H26z"/><path fill="#1a8fd1" d="M4 32h14v8h4v18H4z"/>'),
    ('Natterby', '<path fill="#f08a00" d="M2 8h26v24H14l-7 8v-8H2z"/><path fill="#e8501f" d="M20 14h24v26h-6v8l-8-8H20z"/><path fill="#d6281e" d="M38 20h24v26h-7v9l-8-9h-9z"/>'),
    ('Merrow', '<circle cx="32" cy="32" r="28" fill="#cf0a1c"/><path fill="none" stroke="#fff" stroke-width="5" d="M12 42 22 24l8 13 8-13 10 18"/>'),
    ('Lowcloud', '<path fill="#0b86d0" d="M18 52a15 15 0 0 1-2-29.800A17 17 0 0 1 48 20a16.200 16.200 0 0 1 0 32z"/><circle cx="43" cy="37" r="8" fill="#face2f"/>'),
    ('Reelhouse', '<path fill="#1673c4" d="M32 4a27 27 0 0 1 17 48l5 9-13-4A27 27 0 1 1 32 4"/><rect x="18" y="18" width="28" height="26" rx="4" fill="#fff"/><path fill="#1673c4" d="m27 23 12 8-12 8z"/>'),
    ('Kittiwake', '<path fill="#0b77c2" d="M16 12h12L14 42H2zM42 12h12L38 30l12 20H38L26 30zM60 12h4L52 30l12 18h-4L48 30z"/>'),
    ('Ollerton', '<path fill="#26282a" fill-rule="evenodd" d="M20 6h28a10 10 0 0 1 10 10v28a10 10 0 0 1-10 10H26a11 11 0 0 0-16-10V16A10 10 0 0 1 20 6m14 10a14 14 0 1 0 0 28 14 14 0 0 0 0-28"/><circle cx="13" cy="53" r="6" fill="#cf0a1c"/>'),
    ('Wrenfield', '<path fill="#5f9c92" d="M2 30c14-12 26-6 32 4C26 44 10 44 2 30"/><path fill="#2f7f9d" d="M30 24c10-12 22-12 32-12-2 24-10 38-24 36-10-2-14-14-8-24"/>'),
    ('Gadwell', '<path fill="none" stroke="#6a9a00" stroke-width="8" d="M47 27a17 17 0 1 0 2 14H36"/><path fill="none" stroke="#26282a" stroke-width="3" d="m24 17-6-9m18 8 5-9"/><circle cx="17" cy="7" r="3.500" fill="#cf0a1c"/><circle cx="42" cy="6" r="3.500" fill="#cf0a1c"/>'),
    ('Slatewood', '<path fill="#7ab800" d="M6 16h40v40H12a6 6 0 0 1-6-6z"/><path fill="#33373a" d="M20 6h32a6 6 0 0 1 6 6v34H48z"/>')]

# id, date, day, month, title, tags, picture, preview, page
POSTS = [
    ('a', 'November 7, 2026', '07', 'Nov 2026', 'Read your website on a small screen first', 'Phones, Words', 1,
     ['Most owners look at their own site in the office, on the largest screen in the building. Most of their customers never see it that way. They stand at a bus stop with one hand free and four minutes to spare.',
      'So we now start every project with the phone. It is the smaller drawing, and it is the harder one, because there is no room for anything that nobody asked for.'], 'blog-single1.html'),
    ('b', 'October 28, 2026', '28', 'Oct 2026', 'Three questions we ask in the first call', 'Projects', 0,
     ['Who phones you most often, and what do they want to know? Which page of your site would you be sorry to lose? What has to be true in a year for you to call this money well spent?',
      'The answers fit on one sheet of paper. We pin it to the wall and hold every drawing against it. If you would like to start before you call us, write down the first answer. It is nearly always the headline of the new site.'], ''),
    ('c', 'October 14, 2026', '14', 'Oct 2026', 'Write the words before you draw the page', 'Words, Projects', 2,
     ['A page drawn around grey lines looks tidy. Then the real text arrives, twice as long and with a table in it, and the drawing falls apart in an afternoon.',
      'We turned the order around. First a plain document with every sentence, then the design. It feels slow for a week and saves about three.'], 'blog-single2.html'),
    ('d', 'October 1, 2026', '01', 'Oct 2026', 'Why the small picture in the browser tab is blurry', 'Pictures', 0,
     ['The picture in the tab is only 16 pixels wide on many screens. A whole logo with a name in it turns to dust at that size.',
      'Use one letter or the simplest part of your mark, on a plain color, and save it as an SVG file so that it stays sharp everywhere. Then look at it beside ten other open tabs. If you can find it, so can your customers.'], ''),
    ('e', 'September 22, 2026', '22', 'Sep 2026', 'Your photos are too heavy for the phone in your pocket', 'Pictures, Phones', 3,
     ['A photo straight from a phone weighs four to six megabytes. The page that shows it needs about a fiftieth of that. The rest is waiting time that your visitors pay for.',
      'Making pictures lighter is the cheapest repair we know. It takes one free program and an hour, and nobody will see a difference except in the seconds.'], 'blog-single3.html'),
    ('f', 'September 8, 2026', '08', 'Sep 2026', 'How long a website really takes', 'Projects', 0,
     ['Six to eight weeks for most of ours. One week goes into questions, two into words, two into drawings and the rest into building and testing.',
      'What makes it longer is almost never the code. It is the photo of the new shop front that nobody has taken yet, or the one text that has to be approved by four people. Choose one person who may say yes, and you save a fortnight.'], ''),
    ('g', 'August 20, 2026', '20', 'Aug 2026', 'Keep your old addresses when you move', 'Projects', 0,
     ['Other sites link to your pages. So do old invoices, the sign on your van and the bookmarks of your best customers. When the new site uses other addresses, all of them lead to an error.',
      'Before a move we write a list with two columns, old address and new address, and set up a redirect for each line. It is dull work and takes a morning. It is also the part that people notice when it is missing.'], ''),
    ('h', 'August 4, 2026', '04', 'Aug 2026', 'One button per screen is enough', 'Phones, Words', 0,
     ['We counted eleven buttons on the start page of a client last spring. Book, call, chat, subscribe, follow, and six more. Visitors pressed none of them very often.',
      'The new page has one, and it says what happens next: “Book a table for tonight”. Everything else became a plain link in the text. The owner was nervous for a week and then asked us to do the same with the menu.'], ''),
    ('i', 'July 16, 2026', '16', 'Jul 2026', 'When you do not need a new website', 'Projects', 0,
     ['If people find your number, your hours and your prices within a few seconds, your site does its job, even if you are tired of the color.',
      'Fix the slow pictures, bring the opening hours up to date and spend the rest of the money on something your customers can touch. We say this about twice a month, and quite a few of those people come back when they do need us.'], '')]


def tag_links(tags):
    return ', '.join(f'<a class="tag" href="index.html?tag={t}#blog-wrapper">{t}</a>' for t in tags.split(', '))


# ------------------------------------------------------------------ page frame
def page(file, title, desc, body, cls='', look='', color='#232829', script=True):
    look = f' data-look="{look}"' if look else ''
    (ROOT / file).write_text(f'''<!doctype html>
<html lang="en" data-bs-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="{color}">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/lato-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/lato-latin-300-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/vendor/bootstrap6/css/bootstrap.min.css">
<link rel="stylesheet" href="assets/css/base.css">
<link rel="stylesheet" href="assets/css/style.css">
<script type="importmap">{{"imports": {{"bootstrap": "./assets/vendor/bootstrap6/js/bootstrap.bundle.min.js"}}}}</script>
<script type="module" src="assets/js/main.js"></script>
</head>
<body class="{cls}"{look}>
{body}
</body>
</html>
''')
    tidy(ROOT / file)


INLINE = {'a', 'b', 'strong', 'em', 'span', 'svg', 'path', 'g', 'circle', 'rect', 'line', 'polyline', 'polygon', 'ellipse', 'text', 'time', 'small', 'title',
          'button', 'label', 'h1', 'h2', 'h3', 'p', 'script', 'input', 'textarea', 'i', 'address'}
BLOCK = {'html', 'head', 'body', 'header', 'nav', 'main', 'section', 'div', 'ul', 'ol', 'li', 'form', 'dialog', 'footer', 'picture', 'article', 'figure'}


def tidy(path):
    """One block element per line, two spaces per level."""
    s = path.read_text()
    out, depth = [], 0
    parts = re.split(r'(<!--.*?-->|</?(?:' + '|'.join(sorted(BLOCK, key=len, reverse=True)) + r')\b[^>]*>|<(?:meta|link|source|img)\b[^>]*>|<!doctype html>)', s, flags=re.S)
    lines = []
    for p in parts:
        p = p.strip()
        if not p:
            continue
        m = re.match(r'<(/?)(\w+)', p)
        name = m.group(2) if m else ''
        if name in BLOCK and m.group(1):
            depth -= 1
            if lines and lines[-1][2] == name and lines[-1][3]:       # <li>text</li> on one line
                ind, text, _, _ = lines.pop()
                lines.append((ind, text + p, '', False))
            elif len(lines) > 1 and lines[-2][2] == name and lines[-2][3] and '\n' not in lines[-1][1] and len(lines[-1][1]) < 400 and lines[-1][2] == '':
                t = lines.pop()
                ind, text, _, _ = lines.pop()
                lines.append((ind, text + t[1] + p, '', False))
            else:
                lines.append((depth, p, '', False))
        elif name in BLOCK:
            if p.startswith('<section') or p.startswith('<dialog'):
                pass
            lines.append((depth, p, name, True))
            depth += 1
        else:
            for k, q in enumerate(re.split(r'\n\s*', p)):
                lines.append((depth, q, '', False))
    txt = ''
    for ind, text, _, _ in lines:
        if text.startswith('<!--'):
            txt += '\n'
        txt += '  ' * ind + text + '\n'
    path.write_text(txt)


# ------------------------------------------------------------------ start page
def arrows(row, what, cls=''):
    return f'''<div class="round-pair {cls}" data-row="{row}">
<button type="button" class="round" aria-label="Previous {what}">{PREV}</button>
<button type="button" class="round" aria-label="Next {what}">{NEXT}</button>
</div>'''


def slide(n, tag, first, second, alt, active=False):
    load = ' fetchpriority="high"' if active else ' loading="lazy" decoding="async"'
    return f'''<div class="carousel-item{' active' if active else ''}">
<picture class="slide-photo">
<source media="(max-width: 47.99rem)" type="image/avif" srcset="img/hero-{n}-tall.avif">
<source media="(max-width: 47.99rem)" srcset="img/hero-{n}-tall.jpg">
<source type="image/avif" srcset="img/hero-{n}-1200.avif 1200w, img/hero-{n}.avif 2400w" sizes="100vw">
<img src="img/hero-{n}.jpg" srcset="img/hero-{n}-1200.jpg 1200w, img/hero-{n}.jpg 2400w" sizes="100vw" width="2400" height="1500" alt="{alt}"{load}>
</picture>
<div class="slide-text"><{tag} class="slide-title">{first} <br>{second}</{tag}></div>
</div>'''


def field(form, name, label, kind='text', auto='', need='', rows=0):
    a = f' autocomplete="{auto}"' if auto else ''
    r = ' required' if need else ''
    ctl = (f'<textarea class="form-control" id="{form}-{name}" name="{name}" rows="{rows}"{r}></textarea>' if rows
           else f'<input class="form-control" type="{kind}" id="{form}-{name}" name="{name}"{a}{r}>')
    bad = f'\n<div class="invalid-feedback">{need}</div>' if need else ''
    return f'<div class="field{" wide" if rows else ""}">\n<label for="{form}-{name}">{label}</label>\n{ctl}{bad}\n</div>'


def ring(name, share, count):
    return f'''<li><svg viewBox="0 0 120 120" aria-hidden="true"><circle class="ring-track" cx="60" cy="60" r="55"/><circle class="ring-value" cx="60" cy="60" r="55" pathLength="100" stroke-dasharray="{share} 200"/></svg><b>{share}%</b><span>{name}</span></li>'''


MAP = '''<svg viewBox="0 0 1200 420" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Drawn map: Sweep is in Fold Lane, between Tannery Street and the river">
<rect width="1200" height="420" fill="#eef1f3"/>
<path fill="#d5e6c3" d="M70 40h210l26 92-190 46zM890 262l186-18 40 116-196 30z"/>
<path fill="#bcd9ea" d="M0 372c190-66 330 22 520-8s300-120 470-140 150 20 210 4v56c-80 18-120-10-230 6S760 372 560 404 180 400 0 440z"/>
<path fill="none" stroke="#fff" stroke-width="26" d="M-10 214 1210 118M350-10 470 430M826-10l80 440"/>
<path fill="none" stroke="#fff" stroke-width="14" d="M150-10l64 370M-10 96 1210 20M600-10l60 340M1050-10l56 280M382 268l480-60M700 60l150 62M210 300l230-34"/>
<path fill="#dfe3e6" d="M396 90l70-7 16 62-72 7zM496 80l92-8 11 60-88 8zM402 180l78-8 14 58-78 10zM508 168l96-8 10 56-92 10zM640 154l186-15 12 48-190 22zM630 66l58-5 90 38 40 20-178 15zM250 64l88-7 24 92-94 8zM248 184l108-9 20 78-112 16zM930 130l130-10 24 104-134 14zM1090 116l110-9v100l-90 14zM30 122l110-9 14 66-124 10zM30 240l130-10 14 74-144 14zM900 34l128-8 14 62-128 10zM1066 24l134-8v68l-120 9z"/>
<g fill="#4c565e" font-family="Lato, sans-serif" font-size="17"><text transform="translate(236 187) rotate(-4.500)">Tannery Street</text><text transform="translate(478 249) rotate(-7)">Fold Lane</text><text transform="translate(842 60) rotate(79.500)">Bridge Street</text><text transform="translate(168 98) rotate(-3)">Weavers Green</text></g>
<g transform="translate(646 236)"><ellipse rx="15" ry="5" fill="#0003"/><path fill="#cd3131" d="M0 0c-6-18-26-28-26-50a26 26 0 0 1 52 0C26-28 6-18 0 0"/><circle cy="-50" r="10" fill="#fff"/></g>
<g transform="translate(690 150)"><path fill="#232829" d="M0 0h118v46H0z"/><path fill="#232829" d="m0 14-14 12L0 34z"/><text x="59" y="30" fill="#fff" font-family="Lato, sans-serif" font-size="20" font-weight="700" text-anchor="middle">Sweep</text></g>
</svg>'''


def index():
    nav = ''.join(f'<li class="{c}"><a href="#{i}">{t}</a></li>' for i, t, c in NAV)
    services = '\n'.join(f'<li class="service-box">{lu(i)}<h3>{t}</h3><p>{d}</p></li>' for i, t, d in SERVICES)
    work = '\n'.join(f'''<li class="portfolio-item"><a href="{u}" data-window="portfolio">
{pic('work-' + n, alt, 600, 920)}
<span class="portfolio-item-description"><span class="round">{lu('plus')}</span><strong>{t}</strong><span class="project-tag">{g}</span></span></a></li>''' for n, u, t, g, alt in WORK)
    team = '\n'.join(f'''<li class="team-member">
{pic('team-' + n, alt, 600, 920)}
<div class="team-item-description"><h3>{t}</h3><p>{role}</p>
{social(s, t + ' on ')}
</div></li>''' for n, t, role, alt, s in TEAM)
    clients = '\n'.join(f'<li><svg viewBox="0 0 64 64" aria-hidden="true">{s}</svg><span>{n}</span></li>' for n, s in CLIENTS)
    titles = '\n'.join(f'''<li role="presentation" data-tags="{t[5]}"><button type="button" role="tab" id="tab-{t[0]}" data-bs-toggle="tab" data-bs-target="#{t[0]}" aria-controls="{t[0]}" aria-selected="{'false' if k else 'true'}"{'' if not k else ' tabindex="-1"'} class="{'' if k else 'active'}"><span class="date">{t[1]}</span> <span class="title">{t[4]}</span></button></li>''' for k, t in enumerate(POSTS))
    BLOGALT = {1: 'Tablet with an article on a dark stone table', 2: 'Old books and a fern in a strip of sunlight', 3: 'Hand holding up a phone in front of blue lights'}
    panels = ''
    for k, (i, date, day, mon, title, tags, p, txt, url) in enumerate(POSTS):
        photo = pic(f'blog-{p}-800', BLOGALT[p], 800, 340, k == 0) if p else ''
        more = f'<a class="btn-solid theme-primary" data-window="blog" href="{url}">Read more<span class="visually-hidden">: {title}</span> {lu("circle-arrow-right")}</a>' if url else ''
        panels += f'''<div class="tab-pane{'' if k else ' active'}" id="{i}" role="tabpanel" aria-labelledby="tab-{i}" tabindex="0">
<div class="entry-title{' has-thumbnail' if p else ''}">
{photo}
<div class="blog-header-wrapper"><p class="blog-date"><b>{day}</b> <span>{mon}</span></p><h3>{title}</h3></div>
</div>
<div class="entry-content"><p>{txt[0]}</p><p>{txt[1]}</p>{more}</div>
</div>
'''
    body = f'''<a class="skip-link" href="#main">Skip to the content</a>
<!-- Logo and navigation bar -->
<header id="menu-wrapper" class="site-top">
<a id="logo" class="logo" href="index.html" aria-label="Sweep, home">{LOGO}</a>
<div id="navigation-bar" class="nav-bar">
<nav id="menu" aria-label="Main"><ul>{nav}</ul></nav>
<button type="button" class="nav-open" data-bs-toggle="drawer" data-bs-target="#navDrawer" aria-controls="navDrawer" aria-label="Open the menu">{lu('menu')}</button>
</div>
</header>
<main id="main">
<!-- Slider at the top -->
<section id="main-slider" class="main-slider" aria-label="Introduction">
<div id="hero-carousel" class="carousel carousel-fade" role="region" aria-roledescription="carousel" aria-label="What we do">
<div class="carousel-inner">
{slide(1, 'h1', 'We Design <strong>Creative Websites</strong>', 'For Enterprising People', 'Three people laughing at a wooden table with two laptops', True)}
{slide(2, 'h2', 'Quick to Load, <strong>Easy to Change</strong>', 'And Made for Every Phone', 'Phone on a stand beside a keyboard and a mouse, black and white')}
{slide(3, 'h2', 'Pages People <strong>Read to the End</strong>', 'On Any Screen They Own', 'Tablet with an article on a dark stone table')}
</div>
<div class="slide-controls">
<button type="button" class="round prev" data-bs-target="#hero-carousel" data-bs-slide="prev" aria-label="Previous slide">{PREV}</button>
<a class="content-nav" href="#services-wrapper" aria-label="Go to our services"><svg viewBox="0 0 75 34" aria-hidden="true"><path class="soft" d="M22 5 37.500 9.500 53 5"/><path d="M8 17l29.500 9L67 17"/></svg></a>
<button type="button" class="round next" data-bs-target="#hero-carousel" data-bs-slide="next" aria-label="Next slide">{NEXT}</button>
</div>
</div>
</section>
<!-- Services -->
<section id="services-wrapper" class="band fold-right band-services">
<div id="services" class="wrap">
<h2>Check out our <strong>Services</strong></h2>
<ul class="service-list">
{services}
</ul>
</div>
</section>
<!-- Portfolio: every picture opens its project page in a window -->
<section id="portfolio-wrapper" class="band fold-left band-portfolio">
<div id="portfolio" class="wrap">
<h2>Check out our <strong>Portfolio</strong></h2>
<ul id="portfolio-items" class="row-scroll">
{work}
</ul>
{arrows('portfolio-items', 'projects')}
</div>
</section>
<!-- About -->
<section id="aboutus-wrapper" class="band fold-right band-about">
<div id="aboutus" class="wrap">
<h2>Read more <strong>About us</strong></h2>
<div class="two-col">
<div class="contents">
<p>Sweep is a design and web studio of four people in Glasgow. Since 2014 we have made websites, apps and brands for shops, film makers, clubs and small firms all over Scotland.</p>
<p>You talk to the people who do the work. The one who answers your mail also draws your pages, and is still here two years later when something needs a change.</p>
<p>A job starts with a morning at your place. We look at how you sell, what your customers ask and what your present site gets wrong. After a week you have a fixed price and a first drawing. Most websites take six to eight weeks from there.</p>
</div>
<div class="contents">
<h3>Our Skills</h3>
<p>Design, code and photographs are made in our own rooms. The rings show in how many of our last 40 projects we used each of these.</p>
<ul class="rings">{ring('CSS', 90, 36)}{ring('HTML', 95, 38)}{ring('PHP', 60, 24)}{ring('Photoshop', 55, 22)}</ul>
<h3>Connect with us</h3>
{social()}
</div>
</div>
</div>
</section>
<!-- Team -->
<section id="team-wrapper" class="band fold-left band-team">
<div id="team" class="wrap">
<h2>Meet our Amazing <strong>Team</strong></h2>
<ul id="team-items" class="row-scroll">
{team}
</ul>
{arrows('team-items', 'people')}
</div>
</section>
<!-- Clients -->
<section id="client-wrapper" class="band fold-right band-client">
<div id="client" class="wrap">
<h2>Check out our <strong>Clients</strong></h2>
<ul id="clients" class="client-list">
{clients}
</ul>
</div>
</section>
<!-- Blog: titles on the left open the post on the right -->
<section id="blog-wrapper" class="band fold-left band-blog">
<div id="blog" class="wrap">
<h2>Check out our latest <strong>Blog</strong></h2>
<div class="two-col">
<div>
<p id="blog-tag" class="blog-tag" hidden>Posts about <b></b> <button type="button">Show all posts</button></p>
<ul id="blog-list" class="blog-posts-list" role="tablist" aria-orientation="vertical" aria-label="Blog posts">
{titles}
</ul>
<div id="blog-controls" class="round-pair">
<button type="button" class="round" aria-label="Newer posts">{PREV}</button>
<button type="button" class="round" aria-label="Older posts">{NEXT}</button>
</div>
</div>
<div id="blog-posts" class="tab-content">
{panels}
</div>
</div>
</div>
</section>
<!-- Contact -->
<section id="contact-wrapper" class="band fold-right band-contact">
<div id="contact" class="wrap">
<h2><strong>Contact us</strong> Now</h2>
<div id="map-canvas" class="map">
{MAP}
</div>
<ul class="contact-info">
<li>{lu('map-pin')}<p><b>Sweep</b><br>98 Fold Lane, Glasgow G1</p></li>
<li>{lu('phone')}<p><a href="tel:+441414960142">0141 496 0142</a><br><a href="mailto:hello@example.com">hello@example.com</a></p></li>
<li>{lu('clock')}<p><b>Monday to Friday</b><br>9:00 AM to 6:00 PM</p></li>
</ul>
<h3>Send Message</h3>
<!-- Put the address of your form handler in action and remove data-form-note -->
<form class="fields" action="index.html" method="post" data-form-note="Thank you. This demo form is not connected yet, so nothing was sent." data-bs-validate novalidate>
{field('contact', 'name', 'Name', auto='name', need='Please enter your name.')}
{field('contact', 'email', 'Email', 'email', 'email', 'Please enter an email address such as name@example.com.')}
{field('contact', 'message', 'Message', need='Please write a few words.', rows=7)}
<div class="field wide"><button type="submit" class="btn-solid theme-primary">Send Message</button><p class="form-note" role="status"></p></div>
</form>
</div>
</section>
</main>
<!-- Footer -->
<footer id="bottom" class="site-footer">
<a id="to-top" class="to-top" href="#main-slider" aria-label="Back to the top">{lu('arrow-up')}</a>
<div class="wrap">
{social()}
<p class="copyright">Copyright &copy; <span data-year>2026</span> Sweep / Design by <a href="https://uicookies.com">uiCookies</a></p>
</div>
</footer>
<!-- Menu for phones and tablets -->
<dialog class="drawer drawer-end" tabindex="-1" id="navDrawer" aria-labelledby="navDrawerLabel">
<div class="drawer-header"><h2 id="navDrawerLabel">Menu</h2><button type="button" class="drawer-close" data-bs-dismiss="drawer" aria-label="Close the menu">{lu('x')}</button></div>
<div class="drawer-body"><nav aria-label="Main, small screens"><ul class="drawer-nav">{nav}</ul></nav></div>
</dialog>
<!-- Window for projects and articles. main.js fills it with the #single-content of their pages -->
<dialog class="dialog window" id="modal-window" tabindex="-1" aria-labelledby="window-title">
<div class="window-body"></div>
</dialog>'''
    page('index.html', 'Sweep: Websites, Apps and Brands from Glasgow',
         'Sweep is a design and web studio of four people in Glasgow. We make websites, apps and brands for shops, film makers, clubs and small firms.', body, 'home', color='#e5181f')


# ------------------------------------------------------------------ project and article pages
def single(file, look, kind, prev, nxt, inner, title, desc, back):
    def controls(place):
        return f'''<nav class="modal-direction direction-{place}" aria-label="{kind}s, {place}">
<a href="{prev}" class="round prev-items" aria-label="Previous {kind}">{PREV}</a>
<a href="{nxt}" class="round next-items" aria-label="Next {kind}">{NEXT}</a>
<a href="index.html#{back}" class="round close-window" aria-label="Close">{lu('x')}</a>
</nav>'''
    body = f'''<a class="skip-link" href="#single-content">Skip to the content</a>
<header class="single-top"><a class="logo" href="index.html" aria-label="Sweep, home">{LOGO}</a></header>
<!-- The start page shows everything inside #single-content in its window. Opened on its own this is a normal page. -->
<main id="single-content" class="wrap single">
{controls('top')}
{inner}
{controls('bottom')}
</main>'''
    page(file, title, desc, body, 'single-page', look, '#80b536' if look == 'portfolio' else '#232829')


PROJECTS = [
    ('portfolio1.html', 'wrenfield', 'Wrenfield: a clothes shop for wet days', 'Desk before a yellow wall: a screen and a tablet show the Wrenfield clothes shop',
     ['Wrenfield makes coats and knitwear in its own mill in Paisley. The old web shop listed every color as a separate product, so a customer who wanted one jacket had to read past forty. We sorted the range into 62 products, photographed them in front of the same grey wall and put size, stock and return time beside the button.',
      'The phone app uses the same pages and remembers the size a customer bought last. The swing tags carry the rust red of the shop, and the code on the back opens the washing instructions. Nine people at the mill now change prices and pictures themselves.'],
     'Web shop, phone app and swing tags', 'Ten weeks',
     'How Sweep sorted 62 coats and jumpers of the Paisley mill Wrenfield into a web shop, a phone app and a set of swing tags.'),
    ('portfolio2.html', 'reelhouse', 'Reelhouse: all film notes in one place', 'Desk before a yellow wall: a screen and a tablet show the Reelhouse review desk',
     ['Reelhouse cuts documentaries in a former tram shed in Govan. Directors used to send their notes by mail, text and voice message, and two of them usually disagreed. On the review desk a note sticks to the second of the film it is about. The editor works through the list, and the director approves the cut with one button.',
      'On the phone, the film, its sound and the open notes fit on one screen, so a director can answer from a train. We drew the interface kit first, with every button, field and color in it. The titles for The Long Crossing came out of the same drawer.'],
     'Review desk, phone version, interface kit and film titles', 'Fourteen weeks',
     'How Sweep built a review desk for the film editors at Reelhouse, where every note sticks to the second of the film it is about.'),
    ('portfolio3.html', 'lowcloud', 'Lowcloud: the weather for one hill', 'Desk before a yellow wall: a screen and a tablet show the Lowcloud forecast for one summit',
     ['Lowcloud forecasts the weather on 120 Scottish summits. Walkers do not ask how warm it is in the glen. They ask whether the top is in cloud. So the first line of every page answers exactly that, in words, and gives the height where the cloud ends. Temperature, wind and sunset follow below.',
      'Many readers stand in a car park with one bar of signal. A summit page weighs 190 KB, and the app keeps the last forecast when the signal is gone. A warning is one headline and one short sentence, because nobody reads more than that with gloves on.'],
     'Website, phone app and warnings', 'Nine weeks',
     'How Sweep made a website and an app for Lowcloud that answer one question first: is the summit in cloud or not?')]


def portfolio():
    for k, (f, n, t, alt, txt, made, time, desc) in enumerate(PROJECTS):
        inner = f'''<h1 class="single-title">{t}</h1>
<div class="feature-image">
{pic('project-' + n, alt, 1600, 680, lazy=False)}
</div>
<div class="contents"><p>{txt[0]}</p><p>{txt[1]}</p><p><strong>What we made:</strong> {made}. <br><strong>Time:</strong> {time}.</p></div>'''
        single(f, 'portfolio', 'project', PROJECTS[k - 1][0], PROJECTS[(k + 1) % 3][0], inner, t.split(':')[0] + ':' + t.split(':')[1] + ' | Sweep', desc, 'portfolio-wrapper')


ARTICLES = [
    ('blog-single1.html', 0, 'Tablet with an article on a dark stone table', 'nico', 'Nico Ferrante',
     'Nico draws the pages at Sweep and has the smallest phone in the studio on purpose. Before that came six years at a newspaper in Bologna, where every headline had to fit.',
     ['We keep an old phone with a cracked corner in the kitchen. Before a design leaves the house, somebody opens it there, next to the kettle, with one hand. If the opening hours are hard to find, the drawing goes back to the desk.'],
     'What to look for',
     ['Open your own site on your phone, away from the office Wi-Fi. Find the price of the thing you sell most. Then find your phone number and tap it. Count how often you had to zoom, wait or go back. Each of those is a place where a customer gives up.',
      'The repairs are usually small. Text of at least 16 pixels, buttons as large as a fingertip, one column instead of two, and a number that dials when you touch it. None of that needs a new website.'],
     ('reader-1', 'Hana Lorimer', 'November 9, 2026 at 8:14 am', 'I tried this with our bakery page on the way to work. The phone number was a picture, so nobody could tap it. Fixed before lunch, thank you.'),
     ('November 9, 2026 at 9:40 am', 'That is the most common one we see. Good to hear it took you less than a morning.'),
     'Why Sweep starts every website with the phone, and a five minute test of your own site that needs nothing but a bus stop.'),
    ('blog-single2.html', 2, 'Old books and a fern in a strip of sunlight', 'andre', 'Andre Miles',
     'Andre started Sweep in 2014 at a kitchen table and still writes the first version of most texts. Clients know the green pen.',
     ['The document has no fonts and no colors. It lists the pages, and under each one the sentences that belong there. The client reads it aloud to us. Wherever they stumble or start to explain, the text is not finished.'],
     'One page, one question',
     ['We give every page the question of a customer as a working title. “Do you repair boots from other shops?” makes a better page than “Services”. If two pages answer the same question, one of them goes.',
      'Only then does Nico start to draw. By that time we know that there are three prices and not five, that the longest name has 31 letters, and that the story about the grandfather belongs at the end.'],
     ('reader-2', 'Owen Pike', 'October 16, 2026 at 7:02 pm', 'We did it the other way round last year and paid for the design twice. Do you write the texts yourselves, or does the client?'),
     ('October 17, 2026 at 9:15 am', 'Both. We talk for an hour, we write the first version, and the client crosses out what sounds like us and not like them.'),
     'Why Sweep writes every sentence of a website in a plain document before anybody draws a page, and how you can do the same.'),
    ('blog-single3.html', 4, 'Hand holding up a phone in front of blue lights', 'elise', 'Elise Roth',
     'Elise takes the photographs at Sweep and decides how much of them is needed. The camera goes along to every first visit.',
     ['The rule is simple. Save a picture at the size it is shown, not at the size it was taken. A photo that fills a phone screen needs about 900 pixels in width. Your camera delivers more than 4,000.'],
     'Three steps in one hour',
     ['First make a copy of every picture, because you cannot make a small one large again. Then set the width: 1,600 pixels for a photo across the whole page, 800 for one beside a text. Last, save it as AVIF or WebP and keep a JPG for older browsers.',
      'Compare the two versions on your phone, not on the large screen where every speck shows. If you cannot say which one is lighter, neither can your visitors. Our last ten sites went from 5 MB to under 1 MB this way.'],
     ('reader-3', 'Dario Quill', 'September 24, 2026 at 12:31 pm', 'Our gallery page went from eleven seconds to two. The dog photos look exactly the same. Which program do you use?'),
     ('September 24, 2026 at 2:05 pm', 'A free one that runs in the browser, so there is nothing to install. Any program that can save AVIF will do.'),
     'A photo from a phone weighs fifty times more than a web page needs. How to make your pictures lighter in one hour.')]


def blog():
    for k, (f, p, alt, a, an, about, first, sub, rest, c, answer, desc) in enumerate(ARTICLES):
        post = POSTS[p]
        inner = f'''<h1 class="single-title">{post[4]}</h1>
<div class="blog-item-image">
{pic(f'blog-{k + 1}', alt, 1600, 680, lazy=False)}
</div>
<div class="blog-contents">
<p class="blog-meta">{post[1]}, by {an}</p>
<p>{post[7][0]}</p><p>{post[7][1]}</p><p>{first[0]}</p><h2>{sub}</h2><p>{rest[0]}</p><p>{rest[1]}</p>
<p class="tags"><b>Tags:</b> {tag_links(post[5])}</p>
</div>
<!-- Author -->
<div class="author media">
{pic('author-' + a, f'Portrait of {an}', 200, 200, extra=' class="portrait"')}
<div class="media-body"><h2>About the author</h2><p>{about}</p></div>
</div>
<!-- Comments -->
<section id="comments" aria-labelledby="comments-title">
<h2 id="comments-title">2 Comments</h2>
<ul class="comment-list">
<li><div class="media">
{pic(c[0], f'Portrait of {c[1]}', 200, 200, extra=' class="portrait"')}
<div class="media-body"><button type="button" class="reply" data-reply="{c[1]}">Reply<span class="visually-hidden"> to {c[1]}</span></button><h3>{c[1]}</h3><p class="when">{c[2]}</p><p>{c[3]}</p></div>
</div>
<ul><li><div class="media">
{pic('author-' + a, f'Portrait of {an}', 200, 200, extra=' class="portrait"')}
<div class="media-body"><button type="button" class="reply" data-reply="{an}">Reply<span class="visually-hidden"> to {an}</span></button><h3>{an}</h3><p class="when">{answer[0]}</p><p>{answer[1]}</p></div>
</div></li></ul></li>
</ul>
<h2>Leave a comment</h2>
<!-- Put the address of your form handler in action and remove data-form-note -->
<form class="fields three" action="{f}" method="post" data-form-note="Thank you. This demo form is not connected yet, so no comment was posted." data-bs-validate novalidate>
{field('comment', 'name', 'Name', auto='name', need='Please enter your name.')}
{field('comment', 'email', 'Email', 'email', 'email', 'Please enter an email address such as name@example.com.')}
{field('comment', 'subject', 'Subject')}
{field('comment', 'text', 'Comment', need='Please write your comment.', rows=6)}
<div class="field wide"><button type="submit" class="btn-solid theme-primary">Submit Comment</button><p class="form-note" role="status"></p></div>
</form>
</section>'''
        single(f, 'blog', 'article', ARTICLES[k - 1][0], ARTICLES[(k + 1) % 3][0], inner, post[4] + ' | Sweep', desc, 'blog-wrapper')


def missing():
    body = f'''<a class="skip-link" href="#single-content">Skip to the content</a>
<header class="single-top"><a class="logo" href="index.html" aria-label="Sweep, home">{LOGO}</a></header>
<main id="single-content" class="wrap single not-found">
<h1 class="single-title">This page has been <strong>swept away</strong></h1>
<p>The address has a typing mistake in it, or the page has moved. These two places help most people.</p>
<p><a class="btn-solid theme-primary" href="index.html">Go to the start page</a> <a class="btn-solid theme-primary" href="index.html#contact-wrapper">Write to us</a></p>
</main>'''
    page('404.html', 'Page not found | Sweep', 'This page of the Sweep studio does not exist or has moved. Go back to the start page or write to us.', body, 'single-page', 'blog')


(ROOT / 'img/favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path fill="#e5181f" d="M0 0h64v64H0z"/><g fill="#fff" transform="translate(29 32) scale(.56)">'
                                      + re.sub(r'</?svg[^>]*>', '', mark()) + '</g></svg>\n')
index()
portfolio()
blog()
missing()
