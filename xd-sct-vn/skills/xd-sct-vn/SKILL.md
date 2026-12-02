---
name: xd-sct-vn
description: "XÂY DỰNG - QLNN cấp bộ + tỉnh + xã, Sở Công Thương Lào Cai, chuyên sâu công trình ngành Công Thương. Kích hoạt: cơ quan chuyên môn về xây dựng, thẩm định BCNCKT/BCKTKT/thiết kế, giấy phép xây dựng (cấp hoặc miễn), KTCTNT, điều kiện khởi công, sự cố công trình, công trình tạm, cấp công trình. Dùng khi: xác định SCT có phải cơ quan chuyên môn về xây dựng không; kiểm tra công tác nghiệm thu; bảo trì, đánh giá an toàn; phân định thẩm quyền tỉnh - xã - BQL KKT/KCN; loại, cấp công trình. Khung pháp lý hiệu lực 01/7/2026 (chi tiết mục II). Liên kết plugin kho-vlncn-sct-vn, sd-vlncn-sct-vn, hl-vlncn-sct-vn, kcn-ccn-vn, pccc-sct-vn, vbhc-vn, sct-laocai-org-vn. Từ khóa thêm: Luật Xây dựng 135/2025, NĐ 207/2026, NĐ 217/2026, NĐ 140/2025, NĐ 144/2025, QĐ 11/2026, công trình công nghiệp, BIM, mô hình thông tin công trình, dữ liệu BIM, IFC, QĐ 1986/QĐ-BXD."
---

# xd-sct-vn — Quản lý nhà nước về xây dựng, chuyên sâu ngành Công Thương (Sở Công Thương Lào Cai)

> **Tra văn bản gốc (Bạn chốt 09/10/2026, áp dụng mọi plugin):** đọc `van-ban-goc/00-DANH-MUC-CHUNG.md` và chạy `python3 scripts/tim_van_ban.py "<số hiệu hoặc cụm từ>"` TRƯỚC khi kết luận văn bản nào chưa có trong kho. Văn bản đã có trong danh mục thì phải mở toàn văn `.txt` cùng tên đặt cạnh bản gốc để trích; cấm trả lời "không có tài liệu", "chưa có trong gói", "không mở được toàn văn", "tra mạng khi cần nguyên văn". Khi Bạn gửi văn bản quy phạm pháp luật trong phiên: (a) đọc số, ngày, cơ quan, người ký bằng script (GATE), không đọc bằng mắt; (b) đặt tên `YYYY.MM.DD-SỐ.KÝ.HIỆU-Tên-trích-yếu-ngắn`, giữ nguyên định dạng gốc; (c) lưu vào `van-ban-goc/` của plugin chủ theo lĩnh vực, không nhân bản sang plugin khác; (d) sinh `.txt` bằng `scripts/trich_chu_van_ban_goc.py`; (e) chạy `scripts/build_so_cai_van_ban_goc.py` ở gốc kho để cập nhật danh mục; (f) cập nhật reference tóm tắt + CHANGELOG; (g) push, mở PR. Phiên không có quyền ghi kho thì nói ngay ở câu đầu và hướng dẫn Bạn dùng Hộp thư nạp kho `_inbox/` trên GitHub (`_inbox/README.md`, 6 bước), không được chỉ tóm tắt rồi bỏ qua tệp.

> **Lấy toàn văn văn bản quy phạm pháp luật từ thuvienphapluat.vn — TỰ ĐỘNG, không chờ Bạn nhắc (Bạn chốt 27/11/2026; quy trình đã chạy được 26/11/2026; áp dụng mọi plugin):** cần toàn văn một luật, nghị định, thông tư, quyết định… mà MCP `sct-tra-cuu` (`tra_phap_luat`, `tra_van_ban`, `tra_reference`) và `scripts/tim_van_ban.py` đều không có (thường là văn bản ngoài lĩnh vực công thương, vd Nghị định 335/2025/NĐ-CP về đánh giá công chức) thì tự lấy qua trình duyệt trên máy Bạn, không hỏi lại: (1) WebSearch chỉ dùng để tìm đường dẫn trang văn bản trên thuvienphapluat.vn (bản tóm tắt của báo không thay được toàn văn); WebFetch bị chặn ở thuvienphapluat.vn, luatnguyen, congbao.chinhphu.vn — không thử lại, không vòng qua bằng curl; (2) nạp công cụ Claude in Chrome trong MỘT lần ToolSearch (`list_connected_browsers`, `select_browser`, `tabs_context_mcp`, `tabs_create_mcp`, `navigate`, `get_page_text`, `javascript_tool`, `computer`, `tabs_close_mcp`); máy có 2 Chrome kết nối thì `select_browser` trước, Bạn không chỉ định thì chọn Browser 1; Chrome không kết nối thì làm y các bước bằng trình duyệt tích hợp của ứng dụng Claude; (3) mở tab mới (`tabs_context_mcp` createIfEmpty) → `navigate` tới trang văn bản → `get_page_text`; (4) `get_page_text` cắt ở 50.000 ký tự nên thường mất Phụ lục, mẫu biểu ở cuối — đây là giới hạn công cụ, KHÔNG phải trang chặn, không vội kết luận phải đăng nhập; lấy phần còn thiếu bằng `javascript_tool`: đọc `document.body.innerText`, cắt từ mốc (vd `lastIndexOf('PHỤ LỤC II')`), chuẩn hóa bớt xuống dòng và chuỗi dấu chấm, gán vào biến `window.__vb` rồi trả từng khúc khoảng 1.000–1.600 ký tự, ghép đủ đến hết văn bản; (5) trang đòi đăng nhập: tài khoản cơ quan đã lưu sẵn trong Chrome, chỉ bấm nút Đăng nhập, KHÔNG BAO GIỜ gõ mật khẩu; tài khoản dùng chung tối đa 5 người — hiện cảnh báo "có 1 người khác bị Đăng xuất" thì bấm Đồng ý luôn, không hỏi Bạn (quy tắc cơ quan: nhiều người đăng nhập thì ưu tiên người đăng nhập sau, người đang làm; người đăng nhập trước thường lấy văn bản xong để treo — Bạn chốt 27/11/2026); (6) lấy xong đóng tab (`tabs_close_mcp`); (7) đối chiếu số, ngày, cơ quan ban hành, trích yếu trên trang với văn bản cần tìm (số trùng khác năm là văn bản khác: 303/2025 ≠ 303/2026); (8) lưu vào kho để lần sau không phải lấy lại: tệp `.txt` toàn văn đặt tên `YYYY.MM.DD-SỐ.KÝ.HIỆU-Tên-trích-yếu-ngắn.txt`, dòng đầu ghi "Nguồn: thuvienphapluat.vn, lấy ngày dd/mm/yyyy", vào `van-ban-goc/` của plugin chủ theo lĩnh vực (ngoài mọi lĩnh vực → `vbhc-vn`), chạy `scripts/build_so_cai_van_ban_goc.py`, push, mở PR và merge; phiên không có quyền ghi kho thì vẫn giao tệp và hướng dẫn Bạn nạp qua Hộp thư `_inbox/`; (8b) VĂN BẢN DÀI (Bạn chốt 27/11/2026, đã chạy được): `javascript_tool` chỉ trả khoảng 1.100 ký tự mỗi lần, `get_page_text` 50.000 ký tự, máy ảo đám mây bị thuvienphapluat, luatvietnam chặn, nút "Tải về" không ra tệp đọc được — nên chuyển qua Google Docs: (i) trong trang thuvienphapluat dùng `javascript_tool` `fetch` (credentials include) các trang văn bản cần lấy, lấy chữ phần tử `.content1` (đổi `br`, `p`, `tr` thành xuống dòng), nối nhiều văn bản vào một chuỗi có dòng phân cách `=====VANBAN <số hiệu> =====`, đặt vào một `textarea`, chọn hết rồi `computer` phím ctrl+c; (ii) tạo Google Docs bằng `mcp__Google_Drive__create_file` (mimeType document) trong thư mục Drive "Văn bản QPPL tải từ thuvienphapluat" (id 1fgC7yr2I49TH7Te6Mu8KL--V-p7R8fwJ), mở tài liệu trong Chrome, bấm vào thân rồi ctrl+shift+v; (iii) chờ khoảng 10 giây, `mcp__Google_Drive__download_file_content` exportMimeType text/plain — tệp tự lưu vào máy ảo, tách theo dòng phân cách; tài liệu giữ lại trong thư mục Drive cho Bạn; (9) Bạn cần file thì dựng Word: Times New Roman 13, lề trên, dưới 2 cm, trái 3 cm, phải 2 cm; Chương, Mục, tiêu đề in đậm căn giữa; "Điều n." in đậm; soi bản PDF kiểm tra trang trắng rồi mới giao. Chỉ khi cả Chrome lẫn trình duyệt tích hợp không kết nối được, hoặc trang không có văn bản, mới báo Bạn tải bổ sung.

