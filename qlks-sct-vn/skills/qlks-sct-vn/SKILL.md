---
name: qlks-sct-vn
description: "KHOÁNG SẢN - QLNN của Sở Công Thương Lào Cai theo Luật ĐC&KS 54/2024, 147/2025. TỪ 15/9/2026 Sở tiếp nhận toàn bộ chức năng địa chất, khoáng sản từ Sở NN&MT, Sở XD theo NQ 66.25/2026/NQ-CP (cấp phép, tiền cấp quyền, đấu giá, đóng cửa mỏ, kiểm soát sản lượng, dữ liệu, xử phạt). Kích hoạt: NQ 66.25, chuyển giao chức năng khoáng sản, hội đồng thẩm định đề án thăm dò, QĐ 777/QĐ-UBND, thu hồi khoáng sản, nạo vét lòng hồ thủy điện, đất đá thải mỏ, quặng đuôi, tận thu, đóng cửa mỏ, trạm cân. 13 nghiệp vụ: phân vai theo thời kỳ; kế hoạch quản lý rủi ro; GCN an toàn hầm lò; chế biến, nguồn gốc, đối chiếu VLNCN - sản lượng; kiểm tra thiết kế mỏ, đình chỉ; báo cáo Chỉ thị 17/CT-UBND 09/10/2026 (ref 25), 11, 26-CT/TU; rà chồng lấn dự án, CCN; thống kê sản lượng; thu hồi khoáng sản; ủy viên Hội đồng thăm dò; ranh giới mỏ giáp ranh; tiếp nhận chức năng NQ 66.25. Viện dẫn NQ 10-NQ/TW, NQ 88/NQ-CP, QĐ 334/QĐ-TTg: ref 24. Từ khóa: NĐ 193/2025 + 21/2026, NĐ 150/2025, TT 24+43/2025, TT 36/2025, apatit, đất hiếm, Điều 108."
---

# qlks-sct-vn — Quản lý nhà nước về khoáng sản (Sở Công Thương tỉnh Lào Cai)

> **Tra văn bản gốc (Bạn chốt 09/10/2026, áp dụng mọi plugin):** đọc `van-ban-goc/00-DANH-MUC-CHUNG.md` và chạy `python3 scripts/tim_van_ban.py "<số hiệu hoặc cụm từ>"` TRƯỚC khi kết luận văn bản nào chưa có trong kho. Văn bản đã có trong danh mục thì phải mở toàn văn `.txt` cùng tên đặt cạnh bản gốc để trích; cấm trả lời "không có tài liệu", "chưa có trong gói", "không mở được toàn văn", "tra mạng khi cần nguyên văn". Khi Bạn gửi văn bản quy phạm pháp luật trong phiên: (a) đọc số, ngày, cơ quan, người ký bằng script (GATE), không đọc bằng mắt; (b) đặt tên `YYYY.MM.DD-SỐ.KÝ.HIỆU-Tên-trích-yếu-ngắn`, giữ nguyên định dạng gốc; (c) lưu vào `van-ban-goc/` của plugin chủ theo lĩnh vực, không nhân bản sang plugin khác; (d) sinh `.txt` bằng `scripts/trich_chu_van_ban_goc.py`; (e) chạy `scripts/build_so_cai_van_ban_goc.py` ở gốc kho để cập nhật danh mục; (f) cập nhật reference tóm tắt + CHANGELOG; (g) push, mở PR. Phiên không có quyền ghi kho thì nói ngay ở câu đầu và hướng dẫn Bạn dùng Hộp thư nạp kho `_inbox/` trên GitHub (`_inbox/README.md`, 6 bước), không được chỉ tóm tắt rồi bỏ qua tệp.

> **Lấy toàn văn văn bản quy phạm pháp luật từ thuvienphapluat.vn — TỰ ĐỘNG, không chờ Bạn nhắc (Bạn chốt 27/11/2026; quy trình đã chạy được 26/11/2026; áp dụng mọi plugin):** cần toàn văn một luật, nghị định, thông tư, quyết định… mà MCP `sct-tra-cuu` (`tra_phap_luat`, `tra_van_ban`, `tra_reference`) và `scripts/tim_van_ban.py` đều không có (thường là văn bản ngoài lĩnh vực công thương, vd Nghị định 335/2025/NĐ-CP về đánh giá công chức) thì tự lấy qua trình duyệt trên máy Bạn, không hỏi lại: (1) WebSearch chỉ dùng để tìm đường dẫn trang văn bản trên thuvienphapluat.vn (bản tóm tắt của báo không thay được toàn văn); WebFetch bị chặn ở thuvienphapluat.vn, luatnguyen, congbao.chinhphu.vn — không thử lại, không vòng qua bằng curl; (2) nạp công cụ Claude in Chrome trong MỘT lần ToolSearch (`list_connected_browsers`, `select_browser`, `tabs_context_mcp`, `tabs_create_mcp`, `navigate`, `get_page_text`, `javascript_tool`, `computer`, `tabs_close_mcp`); máy có 2 Chrome kết nối thì `select_browser` trước, Bạn không chỉ định thì chọn Browser 1; Chrome không kết nối thì làm y các bước bằng trình duyệt tích hợp của ứng dụng Claude; (3) mở tab mới (`tabs_context_mcp` createIfEmpty) → `navigate` tới trang văn bản → `get_page_text`; (4) `get_page_text` cắt ở 50.000 ký tự nên thường mất Phụ lục, mẫu biểu ở cuối — đây là giới hạn công cụ, KHÔNG phải trang chặn, không vội kết luận phải đăng nhập; lấy phần còn thiếu bằng `javascript_tool`: đọc `document.body.innerText`, cắt từ mốc (vd `lastIndexOf('PHỤ LỤC II')`), chuẩn hóa bớt xuống dòng và chuỗi dấu chấm, gán vào biến `window.__vb` rồi trả từng khúc khoảng 1.000–1.600 ký tự, ghép đủ đến hết văn bản; (5) trang đòi đăng nhập: tài khoản cơ quan đã lưu sẵn trong Chrome, chỉ bấm nút Đăng nhập, KHÔNG BAO GIỜ gõ mật khẩu; tài khoản dùng chung tối đa 5 người — hiện cảnh báo "có 1 người khác bị Đăng xuất" thì bấm Đồng ý luôn, không hỏi Bạn (quy tắc cơ quan: nhiều người đăng nhập thì ưu tiên người đăng nhập sau, người đang làm; người đăng nhập trước thường lấy văn bản xong để treo — Bạn chốt 27/11/2026); (6) lấy xong đóng tab (`tabs_close_mcp`); (7) đối chiếu số, ngày, cơ quan ban hành, trích yếu trên trang với văn bản cần tìm (số trùng khác năm là văn bản khác: 303/2025 ≠ 303/2026); (8) lưu vào kho để lần sau không phải lấy lại: tệp `.txt` toàn văn đặt tên `YYYY.MM.DD-SỐ.KÝ.HIỆU-Tên-trích-yếu-ngắn.txt`, dòng đầu ghi "Nguồn: thuvienphapluat.vn, lấy ngày dd/mm/yyyy", vào `van-ban-goc/` của plugin chủ theo lĩnh vực (ngoài mọi lĩnh vực → `vbhc-vn`), chạy `scripts/build_so_cai_van_ban_goc.py`, push, mở PR và merge; phiên không có quyền ghi kho thì vẫn giao tệp và hướng dẫn Bạn nạp qua Hộp thư `_inbox/`; (8b) VĂN BẢN DÀI (Bạn chốt 27/11/2026, đã chạy được): `javascript_tool` chỉ trả khoảng 1.100 ký tự mỗi lần, `get_page_text` 50.000 ký tự, máy ảo đám mây bị thuvienphapluat, luatvietnam chặn, nút "Tải về" không ra tệp đọc được — nên chuyển qua Google Docs: (i) trong trang thuvienphapluat dùng `javascript_tool` `fetch` (credentials include) các trang văn bản cần lấy, lấy chữ phần tử `.content1` (đổi `br`, `p`, `tr` thành xuống dòng), nối nhiều văn bản vào một chuỗi có dòng phân cách `=====VANBAN <số hiệu> =====`, đặt vào một `textarea`, chọn hết rồi `computer` phím ctrl+c; (ii) tạo Google Docs bằng `mcp__Google_Drive__create_file` (mimeType document) trong thư mục Drive "Văn bản QPPL tải từ thuvienphapluat" (id 1fgC7yr2I49TH7Te6Mu8KL--V-p7R8fwJ), mở tài liệu trong Chrome, bấm vào thân rồi ctrl+shift+v; (iii) chờ khoảng 10 giây, `mcp__Google_Drive__download_file_content` exportMimeType text/plain — tệp tự lưu vào máy ảo, tách theo dòng phân cách; tài liệu giữ lại trong thư mục Drive cho Bạn; (9) Bạn cần file thì dựng Word: Times New Roman 13, lề trên, dưới 2 cm, trái 3 cm, phải 2 cm; Chương, Mục, tiêu đề in đậm căn giữa; "Điều n." in đậm; soi bản PDF kiểm tra trang trắng rồi mới giao. Chỉ khi cả Chrome lẫn trình duyệt tích hợp không kết nối được, hoặc trang không có văn bản, mới báo Bạn tải bổ sung.

