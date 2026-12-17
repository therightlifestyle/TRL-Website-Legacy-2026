"""Core brand pages: home, about, founder, who we help."""
from ..config import (
    ABBR, AUDIT, BUILD, CITY, EMAIL, FOUNDER, IG, PHILOSOPHY, PHONE_DISPLAY,
    POSITIONING, TT, WA_AUDIT, WA_HELLO,
)
from ..ui import (
    bullets, btn, card, cta_panel, deflist, facts, icon, linkarrow, plate, rows,
    section_head, steps, tag,
)


# ── HOME ────────────────────────────────────────────────────────────────────
def home():
    areas = (
        '<div class="grid grid--4">'
        + card("01", "Business", "Guidance, setup support and strategy for people turning an idea into a working business.", "services-business.html", status="request", foot="Business services")
        + card("02", "Creative", "Brand identity, design and content that make a business look as serious as it is.", "services-creative.html", status="request", foot="Creative services")
        + card("03", "Technology", "Websites, automation, AI and internal systems that take repetitive work off your desk.", "services-technology.html", status="live", foot="Technology services")
        + card("04", "Ventures", "Digital products, tools and platforms — the long-term side of TRL.", "services-ventures.html", status="dev", foot="In development")
        + "</div>"
    )

    featured = rows([
        ("Systems audit", "A written map of how work moves through your business — and where it leaks time.", "pricing.html#audit"),
        ("Websites &amp; digital presence", "A fast, honest site that explains what you do and gives people one clear next step.", "services-technology.html"),
        ("Automation &amp; AI", "WhatsApp flows, enquiry routing and assistants that answer the questions you repeat all day.", "services-technology.html"),
        ("Brand identity", "Name, mark, type, colour and the rules that keep them consistent.", "services-creative.html"),
        ("Content &amp; creative direction", "Photography, copy and layout guidance so your presence matches your work.", "services-creative.html"),
        ("Digital products", "Tools and templates we are building now — not services you can buy today.", "services-ventures.html"),
    ])

    work = (
        '<div class="grid grid--3">'
        + '<a class="card reveal" href="projects.html#trl-site">'
        '<div class="card__top"><span class="card__num">P.01</span>' + tag("live") + "</div>"
        '<h3 class="h3 card__title">This website</h3>'
        "<p>A hand-built static site: design system, page architecture, content and a Python build step. Live on GitHub Pages.</p>"
        '<span class="card__foot"><span>Live project</span><span class="card__arrow" aria-hidden="true">→</span></span></a>'
        + '<a class="card reveal" href="projects.html#enquiry-flow">'
        '<div class="card__top"><span class="card__num">P.02</span>' + tag("dev") + "</div>"
        '<h3 class="h3 card__title">Enquiry-to-order flow</h3>'
        "<p>A worked example of how a WhatsApp enquiry becomes a recorded order, a confirmation and a reminder.</p>"
        '<span class="card__foot"><span>Concept demonstration</span><span class="card__arrow" aria-hidden="true">→</span></span></a>'
        + '<a class="card reveal" href="projects.html#systems-map">'
        '<div class="card__top"><span class="card__num">P.03</span>' + tag("request") + "</div>"
        '<h3 class="h3 card__title">Systems map</h3>'
        "<p>The deliverable at the centre of a Systems Audit: one page showing every step, owner and hand-off.</p>"
        '<span class="card__foot"><span>Deliverable template</span><span class="card__arrow" aria-hidden="true">→</span></span></a>'
        + "</div>"
    )

    principles = deflist([
        ("Understand first", "We look at how the work actually happens — not how the software brochure says it should."),
        ("Build the smallest useful thing", "A reliable flow beats an ambitious system nobody maintains."),
        ("Make it handover-ready", "Written notes, plain tools and no dependency on us to keep it running."),
        ("Say what is true", "If something is not built, not tested or not ready, the site says so."),
    ])

    journey = steps([
        ("Discover", "You find TRL through a search, a link or a conversation."),
        ("Understand", "You read what we do and whether it matches your problem."),
        ("Explore", "You look at services, work and the way we run a project."),
        ("Trust", "You see how scope, pricing and delivery work before you commit."),
        ("Enquire", "You send one message with enough detail to start properly."),
    ])

    body = f"""
<section class="hero">
  <div class="wrap">
    <div class="hero__grid">
      <div class="hero__copy">
        <p class="kicker"><b>TRL</b> Creative · Business · Technology</p>
        <h1 class="display hero__title">Ideas deserve<br>execution.</h1>
        <p class="hero__sub">{POSITIONING}</p>
        <div class="actions hero__actions">
          {btn("Start a project", "contact.html", "ink", ico="arrow")}
          {btn("Explore services", "services.html", "line")}
        </div>
      </div>
      <div class="hero__plate">
        {plate("hero", "A concrete corner cut by a hard diagonal of sunlight — an abstract study in structure and light.", ratio="tall", priority=True, widths=(640, 1200), sizes="(max-width: 1080px) 100vw, 42vw", caption=("Fig. 01 — Structure", f"{CITY}, {ABBR}"))}
      </div>
    </div>
    <dl class="metabar">
      <div><dt>Based in</dt><dd>{CITY}, Pakistan</dd></div>
      <div><dt>Working with</dt><dd>Individuals · Businesses · Partners</dd></div>
      <div><dt>Ways to start</dt><dd>Audit · Project · Build</dd></div>
    </dl>
  </div>
</section>

<section class="section section--canvas" aria-labelledby="intro-title">
  <div class="wrap">
    <div class="split">
      <div class="stack">
        <p class="kicker"><b>01</b> The brand</p>
        <h2 class="statement" id="intro-title">Most ideas don’t fail because they are wrong. They stall because nobody turns them into a working system.</h2>
      </div>
      <div class="stack">
        <p class="body-lg">The Right Lifestyle is a creative and technology brand built around one belief: useful ideas should leave the notebook and start earning their keep. That can mean a sharper brand, a website that finally explains the business, or a small automated flow that removes an hour of copy-paste from every day.</p>
        <p class="body-lg">We work with individuals and business owners across Pakistan — from a first-time founder who needs a direction, to an established shop that needs its enquiries, orders and follow-ups to stop living in someone’s head.</p>
        <div class="actions mt-m">{linkarrow("About the brand", "about.html")}{linkarrow("How we work", "how-it-works.html")}</div>
      </div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="areas-title">
  <div class="wrap">
    {section_head("02", "Areas of work", 'Four areas, one standard.', "Each area is labelled honestly: what is available now, what we take on by request, and what is still being built.")}
    {areas}
  </div>
</section>

<section class="section section--canvas" aria-labelledby="services-title">
  <div class="wrap">
    {section_head("03", "Featured services", 'Where most projects start.', "Six services that cover the majority of what people ask us for.")}
    {featured}
  </div>
</section>

<section class="section" aria-labelledby="work-title">
  <div class="wrap">
    {section_head("04", "Selected work", 'Small portfolio. Honest labels.', "We are early. Everything shown here is real, a demonstration, or a template — and each one says which.")}
    {work}
    <div class="actions mt-l">{linkarrow("See all work", "projects.html")}</div>
  </div>
</section>

<section class="section section--ink" aria-labelledby="approach-title">
  <div class="wrap">
    <div class="split">
      <div class="stack">
        <p class="kicker"><b>05</b> Approach</p>
        <h2 class="h2" id="approach-title">A project should leave you more capable, not more dependent.</h2>
        <p class="lead mt-m">We keep scope small, documentation plain, and the handover real. If something is outside what we can deliver well, we say so before you pay.</p>
      </div>
      <div>{principles}</div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="journey-title">
  <div class="wrap">
    {section_head("06", "Customer journey", 'Discover → Understand → Explore → Trust → Enquire.', "The same path every visitor takes, whether they arrive from a search result, a WhatsApp forward or a business card.")}
    {journey}
  </div>
</section>

<section class="section section--ink" aria-labelledby="philosophy-title">
  <div class="wrap">
    <div class="split">
      <blockquote class="quote" id="philosophy-title">“{PHILOSOPHY}”<span class="quote__by">{FOUNDER} — Founder</span></blockquote>
      <div class="stack">
        <p class="body-lg">A business that only serves its owner is a job with extra paperwork. The version worth building creates room for someone else: a family member who takes over the accounts, an employee who can run the process, a customer who gets an answer at 11pm without waking anyone.</p>
        <p class="body-lg">That is the test we apply to our own work — including this website.</p>
        <div class="actions mt-m">{linkarrow("Read the founder’s note", "founder.html", light=True)}</div>
      </div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="founder-title">
  <div class="wrap">
    <div class="feature">
      <div class="feature__media">
        {plate("business", "Interlocking stone steps lit from a low angle — a study in sequence and structure.", ratio="wide")}
      </div>
      <div class="stack">
        <p class="kicker"><b>07</b> Founder</p>
        <h2 class="h2" id="founder-title">Built by one person, accountable end to end.</h2>
        <p class="body-lg">TRL is run by {FOUNDER} from {CITY}. You speak to the person doing the work — no account manager, no hand-off to a team you never meet.</p>
        <p class="body-lg">The brand exists to make useful opportunities, knowledge and technology more accessible to people who are usually priced out of them.</p>
        <div class="actions mt-m">{linkarrow("Meet the founder", "founder.html")}</div>
      </div>
    </div>
  </div>
</section>

{cta_panel("Tell us what you are trying to build.", "One message is enough to start. Describe the idea or the bottleneck and we will tell you honestly whether we are the right people for it.", ("Start a project", "contact.html"), ("See how we work", "how-it-works.html"))}
"""
    return body


