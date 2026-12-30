"""Writes the HTML pages of Primex. Run: python3 build.py"""
import html
import pathlib
import re
from PIL import Image

ROOT = pathlib.Path(__file__).parent
ICONS = {
    "rss": "<path d=\"M2 0a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V2a2 2 0 0 0-2-2zm1.5 2.5c5.523 0 10 4.477 10 10a1 1 0 1 1-2 0 8 8 0 0 0-8-8 1 1 0 0 1 0-2m0 4a6 6 0 0 1 6 6 1 1 0 1 1-2 0 4 4 0 0 0-4-4 1 1 0 0 1 0-2m.5 7a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3\"/>",
    "facebook": "<path d=\"M16 8.049c0-4.446-3.582-8.05-8-8.05C3.58 0-.002 3.603-.002 8.05c0 4.017 2.926 7.347 6.75 7.951v-5.625h-2.03V8.05H6.75V6.275c0-2.017 1.195-3.131 3.022-3.131.876 0 1.791.157 1.791.157v1.98h-1.009c-.993 0-1.303.621-1.303 1.258v1.51h2.218l-.354 2.326H9.25V16c3.824-.604 6.75-3.934 6.75-7.951\"/>",
    "bluesky": "<path d=\"M3.468 1.948C5.303 3.325 7.276 6.118 8 7.616c.725-1.498 2.698-4.29 4.532-5.668C13.855.955 16 .186 16 2.632c0 .489-.28 4.105-.444 4.692-.572 2.04-2.653 2.561-4.504 2.246 3.236.551 4.06 2.375 2.281 4.2-3.376 3.464-4.852-.87-5.23-1.98-.07-.204-.103-.3-.103-.218 0-.081-.033.014-.102.218-.379 1.11-1.855 5.444-5.231 1.98-1.778-1.825-.955-3.65 2.28-4.2-1.85.315-3.932-.205-4.503-2.246C.28 6.737 0 3.12 0 2.632 0 .186 2.145.955 3.468 1.948\"/>",
    "instagram": "<path d=\"M8 0C5.829 0 5.556.01 4.703.048 3.85.088 3.269.222 2.76.42a3.9 3.9 0 0 0-1.417.923A3.9 3.9 0 0 0 .42 2.76C.222 3.268.087 3.85.048 4.7.01 5.555 0 5.827 0 8.001c0 2.172.01 2.444.048 3.297.04.852.174 1.433.372 1.942.205.526.478.972.923 1.417.444.445.89.719 1.416.923.51.198 1.09.333 1.942.372C5.555 15.99 5.827 16 8 16s2.444-.01 3.298-.048c.851-.04 1.434-.174 1.943-.372a3.9 3.9 0 0 0 1.416-.923c.445-.445.718-.891.923-1.417.197-.509.332-1.09.372-1.942C15.99 10.445 16 10.173 16 8s-.01-2.445-.048-3.299c-.04-.851-.175-1.433-.372-1.941a3.9 3.9 0 0 0-.923-1.417A3.9 3.9 0 0 0 13.24.42c-.51-.198-1.092-.333-1.943-.372C10.443.01 10.172 0 7.998 0zm-.717 1.442h.718c2.136 0 2.389.007 3.232.046.78.035 1.204.166 1.486.275.373.145.64.319.92.599s.453.546.598.92c.11.281.24.705.275 1.485.039.843.047 1.096.047 3.231s-.008 2.389-.047 3.232c-.035.78-.166 1.203-.275 1.485a2.5 2.5 0 0 1-.599.919c-.28.28-.546.453-.92.598-.28.11-.704.24-1.485.276-.843.038-1.096.047-3.232.047s-2.39-.009-3.233-.047c-.78-.036-1.203-.166-1.485-.276a2.5 2.5 0 0 1-.92-.598 2.5 2.5 0 0 1-.6-.92c-.109-.281-.24-.705-.275-1.485-.038-.843-.046-1.096-.046-3.233s.008-2.388.046-3.231c.036-.78.166-1.204.276-1.486.145-.373.319-.64.599-.92s.546-.453.92-.598c.282-.11.705-.24 1.485-.276.738-.034 1.024-.044 2.515-.045zm4.988 1.328a.96.96 0 1 0 0 1.92.96.96 0 0 0 0-1.92m-4.27 1.122a4.109 4.109 0 1 0 0 8.217 4.109 4.109 0 0 0 0-8.217m0 1.441a2.667 2.667 0 1 1 0 5.334 2.667 2.667 0 0 1 0-5.334\"/>",
    "youtube": "<path d=\"M8.051 1.999h.089c.822.003 4.987.033 6.11.335a2.01 2.01 0 0 1 1.415 1.42c.101.38.172.883.22 1.402l.01.104.022.26.008.104c.065.914.073 1.77.074 1.957v.075c-.001.194-.01 1.108-.082 2.06l-.008.105-.009.104c-.05.572-.124 1.14-.235 1.558a2.01 2.01 0 0 1-1.415 1.42c-1.16.312-5.569.334-6.18.335h-.142c-.309 0-1.587-.006-2.927-.052l-.17-.006-.087-.004-.171-.007-.171-.007c-1.11-.049-2.167-.128-2.654-.26a2.01 2.01 0 0 1-1.415-1.419c-.111-.417-.185-.986-.235-1.558L.09 9.82l-.008-.104A31 31 0 0 1 0 7.68v-.123c.002-.215.01-.958.064-1.778l.007-.103.003-.052.008-.104.022-.26.01-.104c.048-.519.119-1.023.22-1.402a2.01 2.01 0 0 1 1.415-1.42c.487-.13 1.544-.21 2.654-.26l.17-.007.172-.006.086-.003.171-.007A100 100 0 0 1 7.858 2zM6.4 5.209v4.818l4.157-2.408z\"/>",
    "linkedin": "<path d=\"M0 1.146C0 .513.526 0 1.175 0h13.65C15.474 0 16 .513 16 1.146v13.708c0 .633-.526 1.146-1.175 1.146H1.175C.526 16 0 15.487 0 14.854zm4.943 12.248V6.169H2.542v7.225zm-1.2-8.212c.837 0 1.358-.554 1.358-1.248-.015-.709-.52-1.248-1.342-1.248S2.4 3.226 2.4 3.934c0 .694.521 1.248 1.327 1.248zm4.908 8.212V9.359c0-.216.016-.432.08-.586.173-.431.568-.878 1.232-.878.869 0 1.216.662 1.216 1.634v3.865h2.401V9.25c0-2.22-1.184-3.252-2.764-3.252-1.274 0-1.845.7-2.165 1.193v.025h-.016l.016-.025V6.169h-2.4c.03.678 0 7.225 0 7.225z\"/>",
    "pinterest": "<path d=\"M8 0a8 8 0 0 0-2.915 15.452c-.07-.633-.134-1.606.027-2.297.146-.625.938-3.977.938-3.977s-.239-.479-.239-1.187c0-1.113.645-1.943 1.448-1.943.682 0 1.012.512 1.012 1.127 0 .686-.437 1.712-.663 2.663-.188.796.4 1.446 1.185 1.446 1.422 0 2.515-1.5 2.515-3.664 0-1.915-1.377-3.254-3.342-3.254-2.276 0-3.612 1.707-3.612 3.471 0 .688.265 1.425.595 1.826a.24.24 0 0 1 .056.23c-.061.252-.196.796-.222.907-.035.146-.116.177-.268.107-1-.465-1.624-1.926-1.624-3.1 0-2.523 1.834-4.84 5.286-4.84 2.775 0 4.932 1.977 4.932 4.62 0 2.757-1.739 4.976-4.151 4.976-.811 0-1.573-.421-1.834-.919l-.498 1.902c-.181.695-.669 1.566-.995 2.097A8 8 0 1 0 8 0\"/>",
    "person": "<path d=\"M3 14s-1 0-1-1 1-4 6-4 6 3 6 4-1 1-1 1zm5-6a3 3 0 1 0 0-6 3 3 0 0 0 0 6\"/>",
    "envelope": "<path d=\"M.05 3.555A2 2 0 0 1 2 2h12a2 2 0 0 1 1.95 1.555L8 8.414zM0 4.697v7.104l5.803-3.558zM6.761 8.83l-6.57 4.027A2 2 0 0 0 2 14h12a2 2 0 0 0 1.808-1.144l-6.57-4.027L8 9.586zm3.436-.586L16 11.801V4.697z\"/>",
    "phone": "<path fill-rule=\"evenodd\" d=\"M1.885.511a1.745 1.745 0 0 1 2.61.163L6.29 2.98c.329.423.445.974.315 1.494l-.547 2.19a.68.68 0 0 0 .178.643l2.457 2.457a.68.68 0 0 0 .644.178l2.189-.547a1.75 1.75 0 0 1 1.494.315l2.306 1.794c.829.645.905 1.87.163 2.611l-1.034 1.034c-.74.74-1.846 1.065-2.877.702a18.6 18.6 0 0 1-7.01-4.42 18.6 18.6 0 0 1-4.42-7.009c-.362-1.03-.037-2.137.703-2.877z\"/>",
    "doc": "<path d=\"M9.293 0H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2V4.707A1 1 0 0 0 13.707 4L10 .293A1 1 0 0 0 9.293 0M9.5 3.5v-2l3 3h-2a1 1 0 0 1-1-1M4.5 9a.5.5 0 0 1 0-1h7a.5.5 0 0 1 0 1zM4 10.5a.5.5 0 0 1 .5-.5h7a.5.5 0 0 1 0 1h-7a.5.5 0 0 1-.5-.5m.5 2.5a.5.5 0 0 1 0-1h4a.5.5 0 0 1 0 1z\"/>",
    "file": "<path d=\"M5 4a.5.5 0 0 0 0 1h6a.5.5 0 0 0 0-1zm-.5 2.5A.5.5 0 0 1 5 6h6a.5.5 0 0 1 0 1H5a.5.5 0 0 1-.5-.5M5 8a.5.5 0 0 0 0 1h6a.5.5 0 0 0 0-1zm0 2a.5.5 0 0 0 0 1h3a.5.5 0 0 0 0-1z\"/> <path d=\"M2 2a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2zm10-1H4a1 1 0 0 0-1 1v12a1 1 0 0 0 1 1h8a1 1 0 0 0 1-1V2a1 1 0 0 0-1-1\"/>",
    "search": "<path d=\"M11.742 10.344a6.5 6.5 0 1 0-1.397 1.398h-.001q.044.06.098.115l3.85 3.85a1 1 0 0 0 1.415-1.414l-3.85-3.85a1 1 0 0 0-.115-.1zM12 6.5a5.5 5.5 0 1 1-11 0 5.5 5.5 0 0 1 11 0\"/>",
    "left": "<path fill-rule=\"evenodd\" d=\"M11.354 1.646a.5.5 0 0 1 0 .708L5.707 8l5.647 5.646a.5.5 0 0 1-.708.708l-6-6a.5.5 0 0 1 0-.708l6-6a.5.5 0 0 1 .708 0\"/>",
    "right": "<path fill-rule=\"evenodd\" d=\"M4.646 1.646a.5.5 0 0 1 .708 0l6 6a.5.5 0 0 1 0 .708l-6 6a.5.5 0 0 1-.708-.708L10.293 8 4.646 2.354a.5.5 0 0 1 0-.708\"/>",
    "double-left": "<path fill-rule=\"evenodd\" d=\"M8.354 1.646a.5.5 0 0 1 0 .708L2.707 8l5.647 5.646a.5.5 0 0 1-.708.708l-6-6a.5.5 0 0 1 0-.708l6-6a.5.5 0 0 1 .708 0\"/> <path fill-rule=\"evenodd\" d=\"M12.354 1.646a.5.5 0 0 1 0 .708L6.707 8l5.647 5.646a.5.5 0 0 1-.708.708l-6-6a.5.5 0 0 1 0-.708l6-6a.5.5 0 0 1 .708 0\"/>",
    "double-right": "<path fill-rule=\"evenodd\" d=\"M3.646 1.646a.5.5 0 0 1 .708 0l6 6a.5.5 0 0 1 0 .708l-6 6a.5.5 0 0 1-.708-.708L9.293 8 3.646 2.354a.5.5 0 0 1 0-.708\"/> <path fill-rule=\"evenodd\" d=\"M7.646 1.646a.5.5 0 0 1 .708 0l6 6a.5.5 0 0 1 0 .708l-6 6a.5.5 0 0 1-.708-.708L13.293 8 7.646 2.354a.5.5 0 0 1 0-.708\"/>",
    "quote": "<path d=\"M12 12a1 1 0 0 0 1-1V8.558a1 1 0 0 0-1-1h-1.388q0-.527.062-1.054.093-.558.31-.992t.559-.683q.34-.279.868-.279V3q-.868 0-1.52.372a3.3 3.3 0 0 0-1.085.992 4.9 4.9 0 0 0-.62 1.458A7.7 7.7 0 0 0 9 7.558V11a1 1 0 0 0 1 1zm-6 0a1 1 0 0 0 1-1V8.558a1 1 0 0 0-1-1H4.612q0-.527.062-1.054.094-.558.31-.992.217-.434.559-.683.34-.279.868-.279V3q-.868 0-1.52.372a3.3 3.3 0 0 0-1.085.992 4.9 4.9 0 0 0-.62 1.458A7.7 7.7 0 0 0 3 7.558V11a1 1 0 0 0 1 1z\"/>",
    "zoom": "<path fill-rule=\"evenodd\" d=\"M6.5 12a5.5 5.5 0 1 0 0-11 5.5 5.5 0 0 0 0 11M13 6.5a6.5 6.5 0 1 1-13 0 6.5 6.5 0 0 1 13 0\"/> <path d=\"M10.344 11.742q.044.06.098.115l3.85 3.85a1 1 0 0 0 1.415-1.414l-3.85-3.85a1 1 0 0 0-.115-.1 6.5 6.5 0 0 1-1.398 1.4z\"/> <path fill-rule=\"evenodd\" d=\"M6.5 3a.5.5 0 0 1 .5.5V6h2.5a.5.5 0 0 1 0 1H7v2.5a.5.5 0 0 1-1 0V7H3.5a.5.5 0 0 1 0-1H6V3.5a.5.5 0 0 1 .5-.5\"/>",
    "link": "<path d=\"M4.715 6.542 3.343 7.914a3 3 0 1 0 4.243 4.243l1.828-1.829A3 3 0 0 0 8.586 5.5L8 6.086a1 1 0 0 0-.154.199 2 2 0 0 1 .861 3.337L6.88 11.45a2 2 0 1 1-2.83-2.83l.793-.792a4 4 0 0 1-.128-1.287z\"/> <path d=\"M6.586 4.672A3 3 0 0 0 7.414 9.5l.775-.776a2 2 0 0 1-.896-3.346L9.12 3.55a2 2 0 1 1 2.83 2.83l-.793.792c.112.42.155.855.128 1.287l1.372-1.372a3 3 0 1 0-4.243-4.243z\"/>",
    "target": "<path d=\"M8.5.5a.5.5 0 0 0-1 0v.518A7 7 0 0 0 1.018 7.5H.5a.5.5 0 0 0 0 1h.518A7 7 0 0 0 7.5 14.982v.518a.5.5 0 0 0 1 0v-.518A7 7 0 0 0 14.982 8.5h.518a.5.5 0 0 0 0-1h-.518A7 7 0 0 0 8.5 1.018zm-6.48 7A6 6 0 0 1 7.5 2.02v.48a.5.5 0 0 0 1 0v-.48a6 6 0 0 1 5.48 5.48h-.48a.5.5 0 0 0 0 1h.48a6 6 0 0 1-5.48 5.48v-.48a.5.5 0 0 0-1 0v.48A6 6 0 0 1 2.02 8.5h.48a.5.5 0 0 0 0-1zM8 10a2 2 0 1 0 0-4 2 2 0 0 0 0 4\"/>",
    "list": "<path fill-rule=\"evenodd\" d=\"M2.5 12a.5.5 0 0 1 .5-.5h10a.5.5 0 0 1 0 1H3a.5.5 0 0 1-.5-.5m0-4a.5.5 0 0 1 .5-.5h10a.5.5 0 0 1 0 1H3a.5.5 0 0 1-.5-.5m0-4a.5.5 0 0 1 .5-.5h10a.5.5 0 0 1 0 1H3a.5.5 0 0 1-.5-.5\"/>",
    "x": "<path d=\"M2.146 2.854a.5.5 0 1 1 .708-.708L8 7.293l5.146-5.147a.5.5 0 0 1 .708.708L8.707 8l5.147 5.146a.5.5 0 0 1-.708.708L8 8.707l-5.146 5.147a.5.5 0 0 1-.708-.708L7.293 8z\"/>",
    "down": "<path fill-rule=\"evenodd\" d=\"M1.646 4.646a.5.5 0 0 1 .708 0L8 10.293l5.646-5.647a.5.5 0 0 1 .708.708l-6 6a.5.5 0 0 1-.708 0l-6-6a.5.5 0 0 1 0-.708\"/>",
    "short": "<path fill-rule=\"evenodd\" d=\"M4 8a.5.5 0 0 1 .5-.5h5.793L8.146 5.354a.5.5 0 1 1 .708-.708l3 3a.5.5 0 0 1 0 .708l-3 3a.5.5 0 0 1-.708-.708L10.293 8.5H4.5A.5.5 0 0 1 4 8\"/>"
}


