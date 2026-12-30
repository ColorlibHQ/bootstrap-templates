#!/usr/bin/env python3
"""Writes the pages of Initial. Shared parts (head, menu, photo band, footer)
stand here once. Run: python3 build.py. The HTML files stand on their own."""
import pathlib, textwrap
HERE = pathlib.Path(__file__).parent

# Phosphor Icons, filled (MIT)
ICONS = {
    'thumb': 'M234,80.12A24,24,0,0,0,216,72H160V56a40,40,0,0,0-40-40,8,8,0,0,0-7.16,4.42L75.06,96H32a16,16,0,0,0-16,16v88a16,16,0,0,0,16,16H204a24,24,0,0,0,23.82-21l12-96A24,24,0,0,0,234,80.12ZM32,112H72v88H32Z',
    'wrench': 'M232,96a72,72,0,0,1-100.94,66L79,222.22c-.12.14-.26.29-.39.42a32,32,0,0,1-45.26-45.26c.14-.13.28-.27.43-.39L94,124.94a72.07,72.07,0,0,1,83.54-98.78,8,8,0,0,1,3.93,13.19L144,80l5.66,26.35L176,112l40.65-37.52a8,8,0,0,1,13.19,3.93A72.6,72.6,0,0,1,232,96Z',
    'person': 'M230.93,220a8,8,0,0,1-6.93,4H32a8,8,0,0,1-6.92-12c15.23-26.33,38.7-45.21,66.09-54.16a72,72,0,1,1,73.66,0c27.39,8.95,50.86,27.83,66.09,54.16A8,8,0,0,1,230.93,220Z',
    'arrow': 'M248,121.58a15.76,15.76,0,0,1-11.29,15l-.2.06-78,21.84-21.84,78-.06.2a15.77,15.77,0,0,1-15,11.29h-.3a15.77,15.77,0,0,1-15.07-10.67L41,61.41a1,1,0,0,1-.05-.16A16,16,0,0,1,61.25,40.9l.16.05,175.92,65.26A15.78,15.78,0,0,1,248,121.58Z',
    'screen': 'M208,40H48A24,24,0,0,0,24,64V176a24,24,0,0,0,24,24h72v16H96a8,8,0,0,0,0,16h64a8,8,0,0,0,0-16H136V200h72a24,24,0,0,0,24-24V64A24,24,0,0,0,208,40Zm0,144H48a8,8,0,0,1-8-8V160H216v16A8,8,0,0,1,208,184Z',
    'pencil': 'M227.31,73.37,182.63,28.68a16,16,0,0,0-22.63,0L36.69,152A15.86,15.86,0,0,0,32,163.31V208a16,16,0,0,0,16,16H92.69A15.86,15.86,0,0,0,104,219.31L227.31,96a16,16,0,0,0,0-22.63ZM192,108.68,147.31,64l24-24L216,84.68Z',
    'x': 'M215,219.85a8,8,0,0,1-7,4.15H160a8,8,0,0,1-6.75-3.71l-40.49-63.63L53.92,221.38a8,8,0,0,1-11.84-10.76l61.77-68L41.25,44.3A8,8,0,0,1,48,32H96a8,8,0,0,1,6.75,3.71l40.49,63.63,58.84-64.72a8,8,0,0,1,11.84,10.76l-61.77,67.95,62.6,98.38A8,8,0,0,1,215,219.85Z',
    'facebook': 'M232,128a104.16,104.16,0,0,1-91.55,103.26,4,4,0,0,1-4.45-4V152h24a8,8,0,0,0,8-8.53,8.17,8.17,0,0,0-8.25-7.47H136V112a16,16,0,0,1,16-16h16a8,8,0,0,0,8-8.53A8.17,8.17,0,0,0,167.73,80H152a32,32,0,0,0-32,32v24H96a8,8,0,0,0-8,8.53A8.17,8.17,0,0,0,96.27,152H120v75.28a4,4,0,0,1-4.44,4A104.15,104.15,0,0,1,24.07,124.09c2-54,45.74-97.9,99.78-100A104.12,104.12,0,0,1,232,128Z',
    'instagram': 'M176,24H80A56.06,56.06,0,0,0,24,80v96a56.06,56.06,0,0,0,56,56h96a56.06,56.06,0,0,0,56-56V80A56.06,56.06,0,0,0,176,24ZM128,176a48,48,0,1,1,48-48A48.05,48.05,0,0,1,128,176Zm60-96a12,12,0,1,1,12-12A12,12,0,0,1,188,80Zm-28,48a32,32,0,1,1-32-32A32,32,0,0,1,160,128Z',
    'heart': 'M240,102c0,70-103.79,126.66-108.21,129a8,8,0,0,1-7.58,0C119.79,228.66,16,172,16,102A62.07,62.07,0,0,1,78,40c20.65,0,38.73,8.88,50,23.89C139.27,48.88,157.35,40,178,40A62.07,62.07,0,0,1,240,102Z',
    'left': 'M168.49,199.51a12,12,0,0,1-17,17l-80-80a12,12,0,0,1,0-17l80-80a12,12,0,0,1,17,17L97,128Z',
    'right': 'M184.49,136.49l-80,80a12,12,0,0,1-17-17L159,128,87.51,56.49a12,12,0,1,1,17-17l80,80A12,12,0,0,1,184.49,136.49Z',
}

