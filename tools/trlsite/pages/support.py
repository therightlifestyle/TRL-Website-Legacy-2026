"""Questions and contact."""
from ..config import (
    EMAIL, HOURS, MAIL_HELLO, PHONE_DISPLAY, WA_HELLO, IG, TT,
)
from ..ui import art, btn, card, cta_panel, facts, faq, icon, linkarrow, section_head, stats, tag


def questions():
    items = [
        ("What exactly does TRL do?",
         "<p>TRL works across business, creative and technology: guidance, identity and design, websites, automation, AI and internal systems. Digital products are in development.</p>"
         "<p>We start by understanding the situation. The right scope and price depend on your requirements.</p>"),
        ("Is the first conversation really free?",
         "<p>Yes. The initial discussion and project conversation carry no consultation charge and no obligation to proceed.</p>"
         "<p>Free means the conversation only. It does not include free research, audits, strategy documents, design, development, implementation or completed deliverables.</p>"),
        ("How is a project price decided?",
         "<p>After discussing your requirements, TRL prepares a tailored written proposal. It defines the scope and deliverables, timeline, fixed project price, payment schedule and exclusions before you decide whether to proceed.</p>"
         "<p>The agreed fixed price covers the defined scope. There are no hidden charges.</p>"),
        ("What does the proposal include?",
         "<p>The proposal clearly describes the work included, what you will receive, the timeline, fixed price, payment schedule and what is excluded. Any known third-party costs are identified separately.</p>"),
        ("When does work begin?",
         "<p>Only after both sides have agreed to the written proposal and payment arrangement. No work begins based on an unapproved estimate or an informal message.</p>"),
        ("What if I request something extra?",
         "<p>TRL will explain any effect on scope, price or timing and provide the change in writing. Additional work or third-party costs are not incurred without your approval.</p>"),
        ("Do you work in Urdu, and outside Pakistan?",
         "<p>Work happens in English and Urdu. Calls can be in either; documents are written in English unless agreed otherwise.</p>"
         "<p>Clients are mostly in Pakistan. Remote work elsewhere is possible where the time difference allows a reasonable response time.</p>"),
        ("Who owns the work?",
         "<p>Ownership, licences and handover are stated in the proposal and the terms. Work created specifically for you transfers as described there once the agreed payment conditions are met.</p>"),
        ("What happens if I need changes after delivery?",
         "<p>Any included support, revision rounds or post-delivery work are defined in the proposal. New requests outside the agreed scope are discussed and approved separately before work starts.</p>"),
        ("Does the enquiry form store my information?",
         "<p>No. The form does not send anything to a server. It assembles your message in the browser and opens WhatsApp or your email app with the text ready to send.</p>"
         "<p>Nothing is saved on this website, and no analytics or advertising scripts run here. The <a href=\"privacy.html\">privacy page</a> explains it in full.</p>"),
        ("Can you guarantee rankings or sales?",
         "<p>No. TRL can agree the work, deliverables and timeline, but cannot guarantee commercial outcomes such as revenue, search rankings or conversion rates.</p>"),
        ("How long does a project take?",
         "<p>The proposed timeline depends on the requirements, available content and approvals. It is set out in the written proposal before you decide whether to proceed.</p>"),
        ("What if TRL is not the right fit?",
         "<p>You will be told plainly, and usually pointed toward what you actually need — even when that is nothing.</p>"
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
        <p class="lead">How the free initial discussion works, how tailored proposals are agreed, who owns the work and what this website does with your information.</p>
        <div class="actions mt-m">{btn("Start a Free Conversation", WA_HELLO, "ink", ext=True, ico="wa")}{btn("Email TRL", MAIL_HELLO, "line", ico="mail")}</div>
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
            <li><a href="pricing.html">Pricing &amp; how we work</a></li>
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
      <a class="card reveal" href="pricing.html"><div class="card__top"><span class="card__num">02</span></div><h3 class="h3 card__title">Pricing</h3><p>Free first discussion, tailored proposal and agreed fixed price.</p><span class="card__foot"><span>How it works</span><span class="card__arrow" aria-hidden="true">→</span></span></a>
      <a class="card reveal" href="projects.html"><div class="card__top"><span class="card__num">03</span></div><h3 class="h3 card__title">Work</h3><p>Three honest entries, each clearly labelled.</p><span class="card__foot"><span>See work</span><span class="card__arrow" aria-hidden="true">→</span></span></a>
      <a class="card reveal" href="contact.html"><div class="card__top"><span class="card__num">04</span></div><h3 class="h3 card__title">Contact</h3><p>Start a free conversation. No charge to discuss your needs.</p><span class="card__foot"><span>Get in touch</span><span class="card__arrow" aria-hidden="true">→</span></span></a>
    </div>
  </div>
</section>

{cta_panel("Start with a free conversation.", "Tell us what you need. We will discuss the requirements and explain how a tailored proposal works before any paid work begins.", ("Start a Free Conversation", WA_HELLO, True), ("Email TRL", MAIL_HELLO))}
"""
    return body, schema


def contact():
    body = f"""
<section class="phero">
  <div class="wrap wrap--wide">
    <div class="phero__grid">
      <div>
        <p class="kicker"><b>01</b> Contact</p>
        <h1 class="h1" style="margin-top:1rem">Tell us what you need.</h1>
        <p class="lead">Start with a free conversation. A few honest sentences about your needs are enough; we can work through the requirements together.</p>
        <p class="small">No consultation charge. This first discussion is not free project work; paid work only starts after you approve a written proposal.</p>
        <div class="actions mt-m">{btn("Start a Free Conversation", WA_HELLO, "ink", ext=True, ico="wa")}{btn("How pricing works", "pricing.html", "line")}</div>
      </div>
      <div class="phero__aside">
        <p class="small">Free discussion · WhatsApp · Email</p>
        <p class="small">{HOURS}</p>
        <p class="small">A free conversation comes before any proposal or paid work.</p>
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
        <p class="body-lg">The initial discussion is free and carries no obligation. The form does not send anything to a server and nothing is stored. When you press one of the buttons, it assembles your message and opens WhatsApp or your email app with the text ready for you to send.</p>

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
              <option>Systems mapping or process review</option>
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
            <p class="small">JavaScript is turned off, so the form cannot assemble your message. Email <a href="{MAIL_HELLO}">{EMAIL}</a> or message WhatsApp {PHONE_DISPLAY} directly — both work without scripts.</p>
          </noscript>
        </form>
      </div>
      <div class="stack">
        <div class="rail">
          <div class="rail__box">
            <h2>Direct contact</h2>
            <ul>
              <li><a href="{WA_HELLO}" target="_blank" rel="noopener">WhatsApp {PHONE_DISPLAY}</a></li>
              <li><a href="{MAIL_HELLO}">{EMAIL}</a></li>
              <li><a href="{IG}" target="_blank" rel="noopener">Instagram @the.right.lifestyle</a></li>
              <li><a href="{TT}" target="_blank" rel="noopener">TikTok @the.right.lifestyle</a></li>
            </ul>
          </div>
          <div class="rail__box">
            <h2>Before you write</h2>
            <ul>
              <li><a href="pricing.html">Pricing &amp; how we work</a></li>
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
            ("First step", "A free initial conversation"),
            ("First conversation", "Free — no consultation charge"),
            ("Languages", "English and Urdu"),
            ("Location", "Rawalpindi, Pakistan"),
          ])}
        </div>
      </div>
    </div>
  </div>
</section>

{cta_panel("Let's discuss your project.", "The initial conversation is free. If there is a fit, you will receive a tailored written proposal with the scope and fixed price before any work begins.", ("Start a Free Conversation", WA_HELLO, True), ("Email TRL", MAIL_HELLO))}
"""
    return body
