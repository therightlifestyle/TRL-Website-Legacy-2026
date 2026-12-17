"""Privacy, terms and the 404 page."""
from ..config import (
    AUDIT, BRAND, BUILD, CITY, EMAIL, FOUNDER, LEGAL_UPDATED, PHONE_DISPLAY,
    WA_HELLO,
)
from ..ui import btn, cta_panel, linkarrow


def _legal(title, kicker, lead, sections, updated=LEGAL_UPDATED):
    toc = "".join(
        f'<li><a href="#{anchor}">{heading}</a></li>' for anchor, heading, _ in sections
    )
    body_html = "".join(
        f'<section class="stack" id="{anchor}" style="padding-top:2.6rem">'
        f'<h2 class="h3">{heading}</h2>{content}</section>'
        for anchor, heading, content in sections
    )
    cta = cta_panel(
        "Questions about this page?",
        'Write to <a href="mailto:' + EMAIL + '" style="color:inherit">' + EMAIL + '</a> and you will get a plain answer.',
        ("Contact TRL", "contact.html"),
    )
    return f"""
<section class="phero">
  <div class="wrap wrap--wide">
    <div class="phero__grid">
      <div>
        <p class="kicker"><b>{kicker}</b> Legal</p>
        <h1 class="h1" style="margin-top:1rem">{title}</h1>
        <p class="lead">{lead}</p>
      </div>
      <div class="phero__aside">
        <p class="small">Last updated: {updated}</p>
        <p class="small">{BRAND} · {CITY}, Pakistan</p>
        <p class="small"><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap wrap--wide">
    <div class="split">
      <nav class="rail" aria-label="On this page">
        <div class="rail__box"><h2>Contents</h2><ul>{toc}</ul></div>
      </nav>
      <div>{body_html}</div>
    </div>
  </div>
</section>

{cta}
"""


def privacy():
    sections = [
        ("summary", "The short version",
         "<p>This is a static website. It has no accounts, no database, no cookies, no analytics and no advertising scripts. Nothing you type into the enquiry form is transmitted to or stored by this site — the form only assembles a message in your browser and hands it to WhatsApp or your email app.</p>"),
        ("who", "Who is responsible",
         f"<p>{BRAND} (“TRL”) is a creative and technology brand operated by {FOUNDER}, based in {CITY}, Pakistan. For any privacy question, contact <a href=\"mailto:{EMAIL}\">{EMAIL}</a>.</p>"),
        ("website", "What this website collects",
         "<p><strong>Nothing directly.</strong> The site is served as static files. It sets no cookies, uses no localStorage for tracking, runs no analytics, and loads no third-party fonts, images or scripts. Fonts are self-hosted.</p>"
         "<p>Like any web host, GitHub Pages records standard technical request information (such as IP address, browser type and the page requested) in server logs that are controlled by GitHub, not by TRL. See GitHub’s privacy statement for how that data is handled.</p>"),
        ("form", "The enquiry form",
         "<p>The form on the contact page is processed entirely in your browser. When you choose “Send on WhatsApp” or “Send by email”, your device opens WhatsApp or your email application with a prepared message. No copy is sent to a TRL server, and none is stored on this website.</p>"
         "<p>If you then send the message, it reaches TRL through WhatsApp or email — services with their own privacy policies — and TRL receives whatever you chose to include.</p>"),
        ("messages", "What happens to messages you send",
         "<p>Messages sent by WhatsApp, email, Instagram or TikTok are kept only as long as needed to answer you and, if a project proceeds, to run and document it. They are not sold, rented or added to a marketing list, and no newsletter is operated.</p>"
         "<p>You can ask for a copy of what is held about you, or ask for it to be deleted, by writing to the email address above. Requests are answered within a reasonable period.</p>"),
        ("third", "Third-party services",
         "<p>Contact happens through WhatsApp (Meta), email (Google), Instagram (Meta), TikTok (ByteDance) and site hosting (GitHub). Using those services means their own terms and privacy policies apply. TRL does not control them and does not share information with them beyond what you send directly.</p>"),
        ("payments", "Payments",
         "<p>Payments are made by Easypaisa or bank transfer. TRL does not process card details and does not store financial account numbers. Payment records (amount, date, purpose) are retained for accounting purposes.</p>"),
        ("rights", "Your rights",
         "<p>You may ask what personal information TRL holds about you, request a correction, or request deletion. Where a request conflicts with a legal or accounting obligation, that will be explained in the reply.</p>"),
        ("children", "Children",
         "<p>The site is not directed at children and TRL does not knowingly collect information from anyone under 18. If you believe a child has sent information, write to the email above and it will be removed.</p>"),
        ("changes", "Changes to this policy",
         f"<p>If the site starts using analytics, a form backend or any other data collection, this page will be updated before those features go live, and the date at the top will change. Last update: {LEGAL_UPDATED}.</p>"),
    ]
    return _legal(
        "Privacy policy",
        "01",
        "What this website does with information — and what it deliberately does not do.",
        sections,
    )


