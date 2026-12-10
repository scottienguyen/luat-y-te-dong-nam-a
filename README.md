# Pháp luật y tế & bảo hiểm y tế — 11 quốc gia Đông Nam Á

Báo cáo tương tác của Viện Gút. Mốc khóa dữ liệu: 09/12/2026.

- Website: https://scottienguyen.github.io/luat-y-te-dong-nam-a/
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
| `.github/workflows/pages.yml` | Tự build và đăng website mỗi lần đẩy (push) lên nhánh `main`. |

## Cập nhật

1. **Nội dung:** sửa `research/<CC>.json`. Không sửa trực tiếp `data.js`. Mỗi nhận định cần có `source_ids` và mức xác minh.
2. **Giao diện, tính năng:** sửa `index.html`.
3. **Xem thử trên máy:**
   ```
   python research/build_data.py .
   python research/build_site.py .
   python -m http.server -d _site 8000
   ```
   Sau đó mở http://localhost:8000.
4. **Đăng:** commit rồi `git push`. GitHub Actions sẽ tự build lại dữ liệu và đăng website sau khoảng 1–2 phút.

Website đang đặt `noindex`, nên không hiện trên Google; chỉ người có link mới xem được. Muốn cho công cụ tìm kiếm lập chỉ mục thì xóa dòng `robots` trong `research/build_site.py`.