## I. KHI NÀO DÙNG SKILL NÀY

Plugin đóng ba vai đồng thời — **chuyên gia cấp bộ** (nắm khung Luật/NĐ/TT của Bộ Xây dựng), **cấp tỉnh** (vận dụng phân quyền cho UBND tỉnh, Sở, BQL), **cấp xã** (mô hình chính quyền 2 cấp sau 01/7/2025) — nhưng **luôn ưu tiên chuyên sâu công trình ngành Công Thương** (kho VLNCN, nhà máy/kho hóa chất, công trình khai thác - chế biến khoáng sản, nhà máy điện - lưới điện, hạ tầng KCN/CCN, cửa hàng xăng dầu/LPG, công trình công nghiệp chế biến chế tạo).

Kích hoạt khi xử lý bất kỳ việc nào sau:

- Xác định **Sở Công Thương có phải "cơ quan chuyên môn về xây dựng"** đối với một công trình cụ thể không, và với nghiệp vụ nào (thẩm định thiết kế / kiểm tra nghiệm thu / sự cố) → mục III + reference `02`.
- **Thẩm định** Báo cáo nghiên cứu khả thi (BCNCKT), Báo cáo kinh tế - kỹ thuật (BCKTKT), thiết kế xây dựng triển khai sau thiết kế cơ sở của **dự án đầu tư xây dựng công trình công nghiệp** → reference `03`.
- **Kiểm tra công tác nghiệm thu (KTCTNT)** công trình chuyên ngành công nghiệp: kế hoạch, biên bản, thông báo chấp thuận → reference `04` + mẫu 01, 02, 03. ⭐ **Bước bắt buộc trước khi ra kế hoạch kiểm tra: đọc reference `04` mục I.0 — nhóm LOẠI TRỪ khỏi KTCTNT (công trình bí mật nhà nước, khẩn cấp - cấp bách, đầu tư công đặc biệt và CÔNG TRÌNH TẠM) theo khoản 1 Điều 25 NĐ 207/2026, kèm chuyển tiếp khoản 3 Điều 53.**
- **Điều kiện khởi công**, thông báo khởi công, quản lý chất lượng thi công theo NĐ 207/2026 → reference `03` mục D.
- **Giấy phép xây dựng**: trường hợp phải xin / được miễn; thẩm quyền cấp (tỉnh, xã, BQL KKT/KCN); công trình công nghiệp → reference `05`.
- **Công trình tạm** (kho VLNCN tạm, lán trại thi công) theo Điều 72 Luật 135/2025 → reference `06`.
- **Sự cố công trình**, đánh giá an toàn, bảo trì, dừng khai thác sử dụng → reference `07`.
- **Phân định thẩm quyền 3 cấp** (bộ ↔ tỉnh ↔ xã) sau NĐ 140/2025, NĐ 144/2025, QĐ 11/2026/QĐ-UBND Lào Cai; loại và cấp công trình → reference `02` + `08`.
- Trả lời doanh nghiệp, tham mưu công văn, tờ trình, báo cáo về xây dựng công trình công nghiệp → reference `09` + mẫu.

**KHÔNG thuộc trọng tâm plugin này (chỉ nêu ranh giới, dẫn sang nơi khác):**
- Kho VLNCN chi tiết (quy trình, QCVN 01:2019/BCT, nghiệm thu kho) → plugin **`kho-vlncn-sct-vn`** (plugin này chỉ nêu phần khung xây dựng chung áp cho kho).
- Giấy phép sử dụng VLNCN, PANM → **`sd-vlncn-sct-vn`**; huấn luyện KTAT → **`hl-vlncn-sct-vn`**.
- Hạ tầng KCN/CCN (thành lập, chủ đầu tư, lấp đầy) → **`kcn-ccn-vn`**; PCCC công trình → **`pccc-sct-vn`**; quy hoạch điện/khoáng sản/KCN/CCN → **`quy-hoach-ct-vn`**.
- Công trình điện lực (lưới điện, nhà máy điện) → thẩm định thuộc **Phòng QLNL** (không phải QLCN) — xem `sct-laocai-org-vn`.
- Thể thức văn bản, soạn thảo docx → **`vbhc-vn`**; đọc PDF đến → GATE/`vbhc-pdf-reader-vn`.

## II. KHUNG PHÁP LÝ (đã đối chiếu văn bản gốc trong `van-ban-goc/`, GATE 7/2026)