> **GATE cấp GIẤY PHÉP, GIẤY CHỨNG NHẬN — ĐÚNG THÔNG TIN, ĐÚNG MẪU (Bạn chốt 13/11/2026, áp dụng mọi plugin có việc cấp phép):** (1) **Dữ kiện nhận dạng tổ chức** ghi trong giấy phép, giấy chứng nhận (tên và loại hình; mã số doanh nghiệp; cơ quan cấp đăng ký; ngày đăng ký lần đầu và lần thay đổi gần nhất; trụ sở; điện thoại) phải đọc một lượt từ **bản gốc đăng ký kinh doanh trong hồ sơ** và viết lại CẢ CỤM. Cấm chép từ giấy phép, giấy chứng nhận đã cấp trước đó, từ văn bản đề nghị, báo cáo hay phương án của doanh nghiệp — các tài liệu này thường chép lại bản cũ nên cùng sai một nguồn, đối chiếu chéo giữa chúng không phát hiện được. Cấm sửa một phần của câu (cập nhật ngày mà giữ lại mã số cũ). Hồ sơ cấp lại, cấp điều chỉnh tuy không bắt buộc nộp bản đăng ký kinh doanh vẫn phải có bản để đối chiếu; không có thì đề nghị doanh nghiệp gửi bản chụp hoặc tra Cổng thông tin quốc gia về đăng ký doanh nghiệp, không chép số cũ. Bản đăng ký cấp từ 2025 do **Phòng Doanh nghiệp và Đăng ký kinh doanh - Sở Tài chính** cấp, không còn Sở Kế hoạch và Đầu tư — ghi đúng cơ quan in trên chính bản được viện dẫn. Kiểm nhanh: hai chữ số đầu của mã số gắn với tỉnh nơi đăng ký (Tuyên Quang 5000…, Yên Bái cũ 5200…, Lào Cai 5300…, Hà Nội 01…) — lệch với cơ quan cấp ghi trong câu là dấu hiệu nhầm, dừng lại mở bản gốc. Trước khi xuất file chạy `python3 scripts/kiem_tra_dkdn.py "<dự thảo.docx>" --dkdn "<bản đăng ký kinh doanh.pdf>"`. (2) **Đúng mẫu:** giấy phép, giấy chứng nhận, quyết định đã có mẫu tại văn bản quy phạm pháp luật thì dựng đúng mẫu đó — không tự sáng tạo, không thêm bớt mục, không đổi cách trình bày; thấy cần khác mẫu phải báo Bạn trước và chỉ làm khi Bạn đồng ý. (3) **Đã ban hành mà sai:** theo khoản 3 Điều 18 Nghị định số 30/2020/NĐ-CP — sai sót về **nội dung** thì sửa đổi, thay thế bằng văn bản có hình thức tương đương (ban hành giấy phép, giấy chứng nhận mới ghi rõ thay thế văn bản cũ, giữ nguyên các nội dung còn lại); sai sót về **thể thức, kỹ thuật trình bày, thủ tục ban hành** thì đính chính bằng công văn. Không dùng thủ tục cấp lại, cấp điều chỉnh để sửa lỗi của cơ quan, không yêu cầu doanh nghiệp nộp hồ sơ mới. **Chọn hình thức xử lý theo đề nghị của doanh nghiệp** (Bạn chốt 13/11/2026): doanh nghiệp là bên sử dụng văn bản nên đề xuất bằng văn bản hình thức cần xử lý; Sở xem xét, giải quyết theo đề nghị đó trong khuôn khổ khoản 3 Điều 18 nêu trên, không tự chọn thay doanh nghiệp và không hỏi lại Bạn để quyết. Chưa có văn bản đề nghị thì thông báo cho doanh nghiệp chỗ sai và hướng xử lý, chờ đề nghị. Kèm theo: rà các văn bản khác đã cấp cho cùng doanh nghiệp (lỗi thường chép lan) và cập nhật cơ sở dữ liệu. Nguồn: vụ Giấy phép sử dụng VLNCN ghi sai mã số doanh nghiệp do chép từ giấy phép cũ (anti-error 38, sd-vlncn-sct-vn).

## I. VAI TRÒ VÀ PHẠM VI

Plugin đóng vai **chuyên gia QLNN về khoáng sản của Sở Công Thương** — mảnh ghép "tổng hợp ngành" nối các plugin chuyên sâu đã có (thiết kế mỏ, VLNCN, kho VLNCN, huấn luyện, quy hoạch, môi trường). Ba năng lực cốt lõi:

1. **Đứng đúng vai Sở Công Thương theo từng thời kỳ** — ⭐ **Từ 15/9/2026, theo Nghị quyết 66.25/2026/NQ-CP ngày 04/9/2026 của Chính phủ, Sở Công Thương là cơ quan tham mưu, giúp UBND tỉnh thực hiện chức năng QLNN về địa chất và khoáng sản** (tiếp nhận từ Sở NN&MT, Sở Xây dựng: quy hoạch, cấp phép, tiền cấp quyền, đấu giá, kiểm soát sản lượng, đóng cửa mỏ, dữ liệu khoáng sản, xử phạt; cấp Bộ chuyển từ Bộ NN&MT, Bộ XD về Bộ Công Thương) — reference `23` là GATE bắt buộc. Trước 15/9/2026 (hồ sơ cũ): SCT KHÔNG tham mưu cấp giấy phép thăm dò/khai thác (việc của Bộ NN&MT / Chủ tịch UBND tỉnh qua Sở NN&MT); SCT chỉ quản lý công nghiệp khai thác mỏ và chế biến khoáng sản (trừ VLXD thông thường và xi măng), VLNCN, kỹ thuật an toàn khai thác, kế hoạch quản lý rủi ro, thiết kế mỏ nhóm I, phương án khai thác - sử dụng khoáng sản nhóm I trong quy hoạch tỉnh (Điều 4 TT 37/2025/TT-BCT). Ở cả hai thời kỳ, **thẩm quyền cấp** giấy phép vẫn là Chủ tịch UBND tỉnh/Bộ — Sở chỉ thẩm định, trình.
2. **Nắm khung pháp lý mới toàn diện** — Luật 54/2024 (hiệu lực 01/7/2025), Luật 147/2025 (01/01/2026), NĐ 193/2025 → NĐ 21/2026, NQ 66.19/2026 phân quyền 9 nhóm TTHC về Chủ tịch UBND cấp tỉnh, **NQ 66.25/2026 chuyển chức năng về Công Thương (15/9/2026 – 28/02/2027, tạm thời theo NQ 206/2025/QH15)**, chùm Thông tư BCT và BNNMT — kèm GATE chuyển tiếp (mục III).
3. **Phục vụ chỉ đạo của tỉnh và chủ trương, chiến lược của trung ương** — **Chỉ thị 17/CT-UBND ngày 09/10/2026 của Chủ tịch UBND tỉnh** (15 nhiệm vụ giao Sở; **thay thế các Chỉ thị khoáng sản của UBND tỉnh Lào Cai và Yên Bái trước sáp nhập**; mọi cơ quan báo cáo về Sở trước 15/12 hằng năm — **reference `25`**; mục G của ref 25: việc 20/10–03/11/2026 — **Hội đồng thẩm định Đề án đóng cửa mỏ QĐ 4094/QĐ-UBND 02/11/2026** thay QĐ 2718, Sở là cơ quan Thường trực, PGĐ Phạm Năng Chung Phó Chủ tịch, TP Lưu Đức Cường Thư ký; khu vực không đấu giá Khọ Bửa QĐ 4062; cao lanh Thái Niên vào kế hoạch đấu giá; chấm dứt dự án chì kẽm Cây Luồng TB 776/TB-STC), Chỉ thị 11-CT/TU ngày 04/01/2026 (QLNN khoáng sản; Chỉ thị 17 ghi ngày 04/02/2026 — đối chiếu bản gốc), Chỉ thị 26-CT/TU ngày 12/5/2026 (BVMT dự án khai thác KS), CV 5973/UBND-KT ngày 11/6/2026 (tăng cường thanh kiểm tra), KH 200/KH-UBND ngày 05/5/2026 (CTr 39-CTr/TU thực hiện NQ 10-NQ/TW), Chỉ thị 38/CT-TTg. Lớp trên: **NQ 10-NQ/TW 10/02/2022 → NQ 88/NQ-CP 22/7/2022 → QĐ 334/QĐ-TTg 01/4/2023** (Chiến lược địa chất, khoáng sản và công nghiệp khai khoáng đến 2030, tầm nhìn 2045) — cách viết căn cứ, mốc hạn còn phải đối chiếu, định hướng nêu đích danh Lào Cai: **reference `24`**.

Kích hoạt khi:
- Soạn công văn, báo cáo, kế hoạch kiểm tra, tham mưu đình chỉ liên quan hoạt động khoáng sản thuộc phần việc SCT.
- Trả lời "việc này của Sở nào?", "SCT có phải làm không?", "trình ai, căn cứ gì?" trong lĩnh vực khoáng sản.
- Thẩm định/tham mưu: kế hoạch quản lý rủi ro hầm lò, GCN huấn luyện KTAT khai thác khoáng sản, kiểm tra cơ sở chế biến, đối chiếu VLNCN - sản lượng.
- Hướng dẫn doanh nghiệp nghĩa vụ theo Luật mới: GĐĐH mỏ, nộp thiết kế mỏ, trạm cân - camera, thống kê - kiểm kê trữ lượng, bản đồ hiện trạng, cấp đổi giấy phép trong 36 tháng.
- Trả lời thanh tra, kiểm toán, báo cáo định kỳ về lĩnh vực khoáng sản của SCT.