def icon(name):
    cls = ' class="flip"' if name == 'arrow' else ''
    return f'<svg{cls} viewBox="0 0 256 256" fill="currentColor" aria-hidden="true"><path d="{ICONS[name]}"/></svg>'

def ind(text, n):
    return textwrap.indent(textwrap.dedent(text).strip('\n'), ' ' * n)

FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='5' fill='%236dc234'/%3E%3Cpath d='M13.5 7h5v18h-5z' fill='%2310240a'/%3E%3C/svg%3E"

# ---------------------------------------------------------------- facts used on several pages

PHONE = '<a href="tel:+442079460142">020&nbsp;7946&nbsp;0142</a>'
MAIL = '<a href="mailto:hello@example.com">hello@example.com</a>'
ADDRESS = 'Unit&nbsp;4, 18&nbsp;Tanner’s Yard, London&nbsp;SE1'

NAV = [('index.html', 'Home'), ('about.html', 'About'), ('services.html', 'Services'), ('contact.html', 'Contact')]

TEAM = [
    ('Petra Novak', 'Design', 'Draws every start page, first on paper and then on the screen. Also draws the flowers, shop fronts and menus.',
     'Person with long dark hair between yellow maple leaves, looking up'),
    ('Arjun Mehta', 'Development', 'Builds the pages and the shops. Tests them on a drawer full of old phones, the oldest one from 2016.',
     'Person with a short beard and headphones around the neck in front of neon lights'),
    ('Tom Birch', 'Founder', 'Started Initial in 2017 at a kitchen table. Works out the plan and the price, and likes it when both are short.',
     'Person with a knitted hat, glasses and a beard outdoors in the evening sun'),
    ('Naomi Clarke', 'Projects', 'Answers the phone, keeps the dates and knows where everything is. You will talk to Naomi most of all.',
     'Smiling person with dark curls and black glasses in a bright office'),
    ('Mei Tanaka', 'Words', 'Listens to you for an hour and writes your texts from it. Then cuts them in half.',
     'Person with long dark hair and a white scarf in the snow, eyes closed'),
]

CLIENTS = [
    ('Kenji Mori', 'Mori Noodle Bar, with us since&nbsp;2021', 'Cook in a white jacket and a dark apron'),
    ('Rosie Flynn', 'Corner Table Café, with us since&nbsp;2019', 'Laughing person in a pale blue shirt at a café window'),
    ('Elena Duarte', 'Hillside Flower Farm, with us since&nbsp;2023', 'Laughing person with long brown hair in a field of sunflowers'),
]

