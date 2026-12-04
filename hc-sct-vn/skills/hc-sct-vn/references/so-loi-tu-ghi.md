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

### L002 — 04/12/2026 — Công văn tham gia ý kiến chủ trương đầu tư kết luận sự phù hợp với Chiến lược ngành hóa chất

- Lỗi: công văn của Sở tham gia ý kiến hồ sơ điều chỉnh dự án hóa chất (Ban Quản lý Khu kinh tế tỉnh hỏi "cho ý kiến về sự phù hợp với chiến lược phát triển ngành công nghiệp hóa chất") đã viết "Sở Công Thương nhất trí việc nâng công suất là phù hợp với định hướng của Chiến lược" và đề nghị Ban lấy ý kiến Bộ Công Thương theo khoản 3 Điều 2 Quyết định 726/QĐ-TTg. Chuyên viên phụ trách hóa chất chỉ ra Sở không phải cơ quan có thẩm quyền kết luận nội dung này; người dùng yêu cầu hoàn thiện theo ý kiến đó.
- Cách đúng: khoản 4 Điều 9 Nghị định 25/2026/NĐ-CP giao cơ quan quyết định, chấp thuận chủ trương đầu tư xem xét sự phù hợp của dự án hóa chất với Chiến lược; khoản 3 Điều 14 Nghị định 25/2026/NĐ-CP cho cơ quan đó lấy ý kiến Bộ Công Thương khi cần thiết về sự phù hợp với lĩnh vực công nghiệp hóa chất trọng điểm (khoản 1 Điều 6 Luật Hóa chất 69/2025). Sở chỉ nêu dữ kiện chuyên ngành (hóa chất thuộc Phụ lục I Nghị định 24/2026 nên thuộc lĩnh vực trọng điểm), dẫn hai điều khoản, đề nghị cơ quan đó xem xét, quyết định theo thẩm quyền; các ý thị trường, tính khả thi, điều kiện hóa chất, Kế hoạch sự cố vẫn góp ý đủ (ref 16 mục 5e, ref 19 mục 6.1).
- Ví dụ: hồ sơ nâng công suất axit photphoric nhiệt 6.600 lên 10.000 tấn/năm tại một khu công nghiệp, tháng 12/2026.
- Máy kiểm: check_facts.py rule `so-khong-ket-luan-phu-hop-chien-luoc-hoa-chat` (WARN).

