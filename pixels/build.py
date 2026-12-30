#!/usr/bin/env python3
"""Writes the pages of Pixels. Head, menu, title area, client quotes and footer stand
here once. Run: python3 build.py. The HTML files stand on their own."""
import pathlib, textwrap
HERE = pathlib.Path(__file__).parent

ICONS = {
    'x': '<path d="M218.12,209.56l-61-95.8,59.72-65.69a12,12,0,0,0-17.76-16.14L143.81,92.77,106.12,33.56A12,12,0,0,0,96,28H48A12,12,0,0,0,37.88,46.44l61,95.8L39.12,207.93a12,12,0,1,0,17.76,16.14l55.31-60.84,37.69,59.21A12,12,0,0,0,160,228h48a12,12,0,0,0,10.12-18.44ZM166.59,204,69.86,52H89.41l96.73,152Z"/>',
    'facebook': '<path d="M232,128a104.16,104.16,0,0,1-91.55,103.26,4,4,0,0,1-4.45-4V152h24a8,8,0,0,0,8-8.53,8.17,8.17,0,0,0-8.25-7.47H136V112a16,16,0,0,1,16-16h16a8,8,0,0,0,8-8.53A8.17,8.17,0,0,0,167.73,80H152a32,32,0,0,0-32,32v24H96a8,8,0,0,0-8,8.53A8.17,8.17,0,0,0,96.27,152H120v75.28a4,4,0,0,1-4.44,4A104.15,104.15,0,0,1,24.07,124.09c2-54,45.74-97.9,99.78-100A104.12,104.12,0,0,1,232,128Z"/>',
    'dribbble': '<path d="M93.27,36.86a4,4,0,0,1,.82-7.19,103.94,103.94,0,0,1,88.66,9.95,4,4,0,0,1,1,5.87,153.32,153.32,0,0,1-41.89,37A169.43,169.43,0,0,0,93.27,36.86ZM127.58,90a153,153,0,0,0-56-46.91,3.94,3.94,0,0,0-4,.33,104.41,104.41,0,0,0-38.34,52,4,4,0,0,0,3,5.16A152.34,152.34,0,0,0,64,104,151,151,0,0,0,127.58,90Zm103.8,26.69A103.81,103.81,0,0,0,202.19,55.2a4,4,0,0,0-6,.34,169.15,169.15,0,0,1-45.69,40.4,167.73,167.73,0,0,1,13.55,29.9A167.64,167.64,0,0,1,208,120,169.35,169.35,0,0,1,227,121.07,4,4,0,0,0,231.38,116.72Zm-62.91,24.5a167.7,167.7,0,0,1,4.45,38.47,168,168,0,0,1-4.11,36.85A4,4,0,0,0,174.5,221a104.25,104.25,0,0,0,56.57-79.25,4,4,0,0,0-3.49-4.49,152.44,152.44,0,0,0-59.11,4Zm-19.64-10.45a151.76,151.76,0,0,0-12.39-27.21A167,167,0,0,1,64,120a168.4,168.4,0,0,1-34.88-3.65,4,4,0,0,0-4.81,3.56q-.31,4-.32,8.09a103.72,103.72,0,0,0,33,75.91,4,4,0,0,0,6.15-.92A169,169,0,0,1,148.83,130.77ZM75.69,213.25a4,4,0,0,0,1.52,5.48,103.88,103.88,0,0,0,68.85,11.69,3.93,3.93,0,0,0,3.06-2.65,152.6,152.6,0,0,0,7.8-48.08,151.3,151.3,0,0,0-3.74-33.46A152.94,152.94,0,0,0,75.69,213.25Z"/>',
    'instagram': '<path d="M176,24H80A56.06,56.06,0,0,0,24,80v96a56.06,56.06,0,0,0,56,56h96a56.06,56.06,0,0,0,56-56V80A56.06,56.06,0,0,0,176,24ZM128,176a48,48,0,1,1,48-48A48.05,48.05,0,0,1,128,176Zm60-96a12,12,0,1,1,12-12A12,12,0,0,1,188,80Zm-28,48a32,32,0,1,1-32-32A32,32,0,0,1,160,128Z"/>',
    'pin': '<path d="M128,16a88.1,88.1,0,0,0-88,88c0,75.3,80,132.17,83.41,134.55a8,8,0,0,0,9.18,0C136,236.17,216,179.3,216,104A88.1,88.1,0,0,0,128,16Zm0,56a32,32,0,1,1-32,32A32,32,0,0,1,128,72Z"/>',
    'mail': '<path d="M224,48H32a8,8,0,0,0-8,8V192a16,16,0,0,0,16,16H216a16,16,0,0,0,16-16V56A8,8,0,0,0,224,48Zm-8,144H40V74.19l82.59,75.71a8,8,0,0,0,10.82,0L216,74.19V192Z"/>',
    'phone': '<path d="M231.88,175.08A56.26,56.26,0,0,1,176,224C96.6,224,32,159.4,32,80A56.26,56.26,0,0,1,80.92,24.12a16,16,0,0,1,16.62,9.52l21.12,47.15,0,.12A16,16,0,0,1,117.39,96c-.18.27-.37.52-.57.77L96,121.45c7.49,15.22,23.41,31,38.83,38.51l24.34-20.71a8.12,8.12,0,0,1,.75-.56,16,16,0,0,1,15.17-1.4l.13.06,47.11,21.11A16,16,0,0,1,231.88,175.08Z"/>',
    'heart': '<path d="M240,102c0,70-103.79,126.66-108.21,129a8,8,0,0,1-7.58,0C119.79,228.66,16,172,16,102A62.07,62.07,0,0,1,78,40c20.65,0,38.73,8.88,50,23.89C139.27,48.88,157.35,40,178,40A62.07,62.07,0,0,1,240,102Z"/>',
    'left': '<path d="M168.49,199.51a12,12,0,0,1-17,17l-80-80a12,12,0,0,1,0-17l80-80a12,12,0,0,1,17,17L97,128Z"/>',
    'right': '<path d="M184.49,136.49l-80,80a12,12,0,0,1-17-17L159,128,87.51,56.49a12,12,0,1,1,17-17l80,80A12,12,0,0,1,184.49,136.49Z"/>',
    'up': '<path d="M216.49,168.49a12,12,0,0,1-17,0L128,97,56.49,168.49a12,12,0,0,1-17-17l80-80a12,12,0,0,1,17,0l80,80A12,12,0,0,1,216.49,168.49Z"/>',
    'down': '<path d="M216.49,104.49l-80,80a12,12,0,0,1-17,0l-80-80a12,12,0,0,1,17-17L128,159l71.51-71.52a12,12,0,0,1,17,17Z"/>',
    'check': '<path d="M232.49,80.49l-128,128a12,12,0,0,1-17,0l-56-56a12,12,0,1,1,17-17L96,183,215.51,63.51a12,12,0,0,1,17,17Z"/>',
}

