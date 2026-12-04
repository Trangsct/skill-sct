# Bộ biểu thanh toán kinh phí xây dựng văn bản quy phạm pháp luật

Ghi từ phiên 04/12/2026 (Bạn yêu cầu "ghi nhớ phiên này vào plugin để sau này thanh toán gì thì dùng"). Phiên đó dựng hai bộ:
bộ Nghị quyết số 14/2026/NQ-HĐND (mức chi khuyến công, 7 biểu) và bộ Quyết định số 16/2026/QĐ-UBND (Quy chế quản lý cụm công
nghiệp, 6 biểu), mỗi bộ kèm bảng tổng hợp Excel. Mẫu gốc là bộ 7 biểu Phòng Quản lý Thương mại làm cho Nghị quyết xúc tiến thương mại
và phụ lục "Kinh phí chi tiết các hoạt động thực hiện nhiệm vụ soạn thảo văn bản quy phạm pháp luật" của Sở.

Script: `scripts/build_thanh_toan_vbqppl.py <cau-hinh.json> <thư mục ra>`. Cấu hình mẫu: `examples/thanh-toan/vi-du-quyet-dinh-ubnd.json`.

## 1. Đầu vào phải có trước khi dựng (thiếu thì báo Bạn tải lên, không đoán)

| Đầu vào | Dùng để | Ghi chú |
|---|---|---|
| Quyết định thành lập Tổ soạn thảo (bản gốc) | danh sách người, chức danh lúc làm | Đọc số, ngày, thành viên bằng script từ bản gốc. Tra sổ văn bản đi theo số trước; không có tệp gốc thì nhờ Bạn tải lên |
| Mức khoán chi | số tiền từng mục | Mục 2 dưới đây; Nghị quyết HĐND và Quyết định UBND có hai cột khác nhau |
| Văn bản đã phát hành của quy trình | ghi vào cột "Nội dung chi", "Sản phẩm" | Tờ trình, văn bản xin ý kiến, báo cáo tiếp thu góp ý, báo cáo tiếp thu thẩm định, báo cáo tổng kết. Số, ngày lấy theo sổ văn bản đi |
| Bảng dự toán của Sở (nếu có) | đối chiếu mục nào được chi | Phụ lục dự toán chỉ điền những mục có sản phẩm |

## 2. Mức khoán chi — Nghị quyết 01/2026/NQ-HĐND ngày 09/02/2026 của HĐND tỉnh Lào Cai

Bản gốc: `van-ban-goc/2026.02.09-1.2026.NQ.HDND-Muc-khoan-chi-xay-dung-VBQPPL-cap-tinh.*` (Word, PDF, .txt). Hiệu lực 09/02/2026.

Tổng mức (Phụ lục I, nghìn đồng): Nghị quyết HĐND tỉnh 250.000 (soạn thảo 140.000); Quyết định UBND tỉnh 100.000 (soạn thảo 80.000);
Quyết định Chủ tịch UBND tỉnh 30.000 (soạn thảo 24.000). Sửa đổi, bổ sung 01 văn bản = 60 %; bãi bỏ = 30 % (Điều 2).

Nhiệm vụ soạn thảo (Phụ lục II mục A, nghìn đồng) — cơ quan chủ trì soạn thảo là đơn vị dự toán:

