---
version: alpha
name: Pháp luật y tế ĐNA — Báo cáo so sánh
description: Design language for the Viện Gút interactive comparative report on health law and health insurance in 11 Southeast Asian countries (round 2, simplified, one view per section).
colors:
  bg: "#F5F7FA"
  surface: "#FFFFFF"
  subtle: "#EDF1F5"
  text: "#0E1B2C"
  muted: "#475467"
  border: "#D3DAE3"
  border-strong: "#7B8796"
  primary: "#1B3A6B"
  primary-hover: "#13294D"
  on-primary: "#FFFFFF"
  accent: "#0B7268"
  accent-hover: "#085A52"
  warn: "#8A4B00"
  warn-soft: "#FDF1DC"
  warn-border: "#B86E00"
typography:
  display:
    fontFamily: Source Sans 3
    fontSize: 32px
    fontWeight: 700
    lineHeight: 1.25
  headline:
    fontFamily: Source Sans 3
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.3
  title:
    fontFamily: Source Sans 3
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.4
  body:
    fontFamily: Source Sans 3
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.6
  small:
    fontFamily: Source Sans 3
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
  code:
    fontFamily: ui-monospace
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
rounded:
  sm: 4px
  md: 8px
spacing:
  s1: 4px
  s2: 8px
  s3: 12px
  s4: 16px
  s5: 24px
  s6: 32px
  s7: 48px
  gutter-mobile: 16px
  gutter-tablet: 24px
  gutter-desktop: 32px
  content-max: 1200px
  tabbar-height: 56px
components:
  page:
    backgroundColor: "{colors.bg}"
    textColor: "{colors.text}"
    typography: "{typography.body}"
  view-panel:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.md}"
    padding: 24px
  page-title:
    textColor: "{colors.text}"
    typography: "{typography.display}"
  view-title:
    textColor: "{colors.text}"
    typography: "{typography.headline}"
  group-title:
    textColor: "{colors.text}"
    typography: "{typography.title}"
  secondary-text:
    textColor: "{colors.muted}"
    typography: "{typography.small}"
  tab:
    textColor: "{colors.muted}"
    height: 56px
  tab-active:
    textColor: "{colors.primary}"
  country-rail-selected:
    backgroundColor: "{colors.subtle}"
    textColor: "{colors.primary}"
  kpi-number:
    textColor: "{colors.primary}"
    typography: "{typography.display}"
  table-header:
    backgroundColor: "{colors.subtle}"
    textColor: "{colors.text}"
    typography: "{typography.small}"
  table-row-hover:
    backgroundColor: "{colors.subtle}"
  source-code:
    textColor: "{colors.text}"
    typography: "{typography.code}"
  link:
    textColor: "{colors.accent}"
  link-hover:
    textColor: "{colors.accent-hover}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
    height: 40px
  button-primary-hover:
    backgroundColor: "{colors.primary-hover}"
  button-secondary:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.primary}"
    rounded: "{rounded.md}"
    height: 40px
  button-disabled:
    backgroundColor: "{colors.subtle}"
    textColor: "{colors.muted}"
  segmented-pressed:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
    height: 40px
  input:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    rounded: "{rounded.md}"
    height: 44px
  tag:
    textColor: "{colors.text}"
    typography: "{typography.small}"
    rounded: "{rounded.sm}"
    height: 22px
  tag-unverified:
    backgroundColor: "{colors.warn-soft}"
    textColor: "{colors.warn}"
    rounded: "{rounded.sm}"
    height: 22px
  unverified-inline:
    textColor: "{colors.warn}"
  divider:
    backgroundColor: "{colors.border}"
  input-edge:
    backgroundColor: "{colors.border-strong}"
  unverified-rule:
    backgroundColor: "{colors.warn-border}"
---

## Overview

A scientific-legal comparative report for hospital leadership, who are not lawyers. It is written in Vietnamese and is desktop-first, but must also work on phones and print on A4 landscape. The direction is a quiet Swiss report. A leader should grasp the region from one summary view, then drill down country → comparison → changes → sources. Navy carries structure and the current location, teal carries links and focus, and amber appears only where data is unverified. Nothing in the visual system ranks countries.

## Colors

- The palette has fifteen roles and no others. New colour roles, per-topic hues or per-grade colours are not added.
- **Navy (`primary`)** marks where the reader is: the active view tab, the active sub-tab, the selected country and the KPI numbers. It is also the fill of the rare primary button and of the pressed segmented toggle.
- **Teal (`accent`)** is only for links, citations and the focus ring. It is never a fill. Links are always underlined, because teal against body text is under 3:1.
- **Amber (`warn`, `warn-soft`, `warn-border`)** is only for unverified data: the "Chưa xác minh" text, the unverified status tag, grade D, and counts of unverified points. Grades A–C and every other status are neutral.
- `subtle` is the single tint for table headers, row hover, the selected country and the toolbar band. Tables use separators, not zebra stripes.
- Matrix cells, comparison cells, KPI numbers and country links never carry a fill that encodes a value. The palette has no red and no green.
- Secondary text uses `muted` and never anything lighter. Text opacity is never lowered.

## Themes

Light is the shipped theme and is always used for print. Dark is defined for completeness and applies only after an explicit `data-theme="dark"` opt-in; it is not wired in the report.