def terms():
    sections = [
        ("agreement", "1 · Agreement",
         "<p>These terms apply to services provided by TRL — The Right Lifestyle, operated by Rashid Muhammad in Rawalpindi, Pakistan. By engaging TRL, you agree to them. Where a written project scope says something different, the scope takes precedence for that project.</p>"),
        ("services", "2 · Services",
         f"<p>TRL provides business guidance, creative work and technology services as described on this website. Services marked “by request” are accepted at TRL’s discretion. Services marked “in development” are not offered for sale, and no payment is accepted for them.</p>"
         f"<p>Published offers: a Systems Audit at PKR {AUDIT} (founding price), and website or system builds from PKR {BUILD} (founding price).</p>"),
        ("quotes", "3 · Quotes and scope",
         "<p>Every project begins with a written scope stating deliverables, sequence, timeline and total price. A quote is valid for 14 days unless stated otherwise. Work outside the agreed scope is quoted separately and does not begin until approved in writing.</p>"),
        ("payment", "4 · Payment",
         "<p>Builds: 50% before work begins, 50% before handover. Audits: full amount upfront, or half before delivery and half on delivery. Payment is by Easypaisa or bank transfer in PKR.</p>"
         f"<p>Always confirm account details directly on WhatsApp {PHONE_DISPLAY} or by email before sending money. TRL is not responsible for payments made to details obtained elsewhere.</p>"
         "<p>Invoices and payment confirmations are issued in writing. Late payment may pause work.</p>"),
        ("delivery", "5 · Delivery and timelines",
         "<p>Timelines begin when the agreed content, access and approvals are provided. Delays caused by missing content, unavailable approvers or third-party services extend the timeline proportionally.</p>"
         "<p>Work is shown on a staging link and launches after written approval.</p>"),
        ("revisions", "6 · Feedback and revisions",
         "<p>Two rounds of feedback are included in a standard build. Each round is collected once, in writing. Additional rounds, or changes of direction after approval, are quoted as extra work.</p>"),
        ("ownership", "7 · Ownership and licences",
         "<p>On final payment, you own the deliverables created specifically for you: design files, written content, code and accounts. TRL retains ownership of its own pre-existing tools, methods and internal components, and grants you a perpetual licence to use them as part of the delivered work.</p>"
         "<p>Third-party assets (fonts, libraries, stock images) remain under their own licences, which are listed at handover where relevant.</p>"),
        ("client", "8 · Your responsibilities",
         "<p>You confirm that material you supply — text, images, logos, data — is yours to use or properly licensed, and that the business complies with applicable Pakistani law. You provide reasonable access to accounts and one named approver.</p>"),
        ("confidentiality", "9 · Confidentiality",
         "<p>Business information shared during a project is treated as confidential and is not disclosed to third parties, except where needed to deliver the work (for example, a hosting provider) or where required by law.</p>"
         "<p>TRL may describe a project in general terms publicly unless you request otherwise in writing.</p>"),
        ("third", "10 · Third-party services",
         "<p>Projects may use third-party platforms such as hosting, WhatsApp, email or payment providers. Their availability, pricing and policies are outside TRL’s control. TRL is not liable for outages, policy changes or account actions taken by those providers.</p>"),
        ("liability", "11 · Limitation of liability",
         "<p>TRL provides professional services with reasonable care and skill, but does not guarantee specific commercial outcomes such as revenue, ranking or conversion rates. TRL’s total liability for any claim is limited to the amount paid for the specific engagement, except where the law does not allow such a limit.</p>"),
        ("cancel", "12 · Cancellation and refunds",
         "<p>Work not yet started: the deposit is refundable in full. Work started but not delivered: refunded in proportion to the work not yet performed. Work delivered and accepted: not refundable.</p>"
         "<p>If TRL cannot complete an agreed scope, the undelivered portion is refunded.</p>"),
        ("law", "13 · Governing law",
         "<p>These terms are governed by the laws of Pakistan, and disputes fall under the jurisdiction of the courts of Rawalpindi, Punjab.</p>"),
        ("changes", "14 · Changes",
         f"<p>These terms may be updated as the services change. The version in force for a project is the one supplied with its written scope. Last update: {LEGAL_UPDATED}.</p>"),
        ("contact", "15 · Contact",
         f"<p>{BRAND} — {CITY}, Pakistan. Email <a href=\"mailto:{EMAIL}\">{EMAIL}</a> · WhatsApp {PHONE_DISPLAY}.</p>"),
    ]
    return _legal(
        "Terms of service",
        "02",
        "The agreement behind the work: scope, payment, delivery, ownership and the limits of both sides’ liability.",
        sections,
    )


