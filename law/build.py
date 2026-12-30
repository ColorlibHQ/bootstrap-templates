#!/usr/bin/env python3
"""Writes index.html. Shared data (areas, attorneys, texts) stands at the top."""
import re
from pathlib import Path

HERE = Path(__file__).parent

# ---------------------------------------------------------------- icons, 64 x 64, one line width

ICONS = {
    'jury': '<circle cx="32" cy="17" r="6.5"/><circle cx="14" cy="20" r="5"/><circle cx="50" cy="20" r="5"/><path d="M21 38v-3a11 11 0 0 1 22 0v3M6 38v-3a8 8 0 0 1 11-7.4M58 38v-3a8 8 0 0 0-11-7.4M4 38h56v7H4zM8 45v11h48V45M19 45v11M32 45v11M45 45v11"/>',
    'book': '<path d="M15 5h38v44H15a5 5 0 0 0 0 10h38V49M15 5a5 5 0 0 0-5 5v44M32 13v26M25 39h14M20 18h24M20 18l-5 10h10zM44 18l-5 10h10zM17 54h31"/>',
    'courthouse': '<path d="M5 25 32 8l27 17v4H5zM12 29v18M20 29v18M28 29v18M36 29v18M44 29v18M52 29v18M9 47h46v5H9zM5 52h54v5H5z"/><circle cx="32" cy="20" r="2.6"/>',
    'handcuffs': '<circle cx="18" cy="44" r="13"/><circle cx="18" cy="44" r="7.5"/><circle cx="47" cy="30" r="12"/><circle cx="47" cy="30" r="6.8"/><path d="M13 31.6V24h10v7.6M39 21l-4-5 7.6-6.2 4.6 6M18 24v-5a7 7 0 0 1 7-7h9"/>',
    'wallet': '<path d="M10 18h42a5 5 0 0 1 5 5v28a5 5 0 0 1-5 5H12a5 5 0 0 1-5-5V15a5 5 0 0 1 3.8-4.9L45 5v13M57 30H45a7 7 0 0 0 0 14h12z"/><circle cx="46" cy="37" r="1.6"/>',
    'laptop': '<path d="M12 45V15a4 4 0 0 1 4-4h32a4 4 0 0 1 4 4v30M5 45h54v3a6 6 0 0 1-6 6H11a6 6 0 0 1-6-6zM24 27h16v11H24zM27 27v-4a5 5 0 0 1 10 0v4M32 31.5v2.5"/>',
    'house': '<path d="M5 31 32 9l27 22M12 26v30h40V26M26 56V39h12v17M44 18v-7h7v13"/>',
    'family': '<circle cx="19" cy="13" r="6.5"/><circle cx="45" cy="13" r="6.5"/><circle cx="32" cy="32" r="5"/><path d="M12 57V42H8V31a7 7 0 0 1 7-7h8a7 7 0 0 1 6 3.4M20 57v-9M52 57V42h4V31a7 7 0 0 0-7-7h-8a7 7 0 0 0-6 3.4M44 57v-9M26 57V46a6 6 0 0 1 12 0v11z"/>',
    'scales': '<path d="M32 7v47M20 57h24M22 57a10 6 0 0 1 20 0M11 16c8 0 14-3 21-3s13 3 21 3M12 16 4 37h16zM52 16l-8 21h16zM4 37a8 7 0 0 0 16 0M44 37a8 7 0 0 0 16 0"/>',
    'capitol': '<path d="M32 4v7M20 27a12 14 0 0 1 24 0M17 27h30v6H17zM21 33v14M28 33v14M36 33v14M43 33v14M6 40h11M47 40h11M8 40v12M56 40v12M6 52h52v6H6zM17 47h30v5"/>',
    'passport': '<rect x="12" y="5" width="40" height="54" rx="4"/><circle cx="32" cy="27" r="11"/><path d="M21 27h22M32 16c-6 6-6 16 0 22M32 16c6 6 6 16 0 22M23 49h18"/>',
    'letter': '<rect x="6" y="14" width="52" height="38" rx="4"/><path d="m8 17 24 20 24-20M8 49l16-18M56 49 40 31"/>',
}

