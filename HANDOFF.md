# Handoff — Báo cáo "Pháp luật y tế & BHYT 11 quốc gia Đông Nam Á" (Viện Gút)

Ngày: 2026-12-11 · Mốc khóa dữ liệu nghiên cứu: 2026-12-09

## Trạng thái hiện tại

Không có việc nào đang làm dở. Báo cáo đã:
- nghiên cứu xong;
- thiết kế lại theo dạng tab;
- đăng thành website công khai.

| Thứ | Ở đâu |
|---|---|
| **Link chia sẻ** (nhánh `main`) | https://viengut-labs.github.io/luat-y-te/ |
| Bản xem thử (nhánh `staging`, có dải chữ "BẢN THỬ NGHIỆM") | https://viengut-labs.github.io/luat-y-te/staging/ |
| Kho mã (công khai, thuộc tổ chức viengut-labs) | https://github.com/viengut-labs/luat-y-te |
| Thư mục dự án trên máy (git root, remote `origin` = `git@github.com:viengut-labs/luat-y-te.git`) | `C:\Users\ADMIN\.t3\scratch\2026-12-09-prompt-claude-infographic-luat-y-8723fc53` |
| Bản Claude Artifact cũ (riêng tư, **không** tự đồng bộ với website) | https://claude.ai/artifact/9ArBeCmqjYNtzdHqAzDxvY |

Đã chạy và kiểm tra trên trang thật (2026-12-11):
- Trang chính và trang `/staging/` mở được (HTTP 200).
- `data.js` và các tệp trong `tai-ve/` mở được.
- Ảnh chụp trang chính hiển thị đúng.

Link cũ `scottienguyen.github.io/luat-y-te-dong-nam-a` giờ trả về 404. Người dùng đã được báo để gửi lại link mới.

## Đọc trước khi làm (không chép lại ở đây)

- `README.md`: cấu trúc dự án, quy trình staging → main, cách build trên máy, các bước gắn tên miền tùy chọn.
- `prompt.md`: đề bài gốc. Quy tắc nguồn P1/P2/P3, nhãn A/B/C/D, không bịa điều luật.
- `research/SCHEMA.md`: hợp đồng dữ liệu cho `research/<CC>.json`.
- `DESIGN.md` và `.ui-pipeline/` (`brief.md`, `1-design.md` … `5-qa.md`; vòng 1 nằm trong `v1/`): hệ thiết kế và các yêu cầu giao diện. Chú ý mục "Round 2" và "Artifact page contract" trong `brief.md`.
- `deliverables/review_log.md`, `deliverables/link_check.md`: các điểm chưa xác minh và các URL bị chặn hoặc hết thời gian.
- Lịch sử commit: `git log` trong thư mục dự án.

## Cách làm việc đã thống nhất với người dùng

1. **Sửa nội dung:** sửa `research/<CC>.json`, không bao giờ sửa trực tiếp `data.js`.
   - Mỗi nhận định phải có `source_ids` và mức xác minh A/B/C/D.
   - Không có nguồn thì ghi "Chưa xác minh" hoặc "Chưa tìm thấy trong phạm vi rà soát".
2. **Sửa giao diện:** sửa `index.html`. Tệp này viết theo định dạng Artifact (không có `<html>`/`<head>`/`<body>`); `research/build_site.py` tự bọc thành trang đầy đủ.
3. **Build trên máy:**
   - `python research/build_data.py .`
   - `python research/make_standalone.py .`
   - `python research/build_site.py . [--staging]`
   - Kết quả nằm trong `_site/` (đã có trong gitignore).
4. **Quy trình đăng:**
   - Làm trên nhánh `staging`, push, rồi xem ở `/staging/`.
   - Mở PR `staging → main` và merge; link chia sẻ cập nhật sau khoảng 1–2 phút.
   - Đồng bộ `staging` với `main`.
   - Workflow `.github/workflows/pages.yml` dựng **cả hai** nhánh mỗi lần push vào một trong hai nhánh.
   - Môi trường `github-pages` cho phép cả `main` và `staging` deploy.