SERVICES = [  # icon, name, short text (about), text with the price (services)
    ('thumb', 'Honest Advice',
     'We look at your present website and tell you what to keep, even if that means no work for us.',
     'We check your present website and write down what to keep. £180, taken off the bill if we build the new one.'),
    ('wrench', 'Web Development',
     'Clean pages written by hand, with a shop, bookings or a menu if your business needs one.',
     'Built by hand and tested on real phones. Small websites cost from £2,800, online shops from £5,400.'),
    ('person', 'Care After Launch',
     'Updates, backups and small changes every month, done by somebody who knows your website.',
     'Updates, daily backups and one hour of changes a month for £45. You can stop at the end of any month.'),
    ('arrow', 'Search and Maps',
     'People nearby find you, with clear page titles, the right address and up-to-date opening hours.',
     'Page titles, map entry and opening hours, set up once and explained to you. £320 for each address.'),
    ('screen', 'Web Design',
     'A look that fits your business, drawn for the phone first and then for larger screens.',
     'Your start page and up to five more page types, drawn for phones and computers. Part of every website.'),
    ('pencil', 'Words and Drawings',
     'Short, clear texts from one conversation with you, and drawings where a photo cannot help.',
     'One hour of questions, then short and clear texts for £90 a page. Drawings cost from £120 each.'),
]

# ---------------------------------------------------------------- shared parts

BURGER = '<svg width="28" height="28" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M3 7h22M3 14h22M3 21h22"/></svg>'
CROSS = '<svg width="28" height="28" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="m6 6 16 16M22 6 6 22"/></svg>'

def nav_item(href, label, page):
    on = href == page
    return (f'<li class="nav-item"><a class="nav-link{" active" if on else ""}" href="{href}"'
            f'{" aria-current=" + chr(34) + "page" + chr(34) if on else ""}><span>{label}</span></a></li>')

def header(page):
    items = '\n'.join(nav_item(h, l, page) for h, l in NAV)
    return f'''<!-- ============ Navigation. Below 1024 px it opens as a drawer ============ -->
<header class="site-header">
  <nav class="site-nav wrap lg:navbar-expand" aria-label="Main">
    <a class="brand" href="index.html">Initial</a>
    <button class="menu-btn" type="button" data-bs-toggle="drawer" data-bs-target="#probootstrap-nav" aria-controls="probootstrap-nav" aria-label="Open menu">
      {BURGER}
    </button>
    <dialog class="drawer drawer-end nav-drawer" tabindex="-1" id="probootstrap-nav" aria-labelledby="navLabel">
      <div class="drawer-header">
        <p class="drawer-title brand" id="navLabel">Initial</p>
        <button class="menu-btn" type="button" data-bs-dismiss="drawer" aria-label="Close menu">
          {CROSS}
        </button>
      </div>
      <div class="drawer-body">
        <ul class="nav navbar-nav">
{ind(items, 10)}
        </ul>
      </div>
    </dialog>
  </nav>
</header>'''