SOCIAL = {
    'Facebook': ('https://www.facebook.com/', 'M16 8.049c0-4.446-3.582-8.05-8-8.05C3.58 0-.002 3.603-.002 8.05c0 4.017 2.926 7.347 6.75 7.951v-5.625h-2.03V8.05H6.75V6.275c0-2.017 1.195-3.131 3.022-3.131.876 0 1.791.157 1.791.157v1.98h-1.009c-.993 0-1.303.621-1.303 1.258v1.51h2.218l-.354 2.326H9.25V16c3.824-.604 6.75-3.934 6.75-7.951'),
    'X': ('https://x.com/', 'M12.6.75h2.454l-5.36 6.142L16 15.25h-4.937l-3.867-5.07-4.425 5.07H.316l5.733-6.57L0 .75h5.063l3.495 4.633L12.601.75Zm-.86 13.028h1.36L4.323 2.145H2.865z'),
    'LinkedIn': ('https://www.linkedin.com/', 'M0 1.146C0 .513.526 0 1.175 0h13.65C15.474 0 16 .513 16 1.146v13.708c0 .633-.526 1.146-1.175 1.146H1.175C.526 16 0 15.487 0 14.854zm4.943 12.248V6.169H2.542v7.225zm-1.2-8.212c.837 0 1.358-.554 1.358-1.248-.015-.709-.52-1.248-1.342-1.248S2.4 3.226 2.4 3.934c0 .694.521 1.248 1.327 1.248zm4.908 8.212V9.359c0-.216.016-.432.08-.586.173-.431.568-.878 1.232-.878.869 0 1.216.662 1.216 1.634v3.865h2.401V9.25c0-2.22-1.184-3.252-2.764-3.252-1.274 0-1.845.7-2.165 1.193v.025h-.016l.016-.025V6.169h-2.4c.03.678 0 7.225 0 7.225z'),
}


def icon(name):
    return f'<svg class="icon" viewBox="0 0 64 64" aria-hidden="true">{ICONS[name]}</svg>'


def picture(name, w, h, alt, lazy=True, cls=''):
    c = f' class="{cls}"' if cls else ''
    load = ' loading="lazy"' if lazy else ''
    return f'''<picture{c}>
  <source srcset="img/{name}.avif" type="image/avif">
  <img src="img/{name}.jpg" width="{w}" height="{h}" alt="{alt}"{load}>
</picture>'''


def pad(text, n):
    return re.sub(r'(?m)^(?=.)', ' ' * n, text).lstrip()


# ---------------------------------------------------------------- content

NAV = [('home', 'Home'), ('about', 'About'), ('why-us', 'Why'), ('practicing-areas', 'Practice Areas'),
       ('attorneys', 'Attorneys'), ('testimonials', 'Testimonials'), ('contact', 'Contact')]

VALUES = [
    ('jury', 'Group of Lawyers', 'Three attorneys share one office. Whoever you meet first stays on your case until it is closed.'),
    ('book', 'No One is Above The Law', 'We act for tenants, employees and shop owners, also when the other side is a bank or a city.'),
    ('courthouse', 'Hall of Justice', 'Most cases settle. If yours does not, the attorney who knows your file argues it in court.'),
]

REASONS = [
    ('Property &amp; Business Law', [
        'One attorney reads your lease, contract or purchase agreement from the first page to the last.',
        'You get a marked copy with three lists: what is fine, what to change and what to refuse. Most reviews are ready in five working days, for a fixed fee.']),
    ('Family Law', [
        'We look for an agreement first, because it is faster, cheaper and easier on children than a hearing. If the talks fail, the same attorney takes your case to court.']),
    ('Commercial Litigation', [
        'An unpaid invoice or a broken deal starts with a firm letter. Before we file anything, you get an estimate of the cost, the time and the chances, so you can decide with open eyes.']),
    ('Injury Compensation', [
        'We work for a share of the result. If we recover nothing, you owe us no fee. We deal with the insurer and collect the records while you get well.']),
]

# picture strip: file, title, id of the practice area it leads to
CARDS = [
    ('criminal', 'Criminal Law', 'criminal', 'Person with dark hair and a grey hoodie, seen from behind'),
    ('financial', 'Financial Law', 'financial', 'Hand with a gold watch in front of a navy suit'),
    ('civil', 'Civil Rights', 'civil', 'United States flag on a white pole'),
    ('property', 'Property Law', 'estate', 'Old office building with a rounded corner, seen from the street'),
    ('family', 'Family Law', 'family', 'Adult and child walking hand in hand, seen from behind'),
    ('state', 'State Laws', 'state', 'Stone stairs between tall columns'),
    ('immigration', 'Immigration Laws', 'immigration', 'Traveller with a suitcase on a moving walkway'),
]

