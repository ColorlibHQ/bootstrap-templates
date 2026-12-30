"""Writes the HTML pages and the search list of Unship. Run: python3 build.py"""
import html
import json
import pathlib
import re
from PIL import Image

ROOT = pathlib.Path(__file__).parent
ICONS = {
    'facebook': '<path d="M16 8.049c0-4.446-3.582-8.05-8-8.05C3.58 0-.002 3.603-.002 8.05c0 4.017 2.926 7.347 6.75 7.951v-5.625h-2.03V8.05H6.75V6.275c0-2.017 1.195-3.131 3.022-3.131.876 0 1.791.157 1.791.157v1.98h-1.009c-.993 0-1.303.621-1.303 1.258v1.51h2.218l-.354 2.326H9.25V16c3.824-.604 6.75-3.934 6.75-7.951"/>',
    'x': '<path d="M12.6.75h2.454l-5.36 6.142L16 15.25h-4.937l-3.867-5.07-4.425 5.07H.316l5.733-6.57L0 .75h5.063l3.495 4.633L12.601.75Zm-.86 13.028h1.36L4.323 2.145H2.865z"/>',
    'instagram': '<path d="M8 0C5.829 0 5.556.01 4.703.048 3.85.088 3.269.222 2.76.42a3.9 3.9 0 0 0-1.417.923A3.9 3.9 0 0 0 .42 2.76C.222 3.268.087 3.85.048 4.7.01 5.555 0 5.827 0 8.001c0 2.172.01 2.444.048 3.297.04.852.174 1.433.372 1.942.205.526.478.972.923 1.417.444.445.89.719 1.416.923.51.198 1.09.333 1.942.372C5.555 15.99 5.827 16 8 16s2.444-.01 3.298-.048c.851-.04 1.434-.174 1.943-.372a3.9 3.9 0 0 0 1.416-.923c.445-.445.718-.891.923-1.417.197-.509.332-1.09.372-1.942C15.99 10.445 16 10.173 16 8s-.01-2.445-.048-3.299c-.04-.851-.175-1.433-.372-1.941a3.9 3.9 0 0 0-.923-1.417A3.9 3.9 0 0 0 13.24.42c-.51-.198-1.092-.333-1.943-.372C10.443.01 10.172 0 7.998 0zm-.717 1.442h.718c2.136 0 2.389.007 3.232.046.78.035 1.204.166 1.486.275.373.145.64.319.92.599s.453.546.598.92c.11.281.24.705.275 1.485.039.843.047 1.096.047 3.231s-.008 2.389-.047 3.232c-.035.78-.166 1.203-.275 1.485a2.5 2.5 0 0 1-.599.919c-.28.28-.546.453-.92.598-.28.11-.704.24-1.485.276-.843.038-1.096.047-3.232.047s-2.39-.009-3.233-.047c-.78-.036-1.203-.166-1.485-.276a2.5 2.5 0 0 1-.92-.598 2.5 2.5 0 0 1-.6-.92c-.109-.281-.24-.705-.275-1.485-.038-.843-.046-1.096-.046-3.233s.008-2.388.046-3.231c.036-.78.166-1.204.276-1.486.145-.373.319-.64.599-.92s.546-.453.92-.598c.282-.11.705-.24 1.485-.276.738-.034 1.024-.044 2.515-.045zm4.988 1.328a.96.96 0 1 0 0 1.92.96.96 0 0 0 0-1.92m-4.27 1.122a4.109 4.109 0 1 0 0 8.217 4.109 4.109 0 0 0 0-8.217m0 1.441a2.667 2.667 0 1 1 0 5.334 2.667 2.667 0 0 1 0-5.334"/>',
    'linkedin': '<path d="M0 1.146C0 .513.526 0 1.175 0h13.65C15.474 0 16 .513 16 1.146v13.708c0 .633-.526 1.146-1.175 1.146H1.175C.526 16 0 15.487 0 14.854zm4.943 12.248V6.169H2.542v7.225zm-1.2-8.212c.837 0 1.358-.554 1.358-1.248-.015-.709-.52-1.248-1.342-1.248S2.4 3.226 2.4 3.934c0 .694.521 1.248 1.327 1.248zm4.908 8.212V9.359c0-.216.016-.432.08-.586.173-.431.568-.878 1.232-.878.869 0 1.216.662 1.216 1.634v3.865h2.401V9.25c0-2.22-1.184-3.252-2.764-3.252-1.274 0-1.845.7-2.165 1.193v.025h-.016l.016-.025V6.169h-2.4c.03.678 0 7.225 0 7.225z"/>',
    'translate': '<path d="M4.545 6.714 4.11 8H3l1.862-5h1.284L8 8H6.833l-.435-1.286zm1.634-.736L5.5 3.956h-.049l-.679 2.022z"/> <path d="M0 2a2 2 0 0 1 2-2h7a2 2 0 0 1 2 2v3h3a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-3H2a2 2 0 0 1-2-2zm2-1a1 1 0 0 0-1 1v7a1 1 0 0 0 1 1h7a1 1 0 0 0 1-1V2a1 1 0 0 0-1-1zm7.138 9.995q.289.451.63.846c-.748.575-1.673 1.001-2.768 1.292.178.217.451.635.555.867 1.125-.359 2.08-.844 2.886-1.494.777.665 1.739 1.165 2.93 1.472.133-.254.414-.673.629-.89-1.125-.253-2.057-.694-2.82-1.284.681-.747 1.222-1.651 1.621-2.757H14V8h-3v1.047h.765c-.318.844-.74 1.546-1.272 2.13a6 6 0 0 1-.415-.492 2 2 0 0 1-.94.31"/>',
    'list': '<path fill-rule="evenodd" d="M2.5 12a.5.5 0 0 1 .5-.5h10a.5.5 0 0 1 0 1H3a.5.5 0 0 1-.5-.5m0-4a.5.5 0 0 1 .5-.5h10a.5.5 0 0 1 0 1H3a.5.5 0 0 1-.5-.5m0-4a.5.5 0 0 1 .5-.5h10a.5.5 0 0 1 0 1H3a.5.5 0 0 1-.5-.5"/>',
    'search': '<path d="M11.742 10.344a6.5 6.5 0 1 0-1.397 1.398h-.001q.044.06.098.115l3.85 3.85a1 1 0 0 0 1.415-1.414l-3.85-3.85a1 1 0 0 0-.115-.1zM12 6.5a5.5 5.5 0 1 1-11 0 5.5 5.5 0 0 1 11 0"/>',
    'close': '<path d="M2.146 2.854a.5.5 0 1 1 .708-.708L8 7.293l5.146-5.147a.5.5 0 0 1 .708.708L8.707 8l5.147 5.146a.5.5 0 0 1-.708.708L8 8.707l-5.146 5.147a.5.5 0 0 1-.708-.708L7.293 8z"/>',
    'left': '<path fill-rule="evenodd" d="M11.354 1.646a.5.5 0 0 1 0 .708L5.707 8l5.647 5.646a.5.5 0 0 1-.708.708l-6-6a.5.5 0 0 1 0-.708l6-6a.5.5 0 0 1 .708 0"/>',
    'right': '<path fill-rule="evenodd" d="M4.646 1.646a.5.5 0 0 1 .708 0l6 6a.5.5 0 0 1 0 .708l-6 6a.5.5 0 0 1-.708-.708L10.293 8 4.646 2.354a.5.5 0 0 1 0-.708"/>',
    'up': '<path fill-rule="evenodd" d="M7.646 4.646a.5.5 0 0 1 .708 0l6 6a.5.5 0 0 1-.708.708L8 5.707l-5.646 5.647a.5.5 0 0 1-.708-.708z"/>',
    'arrow': '<path fill-rule="evenodd" d="M1 8a.5.5 0 0 1 .5-.5h11.793l-3.147-3.146a.5.5 0 0 1 .708-.708l4 4a.5.5 0 0 1 0 .708l-4 4a.5.5 0 0 1-.708-.708L13.293 8.5H1.5A.5.5 0 0 1 1 8"/>',
    'back': '<path fill-rule="evenodd" d="M15 8a.5.5 0 0 0-.5-.5H2.707l3.147-3.146a.5.5 0 1 0-.708-.708l-4 4a.5.5 0 0 0 0 .708l4 4a.5.5 0 0 0 .708-.708L2.707 8.5H14.5A.5.5 0 0 0 15 8"/>',
    'zoom': '<path fill-rule="evenodd" d="M6.5 12a5.5 5.5 0 1 0 0-11 5.5 5.5 0 0 0 0 11M13 6.5a6.5 6.5 0 1 1-13 0 6.5 6.5 0 0 1 13 0"/> <path d="M10.344 11.742q.044.06.098.115l3.85 3.85a1 1 0 0 0 1.415-1.414l-3.85-3.85a1 1 0 0 0-.115-.1 6.5 6.5 0 0 1-1.398 1.4z"/> <path fill-rule="evenodd" d="M6.5 3a.5.5 0 0 1 .5.5V6h2.5a.5.5 0 0 1 0 1H7v2.5a.5.5 0 0 1-1 0V7H3.5a.5.5 0 0 1 0-1H6V3.5a.5.5 0 0 1 .5-.5"/>',
    'mail': '<path d="M.05 3.555A2 2 0 0 1 2 2h12a2 2 0 0 1 1.95 1.555L8 8.414zM0 4.697v7.104l5.803-3.558zM6.761 8.83l-6.57 4.027A2 2 0 0 0 2 14h12a2 2 0 0 0 1.808-1.144l-6.57-4.027L8 9.586zm3.436-.586L16 11.801V4.697z"/>',
    'phone': '<path fill-rule="evenodd" d="M1.885.511a1.745 1.745 0 0 1 2.61.163L6.29 2.98c.329.423.445.974.315 1.494l-.547 2.19a.68.68 0 0 0 .178.643l2.457 2.457a.68.68 0 0 0 .644.178l2.189-.547a1.75 1.75 0 0 1 1.494.315l2.306 1.794c.829.645.905 1.87.163 2.611l-1.034 1.034c-.74.74-1.846 1.065-2.877.702a18.6 18.6 0 0 1-7.01-4.42 18.6 18.6 0 0 1-4.42-7.009c-.362-1.03-.037-2.137.703-2.877z"/>',
    'download': '<path d="M.5 9.9a.5.5 0 0 1 .5.5v2.5a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-2.5a.5.5 0 0 1 1 0v2.5a2 2 0 0 1-2 2H2a2 2 0 0 1-2-2v-2.5a.5.5 0 0 1 .5-.5"/> <path d="M7.646 11.854a.5.5 0 0 0 .708 0l3-3a.5.5 0 0 0-.708-.708L8.5 10.293V1.5a.5.5 0 0 0-1 0v8.793L5.354 8.146a.5.5 0 1 0-.708.708z"/>',
    'play': '<path d="m11.596 8.697-6.363 3.692c-.54.313-1.233-.066-1.233-.697V4.308c0-.63.692-1.01 1.233-.696l6.363 3.692a.802.802 0 0 1 0 1.393"/>',
    'pause': '<path d="M5.5 3.5A1.5 1.5 0 0 1 7 5v6a1.5 1.5 0 0 1-3 0V5a1.5 1.5 0 0 1 1.5-1.5m5 0A1.5 1.5 0 0 1 12 5v6a1.5 1.5 0 0 1-3 0V5a1.5 1.5 0 0 1 1.5-1.5"/>',
    'share': '<path d="M11 2.5a2.5 2.5 0 1 1 .603 1.628l-6.718 3.12a2.5 2.5 0 0 1 0 1.504l6.718 3.12a2.5 2.5 0 1 1-.488.876l-6.718-3.12a2.5 2.5 0 1 1 0-3.256l6.718-3.12A2.5 2.5 0 0 1 11 2.5"/>',
    'tag': '<path d="M2 1a1 1 0 0 0-1 1v4.586a1 1 0 0 0 .293.707l7 7a1 1 0 0 0 1.414 0l4.586-4.586a1 1 0 0 0 0-1.414l-7-7A1 1 0 0 0 6.586 1zm4 3.5a1.5 1.5 0 1 1-3 0 1.5 1.5 0 0 1 3 0"/>',
    'pin': '<path d="M8 16s6-5.686 6-10A6 6 0 0 0 2 6c0 4.314 6 10 6 10m0-7a3 3 0 1 1 0-6 3 3 0 0 1 0 6"/>',
}


