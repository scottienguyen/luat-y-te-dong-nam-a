# Stage 2 — Audit (round 2: v1 page vs. round-2 design)
Status: DONE

## Summary
I audited `index.html` (1442 lines; CSS 9–615, markup 618–713, app script 716–1441) against `.ui-pipeline/1-design.md` (round 2) and `DESIGN.md`. I read every line of the page and rendered it in headless Chrome 158 through CDP at 1280×800 and 400×800, using data.js as it is now. Then I measured page heights, badge counts and the citation-jump behaviour. Every §11 row maps to concrete selectors and render functions (table A). 17 v1 behaviours break or must change under one-view routing (table B). 28 findings follow, each with evidence, an owning stage and a self-contained plan. They are ordered for the builder: shell → global atoms → View 1 … View 5 → print. A ranked impact list is at the top. No product file was changed.

## Design language
- **Audited surface:** `index.html` (one page, 5 sections, plus masthead, nav and footer) loading `data.js`. This is the only deployable surface. `deliverables/…standalone.html` is the generated standalone copy, and `.ui-pipeline/v1/index.v1.html` is the archive; both are out of scope.
- **Design sources:** `.ui-pipeline/1-design.md` (round 2, Status DONE, supersedes v1), `DESIGN.md` (updated by stage 1 to round 2), and `.ui-pipeline/brief.md` "Round 2" (with the user's added requirement: one section per view, no long scroll).
- **Documented decisions:** 5 hash-routed views, only one visible, with the routes in §5. Top tab bar at ≥ 768px and a 5-cell bottom bar below that. Compact masthead outside Tổng quan. 15 colour roles, 5 type sizes with a 14px floor, 2 radii, no shadow. One `.tag` style. Grades appear only in the library, in "Căn cứ pháp lý" and in legends. Status is silent when a source is in force. Citations are underlined teal body-font text routing to `#nguon-<id>`. Divider lists instead of boxes, with at most one bordered level. Sub-navigation instead of scrolling: country rail/select plus profile sub-tabs, a comparison aspect picker, View 4 sub-tabs, and library pagination at 25. Print shows all views in order 1→5.
- **Governing owners and consumers:** the `:root` token block (9–45) feeds every component. The atoms `grade()`/`status()`/`srcChip()`/`cite()`/`unv()` (788–821) feed every render function. `renderS1`…`renderS5` (846–1305) own the views. `wireGlobal`/`handleHash`/`gotoSource` (1295–1415) own navigation. The `@media print` block is at 506–615.
- **Explicit exceptions:** none documented. Stage 1 keeps one v1 exception on purpose: the comparison table uses no rowspan (1-design §6 View 3; v1 comment at 1074–1075).

## Rendered baseline (headless Chrome, current index.html + data.js)
Screenshots and the measuring script are in the scratchpad, which is session-temporary: `C:\Users\ADMIN\AppData\Local\Temp\claude\504bd35794aaa0d0\9fa46c21-409f-44b7-b471-9ad21fce67d8\scratchpad\shots\` (`w1280-01-top.png`, `w1280-tong-quan.png`, `w1280-ho-so.png`, `w1280-thay-doi.png`, `w1280-thu-vien.png`, `w400-*.png`) and `…\scratchpad\cdp.mjs`.

| Metric | 1280px | 400px |
|---|---|---|
| Total page height | 32,832px | 51,457px |
| Masthead + nav before §1 starts | 448px | 559px |
| §1 Tổng quan | 2,863px | 8,005px (phone matrix cards alone 4,908px) |
| §2 one profile (the others hidden) | 5,274px | 8,783px |
| §5 library (101 rows at once) | 16,065px | 24,907px |
| Visible grade badges / status pills / source chips / code tiles | 304 / 188 / 349 / 80 | 304 / 188 / 349 / 80 |
| Overview matrix scroll width vs. wrapper | 1214px, wrapper 1214px (column min-widths force it) | — |
| Comparison table width | 1500px (`min-width`) | (cards) |
| Citation jump (`a[data-src]` click) | hash → `#src-BN-01` by `replaceState`; `history.length` unchanged, so Back cannot return | same |
| Print emulation document height | 110,320px (round-1 QA: 249 A4 pages) | — |

Data facts the plans rely on (from `data.js`): 101 sources and 183 claims. Status counts: 71 đang hiệu lực, 4 một phần, 5 chưa hiệu lực, 21 chưa xác minh. Grades: A16, B63, C21, D1. 99 of the 183 claims carry an `uncertainty_note_vi`, and only 19 of those are grade D or "chưa xác minh". There are 35 recent changes (23 in force, 1 partial, 5 not yet in force, 6 unverified), 22 schemes, and 7 timeline events not in force at the lock date. Every `source_id` matches `^[A-Z]{2}-\d{2,3}$` and starts with its country code. Every country has 4–7 `unverified_vi` items. `issued_date` is null on 24 sources and `effective_date` on 49.

---

## Impact ranking (what hurts a leadership reader most, top first)
| Rank | Finding | Why it ranks here | Stage |
|---|---|---|---|
| 1 | R1 Router + view shell | The user's explicit requirement. Today the page is one 33–51k px scroll | [3] |
| 2 | V1-a Overview reduced to KPIs + tiles + matrix | The ~1-minute region read happens here. Today 13 numbers, 11 cards with grade counts, and a 4,908px phone matrix | [3] |
| 3 | V2-a Profile sub-tabs + rail | A profile is 5.3k/8.8k px of stacked blocks plus a sticky aside | [3] |
| 4 | G2 One tag, silent status, grades only where evidence is read | 304 grades + 188 pills + 349 chips at rest, and per-country grade counts read like a quality score | [3] |
| 5 | R3 Citation jump opens Nguồn view with history | Under routing, every one of the 1168 citation links breaks unless it is rebuilt | [3] |
| 6 | V5-a Library: 6 columns, slim toolbar, 25 per page | 16–25k px, 9 columns, 5 selects + 5 buttons | [3] |
| 7 | V4-a View 4 sub-tabs + 3 groups | A heading pill contradicts its group, and all 11 panels are amber | [3] |
| 8 | V3-a Comparison aspect picker | A 1500px horizontally scrolling table | [3] |
| 9 | G1 Tokens + 14px floor | 46 uses of 13px text and ~60 roles | [3] |
| 10 | G3 Amber dilution in claims | 80 of the 99 amber "Lưu ý" boxes sit on verified claims | [3] |
| 11+ | R2, R4–R6, G4–G5, V1-b, V2-b, V5-b, PR1, P1–P4, Q1–Q3 | Shell correctness, print, polish, QA | [3]/[4]/[5] |

---

## A. §11 rows mapped to index.html

| §11 # | v1 element | Where it lives in index.html | Round-2 action (plan) |
|---|---|---|---|
| 1 | One long page, 5 stacked sections | Markup `section.report-section#tong-quan/#ho-so/#so-sanh/#thay-doi/#thu-vien` 674–707. CSS `.report-section` 116–117. `boot()` renders all 5 at 1432 | R1 |
| 2 | Sticky nav with number tiles; number tiles beside h2 | Nav markup 661–669 (`span.n`). CSS `.secnav*` 104–113 (`box-shadow: var(--shadow-1)` 104, `.n` 112–113). `span.sec-num` in 676/683/690/697/704, CSS `.sec-num` 120, `.sec-head` grid 118 | R2 |
| 3 | Lead in masthead; full masthead everywhere | `p#mast-scope` 657, filled by `renderHeader()` 839–840. CSS `.mast-scope` 88–89, `.masthead` 81–87, `.subtitle` 85 | G5 |
| 4 | Tally panel (3 groups, 13 numbers, P1–P3, grade tiles, 5 status pills) | `renderS1()` 852–860. CSS `.tally*` 180–192. Print 556–558 | V1-a |
| 5 | Country cards (code tile, EN name, counts, grade counts, "Xem hồ sơ") | `renderS1()` 863–873 (`button.ccard[data-goto-country]`). CSS `.cgrid/.ccard` 195–211. Click handler 1369–1376. Print 559–560 | V1-a |
| 6 | Matrix cells with mono chips, grade, status; pillar colour rules + tags | `cell()` 877–885, table 886–890, phone `.matrix-cards` 891–896. CSS `.matrix*` 214–224, `.mcard` 225–231, print 530, 535 | V1-a, V1-b |
| 7 | 3 legend panels under the matrix | `renderS1()` 899–904. CSS `.legends/.legend` 234–240. Print 561 | V1-a, V5-a |
| 8 | 4 pillar hues + soft fills, coloured letters and tags | Tokens `--pillar-*` 25–28. `.pillar-tag`/`.p-*` 152–157. `pillarTag()` 800, `PILLAR_TAG` 724. `.pblock-head` fill 279, `.letter` 280, `.matrix thead th.pcol` 215, print 535. `pillarTag` is used at 887, 894, 947, 1168, 1216 | G2, V2-a |
| 9 | Grade badges: 4 fills + border styles, everywhere | Tokens `--grade-*` 16–19. CSS `.grade*` 132–136. `grade()` 788–793 is called at 858, 870, 884, 901, 917, 933, 943, 979, 1081, 1091, 1111, 1126, 1222 | G2 |
| 10 | 5 coloured status pills on every source | Tokens `--st-*` 20–24. CSS `.status*` 137–143. `status()` 794–799 is called at 859, 881, 902, 917, 934, 943, 998, 1111, 1115–1116, 1221 | G2 |
| 11 | Block footer band of chips + status + grade | `blockFoot()` 938–945, used through `pblock()` 948. CSS `.pblock-foot/.foot-src/.foot-lbl` 145, 296–299, print 567 | V2-a |
| 12 | Amber "Lưu ý" boxes under claims | `claimsList()` 935 (`p.note-warn`). CSS `.note-warn` 166–167. Also used for `unresolved_issues` in 924 and 1183 | G3 |
| 13 | Full profile stacked + sticky timeline aside | `profileHtml()` 1004–1029 (A/B/C/D `pblock`s + `.prof-aside`). CSS `.prof-grid/.prof-aside` 272–277, `.pblock*` 278–284, `.tl-panel` 345–348. Print 517–520, 563–566 | V2-a |
| 14 | 11 wrapping country buttons + prev/next | `renderS2()` 1031–1046 (`.cbtn[aria-pressed]`, `#country-select`, `[data-step]`). CSS `.selector/.sel-*/.cbtn` 244–254. `selectCountry()` 1048–1060 | V2-a |
| 15 | Boxed money-flow nodes | `flow()` 954–975. CSS `.flow*` 320–338 (`.flow-node` box 327–329). Print 574–577 | V2-b |
| 16 | Scheme cards fully expanded | `schemesHtml()` 976–988. CSS `.scheme*` 339–342 | V2-b |
| 17 | S3 9-column scrolling table / mobile accordion cards | `renderS3()` 1063–1097 (`.table-hint` 1065, `.cmp` 1066–1085, `.cmp-cards` 1087–1095). CSS `.cmp*` 363–375. Print 524–525, 531, 552 | V3-a |
| 18 | S4 two columns side by side, all panels amber | `renderS4()` 1100–1137 (`.s4`, `.s4-side`, `details.uv`). CSS `.s4` 383–390 (sticky side 389), `.chg*` 391–399, `.uv*` 400–413. Print 515, 580, 592–600 | V4-a |
| 19 | Timeline with 6 glyph shapes | `EVENT_ICON` 738, `timelineHtml()` 989–1003 (icon 996–997). SVG symbols `i-ev-*` 636–640. CSS `.tl-*` 349–360 | V2-b |
| 20 | Library toolbar (search + 5 selects + 3–5 buttons), 9 columns, 101 rows | `renderS5()` 1194–1252 (toolbar 1196–1205, table 1207–1225). CSS `.toolbar/.filters/.tb-*/.fchip` 416–435, `.lib*` 436–501. Print 536–548, 583–586, 607–612 | V5-a, V5-b |
| 21 | Code tiles beside every country name | CSS `.code-tile` 163 (+ 203, 397). Emitted at 867, 889, 893, 1008, 1076, 1089, 1109, 1122. The `.cbtn .mono` code is at 1032, and the select option "(VN)" at 1033 | G2 |
| 22 | Mono for every citation chip | CSS `.src` 144–147 (mono, grey fill). `srcChip()` 802–806 non-inline branch, `chipsOf()` 807 at 884, 974, 985, 1081, 1092, 1111. Timeline 999 | G2 |
| 23 | ~60 colour roles, 8 sizes, 4 radii, shadow | `:root` 9–45. `--shadow-1` 38 used at 104. `--radius-md/-lg/-pill` 37 | G1 |
| 24 | Separate `--zebra`/`--row-hover` | Tokens 11. Used at 199, 218–219, 370, 440, 462 | G1 |

---

## B. v1 behaviours that break or must change under one-view routing

| # | v1 behaviour | Location | What breaks | Fixed in |
|---|---|---|---|---|
| B1 | Section ids equal the route hashes (`id="tong-quan"`, `"ho-so"`, `"so-sanh"`, `"thay-doi"`, `"thu-vien"`) and profile ids are `ho-so-VN` | 674–702, 1007 | The browser does its own fragment scroll on every hash change and fights the router (1-design §5: "No element id equals a route") | R1 |
| B2 | Scroll-spy active nav (`markNav`, scroll and resize listeners, `aria-current="true"`) | 1380–1405 | With one view visible, "last section above the line" is meaningless and would mark the wrong tab or none | R2 |
| B3 | `html { scroll-padding-top: calc(var(--nav-h)…) }` and the `--nav-h` measurement | 50, 1402–1404 | Only valid while a sticky top nav exists. Below 768px the nav moves to a fixed bottom bar, so content needs bottom clearance instead | R5 |
| B4 | Global `scroll-behavior: smooth` | 51 | `scrollTo(0,0)` on a view switch would animate across up to 50k px. 1-design §10 m1/m2: view switches are instant | R5 |
| B5 | Citation clicks are intercepted (`e.preventDefault()` + `gotoSource`) and the hash is written with `replaceState` | 1366–1368, 1300, 1356 | No history entry, so Back cannot return to the citing view (measured). The target row sits in a hidden view, so `scrollIntoView` and focus do nothing | R3 |
| B6 | `gotoSource` assumes all 101 rows are in the DOM and visible | 1295–1305 | Under pagination the row may be on another page, and the jump must compute the page | R3, V5-a |
| B7 | `handleHash` only knows `src-XX-NN` and uppercase `ho-so-XX`; empty hash does nothing | 1357–1364 | Lowercase design routes (`#ho-so-vn`, `#nguon-vn-02`), `#so-sanh`, `#thay-doi-chua-xac-minh`, `#ho-so` and the legacy redirects are all unhandled | R1 |
| B8 | `selectCountry` writes `#ho-so-XX` by `replaceState` and is driven by buttons, the select and prev/next | 1037–1045, 1055 | Country changes leave no history entries (1-design §5: one entry per click) | R1, V2-a |
| B9 | Country cards are `<button data-goto-country>` that call `selectCountry` + focus + scroll | 866, 1369–1376 | They must be `<a href="#ho-so-<cc>">` so routing and history work natively | V1-a |
| B10 | Skip link `href="#noi-dung"` to `main` | 645, 671 | Under the router `#noi-dung` is an unknown hash, which routes to Tổng quan and moves the reader away from the view they are on | R4 |
| B11 | `#sel-live` live region inside §2 only, announcing country changes | 1034, 1056–1057 | The design needs one polite route announcer for every view and sub-tab change | R4 |
| B12 | Focus target is the profile `div[tabindex=-1][role=region]` | 1007, 1373–1374 | The design focuses the active view's heading on user navigation | R4 |
| B13 | Sticky asides sized from `--nav-h` (`.prof-aside`, `.s4-side`) | 276, 389 | Both layouts are removed (timeline becomes a sub-tab, S4 becomes sub-tabs). The rail's sticky top uses `--tabbar-h` | V2-a, V4-a |
| B14 | `.profile` show/hide by `.is-active` class plus `rise` translate animation | 264–267 | The design uses the `hidden` attribute and no view-switch animation | R1, V2-a |
| B15 | Print relies on all sections being in the flow; `#tong-quan` print rules by id; `.selector + .profile` | 514, 517–518, 588–589 | Hidden views and renamed ids drop whole sections from print unless print CSS overrides `[hidden]` (line 70 uses `!important`) | PR1 |
| B16 | `beforeprint` only opens `<details>` | 1410–1414 | Sub-tab parts, hidden profiles, comparison aspect columns and library pagination also need print overrides | PR1 |
| B17 | Library row flash for 1.8s with no reduced-motion check | 1303–1304, 441 | The design specifies 1.2s, `--subtle`, and no flash under reduced motion | R3 |

---

## Findings and plans (in build order)

Notation: **Evidence** cites `index.html` line numbers unless another file is named. **Plan** is written for an executor who has not read this audit. All tokens referenced are the round-2 names in `1-design.md` §3.

### R1 — Replace the one-page layout with a hash router and 5 view containers [3]
- **Problem:** all 5 sections render stacked (674–707, `boot` 1432), so the page is 32,832px tall at 1280px and 51,457px at 400px. That contradicts the brief's Round 2 addition and DESIGN.md Layout ("five views, one visible at a time"; Don't: "put all sections on one long scrolling page").
- **Evidence:** markup 671–709. `handleHash` 1357–1364 parses only `src-…` and uppercase `ho-so-XX`. `setHash` 1356 uses `replaceState`. Section ids equal route names (B1). The measured heights are in the baseline table above.
- **Plan:**
  1. Markup: rename the five sections to `<section class="view" id="v-tong-quan" aria-labelledby="h-tong-quan">`, and likewise `v-ho-so`, `v-so-sanh`, `v-thay-doi`, `v-nguon`. Rename `h-thu-vien` to `h-nguon` and change its text to "Nguồn pháp lý". Give each view `hidden` by default except `v-tong-quan`. Add `tabindex="-1"` to each view's `h2`. Remove `span.sec-num` from every `.sec-head` and make `.sec-head` a plain block (h2, then the lead `p`).
  2. Rename the profile container id from `ho-so-XX` (1007) to `p-XX`, so no element id equals a route. Keep library rows as `id="src-XX-NN"`; this id is not a route.
  3. Add one router in the app script, replacing `handleHash` 1357–1364 and `setHash` 1356. Contract (ES5 style, to match the file):
     ```js
     // returns {view, country?, part?, sub?, src?} or {redirect:'<hash>'}
     function parseRoute(raw) {
       var h = String(raw || '').replace(/^#/, ''), m;
       try { h = decodeURIComponent(h); } catch (e) {}
       if (h === 'thu-vien') return { redirect: 'nguon' };
       if ((m = /^src-([A-Za-z]{2}-\d{2,3})$/.exec(h))) return { redirect: 'nguon-' + m[1].toLowerCase() };
       if (/^ho-so-/.test(h) && /[A-Z]/.test(h)) return { redirect: h.toLowerCase() };
       if (h === 'ho-so') return { redirect: 'ho-so-' + lastCountry().toLowerCase() };
       if ((m = /^ho-so-([a-z]{2})(?:-(nen-tang|kcb|bhyt|moc-thoi-gian))?$/.exec(h)) && byCode(m[1].toUpperCase()))
         return { view: 'ho-so', country: m[1].toUpperCase(), part: m[2] || 'tom-luoc' };
       if (h === 'so-sanh') return { view: 'so-sanh' };
       if (h === 'thay-doi') return { view: 'thay-doi', sub: 'moi' };
       if (h === 'thay-doi-chua-xac-minh') return { view: 'thay-doi', sub: 'chua-xac-minh' };
       if (h === 'nguon') return { view: 'nguon' };
       if ((m = /^nguon-([a-z]{2}-\d{2,3})$/.exec(h)) && SRC[m[1].toUpperCase()]) return { view: 'nguon', src: m[1].toUpperCase() };
       return { view: 'tong-quan' };   // '', 'tong-quan', unknown
     }
     ```
     `lastCountry()` reads `sessionStorage['ho-so-last']` in try/catch, validates it with `byCode`, and otherwise returns `COUNTRIES[0].country_code` (Brunei after the existing `vi` sort at 775). For `{redirect}`, call `history.replaceState(null, '', '#' + target)` in try/catch, falling back to `location.replace('#' + target)`, then route again. `replaceState` does not fire `hashchange`.
  4. `route(opts)` where `opts.user` is true for `hashchange` and same-hash clicks and false on first load. Steps, in this order:
     1. Unhide the target view and set `hidden` on the other four.
     2. Apply the in-view state: `showCountry(country, part)`, `showChangesSub(sub)` or `gotoSource(src)`.
     3. Set the nav state (R2).
     4. Scroll (R5).
     5. If `opts.user`, focus (R4).
     6. Announce (R4).

     Store the last country in sessionStorage on every profile route.
  5. Listeners: `window.addEventListener('hashchange', function(){ route({user:true}); })` and one call `route({user:false})` at the end of `boot()` (replacing `handleHash()` at 1434). Add one delegated click listener on `document` for `a[href^="#"]`. If `a.getAttribute('href') === location.hash` (a same-hash click, which fires no `hashchange`), `preventDefault()` and call `route({user:true})`. Otherwise do nothing, so the browser pushes history. Delete the `a[data-src]` and `[data-goto-country]` interceptors (1367–1376).
  6. Keep `document.title` unchanged. Keep all rendering eager (as v1 does at 1432). Toggle visibility with `hidden` only, with no opacity and no animation. Eager rendering also keeps print CSS-only (PR1).
