# Stage 1 — Design system
Status: DONE

## Summary
New product, so there is no existing UI to capture. The system was built from ui-ux-pro-max. The matched product type is Corporate / legal / government, with dashboard and healthcare as alternatives. The style is Minimalism / Swiss, adapted into a quiet scientific-legal report: navy for structure, teal for interaction and flow, amber only for evidence gaps. The palette is custom navy + teal, tuned from the Corporate Slate and Healthcare Calm Teal palettes. Body font is Source Sans 3 (vietnamese: yes) with a full system fallback, so the offline single-file build still renders correctly. Grades A/B/C/D, legal-status chips and the four pillar colors are designed to signal evidence quality and topic, never a ranking of countries. All tokens pass `contrast.py --check` (light + dark). 74 component pairs pass in `.ui-pipeline/contrast_proof.py`, which exits 0.

## Decisions

### 1. Style: "Swiss report", flat, bordered, dense-but-calm
- Strict grid, strong type hierarchy, one saturated brand color (navy) plus one accent (teal), neutrals everywhere else. No gradients, no decorative imagery, no illustrations, no logo graphic (the wordmark is the text "Viện Gút" in 700 weight). Reason: the user asked for a scientific-legal report for leadership, and §6 bans decorative images.
- Depth comes from tinted page + white card + 1px border. Shadow is at most `--shadow-1`, on sticky bars only.
- **Pitfalls of this style, and the guard for each:**
  - *Grey-on-grey fade.* Muted text is `--muted` #475467 (≥ 6.7:1 on every surface). Never go lighter. No `opacity` on text.
  - *Wall of tables.* Every section opens with a 1-2 line lead (≤ 72ch). Each table has a caption naming its source basis, and section headings come with a number ("1", "2"...).
  - *Color creep into ranking.* Matrix and comparison cells stay white. Color lives only in badges, chips, pillar rules and focus/links (see §4).
  - *Over-badging.* A cell shows at most 1 grade badge + its source codes. The legal-status chip appears in profile block footers and in the library, not inside every matrix cell. In a matrix cell, status shows only if it is not "đang hiệu lực".

### 2. Font import (optional, one family) and stacks
```html
<!-- Optional. The page must look right without it (offline build). -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&display=swap" rel="stylesheet">
```
- `--font-sans: "Source Sans 3", "Noto Sans", "Segoe UI", system-ui, -apple-system, "Helvetica Neue", Roboto, Arial, sans-serif;` Every family in this stack ships Vietnamese glyphs. Segoe UI covers Windows offline.
- `--font-mono: ui-monospace, "Cascadia Mono", Consolas, "SFMono-Regular", Menlo, monospace;` Use it only for ASCII source codes (`VN-01`), instrument numbers and URLs, never for Vietnamese prose.
- The UPPERCASE Vietnamese title (PHÁP LUẬT Y TẾ…) needs line-height ≥ 1.25 and no `overflow:hidden` on its container, so stacked marks (Ệ, Ở, Ữ) are not clipped. Write the title in uppercase in the source text rather than with `text-transform`, so copy/search keeps the casing from the spec.
- Numbers, dates and counts use `font-variant-numeric: tabular-nums`. Date format is `DD/MM/YYYY` everywhere, as in the spec metadata line.

### 3. Tokens: paste-ready `:root` block (light default, dark opt-in)
Light is the default and the user's explicit requirement. Dark is defined but applies only via `data-theme="dark"`, which is never automatic (see Open issues). Print always forces light.

