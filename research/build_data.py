import json,csv,io,sys
root=sys.argv[1]
codes="VN ID TH PH MY SG KH LA MM TL BN".split()
countries=[json.load(open(f"{root}/research/{c}.json",encoding="utf-8")) for c in codes]
data={"meta":{"title":"PHÁP LUẬT Y TẾ VÀ BẢO HIỂM Y TẾ TẠI 11 QUỐC GIA ĐÔNG NAM Á",
 "subtitle":"Khung pháp lý quốc gia • Khám chữa bệnh • Cơ chế bảo vệ tài chính y tế",
 "org":"Viện Gút","lock_date":"2026-12-09","research_date":"2026-12-09"},
 "countries":countries}
open(f"{root}/data.js","w",encoding="utf-8").write("window.DATA="+json.dumps(data,ensure_ascii=False)+";\n")
open(f"{root}/deliverables/data.json","w",encoding="utf-8").write(json.dumps(data,ensure_ascii=False,indent=2))
F=["country_code","country_name_vi","pillar","source_id","official_title","original_language","title_vi","instrument_type","instrument_number","issuing_authority","issued_date","publication_date","effective_date","legal_status","version_date","amendments","repeals_or_replacements","relevant_court_decisions","article_reference","original_excerpt","summary_vi","source_type","official_url","supporting_url","accessed_at","verification_grade","grade_reason_vi","translation_note_vi","unresolved_issues"]
def v(x):
    if x is None: return ""
    if isinstance(x,list): return "; ".join(str(i) if not isinstance(i,dict) else json.dumps(i,ensure_ascii=False) for i in x)
    return str(x)
with open(f"{root}/deliverables/source_registry.csv","w",encoding="utf-8-sig",newline="") as f:
    w=csv.writer(f); w.writerow(F)
    for c in countries:
        for s in c["sources"]:
            row=dict(s,country_code=c["country_code"],country_name_vi=c["country_name_vi"])
            w.writerow([v(row.get(k)) for k in F])
with open(f"{root}/deliverables/claims_verification.csv","w",encoding="utf-8-sig",newline="") as f:
    w=csv.writer(f); w.writerow(["country_code","claim_id","pillar","text_vi","citation","source_ids","legal_status","verification_grade","uncertainty_note_vi"])
    for c in countries:
        for cl in c["claims"]:
            w.writerow([c["country_code"],cl["claim_id"],cl.get("pillar"),cl.get("text_vi"),cl.get("citation"),v(cl.get("source_ids")),cl.get("legal_status"),cl.get("verification_grade"),v(cl.get("uncertainty_note_vi"))])
# review log markdown
L=["# Nhật ký rà soát — Pháp luật y tế & BHYT Đông Nam Á","","- Ngày thực hiện / mốc khóa dữ liệu: 09/12/2026 (Asia/Ho_Chi_Minh)","- Phương pháp: 6 nhóm tra cứu song song, đọc trực tiếp văn bản tại nguồn chính thức; nhãn A/B/C/D theo §3.3 của đề bài.",""]
tot={}
for c in countries:
    g={}
    for s in c["sources"]: g[s["verification_grade"]]=g.get(s["verification_grade"],0)+1
    for k,n in g.items(): tot[k]=tot.get(k,0)+n
    r=c["review_log"]
    L+=[f"## {c['country_code']} — {c['country_name_vi']}","",f"Nguồn: {len(c['sources'])} ("+", ".join(f"{k}: {g[k]}" for k in sorted(g))+f"); nhận định: {len(c['claims'])}","","**Thay đổi so với danh mục đầu mối**",""]
    L+=[f"- {x}" for x in r.get("changes_vs_seed_vi") or ["(không ghi)"]]
    L+=["","**URL không truy cập được**",""]
    L+=[f"- {x.get('url')} — {x.get('error')}" if isinstance(x,dict) else f"- {x}" for x in r.get("inaccessible_urls") or []] or ["- (không có)"]
    L+=["","**Chưa xác minh**",""]+[f"- {x}" for x in r.get("unverified_vi") or []]
    L+=["","**Nguồn cần tìm tiếp**",""]+[f"- {x}" for x in r.get("next_sources_vi") or []]+[""]
L.insert(5,"- Tổng số nguồn theo nhãn: "+", ".join(f"{k}: {tot[k]}" for k in sorted(tot))+f" (tổng {sum(tot.values())})")
L.insert(6,"")
open(f"{root}/deliverables/review_log.md","w",encoding="utf-8").write("\n".join(L))
print("ok",tot,sum(len(c['claims']) for c in countries))
