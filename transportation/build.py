"""Writes the HTML pages of Transportation. Run: python3 build.py (needs Pillow)"""
import html
import pathlib
import re
from PIL import Image

ROOT = pathlib.Path(__file__).parent

# Line icons from Tabler Icons
ICONS = {
    'plane': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M14.5 6.5l3 -2.9a2.05 2.05 0 0 1 2.9 2.9l-2.9 3l2.5 7.5l-2.5 2.55l-3.5 -6.55l-3 3v3l-2 2l-1.5 -4.5l-4.5 -1.5l2 -2h3l3 -3l-6.5 -3.5l2.5 -2.5l7.5 2.5"/>',
    'ship': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M2 20a2.4 2.4 0 0 0 2 1a2.4 2.4 0 0 0 2 -1a2.4 2.4 0 0 1 2 -1a2.4 2.4 0 0 1 2 1a2.4 2.4 0 0 0 2 1a2.4 2.4 0 0 0 2 -1a2.4 2.4 0 0 1 2 -1a2.4 2.4 0 0 1 2 1a2.4 2.4 0 0 0 2 1a2.4 2.4 0 0 0 2 -1"/> <path d="M4 18l-1 -5h18l-2 4"/> <path d="M5 13v-6h8l4 6"/> <path d="M7 7v-4h-1"/>',
    'warehouse': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M3 21v-13l9 -4l9 4v13"/> <path d="M13 13h4v8h-10v-6h6"/> <path d="M13 21v-9a1 1 0 0 0 -1 -1h-2a1 1 0 0 0 -1 1v3"/>',
    'container': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M20 4v.01"/> <path d="M20 20v.01"/> <path d="M20 16v.01"/> <path d="M20 12v.01"/> <path d="M20 8v.01"/> <path d="M8 5a1 1 0 0 1 1 -1h6a1 1 0 0 1 1 1v14a1 1 0 0 1 -1 1h-6a1 1 0 0 1 -1 -1l0 -14"/> <path d="M4 4v.01"/> <path d="M4 20v.01"/> <path d="M4 16v.01"/> <path d="M4 12v.01"/> <path d="M4 8v.01"/>',
    'route': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M3 19a2 2 0 1 0 4 0a2 2 0 0 0 -4 0"/> <path d="M19 7a2 2 0 1 0 0 -4a2 2 0 0 0 0 4"/> <path d="M11 19h5.5a3.5 3.5 0 0 0 0 -7h-8a3.5 3.5 0 0 1 0 -7h4.5"/>',
    'truck': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M5 17a2 2 0 1 0 4 0a2 2 0 1 0 -4 0"/> <path d="M15 17a2 2 0 1 0 4 0a2 2 0 1 0 -4 0"/> <path d="M5 17h-2v-11a1 1 0 0 1 1 -1h9v12m-4 0h6m4 0h2v-6h-8m0 -5h5l3 5"/>',
    'secure': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M12 3a12 12 0 0 0 8.5 3a12 12 0 0 1 -8.5 15a12 12 0 0 1 -8.5 -15a12 12 0 0 0 8.5 -3"/> <path d="M11 11a1 1 0 1 0 2 0a1 1 0 1 0 -2 0"/> <path d="M12 12l0 2.5"/>',
    'track': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M14.916 11.707a3 3 0 1 0 -2.916 2.293"/> <path d="M11.991 21.485a1.994 1.994 0 0 1 -1.404 -.585l-4.244 -4.243a8 8 0 1 1 13.651 -5.351"/> <path d="M15 18a3 3 0 1 0 6 0a3 3 0 1 0 -6 0"/> <path d="M20.2 20.2l1.8 1.8"/>',
    'fast': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M4 13a8 8 0 0 1 7 7a6 6 0 0 0 3 -5a9 9 0 0 0 6 -8a3 3 0 0 0 -3 -3a9 9 0 0 0 -8 6a6 6 0 0 0 -5 3"/> <path d="M7 14a6 6 0 0 0 -3 6a6 6 0 0 0 6 -3"/> <path d="M14 9a1 1 0 1 0 2 0a1 1 0 1 0 -2 0"/>',
    'reliable': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M5 7.2a2.2 2.2 0 0 1 2.2 -2.2h1a2.2 2.2 0 0 0 1.55 -.64l.7 -.7a2.2 2.2 0 0 1 3.12 0l.7 .7c.412 .41 .97 .64 1.55 .64h1a2.2 2.2 0 0 1 2.2 2.2v1c0 .58 .23 1.138 .64 1.55l.7 .7a2.2 2.2 0 0 1 0 3.12l-.7 .7a2.2 2.2 0 0 0 -.64 1.55v1a2.2 2.2 0 0 1 -2.2 2.2h-1a2.2 2.2 0 0 0 -1.55 .64l-.7 .7a2.2 2.2 0 0 1 -3.12 0l-.7 -.7a2.2 2.2 0 0 0 -1.55 -.64h-1a2.2 2.2 0 0 1 -2.2 -2.2v-1a2.2 2.2 0 0 0 -.64 -1.55l-.7 -.7a2.2 2.2 0 0 1 0 -3.12l.7 -.7a2.2 2.2 0 0 0 .64 -1.55v-1"/> <path d="M9 12l2 2l4 -4"/>',
    'worldpin': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M20.972 11.291a9 9 0 1 0 -8.322 9.686"/> <path d="M3.6 9h16.8"/> <path d="M3.6 15h8.9"/> <path d="M11.5 3a17 17 0 0 0 0 18"/> <path d="M12.5 3a16.986 16.986 0 0 1 2.578 9.018"/> <path d="M21.121 20.121a3 3 0 1 0 -4.242 0c.418 .419 1.125 1.045 2.121 1.879c1.051 -.89 1.759 -1.516 2.121 -1.879"/> <path d="M19 18v.01"/>',
    'compass': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M8 16l2 -6l6 -2l-2 6l-6 2"/> <path d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0"/> <path d="M12 3l0 2"/> <path d="M12 19l0 2"/> <path d="M3 12l2 0"/> <path d="M19 12l2 0"/>',
    'branch': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M3 21l18 0"/> <path d="M5 21v-14l8 -4v18"/> <path d="M19 21v-10l-6 -4"/> <path d="M9 9l0 .01"/> <path d="M9 12l0 .01"/> <path d="M9 15l0 .01"/> <path d="M9 18l0 .01"/>',
    'delivery': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M5 17a2 2 0 1 0 4 0a2 2 0 1 0 -4 0"/> <path d="M15 17a2 2 0 1 0 4 0a2 2 0 1 0 -4 0"/> <path d="M5 17h-2v-4m-1 -8h11v12m-4 0h6m4 0h2v-6h-8m0 -5h5l3 5"/> <path d="M3 9l4 0"/>',
    'download': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M4 17v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2 -2v-2"/> <path d="M7 11l5 5l5 -5"/> <path d="M12 4l0 12"/>',
    'search': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0"/> <path d="M21 21l-6 -6"/>',
    'menu': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M4 6l16 0"/> <path d="M4 12l16 0"/> <path d="M4 18l16 0"/>',
    'close': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M18 6l-12 12"/> <path d="M6 6l12 12"/>',
    'down': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M6 9l6 6l6 -6"/>',
    'right': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M9 6l6 6l-6 6"/>',
    'left': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M15 6l-6 6l6 6"/>',
    'phone': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M5 4h4l2 5l-2.5 1.5a11 11 0 0 0 5 5l1.5 -2.5l5 2v4a2 2 0 0 1 -2 2a16 16 0 0 1 -15 -15a2 2 0 0 1 2 -2"/>',
    'mail': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M3 7a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v10a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-10"/> <path d="M3 7l9 6l9 -6"/>',
    'language': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M9 6.371c0 4.418 -2.239 6.629 -5 6.629"/> <path d="M4 6.371h7"/> <path d="M5 9c0 2.144 2.252 3.908 6 4"/> <path d="M12 20l4 -9l4 9"/> <path d="M19.1 18h-6.2"/> <path d="M6.694 3l.793 .582"/>',
    'pin': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M18 7v14l-6 -4l-6 4v-14a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4"/>',
    'heart': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M19.5 12.572l-7.5 7.428l-7.5 -7.428a5 5 0 1 1 7.5 -6.566a5 5 0 1 1 7.5 6.572"/>',
    'zoom': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0"/> <path d="M7 10l6 0"/> <path d="M10 7l0 6"/> <path d="M21 21l-6 -6"/>',
    'link': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M9 15l6 -6"/> <path d="M11 6l.463 -.536a5 5 0 0 1 7.071 7.072l-.534 .464"/> <path d="M13 18l-.397 .534a5.068 5.068 0 0 1 -7.127 0a4.972 4.972 0 0 1 0 -7.071l.524 -.463"/>',
    'facebook': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M7 10v4h3v7h4v-7h3l1 -4h-4v-2a1 1 0 0 1 1 -1h3v-4h-3a5 5 0 0 0 -5 5v2h-3"/>',
    'x': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M4 4l11.733 16h4.267l-11.733 -16l-4.267 0"/> <path d="M4 20l6.768 -6.768m2.46 -2.46l6.772 -6.772"/>',
    'instagram': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M3 7a4 4 0 0 1 4 -4h10a4 4 0 0 1 4 4v10a4 4 0 0 1 -4 4h-10a4 4 0 0 1 -4 -4l0 -10"/> <path d="M8.5 12a3.5 3.5 0 1 0 7 0a3.5 3.5 0 0 0 -7 0"/> <path d="M17 7v.01"/>',
    'tumblr': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M14 21h4v-4h-4v-6h4v-4h-4v-4h-4v1a3 3 0 0 1 -3 3h-1v4h4v6a4 4 0 0 0 4 4"/>',
    'linkedin': '<path stroke="none" d="M0 0h24v24H0z" fill="none"/> <path d="M8 11v5"/> <path d="M8 8v.01"/> <path d="M12 16v-5"/> <path d="M16 16v-3a2 2 0 1 0 -4 0"/> <path d="M3 7a4 4 0 0 1 4 -4h10a4 4 0 0 1 4 4v10a4 4 0 0 1 -4 4h-10a4 4 0 0 1 -4 -4l0 -10"/>',
    'quote': '<path d="M9 5a2 2 0 0 1 2 2v6c0 3.13 -1.65 5.193 -4.757 5.97a1 1 0 1 1 -.486 -1.94c2.227 -.557 3.243 -1.827 3.243 -4.03v-1h-3a2 2 0 0 1 -1.995 -1.85l-.005 -.15v-3a2 2 0 0 1 2 -2z"/><path d="M18 5a2 2 0 0 1 2 2v6c0 3.13 -1.65 5.193 -4.757 5.97a1 1 0 1 1 -.486 -1.94c2.227 -.557 3.243 -1.827 3.243 -4.03v-1h-3a2 2 0 0 1 -1.995 -1.85l-.005 -.15v-3a2 2 0 0 1 2 -2z"/>',
}


# ---------------------------------------------------------------- facts used on several pages

PHONE = '1-800-555-0142'
OFFICE = '(805) 555-0142'
MAIL = 'office@example.com'


# ---------------------------------------------------------------- helpers

def icon(name, cls='icon'):
    fill = ' fill="currentcolor" stroke="none"' if name == 'quote' else ''
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true"{fill}>{ICONS[name]}</svg>'


def pic(name, alt, small=None, cls='', eager=False, sizes='100vw', phone=None):
    """AVIF with a JPG for older browsers. small = width of the smaller file, phone = another crop for phones."""
    w, h = Image.open(ROOT / 'img' / f'{name}.jpg').size
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''

    def srcset(ext):
        if small:
            return f'srcset="img/{name}-{small}.{ext} {small}w, img/{name}.{ext} {w}w" sizes="{sizes}"'
        return f'srcset="img/{name}.{ext}"'
    extra = f' {srcset("jpg")}' if small else ''
    mobile = ''
    if phone:
        mobile = ''.join(f'<source media="(width < 768px)" type="image/{t}" srcset="img/{phone}.{e}">\n' for t, e in (('avif', 'avif'), ('jpeg', 'jpg')))
    return f'''<picture{c}>
{mobile}<source type="image/avif" {srcset("avif")}>
<img src="img/{name}.jpg"{extra} width="{w}" height="{h}" alt="{html.escape(alt)}" {load}>
</picture>'''


def cutout(name, alt, w, h, cls=''):
    """Pictures with a transparent background: AVIF and WebP."""
    c = f' class="{cls}"' if cls else ''
    return f'''<picture{c}>
<source type="image/avif" srcset="img/{name}.avif">
<img src="img/{name}.webp" width="{w}" height="{h}" alt="{html.escape(alt)}" loading="lazy" decoding="async">
</picture>'''


BLOCK = 'html|head|body|header|nav|main|footer|section|article|aside|div|ul|ol|li|dl|dt|dd|figure|figcaption|form|picture|p|h1|h2|h3|h4|h5|h6|button|a|label|dialog|details|summary|blockquote|svg|g|script|video|audio|span|b|strong|select|option|address|time|small|i|em'


def tidy(text):
    """Indents line by line, from the open and close tags of each line."""
    out, depth, raw = [], 0, False
    for line in text.split('\n'):
        s = line.strip()
        if raw:
            out.append(line)
            raw = '</code></pre>' not in line
            continue
        if not s:
            if out and out[-1]:
                out.append('')
            continue
        if '<pre' in s:
            out.append('  ' * depth + s)
            raw = '</code></pre>' not in s
            continue
        opens = len(re.findall(rf'<(?:{BLOCK})(?=[\s>])(?![^>]*/>)', s))
        closes = len(re.findall(rf'</(?:{BLOCK})>', s))
        lead = len(re.match(rf'(?:</(?:{BLOCK})>)*', s)[0].split('</')) - 1
        out.append('  ' * max(0, depth - lead) + s)
        depth += opens - closes
    return '\n'.join(out).strip() + '\n'