```css
:root {
  color-scheme: light;
  /* neutrals */
  --bg: #F5F7FA;            /* page: very light grey */
  --surface: #FFFFFF;       /* cards, tables */
  --surface-2: #EDF1F5;     /* table header, sunken panels, expired chip */
  --zebra: #F8FAFC;         /* alternate table rows */
  --row-hover: #EEF3F9;
  --text: #0E1B2C;          /* navy-black, 16-17:1 */
  --muted: #475467;         /* secondary text, ≥ 6.7:1 on all surfaces */
  --border: #D3DAE3;        /* hairlines, card edges (decorative) */
  --border-strong: #7B8796; /* inputs, table header rule, meaningful outlines (≥ 3:1) */

  /* brand */
  --primary: #1B3A6B;       /* navy: headings accents, primary button, active nav */
  --primary-hover: #13294D;
  --primary-soft: #E7EDF6;
  --on-primary: #FFFFFF;
  --accent: #0B7268;        /* teal: links, focus, active filter, flow arrows, lock-date marker */
  --accent-hover: #085A52;
  --accent-soft: #E2F2F0;
  --on-accent: #FFFFFF;
  --focus: #0B7268;

  /* amber = evidence gap / unverified ONLY */
  --warn: #8A4B00;          /* amber text on white/bg */
  --warn-strong: #7A4300;   /* amber text on --warn-soft */
  --warn-soft: #FDF1DC;
  --warn-border: #B86E00;

  /* verification grades (evidence quality, not country quality) */
  --grade-a-fg: #13294D; --grade-a-bg: #E7EDF6; --grade-a-border: #1B3A6B; /* solid  */
  --grade-b-fg: #075049; --grade-b-bg: #E2F2F0; --grade-b-border: #0B7268; /* double */
  --grade-c-fg: #7A4300; --grade-c-bg: #FDF1DC; --grade-c-border: #B86E00; /* dashed */
  --grade-d-fg: #7A4300; --grade-d-bg: #FFFFFF; --grade-d-border: #B86E00; /* dotted + hatch */

  /* legal status chips (glyph + text; only "chưa xác minh" is amber) */
  --st-inforce-fg: #13294D;  --st-inforce-bg: #E7EDF6;  --st-inforce-border: #1B3A6B;
  --st-partial-fg: #13294D;  --st-partial-bg: #FFFFFF;  --st-partial-border: #1B3A6B;
  --st-notyet-fg: #334155;   --st-notyet-bg: #FFFFFF;   --st-notyet-border: #7B8796;  /* dashed */
  --st-expired-fg: #475467;  --st-expired-bg: #EDF1F5;  --st-expired-border: #7B8796;
  --st-unverified-fg: #7A4300; --st-unverified-bg: #FDF1DC; --st-unverified-border: #B86E00;

  /* pillar identity: equal lightness, distinct hue, never a scale */
  --pillar-nen-tang: #34508F; --pillar-nen-tang-soft: #E9EDF6; /* 1 · Luật y tế nền tảng */
  --pillar-kcb: #106587;      --pillar-kcb-soft: #E2F0F5;      /* 2 · Khám chữa bệnh */
  --pillar-bhyt: #5E4BA0;     --pillar-bhyt-soft: #EEEBF7;     /* 3 · Bảo hiểm & tài chính y tế */
  --pillar-bmt: #85407A;      --pillar-bmt-soft: #F5EAF2;      /* 4 · Bệnh mạn tính / CSSKBĐ */

  /* type */
  --font-sans: "Source Sans 3", "Noto Sans", "Segoe UI", system-ui, -apple-system, "Helvetica Neue", Roboto, Arial, sans-serif;
  --font-mono: ui-monospace, "Cascadia Mono", Consolas, "SFMono-Regular", Menlo, monospace;
  --fs-display: clamp(1.625rem, 1.2rem + 1.6vw, 2.125rem); /* 26→34px, lh 1.25, 700 */
  --fs-h2: 1.5rem;     /* 24px, lh 1.3, 700 */
  --fs-h3: 1.1875rem;  /* 19px, lh 1.35, 600 */
  --fs-h4: 1rem;       /* 16px, lh 1.4, 600 */
  --fs-body: 1rem;     /* 16px, lh 1.6 */
  --fs-table: 0.875rem;/* 14px, lh 1.5 — dense tables only */
  --fs-meta: 0.8125rem;/* 13px, lh 1.45 — metadata, captions, badges. Floor. */
  --fs-stat: 1.75rem;  /* 28px, lh 1.1, 700, tabular-nums */
  --lh-tight: 1.25; --lh-head: 1.3; --lh-body: 1.6; --lh-table: 1.5;

  /* space: 4/8 scale */
  --s-1: 4px; --s-2: 8px; --s-3: 12px; --s-4: 16px; --s-5: 24px; --s-6: 32px; --s-7: 48px; --s-8: 64px;
  --gutter: 16px;            /* mobile side gutter; 24px ≥ 768px; 32px ≥ 1280px */
  --content-max: 1280px;
  --prose-max: 72ch;

  /* shape & depth */
  --radius-sm: 4px;   /* grade badges, source-code chips, inputs */
  --radius-md: 6px;   /* cards, buttons, flow nodes */
  --radius-lg: 10px;  /* section panels */
  --radius-pill: 999px; /* legal-status chips, filter chips */
  --shadow-1: 0 1px 2px rgb(14 27 44 / .06), 0 2px 8px rgb(14 27 44 / .05);
  --ring: 0 0 0 2px var(--surface), 0 0 0 4px var(--focus);
}

:root[data-theme="dark"] {
  color-scheme: dark;
  --bg: #0D1520; --surface: #16222F; --surface-2: #1D2B3B; --zebra: #192634; --row-hover: #1D2B3B;
  --text: #E6EDF5; --muted: #A7B3C2; --border: #2C3B4D; --border-strong: #6B7A8C;
  --primary: #8EB4F0; --primary-hover: #B3CDF5; --primary-soft: #1E3354; --on-primary: #0D1520;
  --accent: #5CCFC0; --accent-hover: #86DDD2; --accent-soft: #12352F; --on-accent: #0D1520; --focus: #5CCFC0;
  --warn: #F0B35A; --warn-strong: #F5C77E; --warn-soft: #3A2A10; --warn-border: #C98A2E;
  --grade-a-fg: #C9DAF6; --grade-a-bg: #1E3354; --grade-a-border: #6F96D6;
  --grade-b-fg: #A8E6DE; --grade-b-bg: #12352F; --grade-b-border: #3DB3A5;
  --grade-c-fg: #F5C77E; --grade-c-bg: #3A2A10; --grade-c-border: #C98A2E;
  --grade-d-fg: #F5C77E; --grade-d-bg: #16222F; --grade-d-border: #C98A2E;
  --st-inforce-fg: #C9DAF6; --st-inforce-bg: #1E3354; --st-inforce-border: #6F96D6;
  --st-partial-fg: #C9DAF6; --st-partial-bg: #16222F; --st-partial-border: #6F96D6;
  --st-notyet-fg: #CBD5E1;  --st-notyet-bg: #16222F;  --st-notyet-border: #6B7A8C;
  --st-expired-fg: #A7B3C2; --st-expired-bg: #1D2B3B; --st-expired-border: #6B7A8C;
  --st-unverified-fg: #F5C77E; --st-unverified-bg: #3A2A10; --st-unverified-border: #C98A2E;
  --pillar-nen-tang: #9DB1E8; --pillar-nen-tang-soft: #1F2B47;
  --pillar-kcb: #7CC6E2;      --pillar-kcb-soft: #13303C;
  --pillar-bhyt: #B7A8EC;     --pillar-bhyt-soft: #272347;
  --pillar-bmt: #E3A2D3;      --pillar-bmt-soft: #35203A;
  --shadow-1: none;
}
```
Body baseline: `body { background: var(--bg); color: var(--text); font: 400 var(--fs-body)/var(--lh-body) var(--font-sans); }`. Headings 700 (h1, h2) and 600 (h3, h4), in `--text`. A section h2 may carry a navy number tile. Links: `--accent`, underline always (1px, offset 2px), hover `--accent-hover`. External links end with an inline ↗ SVG and `rel="noopener"`. Show the URL's domain in `--muted` mono next to the link text in the library.