# ---------------------------------------------------------------- helpers

def icon(name, cls='icon'):
    box = '3 3 10 9' if name == 'quote' else '0 0 16 16'
    return f'<svg class="{cls}" viewBox="{box}" aria-hidden="true">{ICONS[name]}</svg>'


def pic(name, alt, small=None, cls='', eager=False, sizes='100vw'):
    """AVIF with a JPG for older browsers. small = width of the smaller file."""
    w, h = Image.open(ROOT / 'img' / f'{name}.jpg').size
    # 'low': the picture sits in a closed tab or hidden post, load it early but last
    load = 'fetchpriority="low" decoding="async"' if eager == 'low' else 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    if small:
        def srcset(ext): return f'srcset="img/{name}-{small}.{ext} {small}w, img/{name}.{ext} {w}w" sizes="{sizes}"'
    else:
        def srcset(ext): return f'srcset="img/{name}.{ext}"'
    extra = f' {srcset("jpg")}' if small else ''
    return f'''<picture{c}>
<source type="image/avif" {srcset("avif")}>
<img src="img/{name}.jpg"{extra} width="{w}" height="{h}" alt="{html.escape(alt)}" {load}>
</picture>'''


BLOCK = 'html|head|body|header|nav|main|footer|section|article|aside|div|ul|ol|li|dl|dt|dd|figure|figcaption|form|picture|p|h1|h2|h3|h4|h5|h6|button|a|label|dialog|details|summary|blockquote|svg|g|script|video|audio|span|b|strong'


def tidy(text):
    """Indents line by line, from the open and close tags of each line."""
    out, depth, raw = [], 0, False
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


def tags(items, cls, extra=''):
    return f'<ul class="{cls}"{extra}>\n' + '\n'.join(f'<li>{i}</li>' for i in items) + '\n</ul>'


def paras(*texts):
    return '\n'.join(f'<p>{t}</p>' for t in texts)


# ---------------------------------------------------------------- shared parts

NAV = [
    ('Home', 'index.html'),
    ('About', [('About Us', 'about-us.html'), ('About Me', 'about-me.html')]),
    ('Blog', [('Blog Standard', 'blog.html'), ('Blog Single', 'blog-single.html')]),
    ('Portfolio', [('Portfolio Four Col', 'portfolio-four.html'), ('Portfolio Three Col', 'portfolio-three.html'),
                   ('Portfolio Two Col', 'portfolio-two.html')]),
    ('Pages', [('Job Page', 'job-page.html'), ('Clients Page', 'clients-page.html'), ('FAQ Page', 'faq.html'),
               ('Typography', 'typography.html')]),
    ('Contact', 'contact.html'),
]

SOCIAL = [
    ('rss', 'News feed', 'feed.xml', '#fcab1c; --on-tile: #202020'),
    ('facebook', 'Facebook', 'https://www.facebook.com/', '#3a5ba0'),
    ('bluesky', 'Bluesky', 'https://bsky.app/', '#1b7fa3'),
    ('instagram', 'Instagram', 'https://www.instagram.com/', '#111111'),
    ('youtube', 'YouTube', 'https://www.youtube.com/', '#c4161c'),
    ('pinterest', 'Pinterest', 'https://www.pinterest.com/', '#a8206c'),
    ('linkedin', 'LinkedIn', 'https://www.linkedin.com/', '#1238c4'),
]

FOOTER = [
    ('Customer Care', [('Customer Support', 'index.html#support'), ('Enterprise Plan', 'index.html#plans'), ('Basic Plan', 'index.html#plans'),
                       ('Getting Started', 'faq.html?topic=start'), ('Training', 'portfolio-three.html?filter=training'),
                       ('Support Questions', 'faq.html?topic=support'), ('Write to Us', 'contact.html#contactForm')]),
    ('Information', [('Press', 'about-us.html#downloads'), ('Articles', 'blog-single.html'), ('Clients', 'clients-page.html'),
                     ('Testimonials', 'index.html#testimonials'), ('Jobs', 'job-page.html'), ('Video Clips', 'blog.html#post-video'),
                     ('Blog', 'blog.html')]),
    ('Solutions', [('Contact Center', 'contact.html'), ('Knowledge', 'faq.html'), ('Management', 'about-us.html#team'),
                   ('Shift Handover', 'portfolio-single.html'), ('Performance Metrics', 'index.html#skills')]),
]


def nav_link(label, href, page, cls=''):
    now = ' aria-current="page"' if href == page else ''
    c = [cls] if cls else []
    if now and not cls:
        c.append('active')
    k = f' class="{" ".join(c)}"' if c else ''
    return f'<a{k} href="{href}"{now}>{label}</a>'


def header(page):
    top, drawer = [], []
    for label, target in NAV:
        if isinstance(target, str):
            top.append(f'<li>{nav_link(label, target, page)}</li>')
            drawer.append(f'<li><a href="{target}"{" aria-current=" + chr(34) + "page" + chr(34) if target == page else ""}>{label}</a></li>')
            continue
        inside = any(h == page for _, h in target) or (label == 'Portfolio' and page == 'portfolio-single.html')
        links = '\n'.join(nav_link(t, h, page, 'menu-item') for t, h in target)
        top.append(f'''<li>
<button type="button"{' class="active"' if inside else ''} data-bs-toggle="menu" aria-expanded="false">{label}</button>
<div class="menu">
{links}
</div>
</li>''')
        inner = '\n'.join(f'<li><a href="{h}"{" aria-current=" + chr(34) + "page" + chr(34) if h == page else ""}>{t}</a></li>' for t, h in target)
        drawer.append(f'<li>\n<span class="group">{label}</span>\n<ul>\n{inner}\n</ul>\n</li>')
    return f'''<a class="skip-link" href="#main">Skip to the content</a>

<!-- Navigation bar -->
<header class="site-header on-dark">
<div class="container">
<a class="brand" href="index.html"><img src="img/logo.svg" width="174" height="36" alt="Primex, home"></a>
<nav aria-label="Main">
<ul class="main-nav">
{chr(10).join(top)}
</ul>
</nav>
<button type="button" class="nav-open" data-bs-toggle="drawer" data-bs-target="#navDrawer" aria-controls="navDrawer" aria-label="Open the menu">{icon('list')}</button>
</div>
</header>''', f'''<!-- Menu for phones and tablets -->
<dialog class="drawer drawer-end on-dark" tabindex="-1" id="navDrawer" aria-labelledby="navDrawerLabel">
<div class="drawer-header">
<h2 id="navDrawerLabel">Menu</h2>
<button type="button" class="drawer-close" data-bs-dismiss="drawer" aria-label="Close the menu">{icon('x')}</button>
</div>
<div class="drawer-body">
<nav aria-label="Main, small screens">
<ul class="drawer-nav">
{chr(10).join(drawer)}
</ul>
</nav>
</div>
</dialog>'''


def social(which=None):
    return tags([f'<a href="{u}" style="--tile: {c}" aria-label="{n}">{icon(k)}</a>'
                 for k, n, u, c in SOCIAL if not which or k in which], 'social')


def footer():
    cols = '\n'.join(f'<div>\n<h2>{t}</h2>\n' + tags([f'<a href="{h}">{l}</a>' for l, h in links], 'footer-links') + '\n</div>'
                     for t, links in FOOTER)
    return f'''<!-- Footer -->
<footer class="site-footer on-dark">
<div class="container footer-main">
<div class="footer-about">
<p>Primex plans, builds and looks after the software that small firms run on. Our office is in Milwaukee, and the support line is open day and night.</p>
<h2>Subscribe to newsletter</h2>
<form class="newsletter" data-demo-form data-bs-validate novalidate>
<label class="visually-hidden" for="exampleInputEmail1">Email address</label>
<input type="email" id="exampleInputEmail1" name="email" placeholder="Email" autocomplete="email" required>
<button type="submit" class="btn-solid theme-primary" data-done-text="Thank you">Subscribe</button>
</form>
<p class="newsletter-error">Please enter an email address such as name@example.com.</p>
{social()}
</div>
{cols}
</div>
<div class="copyright">
<div class="container">
<p>Copyright &copy; <span data-year>2026</span> Primex. All rights reserved. Designed by <a href="https://uicookies.com/">uicookies.com</a></p>
</div>
</div>
</footer>'''