def lis(items, cls='', extra=''):
    c = f' class="{cls}"' if cls else ''
    return f'<ul{c}{extra}>\n' + '\n'.join(f'<li>{i}</li>' for i in items) + '\n</ul>'


def paras(*texts):
    return '\n'.join(f'<p>{t}</p>' for t in texts)


def title(text, sub='', tag='h2'):
    s = f'\n<p class="section-sub">{sub}</p>' if sub else ''
    return f'<div class="section-head">\n<{tag} class="section-title">{text}</{tag}>{s}\n</div>'


def more(href, text='Read More', about=''):
    a = f' <span class="visually-hidden">about {about}</span>' if about else ''
    return f'<a class="more-link" href="{href}">{text}{a}{icon("right")}</a>'


def dots(target, names, cls='dots'):
    """One button per slide."""
    b = '\n'.join(f'<button type="button" data-bs-target="#{target}" data-bs-slide-to="{i}"{" class=" + chr(34) + "active" + chr(34) + " aria-current=" + chr(34) + "true" + chr(34) if not i else ""} aria-label="{n}"></button>' for i, n in enumerate(names))
    return f'<div class="carousel-indicators {cls}">\n{b}\n</div>'


def arrow(target, way, what):
    label = 'Previous' if way == 'prev' else 'Next'
    return f'<button type="button" class="arrow {way}" data-bs-target="#{target}" data-bs-slide="{way}" aria-label="{label} {what}">{icon("left" if way == "prev" else "right")}</button>'


def slider(cid, label, slides, names, what, cls='', bar='slider-bar'):
    items = '\n'.join(f'<div class="carousel-item{" active" if not i else ""}">\n{s}\n</div>' for i, s in enumerate(slides))
    return f'''<div id="{cid}" class="carousel carousel-fade{" " + cls if cls else ""}" role="region" aria-roledescription="carousel" aria-label="{label}">
<div class="carousel-inner">
{items}
</div>
<div class="{bar}">
{arrow(cid, 'prev', what)}
{dots(cid, names)}
{arrow(cid, 'next', what)}
</div>
</div>'''


def field(fid, label, kind='text', name=None, auto='', req=True, error='', wide=False, rows=5):
    a = f' autocomplete="{auto}"' if auto else ''
    r = ' required' if req else ''
    if kind == 'textarea':
        ctl = f'<textarea class="form-control" id="{fid}" name="{name or fid}" rows="{rows}"{r}></textarea>'
    else:
        ctl = f'<input class="form-control" type="{kind}" id="{fid}" name="{name or fid}"{a}{r}>'
    opt = '' if req else ' <small>(optional)</small>'
    err = f'\n<div class="invalid-feedback">{error}</div>' if req and error else ''
    return f'<div class="field{" wide" if wide else ""}">\n<label for="{fid}">{label}{opt}</label>\n{ctl}{err}\n</div>'


# ---------------------------------------------------------------- shared parts

SERVICES = [
    ('air.html', 'Air transportation', 'plane'),
    ('marine.html', 'Marine transportation', 'ship'),
    ('moving.html', 'Moving &amp; storage', 'warehouse'),
    ('shipping.html', 'Shipping &amp; operations', 'container'),
    ('transportation.html', 'Transportation logistics', 'route'),
    ('trucking.html', 'Trucking', 'truck'),
]

TABS = [('secure', 'Secure', 'secure'), ('trackable', 'Trackable', 'track'), ('fast', 'Fast', 'fast'), ('reliable', 'Reliable', 'reliable')]

NAV = [
    ('Home', [('Home', 'index.html'), ('Home2', 'index2.html')]),
    ('Pages', [('About', 'about.html'), ('Service', 'service.html'), ('Our people', 'our-people.html'), ('Career', 'career.html'),
               ('FAQ Page', 'faq.html'), ('Typography', 'typography.html')]),
    ('Services', [(t, h) for h, t, _ in SERVICES]),
    ('Features', None),
    ('Blog', [('Standard blog', 'blog.html'), ('Single blog', 'blog-single.html')]),
    ('Contact', 'contact.html'),
]

MEGA = [
    ('Features', [(t, f'index.html#{i}') for i, t, _ in TABS] + [('Our history', 'about.html#history'), ('Annual reports', 'about.html#reports')]),
    ('Pages', [('Our people', 'our-people.html'), ('Team member', 'about-member.html'), ('Career', 'career.html'), ('Job post', 'job-post.html'),
               ('FAQ Page', 'faq.html'), ('World wide offices', 'contact.html#offices')]),
    ('Services', [(t, h) for h, t, _ in SERVICES]),
    ('Typography', [('Headings', 'typography.html#headings'), ('Quotes and lists', 'typography.html#quotes'), ('Buttons', 'typography.html#buttons'),
                    ('Tabs and accordion', 'typography.html#tabs'), ('Form', 'typography.html#form'), ('Film and sound', 'typography.html#media')]),
]

# A page that is not in the menu itself lights up the entry it belongs to
PARENT = {'about-member.html': 'Pages', 'job-post.html': 'Pages'}

SOCIAL = [('facebook', 'Facebook', 'https://www.facebook.com/'), ('x', 'X', 'https://x.com/'),
          ('instagram', 'Instagram', 'https://www.instagram.com/'), ('tumblr', 'Tumblr', 'https://www.tumblr.com/')]

LANGUAGES = ['French', 'Spanish', 'Bengali']


def now(href, page):
    return ' aria-current="page"' if href == page else ''


def social():
    return lis([f'<a href="{u}" aria-label="{n}">{icon(k)}</a>' for k, n, u in SOCIAL], 'social')


def newsletter(fid):
    return f'''<form class="newsletter" data-demo-form data-bs-validate novalidate>
<label class="visually-hidden" for="{fid}">Email address</label>
<input type="email" id="{fid}" name="email" placeholder="Your email address" autocomplete="email" required>
<button type="submit" data-done-text="Demo: not sent">Send{icon('right')}</button>
</form>
<p class="newsletter-error">Please enter an email address such as name@example.com.</p>'''


def header(page):
    top, drawer = [], []
    for label, target in NAV:
        if isinstance(target, str):
            top.append(f'<li><a{" class=" + chr(34) + "active" + chr(34) if target == page else ""} href="{target}"{now(target, page)}>{label}</a></li>')
            drawer.append(f'<li><a href="{target}"{now(target, page)}>{label}</a></li>')
            continue
        if target is None:
            cols = '\n'.join(f'<div>\n<h2>{t}</h2>\n' + '\n'.join(f'<a class="menu-item" href="{h}">{l}</a>' for l, h in links) + '\n</div>' for t, links in MEGA)
            top.append(f'<li>\n<button type="button" data-bs-toggle="menu" data-bs-placement="bottom-end" aria-expanded="false">{label}{icon("down")}</button>\n<div class="menu mega">\n{cols}\n</div>\n</li>')
            inner_links = [(t, f'index.html#{i}') for i, t, _ in TABS]
        else:
            inside = any(h == page for _, h in target) or PARENT.get(page) == label
            links = '\n'.join(f'<a class="menu-item" href="{h}"{now(h, page)}>{t}</a>' for t, h in target)
            top.append(f'<li>\n<button type="button"{" class=" + chr(34) + "active" + chr(34) if inside else ""} data-bs-toggle="menu" aria-expanded="false">{label}{icon("down")}</button>\n<div class="menu">\n{links}\n</div>\n</li>')
            inner_links = target
        inner_list = '\n'.join(f'<li><a href="{h}"{now(h, page)}>{t}</a></li>' for t, h in inner_links)
        is_open = ' open' if any(h == page for _, h in inner_links) or PARENT.get(page) == label else ''
        drawer.append(f'<li>\n<details{is_open}>\n<summary>{label}{icon("down")}</summary>\n<ul>\n{inner_list}\n</ul>\n</details>\n</li>')
    langs = '\n'.join(f'<a class="menu-item" href="contact.html?language={l}#mainContact">{l}</a>' for l in LANGUAGES)
    return f'''<a class="skip-link" href="#main">Skip to the content</a>

<!-- Top bar -->
<div class="topbar on-dark">
<div class="container">
<ul class="topbar-contact">
<li><a href="tel:+18005550142">{icon('phone')}{PHONE}</a></li>
<li><a href="mailto:{MAIL}">{icon('mail')}{MAIL}</a></li>
</ul>
{social()}
<div class="language">
<button type="button" data-bs-toggle="menu" data-bs-placement="bottom-end" aria-expanded="false">Language<span>{icon('language')}</span></button>
<div class="menu">
<p>We also answer in</p>
{langs}
</div>
</div>
</div>
</div>

<!-- Header with the navigation -->
<header class="site-header">
<div class="container">
<a class="brand" href="index.html"><img src="img/logo.svg" width="235" height="31" alt="Transportation, home"></a>
<nav aria-label="Main">
<ul class="main-nav">
{chr(10).join(top)}
</ul>
</nav>
<div class="header-tools">
<button type="button" data-bs-toggle="dialog" data-bs-target="#search" aria-label="Search">{icon('search')}</button>
<button type="button" data-bs-toggle="drawer" data-bs-target="#sideDrawer" aria-controls="sideDrawer" aria-label="Open the menu">{icon('menu')}</button>
</div>
</div>
</header>''', f'''<!-- Side drawer: menu on small screens, newsletter and contact on all -->
<dialog class="drawer drawer-end" tabindex="-1" id="sideDrawer" aria-label="Menu and newsletter">
<div class="drawer-header">
<img src="img/logo.svg" width="188" height="25" alt="">
<button type="button" class="drawer-close" data-bs-dismiss="drawer" aria-label="Close">{icon('close')}</button>
</div>
<div class="drawer-body">
<nav class="drawer-menu" aria-label="Main, small screens">
<ul class="drawer-nav">
{chr(10).join(drawer)}
</ul>
</nav>
<h2>Stay in Touch</h2>
<p>Enter your email address to receive news &amp; offers from us.</p>
{newsletter('InputEmail1')}
<p class="drawer-contact"><a href="tel:+18005550142">{icon('phone')}{PHONE}</a><a href="mailto:{MAIL}">{icon('mail')}{MAIL}</a></p>
</div>
</dialog>'''


def dialogs():
    return f'''<!-- Search over the whole page -->
<dialog class="dialog search-dialog" tabindex="-1" id="search" aria-label="Search">
<button type="button" class="search-close" data-bs-dismiss="dialog" aria-label="Close the search">{icon('close')}</button>
<form class="search-form" action="blog.html" role="search">
<label class="visually-hidden" for="siteSearch">Search this website</label>
<input type="search" id="siteSearch" name="q" placeholder="type keyword(s) here" autocomplete="off">
<button type="submit" class="btn-solid theme-primary">Search</button>
</form>
<div class="search-results" aria-live="polite"></div>
</dialog>

<!-- Request a rate -->
<dialog class="dialog" tabindex="-1" id="quoteModal" aria-labelledby="quoteTitle">
<div class="dialog-header">
<h2 id="quoteTitle">Request a rate for the shipping of your goods.</h2>
<button type="button" class="dialog-close" data-bs-dismiss="dialog" aria-label="Close">{icon('close')}</button>
</div>
<div class="dialog-body">
<form class="fields" id="quoteForm" data-demo-form data-bs-validate novalidate>
{field('quoteName', 'Name', name='name', auto='name', error='Please enter your name.')}
{field('quoteCompany', 'Company Name', name='company', auto='organization', req=False)}
{field('quotePhone', 'Phone Number', 'tel', name='phone', auto='tel', req=False)}
{field('quoteEmail', 'Email address', 'email', name='email', auto='email', error='Please enter an email address such as name@example.com.')}
{field('quoteCity', 'City Name', name='city', auto='address-level2', error='Please enter the city we pick up from.')}
{field('quoteSubject', 'Subject', name='subject', error='Please say in a few words what we should move.')}
{field('quoteMessage', 'Your Message', 'textarea', name='message', error='Please tell us the destination, the weight and the date.', wide=True, rows=4)}
<div class="wide"><button type="submit" class="btn-solid theme-primary">Send Message</button></div>
</form>
</div>
</dialog>

<!-- Location map -->
<dialog class="dialog" tabindex="-1" id="cssMapModal" aria-labelledby="mapTitle">
<div class="dialog-header">
<h2 id="mapTitle">Our Location</h2>
<button type="button" class="dialog-close" data-bs-dismiss="dialog" aria-label="Close">{icon('close')}</button>
</div>
<div class="dialog-body">
<img src="img/map.svg" width="960" height="540" alt="{MAP_ALT}" loading="lazy">
<p>384 Maple Circle, Simi Valley, CA 93065. The visitor car park is behind the building, the gate for trucks is on Dock Road.</p>
</div>
</dialog>'''


MAP_ALT = 'Drawn street map: our office stands where Maple Circle meets Dock Road, two blocks south of the railway station'


def footer():
    return f'''<!-- Get a quote -->
<div class="quote-band">
<button type="button" data-bs-toggle="dialog" data-bs-target="#quoteModal">Get a Quote</button>
</div>

<!-- Footer -->
<footer class="site-footer">
<div class="container footer-main">
<div>
<h2>Place &amp; Contact</h2>
<address>384 Maple Circle<br>Simi Valley, CA 93065</address>
<button type="button" class="btn-solid theme-primary btn-sm" data-bs-toggle="dialog" data-bs-target="#cssMapModal">Location Map</button>
<p class="footer-phone"><a href="tel:+18055550142">{OFFICE}</a></p>
</div>
<div>
<h2>About Transport</h2>
{lis(['<a href="about.html">About</a>', '<a href="service.html">Service</a>', '<a href="our-people.html">Our people</a>', '<a href="career.html">Career</a>', '<a href="faq.html">FAQ Page</a>'], 'footer-links')}
</div>
<div class="footer-news">
<h2>Stay in Touch</h2>
<p>Enter your email address to receive news &amp; offers from us</p>
{newsletter('InputEmail2')}
</div>
</div>
<div class="copyright">
<div class="container">
{lis(['<a href="legal.html#privacy">Privacy &amp; Cookies</a>', '<a href="legal.html#terms">Terms &amp; Conditions</a>', '<a href="legal.html#accessibility">Accessibility</a>'], 'legal-links')}
<p>Copyright &copy; <span data-year>2026</span> Transportation. All Rights Reserved. Designed by <a href="https://uicookies.com/">uiCookies</a></p>
</div>
</div>
</footer>'''


