"""Services: the overview page and the four area detail pages."""
from ..config import STATUS, WA_HELLO, WA_SERVICE

STATUS_LABEL = {k: v[0] for k, v in STATUS.items()}
STATUS_CLASS = {k: v[1] for k, v in STATUS.items()}
from ..ui import (
    area_card, art, bullets, btn, card, cta_panel, deflist, facts, linkarrow,
    plate, rows, section_head, stats, steps, tag,
)


# ── shared detail layout ────────────────────────────────────────────────────
def _detail(cfg):
    scope = bullets(cfg["scope"])
    deliverables = deflist(cfg["deliverables"])
    timeline = facts(cfg["timeline"])
    related = "".join(
        f'<li><a href="{h}">{t}</a></li>' for t, h in cfg["related"]
    )
    return f"""
<section class="phero phero--media">
  <div class="wrap wrap--wide">
    <div class="phero__grid">
      <div>
        <p class="kicker"><b>{cfg["num"]}</b> Services · {cfg["area"]}</p>
        <h1 class="h1" style="margin-top:1rem">{cfg["title"]}</h1>
        <p class="lead">{cfg["lead"]}</p>
        <div class="actions mt-m">{btn(cfg["cta"], cfg["cta_href"], "ink", ext=cfg.get("cta_ext", False), ico="arrow")}{btn("All services", "services.html", "line")}</div>
        <div class="hero__proof" style="--text-3:var(--text-3)">
          <span class="tag {STATUS_CLASS[cfg["status"]]}">{STATUS_LABEL[cfg["status"]]}</span>
          <span class="small" style="align-self:center">{cfg["start_note"]}</span>
        </div>
      </div>
      <figure class="phero__visual">
        <img src="assets/img/art-{cfg["plate"]}-1400.jpg"
             srcset="assets/img/art-{cfg["plate"]}-800.jpg 800w, assets/img/art-{cfg["plate"]}-1400.jpg 1400w"
             sizes="(max-width: 1000px) 100vw, 44vw" alt="{cfg["plate_alt"]}"
             width="1400" height="764" fetchpriority="high" decoding="async">
        <figcaption>{cfg["area"]} · area {cfg["num"]}</figcaption>
      </figure>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split">
      <div class="stack">
        <p class="kicker"><b>02</b> The problem</p>
        <h2 class="statement">{cfg["problem_title"]}</h2>
      </div>
      <div class="stack">
        {cfg["problem"]}
      </div>
    </div>
  </div>
</section>

<section class="section section--canvas">
  <div class="wrap">
    <div class="split">
      <div class="stack">
        <p class="kicker"><b>03</b> What we do</p>
        <h2 class="h2">{cfg["solution_title"]}</h2>
        <div class="stack">{cfg["solution"]}</div>
        <div class="actions mt-m">{btn(cfg["cta"], cfg["cta_href"], "ink", ext=cfg.get("cta_ext", False))}</div>
      </div>
      <div class="stack">
        <h3 class="h3">Possible scope</h3>
        <p class="small">The final scope is tailored to your requirements and agreed in writing before work begins.</p>
        {scope}
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {section_head("04", "Possible deliverables", "Defined for your project in the proposal.")}
    <div class="grid grid--2">
      <div>{deliverables}</div>
      <div class="stack">
        {plate(cfg["plate"], cfg["plate_alt"], ratio="wide")}
        <div class="stack-sm"><h3 class="h4">Timeline</h3>{timeline}</div>
      </div>
    </div>
  </div>
</section>

<section class="section section--canvas">
  <div class="wrap">
    {section_head("05", "Process", "How a project in this area runs.")}
    {steps(cfg["process"])}
  </div>
</section>

{cfg["examples"]}

{cta_panel(cfg["cta_title"], cfg["cta_text"], (cfg["cta"], cfg["cta_href"], cfg.get("cta_ext", False)), ("Start a Free Conversation", "contact.html"))}
"""


