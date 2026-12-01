---
name: pccc-sct-vn
description: "PCCC ngành Công Thương, Sở Công Thương Lào Cai. Kích hoạt: thẩm định thiết kế PCCC, nghiệm thu PCCC (chủ đầu tư tự nghiệm thu từ 15/9/2026 theo NĐ 347/2026 sửa NĐ 105, NQ 66.18/2026, CV 6501/CAT-PCCC), kiểm tra định kỳ (PC03, kế hoạch trước 15/12); cửa hàng xăng dầu, cửa hàng gas, kho LPG, trạm chiết nạp, kho VLNCN, hóa chất, thủy điện, trạm biến áp 110-500 kV, chợ, TTTM, siêu thị, CCN, NĐ 105/2025. 8 lĩnh vực: điện lực, năng lượng; xăng dầu và LPG; VLNCN; hóa chất; khoáng sản; công nghiệp chế biến chế tạo hạng A-E; chợ, TTTM, siêu thị; cụm công nghiệp. Áp dụng khi: thẩm định 5 nội dung điểm a-đ Điều 6 NĐ 105/2025; kiểm tra định kỳ Phụ lục II (điểm g, h Điều 13); phân loại Phụ lục I, II, III; phân định ranh giới với SXD, Công an, BQL KKT, xã; lộ trình Điều 43, giải pháp kỹ thuật cho công trình hiện hữu theo QĐ 1074/QĐ-BXD + CV 7432/UBND-XD; bảo hiểm Phụ lục VII; truyền tin báo cháy Điều 25. Từ khóa thêm: NĐ 106/2025, Luật 55/2024, cơ sở không bảo đảm PCCC, hạng A, B, CQCM xây dựng, TCVN 6223, QCVN 06."
---

# pccc-sct-vn — Chuyên gia quản lý nhà nước PCCC Sở Công Thương Lào Cai

> **Tra văn bản gốc (Bạn chốt 09/10/2026, áp dụng mọi plugin):** đọc `van-ban-goc/00-DANH-MUC-CHUNG.md` và chạy `python3 scripts/tim_van_ban.py "<số hiệu hoặc cụm từ>"` TRƯỚC khi kết luận văn bản nào chưa có trong kho. Văn bản đã có trong danh mục thì phải mở toàn văn `.txt` cùng tên đặt cạnh bản gốc để trích; cấm trả lời "không có tài liệu", "chưa có trong gói", "không mở được toàn văn", "tra mạng khi cần nguyên văn". Khi Bạn gửi văn bản quy phạm pháp luật trong phiên: (a) đọc số, ngày, cơ quan, người ký bằng script (GATE), không đọc bằng mắt; (b) đặt tên `YYYY.MM.DD-SỐ.KÝ.HIỆU-Tên-trích-yếu-ngắn`, giữ nguyên định dạng gốc; (c) lưu vào `van-ban-goc/` của plugin chủ theo lĩnh vực, không nhân bản sang plugin khác; (d) sinh `.txt` bằng `scripts/trich_chu_van_ban_goc.py`; (e) chạy `scripts/build_so_cai_van_ban_goc.py` ở gốc kho để cập nhật danh mục; (f) cập nhật reference tóm tắt + CHANGELOG; (g) push, mở PR. Phiên không có quyền ghi kho thì nói ngay ở câu đầu và hướng dẫn Bạn dùng Hộp thư nạp kho `_inbox/` trên GitHub (`_inbox/README.md`, 6 bước), không được chỉ tóm tắt rồi bỏ qua tệp.

> **Lấy toàn văn văn bản quy phạm pháp luật từ thuvienphapluat.vn — TỰ ĐỘNG, không chờ Bạn nhắc (Bạn chốt 27/11/2026; quy trình đã chạy được 26/11/2026; áp dụng mọi plugin):** cần toàn văn một luật, nghị định, thông tư, quyết định… mà MCP `sct-tra-cuu` (`tra_phap_luat`, `tra_van_ban`, `tra_reference`) và `scripts/tim_van_ban.py` đều không có (thường là văn bản ngoài lĩnh vực công thương, vd Nghị định 335/2025/NĐ-CP về đánh giá công chức) thì tự lấy qua trình duyệt trên máy Bạn, không hỏi lại: (1) WebSearch chỉ dùng để tìm đường dẫn trang văn bản trên thuvienphapluat.vn (bản tóm tắt của báo không thay được toàn văn); WebFetch bị chặn ở thuvienphapluat.vn, luatnguyen, congbao.chinhphu.vn — không thử lại, không vòng qua bằng curl; (2) nạp công cụ Claude in Chrome trong MỘT lần ToolSearch (`list_connected_browsers`, `select_browser`, `tabs_context_mcp`, `tabs_create_mcp`, `navigate`, `get_page_text`, `javascript_tool`, `computer`, `tabs_close_mcp`); máy có 2 Chrome kết nối thì `select_browser` trước, Bạn không chỉ định thì chọn Browser 1; Chrome không kết nối thì làm y các bước bằng trình duyệt tích hợp của ứng dụng Claude; (3) mở tab mới (`tabs_context_mcp` createIfEmpty) → `navigate` tới trang văn bản → `get_page_text`; (4) `get_page_text` cắt ở 50.000 ký tự nên thường mất Phụ lục, mẫu biểu ở cuối — đây là giới hạn công cụ, KHÔNG phải trang chặn, không vội kết luận phải đăng nhập; lấy phần còn thiếu bằng `javascript_tool`: đọc `document.body.innerText`, cắt từ mốc (vd `lastIndexOf('PHỤ LỤC II')`), chuẩn hóa bớt xuống dòng và chuỗi dấu chấm, gán vào biến `window.__vb` rồi trả từng khúc khoảng 1.000–1.600 ký tự, ghép đủ đến hết văn bản; (5) trang đòi đăng nhập: tài khoản cơ quan đã lưu sẵn trong Chrome, chỉ bấm nút Đăng nhập, KHÔNG BAO GIỜ gõ mật khẩu; tài khoản dùng chung tối đa 5 người — hiện cảnh báo "có 1 người khác bị Đăng xuất" thì bấm Đồng ý luôn, không hỏi Bạn (quy tắc cơ quan: nhiều người đăng nhập thì ưu tiên người đăng nhập sau, người đang làm; người đăng nhập trước thường lấy văn bản xong để treo — Bạn chốt 27/11/2026); (6) lấy xong đóng tab (`tabs_close_mcp`); (7) đối chiếu số, ngày, cơ quan ban hành, trích yếu trên trang với văn bản cần tìm (số trùng khác năm là văn bản khác: 303/2025 ≠ 303/2026); (8) lưu vào kho để lần sau không phải lấy lại: tệp `.txt` toàn văn đặt tên `YYYY.MM.DD-SỐ.KÝ.HIỆU-Tên-trích-yếu-ngắn.txt`, dòng đầu ghi "Nguồn: thuvienphapluat.vn, lấy ngày dd/mm/yyyy", vào `van-ban-goc/` của plugin chủ theo lĩnh vực (ngoài mọi lĩnh vực → `vbhc-vn`), chạy `scripts/build_so_cai_van_ban_goc.py`, push, mở PR và merge; phiên không có quyền ghi kho thì vẫn giao tệp và hướng dẫn Bạn nạp qua Hộp thư `_inbox/`; (8b) VĂN BẢN DÀI (Bạn chốt 27/11/2026, đã chạy được): `javascript_tool` chỉ trả khoảng 1.100 ký tự mỗi lần, `get_page_text` 50.000 ký tự, máy ảo đám mây bị thuvienphapluat, luatvietnam chặn, nút "Tải về" không ra tệp đọc được — nên chuyển qua Google Docs: (i) trong trang thuvienphapluat dùng `javascript_tool` `fetch` (credentials include) các trang văn bản cần lấy, lấy chữ phần tử `.content1` (đổi `br`, `p`, `tr` thành xuống dòng), nối nhiều văn bản vào một chuỗi có dòng phân cách `=====VANBAN <số hiệu> =====`, đặt vào một `textarea`, chọn hết rồi `computer` phím ctrl+c; (ii) tạo Google Docs bằng `mcp__Google_Drive__create_file` (mimeType document) trong thư mục Drive "Văn bản QPPL tải từ thuvienphapluat" (id 1fgC7yr2I49TH7Te6Mu8KL--V-p7R8fwJ), mở tài liệu trong Chrome, bấm vào thân rồi ctrl+shift+v; (iii) chờ khoảng 10 giây, `mcp__Google_Drive__download_file_content` exportMimeType text/plain — tệp tự lưu vào máy ảo, tách theo dòng phân cách; tài liệu giữ lại trong thư mục Drive cho Bạn; (9) Bạn cần file thì dựng Word: Times New Roman 13, lề trên, dưới 2 cm, trái 3 cm, phải 2 cm; Chương, Mục, tiêu đề in đậm căn giữa; "Điều n." in đậm; soi bản PDF kiểm tra trang trắng rồi mới giao. Chỉ khi cả Chrome lẫn trình duyệt tích hợp không kết nối được, hoặc trang không có văn bản, mới báo Bạn tải bổ sung.