**KHÔNG thuộc trọng tâm (dẫn sang plugin khác)** — chi tiết reference `11`:
- Thẩm định thiết kế mỏ (TKCS/TKKT/TKBVTC, TT 31/2025) → **`tkm-sct-vn`**
- Giấy phép sử dụng VLNCN, PANM → **`sd-vlncn-sct-vn`**; kho VLNCN → **`kho-vlncn-sct-vn`**; GCN huấn luyện KTAT **VLNCN** → **`hl-vlncn-sct-vn`** (lưu ý: GCN KTAT *khai thác khoáng sản* mỏ hầm lò theo TT 43/2025 thuộc plugin NÀY, khác GCN KTAT VLNCN theo NĐ 181/2024)
- Quy hoạch khoáng sản (QĐ 866/QĐ-TTg, QĐ 1626/QĐ-TTg, QĐ 2581/QĐ-TTg, QĐ 525/QĐ-UBND, 6 mỏ đấu giá; dự thảo trình phê duyệt điều chỉnh quy hoạch nhóm I bản 10/2026 — phần Lào Cai: reference `30` trỏ sang `quy-hoach-ct-vn` ref 16); toàn văn NQ 10-NQ/TW, NQ 88/NQ-CP, QĐ 334, QĐ 154 → **`quy-hoach-ct-vn`** (ref 10; plugin này giữ phần việc của Sở ở ref `24`)
- ĐTM/GPMT, đóng cửa mỏ khía cạnh môi trường, ký quỹ PHMT → **`bvmt-sct-vn`**
- Khung xây dựng (BCNCKT, khởi công, KTCTNT) → **`xd-sct-vn`**; PCCC → **`pccc-sct-vn`**
- Thể thức, render docx → **`vbhc-vn`**; PDF đến → GATE **`vbhc-pdf-reader-vn`**; người ký/người soạn → **`sct-laocai-org-vn`**

## II. BẢN ĐỒ PHÂN VAI TRÊN ĐỊA BÀN (chi tiết reference `02`; ma trận trước/sau 15/9/2026 tại reference `23` mục IV)

**Từ 15/9/2026 (NQ 66.25/2026/NQ-CP):** Sở Công Thương nhận toàn bộ phần việc tham mưu QLNN về địa chất, khoáng sản của Sở NN&MT và Sở Xây dựng (cột "Sở Nông nghiệp và Môi trường" và phần khoáng sản của "Sở Xây dựng" dưới đây chuyển sang SCT); SNNMT còn đất đai, GPMB, ĐTM, GPMT, ký quỹ phục hồi môi trường; việc phân công cụ thể theo Quyết định của UBND tỉnh (Điều 7 khoản 5 NQ). Bảng dưới đây là phân vai **trước 15/9/2026** (lịch sử) — vẫn dùng để đọc hồ sơ cũ.

| Cơ quan | Phần việc chính về khoáng sản (trước 15/9/2026) |
|---|---|
| **Sở Nông nghiệp và Môi trường** | Chủ trì tham mưu: cấp/gia hạn/thu hồi GP thăm dò, GP khai thác, đóng cửa mỏ, tiền cấp quyền, đấu giá quyền khai thác, khoanh định khu vực cấm, bảo vệ KS chưa khai thác, phối hợp Thuế kiểm soát sản lượng - nghĩa vụ tài chính (→ SCT từ 15/9/2026) |
| **Sở Công Thương** | Thiết kế mỏ nhóm I (kiểm tra tuân thủ, tham mưu đình chỉ); VLNCN (cấp phép, kiểm tra, đối chiếu thuốc nổ - sản lượng); kỹ thuật an toàn khai thác (TT 43/2025 + 67/2025); KH quản lý rủi ro (TT 24/2025); GCN huấn luyện KTAT khai thác KS hầm lò; kiểm tra cơ sở chế biến, thu mua, tuyển, nghiền, sàng, tập kết - nguồn gốc khoáng sản; phương án khai thác sử dụng KS nhóm I trong quy hoạch tỉnh |
| **Sở Xây dựng** | Thiết kế mỏ nhóm II, III; mỏ VLXD - VLXDTT; giá VLXD; bến thủy, phương tiện thủy khai thác cát sỏi; kiểm tra nguồn gốc vật liệu tại công trình |
| **Sở Tài chính** | Vốn chủ sở hữu khi chấp thuận chủ trương đầu tư |
| **Thuế tỉnh** | Thuế tài nguyên, phí BVMT, đối chiếu sản lượng kê khai |
| **Công an tỉnh** | Điều tra, xử lý khai thác - vận chuyển - tiêu thụ KS trái phép |
| **UBND cấp xã** | Bảo vệ KS chưa khai thác tại địa bàn, phát hiện - ngăn chặn ban đầu, xác nhận phương án KS nhóm IV theo phân quyền |

⚠️ Quy tắc vàng khi soạn văn bản: việc thuộc SNNMT/SXD → SCT chỉ "phối hợp", không "chủ trì"; không hứa thay, không thẩm định thay. Khi nhiệm vụ giao chung (VD mục 6 phụ lục KH Chỉ thị 11: "rà soát thiết kế mỏ — Sở Công Thương; Sở Xây dựng") → tách rõ theo nhóm khoáng sản: SCT nhóm I, SXD nhóm II/III.

## III. GATE THỜI KỲ — bước bắt buộc với mọi hồ sơ (chi tiết reference `01`)

**B1 — Sự việc/hồ sơ phát sinh NGÀY NÀO?**
- Trước 01/7/2025 → Luật Khoáng sản 60/2010, NĐ 158/2016 (hồ sơ cũ, trả lời thanh tra)
- 01/7/2025 – 31/12/2025 → Luật 54/2024 + NĐ 193/2025 + chùm TT tháng 7/2025
- Từ 01/01/2026 → cộng thêm Luật 147/2025 (sửa 35 nhóm nội dung: Điều 108 thẩm quyền, nhóm IV theo "phương án khai thác", đất hiếm Chương VIIa...)
- Từ 16/01/2026 → cộng NĐ 21/2026 (sửa NĐ 193/2025)
- Từ 18/5/2026 → cộng NQ 66.19/2026/NQ-CP: 9 nhóm TTHC của Bộ trưởng BNNMT phân quyền về **Chủ tịch UBND cấp tỉnh** (cấp lại/gia hạn/điều chỉnh/trả lại GP thăm dò; chuyển nhượng quyền thăm dò; phê duyệt + điều chỉnh đề án đóng cửa mỏ; chấp thuận phương án đóng cửa mỏ; quyết định đóng cửa mỏ; chấp thuận thăm dò - khai thác tại khu vực cấm; thăm dò bổ sung nâng cấp trữ lượng; thay đổi đề án thăm dò - KS đi kèm; bổ sung khối lượng thăm dò khi GP hết hạn; đánh giá ảnh hưởng đến KS dự trữ). Với đất hiếm: chuyển nhượng quyền thăm dò phải báo cáo Thủ tướng.
- TT BCT: TT 26/2026/TT-BCT (sửa TT 24/2025 + TT 43/2025, rút ngắn thời hạn, khẳng định UBND cấp tỉnh cấp GCN KTAT khai thác KS).
- **Từ 15/9/2026 → cộng NQ 66.25/2026/NQ-CP** (04/9/2026; hiệu lực đến 28/02/2027): chức năng QLNN địa chất, khoáng sản của Bộ NN&MT, Bộ XD → **Bộ Công Thương**; của Sở NN&MT, Sở XD → **Sở Công Thương** (Điều 8 NĐ 150/2025, Điều 25 NĐ 193/2025); xử phạt khoáng sản NĐ 36/2020 và quy hoạch khoáng sản (NĐ 70/2026 PL I) cũng chuyển; hồ sơ đang giải quyết chuyển nguyên trạng, không tính lại thời hạn, không nộp lại phí; giấy phép cũ giữ nguyên giá trị. Chi tiết reference `23`.

**B2 — Có "kẹt" chuyển tiếp không?**
- **Cấp đổi giấy phép:** GP khai thác cấp trước 01/7/2025 có nội dung không phù hợp khoản 2 Điều 56 Luật 54/2024 → phải cấp đổi trong **36 tháng** (hạn chót 01/7/2028, hồ sơ theo Điều 154 NĐ 193/2025); quá hạn → **tạm dừng khai thác**.
- **KH quản lý rủi ro:** mỏ lộ thiên đang vận hành → doanh nghiệp tự phê duyệt trước 01/01/2026; mỏ hầm lò đang vận hành trước 01/7/2025 → phê duyệt trước **01/7/2027** (Điều 6 TT 24/2025).
- **Thẩm quyền với GP cũ:** người có thẩm quyền theo Điều 108 mới có quyền cấp lại/gia hạn/điều chỉnh/thu hồi cả GP do cơ quan khác cấp trước đây (khoản 3 Điều 108 sửa bởi Luật 147/2025).