def write(page, head_title, desc, body, cls='inner'):
    top, drawer = header(page)
    text = f'''<!doctype html>
<html lang="en" data-bs-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{head_title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#3c2b6a">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/source-sans-3-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/vendor/bootstrap6/css/bootstrap.min.css">
<link rel="stylesheet" href="assets/css/base.css">
<link rel="stylesheet" href="assets/css/style.css">
<script type="importmap">{{"imports": {{"bootstrap": "./assets/vendor/bootstrap6/js/bootstrap.bundle.min.js"}}}}</script>
<script type="module" src="assets/js/main.js"></script>
</head>
<body class="{cls}" id="page-top">
{top}

{body}

{footer()}

{drawer}

{dialogs()}
</body>
</html>'''
    (ROOT / page).write_text(tidy(text))


def inner(page, head_title, desc, h1, crumb, body):
    write(page, head_title, desc, f'''<main id="main">
<!-- Page header -->
<div class="page-header on-dark">
<div class="container">
<h1>{h1}</h1>
<nav aria-label="Breadcrumb">
<ol class="crumbs">
<li><a href="index.html">Home</a></li>
{crumb if crumb.startswith('<li') else f'<li aria-current="page">{crumb}</li>'}
</ol>
</nav>
</div>
</div>

{body}
</main>''')


def side(page):
    """Sidebar of the service pages and of the questions."""
    links = lis([f'<a href="{h}"{now(h, page)}>{icon(i)}{t}</a>' for h, t, i in SERVICES], 'side-links')
    files = lis([f'<a href="downloads/{f}.pdf" download><b>{t}</b><small>Download, PDF</small>{icon("download")}</a>' for f, t in
                 (('company-profile', 'Company profile'), ('annual-report-2025', 'Annual Report'), ('corporate-brochure', 'Corporate Brochure'))], 'side-files')
    return f'''<!-- Sidebar -->
<aside class="side" aria-label="Services, downloads and office hours">
<h2>Services</h2>
{links}
{files}
<h2>Office Hours</h2>
<dl class="hours">
<div><dt>Monday &ndash; Friday</dt><dd>9:00 AM &ndash; 6:00 PM</dd></div>
<div><dt>Saturday</dt><dd>9:00 AM &ndash; 2:00 PM</dd></div>
<div><dt>Holidays</dt><dd>9:00 AM &ndash; 12:00 PM</dd></div>
</dl>
</aside>'''


def service_page(page, head_title, desc, h1, crumb, body):
    inner(page, head_title, desc, h1, crumb, f'''<div class="container with-side">
{side(page)}

<!-- Text -->
<article class="service-text">
{body}
</article>
</div>''')


# ---------------------------------------------------------------- index.html and index2.html

HERO = f'''<!-- Slider -->
<section class="hero" aria-label="Introduction">
<div id="main-carousel" class="carousel carousel-fade" role="region" aria-roledescription="carousel" aria-label="Introduction">
<div class="carousel-inner">
<div class="carousel-item active">
{pic('hero-trucks', 'Three trucks in black, red and yellow parked side by side, with a forklift in front of the yellow box body', 1200, 'hero-photo', True, phone='hero-trucks-phone')}
<div class="container">
<div class="hero-text">
<p class="hero-call">Call us today <a href="tel:+18005550142">{PHONE}</a></p>
<h1>Making transportation fast and safe</h1>
<p>One pallet or forty containers: you get one price, one contact person and the delivery time in writing before we load.</p>
<button type="button" class="btn-solid theme-primary btn-lg" data-bs-toggle="dialog" data-bs-target="#quoteModal">Work With Us Today</button>
</div>
</div>
</div>
<div class="carousel-item">
{pic('hero-people', 'Smiling person with long red hair in a bright office', 1200, 'hero-photo', phone='hero-people-phone')}
<div class="container">
<div class="hero-text">
<h2 class="h1">We value your time and money</h2>
<p>Send us the addresses, the weight and the date. A freight planner answers within two working hours, with a fixed rate and no extras later.</p>
<button type="button" class="btn-solid theme-primary btn-lg" data-bs-toggle="dialog" data-bs-target="#quoteModal">Work With Us Today</button>
</div>
</div>
</div>
</div>
<div class="hero-bar">
{arrow('main-carousel', 'prev', 'slide')}
{dots('main-carousel', ['Fast and safe', 'Time and money'], 'dots dots-round')}
{arrow('main-carousel', 'next', 'slide')}
</div>
</div>
</section>'''

TRIO = [
    ('transportation.html', 'Transportation &amp; Logistics', 'Collected today, on the road tonight. Full and part loads between 41 branches in the United States, with a driver you can call.'),
    ('moving.html', 'Moving &amp; Storage', 'We pack, move and store offices and households. Short stops in our warehouses cost nothing for the first five days.'),
    ('shipping.html', 'Shipping Operations', 'Containers booked, papers prepared and customs cleared. You get the arrival date before the ship leaves port.'),
]


TRIO2 = [
    TRIO[0],
    ('moving.html', 'Moving &amp; Storage', 'We pack, move and store offices and households, overseas too: your furniture goes by ship and waits in our warehouse.'),
    ('shipping.html', 'Shipping Operations', 'When the ship is too slow, we book a plane. Papers and customs are done before the cargo lands, and a truck waits at the gate.'),
]


def trio(names, alts, items, cls):
    cards = '\n'.join(f'<article>\n{pic(n, a)}\n<h3>{t}</h3>\n<p>{p}</p>\n{more(h, about=t)}\n</article>' for (h, t, p), n, a in zip(items, names, alts))
    return f'<div class="trio {cls}">\n{cards}\n</div>'


WHY = [
    ('secure', 'Sealed when we load, checked when we unload', 460, 310, 'Drawing of two hands holding a wooden crate with a green check mark',
     ['Every load gets a numbered seal and a set of photos before the doors close. At the other end the driver and your customer check the same number together and sign for it. Goods worth more than $50,000 travel with two drivers and stop only in guarded yards.',
      'Each shipment is insured up to $250,000. If something breaks, you talk to us and not to an insurance company.']),
    ('trackable', 'You see where your load is', 640, 330, 'Drawing of a dotted world map with three pins in California, England and Bangladesh',
     ['Your waybill number opens the current position, the next stop and the expected time. The position changes every ten minutes on the road and twice a day at sea, and you can send the link on to your customer.',
      'When a delivery will be more than 30 minutes late, we call you before you have to call us.']),
    ('fast', 'Collected before 4 PM, on the road the same evening', 460, 340, 'Drawing of a person in a cap pushing two parcels on a hand truck',
     ['Call before noon and we collect on the same day in every town with a branch. The night trucks leave at 8 PM, and most deliveries within 600 miles arrive the next morning.',
      'For parts that a whole factory is waiting for, a van drives straight through without another stop.']),
    ('reliable', 'The date in the offer is the date at the door', 440, 430, 'Drawing of a person in a helmet coming down on a parachute with a parcel',
     ['In 2025 we delivered 98 of 100 shipments on the day we had promised. For the other two the customer paid no freight, because that is part of our contract.',
      'Our own workshop checks each truck every 12,000 miles, and there is always a second driver on call.']),
]


def why(rail=False):
    buttons = '\n'.join(f'<button type="button" id="{i}-tab"{" class=" + chr(34) + "active" + chr(34) if not n else ""} data-bs-toggle="tab" data-bs-target="#{i}" role="tab" aria-controls="{i}" aria-selected="{"false" if n else "true"}">{icon(k)}<span>{t}</span></button>'
                        for n, (i, t, k) in enumerate(TABS))
    panes = []
    for n, (i, h, w, hh, alt, p) in enumerate(WHY):
        art = f'<img src="img/{i}.svg" width="{w}" height="{hh}" alt="{alt}" loading="lazy" decoding="async">'
        words = f'<div>\n<h3>{h}</h3>\n{paras(*p)}\n</div>'
        panes.append(f'<div class="tab-pane fade{" show active" if not n else ""}" id="{i}" role="tabpanel" aria-labelledby="{i}-tab" tabindex="0">\n<div class="why-pane">\n{words + chr(10) + art if rail else art + chr(10) + words}\n</div>\n</div>')
    return f'''<!-- Why choose us, in four tabs -->
<section class="section why{" why-rail" if rail else ""}" id="why">
<div class="container">
{title('Why Choose Us', 'Four promises that stand in every contract, and what we do to keep them')}
<div class="why-box">
<div class="tab-pills" role="tablist" aria-label="Why choose us"{' aria-orientation="vertical"' if rail else ''}>
{buttons}
</div>
<div class="tab-content">
{chr(10).join(panes)}
</div>
</div>
</div>
</section>'''


QUOTES = [
    ('Our shops open at nine, and the paint has to be there at seven. Transportation has done that five mornings a week since 2019. When snow closed the pass, a second truck came from the other side.', 'Deanna Lewis', 'Lewis Paint Stores'),
    ('We ship fresh fruit, so a late truck costs us the whole load. The drivers call when a road is closed and name the new time before we have to ask. In two years we lost one delivery, and the replacement was on its way the same evening.', 'Adrian Kovac', 'Kovac Orchards'),
    ('Our machines go to eleven countries, and the customs papers used to take us days. Now one contact person prepares them and sends us a list of what is missing. The containers leave on the day we planned, and we know the price before we book.', 'Priya Nadkarni', 'Ostrem Machine Parts'),
]

PARTNERS = [('nordwell', 'Nordwell Frozen Foods'), ('calloway', 'Calloway Paper Mill'), ('ostrem', 'Ostrem Machine Parts'),
            ('brightwater', 'Brightwater Pumps and Valves'), ('tessel', 'Tessel, tiles and stone')]


def trusted(card=False):
    slides = []
    for text, name, firm in QUOTES:
        badge = f'\n<span class="badge-initials" aria-hidden="true">{"".join(w[0] for w in name.split())}</span>' if card else ''
        slides.append(f'<figure class="testimonial">\n<blockquote><p>{text}</p></blockquote>\n<figcaption><b>{name}</b><span>{firm}</span></figcaption>{badge}\n</figure>')
    logos = '\n'.join(f'<li><img src="img/logos/{k}.svg" width="200" height="90" alt="{n}" loading="lazy"></li>' for k, n in PARTNERS)
    return f'''<!-- Client quotes and partners -->
<section class="section trusted{" trusted-card" if card else ""}" id="testimonials">
{icon('quote', 'quote-mark')}
<div class="container">
{title('We are Trusted By', 'Three of the 2,300 companies that ship with us every week')}
{slider('testimonial-carousel', 'Client quotes', slides, [f'Quote of {n}' for _, n, _ in QUOTES], 'quote')}
<div class="partners" id="partner-carousel">
<button type="button" class="arrow prev" aria-label="Previous partners">{icon('left')}</button>
<ul class="partner-track" tabindex="0" aria-label="Partners">
{logos}
</ul>
<button type="button" class="arrow next" aria-label="Next partners">{icon('right')}</button>
</div>
</div>
</section>'''


COUNTERS = f'''<!-- Counters -->
<section class="counters on-dark" aria-label="Transportation in numbers">
{pic('counter', '', cls='counters-photo')}
<div class="container">
<dl>
<div>{icon('ship')}<dt>Containers at sea today</dt><dd data-count="799">799</dd></div>
<div>{icon('worldpin')}<dt>Countries we deliver to</dt><dd data-count="19">19</dd></div>
<div>{icon('compass')}<dt>Truck routes every night</dt><dd data-count="521">521</dd></div>
</dl>
</div>
</section>'''

CARE = [
    'Every cargo is different, so we ask before we load. Glass travels upright, wine stays at 55 &deg;F and a printing press goes on air springs. The packing team knows what the road does to a load and fixes it so that nothing moves.',
    'One planner looks after your shipment from the first call to the signed delivery note. You get a direct number and not a ticket.',
]


def index():
    write('index.html', 'Transportation: Freight by Road, Sea and Air', 'Freight company in Simi Valley with 60 branch offices: trucking, ocean and air freight, moving and storage. Fixed rates within two working hours.', f'''<main id="main">
{HERO}

<!-- Three services -->
<section class="section" id="services">
<div class="container">
{title('Our 24 Hour Services', 'Our trucks run day and night, and so does the planning desk')}
{trio(['round-road', 'round-storage', 'round-sea'], ['White truck at speed on an open road, low sun behind it', 'Red forklift lifting a pallet with cartons in a warehouse', 'Bow of a loaded container ship at sunset'], TRIO, 'trio-round')}
</div>
</section>

<!-- We care about your cargo -->
<section class="care on-dark" id="care">
<div class="container">
<div>
<h2>We do care about your cargo!</h2>
{paras(*CARE)}
<a class="btn-solid theme-primary" href="service.html">View Details</a>
</div>
{cutout('redtruck', 'Red American truck with a long hood and chrome grille', 1200, 923)}
</div>
</section>

{why()}

{trusted()}

{COUNTERS}
</main>''', 'home')