- **Acceptance:**
  - Loading with `#nguon-vn-02`, `#ho-so-th-bhyt`, `#thay-doi-chua-xac-minh`, an empty hash, `#xyz`, `#thu-vien`, `#src-VN-02` or `#ho-so-VN` shows exactly one view with the right state, and the legacy forms are rewritten.
  - Five clicks across tabs followed by five Backs retrace them.
  - `document.querySelectorAll('.view:not([hidden])').length === 1` at all times.
  - No element id equals any route string.

### R2 — Navigation: plain-label top tabs (≥ 768) and a bottom tab bar (< 768); delete scroll-spy [3]
- **Problem:** the nav uses number tiles and a shadow, and it is driven by scroll position. That is wrong under routing (B2), and it contradicts 1-design §4 Tabs, §5 nav, and DESIGN.md Elevation ("no shadows, including on the sticky and fixed tab bars").
- **Evidence:** markup 661–669 (`span.n`, `href="#thu-vien"`, label "So sánh BH & tài chính"). CSS 104–113 (`box-shadow: var(--shadow-1)`, 2px bar, `.n` tiles). JS `markNav` 1380–1405, `navH` 1402–1404.
- **Plan:**
  1. Replace the nav markup with one `<nav class="tabs" aria-label="Các phần của báo cáo"><ul>` of 5 `<li><a href="#tong-quan" data-view="tong-quan">`. Each link holds an inline 20px SVG icon (`aria-hidden="true"`, visible only < 768px) plus a `<span class="tab-l">` label.
     - Labels ≥ 768: "Tổng quan", "Hồ sơ quốc gia", "So sánh bảo hiểm & tài chính", "Thay đổi & chưa xác minh", "Nguồn pháp lý".
     - Labels < 768: "Tổng quan", "Hồ sơ", "So sánh", "Thay đổi", "Nguồn". Render both spans (`.tab-l--long` / `.tab-l--short`) and swap them by media query, so one link set serves both bars.
     - The Hồ sơ link's `href` is `#ho-so`.
  2. Add 5 symbols to the SVG sprite at 618–642 (stroke 1.75, `currentColor`): `i-nav-grid`, `i-nav-file`, `i-nav-columns`, `i-nav-clock`, `i-nav-book`.
  3. CSS ≥ 768px:
     - The bar is `position: sticky; top: env(safe-area-inset-top, 0px)` on `--surface` with `border-bottom: 1px solid var(--border)` and no shadow. It keeps the existing full-bleed negative-margin technique from 104.
     - Items are `min-height: var(--tabbar-h)`, `--fs-body` weight 600 `--muted`. Hover gives `--text` plus `box-shadow: inset 0 -3px 0 var(--border)`.
     - `[aria-current="page"]` gives `--primary` 700 plus `inset 0 -3px 0 var(--primary)`.
     - The `ul` keeps `overflow-x: auto; scroll-snap-type: x proximity` for 768–1023px.
  4. CSS < 768px:
     - The same nav is `position: fixed; inset: auto 0 0 0; z-index: 30`, with `border-top: 1px solid var(--border)`, `padding-bottom: env(safe-area-inset-bottom, 0px)`, height `var(--tabbar-h)` plus that padding.
     - `ul` is `display: grid; grid-template-columns: repeat(5, minmax(0, 1fr))`. Each cell stacks the icon above a `--fs-small` 600 label, with min 44px height.
     - The active cell gets `--primary` 700 and `inset 0 3px 0 var(--primary)` (top bar).
     - `main` and the footer wrapper get `padding-bottom: calc(var(--tabbar-h) + env(safe-area-inset-bottom, 0px) + 16px)`.
  5. JS: delete `markNav`, its scroll and resize listeners, `lastActive` and `navH` (1379–1405). In `route()`, set `aria-current="page"` on the matching `a[data-view]`, remove it from the others, and, if the `ul` overflows, `scrollIntoView({block:'nearest', inline:'nearest'})` the active link without smooth scrolling.
