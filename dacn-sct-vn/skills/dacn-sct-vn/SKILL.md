---
name: dacn-sct-vn
description: "DANH MỤC DỰ ÁN CÔNG NGHIỆP phục vụ MỤC TIÊU TĂNG TRƯỞNG tỉnh Lào Cai theo NQ 169/NQ-CP 27/6/2026. Kích hoạt: tăng trưởng, IIP, GRDP, GTSXCN, giá trị sản xuất, dự án động lực, điểm nghẽn, điện thương phẩm, XNK, bán lẻ, Thống kê tỉnh, Sở Tài chính rà soát SXKD, công nghệ chiến lược, Bài toán lớn số 2. Nghiệp vụ: (1) 09 chỉ tiêu SCT chủ trì + phối hợp; (2) dự án động lực; (3) SXCN hằng tháng, cảnh báo SP hụt; (4) điểm nghẽn; (5) báo cáo trước ngày 20; (6) kịch bản; (7) KCN, KKT cửa khẩu; (8) chênh lệch với Thống kê tỉnh; (9) KTXH cả năm 2026, KH 2027 (ref 20); (10) dự án SXCN hoàn thành 2026; (11) QĐ 21/2026/QĐ-TTg, Bài toán lớn số 2; (12) hợp tác Trung Quốc; (13) khuyến công 2026-2030 (ref 14, 18); (14) SXKD 37 + 41 DN theo CV 10349 (ref 15); (15) TÍNH GTSX, TĂNG TRƯỞNG: 940 đơn vị + 595 công trình Sở Tài chính rà soát quý IV/2026 (CV 10210), ước GTSXCN cả năm, quý IV cần đạt, đóng góp GRDP, độ phủ, dữ liệu nền Yên Bái, Lào Cai 2025 (ref 17, tinh_tang_truong.py). Từ khóa: Tằng Loỏng, Quý Xa, thủy điện."
---

# dacn-sct-vn — Quản lý dự án công nghiệp phục vụ mục tiêu tăng trưởng (Sở Công Thương Lào Cai)

> **Tra văn bản gốc (Bạn chốt 09/10/2026, áp dụng mọi plugin):** đọc `van-ban-goc/00-DANH-MUC-CHUNG.md` và chạy `python3 scripts/tim_van_ban.py "<số hiệu hoặc cụm từ>"` TRƯỚC khi kết luận văn bản nào chưa có trong kho. Văn bản đã có trong danh mục thì phải mở toàn văn `.txt` cùng tên đặt cạnh bản gốc để trích; cấm trả lời "không có tài liệu", "chưa có trong gói", "không mở được toàn văn", "tra mạng khi cần nguyên văn". Khi Bạn gửi văn bản quy phạm pháp luật trong phiên: (a) đọc số, ngày, cơ quan, người ký bằng script (GATE), không đọc bằng mắt; (b) đặt tên `YYYY.MM.DD-SỐ.KÝ.HIỆU-Tên-trích-yếu-ngắn`, giữ nguyên định dạng gốc; (c) lưu vào `van-ban-goc/` của plugin chủ theo lĩnh vực, không nhân bản sang plugin khác; (d) sinh `.txt` bằng `scripts/trich_chu_van_ban_goc.py`; (e) chạy `scripts/build_so_cai_van_ban_goc.py` ở gốc kho để cập nhật danh mục; (f) cập nhật reference tóm tắt + CHANGELOG; (g) push, mở PR. Phiên không có quyền ghi kho thì nói ngay ở câu đầu và hướng dẫn Bạn dùng Hộp thư nạp kho `_inbox/` trên GitHub (`_inbox/README.md`, 6 bước), không được chỉ tóm tắt rồi bỏ qua tệp.

> **Lấy toàn văn văn bản quy phạm pháp luật từ thuvienphapluat.vn — TỰ ĐỘNG, không chờ Bạn nhắc (Bạn chốt 27/11/2026; quy trình đã chạy được 26/11/2026; áp dụng mọi plugin):** cần toàn văn một luật, nghị định, thông tư, quyết định… mà MCP `sct-tra-cuu` (`tra_phap_luat`, `tra_van_ban`, `tra_reference`) và `scripts/tim_van_ban.py` đều không có (thường là văn bản ngoài lĩnh vực công thương, vd Nghị định 335/2025/NĐ-CP về đánh giá công chức) thì tự lấy qua trình duyệt trên máy Bạn, không hỏi lại: (1) WebSearch chỉ dùng để tìm đường dẫn trang văn bản trên thuvienphapluat.vn (bản tóm tắt của báo không thay được toàn văn); WebFetch bị chặn ở thuvienphapluat.vn, luatnguyen, congbao.chinhphu.vn — không thử lại, không vòng qua bằng curl; (2) nạp công cụ Claude in Chrome trong MỘT lần ToolSearch (`list_connected_browsers`, `select_browser`, `tabs_context_mcp`, `tabs_create_mcp`, `navigate`, `get_page_text`, `javascript_tool`, `computer`, `tabs_close_mcp`); máy có 2 Chrome kết nối thì `select_browser` trước, Bạn không chỉ định thì chọn Browser 1; Chrome không kết nối thì làm y các bước bằng trình duyệt tích hợp của ứng dụng Claude; (3) mở tab mới (`tabs_context_mcp` createIfEmpty) → `navigate` tới trang văn bản → `get_page_text`; (4) `get_page_text` cắt ở 50.000 ký tự nên thường mất Phụ lục, mẫu biểu ở cuối — đây là giới hạn công cụ, KHÔNG phải trang chặn, không vội kết luận phải đăng nhập; lấy phần còn thiếu bằng `javascript_tool`: đọc `document.body.innerText`, cắt từ mốc (vd `lastIndexOf('PHỤ LỤC II')`), chuẩn hóa bớt xuống dòng và chuỗi dấu chấm, gán vào biến `window.__vb` rồi trả từng khúc khoảng 1.000–1.600 ký tự, ghép đủ đến hết văn bản; (5) trang đòi đăng nhập: tài khoản cơ quan đã lưu sẵn trong Chrome, chỉ bấm nút Đăng nhập, KHÔNG BAO GIỜ gõ mật khẩu; tài khoản dùng chung tối đa 5 người — hiện cảnh báo "có 1 người khác bị Đăng xuất" thì bấm Đồng ý luôn, không hỏi Bạn (quy tắc cơ quan: nhiều người đăng nhập thì ưu tiên người đăng nhập sau, người đang làm; người đăng nhập trước thường lấy văn bản xong để treo — Bạn chốt 27/11/2026); (6) lấy xong đóng tab (`tabs_close_mcp`); (7) đối chiếu số, ngày, cơ quan ban hành, trích yếu trên trang với văn bản cần tìm (số trùng khác năm là văn bản khác: 303/2025 ≠ 303/2026); (8) lưu vào kho để lần sau không phải lấy lại: tệp `.txt` toàn văn đặt tên `YYYY.MM.DD-SỐ.KÝ.HIỆU-Tên-trích-yếu-ngắn.txt`, dòng đầu ghi "Nguồn: thuvienphapluat.vn, lấy ngày dd/mm/yyyy", vào `van-ban-goc/` của plugin chủ theo lĩnh vực (ngoài mọi lĩnh vực → `vbhc-vn`), chạy `scripts/build_so_cai_van_ban_goc.py`, push, mở PR và merge; phiên không có quyền ghi kho thì vẫn giao tệp và hướng dẫn Bạn nạp qua Hộp thư `_inbox/`; (8b) VĂN BẢN DÀI (Bạn chốt 27/11/2026, đã chạy được): `javascript_tool` chỉ trả khoảng 1.100 ký tự mỗi lần, `get_page_text` 50.000 ký tự, máy ảo đám mây bị thuvienphapluat, luatvietnam chặn, nút "Tải về" không ra tệp đọc được — nên chuyển qua Google Docs: (i) trong trang thuvienphapluat dùng `javascript_tool` `fetch` (credentials include) các trang văn bản cần lấy, lấy chữ phần tử `.content1` (đổi `br`, `p`, `tr` thành xuống dòng), nối nhiều văn bản vào một chuỗi có dòng phân cách `=====VANBAN <số hiệu> =====`, đặt vào một `textarea`, chọn hết rồi `computer` phím ctrl+c; (ii) tạo Google Docs bằng `mcp__Google_Drive__create_file` (mimeType document) trong thư mục Drive "Văn bản QPPL tải từ thuvienphapluat" (id 1fgC7yr2I49TH7Te6Mu8KL--V-p7R8fwJ), mở tài liệu trong Chrome, bấm vào thân rồi ctrl+shift+v; (iii) chờ khoảng 10 giây, `mcp__Google_Drive__download_file_content` exportMimeType text/plain — tệp tự lưu vào máy ảo, tách theo dòng phân cách; tài liệu giữ lại trong thư mục Drive cho Bạn; (9) Bạn cần file thì dựng Word: Times New Roman 13, lề trên, dưới 2 cm, trái 3 cm, phải 2 cm; Chương, Mục, tiêu đề in đậm căn giữa; "Điều n." in đậm; soi bản PDF kiểm tra trang trắng rồi mới giao. Chỉ khi cả Chrome lẫn trình duyệt tích hợp không kết nối được, hoặc trang không có văn bản, mới báo Bạn tải bổ sung.

