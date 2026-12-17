# Final visual and content QA

Final browser audit run against the generated 17-page site after `python3 tools/build.py`.

## Results

- **Accessibility:** 0 axe violations across desktop and mobile page checks.
- **Layout:** no horizontal overflow at desktop widths 901, 920, 921, 939, 940, 941, 1000, 1024 and 1440 px; no overflow at mobile widths 320, 390 and 768 px.
- **Links and assets:** no broken local links, anchors or images.
- **Browser/runtime:** no page console errors; heading hierarchy, title/description, one-H1 checks and JSON-LD parse checks passed.
- **Interactions:** skip link receives visible keyboard focus; mobile menu opens with focus contained and scroll lock, then closes on Escape and restores focus; empty enquiry validation works; generated WhatsApp and email messages include the written-proposal/approval expectations.
- **Pricing scan:** 37 active source, generated and documentation files checked for superseded price/discount/payment claims; no active public matches. Historical release notes remain retained for audit context.

## Refinements made from audit

- Moved the responsive navigation/menu breakpoint to 940 px after cross-width testing revealed a narrow 901–921 px horizontal overflow. Re-tested the full width range with no remaining overflow.
- Changed secondary service/work links from “See pricing” to “How pricing works” so links accurately describe the new proposal-led model.
- Aligned remaining project and question CTAs to “Start a Free Conversation.”
- Shortened the WhatsApp/email prefilled copy while retaining the free-initial-conversation distinction, written fixed-price proposal details, and approval-before-paid-work requirement.
- Fixed the local-anchor QA resolver for nested document paths; the initial 25 anchor flags were false positives caused by resolving links against the site root. Re-run reported zero broken anchors.

## Screenshots

- `home-desktop.png` and `home-mobile.png`
- `pricing-desktop.png` and `pricing-mobile.png`
- `process-desktop.png` and `process-mobile.png`

`qa-report.json` contains the machine-readable test results and interaction details. Full-page desktop/mobile screenshots for all 17 pages were also inspected during the audit; these temporary composites are not included in the repository.