### 4. Semantic components (meaning never by color alone)
- **Grade badge** (`.grade`): a 22×22px square tile (`--radius-sm`), 1.5px border, letter in 700 `--fs-meta` + `aria-label="Mức xác minh A: đã đối chiếu nguồn sơ cấp và lịch sử hiệu lực"`, and a `title` tooltip with the definition. The border **style** encodes the grade, so it survives grayscale print: A `1.5px solid`, B `3px double`, C `1.5px dashed`, D `dotted` + 45° hatch `repeating-linear-gradient(45deg, transparent 0 3px, var(--warn-soft) 3px 5px)`. In legends and the library, the tile is followed by a short label: A "Sơ cấp + lịch sử hiệu lực", B "Văn bản chính thức, chưa đủ lịch sử", C "Chỉ có xác nhận cơ quan/tổ chức", D "Chưa tìm được nguồn tin cậy". Copy for the legend: "Mức xác minh đánh giá **độ chắc chắn của nguồn**, không đánh giá hệ thống y tế hay quốc gia."
- **Legal-status chip** (`.status`): pill, 1px border, 16px inline SVG glyph + Vietnamese text. Glyphs: đang hiệu lực = filled circle; hiệu lực một phần = half-filled circle; chưa hiệu lực = clock (border dashed); hết hiệu lực = circle-slash; chưa xác minh = question mark in circle (amber). Never use line-through on titles of expired instruments.
- **Source-code chip** (`.src`): `--font-mono` 600 `--fs-meta`, `--surface-2` bg, `--radius-sm`, text `--text`. Citation format `[VN-02, Điều 2]`. It links to `#src-VN-02` in the library. On focus/hover it shows the accent ring.
- **Pillar marker**: a 4px left rule (cards) or 3px top rule (table column headers) in `--pillar-*`, plus a tag "1 · Nền tảng" (`--pillar-*` text on `--pillar-*-soft`). Pillars are always labeled in text, and the numbers 1-4 follow the order of the spec, not importance.
- **Instrument-type tag**: neutral outline tag (`--border-strong`, `--muted` text) with the full Vietnamese type name from the schema enum. No color per type.
- **"Chưa xác minh" placeholder**: any null field renders the amber `.status--unverified` chip or the inline text "Chưa xác minh" in `--warn` with the ? glyph. Never a blank cell, never "—" alone.
- **Buttons**: primary (navy fill), secondary (white, 1px `--border-strong`, navy text), ghost (text-only `--accent`). Height 40px desktop / 44px touch, `--radius-md`, label 600. States: hover darkens (`--primary-hover`, or `--surface-2` for secondary); active `translateY(1px)`; `:focus-visible` uses `--ring`; disabled uses `--surface-2` bg, `--muted` label, `--border` edge and `cursor:not-allowed`. Never use opacity for disabled, so the label keeps ≥ 6.7:1.
- **Filter chip (active filter)**: `--accent-soft` bg, `--grade-b-fg` text, × button with `aria-label="Bỏ lọc: <value>"`.
- **Icons**: inline SVG only (no icon CDN), 16/20px, stroke 1.75, `currentColor`, `aria-hidden="true"` when next to text.