Plugin giúp Phòng Quản lý Công nghiệp tham mưu Giám đốc Sở **điều hành theo chỉ tiêu**: gắn từng dự án công nghiệp trên địa bàn với chỉ tiêu tăng trưởng được giao, theo dõi tiến độ, cảnh báo sớm và soạn văn bản tham mưu.

Khác biệt với các plugin khác trong hệ sinh thái: `kccn-sct-vn` quản lý **thủ tục** thành lập KCN/CCN; `qlks-sct-vn`, `hc-sct-vn`, `tkm-sct-vn`... quản lý **chuyên ngành**. Plugin này quản lý **kết quả đầu ra và đóng góp tăng trưởng** của toàn bộ dự án công nghiệp, bất kể dự án thuộc lĩnh vực nào.

---

## I. KHI NÀO DÙNG PLUGIN NÀY

Kích hoạt khi xử lý bất kỳ việc nào sau đây:

1. **Tra chỉ tiêu tăng trưởng được giao**: chỉ tiêu nào Sở Công Thương chủ trì, chỉ tiêu nào phối hợp, mục tiêu năm 2026, mục tiêu giai đoạn 2026-2030, cơ quan phối hợp → reference `02`.
2. **Lập/cập nhật danh mục dự án động lực tăng trưởng**, xếp nhóm ưu tiên, gắn dự án với chỉ tiêu, ước tính đóng góp → reference `03` + `du-lieu/schema-du-an.json` + script `theo_doi_du_an.py`. Mỗi khi nhận được **quyết định chấp thuận chủ trương đầu tư hoặc quyết định điều chỉnh CTĐT** của một dự án công nghiệp (kể cả dự án thứ cấp trong KCN, CCN): chạy GATE đọc PDF ký số → thêm hoặc cập nhật bản ghi trong `du-lieu/danh-muc-du-an.json`, để trống các trường quy mô chưa có bản gốc thay vì suy đoán.
3. **Phân tích số liệu sản xuất công nghiệp hằng tháng** (file theo dõi 42 nhóm sản phẩm chủ yếu): tính % kế hoạch năm, so tháng trước, so cùng kỳ, lũy kế, lọc sản phẩm hụt tiến độ → reference `04` + script `phan_tich_thang.py`.
4. **Nhận diện điểm nghẽn và đề xuất tháo gỡ** cho dự án chậm tiến độ: GPMB, quy hoạch, chủ trương đầu tư, đất đai, GPXD, môi trường, PCCC, nghĩa vụ tài chính → reference `06` + checklist `checklist-ra-soat-diem-nghen.md`.
5. **Soạn báo cáo định kỳ NQ 169** gửi Sở Tài chính trước ngày 20 của kỳ báo cáo, lồng ghép báo cáo NQ 01/NQ-CP → `mau-van-ban/01` + `05`.
6. **Xây dựng kịch bản tăng trưởng, dự báo khả năng hoàn thành**, giải trình chỉ tiêu có nguy cơ không đạt → reference `07`.
7. **Tổng hợp số liệu KCN, Khu kinh tế cửa khẩu** (GTSXCN, kim ngạch XNK qua cửa khẩu, thu phí hạ tầng cửa khẩu, dự án mới đi vào hoạt động) → reference `08` + `du-lieu/gtsxcn-kcn-kkt-2027.json`.
8. **Trả lời chất vấn, giải trình chênh lệch số liệu** giữa số liệu chuyên ngành của Sở và số liệu Thống kê tỉnh → reference `04` mục V + `05` mục IV.
9. **Tra số liệu kinh tế - xã hội chính thức của Thống kê tỉnh** (GRDP, IIP, sản phẩm chủ yếu, tiêu thụ - tồn kho, XNK, bán lẻ, vốn đầu tư, doanh nghiệp) và bảng đối chiếu kết quả ↔ mục tiêu NQ 169: **mốc mới nhất ƯỚC CẢ NĂM 2026 + chỉ tiêu 2027 → reference `20`** (dự thảo Báo cáo KTXH kèm TTr 1451-TTr/ĐU ngày 25/11/2026; đọc mục VI cảnh báo trước khi trích); mốc 9 tháng → reference `12` (BC 998/BC-TKT ngày 30/9/2026, BC 432-BC/ĐU ngày 16/9/2026, báo cáo giao ban tháng 10 của Sở; hai nguồn lệch nhau về GRDP và cơ cấu — đọc mục I trước khi trích); mốc 6 tháng → reference `09`.
10. **Tra danh mục dự án SXCN dự kiến hoàn thành, đưa vào sản xuất năm 2026** (05 nhóm a-đ: chế biến, khoáng sản, KCN, CCN, năng lượng): tên dự án, chủ đầu tư, công suất, mốc tiến độ, đóng góp dự kiến, cơ quan chủ trì đôn đốc; danh sách đầu mối để soạn công văn đôn đốc → reference `10` + `du-lieu/du-an-hoan-thanh-2026.json`.
11. **Tra Danh mục công nghệ chiến lược, sản phẩm công nghệ chiến lược (QĐ 21/2026/QĐ-TTg, thay QĐ 1131) và Bài toán lớn số 2** (khai thác - tinh chế nguyên liệu chiến lược; TB 78/TB-UBND, CV 7698, CV 8652; Kế hoạch UBND tỉnh bản trình ký 04/10/2026: 7 mục theo mẫu KH 467/KH-UBND, 06 nội dung, Phụ lục I 12 dòng nhiệm vụ, Phụ lục II 14 dự án, căn cứ 4 nhóm + CV 9958/UBND-NC; diễn biến TTr 5728/TTr-SCT 15/9 → CV 9958 30/9) → reference `11`.
12. **Cung cấp thông tin thế mạnh công nghiệp của tỉnh và đề xuất hợp tác với Trung Quốc** (phục vụ lãnh đạo tỉnh đi công tác, tiếp đoàn, xúc tiến đầu tư): khung 12 mục đã dùng cho công văn gửi Sở Ngoại vụ ngày 07/10/2026 theo Văn bản 10073/UBND-NC; QĐ 453/QĐ-TTg ngày 18/3/2026 (cửa khẩu thông minh Kim Thành, Bản Vược), QĐ 1620/QĐ-TTg ngày 20/12/2024; quy ước **không nêu tên riêng doanh nghiệp**, không đưa đất hiếm vào đề xuất hợp tác → reference `13`.

