#!/usr/bin/env python3
"""TRL site builder — renders every page from one source of truth.

Usage:   python3 tools/build.py
Output:  plain HTML in the repository root (GitHub Pages serves it as-is),
         plus sitemap.xml, robots.txt and manifest.webmanifest.

Content lives in tools/trlsite/pages/*.py; shared chrome and components in
tools/trlsite/ui.py; brand, contact and pricing approach in trlsite/config.py.
"""
import datetime
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from trlsite import ui                                    # noqa: E402
from trlsite.config import BASE, BRAND       # noqa: E402
from trlsite.pages import core, legal, services, support, work  # noqa: E402

TODAY = datetime.date.today().isoformat()

SERVICE_SCHEMA = {
    "@context": "https://schema.org",
    "@type": "Service",
    "provider": {
        "@type": "Organization",
        "name": "TRL — The Right Lifestyle",
        "url": BASE,
    },
    "areaServed": {"@type": "Country", "name": "Pakistan"},
    "availableChannel": {
        "@type": "ServiceChannel",
        "serviceUrl": BASE + "contact.html",
    },
}


def service_schema(name, description, extra=None):
    data = dict(SERVICE_SCHEMA)
    data["name"] = name
    data["description"] = description
    if extra:
        data.update(extra)
    return data


FAQ_BODY, FAQ_SCHEMA = support.questions()

# (file, <title>, description, body, kwargs)
PAGES = [
    (
        "index.html",
        "TRL — The Right Lifestyle | Creative, Business & Technology",
        "TRL is a creative and technology brand in Pakistan. We help people and businesses turn ideas into real brands, websites, automated systems and working operations.",
        core.home(),
        {"schema": core.home_schema()},
    ),
    (
        "services.html",
        "Services — business, creative, technology and ventures | TRL",
        "Four areas of work: business guidance, creative identity and design, websites and automation, and digital products in development. Every service labelled honestly.",
        services.services(),
        {},
    ),
    (
        "services-business.html",
        "Business guidance, setup support and strategy | TRL",
        "Guidance, setup support, strategy and operational improvement for individuals and small businesses in Pakistan. Accepted by request, scoped in writing.",
        services.services_business(),
        {"current": "services.html", "schema": service_schema(
            "Business guidance and strategy",
            "Written business plans covering positioning, offer, price logic and a 90-day sequence of work.",
        )},
    ),
    (
        "services-creative.html",
        "Brand identity, design and digital presence | TRL",
        "Brand identity, visual design, digital content, creative direction and digital presence for businesses that need to look as serious as their work.",
        services.services_creative(),
        {"current": "services.html", "schema": service_schema(
            "Brand identity and creative direction",
            "Identity systems including marks, type, colour, layout rules and applied examples.",
        )},
    ),
    (
        "services-technology.html",
        "Websites, automation, AI and digital systems | TRL",
        "Fast, accessible websites and the automation that removes repetitive work: WhatsApp flows, orders, follow-ups, AI assistants and internal tools. Projects are scoped to your requirements and priced in a written proposal.",
        services.services_technology(),
        {"current": "services.html", "schema": service_schema(
            "Website and systems development",
            "Static, accessible websites plus automation flows, AI assistants and internal tools for small businesses, scoped and priced in a written proposal.",
        )},
    ),
    (
        "services-ventures.html",
        "Digital products and ventures in development | TRL",
        "Templates, small business tools, guides and future platforms — clearly labelled as in development. Nothing on this page is for sale.",
        services.services_ventures(),
        {"current": "services.html"},
    ),
    (
        "projects.html",
        "Selected work — live projects, demonstrations, templates | TRL",
        "Three honest entries: this website (live), an enquiry-to-order flow (demonstration) and the Systems Map (deliverable template). No invented clients.",
        work.projects(),
        {"current": "projects.html"},
    ),
    (
        "how-it-works.html",
        "How we work — from first message to handover | TRL",
        "The project process: a free first conversation, requirements discussion, tailored written proposal, agreed fixed price and approved execution.",
        work.how_it_works(),
        {"current": "how-it-works.html"},
    ),
    (
        "pricing.html",
        "Pricing & how we work — free first conversation | TRL",
        "Start with a free project discussion. Receive a tailored proposal with scope, deliverables, timeline, fixed price, payment schedule and exclusions before any work begins.",
        work.pricing(),
        {},
    ),
    (
        "about.html",
        "About TRL — a creative and technology brand in Pakistan",
        "What TRL is, why it exists, the mission behind it and the approach it takes: understand first, agree scope in writing, build in small steps, hand over properly.",
        core.about(),
        {"current": "about.html"},
    ),
    (
        "founder.html",
        "Rashid Muhammad — founder of TRL, The Right Lifestyle",
        "Rashid Muhammad founded TRL in Rawalpindi. The direction behind the brand, the philosophy it is built on and how he works with clients.",
        core.founder(),
        {"current": "about.html", "schema": {
            "@context": "https://schema.org",
            "@type": "Person",
            "name": "Rashid Muhammad",
            "jobTitle": "Founder",
            "worksFor": {"@type": "Organization", "name": "TRL — The Right Lifestyle"},
            "url": BASE + "founder.html",
        }},
    ),
    (
        "who-we-help.html",
        "Who we help — individuals, businesses and partners | TRL",
        "Individuals with an idea, new entrepreneurs, local businesses, creators, small teams and future partners — plus an honest list of who TRL is not for.",
        core.who_we_help(),
        {},
    ),
    (
        "faq.html",
        "Questions and answers about TRL, pricing and process",
        "What TRL does, how the free initial discussion works, how proposals and fixed project prices are agreed, and what this website does with your information.",
        FAQ_BODY,
        {"schema": FAQ_SCHEMA},
    ),
    (
        "contact.html",
        "Contact TRL — start a free conversation",
        "Start with a free discussion by WhatsApp, email or the enquiry form. Requirements are understood before a tailored fixed-price proposal is prepared.",
        support.contact(),
        {"current": "contact.html"},
    ),
    (
        "privacy.html",
        "Privacy policy — what this website does with data | TRL",
        "This is a static site with no cookies, no analytics and no server-side form. What is collected, what is not, and how to ask for your data to be removed.",
        legal.privacy(),
        {},
    ),
    (
        "terms.html",
        "Terms of service | TRL",
        "The free initial discussion, written fixed-price project proposals, payment schedules, scope changes and service terms for TRL engagements in Pakistan.",
        legal.terms(),
        {},
    ),
    (
        "404.html",
        "Page not found | TRL",
        "The page you were looking for does not exist. Use the links below to get back to the services, the work, pricing or the contact page.",
        legal.not_found(),
        {"noindex": True},
    ),
]