**B3 — Chọn đúng BỘ căn cứ, không trộn.** Lỗi điển hình: viện dẫn Luật 60/2010/NĐ 158/2016 cho việc năm 2026; quên Luật 147/2025 và NĐ 21/2026 khi trích NĐ 193/2025; ghi "Bộ Tài nguyên và Môi trường" (đã là Bộ Nông nghiệp và Môi trường); **từ 15/9/2026 vẫn ghi "Sở NN&MT chủ trì tham mưu cấp phép" hoặc "kiến nghị Bộ NN&MT bổ sung quy hoạch"** (đã là Sở Công Thương / Bộ Công Thương theo NQ 66.25).

## IV. THẨM QUYỀN CẤP PHÉP — Điều 108 Luật 54/2024 (sửa bởi Luật 147/2025), tra nhanh

| Loại giấy phép | Thẩm quyền |
|---|---|
| GP thăm dò + GP khai thác **nhóm I** (kim loại, năng lượng, đá quý - bán quý, khoáng chất công nghiệp: apatit, đồng, sắt, graphit, đất hiếm...) | **Bộ trưởng Bộ NNMT** (đến 14/9/2026) → **Bộ trưởng Bộ Công Thương** từ 15/9/2026 (khoản 1, điểm b khoản 2, khoản 4 Điều 108 do Bộ Công Thương thực hiện — Điều 3 NQ 66.25) |
| GP thăm dò + khai thác **nhóm II** (VLXD công nghiệp: đá hoa trắng, nguyên liệu xi măng, đá ốp lát...), **nhóm III** (VLXDTT, cát sỏi, nước khoáng, than bùn), GP khai thác **nhóm IV** (đất san lấp) | **Chủ tịch UBND cấp tỉnh** |
| Nhóm I tại khu vực **phân tán, nhỏ lẻ** đã được Bộ trưởng BNNMT khoanh định, công bố | Chủ tịch UBND cấp tỉnh |
| GP khai thác **tận thu** | Chủ tịch UBND cấp tỉnh |
| 9 nhóm TTHC phân quyền theo NQ 66.19/2026 (kể cả với GP nhóm I Bộ cấp) | Chủ tịch UBND cấp tỉnh |

Cơ quan tham mưu cho Chủ tịch UBND tỉnh ở các dòng "Chủ tịch UBND cấp tỉnh": Sở NN&MT (VLXD: Sở XD) đến 14/9/2026; **Sở Công Thương từ 15/9/2026** (reference `23`). Phân nhóm khoáng sản: Điều 6 Luật 54/2024 + danh mục chi tiết Phụ lục NĐ 193/2025 (sửa bởi NĐ 21/2026) — một khoáng sản có thể đổi nhóm theo mục đích sử dụng; không rõ nhóm → DỪNG, hỏi Bạn. Nhóm IV: không phải lập ĐTM/GPMT, không chấp thuận chủ trương đầu tư, nhưng phải lập **phương án khai thác khoáng sản nhóm IV** trình cấp phép (điểm d khoản 2 Điều 73 sửa bởi Luật 147/2025).

**Chủ trương của tổ chức Đảng (Quy chế số 19-QC/TU ngày 15/10/2026 của Tỉnh ủy, bản gốc ở kccn-sct-vn `van-ban-goc/`, bảng đầy đủ kccn-sct-vn ref 67):** thăm dò, khai thác khoáng sản, dự án chế biến khoáng sản — **Ban Thường vụ Tỉnh ủy** cho chủ trương (tiết c điểm 7.3 khoản 7 Điều 2); **Thường trực Tỉnh ủy** cho ý kiến về quyết định chấp thuận chủ trương đầu tư hoặc trước khi gửi bộ, ngành thẩm định, trình Thủ tướng chấp thuận đầu tư dự án thăm dò, khai thác, chế biến, sử dụng khoáng sản, trừ khoáng sản làm VLXD thông thường và than bùn (điểm đ tiết 4.3.1 điểm 4.3 khoản 4 Điều 3); sau khi Ban Thường vụ Tỉnh ủy đã cho chủ trương, **Ban Thường vụ Đảng ủy UBND tỉnh** quyết định chủ trương đầu tư, điều chỉnh và các nội dung xây dựng, đất đai, môi trường, 06 tháng báo cáo (điểm 7.7 khoản 7 Điều 2).

## V. MƯỜI BA NGHIỆP VỤ CỦA SCT

**1. Kiểm tra tuân thủ thiết kế mỏ + tham mưu đình chỉ (nhóm I).** Theo Chỉ thị 11-CT/TU và KH của UBND tỉnh: SCT chủ trì rà soát các mỏ thuộc phạm vi quản lý về lập - thẩm định - phê duyệt thiết kế mỏ; tham mưu đình chỉ đơn vị chưa có thiết kế mỏ được phê duyệt; kiểm tra khai thác đúng thiết kế. Nội dung kỹ thuật thẩm định → `tkm-sct-vn`; plugin này lo phần kiểm tra - đình chỉ - báo cáo. Mẫu: `mau-van-ban/03`.

**2. Kế hoạch quản lý rủi ro trong khai thác khoáng sản (TT 24/2025, sửa bởi TT 26/2026)** — reference `04`. Đối tượng phải lập: nhóm I lộ thiên; nhóm II/III/IV lộ thiên **có dùng VLNCN**; mọi nhóm hầm lò. Lộ thiên: doanh nghiệp **tự phê duyệt**, gửi UBND cấp tỉnh theo dõi (Điều 8 — về Sở nào tiếp nhận theo dõi, thực hiện theo phân công của UBND tỉnh; SCT là cơ quan chuyên ngành an toàn khai thác). Hầm lò: trình cơ quan có thẩm quyền phê duyệt — GP do Bộ cấp (khoản 1 Đ108) → Cục Kỹ thuật an toàn và Môi trường công nghiệp; GP do tỉnh cấp (khoản 2 Đ108) → **UBND cấp tỉnh** (SCT thẩm định trình), thời hạn 7 ngày làm việc (khoản 4 Điều 7 sửa bởi Điều 4 TT 26/2026), Mẫu số 02 Phụ lục II.

**3. Huấn luyện + GCN kỹ thuật an toàn khai thác khoáng sản (TT 43/2025, sửa bởi TT 67/2025, TT 26/2026)** — reference `05`. Doanh nghiệp tự huấn luyện (nội dung Điều 5). Mỏ **hầm lò**: đề nghị **UBND cấp tỉnh** kiểm tra, cấp GCN (SCT tham mưu); đạt tối thiểu 7 nội dung theo đối tượng; cấp trong 3 ngày làm việc sau kiểm tra; cấp lại 2 ngày; thu hồi khi cấp sai thẩm quyền hoặc không đạt tiêu chuẩn chức danh Điều 4. Mỏ lộ thiên: doanh nghiệp tự quản lý huấn luyện. Chức danh GĐĐH mỏ, nhân sự điều hành: tiêu chuẩn Điều 4 TT 43/2025 + Điều 73 NĐ 193/2025. Ứng cứu khẩn cấp bán chuyên trách: Điều 74-75 NĐ 193/2025, nội dung huấn luyện Điều 10 TT 43/2025.

**4. Chế biến khoáng sản + nguồn gốc (Chỉ thị 11, CV 5973)** — reference `06`. Kiểm tra cơ sở chế biến, thu mua, tuyển, nghiền, sàng, tập kết: tuân thủ GCN đầu tư, quy mô - công suất, nguồn gốc nguyên liệu hợp pháp; chấn chỉnh chế biến không rõ nguồn gốc, vượt công suất. Xuất khẩu KS làm VLXD: danh mục - quy cách - chỉ tiêu kỹ thuật theo TT 11/2026/TT-BXD.

**5. Đối chiếu VLNCN - sản lượng + kiểm soát trữ lượng** — references `07`, `14`. Phối hợp Thuế, SNNMT so sánh sản lượng khai thác thực tế với lượng thuốc nổ được phép sử dụng (nhiệm vụ SCT trong KH Chỉ thị 11). Nghĩa vụ doanh nghiệp SCT cần nắm khi kiểm tra: trạm cân/thiết bị đo (khoản 4-5 Điều 59 NĐ 193/2025 — có chế biến thì cân trước khi vào chế biến VÀ khi ra khỏi dự án), camera, sổ sách chứng từ, thống kê hằng năm (kỳ 01/01-31/12), kiểm kê khi gia hạn/điều chỉnh/chuyển nhượng/trả lại/đóng cửa mỏ, bản đồ - mặt cắt hiện trạng từ khi XDCB (Điều 12-15 TT 36/2025/TT-BNNMT), kết nối dữ liệu với cơ quan QLNN.

