# Stage 3b — App build (round 2: one view at a time)
Status: DONE

## Summary
I rebuilt `index.html` from scratch on the round-2 design (`1-design.md`) and implemented every `[3]` plan in `2-audit.md` in the audit's order: R1–R6 → G1–G5 → V1-a … V5-b → PR1. The page is now 5 hash-routed views with exactly one visible at a time, a sticky top tab bar at ≥ 768px and a 5-cell bottom bar below that. Hồ sơ has a country rail (or select + prev/next) and sub-tabs. So sánh has an aspect picker. Thay đổi has two sub-tabs. Nguồn has a slim toolbar, an export menu and 25 rows per page. Tokens are the 15-role set from §3, with no raw hex outside `:root`. All content still renders from `window.DATA`, and every citation code (1,193 links) routes to `#nguon-<id>`, which opens the library on the right page with filters cleared and a history entry. I verified it in headless Chrome at 1280 and 400px. Every route renders, back/forward retraces, there are no console errors and no horizontal scroll, and print contains all 5 views, 11 full profiles, the 9-column comparison and all 101 library rows with URLs.

## Decisions
- **Orchestrator calls applied.** (1) The per-country "Thay đổi so với danh mục đầu mối" list (`review_log.changes_vs_seed_vi`) is kept as its own fourth group in each country's disclosure under "Điểm chưa xác minh". The derived "Nguồn mức C/D…" list is dropped; it is reachable through the library's grade/status filters (audit V4-b). (2) "Bản dịch tiếng Việt là bản dịch tham khảo" moved to the footer. (3) The country name is an `h3` styled at `--fs-h2`. Parts are `h4`, groups `h5`, and money-flow columns `h6`. Country tiles show name + "n nguồn" only, with no grade counts.
- **Matrix cells never show one verdict for mixed sources.** There is no grade in the matrix. When only some of a cell's sources are "chưa xác minh", the cell names them ("Chưa xác minh hiệu lực: KH-01"). When all are, it says "Chưa xác minh hiệu lực". The v1 "first source" rule is gone.
- **Amber only for real uncertainty (G3).** A claim's "Lưu ý" is a muted line. It turns amber with "?" only when the claim is grade D or its status is "chưa xác minh"/unknown. `unresolved_issues` renders as plain text under a muted "Chưa giải quyết:" label. Non-in-force claim statuses keep a neutral tag (design §4 silent-default rule); in-force shows nothing.
- **View 1 lead has no numbers.** The design's computed lead repeated the 101/183 that the KPI row shows directly below it. The lead now says what the report covers (country count computed) plus the "A–D đánh giá độ chắc chắn của nguồn, không đánh giá quốc gia" sentence. The KPIs carry the numbers.
- **D (bệnh mạn tính) stays reachable on screen.** D lives in Tóm lược, as the design specifies. Its claims and its sources would otherwise be print-only, so the D row ends with a closed disclosure "Nhận định (n) và căn cứ pháp lý (n) của phần D". Print gets a separate print-only D part after C.
- **Unplaced claims.** `KH-C17` (pillar bhyt) is not listed in any profile block's `claim_ids`, and v1 never showed it. Each block now also lists claims of its own pillar that no block lists, so KH-C17 appears under Campuchia › C. This is a generic rule, not a data edit.
- **Rail keeps the part.** On each route the rail hrefs are rewritten to the current part, so Lào › C → Malaysia › C takes one click. The select and prev/next also keep the part. The "Hồ sơ" tab (`#ho-so`) restores the last country *and* part from sessionStorage. Clicking it while already in Hồ sơ just scrolls to the top, which avoids a duplicate history entry.
- **Comparison.** There is one 9-column table. Aspect columns are hidden by `data-aspect` CSS, so print and "Tất cả trường" reuse it. Column widths sit on header cells instead of a colgroup, because hidden `<col>`s would keep their width. "Tất cả trường" is also offered in the < 1024 select. On phones it shows each scheme's 6 fields as a short `dl`, and between 768 and 1023px it shows the scrolling table. This is a deviation from "≥ 1024 only": it gives narrow screens a full-field view without horizontal page scroll. The default 4-column table has a header that sticks under the tab bar. "Tất cả trường" scrolls inside its own region (`tabindex=0`, labelled), with sticky header, country and scheme columns.
- **Library.** The table has 6 columns at ≥ 1024px, and rows become divider-list items below that (the table is restyled, not duplicated). Pagination hides rows with `hidden`, and filters use `.is-out`, so print shows every filtered row. The current page button uses the `--subtle` fill + `--primary` border/700, not a navy fill, so View 5 has no primary-styled button. "Xóa bộ lọc" renders only when chips exist. The more-filters panel opens on load if a restored filter is inside it. The citation jump scrolls instantly (the view switch is instant too). The 1.2s `--subtle` flash is skipped under reduced motion.
- **Chips' accessible name.** The visible text is followed by a visually hidden "— bỏ lọc", so the label-in-name rule holds and there is no `aria-label` override.
- **Grade tag** has no `role="img"`/`aria-label` (prohibited on a generic span). It reads "Mức xác minh B" through a visually hidden prefix, with `title` giving the long definition.
- **Selection colour** is `color-mix(in srgb, var(--primary) 18%, var(--surface))` with a `--subtle` fallback. Plain `--subtle` (audit G1 step 3) is almost invisible on white. Scrollbar and caret colours also come from tokens.
- **Same-hash clicks** re-run the route, so a citation clicked twice re-jumps. Modified clicks (ctrl/cmd/shift/middle) are left to the browser. The skip link focuses the visible view's `h2` without changing the hash.
- **Escapes.** The diacritic-folding regex, the CSV BOM and the `glue()` no-break spaces are now `\u` escapes in the source, so the script parses even when a host serves the file without a UTF-8 charset (found while testing the error state).