### 5. Layout: global
- Container `max-width: var(--content-max)`, side gutters 16 / 24 / 32px at <768 / ≥768 / ≥1280. 12-column CSS grid, 24px column gap on desktop. Prose blocks are capped at `--prose-max`.
- **Masthead** (not sticky): "Viện Gút" wordmark text (`--fs-meta` 700 uppercase letter-spacing .06em `--primary`), then the h1 title, the subtitle in `--muted` 19px, and the metadata line "Viện Gút | Nghiên cứu so sánh pháp luật | Mốc cập nhật thực tế: 09/12/2026" in `--fs-meta`. To the right on desktop (below on mobile): a "In / Lưu PDF" secondary button.
- **Sticky section nav** (`position: sticky; top: 0`, `--surface` + bottom border + `--shadow-1`): 5 anchor links "1 Tổng quan · 2 Hồ sơ quốc gia · 3 So sánh BH & tài chính · 4 Thay đổi & chưa xác minh · 5 Thư viện nguồn". The active link gets a navy 2px underline + `aria-current="true"` (via IntersectionObserver). Below 768px the nav scrolls horizontally inside itself (`overflow-x:auto`, scroll-snap); the page never does. `scroll-margin-top` on sections = nav height + 8px.
- Section rhythm: 64px between sections (48px mobile), 24px between blocks, 8-12px inside blocks. Each section has an h2 with a number tile, a ≤ 2-line lead in `--muted`, then content.