AREAS = [
    ('criminal', 'handcuffs', 'Criminal Law', 'Person with dark hair and a grey hoodie, seen from behind', [
        'An arrest or a letter from the police is frightening. Say as little as possible and call us first, before any interview.',
        'We read the police report, check how the evidence was gathered and talk with the prosecutor early. Many cases get smaller, or end, before trial.',
        'If yours goes to court, the attorney you already know stands beside you.']),
    ('financial', 'wallet', 'Financial Law', 'Tax form, calculator and pen on a black table', [
        'When money is disputed, the papers decide. We read them the way an auditor does.',
        'We defend people accused of fraud or tax offenses, and we act for investors and partners who were misled.',
        'You get a timeline of all payments on one page, so that a judge can follow it too.']),
    ('cyber', 'laptop', 'Cyber Crime Law', 'Hand on the keyboard of a laptop in dim light', [
        'A seized laptop, a hacked account, a threat online: these cases move fast, and evidence disappears.',
        'We act for people who are accused and for people who were harmed.',
        'The first step is always the same. Change nothing, delete nothing, and let us secure a copy.']),
    ('estate', 'house', 'Real Estate Law', 'Porch of an old wooden house with carved columns and stairs', [
        'Buying, selling, renting, or arguing about a fence: in this city every square foot counts.',
        'We check the title, the disclosures and the contract before you sign, and we stay with you until you have the keys.',
        'For tenants and owners we answer notices, negotiate repairs and appear at hearings.']),
    ('family', 'family', 'Family Law', 'Child and adult holding hands, seen from behind', [
        'Divorce, custody and support touch everything at once: the children, the home and the money.',
        'We take the questions one at a time, beginning with the children.',
        'Adoptions, name changes and agreements before marriage are the happier part of this work, and we do those as well.']),
    ('civil', 'scales', 'Civil Rights', 'United States flag on a white pole', [
        'Your employer, your landlord and the police all have to follow the law.',
        'We look into unfair dismissal, discrimination and the use of force, and we tell you early whether the facts are strong enough.',
        'Deadlines are short, in claims against a public office often only six months. Please do not wait.']),
    ('state', 'capitol', 'State Laws', 'Stone stairs between tall columns', [
        'California has rules of its own for wages, rent, privacy and small business licenses.',
        'We tell you which of them apply to you, apply for permits and answer letters from state offices.',
        'When an office says no, we file the appeal and appear at the hearing.']),
    ('immigration', 'passport', 'Immigration Laws', 'Traveller with a suitcase on a moving walkway', [
        'We prepare visas, green cards and citizenship applications, for one person or for a whole family.',
        'You get a list of papers in plain words, and we check every page before it goes out.',
        'If you already have a hearing date, call us today. There is often more to be done than the letter suggests.']),
]

TEAM = [
    ('richard-wilson', 'Richard Wilson', 'Family Lawyer', 'Portrait of Richard Wilson in a navy suit in front of a white brick wall',
     '415-555-0143', 'richard@example.com', 'Family, immigration', 'English, Spanish', [
         'Richard Wilson founded the firm in 2004. The first office was one room above a print shop, and the first client was the printer.',
         'Richard has settled several hundred divorces and custody cases, most of them without a hearing. On Tuesday evenings the office stays open for parents who cannot come during the day.']),
    ('steve-white', 'Steve White', 'Financial Lawyer', 'Portrait of Steve White with glasses and a dark blazer',
     '415-555-0144', 'steve@example.com', 'Financial, criminal, cyber crime', 'English', [
         'Steve White spent nine years as a prosecutor, first with theft and assault, then with fraud. Since 2013 Steve has stood on the other side of the room.',
         'Steve reads bank statements the way other people read novels, and writes the one-page timelines our clients take into court.']),
    ('ryan-david', 'Ryan David', 'Business Lawyer', 'Portrait of Ryan David in a dark suit and a pale shirt',
     '415-555-0145', 'ryan@example.com', 'Business, real estate, civil rights, state laws, injury', 'English, Tagalog', [
         'Ryan David joined the firm in 2018 after five years in the legal team of a housing charity.',
         'Shop owners come to Ryan with leases, partners with broken agreements, and tenants with letters from their landlord. All of them get the same first question: what would a good result look like?']),
]

