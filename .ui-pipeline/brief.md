# Brief

- **Goal:** Interactive infographic report "PHÁP LUẬT Y TẾ VÀ BẢO HIỂM Y TẾ TẠI 11 QUỐC GIA ĐÔNG NAM Á" for the leadership of Viện Gút. Full spec: `prompt.md` §5–§8 at project root (read it).
- **Product type:** data-driven report / dashboard (single self-contained HTML page, published as a claude.ai Artifact).
- **Audience:** Ban Lãnh đạo Viện Gút (medical leadership, non-lawyers). Desktop first, must work on phones, must print on A4 landscape.
- **Stack:** one self-contained `index.html` (inline CSS + vanilla JS, no CDN, no build). Data lives in one JS object `window.DATA` loaded from `data.js`, which is inlined into the final HTML by the orchestrator (build reads `data.js` via `<script src="data.js">` during development; final step inlines it). Fonts: system stack or Noto Sans only if available locally — no Google Fonts dependency required (Artifact allows Google Fonts stylesheet; optional).
- **UI language:** Vietnamese (full diacritics). Legal titles kept in original language/English.
- **Screens in scope (one page, 5 sections + header):**
  1. Tổng quan khu vực — 11-country grid (no drawn map: no trusted geodata offline), matrix 11 × 3 pillars (text cells: instrument name/number, year, source code; no ranking colors), legend for instrument types and grades A/B/C/D, counts computed from data.
  2. Hồ sơ quốc gia — country selector; same template: A Luật nền tảng, B Khám chữa bệnh, C Bảo hiểm & tài chính (money-flow diagram Nguồn → Quỹ/cơ quan chi trả → Cơ sở → Người bệnh, with "mô hình tóm lược dựa trên …"), chronic-care block, timeline, expandable "Xem căn cứ pháp lý".
  3. So sánh bảo hiểm & tài chính — 11-country table, sub-rows per scheme.
  4. Thay đổi pháp lý mới & điểm chưa xác minh.
  5. Thư viện nguồn — searchable/filterable table (country, pillar, status, instrument type, grade), expandable details, CSV/JSON download (generated client-side via Blob), print button.
- **Route:** 1 → 3b → 4 → 5 (research runs before 3b, outside the pipeline).
- **Explicit user requirements:** white/very light grey background, navy + teal primary, amber for unverified data; NO red/green or color scales that rank countries; no radar/score charts; no invented logo (text "Viện Gút" only); high contrast; print CSS A4 landscape with sensible page breaks and no table overflow; source codes and appendix readable in print; responsive; working filters.

## Data (ready)
- `data.js` at project root defines `window.DATA = {meta, countries:[11 objects]}`. Each country object follows `research/SCHEMA.md` (sources, claims, profile, matrix, schemes, timeline, recent_changes, review_log). Regenerate with `python research/build_data.py .` — never hand-edit data into the HTML. All counts (grades, statuses) must be computed from DATA at runtime.
- Citations render as `[XX-NN, Điều …]` = `claim.citation`; every source code shown must link/jump to its row in the Thư viện nguồn section (anchor id = source_id) and that row links to `official_url` (target=_blank, rel=noopener).
- Some fields may be null / "Chưa xác minh" — render "Chưa xác minh" in amber style, never blank, never invented.
- Fields inside `review_log.inaccessible_urls` may be objects {url,error} or strings.

## Artifact page contract (hard constraints — the page is published as a claude.ai Artifact)
- Author `index.html` WITHOUT `<!doctype>`, `<html>`, `<head>`, `<body>` tags: start with `<title>Luật Y tế Đông Nam Á</title>`, `<meta name="claude:viewport-fit-sides" content="cover">`, then `<style>`, markup, then `<script src="data.js"></script>` and the app `<script>`. (Orchestrator produces a standalone copy with data inlined for offline use.)
- No external resources except an optional Google Fonts stylesheet (fonts.googleapis.com) with a full fallback stack. Inline SVG icons only.
- Side gutter: `padding-left: max(16px, env(safe-area-inset-left, 0px))` and same for right, on one outer wrapper; vertical via `padding-block`. Sticky header uses `top: env(safe-area-inset-top, 0px)` and a fixed `body::before` band of the header color with height `env(safe-area-inset-top, 0px)`.
- Must work at 400px width with no horizontal page scroll; wide tables inside their own `overflow-x:auto` container; flex/grid children holding text/tables get `min-width:0`.
- Single deliberate light theme (user asked for white/light grey): set `color-scheme: light`, explicit `body` background from a token, every color from tokens. Dark tokens from 1-design.md need not be wired.
- In the Artifact viewer `window.print()` does nothing and Blob/`<a download>` downloads are inert. Therefore: show "In / Lưu PDF" and "Tải CSV" / "Tải JSON" buttons ONLY when `window.self === window.top` (standalone file opened directly in a browser); ALWAYS show "Sao chép CSV" / "Sao chép JSON" buttons using `navigator.clipboard.writeText` inside the click handler with a fallback (select a textarea). No alert/confirm/prompt.
- Hash routing allowed only with plain `#name` (ASCII letters/digits/hyphens), e.g. `#tong-quan`, `#ho-so-vn`; never `#settings` etc.
- Visible at rest: no content left at opacity 0 waiting for observers; respect prefers-reduced-motion.
- Map: do NOT draw a map (no trusted geodata) — use the 11-country grid and say so in a caption.
- Print CSS (A4 landscape) must still work for the standalone copy: all 11 profiles print, details expanded, URLs printed in the library.

## Round 2 — redesign for simplicity (2026-12-10)
User request (verbatim, Vietnamese): "xem lại cách trình bày bố cục tổng thể sao cho tối giản hơn, nhìn dễ hiểu, rõ ràng hơn, hãy tham khảo và dùng skill /ui-ux-pro-max để thực hiện".
- Route: 1 → 2 → 3b → 4 → 5 (redesign of existing UI). Round-1 stage files are archived in `.ui-pipeline/v1/` (and the v1 page at `.ui-pipeline/v1/index.v1.html`); new stage files overwrite `1-design.md` … `5-qa.md`.
- Stage 1 must use the ui-ux-pro-max database (`--design-system`, plus `ux`/`chart` domains) and its contrast checker.
- Goal: a leadership reader should grasp the region in ~1 minute, then drill down. Fewer simultaneous visual elements, one clear reading path, summary before detail, progressive disclosure for evidence (citations, grades, excerpts stay available but quieter), less chip/badge noise, shorter page on phones.
- Unchanged: all data stays from `data.js` (no legal content edits, no invented facts), every claim keeps its source code reachable, grades/status labels, amber only for unverified, no ranking colors, Artifact page contract, print A4 landscape for the standalone copy, Vietnamese UI.
- **Added by user (2026-12-10):** "còn các phần nội dung danh mục thì không làm theo bố cục kéo thanh chuột lên xuống như vậy, mỗi nội dung nằm trong đúng danh mục của nội dung đó" → NO single long scrolling page. Each of the 5 sections is its own view (tab/category); the nav shows one section at a time, and content lives only inside its own category. Use plain hash routes (`#tong-quan`, `#ho-so`, `#ho-so-vn` …, `#so-sanh`, `#thay-doi`, `#nguon`); browser back/forward and source-chip jumps must switch to the right view (a chip jump opens the "Nguồn" view at that row). Within a view, prefer sub-navigation (e.g. country tabs/list in Hồ sơ) over long scroll. Print/standalone still prints all sections in order.