### 6. Layout pattern per screen
**S1 — Tổng quan khu vực**
- *Stat row* (computed from `window.DATA`, never typed): 4-6 tiles in `repeat(auto-fit, minmax(160px,1fr))`: total instruments, by grade A/B/C/D (each tile shows its badge), by legal status, number of countries = 11. Tiles are white cards with a 28px tabular number and a label. The caption says "Tính từ thư viện nguồn, mốc 09/12/2026". Tiles do not use colored backgrounds.
- *Country grid* (replaces the map; caption: "Không vẽ bản đồ do chưa có dữ liệu biên giới đáng tin cậy ngoại tuyến"): `repeat(auto-fill, minmax(220px,1fr))`, which gives 5-6 columns on desktop, 2 at 360-767px, and 1 below 360. All cards are equal in size and order is alphabetical by `country_name_vi`, stated in the caption. Card contents: 2-letter code tile (mono, navy-soft), Vietnamese and English names, "n văn bản · n nhận định", a row of grade badges with counts (e.g. A 2 B 3 C 1), and a link "Xem hồ sơ →" that sets the profile selector. No fill colors encode anything.
- *Matrix 11 × 3*: a real `<table>` with caption, `<th scope="col">` per pillar (3px top rule in the pillar color + pillar tag), and `<th scope="row">` country. Sticky header + sticky first column inside a `.table-wrap { overflow-x:auto }`. Cell: instrument label (600, 14px), year (muted, tabular), source chips, grade badge; status chip only when not in force. Empty data shows "Chưa xác minh". Cells are white with zebra rows. Below 768px each country becomes a card with a `<dl>` of the 3 pillars (no horizontal scroll).
- *Legends* (3 compact columns, stacked on mobile): Mức xác minh A-D, Trạng thái pháp lý (5 chips), Loại văn bản (enum list). Placed directly under the matrix, with the line "không phải xếp hạng quốc gia".

**S2 — Hồ sơ quốc gia**
- *Selector*: ≥ 768px a wrapping row of 11 toggle buttons (`aria-pressed`, the selected one navy-filled) plus prev/next arrows. Below 768px a labeled native `<select>` ("Chọn quốc gia"). The state syncs with `location.hash` (`#ho-so-VN`).
- *Profile header*: country name h3 (24px), English name, accessed date, counts, and the line "Cùng một khuôn mẫu cho 11 quốc gia".
- *Body grid* ≥ 1024px: main 8/12 + aside 4/12. Main holds block cards in order A Luật y tế nền tảng → B Khám chữa bệnh → C Bảo hiểm & tài chính y tế → D Bệnh mạn tính / CSSKBĐ (only shows "Có căn cứ…" or "Chưa tìm thấy trong phạm vi rà soát"). Aside holds the timeline, sticky at `top: nav + 16px` with internal scroll only if taller than the viewport. Below 1024px everything is a single column and the timeline comes after block D.
- *Block card*: pillar left rule; header = pillar tag + h4; body = `<dl>` in 2 columns (`grid-template-columns: max-content 1fr` desktop, stacked on mobile) for Tên/Số hiệu/Phạm vi/Cơ quan ban hành/Sửa đổi-hợp nhất/Hiệu lực; claims as a list, each ending in a citation chip. Footer row (`--surface-2`, `--fs-meta`): "Mã nguồn" chips · status chip · grade badge · "Truy cập DD/MM/YYYY". Then `<details>` "Xem căn cứ pháp lý": excerpt in a blockquote with a 3px `--border-strong` left rule, article reference, a "Bản dịch tham khảo" label on any Vietnamese translation, unresolved issues in an amber note, and an official URL link with domain.
- *Money-flow diagram* (inside block C): 4 labeled columns "Nguồn tài chính → Quỹ/cơ quan chi trả → Cơ sở cung ứng → Người bệnh". Nodes are white cards (1px `--border`, `--radius-md`, 14px text), stacked in their column. Connectors are teal 2px chevron arrows between columns (CSS/inline SVG). Arrow thickness is never scaled, because there is no quantitative flow (not a Sankey). If the payer column is empty in the data, render a dashed neutral node with the text from data or "Chưa xác định cơ quan chi trả riêng trong nguồn đã rà soát". Never invent a fund. Below 768px the columns stack vertically with ↓ arrows. A mandatory caption under the diagram reads "Mô hình tóm lược dựa trên [ID-04, …]" with linked source chips. Accessible fallback: the whole diagram is an `<ol>` of the 4 stages with nested `<ul>` nodes, styled into columns.
- *Timeline*: vertical list. Date column (tabular, 600, `--fs-meta`) + 16px glyph marker on a 2px `--border` rail + event text + source chip. Glyph per `event_type`: ban hành = filled diamond, công bố = square, có hiệu lực = filled circle, sửa đổi = pencil, phán quyết = scales, hết hiệu lực = circle-slash. All glyphs are navy/slate. Events with `in_force_at_lock: false` get a hollow marker + "chưa hiệu lực" chip. A teal horizontal marker labeled "Mốc khóa dữ liệu 09/12/2026" sits at the lock date. No arrows between laws (spec: no hierarchy arrows without basis).

