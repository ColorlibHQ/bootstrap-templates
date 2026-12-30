#!/usr/bin/env python3
"""Writes the pages of Unlock. Shared parts (head, menu, phone section, footer)
stand here once. Run: python3 build.py. The HTML files stand on their own."""
import pathlib, re, textwrap
HERE = pathlib.Path(__file__).parent

ICONS = {'fingerprint': ('0 0 256 256', '<path d="M160,128a224.48,224.48,0,0,1-26.37,105.54,12,12,0,1,1-21.16-11.32A200.33,200.33,0,0,0,136,128a8,8,0,0,0-16,0,12,12,0,0,1-24,0,32,32,0,0,1,64,0ZM128,56a12,12,0,1,0,0,24,48.05,48.05,0,0,1,48,48c0,7.62-.36,15.32-1.07,22.87A12,12,0,0,0,185.74,164c.38,0,.76,0,1.14,0a12,12,0,0,0,11.93-10.87c.79-8.3,1.18-16.76,1.18-25.13A72.08,72.08,0,0,0,128,56ZM96,92.23A12,12,0,0,0,80,74.35,72.1,72.1,0,0,0,56,128a120.11,120.11,0,0,1-15.12,58.37,12,12,0,0,0,21,11.69A144.14,144.14,0,0,0,80,128,48.08,48.08,0,0,1,96,92.23Zm10.1,64.1a12,12,0,0,0-14.46,8.9,158.61,158.61,0,0,1-18.88,45.86,12,12,0,0,0,20.5,12.48A182.86,182.86,0,0,0,115,170.79,12,12,0,0,0,106.1,156.33Zm76.73,24.07A12,12,0,0,0,168.19,189a241.5,241.5,0,0,1-8,24.87,12,12,0,0,0,6.91,15.49,11.76,11.76,0,0,0,4.29.8,12,12,0,0,0,11.21-7.71,260.2,260.2,0,0,0,8.79-27.37A12,12,0,0,0,182.83,180.4ZM128,16A112.12,112.12,0,0,0,16,127.44c0,.19,0,.38,0,.57a79.81,79.81,0,0,1-5,27.82,12,12,0,1,0,22.5,8.35A103.59,103.59,0,0,0,40,128.58c0-.19,0-.38,0-.57a88,88,0,0,1,176-.5c0,.16,0,.33,0,.5a282.12,282.12,0,0,1-6.74,61.38,12,12,0,0,0,9.09,14.33A11.84,11.84,0,0,0,221,204a12,12,0,0,0,11.7-9.38A305.87,305.87,0,0,0,240,128.55c0-.18,0-.36,0-.54A112.13,112.13,0,0,0,128,16Z"/>'), 'users': ('0 0 256 256', '<path d="M164.47,195.63a8,8,0,0,1-6.7,12.37H10.23a8,8,0,0,1-6.7-12.37,95.83,95.83,0,0,1,47.22-37.71,60,60,0,1,1,66.5,0A95.83,95.83,0,0,1,164.47,195.63Zm87.91-.15a95.87,95.87,0,0,0-47.13-37.56A60,60,0,0,0,144.7,54.59a4,4,0,0,0-1.33,6A75.83,75.83,0,0,1,147,150.53a4,4,0,0,0,1.07,5.53,112.32,112.32,0,0,1,29.85,30.83,23.92,23.92,0,0,1,3.65,16.47,4,4,0,0,0,3.95,4.64h60.3a8,8,0,0,0,7.73-5.93A8.22,8.22,0,0,0,252.38,195.48Z"/>'), 'chats': ('0 0 256 256', '<path d="M112 32h104a16 16 0 0 1 16 16v80a16 16 0 0 1-16 16h-8v32l-36-32h-60a16 16 0 0 1-16-16V48a16 16 0 0 1 16-16z"/><path d="M40 88h40v40a32 32 0 0 0 32 32h32v24a16 16 0 0 1-16 16H76l-36 32v-32a16 16 0 0 1-16-16v-80a16 16 0 0 1 16-16z"/>'), 'clipboard': ('0 0 256 256', '<path d="M200,32H163.74a47.92,47.92,0,0,0-71.48,0H56A16,16,0,0,0,40,48V216a16,16,0,0,0,16,16H200a16,16,0,0,0,16-16V48A16,16,0,0,0,200,32Zm-72,0a32,32,0,0,1,32,32H96A32,32,0,0,1,128,32Zm32,128H96a8,8,0,0,1,0-16h64a8,8,0,0,1,0,16Zm0-32H96a8,8,0,0,1,0-16h64a8,8,0,0,1,0,16Z"/>'), 'tray': ('0 0 256 256', '<path d="M208,32H48A16,16,0,0,0,32,48V208a16,16,0,0,0,16,16H208a16,16,0,0,0,16-16V48A16,16,0,0,0,208,32ZM90.34,114.34a8,8,0,0,1,11.32,0L120,132.69V72a8,8,0,0,1,16,0v60.69l18.34-18.35a8,8,0,0,1,11.32,11.32l-32,32a8,8,0,0,1-11.32,0l-32-32A8,8,0,0,1,90.34,114.34ZM208,208H48V168H76.69L96,187.32A15.89,15.89,0,0,0,107.31,192h41.38A15.86,15.86,0,0,0,160,187.31L179.31,168H208v40Z"/>'), 'clock': ('0 0 256 256', '<path d="M128,24A104,104,0,1,0,232,128,104.11,104.11,0,0,0,128,24Zm56,112H128a8,8,0,0,1-8-8V72a8,8,0,0,1,16,0v48h48a8,8,0,0,1,0,16Z"/>'), 'laptop': ('0 0 256 256', '<path d="M232,168h-8V72a24,24,0,0,0-24-24H56A24,24,0,0,0,32,72v96H24a8,8,0,0,0-8,8v16a24,24,0,0,0,24,24H216a24,24,0,0,0,24-24V176A8,8,0,0,0,232,168ZM112,72h32a8,8,0,0,1,0,16H112a8,8,0,0,1,0-16ZM224,192a8,8,0,0,1-8,8H40a8,8,0,0,1-8-8v-8H224Z"/>'), 'eye': ('0 0 256 256', '<path d="M247.31,124.76c-.35-.79-8.82-19.58-27.65-38.41C194.57,61.26,162.88,48,128,48S61.43,61.26,36.34,86.35C17.51,105.18,9,124,8.69,124.76a8,8,0,0,0,0,6.5c.35.79,8.82,19.57,27.65,38.4C61.43,194.74,93.12,208,128,208s66.57-13.26,91.66-38.34c18.83-18.83,27.3-37.61,27.65-38.4A8,8,0,0,0,247.31,124.76ZM128,168a40,40,0,1,1,40-40A40,40,0,0,1,128,168Z"/>'), 'heart': ('0 0 256 256', '<path d="M240,102c0,70-103.79,126.66-108.21,129a8,8,0,0,1-7.58,0C119.79,228.66,16,172,16,102A62.07,62.07,0,0,1,78,40c20.65,0,38.73,8.88,50,23.89C139.27,48.88,157.35,40,178,40A62.07,62.07,0,0,1,240,102Z"/>'), 'pin': ('0 0 256 256', '<path d="M124,175a8,8,0,0,0,7.94,0c2.45-1.41,60-35,60-94.95A64,64,0,0,0,64,80C64,140,121.58,173.54,124,175ZM128,56a24,24,0,1,1-24,24A24,24,0,0,1,128,56ZM240,184c0,31.18-57.71,48-112,48S16,215.18,16,184c0-14.59,13.22-27.51,37.23-36.37a8,8,0,0,1,5.54,15C42.26,168.74,32,176.92,32,184c0,13.36,36.52,32,96,32s96-18.64,96-32c0-7.08-10.26-15.26-26.77-21.36a8,8,0,0,1,5.54-15C226.78,156.49,240,169.41,240,184Z"/>'), 'mail': ('0 0 256 256', '<path d="M224,48H32a8,8,0,0,0-8,8V192a16,16,0,0,0,16,16H216a16,16,0,0,0,16-16V56A8,8,0,0,0,224,48ZM98.71,128,40,181.81V74.19Zm11.84,10.85,12,11.05a8,8,0,0,0,10.82,0l12-11.05,58,53.15H52.57ZM157.29,128,216,74.18V181.82Z"/>'), 'phone': ('0 0 256 256', '<path d="M231.88,175.08A56.26,56.26,0,0,1,176,224C96.6,224,32,159.4,32,80A56.26,56.26,0,0,1,80.92,24.12a16,16,0,0,1,16.62,9.52l21.12,47.15,0,.12A16,16,0,0,1,117.39,96c-.18.27-.37.52-.57.77L96,121.45c7.49,15.22,23.41,31,38.83,38.51l24.34-20.71a8.12,8.12,0,0,1,.75-.56,16,16,0,0,1,15.17-1.4l.13.06,47.11,21.11A16,16,0,0,1,231.88,175.08Z"/>'), 'x': ('0 0 256 256', '<path d="M218.12,209.56l-61-95.8,59.72-65.69a12,12,0,0,0-17.76-16.14L143.81,92.77,106.12,33.56A12,12,0,0,0,96,28H48A12,12,0,0,0,37.88,46.44l61,95.8L39.12,207.93a12,12,0,1,0,17.76,16.14l55.31-60.84,37.69,59.21A12,12,0,0,0,160,228h48a12,12,0,0,0,10.12-18.44ZM166.59,204,69.86,52H89.41l96.73,152Z"/>'), 'facebook': ('0 0 256 256', '<path d="M232,128a104.16,104.16,0,0,1-91.55,103.26,4,4,0,0,1-4.45-4V152h24a8,8,0,0,0,8-8.53,8.17,8.17,0,0,0-8.25-7.47H136V112a16,16,0,0,1,16-16h16a8,8,0,0,0,8-8.53A8.17,8.17,0,0,0,167.73,80H152a32,32,0,0,0-32,32v24H96a8,8,0,0,0-8,8.53A8.17,8.17,0,0,0,96.27,152H120v75.28a4,4,0,0,1-4.44,4A104.15,104.15,0,0,1,24.07,124.09c2-54,45.74-97.9,99.78-100A104.12,104.12,0,0,1,232,128Z"/>'), 'instagram': ('0 0 256 256', '<path d="M176,24H80A56.06,56.06,0,0,0,24,80v96a56.06,56.06,0,0,0,56,56h96a56.06,56.06,0,0,0,56-56V80A56.06,56.06,0,0,0,176,24ZM128,176a48,48,0,1,1,48-48A48.05,48.05,0,0,1,128,176Zm60-96a12,12,0,1,1,12-12A12,12,0,0,1,188,80Zm-28,48a32,32,0,1,1-32-32A32,32,0,0,1,160,128Z"/>'), 'plus': ('0 0 256 256', '<path d="M228,128a12,12,0,0,1-12,12H140v76a12,12,0,0,1-24,0V140H40a12,12,0,0,1,0-24h76V40a12,12,0,0,1,24,0v76h76A12,12,0,0,1,228,128Z"/>'), 'lock-open': ('0 0 256 256', '<path d="M224,96V208a16,16,0,0,1-16,16H48a16,16,0,0,1-16-16V96A16,16,0,0,1,48,80H80V56A48.05,48.05,0,0,1,128,8c23.2,0,43.32,16.15,47.84,38.41a8,8,0,0,1-15.68,3.18C157.2,35,143.37,24,128,24A32,32,0,0,0,96,56V80H208A16,16,0,0,1,224,96Z"/>'), 'left': ('0 0 256 256', '<path d="M168.49,199.51a12,12,0,0,1-17,17l-80-80a12,12,0,0,1,0-17l80-80a12,12,0,0,1,17,17L97,128Z"/>'), 'right': ('0 0 256 256', '<path d="M184.49,136.49l-80,80a12,12,0,0,1-17-17L159,128,87.51,56.49a12,12,0,1,1,17-17l80,80A12,12,0,0,1,184.49,136.49Z"/>'), 'close': ('0 0 256 256', '<path d="M208.49,191.51a12,12,0,0,1-17,17L128,145,64.49,208.49a12,12,0,0,1-17-17L111,128,47.51,64.49a12,12,0,0,1,17-17L128,111l63.51-63.52a12,12,0,0,1,17,17L145,128Z"/>')}