QUOTES = [
    ('john-smith', 'John Smith', 'Furniture maker', 'I brought a lease I did not understand and went home with three sentences to send to my landlord. The rent went down, and I still have my workshop.'),
    ('EP', 'Elaine Porter', 'Bakery owner', 'My business partner stopped answering, and so did the bank. Ryan David had both at one table within two weeks. The bakery is open, and it is mine.'),
]

SERVICE = [
    ('wallet', 'Clear Fees', 'You get the price in writing before we start: a fixed fee, an hourly rate or a share of the result.'),
    ('book', 'Plain Answers', 'Every letter from the court reaches you with a short note: what it means and what to do next.'),
    ('courthouse', 'Close to the Courts', 'Our office is a short walk from the Civic Center, so a hearing and a meeting fit into one morning.'),
    ('family', 'Time for Families', 'On Tuesdays we stay open until 8 pm, and children are welcome in the waiting room.'),
    ('letter', 'Quick Replies', 'You hear from an attorney, not from a call center, within one working day.'),
    ('laptop', 'Files Kept Safe', 'Your documents go into an encrypted folder. Nothing about your case travels as an attachment.'),
]

# ---------------------------------------------------------------- parts

def dots(target, labels):
    out = []
    for i, label in enumerate(labels):
        on = ' class="active" aria-current="true"' if i == 0 else ''
        out.append(f'<button type="button" data-bs-target="#{target}" data-bs-slide-to="{i}" aria-label="{label}"{on}></button>')
    return '<div class="carousel-indicators">\n  ' + '\n  '.join(out) + '\n</div>'


def arrow(target, way, label):
    d = 'M15 4 7 12l8 8' if way == 'prev' else 'm9 4 8 8-8 8'
    return f'''<button class="arrow arrow-{way}" type="button" data-bs-target="#{target}" data-bs-slide="{way}" aria-label="{label}">
  <svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>
</button>'''


def heading(title, text, light=False):
    c = ' on-dark' if light else ''
    return f'''<div class="section-head{c}">
  <h2>{title}</h2>
  <p>{text}</p>
</div>'''


def item(name, title, text):
    return f'''<div class="note">
  <span class="ring">{icon(name)}</span>
  <div>
    <h3>{title}</h3>
    <p>{text}</p>
  </div>
</div>'''


nav = '\n'.join(
    f'<li class="nav-item"><a class="nav-link{" active" if i == 0 else ""}" href="#section-{k}">{t}</a></li>'
    for i, (k, t) in enumerate(NAV))

reasons = '\n'.join(f'''<details class="accordion-item" name="reasons"{" open" if i == 0 else ""}>
  <summary class="accordion-header">{t}<span class="sign" aria-hidden="true"></span></summary>
  <div class="accordion-body">
    {pad(chr(10).join(f"<p>{p}</p>" for p in ps), 4)}
  </div>
</details>''' for i, (t, ps) in enumerate(REASONS))

cards = '\n'.join(f'''<div class="carousel-item{" active" if i == 0 else ""}">
  <a class="strip-link" href="#area-{to}">
    {pad(picture("card-" + f, 960, 640, alt), 4)}
    <span class="strip-text"><strong>{t}</strong> <span>Read More</span></span>
  </a>
</div>''' for i, (f, t, to, alt) in enumerate(CARDS))

areas = '\n'.join(f'''<div class="carousel-item{" active" if i == 0 else ""}">
  <article class="area" id="area-{k}">
    {pad(picture("area-" + k, 900, 1000, alt, cls="area-photo"), 4)}
    <div class="area-text">
      {icon(ic)}
      <h3>{t}</h3>
      {pad(chr(10).join(f"<p>{p}</p>" for p in ps), 6)}
    </div>
  </article>
</div>''' for i, (k, ic, t, alt, ps) in enumerate(AREAS))

team = '\n'.join(f'''<article class="lawyer">
  {pad(picture(k, 480, 480, alt), 2)}
  <h3>{n}</h3>
  <p>{r}</p>
  <button class="link-button" type="button" data-bs-toggle="dialog" data-bs-target="#bio-{k}" aria-label="Read full bio of {n}">Read Full Bio</button>
</article>''' for k, n, r, alt, *_ in TEAM)

