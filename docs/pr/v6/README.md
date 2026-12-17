# v6.0.0 — Complete website transformation

Evidence bundle for the change set that rebuilds **TRL — The Right Lifestyle**
as a complete creative and technology brand website.

- **Before:** `main` at `f91517b` (11 pages, single-offer automation studio)
- **After:** this branch (17 pages, four service areas, new design system)
- **Live site:** untouched until this branch is merged

---

## Before / after

| Page | Before | After |
|---|---|---|
| Home — desktop | [before-home-desktop.webp](images/before-home-desktop.webp) | [after-home-desktop.webp](images/after-home-desktop.webp) |
| Home — mobile | [before-home-mobile.webp](images/before-home-mobile.webp) | [after-home-mobile.webp](images/after-home-mobile.webp) |
| Home — full page | — | [after-home-full-desktop.webp](images/after-home-full-desktop.webp) |
| Services | [before-services-desktop.webp](images/before-services-desktop.webp) | [after-services-desktop.webp](images/after-services-desktop.webp) |
| Services — mobile | [before-services-mobile.webp](images/before-services-mobile.webp) | [after-services-mobile.webp](images/after-services-mobile.webp) |
| Pricing | [before-pricing-desktop.webp](images/before-pricing-desktop.webp) | [after-pricing-desktop.webp](images/after-pricing-desktop.webp) |
| Contact | [before-contact-desktop.webp](images/before-contact-desktop.webp) | [after-contact-desktop.webp](images/after-contact-desktop.webp) |
| Projects (new page) | — | [after-projects-desktop.webp](images/after-projects-desktop.webp) |

Desktop captures are 1440 × 900; mobile captures are 390 × 844 at 2× density.

---

## What changed

### 1 · Positioning

The site now explains the brand the way the founder describes it: a creative and
technology brand working across **business, creative, technology and digital
ventures**, not only a WhatsApp-automation studio.

New lead: **Ideas deserve execution.**
New sub: *Creative thinking. Business understanding. Technology that moves things forward.*

### 2 · Design system

| | Before | After |
|---|---|---|
| Palette | Forest green + cream | Ink, paper, silver, warm canvas + one accent (TRL green) |
| Type | Sora + Instrument Sans, moderate scale | Same two families, editorial scale — display up to 7.5 rem, tight tracking |
| Layout | Rounded cards, soft shadows, green panels | Hairline rules, numbered sections, asymmetric grids, no decorative shadows |
| Structure | Repeated card grids | Different composition per section: statement, lists, plates, steps, pull quote |
| Motion | None | Subtle scroll reveals, disabled under `prefers-reduced-motion` |
| Imagery | Illustrative diagrams and a 2.99 MB animated GIF | Four monochrome editorial plates, WebP + JPEG, two widths, lazy-loaded |

Everything lives in `assets/css/style.css` (tokens → components → responsive →
motion → print) and is rendered by `tools/trlsite/ui.py`.

### 3 · Architecture — 11 pages → 17 pages

| Page | Status |
|---|---|
| `index.html` | Rebuilt — 13 sections |
| `about.html` | Rewritten |
| `services.html` | Rebuilt — four areas with status labels |
| `services-business.html` | **New** |
| `services-creative.html` | **New** |
| `services-technology.html` | **New** |
| `services-ventures.html` | **New** |
| `projects.html` | **New** — three honestly labelled entries |
| `how-it-works.html` | Rewritten — ten-step journey |
| `pricing.html` | Rewritten — offers preserved, Care Plan marked not-for-sale |
| `founder.html` | **New** |
| `who-we-help.html` | Rewritten |
| `faq.html` | Rewritten — 12 questions, FAQPage schema |
| `contact.html` | Rebuilt — honest client-side form |
| `privacy.html` | Rewritten to match what the site actually does |
| `terms.html` | Rewritten — 15 clauses |
| `404.html` | Redesigned, `noindex` |

### 4 · Honesty controls

- Every service carries **Available now**, **By request** or **In development**.
- The Ventures page states plainly that nothing on it is for sale, with no prices
  and no dates.
- The work page labels each entry *live*, *demonstration* or *template*; no
  clients, testimonials, awards or statistics are invented.
- Prices are unchanged: audit PKR 1,500 (founding), builds from PKR 15,000
  (founding), Care Plan PKR 3,000–5,000 **in development, no charge taken**.
- The form stores nothing; the privacy policy says exactly that.
- No ranking, revenue or conversion guarantees anywhere.