def write(page, title, desc, body, cls='inner'):
    top, drawer = header(page)
    text = f'''<!doctype html>
<html lang="en" data-bs-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#171717">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/roboto-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/vendor/bootstrap6/css/bootstrap.min.css">
<link rel="stylesheet" href="assets/css/base.css">
<link rel="stylesheet" href="assets/css/style.css">
<script type="importmap">{{"imports": {{"bootstrap": "./assets/vendor/bootstrap6/js/bootstrap.bundle.min.js"}}}}</script>
<script type="module" src="assets/js/main.js"></script>
</head>
<body class="{cls}">
{top}

{body}

{footer()}

{drawer}
</body>
</html>'''
    (ROOT / page).write_text(tidy(text))


def inner(page, title, desc, h1, crumbs, body):
    trail = '\n'.join(f'<li><a href="{h}">{t}</a></li>' if h else f'<li>{t}</li>' for t, h in crumbs)
    write(page, title, desc, f'''<main id="main">
<!-- Page header -->
<div class="page-header on-dark">
{pic('page-header', '', cls='page-header-photo', eager=True)}
<div class="container">
<h1 class="page-title">{h1}</h1>
<nav aria-label="Breadcrumb">
<ol class="crumbs">
{trail}
<li aria-current="page">{CRUMB.get(page, h1)}</li>
</ol>
</nav>
</div>
</div>

<!-- Boxed column -->
<div class="container">
<div class="box">
{body}
</div>
</div>
</main>''')


def field(fid, label, kind='text', name=None, auto='', req=True, addon=None, error='', wide=False, rows=6, placeholder=''):
    a = f' autocomplete="{auto}"' if auto else ''
    r = ' required' if req else ''
    p = f' placeholder="{placeholder}"' if placeholder else ''
    if kind == 'textarea':
        ctl = f'<textarea class="form-control" id="{fid}" name="{name or fid}" rows="{rows}"{p}{r}></textarea>'
    else:
        ctl = f'<input class="form-control" type="{kind}" id="{fid}" name="{name or fid}"{a}{p}{r}>'
    if addon:
        ctl = f'<div class="addon">\n{icon(addon)}\n{ctl}\n</div>'
    opt = '' if req else ' <small>(optional)</small>'
    err = f'\n<div class="invalid-feedback">{error}</div>' if req and error else ''
    return f'<div class="field{" wide" if wide else ""}">\n<label for="{fid}">{label}{opt}</label>\n{ctl}{err}\n</div>'


def ring(value, text):
    return f'''<div class="ring">
<dt>
<svg viewBox="0 0 120 120" aria-hidden="true"><circle class="track" cx="60" cy="60" r="54"/><circle class="value" cx="60" cy="60" r="54" pathLength="100" style="--value: {value}"/></svg>
<span>{value}%</span>
</dt>
<dd>{text}</dd>
</div>'''


def quote_box(text, who):
    return f'''<blockquote class="quote">
{icon('quote')}
<p>{text}</p>
<footer>&mdash; {who}</footer>
</blockquote>'''


CRUMB = {'blog.html': 'Blog Standard', 'blog-single.html': 'Blog Single', 'faq.html': 'FAQ Page', 'portfolio-two.html': 'Portfolio Two Column',
         'portfolio-three.html': 'Portfolio Three Column', 'portfolio-four.html': 'Portfolio Four Column', 'portfolio-single.html': 'Handover app for Bracket', 'about-me.html': 'Bobby Webb',
         'job-page.html': 'Software Engineer'}


# ---------------------------------------------------------------- index.html

SERVICE_ICONS = {
    'chart': '<path d="M6 6v46h46" stroke-dasharray="1 5"/><path d="M12 42 24 30l9 6 17-22"/><circle cx="12" cy="42" r="3.5"/><circle cx="24" cy="30" r="3.5"/><circle cx="33" cy="36" r="3.5"/><circle cx="50" cy="13" r="3.500"/>',
    'swap': '<circle cx="29" cy="29" r="24"/><path d="M14 22h7c8 0 9 14 17 14h6M14 36h7c3 0 5-2 7-5M32 24c2-1.500 3.500-2 6-2h6"/><path d="m40 18 4.500 4-4.500 4M40 32l4.500 4-4.500 4"/>',
    'binders': '<rect x="7" y="8" width="20" height="42" rx="1.500"/><rect x="31" y="8" width="20" height="42" rx="1.500"/><rect x="12.500" y="15" width="9" height="13"/><rect x="36.500" y="15" width="9" height="13"/><circle cx="17" cy="39" r="3.500"/><circle cx="41" cy="39" r="3.500"/>',
    'crest': '<path d="M12 22v13c0 9 8 14 17 18 9-4 17-9 17-18V22"/><path d="M10 7l3 11h32l3-11-9 6-10-8-10 8z"/><path d="M29 24v23M19 30l10 7 10-7"/>',
}

SERVICES = [
    ('sand', 'chart', 'Global business', 'One system for the shop, the web store and the office abroad: same prices, same stock and three currencies, without retyping anything.'),
    ('rose', 'swap', 'Fast online support', 'Send a question with a screenshot. During the day a person who knows your system answers within an hour, at night within two.'),
    ('green', 'binders', 'Pro Services &amp; Advice', 'We read contracts, compare offers and tell you when a ready-made program will do the job for less than one built by us.'),
    ('lavender', 'crest', 'Fresh business ideas', 'Twice a year we spend a morning with your team, look at how the work is done and leave you with a short list worth trying.'),
]

HANDOVER = [
    ('Two shifts that never meet, one clear handover', 'Bracket makes steel shelving around the clock. The night team now leaves its notes in an app, and the early team reads them before the first machine starts.',
     ['Notes sorted by machine and by shift', 'Photos of the fault, straight from the phone', 'A name behind every open point', 'Spare parts ordered in two taps', 'Works without signal in hall three', 'A printed list for the board at 6:00 AM'],
     'app-handover', 'Dark app screen with the list of machines and a note that press 7 is waiting for a bearing'),
    ('Every order on one desk, from the shop and the web', 'Halden sells coats in two shops and online. The order desk shows what is open, what is packed and what is on its way, whoever took the order.',
     ['Orders from three channels in one list', 'Labels printed from the same screen', 'Returns booked in under a minute', 'Stock corrected at the moment of sale', 'Messages to customers from the order', 'A daily total for the bookkeeper'],
     'app-orders', 'Dark app screen with a list of orders and the details of order 5120'),
    ('A stock room that says what is missing', 'Fennick &amp; Daughters bind books by hand. The stock room list knows how much cloth, thread and board each job needs, and when to order more.',
     ['Every shelf with a number and a photo', 'Cloth counted in metres, board in sheets', 'A warning two weeks before it runs out', 'Orders to suppliers ready to send', 'Material reserved for each job', 'Counting day down to one morning'],
     'app-stock', 'Dark app screen with the shelves of a stock room and the amount of dark red book cloth left'),
]

QUOTES = [
    ('The night shift used to leave notes on the back of a delivery slip. Now I know at six what broke at two, who looked at it and when the part arrives.', 'Imani Cole', 'Bracket', 'client-1', 'Portrait of a smiling person with long dark hair in front of black'),
    ('We asked for a new order program. Primex told us to keep the old one and change two screens. It cost a tenth, and our packers thanked us for it.', 'Marco Reyes', 'Halden', 'client-2', 'Portrait of a person with a beard and a dark jumper in front of black'),
    ('I called at 11 PM on a Saturday with a full restaurant and no table plan. Someone picked up, and we had it back before the main course.', 'Samuel Okoro', 'Verena', 'client-3', 'Portrait of a person in a white shirt with folded hands in front of black'),
]

LOGOS = {  # name, trade, height in the logo wall
    'halden': ('Halden', 'Outdoor clothing shops', 92), 'nilo': ('Nilo Cycle Works', 'Bicycle workshop', 104),
    'stillwater': ('Stillwater', 'Yoga rooms', 104), 'bracket': ('Bracket', 'Steel shelving', 74),
    'farfield': ('Farfield', 'Walking holidays', 112), 'lakeside': ('Lakeside Youth Rowing Club', 'Sports club', 116),
    'fennick': ('Fennick &amp; Daughters', 'Bookbinders', 104), 'verena': ('Verena', 'Restaurant and bar', 90),
    'captain-moss': ('Captain Moss', 'Boat hire', 118),
}


def logo_img(key, lazy=True):
    m = re.search(r'width="(\d+)" height="(\d+)"', (ROOT / f'img/logos/{key}.svg').read_text())
    return f'<img src="img/logos/{key}.svg" width="{m[1]}" height="{m[2]}" alt="{LOGOS[key][0]}" loading="lazy">'


def pills(slider, n, what):
    b = '\n'.join(f'<button type="button" data-bs-target="#{slider}" data-bs-slide-to="{i}"{" class=" + chr(34) + "active" + chr(34) + " aria-current=" + chr(34) + "true" + chr(34) if i == 0 else ""} aria-label="{what} {i + 1} of {n}"></button>'
                  for i in range(n))
    return f'<div class="carousel-indicators pills">\n{b}\n</div>'


def arrows(slider, what, cls=''):
    return f'''<button type="button" class="arrow prev" data-bs-target="#{slider}" data-bs-slide="prev" aria-label="Previous {what}">{icon('left')}</button>
<button type="button" class="arrow next" data-bs-target="#{slider}" data-bs-slide="next" aria-label="Next {what}">{icon('right')}</button>'''


def carousel(cid, label, items, controls, cls=''):
    body = '\n'.join(f'<div class="carousel-item{" active" if i == 0 else ""}">\n{x}\n</div>' for i, x in enumerate(items))
    return f'''<div id="{cid}" class="carousel carousel-fade{" " + cls if cls else ""}" role="region" aria-roledescription="carousel" aria-label="{label}">
<div class="carousel-inner">
{body}
</div>
{controls}
</div>'''


