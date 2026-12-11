# Pháp luật y tế & bảo hiểm y tế — 11 quốc gia Đông Nam Á

Báo cáo tương tác của Viện Gút. Mốc khóa dữ liệu: 09/12/2026.

- Link chia sẻ (nhánh `main`): https://luatyte.viengut.vn/ — chạy khi đã có bản ghi DNS. Trước đó dùng https://scottienguyen.github.io/luat-y-te-dong-nam-a/
- Bản xem thử (nhánh `staging`): https://luatyte.viengut.vn/staging/ — chỉ dùng nội bộ để duyệt trước khi cập nhật link chia sẻ.
- Tải về (CSV, JSON, bản HTML chạy offline): `…/tai-ve/<tên tệp>`. Ví dụ: `tai-ve/source_registry.csv`.

## Cấu trúc

| Đường dẫn | Vai trò |
|---|---|
| `research/<CC>.json` | Dữ liệu gốc của từng nước (VN, ID, TH, PH, MY, SG, KH, LA, MM, TL, BN). Định dạng ở `research/SCHEMA.md`. |
| `research/build_data.py` | Sinh `data.js` và các tệp trong `deliverables/` từ các tệp JSON. |
| `research/make_standalone.py` | Sinh `deliverables/Luat_Y_te_Dong_Nam_A_standalone.html` (một tệp, chạy offline). |
| `research/build_site.py` | Dựng website vào `_site/`. |
| `index.html` | Giao diện: CSS và JS viết thẳng trong tệp, không cần công cụ build. Viết theo định dạng Claude Artifact: không có thẻ `<html>`/`<head>`/`<body>`; `build_site.py` tự thêm các thẻ này. |
| `DESIGN.md`, `.ui-pipeline/` | Hệ thiết kế và ghi chú các vòng thiết kế. |
| `prompt.md` | Đề bài gốc: quy tắc nguồn và nhãn xác minh A/B/C/D. |
| `.github/workflows/pages.yml` | Tự build và đăng website mỗi lần đẩy (push) lên `main` hoặc `staging`. |

## Quy trình cập nhật: staging → chính thức

```
sửa trên máy ──push──▶ nhánh staging ──▶ luatyte.viengut.vn/staging/   (xem thử)
                              │
                      Pull Request staging → main, duyệt
                              ▼
                         nhánh main ──▶ luatyte.viengut.vn            (link chia sẻ)
```

Mỗi lần đẩy lên `main` hoặc `staging`, GitHub Actions dựng lại **cả hai** bản và đăng chung, nên bản này không ghi đè bản kia. Bản xem thử có dải chữ "BẢN THỬ NGHIỆM" ở đầu trang và tiêu đề tab bắt đầu bằng `[Staging]`.

1. **Chuyển sang nhánh staging và lấy bản mới nhất:**
   ```
   git switch staging
   git pull
   ```
2. **Sửa:**
   - Nội dung: sửa `research/<CC>.json`. Không sửa trực tiếp `data.js`. Mỗi nhận định cần có `source_ids` và mức xác minh.
   - Giao diện, tính năng: sửa `index.html`.
3. **Xem thử trên máy** (không bắt buộc):
   ```
   python research/build_data.py .
   python research/build_site.py .
   python -m http.server -d _site 8000
   ```
   Sau đó mở http://localhost:8000.
4. **Đẩy lên staging:**
   ```
   git add -A
   git commit -m "…"
   git push
   ```
   Sau khoảng 1–2 phút, xem kết quả ở https://luatyte.viengut.vn/staging/. Gửi link này cho người cần góp ý.
5. **Lên bản chính thức:**
   ```
   gh pr create --base main --head staging --fill
   ```
   Kiểm tra lại, rồi bấm Merge trên GitHub. Hoặc chạy `gh pr merge --merge`. Link chia sẻ sẽ được cập nhật sau khoảng 1–2 phút.
6. **Sau khi merge, đồng bộ staging với main:**
   ```
   git switch staging
   git pull origin main
   git push
   ```

Sửa gấp một lỗi nhỏ: có thể sửa thẳng trên `main`. Sau đó làm bước 6 để staging không bị lệch.

## Tên miền luatyte.viengut.vn

1. **DNS:** tên miền viengut.vn quản lý tại P.A Vietnam. Thêm bản ghi:

   | Loại | Tên (Host) | Giá trị | TTL |
   |---|---|---|---|
   | CNAME | `luatyte` | `scottienguyen.github.io` | 3600 |

2. **GitHub:** sau khi bản ghi DNS có hiệu lực, chạy:
   ```
   gh api -X PUT repos/scottienguyen/luat-y-te-dong-nam-a/pages -f cname=luatyte.viengut.vn
   ```
   Chờ GitHub cấp chứng chỉ HTTPS, thường vài phút đến vài giờ. Sau đó chạy:
   ```
   gh api -X PUT repos/scottienguyen/luat-y-te-dong-nam-a/pages -F https_enforced=true
   ```

Website đang đặt `noindex`, nên không hiện trên Google; chỉ người có link mới xem được. Muốn cho công cụ tìm kiếm lập chỉ mục thì xóa dòng `robots` trong `research/build_site.py`.