13. **Theo dõi, nắm bắt tình hình SXKD doanh nghiệp hằng tháng theo CV 10349/UBND-KT ngày 09/10/2026** (Chủ tịch UBND tỉnh): Sở chủ trì **37 DN công nghiệp + 41 DN thương mại** theo Phụ lục; gửi **Thống kê tỉnh và Sở Tài chính trước ngày 10 hằng tháng** thông tin tóm tắt (DN biến động lớn, nguyên nhân, vướng mắc, đã xử lý, đề xuất); không phát sinh TTHC, ưu tiên CSDL sẵn có; đề xuất bổ sung danh sách → reference `15`. Khác với báo cáo chỉ tiêu NQ 169 trước ngày 20 (reference `05` mục 0).
14. **Khuyến công 2026–2030 và Đề án cụm liên kết ngành** (TB 504/TB-CN 08/10/2026; TT 66/2026/TT-BCT; TT 139/2026/TT-BTC) → reference `14`.
15. **Tính giá trị sản xuất, tăng trưởng kinh tế tỉnh** (MỚI 03/11/2026) → reference `17` + `scripts/tinh_tang_truong.py`:
    - Số liệu **Sở Tài chính rà soát SXKD, đầu tư, xây dựng quý IV và cả năm 2026** (theo Văn bản 10210/UBND-TH ngày 07/10/2026; chốt 26/10/2026; báo cáo chưa có số): 940 đơn vị SXKD, 595 công trình, 46 trọng điểm — `du-lieu/sxkd-tang-truong/2026-10-26-stc-quy-iv.json`. Công nghiệp 202 đơn vị, ước QIV **7.358,80 tỷ** / tổng 22.253,14 tỷ. Kỳ mới: `scripts/nap_sxkd_stc.py <Excel> --ky YYYY-MM-DD --ra …` (tự ẩn danh hộ kinh doanh).
    - Lệnh: `tong-hop` (tự kiểm khớp lời văn báo cáo) · `cong-nghiep` (ngành cấp 1 B/C/D/E, nhóm sản phẩm, top N) · `do-phu` (danh sách chỉ phủ ≈ 1/3 GTSXCN 9 tháng; **vắng 20/37 DN** CV 10349 — Đức Giang, DAP, phốt pho, Việt Trung, xi măng, Thác Bà…) · `uoc-nam` (GTSXCN cả năm, **QIV cần đạt** để đạt mục tiêu) · `dong-gop` (điểm % đóng góp GRDP, tốc độ khu vực CN-XD cần đạt) · `quy-doi` (giá so sánh, VA) · `nen-2025`.
    - **Dữ liệu nền 2025** trước sáp nhập (đã ẩn danh): Yên Bái cũ 31/5/2025 — GTSXCN giá SS 2010 2020–2025, năng lực sản xuất theo sản phẩm, 03 KCN, CCN, 18 dự án FDI, dự án cấp mới 2024–2025, thủy điện, QHĐ VIII, mỏ, thương mại (`du-lieu/nen-2025/yen-bai-31-05-2025/`); Lào Cai cũ 6/2025 — dự án 03 KCN, quy hoạch KCN/CCN, khai thác chế biến khoáng sản, 130 dự án thủy điện 1.577,55 MW, hạ tầng thương mại (`du-lieu/nen-2025/lao-cai-phu-bieu-06-2025/`).
    - Kết quả công cụ luôn gắn nhãn **[ƯỚC]**; số chính thức là của Thống kê tỉnh. Số Sở Tài chính là doanh thu/giá trị **giá hiện hành** xã báo cáo — **không** dùng thay GTSXCN.

**KHÔNG dùng plugin này** để: làm thủ tục thành lập CCN (dùng `kccn-sct-vn`), cấp phép chuyên ngành (dùng plugin lĩnh vực tương ứng), soạn định dạng file .docx (dùng `vbhc-vn`).

---

## II. QUY TRÌNH CHUẨN (bắt buộc)

- **Bước 1 — GATE SỐ LIỆU.** Chỉ tiêu **mục tiêu** (giao tại NQ 169 và Phụ lục Công văn UBND tỉnh) là số **TĨNH, đã chốt** → tra reference `02`, dùng trực tiếp.
  Số liệu **thực hiện** (sản lượng, IIP, kim ngạch, tiến độ dự án, lấp đầy, GPMB) là số **ĐỘNG** → **TUYỆT ĐỐI KHÔNG lấy từ trí nhớ và không lấy từ reference cũ**. Phải: (a) Bạn cung cấp file kỳ mới nhất, hoặc (b) đọc từ file gốc trên đĩa bằng script, hoặc (c) dừng lại và hỏi Bạn. Riêng reference `09` là **ảnh chụp số liệu có kỳ chốt rõ (6 tháng đầu năm 2026, BC 615/BC-TKT)** — được dùng làm mốc so sánh và trích dẫn kèm nguồn - kỳ; không dùng làm số của kỳ báo cáo mới hơn.
  Reference `20` là **số ước cả năm 2026 và chỉ tiêu 2027** (mốc mới nhất từ 26/11/2026); reference `12` là **ảnh chụp số 9 tháng năm 2026** (thay ref `09` khi so sánh); hai nguồn tỉnh và Thống kê lệch nhau — không trộn trong một văn bản.
  Riêng reference `10` là **danh mục dự kiến, KHÔNG có số/ngày văn bản** — dùng để biết *ai làm gì, hạn nào*, tuyệt đối không viện dẫn dưới dạng "theo Văn bản số ... ngày ..." và không tính đóng góp dự kiến vào kết quả kỳ báo cáo khi chưa có xác nhận dự án đã vận hành thực tế.
- **Bước 2 — Xác minh chuyên môn** tại reference tương ứng: đúng chỉ tiêu, đúng cơ quan chủ trì/phối hợp, đúng phương pháp tính, đúng kỳ báo cáo.
- **Bước 3 — Đối chiếu chéo** với plugin lĩnh vực (`kccn-sct-vn`, `qlks-sct-vn`, `quy-hoach-ct-vn`...) nếu nội dung chạm tới thủ tục hoặc quy hoạch.
- **Bước 4 — Soạn file .docx** bằng plugin `vbhc-vn` (thể thức NĐ 30/2020; ký hiệu SCT-CN; Lưu VT, CN theo lĩnh vực). Nếu có PDF văn bản đến → chạy GATE `vbhc-pdf-reader-vn` trước.
- **Bước 5 — GATE xuất file**: render soi ảnh từng trang trước khi giao.

### Bảng phân vai hệ sinh thái

| Plugin | Khi nào chuyển sang / phối hợp |
|---|---|
| `vbhc-vn` | Soạn MỌI file .docx — plugin này chỉ cấp nội dung |
| `vbhc-pdf-reader-vn` | Nhận PDF văn bản đến → đọc số/ngày/người ký từ file gốc |
| `kccn-sct-vn` | Thủ tục thành lập/mở rộng CCN, chấp thuận CTĐT KCN, tỷ lệ lấp đầy, tiến độ NQ 34-NQ/TU |
| `quy-hoach-ct-vn` | Đối chiếu dự án nguồn điện/lưới điện/mỏ với quy hoạch (QĐ 768, QĐ 866, QĐ 525) |
| `qlks-sct-vn` / `tkm-sct-vn` | Dự án khai thác, chế biến khoáng sản: sản lượng, thiết kế mỏ, đình chỉ |
| `hc-sct-vn` | Dự án hóa chất (phốt pho vàng, axit, phân bón, DAP/MAP) |
| `bvmt-sct-vn` | Chỉ tiêu 29, 30, 31 (XLNT KCN, tái sử dụng nước thải, cơ sở đạt quy chuẩn) |
| `xd-sct-vn` / `pccc-sct-vn` | Điểm nghẽn GPXD, nghiệm thu, PCCC của dự án trong KCN |
| `bpb-sct-vn` | Bài phát biểu của Lãnh đạo Sở về tăng trưởng công nghiệp |
| `sct-laocai-org-vn` | Xác định người ký, chuyên viên tham mưu, dòng Lưu VT |