def index():
    hero = carousel('x-corp-carousel', 'Introduction', [f'''{pic('hero-1', 'Desk with two screens and a lamp in a brick loft in the evening', 1200, 'hero-photo', eager=True)}
<div class="container">
<div class="hero-text">
<p class="hero-call">Call us today <a href="tel:+14145550142">1-414-555-0142</a></p>
<h1>Software and Support for Growing Firms</h1>
<p class="hero-lead">We plan, build and look after the programs your team works with every day. When something stops, a person picks up the phone.</p>
<a class="btn-solid theme-primary" href="contact.html">Work With Us Today</a>
</div>
</div>''', f'''{pic('hero-2', 'Person at a desk with a laptop, smiling while on the phone', 1100, 'hero-photo')}
<div class="container">
<div class="hero-text">
<h2 class="h1">One Phone Number for Every Program You Use</h2>
<p class="hero-lead">Order desk, stock room, bookings or bills: tell us what is wrong, and we find out whose program it is. You do not have to.</p>
<a class="btn-solid theme-primary" href="contact.html">Work With Us Today</a>
</div>
</div>'''], f'''<div class="hero-controls">
<div class="container">
{arrows('x-corp-carousel', 'introduction')}
</div>
</div>''')

    services = '\n'.join(f'''<div class="service">
<span class="service-icon tile-{c}"><svg viewBox="0 0 58 58" aria-hidden="true">{SERVICE_ICONS[i]}</svg></span>
<div>
<h3>{t}</h3>
<p>{d}</p>
</div>
</div>''' for c, i, t, d in SERVICES)

    def handover(h):
        return f'''<div class="handover-slide">
<div>
<h3>{h[0]}</h3>
<p>{h[1]}</p>
{tags(h[2], 'check-square')}
<a class="btn-solid theme-primary" href="portfolio-single.html">Read More</a>
</div>
<div class="handover-shot">
{pic(h[3], h[4])}
</div>
</div>'''

    def testimonial(q):
        return f'''<figure class="testimonial">
<div>
<blockquote>
{icon('quote')}
<p>{q[0]}</p>
<footer>&mdash; {q[1]}, <cite>{q[2]}</cite></footer>
</blockquote>
</div>
{pic(q[3], q[4])}
</figure>'''

    def plan(name, sub, text, points, price, cls=''):
        return f'''<div class="plan{cls}">
<div class="plan-head">
<h3>{name}</h3>
<strong>{sub}</strong>
<p>{text}</p>
</div>
<div class="plan-body">
{tags(points, 'check-square-o')}
<p class="plan-price"><b>${price}</b> / Per month</p>
<div class="plan-action">
<a class="btn-solid theme-success" href="contact.html?plan={name.lower()}#contactForm" aria-label="Get started with {name}">Get Started</a>
<span>30 days trial included</span>
</div>
</div>
</div>'''

    def pane(pid, on, photo, small, body):
        return f'''<div class="tab-pane fade{' show active' if on else ''}" id="{pid}" role="tabpanel" aria-labelledby="{pid}-tab" tabindex="0">
{pic(photo, '', small, 'adv-photo', '' if on else 'low', sizes='(width < 1248px) 100vw, 1200px')}
{body}
</div>'''

    adv = pane('experiance', True, 'tab-experience', 900, f'''<div class="two-col">
<div>
<h3>20 Years of Experience</h3>
{paras('Primex started in 2006 with two people and one customer, a print shop whose order book lived in a paper folder. That shop is still with us, and so are both people. Since then we have worked for workshops, clubs, restaurants and shops, most of them with fewer than 80 staff. We know what it means when the one person who understands the system is on holiday.')}
</div>
<div>
<h3>More than 50 Successful Projects</h3>
{paras('We count a project as finished when the people who use it stop calling about it. More than fifty have reached that point, from a booking page for a rowing club to a shift app for a steel works. We show a working screen after two weeks, change it with the people who will use it, and train them before the old system is switched off.')}
</div>
</div>''') + '\n' + pane('skills', False, 'tab-skills', 900, '<dl class="rings">\n' + '\n'.join([
        ring(73, 'of new projects come from clients we have worked with before'), ring(80, 'of support calls are solved during the first call'),
        ring(90, 'of projects go live on the date we agreed'), ring(70, 'of clients have been with us for more than five years')]) + '\n</dl>') + '\n' + pane(
        'capabilities', False, 'tab-capabilities', 900, f'''<div class="capability-grid">
<div class="capability">
{pic('capability-1', 'Two people shaking hands', eager='low')}
<div>
<h3>One contract, one price</h3>
<p>You get a fixed price for a fixed piece of work, written in plain English. If we need longer than planned, that is our problem and not a line on your bill.</p>
</div>
</div>
<div class="capability">
{pic('capability-2', 'Two people talking at a round white table', eager='low')}
<div>
<h3>The same people to the end</h3>
<p>The person who listens in the first meeting is the person who builds it, trains your team and answers when you call. Nobody has to start from zero.</p>
</div>
</div>
</div>''')

    tabs = '\n'.join(f'<button type="button" id="{p}-tab"{" class=" + chr(34) + "active" + chr(34) if on else ""} data-bs-toggle="tab" data-bs-target="#{p}" role="tab" aria-controls="{p}" aria-selected="{str(on).lower()}">{t}</button>'
                     for p, t, on in [('experiance', 'Experience', True), ('skills', 'Skills', False), ('capabilities', 'Capabilities', False)])

    write('index.html', 'Primex: Software and Support for Growing Firms',
          'Primex plans, builds and looks after the software small firms run on: order desks, stock rooms and shift apps, with a support line that is open day and night.', f'''<main id="main">
<!-- Slider at the top -->
<section class="hero on-dark" aria-label="Introduction">
{hero}
</section>

<!-- Boxed column: everything below overlaps the photo -->
<div class="container">
<div class="box">

<!-- Welcome -->
<section class="intro" id="welcome">
<div class="intro-text">
<h2>Welcome to Primex</h2>
<p>We are a software house for firms that would rather run their business than their computers.</p>
<h3>About Us</h3>
<p>Fourteen people in one office in Milwaukee. We build order desks, stock lists and shift apps, and we keep the programs you already have alive. See <a href="portfolio-three.html">what we have built</a> for shops, clubs and workshops.</p>
<h3>Our Mission</h3>
<p>A small firm should get the same care as a large one: a clear price, a person who knows its systems by name, and software that is still easy to use on a bad day.</p>
<a class="btn-solid theme-primary" href="about-us.html">Read More</a>
</div>
{pic('intro', 'Person with black glasses and a navy blazer', cls='intro-photo')}
</section>

<!-- Services -->
<section class="section services on-dark" id="services">
<h2 class="section-title">Our Services</h2>
<div class="service-list">
{services}
</div>
</section>

<!-- Advantages, in three tabs -->
<section class="section advantages on-dark on-black" id="advantages">
<h2 class="section-title">Our advantages</h2>
<div class="tab-pills" role="tablist" aria-label="Our advantages">
{tabs}
</div>
<div class="tab-content">
{adv}
</div>
</section>

<!-- Handover project, slider -->
<section class="section handover on-dark" id="handover">
<h2 class="section-title">Our Handover Project</h2>
{carousel('css-handover-carousel', 'Handover projects', [handover(h) for h in HANDOVER], '<div class="slider-bar">' + chr(10) + pills('css-handover-carousel', 3, 'Project') + chr(10) + '</div>')}
</section>

<!-- Testimonials, slider -->
<section class="section testimonials on-dark on-black" id="testimonials">
<h2 class="section-title">What our Clients Say</h2>
{carousel('css-testimonial-carousel', 'Client quotes', [testimonial(q) for q in QUOTES], '<div class="slider-bar">' + chr(10) + pills('css-testimonial-carousel', 3, 'Quote') + chr(10) + '</div>')}
</section>

<!-- Client logos -->
<section class="section clients" id="clients">
<h2 class="section-title">We are Trusted by</h2>
{tags([f'<a href="clients-page.html{"#" + k if k in CLIENT_ROWS else ""}" style="--h: {v[2]}px">{logo_img(k)}</a>' for k, v in LOGOS.items()], 'logo-wall')}
</section>

<!-- Plans -->
<section class="section plans" id="plans">
<h2>Take a look at our subscription plans</h2>
<p>Choose the one that fits your firm. Do not worry, you can upgrade, downgrade or cancel it at any time.</p>
<div class="plan-list">
{plan('Basic', 'For one office', 'Up to ten people who want their programs to work and one number to call when they do not.', ['Support line, day and night', 'Daily backups and updates', 'One hour of changes a month'], 47)}
{plan('Enterprise', 'For several sites', 'Up to 150 people, more than one shift, and systems that have to talk to each other.', ['Named engineer, day and night', 'First answer within 30 minutes', 'Ten hours of changes a month'], 399, ' plan-featured')}
</div>
</section>

<!-- Support banner -->
<section class="section support on-dark" id="support">
{pic('support', 'Smiling person in a grey blazer beside an orange wall', 1100, 'support-photo', sizes='(width < 1248px) 100vw, 1200px')}
<div class="support-text">
<h2>We have a 24/7 dedicated support team</h2>
<p>Five engineers share the nights and weekends, all of them on our own payroll. Call when the tills stop or when you simply cannot find the button. Nobody will ask you for a ticket number.</p>
<a class="btn-solid btn-lg theme-primary uppercase" href="tel:+14145550188">Get Instant Support</a>
</div>
</section>

</div>
</div>
</main>''', 'home')


# ---------------------------------------------------------------- team and jobs

TEAM = [
    dict(id='bobby-webb', first='Bobby', name='Bobby Webb', role='Chairman', photo='bobby', alt='Bobby Webb in a green pinstripe suit with a yellow tie',
         about=['Bobby Webb founded Primex in 2006 together with Bryan Soto. Bobby still answers the support phone one Friday a month, mostly to hear what the reports leave out.',
                'As chairman, Bobby looks after the long contracts, the yearly accounts and the question nobody likes to ask: should we be doing this project at all?'],
         early=['Bobby grew up above a hardware store in Racine and did the stock count there every summer. The first program Bobby wrote was a list of screws for that store, and it stayed in use for eleven years.', 'School was a bus ride of 40 minutes each way. Bobby used it to take radios apart and says that not all of them were put together again.'],
         work=['Before Primex, Bobby spent nine years at a maker of cash registers, first in repairs and later as head of service for four states. That is where the rule comes from that every customer gets the direct number of a person.', 'The first customer of Primex was a print shop on Harlan Street. Bobby installed the program on a Sunday, stayed for the first Monday and has kept the habit: somebody from Primex is there on every first day.'],
         facts=[('Joined', '2006, founder'), ('Office', 'Milwaukee'), ('Languages', 'English, French'), ('Studied', 'Electrical engineering'), ('Ask about', 'Contracts, old tills')]),
    dict(id='bryan-soto', first='Bryan', name='Bryan Soto', role='Managing Partner', photo='bryan', alt='Bryan Soto in a dark jacket and a grey shirt',
         about=['Bryan Soto runs the project side of Primex. Every new project starts with Bryan spending a full day at the client, beside the people who will use the program.',
                'Bryan plans in three short lists instead of long charts and has written about it on our blog.'],
         early=['Bryan is from Green Bay and paid for college by repairing bicycles. The workshop had one computer and six people who shared it, which taught Bryan more about software than the degree did.', 'The workshop still exists. It is a client now, and Bryan still gets a discount on brake cables.'],
         work=['Bryan was a developer at a hospital group and then led a team of eight for a freight company. In 2006 Bryan and Bobby Webb rented two desks in a print shop and started Primex.', 'Since then Bryan has planned most of the more than fifty projects we have finished. The one that taught the most was the one that was stopped after three weeks, because a spreadsheet turned out to be enough.'],
         facts=[('Joined', '2006, founder'), ('Office', 'Milwaukee'), ('Languages', 'English, Spanish'), ('Studied', 'Computer science'), ('Ask about', 'Planning, prices')]),
    dict(id='thea-parker', first='Thea', name='Thea Parker', role='General Manager', photo='thea', alt='Thea Parker with glasses, a light blue shirt and a patterned scarf',
         about=['Thea Parker keeps the office, the bills and the support rota in order. If you get an answer from us at 3 AM, it is because Thea made sure that somebody rested was on duty.',
                'Thea also reads every contract before we sign it and explains the difficult parts to both sides.'],
         early=['Thea was born in Duluth, studied law for two years and then changed to accounting, because numbers can be finished by six in the evening.', 'Weekends belonged to a sailing boat that needed more repairs than wind. Thea still keeps a folder with every bill for it.'],
         work=['Thea managed the back office of a hotel with 90 rooms and later the accounts of a furniture maker. The furniture maker became a Primex client, and in 2013 Thea changed sides.', 'In the first year Thea replaced three price lists with two plans, Basic and Enterprise. They have kept their names ever since, and the bill still fits on one page.'],
         facts=[('Joined', '2013'), ('Office', 'Milwaukee'), ('Languages', 'English, German'), ('Studied', 'Accounting'), ('Ask about', 'Bills, plans')]),
    dict(id='wallace-jimenez', first='Wallace', name='Wallace Jimenez', role='Head of Risk Management', photo='wallace', alt='Wallace Jimenez with round glasses and a black T-shirt',
         about=['Wallace Jimenez finds out what could go wrong before it does. Backups, access rights and the plan for the day the server room floods are all on that desk.',
                'Twice a year Wallace switches off a client system on purpose, with permission, to see how long it takes to come back.'],
         early=['Wallace grew up in San Antonio and built computers from parts that others had thrown away. One of them ran the scoreboard of the school for years.', 'It failed once, in the last minute of a final. Wallace has carried a spare cable ever since.'],
         work=['Wallace worked in the network team of a regional bank and as an auditor for insurance companies before joining Primex.', 'The monthly backup test is an idea from that time. One file from each client is opened, read and compared, and the result goes to the client in two lines.'],
         facts=[('Joined', '2016'), ('Office', 'Milwaukee'), ('Languages', 'English, Spanish'), ('Studied', 'Network security'), ('Ask about', 'Backups, access')]),
    dict(id='erica-rice', first='Erica', name='Erica Rice', role='Head of Support', photo='erica', alt='Erica Rice with long fair hair and a denim top',
         about=['Erica Rice leads the five engineers on the support line. Erica listens to a few recorded calls every week and counts how often a customer had to explain something twice.',
                'The answers on our FAQ page are written by Erica, from questions people really asked.'],
         early=['Erica comes from Madison, sang in a choir for ten years and says that is where the calm telephone voice comes from.', 'The first job was at the information desk of a zoo. Most people asked for the exit, which is still a good test for any website.'],
         work=['Erica began in a call center for train tickets, then trained new staff there. At Primex, Erica built the night rota together with Thea Parker.', 'Every new engineer spends the first two weeks beside Erica with a second headset. Only then does the phone ring at their own desk.'],
         facts=[('Joined', '2018'), ('Office', 'Milwaukee'), ('Languages', 'English'), ('Studied', 'Communication'), ('Ask about', 'Support, training')]),
    dict(id='fernando-black', first='Fernando', name='Fernando Black', role='Senior Analyst', photo='fernando', alt='Fernando Black in a grey suit with a striped tie',
         about=['Fernando Black turns orders, counts and hours into figures that a shop owner can use before the first coffee. One page, five numbers, no pie charts.',
                'Fernando also checks whether a project did what we promised, three months after it went live.'],
         early=['Fernando grew up in Atlanta and kept the statistics for the basketball team of the school, because the coach could not read the old ones.', 'The new ones fitted on a postcard. The team did not win more often, but it knew why.'],
         work=['Fernando was an analyst for a supermarket chain and planned routes for a parcel service. Both jobs were about the same thing: what is where, and since when?', 'At Primex Fernando started with the stock list for a bookbinder and now looks after the reports of all clients. Anything that nobody has read for three months is switched off.'],
         facts=[('Joined', '2019'), ('Office', 'Milwaukee'), ('Languages', 'English, Portuguese'), ('Studied', 'Statistics'), ('Ask about', 'Reports, stock')]),
]