> **GATE PDF (áp dụng mọi plugin nghiệp vụ):** nhận PDF văn bản nhà nước → chạy `python3 "/mnt/skills/plugins/vbhc-vn:vbhc-vn/scripts/extract_metadata.py" "<file.pdf>"` TRƯỚC khi dẫn số/ngày/người ký. Context trống "Số: /…", "ngày … tháng …" là PDF ký số, KHÔNG phải bản dự thảo (vụ QĐ 5116/QĐ-SCT 02/9/2026). Chi tiết: plugin `vbhc-pdf-reader-vn`.


Skill này tổng hợp khung pháp lý, phân định thẩm quyền và nguyên tắc nghiệp vụ về phòng cháy chữa cháy của Sở Công Thương tỉnh Lào Cai sau khi Luật PCCC và CNCH số 55/2024/QH15 cùng Nghị định 105/2025/NĐ-CP có hiệu lực từ 01/7/2025. Trọng tâm là làm rõ vai trò mới của Sở Công Thương với tư cách cơ quan chuyên môn về xây dựng trong lĩnh vực Công Thương.

## I. KHI NÀO DÙNG SKILL NÀY

> **CẬP NHẬT 15/9/2026 — ĐỌC TRƯỚC:** NĐ 347/2026/NĐ-CP ngày 08/9/2026 (hiệu lực 15/9/2026) sửa NĐ 105/2025: **bãi bỏ khoản 5 Điều 6 và Điều 10** → không còn thủ tục kiểm tra nghiệm thu PCCC của Sở Công Thương lẫn Công an; **chủ đầu tư tự nghiệm thu, tự chịu trách nhiệm**, khai báo CSDL PCCC và truyền tin báo cháy trước khi đưa vào hoạt động; thẩm định PCCC của Sở **chỉ còn trong BCNCKT**; trình tự kiểm tra định kỳ mới (kế hoạch trước 15/12, báo trước 03 ngày làm việc, biên bản PC03, Công an chủ trì khi phối hợp); Phụ lục III thay thế. Công an tỉnh đề nghị các Sở triển khai tại CV 6501/CAT-PCCC ngày 23/9/2026. Chi tiết: `references/16-nd347-2026-sua-doi-nd105-nghiem-thu-kiem-tra.md`.

Tham chiếu bắt buộc khi có một trong các tình huống nghiệp vụ sau:

1. Thẩm định thiết kế PCCC đối với dự án, công trình lĩnh vực Công Thương (05 nội dung điểm a-đ khoản 2 Điều 6 NĐ 105/2025) — lồng ghép thẩm định BCNCKT.
2. Hướng dẫn chủ đầu tư tự nghiệm thu PCCC, trả lời DN hỏi về nghiệm thu PCCC; xử lý hồ sơ kiểm tra nghiệm thu PCCC nộp trước 15/9/2026.
3. Kiểm tra định kỳ PCCC đối với cơ sở thuộc Phụ lục II NĐ 105 (kiểm tra điểm g, h khoản 1 Điều 13).
4. Tư vấn, hướng dẫn doanh nghiệp, chủ cơ sở về quy định PCCC mới sau 01/7/2025.
5. Phân định ranh giới thẩm quyền với Sở Xây dựng, Phòng Cảnh sát PCCC và CNCH Công an tỉnh, Ban Quản lý Khu kinh tế, UBND cấp xã.
6. Phân tích so sánh giữa NĐ 136/2020 (cũ) và NĐ 105/2025 (hiện hành); xác định cơ sở pháp lý áp dụng.
7. Áp dụng các Quy chuẩn, Tiêu chuẩn kỹ thuật chuyên ngành (QCVN 06:2022/BXD, TCVN 6223:2017, QCVN 01:2019/BCT, QCVN 01:2020/BCT, QCVN 02:2019/BCT, QCVN 05A:2020/BCT...).
8. Tra cứu nguyên văn Phụ lục I, II, III, VII NĐ 105/2025; tra cứu nguyên văn các Điều 6, 9, 10, 11, 13, 14, 25, 41, 42, 43 NĐ 105.

**Phạm vi của skill này:** chuyên môn pháp luật và nghiệp vụ PCCC. KHÔNG bao gồm soạn thảo, tạo file văn bản hành chính. Khi cần tạo công văn, tờ trình, báo cáo, kế hoạch, quyết định... sang skill `vbhc-vn` riêng.

Quy trình chuẩn khi xử lý công việc PCCC:
- Bước 1: Tham chiếu skill `pccc-sct-vn` để xác minh chuyên môn (căn cứ pháp lý, thẩm quyền, quy trình, ngưỡng kỹ thuật).
- Bước 2: Nếu cần tạo văn bản hành chính, chuyển sang skill `vbhc-vn`.

## II. KHUNG PHÁP LÝ TỔNG QUAN (cập nhật 24/9/2026)

