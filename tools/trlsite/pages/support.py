"""Questions and contact."""
from ..config import (
    AUDIT, BUILD, EMAIL, HOURS, PHONE_DISPLAY, WA_AUDIT, WA_HELLO, IG, TT,
)
from ..ui import art, btn, card, cta_panel, facts, faq, icon, linkarrow, section_head, stats, tag


def questions():
    items = [
        ("What exactly does TRL do?",
         "<p>TRL works in three areas: business (guidance, setup support, strategy), creative (identity, design, content) and technology (websites, automation, AI, internal systems). Digital products are in development.</p>"
         "<p>In practice, most engagements are a website, a systems audit, an automation flow, or a combination of the three.</p>"),
        ("What do “available now”, “by request” and “in development” mean?",
         "<p><strong>Available now</strong> — scoped, priced and delivered as described. <strong>By request</strong> — real capability, accepted case by case depending on fit and timing. <strong>In development</strong> — not for sale; listed so the direction is visible.</p>"
         "<p>Nothing on this site is labelled “available” unless TRL can deliver it start to finish.</p>"),
        ("How much does a website cost?",
         f"<p>A fixed-scope build starts at PKR {BUILD} at the founding price (PKR 25,000 standard). The final quote depends on the number of pages and any flows, and arrives in writing before you pay anything.</p>"
         "<p>See <a href=\"pricing.html\">pricing</a> for the full breakdown.</p>"),
        ("What is the Systems Audit, and do I need one?",
         f"<p>It is a written map of how work moves through your business, plus a priority list of what to fix first. It costs PKR {AUDIT} at the founding price and takes 3–5 working days.</p>"
         "<p>You need one if you suspect time is leaking but cannot point at where. You do not need one if you already know exactly what to build.</p>"),
        ("How do payments work?",
         "<p>Easypaisa or bank transfer, in PKR. Builds are 50% to start and 50% before handover. Audits are paid upfront or split across delivery.</p>"
         "<p>Always confirm the account details on WhatsApp or email before sending money. Every payment gets a written confirmation.</p>"),
        ("Do you work in Urdu, and outside Pakistan?",
         "<p>Work happens in English and Urdu. Calls can be in either; documents are written in English unless agreed otherwise.</p>"
         "<p>Clients are mostly in Pakistan. Remote work elsewhere is possible where the time difference allows a reasonable response time.</p>"),
        ("Who owns the work?",
         "<p>You do — once the final payment is made. Code, design files, content and accounts transfer to you at handover, and the source is yours to keep or take elsewhere.</p>"
         "<p>TRL keeps the right to describe the project in general terms unless you ask otherwise.</p>"),
        ("What happens if I need changes after launch?",
         "<p>Every build includes a support window for defects — things that were meant to work and do not. New requests after that are quoted individually.</p>"
         "<p>A monthly Care Plan is in development. It is not sold yet, and this site does not take money for it.</p>"),
        ("Does the enquiry form store my information?",
         "<p>No. The form does not send anything to a server. It assembles your message in the browser and opens WhatsApp or your email app with the text ready to send.</p>"
         "<p>Nothing is saved on this website, and no analytics or advertising scripts run here. The <a href=\"privacy.html\">privacy page</a> explains it in full.</p>"),
        ("Can you guarantee first-page rankings or specific sales?",
         "<p>No — and be careful with anyone who does. TRL builds sites that are fast, accessible, well-structured and correctly described to search engines. That improves the odds; it does not control them.</p>"),
        ("How long does a project take?",
         "<p>An audit is 3–5 working days. A single website typically takes 1–3 weeks from the point content is available. Identity work is 2–4 weeks. Automation flows are 3–10 days each.</p>"
         "<p>Timelines are confirmed in the written scope, not guessed at in a message.</p>"),
        ("What if TRL is not the right fit?",
         "<p>You will be told, plainly, and usually pointed at what you actually need — even when that is nothing.</p>"
         "<p>The first conversation is free and carries no obligation.</p>"),
    ]
    schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a.replace("<p>", " ").replace("</p>", " ").replace("<strong>", "").replace("</strong>", "").replace('<a href="privacy.html">', "").replace('<a href="pricing.html">', "").replace("</a>", "")},
            }
            for q, a in items
        ],
    }
    body = f"""
<section class="phero">
  <div class="wrap wrap--wide">
    <div class="phero__grid">
      <div>
        <p class="kicker"><b>01</b> Questions</p>
        <h1 class="h1" style="margin-top:1rem">Straight answers, including the awkward ones.</h1>
        <p class="lead">What TRL does, what things cost, who owns the work and what this website does with your information.</p>
        <div class="actions mt-m">{btn("Ask directly", WA_HELLO, "ink", ext=True, ico="wa")}{btn("Email", "mailto:" + EMAIL, "line", ico="mail")}</div>
      </div>
      <div class="phero__aside">
        <p class="small">Twelve questions, answered plainly.</p>
        <div style="display:flex;gap:.5rem;flex-wrap:wrap"><span class="tag tag--live">Pricing</span><span class="tag tag--request">Process</span><span class="tag tag--dev">Privacy</span></div>
        <p class="small">Something missing? WhatsApp is answered every day, 10am–10pm PKT.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap wrap--wide">
    <div class="split split--visual">
      <div class="rail" style="position:sticky">
        <div class="rail__box">
          <h2>Still unclear?</h2>
          <p class="small">Send the question. A one-line message is a perfectly good first contact.</p>
          <div class="actions" style="margin-top:.7rem">{btn("WhatsApp", WA_HELLO, "wa", sm=True, ext=True, ico="wa")}</div>
        </div>
        <div class="rail__box">
          <h2>Useful pages</h2>
          <ul>
            <li><a href="pricing.html">Pricing &amp; ways to start</a></li>
            <li><a href="how-it-works.html">How a project runs</a></li>
            <li><a href="services.html">Services</a></li>
            <li><a href="privacy.html">Privacy policy</a></li>
          </ul>
        </div>
      </div>
      <div>{faq(items)}</div>
    </div>
  </div>
</section>

<section class="section section--canvas">
  <div class="wrap">
    {section_head("02", "Where to go next", "Four useful doors.")}
    <div class="grid grid--4">
      <a class="card reveal" href="services.html"><div class="card__top"><span class="card__num">01</span></div><h3 class="h3 card__title">Services</h3><p>The four areas of work, with the status of each.</p><span class="card__foot"><span>Explore</span><span class="card__arrow" aria-hidden="true">→</span></span></a>
      <a class="card reveal" href="pricing.html"><div class="card__top"><span class="card__num">02</span></div><h3 class="h3 card__title">Pricing</h3><p>Audit, builds and what is still in development.</p><span class="card__foot"><span>See prices</span><span class="card__arrow" aria-hidden="true">→</span></span></a>
      <a class="card reveal" href="projects.html"><div class="card__top"><span class="card__num">03</span></div><h3 class="h3 card__title">Work</h3><p>Three honest entries, each clearly labelled.</p><span class="card__foot"><span>See work</span><span class="card__arrow" aria-hidden="true">→</span></span></a>
      <a class="card reveal" href="contact.html"><div class="card__top"><span class="card__num">04</span></div><h3 class="h3 card__title">Contact</h3><p>Start a project with one message.</p><span class="card__foot"><span>Get in touch</span><span class="card__arrow" aria-hidden="true">→</span></span></a>
    </div>
  </div>
</section>

{cta_panel("Ask the question anyway.", "If the answer is not here, send it. A one-line question is a perfectly good first message.", ("Start a project", "contact.html"), ("Email TRL", "mailto:" + EMAIL))}
"""
    return body, schema


