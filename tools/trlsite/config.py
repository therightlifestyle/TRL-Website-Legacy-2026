"""Single source of truth for brand, contact and offer settings.

Everything the site publishes — prices, phone numbers, URLs, the founder's
name — is declared here and nowhere else. Change a value once, rebuild, and
every page follows.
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

# ── Offers (confirmed with the founder) ─────────────────────────────────────
AUDIT = "1,500"
AUDIT_AFTER = "3,000"
BUILD = "15,000"
BUILD_AFTER = "25,000"
CARE = "3,000–5,000"
FOUNDING_CLIENTS = 50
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
    "Assalam o Alaikum Rashid, I found The Right Lifestyle website. "
    "I'd like to talk about a project. Here is what I have in mind: "
)
WA_AUDIT = wa(
    f"Hi Rashid, I'd like to book the Systems Audit (PKR {AUDIT} founding price). "
    "My business is: "
)
WA_BUILD = wa(
    f"Hi Rashid, I'm interested in a System Build (PKR {BUILD} founding price). "
    "My business is: "
)
WA_CARE = wa("Hi Rashid, please add me to the Care Plan waitlist. My business is: ")
WA_SERVICE = wa(
    "Hi Rashid, I'd like to ask about a service. The area I'm interested in is: "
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
        ("pricing.html", "Pricing & ways to start"),
    ]),
    ("Brand", [
        ("about.html", "About TRL"),
        ("founder.html", "Founder"),
        ("who-we-help.html", "Who we help"),
        ("faq.html", "Questions"),
    ]),
]
