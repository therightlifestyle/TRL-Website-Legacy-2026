"""Shared chrome and components.

Every page is assembled from these pieces, so header, footer, buttons, device
frames, area tiles and section headings stay identical across the site.
"""
import datetime
import html as _html

from .config import (
    ABBR, BASE, BRAND, CITY, EMAIL, FOOTER_COLS, HOURS, IG, NAV, OG_IMAGE,
    PHONE_DISPLAY, SITE_NAME, TT, WA_HELLO, MAIL_HELLO, COUNTRY, STATUS,
)


def esc(text: str) -> str:
    return _html.escape(text, quote=False)


def attr(text: str) -> str:
    return _html.escape(text, quote=True)


ICONS = {
    "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>',
    "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.2-.3-.3-.6-.4zM12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="1"/><path d="m3.5 6.5 8.5 6 8.5-6"/></svg>',
    "ig": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="4.5"/><circle cx="12" cy="12" r="4"/><circle cx="17" cy="7" r="1" fill="currentColor" stroke="none"/></svg>',
    "tt": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.5 3h-2.7v12.1a2.5 2.5 0 1 1-2.1-2.5V9.8a5.5 5.5 0 1 0 4.8 5.4V8.6a6.2 6.2 0 0 0 3.5 1.1V7a3.5 3.5 0 0 1-3.5-3.5V3z"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7"/></svg>',
    "chart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M4 20V4M4 20h16"/><path d="M7 16l4-5 3 3 5-7"/></svg>',
    "pen": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M12 3l7 7-9 9H3v-7z"/><path d="M14 5l5 5"/></svg>',
    "code": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="m8 8-4 4 4 4M16 8l4 4-4 4M13 5l-2 14"/></svg>',
    "spark": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M18 6l-2.5 2.5M8.5 15.5 6 18"/></svg>',
}


def icon(name: str) -> str:
    return ICONS.get(name, "")


def tag(status: str) -> str:
    label, cls = STATUS[status]
    return f'<span class="tag {cls}">{label}</span>'


def btn(label, href, kind="ink", *, ext=False, ico=None, sm=False, block=False, aria=None):
    classes = ["btn", f"btn--{kind}"]
    if sm:
        classes.append("btn--sm")
    if block:
        classes.append("btn--block")
    external = ' target="_blank" rel="noopener"' if ext else ""
    aria_attr = f' aria-label="{attr(aria)}"' if aria else ""
    glyph = f" {icon(ico)}" if ico else ""
    return (
        f'<a class="{" ".join(classes)}" href="{attr(href)}"{external}{aria_attr}>'
        f"{esc(label)}{glyph}</a>"
    )


def linkarrow(label, href, *, light=False):
    cls = "linkarrow linkarrow--light" if light else "linkarrow"
    return f'<a class="{cls}" href="{attr(href)}">{esc(label)} <span aria-hidden="true">→</span></a>'


def section_head(num, label, title, note=None):
    note_html = f'<p class="lead small head__note">{note}</p>' if note else ""
    return (
        '<div class="head">'
        f'<div><p class="kicker"><b>{num}</b> {label}</p>'
        f'<h2 class="h2">{title}</h2></div>'
        f"{note_html}"
        "</div>"
    )


# ── imagery ─────────────────────────────────────────────────────────────────
def art(name, alt, *, ratio="wide", priority=False, widths=(800, 1400),
        sizes="(max-width: 860px) 100vw, 50vw", caption=None, cls=""):
    """Art-directed picture: WebP first, JPEG fallback, two widths."""
    webp = " ".join(f"assets/img/art-{name}-{w}.webp {w}w" for w in widths)
    jpg = " ".join(f"assets/img/art-{name}-{w}.jpg {w}w" for w in widths)
    loading = "" if priority else ' loading="lazy"'
    fetch = ' fetchpriority="high"' if priority else ""
    cap = ""
    if caption:
        left, right = caption
        cap = f'<figcaption class="plate__cap"><span>{left}</span><span>{right}</span></figcaption>'
    extra = f" {cls}" if cls else ""
    return (
        f'<figure class="plate plate--{ratio} reveal{extra}">'
        "<picture>"
        f'<source type="image/webp" srcset="{webp}" sizes="{sizes}">'
        f'<img src="assets/img/art-{name}-{widths[-1]}.jpg" srcset="{jpg}" sizes="{sizes}" '
        f'alt="{attr(alt)}" width="1400" height="764"{loading}{fetch} decoding="async">'
        "</picture>"
        f"{cap}</figure>"
    )