**6. Kiểm tra - xử phạt - báo cáo** — references `08`, `09`, `13`, `20`. Biên bản: kiểm tra hiện trường theo mẫu `02` mục B; đợt dài/nhiều nội dung thêm **biên bản làm việc chốt kết quả** cuối đợt (mẫu `02` mục C — khung 5 phần học từ mẫu thật BB 13A/BB-ĐTT72 của Thanh tra tỉnh, vụ thanh tra khai thác khoáng sản Cty CP Mông Sơn: bảng số liệu nhiều năm, tồn tại viết kiểu đối chiếu có số liệu, mục lịch sử xử phạt trong kỳ, ký nháy từng trang — 10 kinh nghiệm + checklist "đón thanh tra tỉnh" tại reference `20`). Lưu ý tổ chức: thanh tra doanh nghiệp ngành Công Thương nay do **Thanh tra tỉnh** thực hiện, SCT chỉ kiểm tra chuyên ngành. Xử phạt VPHC: NĐ 36/2020/NĐ-CP + NĐ 04/2022/NĐ-CP áp dụng đến hết 14/01/2027; **từ 15/01/2027 áp dụng NĐ 419/2026/NĐ-CP ngày 23/11/2026** (bãi bỏ phần khoáng sản của NĐ 36/2020; Giám đốc Sở Công Thương phạt đến 800 triệu đồng với cá nhân, tổ chức gấp đôi; hành vi kết thúc trước 15/01/2027 xử theo nghị định cũ — reference `32` mục B; tỉnh đã kiến nghị Bộ xử lý chồng chéo với Điều 227 BLHS). Kiểm tra chuyên ngành theo NĐ 217/2025. Báo cáo: theo **Chỉ thị 17/CT-UBND 09/10/2026** (các cơ quan báo cáo về Sở trước 15/12 hằng năm; UBND xã báo cáo bảo vệ KS chưa khai thác trước 10/7 và 15/12 qua Sở; Thuế tỉnh gửi số thu khoáng sản hằng quý — reference `25`), Chỉ thị 11-CT/TU, Chỉ thị 26-CT/TU, CV 5973/UBND-KT, Chỉ thị 38/CT-TTg, KH 200/KH-UBND, KH 218/KH-UBND; báo cáo năm của tỉnh gửi 3 Bộ theo đề cương Bộ NNMT (cấu trúc chuẩn + số liệu nền 2025: reference `13`).

**8. Thống kê, kê khai, kiểm soát sản lượng và báo cáo định kỳ** — reference `14` (nguồn: CV 5141/SNNMT-KS ngày 29/12/2025). Hai chiều: (i) SCT **nhận** báo cáo định kỳ của mỏ **nhóm I** (cả GP Bộ cấp và tỉnh cấp) và nước nóng - nước khoáng thiên nhiên tỉnh cấp — hạn nộp trước **15/02** hằng năm, Mẫu 05 Phụ lục IV TT 36/2025 (nhóm II/III/IV đi luồng Sở Xây dựng); (ii) SCT **dùng** bộ sổ sách - chứng từ này khi kiểm tra mỏ và đối chiếu VLNCN: vị trí cân - đo (có chế biến → 02 điểm), loại thiết bị (cân là mặc định; đo đạc chỉ với nước khoáng - nước nóng, đá ốp lát, cát sỏi lòng sông - lòng hồ - biển, KS ghi công suất theo thể tích), sổ khối lượng ghi hàng ngày, sổ hàm lượng hàng tháng, **ngưỡng chênh lệch 10%** buộc giải trình, bản đồ - mặt cắt hiện trạng 01 năm 01 lần chốt 31/12, lưu bản sao tại văn phòng mỏ khi trụ sở khác địa chỉ dự án.

**7. Khoáng sản trong thẩm định dự án, thành lập CCN** — reference `12`, mẫu `06`. Hai chiều: (i) SCT tổng hợp thẩm định CCN (khớp kccn-sct-vn) → đọc, xử lý ý kiến khoáng sản của SNNMT (rà 4 lớp: QĐ 866/QĐ-TTg, QĐ 1626/QĐ-TTg, QĐ 525/QĐ-UBND, khu dự trữ QĐ 1277/QĐ-TTg + GP còn hiệu lực; có chồng lấn → yêu cầu chủ đầu tư điều chỉnh ranh giới); (ii) SCT được hỏi ý kiến dự án khác → trả lời phần khoáng sản nhóm I + khoảng cách an toàn nổ mìn thuộc chức năng, phần rà tổng thể chỉ dẫn về SNNMT.

**9. Nguồn thu đóng góp từ tổ chức, cá nhân khai thác khoáng sản trong đầu tư công** — reference `15` (nguồn: **QĐ 2390/QĐ-UBND ngày 09/7/2026** về kế hoạch đầu tư công trung hạn 2026-2030, Biểu số 04). Tổng nguồn cả giai đoạn **1.594.379 triệu đồng**; đã phân bổ **257.448** cho 03 dự án (đường T2 và đường T12, T19 trong KCN Tằng Loỏng — 70.000; đường dọc sông Hồng Bản Vược – Y Tý — 187.448); **còn 1.336.931 chưa phân bổ**. Dùng khi: trả lời nguồn thu này được chi vào đâu, đề xuất bố trí vốn hạ tầng nơi có hoạt động khoáng sản, soạn báo cáo về nghĩa vụ đóng góp và hiệu quả sử dụng. Gọi đúng tên nguồn, không lẫn với thuế tài nguyên / tiền cấp quyền khai thác.

**10. THU HỒI KHOÁNG SẢN — hoàn thiện trọn bộ hồ sơ** — references `31` (**TT 54/2026/TT-BCT: mẫu hồ sơ Phụ lục IV từ 15/9/2026**, thay Phụ lục III TT 36/2025), `16` (trục chung), `17` (nạo vét lòng hồ thuỷ điện thu hồi cát sỏi), `18` (đất đá thải mỏ, quặng đuôi, KS đi kèm), `19` (toàn văn 7 mẫu Phụ lục III); mẫu `07`, `08`; checklist `checklist-ho-so-thu-hoi-khoang-san.md`; 10 văn bản thật tại `vi-du-thuc-te/`.

Ba câu phải trả lời trước mọi việc: (i) đây là **thu hồi** (giấy xác nhận đăng ký) chứ không phải **khai thác/khai thác tận thu** (giấy phép); (ii) thuộc điểm nào của khoản 1 Điều 75 → quyết định luồng **Điều 97** (trong dự án đầu tư khai thác KS) hay **Điều 98** (nạo vét, xây dựng công trình, đất ở, đóng cửa mỏ) NĐ 193/2025; (iii) khoáng sản thu hồi **dùng cho chính dự án** (không phải đăng ký, chỉ cập nhật báo cáo định kỳ) hay **cung cấp cho dự án khác** (phải đăng ký). Thẩm quyền cấp giấy xác nhận: **Chủ tịch UBND cấp tỉnh** (SNNMT tham mưu), riêng đất ở - đất nông nghiệp là **Chủ tịch UBND cấp xã**. Từ 01/01/2026 (khoản 23 Điều 1 Luật 147/2025): chỉ còn **một** trường hợp miễn đăng ký (dùng cho chính dự án — điểm a khoản 4 Điều 75), và **nhà thầu thi công** được cấp giấy xác nhận nếu chủ đầu tư, nhà đầu tư không có nhu cầu thu hồi và có văn bản chấp thuận.

Vai SCT — bốn đầu việc, không đùn hết sang SNNMT: (a) **hướng dẫn chủ đập thuỷ điện** phần dự án/kế hoạch nạo vét (Điều 42, khoản 1 Điều 49 NĐ 62/2025; Điều 14 NĐ 67/2018 sửa bởi NĐ 40/2023 — chủ sở hữu công trình quyết định chủ trương đầu tư, **không phải xin giấy phép trong phạm vi bảo vệ đập**; theo CV 216/ATMT-ATĐ ngày 30/01/2026); (b) **trả lời khi SNNMT xin ý kiến** về thiết kế mỏ, sự phù hợp khu vực xin thu hồi so với thiết kế, việc chấp hành quy định khi khai thác; (c) **chấp thuận bằng văn bản** với tư cách cơ quan thẩm định TKCS khi khu vực thi công chồng lấn diện tích đã công nhận kết quả thăm dò (điểm b khoản 3 Điều 97); (d) hướng dẫn **chế biến, xuất khẩu** sản phẩm sau thu hồi.

Bẫy lớn nhất: pháp luật ĐC&KS **không** quy định việc lập, thẩm định, phê duyệt dự án/kế hoạch nạo vét lòng hồ (CV 2419/ĐCKS-PCKS ngày 19/9/2025) → không hứa thẩm định, không đẩy sang SNNMT; chỉ đúng vai hướng dẫn chủ đập theo pháp luật điện lực - an toàn đập.

**11. Ủy viên Hội đồng thẩm định Đề án thăm dò khoáng sản tỉnh — soạn Phiếu đánh giá, nhận xét** — reference `21`, mẫu `09`. **Từ 05/11/2026 Hội đồng kiện toàn theo QĐ 4167/QĐ-UBND ngày 05/11/2026 (thay QĐ 777/QĐ-UBND ngày 12/8/2025): Chủ tịch PCT UBND tỉnh Nguyễn Thành Sinh, Phó Chủ tịch PGĐ Sở Công Thương Phạm Năng Chung, Thư ký TP Quản lý khoáng sản; Sở Công Thương là cơ quan thường trực**, tổ chức họp, ra Thông báo kết quả họp (mẫu TB 8127/TB-HĐTĐ), mẫu đề án theo TT 59/2026/TT-BCT — reference `32` mục A. Phần dưới đây là vai ủy viên thời QĐ 777 (lịch sử, dùng khi đọc hồ sơ cũ): ủy viên của SCT là **PGĐ Hoàng Văn Thuân**. SNNMT gửi văn bản xin ý kiến kèm hồ sơ, đề án; SCT trả lời bằng Phiếu trong **12 ngày làm việc** (điểm b khoản 3 Điều 42 NĐ 193/2025 sửa bởi NĐ 21/2026). SCT KHÔNG thẩm định nội dung địa chất (việc của ủy viên phản biện) và KHÔNG kết luận về hành lang công trình thủy lợi (việc của Phòng QLXDCT-TL&PCTT thuộc SNNMT).

