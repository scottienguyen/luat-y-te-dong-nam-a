# Stage 4 — Polish
Status: DONE

## Summary
Ran baseline-ui and fixing-motion-performance over all 5 sections and the masthead, and closed all four `[4]` items from 3-build.md. Tokens, the design identity, the data and the legal wording are unchanged. Everything is still rendered from `window.DATA`.
- **Phone library:** 101 cards went from 340–423px tall to 187–231px. Section 5 at 400px went from 42,552px to 24,955px, and the whole page from 69,901px to 51,604px.
- **Print:** first page now holds the masthead plus the start of section 1. Section 4 went from 16 pages to 12, the whole PDF from 275 pages to 249, and pages under 60% full from 31 to 10.
- **Citations:** brackets now sit tight against the codes, e.g. `[ID-01, Pasal 409, 411]`. The duplicate chips after "Nguồn:" in the money-flow caption are gone.
- **Type scale:** the 15px size is gone. Buttons, nav links, country buttons, selects and the search input are now 16px (`--fs-body`).

## Decisions
- **Citation codes inside brackets are inline links** (`.src--in`: no fill and no padding, accent colour with underline, `display: inline`). Codes outside brackets keep the chip. `cite()` splits the text into `[...]` groups, so the brief's `[XX-NN, Điều …]` format and the text from `claim.citation` stay exactly as written. `display: inline` also stops a line from breaking between `[` and the code.
- **Money-flow caption:** "· Nguồn:" lists only `money_flow.source_ids` that `basis_note_vi` does not already cite. Every caption cites them all, so the suffix no longer appears. Chip count went from 1213 to 1168, with 0 broken anchors.
- **Phone library card (below 1024px):**
  - The card is a flex row: code, grade, status and the expand button; then the title; then the Vietnamese title (clamped to 2 lines; the full text is in details); then pillar tag, type tag and domain; then "Số hiệu" and "Hiệu lực" on one line when they fit.
  - "Cơ quan ban hành" and "Ngày ban hành" moved into the expandable details as `.m-only` items. They are hidden on the desktop table and in print, which both keep those columns.
  - Details stay 2-column down to 360px (was 1 column below 600px).
- **Type scale:** 15px is mapped to 16px rather than added to DESIGN.md. 16px is on the ramp, and inputs at 16px avoid iOS zoom on focus. The desktop toolbar and the nav still fit on one row.
- **Country grid:**
  - The code tile now sits beside the name.
  - The minimum card width is 190px, so 1366px gives 6+5 cards instead of 5+5+1. Phones keep 2 columns with tighter padding.
  - "Xem hồ sơ" is pinned to the bottom of each card.
- **Country selector:** a grid with the buttons on the left and prev/next at the top right. The arrows used to fall onto a row of their own. On phones the arrows line up with the bottom of the select.
- **S4 changes list:** the date/code column spans both rows (`grid-row: span 2`). This removes the blank gap between a one-line change and its status row.
- **S4 unverified panels:** the counts always sit on their own line under the country name, so all 11 summaries have the same shape. Timor-Leste used to wrap differently.
- **Title:** `glue()` joins one-letter words to the next word and keeps the last word with the word before it (display only, `META.title` is unchanged). This avoids the "…BẢO HIỂM Y / TẾ…" break. The title now breaks as "…Y TẾ / TẠI 11 QUỐC GIA ĐÔNG NAM Á".
- **Body text:** `text-wrap: pretty` on p, li, dd and blockquote. Headings already had `balance`.
- **Print:**
  - Page 1: `#tong-quan` no longer starts with a page break, and its running line is hidden because the masthead sits right above it.
  - S4 changes list: date and code sit side by side.
  - S4 unverified panels flow across pages. Only the summary and each `h5` avoid breaking after themselves, and each bullet item avoids breaking inside.
  - Timeline: prints in 2 columns, and the lock-date marker never starts a page alone.
  - Library: a tall detail row may continue on the next page. It carries a print-only "Chi tiết XX-NN" label, because Chrome does not always keep it with its source row.
- **Motion (fixing-motion-performance):**
  - Library row hover/flash went from 600ms to 150ms (interaction feedback must stay at or under 200ms).
  - Profile `rise` went from 220ms to 200ms. It is transform-only and still gated by `prefers-reduced-motion`.
  - `--ease-out` is now the plain `ease-out` keyword instead of a custom cubic-bezier (baseline-ui: no custom easing).
  - Everything else was already compositor-only or a small paint change: chevron rotate, `:active` translateY, 150ms colour/border on buttons and chips, opacity fade on opening `<details>`.
  - No loops, no scroll-driven animation, no `will-change`, no blur. The nav's scroll handler only marks the active link. It is throttled, reads layout before writing, and drives no animation.
- **Viewport height:** sticky asides use `100dvh` with a `100vh` fallback.
- **Overflow fix found during checks:** `.table-wrap` now has `position: relative`. The visually hidden "(mở tab mới)" spans inside wide tables escaped the scroller and caused an 89px horizontal page scroll at 1024px with all library rows open. It is now 0.
- **Kept as is:** the existing `letter-spacing` on the wordmark (.06em) and h1 (-0.01em) come from the design system.

## Verification (Chrome, local server that wraps the file like the Artifact host)
- 1366, 1024, 768, 400 and 360px, with every details element, profile and library row open:
  - Horizontal scroll (`scrollWidth − clientWidth`): 0.
  - Elements overflowing outside a scroll container: none.
  - No "undefined"/"null"/"NaN" text. Counts are 11/11/11/11/101.
  - 1168 citation links (310 of them inline in brackets), 0 broken anchors, 0 citations with a space after `[`.
- Console: no errors. The only log entry was a favicon 404 from the test server.
- Filters:
  - SG → 9/101; plus grade A → 5/101 with 2 chips.
  - "bao hiem y te" → 30/101.
  - The inline citation `BN-01` jumps to `#src-BN-01` with filters cleared and the row open.
- Iframe: no print or download buttons; the 2 copy buttons are present.
- Headless print (A4 landscape, all details open): 249 pages, page 1 is masthead + S1 summary, S4 runs pp. 134–145.

## Files changed
- index.html:
  - CSS: type scale, citations, country cards, selector, S4 list and panels, phone library cards, print rules, motion, dvh, table-wrap containment.
  - JS: `cite()`, `srcChip()`, `glue()`, flow caption dedupe, `.cc-head` markup, `.m-only` type tag and detail items, `.d-iss`, print detail label.
- .ui-pipeline/4-polish.md — this file.

## Open issues for later stages
- [5 qa] Inline citation links (`.src--in`) are inline text links, so they fall under the WCAG 2.5.8 inline exception and have no 44px target. Confirm the focus ring is visible on them. Teal on white was already proven at 5.40:1, and on `--accent-soft` hover it is the same pair as `a.src:hover`.
- [5 qa] Keyboard pass on the phone library card: the expand button is now pushed right with `margin-left: auto`, and DOM order is unchanged.
- [5 qa] Print still has some short pages where a profile's timeline or a library detail spills over (for example pp. 92 and 249). These are limits of Chrome table and page fragmentation. They are acceptable, but check them in the standalone copy.
- [orchestrator] The standalone copy still needs data.js inlined plus doctype, charset and viewport meta, as noted in 3-build.md.