# ---------------------------------------------------------------- helpers

def icon(name, cls='icon'):
    return f'<svg class="{cls}" viewBox="0 0 16 16" aria-hidden="true">{ICONS[name]}</svg>'


def pic(name, alt, cls='', eager=False, sizes='100vw'):
    """AVIF with a JPG for older browsers. A file name with a width, such as
    hero-port-1100.jpg, is offered as the smaller version."""
    w, h = Image.open(ROOT / 'img' / f'{name}.jpg').size
    # 'low': the picture sits in a closed entry, load it early but last
    load = 'fetchpriority="low" decoding="async"' if eager == 'low' else 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    small = [f for f in (ROOT / 'img').glob(f'{name}-*.jpg') if re.fullmatch(rf'{name}-\d{{3,4}}', f.stem)]
    if small:
        s = small[0].stem.rsplit('-', 1)[1]
        def srcset(ext): return f'srcset="img/{name}-{s}.{ext} {s}w, img/{name}.{ext} {w}w" sizes="{sizes}"'
    else:
        def srcset(ext): return f'srcset="img/{name}.{ext}"'
    extra = f' {srcset("jpg")}' if small else ''
    img = f'<img src="img/{name}.jpg"{extra} width="{w}" height="{h}" alt="{html.escape(alt)}" {load}>'
    if not (ROOT / 'img' / f'{name}.avif').exists():
        return img.replace('<img ', f'<img{c} ')
    return f'''<picture{c}>
<source type="image/avif" {srcset("avif")}>
{img}
</picture>'''


BLOCK = 'html|head|body|header|nav|main|footer|section|article|aside|div|ul|ol|li|dl|dt|dd|figure|figcaption|form|picture|p|h1|h2|h3|h4|h5|h6|button|a|label|dialog|details|summary|blockquote|svg|g|script|video|audio|span|b|strong|address|time'


def tidy(text):
    """Indents line by line, from the open and close tags of each line."""
    out, depth, raw = [], 0, False
    for line in text.split('\n'):
        s = line.strip()
        if raw or '<pre' in line:
            out.append(line if raw else '  ' * depth + s)
            raw = '</pre>' not in line
            continue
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


def items(rows, cls='', extra=''):
    c = f' class="{cls}"' if cls else ''
    return f'<ul{c}{extra}>\n' + '\n'.join(f'<li>{r}</li>' for r in rows) + '\n</ul>'


def paras(texts):
    return '\n'.join(f'<p>{t}</p>' for t in texts)


def more(href, what, label='Continue reading', cls='btn-solid theme-primary btn-sm'):
    """Pill with an arrow. 'what' is read out, so that ten links do not all sound the same."""
    return f'<a class="{cls}" href="{href}"><span>{label}</span><span class="visually-hidden">: {what}</span> {icon("arrow")}</a>'


# ---------------------------------------------------------------- shared parts

PHONE, TEL = '1-800-555-0199', '+18005550199'
MAIL = 'info@example.com'

NAV = [
    ('Home', 'index.html'),
    ('About', 'about.html'),
    ('Services', [('Service', 'service.html'), ('Single Service', 'service-single.html')]),
    ('Blog', [('Blog standard', 'blog.html'), ('Single blog', 'blog-single.html')]),
    ('Contact', 'contact.html'),
    ('Typography', 'typography.html'),
]

SOCIAL = [
    ('facebook', 'Facebook', 'https://www.facebook.com/'),
    ('x', 'X', 'https://x.com/'),
    ('instagram', 'Instagram', 'https://www.instagram.com/'),
    ('linkedin', 'LinkedIn', 'https://www.linkedin.com/'),
]

USEFUL = [
    [('About us', 'about.html'), ('Blog', 'blog.html'), ('Contact', 'contact.html'), ('Career', 'blog-single.html#night-shift'),
     ('Staff', 'about.html#crew'), ('News', 'blog.html?category=Company+news'), ('Support', 'contact.html#contactForm')],
    [('Rates', 'index.html#prices'), ('Schedules', 'blog-single.html#weekly-sailings'), ('Projects', 'blog-single.html#printing-press'),
     ('Partners', 'index.html#trusted'), ('Cargo', 'index.html#fleet')],
]

LANGUAGES = [('en', 'English'), ('fr', 'Français'), ('es', 'Español'), ('bn', 'বাংলা')]


def social(cls):
    return items([f'<a href="{u}" aria-label="{n}">{icon(k)}</a>' for k, n, u in SOCIAL], cls)


def newsletter(fid):
    return f'''<p>Enter your email address to receive news &amp; offers from us</p>
<form class="newsletter" data-demo-form data-bs-validate novalidate>
<label class="visually-hidden" for="{fid}">Your email address</label>
<input type="email" id="{fid}" name="email" placeholder="Your email address" autocomplete="email" required>
<button type="submit" class="btn-solid theme-primary" data-done-text="Thank you"><span>Send</span> {icon('right')}</button>
</form>
<p class="newsletter-error">Please enter an email address such as name@example.com.</p>'''


def languages(cls=''):
    return '\n'.join(f'<button type="button"{cls} data-lang="{k}" lang="{k}" aria-pressed="{str(k == "en").lower()}">{n}</button>' for k, n in LANGUAGES)


def header(page):
    top, small = [], []
    for label, target in NAV:
        if isinstance(target, str):
            now = ' class="active" aria-current="page"' if target == page else ''
            top.append(f'<li><a{now} href="{target}">{label}</a></li>')
            small.append(f'<li><a{now} href="{target}">{label}</a></li>')
            continue
        inside = any(h == page for _, h in target)
        links = '\n'.join(f'<a class="menu-item"{" aria-current=" + chr(34) + "page" + chr(34) if h == page else ""} href="{h}">{t}</a>' for t, h in target)
        top.append(f'''<li>
<button type="button"{' class="active"' if inside else ''} data-bs-toggle="menu" aria-expanded="false">{label}</button>
<div class="menu">
{links}
</div>
</li>''')
        small += [f'<li><a{" class=" + chr(34) + "active" + chr(34) + " aria-current=" + chr(34) + "page" + chr(34) if h == page else ""} href="{h}">{t}</a></li>' for t, h in target]
    return f'''<a class="skip-link" href="#main">Skip to the content</a>

<!-- Top bar and menu -->
<header class="site-header" id="page-top">
<div class="container top-bar">
<p class="top-contact"><a href="tel:{TEL}">{PHONE}</a> <a href="mailto:{MAIL}">{MAIL}</a></p>
<a class="brand" href="index.html"><img src="img/logo.svg" width="120" height="86" alt="Unship, home"></a>
<div class="top-right">
{social('top-social')}
<div class="language">
<button type="button" class="language-open" data-bs-toggle="menu" aria-expanded="false"><span>Language</span> {icon('translate')}</button>
<div class="menu">
{languages(' class="menu-item"')}
</div>
</div>
</div>
</div>
<div class="nav-row">
<div class="container nav-bar">
<button type="button" class="nav-icon" data-bs-toggle="drawer" data-bs-target="#sideDrawer" aria-controls="sideDrawer" aria-label="Open the side panel">{icon('list')}</button>
<nav aria-label="Main">
<ul class="main-nav">
{chr(10).join(top)}
</ul>
</nav>
<button type="button" class="nav-icon" id="searchOpen" aria-haspopup="dialog" aria-label="Search">{icon('search')}</button>
</div>
</div>
</header>''', f'''<!-- Side panel: newsletter, and on small screens also the menu and the languages -->
<dialog class="drawer drawer-start on-dark" tabindex="-1" id="sideDrawer" aria-label="Side panel">
<button type="button" class="drawer-close" data-bs-dismiss="drawer" aria-label="Close the side panel">{icon('close')}</button>
<div class="drawer-body">
<nav class="drawer-nav" aria-label="Main, small screens">
<ul>
{chr(10).join(small)}
</ul>
</nav>
<h2>Stay in Touch</h2>
{newsletter('InputEmail1')}
<div class="drawer-more">
{social('foot-social')}
<div class="drawer-languages" role="group" aria-label="Language">
{languages()}
</div>
</div>
</div>
</dialog>

<!-- Search over the whole page -->
<dialog class="search-page on-dark" id="search" aria-label="Search">
<button type="button" class="search-close" aria-label="Close the search">{icon('close')}</button>
<form action="blog.html">
<label class="visually-hidden" for="searchField">Search</label>
<input type="search" id="searchField" name="q" placeholder="type keyword(s) here" autocomplete="off">
<button type="submit" class="btn-solid theme-primary">Search</button>
</form>
<p id="searchStatus" role="status"></p>
<ul id="searchResults"></ul>
</dialog>

<a class="to-top" href="#page-top" aria-label="Back to the top">{icon('up')}</a>'''


def footer():
    cols = '\n'.join(items([f'<a href="{h}">{icon("right")}<span>{t}</span></a>' for t, h in col]) for col in USEFUL)
    return f'''<!-- Footer -->
<footer class="site-footer on-dark">
<div class="footer-main">
{pic('footer-truck', '', 'footer-truck')}
<div class="container footer-grid">
<div>
<h2>About</h2>
<p>Unship moves cargo by sea, air and road for firms of every size. We started in Long Beach in 2004 and work from eight offices today.</p>
<p class="footer-phone"><a href="tel:{TEL}">{PHONE}</a></p>
<p><a class="footer-mail" href="mailto:{MAIL}">{MAIL}</a></p>
<address>384 Maple Circle<br>Long Beach, CA 90813</address>
</div>
<div>
<h2>Useful Links</h2>
<div class="footer-links">
{cols}
</div>
</div>
<div>
<h2>Stay in Touch</h2>
{newsletter('InputEmail2')}
{social('foot-social')}
</div>
</div>
</div>
<div class="copyright">
<div class="container">
<ul>
<li><a href="legal.html#privacy">Privacy &amp; Cookies</a></li>
<li><a href="legal.html#terms">Terms &amp; Conditions</a></li>
<li><a href="legal.html#accessibility">Accessibility</a></li>
</ul>
<p>Copyright &copy; <span data-year>2026</span> Unship. All Rights Reserved. Designed by <a href="https://uicookies.com/">uiCookies</a><br>
Proudly powered by <a href="https://html.spec.whatwg.org/">HTML5</a> and <a href="https://getbootstrap.com/">Bootstrap 6</a></p>
</div>
</div>
</footer>'''


def write(page, title, desc, body, cls=''):
    top, extras = header(page)
    c = f' class="{cls}"' if cls else ''
    text = f'''<!doctype html>
<html lang="en" data-bs-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#1779c6">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/montserrat-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/roboto-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/vendor/bootstrap6/css/bootstrap.min.css">
<link rel="stylesheet" href="assets/css/base.css">
<link rel="stylesheet" href="assets/css/style.css">
<script type="importmap">{{"imports": {{"bootstrap": "./assets/vendor/bootstrap6/js/bootstrap.bundle.min.js"}}}}</script>
<script type="module" src="assets/js/main.js"></script>
</head>
<body{c}>
{top}

{body}

{footer()}

{extras}
</body>
</html>'''
    (ROOT / page).write_text(tidy(text))