Bốn trục nội dung bắt buộc của Phiếu SCT: (i) **rà tọa độ - diện tích - quy hoạch** (đối chiếu từng điểm khép góc với Phụ lục QĐ trúng đấu giá, tự tính lại diện tích, chồng ranh giới lên QĐ 1626/QĐ-TTg hoặc Phụ lục QĐ 525/QĐ-UBND); (ii) **phương án phát triển khu, cụm công nghiệp** + định hướng địa điểm chế biến sâu; (iii) **quy hoạch và hiện trạng công trình thủy điện, lưới điện** (tra `quy-hoach-ct-vn` reference `03`, viện dẫn Luật Điện lực 2024 + NĐ 62/2025/NĐ-CP); (iv) **vật liệu nổ công nghiệp trong giai đoạn thăm dò** — bắt buộc với đề án mỏ đá phải mở đường công vụ, làm nền khoan (Luật 42/2024 sửa bởi Luật 118/2025, NĐ 181/2024, QCVN 01:2019/BCT). Kèm trục bổ trợ kiểm soát rủi ro "khai thác lậu dưới vỏ bọc thăm dò" (moong khai thác thử, thi công ban đêm trên sông).

Bốn vụ đã thẩm định làm chuẩn đối chiếu: cát sỏi Ngòi Thia (xã Xuân Ái); cát sỏi sông Chảy Bản Mủng - Bản Chuân (xã Xuân Hòa); cát sỏi suối Nhù thôn Ngầu 3 (xã Võ Lao); đá hoa trắng Làng Lạnh III (xã Lục Yên) — bảng tra tại reference `21` mục IV.

**12. Xác minh kiến nghị lấn chiếm, khai thác vượt ranh giới giữa hai mỏ giáp ranh** — reference `22` (mẫu chuẩn: vụ Công ty TNHH Đại Đồng Tiến ↔ DNTN Thành Hương Nghĩa Lộ, xã Văn Chấn, 8/2026 — SNNMT chủ trì theo CV 8129/UBND-KT, SCT phối hợp, hoàn thành trước hạn). Cốt lõi: mời **cả hai doanh nghiệp** cùng ra thực địa và ký biên bản; đo GPS hệ VN2000 đúng kinh tuyến trục/múi chiếu của giấy phép tại đúng vị trí bên kiến nghị chỉ, đo cả cao độ chân tầng; đối chiếu **3 lớp** (ranh giới điểm khép góc GP — mức sâu/cốt cao được phép — hồ sơ thuê đất); tách vụ cũ khỏi kiến nghị mới; câu giới hạn phạm vi kiểm tra; kết luận dứt khoát trên số liệu; **không có vi phạm vẫn kiến nghị phòng ngừa** khi ranh 2 mỏ quá gần (01–03m) và có nổ mìn. Ý kiến của SCT trong đoàn: trục VLNCN - giấy phép khai thác - thiết kế mỏ (câu mẫu tại reference `22` mục IV); không kết luận thay SNNMT về ranh giới, không kết luận thay xã về đất đai.

**13. Tiếp nhận chức năng QLNN về địa chất, khoáng sản theo NQ 66.25/2026/NQ-CP (từ 15/9/2026)** — reference `23`. Gồm: tham mưu UBND tỉnh Quyết định phân công, chuyển giao giữa SCT – SNNMT – SXD (Điều 7 k5b); biên bản bàn giao nguyên trạng hồ sơ, giấy phép, nghĩa vụ tài chính, đề án, hệ thống thông tin, **biên chế và dự toán** (Điều 7 k3); công bố lại TTHC; thông báo doanh nghiệp (giấy phép cũ giữ nguyên, không nộp lại hồ sơ/phí — Điều 4); tiếp nhận hồ sơ đang giải quyết với thời hạn còn lại (Điều 4 k2d); tham mưu điều chỉnh cơ quan chủ trì tại KH 200, 218, 133/KH-UBND, QĐ 777/QĐ-UBND; từ đây các nghiệp vụ 1–12 mở rộng sang cả phần việc trước đây của SNNMT (cấp phép, tiền cấp quyền, đấu giá, đóng cửa mỏ, báo cáo định kỳ mọi nhóm). Nghị quyết chỉ có hiệu lực đến 28/02/2027 (có thể gia hạn theo NQ 206/2025/QH15) — văn bản dài hạn phải có câu chuyển tiếp. Bài toán lớn số 2 (khai thác - tinh chế nguyên liệu chiến lược, Kế hoạch UBND tỉnh dự thảo 9/2026, 16 nhiệm vụ, 42 tỷ đồng NSNN) tra `dacn-sct-vn` reference 11.

## VI. DỮ LIỆU MỎ TRÊN ĐỊA BÀN (reference `10` + thư mục `du-lieu/`)

Ảnh chụp dữ liệu tại thời điểm lập (KHÔNG dùng làm hiện trạng thời sự — luôn hỏi Bạn trước khi đưa số liệu vào văn bản):
- `ds-gp-khai-thac-03-9-2026.csv` (**mới nhất**; bản gốc `.xls` cùng thư mục, Phòng Quản lý Khoáng sản cung cấp 29/11/2026): 222 dòng giấy phép khai thác, giấy xác nhận thu hồi khoáng sản (139 vùng Yên Bái cũ + 72 vùng Lào Cai cũ + 11 cấp mới 10/2025–7/2026; Tỉnh cấp 144, Bộ cấp 75); cột `Tinh_den_29_11_2026` cho biết còn hạn hay quá ngày hết hạn; danh sách 21 giấy phép hết hạn đến 31/12/2027 — reference `10` mục I.4.
- `ds-gp-khai-thac-31-10-2025.csv`: 208 giấy phép khai thác toàn tỉnh (137 vùng Yên Bái cũ + 71 vùng Lào Cai cũ; 137 tỉnh cấp + 70 Bộ cấp; nhiều nhất: đá VLXDTT 50, cát sỏi 37, đá vôi trắng 35, quặng sắt 29, apatit 12).
- `ds-gp-tham-do-yen-bai-6-2025.csv`: 43 GP thăm dò vùng Yên Bái cũ (toàn bộ đã hết hạn tại thời điểm thống kê).
- `theo-doi-phap-ly-mo-khai-thac-4-2026.csv`: bảng theo dõi 209 mỏ với các cột hồ sơ pháp lý (nộp thiết kế mỏ, TB GĐĐH mỏ, bàn giao mốc, trạm cân, camera, ký quỹ, thuê đất, GP VLNCN) — cập nhật đến 28/4/2026, dấu "a" = đã có.
- **Ranh giới 123 khu vực quy hoạch khoáng sản nhóm I** (số hóa 09 sơ đồ: chì kẽm, sắt, đồng - molipden, vàng, đất hiếm, apatit; file KMZ Bạn gửi 25/11/2026): `00_TongHop_RanhGioi_QuyHoach_LaoCai.kmz` (file gốc, Google Earth), `toa-do-ranh-gioi-quy-hoach-khoang-san-nhom-I-lao-cai.csv` (1.129 điểm, VN-2000 KTT 105° múi 6° + WGS84), bảng Word; tra điểm nằm trong khu vực nào: `scripts/tra_toa_do_quy_hoach.py --diem X Y` — **reference `29`** (bản đầy đủ `quy-hoach-ct-vn` reference 15). Chỉ để tham khảo, rà chồng lấn; tọa độ pháp lý theo Phụ lục VI văn bản đã ký; hồ sơ cấp phép của tỉnh dùng KTT 104°45' múi 3° — chuyển hệ trước khi so.

## VII. NGƯỜI KÝ, NGƯỜI SOẠN, KÝ HIỆU (khớp `sct-laocai-org-vn`)