---

## II-b. DÀN Ý VĂN BẢN DÀI (GATE 0b)

GATE 0 (kế hoạch soạn, ghi `ke-hoach-soan.txt`, không gửi duyệt) và GATE 0b (dàn ý) của `vbhc-vn` áp dụng cho plugin này (Bạn chốt 17/10/2026): lập dàn ý theo dàn ý mặc định dưới đây hoặc mẫu gần nhất trong kho, viết thân ngay, không gửi dàn ý xin duyệt trừ khi Bạn yêu cầu; khi giao file báo một dòng "Dàn ý theo mẫu …". Bảng đủ các loại: `vbhc-vn` `reference/dan-y-mac-dinh.md`.

| Loại | Dàn ý mặc định | Nguồn |
|---|---|---|
| Kế hoạch cấp tỉnh do Sở dự thảo (mẫu KH 427/KH-UBND) | I. Mục đích, yêu cầu · II. Quan điểm, phạm vi và mục tiêu · III. Nhiệm vụ chủ yếu · IV. Sản phẩm đầu ra · V. Nguồn lực thực hiện · VI. Tổ chức thực hiện · VII. Chế độ theo dõi, báo cáo · Phụ lục I phân công, Phụ lục II danh mục dự án | `scripts/bai-toan-lon-2/noi_dung_bt2.py` (Kế hoạch Bài toán lớn số 2 v11) |
| Báo cáo chuyên đề tăng trưởng | I. Căn cứ và mục tiêu · II. Kết quả đạt được · III. Tồn tại, nguyên nhân · IV. Giải pháp, kiến nghị | `kccn-sct-vn/.../mau-van-ban/04-bo-mau-bao-cao-ubnd.md` (báo cáo chuyên đề) |
| Đề án | Mở đầu: sự cần thiết, căn cứ · Thứ nhất: thực trạng · Thứ hai: quan điểm, mục tiêu, nhiệm vụ, giải pháp, nguồn lực, hiệu quả · Thứ ba: tổ chức thực hiện | Dự thảo Đề án 13 (`bvmt-sct-vn/.../van-ban-goc/knk-bdkh/`) |

## III. KHUNG PHÁP LÝ CỐT LÕI

Trục xương sống của công tác điều hành tăng trưởng (chi tiết reference `01`):

1. **Kết luận số 18-KL/TW của Trung ương** — định hướng mục tiêu tăng trưởng.
2. **Nghị quyết số 25/2026/QH16 của Quốc hội** — chỉ tiêu kinh tế - xã hội.
3. **Nghị quyết số 109/NQ-CP của Chính phủ**.
4. **Nghị quyết số 169/NQ-CP ngày 27/6/2026 của Chính phủ** — mục tiêu tăng trưởng của các địa phương năm 2026 và giai đoạn 2026-2030. **Đây là văn bản giao chỉ tiêu gốc.**
5. **Công văn số 7323/UBND-TH ngày 17/7/2026 của UBND tỉnh Lào Cai** — triển khai NQ 169 trên địa bàn; kèm Phụ lục phân công cơ quan chủ trì theo dõi, tổng hợp, đánh giá và báo cáo 32 chỉ tiêu. Người ký: Chủ tịch UBND tỉnh Nguyễn Tuấn Anh.
   > ✅ Số văn bản **7323** đã được đối chiếu bản gốc và xác nhận ngày 23/7/2026. (Con số 7325 xuất hiện trên trang Phụ lục của bản scan là lệch dấu đóng số, không dùng.)
6. **Nghị quyết số 01/NQ-CP** hằng năm — báo cáo NQ 169 được **lồng ghép** vào báo cáo NQ 01.
7. **Nghị quyết số 34-NQ/TU của Tỉnh ủy Lào Cai** — phát triển hạ tầng KCN/CCN, GPMB (theo dõi tại `kccn-sct-vn`).
8. **Quyết định 525/QĐ-UBND ngày 25/02/2026** — Quy hoạch tỉnh; **Quyết định 1382/QĐ-UBND ngày 23/4/2026** — Danh mục dự án thu hút đầu tư 2026-2030 (nguồn gốc của danh mục dự án tiềm năng).

---

## IV. CHỈ TIÊU SỞ CÔNG THƯƠNG CHỦ TRÌ — TRA NHANH

Bảng đầy đủ, kể cả chỉ tiêu phối hợp và các lưu ý về sai lệch giữa bản dự thảo và bản ký, xem reference `02`.

| TT | Chỉ tiêu | ĐVT | Giai đoạn 2026-2030 | Mục tiêu 2026 |
|---|---|---|---|---|
| 3 | Tốc độ tăng chỉ số sản xuất công nghiệp bình quân hằng năm (IIP) | % | >12 | 13 |
| 4 | Tỷ trọng công nghiệp chế biến, chế tạo trong GRDP | % | 13,8 | 11,8 |
| 5 | Giá trị tăng thêm ngành chế biến, chế tạo bình quân đầu người | USD | 685 | 415 |
| 6 | Tăng trưởng bình quân tổng mức bán lẻ hàng hoá và doanh thu dịch vụ tiêu dùng | % | 11,8 | 12,9 |
| 7 | Tăng trưởng giá trị kim ngạch xuất khẩu hàng hoá | % | 23 | 93,5 |
| 7c | — Nhóm nhiên liệu, khoáng sản | % | 20,11 | 18,18 |
| 8 | Tăng trưởng giá trị kim ngạch nhập khẩu hàng hoá | % | 27 | 108,3 |
| 15 | Tăng trưởng điện thương phẩm bình quân | % | >11 | 12,10 |
| 32 | Tỷ lệ doanh nghiệp công nghiệp áp dụng giải pháp sử dụng năng lượng tiết kiệm, hiệu quả | % | 62 | 50 |

**Chỉ tiêu Sở Công Thương phối hợp (không chủ trì nhưng chịu trách nhiệm cung cấp số liệu và giải pháp):** 1.2 khu vực công nghiệp và xây dựng; 9 công nghiệp văn hoá; 11 tổng vốn đầu tư toàn xã hội; 29 tỷ lệ KCN có hệ thống XLNT tập trung đạt chuẩn; 30 xử lý, tái sử dụng nước thải; 31 cơ sở SXKD đạt quy chuẩn môi trường.

---

## V. CÁC REFERENCE FILES