def icon(name):
    box, body = ICONS[name]
    return f'<svg viewBox="{box}" fill="currentColor" aria-hidden="true">{body}</svg>'

def ind(text, n):
    return textwrap.indent(textwrap.dedent(text).strip('\n'), ' ' * n)

FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3ClinearGradient id='g' x2='1' y2='1'%3E%3Cstop stop-color='%233023ae'/%3E%3Cstop offset='1' stop-color='%23c96dd8'/%3E%3C/linearGradient%3E%3Crect width='32' height='32' rx='8' fill='url(%23g)'/%3E%3Cpath d='M10 8v9a6 6 0 0 0 12 0V8' fill='none' stroke='%23fff' stroke-width='3.5' stroke-linecap='round'/%3E%3C/svg%3E"

NAV = [('index.html', 'Home'), ('about.html', 'About'), ('services.html', 'Services'), ('contact.html', 'Contact')]
ACCOUNT = [('signup.html', 'Sign up'), ('login.html', 'Log in')]

def nav_item(href, label, page, cls=''):
    on = href == page
    return (f'<li class="nav-item{cls}"><a class="nav-link{" active" if on else ""}" href="{href}"'
            f'{" aria-current=" + chr(34) + "page" + chr(34) if on else ""}><span>{label}</span></a></li>')

