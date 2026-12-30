"""Writes the HTML pages of Orchid. Run: python3 build.py (needs Pillow)"""
import html
import pathlib
import re
from PIL import Image

ROOT = pathlib.Path(__file__).parent
ICONS = {
    'left': '<path fill-rule="evenodd" d="M11.354 1.646a.5.5 0 0 1 0 .708L5.707 8l5.647 5.646a.5.5 0 0 1-.708.708l-6-6a.5.5 0 0 1 0-.708l6-6a.5.5 0 0 1 .708 0"/>',
    'right': '<path fill-rule="evenodd" d="M4.646 1.646a.5.5 0 0 1 .708 0l6 6a.5.5 0 0 1 0 .708l-6 6a.5.5 0 0 1-.708-.708L10.293 8 4.646 2.354a.5.5 0 0 1 0-.708"/>',
    'arrow-left': '<path fill-rule="evenodd" d="M15 8a.5.5 0 0 0-.5-.5H2.707l3.147-3.146a.5.5 0 1 0-.708-.708l-4 4a.5.5 0 0 0 0 .708l4 4a.5.5 0 0 0 .708-.708L2.707 8.5H14.5A.5.5 0 0 0 15 8"/>',
    'arrow-right': '<path fill-rule="evenodd" d="M1 8a.5.5 0 0 1 .5-.5h11.793l-3.147-3.146a.5.5 0 0 1 .708-.708l4 4a.5.5 0 0 1 0 .708l-4 4a.5.5 0 0 1-.708-.708L13.293 8.5H1.5A.5.5 0 0 1 1 8"/>',
    'up': '<path fill-rule="evenodd" d="M8 15a.5.5 0 0 0 .5-.5V2.707l3.146 3.147a.5.5 0 0 0 .708-.708l-4-4a.5.5 0 0 0-.708 0l-4 4a.5.5 0 1 0 .708.708L7.5 2.707V14.5a.5.5 0 0 0 .5.5"/>',
    'list': '<path fill-rule="evenodd" d="M2.5 12a.5.5 0 0 1 .5-.5h10a.5.5 0 0 1 0 1H3a.5.5 0 0 1-.5-.5m0-4a.5.5 0 0 1 .5-.5h10a.5.5 0 0 1 0 1H3a.5.5 0 0 1-.5-.5m0-4a.5.5 0 0 1 .5-.5h10a.5.5 0 0 1 0 1H3a.5.5 0 0 1-.5-.5"/>',
    'x': '<path d="M2.146 2.854a.5.5 0 1 1 .708-.708L8 7.293l5.146-5.147a.5.5 0 0 1 .708.708L8.707 8l5.147 5.146a.5.5 0 0 1-.708.708L8 8.707l-5.146 5.147a.5.5 0 0 1-.708-.708L7.293 8z"/>',
    'plus': '<path fill-rule="evenodd" d="M8 2a.5.5 0 0 1 .5.5v5h5a.5.5 0 0 1 0 1h-5v5a.5.5 0 0 1-1 0v-5h-5a.5.5 0 0 1 0-1h5v-5A.5.5 0 0 1 8 2"/>',
    'open': '<path fill-rule="evenodd" d="M8.636 3.5a.5.5 0 0 0-.5-.5H1.5A1.5 1.5 0 0 0 0 4.5v10A1.5 1.5 0 0 0 1.5 16h10a1.5 1.5 0 0 0 1.5-1.5V7.864a.5.5 0 0 0-1 0V14.5a.5.5 0 0 1-.5.5h-10a.5.5 0 0 1-.5-.5v-10a.5.5 0 0 1 .5-.5h6.636a.5.5 0 0 0 .5-.5"/><path fill-rule="evenodd" d="M16 .5a.5.5 0 0 0-.5-.5h-5a.5.5 0 0 0 0 1h3.793L6.146 9.146a.5.5 0 1 0 .708.708L15 1.707V5.5a.5.5 0 0 0 1 0z"/>',
    'search': '<path d="M11.742 10.344a6.5 6.5 0 1 0-1.397 1.398h-.001q.044.06.098.115l3.85 3.85a1 1 0 0 0 1.415-1.414l-3.85-3.85a1 1 0 0 0-.115-.1zM12 6.5a5.5 5.5 0 1 1-11 0 5.5 5.5 0 0 1 11 0"/>',
    'chat': '<path d="M8 15c4.418 0 8-3.134 8-7s-3.582-7-8-7-8 3.134-8 7c0 1.76.743 3.37 1.97 4.6-.097 1.016-.417 2.13-.771 2.966-.079.186.074.394.273.362 2.256-.37 3.597-.938 4.18-1.234A9 9 0 0 0 8 15"/>',
    'heart': '<path fill-rule="evenodd" d="M8 1.314C12.438-3.248 23.534 4.735 8 15-7.534 4.736 3.562-3.248 8 1.314"/>',
    'person': '<path d="M3 14s-1 0-1-1 1-4 6-4 6 3 6 4-1 1-1 1zm5-6a3 3 0 1 0 0-6 3 3 0 0 0 0 6"/>',
    'clock': '<path d="M8 3.5a.5.5 0 0 0-1 0V9a.5.5 0 0 0 .252.434l3.5 2a.5.5 0 0 0 .496-.868L8 8.71z"/><path d="M8 16A8 8 0 1 0 8 0a8 8 0 0 0 0 16m7-8A7 7 0 1 1 1 8a7 7 0 0 1 14 0"/>',
    'facebook': '<path d="M16 8.049c0-4.446-3.582-8.05-8-8.05C3.58 0-.002 3.603-.002 8.05c0 4.017 2.926 7.347 6.75 7.951v-5.625h-2.03V8.05H6.75V6.275c0-2.017 1.195-3.131 3.022-3.131.876 0 1.791.157 1.791.157v1.98h-1.009c-.993 0-1.303.621-1.303 1.258v1.51h2.218l-.354 2.326H9.25V16c3.824-.604 6.75-3.934 6.75-7.951"/>',
    'x-social': '<path d="M12.6.75h2.454l-5.36 6.142L16 15.25h-4.937l-3.867-5.07-4.425 5.07H.316l5.733-6.57L0 .75h5.063l3.495 4.633L12.601.75Zm-.86 13.028h1.36L4.323 2.145H2.865z"/>',
    'github': '<path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27s1.36.09 2 .27c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8"/>',
    'dribbble': '<path fill-rule="evenodd" d="M8 0C3.584 0 0 3.584 0 8s3.584 8 8 8c4.408 0 8-3.584 8-8s-3.592-8-8-8m5.284 3.688a6.8 6.8 0 0 1 1.545 4.251c-.226-.043-2.482-.503-4.755-.217-.052-.112-.096-.234-.148-.355-.139-.33-.295-.668-.451-.99 2.516-1.023 3.662-2.498 3.81-2.69zM8 1.18c1.735 0 3.323.65 4.53 1.718-.122.174-1.155 1.553-3.584 2.464-1.12-2.056-2.36-3.74-2.551-4A7 7 0 0 1 8 1.18m-2.907.642A43 43 0 0 1 7.627 5.77c-3.193.85-6.013.833-6.317.833a6.87 6.87 0 0 1 3.783-4.78zM1.163 8.01V7.8c.295.01 3.61.053 7.02-.971.199.381.381.772.555 1.162l-.27.078c-3.522 1.137-5.396 4.243-5.553 4.504a6.82 6.82 0 0 1-1.752-4.564zM8 14.837a6.8 6.8 0 0 1-4.19-1.44c.12-.252 1.509-2.924 5.361-4.269.018-.009.026-.009.044-.017a28.3 28.3 0 0 1 1.457 5.18A6.7 6.7 0 0 1 8 14.837m3.81-1.171c-.07-.417-.435-2.412-1.328-4.868 2.143-.338 4.017.217 4.251.295a6.77 6.77 0 0 1-2.924 4.573z"/>',
    'instagram': '<path d="M8 0C5.829 0 5.556.01 4.703.048 3.85.088 3.269.222 2.76.42a3.9 3.9 0 0 0-1.417.923A3.9 3.9 0 0 0 .42 2.76C.222 3.268.087 3.85.048 4.7.01 5.555 0 5.827 0 8.001c0 2.172.01 2.444.048 3.297.04.852.174 1.433.372 1.942.205.526.478.972.923 1.417.444.445.89.719 1.416.923.51.198 1.09.333 1.942.372C5.555 15.99 5.827 16 8 16s2.444-.01 3.298-.048c.851-.04 1.434-.174 1.943-.372a3.9 3.9 0 0 0 1.416-.923c.445-.445.718-.891.923-1.417.197-.509.332-1.09.372-1.942C15.99 10.445 16 10.173 16 8s-.01-2.445-.048-3.299c-.04-.851-.175-1.433-.372-1.941a3.9 3.9 0 0 0-.923-1.417A3.9 3.9 0 0 0 13.24.42c-.51-.198-1.092-.333-1.943-.372C10.443.01 10.172 0 7.998 0zm-.717 1.442h.718c2.136 0 2.389.007 3.232.046.78.035 1.204.166 1.486.275.373.145.64.319.92.599s.453.546.598.92c.11.281.24.705.275 1.485.039.843.047 1.096.047 3.231s-.008 2.389-.047 3.232c-.035.78-.166 1.203-.275 1.485a2.5 2.5 0 0 1-.599.919c-.28.28-.546.453-.92.598-.28.11-.704.24-1.485.276-.843.038-1.096.047-3.232.047s-2.39-.009-3.233-.047c-.78-.036-1.203-.166-1.485-.276a2.5 2.5 0 0 1-.92-.598 2.5 2.5 0 0 1-.6-.92c-.109-.281-.24-.705-.275-1.485-.038-.843-.046-1.096-.046-3.233s.008-2.388.046-3.231c.036-.78.166-1.204.276-1.486.145-.373.319-.64.599-.92s.546-.453.92-.598c.282-.11.705-.24 1.485-.276.738-.034 1.024-.044 2.515-.045zm4.988 1.328a.96.96 0 1 0 0 1.92.96.96 0 0 0 0-1.92m-4.27 1.122a4.109 4.109 0 1 0 0 8.217 4.109 4.109 0 0 0 0-8.217m0 1.441a2.667 2.667 0 1 1 0 5.334 2.667 2.667 0 0 1 0-5.334"/>',
}