- **Acceptance:**
  - At 1280 and 800px one top bar shows with no shadow; at 400 and 360px only the bottom bar shows.
  - The active item has the bar, weight 700 and `aria-current="page"`.
  - The last row of every view clears the bottom bar at 360px.
  - No scroll listener remains (`getEventListeners(window).scroll` is empty in DevTools).

### R3 — Citation jump opens the Nguồn view at the row, with history [3]
- **Problem:** citation links point at `#src-ID` (804), and clicks are intercepted (1367–1368). The jump uses `replaceState` (1300), so Back cannot return; the measured `history.length` was unchanged after the click. Under routing the target row sits in a hidden view and may be on another library page (B5, B6, B17). This contradicts 1-design §5 "Citation jump".
- **Evidence:** `srcChip()` 802–806, `cite()` 810–818, `gotoSource()` 1295–1305, `scrollToEl` 1355, flash CSS 441, 484.
- **Plan:**
  1. In `srcChip(id, inline)`, emit `<a class="cite-link" href="#nguon-' + id.toLowerCase() + '" title="…">ID</a>` for known ids. Every citation uses the inline style (G2). Remove the `data-src` attribute and its interceptor.
  2. Rewrite `gotoSource(id)` so it is called only from `route()` after `v-nguon` is unhidden:
     1. `resetFilters()`.
     2. Compute the row's index in `filtered()`, which after the reset is `libSorted()`. Set `page = Math.floor(index / 25) + 1` and call `renderPage(page)` (V5-a).
     3. `toggleRow(id, true)`.
     4. Scroll the row so its top sits about 30% from the viewport top: `window.scrollTo({ top: tr.getBoundingClientRect().top + scrollY - innerHeight * 0.3, behavior: reduced() ? 'auto' : 'smooth' })`.
     5. `focus({preventScroll:true})` its expand button.
     6. If not `reduced()`, add `.is-flash` (background `var(--subtle)`) and remove it after 1200ms.

     Do not write the hash inside `gotoSource`.
  3. In-text links outside citations follow the same pattern: "Mở trong thư viện nguồn →" (V2-a) and matrix codes (V1-a).
- **Acceptance:**
  - From Hồ sơ › Việt Nam › C, clicking `[VN-03, …]` shows Nguồn with filters cleared, the VN-03 row expanded on its page, and focus on "Chi tiết VN-03".
  - Back returns to `#ho-so-vn-bhyt` with the C sub-tab active.
  - Clicking the same citation twice re-runs the jump.
  - With a grade filter active, a jump to a row that the filter would exclude still lands on it.

### R4 — Focus management, skip link and route announcements [3] (verify [5])
- **Problem:** focus goes to a profile region (1373–1374, 1007). The only route-like announcer is §2's `#sel-live` (1034, 1056–1057). The skip link `#noi-dung` (645) would be parsed as an unknown route and send the reader to Tổng quan (B10–B12). 1-design §5 step 4–5 and §10 a1 require focus on the view heading, one polite announcer, and a skip link that focuses the active view's heading.
- **Evidence:** lines 645, 671, 1007, 1034, 1056–1057, 1373–1374.
- **Plan:**
  1. Add `<p id="route-live" class="vh" aria-live="polite"></p>` once, directly inside `.page`, outside the views. Delete `#sel-live`.
  2. In `route()` set its text to "Đang xem: <view name>[ — <country name>, <part name>]". Part names: Tóm lược, A. Nền tảng, B. Khám chữa bệnh, C. Bảo hiểm & tài chính, Mốc thời gian. For the source route use "Đang xem: Nguồn pháp lý — <ID>". For View 4 sub-tabs use "Đang xem: Thay đổi & chưa xác minh — <sub-tab name>".
  3. Focus target when `opts.user`:
     - On a view change, the view's `h2[tabindex=-1]`.
     - On a country change inside Hồ sơ, the country heading (`tabindex=-1`).
     - On a sub-tab change, the active sub-tab panel's first heading.
     - For a citation route, the expand button (R3).

     Use `focus({preventScroll:true})`. Add CSS `[tabindex="-1"]:focus { outline: none; box-shadow: none; }` so programmatic focus shows no ring.
  4. Skip link: keep `href="#noi-dung"`, but add a click handler that calls `preventDefault()` and focuses the visible view's `h2`. Remove `tabindex="-1"` from `main` (671).
- **Acceptance:**
  - A screen reader hears "Đang xem: Hồ sơ quốc gia — Lào, Tóm lược" after choosing Lào.
  - Tab after a route change starts inside the new view.
  - Pressing the skip link on `#so-sanh` keeps `#so-sanh` and lands on "So sánh bảo hiểm & tài chính".
- **[5] verify:** axe with all hidden views, and a focus order sweep at 1280 and 360px.

### R5 — Scroll behaviour for views and sub-views [3]
- **Problem:** global smooth scrolling (51) and `scroll-padding-top` from a measured `--nav-h` (50, 1402–1404) assume one scrolling page (B3, B4). 1-design §5 step 3 says a view change scrolls to the top instantly, and a sub-navigation change scrolls the view top into view only if it is above the viewport.
- **Evidence:** lines 50–51, 1355, 1402–1404.
- **Plan:**
  1. Delete line 51 (`html { scroll-behavior: smooth }`).
  2. Replace 50 with `html { scroll-padding-top: calc(var(--tabbar-h) + env(safe-area-inset-top, 0px) + 12px); }` inside `@media (min-width: 768px)`. Below 768px use `scroll-padding-bottom: calc(var(--tabbar-h) + env(safe-area-inset-bottom, 0px))`.
  3. In `route()`:
     - If the view changed, `window.scrollTo(0, 0)`.
     - Else, if `view.getBoundingClientRect().top < 0`, scroll so the view's top sits under the sticky bar (`scrollTo({top: view.offsetTop - tabbarH, behavior: 'auto'})`).
     - The source route uses R3's scroll instead.
  4. Delete `--nav-h` and every use (50, 108, 276, 389). Use `--tabbar-h` (56px).
- **Acceptance:** switching from the bottom of Nguồn to So sánh lands at the page top with no animation. Switching Lào → Malaysia while scrolled down brings the profile header under the bar.