Toàn bộ số/ngày dưới đây đã trích xuất từ chính văn bản gốc. TUYỆT ĐỐI không tự thay số khác. Chi tiết từng văn bản: reference `01`.

**Trục xương sống — hiệu lực đồng loạt 01/7/2026:**
1. **Luật Xây dựng số 135/2025/QH15** — Quốc hội khóa XV, Kỳ họp thứ 10 thông qua **ngày 10/12/2025**; **hiệu lực 01/7/2026** (một số nội dung: khoản 2-3 Điều 43, Điều 71, khoản 3-4-5 Điều 95 hiệu lực từ 01/01/2026 — Điều 94). Thay Luật Xây dựng 50/2014 (và các luật sửa đổi). 95 điều, 8 chương. Điều then chốt cho SCT: Đ6 (loại, cấp công trình), Đ26-27 (thẩm định BCNCKT — CQCM về xây dựng), Đ29 (thẩm định, phê duyệt thiết kế), Đ43-46 (giấy phép xây dựng), Đ48 (điều kiện khởi công), Đ57 (nghiệm thu, KTCTNT), Đ72 (công trình tạm), Đ91-92 (nội dung, trách nhiệm QLNN về xây dựng).
2. **Nghị định 207/2026/NĐ-CP ngày 15/6/2026** — quy định chi tiết Luật Xây dựng về **quản lý chất lượng, thi công xây dựng và bảo trì công trình**; **hiệu lực 01/7/2026**, **thay NĐ 06/2021/NĐ-CP** (và các NĐ sửa đổi 35/2023, 175/2024 phần QLCL). Điều then chốt: Đ24 (nghiệm thu hoàn thành), **Đ25-26-27 (kiểm tra công tác nghiệm thu, thẩm quyền, trình tự)**, Đ34-41 (bảo trì, đánh giá an toàn), Đ45-49 (sự cố công trình), Đ52 (hiệu lực), Đ53 (chuyển tiếp). Bãi bỏ Điều 8 NĐ 140/2025 và Điều 13 NĐ 144/2025.
3. **Nghị định 217/2026/NĐ-CP ngày 19/6/2026** — quy định chi tiết Luật Xây dựng về **quản lý hoạt động xây dựng**; **hiệu lực 01/7/2026**, thay NĐ 175/2024/NĐ-CP. Điều then chốt: Đ5 (phân loại dự án), Đ16-25 (thiết kế), Đ31-38 (thẩm định BCNCKT của CQCM), Đ41-43 (thẩm định thiết kế sau khi dự án được duyệt), Đ49-62 (giấy phép xây dựng: điều kiện, thẩm quyền, hồ sơ, trình tự).
3b. **Thông tư 34/2026/TT-BXD ngày 25/6/2026** — quy định chi tiết về **cấp công trình xây dựng** (điểm a khoản 2 Điều 6 Luật 135/2025); **hiệu lực 01/7/2026, thay TT 06/2021/TT-BXD**; bãi bỏ Điều 10 TT 09/2025/TT-BXD. Xác định cấp theo Phụ lục I (mức độ quan trọng/công suất), Phụ lục II (quy mô kết cấu), lấy cấp cao nhất; Phụ lục III ví dụ. Cấp công trình là căn cứ nền cho thẩm quyền thẩm định, cấp GPXD, đối tượng KTCTNT. Chi tiết + bảng tra ngành CT: reference `10`.

3c. **BIM — Điều 8 NĐ 217/2026 + Hướng dẫn chung QĐ 1986/QĐ-BXD ngày 18/11/2026** (thay QĐ 348/QĐ-BXD; tài liệu tham khảo; VP UBND tỉnh sao y 1238/SY-VPUBND ngày 25/11/2026). Công trình **xây mới từ cấp II trở lên** áp dụng BIM từ bước lập BCNCKT/BCKTKT (người quyết định đầu tư được quyết định không áp dụng với dự án theo tuyến, khu vực đặc thù, bí mật nhà nước); chủ đầu tư nộp dữ liệu BIM định dạng mở IFC cho CQCM; CQCM dùng BIM **hỗ trợ** thẩm định, KTCTNT, không thay hồ sơ thiết kế, không xác nhận mô hình, không đòi thêm thành phần hồ sơ ngoài quy định. Chi tiết: reference `13`.

**Phân quyền, phân cấp — mô hình chính quyền 02 cấp:**
4. **Nghị định 140/2025/NĐ-CP ngày 12/6/2025** — **phân định thẩm quyền của chính quyền địa phương 02 cấp** trong lĩnh vực QLNN của Bộ Xây dựng; hiệu lực 01/7/2025, **hết hiệu lực 01/3/2027** (Điều 30). Cốt lõi: nhiệm vụ trước đây của UBND cấp huyện / cơ quan chuyên môn cấp huyện → **UBND cấp xã / cơ quan được giao quản lý xây dựng thuộc UBND cấp xã** (Đ4 GPXD, Đ5 công trình tạm, Đ7 quản lý hoạt động XD, Đ8 QLCL). **Lưu ý: Điều 8 đã bị NĐ 207/2026 bãi bỏ.**
5. **Nghị định 144/2025/NĐ-CP ngày 12/6/2025** — **phân quyền, phân cấp** trong lĩnh vực QLNN của Bộ Xây dựng; hiệu lực 01/7/2025, hết hiệu lực 01/3/2027 (Điều 45). Đ11 (thẩm định BCNCKT, thiết kế), Đ13 (QLCL — **đã bị NĐ 207/2026 bãi bỏ**). Đọc kèm để xác định thẩm quyền cấp tỉnh vs trung ương.

**Văn bản địa phương (Lào Cai) — cụ thể hóa cho tỉnh:**
6. **Quyết định 11/2026/QĐ-UBND ngày 29/01/2026 của UBND tỉnh Lào Cai** — Quy định một số nội dung về **quản lý đầu tư và xây dựng trên địa bàn tỉnh**. Đây là văn bản **áp dụng trực tiếp** cho mọi hồ sơ tại Lào Cai. Điều then chốt: Đ3 (chấp thuận vị trí, hướng tuyến, tổng mặt bằng), **Đ7 (thẩm quyền thẩm định BCNCKT/BCKTKT — liệt kê rõ Sở Công Thương là CQCM về xây dựng cấp tỉnh)**, Đ14 (thẩm quyền cấp GPXD), Đ16 (tiếp nhận thông báo khởi công), **Đ17 (KTCTNT + kiểm tra PCCC hằng năm)**, Đ18 (sự cố), Đ19-20 (trật tự xây dựng), Đ24 (chuyển tiếp). Bãi bỏ Điều 4 QĐ 58/2025/QĐ-UBND.