def plate(name, alt, *, ratio="wide", tag_text=None, priority=False, widths=(800, 1400),
          sizes="(max-width: 860px) 100vw, 50vw", caption=None):
    """Backward-compatible alias for art()."""
    return art(name, alt, ratio=ratio, priority=priority, widths=widths, sizes=sizes, caption=caption)


def shot(src, alt, *, width=1120, height=700, priority=False, cls="", phone=False):
    loading = "" if priority else ' loading="lazy"'
    fetch = ' fetchpriority="high"' if priority else ""
    return (
        f'<img class="{cls}" src="{attr(src)}" alt="{attr(alt)}" '
        f'width="{width}" height="{height}"{loading}{fetch} decoding="async">'
    )


def browser_frame(img_html, *, cls=""):
    return (
        f'<div class="frame stage__browser {cls}">'
        '<div class="frame__bar" aria-hidden="true"><i></i><i></i><i></i><span></span></div>'
        f"{img_html}</div>"
    )


def phone_frame(img_html, *, cls=""):
    return f'<div class="stage__phone {cls}">{img_html}</div>'


# ── blocks ──────────────────────────────────────────────────────────────────
def area_card(num, title, desc, href, *, image, alt, status, items=(), foot="Explore"):
    lis = "".join(f"<li>{i}</li>" for i in items)
    return (
        f'<a class="area reveal" href="{attr(href)}">'
        '<div class="area__media">'
        f'<img src="assets/img/art-{image}-800.jpg" '
        f'srcset="assets/img/art-{image}-800.jpg 800w, assets/img/art-{image}-1400.jpg 1400w" '
        f'sizes="(max-width: 680px) 100vw, (max-width: 1180px) 50vw, 25vw" '
        f'alt="{attr(alt)}" width="800" height="436" loading="lazy" decoding="async">'
        f'<span class="area__label">{esc(title)}</span>'
        "</div>"
        '<div class="area__body">'
        f'<div class="area__top"><span class="area__num">{num}</span>{tag(status)}</div>'
        f'<h3 class="area__title">{esc(title)}</h3>'
        f"<p>{desc}</p>"
        f'<ul class="area__list">{lis}</ul>'
        f'<span class="area__foot"><span>{esc(foot)}</span><span class="area__arrow" aria-hidden="true">→</span></span>'
        "</div></a>"
    )


def pcard(title, desc, href, *, meta, image=None, alt="", status=None, badge_text=None):
    badge = ""
    if status:
        badge = f'<span class="pcard__badge">{tag(status)}</span>'
    if image:
        media = (
            '<div class="pcard__media">'
            f'<img src="assets/img/art-{image}-800.jpg" '
            f'srcset="assets/img/art-{image}-800.jpg 800w, assets/img/art-{image}-1400.jpg 1400w" '
            f'sizes="(max-width: 680px) 100vw, 33vw" alt="{attr(alt)}" '
            'width="800" height="436" loading="lazy" decoding="async">'
            f"{badge}</div>"
        )
    else:
        media = ""
    return (
        f'<a class="pcard reveal" href="{attr(href)}">{media}'
        '<div class="pcard__body">'
        f'<span class="pcard__meta">{esc(meta)}</span>'
        f'<h3 class="pcard__title">{esc(title)}</h3>'
        f"<p>{desc}</p>"
        "</div></a>"
    )


def card(num, title, desc, href, *, status=None, foot="Explore", heading=3, ico=None):
    chip = tag(status) if status else ""
    glyph = f'<span class="card__ico" aria-hidden="true">{icon(ico)}</span>' if ico else ""
    tag_html = f'<div class="card__top"><span class="card__num">{glyph}{num}</span>{chip}</div>'
    return (
        f'<a class="card reveal" href="{attr(href)}">'
        f"{tag_html}"
        f'<h{heading} class="h3 card__title">{title}</h{heading}>'
        f"<p>{desc}</p>"
        f'<span class="card__foot"><span>{esc(foot)}</span>'
        f'<span class="card__arrow" aria-hidden="true">→</span></span>'
        "</a>"
    )