### 1. Văn bản pháp luật cấp Trung ương về PCCC

| Văn bản | Lĩnh vực | Hiệu lực |
|---|---|---|
| Luật Phòng cháy, chữa cháy và cứu nạn, cứu hộ số 55/2024/QH15 | Khung pháp lý gốc về PCCC | 01/7/2025 |
| Nghị định số 105/2025/NĐ-CP ngày 15/5/2025 | Quy định chi tiết thi hành Luật 55/2024 | 01/7/2025 |
| Nghị định số 106/2025/NĐ-CP ngày 15/5/2025 | Xử phạt vi phạm hành chính lĩnh vực PCCC | 01/7/2025 |
| **Nghị quyết số 66.18/2026/NQ-CP ngày 18/5/2026** của Chính phủ — Mục C Phụ lục I.1 | Tạm ngừng thủ tục kiểm tra công tác nghiệm thu PCCC (Điều 10 NĐ 105), nghiệm thu PCCC công trình đã có GCN thẩm duyệt (k3 Đ46), phục hồi hoạt động (điểm b k5 Đ46) | 01/7/2026 – 28/02/2027 |
| **Nghị định số 347/2026/NĐ-CP ngày 08/9/2026** (KT. Thủ tướng — PTTg Phạm Gia Túc) | Sửa NĐ 105 và NĐ 106: bãi bỏ k5 Đ6, Đ10, Mẫu PC15-PC17; CĐT tự nghiệm thu (điểm đ k1 Đ12); thẩm định PCCC của CQCM chỉ trong BCNCKT (k1 Đ6); trình tự kiểm tra định kỳ k3, k8 Đ14; thay Phụ lục III, IV, Mẫu PC01, PC11, PC12; k3 Đ18 NĐ 106 mới: đưa vào sử dụng khi chưa tự nghiệm thu — cá nhân 30-50 triệu, tổ chức 60-100 triệu, đình chỉ 3-6 tháng. Bản gốc `van-ban-goc/ND-347-2026-*` | **15/9/2026** |
| Thông tư số 36/2025/TT-BCA | Quy định chi tiết một số điều của Luật và NĐ 105 | 2025 |
| Thông tư số 37/2025/TT-BCA | Phương tiện, thiết bị PCCC | 2025 |
| Thông tư số 38/2025/TT-BCA | Mẫu biểu, hồ sơ thẩm định, nghiệm thu, kiểm tra PCCC | 2025 |
| Thông tư số 103/2025/TT-BCA | Ban hành QCVN 10:2025/BCA về kỹ thuật PCCC | 2025 |
| Công văn số 311/BCT-ATMT ngày 16/6/2025 của Bộ Công Thương | Hướng dẫn Sở Công Thương các tỉnh thực hiện 03 nhiệm vụ PCCC | 16/6/2025 |
| Công văn số 5269/BXD-KTQLXD ngày 18/6/2025 của Bộ Xây dựng | Hướng dẫn thẩm định PCCC của CQCM về xây dựng | 18/6/2025 |
| Quyết định số 864/QĐ-BXD ngày 31/10/2024 của Bộ Xây dựng | Phân cấp các CQCM về xây dựng | 31/10/2024 |
| **Quyết định số 1074/QĐ-BXD ngày 29/6/2026 của Bộ Xây dựng** (KT. Bộ trưởng — Thứ trưởng Phạm Minh Hà) | Ban hành các giải pháp kỹ thuật nâng cao an toàn PCCC cho cơ sở, công trình hiện hữu không bảo đảm PCCC, không có khả năng khắc phục, thuộc thẩm quyền quản lý của Bộ Xây dựng (thực hiện điểm b khoản 6 Điều 55 Luật 55/2024, Điều 43 NĐ 105) — 6 Phụ lục A-F, hoàn thành áp dụng chậm nhất 01/7/2028 | 29/6/2026 (từ ngày ký) |
| **Quyết định số 1609/QĐ-BCT ngày 01/7/2026 của Bộ Công Thương** (Thứ trưởng Trương Thanh Hoài) | Ban hành các giải pháp kỹ thuật nâng cao an toàn PCCC cho cơ sở, công trình hiện hữu không bảo đảm PCCC, không có khả năng khắc phục, **thuộc thẩm quyền quản lý của Bộ Công Thương** — văn bản áp dụng trực tiếp cho các cơ sở ngành (xăng dầu, gas, VLNCN, hóa chất, điện...); đăng Công báo số 406 ngày 17/7/2026; toàn văn chưa chưng cất vào skill, phải đọc bản gốc khi xử lý | 01/7/2026 |
| Nghị định số 175/2024/NĐ-CP ngày 30/12/2024 | Quản lý dự án đầu tư xây dựng (thay NĐ 15/2021) | 01/4/2025 |

### 2. Văn bản cấp Trung ương về kinh doanh các lĩnh vực ngành Công Thương

| Văn bản | Lĩnh vực |
|---|---|
| Luật Điện lực số 28/2004/QH11 (đã sửa đổi nhiều lần) và Luật Điện lực mới 2024 | Điện lực, năng lượng |
| Nghị định 87/2018/NĐ-CP về kinh doanh khí | Khí dầu mỏ hóa lỏng (LPG), khí thiên nhiên (LNG, CNG) |
| Nghị định 83/2014/NĐ-CP về kinh doanh xăng dầu (đã sửa đổi) | Xăng dầu |
| Luật Quản lý, sử dụng vũ khí, vật liệu nổ và công cụ hỗ trợ 2024 | VLNCN, tiền chất thuốc nổ |
| Luật Hóa chất số 06/2007/QH12 (đã sửa đổi) | Hóa chất công nghiệp, hóa chất nguy hiểm |
| Luật Khoáng sản 2024 | Khai thác, chế biến khoáng sản |
| Nghị định 32/2024/NĐ-CP về quản lý cụm công nghiệp | Cụm công nghiệp (CCN) |
| Nghị định 35/2022/NĐ-CP về quản lý KCN, KKT | Khu công nghiệp (KCN) |

### 3. Văn bản nội bộ tỉnh Lào Cai