def inner(page, title, desc, h1, crumbs, body, ground='grey'):
    """Page with the blue title band. ground is the colour the small notch points into."""
    trail = '\n'.join(f'<li><a href="{h}">{t}</a></li>' for t, h in crumbs[:-1])
    write(page, title, desc, f'''<main id="main">
<!-- Page title -->
<div class="page-title-section on-{ground}">
<div class="container">
<h1>{h1}</h1>
<nav aria-label="Breadcrumb">
<ol class="crumbs">
{trail}
<li aria-current="page">{crumbs[-1]}</li>
</ol>
</nav>
</div>
</div>

{body}
</main>''')


def field(fid, label, kind='text', auto='', req=False, error='', rows=6, cls='', name=''):
    a = f' autocomplete="{auto}"' if auto else ''
    r = ' required' if req else ''
    n = name or fid
    if kind == 'textarea':
        ctl = f'<textarea class="form-control" id="{fid}" name="{n}" rows="{rows}"{r}></textarea>'
    else:
        ctl = f'<input class="form-control" type="{kind}" id="{fid}" name="{n}"{a}{r}>'
    err = f'\n<div class="invalid-feedback">{error}</div>' if error else ''
    star = '<span aria-hidden="true">*</span>' if req else ''
    return f'<div class="field{" " + cls if cls else ""}">\n<label for="{fid}"><span>{label}</span>{star}</label>\n{ctl}{err}\n</div>'


E_NAME = 'Please enter your name.'
E_MAIL = 'Please enter an email address such as name@example.com.'
E_TEXT = 'Please write a few words.'
E_URL = 'Please enter the full address, for example https://example.com.'


def arrows(slider, what):
    return f'''<div class="slider-arrows">
<button type="button" data-bs-target="#{slider}" data-bs-slide="prev" aria-label="Previous {what}">{icon('left')}</button>
<button type="button" data-bs-target="#{slider}" data-bs-slide="next" aria-label="Next {what}">{icon('right')}</button>
</div>'''


def dots(slider, n, what):
    b = '\n'.join(f'<button type="button" data-bs-target="#{slider}" data-bs-slide-to="{i}"{" class=" + chr(34) + "active" + chr(34) + " aria-current=" + chr(34) + "true" + chr(34) if i == 0 else ""} aria-label="{what} {i + 1}"></button>' for i in range(n))
    return f'<div class="carousel-indicators dots">\n{b}\n</div>'


def carousel(cid, label, slides, cls='', extra=''):
    body = '\n'.join(f'<div class="carousel-item{" active" if i == 0 else ""}">\n{s}\n</div>' for i, s in enumerate(slides))
    return f'''<div id="{cid}" class="carousel{" " + cls if cls else ""}" data-bs-ends="wrap" role="region" aria-roledescription="carousel" aria-label="{label}">
<div class="carousel-inner"{' tabindex="0"' if cid == 'blog-post-carousel' else ''}>
{body}
</div>{chr(10) + extra if extra else ""}
</div>'''


QUOTE = f'''<!-- Form for a quote, opened by the "Get a Quote" buttons -->
<dialog class="dialog quote-dialog" id="quoteModal" aria-labelledby="quoteModalLabel">
<div class="dialog-header">
<h2 class="dialog-title" id="quoteModalLabel">Request a rate for the shipping of your goods.</h2>
<button type="button" class="dialog-close" data-bs-dismiss="dialog" aria-label="Close">{icon('close')}</button>
</div>
<div class="dialog-body">
<form id="contactForm" data-demo-form data-bs-validate novalidate>
<div class="fields fields-2">
{field('name', 'Name', auto='name', req=True, error=E_NAME)}
{field('company', 'Company Name', auto='organization')}
{field('phone', 'Phone Number', 'tel', auto='tel')}
{field('email', 'Email address', 'email', auto='email', req=True, error=E_MAIL)}
{field('city', 'City Name', auto='address-level2')}
{field('subject', 'Subject')}
{field('message', 'Your Message', 'textarea', req=True, error='Please tell us what you ship, where from and where to.', rows=5, cls='wide')}
</div>
<button type="submit" class="btn-solid theme-primary" data-done-text="Thank you, we will call you">Send Message</button>
</form>
</div>
</dialog>'''


# ---------------------------------------------------------------- index.html

HOME_SERVICES = [
    ('Marine', 'transportation', 'service-marine', 'Bow of a black container ship in port, stacked with yellow and red containers',
     'Full containers and shared space, with a sailing from Long Beach every week and customs papers done before the ship docks.', 'service-single.html#marine'),
    ('Air', 'transportation', 'service-air', 'Front view of a silver plane on the runway with its lights on',
     'For goods that cannot wait for a ship. We book the space, bring the cargo to the airport and meet it at the other end.', 'service-single.html#air'),
    ('Quick', 'service', 'service-quick', 'Rows of parcels on the conveyor belts of a sorting hall',
     'Parcels handed in before 6 pm leave the same evening. Most addresses in the country have them the next business day.', 'service-single.html#shipping'),
    ('Worldwide', 'shipments', 'service-world', 'Container port with cranes and islands behind it, seen from the air',
     'Eight offices and a partner in every large port. One contact person follows your cargo from the first door to the last.', 'service-single.html#logistics'),
]

FLEET = [
    ('Rigging and loading', 'fleet-tug', 'Black and white tugboat beside the blue hull of a large ship', 'Tugs bring the ship to the berth, our riggers do the rest.'),
    ('Equipment &amp; Vessel Specs', 'fleet-cranes', 'Blue ship under blue and white container cranes', 'Berths with gantry cranes for ships of up to 24 rows.'),
    ('Licensed cargo handling', 'fleet-lifter', 'Reach stacker lifting a green container above a flatbed truck', 'Reach stackers with trained drivers lift up to 45 tons.'),
    ('Offshore Engineering', 'fleet-crane', 'Yellow and green floating crane on a barge in calm water at dusk', 'A floating crane for loads that no quay can take.'),
    ('Export packing and crating', 'fleet-forklift', 'Orange forklift beside racks and stacks of cardboard boxes', 'Boxes and crates packed, strapped and loaded by our own team.'),
    ('Vehicle Shipping', 'fleet-trucks', 'Row of white vans parked under trees', 'Cars, vans and trucks, rolled on board or in a container.'),
    ('Inland transportation', 'fleet-train', 'Yellow and red diesel locomotive in a rail yard', 'By rail and truck from the port to your loading dock.'),
    ('Customs brokerage', 'fleet-papers', 'Hand signing a paper with a fountain pen', 'We fill in the papers, you sign them once.'),
]

QUOTES = [
    ('CE', 'Clarence Ellis', 'CEO', 'client-hartwell.svg', 'Hartwell', 'We ship lamps to 14 countries, and every box is breakable. In three years with Unship, two parcels arrived damaged, and both were replaced within a week. I used to spend my Fridays on the phone with carriers. Now I get one list on Friday morning that says where everything is, and I read it with my coffee.'),
    ('MH', 'Martin Hollis', 'Head of Supply', 'client-pellam.svg', 'Pellam Toys', 'Most of our goods leave by ship, the urgent ones by air. One team plans both and gives us one person to call. When a port closed for two days, that person rang us before we had heard of it and had already booked another way. The goods reached the shops in time, and the bill was the one we had agreed on.'),
]

PRICES = [('Standard', '$4.95', '7 to 10 business days'), ('Premium', '$10', '3 to 5 business days'), ('Express', '$16', '2 business days'), ('Express plus', '$20', '1 business day')]


def index():
    hero = carousel('main-carousel', 'Introduction', [f'''{pic('hero-port', 'Loaded container ships under white port cranes in warm light', 'hero-photo', eager=True)}
<div class="container">
<div class="hero-text">
<p class="hero-call"><span>Call us today</span> <a href="tel:{TEL}">{PHONE}</a></p>
<h1>Your Cargo, Moved<br> Across the World</h1>
<p class="hero-lead">By sea, by air and by road, planned by one team. You always know where your goods are and when they arrive.</p>
<a class="btn-solid theme-primary btn-lg" href="contact.html#contactForm">Work With Us Today</a>
</div>
</div>''', f'''{pic('hero-wing', 'Wing of a plane with a red tip above white clouds', 'hero-photo')}
<div class="container">
<div class="hero-text">
<h2 class="h1">In a Hurry? We Fly<br> It There in Days</h2>
<p class="hero-lead">Air cargo from Chicago and Los Angeles leaves every night. Hand it to us today, and it lands in Europe or Asia this week.</p>
<a class="btn-solid theme-primary btn-lg" href="service-single.html#air">Work With Us Today</a>
</div>
</div>'''], 'carousel-fade', dots('main-carousel', 2, 'Slide') + f'''
<button type="button" class="hero-arrow prev" data-bs-target="#main-carousel" data-bs-slide="prev" aria-label="Previous slide">{icon('left')}</button>
<button type="button" class="hero-arrow next" data-bs-target="#main-carousel" data-bs-slide="next" aria-label="Next slide">{icon('right')}</button>''')

    services = carousel('service-carousel', 'Services', [f'''<article class="service-card">
<h3><span data-words="{a} {b}, line 1">{a}</span> <small data-words="{a} {b}, line 2">{b}</small></h3>
{pic(p, alt)}
<p>{t}</p>
{more(h, a + ' ' + b)}
</article>''' for a, b, p, alt, t, h in HOME_SERVICES])

    fleet = carousel('fleet-carousel', 'Our fleet', [f'''<article class="fleet-card">
<a href="img/{p}.jpg" data-lightbox="{t}" aria-label="Enlarge the picture: {t}">
{pic(p, alt)}
<span class="fleet-zoom">{icon('zoom')}</span>
</a>
<div>
<h3>{t}</h3>
<p>{d}</p>
</div>
</article>''' for t, p, alt, d in FLEET])

    quotes = carousel('Carousel', 'Client quotes', [f'''<figure class="testimonial">
<div class="client">
<span class="client-initials" aria-hidden="true">{i}</span>
<figcaption>
<p><strong>{n}</strong> <span>{r}</span></p>
<span class="client-logo"><img src="img/{logo}" alt="{firm}" loading="lazy" width="{w}" height="{h}"></span>
</figcaption>
</div>
<blockquote>
<svg class="quote-mark" viewBox="0 0 296 174" aria-hidden="true"><path d="M30 0h62c-14 8-22 18-23 30 0 10 6 15 16 15h45c14 0 22 10 19 24l-20 76c-5 18-17 29-36 29H30C9 174-2 163 1 145L30 18zM178 0h62c-14 8-22 18-23 30 0 10 6 15 16 15h45c14 0 22 10 19 24l-20 76c-5 18-17 29-36 29h-63c-21 0-32-11-29-29l29-127z"/></svg>
<p>{t}</p>
</blockquote>
</figure>''' for i, n, r, logo, firm, t in QUOTES for w, h in [re.search(r'width="(\d+)" height="(\d+)"', (ROOT / 'img' / logo).read_text()).groups()]], 'carousel-fade')

    write('index.html', 'Unship | Sea, Air and Road Freight', 'Unship moves cargo by sea, air and road from eight offices: marine and air transportation, trucking, storage and customs, with one contact person.', f'''<main id="main">
<!-- Slider -->
{hero}

<!-- Services: blue text block and slider -->
<section class="service-wrap" id="services">
<div class="service-intro on-blue">
<h2>Our 24 Hour’s Services</h2>
<p class="service-sub">Day and night, on every route</p>
<p>Our team works around the clock, so your cargo keeps moving at night, on weekends and on holidays. We plan the route, book the ship or the plane and take care of the customs papers. You get one contact person, one price and one tracking number for the whole trip. When something changes on the way, we call you first and tell you how we solve it. Send us the size and the weight of your cargo to get started.</p>
</div>
<div class="service-list">
{arrows('service-carousel', 'service')}
{services}
</div>
</section>

<!-- Who we are, what we do, capabilities -->
<section class="about-us-wrap section-padding">
{pic('containers', 'Orange, green and beige shipping containers', 'containers-photo', sizes='(width < 992px) 100vw, 50vw')}
<div class="container about-us-grid">
<div>
<h2>Who we are</h2>
<h3>A freight company from Long Beach</h3>
<p>Two former dock workers started Unship in 2004 with one truck. Today about 180 people plan, pack and load in eight offices.</p>
<h3>Owned by the people who run it</h3>
<p>Nobody outside the firm tells us which carrier to use. We choose the one that gets your goods there best.</p>
</div>
<div>
<h2>What we do</h2>
<h3>We plan the whole way</h3>
<p>You tell us where the goods are and where they have to be. We put ship, plane, train and truck together, and you get one price and one date for all of it.</p>
<h3>We stay with it until it is delivered</h3>
<p>Our night desk watches every shipment on the move. If a sailing slips, we look for another way before you ask.</p>
</div>
<div class="capabilities on-dark">
<h2>Our Capabilities</h2>
<ul class="check-mark">
<li>Airport service</li>
<li>24 hours service in 7 days a week</li>
<li>Priority delivery service</li>
<li>Discounts for regular senders</li>
<li>Corporate accounts available</li>
</ul>
</div>
</div>
</section>

<!-- Banner with photo -->
<section class="feature-wrap on-dark">
{pic('feature-plane', '', 'feature-photo')}
<div class="container">
<h2><strong>Providing cost-effective</strong> and reliable marine and air transportation</h2>
<p>Freight does not have to be a riddle. We compare the sailings and flights of every week, fill our containers well and pass the saving on to you. The quote names each cost, from the pick-up at your door to the duty at the border, and it holds for 30 days. Tell us what you ship and how soon it is needed, and a person from our office calls you back within two business hours.</p>
<button type="button" class="btn-solid theme-light btn-xl" data-bs-toggle="dialog" data-bs-target="#quoteModal"><span>Get a Quote</span> {icon('arrow')}</button>
</div>
</section>

<!-- Fleet slider -->
<section class="fleets-wrap" id="fleet">
<div class="slider-head">
<h2>Our Fleet</h2>
{arrows('fleet-carousel', 'picture')}
</div>
{fleet}
</section>

<!-- Client quotes -->
<section class="testimonial-wrap" id="trusted">
<div class="slider-head">
<h2>We are trusted by</h2>
{arrows('Carousel', 'quote')}
</div>
{quotes}
</section>

<!-- Prices -->
<section class="pricing-wrap section-padding" id="prices">
<div class="container">
<h2>Weights and prices</h2>
<div class="price-table">
{chr(10).join(f'<div class="price"><div><h3>{n}</h3><p>{p}</p></div><p>{d}</p></div>' for n, p, d in PRICES)}
<p class="price-note">Prices are for the first pound, door to door within the United States. Each further pound is added, and freight over 150 pounds gets its own quote.</p>
</div>
</div>
</section>
</main>

{QUOTE}''')