def index2():
    write('index2.html', 'Transportation: Freight and Logistics, Home 2', 'Second start page of Transportation: services with wide photos, a globe with plane, truck and ship, upright tabs and quotes on a white card.', f'''<main id="main">
{HERO}

<!-- Three services -->
<section class="section services2" id="services">
{cutout('boxes', '', 1500, 640, 'services2-boxes')}
<div class="container">
{title('Our 24 Hour Services', 'Our trucks run day and night, and so does the planning desk')}
{trio(['service-road', 'service-sea', 'service-air'], ['Row of parked American trucks in the evening light', 'Black ship with orange cranes at the quay at dusk', 'Plane on the apron at night, seen from the front'], TRIO2, 'trio-wide')}
</div>
</section>

<!-- We care about your cargo -->
<section class="care2" id="care">
<div class="container">
<div>
<h2>We do care about your cargo!</h2>
{paras(*CARE)}
<a class="btn-solid theme-primary" href="service.html">View Details</a>
</div>
{cutout('globe', 'Grey globe with a plane above it, and a silver van, a black truck and a container ship in front', 1500, 1080)}
</div>
</section>

{why(True)}

{trusted(True)}

{COUNTERS}
</main>''', 'home home2')


# ---------------------------------------------------------------- about.html

HISTORY = [
    ('1990', 'Established', 'Two trucks and a rented yard', 'blue',
     ['Bobby Webb leaves a job as a dispatcher and starts with two used trucks behind a tire shop in Simi Valley. The first customer is a nursery that needs its rose bushes in Phoenix by six in the morning.',
      'The bushes arrive at ten to six. The nursery is still a customer.']),
    ('1995', 'First warehouse', 'A roof over the goods', 'turquoise',
     ['Customers ask whether their goods can wait with us for a few days. We buy an old cannery, put in racks and begin to store, pack and sort.',
      'With 40 drivers and a night shift, the planning desk stays open around the clock from now on.']),
    ('1999', 'Over the ocean', 'The first container leaves for England', 'green',
     ['A maker of water pumps wants to sell in Europe. We learn customs papers the hard way and open our first office abroad, in Felixstowe.',
      'Dhaka follows a few years later. Today 19 of our 60 branch offices are outside the United States.']),
]

REPORTS = [
    ('2025', '98 of 100 deliveries came on the promised day, one more than the year before. Twelve new branches joined the night network, and the first 30 electric vans went to work in Los Angeles.',
     'Revenue rose by 6 percent, the fuel bill fell by 4. The report shows both figures for every region.'),
    ('2024', 'A year of repairs: 400 trailers got new brakes and lights, and every driver was trained again in fixing loads. Damage fell to 3 cases in 10,000 shipments.',
     'The new warehouse in Felixstowe opened in May, two months late. The report explains why.'),
    ('2023', 'Ocean rates changed almost every week. We kept the prices of running contracts all the same, and lost money on 11 percent of them.',
     'It was worth it: nine out of ten customers signed again. The report lists volumes by road, sea and air.'),
]


def about():
    counters = '\n'.join(f'<div style="--tile: {c}">{icon(i)}<dd data-count="{n}">{n:,}</dd><dt>{t}</dt></div>' for n, t, i, c in
                         ((60, 'Branch offices', 'worldpin', '#c2355f'), (3000, 'Employees', 'branch', '#2b76a0'), (5000, 'Deliveries every day', 'delivery', '#94650a')))
    hist = [f'<div class="history-slide history-{c}">\n<p class="history-year"><b>{y}</b><span>{l}</span></p>\n<div class="history-box">\n<h3>{h}</h3>\n{paras(*p)}\n</div>\n</div>' for y, l, h, c, p in HISTORY]
    reps = [f'<div class="report">\n<img src="img/report-{y}.svg" width="248" height="350" alt="Cover of the annual report {y}" loading="lazy">\n<div>\n<h3>Annual Report {y}</h3>\n{paras(a, b)}\n<a class="btn-solid theme-primary" href="downloads/annual-report-{y}.pdf" download>Download Report</a>\n</div>\n</div>' for y, a, b in REPORTS]
    inner('about.html', 'About Transportation: History, Values, Reports', 'From two used trucks in 1990 to 60 branch offices: the history of Transportation, our values, mission and vision, and three annual reports as PDF.', 'About us', 'About', f'''<!-- Welcome -->
<section class="welcome">
<div class="container">
<div class="welcome-text">
<h2>Welcome to Transport</h2>
{paras('We carry goods by road, sea and air, and we have done so since 1990. The head office is in Simi Valley, where the first two trucks stood behind a tire shop. What has not changed since then is the way we work: one person knows your shipment, and that person picks up the phone.',
       'Our customers are factories, shops, farms and families. Some send a container every day, others one piano in ten years. Both get a fixed price, a date and a driver who rings the bell.')}
<dl class="color-counters">
{counters}
</dl>
</div>
{pic('courier', 'Person in a knitted sweater carrying a large carton out of a front door in a brick wall', 700, 'welcome-photo', sizes='(width < 992px) 100vw, 700px')}
</div>
</section>

<!-- History -->
<section class="section grey" id="history">
<div class="container">
<h2>Our History</h2>
<p class="lead-text">Three moments that made the company what it is today. Bobby Webb, who founded it, still has the first delivery note on the office wall.</p>
{slider('historyCarousel', 'Our history', hist, [f'{h[0]}: {h[2]}' for h in HISTORY], 'year')}
</div>
</section>

<!-- Values, mission, vision -->
<section class="section" id="values">
<div class="container three">
<div>
<h3>Our Values</h3>
<p>Two rules hang in every branch office, next to the coffee machine and the key cabinet.</p>
<p><b>Say it early:</b> bad news is worth more in the morning than in the evening.</p>
<p><b>Load it as if it were yours:</b> most damage is done in the first five minutes.</p>
</div>
<div>
<h3>Our Mission</h3>
<p>We bring goods to the right door on the right day, at the price we named before.</p>
<p>For that we need drivers who are rested, trucks that are checked and planners who know the road they send somebody down.</p>
<p>So that is where the money goes first.</p>
</div>
<div>
<h3>Our Vision</h3>
<p>By 2035 no truck of ours drives back empty. Last year 17 percent of the miles were driven without a load, and in 1990 it was half of them.</p>
<p>Fewer empty miles mean lower rates, less diesel and more evenings at home for the drivers.</p>
</div>
</div>
</section>

<!-- Annual reports -->
<section class="section grey" id="reports">
<div class="container">
{title('Annual Financial Report', 'The reports of the last three years, ready to download')}
{slider('reportCarousel', 'Annual reports', reps, [f'Annual Report {r[0]}' for r in REPORTS], 'report')}
</div>
</section>''')


# ---------------------------------------------------------------- our-people.html, about-member.html

TEAM = [
    ('bobby-webb', 'webb', 'Bobby Webb', 'Chairman', 'Portrait of an older person with white hair in front of a brick wall',
     ['Bobby Webb founded the company in 1990 with two used trucks and a rented yard. Until 1997 the chairman still drove the Friday run to Phoenix, because it was the hardest one to plan.',
      'Today Bobby leads the board, meets every new branch manager for lunch and reads each complaint that reaches the head office.'],
     ['Grew up in Ventura as the third child of a fisherman and a school cook. The first job was washing trucks on Saturdays, for two dollars each.',
      'That is also where Bobby learned to tell by the tires how a driver drives.'],
     [('1978 &ndash; 1990', 'Dispatcher at a produce market in Los Angeles'), ('1990 &ndash; 2014', 'Founder and general manager of Transportation'), ('Since 2014', 'Chairman')],
     ('Ventura, California', '5 ft 9 in', '48 years', 'Fishing, old maps', 'American')),
    ('bryan-soto', 'soto', 'Bryan Soto', 'General Manager', 'Smiling person with short dark hair in front of a dark green wall',
     ['Bryan Soto keeps 60 branch offices running. Every day begins at 6:30 with a call to the night shift: what is late, why, and who has told the customer.',
      'Bryan came to us as a summer help in the warehouse and has worked at almost every desk in the building since then.'],
     ['Bryan grew up in Oxnard, two streets away from the harbor, and could name the shipping lines before the football teams.',
      'A degree in business from an evening school came later, next to the night shift.'],
     [('2009 &ndash; 2013', 'Warehouse and night dispatch, Simi Valley'), ('2013 &ndash; 2020', 'Branch manager in Oxnard and Fresno'), ('Since 2020', 'General Manager')],
     ('Oxnard, California', '5 ft 11 in', '17 years', 'Surfing, table tennis', 'American')),
    ('theodore-parker', 'parker', 'Thea Parker', 'Managing Director', 'Person in a dark suit in a high turquoise chair beside a window',
     ['Thea Parker is responsible for the business outside the United States: 19 branch offices, 11 ports and a great deal of paper.',
      'Thea moved the customs work back into our own offices in 2018. Since then a container waits for one day on average instead of four.'],
     ['Thea was born in Baltimore. The family followed the port jobs, so there were seven schools in twelve years.',
      'After that, a timetable never looked frightening again.'],
     [('1999 &ndash; 2008', 'Ship broker in Baltimore and Hamburg'), ('2008 &ndash; 2018', 'Head of ocean freight at Transportation'), ('Since 2018', 'Managing Director')],
     ('Baltimore, Maryland', '5 ft 7 in', '27 years', 'Choir, long train rides', 'American')),
    ('wallace-jimenez', 'jimenez', 'Wallace Jimenez', 'Head Of Risk Management', 'Person with a black beard and a red shirt in front of dark leaves',
     ['Wallace Jimenez asks the question nobody wants to hear: what happens if it goes wrong? The team decides which loads need two drivers, which road is closed to us in winter and what the insurance has to cover.',
      'In five years the number of damaged shipments has fallen by half.'],
     ['Wallace grew up on a farm near Las Cruces and drove a tractor before a bicycle. A burst tire on a mountain road at the age of 19 decided the choice of career.',
      'A degree in safety engineering followed.'],
     [('2006 &ndash; 2015', 'Accident researcher for an insurance company'), ('2015 &ndash; 2021', 'Safety trainer for our drivers'), ('Since 2021', 'Head Of Risk Management')],
     ('Las Cruces, New Mexico', '6 ft 0 in', '20 years', 'Rock climbing, chess', 'American')),
    ('eric-rice', 'rice', 'Erica Rice', 'Head Of Cost Management', 'Smiling person with long fair hair outdoors in the evening',
     ['Erica Rice knows what a mile costs. The department works out the rates, checks them against the real costs every month and tells the sales team when a price is too low, or too high.',
      'The fixed rate without extras was Erica&rsquo;s idea. It took a year to convince the board.'],
     ['Born in Duluth, where the harbor freezes in January and everybody learns to plan ahead.',
      'Erica studied mathematics and wanted to become a teacher. A summer job in a freight office changed that.'],
     [('2004 &ndash; 2012', 'Rate desk of a rail company in Chicago'), ('2012 &ndash; 2019', 'Controller at Transportation'), ('Since 2019', 'Head Of Cost Management')],
     ('Duluth, Minnesota', '5 ft 8 in', '22 years', 'Baking, cross-country skiing', 'American')),
    ('fernando-black', 'black', 'Fernando Black', 'Senior Analyst', 'Smiling person with dark curls and a black jacket in front of a pale wall',
     ['Fernando Black looks for empty miles. A program written by Fernando compares 521 routes every night and proposes return loads for the next morning.',
      'Fernando also writes most of our blog and answers the comments there.'],
     ['Fernando grew up in Tucson with an atlas beside the bed and a model railway under it.',
      'After a degree in statistics came six months in the cab of our trucks, to see what the numbers mean.'],
     [('2016 &ndash; 2018', 'Research assistant for traffic planning in Tucson'), ('2018 &ndash; 2022', 'Route planner at Transportation'), ('Since 2022', 'Senior Analyst')],
     ('Tucson, Arizona', '5 ft 10 in', '10 years', 'Model railways, running', 'American')),
]


def our_people():
    cards = '\n'.join(f'<li>\n<a class="member" href="about-member.html#{i}">\n{pic("team-" + p, a, 360, sizes="(width < 576px) 46vw, 360px")}\n<h3>{n}</h3>\n<span>{r}</span>\n</a>\n</li>' for i, p, n, r, a, *_ in TEAM)
    inner('our-people.html', 'Our People: The Team of Transportation', 'Meet the people behind 5,000 deliveries a day: how we work together, what our partners say and six of our managers with their profiles.', 'Meet Our Team', 'Our people', f'''<!-- How we work -->
<section class="section">
<div class="container people-intro">
{pic('our-people', 'Person in a white shirt and a brown tie with crossed arms in front of an office building')}
<div>
<h2>Our focus is not on what we do but how we do</h2>
{paras('Anybody can drive a truck from Los Angeles to Denver. What our customers notice is the rest: that somebody calls back, that the driver knows the name at the gate and that the invoice shows the same number as the offer.',
       'So we look for people who like to finish what they have started. New colleagues spend the first week on a truck, the second in the warehouse and the third on the phone. After that they know who has to live with a mistake.')}
</div>
</div>
</section>

<!-- Culture -->
<section class="section culture">
<div class="container">
{title('Our culture and values', 'Shaping the way we do business through our heritage')}
<div class="culture-grid">
<figure class="culture-quote">
{icon('quote')}
<blockquote>
<p class="h3">Fantastic service, every single week</p>
<p>Our servers must not be shaken, tilted or cooled down too fast. The crew asked for the drawings a week before, brought the right frame and carried 14 cabinets up to the third floor. Nobody had to raise their voice.</p>
</blockquote>
<figcaption><b>Nathan Powell</b><span>Cloud Software</span><span>President</span></figcaption>
</figure>
<div>
<h3>Our culture</h3>
{paras('We say what is late before it is late. We say who made the mistake, too, and it may be the boss. Every Friday the branch offices talk for half an hour about the worst delivery of the week and what comes out of it.',
       'Drivers plan their own week together with the dispatcher. Four out of five have been with us for more than six years.')}
<h3>Learning on the job, and being paid for it</h3>
{paras('Every year 60 people begin a training with us: as drivers, mechanics or freight planners. We pay for the license and for the lessons, and nobody has to stay longer than they like.',
       'Bryan Soto, our general manager, started that way in 2009.')}
</div>
</div>
</div>
</section>

<!-- Employees -->
<section class="section grey" id="employees">
<div class="container">
{title('Our employees', 'World class opportunities for high calibre talent')}
<ul class="team">
{cards}
</ul>
</div>
</section>''')