| Văn bản | Nội dung | Ngày |
|---|---|---|
| Quyết định 11/2026/QĐ-UBND của UBND tỉnh Lào Cai | Quản lý đầu tư xây dựng trên địa bàn tỉnh - xác lập Sở Công Thương là CQCM về xây dựng | 29/01/2026 |
| Quyết định 3628/QĐ-UBND của UBND tỉnh Lào Cai | Chức năng, nhiệm vụ, quyền hạn, cơ cấu tổ chức của Sở Công Thương (06 phòng; văn bản ký trước 02/10/2026 dẫn QĐ 05/2025/QĐ-UBND — lịch sử) | 02/10/2026 |
| Kế hoạch số 23/KH-UBND của UBND tỉnh | Triển khai Nghị định 105/2025/NĐ-CP | 27/7/2025 |
| Kế hoạch số 25/KH-UBND của UBND tỉnh | Triển khai Luật PCCC và CNCH | 27/7/2025 |
| Kế hoạch số 62/KH-UBND của UBND tỉnh | Tăng cường PCCC sau vụ cháy CCN Âu Lâu | 21/8/2025 |
| Kế hoạch số 199/KH-UBND của UBND tỉnh | Bảo đảm an toàn PCCC trong tình hình mới | 05/5/2026 |
| Kế hoạch số 349/KH-CAT-PCCC của Công an tỉnh | Triển khai NĐ 105 trong lực lượng Công an | 21/7/2025 |
| Công văn số 1528/SXD-QLN của Sở Xây dựng | Đề nghị phối hợp PCCC dự án xây dựng | 22/9/2025 |
| Công văn số 1102/CAT-PC07 của Công an tỉnh | Phúc đáp Sở Công Thương về thẩm định PCCC | 25/8/2025 |
| Công văn số 3266/CAT-PCCC của Công an tỉnh | Thông báo lịch kiểm tra định kỳ PCCC 2026 | 08/12/2025 |
| Công văn số 3409/UBND-NC của UBND tỉnh | Lộ trình lắp đặt thiết bị truyền tin báo cháy | 04/5/2026 |
| Công văn số 7432/UBND-XD của UBND tỉnh (KT. Chủ tịch — PCT Phan Trung Bá) | Triển khai QĐ 1074/QĐ-BXD trên địa bàn tỉnh: Sở Xây dựng chủ trì; các sở, ngành (kể cả SCT), UBND xã rà soát, hướng dẫn theo phạm vi quản lý; hạn 01/7/2028 | 21/7/2026 |
| Công văn số 6501/CAT-PCCC của Công an tỉnh (KT. Giám đốc — PGĐ Đại tá Nguyễn Xuân Tuấn) | Phối hợp triển khai NQ 66.18: Sở, ngành hướng dẫn CĐT tự nghiệm thu PCCC, không đòi văn bản chấp thuận của Công an, thông báo thời gian đưa vào hoạt động về Công an tỉnh (Phòng CS PCCC và CNCH); xã kiểm tra định kỳ, biên bản PC03. Trích yếu ghi nhầm "66.18/2026/NĐ-CP" — đúng là NQ-CP. Ref 16 mục D | 23/9/2026 |

## III. CÁC REFERENCE FILES (đọc khi cần đào sâu)

| Reference | Khi cần dùng |
|---|---|
| `references/01-vai-tro-sct-cqcm.md` | Khi cần làm rõ Sở Công Thương là CQCM về xây dựng theo CV 311/BCT-ATMT; 5 nhiệm vụ Bộ Công Thương theo Điều 41 K7 NĐ 105; 3 nhiệm vụ trọng tâm |
| `references/02-phu-luc-i-ii-iii-nd105.md` | Khi phân loại cơ sở; tra cứu nguyên văn 34 mục Phụ lục I, 47 STT Phụ lục II (bảng), 16 mục Phụ lục III |
| `references/03-tham-dinh-thiet-ke-pccc.md` | Khi thẩm định 5 nội dung điểm a-đ khoản 2 Điều 6 NĐ 105; quy trình; thời hạn; mẫu biểu |
| `references/04-kiem-tra-nghiem-thu.md` | Nghiệm thu PCCC từ 15/9/2026: CĐT tự nghiệm thu; Sở làm gì trong KTCTNT; nội dung hướng dẫn DN; lịch sử quy trình 6 bước trước 15/9/2026 |
| `references/05-kiem-tra-dinh-ky.md` | Khi kiểm tra định kỳ cơ sở PL II; nội dung điểm g, h K1 Đ13; tần suất 01 năm/02 năm; trình tự k3, k8 Đ14 mới (kế hoạch trước 15/12, PC03, Công an chủ trì khi phối hợp) |
| `references/06-cua-hang-khi-gas-lpg.md` | Khi xử lý cửa hàng khí gas; phân loại theo NĐ 105 (ngưỡng 500 kg duy nhất); TCVN 6223:2017 |
| `references/07-cua-hang-kho-xang-dau.md` | Khi xử lý cửa hàng/kho xăng dầu; QCVN 01:2020/BCT; thuộc PL II nhóm 1 không phụ thuộc quy mô |
| `references/08-vlncn-tien-chat.md` | Khi xử lý VLNCN, tiền chất thuốc nổ; QCVN 01:2019/BCT; PL II STT 26 không phụ thuộc quy mô |
| `references/09-hoa-chat-cong-nghiep.md` | Khi xử lý nhà máy hóa chất, kho hóa chất; QCVN 05A:2020/BCT; phối hợp Cục Hóa chất |
| `references/10-dien-luc-thuy-dien.md` | Khi xử lý nhà máy điện, thủy điện, trạm biến áp 110-500 kV; PL II STT 24, 25 |
| `references/11-cong-nghiep-kho-tang.md` | Khi xử lý cơ sở SX công nghiệp hạng A, B, C, D, E (STT 27-29 PL II) và kho công nghiệp (STT 30-32) |
| `references/12-cho-tttm-cum-cn.md` | Khi xử lý chợ, TTTM, siêu thị (STT 13 PL II) và hạ tầng CCN (STT 47 PL II) |
| `references/13-phan-ranh-gioi-cqcm.md` | Khi cần xác định ai làm gì: SCT vs SXD vs CAT vs BQL KKT vs UBND xã |
| `references/14-lo-trinh-dieu-43.md` | Khi xử lý cơ sở không bảo đảm PCCC trước 01/7/2025; lộ trình các mốc 01/01/2026, 01/7/2026, 01/7/2028 |
| `references/15-giai-phap-ky-thuat-qd1074-bxd.md` | Khi xử lý cơ sở, công trình hiện hữu không bảo đảm PCCC theo QĐ 1074/QĐ-BXD 29/6/2026: 3 điều kiện phạm vi; 3 nhóm giải pháp; tóm tắt 6 Phụ lục A-F (bậc chịu lửa, thoát nạn, cháy lan, tiếp cận chữa cháy, chống khói, phương tiện PCCC); loại trừ hạng A, B; triển khai tại Lào Cai theo CV 7432/UBND-XD 21/7/2026 |
| `references/16-nd347-2026-sua-doi-nd105-nghiem-thu-kiem-tra.md` | **Đọc đầu tiên khi việc dính đến nghiệm thu, kiểm tra PCCC, Phụ lục III:** NĐ 347/2026 (hiệu lực 15/9/2026) + NQ 66.18/2026 + CV 6501/CAT-PCCC 23/9/2026 — bảng điều khoản bị bãi bỏ/sửa, CĐT tự nghiệm thu, trình tự kiểm tra mới, Phụ lục III mới, xử phạt k3 k4 Đ18 NĐ 106, chuyển tiếp Đ40, việc Sở cần làm |
| `references/17-cap-nhat-tu-van-ban-den-di-01-12-2026.md` | **(MỚI 01/12/2026)** Luật sửa đổi Luật PCCC&CNCH (cùng Luật vũ khí, VLN, CCHT) thông qua 20/11/2026, **hiệu lực 01/3/2027** theo dự thảo Kế hoạch triển khai (CV 12191/UBND-NC) — chưa có toàn văn; căn cứ hiện hành giữ đến 28/02/2027; Bộ Công an sửa NĐ 105, 106/2025, TT 36–38/2025/TT-BCA trước 01/3/2027; UBND tỉnh rà soát VBQPPL gửi Bộ Công an trước 15/12/2026 |
| `mau-van-ban/01-cv-trien-khai-nd347-chu-dau-tu.md` | Nội dung công văn Sở hướng dẫn chủ đầu tư, cơ sở ngành Công Thương thực hiện NĐ 347/2026 + CV 6501/CAT-PCCC (đã QA trên mẫu thật vbhc-vn, 24/9/2026) — dựng .docx bằng `vbhc-vn` |