FOOTER = f'''<!-- ============ Footer ============ -->
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-cols">
      <div><a class="brand" href="index.html">Initial</a></div>
      <div>
        <h2>Company</h2>
        <ul>
          <li><a href="about.html">About</a></li>
          <li><a href="contact.html?about=jobs#write">Jobs</a></li>
          <li><a href="contact.html?about=press#write">Press</a></li>
          <li><a href="contact.html?about=letter#write">News by email</a></li>
        </ul>
      </div>
      <div>
        <h2>Community</h2>
        <ul>
          <li><a href="contact.html?about=support#write">Support</a></li>
          <li><a href="contact.html?about=charity#write">Help for charities</a></li>
          <li><a href="index.html#clients">Our clients</a></li>
          <li><a href="about.html#team">The team</a></li>
        </ul>
      </div>
      <div>
        <h2>Useful links</h2>
        <ul>
          <li><a href="services.html#pictures">How we work</a></li>
          <li><a href="services.html#prices">What it costs</a></li>
          <li><a href="legal.html#privacy">Your data</a></li>
          <li><a href="contact.html">Write to us</a></li>
        </ul>
      </div>
      <!-- Put the addresses of your own profiles here -->
      <ul class="social">
        <li><a href="https://x.com/" aria-label="Initial on X">{icon('x')}</a></li>
        <li><a href="https://www.facebook.com/" aria-label="Initial on Facebook">{icon('facebook')}</a></li>
        <li><a href="https://www.instagram.com/" aria-label="Initial on Instagram">{icon('instagram')}</a></li>
      </ul>
    </div>
    <div class="footer-end">
      <ul>
        <li><a href="legal.html">Legal</a></li>
        <li><a href="legal.html#privacy">Privacy</a></li>
        <li><a href="legal.html#cookies">Cookies</a></li>
        <li><a href="legal.html#terms">Terms</a></li>
        <li><a href="about.html">About</a></li>
      </ul>
      <p>&copy; Initial <span data-year>2026</span>. All rights reserved.<br>Made with {icon('heart')}<span class="visually-hidden">love</span> by <a href="https://uicookies.com/">uiCookies</a></p>
    </div>
  </div>
</footer>'''

def page(name, title, desc, body):
    html = f'''<!doctype html>
<html lang="en" data-bs-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#000000">
  <link rel="icon" href="{FAVICON}">
  <link rel="preload" as="font" type="font/woff2" href="assets/fonts/work-sans-latin-wght-normal.woff2" crossorigin>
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

{ind(FOOTER, 2)}

  <script type="module" src="assets/js/main.js"></script>
</body>
</html>
'''
    (HERE / name).write_text(html)

def photo(name, lazy=True):
    """Wide picture behind a cover, with a tall cut for phones."""
    w, h = {'hero': (2400, 1500), 'band': (2400, 1348)}[name]
    return f'''<picture>
  <source media="(width < 768px)" srcset="img/{name}-tall.avif" type="image/avif">
  <source media="(width < 768px)" srcset="img/{name}-tall.jpg">
  <source srcset="img/{name}-1440.avif 1440w, img/{name}.avif 2400w" sizes="100vw" type="image/avif">
  <img class="cover-photo" src="img/{name}.jpg" srcset="img/{name}-1440.jpg 1440w, img/{name}.jpg 2400w" sizes="100vw" width="{w}" height="{h}" alt=""{' loading="lazy"' if lazy else ' fetchpriority="high"'}>
</picture>'''

def pic(name, alt, lazy=True):
    return f'''<picture>
  <source srcset="img/{name}.avif" type="image/avif">
  <img src="img/{name}.jpg" width="900" height="600" alt="{alt}" loading="lazy" draggable="false">
</picture>'''

def cover(title, lead, button, home=False):
    return f'''<!-- ============ Title on the photo ============ -->
<section class="cover{' cover-home' if home else ''}">
{ind(photo('hero', lazy=False), 2)}
  <div class="wrap">
    <h1>{title}</h1>
    <p class="cover-lead">{lead}</p>
    {button}
  </div>
</section>'''

def btn(href, label):
    return f'<a class="btn-solid theme-primary btn-main" href="{href}">{label}</a>'

BAND = f'''<!-- ============ Second photo band ============ -->
<section class="cover cover-band">
{ind(photo('band'), 2)}
  <div class="wrap">
    <h2>Subscribe To Our Letter</h2>
    <p class="cover-lead">One useful email a month, and <a href="legal.html#privacy">nothing else</a></p>
    {btn('contact.html?about=letter#write', 'Subscribe')}
  </div>
</section>'''