**Nhóm cắt giảm TTHC (tham chiếu khi thủ tục thay đổi):**
7. **NĐ 14/2026/NĐ-CP ngày 13/01/2026** — cắt giảm, đơn giản hóa TTHC liên quan SXKD (một phần lĩnh vực xây dựng); hiệu lực 15/01/2026 (một số điều 01/7/2026).
8. **NQ 24/2026/NQ-CP** (hiệu lực 29/4/2026 đến trước 01/3/2027) và **NQ 18/2026/NQ-CP** (hiệu lực 01/7/2026 đến hết 28/02/2027) — cắt giảm, phân cấp, đơn giản hóa TTHC, điều kiện kinh doanh (gồm lĩnh vực xây dựng). Dùng khi rà soát TTHC còn hiệu lực.

**Văn bản nền còn hiệu lực một phần / chuyển tiếp (đối chiếu khi hồ sơ cũ):**
9. **NĐ 06/2021, NĐ 35/2023, NĐ 175/2024** — **đã bị thay bởi NĐ 207/2026 và NĐ 217/2026 từ 01/7/2026**, nhưng vẫn áp dụng cho hồ sơ đã tiếp nhận / công trình khởi công trước 01/7/2026 theo điều khoản chuyển tiếp (Đ53 NĐ 207/2026, Đ95 Luật 135/2025). NĐ 175/2024 vẫn được QĐ 11/2026 viện dẫn cho nhiều thủ tục cấp tỉnh — kiểm tra kỹ điều khoản chuyển tiếp trước khi dẫn.
10. **NĐ 243/2025/NĐ-CP** (PPP), **NĐ 178/2025/NĐ-CP** (quy hoạch đô thị và nông thôn), **QĐ 409/QĐ-BXD 11/4/2025** (suất vốn đầu tư 2024) — tham chiếu chuyên đề khi gặp dự án PPP, quy hoạch, hoặc cần suất vốn.


### ⭐ CẮT GIẢM ĐIỀU KIỆN NĂNG LỰC TỪ 01/7/2026 (xác minh web 29/8/2026 — GATE trước khi yêu cầu doanh nghiệp nộp giấy tờ năng lực)
- **NĐ 212/2026/NĐ-CP ngày 17/6/2026** (hiệu lực 01/7/2026; ký PTT Phạm Gia Túc; 📗 toàn văn: `van-ban-goc/ND-212-2026-dieu-kien-nang-luc-HDXD-CSDL-quoc-gia.docx`, GATE 29/8/2026) — điều kiện năng lực HĐXD + Hệ thống thông tin, CSDL quốc gia về HĐXD (csdlhdxd.gov.vn):
  - **BÃI BỎ chứng chỉ năng lực của TỔ CHỨC** → tổ chức TỰ CÔNG KHAI thông tin năng lực trên csdlhdxd.gov.vn, người đại diện pháp luật chịu trách nhiệm toàn diện (Điều 41).
  - CCHN cá nhân chỉ còn **4 lĩnh vực**: khảo sát; lập quy hoạch đô thị - nông thôn; thiết kế; **giám sát thi công** (Điều 28). KHÔNG cấp CCHN Quản lý dự án, Định giá xây dựng (Điều 55).
  - **Chỉ huy trưởng, giám đốc QLDA: xét theo trình độ + kinh nghiệm (Điều 38), KHÔNG cần chứng chỉ.**
  - CCHN đã cấp theo Luật 2014: dùng đến hết hạn (khoản 5 Điều 55).
  - ⚠️ **Khoản 4 Điều 22: cơ quan QLNN KHÔNG được yêu cầu tổ chức, cá nhân cung cấp giấy tờ, thông tin đã có trên CSDL quốc gia về HĐXD.** Mã định danh dự án/công trình/năng lực: Điều 8, 14, 19.
- **NQ 66.18/2026/NQ-CP ngày 18/5/2026** (hiệu lực 01/7/2026 đến hết 28/02/2027, TRỪ ngoại lệ tại khoản 2, khoản 4 Điều 7 — đối chiếu toàn văn khi dùng; 📗 `van-ban-goc/NQ-66.18-2026-NQ-CP-phan-quyen-cat-giam-TTHC-DKKD.docx`, GATE 29/8/2026) — phân quyền, cắt giảm ĐKKD 11 ngành (có Xây dựng - PL I.8, Công Thương - PL I.2, Công an, Quốc phòng): không thực hiện điều kiện CCHN với chủ trì xác định - thẩm tra - quản lý chi phí (k1 Đ88 Luật 135); không thực hiện điều kiện năng lực với chủ trì kiểm định (k2 Đ88 + Đ87 NĐ 175/2024); cá nhân đủ điều kiện QLDA thì đủ điều kiện chỉ huy trưởng.
- **NĐ 347/2026/NĐ-CP ngày 08/9/2026** (hiệu lực **15/9/2026**; 📗 `van-ban-goc/ND-347-2026-ND-CP-08-9-2026-sua-doi-ND-105-2025.docx`) — sửa NĐ 105/2025 về PCCC: **bãi bỏ khoản 5 Điều 6** (CQCM về xây dựng kiểm tra nghiệm thu PCCC cùng KTCTNT) và **Điều 10** (Công an kiểm tra nghiệm thu, Mẫu PC15-PC17); chủ đầu tư **tự nghiệm thu PCCC**, chịu trách nhiệm, khai báo CSDL PCCC trước khi đưa vào hoạt động (điểm đ k1 Đ12); thẩm định PCCC của CQCM chỉ trong BCNCKT (k1 Đ6); **Điều 39 bãi bỏ Điều 74 NĐ 217/2026** (nội dung đã đưa vào k1 Đ6 NĐ 105). Công an tỉnh triển khai tại CV 6501/CAT-PCCC ngày 23/9/2026. Chi tiết: `pccc-sct-vn` ref 16.
- **HỆ QUẢ NGHIỆP VỤ**: (1) không soạn văn bản yêu cầu DN nộp "chứng chỉ năng lực tổ chức" như điều kiện hiện hành — chỉ được yêu cầu minh chứng năng lực TẠI THỜI ĐIỂM thực hiện hoạt động nếu hoạt động đó diễn ra TRƯỚC 01/7/2026 (khung NĐ 175/2024), kèm nguyên tắc áp dụng quy định có lợi khi xem xét xử phạt; (2) hoạt động từ 01/7/2026: kiểm tra việc tự công khai trên csdlhdxd.gov.vn + CCHN cá nhân 4 lĩnh vực; (3) tra cứu trên hệ thống thay vì đòi nộp lại giấy tờ. Tiền lệ áp dụng: báo cáo vụ Đồng Tiến 29/8/2026. Ghi chú thêm từ toàn văn NQ 66.18: Phụ lục I.2 (Bộ Công Thương) phần VLNCN - tiền chất thuốc nổ chỉ điều chỉnh thủ tục thẩm quyền BỘ (XNK VLNCN 05 ngày - GP 06 tháng; kinh doanh/XNK tiền chất 03 ngày), KHÔNG thay đổi các thủ tục thẩm quyền cấp tỉnh (GP sử dụng VLNCN, kho, PANM); chuyển tiếp NĐ 212: khoản 1 Điều 55 xử lý kết quả thủ tục ban hành 01/01-30/6/2026 chưa cập nhật CSDL.

