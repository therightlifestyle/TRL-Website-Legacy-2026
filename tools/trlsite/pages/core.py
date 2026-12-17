"""Core brand pages: home, about, founder, who we help."""
from ..config import (
    ABBR, CITY, EMAIL, FOUNDER, IG, MAIL_HELLO, PHILOSOPHY, PHONE_DISPLAY,
    POSITIONING, TT, WA_HELLO,
)
from ..ui import (
    area_card, art, browser_frame, bullets, btn, card, cta_panel, deflist, facts,
    icon, linkarrow, pcard, phone_frame, rows, section_head, shot, stats, steps,
    tag, ticker,
)


# ── HOME ────────────────────────────────────────────────────────────────────
def home():
    areas = (
        '<div class="grid grid--4">'
        + area_card("01", "Business",
                    "Strategy, setup and operating decisions — the thinking that comes before anything is designed.",
                    "services-business.html",
                    image="business", alt="Business charts, grid paper and a green notebook laid out on a desk.",
                    status="request", items=("Guidance &amp; strategy", "Setup support", "Operations"), foot="Business")
        + area_card("02", "Creative",
                    "Identity systems, visual design and content that make serious work look serious.",
                    "services-creative.html",
                    image="creative", alt="A brand identity kit: printed cards, swatches in black, white and green, embossed paper.",
                    status="request", items=("Brand identity", "Visual design", "Content"), foot="Creative")
        + area_card("03", "Technology",
                    "Websites, automation, AI and internal systems that carry the routine work.",
                    "services-technology.html",
                    image="technology", alt="A dark code editor with green syntax highlights on a modern display.",
                    status="live", items=("Websites", "Automation &amp; AI", "Systems"), foot="Technology")
        + area_card("04", "Ventures",
                    "Digital products, tools and platforms being built for release later.",
                    "services-ventures.html",
                    image="ventures", alt="A matte black product prototype with a thin green light ring on a concrete plinth.",
                    status="dev", items=("Templates", "Small tools", "Platforms"), foot="Ventures")
        + "</div>"
    )

    featured = rows([
        ("Systems mapping", "A possible scoped deliverable: see how work moves and where time is lost.", "pricing.html#proposal"),
        ("Websites &amp; digital presence", "A fast, honest site that explains what you do and gives people one clear next step.", "services-technology.html"),
        ("Automation &amp; AI", "WhatsApp flows, enquiry routing and assistants that answer the questions you repeat all day.", "services-technology.html"),
        ("Brand identity", "Name, mark, type, colour and the rules that keep them consistent.", "services-creative.html"),
        ("Content &amp; creative direction", "Photography, copy and layout guidance so your presence matches your work.", "services-creative.html"),
        ("Digital products", "Tools and templates we are building now — not services you can buy today.", "services-ventures.html"),
    ])

    work = (
        '<div class="grid grid--3">'
        + pcard("Enquiry-to-order flow", "How a WhatsApp message becomes a recorded order, a confirmation and a reminder.",
                "projects.html#enquiry-flow", meta="P.02 · Concept demonstration", image="flow", status="dev",
                alt="Glowing nodes and lines forming an automation workflow on a dark background.")
        + pcard("The Right Lifestyle — brand & website", "Identity system, 17-page architecture and a hand-written static build.",
                "projects.html#trl-site", meta="P.01 · Live project", image="technology", status="live",
                alt="A dark code editor with green syntax highlights.")
        + pcard("Systems Map", "An example of a possible scoped deliverable: steps, owners and hand-offs.",
                "projects.html#systems-map", meta="P.03 · Deliverable template", image="studio", status="request",
                alt="A calm studio interior with a long table and green chair.")
        + "</div>"
    )

    principles = (
        '<div class="grid grid--4">'
        + card("01", "Understand first", "We map how the work actually happens before proposing what to build.", "how-it-works.html", foot="The process", ico="chart")
        + card("02", "Build the smallest useful thing", "A reliable flow beats an ambitious system nobody maintains.", "services-technology.html", foot="Technology", ico="code")
        + card("03", "Handover, not dependency", "Written notes, plain tools, and no need for us to keep it running.", "how-it-works.html", foot="The process", ico="check")
        + card("04", "Say what is true", "If something is not built, not tested or not ready, the site says so.", "about.html", foot="About TRL", ico="pen")
        + "</div>"
    )

    journey = steps([
        ("Discover", "You find TRL through a search, a link or a conversation."),
        ("Understand", "You read what we do and whether it matches your problem."),
        ("Explore", "You look at services, work and the way we run a project."),
        ("Trust", "You see how scope, pricing and delivery work before you commit."),
        ("Enquire", "You send one message with enough detail to start properly."),
    ])

    body = f"""
<section class="hero">
  <div class="hero__bg" aria-hidden="true"></div>
  <div class="wrap wrap--wide">
    <div class="hero__inner">
      <div class="hero__copy">
        <p class="kicker"><b>TRL</b> Creative · Business · Technology</p>
        <h1 class="display hero__title">Ideas deserve execution.</h1>
        <p class="hero__sub">{POSITIONING}</p>
        <div class="actions hero__actions">
          {btn("Start a Free Conversation", "contact.html", "light", ico="arrow")}
          {btn("Explore services", "services.html", "outline-light")}
        </div>
        <div class="hero__proof">
          <span class="tag tag--live">Available now · Web</span>
          <span class="tag tag--request">By request · Brand</span>
          <span class="tag tag--dev">In development · Products</span>
        </div>
      </div>
      <div class="stage">
        {browser_frame(shot("assets/img/shot-services-desktop.jpg", "The TRL services page shown in a browser window.", width=1120, height=700, priority=True))}
        {phone_frame(shot("assets/img/shot-projects-mobile.jpg", "The TRL projects page shown on a phone.", width=280, height=560))}
        <div class="stage__chip">
          <em aria-hidden="true">→</em>
          <span><b>Start with a free conversation</b>No charge to discuss your needs</span>
        </div>
      </div>
    </div>
  </div>
  {ticker(["Websites &amp; digital presence", "Automation &amp; AI", "Brand identity", "Process mapping", "Business guidance", "Creative direction", "Internal tools", "Digital products"])}
</section>

<section class="section section--tight bg-grid">
  <div class="wrap">
    <div class="split">
      <div class="stack">
        <p class="kicker"><b>01</b> The brand</p>
        <h2 class="statement h2">Most ideas don’t fail because they are wrong. They stall because nobody turns them into a working system.</h2>
      </div>
      <div class="stack">
        <p class="body-lg">The Right Lifestyle is a creative and technology brand built around one belief: useful ideas should leave the notebook and start earning their keep. That can mean a sharper brand, a website that finally explains the business, or a small automated flow that removes an hour of copy-paste from every day.</p>
        <p class="body-lg">We work with individuals and business owners across Pakistan — from a first-time founder who needs a direction, to an established shop whose enquiries, orders and follow-ups all live in someone’s head.</p>
        <div class="actions mt-m">{linkarrow("About the brand", "about.html")}{linkarrow("How we work", "how-it-works.html")}</div>
      </div>
    </div>
    {stats([("FREE", "Initial discussion"), ("Your needs", "Understood first"), ("Fixed price", "Agreed in writing"), ("No surprises", "No unapproved extras")])}
  </div>
</section>

<section class="section section--canvas">
  <div class="wrap">
    {section_head("02", "Areas of work", "Four disciplines, one standard.", "Each area is labelled honestly: what is available now, what we take on by request, and what is still being built.")}
    {areas}
  </div>
</section>

<section class="section showcase">
  <div class="wrap wrap--wide">
    <div class="split split--visual">
      <div class="stack">
        <p class="kicker"><b>03</b> In the work</p>
        <h2 class="h2">From a customer message to a confirmed order — without anyone retyping it.</h2>
        <p class="lead mt-s">A worked demonstration of the kind of flow TRL designs: the enquiry arrives, the right details get captured, the order is recorded, the customer is confirmed, and a reminder goes out if it goes quiet.</p>
        {bullets([
            "Structured openings instead of free-text chaos",
            "One record with the details that actually matter",
            "Automatic confirmation and a single follow-up",
            "A human hand-off for anything sensitive",
        ])}
        <div class="actions mt-m">
          <span class="tag tag--dev">Concept demonstration</span>
          {linkarrow("See it on the work page", "projects.html#enquiry-flow", light=True)}
        </div>
      </div>
      <div class="feature__media">
        {art("flow", "Glowing nodes connected by thin lines forming a branching automation workflow on a dark background.", ratio="wide", sizes="(max-width: 1000px) 100vw, 55vw")}
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {section_head("04", "Featured services", "Where most projects start.", "Six services that cover the majority of what people ask us for.")}
    {featured}
  </div>
</section>

<section class="section section--canvas">
  <div class="wrap">
    {section_head("05", "Selected work", "Small portfolio. Honest labels.", "We are early. Everything shown here is real, a demonstration, or a template — and each one says which.")}
    {work}
    <div class="actions mt-l">{linkarrow("See all work", "projects.html")}</div>
  </div>
</section>

<section class="section section--mist">
  <div class="wrap">
    {section_head("06", "Approach", "A project should leave you more capable, not more dependent.", "Four rules we apply to every engagement — including this website.")}
    {principles}
  </div>
</section>

<section class="section">
  <div class="wrap">
    {section_head("07", "Customer journey", "Discover → Understand → Explore → Trust → Enquire.", "The same path every visitor takes, whether they arrive from a search result, a WhatsApp forward or a business card.")}
    {journey}
  </div>
</section>

<section class="section section--canvas">
  <div class="wrap">
    <div class="split split--visual">
      <blockquote class="quote">“{PHILOSOPHY}”<span class="quote__by">{FOUNDER} — Founder</span></blockquote>
      <div class="stack">
        <p class="body-lg">A business that only serves its owner is a job with extra paperwork. The version worth building creates room for someone else: a family member who takes over the accounts, an employee who can run the process, a customer who gets an answer at 11pm without waking anyone.</p>
        <p class="body-lg">That is the test we apply to our own work — including this website.</p>
        {art("studio", "A calm modern studio interior with a long table, framed blank prints and a deep green chair.", ratio="wide", sizes="(max-width: 1000px) 100vw, 50vw")}
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split split--visual">
      <div class="founder-card">
        <span class="founder-card__mark" aria-hidden="true">RM</span>
        <div>
          <p class="founder-card__name">{FOUNDER}</p>
          <p class="founder-card__role">Founder · {CITY}, Pakistan</p>
        </div>
        <p class="founder-card__line">One person, direct contact, written scope. You speak to the person doing the work.</p>
        <div class="actions">{btn("Meet the founder", "founder.html", "outline-light", sm=True)}</div>
      </div>
      <div class="stack">
        <p class="kicker"><b>08</b> Founder</p>
        <h2 class="h2">Built by one person, accountable end to end.</h2>
        <p class="body-lg">TRL is run by {FOUNDER} from {CITY}. There is no account manager and no hand-off to a team you never meet — the person you speak to is the person building it.</p>
        <p class="body-lg">The brand exists to make useful opportunities, knowledge and technology more accessible to people who are usually priced out of them.</p>
        <div class="actions mt-m">{btn("Start a Free Conversation", "contact.html", "ink", ico="arrow")}{linkarrow("Read the founder’s note", "founder.html")}</div>
      </div>
    </div>
  </div>
</section>

{cta_panel("Start with a conversation.", "The initial discussion is free. Tell us what you need; we will understand the requirements and, if there is a fit, prepare a tailored proposal before any paid work begins.", ("Start a Free Conversation", "contact.html"), ("See how we work", "how-it-works.html"))}
"""
    return body