**S3 — So sánh bảo hiểm & tài chính**
- One `<table>` with caption. Columns: Quốc gia · Chế độ/chương trình · Cơ chế tài trợ chủ đạo · Cơ quan quản lý/chi trả · Nguồn tài chính · Đối tượng đủ điều kiện · Tiếp cận ngoại trú · Cơ sở tư nhân tham gia · Căn cứ pháp lý (source chips + grade). One `<tbody>` per country: the country `<th scope="rowgroup">` spans its scheme rows, and scheme sub-rows are prefixed with ↳ and indented 12px. Group separator is a 2px `--border-strong` top border on each tbody.
- ≥ 1024px: sticky header + sticky first 2 columns, horizontal scroll inside `.table-wrap` (with a visible "Cuộn ngang để xem thêm cột" hint and edge shadow), `--fs-table`, top-aligned cells, column min-widths 140-220px. Below 1024px: one accordion card per country, each scheme a sub-card with a `<dl>`, the first country open. Never state benefit rates unless the data has them with conditions (data rule; the design reserves no "rate" column).
- No ranking sort by default; order matches the S1 grid order. Sorting is allowed only alphabetically.

**S4 — Thay đổi pháp lý mới & điểm chưa xác minh**
- Two-column ≥ 1024px (stacked below):
  - Left: "Thay đổi đã xác minh". Two sub-lists, "Đã có hiệu lực" and "Đã ban hành, chưa có hiệu lực", each newest first. Item: date (tabular 600) · country code tile · change text · status chip · grade · source chips. The not-yet-in-force list uses the dashed clock chip.
  - Right: "Điểm chưa xác minh". All 11 countries are always listed, with no country dropped. Each country is a panel with a 4px `--warn-border` left rule and `--warn-soft` header strip containing the ? glyph. Content: unverified items, inaccessible URLs (mono, `overflow-wrap:anywhere`), next sources. A country with nothing logged shows neutral text "Nhật ký rà soát không ghi nhận điểm tồn đọng" (no amber).
- Do not add any "thiếu luật"/"tốt hơn" language or icons.

