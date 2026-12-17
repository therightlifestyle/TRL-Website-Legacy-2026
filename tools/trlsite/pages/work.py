"""Work, process and pricing pages."""
from ..config import FREE_DISCUSSION, HOURS, MAIL_HELLO, PHONE_DISPLAY, PROPOSAL_PROMISE, WA_HELLO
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
        <div class="actions mt-m">{btn("Start a Free Conversation", "contact.html", "ink", ico="arrow")}{btn("How we work", "how-it-works.html", "line")}</div>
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
        <div class="actions mt-m">{btn("Start a Free Conversation", WA_HELLO, "ink", ext=True, ico="wa")}</div>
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
        <p class="body-lg">Work completed: the audit method and the document structure, tested against real business types in Pakistan — a shop, a clinic, an academy and an online seller. A Systems Map is one possible deliverable when it fits an agreed scope; it is not included by default.</p>
        {facts([
            ("Type", "Example project deliverable"),
            ("Format", "One-page map + written findings"),
            ("Available", "Only when included in an agreed proposal"),
        ])}
        <div class="actions mt-m">{linkarrow("Discuss a possible scope", "pricing.html#proposal")}</div>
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

{cta_panel("Want to be the next entry?", "The first published client case studies will come from work done properly, with permission. If that sounds like the right pace, say hello.", ("Start a Free Conversation", "contact.html"), ("See how we work", "how-it-works.html"))}
"""
    return body


# ── HOW WE WORK ─────────────────────────────────────────────────────────────
def how_it_works():
    first = steps([
        ("Discover", "You find TRL through a search, a link, a profile or a recommendation."),
        ("Explore", "You read the services, the work and this page, and decide whether the fit is real."),
        ("Enquire", "You send a message — WhatsApp, email or the enquiry form — describing the situation."),
        ("Requirements discussion", "A short conversation to understand the business, the constraint and the deadline."),
        ("Scope and price", "You receive a tailored written proposal defining scope, deliverables, timeline, fixed price, payment schedule and exclusions."),
    ])
    second = steps([
        ("Agreement", "Both sides approve the written proposal, including its payment schedule. No work begins before approval."),
        ("Onboarding", "Access, content and any accounts are collected. A start date is confirmed."),
        ("Execution", "The work is built in visible stages, with agreed checkpoints and feedback windows."),
        ("Delivery", "Testing, launch and handover: files, access, documentation and a walkthrough."),
        ("Follow-up", "Any post-delivery support included in the agreed proposal, plus a clear handover."),
    ])

    body = f"""