# ---------------------------------------------------------------- about.html

LEADS = [
    ('Alex Freeman', 'Cofounder &amp; chairman', 'crew-freeman', 'Person with a short beard, smiling, in a burgundy jacket', 'Drove the first Unship truck and still knows most of the dock workers by name. Looks after the large contracts today.'),
    ('Dana Ferrera', 'Cofounder &amp; Vice chairman', 'crew-ferrera', 'Person with long fair hair and black glasses, smiling, arms crossed', 'Opened the offices in Singapore and Rotterdam and checks every new partner before we hand over the first container.'),
    ('Philip Harwell', 'Chief Executive Officer', 'crew-harwell', 'Person with black glasses and a blue shirt writing in a notebook', 'Joined in 2009 as a night dispatcher. Runs the daily business and reads each complaint before it is answered.'),
]

CREW = [
    ('Jonas Smith', 'Warehouse manager', 'crew-1', 'Person with fair curls and a black hat'),
    ('Elena Marquez', 'Customer service', 'crew-2', 'Person with long dark hair in a pink jacket, on the phone'),
    ('Marcus Davis', 'Air cargo planner', 'crew-3', 'Person with braided hair, sunglasses and a dark suit'),
    ('Dalia Moreno', 'Customs broker', 'crew-4', 'Person with dark hair tied up, in a denim jacket'),
    ('Timothy White', 'Truck dispatcher', 'crew-5', 'Person with short brown hair in a city street'),
    ('Aisyah Rahman', 'Bookings for Asia', 'crew-6', 'Person with a pink headscarf and blouse'),
    ('Stephen Clark', 'Loading crew lead', 'crew-7', 'Person with a red beard and a linen shirt in front of a field'),
    ('Grace Villanueva', 'Night shift manager', 'crew-8', 'Person with long dark hair and a black top'),
]

ADVANTAGE_ICONS = {
    'clock': '<path fill="none" stroke="currentcolor" stroke-width="5" d="M9.500 24A25 25 0 1 1 7 37"/><path fill="none" stroke="currentcolor" stroke-width="5" stroke-dasharray="3.500 4.200" d="M32 9.500a25 25 0 0 1 25 25"/><path d="M1 25h17L9 38z"/><path d="M20 42v-3c0-4 7-5 7-8.500 0-1.300-.800-2-2-2-1.400 0-2.100.900-2.100 2.500H20c0-3.200 1.900-5.200 5.100-5.200 3 0 5 1.800 5 4.600 0 4.700-6.300 5.500-6.500 8.600h6.600v3zM39 42v-3.400h-7.200v-2.700L38 26h4v9.700h2.100v2.900H42V42zm-4.100-6.300H39v-6.500z"/>',
    'hook': '<path fill="none" stroke="currentcolor" stroke-width="3" d="M32 0v8a4 4 0 1 1-4 4M32 16 9 30h46z"/><path d="M4 30h56v5H4zM6 37h52v25H6zM3 60h58v4H3z"/><path fill="none" stroke="var(--ground, #fff)" stroke-width="3" d="M14 41v17M22 41v17M30 41v17M38 41v17M46 41v17M52 41v17"/>',
}


def about():
    def card(n, r, p, alt, t=''):
        text = f'\n<p>{t}</p>' if t else ''
        return f'''<article class="crew-card">
{pic(p, alt)}
<div>
<h3>{n}</h3>
<p class="crew-role">{r}</p>{text}
<ul class="crew-links">
<li><a href="mailto:{MAIL}?subject=For%20{n.replace(' ', '%20')}" aria-label="Email {n}">{icon('mail')}</a></li>
<li><a href="tel:{TEL}" aria-label="Call {n}">{icon('phone')}</a></li>
<li><a href="https://www.linkedin.com/" aria-label="{n} on LinkedIn">{icon('linkedin')}</a></li>
</ul>
</div>
</article>'''
    inner('about.html', 'About us | Unship', 'How Unship grew from one truck in Long Beach to eight offices, what we do better than others, and the people who plan, pack and load your cargo.',
          'About us', [('Home', 'index.html'), 'About us'], f'''<!-- A few words about us -->
<section class="section-padding bg-grey">
<div class="container about-intro">
{pic('about', 'Person with long dark hair in a black blazer, smiling, arms crossed, in a bright office', eager=True)}
<div>
<h2>A few words about us</h2>
<p class="lead-text">We have moved cargo since 2004, and we still pick up the phone ourselves. If you call at three in the morning, a person answers who can see your shipment.</p>
<p>Alex Freeman and Dana Ferrera met on the docks of Long Beach. Both had seen too many boxes wait for weeks because one paper was missing, and nobody told the owner. They bought a used truck, rented a desk at Maple Circle and promised their first customers one thing: a call before there is a problem, not after.</p>
<p>The promise worked. The first large order came from a furniture maker who sent 40 containers to Rotterdam in one summer. An office there followed, then Newark, Houston, Singapore and three more. Today about 180 people work for us, and some 2,000 shipments a day pass through our hands, from a single crate of lamps to a printing press in 31 parts.</p>
<p>We are still owned by the people who run the firm. That keeps decisions short. When a customer needs a truck tonight, there is nobody we have to ask.</p>
</div>
</div>
</section>

<!-- Our advantages -->
<section class="section-padding">
<div class="container advantages">
<div>
<h2>Our advantages</h2>
<p>Most freight companies sell space on a ship or a plane. We sell the arrival. That sounds like a small difference, but it changes the work: we choose the route by the date you need, not by the space we have left. If two ways cost the same, you get the one with fewer stops, because each stop is a chance for something to go wrong.</p>
<p>You also keep the same contact person from the first call to the last signature. That person knows your products, your opening hours and the ramp behind your building that is too steep for a long trailer. When you are on vacation or ill, a second person who has read the same notes takes over. You never have to explain your business twice.</p>
</div>
<ul>
<li>
<svg viewBox="0 0 64 64" aria-hidden="true">{ADVANTAGE_ICONS['clock']}</svg>
<div>
<h3>A person on duty at every hour of the year</h3>
<p>The night desk in Long Beach follows ships and planes while your office is closed.</p>
</div>
</li>
<li>
<svg viewBox="0 0 64 64" aria-hidden="true">{ADVANTAGE_ICONS['hook']}</svg>
<div>
<h3>From single crates to full containers</h3>
<p>Small loads share a container. You pay for the space you use and nothing else.</p>
</div>
</li>
</ul>
</div>
</section>

<!-- Our crew -->
<section class="section-padding bg-grey" id="crew">
<div class="container">
<h2>Our crew</h2>
<div class="crew crew-leads">
{chr(10).join(card(*m) for m in LEADS)}
</div>
<div class="crew">
{chr(10).join(card(*m) for m in CREW)}
</div>
</div>
</section>''')


# ---------------------------------------------------------------- service.html

FEATURED = [
    ('Air transportation', 'air', 'featured-air', 'White plane taking off in front of tall clouds', 'Flights every night from Chicago and Los Angeles. We bring the cargo to the airport, handle the security check and deliver it on the other side.'),
    ('Marine transportation', 'marine', 'featured-marine', 'Container ship on open water in the evening sun', 'A sailing every week from Long Beach, Newark and Houston. Send a full container or share one, and follow the ship on the map.'),
    ('Trucking', 'trucking', 'featured-truck', 'White truck with three trailers on a country road', 'Our own drivers cover the West Coast, partners the rest of the country. You get the name and the phone number of the person at the wheel.'),
]


def service():
    left = ['Packing at your home or office', 'Crates built for fragile goods', 'Numbered boxes and a full list', 'Storage by the week or month', 'Insurance for the full value']
    right = ['Climate control for art and files', 'Moves on weekends and at night', 'Access to your goods at any time', 'Customs papers for moves abroad', 'Old boxes picked up afterward']
    row = lambda x: items([f'{icon("right")}<span>{t}</span>' for t in x])
    cards = '\n'.join(f'''<article class="feature-card">
{pic(p, alt)}
<div>
<h3>{t}</h3>
<p>{d}</p>
{more('service-single.html#' + k, t)}
</div>
</article>''' for t, k, p, alt, d in FEATURED)
    inner('service.html', 'Our Worldwide Services | Unship', 'Moving and storage, air and marine transportation and trucking: what each Unship service covers, from packing at your door to customs papers.',
          'Our Worldwide Services', [('Home', 'index.html'), 'Services'], f'''<!-- Moving and storage -->
<section class="section-padding">
<div class="container moving">
{pic('boxes', 'Open and closed cardboard boxes stacked on a wooden pallet', eager=True)}
<div>
<h2>Moving and storage services</h2>
<p><span class="text-blue">We pack, move and store what you own, from one room to a whole office building. The same crew comes on the first day and on the last.</span> Before the move, one of us walks through the rooms with you and writes down what goes where. You get a fixed price the next day. If the new place is not ready, your things wait in one of our warehouses, on their own pallets and under your name, for as long as you need.</p>
<div class="arrow-lists">
{row(left)}
{row(right)}
</div>
</div>
</div>
</section>

<!-- Featured services -->
<section class="section-padding bg-grey">
<div class="container">
<h2>Featured services</h2>
<div class="feature-cards">
{cards}
</div>
</div>
</section>''', 'white')