| File | Nội dung |
|---|---|
| `references/01-khung-phap-ly-tang-truong.md` | Chuỗi văn bản KL 18 → NQ 25/2026/QH16 → NQ 109 → NQ 169 → CV UBND tỉnh; trách nhiệm chung của sở chủ trì và sở phối hợp |
| `references/02-chi-tieu-nq169-sct.md` | **Bảng đầy đủ 32 chỉ tiêu**, tách rõ chủ trì/phối hợp; kết quả Quý I/2026 làm mốc (mốc 6 tháng → reference `09`; mốc 9 tháng mới nhất → reference `12`); các sai lệch giữa bản dự thảo Excel và bản ký |
| `references/03-danh-muc-du-an-dong-luc.md` | Khung phân nhóm dự án động lực, tiêu chí xếp hạng, trường dữ liệu bắt buộc, quy tắc gắn dự án ↔ chỉ tiêu |
| `references/04-phuong-phap-tinh-va-nguon-so-lieu.md` | Cách tính IIP, giá trị sản xuất giá so sánh 2010, điện thương phẩm, kim ngạch; nguồn số liệu và cơ chế đối chiếu với Thống kê tỉnh |
| `references/05-che-do-bao-cao.md` | Kỳ báo cáo, hạn trước ngày 20, đầu mối Sở Tài chính, cấu trúc nội dung bắt buộc, cách lồng ghép NQ 01/NQ-CP |
| `references/06-diem-nghen-va-thao-go.md` | 07 nhóm điểm nghẽn điển hình của dự án công nghiệp và hướng xử lý theo thẩm quyền |
| `references/07-kich-ban-tang-truong.md` | Phương pháp dựng kịch bản tháng/quý/năm, ngưỡng cảnh báo, mẫu giải trình chỉ tiêu có nguy cơ không đạt |
| `references/08-kcn-kkt-bql-khu-kinh-te.md` | **KCN và Khu kinh tế cửa khẩu do Ban Quản lý Khu kinh tế tỉnh quản lý (vùng Lào Cai cũ):** kết quả 2026, mục tiêu 2027 (GTSXCN, kim ngạch XNK, thu phí hạ tầng), 05 dây chuyền mới, mốc Bản Vược và Cửa khẩu thông minh, 05 điểm mâu thuẫn số liệu phải rà. Nguồn: KH 72/KH-BQL ngày 08/7/2026 |
| `references/09-so-lieu-ktxh-6-thang-2026.md` | **Mốc số liệu KTXH 6 tháng đầu năm 2026** (nguồn BC 615/BC-TKT ngày 30/6/2026 của Thống kê tỉnh): GRDP 9,01%; bảng đối chiếu 9 chỉ tiêu SCT chủ trì (IIP 9,12% — cảnh báo đỏ; bán lẻ 13,14% — vượt); IIP 4 ngành + 21 ngành cấp 2; sản phẩm chủ yếu tăng/giảm; tiêu thụ - tồn kho - lao động CBCT; XNK qua cửa khẩu; vốn đầu tư; dự án ngoài NN đang triển khai; 06 mâu thuẫn số liệu bản gốc |
| `references/11-cong-nghe-chien-luoc-qd21-2026-bai-toan-lon-2.md` | **QĐ 21/2026/QĐ-TTg** (30/4/2026, hiệu lực 01/7/2026, thay QĐ 1131): 10 nhóm công nghệ + toàn văn 30 sản phẩm công nghệ chiến lược, ánh xạ sản phẩm 17, 18, 20, 23, **25** với công nghiệp Lào Cai; QĐ 1493/QĐ-TTg (06/8/2026) Chương trình quốc gia đặc biệt về công nghệ chiến lược; **Bài toán lớn số 2** — chuỗi TB 78/CV 7698/CV 8652, 7 sản phẩm dự kiến, Kế hoạch UBND tỉnh bản trình ký 04/10/2026 (7 mục, 06 nội dung, 14 dự án, chỉ tiêu phấn đấu, căn cứ rút gọn), diễn biến TTr 5728 → CV 9958, những điểm Bạn chốt khi sửa |
| `references/10-du-an-hoan-thanh-2026.md` | **Danh mục dự án SXCN dự kiến hoàn thành, vận hành năm 2026** (nguồn: file tổng hợp Bạn cung cấp 03/9/2026, kỳ ghi Tháng 9/2026 — **không có số/ngày văn bản, xem GATE viện dẫn**): 08 dự án chế biến kèm đóng góp dự kiến; 04 nhóm khoáng sản (mỏ sắt Quý Xa 284 tỷ); 09 KCN; 14 lượt CCN; lưới điện, 04 thủy điện, cấp điện nông thôn. Tổng đóng góp cộng dồn được 655,6 tỷ đồng. Bảng gắn dự án ↔ chỉ tiêu NQ 169; 11 cảnh báo bản gốc |
| `references/12-so-lieu-ktxh-9-thang-2026.md` | **Mốc số liệu 9 tháng năm 2026** (mốc cả năm mới hơn ở ref `20`) (BC 998/BC-TKT ngày 30/9/2026; BC 432-BC/ĐU ngày 16/9/2026; báo cáo giao ban tháng 10 của Sở): bảng hai nguồn lệch nhau (GRDP 9,53% / 9,09%; công nghiệp - xây dựng 38,21% / 37,58%) và quy tắc dùng; số khớp các nguồn (GTSXCN 56.678 tỷ +9,9%; IIP +7,7%; XNK 2.993,05 triệu USD +34,83%; 12 KCN 3.306,18 ha lấp đầy 73,9%; 108 thủy điện 1.794,05 MW); IIP 4 ngành, sản phẩm tăng/giảm (hóa chất −19,01%); diễn biến dự án đã xác nhận (Quý Xa hoạt động lại 10/9/2026) và phần chưa xác nhận; 177 giấy phép khai thác; đối chiếu chỉ tiêu NQ 169 |
| `references/13-the-manh-cong-nghiep-hop-tac-trung-quoc.md` | **Tài liệu đối ngoại:** thế mạnh công nghiệp của tỉnh và đề xuất hợp tác với Trung Quốc — vụ việc Văn bản 10073/UBND-NC ngày 03/10/2026; 07 quy ước Bạn chốt 07/10/2026 (không nêu tên riêng doanh nghiệp; bản đầy đủ 12 mục; không chữ tím; đất hiếm không đưa vào đề xuất hợp tác); khung 12 mục; QĐ 453/QĐ-TTg ngày 18/3/2026 và QĐ 1620/QĐ-TTg ngày 20/12/2024 đã đối chiếu; các điểm phải xác nhận lại mỗi lần dùng |
| `references/14-khuyen-cong-2026-2030-tb504-cuc-cn-de-an-cum-lien-ket-nganh.md` | **(MỚI 10/10/2026) Khuyến công 2026–2030 và cụm liên kết ngành:** kết luận Cục trưởng Cục Công nghiệp tại Hội nghị khuyến công phía Bắc lần XX (**TB 504/TB-CN 08/10/2026**): năm đầu Chương trình KCQG 2026–2030 theo NĐ 235/2025, Cục Công nghiệp quản lý khuyến công; 05 nhiệm vụ (hoàn thành kế hoạch 2026, kế hoạch 2027 trọng tâm chế biến sâu – RISEP – chuyển đổi xanh, thể chế **TT 139/2026/TT-BTC 25/9/2026** và **TT 66/2026/TT-BCT 06/10/2026**, năng lực thực thi sau sắp xếp, đánh giá theo kết quả sau hỗ trợ); **Đề án cụm liên kết ngành CN chuyên môn hóa và tổ hợp CN quy mô lớn** (Bộ CT; Sở lấy ý kiến CV 6194/SCT-CN 01/10, BQLCKCN nhất trí 1505 08/10) — khung cho tổ hợp Tằng Loỏng, chuỗi đồng, apatit; việc tăng trưởng khác trong tuần (Chiến lược CN hóa chất 2035/2055 đang thu thập thông tin; gói thầu cấp điện Sơn Lương) |
| `references/15-cv10349-theo-doi-sxkd-doanh-nghiep-hang-thang.md` | **(MỚI 12/10/2026) Theo dõi, nắm bắt tình hình SXKD doanh nghiệp hằng tháng — CV 10349/UBND-KT ngày 09/10/2026** (Chủ tịch UBND tỉnh Nguyễn Tuấn Anh): yêu cầu chung (không phát sinh TTHC, ưu tiên CSDL sẵn có, chỉ gặp DN khi thật cần); nhiệm vụ Sở Công Thương (chủ trì DN công nghiệp, thương mại; nội dung theo dõi; xử lý vướng mắc); mốc **trước ngày 10** gửi Thống kê tỉnh + Sở Tài chính, Thống kê tỉnh tổng hợp trước ngày 12, cấp bách báo ngay; **danh sách 37 DN công nghiệp (kèm gợi ý theo dõi) + 41 DN thương mại**; DN trùng giữa các sở; lịch tháng ghép với báo cáo NQ 169; ⚠️ bản ký ghi UBND-KT, Phụ lục in UBND-TH |
| `references/16-phu-bieu-3-khoi-cong-khanh-thanh-2026-2027.md` | **(MỚI 01/11/2026) Phụ biểu dự án công nghiệp trọng điểm khởi công, khánh thành 11/2026 – hết 2027 (phần Phòng QLCN):** quy tắc cố định (SXCN là giá trị một năm khi hoạt động ổn định — Trưởng phòng chốt 01/11/2026; NSNN 2%; lao động 10 người/ha vùng Lào Cai cũ, 25 người/ha vùng Yên Bái cũ; số doanh nghiệp báo cáo chia 1,368); bảng từng KCN, CCN, 03 dự án QĐ 767, gạch men CRC Premier, 07 nhà máy chế biến — **mỗi số gắn nhãn [TC] nguồn tin cậy / [BC-DN] doanh nghiệp báo cáo / [BÁO] báo chí / [ƯỚC] Phòng ước**; ô còn thiếu và nơi tra. **Có số liệu thật thì sửa ngay reference này** (Bạn chốt 01/11/2026). |