def about_member():
    arts = []
    for i, p, n, r, a, about_, early, work, facts in TEAM:
        f = '\n'.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in zip(('Born', 'Height', 'Experience', 'Hobbies', 'Nationality'), facts))
        w = '\n'.join(f'<div><dt>{y}</dt><dd>{t}</dd></div>' for y, t in work)
        mail = n.split()[0].lower()
        arts.append(f'''<article class="profile" id="{i}" data-title="{n}">
<div>
<h2>{n}</h2>
<p class="profile-role">{r}</p>
<h3>About {n}</h3>
{paras(*about_)}
<h3>Early Life</h3>
{paras(*early)}
<h3>Work Experience</h3>
<dl class="work">
{w}
</dl>
</div>
<div class="profile-side">
{pic('team-' + p, a, 360, sizes='360px')}
<dl class="facts">
{f}
</dl>
<div class="facts">
<h3>Contact Info</h3>
<p>Phone: <a href="tel:+18055550142">{OFFICE}</a></p>
<p>Email: <a href="mailto:{mail}@example.com">{mail}@example.com</a></p>
{lis([f'<a href="{u}" aria-label="{l} page of {n}">{icon(k)}</a>' for k, l, u in (('facebook', 'Facebook', 'https://www.facebook.com/'), ('x', 'X', 'https://x.com/'), ('linkedin', 'LinkedIn', 'https://www.linkedin.com/'))], 'social social-dark')}
</div>
</div>
</article>''')
    others = lis([f'<a href="#{t[0]}" data-entry-link>{t[2]}</a>' for t in TEAM])
    inner('about-member.html', 'Team Profiles: Six Managers of Transportation', 'Profiles of Bobby Webb, Bryan Soto, Thea Parker, Wallace Jimenez, Erica Rice and Fernando Black: tasks, early life, work experience and contact.', 'About Our Member',
          '<li><a href="our-people.html">Our people</a></li>\n<li aria-current="page">Bobby Webb</li>', f'''<!-- One profile per person, opened by the address: about-member.html#bryan-soto -->
<div class="section container" data-entries>
{chr(10).join(arts)}
<nav class="others" aria-label="More profiles">
<h2>More of our people</h2>
{others}
</nav>
</div>''')


# ---------------------------------------------------------------- service.html and the six service pages

def zoom(name, alt, href, label, small=None):
    return f'''<div class="shot">
{pic(name, alt, small)}
<div class="shot-links">
<a href="img/{name}.jpg" data-lightbox="{label}" aria-label="Enlarge: {label}">{icon('zoom')}</a>
<a href="{href}" aria-label="More: {label}">{icon('link')}</a>
</div>
</div>'''


BLOCKS = {
    'air.html': 'Next flight out for goods that cannot wait. Collected in the morning, abroad on the following day.',
    'marine.html': 'Full containers and shared ones, every week from 11 ports, with the papers done by us.',
    'trucking.html': 'Full loads, part loads and single pallets on 521 routes every night, with our own drivers.',
    'moving.html': 'Homes, offices and archives: packed, moved and stored in clean rooms with a lock.',
    'shipping.html': 'Booking, customs, terminal and delivery in one hand, and one invoice at the end.',
    'transportation.html': 'We plan your whole supply chain: stock, picking, packing and the last mile.',
}


def service():
    order = ['air.html', 'marine.html', 'trucking.html', 'moving.html', 'shipping.html', 'transportation.html']
    by = {h: (t, i) for h, t, i in SERVICES}
    blocks = '\n'.join(f'<li>\n<span class="service-icon">{icon(by[h][1])}</span>\n<div>\n<h3><a href="{h}">{by[h][0]}</a></h3>\n<p>{BLOCKS[h]}</p>\n</div>\n</li>' for h in order)
    inner('service.html', 'Our Services: Air, Sea, Road and Storage', 'All services of Transportation at a glance: air and ocean freight, trucking, moving and storage, shipping operations and planned logistics.', 'Our Services', 'Services', f'''<!-- Overview -->
<section class="section">
<div class="container overview">
<div class="overview-shots">
{zoom('overview-wide', 'Passenger jet at the gate in warm light, with a tug in front of its nose', 'air.html', 'Air transportation')}
{zoom('overview-sea', 'Red container ship under a blue sky with white clouds', 'marine.html', 'Marine transportation')}
{zoom('overview-road', 'Dark red truck with a loaded flatbed in city traffic', 'trucking.html', 'Trucking')}
</div>
<div>
<h2>Six services, one contact person.</h2>
{paras('Most shipments need more than one of them. A machine from Fresno goes by truck to the port, by ship to Felixstowe and waits there for a week until the hall is ready. You book this with one call and get one date and one price.',
       'Your planner stays the same from the first question to the last signature. If a road, a ship or a flight drops out, the planner has the other five services at hand and does not have to ask another company first.')}
</div>
</div>
<div class="container">
<ul class="service-blocks">
{blocks}
</ul>
</div>
</section>''')


def service_pages():
    service_page('air.html', 'Air Transportation: Freight on the Next Flight', 'Air freight for parts, samples and medicine: collected in the morning, abroad the next day. Next flight out, consolidated and charter, with customs.', 'Air transportations', 'Air transportations', f'''{pic('air', 'Plane on the apron at night, seen from the front', 600, 'service-photo', True, sizes='(width < 1200px) 100vw, 840px')}
<h2>When the ship takes three weeks and you have two days</h2>
{paras('A missing part can stop a whole factory. We collect it from your door, book the next flight that has room and hand it over at the other end. From Los Angeles a parcel reaches London or Dhaka on the following day, a pallet one day later.',
       'You choose between three speeds. <b>Next flight out</b> takes the first plane that leaves. <b>Consolidated</b> shares the space with other shipments, flies on Tuesdays and Fridays and costs about half. <b>Charter</b> means a plane of your own, and we need six hours to find one.',
       'Air freight is charged by weight or by volume, whichever is higher. Give us the measurements of the packed goods and we tell you both figures before you decide. The smallest order is $180, with collection, security check and export papers included.',
       'Batteries, perfume and other dangerous goods may fly as well, but not on every plane. Our two trained packers in Simi Valley know the rules and pack such goods for you.')}''')

    service_page('marine.html', 'Marine Transportation: Ocean Freight Every Week', 'Ocean freight from 11 ports: full containers, shared containers and special loads. Weekly sailings, customs papers and delivery to the door.', 'Marine transportations', 'Marine transportations', f'''<h2>From the quay in Oxnard to 19 countries</h2>
{paras('Four out of five things in your home have been on a ship. For heavy goods with a fixed date it is still the cheapest way by far, as long as somebody plans the weeks before and after the voyage. That is our part.',
       'We book space with nine shipping lines, so we can choose the ship that fits your date and not the one that needs cargo. Sailings to Felixstowe leave every Thursday, to Chattogram every second Monday.')}
<div class="text-photo photo-right">
{pic('marine', 'Black bow of an old cargo ship with orange cranes at the quay')}
<div>
<h3>A whole container, or only the corner you need</h3>
{paras('A 40-foot container holds the contents of a three-room house or 20 pallets. If you have less, we put your goods into a shared container and you pay for the space you use, from one cubic yard upwards.',
       'We load at your ramp, close the doors with a numbered seal and send you the number and the photos. After that you follow the ship on the map, twice a day.',
       'Cooled containers, open tops for tall machines and flat racks for boats are available in Oxnard and Long Beach. Please book those three weeks ahead.',
       'The booking fee is $150 per container. The freight rate depends on the season and is fixed on the day you sign.')}
</div>
</div>''')

    service_page('moving.html', 'Moving and Storage for Homes and Offices', 'Moves for homes and offices with our own crews, plus clean storage rooms with your own lock. Fixed price after a visit, first five days free.', 'Moving &amp; Storage', 'Moving &amp; Storage', f'''<h2>We carry the piano, you carry the cat</h2>
<div class="text-photo photo-right">
{pic('moving-floor', 'Worker driving a yellow electric tug with carts through a bright warehouse')}
<div>
{paras('One of our movers comes to see your home or office, counts the boxes and looks at the stairs. After that you get a fixed price. It stays the same, even when the day gets longer than planned.',
       'The crew brings boxes, blankets and tape and takes everything away again when you have unpacked. Two movers with a truck cost $165 an hour, three cost $225. Most three-room homes need one long day.',
       'Offices move at the weekend. On Friday at six we take the first desk apart, and on Monday at eight every screen stands where the plan says it should.')}
</div>
</div>
<h3>A room for the things that have no room</h3>
<div class="text-photo photo-left photo-wide">
{pic('moving-racks', 'Orange reach truck in front of tall shelves with stacked cartons')}
<div>
{paras('The new house is late, or the archive has to stay for ten years: we store your goods in clean, dry rooms with your own lock. The temperature stays between 60 and 75 &deg;F, and nobody goes in without you.',
       'The first five days are free. After that a room for the contents of a three-room home costs $95 a month. You can visit during our office hours; please call one day ahead.')}
</div>
</div>''')

    service_page('shipping.html', 'Shipping Operations: Booking, Customs, Delivery', 'Shipping operations from one desk: booking, export papers, customs, terminal handling and delivery abroad, with one invoice and one contact person.', 'Shipping Operations', 'Shipping Operations', f'''<h2>All the work around the voyage, on one desk</h2>
{paras('A container passes through about 30 hands between two factories. Each of them wants a paper, a number or a signature. We know what they ask for and send it before they do.',
       'Your planner books the space, orders the empty container to your ramp, files the export papers and tells the terminal when it comes. On the other side our own offices or a partner take over.')}
<div class="text-photo photo-left">
{pic('shipping', 'Container terminal from above, long rows of colored containers beside two roads')}
<div>
<h3>Customs without surprises</h3>
{paras('Most delays begin with a wrong word on an invoice. We read your papers three days before the goods leave and send you a list of what is missing. In 2025 only 14 of 1,000 containers were stopped for an inspection.',
       'You pay the duty directly to the authorities, and we show you the exact amount beforehand. Our fee is $165 for each declaration, whatever the value of the goods.',
       'For regular shipments we keep your product codes on file. The next set of papers then takes minutes.')}
</div>
</div>
<h3>What happens after the ship has landed</h3>
{paras('The free time in the port ends after four or five days, and then every day costs money. We collect the container within 48 hours and bring it to your customer or to our warehouse.',
       'If the customer wants only half of it, we unpack, count and store the rest. You see the stock on the same page as the position of your ships.',
       'Empty containers go back to the port with the next load. That is one of the reasons why our trucks seldom drive without cargo.',
       'At the end there is one invoice in dollars. It lists each step, and the total is the one from the offer.')}''')

    service_page('transportation.html', 'Transportation Logistics: We Plan the Whole Chain', 'Planned logistics for shops and factories: stock, picking, packing, night trucks and the last mile, from one warehouse and with weekly figures.', 'Transportations &amp; Logistics', 'Transportations &amp; Logistics', f'''{pic('logistics', 'Yellow forklift rushing past shelves full of small brown cartons', 600, 'service-photo', True, sizes='(width < 1200px) 100vw, 840px')}
<h2>Your orders come in, we take care of the rest</h2>
{paras('Many companies start in a garage and pack their parcels at the kitchen table. At some point the table is too small. Then we take over the stock, the packing and the shipping, and you go on selling.',
       'Orders from your shop reach our system within a minute. Those that come in before 4 PM leave the building on the same evening, packed with your slip and your tape.',
       'You see the stock at any time. When something runs low, you get a message two weeks before it runs out, because we know how fast it sells.',
       'We charge for the space you use and for each order we pack, and nothing for the software. A pallet place costs $14 a month, an order with up to three items $3.20.',
       'Once a week your planner sends you one page with figures: orders, mistakes, returns and the slowest delivery with its reason.')}
<h3>For factories we count the other way round</h3>
<div class="text-photo photo-left photo-wide">
{pic('logistics-forklift', 'Red forklift at a loading door with stacked wooden crates')}
<div>
{paras('An assembly line needs the right part at the right hour. We keep the parts of all your suppliers in one place and bring them to the line in the order in which they are needed.',
       'Brightwater Pumps works like this with us since 2016. The hall that used to be the stock room now holds a second assembly line.')}
</div>
</div>
<p>Before we begin, we spend two days in your warehouse and follow the goods with a notebook. You get our proposal within a week. It is yours to keep, even if you decide to do the work yourself.</p>''')

    service_page('trucking.html', 'Trucking: Full Loads, Part Loads, Single Pallets', 'Road freight on 521 routes every night with our own drivers: full loads, part loads and pallets, dry, cooled or on a flatbed, at fixed mile rates.', 'Trucking', 'Trucking', f'''{pic('trucking', 'Yellow road train with three trailers on an empty road under a wide cloudy sky', 800, 'service-photo', True, sizes='(width < 1200px) 100vw, 840px')}
<h2>521 routes every night, with drivers we know by name</h2>
{paras('Our trucks leave the branches at eight in the evening and meet in 14 hubs around midnight. There the trailers change places, and by six in the morning your goods are in the right town. That is how a pallet from Simi Valley gets to Denver in one night and a day.',
       'You can book a whole truck, half of one or the space for a single pallet. Dry vans cost $2.30 a mile, cooled trailers $2.75 and flatbeds $2.95. Fuel and tolls are included. A pallet within California starts at $85.',
       'Loading and unloading are free for the first two hours. After that we charge $60 an hour, because a waiting truck is late for the next customer.',
       'All drivers are employed by us. They sleep in a bed every second night, and nobody is paid by the mile. It makes us a little slower than some others, and a good deal safer: our last serious accident was in 2017.')}''')


# ---------------------------------------------------------------- career.html, job-post.html