bios = '\n\n'.join(f'''<dialog class="dialog bio" id="bio-{k}" aria-labelledby="bio-{k}-name">
  <button class="bio-close" type="button" data-bs-dismiss="dialog" aria-label="Close">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 5 14 14M19 5 5 19"/></svg>
  </button>
  <div class="dialog-body">
    <div class="bio-top">
      {pad(picture(k, 480, 480, alt), 6)}
      <div>
        <h2 id="bio-{k}-name">{n}</h2>
        <p>{r}</p>
      </div>
    </div>
    {pad(chr(10).join(f"<p>{p}</p>" for p in ps), 4)}
    <dl>
      <div><dt>Practice areas</dt><dd>{work}</dd></div>
      <div><dt>Languages</dt><dd>{lang}</dd></div>
      <div><dt>Phone</dt><dd><a href="tel:+1{tel.replace("-", "")}">{tel}</a></dd></div>
      <div><dt>Email</dt><dd><a href="mailto:{mail}">{mail}</a></dd></div>
    </dl>
  </div>
</dialog>''' for k, n, r, alt, tel, mail, work, lang, ps in TEAM)


def quote(i, k, n, job, text):
    face = pad(picture(k, 480, 480, f'Portrait of {n}'), 2) if k != 'EP' else f'<span class="initials" aria-hidden="true">{k}</span>'
    return f'''<figure class="carousel-item quote{" active" if i == 0 else ""}">
  {face}
  <div>
    <blockquote><p>&ldquo;{text}&rdquo;</p></blockquote>
    <figcaption><cite>{n}</cite> {job}</figcaption>
  </div>
</figure>'''


quotes = '\n'.join(quote(i, *q) for i, q in enumerate(QUOTES))
values = '\n'.join(item(*v) for v in VALUES)
service = '\n'.join(item(*v) for v in SERVICE)
social = '\n'.join(f'<li><a href="{u}" aria-label="{n}"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="{d}"/></svg></a></li>' for n, (u, d) in SOCIAL.items())

FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='12' fill='%231d82ff'/%3E%3Cpath d='M23 14v34h20' fill='none' stroke='%23fff' stroke-width='6'/%3E%3C/svg%3E"