# ---------------------------------------------------------------- helpers

def icon(name):
    return f'<svg class="icon" viewBox="0 0 16 16" aria-hidden="true">{ICONS[name]}</svg>'


def pic(name, alt, small=640, cls='', eager=False, sizes='100vw'):
    """AVIF with a JPG for older browsers. small = width of the smaller file."""
    w, h = Image.open(ROOT / 'img' / f'{name}.jpg').size
    load = 'fetchpriority="low" decoding="async"' if eager == 'low' else 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''

    def srcset(ext):
        if not small:
            return f'srcset="img/{name}.{ext}"'
        return f'srcset="img/{name}-{small}.{ext} {small}w, img/{name}.{ext} {w}w" sizes="{sizes}"'
    extra = f' {srcset("jpg")}' if small else ''
    return f'''<picture{c}>
<source type="image/avif" {srcset("avif")}>
<img src="img/{name}.jpg"{extra} width="{w}" height="{h}" alt="{html.escape(alt)}" {load}>
</picture>'''


BLOCK = 'html|head|body|header|nav|main|footer|section|article|aside|div|ul|ol|li|dl|dt|dd|figure|figcaption|form|picture|p|h1|h2|h3|h4|button|a|label|dialog|blockquote|address|svg|g|script|span|b|strong'


def tidy(text):
    """Indents line by line, from the open and close tags of each line."""
    out, depth = [], 0
    for line in text.split('\n'):
        s = line.strip()
        if not s:
            if out and out[-1]:
                out.append('')
            continue
        opens = len(re.findall(rf'<(?:{BLOCK})(?=[\s>])(?![^>]*/>)', s))
        closes = len(re.findall(rf'</(?:{BLOCK})>', s))
        lead = len(re.match(rf'(?:</(?:{BLOCK})>)*', s)[0].split('</')) - 1
        out.append('  ' * max(0, depth - lead) + s)
        depth += opens - closes
    return '\n'.join(out).strip() + '\n'


def tags(items, cls='', extra=''):
    c = f' class="{cls}"' if cls else ''
    return f'<ul{c}{extra}>\n' + '\n'.join(f'<li>{i}</li>' for i in items) + '\n</ul>'


def paras(*texts):
    return '\n'.join(f'<p>{t}</p>' for t in texts)


def many(items):
    return '\n'.join(items)


def field(fid, label, kind='text', name=None, auto='', req=True, error='', wide=False, rows=6, note=''):
    a = f' autocomplete="{auto}"' if auto else ''
    r = ' required' if req else ''
    if kind == 'textarea':
        ctl = f'<textarea class="form-control" id="{fid}" name="{name or fid}" rows="{rows}"{r}></textarea>'
    else:
        ctl = f'<input class="form-control" type="{kind}" id="{fid}" name="{name or fid}"{a}{r}>'
    small = f' <small>({note})</small>' if note else '' if req else ' <small>(optional)</small>'
    err = f'\n<div class="invalid-feedback">{error}</div>' if error else ''
    return f'<div class="field{" wide" if wide else ""}">\n<label for="{fid}">{label}{small}</label>\n{ctl}{err}\n</div>'


def dialog(did, title, body, cls=''):
    return f'''<dialog class="dialog{" " + cls if cls else ""}" tabindex="-1" id="{did}" aria-labelledby="{did}Label">
<div class="dialog-header">
<h2 id="{did}Label">{title}</h2>
<button type="button" class="close-button" data-bs-dismiss="dialog" aria-label="Close">{icon('x')}</button>
</div>
<div class="dialog-body">
{body}
</div>
</dialog>'''


def slider(sid, label, slides, bar, cls='', what='Slide'):
    """slides = list of (class, html). The bar holds arrows and dots."""
    items = many(f'<div class="carousel-item{" " + c if c else ""}{" active" if i == 0 else ""}">\n{s}\n</div>' for i, (c, s) in enumerate(slides))
    prev = f'<button type="button" class="arrow prev" data-bs-target="#{sid}" data-bs-slide="prev" aria-label="Previous {what.lower()}">{icon("left")}</button>'
    nxt = f'<button type="button" class="arrow next" data-bs-target="#{sid}" data-bs-slide="next" aria-label="Next {what.lower()}">{icon("right")}</button>'
    controls = f'{prev}\n{nxt}'
    if bar:
        dots = many(f'<button type="button" data-bs-target="#{sid}" data-bs-slide-to="{i}"{" class=" + chr(34) + "active" + chr(34) + " aria-current=" + chr(34) + "true" + chr(34) if i == 0 else ""} aria-label="{what} {i + 1} of {len(slides)}"></button>' for i in range(len(slides)))
        controls = f'<div class="slider-bar">\n{prev}\n<div class="carousel-indicators dots">\n{dots}\n</div>\n{nxt}\n</div>'
    return f'''<div id="{sid}" class="carousel carousel-fade{" " + cls if cls else ""}" role="region" aria-roledescription="carousel" aria-label="{label}">
<div class="carousel-inner">
{items}
</div>
{controls}
</div>'''


