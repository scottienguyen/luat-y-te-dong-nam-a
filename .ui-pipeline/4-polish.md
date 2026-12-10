# Stage 4 — Polish (round 2: one view at a time)
Status: DONE

## Summary
I ran baseline-ui and fixing-motion-performance over all 5 views and the shell. I checked each view at 1280px and 400px, plus the tab bar at 1024, 800, 768 and 360px. I took the `[4]` items from 2-audit.md (P1–P4) and 3-build.md, and they are all fixed or explained below. The work was mostly removal: one masthead size, no duplicate brackets, no contradictory tag, one footer line instead of two. Data, legal wording, routes, tokens and print-all are unchanged. The round-1 version of this file is in `.ui-pipeline/v1/4-polish.md`.

The biggest fix: the tab bar no longer moves when you switch views. Before, it sat at y=265 on Tổng quan and y=105 on every other view, so clicking a tab from Tổng quan made the bar jump 160px under the cursor. Now it sits at 105px (1280) and 743px (400 bottom bar) on all 11 test routes.

## Decisions
- **One masthead height on screen (fixes the view-switch jump).** The masthead is now the compact one on every view: the wordmark, the print button, and the h1 at `--fs-h3`. The metadata line ("Nghiên cứu so sánh pháp luật | Mốc cập nhật thực tế: 09/12/2026") moved into the Tổng quan header, under the lead. There it drops "Viện Gút", because the wordmark directly above already says it.
  - The subtitle "Khung pháp lý quốc gia • Khám chữa bệnh • Cơ chế bảo vệ tài chính y tế" now shows only in print. On screen it repeated the 3 matrix column headers on the same view.
  - Print still shows the full masthead: display title, subtitle and metadata. The in-view copy is hidden in print.
  - Side effect: on Tổng quan, the h1, the h2 and the KPI numbers no longer compete as three large headings. The KPI row is now the first focal point, and the whole of it sits above the fold at 1280×800 (it ends at about y=405; before it ended at 560).
  - This deviates from 1-design §5 ("full masthead on Tổng quan"). See Open issues [1].
- **View 1 lead (3-build [4]).** The lead is cut from 3–4 lines to 2. It no longer lists the 3 pillars, because the matrix headers below name them. "A–D" now has a word joiner after the dash so it cannot break as "A– / D".
- **KPIs on phones.** Below 480px, the label now sits next to its number ("101 nguồn pháp lý") instead of being pushed to the far right edge.
- **Tóm lược rows.** The citation and "Chi tiết →" now share one line, so each A–C row has 3 lines instead of 4.
- **D row, the long 400-weight sentence (3-build [4]).** The opening verdict up to the first `:` `.` `;` `(` or `[` (at most 100 characters) is now set in 600 weight. Examples: "Có căn cứ một phần", "Chưa tìm thấy trong phạm vi rà soát". This gives D a headline like A–C, and the reader can compare countries by scanning the verdict. The text is byte-identical, since only the markup splits it. All 11 countries match. The print D block keeps plain text.
- **Timeline marker of future events.** Before, the meta line read "Có hiệu lực [Chưa hiệu lực]": the event type next to a boxed tag, which looks like a contradiction. Now it reads "Có hiệu lực · (clock) chưa hiệu lực tại mốc khóa dữ liệu" in muted text with no box. The hollow dot is unchanged. This affects 13 timeline items, and the timeline now contains 0 tags.
- **Brackets only around inline citations.** Code lists that already sit under a "Căn cứ" label now render without `[ ]`:
  - the comparison "Căn cứ" column and the phone list's "Căn cứ:" line;
  - the scheme fields "Luật điều chỉnh" and "Nguồn của nhận định".
  - Citations inside prose keep the brief's `[XX-NN, Điều …]` form (`chipsOf` is unchanged; `codesOf` is new).
- **Comparison footnote rhythm (3-build [4]).** The "Xem mọi trường…" note now sits 12px under the table (`.tbl-note`), not 32px. It belongs to the table, and the "Tiếp:" rule keeps the group gap.
- **Tab bar at 768–1023px (3-build [4]).** Between 768 and 1023px the gaps are 0 and the side padding is 8px. All 5 labels fit without scrolling at 768 and 800px (overflow 0, measured). The first tab has no left padding at ≥ 768px, so its label lines up with the view heading below, the same way the sub-tabs already did.
- **Fade cue on rows that scroll inside themselves (3-build [4]).** `.tabs ul` (≥ 768px) and every `.subtabs ul` get a 32px edge fade through `mask-image`, on the clipped side only (`is-clip-l`, `is-clip-r`).
  - The classes are set by `clipCue()`. It reads the scroll metrics first and then writes the classes. It runs on the row's passive `scroll` event, on a rAF-throttled `resize`, after each route, and once after `document.fonts.ready`.
  - Nothing is animated. `scroll-padding-inline: 32px` keeps a keyboard-focused tab out of the faded edge. `scrollRowTo` now leaves 32px instead of 16px.
  - At 400 and 360px the profile sub-tabs show the cue. The View 4 sub-tabs fit, so they show none.