def icon(name, cls=''):
    return f'<svg class="icon{" " + cls if cls else ""}" viewBox="0 0 256 256" fill="currentColor" aria-hidden="true">{ICONS[name]}</svg>'

def ind(text, n):
    return textwrap.indent(textwrap.dedent(text).strip('\n'), ' ' * n)

FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%23f4bd00'/%3E%3Cpath d='M8 7h8.5a6 6 0 0 1 0 12.500H12.500V25H8zm4.500 4.200v4.200h3.500a2.100 2.100 0 0 0 0-4.200z' fill='%23161c2e'/%3E%3Ccircle cx='22.500' cy='23.200' r='2.300' fill='%23161c2e'/%3E%3C/svg%3E"

# ---------------------------------------------------------------- facts

NAV = [('index.html', 'Home'), ('about.html', 'About'), ('portfolio.html', 'Portfolio'), ('contact.html', 'Contact')]
ADDRESS, MAIL, PHONE, TEL = '198 West 21st Street, Suite 721, New York, NY 10011', 'hello@example.com', '+1 212 555 0147', '+12125550147'
SOCIAL = [('x', 'X', 'https://x.com/'), ('facebook', 'Facebook', 'https://www.facebook.com/'), ('dribbble', 'Dribbble', 'https://dribbble.com/'), ('instagram', 'Instagram', 'https://www.instagram.com/')]