## IV. NĂM NHIỆM VỤ CỦA SỞ CÔNG THƯƠNG THEO ĐIỀU 41 KHOẢN 7 NĐ 105/2025

Nguyên văn Điều 41 khoản 7 NĐ 105/2025/NĐ-CP, Bộ Công Thương (và Sở Công Thương các tỉnh là cơ quan triển khai) có 05 nhiệm vụ:

1. **(điểm a)** Chủ trì, phối hợp với Bộ Công an quy định giải pháp kỹ thuật nâng cao an toàn PCCC cho các cơ sở, công trình không bảo đảm yêu cầu PCCC và không có khả năng khắc phục theo TCVN/QCVN tại thời điểm đưa vào hoạt động đến trước ngày Luật có hiệu lực thi hành thuộc thẩm quyền quản lý.

2. **(điểm b, sửa bởi khoản 2 Điều 27 NĐ 347/2026)** Hướng dẫn, chỉ đạo, tổ chức thực hiện thẩm định thiết kế về PCCC thuộc lĩnh vực quản lý quy định tại Điều 17 của Luật. *(Vế "kiểm tra công tác nghiệm thu… Điều 18" đã bỏ từ 15/9/2026.)*

3. **(điểm c)** Chỉ đạo, hướng dẫn các đơn vị bán lẻ điện tư vấn việc lắp đặt, sử dụng hệ thống, thiết bị điện để bảo đảm an toàn PCCC khi đấu nối điện sinh hoạt.

4. **(điểm d)** Chỉ đạo thực hiện tuyên truyền, hướng dẫn, kiểm tra về bảo đảm an toàn sử dụng điện trong sinh hoạt, sản xuất và các nhiệm vụ khác về an toàn sử dụng điện theo pháp luật điện lực.

5. **(điểm đ, sửa bởi khoản 2 Điều 27 NĐ 347/2026)** Kiểm tra cơ quan chuyên môn trực thuộc trong việc tổ chức thẩm định thiết kế về PCCC cùng với việc kiểm tra tổ chức thẩm định Báo cáo nghiên cứu khả thi dự án, công trình xây dựng thuộc chuyên ngành theo quy định của pháp luật về xây dựng.

Trong đó, các nhiệm vụ điểm **b** và **đ** (nay chỉ còn phần thẩm định thiết kế) là nhiệm vụ cốt lõi của cơ quan chuyên môn về xây dựng (CQCM) tại địa phương - tức Sở Công Thương các tỉnh sau khi được UBND tỉnh phân cấp.

## V. PHÂN LOẠI CƠ SỞ PHỤ LỤC I, II, III NĐ 105/2025 — NGUYÊN TẮC CỐT LÕI

**Phụ lục I** - Danh mục cơ sở thuộc diện quản lý PCCC (34 mục - rộng nhất). Đối với ngành Công Thương:
- Điểm 13: Cơ sở kinh doanh khí đốt; cửa hàng xăng dầu (KHÔNG có ngưỡng - mọi quy mô đều thuộc PL I).
- Điểm 18: Nhà máy lọc dầu, hóa dầu, chế biến khí, sản xuất nhiên liệu sinh học; kho dầu mỏ; kho khí hóa lỏng; trạm chiết nạp khí hóa lỏng; trạm phân phối khí đốt.
- Điểm 19: Nhà máy điện; trạm biến áp ≥ 110 kV.
- Điểm 20: Cơ sở sản xuất VLNCN, tiền chất thuốc nổ; kho cố định chứa VLNCN.
- Điểm 21: Cơ sở sản xuất công nghiệp hạng nguy hiểm cháy nổ A, B, C, D, E (theo khối tích/diện tích).
- Điểm 22: Kho dự trữ quốc gia; kho hàng hóa hạng nguy hiểm cháy A, B, C, D, E.
- Điểm 34: Hạ tầng kỹ thuật KCN, CCN.

**Phụ lục II** - Danh mục cơ sở có nguy hiểm về cháy, nổ (47 STT trong bảng - cường độ kiểm tra cao). Các STT thuộc ngành Công Thương:
- STT 13: Chợ, TTTM, siêu thị (Nhóm 1: DT sàn ≥ 2.000 m²; Nhóm 2: DT 300 m² đến dưới 2.000 m²).
- **STT 17: Cơ sở kinh doanh khí đốt (Nhóm 1: tồn chứa TRÊN 500 kg; Nhóm 2: không có)**. ĐÂY LÀ NGƯỠNG DUY NHẤT.
- **STT 18: Cửa hàng xăng dầu (Nhóm 1: KHÔNG PHỤ THUỘC QUY MÔ; Nhóm 2: không có)**. Mọi cửa hàng xăng dầu đều thuộc PL II nhóm 1.
- **STT 23: Nhà máy lọc dầu, hóa dầu, chế biến khí, sản xuất nhiên liệu sinh học; kho dầu mỏ, kho khí hóa lỏng; trạm chiết nạp; trạm phân phối khí đốt (Nhóm 1: không phụ thuộc quy mô)**.
- **STT 24: Nhà máy điện (Nhóm 1: không phụ thuộc quy mô)**.
- **STT 25: Trạm biến áp ≥ 110 kV (Nhóm 1: 500 kV; Nhóm 2: 110 và 220 kV)**.
- **STT 26: Cơ sở sản xuất VLNCN, tiền chất thuốc nổ; vũ khí, công cụ hỗ trợ; kho cố định (Nhóm 1: không phụ thuộc quy mô)**.
- STT 27-29: Cơ sở sản xuất công nghiệp hạng A, B (STT 27), C (STT 28), D, E (STT 29) - phân nhóm theo khối tích/diện tích.
- STT 30, 32: Kho chứa hàng hóa hạng nguy hiểm cháy A, B, C (STT 30) và D, E (STT 32).
- STT 47: Hạ tầng KCN, CCN (Nhóm 1: ≥ 75 ha; Nhóm 2: dưới 75 ha).