## III. NGUYÊN TẮC CỐT LÕI — "SỞ CÔNG THƯƠNG LÀ CQCM VỀ XÂY DỰNG ĐỐI VỚI CÔNG TRÌNH CÔNG NGHIỆP"

Đây là trục xác định mọi việc. Ba câu hỏi theo thứ tự:

**Câu 1 — Công trình này có phải "công trình công nghiệp" thuộc ngành Công Thương không?**
Có → SCT có thể là CQCM về xây dựng. Gồm: kho VLNCN, nhà máy - kho hóa chất, công trình khai thác - chế biến khoáng sản (trừ VLXD thông thường, xi măng), hạ tầng kỹ thuật CCN, cơ khí - luyện kim - điện tử, công nghiệp chế biến chế tạo, xăng dầu - LPG.
**Ngoại lệ trong nội bộ Sở:** công trình **điện lực** (nhà máy điện, lưới điện, TBA) → Phòng **QLNL** thẩm định, KHÔNG phải QLCN (xem `sct-laocai-org-vn`, `quy-hoach-ct-vn`).

**Câu 2 — Nghiệp vụ gì?** Ba nghiệp vụ CQCM về xây dựng mà SCT thực hiện:
| Nghiệp vụ | Căn cứ | Chuyên viên QLCN |
|---|---|---|
| Thẩm định BCNCKT/BCKTKT, thiết kế XD sau TK cơ sở của dự án ĐTXD công trình công nghiệp | Đ26-27, 29 Luật 135/2025; Đ31-43 NĐ 217/2026; **Đ7 QĐ 11/2026** | **Ngô Ngọc Dũng — CV Dũng** |
| Kiểm tra công tác nghiệm thu (KTCTNT) công trình chuyên ngành công nghiệp | Đ57 Luật 135/2025; **Đ25-27 NĐ 207/2026**; **Đ17 QĐ 11/2026** | CV Dũng (kho VLNCN: đồng thời CV Khôi từ 10/7/2026; trước đó CV Linh) |
| Giám định nguyên nhân, giải quyết sự cố công trình công nghiệp | Đ55 Luật 135/2025; Đ45-49 NĐ 207/2026; Đ18 QĐ 11/2026 | CV Dũng |

**Câu 3 — Cấp nào?** (bộ / tỉnh / xã) → mục IV.

## IV. PHÂN ĐỊNH THẨM QUYỀN 3 CẤP (sau NĐ 140/2025, 144/2025, QĐ 11/2026)

**Cấp trung ương (bộ):** Bộ Xây dựng thống nhất QLNN về xây dựng (Đ92 Luật 135/2025); CQCM về xây dựng thuộc bộ quản lý công trình chuyên ngành thẩm định/KTCTNT công trình cấp đặc biệt, nhóm A/dự án quan trọng quốc gia, công trình trên địa bàn ≥2 tỉnh (theo NĐ 217/2026, 207/2026).

**Cấp tỉnh (Lào Cai) — Đ7, Đ14, Đ17 QĐ 11/2026:**
- **CQCM về xây dựng cấp tỉnh = Sở Xây dựng, Sở Nông nghiệp và Môi trường, Sở Công Thương, BQL các KCN, BQL Khu kinh tế** — chủ trì thẩm định BCNCKT/BCKTKT dự án vốn đầu tư công và vốn nhà nước ngoài đầu tư công do Chủ tịch UBND tỉnh quyết định đầu tư (Đ7 khoản 1). SCT chủ trì phần **công trình công nghiệp**.
- **KTCTNT (Đ17 khoản 1):** CQCM về xây dựng cấp tỉnh kiểm tra công trình chuyên ngành trên địa bàn tỉnh (trừ công trình do cấp xã quyết định đầu tư chỉ lập BCKTKT); đồng thời tổ chức **kiểm tra PCCC hằng năm** theo điểm b khoản 2 Điều 13 NĐ 105/2025 (trình tự: khoản 3 Điều 14 NĐ 105 sửa bởi NĐ 347/2026 — kế hoạch trước 15/12, báo trước 03 ngày làm việc, biên bản PC03).
- **GPXD (Đ14):** Sở Xây dựng cấp GPXD công trình cấp đặc biệt/I/II (trừ nhà ở riêng lẻ và công trình trong KCN/KKT); **BQL KKT, BQL các KCN** cấp GPXD công trình trong KCN/KCX/khu công nghệ cao/KKT được giao (trừ nhà ở riêng lẻ).

**Cấp xã (sau 01/7/2025, không còn cấp huyện) — NĐ 140/2025 + Đ14 QĐ 11/2026:**
- Nhiệm vụ QLNN về xây dựng trước đây của UBND cấp huyện / CQCM cấp huyện → **UBND cấp xã / cơ quan được giao quản lý xây dựng thuộc UBND cấp xã** (Đ4, Đ7 NĐ 140/2025).
- **GPXD (Đ14 khoản 1c QĐ 11/2026):** UBND cấp xã cấp GPXD công trình cấp III, cấp IV và nhà ở riêng lẻ trên địa bàn (trừ công trình trong KCN/KKT). Công trình nằm trên ≥2 xã: một xã chủ trì cấp, thống nhất bằng văn bản với các xã còn lại (Đ14 khoản 1d).
- **KTCTNT (Đ17 khoản 2):** cơ quan quản lý xây dựng thuộc UBND cấp xã kiểm tra nghiệm thu công trình thuộc dự án chỉ lập BCKTKT do Chủ tịch UBND cấp xã quyết định đầu tư.
- **Công trình tạm (Đ5 NĐ 140/2025):** UBND cấp xã chấp thuận địa điểm, quy mô, thời gian tồn tại công trình tạm (khoản 2 Điều 131 Luật XD cũ / Đ72 Luật 135/2025); trình tự theo quy định của UBND tỉnh.
- **Trật tự xây dựng (Đ19-20 QĐ 11/2026):** UBND cấp xã quản lý trật tự XD trên địa bàn (trừ trong KCN/KKT do BQL quản lý).