**S5 — Thư viện nguồn**
- *Toolbar* (a sticky sub-bar under the nav while the section is in view, on desktop only): search input (visible label "Tìm trong thư viện nguồn", placeholder example "VD: 15/2023/QH15, JKN, Pasal 5", debounced 200ms), then 5 labeled `<select>` filters (Quốc gia, Trụ cột, Trạng thái pháp lý, Loại văn bản, Mức xác minh) in a wrapping flex row. The row below holds active-filter chips + "Xóa bộ lọc", and the result count "Hiển thị n / N nguồn" (`aria-live="polite"`). Actions are on the right: "Tải CSV" (primary — the one primary action of this section), "Tải JSON" (secondary), "In / Lưu PDF" (secondary).
- *Table* (≥ 1024px): Mã · Văn bản (original title 600 + `title_vi` muted below) · Loại · Số hiệu (mono) · Cơ quan ban hành · Ban hành / Hiệu lực (tabular) · Trạng thái · Mức · expand button. The expand button is `aria-expanded` and labeled "Chi tiết <mã>". The expanded row spans all columns with a 3-column `<dl>` of every schema field plus excerpt, translation note, grade reason and official + supporting URLs. Rows have `id="src-XX-NN"` so citation chips land on them; on landing the row expands and briefly gets the `--accent-soft` highlight.
- Below 1024px each row becomes a card: code + grade + status on top, titles, then a 2-column mini `<dl>`, and the details disclosure.
- *Empty state*: "Không có nguồn khớp bộ lọc hiện tại." + a "Xóa bộ lọc" secondary button. *Error state* (DATA missing or invalid): an amber panel "Không tải được dữ liệu nguồn (data.js)." with the technical hint in mono.

### 7. Print (A4 landscape)
```css
@page { size: A4 landscape; margin: 12mm 12mm 14mm; }
@media print {
  :root, :root[data-theme="dark"] { /* re-declare the LIGHT token values here */ color-scheme: light; }
  html { font-size: 9.5pt; } body { background: #fff; color: #000; }
  nav, .toolbar, .country-selector, .btn, .table-hint, .theme-toggle { display: none !important; }
  .sticky, thead th, th[scope=row] { position: static !important; }
  .table-wrap { overflow: visible !important; }
  table { width: 100%; table-layout: fixed; font-size: 8.5pt; border-collapse: collapse; }
  thead { display: table-header-group; } tfoot { display: table-footer-group; }
  tr, .card, .flow, .timeline li, .grade, .status { break-inside: avoid; }
  td, th { overflow-wrap: anywhere; hyphens: auto; }
  h2, h3, h4 { break-after: avoid; }
  section.report-section { break-before: page; }
  .profile { break-before: page; }            /* every one of the 11 profiles prints */
  .grade, .status, .src, .pillar-tag, .flow-node { print-color-adjust: exact; -webkit-print-color-adjust: exact; }
  .library a[href^="http"]::after { content: " " attr(href); font: 7.5pt var(--font-mono); overflow-wrap: anywhere; }
  details > *:not(summary) { display: block !important; }  /* plus JS: open all <details> on beforeprint, restore on afterprint */
  .shadow, * { box-shadow: none !important; }
}
```
- On print, render **all 11 profiles** (not just the selected one) and the library with all rows matching the current filters, preceded by "Bộ lọc đang áp dụng: … (n/N nguồn)". Use `beforeprint`/`afterprint` JS for this.
- A print-only running line at the top of each section repeats the title + "Mốc cập nhật 09/12/2026".
- Grade and status meaning survives grayscale: border style (solid/dashed/dotted/hatch) + glyph + letter/text.
- The S3 table at 8.5pt with `table-layout: fixed` uses these widths: country 8%, scheme 10%, the 6 text columns ~11% each, legal basis 16%. Test with the longest data and drop to 8pt for that table only if it still overflows.

### 8. Charts / data views: what is allowed
- Allowed: tables, the matrix, the timeline, the money-flow node diagram, stat tiles with counts computed from data.
- Not allowed: radar charts, scores, choropleths/heatmaps, color scales across countries, Sankey widths, invented maps, red/green anywhere (the palette contains no red or green token by design; do not add `--danger`/`--success`).
- If a "Bối cảnh thống kê" section is ever added, it must be a separate section with a plain table (year, definition, unit, source), not charts that compare countries.