### R6 — Library and view state that is not a route [3]
- **Problem:** filters persist (1249, 1287), but the design also makes the matrix pillar toggle, the comparison aspect, the View 4 country filter and library pagination session state, not history (1-design §5 Router). None of these exist yet. The danger is putting them in the hash.
- **Evidence:** the `sessionStorage` use at 1249 and 1287 is the exemplar.
- **Plan:** keep one helper, `store(key, val)` / `load(key)`, each wrapped in try/catch. Keys:
  - `lib-filters` (existing)
  - `lib-page`
  - `ov-pillar` (`nen_tang|kcb|bhyt`)
  - `cmp-aspect` (one of the 6 field keys or `all`)
  - `chg-country` (code or '')
  - `ho-so-last`

  Restore each on boot. Never call `pushState` or `replaceState` for these.
- **Acceptance:** changing the aspect, then a tab, then Back restores the view without a history step for the aspect. Reloading the tab keeps the choices.

### G1 — Replace the token block; enforce the 14px floor and 2 radii [3]
- **Problem:** `:root` (9–45) carries the v1 set: `--surface-2`, `--zebra`, `--row-hover`, `--primary-soft`, `--accent-soft`, `--on-accent`, `--focus`, `--warn-strong`, `--grade-*` (12), `--st-*` (15), `--pillar-*` (8), `--shadow-1`, 4 radii, `--fs-h4/-table/-meta/-stat`, and `--s-8`. It lacks `--subtle`, `--radius`, `--fs-small` and `--tabbar-h`. `--fs-meta` is 13px (0.8125rem), below the 14px floor in 1-design §3 / DESIGN.md Typography, and it is used 46 times (e.g. 83, 124, 151, 173, 184, 324, 355, 426). `--content-max` is 1280px instead of 1200px, `--prose-max` is 72ch instead of 70ch, `--fs-h3` is 19px instead of 18px, and `--fs-display` is 26–34px instead of 24–32px.
- **Evidence:** lines 9–45. Usage counts from grep: `--surface-2` 11, `--accent-soft` 9, `--radius-md` 25, `--radius-lg` 8, `--fs-meta` 46, `--fs-table` 13, `--fs-h4` 8.
- **Plan:**
  1. Replace 9–45 with the paste-ready `:root` block in 1-design §3. Omit the `[data-theme="dark"]` block, which is not wired. Keep the gutter helpers `--gx-l`/`--gx-r`/`--safe-top` (40–42, 46–47); they are layout, not roles.
  2. Remap mechanically:
     - Fills and tints: `--surface-2`/`--zebra`/`--row-hover`/`--primary-soft`/`--accent-soft` → `--subtle`.
     - Colours: `--focus` → `--accent`, `--warn-strong` → `--warn`, `--on-accent` → delete.
     - Type: `--fs-meta`/`--fs-table` → `--fs-small`, `--fs-h4` → `--fs-body` with weight 600, `--fs-stat` → `--fs-display`, `--lh-table` → `--lh-small`.
     - Shape and spacing: `--radius-md`/`--radius-lg` → `--radius`, `--radius-pill` → `--radius-sm` (pills are removed), `--s-8` → `--s-7`.
     - `--shadow-1`: delete.
     - `--grade-*`, `--st-*`, `--pillar-*`: delete with their components (G2).
  3. Change `::selection` (54) to `background: var(--subtle)`.
  4. Font link (7): drop the italic axis, so it reads `family=Source+Sans+3:wght@400;600;700&display=swap`.
- **Acceptance:**
  - `grep -E -- '--(surface-2|zebra|row-hover|primary-soft|accent-soft|on-accent|focus|warn-strong|grade-|st-|pillar-|shadow-1|radius-(md|lg|pill)|fs-(h4|table|meta|stat)|s-8)\b' index.html` returns nothing.
  - No computed `font-size` below 14px on screen.
  - `python .ui-pipeline/contrast_proof.py` still exits 0.

### G2 — One `.tag`; silent in-force status; grades only in evidence places; citations as underlined text [3]
- **Problem:** the badge vocabulary is grade tiles with 4 fills and border styles (132–136), coloured status pills on every source (137–143), mono grey source chips (144–147), pillar tags (152–157), type tags (158) and code tiles (163). At 1280px, 304 grade badges, 188 status pills, 349 source chips and 80 code tiles are visible at rest. The country cards show per-country grade counts (870). That reads as a quality score per country, contradicting the page's own legend (901: "không đánh giá hệ thống y tế hay quốc gia") and DESIGN.md Components (Grade: "never how good a country is").
- **Evidence:** CSS 132–167. `grade()` 788–793, `status()` 794–799, `pillarTag()` 800, `typeTag()` 801, `srcChip()` 802–806. Call sites are listed in table A rows 9, 10, 21, 22. Screenshot `w1280-tong-quan.png` shows the card grade counts and the matrix chips; `w1280-ho-so.png` shows the block footer pills.
- **Plan:**
  1. CSS: delete `.grade*`, `.status*`, `.src*`, `.pillar-tag`, `.p-*`, `.type-tag`, `.code-tile`, `.chips` and `.note-warn`. Add:
     ```css
     .tag { display:inline-flex; align-items:center; gap:4px; height:22px; padding:0 6px; border:1px solid var(--border-strong); border-radius:var(--radius-sm); background:transparent; color:var(--text); font:600 var(--fs-small)/1 var(--font-sans); white-space:nowrap; vertical-align:middle; }
     .tag .ic { width:14px; height:14px; }
     .tag--warn { color:var(--warn); background:var(--warn-soft); border-color:var(--warn-border); }
     .cite-link { font-size:var(--fs-small); color:var(--accent); text-decoration:underline; text-decoration-thickness:1px; text-underline-offset:2px; }
     .cite-link:hover { color:var(--accent-hover); }
     ```
  2. `grade(g)` returns `<span class="tag' + (g==='D' ? ' tag--warn' : '') + '" title="…" aria-label="Mức xác minh X: …">X</span>`. It takes no `role="img"`, because the text is the letter.
  3. `status(s, opts)`:
     - Returns `''` for "đang hiệu lực" unless `opts.explicit` is set (library column, legend).
     - "hiệu lực một phần", "chưa hiệu lực" and "hết hiệu lực" return a neutral `.tag` with the existing glyphs (`i-st-partial`, `i-st-notyet`, `i-st-expired`).
     - "chưa xác minh" or an unknown value returns `.tag--warn` with `i-q`.
     - Keep `cap(label)`.
  4. `srcChip()` per R3. Every citation is a `.cite-link`. In `cite()` (810–818) drop the in/out-of-bracket split, because every code now renders inline. `chipsOf(ids)` returns `'[' + ids.map(srcChip).join(', ') + ']'` with a non-breaking space where needed, so bare code lists read as citations.
  5. Remove grade and status calls everywhere except the library table and details, the "Căn cứ pháp lý" disclosure, and the View 1 legend disclosure and View 5 legend line. Concretely, delete them at:
     - 870 (cards)
     - 881 and 884 (matrix)
     - 933–934 (claims; keep only `.tag--warn` when the claim status is "chưa xác minh")
     - 943 (`blockFoot`, deleted entirely)
     - 979 (scheme summary)
     - 998 (timeline; keep the "chưa hiệu lực" tag on hollow dots per V2-b)
     - 1081 and 1091 (comparison)
     - 1111 (changes)
     - 1115–1116 (S4 headings)
     - 1126 (S4 weak list)
  6. Delete `pillarTag`, `PILLAR_TAG` and `typeTag` usage outside the library details. In the library details, "Trụ cột" shows `PILLAR_NAME[p]` as plain text, and "Loại văn bản" shows plain text.
  7. Remove every `.code-tile` emission (867, 889, 893, 1008, 1076, 1089, 1109, 1122), the `.cbtn .mono` code (1032), and the "(XX)" suffix in the country select (1033).
- **Acceptance:**
  - No grade letter appears in the overview, the comparison, the change list or the timeline.
  - A law in force shows no status label outside the library.
  - `document.querySelectorAll('.code-tile, .grade, .status, .src, .pillar-tag').length === 0`.
  - Every citation is underlined teal body text.

### G3 — Amber only for unverified: claim notes and unresolved issues [3]
- **Problem:** every claim with an `uncertainty_note_vi` renders an amber bordered box (935, `.note-warn` 166). That is 99 boxes across the profiles, and 80 of them sit on claims that are neither grade D nor "chưa xác minh". The library details render all 90 `unresolved_issues` the same way (1183, also 924). This contradicts DESIGN.md Colors ("Amber … only for unverified data") and 1-design §11 row 12.
- **Evidence:** lines 924, 935, 1183, 166–167. Data counts are in the baseline section.
- **Plan:**
  - In `claimsList()`, render the note as `<p class="claim-note">Lưu ý: …</p>`, styled `--fs-small`, `--muted`, no box. Add the `.claim-note--warn` modifier (`--warn` colour plus the `i-q` glyph before the text) only when `cl.verification_grade === 'D' || cl.legal_status === 'chưa xác minh'`.
  - In the library details and "Căn cứ" items, render `unresolved_issues` as a plain `<dd>` / `<p>` in `--text` with the label "Chưa giải quyết:" in `--muted` 600. Use no amber, because the source itself may be verified.
- **Acceptance:** in a printed or screen profile, amber appears only beside grade-D or unverified claims and on "Chưa xác minh" fields.

### G4 — Divider lists instead of nested boxes; one bordered level per view [3]
- **Problem:** v1 nests boxes inside boxes: panel → `.pblock` → `.scheme` and `.flow-node`, `.tally` → groups, `.toolbar` box, and phone library cards inside `.lib-wrap` (125, 278, 327, 340, 416, 481). That contradicts 1-design §1 "at most one bordered container level" and DESIGN.md Layout.
- **Evidence:** CSS 125–126, 278–284, 327–329, 340, 345, 376, 416, 481.
- **Plan:**
  - Define one `.panel` (surface, 1px `--border`, `--radius`, padding `--s-5`, or `--s-4` below 768px) and one `.dlist` (`list-style: none`; `> li { padding: var(--s-3) 0; border-top: 1px solid var(--border); }`, with the first item having no border).
  - Use `.panel` once per view as the white surface that holds the view's table or profile body.
  - Every repeated item (claims, timeline events, changes, money-flow nodes, unverified points, phone library rows, phone comparison rows) uses `.dlist`.
  - Disclosures (`details.disc`) carry top and bottom hairlines and no fill (1-design §4 Disclosure).
- **Acceptance:** no element with a border sits inside another bordered element other than a table, a disclosure, or the 1px input border.