def home_schema():
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Organization",
                "@id": "https://therightlifestyle.github.io/TheRightLifestyle/#org",
                "name": "TRL — The Right Lifestyle",
                "alternateName": "TRL",
                "url": "https://therightlifestyle.github.io/TheRightLifestyle/",
                "logo": "https://therightlifestyle.github.io/TheRightLifestyle/assets/img/icon-192.png",
                "email": EMAIL,
                "telephone": PHONE_DISPLAY.replace(" ", ""),
                "founder": {"@type": "Person", "name": FOUNDER},
                "foundingLocation": {"@type": "Place", "name": CITY + ", Pakistan"},
                "areaServed": {"@type": "Country", "name": "Pakistan"},
                "sameAs": [IG, TT],
                "description": "A creative and technology brand helping people and businesses turn ideas into working websites, brands, systems and automated flows.",
            },
            {
                "@type": "WebSite",
                "@id": "https://therightlifestyle.github.io/TheRightLifestyle/#site",
                "url": "https://therightlifestyle.github.io/TheRightLifestyle/",
                "name": "TRL — The Right Lifestyle",
                "publisher": {"@id": "https://therightlifestyle.github.io/TheRightLifestyle/#org"},
                "inLanguage": "en",
            },
        ],
    }


# ── ABOUT ───────────────────────────────────────────────────────────────────
def about():
    body = f"""
<section class="phero phero--media">
  <div class="wrap wrap--wide">
    <div class="phero__grid">
      <div>
        <p class="kicker"><b>01</b> About TRL</p>
        <h1 class="h1" style="margin-top:1rem">A creative and technology brand, built to make ideas usable.</h1>
        <p class="lead">{POSITIONING}</p>
        <div class="actions mt-m">{btn("Start a Free Conversation", "contact.html", "ink", ico="arrow")}{btn("See the work", "projects.html", "line")}</div>
      </div>
      <figure class="phero__visual">
        <img src="assets/img/art-studio-1400.jpg" srcset="assets/img/art-studio-800.jpg 800w, assets/img/art-studio-1400.jpg 1400w"
             sizes="(max-width: 1000px) 100vw, 44vw" alt="A calm studio interior: long table, framed blank prints and a deep green chair."
             width="1400" height="764" fetchpriority="high" decoding="async">
        <figcaption>{CITY}, Pakistan · creative · business · technology</figcaption>
      </figure>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split">
      <div class="stack">
        <p class="kicker"><b>02</b> What TRL is</p>
        <h2 class="h2">Three disciplines, one practical point of view.</h2>
      </div>
      <div class="stack">
        <p class="body-lg">TRL sits where business thinking, creative work and technology meet. Not because those words look good together on a homepage, but because most real problems need all three: a clear decision about what to do, a design that makes it legible, and a system that keeps it running.</p>
        <p class="body-lg">A brand identity without a business model is decoration. A website without a next step is a brochure. Automation without an understanding of the process just moves the mess faster.</p>
        <p class="body-lg">So the work starts with the situation, not the deliverable.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--canvas">
  <div class="wrap">
    {section_head("03", "Why it exists", "Useful opportunities should not be a closed door.")}
    <div class="grid grid--3">
      {card("01", "Access", "Good advice, decent design and working software are usually sold in packages priced for companies that already have them. TRL exists to make a serious version reachable for individuals and small businesses in Pakistan.", "services.html", foot="Services", ico="chart")}
      {card("02", "Execution", "Ideas are abundant; finished ones are not. The brand is built around doing the unglamorous part — writing the page, wiring the flow, testing the form, handing it over.", "how-it-works.html", foot="The process", ico="check")}
      {card("03", "Opportunity", "Every project should leave the owner with something reusable: a documented process, a system they can run, a skill they did not have before.", "founder.html", foot="Founder", ico="spark")}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split split--visual">
      <div class="stack">
        <p class="kicker"><b>04</b> Mission</p>
        <h2 class="h2">Help people convert ambition into something that works.</h2>
        <p class="body-lg">Concretely: clearer brands, faster websites, simpler operations, and fewer hours lost to work that a machine should be doing.</p>
        {linkarrow("See the four areas", "services.html")}
      </div>
      <div>{facts([
        ("Brand", "TRL — The Right Lifestyle"),
        ("Founder", FOUNDER),
        ("Base", f"{CITY}, Punjab, Pakistan"),
        ("Working model", "Founder-led, remote-first, written scope"),
        ("Languages", "English and Urdu"),
        ("Status", "Accepting a limited number of projects"),
    ])}</div>
    </div>
  </div>
</section>

<section class="section section--canvas">
  <div class="wrap">
    <div class="split split--visual">
      <div class="feature__media">
        {art("business", "Business charts, grid paper, a ruler and a green notebook on a warm desk surface.", ratio="wide", sizes="(max-width: 1000px) 100vw, 50vw")}
      </div>
      <div class="stack">
        <p class="kicker"><b>05</b> Philosophy</p>
        <blockquote class="quote" style="font-size:clamp(1.5rem,2.6vw,2.1rem)">{PHILOSOPHY}</blockquote>
        <p class="body-lg">A business that only serves its owner is a job with extra paperwork. The version worth building creates room for someone else — a person who can take over a process, a customer who gets an answer, a family that benefits from the effort.</p>
        <p class="body-lg">Practically, that means we favour work that can be understood and maintained by the person who owns it, and we document as we go.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {section_head("06", "Approach", "How the work is actually done.")}
    <div class="grid grid--2">
      <div class="card reveal"><div class="card__top"><span class="card__num">01</span></div><h3 class="h3 card__title">Understand before proposing</h3><p>We ask what happens today, who does it, and where it breaks. The first useful output is often a written map, not a design.</p></div>
      <div class="card reveal"><div class="card__top"><span class="card__num">02</span></div><h3 class="h3 card__title">Agree scope in writing</h3><p>Deliverables, sequence, timeline and price are set before work starts. Changes are quoted, not absorbed silently.</p></div>
      <div class="card reveal"><div class="card__top"><span class="card__num">03</span></div><h3 class="h3 card__title">Build in small, testable steps</h3><p>You see progress early. Nothing important is revealed for the first time at the end.</p></div>
      <div class="card reveal"><div class="card__top"><span class="card__num">04</span></div><h3 class="h3 card__title">Hand over properly</h3><p>Files, access, notes and a walkthrough. If you want to take it in-house, you can.</p></div>
    </div>
  </div>
</section>

<section class="section showcase">
  <div class="wrap">
    <div class="split split--visual">
      <div class="stack">
        <p class="kicker"><b>07</b> Long-term vision</p>
        <h2 class="h2">From services to products.</h2>
        <p class="body-lg">TRL is deliberately starting as a service brand. Client work funds the next stage: digital products, tools and platforms that make the same value available to people who cannot hire anyone yet.</p>
        <p class="body-lg">Those products are in development, and the site says so. Nothing on this website pretends to be further along than it is.</p>
        <div class="actions mt-m">{linkarrow("See what is in development", "services-ventures.html", light=True)}</div>
      </div>
      <div class="feature__media">
        {art("ventures", "A matte black product prototype with a thin green light ring, on a concrete plinth in a dark studio.", ratio="wide", sizes="(max-width: 1000px) 100vw, 50vw")}
      </div>
    </div>
  </div>
</section>

{cta_panel("Start with TRL for free.", "The initial conversation is free. We will discuss your needs, then prepare a tailored written proposal for you to review before any paid work begins.", ("Start a Free Conversation", "contact.html"), ("Explore services", "services.html"))}
"""
    return body