| Token | Light | Dark |
|---|---|---|
| bg | #F5F7FA | #0D1520 |
| surface | #FFFFFF | #16222F |
| subtle | #EDF1F5 | #1D2B3B |
| text | #0E1B2C | #E6EDF5 |
| muted | #475467 | #A7B3C2 |
| border | #D3DAE3 | #2C3B4D |
| border-strong | #7B8796 | #6B7A8C |
| primary | #1B3A6B | #8EB4F0 |
| primary-hover | #13294D | #B3CDF5 |
| on-primary | #FFFFFF | #0D1520 |
| accent | #0B7268 | #5CCFC0 |
| accent-hover | #085A52 | #86DDD2 |
| warn | #8A4B00 | #F0B35A |
| warn-soft | #FDF1DC | #3A2A10 |
| warn-border | #B86E00 | #C98A2E |

## Typography

- There is one family, Source Sans 3, which supports Vietnamese, in weights 400, 600 and 700. It is optionally loaded from Google Fonts. The fallback stack is "Noto Sans", "Segoe UI", system-ui, -apple-system, "Helvetica Neue", Roboto, Arial, sans-serif, so the offline single-file build reads correctly.
- Five sizes only. `display` is the page title and the KPI numbers; on small screens it scales down to 24px. `headline` is the view title and the country name. `title` is the group heading inside a view and the compact masthead title. `body` is prose, matrix cells and tab labels. `small` is tables, captions, metadata, tags and bottom-bar labels, and it is the floor.
- The monospace system stack is used only for the library's source-code column and for raw URLs. Citations in prose use the body font.
- The uppercase Vietnamese title is typed in uppercase, keeps line-height at least 1.25, and is never clipped, so stacked diacritics stay visible.
- Dates are written DD/MM/YYYY. Counts, years and dates use tabular figures.

## Layout

- The report is five views, one visible at a time, reached by plain hash routes: Tổng quan, Hồ sơ quốc gia, So sánh bảo hiểm & tài chính, Thay đổi & chưa xác minh, Nguồn pháp lý. Each piece of content lives only in its own view. Back and forward move between views, and a citation opens the Nguồn view at that source's row.
- Inside a view, sub-navigation replaces long scrolling. Profiles use a country rail (a select below 1024px) and the sub-tabs Tóm lược, A, B, C and Mốc thời gian. The comparison shows one aspect at a time. Changes and unverified points are separate sub-tabs. The source library is paginated. There are never more than two levels of navigation.
- From 768px a sticky top tab bar sits under the masthead. Below 768px a fixed bottom tab bar with five icon-and-label cells replaces it, and the main content is padded to clear it.
- The masthead is full only on Tổng quan. Elsewhere, and on phones, it shows just the wordmark and the title at `title` size.
- The content column is centred at 1200px, with 16, 24 and 32px side gutters at the mobile, tablet and desktop breakpoints. Prose is capped at 70ch. Spacing comes from the 4/8 scale: 32px between groups in a view, 16px inside a group, 8px inside an item.
- Repeated items are divider lists: hairline-separated rows, not boxes. At most one bordered container level exists in a view.
- Below 768px everything is single column, and there is no horizontal page scroll. The overview matrix becomes a pillar toggle with eleven one-line rows, and the comparison becomes eleven short groups for the chosen aspect.
- Countries appear in the same order everywhere: alphabetical by Vietnamese name, stated in a caption. No view sorts countries by a count or value.
- Print uses A4 landscape with 12mm margins. It prints all five views in order, all eleven profiles with every part, the full nine-column comparison and every filtered library row with its URL. All disclosures are open, and navigation, toolbars and pagination are hidden.

## Elevation & Depth

Depth is tonal only: a light-grey page, one white panel per view, and 1px hairlines. There are no shadows, including on the sticky and fixed tab bars, which use a hairline edge instead.

## Shapes

- Tags use the small radius. Panels, inputs, buttons, toggles, disclosures and country links use the medium radius. Pills are not used.
- Active navigation is shown by a 3px navy bar: under a horizontal tab, beside a rail item, and on top of a bottom-bar cell.

## Components

- **Tag**: the only badge style. It is a small outlined label, optionally with a glyph. The amber variant is used only for unverified status and grade D.
- **Grade**: the letter A–D in a tag, with a definition in its accessible name. Grades appear only in the source library, the "Căn cứ pháp lý" disclosures and the legends. They describe how certain a source is, never how good a country is.
- **Legal status**: silent when a law is in force. Partial, not yet in force and expired show a neutral tag with a glyph. Unverified shows the amber tag with a question mark.
- **Missing data**: any null field shows "Chưa xác minh" with a question-mark glyph in amber text. A cell is never left blank.
- **Citation**: an underlined teal text link such as `[VN-02, Điều 2]` that opens the Nguồn view at that row.
- **Disclosure**: holds evidence and secondary detail: legal basis per block, schemes, legends, per-country unverified points and library row details. It opens in print.
- **Money-flow diagram**: four numbered columns of plain text items, linked by teal chevrons whose widths never scale. A caption names the sources it summarises. A missing payer column is a neutral note, never an invented fund.
- **Timeline**: a vertical divider list with one dot shape. The dot is hollow when the event is not yet in force. A teal rule marks the data-lock date. Laws are never connected by arrows.
- **Icons**: inline SVG only, drawn in currentColor and hidden from screen readers when placed next to text.

## Do's and Don'ts

- Don't use red/green, or colour scales that rank countries.
- Don't use radar charts or self-made scores.
- Don't invent a logo. "Viện Gút" appears as text only.
- Don't embed decorative images, or images and URLs without a known source.
- Don't draw a map without trusted boundary data. Use the 11-country grid instead.
- Don't connect laws with hierarchy arrows unless there is a legal basis for the hierarchy.
- Don't put all sections on one long scrolling page. Each section is its own view.
- Don't let tables overflow their columns in print.
