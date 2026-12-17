<p align="center">
  <a href="https://therightlifestyle.github.io/TheRightLifestyle/">
    <img src="trl-banner.svg" alt="TRL — The Right Lifestyle. Ideas deserve execution." width="100%">
  </a>
</p>

<p align="center"><strong>A creative and technology brand · Rawalpindi, Pakistan</strong></p>

<p align="center">
  <a href="https://therightlifestyle.github.io/TheRightLifestyle/">Website</a>
  &nbsp;·&nbsp;
  <a href="https://therightlifestyle.github.io/TheRightLifestyle/services.html">Services</a>
  &nbsp;·&nbsp;
  <a href="https://therightlifestyle.github.io/TheRightLifestyle/projects.html">Work</a>
  &nbsp;·&nbsp;
  <a href="https://therightlifestyle.github.io/TheRightLifestyle/pricing.html">Pricing &amp; how we work</a>
  &nbsp;·&nbsp;
  <a href="https://wa.me/923190091457?text=Assalam%20o%20Alaikum%20Rashid%2C%20I%20would%20like%20to%20start%20with%20a%20free%20conversation%20about%20my%20project.%20I%20understand%20paid%20work%20is%20proposed%20in%20writing%20%E2%80%94%20with%20scope%2C%20deliverables%2C%20timeline%2C%20fixed%20price%2C%20payment%20schedule%20and%20exclusions%20%E2%80%94%20and%20starts%20only%20after%20I%20approve%20it.%20Here%20is%20what%20I%20have%20in%20mind%3A%20">WhatsApp</a>
  &nbsp;·&nbsp;
  <a href="mailto:officialtrlservice@gmail.com?subject=Start%20a%20free%20conversation%20with%20TRL&body=Hi%20Rashid%2C%0A%0AI%20would%20like%20to%20start%20with%20a%20free%20conversation%20about%20a%20project.%20Before%20any%20paid%20work%20begins%2C%20I%20understand%20I%20will%20receive%20a%20written%20proposal%20stating%20the%20scope%2C%20deliverables%2C%20timeline%2C%20fixed%20price%2C%20payment%20schedule%20and%20exclusions.%0A%0AHere%20is%20what%20I%20have%20in%20mind%3A%0A">Email</a>
</p>

---

## What TRL is

TRL sits where **business thinking, creative work and technology** meet — because most real problems need all three. A brand identity without a business model is decoration. A website without a next step is a brochure. Automation without an understanding of the process just moves the mess faster.

So the work starts with the situation, not the deliverable.

**Ideas deserve execution.**

The visual identity pairs a dark, photographic studio hero and layered device mockups
with alternating light and ink sections. The visual review captures from the prior redesign pass are archived in
[`docs/pr/v2/`](docs/pr/v2/README.md); they predate the current pricing approach.

## The four areas of work

| Area | What it covers | Status |
|---|---|---|
| **Business** | Guidance, setup support, strategy, operational improvement | By request |
| **Creative** | Brand identity, visual design, content, creative direction | By request |
| **Technology** | Websites, automation, AI, internal systems, audits | **Available now** |
| **Ventures** | Digital products, tools, platforms | In development |

Every service on the site carries one of three labels — *available now*, *by request* or *in development* — so nothing is presented as purchasable before it can actually be delivered.

## Pricing & how we work

**Start with TRL for free.** The initial conversation and project discussion carry no consultation charge and no obligation. Tell us what you need; we will understand your requirements and, if there is a fit, prepare a tailored written proposal.

The proposal states the agreed scope, deliverables, timeline, fixed project price, payment schedule and exclusions. Any known third-party costs are disclosed. The agreed price covers the defined scope; additional work or costs are discussed and approved separately before proceeding. No work starts without approval.

Free means the conversation only — not free research, audits, design, development, implementation or completed deliverables. See [Pricing & how we work](https://therightlifestyle.github.io/TheRightLifestyle/pricing.html) or [start a free conversation](https://therightlifestyle.github.io/TheRightLifestyle/contact.html).

## Honest by default

- No invented clients, testimonials, awards, statistics or revenue figures.
- No Google rankings or sales outcomes are promised.
- The contact form stores nothing: it assembles a message in the browser and hands it to WhatsApp or your email app.
- No analytics, no advertising scripts, no cookies, no third-party requests.
- The work page labels every entry as *live*, *demonstration* or *template*.

## Repository

| Path | Purpose |
|---|---|
| `tools/build.py` | Build entry point — renders every page from one source of truth |
| `tools/trlsite/config.py` | Brand, contact, free-discussion messaging, navigation and WhatsApp/email enquiry links |
| `tools/trlsite/ui.py` | Shared chrome and components (head, header, footer, buttons, art, cards, rows, steps) |
| `tools/trlsite/pages/` | Page content, grouped by intent |
| `assets/css/style.css` | Design system: tokens, typography, layout, components, responsive rules |
| `assets/js/main.js` | Mobile menu, scroll reveals, enquiry form (progressive enhancement only) |
| `assets/fonts/`, `assets/img/` | Self-hosted typefaces and responsive art assets (WebP + JPEG) |
| `docs/` | Development notes, templates and delivery evidence |

```bash
python3 tools/build.py      # regenerate all 17 pages + sitemap, robots, manifest
python3 -m http.server 8080 # preview at http://localhost:8080
```

Built with plain HTML, CSS and JavaScript — no framework, no build toolchain beyond Python 3. See [DEVELOPMENT.md](DEVELOPMENT.md) for the guide and [CHANGELOG.md](CHANGELOG.md) for release history.

## Contact

**Rashid Muhammad** — founder
WhatsApp [+92 319 0091457](https://wa.me/923190091457?text=Assalam%20o%20Alaikum%20Rashid%2C%20I%20would%20like%20to%20start%20with%20a%20free%20conversation%20about%20my%20project.%20I%20understand%20paid%20work%20is%20proposed%20in%20writing%20%E2%80%94%20with%20scope%2C%20deliverables%2C%20timeline%2C%20fixed%20price%2C%20payment%20schedule%20and%20exclusions%20%E2%80%94%20and%20starts%20only%20after%20I%20approve%20it.%20Here%20is%20what%20I%20have%20in%20mind%3A%20) · [officialtrlservice@gmail.com](mailto:officialtrlservice@gmail.com?subject=Start%20a%20free%20conversation%20with%20TRL&body=Hi%20Rashid%2C%0A%0AI%20would%20like%20to%20start%20with%20a%20free%20conversation%20about%20a%20project.%20Before%20any%20paid%20work%20begins%2C%20I%20understand%20I%20will%20receive%20a%20written%20proposal%20stating%20the%20scope%2C%20deliverables%2C%20timeline%2C%20fixed%20price%2C%20payment%20schedule%20and%20exclusions.%0A%0AHere%20is%20what%20I%20have%20in%20mind%3A%0A)
Every day, 10am–10pm PKT

---

<sub>TRL — The Right Lifestyle · Rawalpindi, Punjab, Pakistan. This repository contains the public website; it holds no client data.</sub>