# ── overview ────────────────────────────────────────────────────────────────
def services():
    detail_rows = rows([
        ("Business", "Guidance, setup support, strategy and operational improvement for people building something.", "services-business.html"),
        ("Creative", "Brand identity, visual design, digital content, creative direction and digital presence.", "services-creative.html"),
        ("Technology", "Websites, web experiences, software solutions, AI, automation and digital systems.", "services-technology.html"),
        ("Digital products &amp; ventures", "Products, tools and platforms in development — clearly labelled as not yet available.", "services-ventures.html"),
    ])

    body = f"""
<section class="phero phero--media">
  <div class="wrap wrap--wide">
    <div class="phero__grid">
      <div>
        <p class="kicker"><b>01</b> Services</p>
        <h1 class="h1" style="margin-top:1rem">What TRL does — grouped, explained, and honestly labelled.</h1>
        <p class="lead">Four areas of work. Inside each one every service says what it is, who it helps, what you receive and how to start.</p>
        <div class="actions mt-m">{btn("Start a Free Conversation", "contact.html", "ink", ico="arrow")}{btn("How pricing works", "pricing.html", "line")}</div>
      </div>
      <figure class="phero__visual">
        <img src="assets/img/art-technology-1400.jpg" srcset="assets/img/art-technology-800.jpg 800w, assets/img/art-technology-1400.jpg 1400w"
             sizes="(max-width: 1000px) 100vw, 44vw" alt="A dark code editor with green syntax highlights on a modern display."
             width="1400" height="764" fetchpriority="high" decoding="async">
        <figcaption>Available now · by request · in development</figcaption>
      </figure>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {section_head("02", "The four areas", "Start with the area that matches your problem.")}
    <div class="grid grid--4">
      {area_card("A", "Business", "Direction, setup and operating model — the decisions that come before anything is designed.", "services-business.html", image="business", alt="Business charts, grid paper and a green notebook on a desk.", status="request", items=("Guidance", "Setup support", "Strategy"), foot="Explore")}
      {area_card("B", "Creative", "Identity and content that make a serious business look serious.", "services-creative.html", image="creative", alt="A brand identity kit with printed cards, swatches and embossed paper.", status="request", items=("Identity", "Visual design", "Content"), foot="Explore")}
      {area_card("C", "Technology", "Sites, automation, AI and internal systems — the area TRL delivers most often.", "services-technology.html", image="technology", alt="A dark code editor with green syntax highlights.", status="live", items=("Websites", "Automation", "Systems"), foot="Explore")}
      {area_card("D", "Ventures", "Digital products and tools being built for release later.", "services-ventures.html", image="ventures", alt="A matte black product prototype with a thin green ring.", status="dev", items=("Templates", "Tools", "Platforms"), foot="What is coming")}
    </div>
  </div>
</section>

<section class="section section--canvas">
  <div class="wrap">
    {section_head("03", "How the labels work", "Three statuses, no ambiguity.", "A service is only marked “available now” when TRL can deliver it properly, start to finish.")}
    <div class="grid grid--3">
      <div class="card reveal"><div class="card__top">{tag("live")}</div><h3 class="h3 card__title">Available now</h3><p>Scoped, priced and delivered as described. Booked through a short conversation and a written agreement.</p></div>
      <div class="card reveal"><div class="card__top">{tag("request")}</div><h3 class="h3 card__title">By request</h3><p>Real capability, accepted case by case depending on fit, timing and the size of the brief. Ask before assuming.</p></div>
      <div class="card reveal"><div class="card__top">{tag("dev")}</div><h3 class="h3 card__title">In development</h3><p>Not for sale. Announced so the direction is clear — never presented as something you can buy today.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {section_head("04", "All four, at a glance", "Choose a page for the full detail.")}
    {detail_rows}
  </div>
</section>

<section class="section section--canvas">
  <div class="wrap">
    <div class="split">
      <div class="stack">
        <p class="kicker"><b>05</b> Not sure which area</p>
        <h2 class="h2">Start with your requirements.</h2>
        <p class="body-lg">If something is not moving, tell us what is happening. We will discuss the situation first, then recommend an approach and prepare a tailored proposal. A process map, audit or other assessment is only included if it is agreed as paid project work.</p>
        <div class="actions mt-m">{btn("Start a Free Conversation", WA_HELLO, "ink", ext=True, ico="wa")}{linkarrow("How pricing works", "pricing.html")}</div>
      </div>
      <div class="contact-panel">
        <p class="kicker"><b>01</b> Free to start</p>
        <h3 class="h3">Discussion first. Decisions together.</h3>
        {facts([("Initial discussion", "Free — no consultation charge"), ("Next step", "A tailored written proposal if there is a fit"), ("Before work", "Scope, fixed price and terms agreed in writing")])}
      </div>
    </div>
  </div>
</section>

{cta_panel("Tell us the problem, not the solution.", "Describe what is not working. We will suggest the smallest useful intervention — even if that means a service outside the ones listed here.", ("Start a Free Conversation", "contact.html"), ("See how we work", "how-it-works.html"))}
"""
    return body