def header(page):
    items = [nav_item(h, l, page) for h, l in NAV]
    items += [nav_item(*ACCOUNT[0], page, ' nav-account'), nav_item(*ACCOUNT[1], page)]
    return f'''<!-- ============ Navigation. Below 1024 px it opens as a drawer ============ -->
<header class="site-header">
  <nav class="site-nav wrap lg:navbar-expand" aria-label="Main">
    <a class="brand" href="index.html">Unlock</a>
    <button class="menu-btn" type="button" data-bs-toggle="drawer" data-bs-target="#navDrawer" aria-controls="navDrawer" aria-label="Open menu">
      <svg width="28" height="28" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M3 7h22M3 14h22M3 21h22"/></svg>
    </button>
    <dialog class="drawer drawer-end nav-drawer" tabindex="-1" id="navDrawer" aria-labelledby="navDrawerLabel">
      <div class="drawer-header">
        <p class="drawer-title" id="navDrawerLabel">Unlock</p>
        <button class="menu-btn" type="button" data-bs-dismiss="drawer" aria-label="Close menu">
          <svg width="28" height="28" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="m6 6 16 16M22 6 6 22"/></svg>
        </button>
      </div>
      <div class="drawer-body">
        <ul class="nav navbar-nav">
{ind(chr(10).join(items), 10)}
        </ul>
      </div>
    </dialog>
  </nav>
</header>'''