def rows(items):
    out = []
    for i, (title, desc, href) in enumerate(items, start=1):
        out.append(
            f'<li><a class="rowlink" href="{attr(href)}">'
            f'<span class="rowlink__num">{i:02d}</span>'
            f'<span class="rowlink__title">{title}</span>'
            f'<span class="rowlink__desc">{desc}</span>'
            f'<span class="rowlink__arrow" aria-hidden="true">→</span>'
            "</a></li>"
        )
    return '<ul class="rows">' + "".join(out) + "</ul>"


def steps(items):
    out = []
    for title, body in items:
        out.append(
            f'<div class="step reveal"><div class="step__title">{title}</div>'
            f'<div class="step__body">{body}</div></div>'
        )
    return '<div class="steps">' + "".join(out) + "</div>"


def faq(items):
    out = []
    for q, a in items:
        out.append(
            "<details>"
            f"<summary>{q}</summary>"
            f'<div class="faq__body">{a}</div>'
            "</details>"
        )
    return '<div class="faq">' + "".join(out) + "</div>"


def deflist(items):
    out = "".join(f'<div class="defitem"><dt>{t}</dt><dd>{d}</dd></div>' for t, d in items)
    return f'<dl class="deflist">{out}</dl>'


def facts(items):
    out = "".join(f'<div class="fact"><dt>{t}</dt><dd>{d}</dd></div>' for t, d in items)
    return f'<dl class="facts">{out}</dl>'


def bullets(items):
    return '<ul class="bullets">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def stats(items):
    out = "".join(f"<div><b>{v}</b><span>{l}</span></div>" for v, l in items)
    return f'<div class="stats reveal">{out}</div>'


def ticker(items):
    chunk = "".join(f"<span>{i}</span>" for i in items)
    return (
        '<div class="ticker" aria-hidden="true"><div class="ticker__track">'
        + chunk + chunk +
        "</div></div>"
    )


def cta_panel(title, text, primary=None, secondary=None):
    p = btn(primary[0], primary[1], "light", ext=primary[2] if len(primary) > 2 else False) if primary else ""
    s = btn(secondary[0], secondary[1], "outline-light") if secondary else ""
    return (
        '<section class="cta" aria-labelledby="cta-title">'
        '<div class="wrap"><div class="cta__grid">'
        '<div><p class="kicker">Next step</p>'
        f'<h2 class="display--sm" id="cta-title" style="margin-top:.7rem">{title}</h2></div>'
        f'<div class="cta__aside"><p class="small">{text}</p>'
        f'<div class="actions">{p}{s}</div></div>'
        "</div></div></section>"
    )


# ── page shell ──────────────────────────────────────────────────────────────
def header(current):
    cur = ' aria-current="page"'
    items = "".join(
        '<li><a href="%s"%s>%s</a></li>' % (href, cur if href == current else "", esc(label))
        for href, label in NAV
    )
    menu_items = "".join(
        '<li><a href="%s"%s>%s<span>%02d</span></a></li>'
        % (href, cur if href == current else "", esc(label), i)
        for i, (href, label) in enumerate(NAV, start=1)
    )
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="masthead" data-header>
  <div class="masthead__inner">
    <a class="brand" href="index.html">
      <span class="brand__mark" aria-hidden="true">{ABBR}</span>
      <span class="brand__word">{esc(BRAND)}<span>Creative · Business · Technology</span></span>
    </a>
    <nav class="nav" aria-label="Primary">
      <ul>{items}</ul>
    </nav>
    <a class="btn btn--ink btn--sm masthead__cta" href="contact.html">Start a Free Conversation</a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-menu" data-menu-open>
      <span class="sr-only">Menu</span><i aria-hidden="true"></i><i aria-hidden="true"></i><i aria-hidden="true"></i>
    </button>
  </div>
