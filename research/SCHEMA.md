# Research output contract (one JSON file per country)

Project root: `C:\Users\ADMIN\.t3\scratch\2026-12-09-prompt-claude-infographic-luat-y-8723fc53`
Full task brief (Vietnamese): `prompt.md` in the project root. Read sections 2, 3 and your country's part of section 4 before starting.

Research lock date: **2026-12-09** (Asia/Ho_Chi_Minh). `accessed_at` = the date you actually opened the page (use 2026-12-09).

Write `research/<CC>.json` (CC = VN, ID, TH, PH, MY, SG, KH, LA, MM, TL, BN). UTF-8, valid JSON (validate it by parsing with `python -c "import json,sys;json.load(open(sys.argv[1],encoding='utf-8'))" research/<CC>.json`). All human-readable `*_vi` text in Vietnamese with full diacritics. Keep original titles in original language and/or official English.

## Hard rules
- Only record what you actually opened and read. Every `official_url` must be a URL you fetched successfully (or mark it in `review_log.inaccessible_urls`). Never invent a URL, law number, article number, date, benefit or figure.
- Article references (`Điều`, `Pasal`, `Sec.`, `Section`, `Artigo`, `Article`) only if you saw the article in the text you read. Otherwise `null`.
- Unknown field → `null` (or the string "Chưa xác minh" in display text). Do not fill gaps with knowledge from memory; memory may be used only to know *where to look*.
- Grades per source/claim: A = primary text + amendment/effectivity history checked; B = official text found, history not fully checked; C = only regulator/international-org confirmation, no current full legal text; D = not found / inaccessible.
- `legal_status` ∈ "đang hiệu lực" | "hiệu lực một phần" | "chưa hiệu lực" | "hết hiệu lực" | "chưa xác minh".
- `instrument_type` ∈ "Hiến pháp" | "Luật" | "Văn bản hợp nhất" | "Nghị định/Quy định Chính phủ" | "Quy định Tổng thống/Hoàng gia" | "Thông tư/Quy định bộ" | "Quy tắc thi hành (IRR)" | "Phán quyết tòa án" | "Văn kiện chính sách" | "Biểu phí/Tài liệu hành chính" | "Thông báo/Tin tức" | "Nguồn quốc tế/thứ cấp".
- `pillar` ∈ "nen_tang" (general health law/system) | "kcb" (medical care: practice, facility licensing, patient rights, referral) | "bhyt" (insurance & health financing) | "benh_man_tinh" (chronic care / primary care / telehealth – only with explicit basis).
- `source_type` ∈ "P1" | "P2" | "P3" (per prompt §3.1). Press/TV/WHO news = P3 and can never support a normative claim alone.
- Do not equate law with strategy/policy, insurance with budget funding, coverage with benefit rate. Never conclude "no law exists"; write "Chưa tìm thấy trong phạm vi rà soát".
- Two conflicting sources → record both, explain the choice in `unresolved_issues`.
- Budget: be efficient. Aim for depth on the 3 pillars per country (roughly 4–10 sources per country). Prefer the seed URLs in prompt.md, then search for the "cần tra" items. If a site blocks automated fetching, try an alternative official mirror once, then log it and move on.