### G5 — Masthead: lead moves to View 1; compact masthead outside Tổng quan and on phones [3]
- **Problem:** the masthead carries the 3-line counts lead (`#mast-scope` 657, 840) and is full height on every screen: 394px at 1280px and 505px at 400px before the nav. 1-design §5 Masthead and §11 row 3 require the lead inside View 1 and a compact masthead elsewhere.
- **Evidence:** markup 647–658, `renderHeader()` 833–843, CSS 81–89. Screenshot `w1280-01-top.png`.
- **Plan:**
  1. Delete `#mast-scope` and `.mast-scope`.
  2. Move the computed sentence into View 1's lead `p` (V1-a).
  3. The current lead ends with "Bản dịch tiếng Việt là bản dịch tham khảo." The design's new lead drops it, so append it to the footer's second paragraph (842) to keep the disclaimer.
  4. Add `body[data-view]` (set in `route()`). CSS rule:
     ```css
     body:not([data-view="tong-quan"]) .masthead .subtitle,
     body:not([data-view="tong-quan"]) .masthead .metaline { display: none; }
     body:not([data-view="tong-quan"]) .masthead h1 { font-size: var(--fs-h3); }
     ```
     Apply the same three declarations unconditionally below 768px.
  5. Keep `.brandbar` (wordmark plus the standalone-only print button). The h1 keeps `line-height` ≥ 1.25, has no `overflow:hidden`, and keeps `glue()` (820, 834).
  6. Masthead spacing: `padding-block: var(--s-5) var(--s-5)` full and `var(--s-3)` compact.
  7. In print, show the full masthead regardless (`@media print { .masthead .subtitle, .masthead .metaline { display: block !important } .masthead h1 { font-size: var(--fs-display) } }`).
- **Acceptance:**
  - On `#so-sanh` at 1280px the masthead is at most about 100px tall.
  - At 360px the compact title shows Ệ/Ở/Ữ marks unclipped.
  - The print page 1 masthead is full.

### V1-a — Tổng quan: 3 KPIs, name tiles, a clean matrix, one closed legend disclosure [3]
- **Problem:** View 1 holds the tally panel (3 boxed groups, 13 numbers, P1–P3 rows, grade tiles, 5 status pills; 852–860), 11 heavy cards (863–873), a matrix with grade and status per cell, and three open legend panels (899–904). It is 2,863px tall at 1280px and 8,005px at 400px. The matrix grade comes from the first source only (884; caption 886 "Mức xác minh lấy theo nguồn đầu tiên của ô"), although 7 of the 33 cells cite sources with different grades, so the single letter misrepresents the cell. This contradicts 1-design §6 View 1 and §11 rows 4–7.
- **Evidence:** `renderS1()` 846–906. CSS 180–240. Screenshots `w1280-tong-quan.png`, `w400-tong-quan.png`.
- **Plan:** rewrite `renderS1()` to emit the following, in order, inside `#v-tong-quan`:
  1. **Lead.** Replace the static `p.sec-lead` (677) with a computed one: "`ALL_SRC.length` nguồn pháp lý và `nClaims` nhận định có trích dẫn cho `COUNTRIES.length` quốc gia, chia theo 3 trụ cột. Mức xác minh A–D đánh giá độ chắc chắn của nguồn, không đánh giá quốc gia." Write it into `#v-tong-quan .sec-lead` from `renderS1`.
  2. **KPI row** `<dl class="kpis">`, 3 cells: `ALL_SRC.length` "nguồn pháp lý"; `nClaims` "nhận định có trích dẫn"; and `st['chưa xác minh']`, using the existing `countBy` at 848 that maps unknown statuses to "chưa xác minh". The third cell's label is "nguồn chưa xác minh trạng thái"; its number and label are `--warn` with `i-q`.
     - CSS: `grid-template-columns: repeat(3, minmax(0, 1fr))`, cells separated by `border-left: 1px solid var(--border)` (first cell none). The number is `--fs-display` 700 `--primary` tabular. The label is `--fs-small` `--muted`.
     - Below 480px each cell is a row: `display: flex; justify-content: space-between; align-items: baseline`, with `border-top` instead of `border-left`.
     - No panel, no fill.
  3. **Countries.** `h3.sub-h` "11 quốc gia — chọn để xem hồ sơ". Then `<ul class="ctiles">` (`repeat(auto-fill, minmax(168px, 1fr))`, gap `--s-2`). Each `<li><a class="ctile" href="#ho-so-<cc lower>">` holds the name (600 `--text`, no underline) and `<span>` "n nguồn" (`--fs-small` `--muted`). Tiles have a 1px `--border`, `--radius`, `min-height: 48px`, padding `--s-3`, and `--subtle` background on hover. Delete `.ccard`, the EN names, the claim counts and the grade counts. Keep the caption from 873 with "Thứ tự A–Z theo tên tiếng Việt, không phản ánh thứ hạng."
  4. **Matrix ≥ 768px.** One `.panel` holding `<table class="matrix">` with `<colgroup>`: 18% plus 3 × 27.33%, `table-layout: fixed`.
     - Caption: "Văn bản chính của mỗi quốc gia theo 3 trụ cột: tên/số hiệu, năm và mã nguồn. Ô không tô màu để xếp hạng." The "first source grade" clause is removed with the grade.
     - Headers are plain `PILLAR_NAME[p]` text on `--subtle`, with no `.pcol` rule and no pillar tag.
     - The row header is `<th scope="row"><a href="#ho-so-<cc>">Name</a></th>` (600; link colour `--text` with underline on hover only, since it is a navigational name). Remove the sticky first column (217, 220), because the table no longer scrolls.
     - Cell: `<span class="m-l">label_vi</span>` (body 400), then `<span class="m-meta">` (`--fs-small` `--muted`) holding `year` or `unv('Năm chưa xác minh')`, then " · ", then the citation links from `m.source_ids`. Append `unv()` when `SRC[first].legal_status === 'chưa xác minh'`.
     - Remove the `min-width: 220px` rule at 214. Delete zebra (218). Hover row uses `--subtle`.
  5. **Matrix < 768px.** A segmented toggle `<div class="seg" role="group" aria-label="Trụ cột">` with 3 `button[aria-pressed]`: "Nền tảng", "Khám chữa bệnh", "Bảo hiểm & TC". The default comes from `load('ov-pillar')`, otherwise `nen_tang`. Below it, `<ul class="dlist m-list">` with 11 rows: country link (600), then the label, then the meta line, the same as the cell. Toggling re-renders only the list text and stores the state (R6). Hide `.seg` and `.m-list` ≥ 768px and the table < 768px. In print, show the table and hide `.seg` and `.m-list`. Delete `.matrix-cards`/`.mcard` (891–896, 225–231).
  6. **Legend disclosure** `<details class="disc">`, closed, with summary "Chú giải & thống kê nguồn". The body holds 3 columns (`repeat(auto-fit, minmax(min(100%, 240px), 1fr))`), each a `.dlist` with right-aligned tabular counts:
     - **Mức xác minh:** `grade(k)` + `GRADE_SHORT[k]` + count, ending with the muted line "Mức xác minh đánh giá độ chắc chắn của nguồn, không đánh giá quốc gia."
     - **Trạng thái pháp lý:** 5 rows of `status(k, {explicit:true})` + count.
     - **Loại văn bản:** existing types with counts (899, 903).

     P1–P3 counts (857) move here as a fourth small list "Loại nguồn" only if the builder wants to keep them. They are not required by 1-design §6, so prefer dropping them.
  7. Closing link `<p class="next"><a href="#ho-so">Tiếp: Hồ sơ quốc gia →</a></p>` (`--fs-body` 600, teal, underlined).
- **Acceptance:**
  - At 1280×800 the h2, lead and KPI row sit above the fold under the full masthead.
  - The matrix scroll width is ≤ its wrapper at 1200px.
  - At 400px View 1 is under about 2,500px (it was 8,005px).
  - No grade or status appears in View 1 outside the closed disclosure.

### V1-b — Matrix row header and tile links use the router [3]
- **Problem:** cards are `<button>`s handled by JS (866, 1369–1376). Matrix country names are plain text (889). The drill-down path in 1-design §5 needs links.
- **Evidence:** lines 866, 889, 1369–1376.
- **Plan:** covered by V1-a steps 3–4. Additionally, delete the `[data-goto-country]` branch in the global click handler.
- **Acceptance:** middle-clicking or copying a tile link gives a working `#ho-so-xx` URL. Back from a profile returns to Tổng quan.