<section class="phero phero--media">
  <div class="wrap wrap--wide">
    <div class="phero__grid">
      <div>
        <p class="kicker"><b>01</b> How we work</p>
        <h1 class="h1" style="margin-top:1rem">A clear process from first message to handover.</h1>
        <p class="lead">No mystery, no disappearing act. This is the entire process — including what you are expected to provide and when you will hear from us.</p>
        <div class="actions mt-m">{btn("Start a Free Conversation", "contact.html", "ink", ico="arrow")}{btn("How pricing works", "pricing.html", "line")}</div>
      </div>
      <figure class="phero__visual">
        <img src="assets/img/art-flow-1400.jpg" srcset="assets/img/art-flow-800.jpg 800w, assets/img/art-flow-1400.jpg 1400w"
             sizes="(max-width: 1000px) 100vw, 44vw" alt="Glowing nodes and lines forming a branching workflow."
             width="1400" height="764" fetchpriority="high" decoding="async">
        <figcaption>Free initial discussion · scope agreed in writing</figcaption>
      </figure>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {section_head("02", "The journey", "What happens, in order.", "Every stage is clear. You know what is being discussed, what is proposed and what has been approved before work begins.")}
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
      {card("02", "Approvals", "Review points, feedback rounds and approval responsibilities are defined in the project proposal. Any change to scope is discussed and approved in writing before additional work starts.", "pricing.html", foot="Pricing", ico="check")}
      {card("03", "Delivery", "Where relevant, work is shared for review and tested against the requirements in the proposal. Delivery follows the agreed approval steps.", "projects.html", foot="See work", ico="code")}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split split--visual">
      <div class="stack">
        <p class="kicker"><b>04</b> What we need from you</p>
        <h2 class="h2">A project moves at the speed of its agreed inputs.</h2>
        <p class="body-lg">Most delays are not technical. They are a missing logo file, an unanswered question about prices, or copy that never arrives.</p>
        <p class="body-lg">The proposal will identify the content, access, approvals and other inputs needed for your project before a start date is agreed.</p>
        <div class="actions mt-m">{linkarrow("How project pricing works", "pricing.html")}</div>
      </div>
      <div class="stack">
        {facts([
            ("Content", "Text, images and logo files — or a decision to have us write it"),
            ("Access", "Domain, hosting and any account we need to work in"),
            ("Decisions", "An agreed approval contact and response process"),
            ("Feedback", "The review process stated in the proposal"),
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
        <p class="kicker"><b>05</b> Pricing &amp; agreement</p>
        <h2 class="h2">Talk first. Agree before work.</h2>
        <p class="body-lg">The initial conversation is free and carries no obligation. It does not include an audit, design, development or completed deliverable.</p>
        <p class="body-lg">If there is a fit, TRL prepares a tailored written proposal. It states the fixed price for the agreed scope, deliverables, timeline, payment schedule and exclusions.</p>
        <p class="body-lg">No work starts, and no additional cost is incurred, without your approval.</p>
        <div class="actions mt-m">{btn("How pricing works", "pricing.html", "light")}{btn("Start a Free Conversation", WA_HELLO, "outline-light", ext=True, ico="wa")}</div>
      </div>
      <div class="feature__media">
        {art("ventures", "A matte black product prototype with a green light ring.", ratio="wide", sizes="(max-width: 1000px) 100vw, 50vw")}
      </div>
    </div>
  </div>
</section>

{cta_panel("Start with a free conversation.", "Tell us what you need. We will discuss the requirements and prepare a written proposal before any paid work begins.", ("Start a Free Conversation", "contact.html"), ("Read the questions", "faq.html"))}
"""
    return body


# ── PRICING & HOW WE WORK ───────────────────────────────────────────────────
def pricing():
    process = steps([
        ("Discover", "Explore the services and tell us about the idea. The initial conversation is free, with no consultation charge and no obligation."),
        ("Understand", "We discuss your requirements, problem, goals, expectations, constraints and what a useful outcome would look like."),
        ("Create a proposal", "TRL prepares a tailored written proposal for the work being considered. It makes the scope and commitments clear before you decide."),
        ("Agree a fixed price", "Both sides review and agree the project price and payment arrangement in writing. No work begins until you approve the proposal."),
        ("Execute", "Once approved, work follows the agreed scope, deliverables, timeline and payment schedule. Nothing extra is started without written approval."),
    ])
    body = f"""
<section class="phero">
  <div class="wrap wrap--wide">
    <div class="phero__grid">
      <div>
        <p class="kicker"><b>01</b> Pricing &amp; how we work</p>
        <h1 class="h1" style="margin-top:1rem">Your vision. Your requirements. A price that makes sense.</h1>
        <p class="lead">Every business and every project is different. Tell us what you need. We will understand your requirements, recommend a suitable approach and prepare a clear, fixed-price proposal together.</p>
        <div class="actions mt-m">{btn("Start a Free Conversation", WA_HELLO, "ink", ext=True, ico="wa")}{btn("Email TRL", MAIL_HELLO, "line", ico="mail")}</div>
      </div>
      <div class="phero__aside">
        <p class="small"><strong>Free to start.</strong> {FREE_DISCUSSION}</p>
        <p class="small">{PROPOSAL_PROMISE}</p>
        <p class="small">Paid work, deliverables and third-party costs are never assumed or started without approval.</p>
        <span class="tag tag--live">Free initial discussion</span>
      </div>
    </div>
  </div>
</section>

<section class="section section--canvas" id="discover">
  <div class="wrap">
    <div class="split split--visual">
      <div class="stack">
        <p class="kicker"><b>02</b> Free to start</p>
        <h2 class="h2">Start with TRL for free.</h2>
        <p class="body-lg">The first conversation is for understanding the situation and seeing whether there is a fit. You can ask questions, explain the idea and discuss what matters — without paying a consultation fee.</p>
        <p class="body-lg"><strong>Free means the conversation only.</strong> It does not mean free research, audit, strategy document, design, website development, implementation or completed deliverables. If a paid assessment or other work is recommended, its scope and fixed price are presented for your approval first.</p>
        <div class="actions mt-m">{btn("Start a Free Conversation", WA_HELLO, "wa", ext=True, ico="wa")}{linkarrow("Explore services", "services.html")}</div>
      </div>
      <div class="contact-panel">
        <p class="kicker"><b>01</b> Discover</p>
        <h3 class="h3">A useful first conversation.</h3>
        {facts([
            ("Initial discussion", "Free — no consultation charge"),
            ("Your part", "Share the idea, needs or problem in your own words"),
            ("Our part", "Listen, ask questions and be honest about fit"),
            ("Commitment", "No obligation to proceed"),
        ])}
      </div>
    </div>
  </div>
</section>

<section class="section" id="process">
  <div class="wrap">
    {section_head("03", "From conversation to delivery", "A clear path, with agreement before work.", "The scope, price and payment schedule are settled before execution begins.")}
    {process}
  </div>
</section>

<section class="section section--canvas" id="proposal">
  <div class="wrap wrap--wide">
    <div class="split split--visual">
      <div class="stack">
        <p class="kicker"><b>04</b> Your tailored proposal</p>
        <h2 class="h2">Clear scope. Agreed price. No surprises.</h2>
        <p class="body-lg">Every proposal is based on the requirements discussed with you. The agreed fixed project price covers the work and deliverables listed in that scope — not an undefined package.</p>
        <p class="body-lg">If something changes, we explain the impact and provide a separate written price for approval. No hidden charges, no unauthorized extra work and no change to the agreed scope without your approval.</p>
      </div>
      <div class="stack">
        {facts([
            ("Scope", "What is included and what is outside the work"),
            ("Deliverables", "The specific work and files you will receive"),
            ("Timeline", "The proposed sequence and timing"),
            ("Fixed price", "The agreed price for the defined scope"),
            ("Payment schedule", "When payments are due, agreed before work"),
            ("Exclusions &amp; third-party costs", "Listed clearly and approved before any commitment"),
        ])}
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {section_head("05", "Before anything starts", "You stay in control of the decision.")}
    <div class="grid grid--3">
      {card("01", "Review the proposal", "Take time to check the deliverables, timeline, fixed price, payment schedule and exclusions.", "contact.html", foot="Ask a question", ico="check")}
      {card("02", "Approve in writing", "The project moves forward only after both sides agree to the proposal and payment arrangement.", "terms.html#quotes", foot="Read the terms", ico="pen")}
      {card("03", "Keep scope clear", "If a new request or outside cost comes up, it is discussed and agreed separately before proceeding.", "how-it-works.html", foot="How we work", ico="chart")}
    </div>
  </div>
</section>

{cta_panel("Let's discuss your project.", "Start with a free conversation. Tell us what you need, and we will work through the requirements before preparing a tailored proposal for your review.", ("Start a Free Conversation", WA_HELLO, True), ("Email TRL", MAIL_HELLO))}
"""
    return body