WORK = f'''<!-- ============ Invitation ============ -->
<section class="section" id="start">
  <div class="wrap">
    <div class="invite">
      <h2>Let’s Work Together. Get Started.</h2>
      <div>
        <p>Tell us what you do and what your website should do for you. You get an answer within two working days, with a first idea and a price range. The first hour is free, at our table in Tanner’s Yard or on the phone.</p>
        {btn('contact.html#write', 'Get in touch')}
      </div>
    </div>
  </div>
</section>'''

def intro(title, lead, id=''):
    return f'''<div class="intro"{f' id="{id}"' if id else ''}>
  <h2>{title}</h2>
  <p>{lead}</p>
</div>'''

def card(name, title, text):
    return f'''<div class="icon-card">
  {icon(name)}
  <h3>{title}</h3>
  <p>{text}</p>
</div>'''

def cards(items):
    return f'''<div class="icon-cards">
{ind(chr(10).join(card(*i) for i in items), 2)}
</div>'''

def carousel(label, items):
    """A row that scrolls sideways. main.js adds the dots and the arrows."""
    lis = '\n'.join(f'<li>\n{ind(i, 2)}\n</li>' for i in items)
    return f'''<section class="slides" aria-label="{label}" data-slides>
  <ul class="slides-row" tabindex="0" aria-label="{label}, scroll sideways">
{ind(lis, 4)}
  </ul>
</section>'''

def figure(name, title, text, alt):
    return f'''<figure class="portrait">
{ind(pic(name, alt), 2)}
  <figcaption><b>{title}</b> {text}</figcaption>
</figure>'''

# ---------------------------------------------------------------- index.html

page('index.html', 'Initial | A small web studio in London',
     'Initial is a web studio of five people in London. We build websites for cafés, farms and other small businesses, at a price agreed before we start.',
     f'''{cover('Create Good Websites', 'A small web studio for <a href="services.html">local businesses</a>', btn('contact.html#write', 'Get started'), home=True)}

<!-- ============ Portraits, introduction and six cards ============ -->
<section class="section" id="studio">
  <div class="wrap">
{ind(carousel('The people of Initial', [figure(f'team-{n}', t[0], t[1], t[3]) for n, t in enumerate(TEAM, 1)]), 4)}
    <div class="intro intro-small">
      <h2>Move Forward. Create Beautiful Websites.</h2>
      <p>Initial is five people at one long table in Tanner’s Yard, London. Since 2017 we have built websites for cafés, workshops, farms and other small businesses. You talk to the people who draw and build your pages, and you know the price before we start.</p>
    </div>
{ind(cards([
    ('thumb', 'One Fixed Price', 'You get one price in writing before we start. It changes only if you ask for something new.'),
    ('wrench', 'Web Development', 'We write light, tidy code by hand. Your pages open fast, also on an old phone with a weak signal.'),
    ('person', 'For People Like You', 'You run a business, not a computer department. We explain everything in plain words.'),
    ('arrow', 'Easy to Find', 'Address, opening hours and services stand where visitors and search engines look for them.'),
    ('screen', 'On Every Screen', 'We test each page on phones, tablets and computers before anybody else gets to see it.'),
    ('pencil', 'Easy to Change', 'You can change a price or a photo yourself in two minutes. We show you how on the last day.')]), 4)}
  </div>
</section>

{BAND}

<!-- ============ How a project runs ============ -->
<section class="section" id="steps">
  <div class="wrap">
    <h2 class="visually-hidden">How a project runs</h2>
{ind(carousel('Four steps of a project', [card(*i) for i in [
    ('pencil', 'First, a Drawing', 'In the first week you see your start page as a drawing. We change it until it feels right to you.'),
    ('screen', 'Then the Real Thing', 'By week three you click through the real pages on your own phone and tell us what is missing.'),
    ('arrow', 'Off We Go', 'In week five your website goes live. We watch it closely during the first days and fix what turns up.'),
    ('person', 'One Person to Call', 'From then on Naomi answers your calls. Most small changes are done on the same day.')]]), 4)}
  </div>
</section>

<!-- ============ Three clients ============ -->
<section class="clients" id="clients">
  <div class="wrap">
    <h2 class="visually-hidden">People we work for</h2>
    <div class="portraits">
{ind(chr(10).join(figure(f'client-{n}', c[0], c[1], c[2]) for n, c in enumerate(CLIENTS, 1)), 6)}
    </div>
  </div>
</section>

{WORK}''')