JOBS = [
    dict(id='software-engineer', title='Software Engineer', vac=2, context='You join the team that builds and looks after the shift and stock apps of our clients.',
         resp=['Build new functions together with one other engineer and the client', 'Show a working version every two weeks', 'Write tests for the parts that must not fail', 'Take a turn on the evening support line, one week in eight', 'Leave notes that the next person understands'],
         edu=['A degree in computer science, or work that shows the same'], exp=['Three years or more with JavaScript and a server language of your choice', 'At least one system that you have kept running after it was built'],
         add=['You ask why before you ask how', 'You can explain a database to a baker', 'You have worked with a team that reviews its code', 'Spanish is welcome, not required'], pay='$88,000 to $104,000 a year'),
    dict(id='web-developer', title='Web Developer', vac=1, context='You build the websites and booking pages that our clients show to their own customers.',
         resp=['Turn a drawing into pages that work on every screen', 'Keep pages light and quick to load', 'Test with a keyboard and with a screen reader', 'Teach clients to change their own texts'],
         edu=['No degree needed; show us three pages you are proud of'], exp=['Two years or more with HTML, CSS and JavaScript', 'Some practice with Bootstrap or a similar framework'],
         add=['You notice when a line of text is too long', 'You like short code', 'You can say no to a fourth slider'], pay='$68,000 to $82,000 a year'),
    dict(id='php-programmer', title='PHP Programmer', vac=1, context='Eleven of our clients run shops written in PHP. You keep them up to date and make them better.',
         resp=['Look after the order desks of six clients', 'Move old shops to a current PHP version, step by step', 'Connect shops with stock, bookkeeping and parcel services', 'Answer support questions about your shops'],
         edu=['A degree or a finished training in software'], exp=['Four years or more with PHP and SQL', 'Practice with code that is older than you would like'],
         add=['You read the old code before you replace it', 'You write to clients in whole sentences', 'You keep a list of what changed'], pay='$78,000 to $94,000 a year'),
    dict(id='database-developer', title='Database Developer', vac=1, context='Stock, orders and shifts all end in a database. You make sure they are still right tomorrow.',
         resp=['Plan tables for new projects', 'Find out why a report takes a minute and make it take a second', 'Test every backup once a month', 'Move data from old systems without losing a line'],
         edu=['A degree in computer science, mathematics or statistics, or work that shows the same'], exp=['Three years or more with PostgreSQL or a similar database', 'One large move from an old system to a new one'],
         add=['You check the total twice', 'You can draw a table plan on a napkin', 'You enjoy a tidy naming scheme'], pay='$84,000 to $98,000 a year'),
    dict(id='graphic-designer', title='Graphic Designer', vac=1, context='Our programs are used at 5 AM with gloves on. You make them easy to read at that hour.',
         resp=['Draw screens for apps and websites with the people who use them', 'Look after our icons, colors and type', 'Prepare brochures and signs for clients', 'Test your drawings on site, at a real machine'],
         edu=['A degree or training in design, or a strong set of work samples'], exp=['Two years or more in screen design', 'Some practice with print'],
         add=['You start with the text, not with the picture', 'You know why gray on gray is a problem', 'You can take a drawing apart and start again'], pay='$62,000 to $76,000 a year'),
]

ABOUT_SLIDES = [
    ('about-1', 'Four people around a table with a tablet and coffee', 'Projects are planned at the big table by the window. The client sits with us, the plan is on paper, and nobody leaves before every open question has a name next to it.',
     'Most plans fit on three lists: what must work on the first day, what can wait a month, and what we will not build at all.'),
    ('about-2', 'Meeting at a long table with laptops, one person presents at the wall', 'On the first Monday of the month the whole company looks at one project together. The team shows what went well and, more usefully, what did not.',
     'Clients are welcome to join. Two of our best ideas came from a guest who only wanted to see how we work.'),
]


def about_us():
    slides = carousel('about-us-slider', 'How we work', [f'''<div class="about-slide">
{pic(p, a)}
<div>
{paras(t1, t2)}
</div>
</div>''' for p, a, t1, t2 in ABOUT_SLIDES], f'''<div class="slider-bar">
{arrows('about-us-slider', 'picture')}
</div>''', 'about-slider')
    team = '\n'.join(f'''<a class="member" href="about-me.html#{m['id']}">
{pic('team-' + m['photo'], m['alt'])}
<h3>{m['name']}</h3>
<p class="mb-0">{m['role']}</p>
</a>''' for m in TEAM)
    downloads = '\n'.join(f'''<li><a class="download tile-{c}" href="downloads/{f}" download>
{icon('target')}
<b>{t}</b>
<span>Download (PDF, one page)</span>
</a></li>''' for c, t, f in [('blue', 'Company Profile', 'company-profile.pdf'), ('amber', 'Annual Report', 'annual-report.pdf'), ('red', 'Corporate Brochure', 'corporate-brochure.pdf')])
    inner('about-us.html', 'About Us | Primex', 'The people behind Primex: fourteen in one Milwaukee office, how we plan our work, who leads the teams and which jobs are open right now.',
          'About Us', [('Home', 'index.html'), ('About', '')], f'''<!-- Story -->
<section id="story">
<h2>Our Story</h2>
<div class="two-col">
<div>
{paras('In the spring of 2006 a print shop on Harlan Street lost an order worth a month of rent, because the note had slipped behind a cabinet. Bobby Webb and Bryan Soto, who rented two desks in the back, wrote a small order list for the shop over a weekend.', 'The list worked. The shop next door asked for one too, then a bakery, then a bicycle dealer. By the end of the year Primex had nine customers and still no sign on the door.')}
</div>
<div>
{paras('Today we are fourteen people and have the whole second floor. The cabinet is still there, and we keep the coffee in it. We work for shops, clubs, restaurants and workshops, most of them close enough to visit by car.', 'We have stayed small on purpose. Everybody here has met the people who use our programs, and everybody has taken a call at night.')}
</div>
</div>
</section>

<!-- Work station -->
<section id="workstation">
<h2>Our work station</h2>
<p class="statement">One long room with brick walls, fourteen desks and a table that seats twenty. There are no meeting rooms with glass doors and no phones that ring for everybody. New projects start on paper, on the big table, with the client in the middle. Only when the drawing has survived a morning of questions does somebody open a laptop.</p>
</section>

<!-- Pictures from the office, slider -->
<section aria-label="Pictures from the office">
{slides}
</section>

<!-- Team -->
<section id="team">
<h2 class="section-title">Our Team</h2>
<div class="team">
{team}
</div>
</section>

<!-- Jobs -->
<section id="jobs">
<h2 class="section-title">Join Our Team</h2>
<div class="join">
<div>
{paras('We are looking for people who like to finish things. You work on one or two projects at a time, sit next to somebody who has done it before, and see your work in use within weeks.', 'We work four long days, pay for one course a year and close between Christmas and New Year, apart from the support line. If you do not find your job on the list, write to us anyway.')}
</div>
<div>
{tags([f'<a href="job-page.html#{j["id"]}">{j["title"]}</a>' for j in JOBS], 'job-links')}
<a class="btn-solid theme-primary" href="job-page.html">View all jobs {icon('right')}</a>
</div>
</div>
</section>

<!-- Downloads -->
<section class="downloads" id="downloads" aria-label="Downloads">
{pic('building', '', 900, 'downloads-photo', sizes='(width < 1248px) 100vw, 1200px')}
<ul class="download-list">
{downloads}
</ul>
</section>''')


def about_me():
    def entry(i, m):
        facts = '\n'.join(f'<dt>{a}</dt>\n<dd>{b}</dd>' for a, b in m['facts'])
        name_id = ' id="memberName"' if i == 0 else ''
        photo = pic('team-' + m['photo'], m['alt'], eager=True if i == 0 else 'low')
        if i == 0:
            photo = photo.replace('<img ', '<img id="memberPhoto" ')
        return f'''<article class="profile" id="{m['id']}" data-title="{m['name']}"{'' if i == 0 else ' hidden'}>
<div>
<h2{name_id}>About {m['name']}</h2>
{paras(*m['about'])}
<h2>Early Life</h2>
{paras(*m['early'])}
<h2>Work Experience</h2>
{paras(*m['work'])}
</div>
<aside aria-label="Facts about {m['name']}">
{photo}
<div class="facts">
<h3>{m['role']}</h3>
<dl>
{facts}
</dl>
</div>
<div class="facts">
<h3>Contact Info:</h3>
<p>1-414-555-0142<br><a href="mailto:info@example.com?subject=For%20{m['first']}">info@example.com</a></p>
{social(['facebook', 'bluesky', 'linkedin'])}
</div>
</aside>
</article>'''
    inner('about-me.html', 'About Me | Primex', 'Profiles of the six people who lead Primex: where they come from, what they did before, what they look after today and how to reach them.',
          'About Me', [('Home', 'index.html'), ('About', '')], f'''<!-- One profile is shown at a time, for example about-me.html#bryan-soto -->
<div data-entries>
{chr(10).join(entry(i, m) for i, m in enumerate(TEAM))}
</div>

<!-- Other profiles -->
<nav class="others" aria-label="Profiles">
<h2>Our Team</h2>
{tags([f'<a href="#{m["id"]}" data-entry-link{" aria-current=" + chr(34) + "true" + chr(34) if i == 0 else ""}>{m["name"]}</a>' for i, m in enumerate(TEAM)], '')}
</nav>'''.replace('<ul class="">', '<ul>'))


def job_page():
    def entry(i, j):
        return f'''<article class="job" id="{j['id']}" data-title="{j['title']}"{'' if i == 0 else ' hidden'}>
<h2>{j['title']}</h2>
<p>{j['context']}</p>
<h3>No. of Vacancies</h3>
{tags([f'{j["vac"]}'], 'bullets')}
<h3>Job Description / Responsibility</h3>
{tags(j['resp'], 'bullets')}
<h3>Job Nature</h3>
{tags(['Full-time, four days a week, in our Milwaukee office; one day from home if you like'], 'bullets')}
<h3>Educational Requirements</h3>
{tags(j['edu'], 'bullets')}
<h3>Experience Requirements</h3>
{tags(j['exp'], 'bullets')}
<h3>Additional Job Requirements</h3>
{tags(j['add'], 'bullets')}
<h3>Salary Range</h3>
{tags([j['pay']], 'bullets')}
<h3>Other Benefits</h3>
{tags(['Health insurance from the first day', 'Six weeks off, including the week after Christmas', 'One course a year, paid by us', 'A desk by a window, there are enough'], 'bullets')}
<h3>How to Apply</h3>
<p>Write a few lines about something you have finished and why it was hard. We answer within a week, and the first talk takes half an hour.</p>
<a class="btn-solid theme-primary" href="mailto:info@example.com?subject={j['title'].replace(' ', '%20')}">Apply by Email</a>
</article>'''
    inner('job-page.html', 'Jobs at Primex', 'Open jobs at Primex in Milwaukee, with tasks, experience, pay and benefits for each: software, web, PHP and database work and graphic design.',
          'Work at Primex', [('Home', 'index.html'), ('Pages', '')], f'''<div class="job-page">
<!-- One job is shown at a time, for example job-page.html#web-developer -->
<div data-entries>
{chr(10).join(entry(i, j) for i, j in enumerate(JOBS))}
</div>

<!-- Open jobs -->
<nav class="widget" aria-labelledby="openJobs">
<h2 id="openJobs">Open jobs</h2>
<ul>
{chr(10).join(f'<li><a href="#{j["id"]}" data-entry-link{" aria-current=" + chr(34) + "true" + chr(34) if i == 0 else ""}>{icon("right")} {j["title"]}</a></li>' for i, j in enumerate(JOBS))}
</ul>
</nav>
</div>''')


# ---------------------------------------------------------------- blog