# ---------------------------------------------------------------- service-single.html

SERVICES = [
    dict(id='trucking', name='Trucking', alt='White truck with a refrigerated trailer under a pink evening sky', side='White truck tractor seen from the front in a truck yard',
         h='One truck from ramp to ramp', p=['We load at your dock and unload at your customer’s, without changing trailers on the way. Fewer hands touch the goods, and nothing waits in a depot over the weekend. Our own drivers cover California, Oregon, Washington, Nevada and Arizona. For the rest of the country we work with 40 small carriers whom we have known for years.',
                                             'Dry goods, chilled goods and long loads each get the right trailer. Every truck has a position sender, and you find it on the map in your account. If a road is closed, dispatch sees it first and calls the ramp, so nobody waits for a truck that comes two hours later.'],
         h3='You know who is at the wheel', q=['On the morning of the trip we send you the name of the driver, the phone number and the license plate. Your colleagues at the gate know who is coming, and the driver knows which bell to ring. We write down the small things once: low bridges, narrow yards, the dog behind the fence.',
                                               'Drivers rest as the law asks, also when it is urgent. If a trip has to go faster than one person may drive, we send two. It costs a little more and saves a full night.']),
    dict(id='marine', name='Marine Transportation', alt='Container ship at the quay under a row of cranes at sunset', side='Blue ship below tall container cranes on a clear day',
         h='A sailing every week, a date you can plan with', p=['Sea freight is the cheapest way to send heavy goods far, and it is slower than most people think. We tell you the honest date: not the day the ship docks, but the day the truck stands at your door. From Long Beach to Rotterdam that takes about five weeks, from Shanghai to Long Beach about four.',
                                                                'A full container is yours alone and is sealed at your ramp. If you have less, you share one, and we load it so that your pallets come out first. You see the plan before the ship leaves, with the name of the vessel and every port on the way.'],
         h3='The papers are done before the ship is in', q=['Most delays at sea do not happen at sea. They happen at the desk, when a form is missing. Our customs team checks the papers while the cargo is still on the water, and asks you for the missing line weeks before anybody else would.',
                                                            'That is why the container rolls out of the port on the first or second day. Each day it stays costs storage, and in our experience those fees are the part of the bill that surprises people. Ours has no such part.']),
    dict(id='air', name='Air Transportation', alt='Large cargo plane on the apron at night, lit from below', side='Silhouette of a plane landing in front of the evening sun',
         h='In the air tonight, delivered this week', p=['When a machine stands still or a shop is empty, a ship is too slow. Bring us the goods by 4 pm, and they leave the same night from Chicago or Los Angeles. Most airports in Europe and Asia are one or two flights away, and our partners wait there with the customs papers in hand.',
                                                         'We weigh and measure each piece ourselves before we quote, because airlines charge for space as well as for weight. Often it helps to pack a little tighter. If we see such a way, we tell you, even though the bill gets smaller.'],
         h3='The right plane for each kind of cargo', q=['Small boxes fly in the belly of passenger planes, several times a day. Tall, long or dangerous goods need a freighter with a side door, and those leave twice a week. We book both and know which airport handles which cargo well.',
                                                          'Medicine and fresh food travel in cooled boxes with a sensor that writes down the temperature every ten minutes. You get the full list with the delivery, so the person at the other end can sign without a second thought.']),
    dict(id='logistics', name='Transportation &amp; Logistics', alt='Container port with yellow cranes and thousands of containers, seen from above', side='Yellow forklift between tall racks full of tires',
         h='One plan instead of five phone calls', p=['A shipment often needs a truck, a train, a ship and another truck. Each has its own company, its own papers and its own idea of the date. We put them into one plan with one price, and one person at our office is responsible for all of it.',
                                                      'If you ship every week, we look at the whole picture. Two half-full trucks on Tuesday and Wednesday may be one full truck on Wednesday. A warehouse near the port may be cheaper than space in the city. We show you the numbers, and you decide.'],
         h3='Stock where your customers are', q=['Our warehouses in Long Beach, Newark and Atlanta keep your goods close to the people who order them. Orders that reach us by 2 pm leave the same day. Every shelf is counted twice a year, and you see the stock online at any time.',
                                                 'Returns come back to the same place. We open the box, check the goods and put them back on the shelf or aside for you, with a photo. Nobody has to guess what is inside a dented box.']),
    dict(id='moving', name='Moving &amp; Storage', alt='Forklift between high shelves full of labelled boxes', side='Yellow forklift between tall racks full of tires',
         h='A move without the lost box', p=['Every box gets a number, a room and a line on the list. When the last one is in, we walk through the list together and tick it off. It sounds old-fashioned, and it is the reason why we can say what is in box 114 without opening it.',
                                             'Families usually move in one or two days. Offices move on a weekend, so that people leave their desk on Friday and find it in the new building on Monday, with the screen connected and the drawer still full.'],
         h3='A safe place in between', q=['If the new rooms are not ready, your things stay with us. They wait on their own pallets, dry and above the floor, in a building with an alarm and a person on duty. Take something out whenever you like. You only have to call an hour before.',
                                          'Art, pianos and files go into rooms where the air stays the same all year. You pay by the week for the space that you use, and you can stop at any time.']),
    dict(id='shipping', name='Shipping Operations', alt='Blue ship at a quay below blue container cranes', side='Stack of orange shipping containers against a dark sky',
         h='Your shipping desk, run by us', p=['Many firms send goods every day and have nobody whose job it is. The orders lie on a desk until somebody finds the time. We take over that desk: labels, pick-ups, papers and the question where the parcel is.',
                                               'You send us the orders as you have them, by email, as a list or straight from your shop. We choose between Standard, Premium, Express and Express plus for each one, by the date that your customer was promised, and never pay for speed that nobody needs.'],
         h3='One bill and one list on Friday', q=['At the end of the week you get one page: what left, what arrived, what is late and why. The bill has the same lines. Whoever checks it at your firm needs ten minutes, not an afternoon.',
                                                  'During the season we bring more people. The week before the holidays has three times the parcels of a normal one, and they leave on the same day all the same. Tell us in October what you expect, and the space is booked.']),
]
SIDE = {'moving': 'single-logistics-side'}

DOWNLOADS = [('Company profile', 'company-profile.pdf', 'blue'), ('Annual Report', 'annual-report.pdf', 'orange'), ('Corporate Brochure', 'corporate-brochure.pdf', 'green')]


def service_single():
    order = sorted(SERVICES, key=lambda s: s['id'] != 'air')
    entries = '\n\n'.join(f'''<article id="{s['id']}" data-title="{s['name']}"{'' if i == 0 else ' hidden'}>
{pic('single-' + s['id'], s['alt'], 'entry-photo', eager=True if i == 0 else 'low', sizes='(width < 992px) 100vw, 892px')}
<h2>{s['h']}</h2>
{paras(s['p'])}
<div class="entry-side">
{pic(SIDE.get(s['id'], f"single-{s['id']}-side"), s['side'], eager=False if i == 0 else 'low')}
<div>
<h3>{s['h3']}</h3>
{paras(s['q'])}
</div>
</div>
</article>''' for i, s in enumerate(order))
    links = '\n'.join(f'<li><a href="#{s["id"]}" data-entry-link{" aria-current=" + chr(34) + "true" + chr(34) if s["id"] == "air" else ""}>{icon("right")}<span>{s["name"]}</span></a></li>' for s in SERVICES)
    files = '\n'.join(f'<a class="download download-{c}" href="downloads/{f}" download><span><strong>{t}</strong> <small>Download</small></span>{icon("download")}</a>' for t, f, c in DOWNLOADS)
    inner('service-single.html', 'Air Transportation and Other Services | Unship', 'Six Unship services in detail: trucking, marine and air transportation, logistics, moving and storage, and shipping operations, with office hours.',
          'Air Transportation', [('Home', 'index.html'), ('Services', 'service.html'), 'Single-service'], f'''<!-- One service is shown at a time, for example service-single.html#marine -->
<div class="section-padding">
<div class="container with-sidebar">
<div data-entries>
{entries}
</div>

<!-- Sidebar -->
<aside class="sidebar" aria-label="Services and downloads">
<nav class="widget" aria-label="Services">
<h2>Services</h2>
<ul class="link-list">
{links}
</ul>
</nav>
<div class="widget">
<h2>Office Hours</h2>
<p>Monday - Friday: 9 am - 6 pm<br>Saturday: 9 am - 2 pm<br>Holidays: 9 am - 12 pm</p>
<p>The phone is answered day and night.</p>
</div>
<div class="downloads">
{files}
</div>
<div class="service-ad on-dark">
{pic('ad-ship', '', 'service-ad-photo')}
<p>Safe, fast &amp; reliable transportation</p>
<button type="button" data-bs-toggle="dialog" data-bs-target="#quoteModal">Ask for a Quote</button>
<img src="img/logo-light.svg" width="100" height="72" alt="" loading="lazy">
</div>
</aside>
</div>
</div>

<!-- Film -->
<section class="delivery-film on-dark" aria-labelledby="filmTitle">
<video id="bgndVideo" muted loop playsinline preload="none" poster="img/film-poster.jpg" aria-label="Short film: parcels, a warehouse, a truck, a ship and a plane">
<source src="media/how-we-deliver.mp4" type="video/mp4">
</video>
<div class="container">
<h2 id="filmTitle">How we deliver</h2>
<button type="button" id="togglePlay" aria-label="Play the film">{icon('play', 'icon icon-play')}{icon('pause', 'icon icon-pause')}</button>
</div>
</section>''', 'white')
    f = ROOT / 'service-single.html'
    f.write_text(f.read_text().replace('</main>\n', '</main>\n\n' + tidy(QUOTE).replace('\n', '\n  ').rstrip() + '\n', 1))


# ---------------------------------------------------------------- blog

AUTHOR = 'Nina Torres'
MONTHS = 'January February March April May June July August September October November December'.split()

