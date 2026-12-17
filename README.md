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
  <a href="https://therightlifestyle.github.io/TheRightLifestyle/pricing.html">Pricing</a>
  &nbsp;·&nbsp;
  <a href="https://wa.me/923190091457">WhatsApp</a>
  &nbsp;·&nbsp;
  <a href="mailto:officialtrlservice@gmail.com">Email</a>
</p>

---

## What TRL is

TRL sits where **business thinking, creative work and technology** meet — because most real problems need all three. A brand identity without a business model is decoration. A website without a next step is a brochure. Automation without an understanding of the process just moves the mess faster.

So the work starts with the situation, not the deliverable.

**Ideas deserve execution.**

The visual identity pairs a dark, photographic studio hero and layered device mockups
with alternating light and ink sections. Review the current unmerged redesign captures
in [`docs/pr/v2/`](docs/pr/v2/README.md); the earlier v6.0.0 evidence is retained
separately for history.

## The four areas of work

| Area | What it covers | Status |
|---|---|---|
| **Business** | Guidance, setup support, strategy, operational improvement | By request |
| **Creative** | Brand identity, visual design, content, creative direction | By request |
| **Technology** | Websites, automation, AI, internal systems, audits | **Available now** |
| **Ventures** | Digital products, tools, platforms | In development |

Every service on the site carries one of three labels — *available now*, *by request* or *in development* — so nothing is presented as purchasable before it can actually be delivered.

## Published offers

- **Systems Audit — PKR 1,500** (founding price; PKR 3,000 standard). A one-page Systems Map, written findings and a priority list, delivered in 3–5 working days.
- **Website / System Build — from PKR 15,000** (founding price; PKR 25,000 standard). Fixed scope, quoted in writing, 50 / 50 payment split.
- **Care Plan — PKR 3,000–5,000 / month.** In development. Not sold, no waiting list, no charge.

Founding prices apply to the first 50 clients. Current details live on the [pricing page](https://therightlifestyle.github.io/TheRightLifestyle/pricing.html).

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
| `tools/trlsite/config.py` | Brand, contact, price and navigation constants |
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
WhatsApp [+92 319 0091457](https://wa.me/923190091457) · [officialtrlservice@gmail.com](mailto:officialtrlservice@gmail.com)
Every day, 10am–10pm PKT

---

<sub>TRL — The Right Lifestyle · Rawalpindi, Punjab, Pakistan. This repository contains the public website; it holds no client data.</sub>