# ---------------------------------------------------------------- shared parts

NAV = [('Home', 'page-top'), ('Services', 'services'), ('Works', 'work'), ('About', 'about'), ('Blog', 'blog'), ('Contact', 'contact')]
PHONE = '<a href="tel:+16165550142">+1 (616) 555-0142</a>'
MAIL = '<a href="mailto:info@orchid.example.com">info@orchid.example.com</a>'


def nav_items(page):
    out = []
    for label, target in NAV:
        if page == 'index.html':
            href, now = f'#{target}', ' aria-current="true"' if target == 'page-top' else ''
        elif target == 'blog':
            href, now = 'blog.html', ' aria-current="page"' if page == 'blog.html' else ' aria-current="true"' if page == 'blog-single.html' else ''
        else:
            href, now = 'index.html' if target == 'page-top' else '#contact' if target == 'contact' else f'index.html#{target}', ''
        out.append((label, href, now))
    return out


def header(page):
    items = nav_items(page)
    top = tags([f'<a href="{h}"{n}><span>{l}</span></a>' for l, h, n in items], 'main-nav')
    side = tags([f'<a href="{h}">{l}</a>' for l, h, n in items], 'drawer-nav')
    home = '#page-top' if page == 'index.html' else 'index.html'
    return f'''<a class="skip-link" href="#main">Skip to the content</a>

<!-- Navigation bar -->
<header class="site-header">
<div class="container">
<a class="brand" href="{home}"><img src="img/logo.svg" width="140" height="72" alt="Orchid design studio, home"></a>
<nav aria-label="Main">
{top}
</nav>
<button type="button" class="nav-open" data-bs-toggle="drawer" data-bs-target="#navDrawer" aria-controls="navDrawer" aria-label="Open the menu">{icon('list')}</button>
</div>
</header>''', f'''<!-- Menu for phones -->
<dialog class="drawer drawer-end on-dark" tabindex="-1" id="navDrawer" aria-labelledby="navDrawerLabel">
<div class="drawer-header">
<h2 id="navDrawerLabel">Menu</h2>
<button type="button" class="close-button" data-bs-dismiss="drawer" aria-label="Close the menu">{icon('x')}</button>
</div>
<div class="drawer-body">
<nav aria-label="Main, small screens">
{side}
</nav>
</div>
</dialog>'''


def footer():
    social = tags([f'<a href="{u}">{n}</a>' for n, u in [('Twitter', 'https://x.com/'), ('Facebook', 'https://www.facebook.com/'),
                                                        ('Dribbble', 'https://dribbble.com/'), ('LinkedIn', 'https://www.linkedin.com/')]])
    form = f'''<form class="fields fields-two" id="contactForm" data-demo-form data-bs-validate novalidate>
{field('name', 'Name', auto='name', error='Please enter your name.')}
{field('email', 'Email address', 'email', auto='email', error='Please enter an address such as name@example.com.')}
{field('phone', 'Phone', 'tel', auto='tel', req=False)}
{field('subject', 'Subject', req=False)}
{field('message', 'Message', 'textarea', error='Please write a few words.', wide=True, rows=5)}
<div class="wide">
<button type="submit" class="btn-solid theme-primary">Send Message</button>
</div>
</form>'''
    place = '''<img class="map" src="img/map.svg" width="840" height="430" alt="Street sketch: Orchid is on Louis Street, between Monroe Avenue and Ottawa Avenue, one block east of the Grand River" fetchpriority="low" decoding="async">
<div class="map-text">
<p>58 Louis St. NW, Ste. 520, fifth floor. Ring at the green door.</p>
<a class="btn-outline theme-primary" href="https://www.google.com/maps/search/?api=1&amp;query=Louis+St+NW+Grand+Rapids+MI+49503">Open Google Maps</a>
</div>'''
    return f'''<!-- Footer with contact details -->
<footer class="site-footer on-dark" id="contact">
<div class="container">
<div class="footer-grid">
<div class="footer-logo"><img src="img/logo-white.svg" width="140" height="72" alt="Orchid design studio"></div>
<div>
<h2>Social</h2>
{social}
</div>
<div>
<h2>Location</h2>
<address>58 Louis St. NW, Ste. 520<br>Grand Rapids, MI 49503</address>
<button type="button" class="pill" data-bs-toggle="dialog" data-bs-target="#cssMapModal">View on the map</button>
</div>
<div class="footer-contact">
<h2>Get in Touch</h2>
{PHONE}
{MAIL}
<button type="button" class="pill" data-bs-toggle="dialog" data-bs-target="#feedModal">Send us your feedback</button>
</div>
</div>
<div class="copyright">
<span class="stars" aria-hidden="true"></span>
<p>&copy; <span data-year>2026</span> Orchid. Design by <a href="https://uicookies.com/">uiCookies</a></p>
</div>
</div>
</footer>

<a class="to-top" id="toTop" href="#page-top" aria-label="Back to the top">{icon('up')}</a>

<!-- Map -->
{dialog('cssMapModal', 'Our Location', place)}

<!-- Message form -->
{dialog('feedModal', 'Send us your feedback', form)}'''


def write(page, title, desc, body, extra=''):
    top, drawer = header(page)
    text = f'''<!doctype html>
<html lang="en" data-bs-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#6145d6">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="Orchid Blog" href="feed.xml">
<link rel="preload" href="assets/fonts/roboto-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/vendor/bootstrap6/css/bootstrap.min.css">
<link rel="stylesheet" href="assets/css/base.css">
<link rel="stylesheet" href="assets/css/style.css">
<script type="importmap">{{"imports": {{"bootstrap": "./assets/vendor/bootstrap6/js/bootstrap.bundle.min.js"}}}}</script>
<script type="module" src="assets/js/main.js"></script>
</head>
<body id="page-top">
{top}

{body}

{footer()}

{extra}

{drawer}
</body>
</html>'''
    (ROOT / page).write_text(tidy(text))


# ---------------------------------------------------------------- index.html

BULB = '<path d="M32 8a18 18 0 0 0-11 32c2.500 2 4 4.500 4 8h14c0-3.500 1.500-6 4-8A18 18 0 0 0 32 8z"/><path d="M26 53h12M28 58h8M29 48V36l-4-8 7 4 7-4-4 8v12"/>'