## V. NGƯỜI KÝ, NGƯỜI SOẠN (khớp `sct-laocai-org-vn`)

- Người ký theo **QĐ 7750/QĐ-SCT ngày 17/11/2026** (thay QĐ 6320/QĐ-SCT ngày 06/10/2026): QĐ giao PGĐ Hoàng Văn Thuân "lĩnh vực xây dựng chuyên ngành Công Thương (trừ các dự án thuộc lĩnh vực Năng lượng) theo quy định của pháp luật về xây dựng" ⇒ thẩm định BCNCKT/thiết kế, KTCTNT **mọi công trình công nghiệp** — công trình khai thác, chế biến khoáng sản (mỏ) lẫn công trình công nghiệp khác (kho VLNCN, kho hóa chất, nhà máy CN) → **KT. GIÁM ĐỐC / PHÓ GIÁM ĐỐC Hoàng Văn Thuân** (Thuân vắng → PGĐ Phạm Năng Chung); **công trình thuộc dự án năng lượng** → **PGĐ Nguyễn Trường Giang**. Hạ tầng CCN: QĐ 7750 ghi "quản lý cụm công nghiệp" cho PGĐ Nguyễn Đình Chiến và "xây dựng chuyên ngành Công Thương" cho PGĐ Thuân — hỏi Bạn khi phát sinh, không tự gán.
- Lịch sử người ký: 05/10–16/11/2026 (QĐ 6320/QĐ-SCT — lịch sử) công trình mỏ do PGĐ Thuân ký, công trình công nghiệp khác dự kiến PGĐ Nguyễn Đình Chiến (Bạn chốt 06/10/2026); trước 05/10/2026 PGĐ Thuân ký cả hai nhóm. Văn bản đã ban hành không sửa lại. Tờ trình UBND tỉnh quan trọng: GĐ Hoàng Chí Hiền (cân nhắc theo vụ việc).
- PTP QLCN phụ trách "tham gia quản lý các dự án công nghiệp": **Trần Trọng Trang**.
- **Lưu VT, CN:** văn bản về thẩm định BCNCKT/BCKTKT/thiết kế, KTCTNT, sự cố công trình công nghiệp → **CV Dũng** — Ngô Ngọc Dũng; kiểm duyệt nội bộ từ 10/7/2026: **PTP Nguyễn Hồng Vân** (thẩm định + KTCTNT thuộc phân công PTP Vân — xem skill `sct-laocai-org-vn`). Riêng công trình **kho VLNCN**, khi nghiệp vụ đan xen VLNCN thì phối hợp **CV Khôi** — Trần Đăng Khôi (từ 10/7/2026; trước đó CV Linh — Vũ Việt Linh) (xem plugin `kho-vlncn-sct-vn`, `sd-vlncn-sct-vn`).
- Ký hiệu: công văn `/SCT-CN`; thông báo `/TB-SCT`; tờ trình `/TTr-SCT`; báo cáo `/BC-SCT`; QĐ UBND `/QĐ-UBND`.

## VI. QUY TRÌNH TỔNG THỂ (công trình công nghiệp — SCT là CQCM về xây dựng)

```
GĐ1 CHUẨN BỊ DỰ ÁN → chủ trương đầu tư; lập BCNCKT/BCKTKT (Đ23-25 Luật 135; Đ27-30 NĐ 217)
GĐ2 THẨM ĐỊNH      → SCT thẩm định BCNCKT/BCKTKT + thiết kế (Đ26-27,29 Luật 135; Đ31-43 NĐ 217;
                     Đ7 QĐ 11/2026) → thông báo kết quả thẩm định
GĐ3 GIẤY PHÉP XD   → xin GPXD (nếu không thuộc diện miễn Đ43 Luật 135) HOẶC thông báo khởi công
                     kèm hồ sơ (công trình đã thẩm định BCNCKT → miễn GPXD, điểm e khoản 2 Đ43)
GĐ4 KHỞI CÔNG      → đủ điều kiện khởi công (Đ48 Luật 135); thông báo khởi công (Đ16 QĐ 11/2026);
                     quản lý chất lượng thi công (NĐ 207/2026)
GĐ5 NGHIỆM THU     → chủ đầu tư nghiệm thu (Đ57 Luật 135; Đ24 NĐ 207) → SCT KTCTNT với công trình
                     thuộc diện (Đ25-27 NĐ 207; Đ17 QĐ 11/2026) → thông báo chấp thuận kết quả
                     nghiệm thu (điều kiện đưa vào sử dụng)
GĐ6 KHAI THÁC      → bàn giao; bảo hành (Đ64 Luật 135); bảo trì, đánh giá an toàn (Đ34-41 NĐ 207);
                     xử lý sự cố nếu có (Đ45-49 NĐ 207); dừng khai thác khi cần (Đ67 Luật 135)
```

## VII. ANTI-ERROR RIÊNG LĨNH VỰC NÀY