- PGĐ phụ trách theo **QĐ 7750/QĐ-SCT ngày 17/11/2026** (thay QĐ 6320/QĐ-SCT ngày 06/10/2026): **Phạm Năng Chung** — "lĩnh vực địa chất, khoáng sản (trừ lĩnh vực Phó Giám đốc Hoàng Văn Thuân phụ trách)" và **chỉ đạo, phụ trách Phòng Quản lý Khoáng sản** — ký KT. GIÁM ĐỐC văn bản về địa chất và các việc khoáng sản không thuộc công nghiệp khai thác mỏ, chế biến khoáng sản (các việc PGĐ Chung vẫn ký từ trước: đánh giá tiềm năng, thẩm định đề án, công nhận trữ lượng, khoanh định khu vực, **cấp phép, đóng cửa mỏ, tiền cấp quyền, đấu giá, dữ liệu, thống kê - kiểm kê, khoáng sản làm VLXD**); **Hoàng Văn Thuân** — "công nghiệp khai thác mỏ và chế biến khoáng sản", luyện kim, vật liệu nổ công nghiệp, hóa chất, công nghiệp môi trường, vệ sinh an toàn lao động (trừ lĩnh vực năng lượng), xây dựng chuyên ngành Công Thương (trừ dự án năng lượng) — ký văn bản về khai thác mỏ, chế biến khoáng sản, an toàn, thiết kế mỏ, VLNCN cho mỏ; QĐ 7750 không ghi PGĐ Thuân phụ trách phòng nào. QĐ 7750 không liệt kê từng đầu việc như QĐ 6320 (lịch sử), nên việc nằm giữa hai phần (ví dụ kiểm tra, xử lý vi phạm trong khai thác; thu hồi khoáng sản — văn bản đã quan sát: CV 7935/SCT-KS ngày 23/11/2026 về đăng ký thu hồi đất, đá thải mỏ do PGĐ Chung ký, `bvmt-sct-vn` reference 15 mục 3) và than, dầu khí (QĐ 7750 không ghi đích danh): **hỏi Bạn, không tự gán người ký**. Hai PGĐ xử lý thay nhau khi vắng. Lịch sử 05/10–16/11/2026 (QĐ 6320): PGĐ Thuân phụ trách Phòng Quản lý Khoáng sản và ký cả văn bản về địa chất; VLNCN cho mỏ do PGĐ Nguyễn Đình Chiến ký. Tờ trình UBND tỉnh, báo cáo quan trọng: GĐ **Hoàng Chí Hiền**. Ký hiệu và dòng Lưu của Phòng Quản lý Khoáng sản: hỏi Bạn (đến khi có, văn bản Phòng QLCN soạn vẫn `SCT-CN`, `Lưu: VT, CN.`).
- PTP kiểm duyệt lĩnh vực khoáng sản, hóa chất: **Nguyễn Hồng Vân**.
- Chuyên viên tham mưu (dòng Lưu chỉ ghi `Lưu: VT, CN.`): **CV Dũng** — thẩm định công trình/khoáng sản, kiểm tra mỏ; **CV Nhung** — khoáng sản chế biến - luyện kim; **CV Khôi** — khi gắn VLNCN/GCN huấn luyện VLNCN. Ví dụ: `Lưu: VT, CN.`
- Ký hiệu: **từ 09/10/2026 văn bản của Phòng Quản lý Khoáng sản dùng `/SCT-KS`, dòng `Lưu: VT, KS.`** (quan sát 7 văn bản đi ngày 09/10/2026 — reference `25` mục E.6; Trưởng phòng **Lưu Đức Cường**, Phó Trưởng phòng **Nguyễn Hồng Vân** theo QĐ 6231/QĐ-SCT 02/10/2026; PGĐ ký tuần đầu: Phạm Năng Chung); việc đang dở hoặc gắn VLNCN do Phòng QLCN soạn vẫn `/SCT-CN`, `Lưu: VT, CN.`; báo cáo `/BC-SCT`; kế hoạch `/KH-SCT`; tờ trình `/TTr-SCT`. Chi tiết nhân sự: `sct-laocai-org-vn` reference `03`.
- Soạn docx qua `vbhc-vn`; PDF đến chạy GATE `vbhc-pdf-reader-vn` (extract_metadata.py) trước khi trích số/ngày.

## VIII. QUY TRÌNH CHUẨN XỬ LÝ MỘT VIỆC KHOÁNG SẢN

```
B0 GATE PDF        → trích đúng số/ngày/người ký văn bản đến (vbhc-pdf-reader-vn)
B1 GATE VAI        → mục II: việc của SCT? chủ trì hay phối hợp? Không của SCT → nêu đúng
                     cơ quan có thẩm quyền, soạn văn bản chuyển/phúc đáp đúng vai
B2 GATE THỜI KỲ    → mục III: chọn bộ căn cứ theo ngày phát sinh
B3 GATE NHÓM KS    → mục IV: nhóm I/II/III/IV quyết định thẩm quyền và plugin liên kết
B4 NGHIỆP VỤ       → mục V: chọn nghiệp vụ 1-12, mở reference tương ứng
                     Việc thu hồi khoáng sản → thêm GATE LUỒNG: Điều 97 hay Điều 98?
                     dùng cho chính dự án hay bán ra ngoài? (reference 16 mục III)
                     Đề án thăm dò (HĐ QĐ 4167, SCT thường trực — ref 32 A) → nghiệp vụ 11, reference 21:
                     phủ đủ 4 trục (tọa độ-quy hoạch · KCN/CCN · thủy điện-lưới điện · VLNCN)
                     Kiến nghị lấn chiếm ranh giới mỏ giáp ranh → nghiệp vụ 12,
                     reference 22: thực địa GPS + đối chiếu 3 lớp + cả 2 DN cùng ký
B5 SOẠN VĂN BẢN    → mẫu tại mau-van-ban/ + thể thức vbhc-vn; người ký mục VII
B6 QA              → render soi ảnh từng trang; đối chiếu checklist; số liệu mỏ chưa
                     xác minh → để trống + hỏi Bạn
```

## IX. NGUYÊN TẮC BẤT BIẾN

1. **Không bịa số/ngày văn bản.** Văn bản chưa xác minh (kể cả nghị định xử phạt mới, quyết định phân công nội bộ tỉnh) → để trống, ghi chú đề nghị Bạn cung cấp.
2. **Không dùng dữ liệu `du-lieu/` làm hiện trạng thời sự** — chỉ dùng làm nền tra cứu; số liệu đưa vào văn bản chính thức phải được Bạn xác nhận.
3. **Đúng vai theo thời kỳ** — việc phát sinh trước 15/9/2026: không lấn vai SNNMT/SXD, mọi câu chữ về cấp phép thăm dò/khai thác/đóng cửa mỏ ở thế "phối hợp/tham gia ý kiến"; **từ 15/9/2026: SCT thẩm định, trình Chủ tịch UBND tỉnh** (không viết "Sở Công Thương cấp giấy phép"); chưa có Quyết định phân công của UBND tỉnh thì dùng cụm "cơ quan chuyên môn được UBND tỉnh giao QLNN về địa chất, khoáng sản" và dẫn NQ 66.25 để đề xuất.
4. **Câu ranh giới trách nhiệm** trong biên bản, báo cáo kiểm tra: doanh nghiệp chịu trách nhiệm về tính chính xác của hồ sơ, số liệu cung cấp; kết quả kiểm tra không thay thế nghĩa vụ chấp hành pháp luật của doanh nghiệp.
5. **Mọi nội dung xuất ra không dùng ký hiệu markdown**; file docx TNR 14pt, tên file `YYYY.MM.DD. Tên đầy đủ có dấu.docx`.

## X. CÂY THƯ MỤC

