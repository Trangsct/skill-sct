# qlks-sct-vn 2.13.0 — 29/11/2026 — Bản trỏ dự thảo trình phê duyệt điều chỉnh Quy hoạch khoáng sản nhóm I (ref 30)

- Reference 30 mới (bản trỏ): phần Lào Cai của 06 Phụ lục dự thảo trình phê duyệt (bản 10/2026, chưa ký) nằm ở `quy-hoach-ct-vn` reference 16; không nhân bản dữ liệu.
- SKILL.md: dòng ref 30 trong cây thư mục và mục dẫn sang plugin quy hoạch.
- `plugin.json` 2.12.1 → 2.13.0.

# qlks-sct-vn 2.14.0 — 29/11/2026 — Danh sách giấy phép khai thác khoáng sản bảng 03/9/2026 (ref 10 mục I.4)

- Lưu bản gốc bảng "Danh sách giấy phép khai thác khoáng sản" (Yên Bái cũ + Lào Cai cũ + mỏ cấp mới) do Phòng Quản lý Khoáng sản cung cấp ngày 29/11/2026 vào `du-lieu/` (02 tệp `.xls`: bản lưu 03/9/2026 và bản mở lại 29/11/2026).
- `du-lieu/ds-gp-khai-thac-03-9-2026.csv`: 222 dòng, ngày tháng đã chuẩn hóa, thêm cột vùng và cột còn hạn / quá ngày hết hạn tính đến 29/11/2026.
- Reference 10 mục I.4 mới: thống kê theo vùng, cơ quan cấp, loại khoáng sản; 14 dòng quá ngày hết hạn chưa ghi chú; 21 giấy phép hết hạn đến 31/12/2027; 11 dòng cấp mới; 4 chỗ phải đối chiếu.
- SKILL.md mục VI, cây thư mục. `plugin.json` 2.13.0 → 2.14.0.

# qlks-sct-vn 2.14.1 — 29/11/2026 — Chỉnh 3 chỗ trong bảng giấy phép khai thác 03/9/2026

- CSV: số giấy phép 1319/GP-UBND (bảng gốc ghi thiếu dấu gạch; khớp sổ văn bản đến); ô diện tích dòng 568/XN-UBND để trống chờ đối chiếu Giấy xác nhận (bảng gốc ghi "1483"); thêm cột `Nhom_thong_ke`.
- `du-lieu/2026.11.29. Danh sách giấy phép khai thác khoáng sản trên địa bàn tỉnh Lào Cai.xlsx`: danh sách 222 dòng và bảng tổng hợp toàn tỉnh tính lại (thay khối thống kê công thức cũ của bảng gốc).
- Reference 10 mục I.4: ghi các chỗ đã chỉnh và bảng tổng hợp toàn tỉnh. `plugin.json` 2.14.0 → 2.14.1.