SERVICES = [
    ('interface-design', 'Interface Design', 'Screens for phones, watches and the web, with one clear thing to do on each of them.'),
    ('user-experience', 'User Experience', 'We watch five people use the first version, note where they stop, and repair that first.'),
    ('development', 'Development', 'Websites, shops and apps in plain, tested code that your own team can take over.'),
    ('product-strategy', 'Product Strategy', 'What to build first, what can wait and what it will cost, on two pages you can argue with.'),
]
ALL_SERVICES = ['Usability tests', 'Clickable prototypes', 'Design systems', 'Web shops', 'Apps for phone and watch', 'Icons and illustration', 'Posters and web banners', 'Care after launch']

TEAM = [
    ('p-marcus', 'Marcus Bell', 'Product strategy', 'Asks what the thing is for until everybody agrees. Also takes most of our photos, usually on film.', 'Portrait of Marcus Bell with a blue beret and glasses'),
    ('p-daniel', 'Daniel Ortega', 'Development', 'Writes the code and looks after it once it is live. Removes more lines than most people add.', 'Portrait of Daniel Ortega with dark curls and black glasses'),
    ('p-ines', 'Ines Carvalho', 'Interface design', 'Draws the screens, the icons and the letters. Sketches on paper first and throws most of it away.', 'Portrait of Ines Carvalho with an orange knitted hat and glasses'),
    ('p-julia', 'Julia Novak', 'User experience', 'Sits beside people while they use our work and says nothing. The notes decide what we change next.', 'Portrait of Julia Novak in a denim jacket under a grey sky'),
]

QUOTES = [
    ('c-theo', 'Theo Lindgren', 'Founder, Halfway', 'They asked us to take out four of our five features. We argued for a week and then did it. Now runners tell us that the app does one thing and does it right.', 'Portrait of Theo Lindgren with round glasses and a pale denim jacket'),
    ('c-clara', 'Clara Whitmore', 'Owner, Plume Lane Cosmetics', 'Our shades sell out, and the old shop kept apologising for it. Now people wait for the next batch and even tell us which colour to make.', 'Portrait of Clara Whitmore beside white flowers'),
    ('c-hanna', 'Hanna Reed', 'Manager, Ferris Art Supply', 'I expected a slogan. I got a photo of two pencils, and customers who came in and asked for exactly those two pencils.', 'Portrait of Hanna Reed with a black hat and a grey scarf'),
]

WATCH = ('Halfway is a running app that tells you one thing: when to turn round. You say how long you have, start running, and the watch counts down to the point where the way home takes the rest.',
         'We designed it for wet fingers and moving arms. One number, one ring and one tap on the wrist, so nobody has to stop to read it.')
WORKS = [
    dict(id='watch-application', kind='Mobile Application', name='Watch Application', text=WATCH, photo=('watch', 1440, 1200, 'Wrist with a black smartwatch that says “12 minutes, then turn round”', '53% 50%'),
         more=['The first version had pace, pulse and a map. We asked twelve runners to try it in a park and stood beside the path. Nearly all of them looked for one number and lowered the arm again, so we took out the rest.',
               'The turning point follows the runner: slow down, and the watch calls you back earlier. Halfway now has two screens, one to set the time and one to run with.'],
         facts=[('Client', 'Halfway'), ('Our part', 'Interface design, usability tests, development'), ('Time', 'Eleven weeks')]),
    dict(id='web-ecommerce-shop', kind='Web Application', name='Web eCommerce Shop', photo=('lips', 1400, 1388, 'Pink lips behind a hole torn into pink paper', '50% 50%'),
         text=('Plume Lane makes lipstick in batches of three hundred. When a batch is gone, the shade is gone, and the old shop had no way to say so.',
               'The new shop shows what is left of every shade and lets people ask for the next batch. The torn paper comes from the boxes, which customers open in just the same way.'),
         more=['We photographed every shade on lips instead of on a white card, with one picture to a screen and the price below it. The basket is one page, and it remembers what you left in it.',
               'Shades that are sold out stay in the shop with a waiting list. The length of that list now decides which colour is mixed next.'],
         facts=[('Client', 'Plume Lane Cosmetics'), ('Our part', 'Interface design, photography, development'), ('Time', 'Fourteen weeks')]),
    dict(id='creative-ads', kind='Posters and Banners', name='Creative Ads', photo=('pencils', 1000, 900, 'Two sharpened grey pencils on yellow paper', '20% 50%'),
         text=('Ferris Art Supply has sold pencils and paper in Queens since 1961. The family wanted a poster that people notice from a moving bus.',
               'We laid two of their pencils on a sheet of their yellow paper and took the photo. The poster has no slogan, only the address of the shop.'),
         more=['We wrote thirty headlines and tested each of them on the picture. The pencils did better on their own, so the only text is one line at the lower edge.',
               'The picture was made for bus shelters and then cut to six sizes for the web. We like it so much that it opens this website too.'],
         facts=[('Client', 'Ferris Art Supply'), ('Our part', 'Idea, photography, posters, web banners'), ('Time', 'Four weeks')]),
]