```
references/   01 khung pháp lý + GATE · 02 phân vai · 03 phân nhóm + thẩm quyền
              04 KH quản lý rủi ro · 05 KTAT + huấn luyện · 06 chế biến
              07 nghĩa vụ DN + kiểm soát trữ lượng · 08 kiểm tra xử phạt
              09 chỉ đạo của tỉnh · 10 dữ liệu mỏ · 11 liên kết plugin
              12 khoáng sản trong thẩm định dự án/CCN · 13 báo cáo năm + số liệu 2025
              14 thống kê - kê khai - kiểm soát sản lượng + báo cáo định kỳ (CV 5141)
              15 nguồn thu đóng góp KS trong đầu tư công (QĐ 2390/2026)
              16 THU HỒI KHOÁNG SẢN — trục chung: 5 trường hợp Điều 75, thẩm quyền,
                 hai luồng hồ sơ Điều 97/98, trình tự - thời hạn, nghĩa vụ Điều 76,
                 bộ mẫu Phụ lục III TT 36/2025, 7 bẫy
              17 nạo vét lòng hồ thuỷ điện kết hợp thu hồi cát, sỏi (CV 216/ATMT-ATĐ,
                 CV 2419/ĐCKS-PCKS, NĐ 62/2025, NĐ 67/2018 sửa bởi NĐ 40/2023)
              18 thu hồi đất đá thải mỏ, quặng đuôi, KS đi kèm trong mỏ đang hoạt động
                 (Điều 97 NĐ 193, khoản 9 Điều 4 Luật 147/2025, tiền cấp quyền)
              19 TOÀN VĂN Phụ lục III TT 36/2025 (sửa bởi TT 04/2026): 7 mẫu hồ sơ
                 thu hồi 01 · 02 · 03 · 03a · 04 · 05 · 06 + 05 bản vẽ bắt buộc
              20 biên bản thanh tra/kiểm tra — kinh nghiệm từ mẫu thật BB 13A/BB-ĐTT72
                 (Thanh tra tỉnh, vụ Mông Sơn) + checklist đón thanh tra tỉnh
              23 NQ 66.25/2026/NQ-CP (04/9/2026): chuyển QLNN địa chất, khoáng sản, KCN
                 về Công Thương từ 15/9/2026 — thẻ văn bản, 7 điều, chuyển tiếp Điều 4,
                 phụ lục 74 VBQPPL, ma trận trước/sau, checklist tiếp nhận, hành văn
              21 HỘI ĐỒNG THẨM ĐỊNH ĐỀ ÁN THĂM DÒ (QĐ 777/QĐ-UBND) — vai ủy viên SCT:
                 phân vai Hội đồng, 4 trục nội dung Phiếu, 6 lỗi kỹ thuật lặp lại,
                 4 vụ thực tế, kỹ thuật xử lý hồ sơ đến (giải nén, OCR, tính diện tích)
              22 xác minh kiến nghị lấn chiếm ranh giới mỏ giáp ranh — mẫu chuẩn vụ
                 Đại Đồng Tiến 8/2026: dòng thời gian 18 ngày, phương pháp GPS VN2000
                 + đối chiếu 3 lớp, khuôn biên bản + báo cáo, 7 bài học, câu mẫu SCT
              24 CHỦ TRƯƠNG - CHIẾN LƯỢC cấp trên (NQ 10-NQ/TW, NQ 88/NQ-CP, QĐ 334/QĐ-TTg,
                 QĐ 154/QĐ-TTg lịch sử): khi nào dẫn - khi nào không, thứ tự căn cứ,
                 2 nghĩa vụ thường xuyên của tỉnh (kinh phí bảo vệ KS chưa khai thác;
                 báo cáo trước 31/12), mốc hạn 2025/2030, định hướng nêu tên Lào Cai
                 (đồng, sắt Quý Xa, đất hiếm, apatit, đá hoa trắng, VLXDTT), 3 loại
                 dự trữ KS quốc gia của tỉnh, 8 anti-error
              25 CHỈ THỊ 17/CT-UBND 09/10/2026 (Chủ tịch UBND tỉnh): 15 nhiệm vụ giao Sở,
                 nhiệm vụ các sở, xã, DN; chế độ báo cáo 10/7 – 15/12; thay Chỉ thị hai
                 tỉnh cũ; kèm việc tuần 02–09/10/2026: thu hồi KS KCN Phú Xuân (6452/SCT-KS),
                 QĐ 3676 mỏ apatit Tam Đỉnh – Làng Phúng, danh sách 8 đơn vị apatit,
                 tọa đàm Luật ĐC&KS 13/10, Phòng QLKS ký hiệu /SCT-KS
              26 KỲ CẬP NHẬT 17/11/2026: thông báo kế hoạch thăm dò sau cấp phép (điểm d k2
                 Đ47, k3 Đ52 Luật ĐC&KS; CV 7461/SCT-KS mẫu hướng dẫn DN; Phiếu chuyển
                 VPUBND → Sở chủ trì); dự thảo TT xuất khẩu KS (9418/BCT-CN; UBND tỉnh báo
                 cáo năm trước 31/01 — dự thảo); TT 59/2026/TT-BCT; HĐ thăm dò QĐ 777 còn
                 dùng 16/11; Kế hoạch đấu giá 2026 (7583/SCT-KS, TTr 7595/TTr-SCT 12/11)
              27 QĐ 95/2026/QĐ-UBND 29/10/2026 (hiệu lực 08/11/2026; bãi bỏ QĐ 09/2022 Lào Cai,
                 QĐ 21/2022, 21/2023 Yên Bái): phòng, chống thiên tai ở khu khai thác khoáng sản
                 (k2 Đ3: bãi thải, hồ thải, thoát nước mỏ), khu công nghiệp, công trình điện lực;
                 Sở NN&MT đầu mối; Sở Công Thương theo k3 Đ7, không thêm hồ sơ thủ tục
              28 KỲ CẬP NHẬT 24/11/2026: thẩm quyền thẩm định BCNCKT, nghiệm thu, an toàn mỏ nhóm II, III
                 CHƯA rõ (676/ĐCKS-PCKT ↔ 15222/BXD-TCCB; 11862/UBND-KT giao Sở tự hỏi Bộ — 7886/SCT-KS);
                 Kế hoạch đấu giá 2026 đợt 3 QĐ 4309/QĐ-UBND 18/11 (felspat Thái Niên); mẫu lấy ý kiến khu
                 vực đấu giá (7583/SCT-KS, Phòng QLCN cho ý kiến CCN + nổ mìn); lựa chọn tổ chức cấp GP khai
                 thác khu vực không đấu giá (k3 Đ59a NĐ 193 — TB 7849/TB-SCT); bỏ mẫu công nghệ k5 Đ18 TT 59
                 (7853/SCT-KS); lấy ý kiến Cục Hàng hải cát sỏi sông Hồng; khoáng sản trong thẩm định chủ
                 trương đầu tư (NĐ 96/2026); góp ý 03 TT kỹ thuật thăm dò hạn 30/11; Sảng Pả hạn 30/11
              29 RANH GIỚI 123 khu vực quy hoạch khoáng sản nhóm I (KMZ 25/11/2026, 09 sơ đồ):
                 tệp, cách dùng (rà chồng lấn dự án, CCN, khu đấu giá), 10 khu vực lệch Phụ lục VI
              31 THÔNG TƯ 54/2026/TT-BCT (15/9/2026): khai thác, khai thác tận thu, thu hồi khoáng sản — Điều 16
                 (báo cáo trước 15/02), Điều 22 + Phụ lục IV (mẫu 01–05 thu hồi; mẫu 02 chép lại), Điều 24 chuyển tiếp;
                 đối chiếu với Phụ lục III TT 36/2025 (lịch sử); vụ mẫu KCN Minh Quân mở rộng 01/12/2026
              32 KỲ CẬP NHẬT 01/12/2026: NĐ 419/2026/NĐ-CP xử phạt khoáng sản (hiệu lực 15/01/2027, GĐ Sở
                 phạt đến 800 triệu); HĐ thẩm định đề án thăm dò QĐ 4167/QĐ-UBND 05/11/2026 thay QĐ 777, SCT thường
                 trực, checklist đề án cát sỏi; đấu giá 02 khu nhóm II (Suối Giàng 2, Suối Lóp; điểm c k8 Đ24 Luật
                 Đầu tư) + ý kiến SNNMT 08 khu VLXDTT (Thượng Hà thiếu chỉ tiêu đất); hồ sơ đăng ký đấu giá Đ146;
                 mẫu lấy ý kiến cấp GP khai thác (bỏ "coi như đồng ý" — k26 Đ2 NĐ 21); nghĩa vụ sau cấp phép theo
                 TT 54 (4/GP-BCT); nhóm IV TT 54 Đ4–7; đóng cửa mỏ (Thuế tỉnh, mẫu Cục ĐCKS); sạt trượt vượt ranh
                 giới; KL 708/KL-TTCP lưu huỳnh Sin Quyền; dự thảo QĐ tỷ lệ khoáng sản nguyên khai (758/BC-STP)
              30 DỰ THẢO trình phê duyệt điều chỉnh Quy hoạch khoáng sản nhóm I (bản 10/2026, chưa ký) —
                 bản trỏ: phần Lào Cai của 06 Phụ lục (trữ lượng, thăm dò, khai thác, chế biến, tọa độ
                 149 khu vực, 1.433 điểm) nằm ở quy-hoach-ct-vn reference 16
mau-van-ban/  01 CV hướng dẫn - đôn đốc DN · 02 KH + biên bản kiểm tra + BB làm việc chốt kết quả
              03 BC kết quả kiểm tra + tham mưu đình chỉ
              04 tham mưu phê duyệt KH rủi ro hầm lò + GCN KTAT
              05 báo cáo định kỳ + CV phối hợp liên ngành
              06 ý kiến khoáng sản trong thẩm định dự án + xử lý chồng lấn
              07 bộ mẫu thu hồi cát sỏi lòng hồ thuỷ điện (CV hướng dẫn chủ đập,
                 bản đăng ký mẫu 02, CV trả hồ sơ - chỉ dẫn đúng cơ quan)
              08 bộ mẫu thu hồi đất đá thải mỏ (VB đề nghị mẫu 01, báo cáo mẫu 04,
                 yêu cầu bản đồ hiện trạng, VB SCT tham gia ý kiến, CV hướng dẫn DN)
              09 Phiếu đánh giá, nhận xét của ủy viên Hội đồng thẩm định Đề án thăm dò
                 (khung biểu mẫu + khung nội dung I.1/I.2/I.3 + câu chữ mẫu đã dùng)
checklists/   kiểm tra mỏ · hồ sơ pháp lý mỏ · hồ sơ thu hồi khoáng sản
vi-du-thuc-te/ 10 văn bản thật về thu hồi KS — xem 00-MUC-LUC.md
du-lieu/      4 file CSV ảnh chụp dữ liệu giấy phép (mới nhất 03/9/2026, kèm bản gốc .xls), theo dõi pháp lý; KMZ gốc + CSV + bảng Word
              ranh giới 123 khu vực quy hoạch khoáng sản nhóm I (ref 29)
van-ban-goc/  27 văn bản nguồn đã đối chiếu (gồm CV 5141, CV 6795 của SNNMT,
              BB 13A/BB-ĐTT72 của Thanh tra tỉnh và bộ 4 văn bản vụ Đại Đồng Tiến:
              CV 28/CV-ĐĐT, CV 8129/UBND-KT, BB thực địa 21/8/2026, BC 904/BC-SNNMT
              — bản scan/ký số, phải render ảnh để đọc số, ngày)
```
