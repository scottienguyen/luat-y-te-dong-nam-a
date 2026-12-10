# Stage 5 — QA gate
Status: DONE

## Summary
I ran fixing-accessibility, a contrast and vividness audit, a metadata check and the ui-ux-pro-max checklist over the masthead, the nav and all 5 sections. Tokens, data and legal wording are unchanged, and everything is still rendered from `window.DATA`.
- **Contrast:** `contrast.py --check` exits 0 on the shipped `:root` tokens. `.ui-pipeline/contrast_proof.py` exits 0 with 98 component pairs, 24 of them newly added from colour pairs that only appear in the built page. No token needed changing.
- **axe-core 4.10.2** (WCAG 2.0/2.1/2.2 A+AA plus best-practice): 0 violations at 1366px and at 400px, both at rest and with every `<details>` and all 101 library rows open. It found 2 rule violations before the fixes (see below).
- **Regression:** horizontal scroll is 0 at 1366, 1024, 768, 400 and 360px. Counts are 11/11/11/11/101. There are 1168 citation links with 0 broken anchors, filters behave as before, iframe mode is correct, there are no console errors, and print is still 249 A4 pages with nothing past the right margin.

## Checks

| # | Check | Result | File changed |
|---|---|---|---|
| 1 | `contrast.py --check` on the shipped light tokens (dark core tokens included; dark is not wired, per the brief) | PASS: 0 FAIL, 0 WARN. Text/bg 16.15, muted/bg 7.16, accent/bg 5.40, primary S 0.60, accent S 0.82, hue gap 43° | — |
| 2 | Component pairs actually rendered, checked against the CSS as built | FIXED (proof extended): 24 new pairs PASS. The lowest are inline citation on `--primary-soft` at 4.93, and accent on `--accent-soft` (ghost hover, row flash) at 5.02. Block letters: white on the 4 pillar colours is 6.49–7.81 | .ui-pipeline/contrast_proof.py |
| 3 | Vividness for a leadership audience | PASS: navy-black text, one saturated navy plus a teal accent, amber only for evidence gaps, and no grey-on-grey (muted text ≥ 6.66 on every surface it sits on) | — |
| 4 | Page language | FIXED: `lang="vi"` on the top-level wrapper `.page` (and `documentElement.lang` is still set by the script). English country names now carry `lang="en"`. Original-language titles already carried their own `lang` | index.html |
| 5 | Skip link | FIXED: moved inside the `lang="vi"` wrapper, still the first tab stop. Enter moves focus to `main#noi-dung` | index.html |
| 6 | Landmarks | FIXED: the footer moved out of `<main>` so it is a contentinfo landmark. The timeline's `<aside>` became a `<div>`, because axe `landmark-complementary-is-top-level` flagged it inside the profile region. Each profile is now `role="region"` (`aria-label` on a plain div was not exposed). Kept as they were: header, nav, main, 5 labelled sections, and `role="search"` on the library toolbar | index.html |
| 7 | Heading order | FIXED: 89 visible headings, 0 skipped levels. Matrix phone cards went h3→h4, S4 unverified panels h5→h4, the scheme title in a profile h5→h6 and in S3 phone cards h5→h3 (CSS now uses `.scheme-t`) | index.html |
| 8 | Table semantics | FIXED: in S3 the scheme column is now `<th scope="row">`, so each cell is announced with its country (`rowgroup`) and scheme. Matrix (`col`/`row`) and library (`col`/`row`, caption) PASS. The S3 hover tint selector was updated to cover the new `th` | index.html |
| 9 | Keyboard path | PASS: skip link → print (standalone only) → 5 nav links → 11 country cards → matrix scroller → chips … → selector → profile → S3 → S4 → filters → library. Enter on a country card focuses that profile. Enter on a selector button sets `aria-pressed`. Prev/next and `<summary>` work by keyboard. Space and Enter toggle the library expand button (`aria-expanded` and `aria-controls` are correct) | — |
| 10 | Horizontal table scrollers reachable by keyboard | FIXED: the matrix and S3 wrappers are `tabindex="0" role="region"` with a Vietnamese label, so arrow keys can scroll them | index.html |
| 11 | Source-chip jumps, including in-bracket citation links | PASS: Enter on an inline `[TL-03]` with a grade filter active clears the filters, sets `#src-TL-03`, opens the detail row, and moves focus to its "Chi tiết TL-03" button. The live count reads 101/101 | — |
| 12 | Focus visible | FIXED: the ring is now `outline: 2px solid transparent` plus the existing box-shadow ring. In Windows High Contrast / forced colours, the old `outline: none` hid focus entirely; a `forced-colors` rule now uses `Highlight`. A sweep across 21 kinds of focusable element at 1366px and 400px showed the ring on every one, including inline `.src--in` citations (focus ring contrast 5.11–5.40 on surface-2/bg, 5.19 on warn-soft), and none sat under the sticky nav (`scroll-padding-top` already accounts for it) | index.html |
| 13 | Accessible names | FIXED: filter chips were labelled "Bỏ lọc: Singapore" while showing "Quốc gia: Singapore", which fails WCAG 2.5.3 Label in Name. The name now contains the visible text: "Bỏ lọc Quốc gia: Singapore", "Bỏ lọc Từ khóa: “…”". Already correct: icon buttons (prev/next, expand), grade badges (`role="img"` with the long label), external links ("(mở tab mới)") | index.html |
| 14 | ARIA for filters, counts and live regions | FIXED: added a polite live region that announces "Đang xem hồ sơ Thái Lan (9/11)" when the country changes through buttons, the select or prev/next. Already correct: `#lib-count` `aria-live="polite"`, `#copy-status` `role="status"`. The data-load error now gets `role="alert"` | index.html |
| 15 | Target size | FIXED: standalone source chips were 21.5px tall and touched the "Xem căn cứ pháp lý" summary above them (axe `target-size`, 14 nodes). Every chip is now 24px (`line-height: 22px`). On coarse pointers the filter chips are 44px tall and source chips 28px. Print keeps the old chip height, so the page count stays at 249. In-bracket `.src--in` links are inline text links and fall under the WCAG 2.5.8 inline exception | index.html |
| 16 | Chip legibility in the grey block footer | FIXED: chips in `.pblock-foot` used the same grey as the band behind them, so their shape disappeared. They now sit on `--surface` with a `--border` edge | index.html |
| 17 | Meaning not by colour alone | PASS: status chips have an icon, text and border style; grades have a letter plus solid/double/dashed/dotted borders; "Chưa xác minh" has an amber icon and text; the active nav item has an underline and a filled number | — |
| 18 | Reduced motion | PASS: smooth scroll, `rise` and the details fade all sit behind `prefers-reduced-motion: no-preference`; the JS scroll checks `reduced()` | — |
| 19 | Metadata (private Artifact, so no canonical/OG/robots) | FIXED: added `<link rel="icon" href="data:,">`, an empty icon that stops the favicon 404 request without inventing a logo. The Artifact host sets the tab icon itself. Unchanged and PASS: the title stays "Luật Y tế Đông Nam Á", the meta description is 107 characters of plain Vietnamese, and there is no duplicate tag. With the standalone wrapping (no explicit `<head>`), the icon and description are parsed into `<head>` | index.html |
| 20 | Checklist at 360px and desktop: single column, no horizontal scroll, 16px controls, Vietnamese uppercase title with no diacritic clipping at 360px, empty state with a "Xóa bộ lọc" action, loading and error states | PASS: the title is 3 lines at 360px with stacked marks (Ậ, Ể, Á) intact | — |
| 21 | No console errors | PASS. The only log entry is `favicon.ico` 404 from my test server, which puts every tag into `<body>`, so Chrome ignores the icon link there. With head placement (standalone-style wrapping) there is no request | — |