JOBS = [
    ('director', 'Director of Logistics and Distribution', '02', 'July 14',
     ['Lead the transport, warehouse and distribution teams and set their goals for the year.', 'Decide which goods go by road, by sea and by air, and choose the carriers for each route.', 'Agree prices and service terms with carriers and check that both sides keep to them.', 'Look after the freight budget and report costs and delivery times to the management every month.', 'Make sure that loads, drivers and warehouses meet the safety and customs rules.', 'Find out why a delivery was late or damaged and change what caused it.'],
     ['Bachelor degree in logistics, supply chain management or business.'],
     ['At least 8 years in freight, transport or distribution', 'At least 3 years in charge of a team'],
     ['Good knowledge of transport management and warehouse software', 'Knows the papers needed for import and export', 'Clear in speech and writing with customers, carriers and drivers', 'Ready to travel between the branches'], '$118,000 to $142,000 a year'),
    ('us-head', 'Head of US Distribution and Logistics (SR DIR level)', '04', 'July 14',
     ['Take full charge of distribution in one US region, from the warehouse gate to the customer.', 'Plan warehouses, staff and vehicles for the next three years and present the plan to the board.', 'Agree yearly contracts with trucking companies, rail operators and ports.', 'Set the targets for cost, delivery time and damage, and answer for the results.', 'Lead and train the logistics managers of the region.', 'Keep the region in line with federal and state transport rules.'],
     ['Bachelor degree in logistics, engineering or business. A master degree is welcome.'],
     ['At least 12 years in logistics or distribution', 'At least 5 years as a director or head of a region'],
     ['Good knowledge of the US freight market and its rules', 'Used to large budgets and long contracts', 'Has led teams at more than one site', 'Ready to travel within the US'], '$150,000 to $185,000 a year'),
    ('planner', 'Planner/Shipping Specialist', '01', 'August 14',
     ['Plan the daily shipments and book space with truck, ship and air carriers.', 'Prepare waybills, packing lists and customs papers and check them before the goods leave.', 'Follow every shipment and tell the customer at once when a date changes.', 'Compare the prices of carriers and choose the best one for each load.', 'Keep the shipping records complete and up to date.'],
     ['High school diploma. A course in shipping or logistics is welcome.'],
     ['1 to 2 years in shipping, freight forwarding or a warehouse office'],
     ['Careful with numbers, dates and papers', 'Used to spreadsheets and shipping software', 'Friendly and calm on the phone', 'Good spoken and written English'], '$52,000 to $61,000 a year'),
    ('manager', 'Logistics Manager', '05', 'January 14',
     ['Run the daily work of one branch: goods in, storage, loading and delivery.', 'Make the shift plans for drivers and warehouse staff.', 'Plan the routes so that vehicles are full and customers get their goods on time.', 'Check stock levels and see to it that vehicles and lifting gear are serviced.', 'Give the safety training and look into every accident.', 'Report costs, delays and damage to the director every week.'],
     ['Bachelor degree in logistics or business, or a comparable training.'],
     ['3 to 5 years in transport or warehousing', 'Some experience in leading a shift or a small team'],
     ['Good knowledge of route planning and warehouse software', 'Knows the rules for driving hours and for the safe loading of vehicles', 'Able to solve problems quickly and stay friendly', 'Ready to work early shifts from time to time'], '$74,000 to $88,000 a year'),
]


def career():
    vac = '\n'.join(f'<li>\n<h3><a href="job-post.html#{i}">{t}</a></h3>\n<dl><div><dt>No. of Vacancies</dt><dd>{n}</dd></div><div><dt>Deadline</dt><dd>{d}</dd></div></dl>\n</li>' for i, t, n, d, *_ in JOBS)
    inner('career.html', 'Career: Jobs in Freight and Logistics', 'How to apply at Transportation, how we choose people and which jobs are open: directors, regional heads, a shipping specialist and logistics managers.', 'Career', 'Career', f'''<!-- How to apply -->
<section class="section">
<div class="container">
{title('Applying for a job with us', 'Here is everything you need to know about finding and applying for a position within Transportation')}
<div class="apply">
<div>
<h3>How to apply</h3>
{paras('Look through the open positions below and choose the one that fits best. You can apply for two at the same time, but please tell us which one you would rather have.',
       'Nothing suitable? Drivers and mechanics may write to us at any time, because we always need them.')}
<h3>Apply online for the vacancy</h3>
<p>Every job post ends with a button that opens our contact form with the title already filled in. It takes about five minutes. You do not need an account and you do not have to type your whole resume into little boxes.</p>
<h3>Submit your application</h3>
<p>Send a resume of one or two pages and three sentences about why you want to work here. We do not need a photo, your age or a cover letter. The file should be a PDF and smaller than 10 MB.</p>
<h3>Direct question to relevant contact people on this website</h3>
<p>Would you like to know how the shifts work or what the team is like? Call {OFFICE} and ask for the person named in <a href="our-people.html">Our people</a>. They all pick up the phone themselves.</p>
<h3>The Recruitment Process</h3>
<p>We answer every application within five working days. After that comes a call of 20 minutes, and then a morning with the team you would work in. You get our decision within a week, with a reason if it is no.</p>
<h3>Review and <span class="nowrap">short-listing</span> of interviewees</h3>
<p>Two people read each application on their own and compare their notes afterwards. For most positions we invite four candidates. We pay for the trip, also for those who do not get the job.</p>
</div>
{pic('career', 'Two people in an office give each other a high five over a laptop', 500, 'apply-photo', sizes='(width < 992px) 100vw, 480px')}
</div>
</div>
</section>

<!-- Open positions -->
<section class="section vacancies-part" id="vacancies">
<div class="container">
<h2 class="h3">Vacancies at Transportation</h2>
<p>Twelve places in four jobs, all full-time, in Simi Valley or in one of the branches.</p>
<ul class="vacancies">
{vac}
</ul>
</div>
</section>''')


def job_post():
    arts = []
    for i, t, n, d, duties, edu, exp, more_, pay in JOBS:
        arts.append(f'''<article class="job" id="{i}" data-title="{t}">
<h2>{t}</h2>
<dl class="job-facts">
<div><dt>No. of Vacancies</dt><dd>{n}</dd></div>
<div><dt>Deadline</dt><dd>{d}</dd></div>
</dl>
<h3>Job Description / Responsibility</h3>
{lis(duties, 'bullets')}
<h3>Job Nature</h3>
{lis(['Full-time'], 'bullets')}
<h3>Educational Requirements</h3>
{lis(edu, 'bullets')}
<h3>Experience Requirements</h3>
{lis(exp, 'bullets')}
<h3>Additional Job Requirements</h3>
{lis(more_, 'bullets')}
<h3>Salary Range</h3>
{lis([pay], 'bullets')}
<h3>Other Benefits</h3>
{lis(['Health insurance from the first day, 20 days of vacation and a paid day off for your birthday'], 'bullets')}
<a class="btn-solid theme-primary" href="contact.html?job={i}#mainContact">Apply for this job</a>
</article>''')
    others = lis([f'<a href="#{j[0]}" data-entry-link>{j[1]}</a>' for j in JOBS])
    inner('job-post.html', 'Job Post: Four Open Positions in Logistics', 'Tasks, requirements, salary and deadline of the open positions at Transportation: logistics directors, regional heads, a planner and managers.', 'Job Post',
          f'<li><a href="career.html">Career</a></li>\n<li aria-current="page">{JOBS[0][1]}</li>', f'''<!-- One job each, opened by the address: job-post.html#planner -->
<div class="section container" data-entries>
{chr(10).join(arts)}
<nav class="others" aria-label="Open positions">
<h2>All open positions</h2>
{others}
</nav>
</div>''')


# ---------------------------------------------------------------- contact.html

def contact():
    inner('contact.html', 'Contact Transportation: Offices, Phone, Form', 'Call 1-800-555-0142 at any hour, write to us or visit the head office in Simi Valley. Addresses of our offices in the US, England and Bangladesh.', 'Contact us', 'Contact', f'''<!-- Form and head office -->
<section class="section">
<div class="container">
{title('Get in Touch', 'We Are Ready to Help You 24/7')}
<div class="contact-grid">
<div>
<h3>Contact Form</h3>
<form class="fields" id="mainContact" data-demo-form data-bs-validate novalidate>
{field('name', 'Name', auto='name', error='Please enter your name.')}
{field('email', 'Email address', 'email', auto='email', error='Please enter an email address such as name@example.com.')}
{field('subject', 'Subject', error='Please say in a few words what it is about.')}
{field('phone', 'Phone Number', 'tel', auto='tel', req=False)}
{field('message', 'Your Message', 'textarea', error='Please write a message.', wide=True)}
<div class="wide"><button type="submit" class="btn-solid theme-primary">Send Message</button></div>
</form>
</div>
<div>
<h3>Head Office</h3>
<address>384 Maple Circle<br>Simi Valley, CA 93065</address>
<p>Phone: <a href="tel:+18055550142">{OFFICE}</a><br>Email: <a href="mailto:{MAIL}">{MAIL}</a></p>
<h3>Location Map</h3>
<button type="button" class="map-button" id="contactMap" data-bs-toggle="dialog" data-bs-target="#cssMapModal" aria-label="Open the location map in a large view">
<img src="img/map.svg" width="960" height="540" alt="{MAP_ALT}" loading="lazy">
</button>
</div>
</div>
</div>
</section>

<!-- Offices -->
<section class="section grey" id="offices">
<div class="container">
{title('World Wide Offices', 'Three country offices lead 60 branches. The night desk in Simi Valley answers for all of them')}
<div class="three offices">
<div>
<h3>United States Office</h3>
<address>384 Maple Circle<br>Simi Valley, CA 93065</address>
<p>Phone: <a href="tel:+18055550142">{OFFICE}</a><br>Email: <a href="mailto:{MAIL}">{MAIL}</a></p>
</div>
<div>
<h3>United Kingdom Office</h3>
<address>14 Harbour Lane<br>Felixstowe, Suffolk</address>
<p>Phone: <a href="tel:+441632960142">01632 960142</a><br>Email: <a href="mailto:felixstowe@example.com">felixstowe@example.com</a></p>
</div>
<div>
<h3>Bangladesh Office</h3>
<address>House 12, Road 10<br>Mirpur, Dhaka 1216</address>
<p>Phone: through Simi Valley, <a href="tel:+18055550142">{OFFICE}</a><br>Email: <a href="mailto:dhaka@example.com">dhaka@example.com</a></p>
</div>
</div>
</div>
</section>''')


# ---------------------------------------------------------------- faq.html

FAQ = [
    ('How do I get a price?', ['Press &ldquo;Get a Quote&rdquo; at the bottom of any page or call us. We need the two addresses, the weight, the measurements and the date. You get a fixed rate within two working hours.']),
    ('What is included in the rate?', ['Collection, transport, fuel, tolls, insurance up to $250,000 and delivery to the ground floor. Duty and taxes for goods sent abroad are not included, because you pay them directly to the authorities.']),
    ('How can I follow my shipment?', ['With the number on your waybill. It opens a page with the current position, the next stop and the expected time. On the road the position changes every ten minutes, at sea twice a day.']),
    ('What happens if something arrives damaged?', ['Write it on the delivery note before you sign and take two photos. Call us on the same day. In most cases we pay within 14 days, and you do not have to talk to an insurance company.']),
    ('Can I change the pickup day?', ['Yes, free of charge until noon on the day before. After that we charge $45, because the truck is already planned.']),
    ('Which goods do you not carry?', ['Live animals, cash, weapons and explosives. For batteries, paint and other dangerous goods we need a safety data sheet and two more days.']),
    ('Where can I find the figures of the company?', ['In our annual reports. The last three are on the page <a href="about.html#reports">About us</a>, the latest one is also in the box beside these questions.']),
    ('Do you offer discounts for regular shipments?', ['From two pallets a week a monthly contract is cheaper than single bookings. The rate stays the same for as long as the amount does not change by more than a fifth.']),
]
NUM = ['One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight']


def accordion(items, aid, ids):
    out = []
    for n, ((q, a), i) in enumerate(zip(items, ids)):
        out.append(f'<details class="accordion-item" name="{aid}" id="{i}"{" open" if not n else ""}>\n<summary class="accordion-header">{q}{icon("down", "accordion-icon")}</summary>\n<div class="accordion-body">\n{paras(*a)}\n</div>\n</details>')
    return f'<div class="accordion" id="{aid}">\n' + '\n'.join(out) + '\n</div>'


def faq():
    inner('faq.html', 'Frequently Asked Questions about Shipping', 'Answers about prices, insurance, tracking, damage, pickup changes and contracts at Transportation, plus our office hours and downloads.', 'Frequently Asked Questions', 'Faq', f'''<div class="container with-side">
{side('faq.html')}

<!-- Questions -->
<div>
<h2 class="visually-hidden">Questions and answers</h2>
{accordion(FAQ, 'accordion', [f'collapse{n}' for n in NUM])}
<p class="after-list">Your question is not here? <a href="contact.html">Write to us</a> or call <span class="nowrap">{PHONE}</span>, day and night.</p>
</div>
</div>''')


# ---------------------------------------------------------------- blog.html, blog-single.html

SHARE = [('facebook', 'Facebook', 'https://www.facebook.com/'), ('x', 'X', 'https://x.com/'), ('linkedin', 'LinkedIn', 'https://www.linkedin.com/')]
SIZES = '(width < 992px) 100vw, 780px'


def meta(cat, tags, comments):
    under = ', '.join(f'<a href="blog.html?tag={t.replace(" ", "+")}">{t}</a>' for t in tags)
    c = f'<li><a href="blog-single.html#comments">{comments} Comments</a></li>' if comments else ''
    return f'<ul class="post-meta">\n<li>By <a href="about-member.html#fernando-black">Fernando Black</a></li>\n<li>Under {under}</li>\n<li>In <a href="blog.html?category={cat.replace(" ", "+")}">{cat}</a></li>\n{c}\n</ul>'