# ── A · BUSINESS ────────────────────────────────────────────────────────────
def services_business():
    cfg = {
        "num": "02",
        "area": "Business",
        "title": "Business guidance, setup support and strategy.",
        "lead": "For people who know what they want to build but need the commercial side made concrete — what to offer, who to serve, how to charge, and what to fix first.",
        "status": "request",
        "aside": "Accepted by request. Best suited to individuals and small businesses at the start or at a stuck point.",
        "start_note": "Quoted per engagement after a first conversation. No charge for the initial fit check.",
        "cta": "Start a Free Conversation",
        "cta_href": "contact.html",
        "problem_title": "Ambition is not the missing piece. Structure is.",
        "problem": (
            "<p class=\"body-lg\">Most people who ask for help with a business already have the energy and the idea. What they lack is a decision-making structure: a clear customer, a clear offer, a price that makes sense, and an order of operations for the next ninety days.</p>"
            "<p class=\"body-lg\">Without it, every decision becomes a guess and every priority competes with the last one.</p>"
        ),
        "solution_title": "A written plan you can act on this week.",
        "solution": (
            "<p class=\"body-lg\">We work through the situation in conversation, then produce a short, plain-language plan: the customer, the offer, the price logic, the immediate next steps and the things to stop doing.</p>"
            "<p class=\"body-lg\">It is deliberately short. A plan nobody re-reads is not a plan.</p>"
        ),
        "scope": [
            "Positioning and target customer definition",
            "Offer and pricing structure",
            "Basic operating model: who does what, in what order",
            "Digital business development priorities",
            "A 90-day sequence of work",
            "Where relevant: supplier, tool and platform choices",
        ],
        "deliverables": [
            ("Written plan", "A short document covering positioning, offer, price logic and next steps."),
            ("Decision list", "The open questions that need an answer before spending money."),
            ("Priority sequence", "What to do first, second and later — with reasons."),
            ("Follow-up session", "One call to work through objections or changes."),
        ],
        "timeline": [
            ("Timeline", "Set out in the written proposal"),
            ("Timeline", "Tailored to the agreed scope and stated in the proposal"),
            ("Delivery", "Written plan plus a call"),
        ],
        "process": [
            ("Conversation", "You describe the idea, the constraint and what has already been tried."),
            ("Fit check", "We confirm whether business guidance is the right intervention — sometimes it is a website, sometimes it is nothing."),
            ("Scope and quote", "You get a written scope, price and timeline before anything starts."),
            ("Work", "Research, questions, modelling the options, drafting the plan."),
            ("Handover", "The plan, the reasoning behind it, and a session to answer questions."),
        ],
        "plate": "business",
        "plate_alt": "Interlocking stone blocks forming steps, lit from a low angle — a study in sequence.",
        "examples": """
<section class="section">
  <div class="wrap">
    <div class="split">
      <div class="stack">
        <p class="kicker"><b>06</b> Examples</p>
        <h2 class="h2">What this looks like in practice.</h2>
      </div>
      <div class="stack">
        <p class="body-lg">There is no client case study to show for this area yet. Rather than invent one, here is the shape of a typical engagement:</p>
        <p class="body-lg">A first-time founder selling handmade goods wants to know whether to open a shop, sell online, or both. The deliverable is not a shop — it is a decision: which channel, which price, what to prove first, and what to build only after the first ten sales.</p>
        <div class="actions mt-m"><a class="linkarrow" href="projects.html">See the work that does exist <span aria-hidden="true">→</span></a></div>
      </div>
    </div>
  </div>
</section>""",
        "cta_title": "Bring the decision you are stuck on.",
        "cta_text": "A first conversation costs nothing. If business guidance is not what you need, we will point at what is.",
        "related": [
            ("Technology services", "services-technology.html"),
            ("How we work", "how-it-works.html"),
            ("Pricing", "pricing.html"),
        ],
    }
    return _detail(cfg)