PAGE = f'''<!doctype html>
<html lang="en" data-bs-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Law | The law firm for families and small businesses</title>
  <meta name="description" content="Law is a San Francisco firm of three attorneys for family, criminal, financial, property and civil rights cases. The first 30 minutes are free.">
  <meta name="theme-color" content="#000000">
  <link rel="icon" href="{FAVICON}">
  <link rel="preload" as="font" type="font/woff2" href="assets/fonts/montserrat-latin-wght-normal.woff2" crossorigin>
  <!-- Bootstrap 6, bundled in assets/vendor/bootstrap6. The import map tells the scripts where to find it. -->
  <link rel="stylesheet" href="assets/vendor/bootstrap6/css/bootstrap.min.css">
  <script type="importmap">{{"imports": {{"bootstrap": "./assets/vendor/bootstrap6/js/bootstrap.bundle.min.js"}}}}</script>
  <link rel="stylesheet" href="assets/css/base.css">
  <link rel="stylesheet" href="assets/css/style.css">
</head>
<body data-bs-spy="scroll" data-bs-target="#siteNav" data-bs-top-margin="30%">
  <a class="skip visually-hidden-focusable" href="#main">Skip to main content</a>

  <!-- ============ Navigation. Turns white after the first scroll; below 1024 px it opens as a drawer ============ -->
  <header class="site-header">
    <nav class="site-nav wrap lg:navbar-expand" id="siteNav" aria-label="Main">
      <a class="brand" href="#section-home">Law</a>
      <button class="menu-btn" type="button" data-bs-toggle="drawer" data-bs-target="#navDrawer" aria-controls="navDrawer" aria-label="Open menu">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>
      </button>
      <dialog class="drawer drawer-end nav-drawer" tabindex="-1" id="navDrawer" aria-label="Menu">
        <div class="drawer-header">
          <p class="drawer-title">Law</p>
          <button class="menu-btn" type="button" data-bs-dismiss="drawer" aria-label="Close menu">
            <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 5 14 14M19 5 5 19"/></svg>
          </button>
        </div>
        <div class="drawer-body">
          <ul class="nav navbar-nav">
            {pad(nav, 12)}
          </ul>
        </div>
      </dialog>
    </nav>
  </header>

  <main id="main">
    <!-- ============ Cover ============ -->
    <section class="cover" id="section-home">
      <picture class="backdrop">
        <source media="(width < 768px)" srcset="img/hero-phone.avif" type="image/avif">
        <source media="(width < 768px)" srcset="img/hero-phone.jpg">
        <source srcset="img/hero.avif" type="image/avif">
        <img src="img/hero.jpg" width="1920" height="1280" alt="" fetchpriority="high">
      </picture>
      <div class="wrap">
        <div class="cover-text">
          <h1>The Law Firm</h1>
          <p>Clear advice for families and small businesses in San Francisco.</p>
          <a class="btn-outline theme-inverse btn-square btn-large" href="#section-contact">Free Consultation</a>
        </div>
      </div>
    </section>

    <!-- ============ Who We Are ============ -->
    <section class="section clip" id="section-about">
      <div class="wrap about">
        <div class="lead-text">
          <h2>Who We Are</h2>
          <p>Law is a small firm in San Francisco. Since 2004 we have helped families, tenants and shop owners with the kind of trouble that keeps people awake: a charge, a divorce, a contract that went wrong.</p>
          <p>We start with a free conversation of 30 minutes. You tell us what happened, we tell you where you stand, and you decide what comes next. If you do not need a lawyer, we say so.</p>
        </div>
        <div class="pair">
          {pad(picture("flag", 960, 720, "United States flag on a white pole against a pale sky", cls="pair-large"), 10)}
          {pad(picture("suit", 960, 600, "Hand with a gold watch in front of a navy suit", cls="pair-small"), 10)}
        </div>
      </div>
    </section>

    <!-- ============ Three short texts with icons ============ -->
    <section class="section section-tight tint" aria-label="What we stand for">
      <div class="wrap notes notes-centered">
        {pad(values, 8)}
      </div>
    </section>

    <!-- ============ Free Consultation ============ -->
    <section class="banner" aria-labelledby="consultation">
      {pad(picture("consultation", 1920, 960, "", cls="backdrop"), 6)}
      <div class="wrap">
        <h2 id="consultation">Free Consultation</h2>
        <p>Thirty minutes with an attorney, in the office or by phone. Bring your papers and your questions. It commits you to nothing.</p>
        <a class="btn-outline theme-inverse btn-square" href="#section-contact">Get Started</a>
      </div>
    </section>

    <!-- ============ Why Us ============ -->
    <section class="section clip" id="section-why-us">
      <div class="wrap">
        {pad(heading("Why Us", "Most clients come to us because a friend sent them. They stay because they always know what is happening. This is how we work in the four areas we are asked about most."), 8)}
        <div class="why">
          <div class="pair pair-left">
            {pad(picture("columns", 960, 720, "United States flag in front of a building with white columns", cls="pair-large"), 12)}
            {pad(picture("cuffs", 960, 720, "Hands at the sleeve of a dark jacket", cls="pair-small"), 12)}
          </div>
          <div class="accordion">
            {pad(reasons, 12)}
          </div>
        </div>
      </div>
    </section>

    <!-- ============ Picture strip. Each picture opens its practice area below ============ -->
    <section class="carousel strip" id="strip" data-bs-ends="stop" data-bs-autoplay="false" aria-roledescription="carousel" aria-label="Practice areas in pictures">
      <div class="carousel-inner" tabindex="0" role="group" aria-label="Pictures">
        {pad(cards, 8)}
      </div>
      <div class="controls">
        {pad(arrow("strip", "prev", "Previous picture"), 8)}
        {pad(dots("strip", [t for _, t, _, _ in CARDS]), 8)}
        {pad(arrow("strip", "next", "Next picture"), 8)}
      </div>
    </section>

    <!-- ============ Practice Areas ============ -->
    <section class="section half-tint" id="section-practicing-areas">
      <div class="wrap">
        {pad(heading("Practice Areas", "We take the cases we know well and pass on the rest to people we trust. These are the eight areas we work in every week."), 8)}
        <div class="carousel areas" id="areas" data-bs-ends="wrap" data-bs-autoplay="false" role="group" aria-roledescription="carousel" aria-label="Practice areas">
          <div class="carousel-inner" tabindex="0" role="group" aria-label="Areas">
            {pad(areas, 12)}
          </div>
          <div class="controls">
            {pad(arrow("areas", "prev", "Previous area"), 12)}
            {pad(dots("areas", [a[2] for a in AREAS]), 12)}
            {pad(arrow("areas", "next", "Next area"), 12)}
          </div>
        </div>
      </div>
    </section>

    <!-- ============ Attorneys. The full texts are in the dialogs at the end of the page ============ -->
    <section class="section slate" id="section-attorneys">
      {pad(picture("flag-wide", 1920, 1167, "", cls="backdrop"), 6)}
      <div class="wrap">
        {pad(heading("Attorneys", "Three attorneys, one office. You can call each of them directly, and the one you meet has read your file before you sit down.", True), 8)}
        <div class="lawyers">
          {pad(team, 10)}
        </div>
      </div>
    </section>

    <!-- ============ Testimonials ============ -->
    <section class="section" id="section-testimonials">
      <div class="wrap">
        {pad(heading("Happy Clients", "We asked two of them what they would tell a friend. Both agreed to be quoted here with their names."), 8)}
        <div class="carousel quotes" id="quotes" data-bs-ends="wrap" data-bs-autoplay="false" role="group" aria-roledescription="carousel" aria-label="What clients say">
          <div class="carousel-inner" tabindex="0" role="group" aria-label="Quotes">
            {pad(quotes, 12)}
          </div>
          {pad(dots("quotes", [f"Quote from {q[1]}" for q in QUOTES]), 10)}
        </div>
      </div>
    </section>

    <!-- ============ Six short texts with icons ============ -->
    <section class="section tint" aria-label="What you can expect">
      <div class="wrap notes notes-blue">
        {pad(service, 8)}
      </div>
    </section>

    <!-- ============ Contact ============ -->
    <section class="section" id="section-contact">
      <div class="wrap">
        {pad(heading("Get In Touch", "Tell us in a few lines what it is about. We answer within one working day. Please leave out confidential details until we have spoken."), 8)}
        <div class="contact">
          <!-- Connect your server in initDemoForms(), assets/js/base.js -->
          <form data-demo-form="Demo: nothing was sent." data-bs-validate novalidate>
            <div>
              <label class="form-label" for="name">Name</label>
              <input type="text" class="form-control" id="name" name="name" autocomplete="name" required aria-describedby="nameError">
              <p class="invalid-feedback" id="nameError">Please enter your name.</p>
            </div>
            <div>
              <label class="form-label" for="email">Email</label>
              <input type="email" class="form-control" id="email" name="email" autocomplete="email" required aria-describedby="emailError">
              <p class="invalid-feedback" id="emailError">Please enter an email address such as name@example.com.</p>
            </div>
            <div class="wide">
              <label class="form-label" for="message">Message</label>
              <textarea class="form-control" id="message" name="message" rows="8" required aria-describedby="messageError"></textarea>
              <p class="invalid-feedback" id="messageError">Please write a short message.</p>
            </div>
            <div class="wide">
              <button class="btn-outline theme-secondary btn-square" type="submit">Send Message</button>
              <p class="form-done" role="status" data-form-done></p>
            </div>
          </form>
          <dl class="details">
            <div><dt>Email</dt><dd><a href="mailto:hello@example.com">hello@example.com</a></dd></div>
            <div><dt>Phone</dt><dd><a href="tel:+14155550142">415-555-0142</a></dd></div>
            <div><dt>Fax</dt><dd>415-555-0149</dd></div>
            <div><dt>Address</dt><dd>580 Larkspur Street, 4th Floor<br>San Francisco, CA 94102</dd></div>
            <div><dt>Hours</dt><dd>Monday to Friday 9 am to 6 pm<br>Tuesday until 8 pm</dd></div>
          </dl>
        </div>
      </div>
    </section>
  </main>

  <!-- ============ Footer ============ -->
  <footer class="site-footer tint">
    <div class="wrap">
      <ul class="social">
        {pad(social, 8)}
      </ul>
      <p>&copy; <span data-year>2026</span> <a href="#section-home">Law</a>. All rights reserved. Designed by <a href="https://uicookies.com/">uiCookies</a>. Demo images: Unsplash</p>
    </div>
  </footer>

  <!-- ============ Attorney bios ============ -->
  {pad(bios, 2)}

  <script type="module" src="assets/js/main.js"></script>
</body>
</html>
'''

(HERE / 'index.html').write_text(PAGE)
print('index.html', len(PAGE) // 1024, 'KB')