POSTS = [
    dict(slug='fastest-shipment', title='The fastest shipment service', date='2026-12-09', cat='Air freight', tags=['Air', 'Express'], read=1, photo='single-air', alt='Large cargo plane on the apron at night, lit from below',
         lead='A plane is fast, but the hours on the ground decide when your goods arrive. We followed one crate of machine parts from a workshop in Fresno to a factory in Rotterdam and wrote down where the time goes, and what you can do to save a day.', body=None),
    dict(slug='all-over-the-world', title='Shipping all over the world', date='2026-11-24', cat='Planning', tags=['Containers', 'Road'], read=3, photo='blog-truck', alt='Truck on a long straight road with the sun low ahead', second=('blog-containers', 'Stack of orange shipping containers against a dark sky'),
         lead='A first order from abroad is good news, and then the questions start. This is the short list we go through with every new customer.', body=[
             'The first order from another country often arrives on a normal Tuesday. Somebody in Oslo likes your chairs and wants twelve of them. The price is agreed in two emails, and then somebody asks: how do they get there?',
             'Begin with three numbers: the size, the weight and the date. Twelve chairs in boxes are light but large, so they go by sea in a shared container or, if it is urgent, by air at a price that hurts. The date decides. If your customer can wait eight weeks, the freight costs less than one chair.',
             '## Who pays for what',
             'Write into the offer where your part ends. At your door, at the port or at the customer’s door are three very different prices. Most trouble that we see comes from this one missing line, not from storms.',
             'Then ask what the goods are called in the language of customs. Every product has a number, and the duty depends on it. We look it up for you. It takes ten minutes and saves the call from the border.']),
    dict(slug='overnight-run', title='Two drivers, one overnight run', date='2026-11-11', cat='Trucking', tags=['Road', 'Express'], read=4, photo='blog-road', alt='White truck with several trailers on a country road',
         lead='One driver may drive eleven hours, and then the truck has to stand. With two drivers it keeps rolling. When is that worth the money?', body=[
             'The rules are simple and good: after eleven hours at the wheel, a driver has to rest for ten. From Long Beach to Dallas, that means one night on a parking lot for the driver and for your cargo.',
             'With two drivers, one sleeps in the cabin while the other drives. The truck stops for fuel and for coffee and is in Dallas after about 24 hours instead of 40. A second driver costs roughly a third more.',
             '## When we recommend it',
             'A line that stands still, a trade fair that opens in the morning, fresh food in the hot months: in these cases the second driver is the cheapest person in the whole story. For a pallet of paper that is needed next week, it is wasted money, and we will tell you so.',
             'Tell us the latest hour at which the goods may arrive, not the hour you would like. With the real limit we can often find a truck that is on the way anyhow.']),
    dict(slug='largest-container', title='The largest shipping container', date='2026-10-20', cat='Sea freight', tags=['Containers', 'Sea'], read=2, photo='blog-containers', alt='Stack of orange shipping containers against a dark sky',
         lead='Twenty feet, forty feet or forty-five? The biggest box is not always the best one, because the limit is often the weight and not the space.', body=[
             'The largest container that travels on ordinary ships is the 45-foot high cube. It is 45 feet long, 8 feet wide and 9 feet 6 inches tall outside, and holds about 3,000 cubic feet. That is room for the furniture of two houses.',
             'It is a fine box for light things: lamps, toys, empty bottles. For tiles or machine parts it makes no sense. On American roads the whole truck may weigh 80,000 pounds, and with heavy goods you reach that limit while half of the container is still empty.',
             '## The box for your goods',
             'Heavy goods go into a 20-foot container, light ones into a 40-foot high cube, the most common box in our yard. The 45-foot size is a good choice between ports that see it often, such as Long Beach and Shanghai. In smaller ports, it can wait for days for the right trailer.',
             'You do not have to know any of this by heart. Send us the list of what you ship, with sizes and weights, and we tell you which box is the cheapest per piece.']),
    dict(slug='advanced-shipping', title='Most advanced shipping', date='2026-10-06', cat='Sea freight', tags=['Sea', 'Ports'], read=5, photo='blog-night', alt='Container ship at a brightly lit quay at night with a tug beside it',
         lead='Ports used to sleep at night. Now the cranes work under floodlights, and a computer has already decided where each box will stand.', body=[
             'A ship with 9,000 containers earns nothing while it is in port. So the port works through the night, with four or five cranes on one ship, and each crane moves a box every two minutes.',
             'What looks like a puzzle was solved days before. A program knows the weight of every container and the port where it gets off. Heavy boxes go down, light ones up, and nobody wants to lift 30 boxes to reach the one below.',
             '## What you notice of it',
             'More than you may think. The place of your container on the ship decides whether the truck can fetch it in the first hours or on the third day. We ask for the good places when we book, and early bookings get them.',
             'The part that no computer does is the last hundred yards. A tug pulls the ship to the quay, and people in orange vests catch the lines, as they have done for a hundred years.']),
    dict(slug='night-shift', title='We are hiring for the night shift', date='2026-09-15', cat='Company news', tags=['Jobs', 'Warehouse'], read=8, photo='blog-parcels', alt='Rows of parcels on the conveyor belts of a sorting hall',
         lead='Our sorting hall in Long Beach gets a third line, and we are looking for 14 people who like quiet roads on the way to work.', body=[
             'From November on, a third line runs in our sorting hall in Long Beach. We need 14 people for the shift from 9 pm to 5 am: ten for the belts, two forklift drivers, one shift lead and one person at the night desk.',
             'You do not need to have worked in freight before. You get two weeks with somebody who knows the job, a forklift license paid by us, and a schedule that you know a month in advance. The night pays $27.50 an hour, and each Sunday night a fifth more.',
             '## How to apply',
             f'Send a few lines to <a href="mailto:{MAIL}?subject=Night%20shift">{MAIL}</a> with the subject “Night shift”, or call {PHONE}. A resume is welcome but not needed. Grace Villanueva, who runs the night shift, answers every letter and shows you the hall before you decide.',
             'We also look for a customs broker in Newark and a truck dispatcher in Atlanta. Write to the same address.']),
    dict(slug='weekly-sailings', title='Weekly sailings from Long Beach', date='2026-08-25', cat='Company news', tags=['Sea', 'Ports'], read=6, photo='blog-sailings', alt='Container ship on open water in the evening sun',
         lead='From September, our containers leave Long Beach on the same day every week. Here is the schedule for all regular routes.', body=[
             'Until now we booked each ship on its own, and the day changed from week to week. From September on, we have fixed space on fixed days. That makes planning easier: you know on Monday that your container is at sea on Friday.',
             '## The schedule', '| Route | Leaves | Days at sea |; Long Beach - Shanghai | Friday | 17; Long Beach - Singapore | Wednesday | 24; Newark - Rotterdam | Saturday | 11; Houston - Rotterdam | Tuesday | 16; Vancouver - Shanghai | Monday | 15',
             'Bring full containers to the port two days before the ship leaves, and pallets for a shared container four days before. The days at sea are averages. For the date at your door, add about a week at each end for the port, customs and the truck.',
             'Holidays move single sailings by a day. If yours is one of them, your contact person calls you.']),
    dict(slug='printing-press', title='A printing press on its way to an island', date='2026-07-14', cat='Projects', tags=['Sea', 'Heavy cargo'], read=7, photo='blog-press', alt='Yellow and green floating crane on a barge in calm water at dusk',
         lead='A press of 31 parts, the heaviest of 38 tons, and an island whose quay carries only ten. A floating crane was the answer.', body=[
             'The newspaper on the island had printed on the same press since 1971. The new one stood in a hall in Newark, in 31 parts. The heaviest weighed 38 tons, and the quay of the island may carry ten.',
             'So we did not use the quay. A barge took the press along the coast, and a floating crane lifted the parts over the harbor wall, straight onto low trailers with twelve axles. The whole harbor stood and watched.',
             '## Three weeks for one hour',
             'The lift of the largest part took 55 minutes. The preparation took three weeks: we measured the wall, waited for a day without wind and asked the bakery to move its van.',
             'The first paper from the new press had a photo of the crane on page one. A copy hangs in our office at Maple Circle.']),
]


def day(iso):
    y, m, d = iso.split('-')
    return f'{int(d)} {MONTHS[int(m) - 1][:3]}, {y}'


def meta(p, extra=''):
    return f'<p class="post-meta"><time datetime="{p["date"]}">{day(p["date"])}</time> <span>By {AUTHOR}</span>{extra}</p>'


def sidebar():
    def small(p):
        return f'''<li>
<a href="blog-single.html#{p['slug']}">
<img src="img/thumb-{p['photo']}.jpg" width="200" height="200" alt="" loading="lazy">
<span>{p['title']}</span>
</a>
{meta(p)}
</li>'''
    cats = sorted({p['cat'] for p in POSTS})
    months = sorted({p['date'][:7] for p in POSTS}, reverse=True)
    tag_list = sorted({t for p in POSTS for t in p['tags']})
    q = lambda s: s.replace(' ', '+')
    name = lambda m: f'{MONTHS[int(m[5:]) - 1]} {m[:4]}'
    stream = [('single-air', 'Cargo plane at night'), ('blog-truck', 'Truck in the evening sun'), ('blog-containers', 'Orange containers'), ('blog-night', 'Ship in port at night'), ('service-quick', 'Parcels in the sorting hall'), ('fleet-tug', 'Tugboat at work')]
    return f'''<!-- Sidebar -->
<aside class="sidebar" aria-label="Blog sidebar">
<form class="side-search" action="blog.html" role="search" aria-label="Blog">
<label class="visually-hidden" for="blogSearch">Search the blog</label>
<input type="search" id="blogSearch" name="q" placeholder="Search">
<button type="submit" aria-label="Search the blog">{icon('search')}</button>
</form>
<div class="widget">
<div class="side-tabs" role="tablist" aria-label="Posts">
<button type="button" class="active" id="recent-post-tab" data-bs-toggle="tab" data-bs-target="#recent-post" role="tab" aria-controls="recent-post" aria-selected="true">Recent Post</button>
<button type="button" id="most-read-tab" data-bs-toggle="tab" data-bs-target="#most-read" role="tab" aria-controls="most-read" aria-selected="false">Most Read</button>
</div>
<div class="tab-content">
<div class="tab-pane show active" id="recent-post" role="tabpanel" aria-labelledby="recent-post-tab">
<ul class="small-posts">
{chr(10).join(small(p) for p in POSTS[:2])}
</ul>
</div>
<div class="tab-pane" id="most-read" role="tabpanel" aria-labelledby="most-read-tab">
<ul class="small-posts">
{chr(10).join(small(p) for p in sorted(POSTS, key=lambda p: p['read'])[1:3])}
</ul>
</div>
</div>
</div>
<div class="widget">
<h2>Blog categories</h2>
{items([f'<a href="blog.html?category={q(c)}">{icon("right")}<span>{c}</span></a>' for c in cats], 'link-list')}
</div>
<div class="widget">
<h2>Archived</h2>
{items([f'<a href="blog.html?month={m}" data-month="{m}">{icon("right")}<span>{name(m)}</span></a> ({sum(p["date"].startswith(m) for p in POSTS)})' for m in months], 'link-list')}
</div>
<div class="widget">
<h2>Tag cloud</h2>
{items([f'<a href="blog.html?tag={q(t)}">{t}</a>' for t in tag_list], 'tags')}
</div>
<div class="widget">
<h2>Photos</h2>
{items([f'<a href="img/{p}.jpg" data-lightbox="{t}" aria-label="Enlarge the picture: {t}"><img src="img/thumb-{p}.jpg" width="200" height="200" alt="" loading="lazy"></a>' for p, t in stream], 'photo-stream', ' id="photoStream"')}
</div>
</aside>'''


def blog():
    def photo(p, i):
        sizes = '(width < 992px) 100vw, 892px' if i == 0 else '(width < 768px) 100vw, 430px'
        first = pic(p['photo'], p['alt'], eager=i == 0, sizes=sizes)
        if 'second' not in p:
            return f'<a class="post-photo" href="blog-single.html#{p["slug"]}" tabindex="-1" aria-hidden="true">\n{first}\n</a>'
        n, a = p['second']
        return carousel('blog-post-carousel', 'Pictures of this post', [first, pic(n, a)], 'post-photo', arrows('blog-post-carousel', 'picture'))
    cards = '\n'.join(f'''<article class="post" id="post-{p['slug']}" data-category="{p['cat']}" data-month="{p['date'][:7]}" data-tags="{','.join(p['tags'])}">
{photo(p, i)}
<div class="post-body">
{meta(p)}
<h2><a href="blog-single.html#{p['slug']}">{p['title']}</a></h2>
<p>{p['lead']}</p>
{more('blog-single.html#' + p['slug'], p['title'])}
</div>
</article>''' for i, p in enumerate(POSTS))
    inner('blog.html', 'Blog | Unship', 'Notes from the freight desk: which container fits, when a second driver pays, our weekly sailings and what happens in a port at night.',
          'Blog', [('Home', 'index.html'), 'Blog'], f'''<div class="section-padding bg-grey">
<div class="container with-sidebar">
<div>
<h2 class="visually-hidden">Posts</h2>
<p class="blog-status" id="blogStatus" role="status" hidden></p>

<!-- Posts, five on a page. Search, categories, months and tags filter them. -->
<div class="posts" id="posts">
{cards}
</div>

<!-- Pages -->
<nav class="pager" id="pager" aria-label="Pages of the blog" hidden>
<a class="prev">{icon('back')} <span>Prev.</span></a>
<span class="pager-pages"></span>
<a class="next"><span>Next</span> {icon('arrow')}</a>
</nav>
</div>

{sidebar()}
</div>
</div>''')


