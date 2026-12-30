"""Writes the HTML pages of Metallix from one source. Run: python3 build.py

Header, footer, address and the lists of services live here once, so they agree
on every page. The HTML files are what ships; this script is not needed to use them.
"""
import json
import re
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parent

PHONE, TEL = '0141 496 0140', '+441414960140'
MAIL = 'sales@metallix.example.com'
ADDRESS = '89 Marmora Road, Glasgow G51 0CK'
HOURS = 'Mon&ndash;Fri, 9am until 6pm'

NAV = [('index.html', 'Home'), ('about.html', 'About Us'), ('service.html', 'Services'), ('contact.html', 'Contact Us')]
SERVICES = [('tanks.html', 'Tanks'), ('stacks.html', 'Stacks'), ('duct.html', 'Ducting'),
            ('pipe.html', 'Pipe'), ('angle.html', 'Steel Angles'), ('beam.html', 'Steel Beams')]
SOCIAL = [('https://www.facebook.com/', 'Facebook', 'facebook'), ('https://x.com/', 'Twitter', 'twitter-x'),
          ('https://www.linkedin.com/', 'LinkedIn', 'linkedin'), ('https://www.instagram.com/', 'Instagram', 'instagram')]


def ind(text, n):
    pad = ' ' * n
    return '\n'.join(pad + l if l.strip() else '' for l in text.strip('\n').split('\n'))