def home_schema():
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Organization",
                "@id": "https://therightlifestyle.github.io/TheRightLifestyle/#org",
                "name": "TRL — " + "The Right Lifestyle",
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
<section class="phero">
  <div class="wrap">
    <div class="phero__grid">
      <div>
        <p class="kicker"><b>01</b> About TRL</p>
        <h1 class="h1" style="margin-top:1rem">A creative and technology brand, built to make ideas usable.</h1>
        <p class="lead">{POSITIONING}</p>
      </div>
      <div class="phero__aside">
        <p class="small">Founded by {FOUNDER}</p>
        <p class="small">Based in {CITY}, Pakistan</p>
        <p class="small">Working across business, creative and technology</p>
        <p class="small">Contact: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
      </div>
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
      <div class="card reveal"><div class="card__top"><span class="card__num">01</span></div><h3 class="h3 card__title">Access</h3><p>Good advice, decent design and working software are usually sold in packages priced for companies that already have them. TRL exists to make a serious version reachable for individuals and small businesses in Pakistan.</p></div>
      <div class="card reveal"><div class="card__top"><span class="card__num">02</span></div><h3 class="h3 card__title">Execution</h3><p>Ideas are abundant; finished ones are not. The brand is built around doing the unglamorous part — writing the page, wiring the flow, testing the form, handing it over.</p></div>
      <div class="card reveal"><div class="card__top"><span class="card__num">03</span></div><h3 class="h3 card__title">Opportunity</h3><p>Every project should leave the owner with something reusable: a documented process, a system they can run, a skill they did not have before.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split">
      <div class="stack">
        <p class="kicker"><b>04</b> Mission</p>
        <h2 class="h2">Help people convert ambition into something that works.</h2>
        <p class="body-lg">Concretely: clearer brands, faster websites, simpler operations, and fewer hours lost to work that a machine should be doing.</p>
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
    {section_head("05", "Philosophy", "The brand in one sentence.", "This is not a slogan. It is the filter used to decide which projects to take.")}
    <blockquote class="quote statement--wide">{PHILOSOPHY}</blockquote>
    <div class="grid grid--2 mt-l">
      <p class="body-lg">A business that only serves its owner is a job with extra paperwork. The version worth building creates room for someone else — a person who can take over a process, a customer who gets an answer, a family that benefits from the effort.</p>
      <p class="body-lg">Practically, that means we favour work that can be understood and maintained by the person who owns it, and we document as we go.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {section_head("06", "Approach", "How the work is actually done.")}
    <div class="split">
      <div class="stack">
        <h2 class="h3">Understand before proposing</h2>
        <p class="body-lg">We ask what happens today, who does it, and where it breaks. The first useful output is often a written map, not a design.</p>
        <h2 class="h3 mt-l">Agree scope in writing</h2>
        <p class="body-lg">Deliverables, sequence, timeline and price are set before work starts. Changes are quoted, not absorbed silently.</p>
        <h2 class="h3 mt-l">Build in small, testable steps</h2>
        <p class="body-lg">You see progress early. Nothing important is revealed for the first time at the end.</p>
        <h2 class="h3 mt-l">Hand over properly</h2>
        <p class="body-lg">Files, access, notes and a walkthrough. If you want to take it in-house, you can.</p>
      </div>
      <div class="stack">
        {plate("creative", "Folded paper and a plaster sphere on stone, side-lit — a study of material and composition.", ratio="square")}
        <div class="actions">{linkarrow("See how we work", "how-it-works.html")}</div>
      </div>
    </div>
  </div>