5. **Commit hoặc push chỉ khi người dùng yêu cầu.** Kết thúc commit message bằng dòng `Co-Authored-By` theo hướng dẫn của phiên.
6. **Ưu tiên subagent model nhanh:** sonnet cho build/sửa, haiku cho kiểm tra chỉ-đọc. Chạy song song khi không đụng cùng tệp.
7. **Giao tiếp với người dùng bằng tiếng Việt, ngắn gọn.**

Ràng buộc thiết kế cần giữ (chi tiết trong `.ui-pipeline/brief.md` và `DESIGN.md`):
- nền trắng hoặc xám nhạt, màu chính navy + teal;
- màu hổ phách chỉ dùng cho dữ liệu chưa xác minh;
- không dùng màu xếp hạng quốc gia, không radar chart, không logo tự chế;
- mỗi mục là một tab có route hash `#tong-quan`, `#ho-so-<cc>`, `#so-sanh`, `#thay-doi`, `#nguon`;
- in được trên A4 ngang;
- màn hình 400px không bị cuộn ngang.

## Việc có thể làm tiếp (người dùng chưa yêu cầu cụ thể)

- Người dùng nói sẽ **mở rộng giao diện, tính năng và nội dung báo cáo**. Chờ yêu cầu cụ thể.
- Tùy chọn: gắn tên miền `luatyte.viengut.vn`.
  - DNS của viengut.vn quản lý tại P.A Vietnam (ns1/ns2.pavietnam.vn). Người dùng hoặc bộ phận IT phải thêm CNAME `luatyte` → `viengut-labs.github.io`.
  - **Chỉ sau khi** bản ghi đã có hiệu lực mới chạy `gh api -X PUT repos/viengut-labs/luat-y-te/pages -f cname=luatyte.viengut.vn`. Gắn sớm hơn thì link hiện tại sẽ hỏng.
  - Lệnh bật HTTPS có trong README.
- Tùy chọn: bật bảo vệ nhánh `main` (bắt buộc đi qua PR). Đã đề xuất, người dùng chưa trả lời.
- Tùy chọn: đổi phần chú giải mức xác minh ở Tổng quan › "Chú giải & thống kê nguồn" sang dạng thẻ có viền, giống tab Nguồn. Đã đề xuất, chưa làm.
- Nhỏ: GitHub Actions cảnh báo Node 20 đã lỗi thời (checkout@v4, setup-python@v5, upload-pages-artifact@v3, deploy-pages@v4). Hiện chỉ là cảnh báo, deploy vẫn thành công. Chỉ nâng phiên bản khi chắc phiên bản mới tồn tại.
- Nếu cần giữ bản Artifact đồng bộ: publish lại `index.html` kèm `files {"data.js": "data.js"}` lên đúng URL artifact ở trên.

## Kỹ năng gợi ý cho agent tiếp theo

- `ui-pipeline`: **bắt buộc** cho mọi việc dựng, sửa hoặc đánh bóng giao diện (theo CLAUDE.md của người dùng). Các stage đã preload `ui-ux-pro-max`, `impeccable`, `fixing-accessibility`…
- `ui-ux-pro-max`: khi cần chọn màu hoặc kiểm tra tương phản trong phạm vi hẹp.
- `research`: khi bổ sung hoặc cập nhật nội dung pháp lý từ nguồn chính thức.
- `dataviz`: nếu thêm biểu đồ (lưu ý ràng buộc không xếp hạng quốc gia).
- `artifact-design`: chỉ khi publish lại bản Claude Artifact.
- `pr`: khi viết mô tả PR `staging → main`.
- `fixing-metadata`: nếu chỉnh thẻ chia sẻ (OG) hoặc bỏ `noindex` (hiện website đặt `noindex, nofollow` trong `research/build_site.py`).