### V2-a — Hồ sơ: country rail/select, profile header, sub-tabs, Tóm lược, "Căn cứ" disclosure [3]
- **Problem:** v1 shows a wrapping row of 11 `aria-pressed` buttons with code suffixes (1031–1034), then the full A/B/C/D stack with coloured block headers, grey chip footers and a sticky timeline aside (1004–1029). One profile is 5,274px tall at 1280px and 8,783px at 400px. This contradicts 1-design §6 View 2 and §11 rows 8, 11, 13, 14.
- **Evidence:** `renderS2()` 1030–1047, `selectCountry()` 1048–1060, `profileHtml()` 1004–1029, `pblock()` 946–950, `blockFoot()` 938–945, `srcBasis()` 910–928. CSS 244–317. Screenshot `w1280-ho-so.png`.
- **Plan:**
  1. **Layout.** `#v-ho-so` holds the view `.sec-head` (h2 "Hồ sơ quốc gia" plus the lead "Cùng một khuôn mẫu cho 11 quốc gia. Chọn quốc gia, rồi chọn phần cần đọc."), then `<div class="hs">`.
     - ≥ 1024px: `grid-template-columns: 220px minmax(0, 1fr); gap: var(--s-6)`.
     - Rail: `<nav class="rail" aria-label="Quốc gia"><ul>` with 11 `<a href="#ho-so-<cc>">Name</a>`, `position: sticky; top: calc(var(--tabbar-h) + 16px)`.
     - Active rail item: `aria-current="true"`, `--subtle` background, `--primary` 700, `box-shadow: inset 3px 0 0 var(--primary)`.
     - < 1024px: hide the rail and show `<div class="csel">` holding a label "Quốc gia", a native `<select>` (16px text, 44px, full width; options are names only), and 2 icon buttons `btn--icon` with `aria-label` "Quốc gia trước: <name>" / "Quốc gia sau: <name>", updated on each route.
     - The select's `change` handler and the prev/next buttons set `location.hash = '#ho-so-' + cc + (part !== 'tom-luoc' ? '-' + part : '')`, which pushes history and keeps the part. Delete `.cbtn` and `.sel-buttons` (244–254, 1032, 1037).
  2. **Profiles.** Render all 11 at boot as `<article class="profile" id="p-XX" hidden>` inside one `.panel`.
     - Header: `<h3 class="prof-name" tabindex="-1">` with the name, sized `--fs-h2` 700 (h3 element, because the view h2 already exists; see Q2). Then `<span lang="en" class="muted">` with the EN name.
     - One meta line, `--fs-small` `--muted`: "n nguồn · n nhận định · truy cập DD/MM/YYYY". Drop the scheme and timeline counts.
  3. **Sub-tabs** per profile: `<nav class="subtabs" aria-label="Phần hồ sơ"><ul>` with links `#ho-so-xx`, `#ho-so-xx-nen-tang`, `#ho-so-xx-kcb`, `#ho-so-xx-bhyt`, `#ho-so-xx-moc-thoi-gian`. Labels: "Tóm lược", "A. Nền tảng", "B. Khám chữa bệnh", "C. Bảo hiểm & tài chính", "Mốc thời gian". Use the same bar style as R2 desktop tabs; the row is `overflow-x: auto` on phones. Then five `<section class="part" data-part="…" hidden>`. `showCountry(cc, part)` unhides one profile and one part and sets `aria-current="true"` on the rail/select and the sub-tab.
  4. **Tóm lược** part: `<ul class="dlist sum">` with 4 rows, grid `180px minmax(0, 1fr)` (stacked < 768px).
     - Label: a navy letter (`--primary` 700) plus the name (`--fs-small` 600).
     - Content: `headline_vi` (600) plus one `--muted` line. A: `scope_vi`. B: `regulators_vi`. C: `model_vi`. D: `benh_man_tinh.status_vi` in full, or `unv('Chưa tìm thấy trong phạm vi rà soát')` when null, which keeps the v1 text at 1025.
     - Then the citation links of that block's `source_ids` as `[…]`.
     - A–C rows end with `<a href="#ho-so-xx-<part>">Chi tiết →</a>`.
     - Then `h4` "Mốc gần nhất": the 3 latest timeline events by `sortKey` descending (date, text, citation; events with `in_force_at_lock === false` keep the "chưa hiệu lực" tag), and `<a href="#ho-so-xx-moc-thoi-gian">Xem đủ mốc thời gian →</a>`.
  5. **A / B / C parts:**
     1. `h4` "Thông tin chính" plus the existing `kv()` rows (1013, 1017, 1021). Keep "Số hiệu" for A (1013).
     2. C only: `flow(c)` then `schemesHtml(c)` (V2-b).
     3. `h4` "Nhận định có trích dẫn (n)" plus `claimsList()` as a `.dlist` (G3).
     4. `<details class="disc basis">` with summary "Căn cứ pháp lý · n nguồn", closed. Rebuild `srcBasis()` items as `.dlist` rows:
        - Line 1: code, then the official title (600, original `lang`).
        - `title_vi` (`--muted`).
        - Meta line: "Mức X — GRADE_SHORT · [status tag if not in force] · truy cập DD/MM/YYYY".
        - Article reference, excerpt blockquote (3px `--border-strong` left rule), summary, "Bản dịch tham khảo"/translation note, unresolved issues (G3).
        - Official link (↗, domain `--muted`), then `<a href="#nguon-<id>">Mở trong thư viện nguồn →</a>`.

     Delete `blockFoot()`, `.pblock-foot` and `.pblock-head` (fill, letter tile, pillar tag), and remove the "accessed" footer, which is now in the meta line. Remove the `.pblock` box: the panel is the single box.
  6. D is not a sub-tab. For print, add `<section class="part part--d print-only">` after C with the D `kv` + claims + basis (PR1).
  7. Delete the `.profile.is-active` class logic and the `rise` animation (264–267). Delete `.prof-aside`/`.tl-panel` (276, 345–348); the timeline moves to its part (V2-b).
  8. Closing link `<a href="#so-sanh">Tiếp: So sánh bảo hiểm & tài chính →</a>`.
- **Acceptance:**
  - At 1280px `#ho-so-vn` shows the rail, the Việt Nam header, sub-tabs and Tóm lược, with the whole view under about 1,400px.
  - At 400px Tóm lược shows a select with prev/next and no rail.
  - Prev/next on Myanmar + C goes to Philippines + C.
  - D's text appears in Tóm lược and in print.

### V2-b — Money flow as plain text columns, schemes as disclosures, a one-dot timeline [3]
- **Problem:** money-flow nodes are boxed cards (327–329), schemes are bordered cards fully expanded (340, 976–988), and the timeline uses 5–6 glyph shapes (738, 996–997, symbols 636–640). This contradicts 1-design §6 View 2 (money flow, schemes, Mốc thời gian) and §11 rows 15, 16, 19.
- **Evidence:** `flow()` 954–975, `schemesHtml()` 976–988, `timelineHtml()` 989–1003. CSS 320–360.
- **Plan:**
  1. **`flow()`.** Keep the `<ol class="flow">` of 4 `li.flow-col` and the empty-column texts (964–967; the payer text "Không xác định quỹ BHYT theo luật trong phạm vi rà soát" stays as data-driven wording).
     - Column header `h5`: `--fs-small` 600 `--text` with `border-bottom: 2px solid var(--text)`, keeping the counter number.
     - Nodes become a `.dlist` of plain `--fs-small` text.
     - The empty node becomes `border: 1px dashed var(--border-strong); padding: var(--s-2) var(--s-3); color: var(--muted)` with no fill.
     - Patient node: no special border (delete 329).
     - Arrows stay teal at fixed 20px (330–337).
     - Caption: rename the lead-in to "Mô hình tóm lược dựa trên" + `cite(basis_note_vi)`, and keep "không thể hiện quy mô dòng tiền". Append `extra` codes as citation links (974).
     - The breakpoint for stacking is 768px, not 899px (334).
  2. **`schemesHtml()`.** `h4` "Chế độ / chương trình (n)". Then one closed `<details class="disc">` per scheme, with summary `scheme` + " — " + the first clause of `financing_model_vi` (text up to the first ";" or "." or 80 chars, with an ellipsis if cut), and the full `kv()` inside. Drop the grade (979). The "Luật điều chỉnh" row uses citation links.
  3. **`timelineHtml()`.**
     - Each item is a grid `104px 16px minmax(0, 1fr)`: date (`--fs-small` 600 tabular), then an 8px dot on a 2px `--border` rail (solid `--primary`; hollow `border: 2px solid var(--primary)` with transparent fill when `in_force_at_lock === false`, plus `status('chưa hiệu lực')`), then the text with `event_type` as `--fs-small` `--muted` text and its citation.
     - Delete `EVENT_ICON` and the `i-ev-*` symbols.
     - Keep the lock rule (993, 358–360): text "Mốc khóa dữ liệu DD/MM/YYYY" in `--accent` 600 `--fs-small` with a 2px teal line.
     - Keep the part caption "Chỉ các mốc có bằng chứng … Không nối các luật bằng mũi tên phân cấp." (1027) at the top of the Mốc thời gian part.
- **Acceptance:**
  - No bordered box inside the C part except the dashed empty-payer note and closed disclosures.
  - The timeline has one dot shape, and the 7 not-yet-in-force events show hollow dots with the tag.

### V3-a — So sánh: aspect picker, 4-column table, "Tất cả trường", phone list [3]
- **Problem:** the comparison is a fixed 1500px-wide 9-column table with sticky columns and a "scroll sideways" hint (363–375, 1065–1085). Below 1024px it becomes 11 accordion cards with all 6 fields per scheme (1087–1095); the first card is open. This contradicts 1-design §6 View 3 and §11 row 17.
- **Evidence:** `renderS3()` 1063–1097. CSS 363–380. Measured `cmpW` is 1500px.
- **Plan:**
  1. Keep one table that already holds all 9 columns (1066–1085), so print and "Tất cả trường" reuse it.
     - Mark each aspect `th`/`td` with `class="asp asp-<key>"` (keys from `cols` at 1064).
     - Set `table.cmp[data-aspect="<key>"]`.
     - CSS: `.cmp[data-aspect]:not([data-aspect="all"]) .asp { display: none; } .cmp[data-aspect="financing_model_vi"] .asp-financing_model_vi { display: table-cell; }`, one rule per key, generated in JS or written out for the 6 keys.
     - For the 4-column mode, use colgroup widths 160px / 240px / 1fr / 180px, with `table-layout: fixed`, no `min-width`, and no sticky columns.
     - In `data-aspect="all"` mode, apply `min-width: 1280px` plus the existing sticky `.c1`/`.c2` (366–368) inside `.table-wrap` (`tabindex="0" role="region" aria-label="Bảng so sánh đủ trường (cuộn ngang được)"`).
  2. **Picker.**
     - ≥ 1024px: `.seg` group (`aria-label` "So sánh theo") with 7 `button[aria-pressed]`: the 6 labels from `cols` plus "Tất cả trường".
     - < 1024px: `<label>So sánh theo</label><select>` with the 6 aspects only.

     The default is `load('cmp-aspect')`, otherwise `financing_model_vi`. If the stored value is `all` and the viewport is < 1024px, use the default.
  3. Remove the grade from the basis cell (1081). The basis cell shows citation links only. Country `th` (1076): the name only (no code tile, no `<br>`) as `<a href="#ho-so-<cc>-bhyt">`. Keep the no-rowspan continuation cell (1077).
  4. **< 768px:** replace `.cmp-cards` with `<div class="cmp-list">` holding, per country, `h3` (`--fs-h3`, link to `#ho-so-<cc>-bhyt`), then a `.dlist` of schemes: name (600), the selected aspect value (`txt()`), and citations. Between 768 and 1023px use the 4-column table.
  5. Header lead: replace 691 with "Đọc từng khía cạnh qua 11 quốc gia. Một nước có nhiều chế độ thì tách thành dòng con. Không ghi mức hưởng khi chưa xác minh điều kiện." Footnote after the table: "Xem mọi trường của một nước: Hồ sơ quốc gia › C". Delete the `.table-hint` (1065, 177).
  6. Closing link `<a href="#thay-doi">Tiếp: Thay đổi & chưa xác minh →</a>`.
- **Acceptance:**
  - At 1280px there is no horizontal scroll in the default mode.
  - "Tất cả trường" scrolls inside its wrapper with sticky country and scheme columns.
  - At 400px each country is a heading plus short rows, with no accordion.
  - Print shows 9 columns (PR1).

