"""Work, process and pricing pages."""
from ..config import (
    AUDIT, AUDIT_AFTER, BUILD, BUILD_AFTER, CARE, EASYPAISA_NAME, EMAIL,
    FOUNDING_CLIENTS, HOURS, PHONE_DISPLAY, WA_AUDIT, WA_BUILD, WA_CARE, WA_HELLO,
)
from ..ui import (
    art, bullets, btn, card, cta_panel, deflist, facts, linkarrow, rows,
    section_head, shot, stats, steps, tag,
)


# ── PROJECTS ────────────────────────────────────────────────────────────────
def projects():
    body = f"""
<section class="phero">
  <div class="wrap wrap--wide">
    <div class="phero__grid">
      <div>
        <p class="kicker"><b>01</b> Selected work</p>
        <h1 class="h1" style="margin-top:1rem">Small portfolio. Every item labelled.</h1>
        <p class="lead">TRL is early. Rather than fill this page with invented clients, it holds three honest entries: one live project, one demonstration and one deliverable template.</p>
        <div class="actions mt-m">{btn("Start a project", "contact.html", "ink", ico="arrow")}{btn("How we work", "how-it-works.html", "line")}</div>
      </div>
      <div class="phero__aside">
        <div style="display:flex;gap:.5rem;flex-wrap:wrap"><span class="tag tag--live">Live</span><span class="tag tag--dev">Demonstration</span><span class="tag tag--request">Template</span></div>
        <p class="small">Nothing here names a client, quotes a result or shows work that does not exist.</p>
        <div class="stats" style="grid-template-columns:1fr 1fr">
          <div><b>3</b><span>entries</span></div>
          <div><b>0</b><span>invented clients</span></div>
        </div>
      </div>
    </div>
  </div>
</section>

<article class="section" id="trl-site">
  <div class="wrap wrap--wide">
    <div class="section-head-inline" style="display:flex;flex-wrap:wrap;gap:1rem;align-items:center;justify-content:space-between;margin-bottom:1.6rem">
      <div>
        <p class="kicker"><b>P.01</b> Live project</p>
        <h2 class="h2" style="margin-top:.5rem">The Right Lifestyle — brand &amp; website</h2>
      </div>
      <div>{tag("live")}</div>
    </div>
    <div class="showcase__devices">
      <div class="frame stage__browser" style="position:static;width:100%;transform:none;animation:none">
        <div class="frame__bar" aria-hidden="true"><i></i><i></i><i></i><span></span></div>
        {shot("assets/img/shot-services-desktop.jpg", "The TRL services page in a browser window: four illustrated areas of work.", width=1120, height=700)}
      </div>
      <div class="frame frame--phone stage__phone" style="position:static;width:100%;animation:none">
        {shot("assets/img/shot-projects-mobile.jpg", "The TRL projects page on a phone screen.", width=280, height=560)}
      </div>
    </div>
    <div class="split mt-l" style="margin-top:clamp(1.8rem,3vw,2.6rem)">
      <div class="stack">
        <p class="body-lg">Objective: replace an older, single-offer site with a complete brand presence that explains four areas of work and gives every visitor one clear next step.</p>
      </div>
      <div class="stack">
        <p class="body-lg">Work completed: positioning and copy; identity system (monogram, type, monochrome palette, single accent); a seventeen-page architecture; a hand-written HTML/CSS design system with no framework; responsive layouts from 320px to large desktops; accessibility work including keyboard navigation, focus states and contrast; a Python build step so pages share one source of truth; deployment on GitHub Pages.</p>
        {facts([
            ("Type", "Brand + website, in-house"),
            ("Stack", "Static HTML · CSS · vanilla JS · Python generator"),
            ("Status", "Live on GitHub Pages"),
        ])}
        <div class="actions mt-m"><a class="linkarrow" href="https://therightlifestyle.github.io/TheRightLifestyle/" target="_blank" rel="noopener">Open the live site <span aria-hidden="true">→</span></a></div>
      </div>
    </div>
  </div>
</article>

<article class="section section--canvas" id="enquiry-flow">
  <div class="wrap wrap--wide">
    <div class="feature feature--flip">
      <div class="feature__media">
        {art("flow", "Glowing nodes connected by thin lines forming a branching automation workflow on a dark background.", ratio="wide", sizes="(max-width: 1000px) 100vw, 52vw")}
      </div>
      <div class="stack">
        <p class="kicker"><b>P.02</b> Concept demonstration · {tag("dev")}</p>
        <h2 class="h2">Enquiry-to-order flow</h2>
        <p class="body-lg">Objective: show what happens to a customer message after it arrives, and how a small business stops losing requests between WhatsApp, Instagram and memory.</p>
        {bullets([
            "A structured opening message that captures the right details",
            "A short qualifying exchange, scripted and human-approved",
            "One record with the fields that matter, not a screenshot folder",
            "A confirmation to the customer and a single reminder if it goes quiet",
        ])}
        <p class="body-lg"><strong>This is a demonstration, not a client deployment.</strong> It contains no customer data and has not been sold as a live system.</p>
        <div class="actions mt-m">{btn("Ask about this flow", WA_BUILD, "ink", ext=True, ico="wa")}</div>
      </div>
    </div>
  </div>
</article>

<article class="section" id="systems-map">
  <div class="wrap wrap--wide">
    <div class="feature">
      <div class="feature__media">
        {art("business", "Business charts, grid paper, a ruler and a green notebook on a desk.", ratio="wide", sizes="(max-width: 1000px) 100vw, 52vw")}
      </div>
      <div class="stack">
        <p class="kicker"><b>P.03</b> Deliverable template · {tag("request")}</p>
        <h2 class="h2">The Systems Map</h2>
        <p class="body-lg">Objective: give a business owner one page that shows how work actually travels through their business — every step, every owner, every hand-off where something gets dropped.</p>
        <p class="body-lg">Work completed: the audit method and the document structure, tested against real business types in Pakistan — a shop, a clinic, an academy and an online seller. The map is the main artefact of the PKR {AUDIT} audit and is useful whether or not a build follows.</p>
        {facts([
            ("Type", "Audit deliverable"),
            ("Format", "One-page map + written findings"),
            ("Available", "With every Systems Audit"),
        ])}
        <div class="actions mt-m">{linkarrow("See the audit", "pricing.html#audit")}</div>
      </div>
    </div>
  </div>
</article>

<section class="section showcase">
  <div class="wrap wrap--wide">
    <div class="split split--visual">
      <div class="stack">
        <p class="kicker"><b>04</b> How we label work</p>
        <h2 class="h2">Three words, used strictly.</h2>
        <p class="body-lg"><strong>Live</strong> — built, deployed and running. You can open it and use it.</p>
        <p class="body-lg"><strong>Demonstration</strong> — designed and documented to show an approach. No client involved, no data inside.</p>
        <p class="body-lg"><strong>Template</strong> — a deliverable structure used inside paid engagements.</p>
        <p class="body-lg">No testimonials, client names, awards or statistics appear on this site, because none would be true yet. When real client work exists and the client agrees, it will be published with their permission.</p>
      </div>
      <div class="feature__media">
        {art("studio", "A calm studio interior with a long table and a green chair.", ratio="wide", sizes="(max-width: 1000px) 100vw, 50vw")}
      </div>
    </div>
  </div>
</section>

{cta_panel("Want to be the next entry?", "The first published client case studies will come from work done properly, with permission. If that sounds like the right pace, say hello.", ("Start a project", "contact.html"), ("See how we work", "how-it-works.html"))}
"""
    return body


