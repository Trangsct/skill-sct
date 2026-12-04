# CHANGELOG vbhc-vn v2.47.0 — 04/12/2026 — Bộ biểu thanh toán kinh phí xây dựng văn bản quy phạm pháp luật

- Bạn yêu cầu ghi nhớ phiên dựng bộ thanh toán Nghị quyết 14/2026/NQ-HĐND và Quyết định 16/2026/QĐ-UBND để dùng lại cho các lần thanh toán sau.
- Reference mới `reference/thanh-toan-kinh-phi-vbqppl.md`: đầu vào bắt buộc; mức khoán chi Phụ lục I, II Nghị quyết 01/2026/NQ-HĐND (cột Nghị quyết HĐND, Quyết định UBND, Quyết định Chủ tịch); quy định chuyển tiếp khoản 6 Điều 5 (việc làm trước 01/01/2026 theo Nghị quyết 03/2023/NQ-HĐND); cấu trúc 7 biểu + bảng tổng hợp; người ký; cách chia Bạn chốt; các điểm đã bị sửa (không họp thì không có dòng họp, thêm đủ thành viên Tổ, không cộng tổng hai bộ, ô ký 4 cm, số ngày theo sổ văn bản đi).
- Script mới `scripts/build_thanh_toan_vbqppl.py`: dựng bảng kê, danh sách lĩnh tiền (một mục hoặc nhiều mục, có dòng tổng theo người), bảng tổng hợp Excel theo mẫu phụ lục, đọc số thành chữ; cấu hình JSON, mẫu `examples/thanh-toan/vi-du-quyet-dinh-ubnd.json` (tên người giả định).
- Nạp bản gốc Nghị quyết 01/2026/NQ-HĐND ngày 09/02/2026 (Word, PDF, bản chữ .txt) vào `van-ban-goc/` (từ Hộp thư nạp kho; hai PR tự động #328, #329 xếp nhầm vào xd-sct-vn đã đóng).
- `plugin.json` 2.46.0 → 2.47.0.