SERVICES = [
    ('logo', 'Logo &amp; Graphic Design', 'A logo has to work on a van door and on a phone. We draw it in one color first, test it small, and only then talk about violet or green.',
     BULB,
     'You get a mark that still looks right when somebody photocopies it.',
     ['Three sketches after one talk of about an hour', 'The chosen logo in color, in black and in white', 'Files for print, web and sign makers', 'A two-page sheet with colors, typeface and spacing'],
     'From $950, ready in 2 to 3 weeks.'),
    ('web', 'Web Design &amp; Development', 'We design and build in the same room, so the finished site looks like the drawing. You can change every text and picture yourself.',
     '<rect x="6" y="10" width="52" height="44" rx="2"/><path d="M6 21h52M12 15.500h.01M18 15.500h.01M24 15.500h.01"/>',
     'You get a website that your own team can look after.',
     ['A plan of all pages before the first drawing', 'Design for phone and desktop at the same time', 'Texts and pictures you can change without us', 'A morning of training and three months of small fixes'],
     'From $3,200, ready in 5 to 7 weeks.'),
    ('marketing', 'Online Marketing', 'One newsletter people read is worth more than ten they delete. We plan the year, write the texts and tell you what each month brought.',
     '<g transform="rotate(-14 32 32)"><path d="M8 27v11h8l26 12V15L16 27z"/><path d="M16 27v11M19 39.500 23 53h7l-3.500-10M48 26c4 3 4 10 0 13M53 20c7 6 7 19 0 25"/></g>',
     'You get a steady plan instead of a busy week in December.',
     ['A calendar for twelve months', 'Two newsletters and four posts each month', 'Ads only when they pay for themselves', 'One page of results, in plain words'],
     '$480 a month, and you can stop at the end of any month.'),
    ('seo', 'Search Engine Optimisation', 'We look up what your customers type into the search field, then put clear answers on your pages. No tricks, and no promise of first place.',
     '<rect x="7" y="45" width="6" height="11"/><rect x="18" y="37" width="6" height="19"/><rect x="29" y="28" width="6" height="28"/><rect x="40" y="18" width="6" height="38"/><rect x="51" y="8" width="6" height="48"/>',
     'You get a list of repairs in the order in which they help.',
     ['The searches that bring customers to you, and those that do not', 'Titles and texts for your ten most important pages', 'Slow pages found and explained', 'A second look after three months'],
     'First report $380, ready in 8 working days.'),
]

PROCESS = [
    ('Meet', 'One hour, good coffee, and you do most of the talking.',
     '<path d="M13 28h34v8c0 9-6 14-17 14s-17-5-17-14z"/><path d="M47 31h4a5.500 5.500 0 0 1 0 11h-5M8 56h46M23 21c-3-3 3-5 0-9M30 21c-3-3 3-5 0-9M37 21c-3-3 3-5 0-9"/>'),
    ('Research', 'We read, count and ask your customers.',
     '<circle cx="38" cy="25" r="17"/><circle cx="38" cy="25" r="11.500"/><path d="m25.500 36.500-15 14.500a4 4 0 0 0 5.700 5.700l14.800-15M31.500 25a6.500 6.500 0 0 1 6.500-6.500"/>'),
    ('Cultivate Ideas', 'Three directions on paper. One of them grows.',
     f'<g transform="translate(-5 1) scale(.9)" stroke-width="2.200">{BULB}</g><g transform="translate(33 28) scale(.5)" stroke-width="4">{BULB}</g>'),
    ('Solve Problems', 'We build it, test it and hand over the keys.',
     '<rect x="14" y="7" width="37" height="50" rx="2"/><path d="m21 20 3 3 5-6M35 21h9M21 33l3 3 5-6M35 34h9M21 46l3 3 5-6M35 47h9"/>'),
]

FILTERS = [('all', 'All'), ('design', 'Design'), ('development', 'Development'), ('marketing', 'Marketing'), ('branding', 'Branding')]
WORKS = [
    ('walks', 'Riverside Walks', ['design', 'development'], 'Person with a phone on a park bench, trees behind', 'Riverside Parks Trust',
     'Eleven walks along the river, each with its length, its benches and its last bus. The page loads on a bad connection, because that is where people open it.',
     'People used to call us and ask where the path begins. Now they are already on it.'),
    ('tree', 'Winter at Pine Ridge', ['marketing', 'branding'], 'Old red truck under fresh snow at the edge of a forest', 'Pine Ridge Tree Farm',
     'The farm sells trees for five weeks a year. We photographed its old red truck in the snow and put it on the posters, the price tags and one letter to last year’s buyers.',
     'By the second weekend we had to print more tags.'),
    ('watch', 'Harrow Watch Repair', ['design', 'development'], 'Wristwatch with a marble dial and black strap on wood', 'Harrow Watch Repair',
     'A website with one job: send a photo of your watch and get a price the next day. The form has four fields, and the answer comes from the workbench.',
     'I quote before my first coffee and repair for the rest of the day.'),
    ('opening', 'Late Opening Week', ['marketing', 'branding'], 'Crowded shopping street at sunset between tall buildings', 'Old Town Traders',
     'Thirty-one shops stayed open until ten for a week. We drew one lantern for all the windows and a map that fits into a coat pocket.',
     'It looked like one idea, not like thirty-one shops arguing.'),
    ('riding', 'Greyfield Riding School', ['marketing', 'design'], 'Head of a gray horse with a bridle under a pale sky', 'Greyfield Riding School',
     'New course cards, a clear price list and a letter to parents. The gray mare Juno is on every page, because the children ask for her first.',
     'The beginners’ course was full before the holidays started.'),
    ('terrace', 'Terrace Homes', ['development', 'branding'], 'Rows of town houses on a hill in warm evening light', 'Terrace Homes',
     'A name, a sign and a website for an office that rents out old row houses. Each house has a page with real room sizes, the heating bill and the noise of the street.',
     'Fewer visits, but almost every visitor signs.'),
    ('cafe', 'Filament Café', ['design', 'development'], 'Café counter with grinders below bare light bulbs', 'Filament Café',
     'The menu changes daily, so the website is the menu. The barista types it into a phone before opening, and the screen above the counter follows.',
     'Nobody has asked me about the soup since March.'),
    ('stationery', 'Paper &amp; Petal', ['branding', 'design'], 'Blank white card on a brown envelope beside a pink flower', 'Paper &amp; Petal',
     'A flower shop that also writes your card. We designed the cards, the envelopes and a stamp, all in one green ink to keep printing cheap.',
     'Customers keep the card longer than the flowers.'),
    ('paint', 'Dunmore Colour Day', ['marketing', 'branding'], 'Open color fan with rows of paint shades', 'Dunmore Paints',
     'One Saturday a year Dunmore mixes any color you bring, from a leaf to a bus ticket. We made the invitation: a color fan with 48 empty fields.',
     'People came with shells, socks and one tomato.'),
]

TEAM = [
    ('ortiz', 'Kenneth Ortiz', 'Director', 'Kenneth Ortiz in a dark patterned shirt'),
    ('silva', 'Renata Silva', 'Designer', 'Renata Silva in a striped jacket, smiling'),
    ('phan', 'Daniel Phan', 'Developer', 'Daniel Phan in a light denim shirt'),
]

COUNTERS = [('Happy clients served', '236'), ('Cups of coffee', '10,650'), ('Work hours', '31,260'), ('Projects done', '386')]

QUOTES = [
    ('client-1', 'Orchid asked more questions in one hour than our last agency did in a year. The new site answers the phone for us, and we cut hair in peace.', 'Maren Holt, Isla Hair Studio'),
    ('client-2', 'We wanted a logo. We got a logo, a shorter menu and the advice to stop paying for ads that nobody clicked. The advice was free.', 'Lena Castillo, Hearth &amp; Rye Bakers'),
    ('client-3', 'Every date they gave us was kept, and when one was in danger they called first. In our trade that is rarer than a dry spring.', 'Tobias Lund, Saltmarsh Boat Yard'),
]