def contact():
    body = f"""
<section class="phero">
  <div class="wrap wrap--wide">
    <div class="phero__grid">
      <div>
        <p class="kicker"><b>01</b> Contact</p>
        <h1 class="h1" style="margin-top:1rem">Tell us what you are trying to build.</h1>
        <p class="lead">A few honest sentences about the situation are more useful than a perfect brief. You will get a reply the same working day.</p>
        <div class="actions mt-m">{btn("WhatsApp now", WA_HELLO, "ink", ext=True, ico="wa")}{btn("Book an audit", "pricing.html#audit", "line")}</div>
      </div>
      <div class="phero__aside">
        <p class="small">WhatsApp · Email · Enquiry form</p>
        <p class="small">{HOURS}</p>
        <p class="small">Replies within one working day</p>
        <div style="display:flex;gap:.5rem;flex-wrap:wrap"><span class="tag tag--live">Available now</span><span class="tag tag--request">By request</span></div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap wrap--wide">
    <div class="split">
      <div class="stack contact-panel">
        <h2 class="h2">Send an enquiry.</h2>
        <p class="body-lg">This form does not send anything to a server and nothing is stored. When you press one of the buttons, it assembles your message and opens WhatsApp or your email app with the text ready for you to send.</p>

        <form class="form" data-enquiry novalidate>
          <div class="field">
            <label for="name">Your name <span aria-hidden="true">*</span></label>
            <input id="name" name="name" type="text" autocomplete="name" required>
          </div>
          <div class="field">
            <label for="business">Business or project name</label>
            <input id="business" name="business" type="text" autocomplete="organization">
            <p class="field__hint">Optional — useful if you already have a name or a site.</p>
          </div>
          <div class="field">
            <label for="interest">What is this about? <span aria-hidden="true">*</span></label>
            <select id="interest" name="interest" required>
              <option value="">Choose an area</option>
              <option>Business — guidance, setup, strategy</option>
              <option>Creative — identity, design, content</option>
              <option>Technology — website, automation, AI</option>
              <option>Systems Audit — PKR {AUDIT}</option>
              <option>Something else / not sure</option>
            </select>
          </div>
          <div class="field">
            <label for="message">What are you trying to do? <span aria-hidden="true">*</span></label>
            <textarea id="message" name="message" rows="5" required placeholder="The situation, the problem, the deadline — whatever matters most."></textarea>
            <p class="field__hint">Two or three sentences is plenty. Nothing is saved until you send it.</p>
          </div>
          <p class="form__status" data-form-status role="status" aria-live="polite" hidden></p>
          <div class="form__foot">
            <button class="btn btn--wa" type="submit" data-send="wa">{icon("wa")} Send on WhatsApp</button>
            <button class="btn btn--line" type="submit" data-send="mail">{icon("mail")} Send by email</button>
          </div>
          <p class="form__note">By sending, you agree to the <a href="privacy.html">privacy policy</a>. Nothing on this site stores your details.</p>
          <noscript>
            <p class="small">JavaScript is turned off, so the form cannot assemble your message. Email <a href="mailto:{EMAIL}">{EMAIL}</a> or message WhatsApp {PHONE_DISPLAY} directly — both work without scripts.</p>
          </noscript>
        </form>
      </div>
      <div class="stack">
        <div class="rail">
          <div class="rail__box">
            <h2>Direct contact</h2>
            <ul>
              <li><a href="{WA_HELLO}" target="_blank" rel="noopener">WhatsApp {PHONE_DISPLAY}</a></li>
              <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
              <li><a href="{IG}" target="_blank" rel="noopener">Instagram @the.right.lifestyle</a></li>
              <li><a href="{TT}" target="_blank" rel="noopener">TikTok @the.right.lifestyle</a></li>
            </ul>
          </div>
          <div class="rail__box">
            <h2>Before you write</h2>
            <ul>
              <li><a href="pricing.html">Prices and ways to start</a></li>
              <li><a href="how-it-works.html">How a project runs</a></li>
              <li><a href="faq.html">Questions people ask</a></li>
            </ul>
          </div>
          <div class="rail__box">
            <h2>Hours</h2>
            <p class="small">{HOURS}. Messages sent outside these hours are answered the next working morning.</p>
          </div>
        </div>
        <div>
          {facts([
            ("First reply", "Same working day"),
            ("Free to ask", "Yes — a first conversation costs nothing"),
            ("Languages", "English and Urdu"),
            ("Location", "Rawalpindi, Pakistan"),
          ])}
        </div>
      </div>
    </div>
  </div>
</section>

{cta_panel("Prefer to just talk?", "WhatsApp is the fastest route. Describe the situation in a message and you will get a straight answer about fit and cost.", ("Open WhatsApp", WA_HELLO, True), ("Book an audit", "pricing.html#audit"))}
"""
    return body