POSTS = [
    dict(id='post-contract', date='November 30, 2026', by='thea-parker', cat='Support', tags='contracts,support', sticky=True,
         title='How to read a support contract before you sign it',
         text='Most support contracts are written by the side that will do the supporting. That is not a crime, but it helps to know where to look. Three lines decide whether the paper is worth anything on the night you need it: the hours, the first answer and the way out.',
         media=lambda: pic('blog-contract', 'Hand with a pen above a printed contract'),
         more=['Hours: “business hours” usually means the hours of the supplier, not yours. If your kitchen closes at midnight, ask for midnight.', 'First answer: a promise to answer within four hours is not a promise to solve anything. Ask who answers, and whether that person can change the program.', 'The way out: you should be able to leave with your data, in a format that others can read, within thirty days. If that line is missing, ask for it in writing.']),
    dict(id='post-lists', date='November 17, 2026', by='bryan-soto', cat='Projects', tags='planning,paper',
         title='Three lists that keep a project on time',
         text='We gave up on big project charts in 2011. Since then every project at Primex runs on three short lists, written by hand and hung where everybody walks past. They are not clever. They are only hard to ignore, and that turned out to be the point.',
         media=lambda: gallery(), link='blog-single.html'),
    dict(id='post-quote', date='November 5, 2026', by='erica-rice', cat='Office', tags='planning,shifts',
         title='The best sentence we heard this autumn',
         media=lambda: quote_box('The best program is the one the night shift does not have to ask about. If they call me, I am awake, they are waiting, and the machine is cold.', 'Shift lead at Bracket'),
         more=['We wrote it on the wall above the coffee cabinet. Whenever somebody suggests a new button, we look at it and ask whether the night shift would find it without help. About half of the buttons do not survive.']),
    dict(id='post-video', date='October 22, 2026', by='fernando-black', cat='Projects', tags='shifts,video',
         title='A shift handover in 20 seconds',
         media=lambda: '''<video controls preload="none" width="1280" height="720" poster="media/shift-handover.jpg" aria-label="Screens of the handover app, without sound">
<source src="media/shift-handover.mp4" type="video/mp4">
<a href="media/shift-handover.mp4">Download the film (MP4)</a>
</video>''',
         more=['The film shows four screens of the app we built for Bracket: the list of machines, one open point, the part that was ordered and the summary for the early shift. It has no sound. The steel works is loud enough.']),
    dict(id='post-music', date='October 8, 2026', by='erica-rice', cat='Support', tags='support,office',
         title='Our new hold music, in case you ever have to wait',
         media=lambda: '''<div class="audio-card">
<p>Hold music, 24 seconds</p>
<audio controls preload="none" src="media/hold-music.mp3" aria-label="Hold music, 24 seconds"></audio>
</div>''',
         more=['Last year callers waited 40 seconds on average, and the old tune made it feel like ten minutes. The new one is slow, quiet and over quickly. We would still prefer that you never hear the end of it.']),
    dict(id='post-backups', date='September 16, 2026', by='wallace-jimenez', cat='Support', tags='backups,support',
         title='What a slow morning taught us about backups',
         text='A backup that nobody has ever opened is a wish, not a backup. We learned this on a quiet Tuesday, when a client asked for one deleted order from March and we needed three hours to find it.',
         media=lambda: pic('blog-coffee', 'Laptop, pen and a cup of coffee on a bright desk', eager='low'),
         more=['Since then we open one backup of every client each month and look for one thing in it. It takes ten minutes. Twice it has shown us a folder that had quietly stopped being copied.', 'If you do it yourself: pick an order at random, ask a colleague to find it in the backup, and take the time.']),
    dict(id='post-drawers', date='August 20, 2026', by='fernando-black', cat='Stock', tags='stock,paper',
         title='Labels first, software second: tidying a stock room',
         text='Before we install a stock program we bring a label printer and a trolley. If two people cannot agree on what a drawer is called, no program will settle it for them.',
         media=lambda: pic('blog-drawers', 'Wall of wooden drawers with small brass label holders', eager='low'),
         more=['At Fennick &amp; Daughters it took one Saturday: 214 drawers, one name each, and a photo of what belongs inside. The software part took four days after that.', 'Our rule for names: what it is, then what kind, then how big. Thread, linen, 18/3. Never the name of the supplier, because suppliers change.']),
    dict(id='post-phones', date='July 9, 2026', by='erica-rice', cat='Office', tags='support,shifts',
         title='One number, two shifts: how our support line is staffed',
         text='People often ask whether the night line goes to another country. It goes to one of five engineers in and around Milwaukee, who take turns of one week and then have three days off.',
         media=lambda: pic('blog-phones', 'Headphones, keyboard and mouse on a white desk', eager='low'),
         more=['The person on duty can open every client system, see what was changed last and call the engineer who built it. That happens about twice a month. Everything else is solved during the call.']),
]
MONTHS = {m: i + 1 for i, m in enumerate('January February March April May June July August September October November December'.split())}


def gallery():
    return carousel('blog-post-carousel', 'Pictures of the three lists', [
        pic('blog-notes', 'Rows of yellow paper notes on a wall'), pic('blog-board', 'Team at a table, one person sorts notes on the wall'),
        pic('blog-wire', 'Hand drawing the screens of an app on paper')], arrows('blog-post-carousel', 'picture'), 'gallery')


def month_key(p):
    m, _, y = p['date'].replace(',', '').split()
    return f'{y}-{MONTHS[m]:02d}'


def meta_line(p, comments=False):
    m, d, y = p['date'].replace(',', '').split()
    name = next(t['name'] for t in TEAM if t['id'] == p['by'])
    items = [f'<time datetime="{y}-{MONTHS[m]:02d}-{int(d):02d}">{p["date"]}</time>', f'By: <a href="about-me.html#{p["by"]}">{name}</a>',
             f'In: <a href="blog.html?category={p["cat"]}">{p["cat"]}</a>']
    if p.get('link'):
        items.append(f'<a href="{"#comments" if comments else p["link"] + "#comments"}">4 Comments</a>')
    return tags(items, 'post-meta')


def count(values):
    out = {}
    for v in values:
        out[v] = out.get(v, 0) + 1
    return out


def sidebar():
    def post_links(ids):
        return '<ul>\n' + '\n'.join(f'<li><a href="{p.get("link") or "blog.html#" + p["id"]}">{p["title"]}</a></li>' for i in ids for p in POSTS if p['id'] == i) + '\n</ul>'
    cats = '\n'.join(f'<li><a href="blog.html?category={c}">{icon("right")} {c} ({n})</a></li>' for c, n in sorted(count(p['cat'] for p in POSTS).items()))
    months = count(month_key(p) for p in POSTS)
    label = {month_key(p): f'{p["date"].split()[0]} {p["date"].split()[-1]}' for p in POSTS}
    arch = '\n'.join(f'<li><a href="blog.html?month={k}" data-month="{k}">{icon("right")} <span>{label[k]}</span> ({n})</a></li>' for k, n in months.items())
    cloud = '\n'.join(f'<a href="blog.html?tag={t}">{t.capitalize()}</a>' for t in sorted({t for p in POSTS for t in p['tags'].split(',')}))
    return f'''<!-- Sidebar -->
<aside class="sidebar" aria-label="Blog sidebar">
<form class="search" action="blog.html" method="get" role="search">
<label class="visually-hidden" for="blogSearch">Search the blog</label>
<input type="search" id="blogSearch" name="q" placeholder="Search">
<button type="submit" aria-label="Search">{icon('search')}</button>
</form>

<div class="widget">
<div class="widget-tabs" role="tablist" aria-label="Posts">
<button type="button" class="active" id="recent-post-tab" data-bs-toggle="tab" data-bs-target="#recent-post" role="tab" aria-controls="recent-post" aria-selected="true">Recent Post</button>
<button type="button" id="most-read-tab" data-bs-toggle="tab" data-bs-target="#most-read" role="tab" aria-controls="most-read" aria-selected="false">Most Read</button>
</div>
<div class="tab-content">
<div class="tab-pane show active" id="recent-post" role="tabpanel" aria-labelledby="recent-post-tab">
{post_links(['post-contract', 'post-lists', 'post-quote'])}
</div>
<div class="tab-pane" id="most-read" role="tabpanel" aria-labelledby="most-read-tab">
{post_links(['post-drawers', 'post-lists', 'post-backups'])}
</div>
</div>
</div>

<div class="widget">
<h2>Categories</h2>
<ul>
{cats}
</ul>
</div>

<div class="widget">
<h2>List Archived</h2>
<ul>
{arch}
</ul>
</div>

<div class="widget">
<h2>Tag Cloud</h2>
<div class="tags">
{cloud}
</div>
</div>
</aside>'''


def blog():
    def post(p):
        title = f'<a href="{p["link"]}">{p["title"]}</a>' if p.get('link') else p['title']
        head = f'{meta_line(p)}\n<h2>{title}</h2>'
        if p.get('sticky'):
            head = f'<div class="post-sticky-head">\n{icon("file")}\n<div>\n{head}\n</div>\n</div>'
        text = f'<p>{p["text"]}</p>\n' if p.get('text') else ''
        rest = f'<div class="post-more" id="{p["id"]}-more">\n{paras(*p["more"])}\n</div>\n<button type="button" class="btn-solid theme-primary" data-more="{p["id"]}-more" hidden>Read More</button>' if p.get('more') else f'<a class="btn-solid theme-primary" href="{p["link"]}" aria-label="Read more: {p["title"]}">Read More</a>'
        return f'''<article class="post" id="{p['id']}" data-category="{p['cat']}" data-month="{month_key(p)}" data-tags="{p['tags']}">
{head}
{text}<div class="post-media">
{p['media']()}
</div>
{rest}
</article>'''
    inner('blog.html', 'Blog | Primex', 'Notes from the Primex office about support contracts, project planning, backups, stock rooms and shift work, with a film and our hold music.',
          'Blog', [('Home', 'index.html'), ('Blog', '')], f'''<div class="with-sidebar">
<!-- Posts -->
<div>
<p class="blog-status" id="blogStatus" role="status" hidden></p>
<div id="posts">
{chr(10).join(post(p) for p in POSTS)}
</div>

<!-- Pages -->
<nav class="pager" id="pager" aria-label="Blog pages">
<a class="arrow prev" aria-label="Newer posts" aria-disabled="true" role="link">{icon('left')}</a>
<div class="pager-pages"></div>
<a class="arrow next" aria-label="Older posts" aria-disabled="true" role="link">{icon('right')}</a>
<p>Page 1 of 1</p>
</nav>
</div>

{sidebar()}
</div>''')


COMMENTS = [
    ('Dana Whitlock', 'DW', '#7a5c3a', 'November 18, 2026', 'We tried the paper version in our workshop. The third list, the things we will not do, ended a discussion that had lasted since spring.', [
        ('Bryan Soto', 'BS', '#43525a', 'November 18, 2026', 'That is the list people skip, and it is the one that saves the most time. How long did it get?', [
            ('Dana Whitlock', 'DW', '#7a5c3a', 'November 19, 2026', 'Eleven lines. Nine of them were ideas of mine.', [])])]),
    ('Priya Nair', 'PN', '#4f6d55', 'November 21, 2026', 'Does this work when half of the team is not in the office? We take a photo of the wall every evening, but nobody looks at it.', []),
]


def blog_single():
    p = POSTS[1]

    def comment(c):
        kids = '\n<ol>\n' + '\n'.join(f'<li>\n{comment(k)}\n</li>' for k in c[5]) + '\n</ol>' if c[5] else ''
        return f'''<article class="comment">
<span class="comment-initials" style="--tile: {c[2]}" aria-hidden="true">{c[1]}</span>
<div class="comment-body">
<header><b>{c[0]}</b> {c[3]}</header>
<p>{c[4]}</p>
<button type="button" class="reply" data-name="{c[0]}">Reply<span class="visually-hidden"> to {c[0]}</span></button>
</div>
</article>{kids}'''
    bryan = TEAM[1]
    inner('blog-single.html', 'Three lists that keep a project on time | Primex', 'Why Primex plans every project with three short lists on paper: what must work on the first day, what can wait a month and what will not be built.',
          'Blog', [('Home', 'index.html'), ('Blog', 'blog.html')], f'''<div class="with-sidebar">
<div>
<!-- Post -->
<article class="post">
{meta_line(p, True)}
<h2>{p['title']}</h2>
<div class="post-media">
{gallery()}
</div>
{paras(p['text'], 'The first list says what must work on the first day. For a bicycle workshop that was four lines: take a repair, find a repair, print a label, write a bill. Everything else in the plan suddenly looked smaller. If the first list is longer than ten lines, the project is really two projects.')}
<p>The second list says what can wait a month. This is where good ideas go when they arrive at a bad time. We read it again four weeks after the start, together with the people who use the program. About a third of the ideas are no longer needed by then, because the work has changed.</p>
{quote_box('Nobody minds hearing “in January”. People mind hearing nothing.', 'Bryan Soto')}
<p>The third list says what we will not build. It is the hardest one to write and the one that saves the most money. On it are things that others already do well, such as bookkeeping, and things that sound good in a meeting and are used twice a year.</p>
<p class="mb-0">Hang all three beside the coffee machine. Use a thick pen, so that nobody has to come closer to see that something was crossed out.</p>
</article>

<!-- Author -->
<section class="author" aria-labelledby="authorTitle">
{pic('team-bryan', bryan['alt'])}
<div>
<h2 id="authorTitle">About Author</h2>
<p class="mb-0"><a href="about-me.html#bryan-soto">Bryan Soto</a> is managing partner at Primex and has planned most of our projects since 2006. Bryan owns a very thick pen.</p>
</div>
</section>

<!-- Previous and next post -->
<nav class="post-nav" aria-label="More posts">
<a href="blog.html#{POSTS[2]['id']}"><small>Previous post</small> {POSTS[2]['title']}</a>
<a href="blog.html#{POSTS[0]['id']}"><small>Next post</small> {POSTS[0]['title']}</a>
</nav>

<!-- Comments -->
<section class="comments" id="comments">
<h2>Comments</h2>
<ol class="comment-list">
{chr(10).join(f'<li>{chr(10)}{comment(c)}{chr(10)}</li>' for c in COMMENTS)}
</ol>
</section>

<!-- Comment form -->
<section class="add-comment" id="addComment">
<h2>Add Comment</h2>
<form class="fields" data-demo-form data-bs-validate novalidate>
{field('exampleInputName2', 'Name', name='name', auto='name', error='Please enter your name.')}
{field('exampleInputEmail2', 'Email', 'email', 'email', 'email', error='Please enter an email address such as name@example.com.')}
{field('exampleInputWebsite2', 'Website', 'url', 'website', 'url', req=False, wide=True)}
{field('exampleInputMessage', 'Message', 'textarea', 'message', error='Please write your comment.', wide=True)}
<label class="check-line wide"><input type="checkbox" name="notify"> Tell me by email when somebody answers</label>
<div class="wide">
<button type="submit" class="btn-solid theme-primary" data-done-text="Demo: not published">Post Comment</button>
</div>
</form>
</section>
</div>

{sidebar()}
</div>''')