def dateline(iso, text, likes, key):
    return f'<div class="post-date">\n<time datetime="{iso}">{text}</time>\n<button type="button" class="like" data-like="{key}" aria-pressed="false">{icon("heart")}<span>{likes}</span><span class="visually-hidden"> people like this post</span></button>\n</div>'


def post(pid, cat, iso, date, tags, likes, comments, media, head, first, rest, link=None, cls=''):
    h = f'<h2><a href="{link}">{head}</a></h2>' if link else f'<h2>{head}</h2>'
    if link:
        foot = f'<p class="continue"><a class="btn-solid theme-primary" href="{link}">Continue reading<span class="visually-hidden">: {head}</span></a></p>'
    else:
        foot = f'<div id="{pid}-more" class="post-rest">\n{paras(*rest)}\n</div>\n<p class="continue"><button type="button" class="btn-solid theme-primary" data-more="{pid}-more" hidden>Continue reading</button></p>'
    return f'''<article class="post{cls}" id="{pid}" data-category="{cat}" data-month="{iso[:7]}" data-tags="{",".join(tags)}">
{media}
{dateline(iso, date, likes, pid)}
{h}
{meta(cat, tags, comments)}
<p>{first}</p>
{foot}
</article>'''


MONTHS = {'2026-11': 'November 2026', '2026-10': 'October 2026', '2026-09': 'September 2026', '2026-08': 'August 2026', '2026-06': 'June 2026'}

STREAM = [('blog-red-truck', 'Dark red truck in city traffic'), ('blog-harbour', 'Container port with ships and cranes from the air'), ('blog-plane', 'Four-engine plane against a blue sky'),
          ('blog-bow', 'Bow of a container ship at sunset'), ('blog-road-train', 'White road train with three covered trailers on a country road'), ('blog-red-ship', 'Red container ship under white clouds')]

GALLERY = [('blog-harbour', 'Container port with ships and cranes from the air'), ('blog-red-ship', 'Red container ship under white clouds'), ('blog-bow', 'Bow of a container ship at sunset')]


def posts():
    gal = '\n'.join(f'<div class="carousel-item{" active" if not n else ""}">\n{pic(p, a, 600, sizes=SIZES)}\n</div>' for n, (p, a) in enumerate(GALLERY))
    gallery = f'''<div id="blog-post-carousel" class="carousel carousel-fade gallery" role="region" aria-roledescription="carousel" aria-label="Pictures of three harbors">
<div class="carousel-inner">
{gal}
</div>
{arrow('blog-post-carousel', 'prev', 'picture')}
{arrow('blog-post-carousel', 'next', 'picture')}
</div>'''
    return [
        post('post-winter', 'On the road', '2026-11-19', '19 Nov, 2026', ['winter', 'safety'], 23, 4,
             f'<a class="post-photo" href="blog-single.html" tabindex="-1" aria-hidden="true">\n{pic("blog-red-truck", "", 600, sizes=SIZES, eager=True)}\n</a>\n<span class="sticky-mark">{icon("pin")}<span class="visually-hidden">Pinned post</span></span>',
             'Before the first snow: how we get our trucks ready', 'On the first Monday in November all trucks that cross the mountains come to the workshop. Tires, chains, batteries and heaters are checked, and every driver puts the chains on once with cold hands. It takes 40 minutes per truck and has saved us many nights on the shoulder.', [], 'blog-single.html'),
        post('post-harbors', 'Sea and air', '2026-10-27', '27 Oct, 2026', ['ports', 'containers'], 17, 0, gallery,
             'Three harbors in one week', 'We wanted to know why a container takes four days in one port and one day in another. So Thea Parker and I went there with a stopwatch.',
             ['The answer was not the cranes. In the quick port the papers were read the evening before, and a truck was already waiting at the gate. In the slow one the container stood ready, and nobody knew who should collect it.', 'Since October we send the papers for every container 48 hours before the ship lands.']),
        post('post-air', 'Sea and air', '2026-10-08', '8 Oct, 2026', ['air freight', 'prices'], 9, 0, pic('blog-plane', 'Four-engine plane against a blue sky', 600, sizes=SIZES),
             'Why a pillow costs more to fly than a hammer', 'Airlines sell weight and space at the same time. A box of pillows weighs nothing but fills the hold, so it is charged as if it were heavy.',
             ['The rule is simple: multiply length, width and height in inches and divide by 166. If the result is higher than the weight in pounds, you pay for the result.', 'Vacuum bags are the cheapest way to save money. A customer who sells blankets has cut the bill by a third.']),
        post('post-film', 'On the road', '2026-09-22', '22 Sep, 2026', ['trucks', 'film'], 31, 0,
             '<video controls preload="none" poster="media/road.jpg" width="1280" height="720" aria-label="Film without sound: a yellow road train and a white road train with covered trailers on open roads"><source src="media/road.mp4" type="video/mp4"></video>',
             'Twelve seconds of straight road', 'A driver asked me to show what the job looks like when nothing happens. Here it is. There is no sound, because there is not much to hear.',
             ['Most accidents happen on roads like these. The eyes get tired before the driver does, so our cabs give a short signal after two hours, and then the truck has to stop for 30 minutes.']),
        post('post-sound', 'Company', '2026-09-03', '3 Sep, 2026', ['trucks', 'neighbors'], 12, 0,
             '<div class="audio-card">\n<p>Two reversing signals: first the old one, then the new one (14 seconds)</p>\n<audio controls preload="none" src="media/reversing.mp3" aria-label="Two reversing signals, 14 seconds"></audio>\n</div>',
             'What our trucks sound like in reverse', 'The old beep could be heard five streets away. The new signal is a soft rushing sound, and you hear it only when you stand behind the truck.',
             ['We have changed 310 trucks so far. The neighbors of the Simi Valley yard sent us a cake.', 'It is safer as well: people can tell where a rushing sound comes from, but not where a beep comes from.']),
        f'''<article class="post post-quote" id="post-quote" data-category="Company" data-month="2026-08" data-tags="neighbors">
<blockquote>
{icon('quote')}
<p>A truck that waits is a warehouse with a driver in it.</p>
<footer>Bobby Webb, at the summer party of the branch offices</footer>
</blockquote>
{dateline('2026-08-21', '21 Aug, 2026', 40, 'post-quote')}
{meta('Company', ['neighbors'], 0)}
</article>''',
        f'''<article class="post post-link" id="post-link" data-category="Good to know" data-month="2026-08" data-tags="safety">
<div class="link-card">
{icon('link')}
<h2><a href="https://www.fmcsa.dot.gov/">The rules for driving hours, straight from the source</a></h2>
<p>fmcsa.dot.gov</p>
</div>
{dateline('2026-08-05', '5 Aug, 2026', 6, 'post-link')}
{meta('Good to know', ['safety'], 0)}
</article>''',
        post('post-boxes', 'Good to know', '2026-06-18', '18 Jun, 2026', ['packing'], 28, 0, pic('moving-racks', 'Orange reach truck in front of tall shelves with stacked cartons'),
             'How to pack a box that survives the trip', 'Most boxes do not break because they fall. They break because another box stands on top of them. An air gap under the lid is enough.',
             ['Fill the box up to the rim, with paper if you have to. Put heavy things at the bottom and close it with three strips of tape in the shape of an H.', 'And write the address on two sides. The one on top is always covered.']),
        post('post-night', 'On the road', '2026-06-02', '2 Jun, 2026', ['trucks', 'night'], 15, 0, pic('blog-road-train', 'White road train with three covered trailers on a country road', 600, sizes=SIZES),
             'Why our trucks meet at midnight', 'A driver who goes to Denver and back is away for four days. Two drivers who meet halfway and change trailers sleep at home.',
             ['There are 14 such places. The change takes 12 minutes, and nobody has to unload anything.']),
    ]


def widgets():
    items = [('post-winter', 'blog-red-truck', 'Before the first snow: how we get our trucks ready', 'Nov 19, 2026', 'blog-single.html'),
             ('post-harbors', 'blog-harbour', 'Three harbors in one week', 'Oct 27, 2026', 'blog.html#post-harbors'),
             ('post-air', 'blog-plane', 'Why a pillow costs more to fly than a hammer', 'Oct 8, 2026', 'blog.html#post-air'),
             ('post-film', 'trucking', 'Twelve seconds of straight road', 'Sep 22, 2026', 'blog.html#post-film'),
             ('post-boxes', 'moving-racks', 'How to pack a box that survives the trip', 'Jun 18, 2026', 'blog.html#post-boxes'),
             ('post-night', 'blog-road-train', 'Why our trucks meet at midnight', 'Jun 2, 2026', 'blog.html#post-night')]

    def small(rows):
        return lis([f'<a href="{h}"><img src="img/{p}{"-800" if p == "trucking" else "-600" if p.startswith("blog") else ""}.jpg" width="56" height="56" alt="" loading="lazy" decoding="async"><span><b>{t}</b><small>Fernando Black, {d}</small></span></a>' for _, p, t, d, h in rows])
    count = lambda f: sum(1 for p in posts() if f(p))
    cats = lis([f'<a href="blog.html?category={c.replace(" ", "+")}">{c}</a> <span>({count(lambda p: f"data-category={chr(34)}{c}{chr(34)}" in p)})</span>' for c in ('On the road', 'Sea and air', 'Company', 'Good to know')])
    arch = lis([f'<a href="blog.html?month={m}" data-month-link="{m}">{t}</a> <span>({count(lambda p: f"data-month={chr(34)}{m}{chr(34)}" in p)})</span>' for m, t in MONTHS.items()])
    tags = sorted({t for p in posts() for t in re.search(r'data-tags="([^"]*)"', p)[1].split(',')})
    cloud = '\n'.join(f'<a href="blog.html?tag={t.replace(" ", "+")}">{t}</a>' for t in tags)
    stream = lis([f'<a href="img/{p}.jpg" data-lightbox="{a}" aria-label="Enlarge: {a}"><img src="img/{p}-600.jpg" width="90" height="90" alt="{a}" loading="lazy" decoding="async"></a>' for p, a in STREAM], '', ' id="photoStream"')
    return f'''<!-- Sidebar -->
<aside class="blog-side" aria-label="Blog search, categories and archive">
<form class="blog-search" action="blog.html" role="search">
<label class="visually-hidden" for="blogSearch">Search for:</label>
<input type="search" id="blogSearch" name="q" placeholder="Search">
<button type="submit">Go{icon('right')}</button>
</form>
<div class="tab-widget">
<div role="tablist" aria-label="Posts">
<button type="button" class="active" id="recent-tab" data-bs-toggle="tab" data-bs-target="#recent-post" role="tab" aria-controls="recent-post" aria-selected="true">Recent Post</button>
<button type="button" id="read-tab" data-bs-toggle="tab" data-bs-target="#most-read" role="tab" aria-controls="most-read" aria-selected="false">Most Read</button>
</div>
<div class="tab-content">
<div class="tab-pane show active" id="recent-post" role="tabpanel" aria-labelledby="recent-tab" tabindex="0">
{small(items[:3])}
</div>
<div class="tab-pane" id="most-read" role="tabpanel" aria-labelledby="read-tab" tabindex="0">
{small([items[3], items[4], items[0]])}
</div>
</div>
</div>
<div class="widget">
<h2>Blog categories</h2>
{cats}
</div>
<div class="widget">
<h2>Archived</h2>
{arch}
</div>
<div class="widget">
<h2>Tag Cloud</h2>
<div class="tag-cloud">
{cloud}
</div>
</div>
<div class="widget photo-stream">
<h2>Photos</h2>
{stream}
</div>
</aside>'''


def blog():
    inner('blog.html', 'Blog: News from the Road, the Port and the Yard', 'Notes from everyday life in freight: winter checks, harbors, air freight prices, packing tips, a short film and the sound of a truck in reverse.', 'Standard blog', 'Blog', f'''<div class="container blog-grid">
<!-- Posts -->
<div>
<p class="blog-status" id="blogStatus" role="status" hidden></p>
<div id="posts">
{chr(10).join(posts())}
</div>
<nav class="pager" id="pager" aria-label="Pages of the blog">
<a class="prev">Prev</a>
<span class="pager-pages"></span>
<a class="next">Next</a>
</nav>
</div>

{widgets()}
</div>''')


def comment(initials, name, date, text, color, reply=''):
    return f'''<li>
<div class="comment">
<span class="comment-initials" style="--tile: {color}" aria-hidden="true">{initials}</span>
<div>
<p class="comment-head"><b>{name}</b><span>{date}</span></p>
<p>{text}</p>
<button type="button" class="reply" data-name="{name}">Reply<span class="visually-hidden"> to {name}</span></button>
</div>
</div>{reply}
</li>'''