def icon(name, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<svg{c} width="16" height="16" aria-hidden="true"><use href="img/icons.svg#{name}"/></svg>'


def pic(name, w, h, alt, lazy=True, cls='', small=None):
    c = f' class="{cls}"' if cls else ''
    load = ' loading="lazy"' if lazy else ''
    src = ''
    if small:
        src = (f'\n  <source media="(max-width: 767px)" type="image/avif" srcset="img/{small}.avif">'
               f'\n  <source media="(max-width: 767px)" srcset="img/{small}.jpg">')
    return (f'<picture>{src}\n  <source type="image/avif" srcset="img/{name}.avif">\n'
            f'  <img{c} src="img/{name}.jpg" width="{w}" height="{h}" alt="{alt}"{load}>\n</picture>')


# ------------------------------------------------------------------ shared parts

def search(uid, tail=''):
    return f'''<form class="site-search" action="service.html" role="search" data-site-search>
  <label class="visually-hidden" for="{uid}">Search pages and services</label>
  <input id="{uid}" name="q" type="search" placeholder="Search" autocomplete="off" aria-controls="{uid}-results">
  <button type="submit" aria-label="Search">{icon('search')}</button>
  <div class="search-results" id="{uid}-results" hidden></div>
  <p class="visually-hidden" role="status"></p>
</form>'''


def head(page, title, desc, preload=''):
    return f'''<!DOCTYPE html>
<html lang="en" data-bs-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#333333">
  <link rel="icon" href="img/favicon.svg" type="image/svg+xml">
  <link rel="preload" href="assets/fonts/open-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
{preload}  <link rel="stylesheet" href="assets/vendor/bootstrap6/css/bootstrap.min.css">
  <link rel="stylesheet" href="assets/css/base.css">
  <link rel="stylesheet" href="assets/css/style.css">
  <script type="importmap">{{"imports": {{"bootstrap": "./assets/vendor/bootstrap6/js/bootstrap.bundle.min.js"}}}}</script>
  <script type="module" src="assets/js/main.js"></script>
</head>
<body id="top">
<a class="skip-link" href="#content">Skip to content</a>
'''


def header(page):
    in_services = page in [s[0] for s in SERVICES] + ['single-service.html']

    def cur(href):
        return ' aria-current="page"' if href == page else ''

    subs = '\n'.join(f'<li><a href="{h}"{cur(h)}>{t}</a></li>' for h, t in SERVICES)
    items, drawer_items = [], []
    for h, t in NAV:
        cls = ' class="active"' if h == page or (h == 'service.html' and in_services) else ''
        if h == 'service.html':
            items.append(f'''<li class="has-sub">
  <a href="{h}"{cls}{cur(h)}>{t}</a>
  <button class="sub-toggle" type="button" aria-expanded="false" aria-controls="services-menu" aria-label="Show services">{icon('chevron-down')}</button>
  <ul class="sub-menu" id="services-menu">
{ind(subs, 4)}
  </ul>
</li>''')
            drawer_items.append(f'<li>\n  <a href="{h}"{cur(h)}>{t}</a>\n  <ul>\n{ind(subs, 4)}\n  </ul>\n</li>')
        else:
            items.append(f'<li><a href="{h}"{cls}{cur(h)}>{t}</a></li>')
            drawer_items.append(f'<li><a href="{h}"{cur(h)}>{t}</a></li>')
    nl = '\n'
    return f'''<div class="wrapper" id="wrapper">

  <!-- Header: logo, address, phone -->
  <header class="site-header">
    <div class="header-top">
      <a class="logo" href="index.html"><img src="img/logo.svg" width="190" height="40" alt="Metallix, steel fabrication: home"></a>
      <button class="menu-toggle" type="button" data-bs-toggle="drawer" data-bs-target="#menu" aria-controls="menu" aria-label="Open menu">{icon('list')}</button>
      <div class="header-contact">
        <address>89 Marmora Road<br>Glasgow G51 0CK</address>
        <p class="header-phone">Call us! <a href="tel:{TEL}">{PHONE}</a></p>
      </div>
    </div>

    <!-- Navigation bar with search -->
    <div class="nav-bar">
      <nav aria-label="Main">
        <ul class="main-menu">
{ind(nl.join(items), 10)}
        </ul>
      </nav>
{ind(search('search'), 6)}
    </div>
  </header>

  <!-- Menu for phones -->
  <dialog class="drawer drawer-end" tabindex="-1" id="menu" aria-labelledby="menu-title">
    <div class="drawer-header">
      <h2 class="drawer-title" id="menu-title">Menu</h2>
      <button class="drawer-close" type="button" data-bs-dismiss="drawer" aria-label="Close menu">{icon('x-lg')}</button>
    </div>
    <div class="drawer-body">
{ind(search('search-phone'), 6)}
      <nav aria-label="Phone menu">
        <ul class="drawer-menu">
{ind(nl.join(drawer_items), 10)}
        </ul>
      </nav>
      <a class="drawer-phone" href="tel:{TEL}">{icon('telephone-fill')} {PHONE}</a>
    </div>
  </dialog>
'''


def breadcrumb(trail):
    items = ''
    for i, (h, t) in enumerate(trail):
        items += (f'      <li><a href="{h}">{t}</a></li>\n' if h else f'      <li aria-current="page">{t}</li>\n')
    soc = '\n'.join(f'<li><a href="{h}" aria-label="Metallix on {t}">{icon(i)}</a></li>' for h, t, i in SOCIAL)
    return f'''
  <!-- Breadcrumb -->
  <div class="crumb-bar">
    <nav aria-label="Breadcrumb">
      <ol class="crumbs">
{ind(items, 2)}
      </ol>
    </nav>
    <ul class="crumb-social">
{ind(soc, 6)}
    </ul>
  </div>
'''


QUOTES = [
    ('client-1', 'Nadia Ferreira', 'Project Manager, Ardmoor Bridges',
     'The footbridge arrived in three pieces and every bolt hole met. We had booked two nights on site and went home after one.'),
    ('client-2', 'Elena Marchetti', 'Operations Director, Halden Turbines',
     'They rang about a mistake in our own drawing before they cut any steel. That one call saved us a month.'),
    ('client-3', 'Tom Brannigan', 'Site Manager, Portsilo',
     'Six tanks, six delivery dates, all kept. The certificates were in the cab with the driver, so nobody had to chase paper.'),
]


def cta():
    slides, dots = '', ''
    for i, (img, name, role, text) in enumerate(QUOTES):
        a = ' active' if i == 0 else ''
        slides += f'''<figure class="carousel-item quote{a}">
{ind(pic(img, 440, 600, name), 2)}
  <div>
    <blockquote><p>&ldquo;{text}&rdquo;</p></blockquote>
    <figcaption><strong>{name}</strong> <span>{role}</span></figcaption>
  </div>
</figure>
'''
        cur = ' class="active" aria-current="true"' if i == 0 else ''
        dots += f'<button type="button" data-bs-target="#quotes" data-bs-slide-to="{i}" aria-label="Quote from {name}"{cur}></button>\n'
    return f'''
    <!-- Call to action and testimonials -->
    <section class="serve block" id="action-testimonial">
      <div class="serve-text">
        <h2>We Serve to Meet <span>Your Fabrication Need</span></h2>
        <p>Send a drawing, a sketch or a photo with sizes. You get a price and a delivery week within two working days.</p>
      </div>
      <div class="carousel quotes" id="quotes" data-bs-ends="wrap" data-bs-autoplay="false" role="group" aria-roledescription="carousel" aria-label="What clients say">
        <div class="carousel-inner" tabindex="0" role="group" aria-label="Client quotes">
{ind(slides, 10)}
        </div>
        <div class="carousel-indicators">
{ind(dots, 10)}
        </div>
      </div>
    </section>
'''


CLIENTS = [('ardmoor', 162, 'Ardmoor Bridges'), ('kestro', 150, 'Kestro Welding'), ('halden', 150, 'Halden Turbines'),
           ('portsilo', 160, 'Portsilo'), ('mirvane', 150, 'Mirvane Cranes'), ('tarnside', 156, 'Tarnside'),
           ('osmere', 140, 'Osmere'), ('brackwell', 173, 'Brackwell')]


def strip_arrows(target, what):
    return (f'<button class="strip-arrow prev" type="button" data-bs-target="#{target}" data-bs-slide="prev" aria-label="Previous {what}">{icon("chevron-left")}</button>\n'
            f'<button class="strip-arrow next" type="button" data-bs-target="#{target}" data-bs-slide="next" aria-label="Next {what}">{icon("chevron-right")}</button>')


def logos():
    li = '\n'.join(f'<div class="carousel-item{" active" if i == 0 else ""}"><img src="img/client-{k}.svg" width="{w}" height="60" alt="{n}" loading="lazy"></div>'
                   for i, (k, w, n) in enumerate(CLIENTS))
    return f'''
    <!-- Clients -->
    <section class="carousel strip client-strip block" id="our-client-thumb" data-bs-ends="wrap" data-bs-autoplay="false" aria-label="Our clients">
      <div class="carousel-inner" tabindex="0" role="group" aria-label="Client logos">
{ind(li, 8)}
      </div>
{ind(strip_arrows('our-client-thumb', 'clients'), 6)}
    </section>
'''


NEWS = [('index.html#Profile', 'We are hiring two coded welders for the night shift.', '2026-06-15', 'June 15, 2026'),
        ('tanks.html', 'Our largest tank so far, 100 m&sup3;, left for Portsilo.', '2026-04-21', 'April 21, 2026'),
        ('about.html', 'A second 16-tonne crane now runs in hall two.', '2026-02-09', 'February 9, 2026')]


def contact_list():
    return f'''<ul class="contact-list">
  <li>{icon('geo-alt-fill')} <address>{ADDRESS.replace('G51 0CK', 'G51&nbsp;0CK')}</address></li>
  <li>{icon('telephone-fill')} <div><a href="tel:{TEL}">{PHONE}</a><br>{HOURS}</div></li>
  <li>{icon('envelope')} <div><a href="mailto:{MAIL}">{MAIL.replace('@', '@<wbr>')}</a><br>We reply within 24 hours</div></li>
</ul>'''


def footer():
    news = '\n'.join(f'<li><a href="{h}">{t}</a> <time datetime="{d}">{ds}</time></li>' for h, t, d, ds in NEWS)
    serv = [('beam.html', 'Structural'), ('pipe.html', 'Pipe'), ('tanks.html#water-tanks', 'Water Tanks'), ('tanks.html#oil-tanks', 'Oil Tanks'),
            ('angle.html', 'Steel Angles'), ('beam.html#sections', 'Steel Beams'), ('stacks.html', 'Stacks'), ('duct.html', 'Ducting')]
    sl = '\n'.join(f'<li><a href="{h}">{t}</a></li>' for h, t in serv)
    soc = '\n'.join(f'<li><a href="{h}">{icon(i)} {t}</a></li>' for h, t, i in SOCIAL)
    return f'''
  <!-- Footer -->
  <footer class="site-footer block">
    <div class="footer-cols">
      <section>
        <h2>About Us</h2>
{ind(pic('footer-welder', 560, 240, 'Welder in a mask and thick gloves at work'), 8)}
        <p>Metallix has cut, welded and delivered steel from the same yard in Glasgow since 1987. Today 46 people work here.</p>
        <p><a class="more" href="about.html">Read More<span class="visually-hidden"> about Metallix</span></a></p>
      </section>
      <section>
        <h2>Latest News</h2>
        <ul class="footer-news">
{ind(news, 10)}
        </ul>
      </section>
      <section>
        <h2>Services</h2>
        <ul class="footer-links">
{ind(sl, 10)}
        </ul>
      </section>
      <section>
        <h2>Get in Touch</h2>
{ind(contact_list(), 8)}
      </section>
    </div>
    <div class="footer-bottom">
      <p>&copy; Metallix <span data-year>2026</span>. All Rights Reserved. | Design by: <a href="https://uicookies.com/">uiCookies</a></p>
      <ul>
{ind(soc, 8)}
      </ul>
    </div>
  </footer>

</div>

<a class="to-top" id="toTop" href="#top" aria-label="Back to top">{icon('chevron-up')}</a>
</body>
</html>
'''


def page(name, title, desc, body, trail=None, preload='', tail=True):
    html = head(name, title, desc, preload) + header(name)
    if trail:
        html += breadcrumb(trail)
    html += '\n  <main id="content" tabindex="-1">\n' + body.rstrip('\n') + '\n'
    if tail:
        html += logos()
    html += '  </main>\n' + footer()
    html = re.sub(r'\n{3,}', '\n\n', html)
    # Keep numbers and their units on one line, but only in visible text
    body_at = html.index('<body')
    visible = re.sub(r'(\d) (mm|m|kg|bar|tonne|minutes)\b(?![^<]*>)', r'\1&nbsp;\2', html[body_at:])
    visible = re.sub(r'\b(DN|PN|EN|ISO) (\d)(?![^<]*>)', r'\1&nbsp;\2', visible)
    html = html[:body_at] + visible
    (ROOT / name).write_text(html)
    return html


# ------------------------------------------------------------------ start page

LINE = 'viewBox="0 0 64 64" width="64" height="64" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"'
ICONS = {
    'tank': '<path d="M14 18h36a8 11 0 0 1 0 24H14a8 11 0 0 1 0-24z"/><path d="M22 18v24M42 18v24M27 18v-5h10v5M32 13V8M27 8h10M17 42l-4 14M47 42l4 14M10 56h44M16 49h32"/>',
    'plate': '<path d="M8 20 40 8l16 14-32 14z"/><path d="M8 20v8l16 16 32-14v-8M24 36v8"/><path d="m19 21 5-2M28 17l5-2M38 14l3 2M23 27l3 2M31 23l5-2M41 20l4-2M8 36l16 16 32-14"/>',
    'pipe': '<path d="M6 34h10v16H6zM48 34h10v16H48zM16 37h32M16 47h32M28 37v-8h8v8"/><circle cx="32" cy="18" r="11"/><path d="m32 18 5-5M24 18h1M39 18h1M32 10v1M11 38v0M11 46v0M53 38v0M53 46v0"/>',
    'rail': '<path d="M6 56h13V46h13V36h13V26h13v30z"/><path d="M12 46V28M25 36V18M38 26V8M51 26V8M8 31 38 8h18M12 37l26-20h13"/>',
}


def hero_slide(img, h, title, text, alt, active):
    lazy = not active
    return f'''<div class="carousel-item{' active' if active else ''}">
{ind(pic(img, 1920, 1010, alt, lazy=lazy, small=img + '-sm'), 2)}
  <div class="hero-box">
    <{h}>{title}</{h}>
    <p>{text}</p>
  </div>
</div>'''


def index():
    tiles = [('duct.html', 'tile-ducting', 'Ducting', 'Round and rectangular ducts from 100 to 1,250 mm, sealed and labelled run by run.'),
             ('stacks.html', 'tile-stacks', 'Stacks', 'Free-standing and guyed chimneys up to 30 m, with ladders and platforms.'),
             ('tanks.html', 'tile-tanks', 'Tanks', 'Stainless and carbon steel tanks up to 100 m&sup3;, filled and checked before they leave.'),
             ('beam.html', 'tile-structural', 'Structural', 'Frames, roofs and footbridges, cut, drilled and trial-fitted in our hall.')]
    th = '\n'.join(f'''<a class="tile" href="{h}">
{ind(pic(i, 1200, 560, ''), 2)}
  <span class="tile-text"><strong>{t}</strong> <span>{p}</span></span>
  <span class="tile-arrow">{icon('chevron-right')}</span>
</a>''' for h, i, t, p in tiles)
    strip = [('Quality', 'Every weld is looked at, and one in ten goes under ultrasound.'),
             ('Experience', 'Steel has left this yard every working week since 1987.'),
             ('Reliable', 'You get a delivery week with the price, and we keep to it.'),
             ('Traceable', 'Each plate carries its heat number through to the certificate.'),
             ('Direct', 'You talk to the person who runs your job, not to a call centre.'),
             ('Complete', 'Drawing, cutting, welding, painting and delivery in one place.')]
    sh = '\n'.join(f'<div class="carousel-item{" active" if n == 0 else ""}">\n  <h2>{t}</h2>\n  <p>{p}</p>\n</div>' for n, (t, p) in enumerate(strip))
    prod = [('tank', 'SS Tanks', 'Food and process tanks in 304 and 316 stainless.', 'tanks.html'),
            ('plate', 'Chequered Plates', 'Non-slip floor plates, 5 to 10 mm, cut to your plan.', 'single-service.html#chequered-plates'),
            ('pipe', 'Steel Pipes', 'Seamless and welded pipe, DN 15 to DN 600.', 'pipe.html'),
            ('rail', 'Handrail', 'Stair and platform rails, galvanised or painted.', 'single-service.html#handrail')]
    ph = '\n'.join(f'''<article class="product">
  <svg {LINE}>{ICONS[i]}</svg>
  <h2>{t}</h2>
  <p>{p}</p>
  <a class="btn-solid btn-dark" href="{h}">Read more<span class="visually-hidden"> about {t}</span></a>
</article>''' for i, t, p, h in prod)
    tabs = [('Profile', 'Profile', 'Great opportunities', 'We are Hiring', 'tab-hiring', 'Ladle on a crane hook in a dark hall lit by orange light',
             'We are looking for two coded welders for the night shift and an apprentice plater. You get your own bay, paid coding tests and every second Friday off. <a href="contact.html">Write to us</a> and tell us what you last built.'),
            ('magazine', 'Company Magazine', 'Our activities', 'Company Magazine', 'tab-magazine', 'Rolled-out construction drawing',
             'Twice a year we print a short magazine about the jobs that went through the hall, with drawings, photos and what we would do differently. Ask for a copy when you <a href="contact.html">write to us</a> and we post it to you.'),
            ('corporate-values', 'Corporate Values', 'Our market value', 'Corporate Values', 'tab-values', 'Rows of coloured hard hats on a wall',
             'Everybody goes home in one piece. Nobody ships a part they would not sign for. If we make a mistake we say so the same day, and we put it right at our own cost before we talk about reasons.'),
            ('mission', 'Company Mission/ Vision', 'Great opportunities', 'Company Mission/ Vision', 'tab-mission', 'Welder in goggles checking the seam of a large pipe',
             'We want steelwork made close to where it is used, by people who are trained and paid well. By 2030 every off-cut will go back to the mill, and one in five of us will have learned the trade here.')]
    tl = '\n'.join(f'<button class="nav-link{" active" if n == 0 else ""}" type="button" role="tab" id="tab-{k}" data-bs-toggle="tab" data-bs-target="#{k}" aria-controls="{k}" aria-selected="{"true" if n == 0 else "false"}">{t}</button>'
                   for n, (k, t, *_) in enumerate(tabs))
    tp = '\n'.join(f'''<div class="tab-pane{" active" if n == 0 else ""}" id="{k}" role="tabpanel" aria-labelledby="tab-{k}" tabindex="0" data-bs-hash>
  <p class="tab-kicker">{s}</p>
  <h2>{h}</h2>
{ind(pic(i, 900, 380, a), 2)}
  <p>{p}</p>
</div>''' for n, (k, t, s, h, i, a, p) in enumerate(tabs))
    slides = '\n'.join([
        hero_slide('hero-refinery', 'h1', 'We&rsquo;re Professional Competitive &amp; Competent', 'Tanks, stacks, ducting, pipe and structural steel, made in Glasgow and delivered ready to bolt together.', 'Refinery at night with lit towers and rising steam', True),
        hero_slide('hero-yard', 'h2', 'Drawn, Welded &amp;&nbsp;Delivered by One Team', 'One person runs your job from the first drawing to the lorry, and picks up the phone when you call.', 'Industrial plant at night', False)])
    body = f'''
    <!-- Slider -->
    <section class="carousel hero block" id="mainslider" data-bs-ends="loop" data-bs-autoplay="true" data-bs-interval="7000" aria-roledescription="carousel" aria-label="Introduction">
      <div class="carousel-inner" tabindex="0" role="group" aria-label="Slides">
{ind(slides, 8)}
      </div>
      <div class="hero-controls">
        <div class="carousel-indicators">
          <button class="active" type="button" data-bs-target="#mainslider" data-bs-slide-to="0" aria-label="Slide 1" aria-current="true"></button>
          <button type="button" data-bs-target="#mainslider" data-bs-slide-to="1" aria-label="Slide 2"></button>
        </div>
        <button class="carousel-control-play-pause" type="button" data-bs-target="#mainslider" aria-label="Pause the slider" data-bs-pause-label="Pause the slider" data-bs-play-label="Play the slider">
          <span class="carousel-icon-pause" aria-hidden="true"></span>
          <span class="carousel-icon-play" aria-hidden="true"></span>
        </button>
      </div>
    </section>

    <!-- Four main products -->
    <div class="tiles block">
{ind(th, 6)}
    </div>

    <!-- Why Metallix -->
    <section class="carousel strip about-section block" id="why" data-bs-ends="wrap" data-bs-autoplay="false" aria-label="Why Metallix">
      <div class="carousel-inner" tabindex="0" role="group" aria-label="Reasons">
{ind(sh, 8)}
      </div>
{ind(strip_arrows('why', 'reasons'), 6)}
    </section>

    <!-- Products -->
    <div class="products block">
{ind(ph, 6)}
    </div>

    <!-- Welcome and company tabs -->
    <div class="pair block">
      <section class="welcome">
{ind(pic('welder', 1200, 480, 'Welder in a mask with sparks flying from the torch'), 8)}
        <div class="welcome-text">
          <h2>Welcome to Metallix</h2>
          <p>We are a steel fabricator with two halls beside the Clyde. Builders, breweries and power plants send us drawings; we send back tanks, ducts and frames that fit the first time. Small jobs are welcome too.</p>
          <a class="btn-solid btn-slate" href="about.html">Read more<span class="visually-hidden"> about Metallix</span></a>
        </div>
      </section>
      <section class="company" aria-label="The company">
        <div class="company-tabs" role="tablist" aria-label="The company" aria-orientation="vertical">
{ind(tl, 10)}
        </div>
        <div class="tab-content">
{ind(tp, 10)}
        </div>
      </section>
    </div>
'''
    page('index.html', 'Metallix | Steel Tanks, Stacks, Ducting and Structural Work',
         'Metallix is a steel fabricator in Glasgow. We make tanks, stacks, ducting, pipe and structural frames and deliver them ready to bolt together.',
         body + cta(), preload='  <link rel="preload" as="image" type="image/avif" href="img/hero-refinery.avif" media="(min-width: 768px)">\n')


# ------------------------------------------------------------------ about

SIGNATURE = '<svg class="signature" viewBox="0 0 240 60" width="240" height="60" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" role="img" aria-label="Signature of Eric Blodan"><path d="M8 40c30-4 66-15 86-29 5-4 1-7-6-5C64 13 44 31 52 38c7 6 27-6 33-14-7 8-12 20-4 21 9 1 15-14 20-19-3 7-6 15 0 15 7 0 10-11 16-12 4 0-2 11 5 12 9 1 25-34 21-37-5-2-15 27-13 34 2 6 13-2 14-8 1-4-5-5-7-1-3 7 10 9 16 6 7-3 7-10 3-10-5 0-8 10-2 11 9 1 20-34 17-34s-10 32-4 34c5 1 9-12 14-12s-1 10 4 10 7-9 11-9 1 9 7 9 14-4 27-6"/><path d="M4 47c62-9 134-9 210-3"/></svg>'


def about():
    board = [('director-1', 'Ingrid Solberg', 'Finance'), ('director-2', 'Karim Haddad', 'Production'),
             ('director-3', 'Marcus Adeyemi', 'Quality'), ('director-4', 'Luca Ferrante', 'Marketing')]
    bh = '\n'.join(f'<li>\n{ind(pic(i, 600, 660, n), 2)}\n  <h3>{n}</h3>\n  <p>Director {r}, Metallix</p>\n</li>' for i, n, r in board)
    body = f'''
    <div class="sheet block">
      <!-- Company -->
      <section class="company-intro">
        <div>
          <h1>Company</h1>
          <h2 class="sub-head">About Metallix</h2>
          <p>Metallix began in 1987 with one welding bay and a borrowed crane. The first order was a set of water tanks for a dairy, and one of them is still in use. Today 46 people work in two halls on Marmora Road, under two 16-tonne cranes.</p>
          <p>We draw, cut, roll, weld, blast and paint in one place. That keeps the work in one pair of hands and makes it easy to say when it will be ready. We work to EN 1090-2 up to execution class 3, and our welding is run to EN ISO 3834-2. Every order leaves with material certificates, weld records and a drawing of what was built.</p>
        </div>
        <div class="collage">
{ind(pic('about-worker', 620, 780, 'Steel erector in a yellow helmet working on a white beam', lazy=False), 10)}
{ind(pic('about-pipes', 640, 384, 'Stacked steel pipes seen from the end', lazy=False), 10)}
{ind(pic('about-structure', 640, 384, 'Curved steel lattice seen from below', lazy=False), 10)}
        </div>
      </section>

      <!-- Message from the chairman -->
      <section class="chairman">
{ind(pic('chairman', 1200, 790, 'Eric Blodan in a grey jacket, looking to one side'), 8)}
        <div>
          <h2>Message from Chairman</h2>
          <p>My father used to say that steel remembers who was in a hurry. We have turned down work because the date was wrong, and I have never regretted it. What we promise, we have already checked with the people on the floor.</p>
          <p>If you visit, come in through the hall, not the office. You will see your job standing there with your name chalked on it, and you can ask the person welding it anything you like.</p>
          <p>Thank You</p>
          {SIGNATURE}
          <h3>Eric Blodan</h3>
          <p class="role">Chairman, Metallix</p>
        </div>
      </section>

      <!-- Board of directors -->
      <section class="board" id="board">
        <h2>Board of Directors</h2>
        <ul>
{ind(bh, 10)}
        </ul>
      </section>
    </div>
'''
    page('about.html', 'About Us | Metallix',
         'Metallix has made steelwork in Glasgow since 1987. Meet the chairman and the board, and read how 46 people work in two halls.',
         body + cta(), [('index.html', 'Home'), (None, 'About Us')])


# ------------------------------------------------------------------ services

def service():
    cards = [('angle.html', 'card-angles', 'Steel Angles', 'Lattice steel tower seen from below', 'Equal and unequal angles, cut, holed and welded into frames and brackets.'),
             ('beam.html', 'card-beams', 'Steel Beam', 'Heavy riveted steel beams meeting at a joint', 'Beams and columns up to 18 m, drilled and marked for your erector.'),
             ('single-service.html', 'card-moulding', 'Moulding', 'Foundry worker in front of glowing metal', 'Brackets, bosses and bearing plates cast to your pattern or ours.'),
             ('duct.html', 'card-ducting', 'Ducting', 'Spiral-wound round ducts side by side', 'Spiral and rectangular ducts with bends, dampers and hangers.'),
             ('pipe.html', 'card-pipes', 'Pipes', 'Stack of steel pipes seen from the end', 'Pipe spools with flanges, pressure-tested and capped for transport.'),
             ('tanks.html', 'card-tanks', 'Tanks', 'Tall storage tanks with ladders and railings', 'Water, oil and process tanks, upright or lying, with all fittings.')]
    ch = '\n'.join(f'''<article>
{ind(pic(i, 780, 470, a, lazy=n > 2), 2)}
  <h2>{t}</h2>
  <p>{p}</p>
  <a class="btn-solid btn-slate" href="{h}">Read more<span class="visually-hidden"> about {t}</span></a>
</article>''' for n, (h, i, t, a, p) in enumerate(cards))
    more = [('duct.html', 'Ducting'), ('beam.html', 'Structural'), ('duct.html#dampers', 'Dampers'), ('stacks.html#ladders', 'Ladders'), ('single-service.html#chequered-plates', 'Floor plates'),
            ('single-service.html', 'Moulding'), ('tanks.html', 'Tanks'), ('single-service.html#handrail', 'Handrail'), ('pipe.html#testing', 'Pressure tests'), ('pipe.html#flanges', 'Flanges'),
            ('single-service.html#fittings', 'Fittings'), ('stacks.html', 'Stacks'), ('single-service.html#blasting', 'Blasting'), ('single-service.html#blasting', 'Painting'), ('beam.html#site', 'Site welding')]
    mh = '\n'.join(f'<li><a href="{h}">{t}</a></li>' for h, t in more)
    body = f'''
    <div class="sheet block">
      <!-- Services -->
      <header class="sheet-head">
        <h1>Services</h1>
        <p class="sub-head">We Provide all kind of Steel Manufacture &amp; Steel Engineering Services</p>
      </header>
      <div class="cards">
{ind(ch, 8)}
      </div>

      <!-- More services -->
      <section class="more-services">
{ind(pic('two-on-site', 760, 760, 'Two people in white helmets checking a floor on site'), 8)}
        <div>
          <h2>We Serve More Services <span>Your Fabrication Need</span></h2>
          <p>Most jobs need more than one of these. We quote them together, on one sheet, with one delivery week for the lot.</p>
          <ul>
{ind(mh, 12)}
          </ul>
        </div>
      </section>
    </div>
'''
    page('service.html', 'Services | Metallix',
         'Steel angles, beams, moulding, ducting, pipes and tanks from Metallix in Glasgow, with fittings, blasting, painting and site welding.',
         body, [('index.html', 'Home'), (None, 'Services')])


# Each product page: h1, photo, two paragraphs, five short sections (id, heading, text)
PRODUCTS = {
    'tanks.html': dict(
        name='Tanks', img='page-tanks', alt='Tall steel storage tanks with ladders and railings against the sky',
        desc='Water, oil and process tanks up to 100 m³ in carbon or stainless steel, filled and checked for 24 hours before they leave our hall.',
        paras=['We build upright and lying tanks up to 4 m across and 100 m&sup3;, the largest size that still travels by road in one piece. Shells are rolled in our own hall, welded from both sides and fitted with the nozzles, manholes, ladders and lifting lugs on your drawing.',
               'Before a tank leaves, we fill it with water, leave it standing for 24 hours and look at every seam. You are welcome to watch. A typical 20 m&sup3; water tank takes five weeks from approved drawing to delivery; stainless takes about two weeks longer.'],
        secs=[('water-tanks', 'Water Tanks', 'For drinking water, sprinklers and process water. The inside is lined or made in stainless, with rounded corners so it can be drained and cleaned completely.'),
              ('oil-tanks', 'Oil Tanks', 'Single or double-skinned, with a leak sensor in the gap, a bund if you need one, and vents sized for the pump that fills it.'),
              ('steel', 'Pure Steel', 'Carbon steel S275 and S355, or stainless 304 and 316. Every plate comes with a 3.1 certificate, and its heat number stays readable on the finished tank.'),
              ('corrosion', 'Corrosion Protected', 'Blasted to bare metal and coated in three layers outside. We measure the thickness and write it in the record you receive.'),
              ('storm', 'Heat and Storm Protected', 'Insulated and clad where the contents must stay warm. Anchors are worked out for the wind at your address, with the tank empty, because that is when it would move.')]),
    'stacks.html': dict(
        name='Stacks', img='page-stacks', alt='Four polished steel chimneys on a flat roof',
        desc='Free-standing, guyed and roof-mounted steel chimneys up to 30 m, single or double-walled, with ladders and platforms from Metallix.',
        paras=['We make steel chimneys for boilers, generators and process plants: free-standing up to 30 m, guyed or fixed to a wall. Tall stacks come in flanged sections that a normal lorry can carry and a mobile crane can lift in a morning.',
               'Tell us the boiler, the fuel and the height your permit asks for. We work out the diameter, the wall thickness and the foundation loads, and send you a drawing your builder can pour concrete from.'],
        secs=[('performance', 'Hi-Performance', 'The right diameter keeps the draught steady and the plume clear of the roof. We check both for full load and for the lowest load your boiler runs at.'),
              ('steel', 'Pure Steel', 'Carbon steel shells with a stainless liner, or stainless throughout for wet flue gas. The liner can be drawn out and replaced without taking the stack down.'),
              ('ladders', 'Ladders and Platforms', 'Caged ladders, rest platforms and sampling ports are welded on in the hall, where it is dry and flat, so little is left to do at height.'),
              ('heat', 'Heat Protected', 'Mineral wool between liner and shell keeps the outside below 60 &deg;C where people can reach it, and keeps acid from forming inside.'),
              ('storm', 'Storm Protected', 'Stacks sway. We calculate for wind and for the slow swinging that comes with it, and add spiral strakes near the top where the numbers call for them.')]),
    'duct.html': dict(
        name='Ducting', img='page-ducting', alt='Rows of round metal ducts under the roof of a large hall',
        desc='Round spiral ducts from 100 to 1,250 mm and rectangular ducts to size, with bends, dampers and hangers, sealed and labelled run by run.',
        paras=['We roll round spiral duct from 100 to 1,250 mm and fold rectangular duct to any size you need. Bends, branches, reducers and dampers are made in the same hall, so the parts of one run fit each other and not just the catalogue.',
               'Every piece is labelled with its run and position. Your fitters open the pallet, read the drawing and start at number one. Straight runs in standard sizes are usually ready in ten working days.'],
        secs=[('performance', 'Hi-Performance', 'Smooth inside seams and wide bends mean less pressure lost and a smaller fan. We test for leakage to class C on request.'),
              ('steel', 'Pure Steel', 'Galvanised steel as standard, stainless 304 or 316 for kitchens, laboratories and swimming pools, black steel for hot smoke.'),
              ('mould', 'Antifungal Protected', 'No insulation on the inside where damp and dust could settle. Access doors sit wherever a brush needs to get in.'),
              ('dampers', 'Dampers and Heat', 'Volume dampers, fire dampers and heat-resistant seals are fitted and tried in the hall, and marked open and shut on the outside.'),
              ('hangers', 'Hangers and Supports', 'Rods, rails and brackets come with the duct, worked out for its weight and for the roof you want to hang it from.')]),
    'pipe.html': dict(
        name='Pipes', img='page-pipe', alt='Stacked steel pipes seen from the end',
        desc='Seamless and welded steel pipe from DN 15 to DN 600, as cut lengths or ready-made spools with flanges, pressure-tested before delivery.',
        paras=['We supply seamless and welded pipe from DN 15 to DN 600, as cut lengths or as finished spools with flanges, elbows and branches welded on. Spools save your fitters most of the welding on site, where it is slowest.',
               'Send us the isometric drawings. We split them into spools that fit on a lorry, mark each one with its line number and deliver them in the order you want to put them up.'],
        secs=[('performance', 'Hi-Performance', 'Pipe classes from low-pressure water to 40 bar steam. If your specification names a grade we do not hold, we say how long it takes before you order.'),
              ('steel', 'Pure Steel', 'Carbon steel P235 and P265, or stainless 304L and 316L, each length with its 3.1 certificate and colour mark.'),
              ('flanges', 'Flanges and Fittings', 'Weld-neck, slip-on and blind flanges from PN 6 to PN 40. Faces are covered with plastic caps until the day you bolt them up.'),
              ('testing', 'Pressure Tested', 'Finished spools are tested with water at one and a half times the working pressure. You receive the chart with the time, pressure and name of the tester.'),
              ('corrosion', 'Corrosion Protected', 'Primed, painted or hot-dip galvanised after welding. Stainless spools are pickled so that the seams last as long as the pipe.')]),
    'angle.html': dict(
        name='Steel Angle', img='page-angles', alt='Lattice tower built from riveted steel angles',
        desc='Equal and unequal steel angles from 25 x 25 x 3 to 200 x 200 x 20 mm, cut, holed and welded into frames, brackets and lattice girders.',
        paras=['We keep equal angles from 25 &times; 25 &times; 3 to 200 &times; 200 &times; 20 mm in stock, and unequal angles in the common sizes. Take them as full 6 m bars, or cut, mitred and punched to your list.',
               'Most of our angle leaves as something finished: brackets, frames, shelf supports, lintels and lattice girders. A list with lengths and hole positions is enough; we draw the rest and send it back for you to check.'],
        secs=[('performance', 'Hi-Performance', 'Our punching line works to half a millimetre, so parts from different days still bolt together.'),
              ('steel', 'Pure Steel', 'S275 as standard and S355 where the load calls for it. The grade is stamped at the end of each bar and stays there after cutting.'),
              ('corrosion', 'Corrosion Protected', 'Hot-dip galvanised for outdoors, primed or powder-coated for indoors. We drill drain holes before the zinc bath, not after.'),
              ('heat', 'Sun Heat Protected', 'Long outdoor frames get slotted holes so the steel can grow and shrink with the seasons without bending its neighbours.'),
              ('storm', 'Storm Protected', 'For masts, signs and lattice towers we calculate wind and ice load and give you the figures for the foundation.')]),
    'beam.html': dict(
        name='Steel Beam', img='page-beams', alt='Steel erector in orange overalls standing between white beams',
        desc='Steel beams and columns up to 18 m, cut, drilled, trial-fitted and marked for the erector. Structural frames, roofs and footbridges.',
        paras=['We make beams, columns and complete frames in lengths up to 18 m: factory roofs, mezzanine floors, pipe bridges and footbridges. Cutting and drilling run straight from the drawing file, so the holes are where the engineer put them.',
               'Difficult joints are bolted together once in our hall before painting. Every piece carries a number that matches the erection drawing, and lorries are loaded so that the first beam you need is the first one off.'],
        secs=[('sections', 'Sections and Sizes', 'Universal beams and columns from 127 to 914 mm deep, channels, hollow sections and plate girders welded to your drawing.'),
              ('steel', 'Pure Steel', 'S275 and S355 from European mills. The certificate for each beam is filed under its number, so you can find it again in twenty years.'),
              ('fire', 'Fire Protected', 'Intumescent paint for 30 or 60 minutes, put on in the hall and measured, with touch-up paint sent along for the bolts.'),
              ('storm', 'Disaster Protected', 'Bracing and base plates follow your engineer&rsquo;s calculation. If you do not have an engineer, we work with two who know our steel.'),
              ('site', 'Site Welding', 'Two of our welders travel. They take care of joints that cannot be bolted and leave you the same weld records as in the hall.')]),
    'single-service.html': dict(
        name='Moulding &amp; Metalwork', img='page-moulding', alt='Glowing metal poured from a ladle into long moulds',
        desc='Cast brackets and bearing plates, chequered floor plates, handrails, fittings, blasting and painting from the Metallix hall in Glasgow.',
        paras=['Not everything is a tank or a beam. This page collects the smaller work that makes a job complete: castings, floor plates, rails, fittings and the paint that goes on last.',
               'You can order any of it alone. If it belongs to a larger job we make it at the same time, check that it fits and send it on the same lorry.'],
        secs=[('moulding', 'Moulding', 'Brackets, bosses and bearing plates up to 250 kg, cast in sand from your pattern or one we make for you, then machined where they have to be flat.'),
              ('chequered-plates', 'Chequered Plates', 'Non-slip plates from 5 to 10 mm for floors, stairs and pits, cut to your plan with holes and lifting eyes. Edges are ground so they do not catch a boot.'),
              ('handrail', 'Handrail', 'Tube and flat-bar rails for stairs, platforms and roofs, 1,100 mm high unless your rules say otherwise. They come in lengths two people can carry.'),
              ('fittings', 'Fittings', 'Base plates, cleats, clips, pipe shoes and all the other small parts that are missing on a Friday. Most are cut and ready the next working day.'),
              ('blasting', 'Blasting and Painting', 'Our blast room takes pieces up to 12 m. We blast, prime and paint in one go, in any RAL colour, and measure the thickness when it is dry.')]),
}


def product(name, d):
    side = '\n'.join(f'<li><a href="{h}"{" aria-current=" + chr(34) + "page" + chr(34) if h == name else ""}>{t}</a></li>' for h, t in SERVICES)
    secs = '\n'.join(f'<section id="{i}">\n  <h2>{h}</h2>\n  <p>{t}</p>\n</section>' for i, h, t in d['secs'])
    body = f'''
    <div class="sheet with-side block">
      <!-- List of services -->
      <nav class="side-nav" aria-labelledby="side-title">
        <h2 id="side-title">Services</h2>
        <ul>
{ind(side, 10)}
        </ul>
      </nav>

      <!-- {unescape(d['name'])} -->
      <article class="service-text">
        <h1>{d['name']}</h1>
{ind(pic(d['img'], 1200, 500, d['alt'], lazy=False), 8)}
        <p>{d['paras'][0]}</p>
        <p>{d['paras'][1]}</p>
{ind(secs, 8)}
      </article>
    </div>
'''
    n = unescape(d['name'])
    page(name, f"{d['name']} | Metallix", d['desc'], body,
         [('index.html', 'Home'), ('service.html', 'Services'), (None, d['name'])])


# ------------------------------------------------------------------ contact, 404

def contact():
    def field(i, label, typ, ac, err, req=True, extra=''):
        r = ' required' if req else ''
        note = '' if req else ' <span class="optional">(optional)</span>'
        d = f' aria-describedby="{i}-error"' if err else ''
        e = f'\n  <p class="invalid-feedback" id="{i}-error">{err}</p>' if err else ''
        c = f' autocomplete="{ac}"' if ac else ''
        ctl = (f'<textarea class="form-control" id="{i}" name="{i}" rows="5"{r}{d}></textarea>' if typ == 'textarea'
               else f'<input class="form-control" id="{i}" name="{i}" type="{typ}"{c}{r}{d}{extra}>')
        return f'<div class="field">\n  <label class="form-label" for="{i}">{label}{note}</label>\n  {ctl}{e}\n</div>'
    body = f'''
    <div class="sheet block">
      <!-- Contact -->
      <header class="contact-head">
        <h1>Contact Us</h1>
        <p>Tell us what you need made, roughly how big it is and when you need it. A photo of a sketch is a good start. You get a price and a delivery week within two working days.</p>
      </header>
      <div class="contact-cols">
        <section>
          <h2>Drop us a Line</h2>
          <form class="contact-form" data-bs-validate novalidate data-demo-form="Demo: nothing was sent. Connect the form to your server to receive messages.">
{ind(field('full-name', 'Name', 'text', 'name', 'Please tell us your name.'), 12)}
{ind(field('email', 'Email Address', 'email', 'email', 'Please enter an address like name@example.com.'), 12)}
{ind(field('phone', 'Phone', 'tel', 'tel', '', req=False), 12)}
{ind(field('subject', 'Subject', 'text', '', '', req=False), 12)}
{ind(field('message', 'Message', 'textarea', '', 'Please write a few words about the job.'), 12)}
            <button class="btn-solid theme-primary btn-lg" type="submit">Submit</button>
            <p class="form-note" role="status" data-form-note></p>
          </form>
        </section>
        <section>
          <h2>Contact Address</h2>
{ind(contact_list(), 10)}
        </section>
      </div>

      <!-- Map -->
      <div class="map" id="mapCanvas">
        <img src="img/map.svg" width="1180" height="340" alt="Street plan with the Metallix yard on Marmora Road, just south of the river" loading="lazy">
        <a href="https://www.google.com/maps/search/?api=1&amp;query=Govan+Glasgow">{icon('geo-alt-fill')} View location on Google Maps</a>
      </div>
    </div>
'''
    page('contact.html', 'Contact Us | Metallix',
         f'Send Metallix a drawing or a sketch, call {PHONE} or visit the yard at 89 Marmora Road, Glasgow. Price within two working days.',
         body, [('index.html', 'Home'), (None, 'Contact Us')])


def notfound():
    li = '\n'.join(f'<li><a href="{h}">{t}</a></li>' for h, t in SERVICES)
    body = f'''
    <div class="sheet block not-found">
      <!-- Page not found -->
      <h1>Page not found</h1>
      <p>This address does not lead anywhere on our site. Go back to the <a href="index.html">start page</a>, or pick one of our services:</p>
      <ul>
{ind(li, 8)}
      </ul>
    </div>
'''
    page('404.html', 'Page not found | Metallix',
         'This address does not lead to a page. Go back to the Metallix start page or choose one of our steel fabrication services.',
         body, [('index.html', 'Home'), (None, 'Page not found')])


# ------------------------------------------------------------------ search data

def plain(s):
    return unescape(re.sub('<[^>]+>', '', s))


def search_index():
    rows = [('Home', 'index.html', 'Start page of Metallix'),
            ('We are Hiring', 'index.html#Profile', 'Jobs for coded welders and an apprentice plater. Careers, vacancies, work'),
            ('Company Magazine', 'index.html#magazine', 'Printed twice a year with jobs, drawings and photos'),
            ('Corporate Values', 'index.html#corporate-values', 'How we work: safety, honesty and putting mistakes right'),
            ('Company Mission/ Vision', 'index.html#mission', 'Steelwork made close to where it is used, training, recycling'),
            ('About Us', 'about.html', 'Company history since 1987, two halls, EN 1090-2, EN ISO 3834-2 certificates'),
            ('Board of Directors', 'about.html#board', 'Eric Blodan, Ingrid Solberg, Karim Haddad, Marcus Adeyemi, Luca Ferrante'),
            ('Services', 'service.html', 'All steel manufacture and engineering services'),
            ('Contact Us', 'contact.html', f'Address, phone {PHONE}, email, opening hours, quote, price, map')]
    for f, d in PRODUCTS.items():
        rows.append((plain(d['name']), f, plain(d['desc'])))
        for i, h, t in d['secs']:
            rows.append((f"{plain(d['name'])}: {plain(h)}", f'{f}#{i}', plain(t)))
    js = ('/*!\n * Metallix: what the search field knows.\n'
          ' * One line for each page or section: title, address, words to search and show.\n */\n\nexport default [\n')
    js += ',\n'.join('  ' + json.dumps({'title': t, 'url': u, 'text': x}, ensure_ascii=False) for t, u, x in rows)
    (ROOT / 'assets/js/search-index.js').write_text(js + '\n]\n')


index(); about(); service(); contact(); notfound()
for n, d in PRODUCTS.items():
    product(n, d)
search_index()
print('written')