# ---------------------------------------------------------------- portfolio

PROJECTS = [
    ('Order forms for Halden', 'orders', 'Hands writing on paper between two laptops'),
    ('Class bookings for Stillwater', 'bookings', 'Group with laptops around a wooden table'),
    ('A new menu page for Verena', 'websites', 'Hand sketching on a tablet with a pen'),
    ('Kick-off week at Lakeside Youth', 'training', 'Four people in front of a whiteboard in a brick office'),
    ('Boat hire by phone for Captain Moss', 'bookings', 'Hands holding a phone above a laptop'),
    ('Paper and cloth list for Fennick', 'stock', 'Laptop, notepad, phone and mug on a wooden desk'),
    ('Shift handover for Bracket', 'shifts', 'Two people talking at a table with a laptop, brick wall behind'),
    ('Stock count at Nilo Cycle Works', 'stock', 'Tablet with a stock list beside printed charts on a table'),
    ('Tour pages for Farfield', 'websites', 'Laptop with code on a white desk with a lamp'),
    ('Support rota for Halden', 'shifts', 'Large open office in the evening with many desks'),
    ('Supplier orders for Verena', 'orders', 'Table with laptops, phones and coffee seen from above'),
    ('Training from home at Farfield', 'training', 'Laptop on a brown leather sofa'),
]
GROUPS = [('all', 'All'), ('orders', 'Orders'), ('stock', 'Stock'), ('bookings', 'Bookings'), ('shifts', 'Shifts'), ('websites', 'Websites'), ('training', 'Training')]


def tile(n, level='h2', sizes='(width < 768px) 100vw, 400px', eager=False):
    t, g, alt = PROJECTS[n]
    k = f'project-{n + 1:02d}'
    return f'''<li data-group="{g}">
<div class="single-portfolio">
{pic(k, alt, 760, sizes=sizes, eager=eager)}
<div class="portfolio-over">
<{level}>{t}</{level}>
<div class="portfolio-links">
<a href="img/{k}.jpg" data-lightbox="{t}" aria-label="Large picture: {t}">{icon('zoom')}</a>
<a href="portfolio-single.html" aria-label="Project page: {t}">{icon('link')}</a>
</div>
</div>
</div>
</li>'''


def portfolio(page, cols, word):
    sizes = {2: '(width < 768px) 100vw, 550px', 3: '(width < 768px) 100vw, 360px', 4: '(width < 1024px) 50vw, 270px'}[cols]
    desc = {2: 'Twelve Primex projects in two wide columns: order desks, stock lists, booking pages, shift apps and training for small firms, sorted by subject.',
            3: 'Twelve Primex projects in three columns: order desks, stock lists, booking pages, shift apps and training for small firms, sorted by subject.',
            4: 'Twelve Primex projects at a glance in four columns: order desks, stock lists, booking pages, shift apps and training, sorted by subject.'}[cols]
    inner(page, f'Portfolio, {word} Columns | Primex', desc, 'Portfolio', [('Home', 'index.html'), ('Portfolio', '')], f'''<!-- Filter -->
<div class="filter" id="filter" role="group" aria-label="Filter the projects">
{chr(10).join(f'<button type="button" data-filter="{k}" aria-pressed="{str(k == "all").lower()}">{t}</button>' for k, t in GROUPS)}
</div>
<p class="visually-hidden" id="filterStatus" role="status"></p>

<!-- Projects -->
<ul class="grid grid-{cols}" id="grid">
{chr(10).join(tile(n, sizes=sizes) for n in range(12))}
</ul>''')


def portfolio_single():
    inner('portfolio-single.html', 'Handover app for Bracket | Primex', 'How Primex built a shift handover app for Bracket, a maker of steel shelving: what the night team writes, what the early team reads and what changed.',
          'Single Portfolio', [('Home', 'index.html'), ('Portfolio', 'portfolio-three.html')], f'''<!-- Project -->
<section class="project" aria-label="Project">
<div>
{pic('project-room', 'Meeting room with a long table and a green glass wall', eager=True)}
<h2>Handover app for Bracket</h2>
{paras('Bracket runs two shifts that never see each other. For years the handover was a clipboard by the door. Notes were hard to read, and some were gone by morning. When a press stopped twice for the same reason in one week, the owner called us.', 'We spent two nights in the hall with a notebook. The first version was a plain list with a photo button. After three weeks of changes, both shifts used it without being told to.')}
{tags(['Notes sorted by machine, newest first', 'Large buttons that work with gloves', 'Photos and spare part numbers in the same note', 'A list for the board, printed at 6:00 AM', 'Works in the parts of the hall without signal'], 'check-square')}
</div>
<aside aria-label="Project details">
<div>
<h2>Project Name</h2>
<p>Handover app, 14 weeks, live since March 2026</p>
</div>
<div>
<h2>Client</h2>
<p>Bracket</p>
</div>
<div>
<h2>Client Info</h2>
<p>Bracket makes steel shelving for shops and archives. 46 people work in two shifts on eleven machines in a hall south of Milwaukee.</p>
</div>
<div>
<h2>Client Testimonial</h2>
{quote_box('Now I know at six what broke at two, who looked at it and when the part arrives.', 'Imani Cole, <cite>Bracket</cite>')}
</div>
<div>
<a class="btn-solid theme-primary" href="blog.html#post-video">Live Demo</a>
</div>
</aside>
</section>

<!-- Related projects: a row that scrolls -->
<section class="related" id="related">
<h2>Related Project</h2>
<ul class="related-track" tabindex="0" aria-label="Related projects">
{chr(10).join(tile(n, 'h3', '(width < 768px) 84vw, 350px', 'low') for n in (7, 9, 5, 0, 10, 4))}
</ul>
<div class="pills"></div>
</section>''')


# ---------------------------------------------------------------- clients, questions, contact

CLIENT_ROWS = {
    'captain-moss': 'Captain Moss hires out 22 rowing and sailing boats on Lake Michigan. Bookings used to come in by phone, often while the only person on the pier was tying up a boat. Now the free boats are on the website, and the pier sees every booking on a tablet in a waterproof case.',
    'verena': 'Verena is a restaurant with 60 seats and a bar that fills up at ten. We built the menu page, the table plan and the order list for the suppliers. The kitchen changes the menu itself, usually about five minutes before the doors open.',
    'lakeside': 'The rowing club has 180 young members and nine trainers, all of them volunteers. The parents sign up online, the trainers see who is coming, and the cash box has retired. We spent a week at the boat house to train everybody.',
    'nilo': 'Nilo Cycle Works repairs about 40 bicycles a week. The stock list knows every spoke and cable, and each repair has a label with a code. When a part is used, the list counts it. Counting day now takes one morning instead of a weekend.',
    'stillwater': 'Stillwater runs yoga rooms in three quarters of the city. Classes are booked and cancelled online until two hours before they start, and a waiting list fills the free places. The front desk has time to say hello again.',
}

FAQ = [
    ('start', 'How does a project with Primex start?', ['With a visit. We spend a day with the people who will use the program, look at what they use now and write down what should work on the first day. You get a fixed price for that list within a week. The visit is free, even if you decide against us.']),
    ('start', 'Do you also look after programs that you did not build?', ['Yes, that is about half of our work. We need to see the program, talk to somebody who knows it and make a backup first. If we find that we cannot support it well, we say so before you sign anything.']),
    ('start', 'How long until we can use the first version?', ['Usually four to eight weeks. You see a working screen after two weeks and can change your mind about it. Your old system stays on until everybody has been trained.']),
    ('plans', 'What happens after the 30 days trial?', ['The plan goes on and the first bill arrives, unless you tell us to stop. We send a reminder one week before the end of the trial. A short email is enough to cancel.']),
    ('plans', 'Can I change from Basic to Enterprise and back?', ['At any time, from the first day of the next month. Hours of changes that you have not used move with you for up to three months.']),
    ('support', 'Who answers when I call at night?', ['One of our five engineers, who take turns week by week. The person on duty can open your system, see the last changes and repair most things during the call.']),
    ('support', 'What should I have ready when I call?', ['Your name and, if you can, a picture of the screen. You do not need a contract number or a ticket. If something is on fire, call the fire department first; that has happened once.']),
]
TOPICS = [('all', 'All questions'), ('start', 'Getting started'), ('plans', 'Plans and prices'), ('support', 'Support')]
NUMBERS = 'One Two Three Four Five Six Seven'.split()


def clients_page():
    inner('clients-page.html', 'Our Trusted Clients | Primex', 'Five Primex clients and what we do for them: boat hire, a restaurant, a rowing club, a bicycle workshop and yoga rooms around Milwaukee.',
          'Our Trusted Clients', [('Home', 'index.html'), ('Pages', '')], '<!-- Clients -->\n' + '\n'.join(f'''<article class="client-row" id="{k}">
{logo_img(k)}
<div>
<h2>{LOGOS[k][0]}</h2>
<p>{LOGOS[k][1]}</p>
<p>{t}</p>
<p>Website: <a href="https://www.example.com/">www.example.com</a></p>
</div>
</article>''' for k, t in CLIENT_ROWS.items()))


def faq():
    items = '\n'.join(f'''<details class="accordion-item" name="faq" data-topic="{t}" id="collapse{NUMBERS[i]}"{' open' if i == 0 else ''}>
<summary class="accordion-header" id="heading{NUMBERS[i]}">{q}
<svg class="accordion-icon" viewBox="0 0 16 16" fill="currentColor" aria-hidden="true">{ICONS['right']}</svg>
</summary>
<div class="accordion-body">
{paras(*a)}
</div>
</details>''' for i, (t, q, a) in enumerate(FAQ))
    n = count(t for t, _, _ in FAQ)
    topics = '\n'.join(f'<li><button type="button" data-topic-button="{k}" aria-pressed="{str(k == "all").lower()}">{icon("right")} {t} ({len(FAQ) if k == "all" else n[k]})</button></li>' for k, t in TOPICS)
    inner('faq.html', 'Questions and Answers | Primex', 'Answers to the questions people ask Primex most: how a project starts, what the trial means, how plans change and who picks up the phone at night.',
          'Frequently Asked Questions', [('Home', 'index.html'), ('Pages', '')], f'''<div class="with-sidebar">
<!-- Questions -->
<div>
<p class="blog-status" id="faqStatus" role="status" hidden></p>
<div class="accordion" id="accordion">
{items}
</div>
</div>

<!-- Search and topics -->
<aside class="sidebar" aria-label="Search the questions">
<form class="search" id="faqSearch" role="search">
<label class="visually-hidden" for="faqInput">Search the questions</label>
<input type="search" id="faqInput" name="q" placeholder="Search">
<button type="submit" aria-label="Search">{icon('search')}</button>
</form>
<div class="widget">
<h2>Topics</h2>
<ul>
{topics}
</ul>
</div>
</aside>
</div>''')