| Hoạt động | NQ HĐND | QĐ UBND | QĐ Chủ tịch |
|---|---|---|---|
| 1. Báo cáo tổng kết thi hành pháp luật | 7.000 | 4.000 | - |
| 2. Báo cáo đánh giá thực trạng quan hệ xã hội | 7.000 | 4.000 | - |
| 3. Tờ trình | 14.000 | 9.600 | 3.600 |
| 4. Dự thảo văn bản | 42.000 | 28.000 | 9.600 |
| 5. Báo cáo đánh giá tác động chính sách (chỉ Nghị quyết) | 14.000 | - | - |
| 6. Bản so sánh, thuyết minh | 7.000 | 4.000 | 1.200 |
| 7. Bản đánh giá thủ tục hành chính, phân cấp, khoa học công nghệ (nếu có) | 7.000 | 4.000 | 1.920 |
| 8. Họp hoặc lấy ý kiến bằng văn bản (04 cơ quan bắt buộc: Sở Tài chính, Sở Nội vụ, Sở Tư pháp, Sở Khoa học và Công nghệ) | 14.000 | 8.000 | 2.880 |
| 9. Lấy ý kiến cơ quan Đảng có thẩm quyền | 7.000 | 6.400 | 2.400 |
| 10. Tổng hợp, tiếp thu, giải trình ý kiến góp ý | 4.200 | 2.400 | 1.200 |
| 11. Tổng hợp, tiếp thu, giải trình ý kiến thẩm định | 2.800 | 1.600 | 1.200 |
| 12. Lấy ý kiến thành viên UBND, Lãnh đạo UBND | 14.000 | 8.000 | - |

Mục B (thẩm định) là của Sở Tư pháp, mục C (tổng hợp, trình) của Văn phòng UBND tỉnh, mục D (thẩm tra) của Văn phòng Đoàn ĐBQH và HĐND —
không đưa vào bộ biểu của Sở.

**Chuyển tiếp (khoản 6 Điều 5) — kiểm trước khi chọn mức:** việc làm TRƯỚC 01/01/2026 mà chưa thanh toán thì thanh toán theo mức
Nghị quyết 03/2023/NQ-HĐND (Lào Cai cũ); việc làm từ 01/01/2026 đến trước 09/02/2026 thì theo Nghị quyết 01/2026. Vụ 04/12/2026:
bộ Quyết định 16/2026 có xin ý kiến, tiếp thu thẩm định, Tờ trình đều trong tháng 10, 11, 12/2025 nhưng được dựng theo mức Nghị quyết 01/2026
— đã báo Bạn hỏi kế toán. Gặp lại: lập bảng ngày từng sản phẩm, báo ngay ở câu đầu, xin bản Nghị quyết 03/2023 nếu phải tính lại.

## 3. Cấu trúc bộ biểu

| Tệp | Nội dung |
|---|---|
| 1-BẢNG KÊ CHI TIẾT | mọi mục, từng người, tổng, bằng chữ; ký: Người lập · Lãnh đạo phòng duyệt · Lãnh đạo Sở duyệt (chữ in hoa) |
| 2-DS lĩnh tiền đề cương, dự thảo | phần "Dự thảo" (tách khỏi chỉnh lý, xem mục 4) |
| 3-DS lĩnh tiền Tờ trình | mục Tờ trình |
| 4-DS tiếp thu ý kiến tham gia và thẩm định | so sánh thuyết minh + tổng hợp góp ý + tiếp thu thẩm định, có dòng "Tổng cộng theo người thực hiện" để ký một lần |
| 5-DS tham gia ý kiến | mục lấy ý kiến bằng văn bản |
| 6-DS báo cáo tổng kết (và đánh giá tác động nếu là Nghị quyết) | chỉ khi có báo cáo thật trong sổ văn bản đi |
| 7-DS chỉnh lý đề cương, Tờ trình, dự thảo (04 lần) | ba mục chỉnh lý |
| Tổng hợp (.xlsx) | Phụ lục "Kinh phí chi tiết các hoạt động…", cột Hoạt động · Sản phẩm · Mức khoán chi (Sửa đổi / Bãi bỏ / Xây dựng mới), nghìn đồng, dòng mục là công thức SUM |