LOGOS = [('bruin', 'Bruin Data'), ('isla', 'Isla Hair Studio'), ('duck', 'Paper Duck Print Shop'), ('oxbow', 'Oxbow Strength'),
         ('saltmarsh', 'Saltmarsh Boat Yard'), ('rye', 'Hearth &amp; Rye Bakers'), ('northgate', 'Lone Peak'), ('harbor', 'Vantage Photographers')]

CARDS = [('lights', 14, 52), ('road', 9, 38), ('knobs', 11, 30), ('gears', 6, 27), ('bus', 8, 41), ('ride', 17, 64)]


def index():
    hero = slider('x-corp-carousel', 'Introduction', [
        ('', f'''{pic('hero-1', '', 1100, 'hero-photo', True)}
<div class="container">
<div class="hero-text">
<h1>Creative Ideas &amp; Solutions</h1>
<p>Orchid is a small design studio in Grand Rapids. We draw logos, build websites and help people find both.</p>
<a class="btn-solid theme-primary btn-white" href="#services">Get Started</a>
</div>
</div>'''),
        ('hero-night', f'''{pic('hero-2', '', 1100, 'hero-photo', 'low')}
<div class="container">
<div class="hero-text">
<h2>Clean &amp; Fresh Design</h2>
<p>We leave out what nobody needs. What stays is easy to read, quick to load and simple to keep up to date.</p>
<button type="button" class="btn-solid theme-primary btn-white" data-bs-toggle="dialog" data-bs-target="#feedModal">Work With Us Today</button>
</div>
</div>''')], True, what='Slide')

    services = many(f'''<article class="service">
<svg class="service-icon" viewBox="0 0 64 64" aria-hidden="true">{art}</svg>
<div>
<h3>{name}</h3>
<p>{text}</p>
<button type="button" class="btn-outline theme-primary" data-bs-toggle="dialog" data-bs-target="#service-{key}">Read More<span class="visually-hidden"> about {name}</span></button>
</div>
</article>''' for key, name, text, art, *_ in SERVICES)

    process = many(f'''<li>
<span class="process-circle"><svg class="process-icon" viewBox="0 0 64 64" stroke="url(#lineColor)" aria-hidden="true">{art}</svg></span>
<h3>{name}</h3>
<p>{text}</p>
</li>''' for name, text, art in PROCESS)

    def tile(i, w):
        key, name, groups, alt, *_ = w
        more = ' data-extra' if i > 5 else ''
        return f'''<li data-group="{' '.join(groups)}"{more}>
<button type="button" class="tile" data-bs-toggle="dialog" data-bs-target="#portfolioModal{i + 1}">
{pic('work-' + key, alt, eager='low' if i > 5 else False, sizes='(width < 768px) 100vw, 400px')}
<span class="tile-text"><span>{' / '.join(g.capitalize() for g in groups)}</span> <strong>{name}</strong></span>
<span class="tile-open">{icon('open')}</span>
</button>
</li>'''

    team = many(f'''<li class="tile person">
{pic('team-' + key, alt, None)}
<div class="person-links">
<a href="https://x.com/" aria-label="{name} on Twitter">{icon('x-social')}</a>
<a href="https://github.com/" aria-label="{name} on GitHub">{icon('github')}</a>
</div>
<div class="tile-text">
<h3>{name}</h3>
<p>{role}</p>
</div>
</li>''' for key, name, role, alt in TEAM)

    quotes = slider('testimonial-carousel', 'Client quotes', [('', f'''<figure>
<img src="img/{img}.jpg" width="240" height="240" alt="" loading="lazy">
<blockquote>
<p>{text}</p>
</blockquote>
<figcaption>{who}</figcaption>
</figure>''') for img, text, who in QUOTES], True, what='Quote')

    def card(key, talk, likes):
        p = next(p for p in POSTS if p['id'] == key)
        return f'''<article class="post-card">
<div class="post-card-head">
<time datetime="{p['iso']}">{p['date']}</time>
<h3><a href="blog.html#post-{key}">{p['title']}</a></h3>
</div>
<div class="post-card-photo">
{pic('blog-' + key, p['alt'], sizes='(width < 768px) 100vw, 400px')}
<div class="post-card-foot">
<span>{icon('chat')}<span class="visually-hidden">Comments: </span>{talk}</span>
<span>{icon('heart')}<span class="visually-hidden">Likes: </span>{likes}</span>
<span class="plus">{icon('plus')}</span>
</div>
</div>
</article>'''

    service_dialogs = many(dialog(f'service-{key}', name, f'''<p>{lead}</p>
{tags(points)}
<p class="service-price">{price}</p>
<button type="button" class="btn-solid theme-primary" data-ask="{html.unescape(name)}">Ask About This</button>''', 'service-dialog')
                            for key, name, text, art, lead, points, price in SERVICES)
    work_dialogs = many(dialog(f'portfolioModal{i + 1}', name, f'''<div class="work-details">
{pic('work-' + key, alt, sizes='(width < 768px) 100vw, 420px')}
<div>
<p>{text}</p>
<dl>
<dt>Client:</dt>
<dd>{client}</dd>
<dt>Service:</dt>
<dd>{', '.join(g.capitalize() for g in groups)}</dd>
</dl>
<blockquote>
<p>{quote}</p>
</blockquote>
</div>
</div>''') for i, (key, name, groups, alt, client, text, quote) in enumerate(WORKS))

    write('index.html', 'Orchid | Design studio in Grand Rapids', 'Orchid is a design studio in Grand Rapids, Michigan. Three people draw logos, build websites and plan marketing for shops, farms and small firms.', f'''<main id="main">
<!-- Slider -->
<div class="hero on-dark">
{hero}
</div>

<!-- Services -->
<section class="section" id="services">
<div class="container">
<h2 class="section-title">What We Do</h2>
<div class="service-list">
{services}
</div>
</div>
</section>

<!-- Working process -->
<section class="section section-grey" id="process">
<div class="container">
<h2 class="section-title">Our Working Process</h2>
<svg width="0" height="0" class="position-absolute" aria-hidden="true"><linearGradient id="lineColor" gradientUnits="userSpaceOnUse" x1="8" y1="10" x2="54" y2="56"><stop offset="0" stop-color="#2770d1"/><stop offset="1" stop-color="#6b3fd0"/></linearGradient></svg>
<ol class="process">
{process}
</ol>
</div>
</section>

<!-- Work with filter -->
<section class="section" id="work">
<div class="container">
<h2 class="section-title">A Selection of Our Work</h2>
<div class="filter" id="filter" role="group" aria-label="Show projects">
{many(f'<button type="button" data-filter="{k}" aria-pressed="{str(k == "all").lower()}"><span>{t}</span></button>' for k, t in FILTERS)}
</div>
<p class="visually-hidden" id="filterStatus" role="status"></p>
<ul class="work-grid" id="grid">
{many(tile(i, w) for i, w in enumerate(WORKS))}
</ul>
<p class="more"><button type="button" class="btn-outline theme-primary btn-large" id="moreWorks" hidden>More Works</button></p>
</div>
</section>

<!-- About and team -->
<section class="section section-grey about" id="about">
<div class="container">
<h2 class="section-title">We Make Beautiful Websites</h2>
<p class="about-text">Orchid opened in 2015 above a bakery on Louis Street. We are still three people, and we still take on only as much work as three people can do well. You talk to the person who draws your logo and to the person who writes your code. Nobody in between takes notes, because nobody is in between.</p>
<div class="star-divider" aria-hidden="true"><span class="stars"></span></div>
<h2 class="section-title team-title">Meet The Team</h2>
<ul class="team on-dark">
{team}
</ul>
</div>
</section>

<!-- Counters -->
<section class="counters" id="countUp" aria-label="Orchid in numbers">
{pic('counter', '', 900)}
<div class="container">
<dl>
{many(f'<div>{chr(10)}<dt>{t}</dt>{chr(10)}<dd><span data-count>{n}</span>+</dd>{chr(10)}</div>' for t, n in COUNTERS)}
</dl>
</div>
</section>

<!-- Client quotes -->
<section class="section testimonials" id="testimonials">
<div class="container">
<h2 class="section-title">What Our Clients Say About Us</h2>
{quotes}
</div>
</section>

<!-- Client logos -->
<section class="section section-grey" id="clients">
<div class="container">
<h2 class="section-title">We Are Trusted By</h2>
{tags([f'<img src="img/logos/{k}.svg" width="190" height="150" alt="{n}" loading="lazy">' for k, n in LOGOS], 'clients')}
</div>
</section>

<!-- Blog -->
<section class="section" id="blog">
<div class="container">
<h2 class="section-title">Blog Posts</h2>
<div class="card-list">
{many(card(*c) for c in CARDS)}
</div>
<p class="more"><a class="btn-outline theme-primary btn-large" href="blog.html">More Blog Posts</a></p>
</div>
</section>

<!-- Call to action -->
<section class="section call-to-action" id="price">
<div class="container">
<h2>Tell us what you need, and get a price in two days.</h2>
<p>If somebody else can do it better, we will say so.</p>
<button type="button" class="btn-outline theme-primary btn-large" data-ask="A price for my project">Ask for a Price</button>
</div>
</section>
</main>''', f'''<!-- Services in detail -->
{service_dialogs}

<!-- Projects in detail -->
{work_dialogs}''')