def write_pages():
    written = []
    for fname, title, desc, body, kwargs in PAGES:
        html = ui.page(fname, title, desc, body, **kwargs)
        (ROOT / fname).write_text(html, encoding="utf-8")
        written.append((fname, len(html)))
    return written


def write_sitemap():
    urls = []
    for fname, *_ in PAGES:
        if fname == "404.html":
            continue
        loc = BASE if fname == "index.html" else BASE + fname
        priority = "1.0" if fname == "index.html" else ("0.9" if fname in ("services.html", "contact.html") else "0.7")
        urls.append(
            f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{TODAY}</lastmod>\n"
            f"    <changefreq>monthly</changefreq>\n    <priority>{priority}</priority>\n  </url>\n"
        )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(urls)
        + "</urlset>\n"
    )
    (ROOT / "sitemap.xml").write_text(xml, encoding="utf-8")
    return len(urls)


def write_robots():
    (ROOT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\nSitemap: " + BASE + "sitemap.xml\n",
        encoding="utf-8",
    )


def write_manifest():
    import json
    manifest = {
        "name": "TRL — The Right Lifestyle",
        "short_name": "TRL",
        "description": "Creative and technology brand: business guidance, brand identity, websites, automation and digital products.",
        "start_url": "./",
        "scope": "./",
        "display": "standalone",
        "background_color": "#ffffff",
        "theme_color": "#0c0c0c",
        "lang": "en",
        "icons": [
            {"src": "assets/img/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
            {"src": "assets/img/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        ],
    }
    (ROOT / "manifest.webmanifest").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    pages = write_pages()
    count = write_sitemap()
    write_robots()
    write_manifest()
    total = sum(size for _, size in pages)
    print(f"Built {len(pages)} pages · {total:,} bytes of HTML")
    for fname, size in pages:
        print(f"  {fname:26} {size:>7,} B")
    print(f"Sitemap: {count} URLs · robots.txt · manifest.webmanifest")
    print(f"Brand: {BRAND} · free initial discussion · tailored fixed-price proposals")