def rich(rows):
    """Text lines of a post: '## ' is a heading, '| a | b |; …' is a table."""
    out = []
    for r in rows:
        if r.startswith('## '):
            out.append(f'<h3>{r[3:]}</h3>')
        elif r.startswith('| '):
            head, *lines = [[c.strip() for c in x.strip().strip('|').split('|')] for x in r.split(';')]
            out.append('<div class="table-responsive">\n<table class="table">\n<thead>\n<tr>' + ''.join(f'<th scope="col">{c}</th>' for c in head) + '</tr>\n</thead>\n<tbody>\n'
                       + '\n'.join(f'<tr><th scope="row">{x[0]}</th>' + ''.join(f'<td>{c}</td>' for c in x[1:]) + '</tr>' for x in lines) + '\n</tbody>\n</table>\n</div>')
        else:
            out.append(f'<p>{r}</p>')
    return '\n'.join(out)


MAIN_TEXT = lambda: f'''<p>A flight from Los Angeles to Amsterdam takes about eleven hours. Even so, most air cargo needs four to six days from door to door. The difference is not the plane. It is everything that happens before it takes off and after it has landed.</p>
<p>In November we followed one crate for a customer: gears for a packing machine, 210 pounds, from a workshop in Fresno to a factory near Rotterdam. The machine stood still, and each day cost more than the whole freight. This is where the hours went.</p>
<div class="float-photo">
{pic('post-pallets', 'Yellow forklift between tall racks in a warehouse')}
<div>
<p>Monday, 2 pm: our driver picks up the crate. The workshop has sent the list of contents in the morning, with the value and the customs number, and that saves half a day right at the start. At 8 pm the crate is in our hall in Los Angeles. We weigh it again, because a wrong weight is the most common reason why cargo stays on the ground.</p>
<p>Tuesday, 1 am: the security check. Cargo from senders who are registered goes through in an hour. Without the registration, it can take a day. If you ship by air more than twice a year, let us register you. It is free.</p>
</div>
</div>
<p>Tuesday, 9 pm: take-off. We could have taken a cheaper flight with a stop, but every stop means that the crate is unloaded, stored and loaded again. For urgent goods we count the stops first and the dollars second.</p>
<blockquote>
<p>Fast freight is made on the ground. Whoever has the papers ready at noon is one day ahead of everybody who looks for them in the evening.</p>
</blockquote>
<div class="float-photo float-photo-end">
<div>
<p class="dropcap">Wednesday, 6 pm: the plane is in Amsterdam. Our partner has sent the papers to customs while it was still over the ocean, and the crate is free after two hours. Without that, it would have waited until the next morning in a long line of other crates.</p>
<p>Thursday, 7 am: a van stops at the factory. From door to door, the gears took two days and eight hours. On Thursday afternoon the machine packed its first boxes. For normal goods, plan four to six days. And if you have five weeks, take the ship: it costs about a tenth.</p>
</div>
{pic('post-belt', 'Parcels on the belts of a sorting hall')}
</div>'''

COMMENTS = [
    ('Jayden Willis', 'JW', 'December 10, 2026 at 9:00 am', 'How early should we book a container for the weeks before the holidays? Last year we waited too long, and our goods arrived after the season.', ''),
    ('Nina Torres', None, 'December 10, 2026 at 11:20 am', 'Book as soon as you know how much you want to send. The date can still be moved later, but free containers are hard to find in the last weeks of the year.', ' comment-reply'),
    ('Nora Lindqvist', 'NL', 'December 14, 2026 at 4:45 pm', 'We send a small part by air for that reason. It costs more, but the shelves are full in time and the rest can follow by ship.', ''),
]


def blog_single():
    def entry(p, i):
        n = '3 Comments' if i == 0 else 'No comments yet'
        text = MAIN_TEXT() if i == 0 else rich(p['body'])
        photo = pic(p['photo'], p['alt'], 'entry-photo', eager=True if i == 0 else 'low', sizes='(width < 992px) 100vw, 892px')
        subject = p['title'].replace(' ', '%20').replace(',', '%2C')
        return f'''<article id="{p['slug']}" data-title="{p['title']}"{'' if i == 0 else ' hidden'}>
<div class="post">
{photo}
<div class="post-body post-text">
{meta(p, f' <span>in: <a href="blog.html?category={p["cat"].replace(" ", "+")}">{p["cat"]}</a></span> <span>{n}</span>')}
<h2>{p['title']}</h2>
{text}
</div>
</div>
<div class="post-rows">
<div>
{icon('share')}
<ul class="share" aria-label="Share this post">
<li><a href="https://www.facebook.com/sharer/sharer.php" aria-label="Share on Facebook">{icon('facebook')}</a></li>
<li><a href="https://x.com/intent/post?text={subject}" aria-label="Share on X">{icon('x')}</a></li>
<li><a href="https://www.linkedin.com/sharing/share-offsite/" aria-label="Share on LinkedIn">{icon('linkedin')}</a></li>
<li><a href="mailto:?subject={subject}" aria-label="Share by email">{icon('mail')}</a></li>
</ul>
</div>
<div>
{icon('tag')}
{items([f'<a href="blog.html?tag={t.replace(" ", "+")}">{t}</a>' for t in p['tags']], 'tags', ' aria-label="Tags"')}
</div>
</div>
</article>'''
    related = '\n'.join(f'''<li data-related="{p['slug']}">
{pic(p['photo'], '')}
<div>
{meta(p)}
<h3><a href="blog-single.html#{p['slug']}">{p['title']}</a></h3>
</div>
</li>''' for p in [POSTS[4], POSTS[1], POSTS[3], POSTS[2]])
    def comment(n, ini, d, t, c):
        face = f'<span class="comment-face" aria-hidden="true">{ini}</span>' if ini else '<img class="comment-face" src="img/author.jpg" width="240" height="240" alt="" loading="lazy">'
        return f'''<li class="comment{c}">
{face}
<div class="comment-head">
<h3>{n}</h3>
<p><time>{d}</time> <button type="button" class="reply" data-name="{n}" aria-label="Reply to {n}">Reply</button></p>
</div>
<p>{t}</p>
</li>'''
    inner('blog-single.html', 'The Fastest Shipment Service | Unship Blog', 'Where do the hours go when cargo flies? We followed one crate of machine parts from Fresno to Rotterdam and wrote down every stop on the way.',
          'Blog', [('Home', 'index.html'), 'Blog'], f'''<div class="section-padding bg-grey">
<div class="container with-sidebar">
<div>
<!-- One post is shown at a time, for example blog-single.html#overnight-run -->
<div data-entries data-keep-title>
{(chr(10) * 2).join(entry(p, i) for i, p in enumerate(POSTS))}
</div>

<!-- Author -->
<section class="author">
<img src="img/author.jpg" width="240" height="240" alt="Person with long dark hair in a black blazer, smiling" loading="lazy">
<div>
<h2>About Author</h2>
<p>Nina Torres leads our customer service in Long Beach and has answered questions about late ships, lost labels and customs forms since 2013. What people ask twice becomes a post on this blog.</p>
</div>
</section>

<!-- Related posts. The one that is open is left out. -->
<section class="related">
<h2>Related posts</h2>
<ul>
{related}
</ul>
</section>

<!-- Comments -->
<section class="comments" id="comments">
<h2>Comments</h2>
<ol data-comments="{POSTS[0]['slug']}">
{chr(10).join(comment(*c) for c in COMMENTS)}
</ol>
<p class="no-comments" hidden>No comments yet. Write the first one.</p>
</section>

<!-- Comment form -->
<section class="add-comment">
<h2>Add Comment</h2>
<p>Your email address will not be published. Required fields are marked with *</p>
<form data-demo-form data-bs-validate novalidate>
<div class="fields">
{field('exampleInputName2', 'Name', auto='name', req=True, error=E_NAME, name='name')}
{field('exampleInputEmail2', 'E-mail', 'email', auto='email', req=True, error=E_MAIL, name='email')}
{field('exampleInputWebsite2', 'Website', 'url', auto='url', error=E_URL, name='website')}
{field('exampleInputMessage', 'Message', 'textarea', req=True, error=E_TEXT, rows=7, cls='wide', name='message')}
</div>
<button type="submit" class="btn-solid theme-primary btn-lg" data-done-text="Thank you">Post comment</button>
</form>
</section>
</div>

{sidebar()}
</div>
</div>''')


# ---------------------------------------------------------------- contact.html

OFFICES = [
    ('Head Office', '384 Maple Circle', 'Long Beach, CA 90813', ('(562) 555-0142', '(562) 555-0143', '(562) 555-0144')),
    ('East Coast Office', '51 Dock Street', 'Newark, NJ 07105', ('(973) 555-0118', '(973) 555-0119', '(973) 555-0120')),
    ('Gulf Office', '2207 Channel Road', 'Houston, TX 77015', ('(713) 555-0127', '(713) 555-0128', '(713) 555-0129')),
    ('Chicago Office', '640 Runway Drive', 'Chicago, IL 60666', ('(773) 555-0164', '(773) 555-0165', '(773) 555-0166')),
    ('Atlanta Office', '1890 Peach Tree Lane', 'Atlanta, GA 30336', ('(404) 555-0135', '(404) 555-0136', '(404) 555-0137')),
    ('Singapore Office', '12 Harbour Walk, 04-08', 'Singapore 098632', ('+1 (562) 555-0151', '+1 (562) 555-0152', '+1 (562) 555-0153')),
    ('Canada Office', '77 Inlet Avenue', 'Vancouver, BC V6A 1A1', ('(604) 555-0173', '(604) 555-0174', '(604) 555-0175')),
    ('Netherlands Office', 'Maaskade 214', '3071 NJ Rotterdam', ('+1 (562) 555-0161', '+1 (562) 555-0162', '+1 (562) 555-0163')),
]


def contact():
    def office(n, a, b, tel):
        dial = lambda t: ('+1' if not t.startswith('+') else '+') + re.sub(r'\D', '', t)
        lines = '<br>\n'.join(f'<abbr title="{w}">{k}</abbr> <a href="tel:{dial(t)}">{t}</a>' for (k, w), t in zip((('T.', 'Telephone'), ('M.', 'Mobile'), ('F.', 'Fax')), tel))
        return f'''<div class="office">
<h3>{n}</h3>
<address>{a}<br>{b}</address>
<p>{lines}<br>
<a class="text-blue" href="mailto:{MAIL}?subject={n.replace(' ', '%20')}">{MAIL}</a></p>
</div>'''
    inner('contact.html', 'Contact | Unship', 'Addresses and phone numbers of the eight Unship offices, a map of the head office in Long Beach, and a form for questions and feedback.',
          'Contact', [('Home', 'index.html'), 'Contact'], f'''<div class="section-padding bg-grey">
<div class="container">
<!-- Map: a drawing, img/map.svg -->
<div class="contact-map" id="googleMap">
<img src="img/map.svg" width="1600" height="620" alt="Map: the head office stands at Maple Circle, two blocks north of Harbor Avenue and near Pier 3">
<a href="https://www.openstreetmap.org/search?query=Long%20Beach%2C%20CA%2090813">{icon('pin')} <span>Open in a map app</span></a>
</div>

<!-- Offices -->
<section class="offices">
<h2>Worldwide Location</h2>
<div class="office-list">
{chr(10).join(office(*o) for o in OFFICES)}
</div>
</section>

<!-- Form -->
<section class="feedback">
<h2>Send us your feedback</h2>
<form id="contactForm" data-demo-form data-bs-validate novalidate>
<div class="fields">
{field('name', 'Name', auto='name', req=True, error=E_NAME)}
{field('email', 'E-mail', 'email', auto='email', req=True, error=E_MAIL)}
{field('url', 'Website', 'url', auto='url', error=E_URL)}
{field('organization', 'Organization', auto='organization')}
{field('position', 'Position', auto='organization-title')}
{field('country', 'Country', auto='country-name')}
{field('message', 'Message', 'textarea', req=True, error=E_TEXT, rows=8, cls='wide')}
</div>
<button type="submit" class="btn-solid theme-primary btn-lg" data-done-text="Thank you, we will write back">Send feedback</button>
</form>
</section>
</div>
</div>''')