# ---------------------------------------------------------------- blog

CATEGORIES = ['Inspiration', 'Lifestyle', 'Events', 'Travel', 'Technology', 'Education', 'Studio News']
TAGS = ['Print', 'Graphic', 'Internet', 'Web Design', 'Hosting', 'Affiliate']
BIKE = 'What a Bicycle Shop Taught Us About Front Pages'
POSTS = [
    dict(id='gauge', iso='2026-10-06', by='Kenneth Ortiz', cats=['Education'], tags=['Internet', 'Web Design'], alt='Round brass gauge with a white dial',
         title='Four Numbers That Tell You Whether Your Website Works',
         text=['Most reports about websites are forty pages long and end in a drawer. You need four numbers, once a month, on one line. How many people came, how many of them read more than one page, how many wrote or called, and how many of those became customers.',
               'Write the line into the same notebook each time. After half a year you will see things that no single report can show you, such as the quiet February that comes every year and is nobody’s fault.'],
         more=['If the first number falls and the others stay, you have lost visitors who never wanted to buy anything. Do nothing. If the third number falls while the first stays, something on the page is broken. Test your own form today, from a phone.',
               'The fourth number is the only one your accountant cares about, and the only one that no program can count for you. Ask every new customer how they found you, and write the answer down.']),
    dict(id='bicycle', iso='2026-09-14', by='Renata Silva', cats=['Inspiration'], tags=['Web Design', 'Graphic'], alt='White bicycle with a flower box against a yellow wall', gallery=True, link='blog-single.html',
         title=BIKE,
         text=['There is a bicycle shop two streets from our studio with one bicycle in the window. Not twelve, not a sale sign, one bicycle. The owner changes it on Mondays. I have walked past it for six years, and I could name you most of last summer’s bicycles.',
               'Then I looked at the front page we were designing that week. It had a slider with five offers, three boxes, a video and a map. I could not name one thing on it, and I had drawn it myself.']),
    dict(id='link-walk', iso='2026-09-02', cats=['Lifestyle'], tags=['Print'], quote='The best tool in our studio is a door. Walk around the block before you send the angry email.'),
    dict(id='ride', iso='2026-08-23', by='Renata Silva', cats=['Travel'], tags=['Graphic'], alt='Motorcyclist on an empty road under dark clouds',
         title='A Photo Day on the Road: Planning Around Bad Weather',
         text=['We had one day, one motorcycle and a forecast with a small sun on it. At nine the sky was black. The rider looked at us, we looked at the sky, and the catalog needed eight pictures by Friday.',
               'The dark clouds turned out to be the best thing about that day. Since then we plan every photo day with two lists: what we take in sunshine and what we take in the rain.'],
         more=['Our list for a bad day is short. Outlines against the sky, wet asphalt, details from close up, and faces under a roof. Bring two towels for every camera and a flask for every person.',
               'We used seven of the eight pictures from that morning. The eighth was planned for sunshine, and in the end nobody missed it.']),
    dict(id='bus', iso='2026-06-23', by='Kenneth Ortiz', cats=['Education'], tags=['Print'], alt='Rear of a yellow school bus',
         title='Back-to-School Campaigns Start in June',
         text=['When the yellow buses are back on the road, it is too late to advertise. Families have bought the shoes, booked the music lessons and chosen the after-school club. They decided in July, at the kitchen table.',
               'So we plan these campaigns in June. The texts are written before the holidays, the flyers are printed while the print shop is quiet, and the first letter arrives on the day the reports come home.'],
         more=['Three things belong on a flyer for parents: what it costs, which afternoon it is and who picks up the phone. Everything else can wait for the website.',
               'Print one version. Every year somebody asks for a second one for the older children, and every year both groups take the same one home.']),
    dict(id='link-studio', iso='2026-06-10', cats=['Studio News'], tags=['Internet'], quote='We have a new coffee machine, and Daniel has written a manual for it. It is longer than the one for our website.'),
    dict(id='gears', iso='2026-05-23', by='Daniel Phan', cats=['Technology'], tags=['Web Design', 'Hosting'], alt='Metal gears of different sizes in an old machine',
         title='The Parts of a Website Nobody Sees',
         text=['A client once asked me what the money is for when the design is finished. It is a fair question. The answer is behind the page, where it is dark and everything has to turn at the same time.',
               'There is the copy that is made every night and tested once a month. There is the certificate, the spam filter, the page that appears when somebody mistypes an address, and the small program that makes pictures lighter.'],
         more=['None of it can be shown in a meeting. You notice it only when it is missing, usually on a Sunday. That is why our offers have a line called “the machine room”, with a list of what is in it.',
               'If you already have a website, ask one question this week: when was the last copy made, and has anybody ever tried to open it?']),
    dict(id='knobs', iso='2026-04-23', by='Daniel Phan', cats=['Technology'], tags=['Internet'], alt='Rows of knobs on a sound mixing desk',
         title='Turn One Knob at a Time: How to Test a Page',
         text=['Last spring a shop changed its button, its headline and its prices on the same morning. Orders went up. Nobody knows why, and nobody dares to touch the page again.',
               'Think of a mixing desk. A sound engineer turns one knob, listens, and turns the next. A page wants the same patience: change one thing, wait two weeks, write down what happened.'],
         more=['Two weeks, because Mondays are not like Saturdays. If fewer than a hundred people see the page in that time, do not test at all. Ask five customers instead and watch their faces.',
               'Start with the headline. It costs nothing to change, everyone reads it, and it is wrong more often than the color of the button.']),
    dict(id='link-idea', iso='2026-03-30', cats=['Inspiration'], tags=['Graphic'], quote='If you cannot draw your logo from memory with a pencil, your customers cannot either.'),
    dict(id='lights', iso='2026-02-23', by='Renata Silva', cats=['Events'], tags=['Print', 'Graphic'], alt='Strings of light bulbs against an evening sky',
         title='How We Lit a Small Street Festival With One Poster',
         text=['The budget was small: one poster, one color, two hundred copies. The festival itself had something no poster could match, forty strings of light above a street that is usually dark.',
               'So we printed the night. The whole sheet was black, and the paper showed through as small white dots. From across the road it looked like lights, and from close up the dots were the names of the bands.'],
         more=['We hung the posters at the height of a child’s eyes, because children stop and parents then have to stop too. It is an old trick, and it still works.',
               'The rain came on the second evening, and people stayed. A week later we saw the poster in three kitchen windows. That is the only prize we have ever wanted.']),
    dict(id='road', iso='2026-01-23', by='Daniel Phan', cats=['Technology'], tags=['Internet', 'Hosting'], alt='Red light trails on a country road at night',
         title='Faster Pages: Where the Seconds Go',
         text=['A page that needs six seconds feels broken after three. I timed the start pages of twelve small firms in our town over a mobile connection. The average was a little over five seconds.',
               'Most of that time went into pictures. They were made for posters and then squeezed into a space as wide as a thumb. The phone has to load all of it before it can throw nine tenths of it away.'],
         more=['The second thief is everything that comes from somewhere else: the map, the chat window, four fonts and a counter that nobody has opened since 2019. Take them out one after the other and time the page again.',
               'After an afternoon of this, nine of the twelve pages took less than two seconds. No new server, no new design. We only stopped sending things that nobody had asked for.']),
    dict(id='link-affiliate', iso='2026-01-08', cats=['Education'], tags=['Affiliate'], quote='If you are paid for a recommendation, say it in the same sentence and not at the bottom of the page.'),
]
MONTHS = 'January February March April May June July August September October November December'.split()
for p in POSTS:
    y, m, d = p['iso'].split('-')
    p['date'] = f'{MONTHS[int(m) - 1]} {int(d)}, {y}'