# ---------------------------------------------------------------- parts

def social(cls='social'):
    rows = '\n'.join(f'  <li><a href="{u}" aria-label="Pixels on {n}">{icon(i)}</a></li>' for i, n, u in SOCIAL)
    return f'<ul class="{cls}">\n{rows}\n</ul>'

def header(page):
    items = '\n'.join(f'<li class="nav-item"><a class="nav-link{" active" if h == page else ""}" href="{h}"{" aria-current=" + chr(34) + "page" + chr(34) if h == page else ""}>{t}</a></li>' for h, t in NAV)
    return f'''<!-- ============ Navigation. Below 768 px it opens as a drawer ============ -->
<header class="site-header">
  <nav class="site-nav wrap md:navbar-expand" aria-label="Main">
    <a class="brand" href="index.html" aria-label="Pixels, home page">Pixels.</a>
    <button class="menu-btn" type="button" data-bs-toggle="drawer" data-bs-target="#navDrawer" aria-controls="navDrawer">
      <span>Menu</span>
      <svg width="26" height="26" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="2.6" aria-hidden="true"><path d="M3 7h22M3 14h22M3 21h22"/></svg>
    </button>
    <dialog class="drawer drawer-end nav-drawer" tabindex="-1" id="navDrawer" aria-labelledby="navDrawerLabel">
      <div class="drawer-header">
        <p class="drawer-title" id="navDrawerLabel">Menu</p>
        <button class="menu-btn" type="button" data-bs-dismiss="drawer" aria-label="Close menu">
          <svg width="26" height="26" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="2.6" aria-hidden="true"><path d="m6 6 16 16M22 6 6 22"/></svg>
        </button>
      </div>
      <div class="drawer-body">
        <ul class="nav navbar-nav">
{ind(items, 10)}
        </ul>
        <div class="nav-extra">
          <p>Connect</p>
{ind(social(), 10)}
        </div>
      </div>
    </dialog>
  </nav>
</header>'''

def hero_photo(n, lazy=False):
    return f'''<picture>
  <source media="(width < 900px)" srcset="img/hero-{n}-tall.avif" width="900" height="1500" type="image/avif">
  <source media="(width < 900px)" srcset="img/hero-{n}-tall.jpg" width="900" height="1500">
  <source srcset="img/hero-{n}-1200.avif 1200w, img/hero-{n}.avif 1900w" sizes="100vw" type="image/avif">
  <img class="hero-photo" src="img/hero-{n}.jpg" srcset="img/hero-{n}-1200.jpg 1200w, img/hero-{n}.jpg 1900w" sizes="100vw" width="1900" height="1200" alt=""{' loading="lazy"' if lazy else ' fetchpriority="high"'}>
</picture>'''

def hero_text(title, sub, btn, href, tag='h1'):
    return f'''<div class="hero-text wrap">
  <{tag} class="hero-title">{title}</{tag}>
  <p class="hero-sub">{sub}</p>
  <p><a class="btn-outline theme-secondary pill pill-dark" href="{href}">{btn}</a></p>
</div>'''

