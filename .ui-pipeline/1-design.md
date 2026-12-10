# Stage 1 — Design system (round 2: simplicity + one view per section)
Status: DONE

## Summary
Round 2 redesigns an existing product, so its identity is kept: light page, navy structure, teal for links and focus, amber only for unverified items, Source Sans 3, and no ranking colours. ui-ux-pro-max (`--design-system`, plus `ux` and `chart` searches) matched **Corporate / legal / government → Minimalism / Swiss** again, with the pitfall "grey-on-grey fade / jargon walls". The simplification comes from the rules it returned: one brand colour plus neutrals, at most a few KPIs above the fold, hierarchy from size → weight → colour, quiet chrome, and filters shown as removable chips. The user's new requirement is folded in. The single long page becomes **5 hash-routed views** (one section visible at a time). Inside a view, sub-navigation replaces long scrolling: country rail plus profile sub-tabs, a comparison aspect picker, change/unverified sub-tabs, and a paginated library. Colour roles drop from ~60 to **15**, type sizes from 8 to **5**, radii from 4 to **2**, and the shadow is gone. Grades and status become text-first with **one tag style**, and they appear only where evidence is read. `contrast.py --check` exits 0, and `.ui-pipeline/contrast_proof.py` (rewritten for the new roles: 70 light + dark pairs) exits 0.

## Decisions

