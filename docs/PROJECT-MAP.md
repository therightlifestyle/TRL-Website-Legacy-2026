# TRL repository map

The generated website is served from the repository root by GitHub Pages.
Everything in the root that ends in `.html` is build output; everything in
`tools/` is source.

## Source

| Path | Role | Edit guidance |
|---|---|---|
| `tools/build.py` | Page registry and build entry point | Add a page by appending one row to `PAGES`, then rebuild. |
| `tools/trlsite/config.py` | Brand, contact, free-discussion messaging, navigation, WhatsApp/email enquiry templates | The only place public facts should be declared. |
| `tools/trlsite/ui.py` | Page shell (`page`, `header`, `footer`) and components (`btn`, `card`, `art`, `area_card`, `pcard`, `rows`, `steps`, `faq`, `deflist`, `facts`, `cta_panel`) | Change a component once and every page follows. |
| `tools/trlsite/pages/core.py` | Home, About, Founder, Who we help | Long-form brand copy. |
| `tools/trlsite/pages/services.py` | Services overview and the four area detail pages (shared `_detail` layout) | Service status labels come from `STATUS` in `config.py`. |
| `tools/trlsite/pages/work.py` | Projects, How we work, Pricing | Proposal-first pricing and payment arrangements are described in the source; no fixed package prices are published. |
| `tools/trlsite/pages/support.py` | FAQ (with FAQPage schema) and Contact | The form is client-side only; do not add a backend without updating Privacy. |
| `tools/trlsite/pages/legal.py` | Privacy, Terms, 404 | Update `LEGAL_UPDATED` in `config.py` when the text changes. |

## Build output (root)

`index.html`, `services.html`, `services-business.html`, `services-creative.html`,
`services-technology.html`, `services-ventures.html`, `projects.html`,
`how-it-works.html`, `pricing.html`, `about.html`, `founder.html`,
`who-we-help.html`, `faq.html`, `contact.html`, `privacy.html`, `terms.html`,
`404.html` — plus `sitemap.xml`, `robots.txt` and `manifest.webmanifest`.

Never edit these directly: the next build overwrites them.

## Assets

| Path | Role |
|---|---|
| `assets/css/style.css` | Design system — tokens, type, layout, chrome, components, forms, motion, responsive, print |
| `assets/js/main.js` | Progressive enhancement: sticky header state, mobile menu, scroll reveals, enquiry form |
| `assets/fonts/` | Sora 700/800 and Instrument Sans, self-hosted WOFF2 |
| `assets/img/` | Favicon (SVG), 192/512 app icons, Open Graph card, art-directed imagery in WebP + JPEG at responsive widths; source PNG plates are ignored |

## Supporting documents

| Path | Role |
|---|---|
| `README.md` | Public profile page for the repository |
| `DEVELOPMENT.md` | Build, design-system and pre-submit checklist |
| `CHANGELOG.md` | Release history |
| `docs/PROJECT-MAP.md` | This map |
| `docs/CASE-STUDY-TEMPLATE.md` | Blank, permission-first case-study drafting aid — never add client details here |
| `docs/LEAD-TRACKER-TEMPLATE.csv` | Empty enquiry-tracking header row; copy to private storage before use |
| `docs/pr/` | Current V2 review screenshots and historical v6.0.0 evidence (`v2/`, `v6/`) |
| `docs/audit/` (local only, not committed) | Inspection evidence from the December 2026 audit |
| `.well-known/security.txt` | Public security contact metadata |
| `.nojekyll` | Keeps GitHub Pages from running Jekyll |

## Deployment

GitHub Pages builds from `main` at the repository root. No workflow runs a build,
so the committed HTML is the live site. Verify **Settings → Pages** before
changing the publishing path; a branch is only a review copy until it is merged.