SHARE = [('facebook', 'Facebook', 'https://www.facebook.com/', '#3b5998'), ('x-social', 'Twitter', 'https://x.com/', '#1b75b1'),
         ('dribbble', 'Dribbble', 'https://dribbble.com/', '#c9336f'), ('instagram', 'Instagram', 'https://www.instagram.com/', '#7d3fa8')]
PHOTOS = [('blog-ride', 'Motorcyclist on an empty road under dark clouds'), ('blog-lights', 'Strings of light bulbs against an evening sky'), ('work-cafe', 'Café counter with grinders below bare light bulbs'),
          ('work-riding', 'Head of a gray horse with a bridle'), ('blog-gears', 'Metal gears in an old machine'), ('work-terrace', 'Rows of town houses on a hill'),
          ('blog-lamp', 'Headlamp and handlebar of a bicycle'), ('work-paint', 'Open color fan with rows of paint shades')]


def link_to(kind, value):
    return f'blog.html?{kind}={value.replace(" ", "+")}'


def share():
    return '<div class="post-share">\n' + many(f'<a href="{u}" style="--tile: {c}" aria-label="Share on {n}">{icon(k)}</a>' for k, n, u, c in SHARE) + '\n</div>'


def meta(p):
    cats = ', '.join(f'<a href="{link_to("category", c)}">{c}</a>' for c in p['cats'])
    return f'''<ul class="post-meta">
<li>{p['by']}</li>
<li><time datetime="{p['iso']}">{p['date']}</time></li>
<li>{cats}</li>
</ul>'''


def gallery(eager='low'):
    size = '(width < 1024px) 100vw, 830px'
    return slider('blogGalleryPost', 'Two bicycles', [('', pic('blog-bicycle', 'White bicycle with a flower box against a yellow wall', eager=eager, sizes=size)),
                                                     ('', pic('blog-lamp', 'Headlamp and handlebar of a bicycle', eager='low', sizes=size))], False, what='Picture')


def sidebar():
    popular = ['bicycle', 'road', 'lights', 'gauge', 'ride']
    by = {p['id']: p for p in POSTS}
    pops = tags([f'''<a href="{by[k].get('link') or 'blog.html#post-' + k}">
<img src="img/thumb-{k}.jpg" width="128" height="128" alt="" loading="lazy">
<span>{by[k]['title']} <time datetime="{by[k]['iso']}">{by[k]['date']}</time></span>
</a>''' for k in popular], 'popular')
    months = list(dict.fromkeys(p['iso'][:7] for p in POSTS))
    arch = tags([f'<a href="blog.html?month={m}">{MONTHS[int(m[5:]) - 1]} {m[:4]}</a>' for m in months], 'widget-list')
    photos = tags([f'<a href="img/{k}.jpg" data-photo="{c}"><img src="img/thumb-{k.split("-")[1]}.jpg" width="128" height="128" alt="{c}" loading="lazy"></a>' for k, c in PHOTOS], 'photos', ' id="photoStream"')
    return f'''<!-- Sidebar -->
<aside class="sidebar" aria-label="More from the blog">
<form class="search" action="blog.html" method="get" role="search">
<input type="search" name="q" aria-label="Search the blog" placeholder="Search for:" required>
<button type="submit" aria-label="Search">{icon('search')}</button>
</form>
<section class="widget">
<h2>Popular Posts</h2>
{pops}
</section>
<section class="widget">
<h2>Blog Categories</h2>
{tags([f'<a href="{link_to("category", c)}">{c}</a>' for c in CATEGORIES], 'widget-list')}
</section>
<section class="widget">
<h2>Archive</h2>
{arch}
</section>
<section class="widget">
<h2>Tag Cloud</h2>
{tags([f'<a href="{link_to("tag", c)}">{c}</a>' for c in TAGS], 'tags')}
</section>
<section class="widget">
<h2>Photos</h2>
{photos}
</section>
<section class="widget">
<h2>Meta</h2>
{tags(['<a href="login.html">Login</a>', '<a href="feed.xml">Entries RSS</a>', '<a href="comments.xml">Comments RSS</a>', '<a href="https://wordpress.org/">WordPress.org</a>'], 'widget-list')}
</section>
</aside>'''


PHOTO_DIALOG = f'''<!-- Large view of the sidebar photos -->
{dialog('photoDialog', 'Photos', f"""<img src="img/{PHOTOS[0][0]}-640.jpg" width="1200" height="740" alt="" fetchpriority="low" decoding="async">
<div class="photo-bar">
<p aria-live="polite"></p>
<button type="button" class="arrow" data-step="-1" aria-label="Previous photo">{icon('left')}</button>
<button type="button" class="arrow" data-step="1" aria-label="Next photo">{icon('right')}</button>
</div>""", 'photo-dialog')}'''