FOOTER = f'''<!-- ============ Footer ============ -->
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-cols">
      <div><a class="brand" href="index.html">Unlock</a></div>
      <div>
        <h2>Company</h2>
        <ul>
          <li><a href="about.html">About</a></li>
          <li><a href="contact.html?about=jobs">Jobs</a></li>
          <li><a href="contact.html?about=press">Press</a></li>
          <li><a href="contact.html">Contact</a></li>
        </ul>
      </div>
      <div>
        <h2>Community</h2>
        <ul>
          <li><a href="contact.html?about=support">Support</a></li>
          <li><a href="services.html#sharing">Sharing is caring</a></li>
          <li><a href="contact.html?about=clubs">Schools and clubs</a></li>
          <li><a href="about.html#mission">Our mission</a></li>
        </ul>
      </div>
      <div>
        <h2>Useful links</h2>
        <ul>
          <li><a href="signup.html">Get the app</a></li>
          <li><a href="login.html">Log in</a></li>
          <li><a href="services.html">All services</a></li>
          <li><a href="legal.html#privacy">Your data</a></li>
        </ul>
      </div>
      <!-- Put the addresses of your own profiles here -->
      <ul class="social">
        <li><a href="https://x.com/" aria-label="Unlock on X">{icon('x')}</a></li>
        <li><a href="https://www.facebook.com/" aria-label="Unlock on Facebook">{icon('facebook')}</a></li>
        <li><a href="https://www.instagram.com/" aria-label="Unlock on Instagram">{icon('instagram')}</a></li>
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
      <p>&copy; Unlock <span data-year>2026</span>. All rights reserved.<br>Made with {icon('heart')}<span class="visually-hidden">love</span> by <a href="https://uicookies.com/">uiCookies</a>. Demo images: Unsplash</p>
    </div>
  </div>
</footer>'''

def page(name, title, desc, body, extra=''):
    html = f'''<!doctype html>
<html lang="en" data-bs-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#3023ae">
  <link rel="icon" href="{FAVICON}">
  <link rel="preload" as="font" type="font/woff2" href="assets/fonts/raleway-latin-wght-normal.woff2" crossorigin>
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
{extra and chr(10) + ind(extra, 2) + chr(10)}
  <script type="module" src="assets/js/main.js"></script>
</body>
</html>
'''
    html = re.sub(r'(\d) GB', r'\1&nbsp;GB', html)
    (HERE / name).write_text(html)

def cover(title, lead):
    return f'''<!-- ============ Page title on the gradient ============ -->
<section class="cover">
  <div class="wrap">
    <h1>{title}</h1>
    <p class="cover-lead">{lead}</p>
  </div>
</section>'''

def icon_item(name, title, text, tag='h3', id=''):
    return f'''<div class="icon-item"{f' id="{id}"' if id else ''}>
  {icon(name)}
  <div>
    <{tag}>{title}</{tag}>
    <p>{text}</p>
  </div>
</div>'''

def icon_section(label, items, many=False):
    rows = '\n'.join(icon_item(*i[:3], id=i[3] if len(i) > 3 else '') for i in items)
    return f'''<!-- ============ Icons with text ============ -->
<section class="section">
  <div class="wrap">
    <h2 class="visually-hidden">{label}</h2>
    <div class="icon-row{' icon-row-many' if many else ''}">
{ind(rows, 6)}
    </div>
  </div>
</section>'''

def items(rows):
    return '\n'.join(f'''<div>
  <h3>{h}</h3>
  <p>{p}</p>
</div>''' for h, p in rows)

# ---------------------------------------------------------------- phone screens

STATUS = '''<div class="app-status"><span>9:41</span><svg viewBox="0 0 64 16" fill="currentColor"><path d="M2 11h3v4H2zM7 8h3v7H7zM12 5h3v10h-3zM17 2h3v13h-3z"/><rect x="33" y="2" width="26" height="12" rx="3.5" fill="none" stroke="currentColor" stroke-width="1.5"/><rect x="35.5" y="4.5" width="17" height="7" rx="1.5"/><path d="M61 6h1.5v4H61z"/></svg></div>'''

def shot(n, w=720, h=720):
    return f'<img src="img/{n}-square.jpg" width="{w}" height="{h}" alt="" loading="lazy">'

def face(t, c):
    return f'<span class="app-face" style="--face: {c}">{t}</span>'

SCREEN_ALBUMS = ('Drawing of a phone with the Unlock app: a list of albums, the first one shows a weekend in a canyon', f'''<div class="app-top">
  {STATUS}
  <div class="app-bar"><span class="app-name">Albums</span><span class="app-chip">{icon('lock-open')}Unlocked</span></div>
</div>
<div class="app-body">
  <div class="app-hero">{shot('canyon')}<div class="app-hero-text"><b>Canyon weekend</b><span>48 pictures, 5 people</span></div></div>
  <div class="app-row"><span class="app-label">New this week</span><span class="app-small">35 pictures</span></div>
  <div class="app-tiles">
    <div><div class="app-tile-img">{shot('deer')}</div><b>Winter walk</b><span class="app-small">23 new</span></div>
    <div><div class="app-tile-img">{shot('surf')}</div><b>Saturday surf</b><span class="app-small">12 new</span></div>
  </div>
  <div class="app-line"></div>
  <div class="app-people">
    <div>{face('NA', '#5a35b8')}<div><b>Noor added 12 pictures</b><span class="app-small">Saturday surf</span></div></div>
  </div>
</div>''')