</section>

<section class="section section--ink">
  <div class="wrap">
    <div class="split">
      <div class="stack">
        <p class="kicker"><b>07</b> Long-term vision</p>
        <h2 class="h2">From services to products.</h2>
      </div>
      <div class="stack">
        <p class="body-lg">TRL is deliberately starting as a service brand. Client work funds the next stage: digital products, tools and platforms that make the same value available to people who cannot hire anyone yet.</p>
        <p class="body-lg">Those products are in development, and the site says so. Nothing on this website pretends to be further along than it is.</p>
        <div class="actions mt-m">{linkarrow("See what is in development", "services-ventures.html", light=True)}</div>
      </div>
    </div>
  </div>
</section>

{cta_panel("Work with TRL.", "If your problem fits what we do, say hello. If it does not, we will say that too.", ("Start a project", "contact.html"), ("Explore services", "services.html"))}
"""
    return body


# ── FOUNDER ─────────────────────────────────────────────────────────────────
def founder():
    body = f"""
<section class="phero">
  <div class="wrap">
    <div class="phero__grid">
      <div>
        <p class="kicker"><b>01</b> Founder</p>
        <h1 class="h1" style="margin-top:1rem">{FOUNDER}</h1>
        <p class="lead">Founder of TRL — The Right Lifestyle. Working from {CITY}, building for people who need a practical version of the help usually reserved for bigger companies.</p>
      </div>
      <div class="phero__aside">
        <p class="small">Creative direction · Systems · Delivery</p>
        <p class="small">English and Urdu</p>
        <p class="small">{WA_HELLO and f'<a href="{WA_HELLO}" target="_blank" rel="noopener">WhatsApp {PHONE_DISPLAY}</a>'}</p>
        <p class="small"><a href="mailto:{EMAIL}">{EMAIL}</a></p>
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
      <div class="card reveal"><div class="card__top"><span class="card__num">01</span></div><h3 class="h3 card__title">Fund the work</h3><p>Client projects are the foundation. Each one is scoped, priced and delivered so both sides know exactly what is being bought.</p></div>
      <div class="card reveal"><div class="card__top"><span class="card__num">02</span></div><h3 class="h3 card__title">Productise the value</h3><p>Templates, tools and small digital products that deliver the same clarity to people who are not ready to hire anyone.</p></div>
      <div class="card reveal"><div class="card__top"><span class="card__num">03</span></div><h3 class="h3 card__title">Open the door</h3><p>Make useful knowledge and technology accessible in Pakistan — plainly written, fairly priced, honestly labelled.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="feature">
      <div class="feature__media">{plate("technology", "Brushed steel and black glass planes meeting at precise angles — a study in precision.", ratio="wide")}</div>
      <div class="stack">
        <p class="kicker"><b>04</b> How to work with him</p>
        <h2 class="h2">One person, direct contact, written scope.</h2>
        <p class="body-lg">You will not be passed to an account manager. Projects are accepted only when the work fits the capability and the calendar — and that is explained before anything is agreed.</p>
        <div class="actions mt-m">{btn("Start a project", "contact.html", "ink", ico="arrow")}{btn("WhatsApp", WA_HELLO, "line", ext=True, ico="wa")}</div>
      </div>
    </div>
  </div>
