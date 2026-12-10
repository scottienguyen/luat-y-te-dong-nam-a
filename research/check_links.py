import json,sys,urllib.request,ssl,concurrent.futures as cf
root=sys.argv[1]
d=json.load(open(f"{root}/deliverables/data.json",encoding="utf-8"))
items=[]
for c in d["countries"]:
    for s in c["sources"]:
        for k in ("official_url","supporting_url"):
            u=s.get(k)
            if u: items.append((s["source_id"],k,u))
ctx=ssl.create_default_context()
def chk(it):
    sid,k,u=it
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0 (link-check)"}),timeout=25,context=ctx)
        return sid,k,u,r.status,""
    except urllib.error.HTTPError as e: return sid,k,u,e.code,""
    except Exception as e: return sid,k,u,None,type(e).__name__+": "+str(e)[:80]
with cf.ThreadPoolExecutor(16) as ex: res=list(ex.map(chk,items))
L=["# Kiểm thử liên kết nguồn — 10/12/2026","","Kiểm tra tự động bằng HTTP GET (không có trình duyệt). Mã 403/timeout thường là do máy chủ chặn truy cập tự động; các nhóm nghiên cứu đã đọc những trang này qua trình duyệt hoặc dịch vụ tải trang khác (xem review_log.md).","","| Mã | Trường | Kết quả | URL |","|---|---|---|---|"]
ok=0
for sid,k,u,st,err in sorted(res):
    r=str(st) if st else ("lỗi: "+err)
    if st and st<400: ok+=1
    L.append(f"| {sid} | {k} | {r} | {u} |")
L.insert(4,f"Tổng: {len(res)} URL; phản hồi 2xx/3xx: {ok}; còn lại: {len(res)-ok}.\n")
open(f"{root}/deliverables/link_check.md","w",encoding="utf-8").write("\n".join(L))
print(len(res),ok)
for sid,k,u,st,err in res:
    if not st or st>=400: print(sid,k,st,err[:60],u[:90])
