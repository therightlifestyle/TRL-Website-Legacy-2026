# Development guide

The TRL website is a static site: hand-written HTML and CSS, a small amount of
vanilla JavaScript, and a Python generator that keeps every page consistent.
There is no framework, no package manager, no database and no server-side code.

## Requirements

- Python 3.8 or newer (the builder uses ordinary f-strings and typing-free code)
- A modern browser for previewing
- Nothing else

## Build

Run from the repository root:

```bash
python3 tools/build.py
```

The builder writes:

- 17 HTML pages into the repository root
- `sitemap.xml` (16 URLs — the 404 page is excluded)
- `robots.txt`
- `manifest.webmanifest`

Generated pages are the deployable output. **Never hand-edit the HTML pages** —
change the source in `tools/` and rebuild, or the next build will overwrite the
edit. The exception is content that is not generated: `README.md`, this file,
`CHANGELOG.md`, `docs/`, and the files in `assets/`.

## Where things live

```
tools/build.py              page registry: file → title, description, body, schema
tools/trlsite/config.py     brand, contact, free-discussion messaging, navigation, WhatsApp/email templates
tools/trlsite/ui.py         page shell + reusable components
tools/trlsite/pages/
  core.py                   home, about, founder, who we help
  services.py               services overview + four area detail pages
  work.py                   projects, how we work, pricing
  support.py                FAQ, contact
  legal.py                  privacy, terms, 404
```

To add a page: write a builder function that returns an HTML body string, then
add one row to `PAGES` in `tools/build.py`. The header, footer, canonical URL,
Open Graph tags, schema and sitemap entry are handled automatically.

## Changing public offer messaging, contact details or the founder's name

Public contact details and the free-conversation messaging are declared in `tools/trlsite/config.py`:

- `FREE_DISCUSSION`, `PROPOSAL_PROMISE` — the public pricing approach
- `WA_HELLO`, `MAIL_HELLO` — prefilled WhatsApp and email project enquiry links
- `PHONE_DISPLAY`, `WA_NUMBER`, `EMAIL` — contact details
- `FOUNDER`, `FOUNDER_LEGAL` — display name and the name shown on payment records
- `NAV`, `FOOTER_COLS` — navigation structure
- `LEGAL_UPDATED` — manual date; change it only when the legal text itself changes

After changing public messaging in `config.py`, rebuild and check `pricing.html`,
`contact.html`, the WhatsApp/email links and shared header/footer. The public
pricing model is a free initial discussion followed by a tailored, written fixed-price
proposal; do not add package prices, assumed payment terms or implied free deliverables.

## Design system

`assets/css/style.css` is organised in numbered sections: fonts, tokens, reset,
type, layout, chrome, components, forms, motion, responsive, print.

- Colours, type, spacing and geometry are CSS custom properties at the top.
- The palette combines ink, paper, canvas and mist surfaces with a single
  green accent family: `#1c5f42` (accent) and `#38a173` (bright accent). Use
  the existing tokens for tags, focus rings and interactive states; do not add
  unrelated accent colours. The visual system intentionally alternates light,
  photographic and dark sections rather than flattening the whole page.
- Typography: Sora 700/800 for display, Instrument Sans for body. Both are
  self-hosted from `assets/fonts/`; no network requests are made for fonts.
- Dark sections invert the token set (`--text`, `--line`, `--accent`) instead of
  overriding individual selectors.
- Motion lives under a `.js` class so content is never hidden when JavaScript is
  unavailable, and all of it is disabled under `prefers-reduced-motion`.

## Images

Art-directed photographs are committed as two widths (800 and 1400 px; the
hero background has 1000 and 1600 px variants) in WebP and JPEG. `ui.art()`
emits a WebP `<source>` with JPEG fallback, responsive `srcset`/`sizes`,
explicit dimensions, lazy loading below the fold and high fetch priority for
hero imagery. Reusable area and project cards use the matching `art-<name>-<width>`
assets. The large PNG source plates live in the ignored `assets/img/src/` folder;
only optimised exports belong in the repository.

When replacing art, keep the established filename (`art-<name>-<width>.<ext>`)
and the aspect ratio expected by its component. The home device-frame screenshots
are separate image assets and should be recaptured from the local generated site
when the UI shown inside them materially changes.

## Preview

```bash
python3 -m http.server 8080
```

Then open <http://localhost:8080>. Test at 320 px, 390 px, 768 px, 1024 px and
1440 px widths. Check for horizontal overflow, keyboard focus visibility and the
mobile menu (open, Escape, focus return).

## Deploy

GitHub Pages serves the repository root of `main`. Because the site is static,
deployment is the merge itself — no build step runs on GitHub. Keep `.nojekyll`
in place so folders beginning with an underscore are served.

Verify **Settings → Pages** before changing anything about the publishing path.
A branch is only a review copy until it is merged into the configured source.

## Quality checks before submitting a change

1. `python3 tools/build.py` completes without errors
2. Every link and in-page anchor resolves (`grep` the page for `href="#`)
3. One `<h1>` per page, no skipped heading levels
4. Keyboard: Tab through the header, open the mobile menu, press Escape
5. No horizontal overflow at 320 px
6. No console errors; no failed requests
7. Contrast: body text at least 4.5:1, large text at least 3:1
8. The contact form still opens WhatsApp and email with a prepared message, and
   still stores nothing