def hero(*a):
    return f'''<!-- ============ Title area: pencils on yellow paper ============ -->
<section class="hero">
{ind(hero_photo(1), 2)}
{ind(hero_text(*a), 2)}
</section>'''

def band(title):
    return f'''<!-- ============ Headline ============ -->
<section class="band">
  <h2 class="wrap">{title}</h2>
</section>'''

def half(photo, body, reverse=False, id='', cls='', heading=''):
    n, w, h, alt, pos = photo
    small = 0 if n == 'lips-tall' else 800
    s = '(width < 992px) 100vw, 50vw' if small else ''
    src = f'img/{n}-800.avif 800w, img/{n}.avif {w}w' if small else f'img/{n}.avif'
    pic = f'''<picture>
  <source srcset="{src}"{f' sizes="{s}"' if s else ''} type="image/avif">
  <img src="img/{n}.jpg"{f' srcset="img/{n}-800.jpg 800w, img/{n}.jpg {w}w" sizes="{s}"' if s else ''} width="{w}" height="{h}" alt="{alt}" loading="lazy" style="object-position: {pos}">
</picture>'''
    if n == 'lips-tall':
        pic = pic.replace('<picture>', '<picture>\n  <source media="(width < 992px)" srcset="img/lips-800.avif 800w, img/lips.avif 1400w" sizes="100vw" type="image/avif">')
    return f'''<section class="half{' half-reverse' if reverse else ''}{' ' + cls if cls else ''}"{f' id="{id}"' if id else ''}{f' aria-labelledby="{heading}"' if heading else ''}>
  <div class="half-photo">
{ind(pic, 4)}
  </div>
  <div class="half-text">
{ind(body, 4)}
  </div>
</section>'''

def opening(kind, name, text, hid=''):
    paras = '\n'.join(f'<p>{t}</p>' for t in text)
    return f'<p class="kind">{kind}</p>\n<h3{f" id={chr(34)}{hid}{chr(34)}" if hid else ""}>{name}</h3>' + (f'\n{paras}' if text else '')

def ghost(label, href):
    return f'<a class="btn-outline theme-inverse pill pill-ghost" href="{href}">{label}</a>'

def more(label, close, body, id=''):
    return f'''<details class="more"{f' id="{id}"' if id else ''}>
  <summary class="btn-outline theme-inverse pill pill-ghost"><span class="when-closed">{label}</span><span class="when-open">{close}</span>{icon('down')}</summary>
  <div class="more-body">
{ind(body, 4)}
  </div>
</details>'''

def services(on_about=False):
    items = '\n'.join(f'''<li{f' id="{i}"' if on_about else ''}>
  <h4>{t}</h4>
  <p>{d}</p>
</li>''' for i, t, d in SERVICES)
    if on_about:
        rows = '\n'.join(f'  <li>{icon("check")}{s}</li>' for s in ALL_SERVICES)
        end = more('See All Our Services', 'Close the List', f'''<ul class="checks">
{rows}
</ul>
<p>Something missing? <a class="on-navy" href="contact.html">Ask us</a>. If we are the wrong people for it, we will tell you who is better.</p>''', 'all-services')
    else:
        end = f'<p class="actions">{ghost("See All Our Services", "about.html#all-services")}</p>'
    return f'''<!-- ============ Our services ============ -->
{half(('smoke', 1400, 1502, 'Person in a black hoodie holding up a flare, half hidden by orange smoke', '42% 50%'), f"""{opening('Our Services', 'What We Do', [], 'services-title')}
<ol class="services">
{ind(items, 2)}
</ol>
{end}""", id='services', heading='services-title')}'''

