# Stage 5 — QA gate (round 2: one view at a time)
Status: DONE

## Summary
I checked the tabbed page with these tools:
- `contrast.py --check` and `contrast_proof.py` on the shipped `:root` tokens.
- axe-core 4.10.2 (WCAG 2.0/2.1/2.2 A+AA plus best-practice) on 11 routes × closed/open disclosures × 1280 and 400px.
- A CDP behaviour harness in headless Chrome 158, with the page wrapped like the Artifact host. It covers the announcer, the skip link, back/forward, citation jumps, Tab sweeps at 1280/360 (forward) and 1280/800 (reverse, through tables), the faded tab edges, the pager, the filters and the D-row accessibility tree.

axe was already clean before my changes, and it stays clean after them (44/44 runs). The behaviour harness found 8 real defects. All are fixed with small, targeted edits; no data, legal wording or visible copy changed. The round-1 QA file is archived at `.ui-pipeline/v1/5-qa.md`. The pre-QA page is backed up at `<scratchpad>/q5/index.pre-q5.html`.

## Checks
| # | Check | Result | File changed |
|---|---|---|---|
| 1 | `contrast.py --check` on shipped tokens (light + dark set) | PASS: exit 0, 0 FAIL / 0 WARN. The 15 `:root` hex values equal `contrast_proof.py` | — |
| 2 | `contrast_proof.py` (Q3) | FIXED. 4 rendered pairs were missing and are now added: `warn-border` on `bg` 3.71 and on `subtle` 3.51 (UI); `primary-hover` on `subtle` 12.74 (btn hover); `text` on `::selection` mix 12.56. Exit 0, 78 pairs, 0 FAIL. Q3's own pairs (warn KPI on bg, primary on subtle rail/pager, tag--warn) were already covered | `.ui-pipeline/contrast_proof.py` |
| 3 | axe per view, 1280 + 400, closed and all-open (Q1) | PASS: 0 violations and 0 incomplete in 44/44 runs. A sanity run with planted faults was caught (image-alt, button-name, color-contrast) | — |
| 4 | Nav semantics | PASS. The pattern is the same everywhere: `nav` + links + `aria-current`. Top tabs/bottom bar use `page`; rail and sub-tabs use `true`. Hidden views and profiles are `hidden`, so their landmarks are not exposed | — |
| 5 | Heading order (Q2) | PASS. No skips in any view: Hồ sơ C = h1 h2 h3 h4 h5 h5 h6×4 h5 h5 h4; Tổng quan = 1 2 3 3 4 4 4; Thay đổi = 1 2 3 4… | — |
| 6 | Focus on route change, not under sticky bars | PASS. View change → h2. Country change → country h3. Sub-tab → part heading. Citation → row button. 11/11 navigations land visible and unobscured | — |
| 7 | Route announcer | PASS. Exactly 1 message per navigation (tab, rail, sub-tab, citation, back, forward, same-hash re-click) and none on first load | — |
| 8 | Skip link with hash routing | PASS at 1280 and 360. First Tab reaches "Bỏ qua đến nội dung"; Enter focuses the view h2 and `#so-sanh` is kept | — |
| 9 | Back/forward | PASS. Back from a citation returns to `#ho-so-la-bhyt` with C active; back/forward retrace | — |
| 10 | Citation jumps from Hồ sơ C, Tóm lược, So sánh "Căn cứ", Thay đổi, Tổng quan matrix (1280 + 400) | PASS for focus: lands on "Chi tiết XX-NN", row expanded, at y≈250, not under the sticky header. FIXED for noise: the jump also read the library count, sometimes twice (see 13) | `index.html` |
| 11 | Focus not obscured by the bottom bar (360/400) | FIXED. In all 8 phone views, focused items at the bottom edge sat 1–4px (ring included) under the bar. `scroll-padding-bottom` now adds `--s-3` | `index.html` |
| 12 | Focus not obscured by sticky table headers | FIXED (defensive). Chrome centres focused rows, so its reverse sweeps were clean. Browsers that align to `scroll-padding` would put a row under the stuck `thead`. `syncStickyPad()` now writes `--thead-h` (Nguồn 38px ≥1024, So sánh 46px ≥768, 0 elsewhere and in "Tất cả trường"), and `scroll-padding-top` adds it | `index.html` |
| 13 | Pagination and filters announced | FIXED. `#lib-count` is no longer live. A new `#lib-live` (role=status) speaks only on user actions: search, select, chip, clear, page. "Hiển thị 26–50 / 101 nguồn", "1–5 / 5 (lọc từ 101)" and "Không có nguồn khớp" are each spoken once. View 4's country filter was silent; new `#chg-live` says "Quốc gia: Lào — 3 thay đổi" | `index.html` |
| 14 | Pager keyboard path | FIXED. After "Sau", focus stayed on the pager, which was then 2,200px (1280) / 4,800px (400) below the viewport. Focus now moves to the table (`tabindex=-1`, no ring), which sits at the top of the new rows | `index.html` |
| 15 | Faded tab edges vs focus (4-polish [5]) | FIXED. At 360px, "B. Khám chữa bệnh" took focus while 47px clipped under the right fade, because Chrome does not scroll a half-visible tab. A `focusin` handler on every tab row now calls `scrollRowTo`, which clears the 32px fade zone. B now has 32px clear | `index.html` |
| 16 | Hồ sơ select and prev/next (< 1024) | FIXED. Prev/next threw focus to the country h3, so a second Enter did nothing, and a select change did the same (WCAG 3.2.2). These in-place controls now keep focus (`keepFocusFor`) and still announce. Measured: Enter, Enter → Campuchia → Indonesia | `index.html` |
| 17 | Phone pillar toggle (Tổng quan < 768) | FIXED. `#m-list` was `aria-live`, so every toggle re-read all 11 countries. Live removed; `aria-pressed` carries the state | `index.html` |
| 18 | Copy status live region | FIXED. `.copy-status:empty {display:none}` removed. A live region that is `display:none` is not announced when it fills. It stays 0px tall when empty | `index.html` |
| 19 | D-row screen-reader reading (4-polish [5]) | PASS. The AX tree shows one `paragraph` with 4 inline StaticText runs ("Có căn cứ", ": chuyển…", "chưa xác minh", "."). The `.d-lead` span is ignored, there is no block break, and it reads as one sentence | — |
| 20 | Tables have proper headers | PASS. Matrix: `th` col + row. So sánh: col headers, `scope=rowgroup` country, `scope=row` scheme, plus a hidden country name in continuation rows. Library: col headers, row `th` = ID, hidden "Chi tiết" header. Every table has a caption | — |
| 21 | Accessible names, forms | PASS. Every input/select is labelled, and field text is 16px. The icon-only buttons have names: expand "Chi tiết ID", prev/next "Quốc gia trước/sau: …", pager "Trang n". Filter chips: label-in-name + "— bỏ lọc". Export menu: Escape closes it and returns focus | — |
| 22 | Meaning not by colour alone | PASS. Unverified = "?" icon + text. Status tags have icon + text. Future timeline events have a hollow dot + text. The current tab/rail/sub-tab has weight + bar + colour | — |
| 23 | Forced colours | FIXED. Current-item bars are box-shadows, which forced colours drop, so current tabs, sub-tabs, rail items and pager now get an underline. Pressed segmented buttons use `SelectedItem` | `index.html` |
| 24 | Touch targets ≥ 44px | FIXED. Under `pointer: coarse`, the rail links (41.6px) and the Tóm lược D summary (40px) are now 44px. Bottom bar 72×56 at 360 (the audit's "44×64" exceeds the 56px `--tabbar-h` token; 56 meets ≥44). Tabs 56, sub-tabs 44, pager/expand 44 | `index.html` |
| 25 | Metadata | PASS. Exactly 1 `<title>` "Luật Y tế Đông Nam Á", 1 `meta description`, `lang="vi"` on `.page` and on `<html>` via JS, favicon `data:,`. This is an internal report, so per the brief there are no OG/canonical tags | — |
| 26 | Checklist at 360 + 1280 | PASS. No horizontal scroll. Min font 14px (tables/meta), body 16px. The 2-line title at 360px renders diacritics unclipped (scrollHeight 49 vs box 48.6). Reduced motion is respected. 1 font family. Loading/empty/error states are present (`Đang dựng…`, library empty state + "Xóa bộ lọc", data.js `role=alert`). There is no primary button by design (report, not a form) | — |
| 27 | Print not regressed | PASS. 5 views, 11 profiles, 101 library rows; `printToPDF` A4 landscape = 241 pages (same as stage 4). The new live regions are hidden or visually hidden | — |

## Decisions
- **Pager focus goes to the results table, not the pager.** Repeating "Sau" now costs a Tab trip back down. The alternative left keyboard and magnifier users focused on an off-screen control, and the new page's range is announced.
- **Prev/next and the country select keep focus.** Rail links, tiles and tabs still move focus to the new heading, because they are navigation links. In-place controls should not throw focus away (3.2.2 On Input).
- **One live region per purpose.** The route announcer is for navigation, `#lib-live` for library filter/page changes, `#chg-live` for the View 4 country filter and `#copy-status` for export. Counts that change as a side effect of navigation (a citation jump resetting the filters) are not spoken.
- **Sticky-header padding is measured, not hard-coded.** The So sánh header height depends on width and aspect.
- The added announcement strings ("Quốc gia: … — n thay đổi", plus the existing count text) are accessibility plumbing in the UI vocabulary, not content edits.

## Files changed
- `index.html`:
  - CSS: `scroll-padding-top` includes `--thead-h`; `scroll-padding-bottom` gets +12px; forced-colours current/pressed markers; coarse-pointer 44px for `.rail a` and the D summary; `.copy-status:empty` removed.
  - JS: `say()` helper (`announce` uses it); `#lib-live` + `libSay()` wired to search/select/chip/clear/pager, and `#lib-count` is no longer live; `#chg-live` in View 4; `aria-live` removed from `#m-list`; pager moves focus to the table; `keepFocusFor` for the Hồ sơ select and prev/next; `scrollRowTo` clears the 32px fade; `focusin` on tab rows; `syncStickyPad()` runs on route, resize and aspect change.
- `.ui-pipeline/contrast_proof.py`: 4 rendered pairs plus a `_mix` helper for the selection colour (78 pairs, exit 0).
- `.ui-pipeline/5-qa.md`: this file.
- Evidence is in `<scratchpad>/q5/`: `axe-before.json`, `axe-after.log` (1280), `axe-after-400.json`, `behave-before.json`, `behave-after.json`, `proof-after.txt`, `print.pdf` and screenshots. The scratchpad is session-temporary.

## Open issues for later stages
- [orchestrator] Regenerate `deliverables/Luat_Y_te_Dong_Nam_A_standalone.html` from this `index.html` (still pending from stages 3/4), keeping `<meta name="viewport">`.
- [orchestrator] Not testable here: a real screen reader (NVDA/VoiceOver) pass on the announcer queue order, Firefox/Safari focus scrolling against `--thead-h`, and the iOS safe-area bottom inset on a device.