### 0. What ui-ux-pro-max returned and what was taken
- `--design-system "minimal executive comparative legal report, data-dense but calm, leadership audience, government healthcare policy, Vietnamese, light background navy teal"` matched **Corporate / legal / government** (alternatives: healthcare, dashboard). It returned the style **Minimalism / Swiss** and the key UX "Plain language; WCAG AA; downloadable documents". Its Avoid list was "jargon walls". Taken: the style, the plain-language rule and the export affordance. Not taken: the Corporate Slate palette (blue #1E40AF plus an amber accent), because the user fixed navy + teal and keeps amber for unverified only. The Source Serif 4 heading suggestion was also left out: a second family adds weight, needs an offline fallback, and "≤ 2 families, fewer is calmer" applies.
- The alternative query "executive summary report dashboard calm minimal data-dense" matched **Analytics dashboard**. Its rules carried over: "KPI row then main view then detail table", "drill-down", and "Avoid: more than 6 KPIs above the fold". The style traits carried over too: "quiet chrome so data stands out" and "sticky table headers".
- `ux` rules applied: n1 (navigation shows where you are), n2 (mobile 3–5 bottom tabs with icon + label), n3 (filters keep state, removable chips, clear-all), d1 (tables: sticky header, row borders, hover, pagination), t1/t2/t3/t5 (16px body, size → weight → colour, ≤ 75ch, tabular numbers), l1–l4 (one 4/8 scale, mobile-first 360/768/1280, one primary action per view, density matched to task), c1–c5, a1/a2, i1/i2/i4/i5, m2.
- `chart` domain: no chart type fits the content (qualitative legal data). ch10 (timeline: "today marker; colour + label for status") governs the timeline. The colorblind series palette is **not** used, because there are no series. That confirms round 1's ban on charts that compare countries.

### 1. Style: "quiet Swiss report"
- Type and whitespace do the grouping, not boxes. One white surface per view sits on the grey page. Inside it, groups are separated by **hairline dividers and spacing**, never by nested cards. Rule of thumb: **at most one bordered container level** (a view panel, or a table, or a disclosure). Nothing inside a card is itself a card.
- One saturated colour talks: navy marks the active view, the active sub-tab, the selected country and the KPI numbers. Teal appears only on links, citations and focus. Amber appears only where data is unverified. Everything else is near-black text, muted text and hairlines.
- **Quiet defaults:** the normal state is silent. A law in force shows no status label. A grade appears only where a reader checks evidence (the source library and the "Căn cứ pháp lý" disclosure). A null field shows "Chưa xác minh" in amber, the only colour that interrupts reading.
- **Pitfalls and guards:**
  - *Grey-on-grey fade* (database pitfall): muted text stays `--muted` #475467 (≥ 6.77:1 everywhere it sits), headings are 600–700 near-black, and no text opacity is used.
  - *Jargon walls* (database "Avoid"): every view opens with one plain-Vietnamese lead sentence (≤ 2 lines, ≤ 70ch). Legal detail sits one click deeper.
  - *Minimal tipping into hidden*: disclosure never hides the only copy of a required fact. Matrix cells keep label + year + source code. Every claim keeps its citation link visible. Print expands everything.
  - *Colour creep into ranking*: no fills encode values, there is no per-country colour, and there are no count-based sorts. Countries are always alphabetical by `country_name_vi`.
  - *Tab soup*: two levels of navigation at most (view tabs → one sub-navigation). Never tabs inside tabs inside tabs.

### 2. Font import (optional; the page must look right without it)
```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
```
- One family, three weights (400 body, 600 labels/h3, 700 h1/h2/KPI). The italic is dropped; nothing needs it. Source Sans 3 has `vietnamese: yes`, and every family in the fallback stack ships Vietnamese glyphs (Segoe UI covers the offline Windows build).
- Mono (system stack) is used **only** for the source-code column of the library (`VN-02`) and inaccessible URLs. Citations in prose use the body font.
- The uppercase title is typed in uppercase in the source, uses line-height ≥ 1.25, and its containers have no `overflow:hidden`, so stacked diacritics (Ệ, Ở, Ữ) are not clipped.
- Dates are `DD/MM/YYYY`. Counts, dates and years use `font-variant-numeric: tabular-nums`.

### 3. Tokens: paste-ready `:root` block (15 colour roles, 5 sizes, 2 radii)
Light is the shipped theme (`color-scheme: light`). Dark is defined for completeness, applies only via `data-theme="dark"`, and is **not wired** (brief: light only). Print always uses light.

```css
:root {
  color-scheme: light;

  /* neutrals (5) */
  --bg: #F5F7FA;            /* page */
  --surface: #FFFFFF;       /* view panel, tables, inputs */
  --subtle: #EDF1F5;        /* table header, row hover, selected country, toolbar band, row flash */
  --text: #0E1B2C;          /* near-black navy: 16.2:1 on bg */
  --muted: #475467;         /* secondary text: >= 6.77:1 on every neutral */
  /* lines (2) */
  --border: #D3DAE3;        /* decorative hairlines and dividers */
  --border-strong: #7B8796; /* inputs, tag edges: meaningful outlines >= 3:1 */
  /* brand (5) */
  --primary: #1B3A6B;       /* navy: active tab/sub-tab/country, KPI numbers, block letters, primary button */
  --primary-hover: #13294D;
  --on-primary: #FFFFFF;
  --accent: #0B7268;        /* teal: links, citations, focus ring. Never a fill. */
  --accent-hover: #085A52;
  /* unverified only (3) */
  --warn: #8A4B00;          /* "Chưa xác minh" text and icon */
  --warn-soft: #FDF1DC;     /* unverified tag / note background */
  --warn-border: #B86E00;   /* unverified tag edge, note left rule */

  /* type: 5 sizes, 3 weights */
  --font-sans: "Source Sans 3", "Noto Sans", "Segoe UI", system-ui, -apple-system, "Helvetica Neue", Roboto, Arial, sans-serif;
  --font-mono: ui-monospace, "Cascadia Mono", Consolas, "SFMono-Regular", Menlo, monospace;
  --fs-display: clamp(1.5rem, 1.15rem + 1.1vw, 2rem); /* 24→32px, 700, lh 1.25 — page title + KPI numbers only */
  --fs-h2: 1.5rem;      /* 24px, 700, lh 1.3 — view title, country name */
  --fs-h3: 1.125rem;    /* 18px, 600, lh 1.4 — group headings inside a view */
  --fs-body: 1rem;      /* 16px, 400, lh 1.6 — prose, matrix cells, tab labels */
  --fs-small: 0.875rem; /* 14px, lh 1.5 — tables, captions, meta, tags, bottom-bar labels. The floor: nothing smaller. */
  --lh-tight: 1.25; --lh-head: 1.35; --lh-body: 1.6; --lh-small: 1.5;

  /* space: one 4/8 scale */
  --s-1: 4px; --s-2: 8px; --s-3: 12px; --s-4: 16px; --s-5: 24px; --s-6: 32px; --s-7: 48px;
  --content-max: 1200px;
  --prose-max: 70ch;
  --tabbar-h: 56px;     /* desktop top tab bar and mobile bottom bar */

  /* shape */
  --radius: 8px;        /* view panel, inputs, buttons, disclosures, country links */
  --radius-sm: 4px;     /* tags */
  --ring: 0 0 0 2px var(--surface), 0 0 0 4px var(--accent);
}

:root[data-theme="dark"] {      /* defined, not wired */
  color-scheme: dark;
  --bg: #0D1520; --surface: #16222F; --subtle: #1D2B3B;
  --text: #E6EDF5; --muted: #A7B3C2;
  --border: #2C3B4D; --border-strong: #6B7A8C;
  --primary: #8EB4F0; --primary-hover: #B3CDF5; --on-primary: #0D1520;
  --accent: #5CCFC0; --accent-hover: #86DDD2;
  --warn: #F0B35A; --warn-soft: #3A2A10; --warn-border: #C98A2E;
}
```
Baseline: `body { background: var(--bg); color: var(--text); font: 400 var(--fs-body)/var(--lh-body) var(--font-sans); }`. h1 uses display/700. h2 is 24/700. h3 is 18/600. There is no h4–h6 styling tier: deeper headings reuse the h3 or small/600 look. Weight never goes below 400 or above 700.

**Removed roles (do not reintroduce):** `--surface-2`, `--zebra`, `--row-hover` (merged into `--subtle`); `--primary-soft`, `--accent-soft`, `--on-accent`, `--focus` (`--subtle` / `--accent`); `--warn-strong` (merged into `--warn`); all `--grade-*`, `--st-*` and `--pillar-*`; `--shadow-1`; `--radius-md/-lg/-pill`; `--fs-h4`, `--fs-table`, `--fs-meta`, `--fs-stat`; `--s-8`.

### 4. Component vocabulary (small on purpose)
- **Tag** (`.tag`): the **one** badge style. Inline-flex, height 22px, padding 0 6px, `--radius-sm`, 1px `--border-strong`, transparent background, `--fs-small`/600, `--text`. An optional 14px glyph sits before the text. Amber variant `.tag--warn`: `--warn` text, `--warn-soft` background, `--warn-border` edge, "?" glyph. Nothing else gets a badge: no pills, chips, coloured fills or code tiles.
- **Grade** (evidence quality, text-first): the letter as a `.tag` ("B"), with `title` and `aria-label` "Mức xác minh B: văn bản chính thức, chưa đủ lịch sử hiệu lực". Grade D uses `.tag--warn`, because it means "no reliable source", which is unverified. A, B and C are neutral; colour no longer separates them, the letter does, which also survives grayscale print. Grades are shown **only** in the source library table, inside "Căn cứ pháp lý" disclosures, and in the legend line. They are never shown in the matrix, KPIs, country links, timeline, change list or comparison table.
- **Legal status** (silent default): "đang hiệu lực" shows **no label** (a library column still prints the text). "hiệu lực một phần", "chưa hiệu lực" and "hết hiệu lực" show a neutral `.tag` with a glyph (half circle, clock, circle-slash). "chưa xác minh" shows `.tag--warn` with "?". Never use line-through.
- **"Chưa xác minh" inline** (null fields): "?" glyph plus the text "Chưa xác minh" in `--warn` 600. It is never blank and never a lone "—".
- **Citation link**: `[VN-01, Điều 1]` as plain text in `--fs-small`, `--accent`, always underlined (1px, offset 2px). The underline is required because teal against near-black body text is 2.99:1, under WCAG 1.4.1's 3:1, so colour alone cannot mark the link. Hover uses `--accent-hover`. It is the body font, not mono, and has no box. It routes to `#nguon-vn-01` (see §5).
- **Divider list**: the default container for repeated items (claims, timeline events, changes, money-flow nodes, unverified points). Items are separated by 1px `--border` top lines with 12–16px vertical padding. No boxes.
- **Disclosure** (`<details>`): a summary row 44px high, 16px/600 `--text`, a chevron on the right, a 1px `--border` top and bottom, and no fill. When open, the body is indented 0 with 16px top padding. It is used for "Căn cứ pháp lý · n nguồn", schemes, legends, per-country unverified points and library row details. Opening animation is ≤ 150ms (opacity only, `prefers-reduced-motion: no-preference`).
- **Tabs** (view level) and **sub-tabs** (inside a view) share one pattern. They are text items with a 3px `--primary` bar on the active item (bottom bar for horizontal rows, left bar for the vertical country rail). The active label is `--primary` 700 and inactive labels are `--muted` 600. Hover gives `--text` plus a 3px `--border` bar. Focus uses `--ring`. The active state is never colour alone: it has the bar, the weight and `aria-current`.
- **Segmented toggle** (for filter-like choices that are not routes: the matrix pillar on mobile, the comparison aspect): buttons in a row with `aria-pressed`. The pressed button has a `--primary` background and `--on-primary` text. Unpressed buttons are `--surface` with 1px `--border-strong` and `--text`. Height is 40px (44px on coarse pointers).
- **Buttons**: primary (navy fill), secondary (surface, 1px `--border-strong`, `--primary` text), and text link. Height 40px, 44px on `pointer: coarse`. `--radius`, label 600. States: hover darkens (`--primary-hover`, or `--subtle` for secondary); active `translateY(1px)`; `:focus-visible` uses `--ring` plus `outline: 2px solid transparent` (forced-colours safe); disabled uses `--subtle` fill, `--muted` label and `cursor: not-allowed`, with no opacity. **One primary button per view at most.** Most views need none.
- **Icons**: inline SVG, 16/20px, stroke 1.75, `currentColor`, `aria-hidden="true"` next to text.

### 5. App shell and routing (user requirement: one section per view, no long scroll)
**Structure:** masthead → navigation → `<main>` holding 5 `<section class="view">` elements → footer. Exactly one view is visible. The others carry the `hidden` attribute, not opacity, not `display` set by JS animation, and not off-screen positioning. Content lives only in its own view. There are no cross-view previews or duplicated blocks: the overview never shows profile detail, and profiles never show the library.

**Routes** (plain ASCII hashes, as the Artifact contract requires):

| Hash | View / state |
|---|---|
| `#tong-quan` (also empty or unknown hash) | 1 Tổng quan |
| `#ho-so` | 2 Hồ sơ → last country viewed this session (sessionStorage in try/catch), else the first alphabetically (Brunei), via `replaceState` to `#ho-so-bn` |
| `#ho-so-<cc>` | 2 Hồ sơ, country `<cc>` (lowercase ISO code, e.g. `#ho-so-vn`), sub-tab "Tóm lược" |
| `#ho-so-<cc>-<part>` | sub-tab `<part>` ∈ `nen-tang`, `kcb`, `bhyt`, `moc-thoi-gian` |
| `#so-sanh` | 3 So sánh bảo hiểm & tài chính |
| `#thay-doi` | 4, sub-tab "Thay đổi pháp lý mới" |
| `#thay-doi-chua-xac-minh` | 4, sub-tab "Điểm chưa xác minh" |
| `#nguon` | 5 Nguồn pháp lý |
| `#nguon-<source-id lowercased>` | 5 at that row, e.g. `#nguon-vn-02` |
| legacy `#thu-vien`, `#src-VN-02`, `#ho-so-VN` | `replaceState` to `#nguon`, `#nguon-vn-02`, `#ho-so-vn` |

- **Router:** one `hashchange` listener plus the initial parse. Each navigation is an `<a href="#…">`, so back and forward work natively, with one history entry per click. Filters, the matrix pillar toggle, the comparison aspect and library pagination are **state, not routes**: they stay out of history and persist per session in sessionStorage (in try/catch).
- **View element ids are prefixed** (`id="v-tong-quan"`, `id="v-ho-so"` …) and library rows are `id="src-VN-02"`. No element id equals a route, so the browser never does its own anchor jump. The router decides scroll.
- **On route change:** (1) show the target view and hide the others; (2) set `aria-current="page"` on the matching top/bottom tab and `aria-current="true"` on the active sub-tab or country; (3) on a **view** change, scroll to the top of the page. On a sub-navigation change inside the same view, scroll the view's top into view only if it is above the viewport. (4) If the navigation came from a user action (click, key or history, not the first load), move focus to the view's heading (`tabindex="-1"`, no visible ring on programmatic focus). (5) Announce through a polite live region, e.g. "Đang xem: Hồ sơ quốc gia — Việt Nam, Tóm lược". Keep `document.title` unchanged (Artifact contract title).
- **Citation jump** (`#nguon-vn-02` from anywhere): switch to view 5, clear all library filters and the search, go to the page containing the row, expand its details, scroll the row to about 30% from the top, focus its expand button, and flash `--subtle` for 1.2s (no flash under reduced motion). Back returns to the exact previous view and sub-tab.
- **Cross-links that make the drill-down path** (overview → country → comparison → changes → sources): a matrix country name goes to `#ho-so-<cc>`; a matrix cell source code goes to `#nguon-<id>`; country links in the overview band go to `#ho-so-<cc>`; a comparison country name goes to `#ho-so-<cc>-bhyt`; a profile block's "Mở trong thư viện nguồn" goes to `#nguon-<id>`. Each view ends with one quiet "next" text link along the reading path ("Tiếp: Hồ sơ quốc gia →" …), and that link is the only forward call to action.

**Masthead** (not sticky): the "VIỆN GÚT" wordmark (small/700, letter-spacing .06em, `--primary`; text only, no logo), the h1 title (display, uppercase as typed), the subtitle (`--muted`, body), and the metadata line "Viện Gút | Nghiên cứu so sánh pháp luật | Mốc cập nhật thực tế: 09/12/2026" (small). The "In / Lưu PDF" secondary button sits at the top right, and only in standalone (`window.self === window.top`). **Compact masthead:** on every view except Tổng quan, and below 768px, the masthead shows only the wordmark and the title at `--fs-h3` (one or two lines). The subtitle and metadata appear on Tổng quan and in print. This cuts about 150px of chrome from each drill-down view.

**Desktop/tablet navigation (≥ 768px):** a top tab bar directly under the masthead, `position: sticky; top: env(safe-area-inset-top, 0px)`, on `--surface` with a 1px `--border` bottom edge and no shadow. The 5 labels have no number tiles: "Tổng quan" · "Hồ sơ quốc gia" · "So sánh bảo hiểm & tài chính" · "Thay đổi & chưa xác minh" · "Nguồn pháp lý". Each item is 56px high with body/600 labels. A `body::before` fixed band of `--surface` with height `env(safe-area-inset-top)` sits behind it (contract). Between 768 and 1023px, if the labels do not fit, the bar scrolls horizontally inside itself (`overflow-x:auto`, scroll-snap) and the active tab is scrolled into view. The page itself never scrolls horizontally.

**Mobile navigation (< 768px):** a **fixed bottom tab bar** (ux n2: 3–5 bottom tabs with icon + label). It has 5 equal cells, each a 20px inline-SVG icon above a 14px/600 label: "Tổng quan" (grid icon), "Hồ sơ" (file-text), "So sánh" (columns), "Thay đổi" (clock), "Nguồn" (book). It is `--surface`, with a 1px `--border` top edge, height `--tabbar-h` plus `padding-bottom: env(safe-area-inset-bottom, 0px)`. The active cell gets a `--primary` icon and label, 700 weight, and a 3px `--primary` bar on its top edge. `<main>` gets `padding-bottom: calc(var(--tabbar-h) + env(safe-area-inset-bottom, 0px) + 16px)` so nothing hides under the bar. The top tab bar is hidden on mobile, so only one nav is visible at a time, but both are the same `<nav aria-label="Các phần của báo cáo">` markup restyled by media query, with one link set. Each cell is at least 44px high and 64px wide at 360px.

**Global layout:** container `max-width: var(--content-max)`, side gutters `padding-inline: max(16px, env(safe-area-inset-left/right, 0px))` (24px ≥ 768, 32px ≥ 1280), and vertical rhythm via `padding-block`. A view has a header (h2 plus one lead sentence in `--muted`, ≤ 70ch), then 24px, then content. Spacing is 32px between groups inside a view, 16px inside a group and 8px inside an item. Each view sits on the grey page. Tables and the profile body sit on one white `--surface` panel (`--radius`, 1px `--border`), and there are no other boxes.

### 6. Layout pattern per view
Reading path: **1 Tổng quan → 2 Hồ sơ quốc gia → 3 So sánh → 4 Thay đổi & chưa xác minh → 5 Nguồn**. The tab order follows it, and so does each view's closing "Tiếp:" link.

**View 1 — Tổng quan khu vực** (goal: grasp the region in about a minute)
1. *Header*: h2 "Tổng quan khu vực" plus a computed lead: "101 nguồn pháp lý và 183 nhận định có trích dẫn cho 11 quốc gia, chia theo 3 trụ cột. Mức xác minh A–D đánh giá độ chắc chắn của nguồn, không đánh giá quốc gia."
2. *KPI row* (3 numbers, computed from DATA and never typed; ux "≤ 6 KPIs above the fold"): **101** nguồn pháp lý · **183** nhận định có trích dẫn · **21** nguồn chưa xác minh trạng thái (sources with `legal_status === "chưa xác minh"`; number and label in `--warn` with the "?" glyph, because this is unverified data). Layout: three cells separated by 1px `--border` vertical rules, with no tiles, fills or boxes. The number uses `--fs-display`/700 (`--primary`, or `--warn` for the third) and the label is small `--muted` beneath it. Below 480px the row becomes 3 stacked lines (number left, label right).
3. *11 quốc gia* (replaces the map): h3 "11 quốc gia — chọn để xem hồ sơ". A grid `repeat(auto-fill, minmax(168px, 1fr))` of link tiles, each name (600) + "n nguồn" (small `--muted`), 1px `--border`, `--radius`, min-height 48px, hover `--subtle`, linking to `#ho-so-<cc>`. Alphabetical. The caption sits below in small `--muted`: "Không vẽ bản đồ do chưa có dữ liệu biên giới đáng tin cậy ngoại tuyến. Thứ tự A–Z theo tên tiếng Việt, không phản ánh thứ hạng." No code tiles, grade counts or claim counts.
4. *Ma trận 11 × 3* (≥ 768px): a white panel holding a `<table>` with a caption. Columns: Quốc gia (18%) · Luật y tế nền tảng · Khám chữa bệnh · Bảo hiểm & tài chính y tế (≈ 27% each). Headers are plain text on `--subtle`, with no pillar colours or tags. Rows have 1px `--border` separators, no zebra, and `--subtle` on hover. The **cell** shows line 1, the instrument label (body 16px, 400), and line 2 in small `--muted`: "2023 · " plus the source codes as citation links (e.g. `VN-02`). If unverified, line 2 adds the inline amber "Chưa xác minh". There are no grade tags or status tags. The country `<th scope="row">` is a link (600) to `#ho-so-<cc>`. The table should fit 1200px without horizontal scroll; keep `overflow-x:auto` only as a safety net.
   - *< 768px*: a **pillar segmented toggle** "Nền tảng | Khám chữa bệnh | Bảo hiểm & TC" (default Nền tảng) above a divider list of 11 rows. Each row shows the country name (600 link), the instrument label and "year · codes". That gives 11 short rows instead of 11 three-field cards.
5. *Disclosure "Chú giải & thống kê nguồn"* (closed; open in print). Inside are three compact columns (stacked on mobile), plain divider lists with right-aligned tabular counts. **Mức xác minh**: A/B/C/D tag + short label + count, ending with the line "đánh giá độ chắc chắn của nguồn, không đánh giá quốc gia". **Trạng thái pháp lý**: 5 rows of label (with tag style per §4) + count. **Loại văn bản**: types present + count. This satisfies spec §5 Màn 1 (legend + status totals computed from data) without competing with the matrix.
6. Closing link "Tiếp: Hồ sơ quốc gia →" (to `#ho-so`).

**View 2 — Hồ sơ quốc gia** (country → part; never the whole profile at once)
- *≥ 1024px*: a 2-column grid `220px minmax(0,1fr)`, gap 32px. **Left: country rail**, a vertical list of 11 links (`#ho-so-<cc>`, alphabetical, body 16px), `position: sticky; top: calc(var(--tabbar-h) + 16px)`. The selected country has a `--subtle` background, `--primary` 700 text, a 3px `--primary` left bar and `aria-current="true"`. **Right: profile panel** (one white surface).
- *< 1024px*: no rail. Above the panel there is a labelled native `<select>` "Quốc gia", full width, 44px, with prev/next icon buttons (`aria-label` "Quốc gia trước: …" / "Quốc gia sau: …") on its right. Changing it navigates to `#ho-so-<cc>` with the current part kept.
- *Profile header*: h2 = country name (24/700), English name in `--muted` 400 beside it, and one small `--muted` line: "10 nguồn · 12 nhận định · truy cập 09/12/2026".
- *Sub-tabs* (one row, horizontal scroll inside itself on mobile): **Tóm lược · A. Nền tảng · B. Khám chữa bệnh · C. Bảo hiểm & tài chính · Mốc thời gian**. Each is a link to `#ho-so-<cc>[-<part>]`. Only the active part's content is in view.
- *Tóm lược* (default; the one-screen summary of a country): a divider list of 4 rows, each a grid `[180px label] [1fr content]`. The label is the block letter A/B/C/D in `--primary` 700 plus the name in small/600. The content is the headline (600) plus one supporting line in `--muted`: A `scope_vi`, B `regulators_vi`, C `model_vi`, D `status_vi` in full. D is short (≤ 455 chars), so it has no sub-tab and lives only here. Citation links follow each line. A–C rows end with a text link "Chi tiết →" to their sub-tab. Below that sits a group "Mốc gần nhất": the 3 most recent timeline events (date + text + citation) and a link "Xem đủ mốc thời gian →". Below 768px each row stacks (label line, then content).
- *A / B / C sub-tab*: (1) **Thông tin chính** as a `<dl>` grid `max-content 1fr` (stacked < 768px), with the fields from the schema (A: Văn bản chính, Phạm vi, Cơ quan ban hành, Sửa đổi/hợp nhất & hiệu lực; B: Luật trọng tâm, Cơ quan quản lý, Cơ sở & cấp phép, Quyền người bệnh & chuyển khám; C: Văn bản chính, Mô hình). (2) **C only, the money-flow diagram**: 4 columns "1 Nguồn tài chính → 2 Quỹ/cơ quan chi trả → 3 Cơ sở cung ứng → 4 Người bệnh". The column headers are small/600 with a 2px `--text` underline, and the nodes are a **divider list of plain text** in `--fs-small` (no boxed nodes). Teal 2px chevrons sit between columns at header height and are never scaled. An empty payer column shows the data text or the dashed-outline neutral note "Chưa xác định cơ quan chi trả riêng trong nguồn đã rà soát". Never invent a fund. Below 768px the columns stack with a ↓ between them. A mandatory caption follows: "Mô hình tóm lược dựa trên [BN-06, …]", with citation links. The accessible structure is an `<ol>` of the 4 stages. Then **Chế độ / chương trình (n)**: one closed `<details>` per scheme, with the summary "scheme name — financing model (first clause)" and a `<dl>` inside. (3) **Nhận định có trích dẫn (n)**: a divider list. Each item is the claim text (body) followed by its citation link (small). If the claim has an uncertainty note, a small `--muted` line "Lưu ý: …" follows. It turns `--warn` with the "?" glyph only when the claim's status is "chưa xác minh" or its grade is D. There are no boxed notes. (4) **Disclosure "Căn cứ pháp lý · n nguồn"** (closed), one divider-list item per source: code + official title (600), `title_vi` (`--muted`), then a meta line "Mức B — văn bản chính thức · [status tag if not in force] · truy cập DD/MM/YYYY". After that come the article reference, the excerpt (blockquote, 3px `--border-strong` left rule), the "Bản dịch tham khảo" label on translations, the official link (↗, domain in `--muted`) and "Mở trong thư viện nguồn →" (`#nguon-<id>`). The v1 grey block footer of chips is gone; its content lives here.
- *Mốc thời gian sub-tab*: a vertical divider list. Each item has a date (small/600 tabular, 104px column), an 8px dot on a 2px `--border` rail, the event text, `event_type` as small `--muted` text, and a citation. There is **one marker shape**: a solid `--primary` dot, hollow when `in_force_at_lock === false`, which also gets the "chưa hiệu lực" tag. A teal rule labelled "Mốc khóa dữ liệu 09/12/2026" sits at the lock date. There are no arrows between laws.
- Closing link "Tiếp: So sánh bảo hiểm & tài chính →".

**View 3 — So sánh bảo hiểm & tài chính** (one question across 11 countries)
- *Header* lead: "Đọc từng khía cạnh qua 11 quốc gia. Một nước có nhiều chế độ thì tách thành dòng con. Không ghi mức hưởng khi chưa xác minh điều kiện."
- *Aspect picker* (segmented toggle ≥ 1024px; labelled `<select>` "So sánh theo" below): **Cơ chế tài trợ chủ đạo** (default) · Cơ quan quản lý/chi trả · Nguồn tài chính · Đối tượng đủ điều kiện · Tiếp cận ngoại trú · Cơ sở tư nhân tham gia · Tất cả trường (≥ 1024px only).
- *Table* (white panel, caption): 4 columns: **Quốc gia** (160px; the country name, a link to `#ho-so-<cc>-bhyt`, printed only on the group's first row) · **Chế độ / chương trình** (240px, 600) · **[selected aspect]** (1fr, body) · **Căn cứ** (180px, citation links from `legal_basis_source_ids`). There is one `<tbody>` per country with a 1px `--border-strong` top edge, and scheme rows have 1px `--border` separators. Do not use rowspan (it broke print pagination in round 1); continuation rows carry an empty, visually hidden country cell. Null values show the inline amber "Chưa xác minh". The country `<th scope="rowgroup">` and the scheme `<th scope="row">` are kept. With 4 columns there is no horizontal scroll at ≥ 768px.
- *"Tất cả trường"*: the full 9-column table in its own `overflow-x:auto` wrapper (`tabindex="0"`, `role="region"`, labelled), with a sticky header and a sticky first column. It is the print layout too.
- *< 768px*: the same aspect `<select>`, then a divider list grouped by country: the country name (h3 look, link), then per scheme the scheme name (600), the aspect value and the citations. That is 11 short groups with no horizontal scroll.
- Order is alphabetical. There is no sort by any value. A footnote reads "Xem mọi trường của một nước: Hồ sơ quốc gia › C".
- Closing link "Tiếp: Thay đổi & chưa xác minh →".

**View 4 — Thay đổi pháp lý mới & điểm chưa xác minh** (two sub-tabs, never side by side)
- *Sub-tabs*: **Thay đổi pháp lý mới** (`#thay-doi`) · **Điểm chưa xác minh** (`#thay-doi-chua-xac-minh`). An optional labelled `<select>` "Quốc gia" (default "Tất cả 11 quốc gia") filters both lists. It is state, not a route.
- *Thay đổi pháp lý mới*: three groups in this order, each an h3 with a count and newest first. **Đã có hiệu lực** (đang hiệu lực and hiệu lực một phần; the partial one carries its tag). **Đã ban hành, chưa có hiệu lực**. **Chưa xác minh hiệu lực** (h3 with the amber "?"). Each item is a divider-list row in a grid `104px 160px 1fr`: date (small/600 tabular) · country name (link to the profile) · change text + citation link. No grade, and no status tag beyond what the group heading says. Below 768px the date and country form one small `--muted` line above the text.
- *Điểm chưa xác minh*: the lead "Đủ 11 quốc gia. Thiếu bản gốc không có nghĩa là quốc gia thiếu luật." follows, then **11 closed disclosures**, one per country, alphabetical. The summary shows the country name and "n điểm chưa xác minh" in `--warn` with "?". When n = 0 it shows "Không ghi nhận điểm tồn đọng" in `--muted` with no amber. The body has three small h3-look groups as divider lists: Điểm chưa xác minh (`unverified_vi`), URL không truy cập được (mono small, `overflow-wrap:anywhere`; items may be `{url,error}` objects or strings), Nguồn cần tìm tiếp. The open body has a 3px `--warn-border` left rule and no fill. No "thiếu luật" or "tốt hơn" wording.
- Closing link "Tiếp: Nguồn pháp lý →".

**View 5 — Nguồn pháp lý** (search first, details on demand)
- *Toolbar* (one `--subtle` band, `role="search"`, not sticky): row 1 has the **search** input (visible label "Tìm trong nguồn", placeholder "VD: 15/2023/QH15, JKN, Pasal 5", 44px, 16px text, debounced 200ms, diacritic-insensitive, flexible width), the **Quốc gia** select, and a secondary button **"Bộ lọc khác (n)"** (`aria-expanded`). It reveals a row with Trụ cột, Trạng thái pháp lý, Loại văn bản and Mức xác minh selects, all labelled. Row 2 holds the active-filter chips (removable `.tag` with ×; the accessible name includes the visible text, e.g. "Bỏ lọc Quốc gia: Singapore") plus "Xóa bộ lọc", and on the right the live count "Hiển thị 1–25 / 101 nguồn" (`aria-live="polite"`).
- *Export*: one secondary button **"Xuất dữ liệu"** (a `<details>` menu, right-aligned on the view header row) containing "Sao chép CSV", "Sao chép JSON", and in standalone only "Tải CSV", "Tải JSON". The copy status sits in a `role="status"` line. This view has no primary button.
- *Legend line* under the toolbar, small `--muted`: "Mức xác minh: **A** sơ cấp + lịch sử hiệu lực · **B** văn bản chính thức, chưa đủ lịch sử · **C** chỉ xác nhận cơ quan/tổ chức · **D** chưa tìm được nguồn tin cậy. Mức đánh giá độ chắc chắn của nguồn, không đánh giá quốc gia."
- *Table* (≥ 1024px, white panel, caption), 6 columns: **Mã** (mono small, 88px) · **Văn bản** (official title 600 + `title_vi` `--muted` below, 1fr) · **Ban hành / Hiệu lực** (small tabular, 2 lines) · **Trạng thái** (text; amber tag for chưa xác minh) · **Mức** (grade tag) · **[expand]** (44px icon button, `aria-expanded`, "Chi tiết VN-02"). Instrument type, number, authority, version, amendments, language, article, excerpt, translation note, grade reason, URLs and accessed date move to the expanded row: a 2-column `<dl>` in small text, then the excerpt and links. The header is sticky inside the panel; rows have `--border` separators and `--subtle` hover. Order is country (alphabetical by Vietnamese name), then `source_id`.
- *Pagination*: 25 rows per page. Below the table sit "‹ Trước · Trang 2 / 5 · Sau ›" plus page-number buttons (44px). Changing page scrolls to the table top. Filters reset to page 1. Citation jumps compute the page (see §5).
- *< 1024px*: each row becomes a divider-list item. Line 1 holds the code (mono) and, on the right, the grade tag plus status if not in force. Then come the title (600), `title_vi` (`--muted`) and "Hiệu lực DD/MM/YYYY", with a "Chi tiết" disclosure. The rule is 25 per page there too, so a phone never renders 101 cards.
- *Empty state*: "Không có nguồn khớp bộ lọc hiện tại." with a "Xóa bộ lọc" secondary button. *Error state* (DATA missing or invalid): a `role="alert"` panel with a `--warn-border` left rule, "Không tải được dữ liệu nguồn (data.js).", and the technical hint in mono. It appears in every view.

### 7. Mobile patterns that shorten the page (< 768px unless stated)
1. One view at a time, plus the bottom tab bar, so the overview no longer sits on top of 4 other sections.
2. Compact masthead outside Tổng quan (wordmark + 18px title only).
3. Overview matrix becomes a pillar toggle plus 11 one-line rows (about 3× shorter than 11 three-field cards).
4. Profiles show one part at a time; D is folded into Tóm lược; schemes and "Căn cứ" stay closed.
5. Comparison shows one aspect at a time, as 11 short groups.
6. Changes and unverified points are separate sub-tabs, and unverified points are 11 closed rows.
7. The library is paginated at 25 with details closed.
8. There is no horizontal page scroll at 360/400px. Tab and sub-tab rows scroll inside themselves. Flex/grid children holding text or tables get `min-width: 0`.
9. Touch targets are ≥ 44px on `pointer: coarse` (tabs, sub-tabs, toggles, selects, expand buttons, pagination, filter-chip ×), with ≥ 8px between targets.

### 8. Print (A4 landscape, standalone copy)
- All views print **in order 1 → 5**, each starting on a new page with its h2. `.view[hidden] { display: block !important; }` in print, plus `beforeprint` JS: render all 11 profiles, each with **every part** (Tóm lược is skipped in print because A/B/C/Mốc repeat it; D prints as its own short block after C), one page break per country, all `<details>` opened (restored on `afterprint`), the comparison as the full 9-column table, and the library with **all** rows matching current filters (pagination off) preceded by "Bộ lọc đang áp dụng: … (n/N nguồn)".
- Hidden in print: both navs, the bottom bar, sub-tab rows, the country rail/select, the toolbar, pagination, the aspect picker, export and print buttons, "Tiếp:" links and the pillar toggle (the full matrix table prints at every width).
- Kept from round 1: `@page { size: A4 landscape; margin: 12mm 12mm 14mm; }`, `html { font-size: 9.5pt }`, tables `table-layout: fixed` 8.5pt with repeating `thead`, `break-inside: avoid` on rows/items, `overflow-wrap: anywhere`, the library's `a[href^="http"]::after { content: " " attr(href) }` in mono 7.5pt, and the comparison widths (country 8%, scheme 10%, 6 fields ≈ 11%, basis 16%). Grades print as letters, so no border-style encoding is needed.

### 9. Charts and data views: what is allowed
- Allowed: the matrix table, comparison table, timeline list, the money-flow text diagram, KPI numbers computed from data, and legend counts.
- Not allowed: radar charts, scores, maps/choropleths, colour scales across countries, Sankey widths, red/green (the palette has no success/danger token; do not add one), per-country colours, and the categorical series palette from the `chart` domain.

### 10. UX rules that apply (ui-ux-pro-max `ux` domain)
- [critical c1] Text ≥ 4.5:1 (target 7:1); UI parts ≥ 3:1. Proven by §12.
- [critical c2] One saturated brand colour (navy, S 0.60) on neutrals; teal only for links and focus.
- [critical a2] Meaning never by colour alone: active tab = bar + weight + `aria-current`; status = glyph + text; grade = letter; unverified = "?" + text "Chưa xác minh".
- [critical a1] Semantic HTML: `header/nav/main/section/table/caption/th scope/details/summary/button/label`. A skip link "Bỏ qua đến nội dung" focuses the active view's heading. Icon-only buttons have Vietnamese `aria-label`s.
- [critical i1/i2] 44px targets on touch; hover / `:focus-visible` (`--ring`) / active / disabled on every control.
- [critical l2] Mobile-first at 360/768/1280; single column under 768 (rail/two-column patterns start at 1024).
- [high n1] Navigation shows where you are, at both levels (view tab, sub-tab or country).
- [medium n2] Mobile bottom tab bar with 5 icon + label cells.
- [medium n3] Filters keep state per session, show removable chips with clear-all, and give a live result count.
- [high d1] Tables: sticky header inside the panel, row separators, hover, pagination (library), tabular right-aligned counts, top-aligned multi-line cells, left-aligned text.
- [high l3] One primary action per view at most. Forward movement is a quiet "Tiếp:" text link.
- [medium l4] Density by task: summary views breathe (32px between groups); the library is compact (14px rows, 8px gaps).
- [high t1/t2/t3] Body 16px, 14px only in tables/meta (the floor); hierarchy by size → weight → colour; prose ≤ 70ch.
- [medium i4/i5] Empty states offer "Xóa bộ lọc"; the data error says what failed and names the file.
- [medium m1/m2] Disclosures ≤ 150ms opacity; no view-switch animation (instant, so nothing is left at opacity 0); smooth scroll only under `prefers-reduced-motion: no-preference`.
- [medium w1] Short Vietnamese copy, verb-first buttons ("Sao chép CSV", "Xóa bộ lọc"), and the same term for the same thing everywhere ("Nguồn pháp lý", "Chưa xác minh", "Mức xác minh").

### 11. What to remove or merge vs v1 (for the auditor and builder)
| # | v1 element | Round 2 |
|---|---|---|
| 1 | One long page with 5 stacked sections | 5 hash-routed views, one visible (§5) |
| 2 | Sticky nav with navy number tiles; section number tiles beside every h2 | Plain-label top tabs (≥ 768) / bottom tab bar (< 768); no number tiles anywhere |
| 3 | Lead paragraph in masthead + full masthead on every screen | Counts lead moves into View 1 header; compact masthead outside Tổng quan and on mobile |
| 4 | Tally panel: 3 boxed groups, 13 numbers, P1/P2/P3 rows, grade tiles, 5 status chips | 3 KPIs; breakdowns move into the closed "Chú giải & thống kê nguồn" disclosure |
| 5 | Country cards (code tile, EN name, counts, grade-badge counts, "Xem hồ sơ") | Name + "n nguồn" link tiles |
| 6 | Matrix cells with grey mono source chips, grade badges, status chips; pillar colour rules + pillar tags in headers | Label + "year · code links"; only the amber "Chưa xác minh" interrupts; plain headers |
| 7 | 3 legend panels (grades, status, 11 type tags) under the matrix | One closed disclosure (View 1) + one legend line (View 5) |
| 8 | 4 pillar hues + soft fills, coloured block letters and tags | Removed; navy letters A–D + text names |
| 9 | Grade badges: 4 fills + solid/double/dashed/dotted-hatch borders, everywhere | Letter in the one neutral `.tag` (D amber), only in the library and "Căn cứ" |
| 10 | 5 coloured status pills with glyphs on every source | Silent when in force; neutral tag + glyph otherwise; amber tag only for chưa xác minh |
| 11 | Block footer band of source chips + status + grade per source | Merged into the "Căn cứ pháp lý · n nguồn" disclosure |
| 12 | Amber "Lưu ý" boxes under claims | Muted "Lưu ý:" line; amber only for unverified/grade-D claims |
| 13 | Full profile (A, B, C, D, schemes, claims) stacked + sticky timeline aside | Sub-tabs Tóm lược / A / B / C / Mốc thời gian; D folded into Tóm lược |
| 14 | 11 wrapping country buttons + prev/next | Sticky country rail (≥ 1024) / select + prev/next (< 1024) |
| 15 | Boxed money-flow nodes | Plain text divider lists under numbered column headers |
| 16 | Scheme cards fully expanded | Closed disclosures, one per scheme |
| 17 | S3 9-column scrolling table / accordion cards on mobile | Aspect picker, 4-column table; 9 columns only in "Tất cả trường" (≥ 1024) and print |
| 18 | S4 two columns side by side, all panels amber | Two sub-tabs; 11 closed rows; amber only on counts and the open rule |
| 19 | Timeline with 6 glyph shapes | One dot (hollow = not yet in force) + event type as text |
| 20 | Library toolbar: search + 5 selects + 3 export buttons visible; 9 columns; 101 rows at once | Search + country + "Bộ lọc khác (n)"; one "Xuất dữ liệu" menu; 6 columns; 25 per page |
| 21 | Code tiles (BN, KH…) beside every country name | Removed; codes appear only in the library's Mã column and in citations |
| 22 | Mono for every citation chip | Body-font underlined teal text; mono only for the Mã column and URLs |
| 23 | ~60 colour roles, 8 type sizes, 4 radii, shadow | 15 roles, 5 sizes (14px floor), 2 radii, no shadow |
| 24 | Profile/Library separate `--zebra` and `--row-hover` | One `--subtle` for header, hover, selection and flash; no zebra |

Keep from v1: all data rendering rules (everything from `window.DATA`, counts computed at runtime, never blank, never invented), the citation → library anchoring, the comparison "no rowspan" print fix, the Artifact contract (no doctype/html/head/body, title + viewport-fit meta, safe-area gutters, iframe-only copy buttons, plain hashes), `lang="vi"`, the skip link, the live regions, keyboard-scrollable wrappers, the forced-colours focus fallback, and the empty `data:,` favicon.

### 12. Contrast proof (exact tokens in §3)
- `python "C:\Users\ADMIN\.claude\skills\ui-ux-pro-max\scripts\contrast.py" --check bg=#F5F7FA surface=#FFFFFF text=#0E1B2C muted=#475467 border=#D3DAE3 primary=#1B3A6B on_primary=#FFFFFF accent=#0B7268 dark_bg=#0D1520 dark_surface=#16222F dark_text=#E6EDF5 dark_primary=#8EB4F0` gives **0 FAIL, 0 WARN, exit 0**. Values: text/bg 16.15, text/surface 17.33, muted/bg 7.16, on-primary/primary 11.27, accent/bg 5.40, dark text/bg 15.54, dark primary/surface 7.62. Vibrancy: primary S 0.60, accent S 0.82, hue gap 43°.
- `python .ui-pipeline/contrast_proof.py` (rewritten for the 15 roles) runs the check above plus **70 role pairs** (35 light + 35 dark, covering every text role on every background it may sit on, plus meaningful UI edges and hairlines). Result: **0 FAIL, exit 0**. The lowest light text pair is the teal link on `--subtle`, at 5.11:1. Every amber text pair is ≥ 5.99:1 (`--warn` on `--subtle`). The lowest UI pair is `--border-strong` on `--subtle`, at 3.22:1. The lowest dark text pair is muted on warn-soft, at 6.50:1.

## Files changed
- `.ui-pipeline/1-design.md`: this round-2 design (supersedes `.ui-pipeline/v1/1-design.md`).
- `.ui-pipeline/contrast_proof.py`: rewritten for the 15-role token set (light + dark), 70 pairs, exits 0.
- `DESIGN.md`: updated to the round-2 language (15 colour roles, 5 type scales, 2 radii, view-based layout). Lint is clean of errors, and the dtcg export emits every populated category.

## Open issues for later stages
- [2 audit] Map every row of the §11 table to concrete selectors and functions in `index.html` (e.g. the tally panel, `.cgrid`, `.matrix`, `.legend`, `.pblock-foot`, `.uv`, library toolbar). Flag any v1 behaviour that the view router breaks: the IntersectionObserver/scroll-based active-nav logic, `scroll-margin-top`, and citation jumps that assume a visible library.
- [3b builder] Replace every `--grade-*`, `--st-*`, `--pillar-*`, `--surface-2`, `--zebra`, `--row-hover`, `--primary-soft`, `--accent-soft`, `--warn-strong`, `--fs-meta`/`--fs-table`/`--fs-h4`/`--fs-stat` and `--shadow-1` reference with the §3 roles. No raw hex in components.
- [3b builder] Implement the router exactly as in the §5 table, including legacy redirects and `replaceState` for `#ho-so`. Render a view's DOM lazily on first visit if that is simpler, but `beforeprint` must render all views and all 11 profiles.
- [3b builder] The overview matrix must fit 1200px at 4 columns. If a long label (e.g. TH/MY bhyt) forces more than 4 lines, allow wrapping; do not truncate legal titles.
- [3b builder] Bottom tab bar: confirm that the last row of every view clears the bar at 360px with the iOS safe area (`env(safe-area-inset-bottom)`). `<select>`s and inputs need 16px text, so iOS does not zoom.
- [5 qa] Re-run `python .ui-pipeline/contrast_proof.py` after any token edit. Test back/forward across views and sub-tabs, citation jumps from every view (including the page computation with filters active), focus moving to the view heading, `aria-current` at both levels, and the skip link with views. Check that the print PDF contains all 5 views, 11 profiles with A/B/C/D/Mốc, the 9-column comparison, and all library URLs. Check Vietnamese diacritics on the compact title at 360px.