### V4-a — Thay đổi & chưa xác minh: two sub-tabs, three change groups, neutral per-country disclosures [3]
- **Problem:** the two lists sit side by side with a sticky side column (383–390). The second change group sits under a "Chưa hiệu lực" status pill but also holds the 6 "chưa xác minh" changes (1105, 1116), so the pill contradicts half its items. All 11 per-country panels are amber-filled (402) with three counts each, including "n nguồn mức C/D", which reads as a per-country deficiency score. The section lead says "Bên cạnh là những điểm…" (698), which describes a layout that goes away. This contradicts 1-design §6 View 4 and §11 row 18.
- **Evidence:** `renderS4()` 1100–1137. CSS 383–413. Screenshot `w1280-thay-doi.png`.
- **Plan:**
  1. `#v-thay-doi` holds `.sec-head`. Use the lead "Thay đổi gần đây theo nhóm hiệu lực, và các điểm còn thiếu bản gốc của từng nước."
  2. Sub-tabs (`nav.subtabs`): `<a href="#thay-doi">Thay đổi pháp lý mới</a>` and `<a href="#thay-doi-chua-xac-minh">Điểm chưa xác minh</a>`, each above a `<section class="part" hidden>`.
  3. Optional country filter `<label>Quốc gia</label><select>` with "Tất cả 11 quốc gia" plus 11 names. It is state (R6), not a route, and it filters both parts by hiding rows and disclosures. Recount the group headings on change.
  4. **Thay đổi pháp lý mới.** Three groups, each `h3` + count `(n)`, newest first (the existing sort at 1103):
     - **Đã có hiệu lực:** status "đang hiệu lực" or "hiệu lực một phần" (24). The partial item shows `status()`'s neutral tag.
     - **Đã ban hành, chưa có hiệu lực:** "chưa hiệu lực" (5).
     - **Chưa xác minh hiệu lực:** "chưa xác minh" or unknown (6). Its h3 gets `i-q` and the `--warn` colour.

     Each item is a `.dlist` row with grid `104px 160px minmax(0, 1fr)`: date (`--fs-small` 600 tabular), country `<a href="#ho-so-<cc>">name</a>`, then `cite(change_vi)` + the citation links of `source_ids`. No grade and no status pill except the partial tag. Below 768px the date and country form one `--fs-small` `--muted` line above the text. Delete the `status()` pills in the h4s (1115–1116).
  5. **Điểm chưa xác minh.** Lead "Đủ 11 quốc gia. Thiếu bản gốc không có nghĩa là quốc gia thiếu luật." Then 11 closed `<details class="disc">`, alphabetical.
     - Summary: name (600), then `uv.length` + " điểm chưa xác minh" in `--warn` with `i-q`, or "Không ghi nhận điểm tồn đọng" in `--muted` when 0. Every country currently has 4–7.
     - Open body: `border-left: 3px solid var(--warn-border); padding-left: var(--s-4)`, no fill. It holds `.dlist` groups with small `h4`s: "Điểm chưa xác minh" (`unverified_vi`), "URL không truy cập được" (mono `--fs-small`, `overflow-wrap: anywhere`, keeping the `{url,error}` or string handling at 1128), and "Nguồn cần tìm tiếp".
     - Delete `.uv` amber fills and the `is-clear` logic (400–413, 1120–1123). See V4-b for the two v1 groups the design omits.
  6. Closing link `<a href="#nguon">Tiếp: Nguồn pháp lý →</a>`.
- **Acceptance:**
  - Group counts read 24 / 5 / 6 with no filter.
  - The 6 unverified changes are not under a "chưa hiệu lực" label.
  - Closed summaries show amber only on the count.

### V4-b — Content kept vs. dropped in "Điểm chưa xác minh" (decision for the builder) [3] (design question [1])
- **Problem:** v1 shows two groups that 1-design §6 View 4 does not list. The first is "Thay đổi so với danh mục đầu mối" (`review_log.changes_vs_seed_vi`, 4–7 items per country; 1132). It appears nowhere else on the page, so dropping it removes data from the report. The second is the derived "Nguồn mức C/D hoặc trạng thái chưa xác minh" list (1126), which is a derived view of library data and is available through the library's grade and status filters. 1-design §1 says "disclosure never hides the only copy of a required fact".
- **Evidence:** lines 1119, 1126, 1132. The data counts are in the baseline section.
- **Plan:**
  - Keep `changes_vs_seed_vi` as a fourth `h4` group "Thay đổi so với danh mục đầu mối" at the end of each country's disclosure body (same `.dlist` style, `cite()` per item).
  - Drop the derived C/D list.
  - Record both choices in `3-build.md` Decisions, so stage 1 can object.
- **Acceptance:** every `review_log` array in data.js renders somewhere in View 4.

### V5-a — Nguồn pháp lý: slim toolbar, export menu, legend line, 6 columns, 25 per page [3]
- **Problem:** the toolbar is a bordered box with search plus 5 visible selects, a pill chip row, and 2–5 export buttons. One of those, "Tải CSV", is a navy primary button (1204), and 1-design §6 says View 5 has no primary button. The table has 9 columns. All 101 rows render at once: 16,065px at 1280px and 24,907px at 400px, where each row is a bordered card (481). Filter chips are teal pills using removed tokens (426). This contradicts 1-design §6 View 5 and §11 row 20.
- **Evidence:** `renderS5()` 1194–1252, `applyFilters()` 1268–1288. CSS 416–501. Screenshot `w1280-thu-vien.png`.
- **Plan:**
  1. **Header row.** The `.sec-head` h2 "Nguồn pháp lý" sits on the left. On the right is the export menu `<details class="menu"><summary class="btn">Xuất dữ liệu</summary><div role="group">`. It holds "Sao chép CSV" and "Sao chép JSON" (existing `copyText`, 1322–1340) and, in standalone only, "Tải CSV" and "Tải JSON" (existing `download`, 1341–1350, all secondary `.btn`). Close the menu on Escape and outside click. Keep `#copy-status` (`role="status"`) and `#copy-fallback` beneath it. Remove the duplicate `.js-print` from the toolbar (1204); print lives in the masthead only.
  2. **Toolbar.** `<div class="toolbar" role="search" aria-label="Tìm và lọc nguồn">` on `--subtle`, `--radius`, padding `--s-4`, no border.
     - Row 1: search (label "Tìm trong nguồn", existing placeholder, 44px, 16px text, `flex: 1 1 280px`), the Quốc gia select, and `<button class="btn" aria-expanded="false" aria-controls="more-filters">Bộ lọc khác (n)</button>`, where n is the count of active filters among pillar, status, type and grade.
     - `#more-filters` (`hidden` by default; open automatically if n > 0 on restore) holds the 4 selects.
     - Row 2: the active-filter chips as `.tag` buttons with an × icon (`min-height: 44px` on coarse pointers, with the label-in-name kept: "Bỏ lọc Quốc gia: Singapore"), then "Xóa bộ lọc" (text button, rendered only when chips exist, instead of a disabled grey button), and on the right `#lib-count`.
  3. **Legend line** under the toolbar, `--fs-small` `--muted`: "Mức xác minh: **A** sơ cấp + lịch sử hiệu lực · **B** văn bản chính thức, chưa đủ lịch sử · **C** chỉ xác nhận cơ quan/tổ chức · **D** chưa tìm được nguồn tin cậy. Mức đánh giá độ chắc chắn của nguồn, không đánh giá quốc gia."
  4. **Table ≥ 1024px.** One `.panel` with a table of 6 columns:
     - **Mã:** mono `--fs-small`, 88px.
     - **Văn bản:** official title link 600 with `lang`, plus `title_vi` `--muted` below.
     - **Ban hành / Hiệu lực:** two `--fs-small` tabular lines with `dateOr()`.
     - **Trạng thái:** `status(s, {explicit:true})` as text. In force shows plain "Đang hiệu lực" text; the others use the tag.
     - **Mức:** `grade()`.
     - **Expand:** 44px `.xbtn`, `aria-expanded`, `aria-label` "Chi tiết ID".

     Move type, number, authority and the pillar/type/domain line (1216–1219) into `detailHtml()`, and drop the `.m-only` split (1162–1166). The header is sticky inside the panel. Rows have `--border` top separators and `--subtle` hover, with no zebra (462 → `background: var(--surface)`).
  5. **< 1024px.** Each row is a `.dlist` item, not a card:
     - Line 1: code (mono) on the left; on the right, the grade plus the status tag when not in force, plus the expand button.
     - Then the title (600), `title_vi` (`--muted`, 2-line clamp), and "Hiệu lực DD/MM/YYYY".

     Delete the card styles at 481–500 (border, radius, margin).
  6. **Pagination.**
     - `PAGE = 25`. `renderPage(p)` sets `hidden` on rows outside `filtered().slice((p-1)*25, p*25)`. It never touches the `.is-out` class, which stays the filter marker so print shows all filtered rows.
     - Below the table: `<nav class="pager" aria-label="Trang">` with "‹ Trước", page number buttons (44px, `aria-current="page"` on the current page) and "Sau ›".
     - `#lib-count` text: "Hiển thị a–b / n nguồn".
     - Filters reset to page 1. A page change scrolls the table top under the sticky bar.
     - Store `lib-page` (R6).
     - Export functions keep using `filtered()`, which covers all filtered rows, not the page.
  7. **Empty state** (1227): keep the text. The button stays "Xóa bộ lọc" (secondary).
- **Acceptance:**
  - At 1280px with no filter, 25 rows show and the view is under about 3,000px.
  - The count reads "Hiển thị 1–25 / 101 nguồn".
  - The 3rd page of a Việt Nam filter works.
  - The Iframe mode shows only the two copy items in the menu.
  - No navy-filled button exists in View 5.

### V5-b — Library details: plain fields, no tags, one amber rule [3]
- **Problem:** `detailHtml()` (1159–1187) uses `pillarTag`, the amber `.note-warn` for unresolved issues, and 13px labels. Its 3-column `<dl>` (463) becomes 2 columns in the design.
- **Evidence:** lines 1159–1187, 462–470.
- **Plan:**
  - Use a `<dl class="ddl">` in 2 columns (1 column < 768px), with `--fs-small` text and labels in `--muted` 600.
  - Fields, in order:
    - Loại văn bản, Số hiệu, Cơ quan ban hành (moved from the columns)
    - Trụ cột (`PILLAR_NAME` text)
    - Ngôn ngữ văn bản, Loại nguồn, Ngày công bố, Phiên bản đang dùng, Điều khoản tham chiếu, Ngày truy cập, Tên tiếng Việt
    - Wide fields: Tóm tắt phạm vi, Trích nguyên văn (blockquote), Ghi chú bản dịch, Sửa đổi, Bãi bỏ / thay thế, Phán quyết liên quan, Lý do gán mức X, Chưa giải quyết (plain, per G3), URL chính thức, URL hỗ trợ
  - Keep every field and the "Không ghi nhận…" muted fallbacks (1178–1185).
  - Remove the `background: var(--zebra)` detail fill.
- **Acceptance:** every field from v1's details and table columns is still reachable for each source, and nothing in the details is amber except "Chưa xác minh" values.