def blog_single():
    share = lis([f'<a href="{u}" aria-label="Share on {n}">{icon(k)}</a>' for k, n, u in SHARE], 'social social-dark')
    thread = comment('HO', 'Hannah Osei', 'November 21, 2026', 'We send two pallets a week. Is it cheaper to book them one by one or with a monthly contract?', '#4a3f86',
                     '\n<ol>\n' + comment('FB', 'Fernando Black', 'November 21, 2026', 'A monthly contract is cheaper when the amount stays about the same every week. You can still change the pickup day until noon the day before.', '#1a7484',
                                          '\n<ol>\n' + comment('HO', 'Hannah Osei', 'November 22, 2026', 'Thank you. Then we start with a contract for three months.', '#4a3f86') + '\n</ol>') + '\n</ol>')
    other = comment('TB', 'Tomas Berg', 'November 24, 2026', 'We changed to smaller boxes last month. They cost less to send, and fewer goods arrive damaged.', '#94521a')
    inner('blog-single.html', 'Before the First Snow: Getting Trucks Ready', 'How our workshop prepares trucks for the mountains: tires, chains, batteries and heaters, and why every driver practices with cold hands.', 'Single blog',
          '<li><a href="blog.html">Blog</a></li>\n<li aria-current="page">Before the first snow</li>', f'''<div class="container blog-grid">
<div>
<!-- Post -->
<article class="post">
{pic('blog-red-truck', 'Dark red truck with a loaded flatbed in city traffic', 600, 'post-photo', True, sizes=SIZES)}
<span class="sticky-mark">{icon('pin')}<span class="visually-hidden">Pinned post</span></span>
{dateline('2026-11-19', '19 Nov, 2026', 23, 'post-winter')}
<h2>Before the first snow: how we get our trucks ready</h2>
{meta('On the road', ['winter', 'safety'], 4)}
{paras('On the first Monday in November all trucks that cross the mountains come to the workshop in Simi Valley. There are 84 of them, and the last one leaves on Friday evening. Outside it is still 70 degrees, and the drivers make jokes about the snow chains. In the second week of December nobody jokes any more.',
       'The workshop needs 40 minutes per truck. Tires come first: on the driven axle we want 6/32 of an inch of tread, twice as much as in summer. Then batteries, heaters, wiper blades and the little lamp in the box that everybody forgets. A frozen door lock costs more time than a flat tire, so every cab gets a can of lock spray.',
       'The last ten minutes belong to the driver. Each of them puts the chains on once, with wet gloves, while a colleague holds a stopwatch. The best time this year was 7 minutes and 20 seconds. The point is not the time. Whoever has done it in the yard does not try to reach the next exit without chains.')}
<blockquote class="pull"><p>Whoever has done it in the yard does not try to reach the next exit without chains.</p></blockquote>
<p>Last winter our trucks crossed the Tehachapi and the Donner Pass 3,100 times. Eleven times a truck had to wait for a snowplow, and no one had to be towed. If your delivery goes over one of these roads between November and March, we add half a day to the plan. You will find it in the offer, before you sign.</p>
</article>

<!-- Share and neighbors -->
<div class="share">
<span>Share:</span>
{share}
</div>
<nav class="post-nav" aria-label="More posts">
<a href="blog.html#post-night"><small>Prev.</small>Why our trucks meet at midnight</a>
<a href="blog.html#post-harbors"><small>Next</small>Three harbors in one week</a>
</nav>

<!-- Author -->
<section class="author">
{pic('team-black', 'Smiling person with dark curls and a black jacket in front of a pale wall', 360, sizes='120px')}
<div>
<h2>About Author</h2>
<p>Fernando Black is Senior Analyst at Transportation and looks for empty miles. Before that came six months in the cab of our trucks, and most of these stories began there. <a href="about-member.html#fernando-black">Profile of Fernando Black</a></p>
</div>
</section>

<!-- Comments -->
<section class="comments" id="comments">
<h2>Comments</h2>
<ol class="comment-list">
{thread}
{other}
</ol>
</section>

<!-- Comment form -->
<section class="add-comment">
<h2>Add Comment</h2>
<p>Your email address will not be published. Fields without the word &ldquo;optional&rdquo; are required.</p>
<form class="fields" data-demo-form data-bs-validate novalidate>
{field('exampleInputName2', 'Name', name='name', auto='name', error='Please enter your name.')}
{field('exampleInputEmail2', 'E-mail', 'email', name='email', auto='email', error='Please enter an email address such as name@example.com.')}
{field('exampleInputWebsite2', 'Website', 'url', name='website', auto='url', req=False, wide=True)}
{field('exampleInputMessage', 'Message', 'textarea', name='message', error='Please write your comment.', wide=True)}
<label class="check-line wide"><input type="checkbox" name="notify"> Notify me of follow-up comments</label>
<div class="wide"><button type="submit" class="btn-solid theme-primary" data-done-text="Demo: not published">Submit</button></div>
</form>
</section>
</div>

{widgets()}
</div>''')


# ---------------------------------------------------------------- typography.html

def code(text):
    return f'<pre tabindex="0"><code>{html.escape(text.strip())}</code></pre>'


def typography():
    size = [(1, 'One per page. In the slider and in the page header it is white or dark on a photo.'), (2, 'Opens a section. Centered with a short teal line, or on the left without it.'),
            (3, 'Titles of cards, services, jobs and questions, and of the text under a photo.'), (4, 'For parts inside a longer article, when a third level is not enough.'),
            (5, 'Small headings in tables, lists and boxes.'), (6, 'The smallest one, for notes with a title.')]
    heads = '\n'.join(f'<div>\n<h{n} class="sample">H{n} Heading</h{n}>\n<p>{t}</p>\n</div>' for n, t in size).replace('<h1 class="sample">H1 Heading</h1>', '<p class="h1 sample">H1 Heading</p>')
    slides = [pic(n, a, 600, 'sample-slide', sizes='(width < 1228px) 100vw, 1180px') for n, a in (
        ('blog-red-truck', 'Red truck with a flatbed waiting at a traffic light'), ('blog-harbour', 'Container harbor seen from above, with cranes and ships'), ('blog-plane', 'White four-engine plane climbing in a blue sky'))]
    tabs = [('tab-one', 'First tab', 'The first text is open when the page loads. The button and the text belong together through the id.'), ('tab-two', 'Second tab', 'Tabs work with the mouse, by touch and with the arrow keys.'), ('tab-three', 'Third tab', 'Add <code>tab-pills-square</code> for the version with square corners.')]
    tb = '\n'.join(f'<button type="button" id="{i}-b"{" class=" + chr(34) + "active" + chr(34) if not n else ""} data-bs-toggle="tab" data-bs-target="#{i}" role="tab" aria-controls="{i}" aria-selected="{"false" if n else "true"}">{t}</button>' for n, (i, t, _) in enumerate(tabs))
    tp = '\n'.join(f'<div class="tab-pane fade{" show active" if not n else ""}" id="{i}" role="tabpanel" aria-labelledby="{i}-b" tabindex="0"><p>{x}</p></div>' for n, (i, _, x) in enumerate(tabs))
    inner('typography.html', 'Typography: All Styles of the Template', 'Style page of the Transportation template: headings, quotes, lists, buttons, tabs, accordion, counters, form, film, sound and slider with HTML samples.', 'Typography', 'Typography', f'''<div class="container styles">
<!-- Headings -->
<section id="headings">
<h2>Headings</h2>
<div class="styles-two">
{heads}
</div>
</section>

<!-- Section title -->
<section id="section-title">
{title('Section title', 'Section subtitle')}
{code('<div class="section-head">\n  <h2 class="section-title">Section title</h2>\n  <p class="section-sub">Section subtitle</p>\n</div>')}
</section>

<!-- Quotes and lists -->
<section id="quotes">
<h2>Blockquote</h2>
<div class="styles-two">
<div>
<h3>General style</h3>
<blockquote class="pull"><p>The date in the offer is the date at the door.</p></blockquote>
{code('<blockquote class="pull"><p>Your text</p></blockquote>')}
</div>
<div>
<h3>In Blog post style</h3>
<div class="post-quote"><blockquote>{icon('quote')}<p>A truck that waits is a warehouse with a driver in it.</p><footer>Bobby Webb</footer></blockquote></div>
</div>
</div>
<h2>List styles</h2>
<div class="styles-two">
<div>
<h3>With teal bullets</h3>
{lis(['Collected before 4 PM', 'On the road the same evening', 'At the door the next morning'], 'bullets')}
</div>
<div>
<h3>With check marks</h3>
{lis(['Sealed when we load', 'Photographed at every stop', 'Insured up to $250,000'], 'checks')}
</div>
</div>
</section>

<!-- Buttons -->
<section id="buttons">
<h2>Buttons</h2>
<div class="button-row">
<a class="btn-solid theme-primary btn-lg" href="#buttons">Large</a>
<a class="btn-solid theme-primary" href="#buttons">Normal</a>
<a class="btn-solid theme-primary btn-sm" href="#buttons">Small</a>
<a class="btn-solid btn-square theme-primary" href="#buttons">Square corners</a>
<a class="btn-solid btn-dark" href="#buttons">Purple</a>
<a class="btn-outline theme-primary" href="#buttons">Outline</a>
<button type="button" class="btn-solid theme-primary" disabled>Not available</button>
</div>
{code('<a class="btn-solid theme-primary" href="service.html">Normal</a>')}
</section>

<!-- Tabs and accordion -->
<section id="tabs">
<h2>Tab widget</h2>
<div class="tab-pills" role="tablist" aria-label="Sample tabs">
{tb}
</div>
<div class="tab-content tab-sample">
{tp}
</div>
<h2>Accordion</h2>
{accordion([('Only one answer is open at a time', ['The items share a name, so opening one closes the others.']), ('Does it need a script?', ['No. It is made of the details element of HTML.'])], 'sample-accordion', ['sample-1', 'sample-2'])}
</section>

<!-- Counters -->
<section id="counters">
<h2>Counters</h2>
<dl class="color-counters">
<div style="--tile: #c2355f">{icon('worldpin')}<dd data-count="60">60</dd><dt>Branch offices</dt></div>
<div style="--tile: #2b76a0">{icon('branch')}<dd data-count="3000">3,000</dd><dt>Employees</dt></div>
<div style="--tile: #94650a">{icon('delivery')}<dd data-count="5000">5,000</dd><dt>Deliveries every day</dt></div>
</dl>
</section>

<!-- Form -->
<section id="form">
<h2>Form</h2>
<form class="fields" id="contactForm" data-demo-form data-bs-validate novalidate>
{field('sampleName', 'Name', name='name', auto='name', error='Please enter your name.')}
{field('sampleEmail', 'Email address', 'email', name='email', auto='email', error='Please enter an email address such as name@example.com.')}
<div class="field">
<label for="sampleService">Service</label>
<select class="form-control form-control-caret" id="sampleService" name="service">
<option>Trucking</option>
<option>Marine transportation</option>
<option>Air transportation</option>
</select>
</div>
<label class="check-line"><input type="checkbox" name="insurance"> With insurance</label>
{field('sampleMessage', 'Your Message', 'textarea', name='message', req=False, wide=True, rows=3)}
<div class="wide"><button type="submit" class="btn-solid theme-primary">Send Message</button></div>
</form>
</section>

<!-- Film and sound -->
<section id="media">
<h2>Audio and video</h2>
<div class="styles-two">
<div class="audio-card">
<p>Two reversing signals (14 seconds)</p>
<audio controls preload="none" src="media/reversing.mp3" aria-label="Two reversing signals, 14 seconds"></audio>
</div>
<video controls preload="none" poster="media/road.jpg" width="1280" height="720" aria-label="Film without sound: a yellow road train and a white road train with covered trailers on open roads"><source src="media/road.mp4" type="video/mp4"></video>
</div>
</section>

<!-- Slider -->
<section id="slider">
<h2>Slider</h2>
{slider('sample-carousel', 'Sample slider', slides, ['Slide one', 'Slide two', 'Slide three'], 'slide')}
<p>Sliders wait for the visitor. They work with the arrows, the dots, the arrow keys and a swipe.</p>
</section>

<!-- Pagination -->
<section id="pagination">
<h2>Pagination</h2>
<nav class="pager" aria-label="Sample pages">
<a aria-disabled="true">Prev</a>
<a href="blog.html" aria-current="page">1</a>
<a href="blog.html?page=2">2</a>
<a href="blog.html?page=2">Next</a>
</nav>
</section>
</div>''')


# ---------------------------------------------------------------- legal.html, 404.html

def legal():
    inner('legal.html', 'Privacy, Terms and Accessibility', 'Sample texts for privacy and cookies, terms and conditions and accessibility of the Transportation template. Replace them with your own.', 'Privacy, Terms &amp; Accessibility', 'Legal notes', f'''<div class="container legal">
<p class="lead-text">These are sample texts. Please replace them with your own before you publish the website.</p>

<!-- Privacy -->
<section id="privacy">
<h2>Privacy &amp; Cookies</h2>
{paras('This website sets no cookies and loads nothing from other servers. If you press the heart under a blog post, your browser remembers it on your own device. We cannot read that.',
       'When you send us a form, we use your details to answer you and to plan your shipment, and for nothing else. We delete inquiries that do not become an order after six months. You may ask at any time what we have stored about you and have it corrected or deleted.')}
</section>

<!-- Terms -->
<section id="terms">
<h2>Terms &amp; Conditions</h2>
{paras('A rate is fixed for 14 days. It becomes a contract when you confirm it in writing. You can cancel a pickup free of charge until noon on the day before; after that we charge $45.',
       'Each shipment is insured up to $250,000. Please write any damage on the delivery note before you sign it. Invoices are due within 30 days.')}
</section>

<!-- Accessibility -->
<section id="accessibility">
<h2>Accessibility</h2>
{paras('All pages can be used with the keyboard and with a screen reader. Nothing moves on its own, and pictures with a meaning are described in words.',
       f'If something does not work for you, please write to <a href="mailto:{MAIL}">{MAIL}</a> or call <span class="nowrap">{PHONE}</span>. We will help you on the phone and repair the page.')}
</section>
</div>''')


def not_found():
    inner('404.html', 'Page Not Found: Transportation', 'This address leads nowhere. Go back to the start page of Transportation, look at our services or call the planning desk at any hour.', 'This delivery went astray', 'Page not found', f'''<div class="section container not-found">
<img src="img/fast.svg" width="460" height="340" alt="Drawing of a person in a cap pushing two parcels on a hand truck">
<div>
<h2>There is no page at this address</h2>
<p>Perhaps the address has a typing error, or the page has moved. Try the search in the header, or begin again from the start page.</p>
<p class="button-row"><a class="btn-solid theme-primary" href="index.html">Start page</a><a class="btn-outline theme-primary" href="service.html">Our services</a></p>
</div>
</div>''')


if __name__ == '__main__':
    for page in (index, index2, about, our_people, about_member, service, service_pages, career, job_post, contact, faq, blog, blog_single, typography, legal, not_found):
        page()