# ---------------------------------------------------------------- about.html

def person(n, t):
    return f'''<article class="photo-card">
{ind(pic(f'team-{n}', t[3]), 2)}
  <div class="photo-card-text">
    <h3>{t[0]}</h3>
    <p class="job">{t[1]}</p>
    <p>{t[2]}</p>
  </div>
</article>'''

page('about.html', 'About us | Initial',
     'Meet the five people of Initial, a web studio in Tanner’s Yard, London: who draws, who builds, who writes and who answers the phone when you call.',
     f'''{cover('A Good Company', 'Five people at one table in <a href="contact.html">Tanner’s Yard</a>', btn('contact.html#write', 'Get started'))}

<!-- ============ Team and services ============ -->
<section class="section">
  <div class="wrap">
{ind(intro('The Team', 'There are five of us, and nobody works behind a closed door. Whoever draws or builds your website also answers your questions about it.', 'team'), 4)}
{ind(carousel('The team', [person(n, t) for n, t in enumerate(TEAM, 1)]), 4)}
{ind(intro('Our Services', 'Six things we do ourselves and do well. For everything else we know somebody good in the neighbourhood, and we tell you who.', 'services'), 4)}
{ind(cards([(s[0], s[1], s[2]) for s in SERVICES]), 4)}
  </div>
</section>

{BAND}

{WORK}''')

# ---------------------------------------------------------------- services.html

PICTURES = [
    ('Start From the Line', 'We begin with one question: what should a visitor do on your website? Book, call or drop in. The rest follows from that.',
     'Tennis player serving from the white line of an orange clay court, seen from above'),
    ('Talk Over Coffee', 'The first hour costs nothing. We ask, you tell us about your business, and the coffee is strong.',
     'Black coffee in a glass cup that throws a long shadow'),
    ('Drawn by Hand', 'Some shops deserve more than a stock photo. Petra draws your flowers, your shop front or the whole menu.',
     'Coloured drawings of flowers on a wooden table beside dried flowers and scissors'),
    ('Ready for Big Waves', 'One mention on the radio can bring a thousand visitors in an hour. We test that your website can take it.',
     'Surfer inside a large turquoise wave'),
    ('Built to Last', 'Plain, tidy code that any other developer can take over. It belongs to you from the first day.',
     'Laptop with lines of code on the screen, next to a small cactus'),
]

def picture_card(n, p):
    return f'''<article class="photo-card photo-card-plain">
{ind(pic(f'service-{n}', p[2]), 2)}
  <div class="photo-card-text">
    <h3>{p[0]}</h3>
    <p>{p[1]}</p>
  </div>
</article>'''

page('services.html', 'Services and prices | Initial',
     'What Initial does and what it costs: web design, development, texts, drawings, map entries and monthly care for small businesses. Websites from £2,800.',
     f'''{cover('Good Services', 'From the first drawing to <a href="#prices">monthly care</a>', btn('contact.html#write', 'Get started'))}

<!-- ============ Services in pictures and in detail ============ -->
<section class="section">
  <div class="wrap">
{ind(intro('The Services <span>In Pictures</span>', 'Five things that happen in every project, whether you need three pages or a whole shop. A small website takes about five weeks.', 'pictures'), 4)}
{ind(carousel('Services in pictures', [picture_card(n, p) for n, p in enumerate(PICTURES, 1)]), 4)}
{ind(intro('The Services <span>In Detail</span>', 'What we do and what it costs. You get one fixed price in writing before we start. All prices are without VAT.', 'prices'), 4)}
{ind(cards([(s[0], s[1], s[3]) for s in SERVICES]), 4)}
  </div>
</section>

{BAND}

{WORK}''')