### PR1 — Print with views: all 5 views, all 11 profiles with every part, 9-column comparison, every filtered library row [3]
- **Problem:** the print block (506–615) assumes stacked sections and v1 ids (`#tong-quan` 588–589, `.selector + .profile` 518, `.profile{display:block!important}` 517). With `hidden` views and `[hidden]{display:none!important}` (70), whole views, parts, comparison columns and paginated rows would drop out of the PDF (B15, B16). This contradicts the brief's Artifact contract (print all profiles, details expanded, URLs printed) and 1-design §8.
- **Evidence:** lines 70, 506–615, 1410–1414. The round-1 baseline is 249 A4 pages (`.ui-pipeline/5-qa.md` row 21 / Verification).
- **Plan:**
  1. Add to `@media print` the following. Specificity (0,2,0) beats the `[hidden]` rule at line 70.
     ```css
     .view[hidden], .profile[hidden], .part[hidden], #more-filters[hidden] { display: block !important; }
     .lib tr.lib-row[hidden]:not(.is-out) { display: table-row !important; }
     .cmp .asp { display: table-cell !important; }
     .part[data-part="tom-luoc"] { display: none !important; }
     .part--d { display: block !important; }
     .tabs, .subtabs, .rail, .csel, .seg, .m-list, .toolbar, .pager, .menu, .next, .js-print, .skip, #route-live { display: none !important; }
     .view { break-before: page; } #v-tong-quan { break-before: auto; }
     .profile { break-before: page; } .profile:first-of-type { break-before: auto; }
     .part { break-before: auto; }
     ```
     Tóm lược is skipped in print and D prints. In each profile, order the parts as A, B, C, D (print-only), Mốc thời gian.
  2. Update id-based print rules: `#tong-quan` → `#v-tong-quan` (588–589). Delete the rules for removed components: `.tally`, `.cgrid`, `.ccard`, `.legends`, `.pblock-*`, `.flow-node` padding where changed, `.uv*` (592–600), `.matrix .pcol` 535, `.s4-side` 515, `.prof-aside` 520.
  3. The table rule `table { table-layout: fixed; font-size: 8.5pt }` (523) and the comparison col widths (525) stay. Print the matrix table at every width (`.m-list`/`.seg` hidden).
  4. Before the library table in print, show the `#lib-print-filters` sentence (1206, 1286), and keep the URL `::after` rule (548).
  5. `beforeprint`/`afterprint` (1410–1414) keep opening and restoring `<details>`. Nothing else needs JS, because everything is rendered eagerly (R1 step 6). Ctrl+P therefore also works without the button.
  6. Show the full masthead in print (G5 step 7).
- **Acceptance:**
  - `Page.printToPDF` (A4 landscape) contains 5 view headings in order, 11 profiles each with A, B, C, D and Mốc, the 9-column comparison, and all 101 library rows with URLs when no filter is active.
  - No text runs past the right margin.
  - The page count is reported next to the 249-page v1 baseline.

### P1 — Copy and labels consistent with the new structure [4]
- **Problem:** several static leads and labels describe v1 layout or old names:
  - §2 lead "… kèm dòng thời gian" (684)
  - §4 lead "Bên cạnh là những điểm…" (698)
  - §5 lead "Mọi mã nguồn trong báo cáo dẫn về đây…" (705; still true, but the section name changes)
  - nav "So sánh BH & tài chính" (665) vs. h2 "So sánh bảo hiểm & tài chính y tế" (690)
  - "Thư viện nguồn" (667, 704) vs. design "Nguồn pháp lý"
  - library caption 1207

  1-design §10 w1: "the same term for the same thing everywhere".
- **Evidence:** lines 665, 667, 684, 690, 698, 704–705, 1207.
- **Plan:**
  - Use exactly the view names from 1-design §5 in the tabs, the view `h2`s and the route announcer. View 3's h2 may keep "y tế", but it should match the tab ("So sánh bảo hiểm & tài chính").
  - Use the leads given in 1-design §6 (V1-a, V3-a, V4-a above) and, for View 5, "Mọi mã trích dẫn trong báo cáo dẫn về đây. Tìm, lọc và mở từng dòng để xem trích đoạn và lý do gán mức xác minh."
  - Keep "thư viện nguồn" only in running text ("Mở trong thư viện nguồn →"), as 1-design does.
- **Acceptance:** a text search for "Thư viện nguồn pháp lý" and "BH &" finds nothing in UI labels.

### P2 — Remove inline styles and the focus radius side-effect [4]
- **Problem:**
  - JS-emitted inline spacing: `style="margin-top:12px"` 857, `style="margin-top:8px"` 860 and 873, `style="margin-bottom:12px"` 1114 and 1117, `style="margin-bottom:8px"` 978, and `box.style.marginTop='32px'` 1422. These bypass the 4/8 tokens.
  - `:focus-visible { border-radius: var(--radius-sm) }` (61) changes the shape of every focused element. For example, `--radius` buttons and tiles turn 4px on focus.
- **Evidence:** lines 61, 857, 860, 873, 978, 1114, 1117, 1422.
- **Plan:**
  - Replace the inline styles with class rules using `--s-*`: `.caption { margin-top: var(--s-2) }` in context, and `.state-err { margin-top: var(--s-6) }`.
  - Remove `border-radius` from the global `:focus-visible` rule. The ring follows each element's own radius.
- **Acceptance:** `grep 'style="' index.html` matches only the SVG sprite wrapper (618). Focusing a button keeps its 8px radius.

### P3 — Spacing rhythm per 1-design §5 Global layout [4]
- **Problem:** section and group gaps are v1 values: `.report-section` padding-top 64/48px (116–117), `.block-gap` 24px (122), and `.page` bottom 64px (77). The design says 32px between groups, 16px inside a group, 8px inside an item, and 24px between the view header and content, with no 64px token.
- **Evidence:** lines 77, 116–122.
- **Plan:**
  - Views: `padding-top: var(--s-6)`.
  - `.sec-head { margin-bottom: var(--s-5) }`.
  - `.view > * + * { margin-top: var(--s-6) }` for groups.
  - Inside groups use `--s-4`. `.page` bottom uses `--s-7`.
  - The library density follows 1-design §10 l4: rows `--s-2`/`--s-3` padding.
- **Acceptance:** computed gaps match 32/16/8 in each view (spot-check with DevTools).

### P4 — Hover, active and disabled states on the new controls [4]
- **Problem:** the new controls (tabs, bottom bar, rail, sub-tabs, segmented toggles, pager, tiles, export menu, tag chips) have no v1 equivalents. v1's `.btn` states (92–101) are the exemplar. 1-design §4 Buttons, Tabs and Segmented toggle define the states.
- **Evidence:** v1 exemplar 92–101, 108–111.
- **Plan:** give every new control hover, `:focus-visible` (`--ring`), active (`translateY(1px)` for buttons only) and disabled (`--subtle` fill, `--muted` label, `cursor: not-allowed`, no opacity) states. Transitions are ≤ 150ms on colour and box-shadow only.
- **Acceptance:** each control shows a distinct hover and focus state at 1280px, and 44px targets under `pointer: coarse`.

### Q1 — Accessibility re-run after restructure [5]
- **Problem:** round-1 QA (`.ui-pipeline/5-qa.md` rows 6–15) validated landmarks, heading order, table semantics, live regions and target size on the one-page layout. All of these change under views.
- **Evidence:** `.ui-pipeline/5-qa.md` rows 6–15. Plans R2, R4, V2-a, V5-a.
- **Plan:**
  - Run axe-core per view (5 views × 1280/360px), plus with all disclosures open.
  - Check `aria-current` at both levels.
  - Check that the route announcer fires once per navigation and not on first load.
  - Check bottom-bar targets (≥ 44 × 64px at 360px) and the skip link per view.
  - Check that the `<select>`s and inputs have 16px text.
- **Acceptance:** 0 axe violations, and the focus sweep is clean.

### Q2 — Heading levels inside Hồ sơ [5] (builder implements per V2-a)
- **Problem:** 1-design §6 says "Profile header: h2 = country name (24/700)", while §5 also gives each view an h2 ("Hồ sơ quốc gia"). Two h2 levels for parent and child break the heading outline.
- **Evidence:** `.ui-pipeline/1-design.md` §5 Global layout and §6 View 2. v1 used `h3` for the country (1008).
- **Plan:** use the `h3` element styled at `--fs-h2` for the country name (V2-a step 2), `h4` for groups inside a part, and `h5` for money-flow column headers. Stage 5 confirms with axe `heading-order`.
- **Acceptance:** no skipped levels in any view.

### Q3 — Contrast proof for new pairs [5]
- **Problem:** new pairs appear:
  - the `--warn` KPI number at `--fs-display` on `--bg`
  - `--primary` text on `--subtle` (active rail item)
  - `--muted` `--fs-small` on `--subtle` (toolbar legend, if placed in the band)
  - `.tag--warn` on `--surface`
- **Evidence:** `.ui-pipeline/1-design.md` §12 lists 35 light pairs. The KPI on `--bg` and `--primary` on `--subtle` are worth confirming in `.ui-pipeline/contrast_proof.py`.
- **Plan:** after the build, re-run `python .ui-pipeline/contrast_proof.py`, and add any rendered pair that is missing.
- **Acceptance:** exit 0.

---

## Decisions
- **The orchestrator's brief overrides improve-ui's defaults.** The default caps a report at 3 findings and requires asking before writing plans; the pipeline brief asks for every verified problem with a plan, so the report lists them all. Accessibility and focus findings are included because the orchestrator asked for focus management and live regions explicitly.
- **Eager rendering plus `hidden`, not lazy rendering.** v1 already renders everything at boot without trouble. Keeping that makes print CSS-only, so Ctrl+P works in the standalone copy even without `beforeprint`.
- **One comparison table with aspect-column hiding, not two tables.** It reuses the proven no-rowspan, print-width code (1066–1085, 525) and keeps a single source of markup.
- **Same-hash click handler.** Without it, re-clicking a citation or a tab that matches the current hash does nothing, because no `hashchange` fires.
- **The translation disclaimer moves to the footer.** The design's new View 1 lead drops it, and it is reader-facing context that should not disappear.

## Files changed
- `.ui-pipeline/2-audit.md`: this file. No product files were changed.

## Open issues for later stages
- [3] Implement R1 → R6, G1 → G5, V1-a → V5-b and PR1 in that order. The shell comes first, because every view depends on `route()`, `hidden` and the new atoms.
- [3] Record the V4-b decision (keep `changes_vs_seed_vi`, drop the derived C/D list) in `3-build.md`. [1] may overrule it.
- [3] Report total page heights per view at 1280px and 400px in `3-build.md`, measured against the baseline here, and the printed page count against 249.
- [4] P1–P4 after the build.
- [5] Q1–Q3. Also test back and forward across views, sub-tabs and citation jumps (including from View 3's basis column and from the print-only D block in the standalone copy).
- [orchestrator] The standalone copy needs a `<meta name="viewport">`, which the current deliverable already has. Without it, a phone lays out at 980px. I measured this with mobile emulation and no viewport meta.