def quotes():
    items = '\n'.join(f'''<div class="carousel-item{' active' if n == 0 else ''}" role="group" aria-roledescription="slide" aria-label="{n + 1} of {len(QUOTES)}">
  <figure class="quote">
    <picture>
      <source srcset="img/{p}.avif" type="image/avif">
      <img src="img/{p}.jpg" width="400" height="400" alt="{alt}" loading="lazy">
    </picture>
    <div>
      <blockquote>
        <p>“{q}”</p>
      </blockquote>
      <figcaption>— {name}<br>{role}</figcaption>
    </div>
  </figure>
</div>''' for n, (p, name, role, q, alt) in enumerate(QUOTES))
    dots = '\n'.join(f'<button type="button" data-bs-target="#quotes" data-bs-slide-to="{n}"{" class=" + chr(34) + "active" + chr(34) + " aria-current=" + chr(34) + "true" + chr(34) if n == 0 else ""} aria-label="Quote {n + 1}"></button>' for n in range(len(QUOTES)))
    return f'''<!-- ============ What clients say. Two side by side, one on phones ============ -->
<section class="quotes" aria-label="What clients say">
  <div class="wrap">
    <div class="carousel" id="quotes" data-bs-ends="stop" role="region" aria-roledescription="carousel" aria-label="Client quotes">
      <div class="carousel-inner" tabindex="0" role="group" aria-label="Quotes">
{ind(items, 8)}
      </div>
      <div class="slider-nav">
        <button class="slider-arrow" type="button" data-bs-target="#quotes" data-bs-slide="prev" aria-label="Previous quote">{icon('left')}</button>
        <div class="carousel-indicators">
{ind(dots, 10)}
        </div>
        <button class="slider-arrow" type="button" data-bs-target="#quotes" data-bs-slide="next" aria-label="Next quote">{icon('right')}</button>
      </div>
    </div>
  </div>
</section>'''

def footer():
    links = '\n'.join(f'<li><a href="about.html#{i}">{"Web &amp; App Development" if i == "development" else t}</a></li>' for i, t, _ in SERVICES)
    return f'''<!-- ============ Footer. On large screens the page slides up and uncovers it ============ -->
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-cols">
      <div>
        <h2>About Us</h2>
        <p>Pixels is a creative agency of four people in New York. We design and build apps, web shops and ads for small firms.</p>
        <p class="footer-action"><a class="btn-outline theme-secondary pill pill-dark pill-small" href="about.html">Meet the Team</a></p>
      </div>
      <div>
        <h2>Services</h2>
        <ul class="footer-links">
{ind(links, 10)}
        </ul>
      </div>
      <div>
        <h2>Connect With Us</h2>
        <!-- Put the addresses of your own profiles here -->
{ind(social(), 8)}
        <p class="footer-contact"><a href="mailto:{MAIL}">{MAIL}</a><br><a href="tel:{TEL}">{PHONE}</a></p>
      </div>
    </div>
    <p class="footer-end">&copy; <span data-year>2026</span> Pixels. Designed with {icon('heart')}<span class="visually-hidden">love</span> by <a href="https://uicookies.com/">uicookies.com</a><br>Demo images: Unsplash</p>
  </div>
</footer>

<a class="to-top" href="#top" aria-label="Back to top">{icon('up')}</a>'''

def page(name, title, desc, body):
    (HERE / name).write_text(f'''<!doctype html>
<html lang="en" data-bs-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#f4bd00">
  <link rel="icon" href="{FAVICON}">
  <link rel="preload" as="font" type="font/woff2" href="assets/fonts/rubik-latin-wght-normal.woff2" crossorigin>
  <!-- Bootstrap 6, bundled in assets/vendor/bootstrap6. The import map tells the scripts where to find it. -->
  <link rel="stylesheet" href="assets/vendor/bootstrap6/css/bootstrap.min.css">
  <script type="importmap">{{"imports": {{"bootstrap": "./assets/vendor/bootstrap6/js/bootstrap.bundle.min.js"}}}}</script>
  <link rel="stylesheet" href="assets/css/base.css">
  <link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
  <a class="skip visually-hidden-focusable btn-solid theme-primary" href="#main">Skip to main content</a>

{ind(header(name), 2)}

  <main id="main">
{ind(body, 4)}
  </main>

{ind(footer(), 2)}

  <script type="module" src="assets/js/main.js"></script>
</body>
</html>
''')

# ---------------------------------------------------------------- index.html