# ── B · CREATIVE ────────────────────────────────────────────────────────────
def services_creative():
    cfg = {
        "num": "02",
        "area": "Creative",
        "title": "Brand identity, design and digital presence.",
        "lead": "For businesses whose work is better than the way it currently looks — and who need an identity that holds up across a website, a profile and a printed sign.",
        "status": "request",
        "aside": "Accepted by request. Most useful alongside a website project or a launch.",
        "start_note": "Quoted per scope. A single-asset request is welcome; a full identity is a project.",
        "cta": "Start a Free Conversation",
        "cta_href": "contact.html",
        "problem_title": "A good business with a forgettable surface loses work it never hears about.",
        "problem": (
            "<p class=\"body-lg\">Inconsistent logos, five different fonts, photographs taken in bad light and a bio that says nothing specific. None of it is fatal, and all of it costs enquiries.</p>"
            "<p class=\"body-lg\">People decide whether you look credible before they read a word.</p>"
        ),
        "solution_title": "One visual system, applied consistently.",
        "solution": (
            "<p class=\"body-lg\">Identity work starts with the business, not the mood board: who the customer is, what should be believed, what must never appear. Then the mark, type, colour and layout rules are built as one system with clear usage.</p>"
            "<p class=\"body-lg\">The output is as much a set of decisions as a set of files.</p>"
        ),
        "scope": [
            "Naming support where relevant",
            "Logotype and supporting mark",
            "Type and colour system with access contrast checked",
            "Layout and usage rules",
            "Application: site, social templates, print basics",
            "Content and photography direction",
        ],
        "deliverables": [
            ("Identity files", "Mark in the formats you actually need, light and dark."),
            ("Usage guide", "A short, practical document — not a 60-page brand book nobody opens."),
            ("Applied examples", "How it looks on a page, a profile and a printed item."),
            ("Source files and ownership", "Transferred to you on final payment."),
        ],
        "timeline": [
            ("Timeline", "Set out in the written proposal"),
            ("Identity project", "Timing agreed in the written proposal"),
            ("Individual deliverables", "Scope and timing agreed in the written proposal"),
        ],
        "process": [
            ("Brief", "What the business does, who it speaks to and what is wrong with the current look."),
            ("Direction", "Two or three routes, presented with reasoning — not a mood board guessing game."),
            ("Refinement", "One route developed properly, with feedback rounds agreed in scope."),
            ("Application", "The system applied to the things you actually use."),
            ("Handover", "Files, rules and a walkthrough."),
        ],
        "plate": "creative",
        "plate_alt": "Folded paper, plaster and stone in raking light — a study in material and composition.",
        "examples": """
<section class="section">
  <div class="wrap">
    <div class="split">
      <div class="stack">
        <p class="kicker"><b>06</b> Examples</p>
        <h2 class="h2">The first case study is this brand.</h2>
      </div>
      <div class="stack">
        <p class="body-lg">TRL’s own identity — the monogram, the type system, the monochrome palette with a single green accent — was designed in-house and is applied across this site, the social profiles and the document templates.</p>
        <p class="body-lg">Client identity work is accepted by request. When the first is complete and the client agrees, it will appear on the work page with a real description.</p>
        <div class="actions mt-m"><a class="linkarrow" href="projects.html#trl-site">See how the identity is applied <span aria-hidden="true">→</span></a></div>
      </div>
    </div>
  </div>
</section>""",
        "cta_title": "Send the brief, even if it is rough.",
        "cta_text": "A paragraph about the business and what feels wrong is enough to start. We will tell you what a sensible scope looks like.",
        "related": [
            ("Technology services", "services-technology.html"),
            ("Selected work", "projects.html"),
            ("Pricing", "pricing.html"),
        ],
    }
    return _detail(cfg)


