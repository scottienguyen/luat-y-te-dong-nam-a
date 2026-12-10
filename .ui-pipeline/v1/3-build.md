# Stage 3b — App build
Status: DONE

## Summary
Built the whole report as one Artifact-contract `index.html` (no doctype/html/head/body; `<title>`, viewport-fit meta, inline `<style>`, inline SVG sprite, `<script src="data.js">`, app script). Everything legal comes from `window.DATA`: header + metadata line from `DATA.meta`, all counts computed at runtime. Sections: 1 tally + 11-country grid + 11×3 matrix (cards below 768px) + 3 legends; 2 country selector (buttons ≥768, native select below, prev/next, `#ho-so-XX` hash) with an identical A/B/C/D template, money-flow, schemes, timeline with lock-date marker, claims with citation chips, "Xem căn cứ pháp lý" details; 3 comparison table with scheme sub-rows (accordion cards below 1024px); 4 recent changes split in-force vs not-yet/unverified, plus all 11 countries' unverified points, C/D sources, inaccessible URLs, next sources; 5 source library with search (diacritic-insensitive), 5 filters, removable chips, live count, expandable rows, copy CSV/JSON always, download CSV/JSON + print only when `window.self === window.top`.
This run continued an interrupted build: verified it in Chrome (1366px, 400px, iframe, quirks mode, missing data.js, headless print to PDF) and fixed what failed.

## Decisions
- No 2-audit.md exists (route 1 → 3b), so there were no `[3]` plans to implement.
- Citation chips always reset library filters before jumping to `#src-<id>` (was: only when the row was hidden), so a jump never lands in a stale filtered view.
- Replaced IntersectionObserver ratio logic for the active nav link with a scroll-position rule (last section whose top passed a line 25% under the nav; bottom of page forces section 5). Ratios favoured short sections, so tall sections 3–5 never became active. Mobile nav also scrolls the active link into view.
- S3 table: dropped `rowspan` on the country cell. Chrome refused to split a rowspanned group across printed pages, leaving half-empty A4 pages. Continuation rows now carry an empty, borderless country cell with the name visually hidden.
- Font sizes below the 13px floor (`.domain`, `.uv .url`, copy textarea at 12px) moved to `--fs-meta`; tally counts to `--fs-h4`; print body color to tokens. Skip link keeps white text on hover (detector flagged teal-on-navy 1.4:1).
- Dark tokens not wired (light-only per brief); no `prefers-color-scheme` block.

## Verification (Chrome, local server that wraps the file in a skeleton like the Artifact host)
- No console errors; no "undefined/null/NaN" text; 11 profiles, 11 matrix rows, 11 S3 groups, 11 S4 panels, 101 library rows; 1213 source chips, 0 broken anchors.
- Filters: country SG → 9/101, + grade A → 5/101 with 2 chips; nonsense query → empty state, "Xóa bộ lọc" restores 101; "bao hiem y te" (no diacritics) → 30 results.
- Chip jump with an active filter → hash `#src-BN-01`, filters cleared, row visible and expanded.
- TL money-flow payer column shows "Không xác định quỹ BHYT theo luật trong phạm vi rà soát" plus basis note.
- 400px: `scrollWidth − clientWidth = 0` with every details/profile/library row open; no element overflows outside a scroll container. 1366px: 0.
- In an iframe: print and download buttons absent, copy buttons present. Copy CSV reports "Đã sao chép CSV (101 nguồn)".
- Raw file (quirks mode) renders identically; missing data.js shows the amber error panel in every section.
- Headless print (A4 landscape): 275 pages, all 11 profiles with details open, library rows with details and printed URLs, no text block beyond the right margin.
- `impeccable detect`: only advisory left is `.9375rem` (15px button/nav label), kept intentionally.

## Files changed
- index.html — verified the existing build; chip jump always clears filters; scroll-based active nav; S3 rows without rowspan; print `.lib .c-dates` stacking; token fixes for font sizes, print colors and skip-link hover.
- .ui-pipeline/3-build.md — this file.

## Open issues for later stages
- [4 polish] Library cards below 1024px are ~380–420px tall each (101 cards ≈ 43k px). Consider the 2-column mini `<dl>` from 1-design §6 S5, or drop the "Loại văn bản" label above the type tag.
- [4 polish] Citation text renders as "[ ID-01 Pasal 409, 411]" because the bracket survives around a padded chip; consider stripping the brackets when a chip starts the citation. The flow caption also repeats the same chips after "Nguồn:".
- [4 polish] Print is long (275 pages) because profile "căn cứ" and library details both print expanded, as the brief requires. Page 1 holds only the masthead (S1 breaks before page). S4 printed list leaves some white space at page ends due to `break-inside: avoid`.
- [4 polish] `.9375rem` (15px) is used for buttons, nav links, selects; not on the DESIGN.md ramp. Either add it to DESIGN.md or map to 16px.
- [5 qa] Matrix/S3/library `thead` sticky is relative to its own `overflow-x:auto` wrapper, so headers do not stick to the page while scrolling vertically. Acceptable, but confirm.
- [5 qa] Re-run `python .ui-pipeline/contrast_proof.py` if any token changes; keyboard pass on selector buttons, library expand buttons and filter chips.
- [orchestrator] Final standalone copy must inline data.js and add `<!doctype html>` + `<meta charset="utf-8">` + viewport meta; the Artifact host adds the skeleton itself.