MAP = '''<svg viewBox="0 0 760 356" width="760" height="356" role="img" aria-label="Map: Primex on Harlan Street, between Mill Road and Second Avenue, with the bus stop one block east and the car park behind the building">
<rect width="760" height="420" fill="#e9ecef"/>
<path d="M0 330C120 300 190 345 300 322S520 270 760 300V420H0Z" fill="#c3d8e2"/>
<path d="M44 34h150v84H44zM560 178h158v72H560z" fill="#d3dfcb"/>
<g fill="#dcdfe2"><path d="M44 158h66v52H44zM124 158h70v52h-70zM252 34h72v84h-72zM340 34h78v40h-78zM340 84h78v34h-78zM476 34h100v84H476zM592 34h126v84H592zM252 158h60v72h-60zM252 240h166v38H252zM476 178h68v72h-68zM44 226h150v58H44z"/></g>
<g fill="none" stroke="#fff" stroke-width="18"><path d="M0 138h760M223 0v318M447 0v292M0 300c90-8 150-6 223-2M447 274c120-22 200-16 313-8" /></g>
<g fill="none" stroke="#f4d68f" stroke-width="10"><path d="M0 138h760"/></g>
<rect x="326" y="158" width="92" height="72" fill="#fcbb3c"/>
<g font-family="Roboto, Arial, sans-serif" font-size="14" fill="#33393d"><text x="26" y="143">Harlan Street</text><text x="238" y="24">Mill Road</text><text x="462" y="24">Second Avenue</text><text x="60" y="80">Harlan Park</text><text x="520" y="336">Menomonee River</text></g>
<g transform="translate(372 176)"><path d="M0 0C-13-18-22-27-22-40a22 22 0 0 1 44 0C22-27 13-18 0 0Z" fill="#202020"/><circle cy="-40" r="8" fill="#fcbb3c"/></g>
<text x="372" y="212" text-anchor="middle" font-family="Roboto, Arial, sans-serif" font-size="17" font-weight="700" fill="#202020">Primex</text>
<g font-family="Roboto, Arial, sans-serif" font-size="14" font-weight="700" text-anchor="middle"><rect x="506" y="124" width="28" height="28" rx="3" fill="#1a6fc0"/><text x="520" y="143" fill="#fff">B</text><rect x="272" y="180" width="28" height="28" rx="3" fill="#43525a"/><text x="286" y="199" fill="#fff">P</text></g>
</svg>'''


def contact():
    inner('contact.html', 'Contact Us | Primex', 'Reach Primex by phone, email or in person at 418 Harlan Street in Milwaukee: opening hours, a map, parking, bus lines and a contact form.',
          'Contact Us', [('Home', 'index.html')], f'''<!-- Three ways to reach us -->
<section class="reach" aria-label="Ways to reach us">
<div>
<h2>Email us</h2>
<p>Send a question, a screenshot or a long story. A person reads every message and answers on the same working day.</p>
<a href="mailto:info@example.com">info@example.com</a>
</div>
<div>
<h2>Call us</h2>
<p>For new projects, bills and everything that is easier to explain out loud. The office is open from Monday to Friday.</p>
<a href="tel:+14145550142">call 1-414-555-0142</a>
</div>
<div>
<h2>Support line</h2>
<p>Something has stopped and cannot wait until tomorrow? This number reaches an engineer day and night, also on holidays.</p>
<a href="tel:+14145550188">call 1-414-555-0188</a>
</div>
</section>

<!-- Map -->
<section class="contact-map" aria-labelledby="visitTitle">
<div id="mapCanvas">
{MAP}
</div>
<div>
<h2 id="visitTitle">Visit us</h2>
<address class="mb-0">418 Harlan Street, Suite 210<br>Milwaukee, WI 53204</address>
<p class="mt-4 mb-0">Second floor, the door with the brass bell. Ring twice, the first one is always taken for the oven timer.</p>
</div>
</section>

<!-- Directions -->
<section class="directions" id="directions">
<div>
<h2>Directions &amp; hours</h2>
<p>We are ten minutes from the center, between Mill Road and Second Avenue.</p>
</div>
<div>
<h3>Hours of operations</h3>
<p>Five days a week, 9:00 AM to 6:00 PM. The support line never closes.</p>
</div>
<div>
<h3>By Helicopter</h3>
<p>It has not happened yet. The roof is not made for it, but the meadow in Harlan Park is two minutes away on foot.</p>
</div>
<div>
<h3>By Car</h3>
<p>Coming from the north, take Mill Road and turn left into Harlan Street. Coming from the south, cross the river on Second Avenue and take the first street on the left. Primex is the yellow brick building.</p>
</div>
<div>
<h3>Parking</h3>
<p>There are eight places for visitors beside the building, marked P on the map. Please leave the one by the ramp free for people who need it.</p>
</div>
<div>
<h3>By Bus</h3>
<p>Lines 14 and 23 stop at Harlan Street, corner of Second Avenue, marked B on the map. From there it is one block to our door.</p>
</div>
</section>

<!-- Contact form -->
<section class="drop-line">
<h2>Drop us a line</h2>
<form class="fields" id="contactForm" data-demo-form data-bs-validate novalidate>
{field('name', 'Name', auto='name', addon='person', error='Please enter your name.')}
{field('email', 'Email', 'email', auto='email', addon='envelope', error='Please enter an email address such as name@example.com.')}
{field('phone', 'Phone', 'tel', auto='tel', addon='phone', req=False)}
{field('subject', 'Subject', addon='doc', error='Please enter a subject.')}
{field('message', 'Message', 'textarea', addon='file', error='Please write your message.', wide=True)}
<div class="wide">
<button type="submit" class="btn-solid btn-lg theme-primary uppercase px-7" data-done-text="Demo: nothing was sent">Send</button>
</div>
</form>
</section>''')


# ---------------------------------------------------------------- typography.html and 404.html

SAMPLE = 'Good type is the one nobody mentions. This page shows every style of Primex in one place, so that you can see what a heading, a list or a button looks like before you use it.'
HALF = 'Two columns suit texts that belong together, such as a question and its answer. Keep both about the same length. On a phone they stand one below the other.'


def typography():
    b = lambda cls, t, theme: f'<button type="button" class="btn-solid{" " + cls if cls else ""} theme-{theme}">{t}</button>'
    heads = '\n'.join(f'<h{n}{" class=" + chr(34) + "h1" + chr(34) if n == 1 else ""}>H{n} Heading</h{n}>\n<p>{SAMPLE}</p>' for n in range(2, 7))
    lists = '\n'.join(f'<div>\n<code>ul class="{c}"</code>\n{tags(["First point", "Second point", "Third point", "Fourth point"], c)}\n</div>' for c in ('check-square', 'check-square-o', 'check-mark', 'check-circle'))

    def cols(n, title, text):
        return f'<section class="type-block cols" style="--n: {n}" aria-label="{title}">\n' + '\n'.join(f'<div>\n<h3>{title}</h3>\n<p>{text}</p>\n</div>' for _ in range(n)) + '\n</section>'
    acc = '\n'.join(f'''<details class="accordion-item" name="sample"{' open' if i == 0 else ''}>
<summary class="accordion-header">Accordion title {w}
<svg class="accordion-icon" viewBox="0 0 16 16" fill="currentColor" aria-hidden="true">{ICONS['right']}</svg>
</summary>
<div class="accordion-body">
<p>{t}</p>
</div>
</details>''' for i, (w, t) in enumerate([('One', 'Each title opens its own text and closes the others. It works without any script.'), ('Two', 'Use it for questions, delivery terms or anything that most readers may skip.'), ('Three', 'The first entry can be open from the start. Add the word open to the tag.')]))
    panes = [('home', 'Home', 'Three tabs are enough. If you need more, a page of its own is usually the better answer.'), ('profile', 'Profile', 'The arrow keys move from tab to tab, and the text below follows.'), ('messages', 'Messages', 'Every tab has a name that says what is inside, in one word if possible.')]
    inner('typography.html', 'Typography | Primex', 'Every style of the Primex template on one page: headings, quotes, lists, buttons, form fields, tabs, accordion, columns and the skill rings.',
          'Typography', [('Home', 'index.html'), ('Pages', '')], f'''<!-- Headings -->
<section class="type-block type-samples" aria-label="Headings">
<p class="h1 mb-2" style="color: var(--ink); font-size: 3rem; font-weight: 900; line-height: 1.2">H1 Heading</p>
<p>{SAMPLE}</p>
{heads}
<div class="black-panel on-dark">
<p class="page-title">Page Title</p>
</div>
</section>

<!-- Section title -->
<section class="type-block">
<h2 class="section-title" style="font-size: 2rem">Section Title</h2>
<p class="mb-0">{SAMPLE}</p>
</section>

<!-- Blog post title -->
<section class="type-block">
<h2 style="font-size: 1.75rem">Blog post title</h2>
<p class="mb-0">{SAMPLE}</p>
</section>

<!-- Blockquote -->
<section class="type-block">
<h2 style="font-size: 1.75rem">Blockquote</h2>
{quote_box('Nobody minds hearing “in January”. People mind hearing nothing.', 'Bryan Soto')}
</section>

<!-- Lists -->
<section class="type-block">
<h2>List Style</h2>
<div class="cols" style="--n: 4">
{lists}
</div>
</section>

<!-- Buttons and form -->
<section class="type-block cols" style="--n: 2" aria-label="Buttons and form">
<div>
<h3>Button Style</h3>
<div class="button-row">
{chr(10).join(b('', t, th) for t, th in [('Default', 'dark'), ('Primary', 'primary'), ('Success', 'success'), ('Info', 'info'), ('Warning', 'warning'), ('Danger', 'danger')])}
<a class="px-3" href="typography.html">Link</a>
</div>
<div class="button-row">
{b('btn-lg', 'Large button', 'primary')}
{b('btn-lg', 'Large button', 'dark')}
</div>
<div class="button-row">
{b('', 'Default button', 'primary')}
{b('', 'Default button', 'dark')}
{b('btn-sm', 'Small button', 'primary')}
{b('btn-sm', 'Small button', 'dark')}
</div>
<div class="button-row">
{b('btn-xs', 'Extra small button', 'primary')}
{b('btn-xs', 'Extra small button', 'dark')}
</div>
<div class="block-buttons">
{b('btn-lg w-100 mb-2', 'Block level button', 'primary')}
{b('btn-lg w-100', 'Block level button', 'dark')}
</div>
</div>
<div>
<h3>Form</h3>
<form class="d-grid gap-4" data-demo-form data-bs-validate novalidate>
{field('sampleEmail', 'Email address', 'email', 'email', 'email', error='Please enter an email address such as name@example.com.', placeholder='Enter email')}
{field('samplePassword', 'Password', 'password', 'password', 'current-password', error='Please enter a password.', placeholder='Password')}
{field('sampleMessage', 'Message', 'textarea', 'message', req=False, rows=3)}
<label class="check-line"><input type="checkbox" name="check"> Check me out</label>
<div>
<button type="submit" class="btn-solid theme-primary" data-done-text="Demo: nothing was sent">Submit</button>
</div>
</form>
</div>
</section>

<!-- Tabs and accordion -->
<section class="type-block cols" style="--n: 2" aria-label="Tabs and accordion">
<div>
<h3 class="mb-4">Tab</h3>
<div class="tab-box">
<div class="tab-pills" role="tablist" aria-label="Sample tabs">
{chr(10).join(f'<button type="button" id="{k}-tab"{" class=" + chr(34) + "active" + chr(34) if i == 0 else ""} data-bs-toggle="tab" data-bs-target="#{k}" role="tab" aria-controls="{k}" aria-selected="{str(i == 0).lower()}">{t}</button>' for i, (k, t, _) in enumerate(panes))}
</div>
<div class="tab-content">
{chr(10).join(f'<div class="tab-pane fade{" show active" if i == 0 else ""}" id="{k}" role="tabpanel" aria-labelledby="{k}-tab" tabindex="0">{chr(10)}<p>{x}</p>{chr(10)}</div>' for i, (k, _, x) in enumerate(panes))}
</div>
</div>
</div>
<div>
<h3 class="mb-4">Accordion</h3>
<div class="accordion">
{acc}
</div>
</div>
</section>

<!-- Columns -->
{cols(1, 'Full Column', SAMPLE + ' ' + 'Long texts should not run across the whole box. Around 75 characters in a line are easy to read, so give a single column a neighbor or a margin.')}

{cols(2, 'One Half', HALF + ' ' + 'If one side needs a picture, put the picture first and let the text explain what cannot be seen in it.')}

{cols(3, 'One Third', 'Three columns are good for steps, services or offices. Give each one a short heading and two or three sentences, and check that all three say something different.')}

{cols(4, 'One Fourth', 'Four columns are for short notes and figures. Two sentences are enough here. More text makes the lines hard to follow.')}

<!-- Skill chart -->
<section class="type-block">
<h2>Skill Chart</h2>
<div class="ring-panel on-dark">
<dl class="rings">
{chr(10).join(ring(v, t) for v, t in [(50, 'Half of a ring'), (55, 'A little more than half'), (62, 'Close to two thirds'), (48, 'Just below the half')])}
</dl>
</div>
</section>''')


def not_found():
    inner('404.html', 'Page not found | Primex', 'This page of the Primex website does not exist or has moved. Go back to the start page, search the blog or write to us and we will help you find it.',
          'Page not found', [('Home', 'index.html')], '''<!-- Nothing here -->
<h2>There is nothing at this address</h2>
<p>The page has moved, or the link has a typing error. The menu above leads to every page, and the contact page leads to a person.</p>
<a class="btn-solid theme-primary" href="index.html">Back to the start page</a>''')


index()
about_us()
about_me()
blog()
blog_single()
clients_page()
contact()
faq()
job_page()
portfolio('portfolio-two.html', 2, 'Two')
portfolio('portfolio-three.html', 3, 'Three')
portfolio('portfolio-four.html', 4, 'Four')
portfolio_single()
typography()
not_found()