**Phụ lục III** - Danh mục công trình thuộc diện thẩm định thiết kế PCCC do cơ quan quản lý chuyên ngành thẩm định (16 mục; **thay thế bởi Phụ lục III kèm NĐ 347/2026 từ 15/9/2026**; tổng DT sàn tính theo nhà lớn nhất của dự án). Các mục thuộc ngành Công Thương:
- Mục 9 điểm a: Nhà máy lọc dầu, hóa dầu, chế biến khí, sản xuất nhiên liệu sinh học; kho dầu mỏ; kho khí hóa lỏng; trạm chiết khí hóa lỏng; trạm phân phối khí; cửa hàng xăng dầu, trạm cấp xăng dầu nội bộ có từ 01 cột bơm trở lên.
- Mục 9 điểm b: Nhà máy điện; trạm biến áp ≥ 110 kV.
- Mục 9 điểm c: Nhà máy sản xuất VLNCN, tiền chất thuốc nổ; vũ khí, công cụ hỗ trợ; kho cố định.
- Mục 9 điểm d: Công trình sản xuất công nghiệp khác có nhà phục vụ SX thuộc hạng nguy hiểm cháy nổ A, B (khối tích ≥ 7.000 m³ hoặc DT sàn ≥ 1.000 m²); hạng C (khối tích ≥ 15.000 m³ hoặc DT sàn ≥ 2.000 m²); hạng D, E (khối tích ≥ 30.000 m³ hoặc DT sàn ≥ 10.000 m²).
- Mục 10: Nhà kho chứa hàng hóa hạng nguy hiểm cháy A, B, C (khối tích ≥ 15.000 m³ hoặc DT sàn ≥ 2.000 m²).
- Mục 11: Hạ tầng kỹ thuật KCN, CCN.

## VI. BA NHIỆM VỤ TRỌNG TÂM CỦA SỞ CÔNG THƯƠNG VỚI TƯ CÁCH CQCM VỀ XÂY DỰNG

### Nhiệm vụ 1: Thẩm định thiết kế PCCC (Điều 6 NĐ 105)

Điều kiện áp dụng (kép):
1. Công trình thuộc đối tượng phải thẩm định **Báo cáo nghiên cứu khả thi** tại CQCM về xây dựng (khoản 1 Điều 6 sửa bởi NĐ 347/2026; trước đó là Điều 74 NĐ 217/2026, nay bãi bỏ).
2. Công trình thuộc Phụ lục III NĐ 105.

Sở Công Thương thẩm định 05 nội dung (khoản 2 Điều 6):
- a) Khoảng cách PCCC giữa các công trình trong cùng lô đất, đến công trình tiếp giáp, đến ranh giới khu đất.
- b) Đường, bãi đỗ, vị trí, lối vào để tiếp cận và tổ chức các hoạt động chữa cháy, CNCH.
- c) Lối thoát nạn, đường thoát nạn, thang bộ thoát nạn, thang máy chữa cháy, lối ra khẩn cấp, lối ra mái, gian lánh nạn.
- d) Bậc chịu lửa; giải pháp phân chia khoang cháy; bố trí mặt bằng, công năng, hạng nguy hiểm cháy nổ; cấu kiện, hệ thống kỹ thuật để hạn chế, ngăn chặn cháy lan.
- đ) Giải pháp chống khói gồm: thoát khói cho nhà, gian phòng; cung cấp không khí bảo vệ chống khói cho giếng thang máy, buồng thang bộ, khoang đệm.

Việc thẩm định và thời gian trả kết quả được tích hợp, lồng ghép với thẩm định Báo cáo NCKT theo pháp luật về xây dựng. Thiết kế triển khai sau khi dự án được phê duyệt, BCKTKT: không còn thẩm định PCCC tại CQCM; phần điểm e, g do Công an thẩm định (điểm a khoản 4 Điều 9, Mẫu PC11 mới).

Cơ quan Công an thẩm định 02 nội dung (Điều 9): hệ thống báo cháy, chữa cháy, phương tiện chữa cháy cơ giới, chiếu sáng sự cố, loa thông báo thoát nạn, phương tiện phá dỡ thô sơ, mặt nạ lọc độc, hệ thống điện phục vụ PCCC.

### Nhiệm vụ 2: Nghiệm thu PCCC — từ 15/9/2026 không còn là nhiệm vụ kiểm tra của Sở

NĐ 347/2026 **bãi bỏ khoản 5 Điều 6** (CQCM kiểm tra nghiệm thu PCCC) và **Điều 10** (Công an kiểm tra nghiệm thu, Mẫu PC15-PC17). Chủ đầu tư **tự tổ chức nghiệm thu PCCC, chịu trách nhiệm trước pháp luật**, khai báo CSDL PCCC và truyền tin báo cháy trước khi đưa vào hoạt động (điểm đ khoản 1 Điều 12 mới).

Sở Công Thương:
1. Vẫn làm **KTCTNT theo pháp luật xây dựng** (NĐ 207/2026) với công trình thuộc diện — **không đòi văn bản chấp thuận nghiệm thu PCCC của Công an**, không kết luận riêng về nghiệm thu PCCC.
2. Hướng dẫn CĐT theo CV 6501/CAT-PCCC: tự nghiệm thu; chỉ đưa vào hoạt động khi đủ điều kiện; khai báo CSDL; **thông báo thời gian đưa vào hoạt động về Công an tỉnh (Phòng Cảnh sát PCCC và CNCH)**.
3. Hồ sơ kiểm tra nghiệm thu PCCC nhận trước 15/9/2026 chưa giải quyết: dừng, hoàn trả nếu DN yêu cầu (khoản 2 Điều 40 NĐ 347).

Chi tiết: `references/04-kiem-tra-nghiem-thu.md`, `references/16-...`. Quy trình 6 bước (CV 656/SCT-CN, CV 787/SCT-CN, TB 1732/TB-SCT) là thực tiễn lịch sử trước 15/9/2026.

### Nhiệm vụ 3: Kiểm tra định kỳ PCCC cơ sở Phụ lục II (Điều 13 NĐ 105)

Phân công kiểm tra theo điểm b khoản 2 Điều 13 (sửa bởi NĐ 347/2026, nội dung giữ nguyên):
- UBND tỉnh phân công, phân cấp CQCM về xây dựng tổ chức kiểm tra định kỳ — tại Lào Cai đã giao tại Điều 17 khoản 1 QĐ 11/2026/QĐ-UBND.
- Tần suất: **01 năm một lần** đối với cơ sở thuộc Nhóm 1 Phụ lục II; **02 năm một lần** đối với cơ sở thuộc Nhóm 2.
- Kiểm tra đột xuất khi có dấu hiệu vi phạm, đơn khiếu nại, tố cáo, hoặc khi có yêu cầu phối hợp bảo đảm an ninh, trật tự.
- **Trình tự (khoản 3 Điều 14 mới):** kế hoạch năm sau xong **trước 15/12**; thông báo đối tượng **trước 03 ngày làm việc**; biên bản **Mẫu PC03**. Kiểm tra chung với Công an cơ sở PL II → **Công an chủ trì** (khoản 8 Điều 14).