| `references/17-tinh-gtsx-tang-truong-sxkd-quy-iv-2026-va-nen-2025.md` | **(MỚI 03/11/2026) Tính GTSX, tăng trưởng:** số liệu Sở Tài chính rà soát SXKD quý IV/2026 (chốt 26/10/2026; 940 đơn vị, 595 công trình; bảng theo khu vực, loại hình; 10 DN lớn nhất; tăng thêm 300,04 tỷ; vướng mắc; GATE viện dẫn bản chưa số); 4 điều phải biết (không phải GTSXCN, độ phủ ≈ 1/3, vắng 20/37 DN, dữ liệu bất thường); **công thức** ước cả năm, QIV cần đạt, đóng góp GRDP, quy đổi; quy trình tháng (trước 15 xã gửi Sở Tài chính); mục lục dữ liệu nền Yên Bái cũ 31/5/2025, Lào Cai cũ 6/2025 |
| `references/18-ky-cap-nhat-17-11-2026-khuyen-cong-dot-2-chu-truong-dau-tu.md` | **(MỚI 17/11/2026) Kỳ cập nhật:** **khuyến công địa phương 2026 đợt 2** — 709–716/TTXT-KC ngày 16/11/2026: 12 đề án ứng dụng máy móc, thiết bị tại 08 xã, cộng 1.690 triệu đồng (căn cứ KH 219/KH-UBND 13/5/2026, BC 6959/BC-SCT 26/10/2026, CV 7578/SCT-CN 12/11/2026), hồ sơ ký hợp đồng hạn 20/11/2026, đầu mối Trung tâm Xúc tiến đầu tư, Thương mại và Du lịch (Phòng Khuyến công và TKNL); **QĐ chủ trương đầu tư 16/11/2026** đã nạp sổ: CBCT-083 chế biến gỗ CCN Thịnh Hưng (4291/QĐ-UBND), NL-003 thủy điện Khe Mạng 16 MW (4294), NL-004 thủy điện Trung Chải 10,5 MW (4293); **ngưỡng xin chủ trương Tỉnh ủy** (≥ 500 tỷ BTV Tỉnh ủy; 300–<500 tỷ, ≥ 5 ha Thường trực Tỉnh ủy — dẫn lại từ Phiếu trình, chưa có bản gốc Quy chế 19-QC/TU); dự thảo thay QĐ 2756/QĐ-BCT về BĐKH, tăng trưởng xanh (7681/SCT-CN — chưa áp dụng) |
| `references/19-ky-cap-nhat-24-11-2026-y-kien-dieu-chinh-ctdt-nguon-nguyen-lieu.md` | **(MỚI 24/11/2026) Kỳ cập nhật:** khuôn văn bản phối hợp thẩm định điều chỉnh chủ trương đầu tư — phải nêu rõ **thống nhất / không thống nhất** (8269/STC-TĐ, TB 136/TB-VPUBND: không rõ quan điểm coi là thống nhất); khuôn ý kiến về **nguồn nguyên liệu khoáng sản** của dự án chế biến (giấy phép khai thác, thời hạn mỏ so với thời hạn dự án, Chỉ thị 38/CT-TTg) rút từ 843/TB-STC ngày 17/11/2026 (dự án chưa nạp sổ); dự án chậm 24 tháng sử dụng đất thuộc diện thu hồi trước khi đổi mục tiêu; ngưỡng xin chủ trương Đảng với dự án đầu tư công nhóm C (QĐ 4374/QĐ-UBND, TB 1283-TB/ĐU, NQ 1579-NQ/ĐU); việc lượt sau: 735/TTXT-KC (khuyến công 2027), QĐ 4202/QĐ-UBND 09/11/2026 danh mục dự án trọng điểm 2026–2030 |
| `references/20-so-lieu-uoc-ca-nam-2026-chi-tieu-2027.md` | **(MỚI 26/11/2026 — MỐC MỚI NHẤT) Ước cả năm 2026 và chỉ tiêu 2027** — dự thảo Báo cáo KTXH trình kỳ họp thứ 9 HĐND tỉnh kèm **TTr 1451-TTr/ĐU ngày 25/11/2026** (chuỗi TTr 1808/TTr-UBND 23/11, NQ 1617-NQ/ĐU 24/11, KL 436-KL/TU 09/11, 615/TT-VP 04/11, NQ 48/NQ-HĐND 09/12/2025, QĐ 2333/QĐ-UBND 12/12/2025): GRDP +10,1%; 06 vượt, 17 đạt, **01 không đạt là XNK (4.171 triệu USD, 67,9%)**; IIP 112% → KH 2027 112%; GTSXCN 79.252 → 85.171 tỷ; **XNK 2027: Sở đề xuất 4.800, tỉnh giữ 7.100 triệu USD**; CN - XD 37,48% → 39,80%; bán lẻ ước 110.000 tỷ; Quý Xa, Bến Đền, quế Bảo Thắng, axit điện tử, DCP - MAP, benzaldehyde; 109 thủy điện 1.799,05 MW, 86 dự án năng lượng; 5 cảnh báo số liệu (IIP tháng 12 phải +45%, XNK hai gốc so sánh) |
| `references/21-tb-1244-tb-tu-ket-luan-thuong-truc-tinh-uy-nganh-cong-thuong.md` | **(MỚI 01/12/2026) Thông báo 1244-TB/TU ngày 11/11/2026** — kết luận Thường trực Tỉnh ủy làm việc với Sở Công Thương (03/11/2026), phần ngoài khu, cụm công nghiệp (phần KCN, CCN ở kccn ref 57): hạn chế kèm số liệu chú thích (7/12 mỏ apatit hoạt động, 08/09 nhà máy tuyển sắt dừng, 16 dự án năng lượng 202,4 MW chưa khởi công, giải ngân 58%); nhiệm vụ (XNK 10 tỷ USD năm 2030, kiểm kê 172 giấy phép khai thác và số hóa quản lý khoáng sản trước 31/12/2026, Hồ Bốn 2, Lán Bò, 16 thôn bản trước 31/12/2026, cửa khẩu thông minh Kim Thành, giải ngân 100%); kiến nghị (XNK 2026 4.171 triệu USD và điều chỉnh chỉ tiêu, thanh tra 02 dự án, cát bão số 10, xe ô tô); lưu ý trích dẫn (không có phụ lục trong bản ký, thiếu ý (2)) |
| `references/22-cap-nhat-tu-van-ban-den-di-01-12-2026.md` | **(MỚI 01/12/2026) Kỳ cập nhật:** CTĐT **thủy điện Chu Linh 8,6 MW** (QĐ 4401/QĐ-UBND, TB 1283-TB/TU) và **Sim San 8,0 MW** (QĐ 4389/QĐ-UBND, TB 1289-TB/TU) ngày 25/11/2026 — đề xuất nạp NL-005, NL-006 (04 thủy điện có CTĐT tháng 11/2026: 43,1 MW, khoảng 1.557 tỷ đồng); khuôn ý kiến của Sở về **phương án cấp điện** của dự án ngoài KCN, CCN (7892/SCT-KH); khuôn ý kiến khi nội dung điều chỉnh không thuộc lĩnh vực Sở + thu hồi khoáng sản đất san lấp (7725/SCT-KH); dự án trạm trộn bê tông, nghiền cát đá xã Yên Bình — **Sở chưa trả lời 9028/STC-TĐ** (882/TB-STC); CTĐT cầu, đường Pha Long: không có gì mới |
| `references/23-nha-may-xi-mang-yen-bai-nang-cong-suat-800-nghin-tan-clinker.md` | **(MỚI 02/12/2026) Nhà máy xi măng Yên Bái, xã Yên Bình** — GCN đăng ký đầu tư điều chỉnh lần thứ nhất ngày 30/11/2026 (Sở Tài chính; mã dự án 2846412383): nâng lên **800.000 tấn clinker/năm, 910.000 tấn xi măng/năm**, phát điện nhiệt khí thải 4,0 MW tự dùng; 670 tỷ đồng (giai đoạn 2: 420,057 tỷ); khởi công Quý IV/2027, vận hành Quý IV/2028 → sổ **CBCT-084** (MR). Kết luận 447-KL/TU ngày 18/11/2026, Văn bản 12294/UBND-XD ngày 27/11/2026 (không bồi thường phần đầu tư nâng công suất khi thu hồi đất). Chuỗi ý kiến của Sở 2079, 3269, 5282/SCT-KH — khuôn dùng lại: đối chiếu quy hoạch, đấu nối điện (TT 05/2025/TT-BCT), **đọc phụ lục "địa chỉ chế biến, tiêu thụ" của giấy phép khai thác mỏ cung cấp nguyên liệu**, sản xuất xi măng ngoài chức năng của Sở; điều kiện Điều 3 GCN (chỉ tiêu tiêu hao, phát thải, nguồn nguyên liệu, hồ Thác Bà) |
| `references/24-de-an-08-chi-tieu-che-do-bao-cao-thang-11-2026.md` | **(MỚI 02/12/2026) Đề án 08-ĐA/TU** — chế độ báo cáo hằng tháng trước ngày 20 gửi Ủy ban Kiểm tra Tỉnh ủy, Sở Tài chính, VP UBND tỉnh, Đảng ủy UBND tỉnh (CV 815-CV/UBKTTU, 3056-CV/ĐU, 11439/UBND-TH) và đề cương; **bảng 8 nhóm chỉ tiêu** (hiện trạng 2025, mục tiêu 2030, KH 2026, lũy kế T11/2026); nhu cầu vốn KH 113/KH-UBND; số liệu năng lượng, dự án chế biến sâu mốc 11/2026 (BC 7822/BC-SCT). Đề án 08 do Phòng KH-TH tổng hợp. |