### 9. UX rules that apply (from ui-ux-pro-max ux domain)
- [critical] Meaning never by color alone: badge letter + border style, chip glyph + text, pillar tag text.
- [critical] Body text ≥ 4.5:1 (target 7:1), UI parts ≥ 3:1. Proven by `python .ui-pipeline/contrast_proof.py` (exit 0).
- [critical] Every interactive element has hover / `:focus-visible` (`--ring`) / active / disabled states, and touch targets ≥ 44×44px on touch (`@media (pointer: coarse)`).
- [critical] Semantic HTML: `header/nav/main/section/table/caption/th scope/details/summary/button`. Keyboard reachable. Icon-only buttons need `aria-label`. Use a skip link "Bỏ qua đến nội dung".
- [critical] Mobile-first at 360/768/1280: single column under 768, no page-level horizontal scroll (tables become cards or scroll inside their own wrapper).
- [high] Tables: sticky header, zebra + row borders, row hover `--row-hover`, left-aligned text, tabular right-aligned numbers/dates, top-aligned multi-line cells.
- [high] Body 16px; 14px only in dense tables; 13px floor for metadata. Line-height 1.5-1.6 (headings 1.25-1.35).
- [medium] Search/filters keep state (in URL hash or `sessionStorage` in try/catch), show active filters as removable chips with a clear-all, and announce the count via aria-live.
- [medium] Empty state explains and offers the next action. Errors say how to recover.
- [medium] Density matches the task: report sections breathe (64px), data tools are compact (8px gaps).
- Motion: `<details>` and accordion open with ≤ 150ms opacity/transform only. Smooth scroll is off under `prefers-reduced-motion: reduce`.

### 10. Contrast proof (exact tokens above)
- `contrast.py --check bg=#F5F7FA surface=#FFFFFF text=#0E1B2C muted=#475467 border=#D3DAE3 primary=#1B3A6B on_primary=#FFFFFF accent=#0B7268 dark_bg=#0D1520 dark_surface=#16222F dark_text=#E6EDF5 dark_primary=#8EB4F0` gives **0 FAIL, 0 WARN, exit 0**. Values: text/bg 16.15, text/surface 17.33, muted/bg 7.16, on-primary/primary 11.27, accent/bg 5.40, dark text/bg 15.54, dark primary/surface 7.62. Vibrancy: primary S 0.60, accent S 0.82. Hue gap 43°.
- `python .ui-pipeline/contrast_proof.py` runs the check above + 74 component pairs (grades, status chips, pillars, borders, dark variants) and gives **0 FAIL, exit 0**. The lowest text pair is the teal link on `--row-hover`, at 5.20:1. The lowest UI pair is `--border-strong` on `--surface-2`, at 3.22:1. Every amber text pair is ≥ 6.3:1.

## Files changed
- `.ui-pipeline/1-design.md` — this design system.
- `.ui-pipeline/contrast_proof.py` — re-runnable contrast proof for every token pair in §3. Keep its hex values in sync if a token changes.
- `DESIGN.md` — project-root design language (tokens in frontmatter, dark values in a Themes table).

## Open issues for later stages
- [3b builder] Do not auto-apply dark mode from `prefers-color-scheme`. The user explicitly requires a white/light-grey report. Ship light by default. A dark toggle that sets `data-theme="dark"` is optional; omit it if it costs time. If the Artifact contract insists on a `prefers-color-scheme` block, put the dark tokens under `@media (prefers-color-scheme: dark) { :root[data-theme="auto"] {…} }` so it only applies on opt-in.
- [3b builder] Inline every icon as SVG. Unicode glyphs (◐, ⚖) are not guaranteed in Source Sans 3 or Segoe UI and would fall back inconsistently.
- [3b builder] Country order is alphabetical by `country_name_vi` everywhere (grid, matrix, S3, S4). State it in captions. Do not sort by any count.
- [3b builder] Print must render all 11 profiles and open all `<details>` via `beforeprint`. Verify the S3 table does not overflow at A4 landscape using the longest real data.
- [5 qa] Re-run `python .ui-pipeline/contrast_proof.py` after any token edit. Check Vietnamese diacritics on the UPPERCASE title for clipping at 360px and in print.