1. **Luôn kiểm tra mốc 01/7/2026 và điều khoản chuyển tiếp — ĐỌC reference `11-chuyen-tiep-2026.md` TRƯỚC KHI CHỌN CĂN CỨ.** Công trình khởi công / hồ sơ tiếp nhận trước 01/7/2026 áp dụng NĐ 06/2021 + 175/2024 (Đ53 NĐ 207/2026; khoản 2 Đ76 NĐ 217/2026; Đ95 Luật 135/2025); từ 01/7/2026 áp NĐ 207/2026 + 217/2026. Ba mốc độc lập của một dự án (tiếp nhận hồ sơ / quyết định đầu tư / khởi công) có thể rơi vào các khung khác nhau — lập luận chuyển tiếp phải THÀNH VĂN trong phiếu trình và văn bản ban hành, không trộn căn cứ. Bản gốc khung cũ (NĐ 06/2021, NĐ 175/2024, TT 06/2021 + TT 02/2025) đã có trong `van-ban-goc/`. *(Bài học vụ Âu Lâu 8/2026: thẩm định BCNCKT theo khung mới cho hồ sơ tiếp nhận 18/3/2026 mà không lập luận khoản 2 Đ76.)*
2. **Không nhầm "phân định thẩm quyền 2 cấp" (NĐ 140/2025) đã bị bãi bỏ một phần:** Điều 8 NĐ 140/2025 và Điều 13 NĐ 144/2025 **đã bị NĐ 207/2026 bãi bỏ** — phần QLCL nay theo NĐ 207/2026. Kiểm tra trước khi viện dẫn.
3. **Công trình điện KHÔNG thuộc QLCN** — chuyển Phòng QLNL. Chỉ giữ ở QLCN: công nghiệp chế biến chế tạo, khoáng sản, hóa chất, VLNCN, CCN.
4. **Cấp huyện không còn** (sau 01/7/2025): mọi thẩm quyền cấp huyện cũ đã chuyển UBND cấp xã. Không viết "UBND huyện", "Phòng Kinh tế - Hạ tầng huyện". Địa danh: **xã + tỉnh Lào Cai**.
5. **Miễn GPXD ≠ miễn mọi thủ tục:** công trình miễn GPXD (Đ43 khoản 2 Luật 135, gồm công trình đã thẩm định BCNCKT, công trình tạm, cấp IV nhỏ...) vẫn phải **gửi thông báo khởi công kèm hồ sơ** (Đ43 khoản 3).
6. **KTCTNT là điều kiện đưa vào sử dụng:** công trình thuộc diện KTCTNT chỉ được khai thác sau khi có văn bản chấp thuận kết quả nghiệm thu (Đ57 Luật 135; Đ25 NĐ 207). Biên bản nghiệm thu của chủ đầu tư không thay thế.
7. **Phân biệt "thẩm định thiết kế" và "kiểm tra nghiệm thu":** hai nghiệp vụ khác nhau, ở hai giai đoạn khác nhau; công trình có thể miễn thẩm định nhưng vẫn thuộc diện KTCTNT và ngược lại. Không gộp.
8. **GATE mọi PDF đến; không tự điền số/ngày văn bản chưa ban hành;** render kiểm tra trước khi giao (qua `vbhc-vn`).
9. **Không dẫn nhầm cặp nghị định "sinh đôi" 207 ↔ 217:** NĐ 207/2026 = chất lượng - thi công - bảo trì - nghiệm thu; NĐ 217/2026 = dự án - thiết kế - thẩm định - GPXD. Cùng số điều nhưng nội dung khác hẳn (vd Đ26 NĐ 207 = thẩm quyền KTCTNT, Đ26 NĐ 217 = quy hoạch làm căn cứ lập BCNCKT). Trước trình ký: rà mọi cụm "Điều … Nghị định 2x7/2026" và đối chiếu TÊN ĐIỀU trong văn bản gốc. *(Lỗi thật vụ Âu Lâu.)*
10. **Thẩm tra thiết kế là nghĩa vụ hay bị bỏ sót:** công trình ảnh hưởng lớn AT-LICĐ (Phụ lục IV NĐ 217) bắt buộc THẨM TRA thiết kế làm cơ sở cho CĐT thẩm định (điểm a khoản 5 Đ26 + khoản 3 Đ29 Luật 135; khoản 4 Đ41 NĐ 217), kèm thẩm tra nội dung PCCC nếu thuộc diện thẩm định PCCC (điểm b khoản 5 Đ26). Công văn hướng dẫn DN về thiết kế sau TKCS phải nhắc CẢ thẩm tra, không chỉ "thẩm định, phê duyệt". *(Bài học vụ phân lân nung chảy 8/2026.)*
11. **Thời hạn thẩm định là thời hạn cứng (Đ37 NĐ 217):** nhóm C cấp II = 12 ngày làm việc từ khi hồ sơ hợp lệ; cần thêm → văn bản gia hạn NGAY, nêu lý do, chỉ 01 lần; ý kiến nội bộ liên phòng xin từ đầu, không dồn sát ngày ban hành. Sau 25/02/2026, đánh giá phù hợp quy hoạch tại Lào Cai đối chiếu **QĐ 525/QĐ-UBND** (điều chỉnh quy hoạch tỉnh hợp nhất), quy hoạch tỉnh Yên Bái cũ chỉ nêu ở phần quá trình pháp lý. *(Vụ Âu Lâu: 5 tháng không gia hạn; đánh giá theo quy hoạch cũ.)*
12. **Chỉ khẳng định điều có tài liệu đối chiếu; nội dung đánh giá theo đặc thù công trình:** không xác nhận "phù hợp" cho hạng mục không tồn tại (vd thang máy chữa cháy, gian lánh nạn ở TBA ngoài trời); không kết luận về năng lực/CCHN khi thành phần hồ sơ không có; văn bản trùng số/ngày/trích yếu trong danh mục → kiểm bản gốc, loại một; mọi con số xuất hiện ≥2 lần và mọi phép tính in trong văn bản (kể cả phí thẩm định nội suy TT 28/2023) phải tự khớp khi đối chiếu chéo thông báo ↔ phiếu trình ↔ hồ sơ. Chi tiết 8 nhóm lỗi: `vi-du-thuc-te/au-lau-110kv-tham-dinh-BCNCKT/README-BAI-HOC.md`.

13. ⭐ **Kiểm tra NHÓM LOẠI TRỪ trước khi kết luận công trình thuộc diện KTCTNT** (bổ sung 31/8/2026): khoản 1 Điều 25 NĐ 207/2026 loại trừ công trình thuộc điểm a khoản 1 Điều 69, các Điều 70, 71 và **72** (công trình xây dựng tạm) Luật 135/2025 — phần loại trừ đứng TRƯỚC cụm "bao gồm" nên chi phối cả ba điểm a, b, c. Một công trình tạm vẫn nằm trong Phụ lục IV NĐ 217/2026 mà vẫn được miễn KTCTNT; phải viết lập luận hai tầng thành văn. Khoản 1 Điều 24 **NĐ 06/2021 không có nhóm loại trừ này** và còn có tiêu chí "vốn đầu tư công" đã bị bỏ → hồ sơ vắt qua mốc phải áp khoản 3 Điều 53: khởi công trước 01/7/2026, thuộc diện theo NĐ 06/2021 nhưng không thuộc diện theo NĐ 207/2026 thì **DỪNG, không kiểm tra tiếp**. Chi tiết: reference `04` mục I.0, reference `06` mục V, reference `11` bảng quyết định.

14. **Gọi đúng tên tài liệu quản lý chất lượng:** không có "nhật ký giám sát" trong NĐ 06/2021 lẫn NĐ 207/2026. Nhà thầu thi công lập **nhật ký thi công xây dựng công trình** (k13 Đ15, Phụ lục IIa); tư vấn giám sát lập **báo cáo về công tác giám sát thi công xây dựng công trình** (k3 Đ20, Phụ lục IVa định kỳ/theo giai đoạn và IVb khi nghiệm thu); nhà thầu thiết kế lập **báo cáo đánh giá việc thực hiện giám sát tác giả** (Đ21). Yêu cầu tài liệu không có trong quy định là đặt thêm điều kiện trái pháp luật. Chi tiết: reference `04` mục I.0b.

