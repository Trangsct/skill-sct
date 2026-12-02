# CHANGELOG vbhc-vn v2.46.0 — 02/12/2026 — Khối Kính gửi nhiều nơi nhận theo bản Bạn sửa tay, áp dụng cả công văn UBND tỉnh

- Sổ lỗi tự ghi L022: dự thảo công văn của UBND tỉnh gửi hai sở dựng trên mẫu cũ xếp Kính gửi bằng dấu cách, rồi tự chế bảng một cột; Bạn sửa tay và yêu cầu ghi vào plugin (02/12/2026).
- Khung chuẩn: bảng không viền rộng bằng vùng chữ, 2 cột khoảng 3.681 : 5.409 twip; hàng 1 ô trái "Kính gửi:" căn phải; từ hàng 2 ô phải mỗi cơ quan một hàng "- A;" … "- Z.". L017 ghi tỷ lệ cũ 3369 : 5919 là lịch sử.
- Mẫu vàng mới `examples/ubnd/cong-van-ubnd-chap-thuan-dang-ky-xay-dung-vbqppl.docx` (bản Bạn sửa tay); `reference/thu-vien-mau-that.md` ghi khối Kính gửi của mẫu `cong-van-ubnd-tinh-chi-dao.docx` là kiểu cũ, không dùng làm khuôn.
- Script mới `scripts/dung_kinh_gui.py`: dựng lại khối Kính gửi của file đã có theo khung chuẩn (văn bản dựng tay, mẫu cũ, file Bạn gửi).
- `build_vb.py`: tỷ lệ cột 3681 : 9090; mẫu có sẵn bảng Kính gửi thì luôn thay bằng khung chuẩn, không ghi đè vào ô cũ.
- `qa_rules.py` R29 mở rộng sang văn bản ký hiệu /UBND (công văn cấp UBND tỉnh do Sở dự thảo); file lỗi `tests/fail/r29b-kinh-gui-ubnd-bang-mot-cot.docx`; quy tắc bất biến 27(a), `tests/rule-inventory.md` cập nhật.
- `plugin.json` 2.45.2 → 2.46.0.