Danh sách lĩnh tiền: ký Người lập · Trưởng phòng · Kế toán trưởng · Thủ trưởng đơn vị. Thủ trưởng đơn vị là Giám đốc Sở (Bạn chọn
04/12/2026), vì Phó Giám đốc trong Tổ có tên nhận tiền thì không tự ký duyệt. Lãnh đạo Sở duyệt bảng kê là Phó Giám đốc phụ trách Phòng
hiện nay; Trưởng phòng ký là Trưởng phòng hiện nay (không phải người giữ chức lúc soạn). Chức danh trong danh sách ghi theo quyết định
thành lập Tổ (chức danh lúc làm). Người lập: thư ký Tổ, không có thư ký thì chuyên viên phụ trách lĩnh vực.

## 4. Cách chia tiền (Bạn chốt 04/12/2026)

- Lãnh đạo Sở trong Tổ giữ đúng tỷ lệ phần Phó Giám đốc trong mẫu Phòng Quản lý Thương mại theo từng mục (Tờ trình 5/14, dự thảo 5/15,
  lấy ý kiến 3,8/14, chỉnh lý đề cương 3/7, chỉnh lý Tờ trình 4/10, chỉnh lý dự thảo 4/10; các mục so sánh, tổng hợp góp ý, tiếp thu
  thẩm định không có phần lãnh đạo Sở); nhiều lãnh đạo Sở thì chia đều phần đó.
- Phần còn lại chia ĐỀU cho mọi thành viên khác có tên trong quyết định thành lập Tổ (kể cả chuyên viên Văn phòng Sở — vụ 04/12/2026 bị bỏ
  sót, người nhờ làm phải nhắc thêm vào mọi mục).
- Làm tròn xuống 100.000 đồng, phần lẻ cộng 100.000 đồng cho người xếp trên theo thứ tự trong quyết định thành lập Tổ.
- Mục "Dự thảo" của Phụ lục II tách thành "đề cương chi tiết, dự thảo" (15/42) và "chỉnh lý đề cương, Tờ trình, dự thảo 04 lần" (27/42,
  chia tiếp 7 : 10 : 10) như mẫu; với Quyết định UBND (28.000) là 10.000 + 18.000 (4.600 + 6.700 + 6.700).
- Hỏi Bạn cách chia khi mẫu không áp được (Tổ có nhiều lãnh đạo Sở, có người ngoài Sở…). Bạn tự chia một mục thì ghi `"chia"` trong cấu hình.

## 5. Các điểm đã bị sửa trong phiên 04/12/2026 — không lặp lại

- **Chỉ đưa mục có sản phẩm thật.** Không tổ chức họp thì mục 8 chỉ là "lấy ý kiến tham gia bằng văn bản của 4 sở", không có dòng chủ trì
  họp, thành viên dự họp, biên bản (người nhờ làm nhắc). Báo cáo tổng kết, đánh giá thủ tục hành chính, ý kiến cơ quan Đảng: chỉ đưa vào khi sổ
  văn bản đi có văn bản của Sở; không có thì nêu trong câu trả lời để Bạn quyết.
- **Các bộ thanh toán không liên quan nhau — không cộng tổng chung**, mỗi bộ một bảng tổng hợp riêng (Bạn nhắc 04/12/2026).
- **Ô ký rộng:** khoảng ký giữa chức danh và họ tên cao 4 cm (Bạn bảo "dãn rộng các ô ký ra chút"; 2,8 cm là chật).
- Số, ngày báo cáo, tờ trình lấy theo sổ văn bản đi, không chép từ bảng dự toán (vụ Báo cáo 2125/BC-SCT: dự toán ghi 20/3/2026, sổ ghi
  20/4/2026) — gặp chênh lệch thì sửa theo sổ và báo Bạn một dòng.
- Ngày lập: để trống ngày, ghi tháng năm hiện tại.
- Tên tệp: không dấu phẩy (quy tắc tên tệp giao); bộ đã chốt gửi lại nguyên bộ, không gửi lẻ.
- Tin Zalo kèm theo cho người nhờ: một câu, nêu tổng số tiền và điểm cần họ kiểm.