</section>

{cta_panel("Talk directly to the founder.", "Describe the situation in a message. You will get a straight answer about fit, timing and cost.", ("Send a message", "contact.html"), ("Read about TRL", "about.html"))}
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
  <div class="wrap">
    <div class="phero__grid">
      <div>
        <p class="kicker"><b>01</b> Who we help</p>
        <h1 class="h1" style="margin-top:1rem">Different starting points. The same need for something that works.</h1>
        <p class="lead">TRL works with individuals, business owners and small teams. The offer changes with the situation; the standard does not.</p>
      </div>
      <div class="phero__aside">
        <p class="small">Six kinds of client</p>
        <p class="small">Pakistan-wide, remote-first</p>
        <p class="small">English and Urdu</p>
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

<section class="section section--ink">
  <div class="wrap">
    <div class="split">
      <div class="stack">
        <p class="kicker"><b>03</b> Who it is not for</p>
        <h2 class="h2">Honest exclusions are part of the service.</h2>
      </div>
      <div class="stack">
        <p class="body-lg">TRL is not the right choice if you need a large agency with a media budget, a 24/7 support desk, or a guaranteed ranking on Google. Those are different businesses.</p>
        <p class="body-lg">It is also not the right choice if the plan is to launch fast and fix everything later. The work is deliberately finished before it is called finished.</p>
        <div class="actions mt-m">{linkarrow("See the services in detail", "services.html", light=True)}</div>
      </div>
    </div>
  </div>
</section>

{cta_panel("Not sure where you fit?", "Send a short description of the situation. We will tell you which area it belongs to — or that it belongs somewhere else.", ("Ask a question", "contact.html"), ("Read the questions page", "faq.html"))}
"""
    return body