def not_found():
    return f"""
<section class="hero" style="padding-bottom:clamp(3rem,6vw,5rem)">
  <div class="hero__bg" aria-hidden="true"></div>
  <div class="wrap wrap--wide">
    <div class="hero__inner">
      <div class="hero__copy">
        <p class="kicker"><b>404</b> Page not found</p>
        <h1 class="display hero__title" style="max-width:14ch">This page has moved on.</h1>
        <p class="hero__sub">The link is broken or the page no longer exists. Everything worthwhile is one step away.</p>
        <div class="actions hero__actions">
          {btn("Back to home", "index.html", "light", ico="arrow")}
          {btn("Explore services", "services.html", "outline-light")}
        </div>

      </div>
      <div class="stage" style="min-height:0">
        <div class="founder-card" style="width:100%">
          <span class="founder-card__mark" aria-hidden="true">404</span>
          <div>
            <p class="founder-card__name">Nothing here.</p>
            <p class="founder-card__role">But the rest of the site works.</p>
          </div>
          <p class="founder-card__line">Start with the four areas of work, the three honest project entries, or send a message directly.</p>
          <div class="actions">{btn("Start a project", "contact.html", "outline-light", sm=True)}</div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap wrap--wide">
    <div class="grid grid--4">
      <a class="card reveal" href="services.html"><div class="card__top"><span class="card__num">01</span></div><h2 class="h3 card__title">Services</h2><p>Four areas of work, each honestly labelled.</p><span class="card__foot"><span>Explore</span><span class="card__arrow" aria-hidden="true">→</span></span></a>
      <a class="card reveal" href="projects.html"><div class="card__top"><span class="card__num">02</span></div><h2 class="h3 card__title">Work</h2><p>Three entries: live, demonstration, template.</p><span class="card__foot"><span>See work</span><span class="card__arrow" aria-hidden="true">→</span></span></a>
      <a class="card reveal" href="pricing.html"><div class="card__top"><span class="card__num">03</span></div><h2 class="h3 card__title">Pricing</h2><p>Audit, builds and what is still in development.</p><span class="card__foot"><span>See prices</span><span class="card__arrow" aria-hidden="true">→</span></span></a>
      <a class="card reveal" href="contact.html"><div class="card__top"><span class="card__num">04</span></div><h2 class="h3 card__title">Contact</h2><p>Start a project with one message.</p><span class="card__foot"><span>Get in touch</span><span class="card__arrow" aria-hidden="true">→</span></span></a>
    </div>
  </div>
</section>
"""