SCREEN_COMMENTS = ('Drawing of a phone with the Unlock app: a surf picture with comments from the people in the album', f'''<div class="app-top">
  {STATUS}
  <div class="app-bar"><span class="app-name">Saturday surf</span></div>
</div>
<div class="app-photo">{shot('surf')}</div>
<div class="app-body">
  <div class="app-row"><span class="app-heart">{icon('heart')}5 favourites</span><span class="app-small">Picture 7 of 12</span></div>
  <div class="app-line"></div>
  <div class="app-people">
    <div class="app-comment">{face('KM', '#8a3fa8')}<p><b>Kofi</b>Best wave of the whole day. Who took this?</p></div>
    <div class="app-comment">{face('NA', '#5a35b8')}<p><b>Noor</b>Me, from the pier. The full size is in the album.</p></div>
    <div class="app-comment">{face('EL', '#0f6e56')}<p><b>Elena</b>This one goes on the kitchen wall.</p></div>
  </div>
</div>''')

SCREEN_ACCESS = ('Drawing of a phone with the Unlock app: the list of people who can see an album and three switches', f'''<div class="app-top">
  {STATUS}
  <div class="app-bar"><span class="app-name">Who can see it</span></div>
</div>
<div class="app-body">
  <div class="app-people">
    <div>{face('NA', '#5a35b8')}<div><b>Noor</b><span class="app-small">Started the album</span></div><span class="app-end">Owner</span></div>
    <div>{face('KM', '#8a3fa8')}<div><b>Kofi</b><span class="app-small">12 pictures</span></div><span class="app-end">Can add</span></div>
    <div>{face('EL', '#0f6e56')}<div><b>Elena</b><span class="app-small">31 pictures</span></div><span class="app-end">Can add</span></div>
    <div>{face('GR', '#a03a6b')}<div><b>Grandpa Rolf</b><span class="app-small">Looks every evening</span></div><span class="app-end">Can look</span></div>
  </div>
  <span class="app-button">Invite with a link</span>
  <div class="app-line"></div>
  <div class="app-row"><span><b class="app-label">Fingerprint lock</b><span class="app-small">Asks each time you open it</span></span><span class="app-switch"></span></div>
  <div class="app-row"><span><b class="app-label">Comments</b><span class="app-small">Everyone in the album</span></span><span class="app-switch"></span></div>
  <div class="app-row"><span><b class="app-label">Downloads</b><span class="app-small">Only the owner</span></span><span class="app-switch is-off"></span></div>
</div>''')

def feature(title, rows, screen):
    label, ui = screen
    return f'''<!-- ============ Phone and four short texts. The app screen is plain HTML ============ -->
<section class="feature" id="app">
  <div class="wrap">
    <div class="feature-text">
      <h2>{title}</h2>
      <div class="items">
{ind(items(rows), 8)}
      </div>
    </div>
    <div class="device-col">
      <div class="device" role="img" aria-label="{label}">
        <div class="device-body">
          <span class="device-keys"></span><span class="device-keys is-right"></span>
          <div class="app">
{ind(ui, 12)}
          </div>
        </div>
      </div>
    </div>
  </div>
</section>'''

# ---------------------------------------------------------------- index.html

PHOTOS = [('stairs', 'The old staircase', 'Spiral stone staircase seen from above'),
          ('deer', 'Winter walk', 'Red deer with large antlers in a snowy park'),
          ('canyon', 'Canyon weekend', 'Person sitting on the rim of a canyon, looking at the low sun'),
          ('surf', 'Saturday surf', 'Surfer crouching on a board in front of a green wave')]

def photo(n, title, alt):
    return f'''<a class="photo" href="img/{n}.jpg" data-avif="img/{n}.avif" data-lightbox="{title}">
  <picture>
    <source srcset="img/{n}-square.avif" type="image/avif">
    <img src="img/{n}-square.jpg" width="720" height="720" alt="{alt}" loading="lazy">
  </picture>
  {icon('plus')}
</a>'''