## JSON shape
```json
{
  "country_code": "VN",
  "country_name_vi": "Việt Nam",
  "country_name_en": "Viet Nam",
  "accessed_at": "2026-12-09",
  "sources": [
    {
      "source_id": "VN-01",
      "pillar": "nen_tang",
      "official_title": "…original-language title…",
      "original_language": "vi",
      "title_vi": "…",
      "instrument_type": "Văn bản hợp nhất",
      "instrument_number": "22/VBHN-VPQH",
      "issuing_authority": "…",
      "issued_date": "YYYY-MM-DD or null",
      "publication_date": null,
      "effective_date": null,
      "legal_status": "đang hiệu lực",
      "version_date": "date of the version/consolidation you read, or null",
      "amendments": ["…instrument numbers + dates, only if seen…"],
      "repeals_or_replacements": [],
      "relevant_court_decisions": [],
      "article_reference": "e.g. Điều 1–3 or null",
      "original_excerpt": "≤ 300 chars verbatim from the text, or null",
      "summary_vi": "1–2 câu phạm vi điều chỉnh",
      "source_type": "P1",
      "official_url": "https://… (direct document page, not homepage, if found)",
      "supporting_url": null,
      "accessed_at": "2026-12-09",
      "verification_grade": "A",
      "grade_reason_vi": "lý do gán nhãn",
      "translation_note_vi": "e.g. 'Bản tiếng Anh là bản dịch không chính thức' or null",
      "unresolved_issues": "… or null"
    }
  ],
  "claims": [
    {
      "claim_id": "VN-C01",
      "pillar": "kcb",
      "text_vi": "Nhận định hiển thị trên infographic (ngắn, ≤ 220 ký tự)",
      "citation": "[VN-02, Điều 2]",
      "source_ids": ["VN-02"],
      "legal_status": "đang hiệu lực",
      "verification_grade": "B",
      "uncertainty_note_vi": null
    }
  ],
  "profile": {
    "nen_tang": {"headline_vi": "Tên văn bản chính (năm)", "scope_vi": "1–2 câu", "authority_vi": "…", "version_vi": "bản sửa đổi/hợp nhất & hiệu lực", "source_ids": [], "claim_ids": []},
    "kcb": {"headline_vi": "…", "regulators_vi": "…", "facility_licensing_vi": "…", "patient_rights_referral_vi": "… or 'Chưa xác minh'", "source_ids": [], "claim_ids": []},
    "bhyt": {"headline_vi": "…", "model_vi": "e.g. Bảo hiểm y tế xã hội bắt buộc / Tài trợ ngân sách / Tiết kiệm y tế + bảo hiểm + trợ cấp", "source_ids": [], "claim_ids": []},
    "benh_man_tinh": {"status_vi": "Có căn cứ … / Chưa tìm thấy trong phạm vi rà soát", "source_ids": [], "claim_ids": []},
    "money_flow": {
      "funding_sources_vi": ["…"],
      "pools_payers_vi": ["… (null/[] if none established by law — do NOT invent a fund)"],
      "providers_vi": ["…"],
      "patient_vi": "…",
      "basis_note_vi": "Mô hình tóm lược dựa trên [ID-04, …]",
      "source_ids": []
    }
  },
  "matrix": {
    "nen_tang": {"label_vi": "short name/number", "year": "2023", "source_ids": ["…"]},
    "kcb": {"label_vi": "…", "year": "…", "source_ids": []},
    "bhyt": {"label_vi": "…", "year": "…", "source_ids": []}
  },
  "schemes": [
    {
      "scheme": "e.g. JKN",
      "financing_model_vi": "…",
      "payer": "…",
      "funding_source_vi": "…",
      "eligible_population_vi": "…",
      "benefits_vi": "general description only; no rates unless verified with conditions & date",
      "outpatient_access_vi": "…",
      "payment_method_vi": "…",
      "provider_contracting_vi": "điều kiện cơ sở tư tham gia …",
      "legal_basis_source_ids": ["…"],
      "claim_source_ids": ["…"],
      "verification_grade": "B"
    }
  ],
  "timeline": [
    {"date": "YYYY-MM-DD", "event_vi": "…", "event_type": "ban hành|công bố|có hiệu lực|sửa đổi|phán quyết|hết hiệu lực", "source_id": "…", "in_force_at_lock": true}
  ],
  "recent_changes": [
    {"date": "YYYY-MM-DD", "change_vi": "…", "status": "đang hiệu lực|chưa hiệu lực|…", "source_ids": [], "verification_grade": "B"}
  ],
  "review_log": {
    "changes_vs_seed_vi": ["e.g. Seed VN-03 confirmed; added VN-06 …; seed URL X redirected to Y"],
    "inaccessible_urls": [{"url": "…", "error": "…"}],
    "unverified_vi": ["… what is still unverified and why"],
    "next_sources_vi": ["… where to look next"]
  }
}
```
Use `null` / `[]` freely. Short is better than invented.

When done, reply with ≤ 15 lines: file path, counts of sources by grade, the most important uncertainties, and inaccessible URLs.