## Open issues from earlier stages
- **[5] 3-build, sticky `thead` inside `overflow-x:auto` wrappers:** confirmed as acceptable and left unchanged. Headers stick only within their own scroller. Making them stick to the page would mean removing the horizontal scroll container that keeps the 400px layout free of page scroll. The matrix has 11 rows and S3 has short groups; below 1024px the library is cards with inline labels.
- **[5] 3-build, keyboard pass on selector buttons, library expand buttons and filter chips:** PASS (checks 9, 11, 13). After removing a chip, focus moves to the next chip, or to search when none are left.
- **[5] 1-design / 3-build, re-run `contrast_proof.py` after token edits:** no tokens changed. The proof was extended and re-run, and exits 0.
- **[5] 1-design, uppercase title diacritics at 360px and in print:** PASS at 360px (screenshot) and on PDF page 1.
- **[5] 4-polish, inline citation focus ring:** PASS. The ring renders around the inline code, as the screenshot shows.
- **[5] 4-polish, phone library card keyboard order:** PASS. DOM order is code → title → … → expand button; `margin-left:auto` only moves it visually, so tab order still follows the reading order of the row.
- **[5] 4-polish, short print pages:** still 249 pages, 0 text blocks past the right margin. The remaining short pages come from Chrome's table fragmentation, as noted there.

## Decisions
- No token changes: every rendered pair already passed, so the fixes are structural (names, roles, headings, target size) and not colour.
- An empty `data:,` favicon rather than a drawn icon, because the brief forbids an invented logo.
- Chip target size is fixed on screen only; print uses `line-height: 1.5` again so pagination does not change.
- The horizontal scrollers get a tab stop only where they scroll in practice (matrix ≥ 768px, S3 ≥ 1024px). The library already has many focusable elements, and below 1024px it does not scroll horizontally.

## Verification
- Chrome headless through CDP. One server wraps `index.html` in `<body>` like the Artifact host, and a second uses standalone-style wrapping. Both were run at 1366, 1024, 768, 400 and 360px, and in an iframe.
- axe-core 4.10.2 was injected only into the test page; the product does not load it.
- A4 landscape print through `Page.printToPDF` gives 249 pages.

## Files changed
- index.html:
  - Head: favicon `data:,`.
  - Markup: `lang="vi"` wrapper, skip link inside it, footer outside `main`.
  - CSS:
    - Focus ring with transparent outline and a forced-colors rule; `h6` reset; `.table-wrap:focus-visible`.
    - 24px `.src` chips (print 1.5); `.pblock-foot` chip surface; coarse-pointer targets for `.fchip` and `.src`.
    - Selectors renamed: `.mcard h4`, `.uv h4`, `.scheme-t`; S3 hover selector.
  - JS:
    - Headings: `mcard` h4, S4 h4, `scheme-t` h6/h3.
    - Semantics: `lang="en"` on English names, profile `role="region"`, `.prof-aside` as a div, S3 `th scope="row"`.
    - Keyboard and announcements: focusable labelled scrollers, filter-chip label-in-name, `#sel-live` announcements, `role="alert"` on the data error.
- .ui-pipeline/contrast_proof.py — 24 shipped component pairs added; exits 0.
- .ui-pipeline/5-qa.md — this file.

## Open issues for later stages
- [orchestrator] The standalone copy still needs data.js inlined plus doctype, charset and viewport meta. Leave the leading `<title>`/`<meta>`/`<link>` block outside an explicit `<body>` so the parser puts the favicon and description into `<head>`.
- [orchestrator] Publish the Artifact with a plain `icon` word (e.g. "document"); the page itself carries no icon artwork.