page('index.html', 'Unlock | Private photo albums for everyone',
     'Unlock keeps your pictures in private albums and shares them only with the people you choose. Free for up to five people, on every phone and computer.',
     f'''<!-- ============ Cover ============ -->
<section class="cover cover-home">
  <div class="wrap">
    <h1>Photo albums for everyone.</h1>
    <p class="cover-lead">Share your pictures with the people you choose, and with nobody else.</p>
    <div class="cover-actions">
      <a class="btn-solid theme-primary btn-pill" href="signup.html">Get this for free</a>
      <a class="btn-outline theme-inverse btn-pill" href="services.html">See what it does</a>
    </div>
  </div>
</section>

<!-- ============ Three texts and the photo grid ============ -->
<section class="section" id="albums">
  <div class="wrap split">
    <div>
      <h2>More than a camera roll</h2>
      <div class="items">
{ind(items([
    ('Free download', 'Put Unlock on your phone, tablet or laptop. An album for up to five people costs nothing, and it stays that way.'),
    ('Keep updated', 'When somebody adds pictures, everyone in the album hears about it once a day, not forty times.'),
    ('New pictures every week', 'On Sunday evening Unlock puts the favourites of the week from all your albums on one page.')]), 8)}
      </div>
    </div>
    <div class="photo-grid">
{ind(chr(10).join(photo(*p) for p in PHOTOS), 6)}
    </div>
  </div>
</section>

{feature('Everything in one small app', [
    ('Open it with a finger', 'Every album can have its own lock. Use your fingerprint, your face or a six-digit code.'),
    ('Invite with a link', 'Each link works once. You see who has joined, and you can take the key back at any time.'),
    ('Full size, always', 'Pictures keep the size they were taken in. Save one of them or download the whole album.'),
    ('Pay only for more space', '10 GB are free. If you need more, 500 GB cost $4 a month, and you can stop any month.')], SCREEN_ALBUMS)}

{icon_section('Why people use Unlock', [
    ('fingerprint', 'Private from the start', 'New albums are locked. They have no public page, do not show up in search engines and carry no advertising.'),
    ('users', 'For the community', 'Families, teams and clubs fill one album together. With more space, up to 100 people can add pictures.'),
    ('chats', 'Comments that stay', 'Write a line under a picture and it stays there, instead of getting lost in a group chat.')])}''',
     f'''<!-- ============ Large picture view, opened by the photo grid ============ -->
<dialog class="dialog lightbox" id="lightbox" aria-labelledby="lightboxTitle">
  <picture>
    <source data-lightbox-avif type="image/avif">
    <img src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='3' height='2'/%3E" width="1500" height="1000" alt="" draggable="false" data-lightbox-img>
  </picture>
  <div class="lightbox-bar">
    <h2 id="lightboxTitle" data-lightbox-title>Pictures</h2>
    <p aria-live="polite" data-lightbox-count></p>
    <button type="button" aria-label="Previous picture" data-lightbox-prev>{icon('left')}</button>
    <button type="button" aria-label="Next picture" data-lightbox-next>{icon('right')}</button>
    <button type="button" aria-label="Close" data-bs-dismiss="dialog">{icon('close')}</button>
  </div>
</dialog>''')

# ---------------------------------------------------------------- about.html

page('about.html', 'About us | Unlock',
     'Unlock is made by nine people in New York who wanted one safe place for the pictures of their families. Read why we started and how we work.',
     f'''{cover('About Us', 'Nine people in New York who wanted one safe place for family pictures.')}

<!-- ============ Mission and reasons ============ -->
<section class="section">
  <div class="wrap about-cols">
    <div id="mission">
      <h2>Our Mission</h2>
      <p>Unlock began in 2021 with a wedding. Eighty guests took pictures that day, and a month later nobody could say where they were. Some sat in a group chat, some on a memory stick, and most of them were on phones that have been replaced since.</p>
      <p>We built a small app for that one wedding: one album, one link and a lock on the door. Then the guests asked if they could use it for their own families. That is still how most people find us today.</p>
      <p>Our mission has not changed. Pictures of the people you love should be easy to share with them and hard to see for everybody else. That sounds simple, and we work on it every day so that it feels simple too.</p>
      <p>We do not sell advertising, and we do not look at your pictures to learn about you. People who need more space pay for it, and that pays for the servers, the office and the nine of us.</p>
      <p>If you ever want to leave, one button puts all your albums into a ZIP file, in full size and with every comment. We think a good app is one that you can walk away from at any time.</p>
    </div>
    <div id="why">
      <h2>Why Us</h2>
      <div class="icon-row">
{ind(chr(10).join([
    icon_item('fingerprint', 'Private from the start', 'Every album is locked until you invite somebody. We never make one public for you.'),
    icon_item('users', 'Made with the people who use it', 'Each month we show new ideas to 200 volunteers. What confuses them does not go into the app.'),
    icon_item('chats', 'A person answers', 'Write to us and one of the nine writes back, on weekdays usually within a day.')]), 8)}
      </div>
    </div>
  </div>
</section>

{feature('A place to talk about pictures', [
    ('Comments under the picture', 'What people say about a picture stays with it. You can still read it in ten years.'),
    ('One heart, no numbers game', 'A heart marks a favourite. There are no followers, no ranking and no public counts.'),
    ('Quiet by design', 'One message a day tells you what is new. You can turn it off for each album.'),
    ('Paid for by its users', 'The free app is complete. $4 a month buys more space, not a place at the front.')], SCREEN_COMMENTS)}

{icon_section('How we work', [
    ('clock', 'Small steps, often', 'A new version comes out every month. We write down what changed in plain words.'),
    ('eye', 'Open about problems', 'If something breaks, you hear it from us first, with what happened and what we did.'),
    ('heart', 'Here for the long run', 'We grow slowly and spend less than we earn, so that your albums have a home for years.')])}''')