# ── HOW WE WORK ─────────────────────────────────────────────────────────────
def how_it_works():
    first = steps([
        ("Discover", "You find TRL through a search, a link, a profile or a recommendation."),
        ("Explore", "You read the services, the work and this page, and decide whether the fit is real."),
        ("Enquire", "You send a message — WhatsApp, email or the enquiry form — describing the situation."),
        ("Requirements discussion", "A short conversation to understand the business, the constraint and the deadline."),
        ("Scope and price", "You receive a written scope: deliverables, sequence, timeline and total cost."),
    ])
    second = steps([
        ("Confirmation", "You approve the scope and pay the first instalment. The slot is booked."),
        ("Onboarding", "Access, content and any accounts are collected. A start date is confirmed."),
        ("Execution", "The work is built in visible stages, with agreed checkpoints and feedback windows."),
        ("Delivery", "Testing, launch and handover: files, access, documentation and a walkthrough."),
        ("Follow-up", "A support window for defects, and an honest conversation about anything ongoing."),
    ])

    body = f"""
<section class="phero phero--media">
  <div class="wrap wrap--wide">
    <div class="phero__grid">
      <div>
        <p class="kicker"><b>01</b> How we work</p>
        <h1 class="h1" style="margin-top:1rem">From first message to handover, in ten steps.</h1>
        <p class="lead">No mystery, no disappearing act. This is the entire process — including what you are expected to provide and when you will hear from us.</p>
        <div class="actions mt-m">{btn("Start at step three", "contact.html", "ink", ico="arrow")}{btn("See pricing", "pricing.html", "line")}</div>
      </div>
      <figure class="phero__visual">
        <img src="assets/img/art-flow-1400.jpg" srcset="assets/img/art-flow-800.jpg 800w, assets/img/art-flow-1400.jpg 1400w"
             sizes="(max-width: 1000px) 100vw, 44vw" alt="Glowing nodes and lines forming a branching workflow."
             width="1400" height="764" fetchpriority="high" decoding="async">
        <figcaption>First reply same working day · scope agreed in writing</figcaption>
      </figure>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {section_head("02", "The journey", "What happens, in order.", "Steps five to ten are where most projects either succeed or quietly fall apart — so they are the ones described in most detail.")}
    <div class="grid grid--2">
      <div>{first}</div>
      <div><div style="counter-reset: step 5">{second}</div></div>
    </div>
  </div>
</section>

<section class="section section--canvas">
  <div class="wrap">
    {section_head("03", "Working together", "Communication, approvals and delivery.", "All three are agreed before work starts, not negotiated afterwards.")}
    <div class="grid grid--3">
      {card("01", "Communication", f"WhatsApp for day-to-day, email for anything that needs a record. Replies during {HOURS}. One thread per project, so nothing lives in a personal chat.", "contact.html", foot="Contact", ico="mail")}
      {card("02", "Approvals", "Two feedback rounds are included in a standard build. Each round is collected once, in writing. A third round is quoted — not absorbed silently.", "pricing.html", foot="Pricing", ico="check")}
      {card("03", "Delivery", "Work is shown on a staging link, then tested across devices, keyboard and screen reader basics before launch. Launch waits for written approval.", "projects.html", foot="See work", ico="code")}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split split--visual">
      <div class="stack">
        <p class="kicker"><b>04</b> What we need from you</p>
        <h2 class="h2">A project moves at the speed of its content.</h2>
        <p class="body-lg">Most delays are not technical. They are a missing logo file, an unanswered question about prices, or copy that never arrives.</p>
        <p class="body-lg">Before the start date, have ready: the content and any existing brand files, access to the domain and hosting if they exist, and one person who can approve on behalf of the business.</p>
        <div class="actions mt-m">{linkarrow("What things cost", "pricing.html")}</div>
      </div>
      <div class="stack">
        {facts([
            ("Content", "Text, images and logo files — or a decision to have us write it"),
            ("Access", "Domain, hosting and any account we need to work in"),
            ("Decisions", "One named approver, reachable within a day"),
            ("Feedback", "Collected per round, in writing"),
            ("Time zone", "Pakistan Standard Time, UTC+5"),
        ])}
        {art("technology", "A dark code editor with green syntax highlights.", ratio="wide", sizes="(max-width: 1000px) 100vw, 46vw")}
      </div>
    </div>
  </div>
</section>

<section class="section showcase">
  <div class="wrap">
    <div class="split split--visual">
      <div class="stack">
        <p class="kicker"><b>05</b> Ways to start</p>
        <h2 class="h2">Three doors.</h2>
        <p class="body-lg"><strong>An audit</strong> — PKR {AUDIT}, founding price. A written map of the business and a priority list. The cheapest way to find out what to fix.</p>
        <p class="body-lg"><strong>A project</strong> — from PKR {BUILD} for a website build, or quoted per scope for design and business work.</p>
        <p class="body-lg"><strong>A conversation</strong> — free, no obligation, and it may end with “you do not need this yet”.</p>
        <div class="actions mt-m">{btn("See pricing", "pricing.html", "light")}{btn("Ask a question", WA_HELLO, "outline-light", ext=True, ico="wa")}</div>
      </div>
      <div class="feature__media">
        {art("ventures", "A matte black product prototype with a green light ring.", ratio="wide", sizes="(max-width: 1000px) 100vw, 50vw")}
      </div>
    </div>
  </div>
</section>

{cta_panel("Ready when you are.", "Send a message with the situation in a few lines. You will get a straight reply about fit, timing and cost.", ("Start a project", "contact.html"), ("Read the questions", "faq.html"))}
"""
    return body