# ---------------------------------------------------------------- contact.html

def field(id, label, type, auto, error):
    return f'''<div class="form-field">
  <label class="form-label" for="{id}">{label}</label>
  <input type="{type}" class="form-control" id="{id}" name="{id}" autocomplete="{auto}" required aria-describedby="{id}Error">
  <div class="invalid-feedback" id="{id}Error">{error}</div>
</div>'''

page('contact.html', 'Contact | Initial',
     'Write to Initial, a web studio in Tanner’s Yard, London, or call us on weekdays from 9 to 5. You get an answer within two working days.',
     f'''{cover('A Good Contact', f'Call us on {PHONE}', btn('#write', 'Get started'))}

<!-- ============ Form ============ -->
<section class="section">
  <div class="wrap">
{ind(intro('Get In Touch', f'Write a few lines about your business, or call us on weekdays from 9 to 5. Naomi answers within two working days. You can also write to {MAIL} or visit us at {ADDRESS}.', 'write'), 4)}
    <form class="form-grid" data-demo-form="Demo: nothing was sent." data-bs-validate novalidate>
      <div class="form-pair">
{ind(field('fname', 'First Name', 'text', 'given-name', 'Please enter your first name.'), 8)}
{ind(field('lname', 'Last Name', 'text', 'family-name', 'Please enter your last name.'), 8)}
      </div>
{ind(field('email', 'Email', 'email', 'email', 'Please enter an email address such as name@example.com.'), 6)}
      <div class="form-field">
        <label class="form-label" for="message">Message</label>
        <textarea class="form-control" id="message" name="message" rows="9" required aria-describedby="messageError"></textarea>
        <div class="invalid-feedback" id="messageError">Please write a short message.</div>
      </div>
      <button class="btn-solid theme-primary btn-main" type="submit" id="submit">Send Message</button>
      <p class="form-done" role="status" data-form-done></p>
    </form>
  </div>
</section>

{BAND}

{WORK}''')

# ---------------------------------------------------------------- legal.html

page('legal.html', 'Legal, privacy, cookies and terms | Initial',
     'Who runs Initial, what happens to the data you send us, which cookies we set and the terms for websites and monthly care, in plain words.',
     f'''{cover('Legal', 'Four short texts in plain words', btn('contact.html#write', 'Ask a question'))}

<!-- ============ Sample texts: have your own checked before you publish ============ -->
<section class="section">
  <div class="wrap">
    <div class="legal">
      <h2 id="company">Who Runs Initial</h2>
      <p>Initial is a sample company at {ADDRESS}. You reach us at {MAIL} or on {PHONE}. The texts on this page are examples. Replace them with your own before you publish the site.</p>
      <h2 id="privacy">Privacy</h2>
      <p>When you write to us, we keep your name, your email address and your message so that we can answer. If nothing comes of it, we delete all three after six months.</p>
      <p>Our monthly letter goes out once a month and to nobody else’s list. Every letter has a link that takes you off the list at once.</p>
      <h2 id="cookies">Cookies</h2>
      <p>This website sets no cookies and does not count visitors.</p>
      <h2 id="terms">Terms</h2>
      <p>You get one price in writing before we start. Half is due at the beginning and half when the website goes live. The finished website, with its code, texts and drawings, belongs to you.</p>
      <p>Care after launch costs £45 a month and includes one hour of changes. You can stop at the end of any month.</p>
    </div>
  </div>
</section>''')

# ---------------------------------------------------------------- 404.html

page('404.html', 'Page not found | Initial',
     'This page does not exist or has moved. Go back to the start page of Initial or write to us and tell us what you were looking for.',
     cover('This Page Is Not Here', 'It has moved, or it never existed. <a href="contact.html#write">Write to us</a>', btn('index.html', 'Go to the start'), home=True))