### 5 · Engineering

- The 452-line single-file builder is now `tools/build.py` + a `trlsite/` package
  (config · ui · pages). One row in `PAGES` adds a page; schema, canonical, Open
  Graph and the sitemap entry follow automatically.
- **Fixes the long-standing Python 3.11 syntax error** that made the old builder
  unrunnable on current Python (`tools/build.py:42`, PEP 701).
- No new runtime dependency. No framework, no bundler, no npm.
- Old brand-art files removed (banner GIF, founder card, services/process cards,
  cover and workflow SVGs). Recoverable from git history.
- Repository working tree drops from ~4.5 MB to ~2.3 MB (excluding Git).

---

## Testing results

All checks were run against the built site served locally on
`http://127.0.0.1:8901`, headless Chromium (Puppeteer), on 2026-12-17.

| Check | Method | Result |
|---|---|---|
| Internal links & anchors | Crawl of all 17 pages, every `href` | **0 broken** |
| Page loads | Full load of every page, desktop + mobile | **17 / 17 pass** |
| Console errors / page errors | Runtime listeners on every page | **0** |
| Failed requests | Request-failure listener | **0** |
| Horizontal overflow | `scrollWidth > innerWidth` at 1440 and 390 | **0 pages** |
| Narrow viewport | 320 px viewport | No overflow |
| Accessibility | axe-core 4.x, WCAG 2.0/2.1/2.2 A + AA + best-practice, **34 runs** (17 pages × 2 viewports) | **0 violations** |
| Headings | One `h1` per page, no skipped levels | **Pass** |
| Images | Alt text present on every image | **Pass** |
| Form labels | Every input, select and textarea labelled | **Pass** |
| Duplicate IDs | Scanned on every page | **0** |
| Keyboard | Tab to header brand — visible 2 px ring, 3 px offset | **Pass** |
| Mobile menu | Open → focus moves inside, body locked; Escape → closes, focus returns to toggle | **Pass** |
| No JavaScript | JS disabled: nav, links, form fields, footer year all present; no hidden content | **Pass** |
| Form flow | Fills message, opens WhatsApp (`wa.me`) or `mailto:` with encoded text | **Pass** (manual) |
| Metadata | Unique title (≤ 65 chars) and description on every page; canonical, OG, Twitter | **Pass** |
| Structured data | JSON-LD parses: Organization, WebSite, Service, Person, FAQPage | **Pass** |
| Sitemap | 16 URLs, 404 excluded | **Pass** |

### Measured page weight (tested locally, uncompressed)

| Page | Requests | HTML | CSS + JS | Fonts | Images (first view) |
|---|---|---|---|---|---|
| Home (desktop) | 8 | 22.6 KB | 40 KB | 52 KB | 76 KB WebP |
| Home (mobile) | 8 | 22.6 KB | 40 KB | 52 KB | 32 KB WebP |
| Inner page | 6–7 | 11–20 KB | 40 KB | 52 KB | 25–54 KB WebP |

No third-party requests. No analytics. Fonts are self-hosted and preloaded;
below-the-fold plates use `loading="lazy"` and explicit dimensions.

---

## Remaining limitations

1. **Portfolio depth.** Three entries, all honestly labelled. There is no
   client case study yet, because none exists with permission. The page says so.
2. **Care Plan.** Listed at PKR 3,000–5,000/month and explicitly *in
   development* — no checkout, no waiting list, no charge.
3. **No live preview deployment.** GitHub Pages builds only from `main`, so the
   branch can be previewed with `python3 -m http.server 8080` after
   `python3 tools/build.py`. Publishing a second Pages site would require a
   settings change, which was out of scope.
4. **Photography.** The four plates are generated editorial imagery, used
   decoratively. No generated image stands in for real work or invents a person.
   The founder page deliberately uses typography rather than a synthetic portrait.
5. **Form delivery.** No backend: the form opens WhatsApp or email. Honest, but
   it depends on the visitor's device having one configured.
6. **Measured performance** is local, not field data. Core Web Vitals were not
   measured against the deployed site because the change is unreleased.
7. **Language.** English only. Urdu is offered in conversation, not as a site
   translation.

---

## Branch note

The improvement branch requested in the brief was `trl-complete-improvement`.
This session is bound to a single working branch
(`arena/e56b99ff-therightlifestyle`), so the work was committed there and opened
as a pull request against `main`. The commit history is organised in logical
steps, `main` is untouched, and the live site stays exactly as it was until the
merge is approved.