## Measured (headless Chrome 1280×800 and 400×800, data.js as is; view height / document height in px)
| View | v1 1280 (audit) | r2 1280 | v1 400 (audit) | r2 400 |
|---|---|---|---|---|
| Whole document | 32,832 | one view at a time, below | 51,457 | below |
| Masthead + nav before content | 448 | 265 on Tổng quan, 105 elsewhere (masthead) | 559 | 130 (masthead; nav is the bottom bar) |
| 1 Tổng quan | 2,863 | 2,017 / 2,580 | 8,005 | 2,457 / 2,882 |
| 2 Hồ sơ (VN) | 5,274 (one profile) | Tóm lược 1,540 · A 1,189 · B 1,813 · C 2,676 · Mốc 1,565 | 8,783 | Tóm lược 2,177 · A 1,707 · B 2,409 · C 3,824 · Mốc 2,333 |
| 3 So sánh | (part of the page; table 1,500 wide) | 2,022 (table 1,198 = wrapper) | — | 3,827 |
| 4 Thay đổi | — | mới 3,245 · chưa xác minh 876 | — | mới 4,962 · chưa xác minh 924 |
| 5 Nguồn | 16,065 | 2,540 | 24,907 | 7,036 |
| Print (A4 landscape) | 249 pages | 241 pages | | |