# ── C · TECHNOLOGY ──────────────────────────────────────────────────────────
def services_technology():
    cfg = {
        "num": "02",
        "area": "Technology",
        "title": "Websites, automation, AI and the systems behind the work.",
        "lead": "The area TRL delivers most often: a site that explains the business, and the small systems that stop routine work from eating the week.",
        "status": "live",
        "aside": "Technology projects are scoped to your requirements; the agreed price is stated before work begins.",
        "start_note": "Start with a free discussion. Scope and payment schedule are agreed in the proposal.",
        "cta": "Start a Free Conversation",
        "cta_href": WA_HELLO,
        "cta_ext": True,
        "problem_title": "The website is out of date and the operation runs on memory.",
        "problem": (
            "<p class=\"body-lg\">Enquiries arrive on WhatsApp, Instagram, a phone call and sometimes a message to a family member. Orders are written in a notebook. Follow-ups happen when someone remembers. The website — if there is one — was built years ago and cannot be updated without a developer.</p>"
            "<p class=\"body-lg\">Each of those is small. Together they cap how much the business can grow.</p>"
        ),
        "solution_title": "A fast site, and the few systems that matter most.",
        "solution": (
            "<p class=\"body-lg\">We build static, fast, accessible websites that load quickly on a phone and can be maintained without a framework. Then, where it earns its place, we add one or two automated flows: a WhatsApp enquiry that captures the right details, an order that gets recorded, a reminder that sends itself.</p>"
            "<p class=\"body-lg\">Nothing is added because it is fashionable. Each piece has to remove work or prevent a loss.</p>"
        ),
        "scope": [
            "Website design and build, mobile-first, fast and accessible",
            "WhatsApp and enquiry flows with pre-filled, structured messages",
            "Order, booking and follow-up automation",
            "AI assistants for replies, summaries and drafting",
            "Internal tools: records, reports, simple dashboards",
            "Integrations between the tools you already use",
        ],
        "deliverables": [
            ("The live website", "Built, tested, deployed and documented."),
            ("Automation flows", "Configured, tested with real scenarios, with a plain-language diagram."),
            ("Handover pack", "Access, files, source, and a walkthrough recording or call."),
            ("Support", "Any support included is specified in the proposal."),
        ],
        "timeline": [
            ("Timeline", "Set out in the written proposal"),
            ("Website work", "Timeline agreed in the proposal"),
            ("Automation work", "Timeline agreed in the proposal"),
            ("Assessment", "Only if included in an agreed scope"),
        ],
        "process": [
            ("Requirements discussion", "Understand the goals, constraints and current situation."),
            ("Proposal", "Written scope, deliverables, timeline, fixed price, payment schedule and exclusions."),
            ("Build", "Design and development in visible steps, on a staging link."),
            ("Test", "Devices, keyboard, screen reader basics, links, forms, speed."),
            ("Delivery and handover", "Completed work and handover as set out in the approved proposal."),
        ],
        "plate": "technology",
        "plate_alt": "Brushed steel and black glass meeting at precise angles — a study in precision.",
        "examples": """
<section class="section">
  <div class="wrap">
    <div class="split">
      <div class="stack">
        <p class="kicker"><b>06</b> Examples</p>
        <h2 class="h2">The proof is this site, and a worked flow.</h2>
      </div>
      <div class="stack">
        <p class="body-lg">This website is the reference build: hand-written HTML and CSS, a Python generator, no framework, no tracker, no cookie banner, served from GitHub Pages. It scores well on the things that matter — weight, accessibility, keyboard use, mobile layout.</p>
        <p class="body-lg">The second example is a documented enquiry-to-order flow: what happens between a WhatsApp message and a confirmed order, written out step by step. It is a demonstration, not a client deployment, and it is labelled as one.</p>
        <div class="actions mt-m"><a class="linkarrow" href="projects.html">Open the work page <span aria-hidden="true">→</span></a></div>
      </div>
    </div>
  </div>
</section>""",
        "cta_title": "Start with a free conversation.",
        "cta_text": "Tell us what you need. We will understand the requirements and prepare a tailored written proposal with the scope, deliverables, timeline, fixed price, payment schedule and exclusions before any work begins.",
        "related": [
            ("Pricing & how we work", "pricing.html"),
            ("How we work", "how-it-works.html"),
            ("Who we help", "who-we-help.html"),
        ],
    }
    return _detail(cfg)