def blog():
    def post(i, p):
        data = f'id="post-{p["id"]}" data-category="{",".join(p["cats"])}" data-month="{p["iso"][:7]}" data-tags="{",".join(p["tags"])}"'
        if 'quote' in p:
            return f'''<article class="post" {data} aria-label="Link of {p['date']}">
<a class="link-post" href="https://www.example.com/">
<p>{p['quote']}</p>
<span>www.example.com {icon('open')}</span>
</a>
</article>'''
        media = gallery() if p.get('gallery') else pic('blog-' + p['id'], p['alt'], eager=True if i == 0 else 'low', sizes='(width < 1024px) 100vw, 830px')
        title = f'<a href="{p["link"]}">{p["title"]}</a>' if p.get('link') else p['title']
        if p.get('link'):
            rest = f'<a class="btn-outline theme-primary" href="{p["link"]}" aria-label="Read more: {p["title"]}">Read More</a>'
        else:
            rest = f'<div class="post-more" id="more-{p["id"]}">\n{paras(*p["more"])}\n</div>\n<button type="button" class="btn-outline theme-primary" data-more="more-{p["id"]}" hidden>Read More</button>'
        return f'''<article class="post" {data}>
<div class="post-media{" gallery" if p.get("gallery") else ""}">
{media}
</div>
<div class="post-body">
<h2>{title}</h2>
{meta(p)}
{paras(*p['text'])}
{rest}
</div>
{share()}
</article>'''
    write('blog.html', 'Blog | Orchid', 'Notes from the Orchid studio about websites, posters, photo days and small campaigns, written by the three people who do the work.', f'''<main id="main" class="blog-page">
<div class="container with-sidebar">
<!-- Posts -->
<div>
<h1 class="visually-hidden">Blog</h1>
<p class="blog-status" id="blogStatus" role="status" hidden></p>
<div id="posts">
{many(post(i, p) for i, p in enumerate(POSTS))}
</div>

<!-- Pages -->
<nav class="pager" id="pager" aria-label="Blog pages" hidden>
<a class="prev" aria-label="Newer posts" aria-disabled="true" role="link">{icon('arrow-left')}</a>
<div class="pager-pages"></div>
<a class="next" aria-label="Older posts" aria-disabled="true" role="link">{icon('arrow-right')}</a>
</nav>
</div>

{sidebar()}
</div>
</main>''', PHOTO_DIALOG)


COMMENTS = [
    ('reader-1', 'Nadia Farrow', 'September 15, 2026', 'We tried this in our yarn shop on the same evening. One ball of wool in the window, in the middle of all that empty space. Three people came in to ask what was wrong.', [
        ('face-silva', 'Renata Silva', 'September 15, 2026', 'Did they buy the wool?', [
            ('reader-1', 'Nadia Farrow', 'September 16, 2026', 'All three. I am now looking for the next one.', [])])]),
    ('reader-2', 'Elise Brandt', 'September 18, 2026', 'How do you explain this to a boss who wants all five offers at the top? I have shown the numbers twice.', []),
]


def blog_single():
    p = POSTS[1]

    def comment(c):
        kids = '\n<ol>\n' + many(f'<li>\n{comment(k)}\n</li>' for k in c[4]) + '\n</ol>' if c[4] else ''
        return f'''<article class="comment">
<img src="img/{c[0]}.jpg" width="240" height="240" alt="" loading="lazy">
<div>
<header><span>{icon('person')}<b>{c[1]}</b></span> <span>{icon('clock')}{c[2]}</span></header>
<p>{c[3]}</p>
<button type="button" class="reply" data-name="{c[1]}">Reply<span class="visually-hidden"> to {c[1]}</span></button>
</div>
</article>{kids}'''
    write('blog-single.html', f'{BIKE} | Orchid', 'One bicycle in the window, changed on Mondays: why Renata Silva of Orchid now designs front pages with a single offer and a lot of empty space.', f'''<main id="main" class="blog-page">
<div class="container with-sidebar">
<div>
<!-- Post -->
<article class="post">
<div class="post-media gallery">
{gallery(True)}
</div>
<div class="post-body">
<h1>{p['title']}</h1>
{meta(p)}
{paras(*p['text'],
       'So we took things away. First the video, which started by itself and annoyed everyone. Then the map, because people who want the address look for the word “address”. Then four of the five offers. The client was nervous, and to be honest, so was I. What was left was one picture, one sentence and one button.',
       'The page has been online since May. More people now write to the firm than before, and most of them mention the thing in the picture. The other four offers are one click away, where the people who look for them find them. And the client changes the picture on Mondays. I did not even have to suggest it.')}
</div>
{share()}
</article>

<!-- Author -->
<section class="author" aria-labelledby="authorTitle">
<img src="img/face-silva.jpg" width="240" height="240" alt="Renata Silva" loading="lazy">
<div>
<h2 id="authorTitle">About the Author</h2>
<p>Renata Silva is the designer at Orchid and has drawn most of the logos on our wall. Before that Renata painted shop signs by hand, and still judges every typeface by how it looks from across the street.</p>
</div>
</section>

<!-- Older and newer post -->
<nav class="post-nav" aria-label="More posts">
<a href="blog.html#post-ride">{icon('arrow-left')} Older</a>
<a href="blog.html#post-gauge">Newer {icon('arrow-right')}</a>
</nav>

<!-- Comments -->
<section class="comments" id="comments">
<h2>Comments</h2>
<ol class="comment-list">
{many(f'<li>{chr(10)}{comment(c)}{chr(10)}</li>' for c in COMMENTS)}
</ol>
</section>

<!-- Comment form -->
<section class="add-comment" id="addComment">
<h2>Add Comment</h2>
<form class="fields" data-demo-form data-bs-validate novalidate>
{field('exampleInputName2', 'Name', name='name', auto='name', note='required', error='Please enter your name.')}
{field('exampleInputEmail2', 'Email', 'email', 'email', 'email', note='required, will not be shown', error='Please enter an address such as name@example.com.')}
{field('exampleInputWebsite2', 'Website', 'url', 'website', 'url', req=False, note='optional', error='Please enter a full address, beginning with https://')}
{field('exampleInputMessage', 'Message', 'textarea', 'message', note='required', error='Please write your comment.')}
<label class="check-line"><input type="checkbox" name="notify"> Notify me of follow-up comments</label>
<div>
<button type="submit" class="btn-solid theme-primary" data-done-text="Demo: not published">Submit</button>
</div>
</form>
</section>
</div>

{sidebar()}
</div>
</main>''', PHOTO_DIALOG)


# ---------------------------------------------------------------- small pages

def small_page(page, title, desc, h1, body):
    write(page, title, desc, f'''<main id="main" class="small-page">
<div class="container">
<h1>{h1}</h1>
{body}
</div>
</main>''')


def login():
    small_page('login.html', 'Login | Orchid', 'Login for the people who write the Orchid blog. Clients do not need an account: call the studio or send a message from the start page.', 'Login', f'''<!-- Login form -->
<p>For the people who write our blog.</p>
<form class="fields" data-demo-form data-bs-validate novalidate>
{field('loginEmail', 'Email address', 'email', 'email', 'username', error='Please enter an address such as name@example.com.')}
{field('loginPassword', 'Password', 'password', 'password', 'current-password', error='Please enter your password.')}
<label class="check-line"><input type="checkbox" name="remember"> Remember me on this device</label>
<button type="submit" class="btn-solid theme-primary" data-done-text="Demo: no real login">Log In</button>
</form>
<p><a href="blog.html">Back to the blog</a></p>''')


def not_found():
    small_page('404.html', 'Page not found | Orchid', 'This page of the Orchid website does not exist or has moved. Go back to the start page, read the blog or send us a message.', 'Page Not Found', '''<!-- Nothing here -->
<p>The page has moved, or the link has a typing error. The menu above still works, and so does the phone.</p>
<p class="more"><a class="btn-solid theme-primary" href="index.html">Back to the start page</a></p>''')


index()
blog()
blog_single()
login()
not_found()