Nội dung kiểm tra của CQCM về xây dựng tập trung vào điểm g và điểm h khoản 1 Điều 13:
- **(g)** Duy trì khoảng cách PCCC, đường, bãi đỗ, khoảng trống phục vụ chữa cháy, CNCH.
- **(h)** Duy trì giải pháp thoát nạn, ngăn cháy, chống cháy lan, chống khói.

Đây chính là việc kiểm tra duy trì 05 nội dung đã thẩm định trước đó (điểm a-đ khoản 2 Điều 6).

Cơ quan Công an kiểm tra các nội dung khác (điểm a, c, d, đ khoản 1 Điều 13) - tần suất 01 năm/lần với Nhóm 1 PL II, **02 năm/lần với Nhóm 2 PL II** (bổ sung bởi NĐ 347/2026).

UBND cấp xã kiểm tra cơ sở Phụ lục I (trừ cơ sở thuộc Phụ lục II) - tần suất 03 năm/lần.

## VII. MA TRẬN PHÂN ĐỊNH THẨM QUYỀN CƠ QUAN

Nghiệm thu PCCC (mọi loại cơ sở): **chủ đầu tư tự nghiệm thu** từ 15/9/2026 — không cơ quan nào kiểm tra nghiệm thu PCCC.

| Loại cơ sở | Thẩm định thiết kế (5 nội dung điểm a-đ) | Thẩm định thiết kế (2 nội dung điểm e, g) | Kiểm tra định kỳ |
|---|---|---|---|
| Cửa hàng xăng dầu (PL II STT 18) | Sở Công Thương | Công an tỉnh (PC07) | Sở CT (điểm g, h) + CAT (điểm e khác) |
| Cửa hàng khí gas trên 500 kg (PL II STT 17 Nhóm 1) | Sở Công Thương | Công an tỉnh (PC07) | Sở CT + CAT |
| Cửa hàng khí gas đến 500 kg (chỉ thuộc PL I) | Không bắt buộc thẩm định | Không bắt buộc | UBND cấp xã (03 năm/lần) |
| Kho LPG, trạm chiết nạp (PL II STT 23, PL III mục 9a) | Sở Công Thương (nếu thuộc đối tượng thẩm định BCNCKT/BCKTKT tại CQCM về xây dựng) | Công an tỉnh | Sở CT + CAT |
| Nhà máy điện, thủy điện (PL II STT 24, PL III mục 9b) | Sở Công Thương | Công an tỉnh | Sở CT + CAT |
| Trạm biến áp 110-500 kV (PL II STT 25, PL III mục 9b) | Sở Công Thương | Công an tỉnh | Sở CT + CAT |
| Kho VLNCN cố định (PL II STT 26, PL III mục 9c) | Sở Công Thương | Công an tỉnh | Sở CT + CAT |
| Nhà máy hóa chất, cơ sở SX hạng A, B (PL II STT 27, PL III mục 9d) | Sở Công Thương | Công an tỉnh | Sở CT + CAT |
| Chợ, TTTM, siêu thị (PL II STT 13, PL III mục 6) | **Sở Xây dựng** (công trình thương mại - không phải Sở CT) | Công an tỉnh | Sở XD + CAT |
| Hạ tầng kỹ thuật CCN (PL II STT 47, PL III mục 11) | Sở Công Thương (phối hợp Sở XD) | Công an tỉnh | Sở CT + CAT |
| Hạ tầng kỹ thuật KCN (PL II STT 47, PL III mục 11) | Ban Quản lý KKT (không phải Sở CT) | Công an tỉnh | BQL KKT + CAT |
| Cơ sở thuộc PL I (không thuộc PL II) | Không bắt buộc thẩm định tại CQCM | Không bắt buộc | UBND cấp xã |
| Công trình dân dụng, công cộng (BIDV, Viettel, bưu điện, công trình công nghiệp nhẹ chế biến chè, giấy đế...) | **Sở Xây dựng** | Công an tỉnh | Sở XD + CAT |

Tham chiếu: phân định ranh giới tại Công văn 314/SCT-CN ngày 20/01/2026 của Sở Công Thương Lào Cai gửi Sở Xây dựng, Công an tỉnh.

## VIII. NGUYÊN TẮC BẤT BIẾN

1. **Không bịa số văn bản pháp luật, không bịa ngưỡng, không bịa STT trong các Phụ lục.** Khi không chắc, đối chiếu trực tiếp với `references/02-phu-luc-i-ii-iii-nd105.md`.

2. **Phân biệt rạch ròi giữa NĐ 136/2020 (cũ, áp dụng đến 30/6/2025) và NĐ 105/2025 (hiện hành, từ 01/7/2025).** Hai nghị định có cấu trúc Phụ lục và ngưỡng phân loại HOÀN TOÀN KHÁC NHAU:
   - NĐ 136: 5 Phụ lục (I, II, III, IV, V); cửa hàng khí gas có 4 ngưỡng 70-150-200 kg.
   - NĐ 105: 3 Phụ lục chính (I, II, III) + Phụ lục VII (bảo hiểm); cửa hàng khí gas chỉ có 1 ngưỡng 500 kg.

3. **Phân định rạch ròi giữa 05 nội dung CQCM về xây dựng thẩm định (a, b, c, d, đ khoản 2 Điều 6) và 02 nội dung Công an thẩm định (điểm e, g khoản 1 Điều 16 Luật).** Không nhầm lẫn.

4. **Điều kiện kép để CQCM về xây dựng thẩm định:** PHẢI thuộc Phụ lục III VÀ phải thuộc đối tượng thẩm định BCNCKT/thiết kế triển khai sau thiết kế cơ sở tại CQCM về xây dựng. Thiếu một trong hai điều kiện thì không phải Sở Công Thương thẩm định.

5. **Phân biệt CCN (Sở Công Thương) và KCN (Ban Quản lý Khu kinh tế).** Hạ tầng KCN thuộc thẩm quyền Ban Quản lý KKT, không phải Sở Công Thương.

6. **Phân biệt cơ sở sản xuất công nghiệp (Sở Công Thương) với công trình thương mại/dân dụng (Sở Xây dựng).** Chợ, TTTM, siêu thị, ngân hàng, bưu điện, viễn thông, công trình công nghiệp nhẹ (chè, giấy) thuộc Sở Xây dựng theo Phụ lục VIII NĐ 175/2024/NĐ-CP, dù Sở Công Thương có quản lý nhà nước về thương mại.

7. **Cảnh giác về điều khoản chuyển tiếp:** cơ sở đã được Cảnh sát PCCC thẩm duyệt theo NĐ 136 trước 01/7/2025 vẫn tiếp tục có hiệu lực, chỉ thẩm định lại khi cải tạo/thay đổi công năng.