# ── D · VENTURES ────────────────────────────────────────────────────────────
def services_ventures():
    body = f"""
<section class="phero phero--media">
  <div class="wrap wrap--wide">
    <div class="phero__grid">
      <div>
        <p class="kicker"><b>02</b> Services · Digital products &amp; ventures</p>
        <h1 class="h1" style="margin-top:1rem">Digital products, tools and platforms — in development.</h1>
        <p class="lead">The long-term half of TRL: products that make the same clarity available to people who are not ready to hire anyone yet.</p>
        <div class="actions mt-m">{btn("Start a Free Conversation", "contact.html", "ink", ico="arrow")}{btn("See what is available now", "services-technology.html", "line")}</div>
        <p class="small mt-m">Nothing on this page is for sale. No prices, no dates and no waiting list — only the direction.</p>
      </div>
      <figure class="phero__visual">
        <img src="assets/img/art-ventures-1400.jpg" srcset="assets/img/art-ventures-800.jpg 800w, assets/img/art-ventures-1400.jpg 1400w"
             sizes="(max-width: 1000px) 100vw, 44vw" alt="A matte black product prototype with a thin green light ring on a concrete plinth."
             width="1400" height="764" fetchpriority="high" decoding="async">
        <figcaption>In development · concept visual, not a released product</figcaption>
      </figure>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split">
      <div class="stack">
        <p class="kicker"><b>03</b> Why products</p>
        <h2 class="statement">A service business can only serve the people who can afford it.</h2>
      </div>
      <div class="stack">
        <p class="body-lg">TRL starts with client work because that is where the real problems are — and because every project teaches something a product would have to know.</p>
        <p class="body-lg">The products come later, built from patterns that repeat: the same audit questions, the same enquiry flow, the same need for a clear page that says what a business does.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--canvas">
  <div class="wrap">
    {section_head("04", "In development", "What is being built, described honestly.", "No launch dates are published because none have been committed to.")}
    <div class="grid grid--2">
      <div class="card reveal"><div class="card__top"><span class="card__num">D.01</span>{tag("dev")}</div><h3 class="h3 card__title">Templates &amp; starter systems</h3><p>Reusable site and process templates for the business types TRL works with most — a shop, a clinic, a studio, an academy. The aim is a good starting point at a fraction of a custom build.</p></div>
      <div class="card reveal"><div class="card__top"><span class="card__num">D.02</span>{tag("dev")}</div><h3 class="h3 card__title">Small business tools</h3><p>Focused utilities that solve one problem properly: enquiry capture, order records, follow-up reminders. No suite, no subscription maze.</p></div>
      <div class="card reveal"><div class="card__top"><span class="card__num">D.03</span>{tag("dev")}</div><h3 class="h3 card__title">Guides &amp; knowledge</h3><p>Plain-language material on getting online, pricing work and automating the boring parts — written for people in Pakistan, not for Silicon Valley.</p></div>
      <div class="card reveal"><div class="card__top"><span class="card__num">D.04</span>{tag("dev")}</div><h3 class="h3 card__title">Future platforms</h3><p>Longer-horizon ventures, still at the sketching stage. They will appear here when there is something real to show.</p></div>
    </div>
  </div>
</section>

<section class="section section--ink">
  <div class="wrap">
    <div class="split">
      <div class="stack">
        <p class="kicker"><b>05</b> Meanwhile</p>
        <h2 class="h2">The services are open now.</h2>
      </div>
      <div class="stack">
        <p class="body-lg">Websites, automation, audits, identity work and business guidance are available today. If you want something from the product direction as a custom build, that is a conversation worth having — it may also become the reference for the product.</p>
        <div class="actions mt-m">{btn("Explore services", "services.html", "light")}{btn("Start a Free Conversation", "contact.html", "outline-light")}</div>
      </div>
    </div>
  </div>
</section>

{cta_panel("Have an idea that belongs in this list?", "If you are building something adjacent — a tool, a platform, a venture — TRL is open to conversations about collaboration.", ("Get in touch", "contact.html"), ("See who we work with", "who-we-help.html"))}
"""
    return body