# ── FOUNDER ─────────────────────────────────────────────────────────────────
def founder():
    body = f"""
<section class="phero">
  <div class="wrap wrap--wide">
    <div class="phero__grid">
      <div>
        <p class="kicker"><b>01</b> Founder</p>
        <h1 class="h1" style="margin-top:1rem">{FOUNDER}</h1>
        <p class="lead">Founder of TRL — The Right Lifestyle. Working from {CITY}, building for people who need a practical version of the help usually reserved for bigger companies.</p>
        <div class="actions mt-m">{btn("Start a Free Conversation", "contact.html", "ink", ico="arrow")}{btn("Free conversation on WhatsApp", WA_HELLO, "line", ext=True, ico="wa")}</div>
      </div>
      <div class="founder-card">
        <span class="founder-card__mark" aria-hidden="true">RM</span>
        <div>
          <p class="founder-card__name">{FOUNDER}</p>
          <p class="founder-card__role">Founder · Creative direction · Systems · Delivery</p>
        </div>
        <p class="founder-card__line">English and Urdu · {CITY}, Pakistan · direct founder contact</p>
        <div class="actions"><a class="linkarrow linkarrow--light" href="{MAIL_HELLO}">{EMAIL}</a></div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split">
      <div class="stack">
        <p class="kicker"><b>02</b> In his words</p>
        <h2 class="h2">“The work only counts if it keeps working after I leave.”</h2>
      </div>
      <div class="stack">
        <p class="body-lg">I started TRL because I kept meeting people with a clear idea and no path to building it. They had the shop, the skill, the customers — and then a website that had not been updated in three years, enquiries arriving in four different places, and a notebook holding the whole operation together.</p>
        <p class="body-lg">Most of what they needed was not complicated. It was simply never anyone’s job to sit down, map the process and finish it.</p>
        <p class="body-lg">That is the job I took on: understand the situation, design something that fits it, build it properly, and hand it over so it can be maintained without me.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--canvas">
  <div class="wrap">
    {section_head("03", "Direction", "What the brand is building toward.")}
    <div class="grid grid--3">
      {card("01", "Fund the work", "Client projects are the foundation. Each one is scoped, priced and delivered so both sides know exactly what is being bought.", "services.html", foot="Services", ico="chart")}
      {card("02", "Productise the value", "Templates, tools and small digital products that deliver the same clarity to people who are not ready to hire anyone.", "services-ventures.html", foot="Ventures", ico="spark")}
      {card("03", "Open the door", "Make useful knowledge and technology accessible in Pakistan — plainly written, fairly priced, honestly labelled.", "about.html", foot="About", ico="check")}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="feature">
      <div class="feature__media">
        {art("hero-studio", "A dark creative studio desk with a glowing laptop and monitor, lit by a soft green accent.", ratio="wide", widths=(1000, 1600), sizes="(max-width: 1000px) 100vw, 50vw")}
      </div>
      <div class="stack">
        <p class="kicker"><b>04</b> How to work with him</p>
        <h2 class="h2">One person, direct contact, written scope.</h2>
        <p class="body-lg">You will not be passed to an account manager. Projects are accepted only when the work fits the capability and the calendar — and that is explained before anything is agreed.</p>
        <div class="actions mt-m">{btn("Start a Free Conversation", "contact.html", "ink", ico="arrow")}{btn("Free conversation on WhatsApp", WA_HELLO, "line", ext=True, ico="wa")}</div>
      </div>
    </div>
  </div>
</section>

{cta_panel("Talk directly to the founder.", "Start with a free conversation. Describe what you need and we will discuss the requirements before preparing a tailored proposal.", ("Start a Free Conversation", "contact.html"), ("Read about TRL", "about.html"))}
"""
    return body


