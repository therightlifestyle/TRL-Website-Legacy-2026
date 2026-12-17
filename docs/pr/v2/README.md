# V2 — visual redesign review

**Status:** historical visual pass, merged as PR #3. These screenshots predate the current pricing strategy; do not treat their pricing-page copy as current. This pass responds to the rejected minimal/editorial treatment with a more visual, layered direction: photographic art, stronger green accents, dark studio hero, overlapping device mockups, service-area imagery, and contrasting section bands.

## Screenshots

Desktop captures are 1440 px wide; mobile captures are 390 CSS px at 2× density. Full-page images are scaled for convenient review. These are local generated-page captures, not screenshots of the deployed site.

| View | Desktop / mobile |
|---|---|
| Home | [Desktop](images/v2-home-desktop.webp) · [Full page](images/v2-home-full.webp) · [Mobile](images/v2-home-mobile.webp) |
| Services overview | [Desktop](images/v2-services-desktop.webp) · [Full page](images/v2-services-full.webp) · [Mobile full page](images/v2-services-mobile.webp) |
| Technology service detail | [Desktop](images/v2-service-detail-desktop.webp) · [Full page](images/v2-service-detail-full.webp) · [Mobile full page](images/v2-service-detail-mobile.webp) |
| Projects | [Desktop](images/v2-projects-desktop.webp) · [Full page](images/v2-projects-full.webp) · [Mobile full page](images/v2-projects-mobile.webp) |
| About | [Full page](images/v2-about-desktop.webp) |
| Founder | [Full page](images/v2-founder-desktop.webp) |
| Pricing | [Full page](images/v2-pricing-desktop.webp) |
| Contact | [Full page](images/v2-contact-desktop.webp) |
| FAQ | [Full page](images/v2-faq-desktop.webp) |
| Who we help | [Full page](images/v2-who-we-help-desktop.webp) |
| How it works | [Full page](images/v2-how-it-works-desktop.webp) |
| 404 | [Full page](images/v2-404-desktop.webp) |
| Mobile navigation | [Menu open](images/v2-menu-mobile.webp) |

## What this pass changes

- Revises the home experience and shared design system across all 17 generated pages.
- Adds custom photographic art and replaces the old concept-stage visuals with real captures of the generated site inside the hero device frames.
- Makes service status, scope and pricing clearer, including an itemised Systems Audit card on the services overview.
- Preserves the existing honest service claims, published pricing, no-storage WhatsApp/email enquiry flow, and static-site architecture.
- Keeps the original v6.0.0 review bundle in [`../v6/`](../v6/README.md); this pass does not overwrite that history.

## Verification

- `python3 tools/build.py` — successful; 17 HTML pages, 16 sitemap URLs.
- Repeated build is idempotent (generated `index.html` checksum unchanged).
- axe-core WCAG 2.1 A/AA + best-practice: **0 violations × 17 pages** (desktop, after reveal animations settled).
- Horizontal overflow: **0 pages** at 1440 px and 390 px.
- Broken local links: **0**. Broken images: **0**. Browser console errors: **0**.
- Mobile menu: opens, sets `aria-expanded`, locks background scroll, receives focus, and closes on Escape.
- Contact form: empty-submit validation works; valid WhatsApp URL is assembled; no form data is stored by the page.
- First keyboard Tab reaches the skip link with a visible 2 px focus outline.

The screenshots and measurements describe the visual pass as it existed at the time of capture. Current pricing and process copy is maintained in the active site sources and generated pages.