## VI. CÔNG CỤ (scripts)

| Script | Công dụng |
|---|---|
| `scripts/phan_tich_thang.py` | Đọc file Excel theo dõi sản xuất công nghiệp hằng tháng (sheet `T1`..`T12`), tính % kế hoạch năm, so tháng trước, so cùng kỳ, lũy kế; xuất bảng cảnh báo sản phẩm hụt tiến độ |
| `scripts/tinh_tang_truong.py` | **(MỚI)** Tính GTSX, tăng trưởng từ số liệu rà soát SXKD: `tong-hop`, `cong-nghiep`, `do-phu`, `uoc-nam`, `dong-gop`, `quy-doi`, `nen-2025` (reference `17`) |
| `scripts/nap_sxkd_stc.py` | **(MỚI)** Nạp Excel Phụ lục 01–03 của Sở Tài chính thành JSON, tự ẩn danh hộ kinh doanh, tổ đội, số điện thoại, họ tên trong ghi chú |
| `scripts/xuat_bang_an_danh.py` | **(MỚI)** Xuất mọi sheet Excel thành bảng Markdown đã ẩn danh (bỏ cột điện thoại/liên hệ/đại diện) — dùng khi Bạn gửi phụ biểu ngành |
| `scripts/theo_doi_du_an.py` | Quản lý sổ danh mục dự án động lực (JSON): thêm, cập nhật, lọc theo nhóm/chỉ tiêu/trạng thái, chấm điểm ưu tiên, xuất bảng đưa vào báo cáo |
| `du-lieu/schema-du-an.json` | Lược đồ trường dữ liệu chuẩn của một dự án động lực |
| `du-lieu/gtsxcn-kcn-kkt-2027.json` | **Biểu dự tính giá trị SXCN năm 2027** của Ban Quản lý Khu kinh tế tỉnh: 04 khu vực (Tằng Loỏng, Bắc Duyên Hải, Đông Phố Mới, KKT cửa khẩu), **37 cơ sở, 85 dòng sản phẩm**, có công suất thiết kế, tỷ lệ % công suất hoạt động, sản lượng đăng ký, GTSXCN và doanh thu. Tổng 26.301.347 triệu đồng. Kèm 08 cảnh báo sử dụng — đọc `_canh_bao_su_dung` trước khi trích |
| `du-lieu/danh-muc-du-an.json` | Sổ dữ liệu, **100 bản ghi**. (a) **95 dự án thứ cấp trong 03 KCN do Ban Quản lý các Khu công nghiệp tỉnh quản lý** (phía Nam 66, Minh Quân 17, Âu Lâu 12; tổng vốn đăng ký 15.501,318 tỷ đồng; kỳ số liệu đến 16/4/2026, phụ lục 12/5/2026). (b) **CBCT-081 — Nhà máy sản xuất giày da xuất khẩu, CCN Khánh Yên Thượng, xã Văn Bàn** (bản ghi dự án thứ cấp trong CCN đầu tiên, bổ sung 16/9/2026 theo QĐ 3319/QĐ-UBND ngày 15/9/2026; trạng thái CT; **quy mô còn trống vì chưa có QĐ 2428/QĐ-UBND ngày 14/7/2026**). (c) **CBCT-082 — Nhà máy sản xuất bao bì thùng phuy sắt mạ kẽm đựng phốt pho xuất khẩu, KCN Tằng Loỏng** (bản ghi đầu tiên của KCN do Ban Quản lý Khu kinh tế quản lý, bổ sung 12/10/2026 theo GCN ĐKĐT 8280788124 điều chỉnh lần 5 ngày 09/10/2026; trạng thái MR; quy mô đủ từ GCN). (d) **Nạp 17/11/2026 (reference 18):** **CBCT-083** — nhà máy chế biến gỗ, đồ mộc dân dụng, CCN Thịnh Hưng (QĐ 4291/QĐ-UBND ngày 16/11/2026, điều chỉnh CTĐT, 70,047 tỷ, hoạt động Quý IV/2028); **NL-003** thủy điện Khe Mạng 16 MW (QĐ 4294/QĐ-UBND, 626,237 tỷ, phát điện Quý I/2029); **NL-004** thủy điện Trung Chải 10,5 MW (QĐ 4293/QĐ-UBND, 405,431 tỷ, vận hành Quý II/2029). Chạy `theo_doi_du_an.py kiem-tra` để đọc 05 cảnh báo về dữ liệu gốc trước khi dùng |
| `du-lieu/sxkd-tang-truong/2026-10-26-stc-quy-iv.json` | **(MỚI)** Rà soát SXKD, đầu tư, xây dựng quý IV/2026 của Sở Tài chính (chốt 26/10/2026): `phu_luc_01_don_vi_sxkd` 940 · `phu_luc_02_cong_trinh_du_an` 595 · `phu_luc_03_trong_diem` 46 · `tong_hop`; đọc `_canh_bao` trước khi trích |
| `du-lieu/nen-2025/` | **(MỚI)** 23 bảng nền 2025 trước sáp nhập (Yên Bái cũ 31/5/2025: 18 tệp; Lào Cai cũ 6/2025: 5 tệp) — mục lục ở reference `17` mục III, IV |
| `du-lieu/du-an-hoan-thanh-2026.json` | **Danh mục dự án SXCN dự kiến hoàn thành, vận hành 2026** dạng máy đọc: 08 dự án nhóm a (công suất, chủ đầu tư, địa điểm, mốc, đóng góp, điểm nghẽn, cơ quan), 04 nhóm khoáng sản, 09 KCN, 14 lượt CCN, 09 mục năng lượng; mỗi mục đã gắn mã nhóm và chỉ tiêu NQ 169 tác động. Đọc `_gate_vien_dan` và 11 mục `_canh_bao_du_lieu_goc` trước khi trích |