# ── WHO WE HELP ─────────────────────────────────────────────────────────────
def who_we_help():
    rows_html = rows([
        ("Individuals with an idea", "You have a direction but no plan, no brand and no site — and you need a first version that looks credible.", "services-business.html"),
        ("New entrepreneurs", "You are launching and need the fundamentals: positioning, identity, a landing page, an enquiry flow.", "services-creative.html"),
        ("Local businesses", "Shops, clinics, restaurants and services that take bookings on WhatsApp and lose track of them.", "services-technology.html"),
        ("Creators and studios", "You need a portfolio that shows the work properly and a way for people to enquire without a phone call.", "services-creative.html"),
        ("Small teams", "You have people, but the process lives in someone’s head. You need it written down and partly automated.", "services-technology.html"),
        ("Future partners", "You are building something adjacent — a platform, a product, a venture — and want to compare notes.", "contact.html"),
    ])

    body = f"""
<section class="phero">
  <div class="wrap wrap--wide">
    <div class="phero__grid">
      <div>
        <p class="kicker"><b>01</b> Who we help</p>
        <h1 class="h1" style="margin-top:1rem">Different starting points. The same need for something that works.</h1>
        <p class="lead">TRL works with individuals, business owners and small teams. The offer changes with the situation; the standard does not.</p>
        <div class="actions mt-m">{btn("Start a Free Conversation", "contact.html", "ink", ico="arrow")}</div>
      </div>
      <div class="phero__aside">
        <div>{tag("live")} <span class="small">Technology &amp; systems</span></div>
        <div>{tag("request")} <span class="small">Creative &amp; business</span></div>
        <div>{tag("dev")} <span class="small">Digital products</span></div>
        <p class="small">Pakistan-wide, remote-first · English and Urdu</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {section_head("02", "Who it is for", "Where we are most useful.")}
    {rows_html}
  </div>
</section>

<section class="section showcase">
  <div class="wrap">
    <div class="split split--visual">
      <div class="stack">
        <p class="kicker"><b>03</b> Who it is not for</p>
        <h2 class="h2">Honest exclusions are part of the service.</h2>
        <p class="body-lg">TRL is not the right choice if you need a large agency with a media budget, a 24/7 support desk, or a guaranteed ranking on Google. Those are different businesses.</p>
        <p class="body-lg">It is also not the right choice if the plan is to launch fast and fix everything later. The work is deliberately finished before it is called finished.</p>
        <div class="actions mt-m">{linkarrow("See the services in detail", "services.html", light=True)}</div>
      </div>
      <div class="feature__media">
        {art("creative", "A brand identity kit with printed cards, swatches and embossed paper.", ratio="wide", sizes="(max-width: 1000px) 100vw, 50vw")}
      </div>
    </div>
  </div>
</section>

{cta_panel("Not sure where you fit?", "Send a short description of the situation. We will tell you which area it belongs to — or that it belongs somewhere else.", ("Start a Free Conversation", "contact.html"), ("Read the questions page", "faq.html"))}
"""
    return body