- **Select-to-panel gap on Hồ sơ < 1024px.** The country select sat 4px above the profile panel; it is now 16px (`.csel { margin-bottom }`). At ≥ 1024px the rail and the panel still start at the same y (284).
- **P1 copy.** The view names match 1-design §5 in the tabs, the h2s and the announcer. "Thư viện nguồn pháp lý" and "BH &" appear 0 times.
- **P2.** `style="` appears once, on the SVG sprite wrapper. The global `:focus-visible` sets no radius. The textarea fallback's inline styles are set from JS on a temporary off-screen element, which is acceptable.
- **P3 spacing.** I spot-checked the spacing. View header → content is 24px, groups are 32px apart, items inside a group 16px, and lines inside an item 4–8px, all on `--s-*`. The new rules use only `--s-*` tokens.
- **P4 states.** I checked hover, `:focus-visible` (`--ring`, or an inset ring inside the tab rows), active and disabled on these controls: tabs, bottom bar, rail, sub-tabs, segmented toggles, pager, tiles, the export menu and filter chips. I removed `translateY` from `.ctile:active`, because the design keeps the press offset for buttons only, and the tile is a link.
- **Motion (fixing-motion-performance).**
  - `--ease-out` is the `ease-out` keyword again. Stage 3 had reintroduced a custom cubic-bezier.
  - The full inventory:
    - transitions of 150ms on colour, border, background and inset box-shadow on small controls only;
    - a 150ms `transform` rotate on chevrons;
    - a 150ms opacity fade on opening `<details>`, gated by `prefers-reduced-motion`;
    - the library row flash, which is a class swap with no transition and is skipped under reduced motion.
  - There are no loops, no scroll-driven animation, no `will-change`, no blur and no layout properties animated. The view switch stays instant.
- **Kept on purpose:**
  - **The aspect picker in So sánh stays the design's spaced segmented toggle.** A joined control would be calmer, but it needs about 1,130px. That fits at 1280px but wraps at 1024–1199px, and a wrapped joined control reads worse than spaced buttons.
  - **Country tiles.** "Timor-Leste (Đông Timor)" still wraps, which makes the second tile row taller. A 6-per-row grid cannot fit it on one line beside "9 nguồn".

## Verification (headless Chrome 158, local server wrapping the page like the Artifact host)
| Check | Result |
|---|---|
| Routes visited at 1280 and 400px | 11 each: `tong-quan`, `ho-so` → `ho-so-bn`, `ho-so-th-nen-tang`, `ho-so-vn-kcb`, `ho-so-vn-bhyt`, `ho-so-vn-moc-thoi-gian`, `so-sanh`, `thay-doi`, `thay-doi-chua-xac-minh`, `nguon`, `nguon-vn-02` |
| Visible views per route | exactly 1 |
| Horizontal overflow | 0 on every route. Also 0 at 1024, 800, 768 and 360px |
| Tab bar position | 105px on every view at 1280; bottom bar at 743px at 400 |
| Citation jump `#nguon-vn-03` from Hồ sơ › VN › C | row opened, focus on "Chi tiết VN-03", history +1. Back returns to `#ho-so-vn-bhyt` with C active |
| Citation links | 0 broken `#nguon-*` links |
| Leftover "undefined"/"null"/"NaN" text in `main` | none |
| Console | 0 errors or warnings. The only log entry is the test server's `/favicon.ico` 404 |
| Print emulation | 5 views shown; full masthead (subtitle `block`, metadata `flex`); the in-view metadata line hidden |
| `Page.printToPDF`, A4 landscape | 241 pages, the same as stage 3 |
| `python .ui-pipeline/contrast_proof.py` | exit 0 |

Phone page heights changed as follows. Tổng quan went from 2,882 to 2,909px: the shorter lead is offset by the new in-view metadata line. On desktop, Tổng quan went from 2,580 to 2,425px.

Before and after screenshots are in `C:\Users\ADMIN\AppData\Local\Temp\claude\504bd35794aaa0d0\9fa46c21-409f-44b7-b471-9ad21fce67d8\scratchpad\p4\before\` and `…\p4\after\`. The scratchpad is session-temporary. The pre-polish page is backed up as `…\p4\index.pre-p4.html`.

## Files changed
- `index.html`:
  - CSS: masthead (one compact size on screen), `--ease-out`, tab padding and alignment, the edge-fade classes, KPI phone layout, `.ctile:active` removed, `.csel` gap, `.sum-v .foot` and `.d-lead`, `.tl-fut`, `.tbl-note`, and `.metaline--view` hidden in print.
  - JS:
    - new functions: `codesOf()`, `clipCue()`/`clipCueAll()` plus their listeners, and the D lead split;
    - changed rendering: the Tóm lược row footer, the timeline's future marker, the metadata line rendered into the Tổng quan header, and the shorter View 1 lead.
- `.ui-pipeline/4-polish.md`: this file.

## Open issues for later stages
- [1 design] Accept or overrule the following decisions:
  - The masthead is compact on every view, and the subtitle is shown only in print (§5 asked for the full masthead on Tổng quan). This was the only way to remove the 160px tab-bar jump.
  - Bracketless code lists under "Căn cứ" labels.
  - The future-event wording in the timeline replaces the "chưa hiệu lực" tag.
- [5 qa]
  - Check that the masked tab and sub-tab edges never hide a focus ring when tabbing through the profile sub-tabs at 360px. `scroll-padding-inline` should prevent it.
  - Screen-reader read of the D row: the `.d-lead` span adds no semantics. Confirm it reads as one sentence.
  - The new muted pair "`--muted` small text with the clock glyph" in the timeline is the existing `--muted` on `--surface` pair, already proven.
  - Q1–Q3 from 2-audit.md still apply.
- [orchestrator] Regenerate the standalone copy from this `index.html`, as 3-build.md notes.