Other results:
- `.view:not([hidden])` is always 1.
- The 9 Backs after 10 routes retrace exactly; Forward works.
- Loading `''`, `#xyz`, `#noi-dung` → Tổng quan. `#thu-vien` → `#nguon`. `#src-VN-02` and `#nguon-vn-02` → library page 4 with VN-02 open. `#ho-so-VN` and `#ho-so` → `#ho-so-vn`. `#ho-so-th-bhyt` and `#thay-doi-chua-xac-minh` open directly.
- Citation jump from Hồ sơ › VN › C with a grade filter active: Nguồn opens with filters cleared, VN-03 on page 4 is expanded at 30% of the viewport, focus is on "Chi tiết VN-03", the announcer says "Đang xem: Nguồn pháp lý — VN-03", and history grows by 1. Back returns to `#ho-so-vn-bhyt` with the C sub-tab active. VN-11 lands on page 5.
- All 1,193 `#nguon-*` links resolve to a row.
- Aspect, pillar, View 4 country and library page are session state: 0 history entries.
- The matrix at 1280 fits (1,198 = wrapper). The KPI row ends at 560px, above the fold.
- At 400px the bottom bar cells are 80×56, and the footer ends 23px above the bar.
- Min rendered font is 14px in every view. There is no horizontal overflow at either width. The only console entry is the local test server's `/favicon.ico` 404, a test-harness artifact; the page declares `data:,`.
- Iframe mode: no print button, and the export menu shows only "Sao chép CSV/JSON". Standalone shows the print button plus both download items.
- With data.js missing, a `role="alert"` box names data.js and the error, and each view says it needs the data.
- `impeccable detect`: no findings. `python .ui-pipeline/contrast_proof.py`: exit 0. The removed-token grep (audit G1) finds nothing, and `style="` appears only on the SVG sprite wrapper.

## Files changed
- `index.html`: full rewrite. Round-2 tokens; router (`parseRoute`/`route`, legacy redirects, same-hash handling, focus and live announcements); 5 views; nav as top tabs / bottom bar; compact masthead; View 1 KPIs + tiles + matrix + phone pillar list + legend disclosure; View 2 rail/select, sub-tabs, Tóm lược, A/B/C parts with money-flow text columns, scheme disclosures, claims, "Căn cứ pháp lý" disclosures, a one-dot timeline, print-only D; View 3 aspect picker, 4/9-column table, phone list; View 4 sub-tabs, 3 change groups (+ "Đã hết hiệu lực" only if data has it), country filter, 11 neutral disclosures; View 5 toolbar, export menu, legend line, 6-column table / phone list, pagination, empty state; new print CSS.
- `.ui-pipeline/3-build.md`: this file (the round-1 version is archived in `.ui-pipeline/v1/3-build.md`).
- The pre-rebuild page was backed up to the scratchpad (`index.pre-r2.html`). The v1 archive is unchanged at `.ui-pipeline/v1/index.v1.html`.

## Open issues for later stages
- [orchestrator] Regenerate `deliverables/Luat_Y_te_Dong_Nam_A_standalone.html` from the new `index.html` (it is still the round-1 page), keeping the `<meta name="viewport">` the audit flagged. Print from the standalone copy: 241 A4 pages in the headless run.
- [4 polish] P1–P4 from the audit. Copy is already aligned to the §5 view names, P2 inline styles are gone, the global `:focus-visible` no longer sets a radius, and every control has hover/focus/active/disabled. Worth a look:
  - the 768–1023px tab bar (it scrolls inside itself) and the sub-tab row cut-off on phones (no fade cue);
  - the long D status sentence in Tóm lược (rendered at 400 weight);
  - the View 1 lead length;
  - the gap rhythm between the comparison footnote and the "Tiếp:" link.
- [5 qa] Q1–Q3:
  - axe per view at 1280/360, including hidden-view landmarks;
  - heading order h2 → h3 (country / View 4 part) → h4 → h5 → h6;
  - add the new rendered pairs to `contrast_proof.py`: `--warn` KPI number on `--bg`, `--primary` on `--subtle` (rail), `.tag--warn` on `--surface`, and the pager current state (`--primary` on `--subtle`);
  - screen-reader check that the announcer fires once per navigation and not on first load (implemented that way);
  - the iOS safe-area bottom inset on a real device.
- [1 design] Two small deviations for stage 1 to accept or overrule:
  - "Tất cả trường" is offered below 1024px too;
  - the D claims and sources sit in a disclosure inside Tóm lược.