15. **PCCC trong KTCTNT từ 15/9/2026 (NĐ 347/2026):** KTCTNT **không kèm kiểm tra nghiệm thu PCCC** (k5 Đ6 NĐ 105 đã bãi bỏ); không yêu cầu văn bản chấp thuận kết quả nghiệm thu PCCC của Công an trong hồ sơ; chỉ đối chiếu văn bản thẩm định thiết kế PCCC và biên bản nghiệm thu PCCC do chủ đầu tư tổ chức; thông báo KTCTNT nhắc CĐT khai báo CSDL PCCC và báo Công an tỉnh thời gian đưa vào hoạt động (CV 6501/CAT-PCCC). Không dẫn Điều 74 NĐ 217/2026 (đã bãi bỏ) — dẫn khoản 1 Điều 6 NĐ 105 sửa bởi NĐ 347.

16. **BIM là công cụ hỗ trợ, không phải thành phần hồ sơ tự đặt (bổ sung 02/12/2026):** chỉ yêu cầu dữ liệu BIM với công trình xây mới cấp II trở lên chưa có quyết định không áp dụng BIM của người quyết định đầu tư (k1, k3 Điều 8 NĐ 217/2026); dẫn Điều 8 NĐ 217 làm căn cứ, Hướng dẫn QĐ 1986/QĐ-BXD chỉ là tham khảo; không dẫn QĐ 348/QĐ-BXD (đã thay); không đòi BEP, EIR, CDE, định dạng gốc làm thành phần hồ sơ; văn bản thẩm định không viết câu xác nhận mô hình BIM đúng, đủ (mục 3.9 Hướng dẫn) — ref `13`.

## VIII. CẤU TRÚC PLUGIN

```
references/
  01-khung-phap-ly.md            Chi tiết từng văn bản, điều khoản, quan hệ thay thế - chuyển tiếp
  02-tham-quyen-3-cap.md         Bảng phân định bộ/tỉnh/xã; loại - cấp công trình; CQCM xây dựng
  03-tham-dinh-khoi-cong.md      Thẩm định BCNCKT/BCKTKT/thiết kế + điều kiện khởi công + QLCL thi công
  04-kiem-tra-nghiem-thu.md      KTCTNT: đối tượng, thẩm quyền, trình tự, văn bản đầu ra (NĐ 207, QĐ 11)
  05-giay-phep-xay-dung.md       GPXD: phải xin/miễn, thẩm quyền tỉnh-xã-BQL, hồ sơ, trình tự
  06-cong-trinh-tam.md           Công trình tạm Đ72 Luật 135; liên kết kho VLNCN tạm
  07-su-co-bao-tri-an-toan.md    Sự cố, giám định, bảo trì, đánh giá an toàn, dừng khai thác
  08-cong-trinh-cong-thuong.md   CHUYÊN SÂU: từng loại công trình ngành CT, ai thẩm định, cấp mấy
  09-hoi-dap-doanh-nghiep.md     FAQ trả lời DN + tham chiếu văn bản
  10-cap-cong-trinh.md           Cấp công trình theo TT 34/2026; bảng tra chuyên sâu công trình ngành CT
  11-chuyen-tiep-2026.md         GATE CHUYỂN TIẾP quanh mốc 01/7/2026: bảng quyết định khung áp dụng
                                 (Đ53 NĐ 207, Đ76 NĐ 217), 3 mốc thời gian, câu mẫu lập luận
  12-ky-cap-nhat-17-11-2026-tu-choi-dung-tham-dinh-bcnckt.md
                                 Hồ sơ BCNCKT chưa đạt: từ chối tiếp nhận (k2 Đ36), yêu cầu bổ sung một lần
                                 (5 ngày), tạm dừng (k4), dừng thẩm định sau 20 ngày (k5); vụ 7704/SCT-KS
                                 dolomit Cốc San: thiếu thẩm tra thiết kế, thiếu văn bản quy hoạch, cấp CT lệch
  13-bim-huong-dan-chung-qd-1986-bxd.md
                                 BIM: Điều 8 NĐ 217/2026 (đối tượng bắt buộc, nộp dữ liệu IFC, CQCM dùng BIM
                                 thẩm định - KTCTNT, mô hình hoàn công vào CSDL quốc gia) + Hướng dẫn chung
                                 QĐ 1986/QĐ-BXD 18/11/2026 (mục 3.6, 3.9, 3.3.9b); cách áp dụng tại Sở
mau-van-ban/                     Mẫu KH kiểm tra, TB nghiệm thu, CV thẩm định, phiếu trình
van-ban-goc/                     Luật 135/2025, NĐ 207/2026, NĐ 217/2026, NĐ 140/2025, NĐ 144/2025,
                                 QĐ 11/2026 (Lào Cai); nhóm CHUYỂN TIẾP: NĐ 06/2021, NĐ 175/2024,
                                 TT 06/2021 + TT 02/2025; TT 36/2026 (chi phí), TT 39/2026 (CSDL);
                                 TT 32/2026 (kiểm định, giám định, quan trắc — ref 07 mục VI);
                                 QĐ 1986/QĐ-BXD + Hướng dẫn chung BIM, sao y 1238/SY-VPUBND (ref 13)
vi-du-thuc-te/
  au-lau-110kv-tham-dinh-BCNCKT/ Case study thẩm định BCNCKT ĐZ+TBA 110kV Âu Lâu (Phòng QLNL, 8/2026):
                                 14 file hồ sơ + README-BAI-HOC.md (8 nhóm lỗi cần tránh + điểm làm đúng).
                                 CHỈ THAM KHẢO QUY TRÌNH — không clone văn bản làm mẫu.
```

## IX. QUY TẮC LÀM VIỆC

1. Trả lời/soạn thảo bằng tiếng Việt, văn phong hành chính.
2. Trước khi viện dẫn văn bản đến (PDF): chạy GATE trích số/ngày/người ký từ file.
3. Luôn xác định **mốc thời gian hiệu lực** (trước/sau 01/7/2026) trước khi chọn căn cứ pháp lý.
4. Không dùng dữ liệu hiện trạng (tên DN đang làm hồ sơ, tiến độ) từ skill làm dữ liệu thời sự — hỏi Bạn số liệu mới nhất.
5. Mọi mẫu văn bản khi xuất docx: theo thể thức NĐ 30/2020 qua skill `vbhc-vn`; render kiểm tra trước khi giao.
6. Khi số văn bản địa phương chưa chắc chắn: để trống + hỏi Bạn, không đoán.
7. Với công trình cụ thể, luôn chạy 3 câu hỏi mục III trước khi tư vấn thẩm quyền.