# ---------------------------------------------------------------- services.html

page('services.html', 'Services | Unlock',
     'Everything Unlock does: locked albums, shared pictures, comments, backups in full size and favourites, on phones, tablets and computers.',
     f'''{cover('Services', 'Everything Unlock does for your pictures, on one page.')}

{icon_section('What Unlock does', [
    ('fingerprint', 'Locked albums', 'Each album can have its own lock: your fingerprint, your face or a six-digit code.', 'locks'),
    ('users', 'Shared with your people', 'Up to five people share an album for free. With more space it can be up to 100.', 'sharing'),
    ('chats', 'Comments and replies', 'Talk about a picture right below it. The conversation belongs to the album.'),
    ('clipboard', 'Simple house rules', 'Decide for each person: only look, add pictures, or help you to sort them.'),
    ('tray', 'Take everything with you', 'Download a picture, an album or your whole account as a ZIP file, in full size.'),
    ('clock', 'Time is gold', 'New pictures upload in the background and sort themselves by day and place.'),
    ('laptop', 'On every screen', 'Use the app on phones and tablets, or open your albums in any current browser.'),
    ('eye', 'Sharp on every display', 'We keep the original file and show it in the right size for your screen.'),
    ('heart', 'The ones you love', 'Tap the heart on a picture, and the favourites of the group meet in one album.')], many=True)}

{feature('You decide who gets a key', [
    ('Invite with a link', 'Each link works once. Send it in a message or read the short code out on the phone.'),
    ('Look or add', 'Some people add pictures, others only want to look. You can change it later with one tap.'),
    ('Take a key back', 'Remove a person and the album closes for them at once, on every device.'),
    ('Free to begin with', 'Five people and 10 GB cost nothing. 500 GB and up to 100 people cost $4 a month.')], SCREEN_ACCESS)}''')

# ---------------------------------------------------------------- contact.html

def field(id, label, type='text', auto='', error='', extra='', note=''):
    return f'''<div class="form-field">
  <label class="form-label" for="{id}">{label}</label>
  <input type="{type}" class="form-control" id="{id}" name="{id}" autocomplete="{auto}" required aria-describedby="{id}Error"{extra}>
  <div class="invalid-feedback" id="{id}Error">{error}</div>
</div>'''

EMAIL_ERROR = 'Please enter an email address such as name@example.com.'

page('contact.html', 'Contact | Unlock',
     'Write to the Unlock team in New York about your account, your club, a job or a story. A person reads every message and answers on weekdays.',
     f'''{cover('Contact', 'A person reads every message. We answer on weekdays, usually within a day.')}

<!-- ============ Form and contact details ============ -->
<section class="section">
  <div class="wrap contact-cols">
    <div>
      <h2 class="visually-hidden">Write to us</h2>
      <form class="form-grid" data-demo-form="Demo: nothing was sent." data-bs-validate novalidate>
        <div class="form-pair">
{ind(field('fname', 'First name', auto='given-name', error='Please enter your first name.'), 10)}
{ind(field('lname', 'Last name', auto='family-name', error='Please enter your last name.'), 10)}
        </div>
{ind(field('email', 'Email', 'email', 'email', EMAIL_ERROR), 8)}
        <div class="form-field">
          <label class="form-label" for="message">Message</label>
          <textarea class="form-control" id="message" name="message" rows="8" required aria-describedby="messageError"></textarea>
          <div class="invalid-feedback" id="messageError">Please write a short message.</div>
        </div>
        <button class="btn-solid theme-primary btn-pill" type="submit" id="submit">Send message</button>
        <p class="form-done" role="status" data-form-done></p>
      </form>
    </div>
    <div>
      <h2>Contact Details</h2>
      <div class="contact-list">
{ind(chr(10).join([
    icon_item('pin', '198 West 21st Street, Suite 721<br>New York, NY 10011', 'Visitors are welcome after a short message.'),
    icon_item('mail', '<a href="mailto:hello@example.com">hello@example.com</a>', 'For support, jobs, press and everything else.'),
    icon_item('phone', '<a href="tel:+12125550142">(212) 555-0142</a>', 'Monday to Friday, 9 am to 5 pm.')]), 8)}
      </div>
    </div>
  </div>
</section>''')

# ---------------------------------------------------------------- signup.html and login.html

def password(id, auto, error, extra=''):
    return f'''<div class="password-field">
  <input type="password" class="form-control" id="{id}" name="{id}" autocomplete="{auto}" required aria-describedby="{id}Error"{extra}>
  <button class="password-toggle" type="button" data-password-toggle="{id}" aria-label="Show password">Show</button>
</div>
<div class="invalid-feedback" id="{id}Error">{error}</div>'''

