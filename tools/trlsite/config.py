"""Single source of truth for brand, contact and offer settings.

Public brand and contact facts, pricing approach, phone numbers, URLs and
shared enquiry messaging are declared here. Change a value once, rebuild, and
every page follows. Sensitive identity details are retained only for internal
accounting/legal use and are not included in public offers.
"""
from urllib.parse import quote

# ── Identity ────────────────────────────────────────────────────────────────
BRAND = "The Right Lifestyle"
ABBR = "TRL"
FOUNDER = "Rashid Muhammad"
FOUNDER_LEGAL = "Rashid Muhammad Amir"   # as it appears on payment records
CITY = "Rawalpindi"
REGION = "Punjab"
COUNTRY = "Pakistan"
TAGLINE = "Ideas deserve execution."
POSITIONING = (
    "TRL is a creative and technology brand. We help people and businesses "
    "turn ideas into something real — through strategy, design, digital "
    "solutions and hands-on execution."
)
PHILOSOPHY = "Success means more when it creates opportunities for others."
FOUNDED_NOTE = "Founder-led, working from Rawalpindi with clients across Pakistan."

# ── URLs ────────────────────────────────────────────────────────────────────
BASE = "https://therightlifestyle.github.io/TheRightLifestyle/"
SITE = BASE                      # canonical prefix (trailing slash)
OG_IMAGE = BASE + "assets/img/og-image.png"
SITE_NAME = "TRL — " + BRAND

# ── Contact ─────────────────────────────────────────────────────────────────
PHONE_DISPLAY = "+92 319 0091457"
WA_NUMBER = "923190091457"
EMAIL = "officialtrlservice@gmail.com"
HOURS = "Every day, 10am–10pm PKT"
IG = "https://www.instagram.com/the.right.lifestyle/"
TT = "https://www.tiktok.com/@the.right.lifestyle"

# ── Public pricing approach ─────────────────────────────────────────────────
# The first conversation is free; project work is never free by implication.
FREE_DISCUSSION = "The initial conversation is free and carries no obligation."
PROPOSAL_PROMISE = (
    "Before paid work begins, both sides agree in writing on the scope, "
    "deliverables, timeline, fixed project price, payment schedule and exclusions."
)

# Internal/legal identity records are retained; these are not public price offers.
FOUNDER_LEGAL = "Rashid Muhammad Amir"   # as it appears on payment records
EASYPAISA_NAME = FOUNDER_LEGAL
LEGAL_UPDATED = "17 December 2026"

# ── Service status vocabulary (used as tags across the site) ────────────────
STATUS = {
    "live": ("Available now", "tag--live"),
    "request": ("By request", "tag--request"),
    "dev": ("In development", "tag--dev"),
}


def wa(text: str) -> str:
    """Build a WhatsApp deep link with a pre-filled opening message."""
    return f"https://wa.me/{WA_NUMBER}?text={quote(text)}"


WA_HELLO = wa(
    "Assalam o Alaikum Rashid, I would like to start with a free conversation "
    "about my project. I understand paid work is proposed in writing — with "
    "scope, deliverables, timeline, fixed price, payment schedule and exclusions "
    "— and starts only after I approve it. Here is what I have in mind: "
)
MAIL_HELLO = (
    "mailto:" + EMAIL
    + "?subject=" + quote("Start a free conversation with TRL", safe="")
    + "&body=" + quote(
        "Hi Rashid,\n\nI would like to start with a free conversation about a project. "
        "Before any paid work begins, I understand I will receive a written proposal "
        "stating the scope, deliverables, timeline, fixed price, payment schedule and exclusions.\n\n"
        "Here is what I have in mind:\n",
        safe="",
    )
)
WA_SERVICE = wa(
    "Hi Rashid, I would like to discuss a service and start with a free initial conversation. "
    "Please help me understand the right scope and proposal for my needs. The area I am interested in is: "
)

# ── Navigation ──────────────────────────────────────────────────────────────
# (file, label) — order is the on-page order, desktop and mobile.
NAV = [
    ("services.html", "Services"),
    ("projects.html", "Work"),
    ("how-it-works.html", "How we work"),
    ("about.html", "About"),
    ("contact.html", "Contact"),
]

FOOTER_COLS = [
    ("Work", [
        ("services.html", "Services"),
        ("projects.html", "Selected work"),
        ("how-it-works.html", "How we work"),
        ("pricing.html", "Pricing & how we work"),
    ]),
    ("Brand", [
        ("about.html", "About TRL"),
        ("founder.html", "Founder"),
        ("who-we-help.html", "Who we help"),
        ("faq.html", "Questions"),
    ]),
]