</header>
<div class="menu" id="site-menu" data-menu hidden>
  <div class="menu__top">
    <span class="menu__brand">{ABBR} — {esc(BRAND)}</span>
    <button class="menu__close" type="button" data-menu-close><span class="sr-only">Close menu</span><span aria-hidden="true">✕</span></button>
  </div>
  <ul class="menu__list">
    {menu_items}
  </ul>
  <div class="menu__foot">
    <a href="{WA_HELLO}" target="_blank" rel="noopener">WhatsApp {PHONE_DISPLAY}</a>
    <a href="{MAIL_HELLO}">{EMAIL}</a>
    <span>{HOURS}</span>
  </div>
</div>"""


def footer():
    cols = ""
    for title, links in FOOTER_COLS:
        lis = "".join(f'<li><a href="{h}">{esc(l)}</a></li>' for h, l in links)
        cols += f'<div class="footer__col"><h2>{esc(title)}</h2><ul>{lis}</ul></div>'
    cols += (
        '<div class="footer__col"><h2>Contact</h2><ul>'
        f'<li><a href="{WA_HELLO}" target="_blank" rel="noopener">WhatsApp</a></li>'
        f'<li><a href="{MAIL_HELLO}">{EMAIL}</a></li>'
        f'<li><a href="contact.html">Project enquiry</a></li>'
        f'<li><a href="{IG}" target="_blank" rel="noopener">Instagram</a> · '
        f'<a href="{TT}" target="_blank" rel="noopener">TikTok</a></li>'
        f'<li class="muted">{HOURS}</li></ul></div>'
    )
    year = datetime.date.today().year
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="footer__top">
      <div class="footer__brand">
        <a class="brand" href="index.html">
          <span class="brand__mark" aria-hidden="true">{ABBR}</span>
          <span class="brand__word">{esc(BRAND)}<span>{CITY}, {COUNTRY}</span></span>
        </a>
        <p class="footer__statement">Ideas deserve execution — and execution should create opportunity.</p>
      </div>
      {cols}
    </div>
    <svg class="footer__word" viewBox="0 0 1240 150" role="presentation" aria-hidden="true" focusable="false">
      <text x="0" y="122" textLength="1240" lengthAdjust="spacingAndGlyphs">THE RIGHT LIFESTYLE</text>
    </svg>
    <div class="footer__bottom">
      <span>© <span id="yr">{year}</span> {esc(BRAND)} · {CITY}, {COUNTRY}</span>
      <nav aria-label="Legal"><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a><a href="sitemap.xml">Sitemap</a></nav>
    </div>
  </div>
</footer>"""


def page(fname, title, description, body, *, schema=None, current=None, og=None,
         body_class="", canonical=None, noindex=False):
    current = current or fname
    url = BASE if fname == "index.html" else BASE + fname
    if canonical:
        url = canonical
    og_img = og or OG_IMAGE
    robots = "noindex,follow" if noindex else "index,follow,max-image-preview:large"
    ld = ""
    if schema:
        import json
        ld = ('<script type="application/ld+json">'
              + json.dumps(schema, ensure_ascii=False, separators=(",", ":"))
              + "</script>\n")
    return f"""<!doctype html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{attr(description)}">
<meta name="robots" content="{robots}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="theme-color" content="#0b0d0b">
<meta name="author" content="{attr(BRAND)}">
<link rel="canonical" href="{attr(url)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{attr(title)}">
<meta property="og:description" content="{attr(description)}">
<meta property="og:url" content="{attr(url)}">
<meta property="og:image" content="{attr(og_img)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_PK">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{attr(title)}">
<meta name="twitter:description" content="{attr(description)}">
<meta name="twitter:image" content="{attr(og_img)}">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/img/icon-192.png">
<link rel="manifest" href="manifest.webmanifest">
<link rel="preload" href="assets/fonts/instrument-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/sora-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/style.css">
<script>document.documentElement.className="js";</script>
{ld}</head>
<body class="{body_class}">
{header(current)}
<main id="main">
{body}
</main>
{footer()}
<script src="assets/js/main.js" defer></script>
</body>
</html>
"""