**Phạm vi dữ liệu hiện có — biết rõ để không báo cáo thiếu:**

| Địa bàn | Cơ quan quản lý | Đã có | File |
|---|---|---|---|
| Vùng **Yên Bái cũ** | Ban Quản lý **các Khu công nghiệp tỉnh** | 95 dự án thứ cấp trong 03 KCN (phía Nam, Minh Quân, Âu Lâu) — hồ sơ dự án, vốn, điểm nghẽn | `danh-muc-du-an.json` |
| Dự án thứ cấp **trong CCN** | UBND cấp xã (cụm vốn NSNN) hoặc CĐT hạ tầng; CTĐT do **Chủ tịch UBND tỉnh** quyết định, **Sở Tài chính** thẩm định | Ghi nhận lẻ khi có QĐ chủ trương đầu tư — hiện 02 bản ghi (CBCT-081, CCN Khánh Yên Thượng; CBCT-083, CCN Thịnh Hưng). Hồ sơ đầy đủ: `kccn-sct-vn` ref 38 | `danh-muc-du-an.json` |
| Vùng **Lào Cai cũ** | Ban Quản lý **Khu kinh tế tỉnh** | 37 cơ sở trong 03 KCN + KKT cửa khẩu — **sản lượng và GTSXCN đăng ký 2027**, chưa có hồ sơ dự án/điểm nghẽn; hồ sơ dự án thứ cấp ghi lẻ khi có GCN ĐKĐT — hiện 01 (CBCT-082, bao bì thùng phuy Tằng Loỏng) | `gtsxcn-kcn-kkt-2027.json` + reference `08` |
| **Toàn tỉnh** — DN giao theo dõi hằng tháng | UBND tỉnh giao Sở Công Thương (CV 10349/UBND-KT) | **37 DN công nghiệp + 41 DN thương mại** — tên DN, không có số liệu; thông tin tóm tắt gửi Thống kê tỉnh + Sở Tài chính trước ngày 10 | reference `15` |
| **Toàn tỉnh** — đơn vị SXKD, công trình theo xã, phường | Sở Tài chính tổng hợp (CV 10210/UBND-TH) | **202 đơn vị công nghiệp** + 738 đơn vị khu vực khác + 595 công trình — 9 tháng, ước T10–T12, QIV, cả năm, tăng thêm, vướng mắc; **thiếu phần lớn DN lớn trong KCN** (20/37 DN CV 10349) | `sxkd-tang-truong/*.json` + reference `17` |
| **Toàn tỉnh** — nền 2025 trước sáp nhập | Sở Công Thương Yên Bái cũ, Lào Cai cũ | GTSXCN 2020–2025 (Yên Bái cũ), năng lực sản xuất, KCN, CCN, FDI, thủy điện, mỏ, thương mại | `du-lieu/nen-2025/` + reference `17` |
| **Toàn tỉnh** — dự án sắp vận hành | Sở Công Thương tổng hợp | **Dự án SXCN dự kiến hoàn thành, vận hành năm 2026**: 08 dự án chế biến, 04 nhóm khoáng sản, 09 KCN, 14 lượt CCN, lưới điện và 04 thủy điện — **mốc tiến độ, đóng góp dự kiến, cơ quan đôn đốc**; chưa có tổng mức đầu tư, lao động, sản lượng thực hiện | `du-an-hoan-thanh-2026.json` + reference `10` |

⚠️ **Ba nguồn có cấu trúc khác nhau, KHÔNG cộng dồn cơ học.** Reference `10` chỉ có **mốc và đóng góp dự kiến**, không có hồ sơ dự án đầy đủ như `danh-muc-du-an.json`. **CHƯA có:** dự án thứ cấp trong CCN (trừ CBCT-081 nạp 16/9/2026, CBCT-083 nạp 17/11/2026), hồ sơ dự án thứ cấp trong KCN vùng Lào Cai cũ (trừ 01 bản ghi CBCT-082 nạp 12/10/2026), dự án ngoài khu/cụm, hồ sơ đầy đủ của dự án khoáng sản và thuỷ điện (trừ 02 thủy điện có chủ trương 16/11/2026: NL-003, NL-004), hạ tầng KCN/CCN vùng Lào Cai cũ. Khi lập báo cáo toàn ngành phải bổ sung các nhóm này.

## VII. BIỂU MẪU VÀ CHECKLIST

| File | Nội dung |
|---|---|
| `mau-van-ban/01-bao-cao-dinh-ky-nq169.md` | Khung báo cáo tháng/quý/năm gửi Sở Tài chính |
| `mau-van-ban/02-cong-van-don-doc-du-an.md` | Công văn đôn đốc chủ đầu tư/UBND xã đẩy nhanh tiến độ dự án |
| `mau-van-ban/03-bao-cao-giai-trinh-chi-tieu.md` | Báo cáo giải trình chỉ tiêu có nguy cơ không hoàn thành |
| `checklists/checklist-so-lieu-ky-bao-cao.md` | 12 mục kiểm tra trước khi phát hành số liệu |
| `checklists/checklist-ra-soat-diem-nghen.md` | Rà soát dự án chậm tiến độ theo 07 nhóm điểm nghẽn |

---

## VIII. NGUYÊN TẮC BẤT BIẾN CỦA PLUGIN

1. **Không bịa số liệu thực hiện.** Mọi con số về sản lượng, IIP, kim ngạch, tiến độ, lấp đầy đều phải có nguồn là file/kỳ báo cáo cụ thể do Bạn cung cấp. Không có nguồn → ghi `[chờ số liệu]` và báo Bạn.
2. **Không bịa số/ngày văn bản.** Số văn bản đóng dấu trên bản scan phải được Bạn xác nhận.
3. **Phân biệt rõ mục tiêu ↔ thực hiện ↔ dự báo.** Trong mọi bảng, ba loại số này phải nằm ở ba cột riêng, có nhãn rõ.
4. **Phân biệt rõ chủ trì ↔ phối hợp.** Sở Công Thương không tự nhận trách nhiệm chỉ tiêu do cơ quan khác chủ trì, cũng không đẩy chỉ tiêu mình chủ trì sang cơ quan phối hợp.
5. **Số liệu chuyên ngành phải khớp số liệu Thống kê tỉnh.** Có chênh lệch → phối hợp rà soát, giải trình, thống nhất **trước khi** báo cáo UBND tỉnh (khoản 5 mục II Công văn triển khai).
6. **Phân biệt hai Ban.** Ban Quản lý **Khu kinh tế tỉnh** (vùng Lào Cai cũ) và Ban Quản lý **các Khu công nghiệp tỉnh** (vùng Yên Bái cũ) là hai cơ quan khác nhau, số liệu không được gộp nhầm hoặc trích chéo.
7. **Không dùng ký hiệu markdown** trong nội dung Bạn sẽ gửi đi/sao chép.
8. **Ghi rõ loại số liệu (Bạn chốt 01/11/2026).** Số ước của Phòng, số doanh nghiệp tự báo cáo, số báo chí và số có nguồn tin cậy (quyết định, GCN ĐKĐT, báo cáo cơ quan nhà nước) phải gắn nhãn riêng trong reference; **khi có số liệu thật thì cập nhật ngay vào plugin** (đổi nhãn, ghi số - ngày - cơ quan, chuyển số ước cũ xuống mục lịch sử) — mẫu: reference `16`.