# ── PRICING ─────────────────────────────────────────────────────────────────
def pricing():
    body = f"""
<section class="phero">
  <div class="wrap wrap--wide">
    <div class="phero__grid">
      <div>
        <p class="kicker"><b>01</b> Pricing</p>
        <h1 class="h1" style="margin-top:1rem">Three ways to work with TRL. All of them in writing.</h1>
        <p class="lead">Founding prices apply to the first {FOUNDING_CLIENTS} clients. Everything else is quoted per scope, before work begins — never after.</p>
        <div class="actions mt-m">{btn("Book an audit", WA_AUDIT, "ink", ext=True, ico="wa")}{btn("Ask a question", "contact.html", "line")}</div>
      </div>
      <div class="phero__aside">
        <p class="small">No hidden fees, no monthly retainer you did not ask for</p>
        <p class="small">50 / 50 payment split on builds</p>
        <p class="small">Easypaisa or bank transfer — details shared on WhatsApp</p>
        <div style="display:flex;gap:.5rem;flex-wrap:wrap"><span class="tag tag--live">Audit</span><span class="tag tag--live">Builds</span><span class="tag tag--dev">Care plan</span></div>
      </div>
    </div>
  </div>
</section>

<section class="section" id="audit">
  <div class="wrap wrap--wide">
    <div class="split split--visual">
      <div class="stack">
        <p class="kicker"><b>02</b> Entry offer</p>
        <h2 class="h2">The Systems Audit</h2>
        <div class="price-block">
          <b>PKR {AUDIT}</b>
          <span>Founding price · PKR {AUDIT_AFTER} standard · one-time</span>
        </div>
        <p class="body-lg">A structured look at how work moves through the business today, delivered as a one-page Systems Map and a short written priority list. Useful whether or not a build follows.</p>
        <div class="actions mt-m">{btn(f"Book on WhatsApp · PKR {AUDIT}", WA_AUDIT, "wa", ext=True, ico="wa")}{btn("Ask first", "contact.html", "line")}</div>
        <p class="small">Delivered in 3–5 working days. Included: a walkthrough call and the written findings.</p>
      </div>
      <div class="feature__media">
        {art("business", "Business charts, grid paper and a green notebook on a desk.", ratio="wide", sizes="(max-width: 1000px) 100vw, 50vw")}
      </div>
    </div>
    <div class="mt-l">{deflist([
        ("What it includes", "Systems map of one business, written findings, priority list, walkthrough call."),
        ("Who it is for", "Owners who suspect the day is being eaten by repetitive work and want evidence before spending on a build."),
        ("What you receive", "A PDF and a working document you can hand to anyone — including another developer."),
        ("What it is not", "A full strategy engagement, a website, or a promise that automation will fix a broken process."),
        ("Payment", "Full amount upfront, or the first half before the call and the rest on delivery."),
    ])}</div>
  </div>
</section>

<section class="section section--canvas" id="build">
  <div class="wrap wrap--wide">
    <div class="split split--visual">
      <div class="stack">
        <p class="kicker"><b>03</b> Project work</p>
        <h2 class="h2">System Build &amp; websites</h2>
        <div class="price-block">
          <b>From PKR {BUILD}</b>
          <span>Founding price · PKR {BUILD_AFTER} standard · final quote follows scope</span>
        </div>
        <p class="body-lg">A fixed-scope build: a website, an automation flow, or a small system that connects the tools the business already uses. The quote depends on the number of pages and flows, not on how long it takes to guess.</p>
        <div class="actions mt-m">{btn("Discuss a build", WA_BUILD, "wa", ext=True, ico="wa")}{btn("See technology services", "services-technology.html", "line")}</div>
        <p class="small">50% to start, 50% on delivery. Two feedback rounds included. Support window after launch.</p>
      </div>
      <div class="feature__media">
        {art("technology", "A dark code editor with green syntax highlights on a display.", ratio="wide", sizes="(max-width: 1000px) 100vw, 50vw")}
      </div>
    </div>
    <div class="mt-l">{deflist([
        ("What it includes", "Design, build, testing, deployment and handover documentation."),
        ("Scope", "Agreed in writing before payment. Extra work is quoted before it starts."),
        ("Timeline", "A single site typically takes 1–3 weeks from content handover."),
        ("Ownership", "Code, files and accounts transfer to you on final payment."),
        ("Payment", "50% deposit, 50% on delivery. Easypaisa or bank transfer."),
    ])}</div>
  </div>
</section>

<section class="section" id="care">
  <div class="wrap wrap--wide">
    <div class="split split--visual">
      <div class="stack">
        <p class="kicker"><b>04</b> Not yet available</p>
        <h2 class="h2">Care Plan {tag("dev")}</h2>
        <div class="price-block">
          <b>PKR {CARE}</b>
          <span>per month · in development · no waiting list, no charge</span>
        </div>
        <p class="body-lg">An ongoing arrangement for updates, small changes and monitoring. It is not open yet, and this page will not pretend otherwise: there is no price to pay and nothing to sign up for today.</p>
        <p class="body-lg">Until it exists, post-launch fixes are covered by the support window included in every build, and further changes are quoted individually.</p>
        <div class="actions mt-m">{btn("Ask about ongoing support", WA_CARE, "line", ext=True, ico="wa")}</div>
      </div>
      <div class="stack">
        {deflist([
            ("Intended scope", "Small content and design changes, updates, checks and light monitoring."),
            ("Status", "In development. Not sold, not billed, no commitments taken."),
            ("Meanwhile", "The support window included in a build covers defects after launch."),
            ("Why it is listed", "So the direction is visible — not so it can be bought early."),
        ])}
        {art("ventures", "A matte black product prototype with a thin green light ring.", ratio="wide", sizes="(max-width: 1000px) 100vw, 46vw")}
      </div>
    </div>
  </div>
</section>

<section class="section section--canvas">
  <div class="wrap">
    {section_head("05", "Payments &amp; terms", "Plain facts about money.", "Everything here matches the terms of service. If something is unclear, ask before paying.")}
    <div class="split split--visual">
      <div>
        {facts([
            ("Method", "Easypaisa or bank transfer. No card payments."),
            ("Easypaisa", f"{PHONE_DISPLAY} — {EASYPAISA_NAME}"),
            ("Build payments", "50% to start, 50% before handover"),
            ("Audit payment", "Full upfront, or half before and half on delivery"),
            ("Currency", "PKR only"),
            ("Invoices", "Written confirmation on WhatsApp or email for every payment"),
        ])}
      </div>
      <div class="contact-panel">
        <p class="body-lg">Before sending any money, confirm the account details on WhatsApp {PHONE_DISPLAY} or by email to <a href="mailto:{EMAIL}">{EMAIL}</a>. TRL will never ask for a payment to a different account name without a written, verified change.</p>
        <p class="body-lg">Refunds, cancellations and ownership are covered in the <a href="terms.html">terms of service</a>. The short version: work not yet started is refundable; work already delivered is not; everything you paid for becomes yours.</p>
      </div>
    </div>
  </div>
</section>

{cta_panel("Pick the smallest step that makes sense.", "Most people start with the audit. Some start with a conversation. Either is fine.", ("Book an audit", WA_AUDIT, True), ("Ask a question", "contact.html"))}
"""
    return body