page('index.html', 'Pixels | Creative agency in New York',
     'Pixels is a creative agency of four people in New York. We design and build apps, web shops and ads, and never take on more than three projects at a time.',
     f'''<!-- ============ Title area: two slides ============ -->
<section class="hero-slider carousel carousel-fade" id="hero" aria-roledescription="carousel" aria-label="Introduction">
  <div class="carousel-inner">
    <div class="carousel-item active hero" role="group" aria-roledescription="slide" aria-label="1 of 2">
{ind(hero_photo(1), 6)}
{ind(hero_text('We Are a Creative Agency', 'Apps, web shops and ads, made in New York. See our <a href="portfolio.html">selected works</a>.', 'Start a Project', 'contact.html'), 6)}
    </div>
    <div class="carousel-item hero hero-2" role="group" aria-roledescription="slide" aria-label="2 of 2">
{ind(hero_photo(2, True), 6)}
{ind(hero_text('Big Ideas, Small Team', 'Four people and three projects at a time. <a href="about.html#team">Meet the team</a>.', 'See Our Work', 'portfolio.html', 'h2'), 6)}
    </div>
  </div>
  <div class="slider-nav">
    <button class="slider-arrow" type="button" data-bs-target="#hero" data-bs-slide="prev" aria-label="Previous slide">{icon('left')}</button>
    <div class="carousel-indicators">
      <button type="button" data-bs-target="#hero" data-bs-slide-to="0" class="active" aria-current="true" aria-label="Slide 1"></button>
      <button type="button" data-bs-target="#hero" data-bs-slide-to="1" aria-label="Slide 2"></button>
    </div>
    <button class="slider-arrow" type="button" data-bs-target="#hero" data-bs-slide="next" aria-label="Next slide">{icon('right')}</button>
  </div>
</section>

{band('Let’s Build Something Great')}

<!-- ============ Featured work ============ -->
{half(WORKS[0]['photo'], f"""{opening('Featured Work', 'Watch Application', WATCH, 'featured-title')}
<p class="actions">{ghost('Read Full Case Study', 'portfolio.html#watch-application')} <a class="btn-solid theme-primary pill" href="portfolio.html">View All Portfolio</a></p>""", id='featured-work', heading='featured-title')}

<!-- ============ About us ============ -->
{half(('team', 1500, 1216, 'Four people seen from behind on a hill, arms on each other’s shoulders, low sun', '52% 50%'), f"""{opening('About Us', 'Meet The Team', ['Pixels is four people: one for the plan, one for the user, one for the screens and one for the code. You always talk to the person who does the work.', 'We never have more than three projects at a time, and a new one begins when another is finished. That is why we can tell you in the first call when yours will be ready.'], 'team-title')}
<p class="actions">{ghost('Learn More', 'about.html')}</p>""", True, id='about-us', heading='team-title')}

{services()}

{quotes()}''')

# ---------------------------------------------------------------- about.html

team = '\n'.join(f'''<li>
  <picture>
    <source srcset="img/{p}.avif" type="image/avif">
    <img src="img/{p}.jpg" width="400" height="400" alt="{alt}" loading="lazy">
  </picture>
  <h4>{name}</h4>
  <p class="role">{role}</p>
  <p>{text}</p>
</li>''' for p, name, role, text, alt in TEAM)

page('about.html', 'About us | Pixels, creative agency in New York',
     'Meet the four people of Pixels: strategy, user experience, interface design and development under one roof in New York. And see everything we do.',
     f'''{hero('We Are Pixels', 'Four people, one long table and a lot of paper. See <a href="#services">what we do</a>.', 'Meet the Team', '#team')}

{band('Who We Are &amp; What We Do')}

<!-- ============ The team ============ -->
{half(('lips-tall', 1000, 1884, 'Pink lips behind a hole torn into pink paper', '50% 50%'), f"""{opening('About Us', 'Meet The Team', ['We met at a design school in Brooklyn in 2016, rented one room together and stayed. The room is bigger now, the table is the same.', 'Nobody here is only a manager. Each of us does the work, shows it to the other three before you see it, and answers your calls.'], 'team-title')}
<ul class="team">
{ind(team, 2)}
</ul>""", True, id='team', cls='half-tall', heading='team-title')}

{services(True)}

{quotes()}''')