page('signup.html', 'Sign up | Unlock',
     'Create your free Unlock account and start the first private photo album in a minute. Five people and 10 GB are included, no card needed.',
     f'''<!-- ============ Sign up ============ -->
<section class="cover cover-form">
  <div class="wrap">
    <h1>Sign up</h1>
    <p class="cover-lead">Five people and 10 GB are free. You do not need a card.</p>
    <div class="panel">
      <form class="form-grid" data-demo-form="Demo: no account was created." data-bs-validate novalidate>
{ind(field('name', 'Your name', auto='name', error='Please enter the name your people know you by.'), 8)}
{ind(field('email', 'Email', 'email', 'email', EMAIL_ERROR), 8)}
        <div class="form-field">
          <label class="form-label" for="password">Password</label>
{ind(password('password', 'new-password', 'Please use at least 10 characters.', ' minlength="10"'), 10)}
          <div class="form-text">At least 10 characters. A short sentence works well.</div>
        </div>
        <div class="form-field">
          <input type="checkbox" class="check" id="terms" name="terms" required aria-describedby="termsError">
          <label for="terms">I accept the <a href="legal.html#terms">terms</a> and have read about <a href="legal.html#privacy">privacy</a>.</label>
          <div class="invalid-feedback" id="termsError">Please accept the terms to go on.</div>
        </div>
        <button class="btn-solid theme-primary btn-pill" type="submit">Create account</button>
        <p class="form-done" role="status" data-form-done></p>
      </form>
    </div>
    <p class="panel-foot">Already have an account? <a href="login.html">Log in</a></p>
  </div>
</section>''')

page('login.html', 'Log in | Unlock',
     'Log in to Unlock and open your private photo albums. Forgot your password? Write to us and we help you back into your account.',
     f'''<!-- ============ Log in ============ -->
<section class="cover cover-form">
  <div class="wrap">
    <h1>Log in</h1>
    <p class="cover-lead">Welcome back. Your albums are where you left them.</p>
    <div class="panel">
      <form class="form-grid" data-demo-form="Demo: nobody was logged in." data-bs-validate novalidate>
{ind(field('email', 'Email', 'email', 'username', EMAIL_ERROR), 8)}
        <div class="form-field">
          <div class="label-row">
            <label class="form-label" for="password">Password</label>
            <a href="contact.html?about=password">Forgot your password?</a>
          </div>
{ind(password('password', 'current-password', 'Please enter your password.'), 10)}
        </div>
        <div class="form-field">
          <input type="checkbox" class="check" id="remember" name="remember">
          <label for="remember">Keep me logged in on this device</label>
        </div>
        <button class="btn-solid theme-primary btn-pill" type="submit">Log in</button>
        <p class="form-done" role="status" data-form-done></p>
      </form>
    </div>
    <p class="panel-foot">New here? <a href="signup.html">Sign up for free</a></p>
  </div>
</section>''')

# ---------------------------------------------------------------- legal.html

page('legal.html', 'Legal, privacy, cookies and terms | Unlock',
     'Who runs Unlock, what happens to your pictures and data, which cookies we set and the terms for free and paid accounts, in plain words.',
     f'''{cover('Legal', 'Who we are, what happens to your data and what we agree on.')}

<!-- ============ Sample texts: have your own checked before you publish ============ -->
<section class="section">
  <div class="wrap">
    <div class="legal">
      <h2 id="company">Who runs Unlock</h2>
      <p>Unlock is a sample company at 198 West 21st Street, Suite 721, New York, NY 10011. You reach us at <a href="mailto:hello@example.com">hello@example.com</a>. The texts on this page are examples. Replace them with your own before you publish the site.</p>
      <h2 id="privacy">Privacy</h2>
      <p>We store your name, your email address and the pictures and comments you add. We use them to run your albums and for nothing else. Only people you invite can see an album.</p>
      <p>When you delete a picture, it leaves our servers within 30 days. When you close your account, everything in it goes the same way. Before that you can download all of it.</p>
      <h2 id="cookies">Cookies</h2>
      <p>One cookie keeps you logged in. It ends when you log out. We set no cookies for advertising or for counting visitors.</p>
      <h2 id="terms">Terms</h2>
      <p>The pictures stay yours. Add only pictures that you may share, and ask the people in them first. A free account holds 10 GB, and up to five people share an album.</p>
      <p>More space, 500 GB and up to 100 people in an album, costs $4 a month. You can stop at the end of any month. After that your albums stay readable, and you can still download them.</p>
    </div>
  </div>
</section>''')

# ---------------------------------------------------------------- 404.html

page('404.html', 'Page not found | Unlock',
     'This page does not exist or has moved. Go back to the start page of Unlock or write to us and tell us what you were looking for.',
     '''<!-- ============ Page not found ============ -->
<section class="cover cover-home">
  <div class="wrap">
    <h1>This door is not here.</h1>
    <p class="cover-lead">The page has moved or never existed. Your albums are safe.</p>
    <div class="cover-actions">
      <a class="btn-solid theme-primary btn-pill" href="index.html">Go to the start</a>
      <a class="btn-outline theme-inverse btn-pill" href="contact.html">Write to us</a>
    </div>
  </div>
</section>''')