# ---------------------------------------------------------------- typography.html

def code(text):
    return f'<pre class="code" tabindex="0" aria-label="HTML of the sample above"><code>{html.escape(text)}</code></pre>'


def typography():
    sample = 'A pallet is 48 inches long and 40 inches wide, and most of what we use has stood on one. Stack boxes like bricks, put the heavy ones at the bottom and let nothing stick out over the edge. Wrap the film twice around the pallet itself, so that boxes and wood move as one.'
    heads = '\n'.join(f'<{t} class="sample-{t}">H{n} Heading</{t}>\n<p>{sample}</p>' if n > 1 else f'<p class="sample-h1">H1 Heading</p>\n<p>{sample}</p>' for n, t in enumerate(['h1', 'h2', 'h3', 'h4', 'h5', 'h6'], 1))
    lists = '\n'.join(f'<div>\n<pre class="code"><code>ul class="{c}"</code></pre>\n' + items(['List Style'] * 4, c) + '\n</div>' for c in ['check-square', 'check-square-o', 'check-mark', 'check-circle'])
    panes = [('home', 'Home', 'Every shipment gets a number with nine digits. Type it into the search field of your account, and you see where the goods are, who has them and when they arrive. The page is updated each time a scanner reads the label.'),
             ('profile', 'Profile', 'Your profile holds the addresses you send to, the opening hours of each ramp and the name of your contact person at Unship. Change it at any time, the next label uses the new data.'),
             ('messages', 'Messages', 'We write to you when a shipment leaves, when it arrives and when something changes in between. Choose for each kind of message whether it comes by email, by text or not at all.')]
    inner('typography.html', 'Typography | Unship', 'All text styles, lists, buttons, tabs and form fields of the Unship template on one page, each with the HTML that you can copy.',
          'Typography', [('Home', 'index.html'), 'Typography'], f'''<div class="section-padding bg-grey">
<div class="container typography">
<!-- Headings -->
<h2 class="visually-hidden">Headings</h2>
{heads.replace('class="sample-h2"', 'class="sample-h2"')}

<!-- Page title -->
<div class="page-title-section on-grey page-title-demo">
<p class="h1">Page Title</p>
<ol class="crumbs">
<li><a href="index.html">Home</a></li>
<li>Blog</li>
</ol>
</div>
{code("""<div class="page-title-section on-grey">
  <div class="container">
    <h1>Page Title</h1>
    <ol class="crumbs">
      <li><a href="index.html">Home</a></li>
      <li aria-current="page">Blog</li>
    </ol>
  </div>
</div>""")}

<!-- Section heading -->
<h2>Section Heading</h2>
<p>{sample} A pallet that looks tidy is treated with more care, and that is not only our impression: we count the damaged ones.</p>
{code("""<section class="section-padding">
  <div class="container">
    <h2>Section Heading</h2>
  </div>
</section>""")}

<!-- Heading of a post -->
<h3 class="post-heading"><a href="blog-single.html">Blog Post Heading</a></h3>
<p>{sample}</p>
{code("""<div class="post-body">
  <h2><a href="blog-single.html">Blog Post Heading</a></h2>
</div>""")}

<!-- Quote -->
<h2>Blockquote</h2>
<blockquote>
<p>Fast freight is made on the ground. Whoever has the papers ready at noon is one day ahead of everybody who looks for them in the evening.</p>
</blockquote>
{code("""<blockquote>
  <p>Fast freight is made on the ground.</p>
</blockquote>""")}

<!-- Lists -->
<h2>List Style</h2>
<div class="list-samples">
{lists}
</div>

<hr>

<!-- Buttons and tabs -->
<div class="two-samples">
<div>
<h2>Button Style</h2>
<div class="button-samples">
<button type="button" class="btn-solid theme-light btn-outlined">Default button</button>
<button type="button" class="btn-solid theme-danger">Button danger</button>
<button type="button" class="btn-solid theme-success">Button success</button>
<button type="button" class="btn-solid theme-warning">Button warning</button>
<button type="button" class="btn-solid theme-info">Button info</button>
<button type="button" class="btn-solid theme-light btn-xl"><span>Large button</span> {icon('arrow')}</button>
<button type="button" class="btn-solid theme-primary btn-sm"><span>Primary button</span> {icon('arrow')}</button>
</div>
</div>
<div>
<h2>Tab</h2>
<div class="side-tabs" role="tablist" aria-label="Sample tabs">
{chr(10).join(f'<button type="button"{" class=" + chr(34) + "active" + chr(34) if i == 0 else ""} id="{k}-tab" data-bs-toggle="tab" data-bs-target="#{k}" role="tab" aria-controls="{k}" aria-selected="{str(i == 0).lower()}">{t}</button>' for i, (k, t, _) in enumerate(panes))}
</div>
<div class="tab-content">
{chr(10).join(f'<div class="tab-pane{" show active" if i == 0 else ""}" id="{k}" role="tabpanel" aria-labelledby="{k}-tab" tabindex="0">{chr(10)}<p>{d}</p>{chr(10)}</div>' for i, (k, _, d) in enumerate(panes))}
</div>
</div>
</div>

<hr>

<!-- Form -->
<h2>Form</h2>
<form data-demo-form data-bs-validate novalidate>
<div class="fields">
{field('exampleInputName2', 'Name', auto='name', req=True, error=E_NAME, name='name')}
{field('exampleInputEmail2', 'E-mail', 'email', auto='email', req=True, error=E_MAIL, name='email')}
{field('exampleInputWebsite2', 'Website', 'url', auto='url', error=E_URL, name='website')}
{field('exampleInputOrganization2', 'Organization', auto='organization', name='organization')}
{field('exampleInputPosition2', 'Position', auto='organization-title', name='position')}
{field('exampleInputCountry2', 'Country', auto='country-name', name='country')}
{field('exampleInputMessage', 'Message', 'textarea', req=True, error=E_TEXT, rows=8, cls='wide', name='message')}
</div>
<button type="submit" class="btn-solid theme-primary btn-lg" data-done-text="Thank you">Send feedback</button>
</form>
{code("""<form data-demo-form data-bs-validate novalidate>
  <div class="fields">
    <div class="field">
      <label for="name">Name*</label>
      <input class="form-control" type="text" id="name" name="name" autocomplete="name" required>
      <div class="invalid-feedback">Please enter your name.</div>
    </div>
    <div class="field wide">
      <label for="message">Message*</label>
      <textarea class="form-control" id="message" name="message" rows="8" required></textarea>
      <div class="invalid-feedback">Please write a few words.</div>
    </div>
  </div>
  <button type="submit" class="btn-solid theme-primary btn-lg">Send feedback</button>
</form>""")}
</div>
</div>''')


# ---------------------------------------------------------------- legal.html and 404.html

def legal():
    inner('legal.html', 'Privacy, Terms and Accessibility | Unship', 'How Unship handles your data and cookies, the terms for shipments and quotes, and what we do so that everybody can use this website.',
          'Legal', [('Home', 'index.html'), 'Legal'], f'''<!-- Sample texts. Have your own checked before the site goes live. -->
<div class="section-padding">
<div class="container legal">
<section id="privacy">
<h2>Privacy &amp; Cookies</h2>
<p>We use what you type into our forms to answer you and to ship your goods, and for nothing else. That is your name, your email address, your phone number and what you tell us about the cargo. We keep it for as long as the law asks for business letters, which is six years, and delete it afterward.</p>
<p>Carriers and customs offices get the data that they need for your shipment. We do not sell addresses. If you want to know what we have stored about you, write to <a href="mailto:{MAIL}?subject=Privacy">{MAIL}</a>, and you get a list within 30 days.</p>
<p>This website sets no cookies. If you choose a language, your browser remembers the choice on your own device. We do not see it.</p>
</section>
<section id="terms">
<h2>Terms &amp; Conditions</h2>
<p>A quote holds for 30 days. It becomes an order when you confirm it in writing. You may cancel free of charge until the goods have been picked up.</p>
<p>Please pack your goods so that they can stand a normal trip, or let us pack them. If something is damaged or missing, tell us within seven days after the delivery. We pay up to the value that you stated on the order.</p>
<p>Some things may not travel: explosives, live animals, cash and everything that is banned in the country of arrival. If you are not sure, ask us first.</p>
</section>
<section id="accessibility">
<h2>Accessibility</h2>
<p>We want everybody to be able to use this website. You can reach all functions with the keyboard, sliders do not start on their own, pictures that say something have a description, and the text can be enlarged in the browser.</p>
<p>If something does not work for you, call {PHONE} or write to <a href="mailto:{MAIL}?subject=Accessibility">{MAIL}</a>. We send you the content in another form and repair the page.</p>
</section>
</div>
</div>''', 'white')


def not_found():
    inner('404.html', 'Page Not Found | Unship', 'This page does not exist or has moved. Go back to the start page of Unship, or look at our services, the blog and the contact page.',
          'Page not found', [('Home', 'index.html'), 'Error 404'], f'''<div class="section-padding">
<div class="container not-found">
<h2>This shipment went astray</h2>
<p>There is no page at this address. It may have moved, or a letter is missing in the link. These pages are where they should be:</p>
<div class="button-samples">
<a class="btn-solid theme-primary btn-lg" href="index.html">Go to the start page</a>
<a class="btn-solid theme-light btn-lg btn-outlined" href="service.html">Our services</a>
<a class="btn-solid theme-light btn-lg btn-outlined" href="contact.html">Contact</a>
</div>
</div>
</div>''', 'white')


# ---------------------------------------------------------------- list for the search overlay

def search_index():
    rows = [('Home', 'index.html', 'Sea, air and road freight, start page'), ('About us', 'about.html', 'History, advantages, crew, team, people'), ('Our crew', 'about.html#crew', ', '.join(n for n, *_ in LEADS + CREW)),
            ('Our Worldwide Services', 'service.html', 'Moving and storage services, featured services'), ('Our Fleet', 'index.html#fleet', ', '.join(t for t, *_ in FLEET)),
            ('Weights and prices', 'index.html#prices', 'Rates, cost, Standard, Premium, Express, Express plus'), ('We are trusted by', 'index.html#trusted', 'Client quotes: ' + ', '.join(f'{q[1]}, {q[4]}' for q in QUOTES)),
            ('Contact', 'contact.html', 'Phone, email, map, feedback form'), ('Worldwide Location', 'contact.html', 'Offices: ' + ', '.join(o[0].replace(' Office', '') + ' ' + o[2] for o in OFFICES)),
            ('Blog', 'blog.html', 'All posts'), ('Typography', 'typography.html', 'Headings, lists, buttons, tabs, form'), ('Privacy, terms, accessibility', 'legal.html', 'Cookies, data, quotes, damage')]
    rows += [(s['name'], f'service-single.html#{s["id"]}', s['h'] + '. ' + s['h3']) for s in SERVICES]
    rows += [(p['title'], f'blog-single.html#{p["slug"]}', p['lead']) for p in POSTS]
    data = [dict(title=html.unescape(t), url=u, text=html.unescape(d)) for t, u, d in rows]
    (ROOT / 'assets/js/search-index.js').write_text('/* Entries of the search overlay: title, address and the words to look in. */\nexport default ' + json.dumps(data, indent=2, ensure_ascii=False) + '\n')


if __name__ == '__main__':
    index()
    about()
    service()
    service_single()
    blog()
    blog_single()
    contact()
    typography()
    legal()
    not_found()
    search_index()
    print('11 parts written')