# ---------------------------------------------------------------- portfolio.html

works = []
for n, w in enumerate(WORKS):
    facts = '\n'.join(f'  <div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in w['facts'])
    body = f'''<dl class="facts">
{facts}
</dl>
''' + '\n'.join(f'<p>{t}</p>' for t in w['more'])
    works.append(f'''<!-- ============ {w['name']} ============ -->
''' + half(w['photo'], f'''{opening(w['kind'], w['name'], w['text'], w['id'] + '-title')}
{more(f'Read Full Case Study<span class="visually-hidden">: {w["name"]}</span>', 'Close Case Study', body)}''', n % 2 == 1, id=w['id'], heading=w['id'] + '-title'))

page('portfolio.html', 'Selected works | Pixels, creative agency in New York',
     'Three projects by Pixels, each with its full story: a running app for the watch, a web shop for lipstick and a poster campaign for an art supply store.',
     f'''{hero('Selected Works', 'An app, a shop and a poster, each with its <a href="#watch-application">full story</a>.', 'Start a Project', 'contact.html')}

{band('Let’s Build Something Great')}

{(chr(10) * 2).join(works)}

{quotes()}''')

# ---------------------------------------------------------------- contact.html

page('contact.html', 'Contact us | Pixels, creative agency in New York',
     'Write to Pixels, call us or come by for a cup of coffee: 198 West 21st Street, Suite 721, New York. We answer within one working day.',
     f'''{hero('Contact Us', f'Rather talk? Call <a href="tel:{TEL}">{PHONE}</a>.', 'Write to Us', '#write')}

{band('Let’s Have a Cup of Coffee and Talk!')}

<!-- ============ Form and address ============ -->
{half(('coffee', 1050, 1200, 'Hands pouring milk into a cup of coffee, a second cup and an empty plate on a wooden table', '30% 50%'), f"""<form class="contact-form" aria-label="Contact" data-demo-form="Thank you. This is a demo, so nothing was sent." data-bs-validate novalidate>
  <div>
    <label class="form-label" for="fname">First Name</label>
    <input type="text" class="form-control" id="fname" name="fname" autocomplete="given-name" required aria-describedby="fnameError">
    <div class="invalid-feedback" id="fnameError">Please enter your first name.</div>
  </div>
  <div>
    <label class="form-label" for="lname">Last Name</label>
    <input type="text" class="form-control" id="lname" name="lname" autocomplete="family-name" required aria-describedby="lnameError">
    <div class="invalid-feedback" id="lnameError">Please enter your last name.</div>
  </div>
  <div class="full">
    <label class="form-label" for="email">Email</label>
    <input type="email" class="form-control" id="email" name="email" autocomplete="email" required aria-describedby="emailError">
    <div class="invalid-feedback" id="emailError">Please enter an email address such as name@example.com.</div>
  </div>
  <div class="full">
    <label class="form-label" for="message">Message</label>
    <textarea class="form-control" id="message" name="message" rows="8" required aria-describedby="messageError"></textarea>
    <div class="invalid-feedback" id="messageError">Please write a short message.</div>
  </div>
  <div class="full">
    <button class="btn-solid theme-primary pill" type="submit" id="submit">Send Message</button>
    <p class="form-done" role="status" data-form-done></p>
  </div>
</form>

<h3 class="plain" id="contact-information">Contact Information</h3>
<ul class="contact-info">
  <li>{icon('pin')}<span>{ADDRESS}</span></li>
  <li>{icon('mail')}<a href="mailto:{MAIL}">{MAIL}</a></li>
  <li>{icon('phone')}<a href="tel:{TEL}">{PHONE}</a></li>
</ul>""", id='write')}

{quotes()}''')

# ---------------------------------------------------------------- 404.html

page('404.html', 'Page not found | Pixels',
     'This page does not exist or has moved. Go back to the start page of Pixels, look at our selected works or write to us.',
     f'''{hero('Page Not Found', 'This address leads nowhere. Our <a href="portfolio.html">selected works</a> are still there.', 'Go to the Start Page', 'index.html')}''')