8. **Lộ trình Điều 43 NĐ 105 đối với cơ sở không bảo đảm PCCC trước 01/7/2025:**
   - Đến 01/01/2026: UBND tỉnh hoàn thành phân loại, công bố danh sách (đến 7/2026 Lào Cai vẫn chưa công bố - cần báo cáo lãnh đạo).
   - Đến 01/7/2026: Các bộ quản lý xây dựng chuyên ngành ban hành giải pháp kỹ thuật. **CẢ HAI BỘ ĐÃ HOÀN THÀNH: Bộ Xây dựng — QĐ 1074/QĐ-BXD ngày 29/6/2026** (xem `references/15`); **Bộ Công Thương — QĐ 1609/QĐ-BCT ngày 01/7/2026** (Thứ trưởng Trương Thanh Hoài ký, hiệu lực 01/7/2026, Công báo 406 ngày 17/7/2026) cho công trình thuộc thẩm quyền BCT (xăng dầu, gas, VLNCN, hóa chất, điện...). Toàn văn QĐ 1609 chưa được chưng cất vào skill — khi xử lý vụ việc cụ thể phải đọc bản gốc, KHÔNG suy diễn nội dung từ QĐ 1074.
   - Đến 01/7/2028: Cơ sở phải hoàn thành nâng cấp hoặc dừng hoạt động. Tại Lào Cai, CV 7432/UBND-XD ngày 21/7/2026 giao Sở Xây dựng chủ trì triển khai QĐ 1074; SCT rà soát, hướng dẫn theo phạm vi quản lý.
   - LƯU Ý PHẠM VI: QĐ 1074 CHỈ áp dụng cho công trình thuộc thẩm quyền quản lý của Bộ Xây dựng, đồng thời phải thuộc danh sách UBND tỉnh công bố và thuộc Phụ lục I NĐ 105 (3 điều kiện đồng thời); nhiều giải pháp trong đó LOẠI TRỪ nhà/khoang cháy hạng nguy hiểm cháy nổ A, B.

9. **Bảo hiểm cháy nổ bắt buộc (Phụ lục VII NĐ 105):** đối với cơ sở kinh doanh khí đốt, ngưỡng bảo hiểm là **trên 500 kg** - trùng với ngưỡng PL II STT 17 Nhóm 1. Cơ sở dưới ngưỡng này không bắt buộc mua bảo hiểm.

10. **Thiết bị truyền tin báo cháy (Điều 25 NĐ 105):** Cơ sở Phụ lục I, II phải lắp đặt và kết nối với CSDL của Bộ Công an theo lộ trình tại CV 3409/UBND-NC ngày 04/5/2026 của UBND tỉnh Lào Cai.

11. **Soạn thảo văn bản hành chính:** Skill này KHÔNG tạo file .docx. Sau khi xác minh chuyên môn xong, chuyển sang skill `vbhc-vn` để tạo văn bản theo mẫu chuẩn của Sở Công Thương.

12. **Nghiệm thu PCCC từ 15/9/2026 (NĐ 347/2026):** KHÔNG yêu cầu DN nộp văn bản chấp thuận kết quả nghiệm thu PCCC của Công an (Mẫu PC17 đã bãi bỏ), không đặt thêm điều kiện PCCC ngoài quy định; Sở không ra văn bản "chấp thuận nghiệm thu PCCC". Viện dẫn: "NĐ 105/2025/NĐ-CP được sửa đổi, bổ sung bởi NĐ 347/2026/NĐ-CP". Văn bản chấp thuận đã cấp trước 15/9/2026 vẫn có giá trị.

13. **Khi nội dung trong skill khác với ngữ cảnh chat mới hơn:** Ưu tiên thông tin từ ngữ cảnh chat (vì văn bản pháp luật có thể được sửa đổi, bổ sung sau khi skill được tạo).

## IX. BỐI CẢNH LÀO CAI VÀ HẠN CHẾ HIỆN TẠI

1. **Tỉnh Lào Cai sau hợp nhất với Yên Bái (NQ 202/2025/QH15, 01/7/2025):** 13.256,92 km², 1,78 triệu dân, trung tâm tại TP Yên Bái cũ, 99 xã/phường, KHÔNG có cấp huyện. Cửa hàng xăng dầu, khí gas, nhà máy điện, thủy điện trên địa bàn cả 02 tỉnh cũ đều thuộc thẩm quyền Sở Công Thương Lào Cai mới.

2. **Kiểm tra định kỳ PCCC — ĐÃ đủ căn cứ (sửa 24/9/2026):** việc phân công đã có tại **Điều 17 khoản 1 Quyết định 11/2026/QĐ-UBND ngày 29/01/2026** của UBND tỉnh Lào Cai: cơ quan chuyên môn về xây dựng cấp tỉnh kiểm tra các công trình chuyên ngành, *"đồng thời có trách nhiệm tổ chức kiểm tra công tác phòng cháy chữa cháy hàng năm theo quy định tại điểm b, khoản 2 Điều 13 Nghị định số 105/2025/NĐ-CP"* (Sở Công Thương là CQCM về xây dựng đối với công trình công nghiệp). Trình tự: khoản 3, khoản 8 Điều 14 NĐ 105 sửa bởi NĐ 347/2026 (kế hoạch năm sau ký trước 15/12; báo trước 03 ngày làm việc; biên bản PC03; kiểm tra chung thì Công an chủ trì). *Lịch sử: bản plugin trước 24/9/2026 ghi "UBND tỉnh chưa phân cấp, quá hạn 8 tháng" — nhận định đó sai từ ngày QĐ 11/2026 có hiệu lực.* Việc Sở phải làm: lập danh sách cơ sở PL II ngành Công Thương và kế hoạch kiểm tra năm 2027 trước 15/12/2026.

3. **Thực tiễn áp dụng tại Sở (đến 22/12/2025 theo BC 3241/BC-SCT):** Đã thẩm định 03 dự án (01 thiết kế xây dựng, 02 BCNCKT); kiểm tra nghiệm thu 02 dự án; phối hợp kiểm tra liên ngành 02 kho VLNCN + 01 NMTĐ; kiểm tra điều kiện kinh doanh khí + PCCC tại 10 doanh nghiệp khoáng sản và VLNCN.

4. **8 lĩnh vực Sở Công Thương Lào Cai phụ trách (theo QĐ 3628/QĐ-UBND):**
   - Lĩnh vực 1: Điện lực, năng lượng (Phòng QLNL).
   - Lĩnh vực 2: Xăng dầu, khí dầu mỏ hóa lỏng (Phòng QLNL hoặc QLTM tùy phân công nội bộ).
   - Lĩnh vực 3: Vật liệu nổ công nghiệp, tiền chất thuốc nổ (Phòng QLCN).
   - Lĩnh vực 4: Hóa chất công nghiệp (Phòng QLCN).
   - Lĩnh vực 5: Khai thác, chế biến khoáng sản (Phòng QLCN).
   - Lĩnh vực 6: Công nghiệp chế biến, chế tạo (Phòng QLCN).
   - Lĩnh vực 7: Thương mại - chợ, TTTM, siêu thị (Phòng QLTM) - ranh giới với Sở Xây dựng.
   - Lĩnh vực 8: Cụm công nghiệp (Phòng QLCN).
