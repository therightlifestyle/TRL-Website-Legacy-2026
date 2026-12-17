# Changelog

## Unreleased — 2026-12-17 · Free-discussion pricing strategy & final quality control
- Replaced public package pricing with a free initial discussion followed by requirements discovery and a tailored written proposal.
- Removed the Systems Audit and website-build price points, founding-price language, default payment split, and implied package terms from all current customer-facing pages, source, metadata and structured data. Earlier price details remain only in the historical release record and archived review artifacts.
- The proposal now explicitly covers scope, deliverables, timeline, fixed project price, payment schedule, exclusions and known third-party costs; neither paid work nor extra costs begin without written approval.
- Updated WhatsApp, prefilled email and enquiry-form messages to communicate the free-first, proposal-before-work approach and clarified that the free discussion is not free research, audits, design, development or delivery.
- Refined current favicon/app-icon geometry to match the TRL monogram used by the site header; final cross-page visual and accessibility checks are in progress.

## Historical visual pass — 2026-12-17 · V2 redesign (merged as PR #3)
- Responded to rejection of the minimal/editorial v6 visual result with a more layered, photographic direction: dark studio hero, overlapping browser/phone stage, alternating paper/canvas/ink surfaces, art-led service tiles and stronger green accents.
- Reworked all 17 generated pages while retaining the established positioning, accurate service statuses and then-current published pricing, and the local-only WhatsApp/email enquiry flow.
- Added seven custom image families in optimised WebP/JPEG sizes; used real local site captures inside the hero device mockups.
- Improved mobile hero composition, service-detail media captions, row navigation, audit pricing panel, menu transitions and reduced-motion-compatible reveal staggering.
- Accessibility and regression checks: zero axe-core violations across 17 desktop pages after motion settled; zero overflow at 390/1440 px; zero broken local links, broken images or browser-console errors.
- Review screenshots and detailed verification: [`docs/pr/v2/`](docs/pr/v2/README.md). This entry is an unmerged review build, not a release.

## 2026-12-17 · v6.0.0 — Complete brand and website transformation
- Rebuilt the brand around a clear positioning: a creative and technology brand across business, creative, technology and digital ventures. New line: **Ideas deserve execution.**
- New design system: monochrome editorial palette (ink, paper, silver, warm canvas) with a single restrained accent (TRL green). New typography scale, oversized display type, hairline rules, numbered sections, and a full component library in `assets/css/style.css`.
- New architecture: 17 pages. Home rebuilt with 13 sections; new **Projects**, **Founder**, and four **service detail** pages (Business, Creative, Technology, Ventures); About, Services, How we work, Pricing, Who we help, FAQ, Contact, Privacy, Terms and 404 rewritten from scratch.
- Every service now carries an honest status label — *available now*, *by request* or *in development* — including a Ventures page that states plainly that nothing on it is for sale.
- Pricing preserved and clarified: Systems Audit PKR 1,500 (founding), builds from PKR 15,000 (founding), Care Plan in development with no charge taken.
- Rebuilt the generator as a small package (`tools/build.py` + `tools/trlsite/`): one source of truth for pages, chrome and constants. Fixes the Python 3.11 syntax error in the old single-file builder.
- New optimised monochrome imagery: four editorial plates in WebP and JPEG at two widths, lazy-loaded with explicit dimensions. New favicon, 192/512 app icons and Open Graph card. Removed seven obsolete brand-art files (including a 2.99 MB GIF), cutting the working tree by roughly 60%.
- Accessibility: WCAG 2.1/2.2 AA target. Zero axe-core violations across all 17 pages at desktop and mobile; single `h1` per page, no heading-level skips, visible focus rings, labelled form fields, keyboard-trap-free mobile menu with Escape and focus return, `prefers-reduced-motion` support.
- Honest contact flow: the enquiry form assembles a WhatsApp or email message in the browser and stores nothing. No analytics, no cookies, no third-party requests. Privacy policy rewritten to match exactly.
- SEO: unique titles and descriptions, canonicals, Open Graph and Twitter cards, JSON-LD (Organization, WebSite, Service, Person, FAQPage), 16-URL sitemap, robots.txt, `noindex` 404.
- Removed the previous single-offer, green-and-cream presentation and all references to it; the site no longer describes TRL only as an automation studio.

## Unreleased — 2026-10-04 · Premium redesign, trust, and performance
- Rebuilt the homepage hierarchy around the founder-led offer, an explicitly illustrative workflow, clear next steps, and published pricing—without fabricated client proof or availability claims.
- Replaced the blue/cyan styling with an original forest-green and warm-neutral design system aligned to TRL’s existing cover art; redesigned shared navigation, content sections, service/pricing cards, forms, footer, and mobile layouts.
- Updated the favicon, app icon, and social share artwork to match; preserved the approved profile hero GIF.
- Simplified interactions: removed scroll-reveal and ticker behavior, improved the mobile menu, and kept the site static with no new dependencies.
- Regenerated all 11 pages from `tools/build.py` and checked local links, anchors, markup, manifest, and JavaScript.

- Removed the unsupported claim that all 50 founding places were still available; the published first-50-client offer remains clearly described without a remaining-slot count.
- Removed unsubstantiated crossed-out reference-value anchors while keeping the published PKR offer and standard prices unchanged.
- Clarified that any case study or referral request is optional and requires the client’s consent.
- Replaced lower-page animated README cards with small static PNGs; preserved the approved animated hero.
- Removed third-party live stats/activity widgets and linked practical development documentation instead.
- Added a development guide, project map, privacy-safe blank templates, and instructions for a private lead tracker.
- Prevented routine builds from falsely refreshing legal “last updated” dates or every sitemap page’s modification date.

## v5.0.0 — 2026-10-02 · Official launch
- Fresh rebuild: 11 pages (Home, Services, Who we help, Pricing, How it works, About, FAQ, Contact, Privacy, Terms, 404).
- Founding price ladder: Systems Audit PKR 1,500 · System Build PKR 15,000 · Care Plan PKR 3,000–5,000/mo (coming soon).
- Audience: online + local businesses, products and services, across Pakistan.
- New TRL logo mark, app icon and social share image.
- WhatsApp enquiry builder (no data stored), floating WhatsApp button.
- SEO: canonical URLs, Open Graph, JSON-LD (ProfessionalService + FAQPage), sitemap, robots.
