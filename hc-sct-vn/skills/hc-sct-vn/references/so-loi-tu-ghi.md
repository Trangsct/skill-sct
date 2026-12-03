# Sổ lỗi tự ghi — hc-sct-vn

Lỗi Bạn chỉ ra trong phiên, Claude ghi ngay theo CLAUDE.md mục "Tự ghi lỗi" (Bạn chốt 17/10/2026). Đọc tệp này trước khi
soạn văn bản thuộc lĩnh vực của plugin. Định dạng mỗi mục và cách kiểm: `scripts/check_anti_error_format.py` ở gốc kho.
Lỗi kiểm được bằng máy thì kèm quy tắc trong `qa_rules.py` (vbhc-vn) hoặc `check_facts.py` và ghi mã ở dòng "Máy kiểm".
Yêu cầu riêng cho MỘT văn bản không ghi ở đây mà ghi vào `trang-thai/<hồ sơ>.md` mục "Yêu cầu riêng một lần".

### L001 — 03/12/2026 — Thẩm định Giấy phép nhập khẩu nhóm 1 đặt yêu cầu ngoài khoản 5 Điều 14 Nghị định 26/2026

- Lỗi: thẩm định hồ sơ Giấy phép nhập khẩu hóa chất cần kiểm soát đặc biệt nhóm 1 (doanh nghiệp nhập để sử dụng) đã kết luận "chưa đủ cơ sở trình" và soạn công văn đòi giải trình ba điểm không có trong quy định: (1) so tốc độ sử dụng ghi trong báo cáo với định mức, kế hoạch sản xuất do doanh nghiệp tự nêu; (2) bắt bổ sung kế hoạch sản xuất năm sau làm căn cứ khối lượng nhập; (3) bắt nêu phương án lưu chứa, sức chứa kho. Chuyên viên phụ trách chỉ ra hồ sơ đủ điều kiện cấp, người dùng yêu cầu rà lại khách quan.
- Cách đúng: điều kiện được nhập khẩu để sử dụng chỉ là đã công bố loại hóa chất, mục đích sử dụng trên Cơ sở dữ liệu chuyên ngành hóa chất (điểm c khoản 3 Điều 12 Luật Hóa chất 69/2025; khoản 3 Điều 14, Điều 15 NĐ 26/2026). Hồ sơ chỉ gồm các điểm a, b, c, d (và đ, e, g nếu thuộc diện) khoản 5 Điều 14 NĐ 26; cơ quan cấp phép "kiểm tra hồ sơ và cấp" trong 05 ngày làm việc (điểm c mục 1.2 phần A Phụ lục I NQ 19/2026). Thông báo bổ sung (điểm b khoản 6 Điều 14) chỉ khi thiếu thành phần hoặc thành phần không hợp lệ (hóa đơn, phiếu an toàn hóa chất, báo cáo sai lệch với chính các giấy phép đã cấp). Khối lượng nhập do hóa đơn quyết định; không đòi định mức, kế hoạch năm sau, phương án kho. Nhận xét về tốc độ sử dụng, sức chứa kho nếu thấy bất thường thì ghi để đưa vào kế hoạch kiểm tra, không biến thành điều kiện cấp phép. Dữ kiện nhận dạng tổ chức (tên, điện thoại, lần đăng ký thay đổi) trong dự thảo Giấy phép lấy từ bản đăng ký kinh doanh trong hồ sơ, không chép từ văn bản đề nghị (GATE đầu SKILL.md).
- Ví dụ: hồ sơ nhập khẩu 176.000 kg nhựa polyester chứa styrene 25%–45% của một công ty đá nhân tạo, nộp 02/12/2026; công văn đòi giải trình không được ban hành, hồ sơ trình cấp theo dự thảo của chuyên viên.
- Máy kiểm: không (loại N — nội dung pháp lý).
