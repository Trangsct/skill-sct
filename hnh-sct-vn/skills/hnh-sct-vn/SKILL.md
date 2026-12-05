---
name: hnh-sct-vn
description: "VẬN CHUYỂN HÀNG HÓA NGUY HIỂM (HHNH), Sở Công Thương Lào Cai. Kích hoạt: giấy phép vận chuyển HHNH, GP-SCT, thẩm định hồ sơ, loại 1 (trừ VLNCN, tiền chất thuốc nổ) 2 3 4 5 8 9, xăng dầu, axit, NH3, LPG, người áp tải, NĐ 161/2024. 4 nghiệp vụ: (1) thẩm định, tham mưu cấp/điều chỉnh/cấp lại/thu hồi Giấy phép - cả 7 loại do Giám đốc Sở ký theo ủy quyền QĐ 1696 (sửa đổi tại QĐ 2848/QĐ-UBND ngày 14/8/2026), mã TTHC 1.013340/50/51 và 1.014967/68/69; (2) hướng dẫn doanh nghiệp thủ tục, hồ sơ, điều kiện phương tiện, người lái xe, người áp tải, tập huấn, bao bì, biểu trưng; (3) kiểm tra chuyên ngành (NĐ 217/2025); (4) báo cáo. Kèm văn bản gốc, biểu mẫu, checklist, ví dụ thực tế: Giấy phép đã cấp, biên bản thẩm định, bộ hồ sơ doanh nghiệp mẫu chuẩn nhóm loại 8 (axit ăn mòn, công-ten-nơ bồn ISO tank). Chuyên sâu xuyên biên giới Việt - Trung, cửa khẩu Kim Thành. Kết hợp hc-sct-vn; tiền chất 5.1 (amoni nitrat) vẫn cấp loại 5. Từ khóa thêm: NĐ 105/2025, TT 26/2026, Điều 51 Luật 36/2024, QĐ 1213/QĐ-BCT, Phụ lục I."
---

# hnh-sct-vn - Plugin lớn HHNH: cấp phép, thẩm định, trả lời DN, kiểm tra, báo cáo (Sở Công Thương Lào Cai)

> **Tra văn bản gốc (Bạn chốt 09/10/2026, áp dụng mọi plugin):** đọc `van-ban-goc/00-DANH-MUC-CHUNG.md` và chạy `python3 scripts/tim_van_ban.py "<số hiệu hoặc cụm từ>"` TRƯỚC khi kết luận văn bản nào chưa có trong kho. Văn bản đã có trong danh mục thì phải mở toàn văn `.txt` cùng tên đặt cạnh bản gốc để trích; cấm trả lời "không có tài liệu", "chưa có trong gói", "không mở được toàn văn", "tra mạng khi cần nguyên văn". Khi Bạn gửi văn bản quy phạm pháp luật trong phiên: (a) đọc số, ngày, cơ quan, người ký bằng script (GATE), không đọc bằng mắt; (b) đặt tên `YYYY.MM.DD-SỐ.KÝ.HIỆU-Tên-trích-yếu-ngắn`, giữ nguyên định dạng gốc; (c) lưu vào `van-ban-goc/` của plugin chủ theo lĩnh vực, không nhân bản sang plugin khác; (d) sinh `.txt` bằng `scripts/trich_chu_van_ban_goc.py`; (e) chạy `scripts/build_so_cai_van_ban_goc.py` ở gốc kho để cập nhật danh mục; (f) cập nhật reference tóm tắt + CHANGELOG; (g) push, mở PR. Phiên không có quyền ghi kho thì nói ngay ở câu đầu và hướng dẫn Bạn dùng Hộp thư nạp kho `_inbox/` trên GitHub (`_inbox/README.md`, 6 bước), không được chỉ tóm tắt rồi bỏ qua tệp.

> **Lấy toàn văn văn bản quy phạm pháp luật từ thuvienphapluat.vn — TỰ ĐỘNG, không chờ Bạn nhắc (Bạn chốt 27/11/2026; quy trình đã chạy được 26/11/2026; áp dụng mọi plugin):** cần toàn văn một luật, nghị định, thông tư, quyết định… mà MCP `sct-tra-cuu` (`tra_phap_luat`, `tra_van_ban`, `tra_reference`) và `scripts/tim_van_ban.py` đều không có (thường là văn bản ngoài lĩnh vực công thương, vd Nghị định 335/2025/NĐ-CP về đánh giá công chức) thì tự lấy qua trình duyệt trên máy Bạn, không hỏi lại: (1) WebSearch chỉ dùng để tìm đường dẫn trang văn bản trên thuvienphapluat.vn (bản tóm tắt của báo không thay được toàn văn); WebFetch bị chặn ở thuvienphapluat.vn, luatnguyen, congbao.chinhphu.vn — không thử lại, không vòng qua bằng curl; (2) nạp công cụ Claude in Chrome trong MỘT lần ToolSearch (`list_connected_browsers`, `select_browser`, `tabs_context_mcp`, `tabs_create_mcp`, `navigate`, `get_page_text`, `javascript_tool`, `computer`, `tabs_close_mcp`); máy có 2 Chrome kết nối thì `select_browser` trước, Bạn không chỉ định thì chọn Browser 1; Chrome không kết nối thì làm y các bước bằng trình duyệt tích hợp của ứng dụng Claude; (3) mở tab mới (`tabs_context_mcp` createIfEmpty) → `navigate` tới trang văn bản → `get_page_text`; (4) `get_page_text` cắt ở 50.000 ký tự nên thường mất Phụ lục, mẫu biểu ở cuối — đây là giới hạn công cụ, KHÔNG phải trang chặn, không vội kết luận phải đăng nhập; lấy phần còn thiếu bằng `javascript_tool`: đọc `document.body.innerText`, cắt từ mốc (vd `lastIndexOf('PHỤ LỤC II')`), chuẩn hóa bớt xuống dòng và chuỗi dấu chấm, gán vào biến `window.__vb` rồi trả từng khúc khoảng 1.000–1.600 ký tự, ghép đủ đến hết văn bản; (5) trang đòi đăng nhập: tài khoản cơ quan đã lưu sẵn trong Chrome, chỉ bấm nút Đăng nhập, KHÔNG BAO GIỜ gõ mật khẩu; tài khoản dùng chung tối đa 5 người — hiện cảnh báo "có 1 người khác bị Đăng xuất" thì bấm Đồng ý luôn, không hỏi Bạn (quy tắc cơ quan: nhiều người đăng nhập thì ưu tiên người đăng nhập sau, người đang làm; người đăng nhập trước thường lấy văn bản xong để treo — Bạn chốt 27/11/2026); (6) lấy xong đóng tab (`tabs_close_mcp`); (7) đối chiếu số, ngày, cơ quan ban hành, trích yếu trên trang với văn bản cần tìm (số trùng khác năm là văn bản khác: 303/2025 ≠ 303/2026); (8) lưu vào kho để lần sau không phải lấy lại: tệp `.txt` toàn văn đặt tên `YYYY.MM.DD-SỐ.KÝ.HIỆU-Tên-trích-yếu-ngắn.txt`, dòng đầu ghi "Nguồn: thuvienphapluat.vn, lấy ngày dd/mm/yyyy", vào `van-ban-goc/` của plugin chủ theo lĩnh vực (ngoài mọi lĩnh vực → `vbhc-vn`), chạy `scripts/build_so_cai_van_ban_goc.py`, push, mở PR và merge; phiên không có quyền ghi kho thì vẫn giao tệp và hướng dẫn Bạn nạp qua Hộp thư `_inbox/`; (8b) VĂN BẢN DÀI (Bạn chốt 27/11/2026, đã chạy được): `javascript_tool` chỉ trả khoảng 1.100 ký tự mỗi lần, `get_page_text` 50.000 ký tự, máy ảo đám mây bị thuvienphapluat, luatvietnam chặn, nút "Tải về" không ra tệp đọc được — nên chuyển qua Google Docs: (i) trong trang thuvienphapluat dùng `javascript_tool` `fetch` (credentials include) các trang văn bản cần lấy, lấy chữ phần tử `.content1` (đổi `br`, `p`, `tr` thành xuống dòng), nối nhiều văn bản vào một chuỗi có dòng phân cách `=====VANBAN <số hiệu> =====`, đặt vào một `textarea`, chọn hết rồi `computer` phím ctrl+c; (ii) tạo Google Docs bằng `mcp__Google_Drive__create_file` (mimeType document) trong thư mục Drive "Văn bản QPPL tải từ thuvienphapluat" (id 1fgC7yr2I49TH7Te6Mu8KL--V-p7R8fwJ), mở tài liệu trong Chrome, bấm vào thân rồi ctrl+shift+v; (iii) chờ khoảng 10 giây, `mcp__Google_Drive__download_file_content` exportMimeType text/plain — tệp tự lưu vào máy ảo, tách theo dòng phân cách; tài liệu giữ lại trong thư mục Drive cho Bạn; (9) Bạn cần file thì dựng Word: Times New Roman 13, lề trên, dưới 2 cm, trái 3 cm, phải 2 cm; Chương, Mục, tiêu đề in đậm căn giữa; "Điều n." in đậm; soi bản PDF kiểm tra trang trắng rồi mới giao. Chỉ khi cả Chrome lẫn trình duyệt tích hợp không kết nối được, hoặc trang không có văn bản, mới báo Bạn tải bổ sung.

> **GATE cấp GIẤY PHÉP, GIẤY CHỨNG NHẬN — ĐÚNG THÔNG TIN, ĐÚNG MẪU (Bạn chốt 13/11/2026, áp dụng mọi plugin có việc cấp phép):** (1) **Dữ kiện nhận dạng tổ chức** ghi trong giấy phép, giấy chứng nhận (tên và loại hình; mã số doanh nghiệp; cơ quan cấp đăng ký; ngày đăng ký lần đầu và lần thay đổi gần nhất; trụ sở; điện thoại) phải đọc một lượt từ **bản gốc đăng ký kinh doanh trong hồ sơ** và viết lại CẢ CỤM. Cấm chép từ giấy phép, giấy chứng nhận đã cấp trước đó, từ văn bản đề nghị, báo cáo hay phương án của doanh nghiệp — các tài liệu này thường chép lại bản cũ nên cùng sai một nguồn, đối chiếu chéo giữa chúng không phát hiện được. Cấm sửa một phần của câu (cập nhật ngày mà giữ lại mã số cũ). Hồ sơ cấp lại, cấp điều chỉnh tuy không bắt buộc nộp bản đăng ký kinh doanh vẫn phải có bản để đối chiếu; không có thì đề nghị doanh nghiệp gửi bản chụp hoặc tra Cổng thông tin quốc gia về đăng ký doanh nghiệp, không chép số cũ. Bản đăng ký cấp từ 2025 do **Phòng Doanh nghiệp và Đăng ký kinh doanh - Sở Tài chính** cấp, không còn Sở Kế hoạch và Đầu tư — ghi đúng cơ quan in trên chính bản được viện dẫn. Kiểm nhanh: hai chữ số đầu của mã số gắn với tỉnh nơi đăng ký (Tuyên Quang 5000…, Yên Bái cũ 5200…, Lào Cai 5300…, Hà Nội 01…) — lệch với cơ quan cấp ghi trong câu là dấu hiệu nhầm, dừng lại mở bản gốc. Trước khi xuất file chạy `python3 scripts/kiem_tra_dkdn.py "<dự thảo.docx>" --dkdn "<bản đăng ký kinh doanh.pdf>"`. (2) **Đúng mẫu:** giấy phép, giấy chứng nhận, quyết định đã có mẫu tại văn bản quy phạm pháp luật thì dựng đúng mẫu đó — không tự sáng tạo, không thêm bớt mục, không đổi cách trình bày; thấy cần khác mẫu phải báo Bạn trước và chỉ làm khi Bạn đồng ý. (3) **Đã ban hành mà sai:** theo khoản 3 Điều 18 Nghị định số 30/2020/NĐ-CP — sai sót về **nội dung** thì sửa đổi, thay thế bằng văn bản có hình thức tương đương (ban hành giấy phép, giấy chứng nhận mới ghi rõ thay thế văn bản cũ, giữ nguyên các nội dung còn lại); sai sót về **thể thức, kỹ thuật trình bày, thủ tục ban hành** thì đính chính bằng công văn. Không dùng thủ tục cấp lại, cấp điều chỉnh để sửa lỗi của cơ quan, không yêu cầu doanh nghiệp nộp hồ sơ mới. **Chọn hình thức xử lý theo đề nghị của doanh nghiệp** (Bạn chốt 13/11/2026): doanh nghiệp là bên sử dụng văn bản nên đề xuất bằng văn bản hình thức cần xử lý; Sở xem xét, giải quyết theo đề nghị đó trong khuôn khổ khoản 3 Điều 18 nêu trên, không tự chọn thay doanh nghiệp và không hỏi lại Bạn để quyết. Chưa có văn bản đề nghị thì thông báo cho doanh nghiệp chỗ sai và hướng xử lý, chờ đề nghị. Kèm theo: rà các văn bản khác đã cấp cho cùng doanh nghiệp (lỗi thường chép lan) và cập nhật cơ sở dữ liệu. Nguồn: vụ Giấy phép sử dụng VLNCN ghi sai mã số doanh nghiệp do chép từ giấy phép cũ (anti-error 38, sd-vlncn-sct-vn).

## I. KHI NÀO DÙNG SKILL NÀY

Kích hoạt skill khi xử lý bất kỳ việc nào sau đây:

- Thẩm định hồ sơ và tham mưu cấp mới, cấp điều chỉnh, cấp lại, thu hồi Giấy phép vận chuyển hàng hóa nguy hiểm (sau đây gọi tắt là Giấy phép) loại 1 (trừ vật liệu nổ công nghiệp, tiền chất thuốc nổ), loại 2, loại 3, loại 4, loại 5, loại 8, loại 9. (Cập nhật: từ 29/5/2026 loại 5 và loại 8 cũng do UBND cấp tỉnh cấp - xem mục III.) Cụm "trừ vật liệu nổ công nghiệp, tiền chất thuốc nổ" chỉ loại trừ TRONG loại 1; tiền chất thuốc nổ thuộc loại 5, nhóm 5.1 (amoni nitrat UN 1942, natri clorat, kali clorat, kali perclorat, kali nitrat, natri nitrat) VẪN thuộc thủ tục này (nguyên tắc 30).
- Trả lời, giải đáp, hướng dẫn cho doanh nghiệp, hợp tác xã, hộ kinh doanh trên địa bàn tỉnh về thủ tục, hồ sơ, điều kiện.
- Soạn công văn hướng dẫn, thông báo bổ sung hồ sơ, tờ trình, quyết định, báo cáo liên quan đến lĩnh vực vận chuyển hàng hóa nguy hiểm.
- Xác định thẩm quyền cấp phép, phân định ranh giới với cơ quan khác (Bộ Công an, Bộ Quốc phòng, Cục Hóa chất - Bộ Công Thương, cơ quan năng lượng nguyên tử).
- Xử lý các trường hợp đặc thù: doanh nghiệp hoặc phương tiện nước ngoài; vận chuyển xuyên biên giới Việt - Trung qua cửa khẩu Lào Cai; vận chuyển qua hầm, phà; vận chuyển bằng đường sắt, đường thủy nội địa; trường hợp miễn cấp phép theo ngưỡng khối lượng.
- Tư vấn về tập huấn an toàn hàng hóa nguy hiểm, người áp tải, bao bì, nhãn, biểu trưng nguy hiểm.
- **Thẩm định hồ sơ:** áp dụng cây quyết định, checklist và Phiếu thẩm định (reference 11).
- **Kiểm tra chuyên ngành:** xây dựng kế hoạch, tổ chức cuộc kiểm tra việc chấp hành pháp luật vận chuyển HHNH, lập biên bản kiểm tra, kết luận (reference 12 - theo NĐ 217/2025, KHÔNG còn "thanh tra chuyên ngành").
- **Báo cáo cấp trên, thống kê:** báo cáo định kỳ, đột xuất (sự cố), chuyên đề; bộ chỉ tiêu thống kê (reference 13).
- **Tra cứu văn bản gốc:** mở bộ văn bản gốc kèm theo trong `van-ban-goc/` theo mục lục (reference 15).

**Xử phạt vi phạm hành chính (lập biên bản VPHC, ra quyết định XPVPHC) KHÔNG xử lý trong plugin này** mà thuộc **plugin xử phạt riêng `xp-sct-vn`** (dùng chung cả Sở). Plugin HHNH chỉ thực hiện **thu hồi Giấy phép** (biện pháp của cơ quan cấp phép - reference 06) và **chuyển hồ sơ/kiến nghị** khi phát hiện vi phạm khi kiểm tra (reference 12).

### Liên kết hệ sinh thái plugin/skill (gọi đúng plugin khi việc chạm ranh giới)

| Tình huống chạm ranh giới | Plugin/skill gọi kèm | Nội dung liên quan |
|---|---|---|
| Soạn văn bản kết quả (CV, GP, TTr, QĐ, BC) | `vbhc-vn` | Thể thức NĐ 30/2020, template Chế độ A/B, tên file chuẩn |
| Nhận PDF văn bản đến (hồ sơ DN, văn bản chỉ đạo) | `vbhc-pdf-reader-vn` | Đọc đúng số/ngày/người ký từ file gốc |
| Xác định người ký, dòng Lưu CN, phòng chủ trì | `sct-laocai-org-vn` | Phân công BGĐ, chuyên viên QLCN |
| ⭐ MỌI hồ sơ hàng là hóa chất (loại 5, 8, khí độc 2.3: NH3, clo, axit, chất oxy hóa) - BẮT BUỘC thẩm định, nhận xét kết hợp (nguyên tắc 29, mục VI-a) | `hc-sct-vn` | GCN đủ điều kiện SX/KD hóa chất; Kế hoạch phòng ngừa, ứng phó sự cố hóa chất; khai báo hóa chất nhập khẩu; huấn luyện an toàn hóa chất (Luật 69/2025, NĐ 24-26/2026). Phương án ứng cứu "sự cố hóa chất" điểm d khoản 1 Điều 15 NĐ 161 đối chiếu chéo với KH phòng ngừa sự cố hóa chất của DN; SDS/MSDS dùng chung để phân loại |
| VLNCN (loại 1, đã trừ khỏi thủ tục này) | `sd-vlncn-sct-vn`, `kho-vlncn-sct-vn`, `hl-vlncn-sct-vn` | GP sử dụng VLNCN, PANM, kho, huấn luyện KTAT - pháp luật chuyên ngành riêng; XNK VLNCN thuộc tỉnh từ 01/7/2026 (Điều 27 TT 26/2026) |
| Tiền chất thuốc nổ loại 5.1 (amoni nitrat, clorat, perclorat, nitrat) | `sd-vlncn-sct-vn` (Luật 42/2024 Điều 43, 47; TT 75/2024/TT-BCA) | Sở VẪN cấp Giấy phép HHNH loại 5; song song là giấy phép vận chuyển tiền chất thuốc nổ của Công an và giấy phép nhập khẩu - nguyên tắc 30 |
| Điều kiện PCCC vận chuyển, Điều 44 NĐ 105/2025, cửa hàng xăng dầu/kho LPG của DN | `pccc-sct-vn` | Nội dung chi tiết Điều 44; PCCC 8 lĩnh vực ngành Công Thương |
| Điểm đến/kho hàng trong KCN, CCN (Tằng Loỏng...) | `kcn-ccn-vn` | Vị trí xã, hiện trạng, đầu mối BQL |
| Lập biên bản VPHC, ra QĐ xử phạt | `xp-sct-vn` (plugin riêng) | Toàn bộ trình tự xử phạt |
| Công trình xây dựng liên quan (kho, trạm chiết nạp của DN vận chuyển) | `xd-sct-vn` | Thẩm định thiết kế, KTCTNT công trình công nghiệp |

## II. KHUNG PHÁP LÝ — danh mục rút gọn (toàn văn diễn giải từng văn bản: `references/18-khung-phap-ly-tong-hop.md`)

Toàn bộ số/ngày dưới đây đã xác minh từ văn bản gốc. TUYỆT ĐỐI không thay đổi, không tự điền số/ngày khác. Khi cần dẫn điều khoản, mốc hiệu lực, nội dung chuyển tiếp: mở ref 18 (và ref 01, 09).

- **1.** Luật Trật tự, an toàn giao thông đường bộ số 36/2024/QH15 ngày 27/6/2024 (hiệu lực 01/01/2025)
- **1a.** Luật Đường bộ số 35/2024/QH15 ngày 27/6/2024
- **2.** Nghị định số 161/2024/NĐ-CP ngày 18/12/2024 (hiệu lực 01/01/2025)
- **3.** Nghị định số 34/2024/NĐ-CP ngày 31/3/2024 (hiệu lực 15/5/2024)
- **4.** Luật Phòng cháy, chữa cháy và cứu nạn, cứu hộ số 55/2024/QH15 ngày 29/11/2024 (hiệu lực 01/7/2025)
- **5.** Nghị định số 105/2025/NĐ-CP ngày 15/5/2025 (hiệu lực 01/7/2025)
- **6.** Nghị định số 146/2025/NĐ-CP ngày 12/6/2025
- **7.** Nghị định số 139/2025/NĐ-CP ngày 12/6/2025
- **8.** Thông tư số 38/2025/TT-BCT ngày 19/6/2025 (hiệu lực 01/7/2025)
- **9.** Thông tư số 26/2026/TT-BCT ngày 20/5/2026 (hiệu lực **29/5/2026**, do Thứ trưởng Phan Thị Thắng ký)
- **10.** Thông tư số 15/2026/TT-BCT ngày 25/3/2026 (hiệu lực 10/4/2026)
- **11.** Nghị quyết số 19/2026/NQ-CP
- **12.** Nghị quyết số 66.18/2026/NQ-CP ngày 18/5/2026
- **13.** Văn bản số 2265/BCT-ATMT ngày 02/4/2026
- **13a.** Quyết định số 1213/QĐ-BCT ngày 22/5/2026
- **14.** Văn bản của Chủ tịch UBND tỉnh Lào Cai
- **15.** Quyết định số 1696/QĐ-UBND ngày 15/5/2026 của UBND tỉnh Lào Cai
- **15a.** QUYẾT ĐỊNH SỐ 2848/QĐ-UBND NGÀY 14/8/2026 CỦA UBND TỈNH LÀO CAI
- **16.** Nghị định thư giữa Chính phủ Việt Nam và Chính phủ Trung Quốc
- **17.** Nghị định số 158/2024/NĐ-CP
- **18.** Luật Thanh tra số 84/2025/QH15 ngày 25/6/2025 (hiệu lực 01/7/2025)
- **19.** Nghị định số 217/2025/NĐ-CP ngày 05/8/2025

## III. CHUỖI THẨM QUYỀN - HIỂU ĐÚNG ĐỂ KHÔNG NHẦM (cốt lõi nhất)

Đây là nội dung dễ sai nhất và là lý do skill này tồn tại. Nếu chỉ đọc Điều 14 Nghị định 161/2024/NĐ-CP sẽ kết luận SAI rằng Bộ Công an cấp loại 1, 2, 3, 4, 9. Thực tế thẩm quyền đã dịch chuyển qua một chuỗi văn bản:

**Bộ Công an (theo Điều 14 NĐ 161/2024 gốc) → Bộ Công Thương (NĐ 105/2025 bãi bỏ khoản 1 Điều 14, Điều 19 và sửa khoản 3 Điều 14 NĐ 161; Điều 44 NĐ 105/2025) → phân cấp cho UBND cấp tỉnh (Điều 8 TT 38/2025, sửa bởi Điều 3 TT 15/2026, nay là Điều 25 TT 26/2026 - bản hiện hành) → UBND tỉnh Lào Cai ủy quyền cho Giám đốc Sở Công Thương.**

Lưu ý cập nhật (tháng 8/2026): bản sửa Điều 8 TT 38/2025 hiện hành là bản tại **Điều 25 Thông tư 26/2026/TT-BCT** (hiệu lực 29/5/2026), thay cho hiệu lực bản sửa tại Điều 3 TT 15/2026. **Thay đổi quan trọng từ 29/5/2026:** ngoài loại 1 (trừ VLNCN/tiền chất thuốc nổ), 2, 3, 4, 9 (phân cấp theo khoản 2 Điều 8), TT 26/2026 còn giao **loại 5 và loại 8 cho UBND cấp tỉnh** (khoản 1 Điều 8). Tức UBND cấp tỉnh nay cấp Giấy phép cho **loại 1 trừ VLNCN/tiền chất thuốc nổ, 2, 3, 4, 5, 8, 9**. Cục Hóa chất - Bộ Công Thương KHÔNG còn là cơ quan cấp loại 5, 8. Tại Lào Cai: loại 1,2,3,4,9 đã ủy quyền Giám đốc Sở theo QĐ 1696; **loại 5,8 được ủy quyền bổ sung cho Giám đốc Sở bằng QĐ 2848/QĐ-UBND ngày 14/8/2026 sửa đổi, bổ sung QĐ 1696 (mục II.15a) - từ 14/8/2026 Giám đốc Sở ký cả 7 loại.**

Phân định thẩm quyền cấp Giấy phép hiện hành theo loại hàng:

| Loại hàng hóa nguy hiểm | Cơ quan cấp Giấy phép hiện hành |
|---|---|
| Loại 1 (trừ vật liệu nổ công nghiệp, tiền chất thuốc nổ), loại 2, loại 3, loại 4, loại 9 | UBND cấp tỉnh (Lào Cai: ủy quyền Giám đốc Sở Công Thương) cho tổ chức, cá nhân đặt trụ sở chính hoặc chi nhánh trên địa bàn tỉnh - khoản 2 Điều 8 TT 38/2025 (sửa bởi Điều 25 TT 26/2026) |
| Loại 5, loại 8 | **UBND cấp tỉnh** - khoản 1 Điều 8 TT 38/2025 (sửa bởi Điều 25 TT 26/2026), hiệu lực 29/5/2026; khoản 1 KHÔNG kèm điều kiện trụ sở/chi nhánh. Lào Cai: **từ 14/8/2026 Giám đốc Sở ký theo ủy quyền bổ sung tại QĐ 2848/QĐ-UBND (mục II.15a)**, mã TTHC 1.013340/1.013350/1.013351. Giai đoạn 29/5-13/8/2026: Sở thẩm định, trình UBND tỉnh ký; trước 29/5/2026 do Cục Hóa chất cấp |
| Vật liệu nổ công nghiệp, tiền chất thuốc nổ xếp trong loại 1 | Theo pháp luật về vũ khí, vật liệu nổ, công cụ hỗ trợ, tiền chất thuốc nổ (khoản 3 Điều 1 NĐ 161; plugin `sd-vlncn-sct-vn`) - KHÔNG thuộc thủ tục này |
| Tiền chất thuốc nổ thuộc loại 5, nhóm 5.1 (amoni nitrat UN 1942, natri clorat UN 1495, kali clorat UN 1485, kali perclorat UN 1489, kali nitrat UN 1486, natri nitrat UN 1498) | **UBND cấp tỉnh như hàng loại 5** (khoản 1 Điều 8) - Lào Cai: Giám đốc Sở ký theo ủy quyền; kèm câu "không thay thế giấy phép vận chuyển, giấy phép nhập khẩu tiền chất thuốc nổ" (tiền lệ 516/GP-BCT, 112/GP-HC, 5869/GP-SCT - nguyên tắc 30) |
| Loại 6 (chất độc, chất gây nhiễm bệnh) | Theo phân công tại NĐ 161 (Bộ Y tế, Bộ Nông nghiệp và Môi trường tùy nhóm) |
| Loại 7 (chất phóng xạ) | Theo pháp luật về năng lượng nguyên tử |
| Hóa chất bảo vệ thực vật | UBND cấp tỉnh (theo khoản 4 Điều 14 NĐ 161 - đầu mối Sở Nông nghiệp và Môi trường, không thuộc Sở Công Thương) |
| Tổ chức, doanh nghiệp thuộc Bộ Quốc phòng | Bộ Quốc phòng |

**Nguyên tắc bất biến về thẩm quyền:**
- Phạm vi Sở Công Thương Lào Cai xử lý gồm loại 1 (trừ VLNCN, tiền chất thuốc nổ), 2, 3, 4, 5, 8, 9 - loại 1,2,3,4,9 Sở ký theo ủy quyền QĐ 1696; loại 5, 8 Sở ký theo ủy quyền bổ sung tại QĐ 2848/QĐ-UBND từ 14/8/2026. Câu hỏi về loại 6, loại 7, hóa chất BVTV, VLNCN và tiền chất thuốc nổ xếp trong loại 1 phải chuyển đúng đầu mối, không tự nhận. Tiền chất thuốc nổ loại 5.1 thì Sở thụ lý như hàng loại 5, KHÔNG từ chối vì là tiền chất (nguyên tắc 30; lỗi đã mắc - sổ lỗi L001).
- Điều kiện địa bàn: tổ chức, cá nhân phải đặt **trụ sở chính HOẶC chi nhánh** trên địa bàn tỉnh Lào Cai.
- Giấy phép **có hiệu lực trên toàn quốc** (không bị giới hạn trong tỉnh), thời hạn theo đề nghị của người vận tải nhưng **tối đa 24 tháng và không quá niên hạn sử dụng phương tiện**.

**Ai ký Giấy phép - theo QĐ 1696/QĐ-UBND ngày 15/5/2026, được sửa đổi, bổ sung tại QĐ 2848/QĐ-UBND ngày 14/8/2026:**
- **Loại 1 (trừ VLNCN/tiền chất thuốc nổ), 2, 3, 4, 9 → mô hình ủy quyền:** lãnh đạo Sở ký trực tiếp Giấy phép, dùng hình thức văn bản và con dấu của Sở Công Thương (theo QĐ 1696). Thực tế các Giấy phép đã phát hành đến 04/10/2026 do **KT. GIÁM ĐỐC - PHÓ GIÁM ĐỐC Hoàng Văn Thuân** ký (lịch sử); Giấy phép 07/10–16/11/2026 do PGĐ Nguyễn Đình Chiến ký (lịch sử); **nay PGĐ Hoàng Văn Thuân ký** (Bạn chốt 25/11/2026 chuyển HHNH sang PGĐ Thuân, cùng hóa chất, VLNCN theo QĐ 7750/QĐ-SCT ngày 17/11/2026; Thuân vắng → PGĐ Phạm Năng Chung) - xem thể thức chuẩn tại reference 16 mục 2 và bản gốc tại vi-du-thuc-te/giay-phep-da-cap/.
- **Loại 5, 8 → từ 14/8/2026 cùng mô hình ủy quyền:** Giám đốc Sở ký theo ủy quyền như loại 1,2,3,4,9 - con dấu Sở; căn cứ trong Giấy phép dẫn "Quyết định số 1696/QĐ-UBND ngày 15/5/2026... (được sửa đổi, bổ sung tại Quyết định số 2848/QĐ-UBND ngày 14/8/2026...)" và **khoản 1** Điều 8 TT 38/2025 (sửa bởi Điều 25 TT 26/2026). Hồ sơ tiếp nhận trong giai đoạn 29/5-13/8/2026: Sở thẩm định, trình UBND tỉnh ký.

Mã TTHC đã công bố (theo Phụ lục QĐ 2848/QĐ-UBND, nguồn QĐ 1213/QĐ-BCT ngày 22/5/2026): loại 1 (trừ VLNCN/TCTN), 2, 3, 4, 9: cấp mới 1.014967; cấp điều chỉnh 1.014968; cấp lại 1.014969. **Loại 5, 8: cấp mới 1.013340; cấp điều chỉnh 1.013350; cấp lại 1.013351.**

## IV. CÁC REFERENCE FILES (đọc khi cần đào sâu)

Đọc file tương ứng trong thư mục `references/` khi xử lý chi tiết:

- `01-chuoi-tham-quyen.md` - Chi tiết chuỗi thẩm quyền, căn cứ từng văn bản, ai ký, mã TTHC, xử lý câu hỏi "ai cấp loại này".
- `02-thanh-phan-ho-so.md` - Thành phần hồ sơ cấp mới, cấp điều chỉnh, cấp lại; các mẫu Phụ lục; checklist thẩm định hồ sơ.
- `03-trinh-tu-thu-tuc.md` - Trình tự, thời hạn giải quyết (05/03/02 ngày làm việc), các bước nội bộ, cách nộp hồ sơ, xử lý hồ sơ thiếu.
- `04-dieu-kien-tuan-thu.md` - Điều kiện phương tiện, người lái xe/người áp tải, tập huấn an toàn, bao bì - thùng chứa, nhãn, biểu trưng nguy hiểm.
- `05-trach-nhiem-cac-ben.md` - Trách nhiệm người thuê vận tải, người vận tải, người lái xe, người áp tải (Điều 28-30 NĐ 161); nghĩa vụ song song theo Luật Đường bộ 35/2024 (giấy vận tải, đóng gói - ký/mã hiệu, cử người áp tải); hồ sơ vận chuyển; chế độ báo cáo, lưu giữ.
- `06-thu-hoi-mien-cap.md` - Các trường hợp thu hồi Giấy phép và hệ quả (30/60 ngày); các trường hợp miễn cấp Giấy phép theo ngưỡng khối lượng; từ chối cấp phép.
- `07-truong-hop-dac-thu.md` - Doanh nghiệp/phương tiện nước ngoài; vận chuyển xuyên biên giới Việt - Trung qua Lào Cai; qua hầm/phà; đường sắt, đường thủy; chuyển tiếp giấy phép cũ.
- `08-faq-doanh-nghiep.md` - Bộ câu hỏi - trả lời mẫu để giải đáp doanh nghiệp; ngôn ngữ hướng dẫn chuẩn.
- `09-cap-nhat-phap-ly-2026.md` - **Cập nhật pháp lý mới nhất (NĐ 105/2025, TT 38/2025, TT 15/2026, TT 26/2026):** nội dung Điều 44 khoản 4 NĐ 105, Điều 25 + Điều 26 TT 26/2026, thẩm quyền hiện hành (loại 5,8 chuyển về UBND cấp tỉnh), người áp tải theo khối lượng. ĐỌC FILE NÀY trước khi kết luận thẩm quyền/áp tải.
- `10-danh-muc-phu-luc-1.md` - **Cấu trúc Danh mục Phụ lục I NĐ 161 (đã đối chiếu bản gốc):** Danh mục chỉ có 6 cột, KHÔNG có cột ngưỡng khối lượng (cột cuối là số hiệu nguy hiểm). Kèm bảng tra nhanh số UN/loại/số hiệu nguy hiểm các mặt hàng thường gặp ở Lào Cai (trích đúng Phụ lục I).
- `11-tham-dinh-quy-trinh.md` - **Quy trình thẩm định:** cây quyết định 6 bước, checklist thẩm định chi tiết từng tài liệu, mẫu Phiếu thẩm định nội bộ, 8 lỗi thẩm định thường gặp. ĐỌC khi thẩm định hồ sơ.
- `12-kiem-tra-chuyen-nganh.md` - **Kiểm tra chuyên ngành (NĐ 217/2025):** điểm cốt lõi "kiểm tra" thay "thanh tra"; phạm vi/đối tượng/hình thức; trình tự cuộc kiểm tra; checklist nội dung kiểm tra HHNH; mẫu Biên bản kiểm tra. ĐỌC khi tổ chức kiểm tra.
- `13-bao-cao-thong-ke.md` - **Báo cáo cấp trên:** các loại báo cáo và đầu mối; bộ chỉ tiêu thống kê chuẩn; khung báo cáo định kỳ/đột xuất. ĐỌC khi lập báo cáo.
- `14-bo-mau-van-ban.md` - **Bộ mẫu văn bản kết quả:** thông báo bổ sung, từ chối, tờ trình cấp phép, thông báo CSGT, quyết định thu hồi, trả lời doanh nghiệp, quyết định/kế hoạch kiểm tra, biên bản kiểm tra, chuyển hồ sơ, báo cáo; kèm bảng tra "việc→mẫu→reference". (Biên bản VPHC/QĐ XPVPHC thuộc plugin xử phạt riêng.)
- `15-muc-luc-van-ban-goc.md` - **Mục lục tra cứu bộ văn bản gốc** kèm trong `van-ban-goc/` và `vi-du-thuc-te/`: bảng ánh xạ từng file → nội dung → reference dùng. ĐỌC khi cần mở nguyên văn một văn bản.
- `16-thuc-tien-cap-phep-sct.md` - **Thực tiễn cấp phép tại Sở (đúc kết hồ sơ đã xử lý 2026):** bảng tiền lệ nội bộ (An Khang, Thái Thịnh, Bắc Cường, Apatit, Sợi Phương Nam, HNL...); thể thức Giấy phép thực tế (số /GP - SCT, người ký, nơi nhận, Lưu VT, BP1C, CN); quy trình 6 bước sau ủy quyền; các quyết định nghiệp vụ đã chốt (thời hạn GP - từ 08/10/2026 đúng khoản 3 Điều 13 NĐ 161, khống chế theo kiểm định là lịch sử; GPKDVT; lỗi phân loại điển hình). mục 10 - bộ hồ sơ mẫu loại 5 và mẫu riêng Chi nhánh số 1 Sợi Phương Nam (lỗi lặp lại của đơn vị, trọng tải xe biển Trung Quốc, chữa cháy chất oxy hóa, quy tắc bôi đỏ bản giao doanh nghiệp). mục 11 - vụ amoniac khan bằng container bồn (02/10/2026): cách lập bảng phương tiện và thiết bị chứa hàng, phép tính khối lượng thấp nhất, 05 điểm soát riêng cho container bồn. mục 12 - bộ mẫu chuẩn 08/10/2026 (Mẫu 7 Biên bản gọn, Mẫu 8 Giấy phép container bồn), các quyết định Bạn chốt phiên 08/10. mục 13 - vụ 06 tiền chất thuốc nổ loại 5.1 (amoni nitrat và 05 muối clorat, perclorat, nitrat) trên 14 tổ hợp xe biển Trung Quốc (11/2026): hai giấy phép song song, lớp hóa chất, hợp đồng, sơ mi rơ moóc ghi "container" trên đăng ký xe nhưng là mooc sàn, niên hạn xe Trung Quốc. ĐỌC TRƯỚC KHI SOẠN bất kỳ văn bản kết quả nào.
- `17-xuyen-bien-gioi-viet-trung.md` - **Hồ sơ có yếu tố nước ngoài/xuyên biên giới Việt - Trung (chuyên sâu):** cây quyết định thẩm quyền (khoản 1 vs khoản 2 Điều 8 - loại 5,8 không có điều kiện địa bàn); giấy phép loại D của Sở Xây dựng (nộp Trạm Quản lý vận tải cửa khẩu quốc tế Lào Cai, Điều 47 NĐ 158/2024 sửa đổi bởi NĐ 218/2026); checklist riêng cho xe biển Trung Quốc; tiền lệ 4 vụ việc; mục 6 - tuyến xe Trung Quốc qua cửa khẩu Lào Cai theo Phụ lục VIII TT 26/2025/TT-BXD (nhóm I khu vực biên giới: Bảo Yên, Văn Bàn, Sa Pa; nhóm II vào sâu: Côn Minh - Lào Cai - Hà Nội - Hải Phòng), phạm vi địa lý Phụ lục XI; hồ sơ, thẩm quyền, trình tự cấp loại D theo Điều 47 NĐ 158/2024 sửa đổi tại Điều 22 NĐ 218/2026 (GP HHNH Việt Nam là thành phần bắt buộc); Văn bản 7984/SXD-QLVT ngày 01/12/2026 của Sở Xây dựng chỉ trích nhóm I. ĐỌC khi hồ sơ có xe biển nước ngoài, pháp nhân nước ngoài hoặc tuyến qua cửa khẩu.
- `18-khung-phap-ly-tong-hop.md` - **Khung pháp lý HHNH tổng hợp 19 văn bản** (toàn văn diễn giải, mốc hiệu lực, chuyển tiếp; tách từ SKILL.md mục II 02/9/2026).
- `19-nguyen-tac-nghiep-vu-bat-bien.md` - ⭐ **34 nguyên tắc nghiệp vụ bất biến** (toàn văn; BẮT BUỘC đọc trước khi thẩm định/soạn — tách từ SKILL.md mục VII 02/9/2026).
- `so-loi-tu-ghi.md` - **Sổ lỗi tự ghi** của plugin (lỗi Bạn chỉ ra trong phiên, mỗi lỗi một mục L001, L002…). ĐỌC trước khi thẩm định, soạn văn bản.
- `20-csdl-gp-hhnh-da-cap.md` - **Ảnh chụp tự động CSDL trang vlncn-laocai** (máy sinh, không sửa tay, đồng bộ 18h40 hằng ngày): bảng mọi GP vận chuyển HHNH Sở đã phát hành có trên trang (số, ngày, hạn, loại, tổ chức, mã số DN, hàng hóa - số UN, số phương tiện, liên kết PDF ký số), thống kê theo loại/tháng, cách trang hỗ trợ nghiệp vụ. ĐỌC khi cần tra "GP số mấy, cấp ngày nào, còn hạn không, tổ chức nào đã có GP".
- `mau-ho-so/` - Bộ biểu mẫu dựng trực tiếp từ hồ sơ thực tế (giữ nguyên cấu trúc, nội dung đã chuyển thành placeholder): Mẫu 1 Giấy đề nghị (Phụ lục IV), Mẫu 2 Bảng kê phương tiện, Mẫu 3 Bảng kê người lái xe + người áp tải, Mẫu 4 Phương án tổ chức vận chuyển (Phụ lục V), Mẫu 5 Giấy phép vận chuyển HHNH của Sở Công Thương, Mẫu 6 Biên bản thẩm định hồ sơ cấp Giấy phép (văn bản NỘI BỘ của Sở, bản chuẩn văn phong 24/7/2026 - xe biển Việt Nam, thẩm định tại trụ sở doanh nghiệp; khi dùng cho vụ mới thay toàn bộ thông tin doanh nghiệp/phương tiện/nhân sự theo hồ sơ thực tế và cập nhật tên thành viên Đoàn theo phân công hiện hành), kèm `00-huong-dan-lap-ho-so.md`. **Từ 08/10/2026 dựng Biên bản thẩm định từ Mẫu 7 (bản gọn 4 trang) và dựng Giấy phép cho hàng đi bằng container bồn từ Mẫu 8** - hai mẫu đã ẩn danh, bảng căn bằng khổ chữ; Mẫu 5, Mẫu 6 chỉ còn để đối chiếu (reference 16 mục 12, nguyên tắc 25 - 27).

## IV-a. VÍ DỤ THỰC TẾ KÈM THEO (`vi-du-thuc-te/`) - cập nhật 8/2026

Ba nhóm ví dụ thực tế, ưu tiên dùng làm bản gốc khi soạn văn bản (Chế độ B):
- `giay-phep-da-cap/` - hồ sơ Sở đã phát hành, LÀ MẪU CHUẨN CỦA SỞ (luôn dựng văn bản mới từ các file này):
  - `GP-ThaiThinh-xangdau-loai3-072026.docx`, `GP-SoiPhuongNam-NH3-loai2-xuyenbiengioi-072026.docx` - 2 Giấy phép (Thái Thịnh loại 3; Sợi Phương Nam NH3 loại 2 xuyên biên giới, 16 xe biển Trung Quốc). MẪU GIẤY PHÉP CHUẨN - luôn dựng GP mới từ đây.
  - `Bien-ban-tham-dinh-SCT-ThaiThinh-xangdau-loai3.docx` - **MẪU BIÊN BẢN THẨM ĐỊNH CHUẨN CỦA SỞ** (dùng cho loại 1, 2, 3, 4, 9). Khi soạn Biên bản thẩm định BẮT BUỘC dựng từ file này (Chế độ B, giữ nguyên thể thức). Cấu trúc chi tiết mẫu Sở: xem reference 16 mục 3.
- `cuc-hoa-chat/` - bộ hồ sơ nghiệp vụ của Cục Hóa chất (checklist thẩm định chi tiết, Phiếu trình, Biên bản thẩm định loại 5-8, GP mẫu loại 8, CV bổ sung hồ sơ xuyên biên giới) - **CHỈ dùng tham chiếu cho loại 5, 8** (Sở trình UBND tỉnh ký) và hồ sơ Việt - Trung. **KHÔNG dùng Biên bản thẩm định của Cục Hóa chất làm mẫu cho loại 1,2,3,4,9** - loại này dùng mẫu Biên bản của Sở ở `giay-phep-da-cap/`.
- `tien-anh-lpg-xangdau-072026/` - **02 Giấy phép cấp cùng đợt cho 01 doanh nghiệp** (Công ty TNHH MTV thương mại Tiến Anh): LPG loại 2 đi ở **dạng chai chứa** trên xe tải có mui, và xăng + dầu diesel loại 3 trên tổ hợp đầu kéo - sơ mi rơ moóc xi téc. ĐỌC khi hàng KHÔNG đi bằng xi téc/bồn (cột "Khối lượng vận chuyển") hoặc khi một đơn vị nộp nhiều bộ hồ sơ cùng lúc. Kèm README tóm tắt bài học; chi tiết reference 16 mục 8.
- `ha-tan-axit-loai8-082026/` - **BỘ HỒ SƠ DOANH NGHIỆP MẪU CHUẨN CHO LOẠI 8** (Công ty TNHH thương mại du lịch và vận tải Hà Tân, 8/2026): 04 tệp Giấy đề nghị - Bảng kê người lái xe và người áp tải - Bảng kê phương tiện - Phương án, cho 09 chất ăn mòn (HCl, NaOH, hypoclorit, H2SO4, 03 phân mức HNO3, HNO3 khói đỏ, N.O.S.), hàng đi trong **công-ten-nơ bồn (ISO tank)** trên tổ hợp đầu kéo - sơ mi rơ moóc chở container. DÙNG LÀM BẢN GỐC khi hướng dẫn doanh nghiệp lập hồ sơ loại 8 và khi rà soát, chỉnh sửa hồ sơ doanh nghiệp nộp. Kèm README nêu 06 điểm phải yêu cầu bổ sung và chuẩn thể thức của bộ; chi tiết reference 16 mục 9.
- `soi-phuong-nam-canxi-hypoclorit-loai5-092026/` - **BỘ HỒ SƠ MẪU CHUẨN CHO LOẠI 5 và MẪU RIÊNG CỦA CHI NHÁNH SỐ 1 SỢI PHƯƠNG NAM** (03/9/2026, đơn vị nộp hồ sơ thường xuyên - vụ thứ ba trong năm sau Argon và NH3): 04 tệp doanh nghiệp (Giấy đề nghị - Bảng kê phương tiện - Bảng kê người lái xe và người áp tải - Phương án) cho canxi hypoclorit khô UN 1748 và ngậm nước UN 2880 (loại 5, nhóm 5.1, số hiệu nguy hiểm 50), hàng đóng thùng nhựa 50 lít xếp trong **công-ten-nơ 40 feet** trên tổ hợp xe **biển Trung Quốc** thuê theo hợp đồng, tuyến trong phạm vi 500 m khu vực cửa khẩu Kim Thành; kèm **công văn hoàn thiện, bổ sung hồ sơ** của Sở. DÙNG LÀM BẢN GỐC khi đơn vị này nộp hồ sơ đợt sau và khi lập hồ sơ loại 5. Kèm README nêu 09 lỗi đã sửa và các lỗi lặp lại của đơn vị; chi tiết reference 16 mục 10.
- `rut-tra-ho-so/` - mẫu CV dừng xử lý/trả hồ sơ và mẫu doanh nghiệp đề nghị rút hồ sơ.

## V. VĂN BẢN GỐC KÈM THEO (`van-ban-goc/`)

Plugin kèm sẵn bộ văn bản gốc để khi làm việc **không phải gửi lại tài liệu**. Tra theo mục lục tại reference 15. Cấu trúc 7 nhóm: `01-luat` (Điều 51 Luật 36/2024; toàn văn Luật Đường bộ 35/2024 bản text); `02-nghi-dinh` (NĐ 161/2024 bản text, 105/2025, 158/2024, Nghị định thư Việt-Trung, NQ 19/2026, NQ 66.18/2026); `03-thong-tu` (TT 26/2026, 15/2026, 37/2020, 37-BGTVT, 23/2024, 16/2018); `04-uy-quyen-quy-trinh` (QĐ 1696 ủy quyền, QĐ 2848/QĐ-UBND ngày 14/8/2026 sửa đổi bổ sung QĐ 1696, Quy trình nội bộ TTHC, Hướng dẫn thủ tục của Sở, CV 2265/BCT, Hiệp định Việt-Trung); `05-phu-luc-bieu-mau` (Phụ lục I-VIII, Điều 6, Điều 15); `06-kiem-tra` (NĐ 217/2025, Luật Thanh tra 84/2025); `07-tham-khao` (UN numbers, ĐLVN kiểm định xi téc, ví dụ cấp phép Cty TQ).

Nguyên tắc: ưu tiên đọc bản **text (.doc/.docx)** để trích nhanh; các bản scan rất nặng (NĐ 161 ~87 MB, Luật TTGT ~64 MB) đã lược bỏ, thay bằng bản text - cần bản có dấu thì tra Cơ sở dữ liệu quốc gia về VBPL. Khi có văn bản mới, bổ sung vào đúng thư mục và cập nhật reference 15.

## VI. BẢN ĐỒ 4 NGHIỆP VỤ - GẶP VIỆC GÌ ĐỌC GÌ

Tra nhanh: nhận yêu cầu → xác định nghiệp vụ → đọc reference tương ứng → soạn kết quả theo `vbhc-vn`.

| Nghiệp vụ | Gặp tình huống | Đọc reference | Mẫu kết quả |
|---|---|---|---|
| **1. Thẩm định hồ sơ** | Có hồ sơ cấp mới/điều chỉnh/cấp lại cần xử lý | 11 (quy trình + checklist mở rộng), 16 (thực tiễn Sở), 02 (hồ sơ), 03 (trình tự), 04 (điều kiện), 10 (Phụ lục I); có yếu tố nước ngoài → 17 | Phiếu thẩm định; mẫu 1, 2, 3, 4 (ref 14); ví dụ thực tế (vi-du-thuc-te/) |
| **2. Trả lời doanh nghiệp** | DN hỏi thủ tục, điều kiện, thẩm quyền, miễn cấp phép | 08 (FAQ), 01 (thẩm quyền), 06 (miễn cấp), 07 (đặc thù), 17 (Việt - Trung) | Mẫu 7 (reference 14) |
| **3. Kiểm tra chuyên ngành** | Lập kế hoạch/tổ chức kiểm tra; phát hiện vi phạm | 12 (kiểm tra), 04 (điều kiện), 05 (trách nhiệm) | Mẫu 8, 9, 10 (reference 14) |
| **4. Báo cáo cấp trên** | Báo cáo định kỳ/đột xuất/chuyên đề; thống kê | 13 (báo cáo) | Mẫu 11 (reference 14) |
| *(Thu hồi Giấy phép)* | Vi phạm thuộc Điều 17 NĐ 161 | 06 (thu hồi) | Mẫu 6 (reference 14) |
| *(Xử phạt VPHC)* | Cần lập biên bản VPHC, ra QĐ xử phạt | → **plugin xử phạt riêng `xp-sct-vn`** | (plugin riêng) |

**Bốn câu hỏi gác cổng cho mọi nghiệp vụ** (trả lời trước khi làm):
1. **Đúng thẩm quyền không?** Loại hàng thuộc 1 (trừ VLNCN/tiền chất thuốc nổ xếp trong loại 1; tiền chất loại 5.1 vẫn thụ lý - nguyên tắc 30), 2, 3, 4, 5, 8, 9 và đối tượng đặt trụ sở/chi nhánh tại Lào Cai (điều kiện địa bàn chỉ áp cho nhóm 1,2,3,4,9)? Người ký đúng (cả 7 loại → lãnh đạo Sở ký theo ủy quyền QĐ 1696 + QĐ 2848; KT.GĐ - PGĐ Hoàng Văn Thuân ký (Bạn chốt 25/11/2026; 07/10–16/11/2026 PGĐ Nguyễn Đình Chiến ký — lịch sử); riêng hồ sơ loại 5,8 tiếp nhận trước 14/8/2026 → trình UBND tỉnh)? (mục III, reference 16)
2. **Đúng văn bản hiện hành không?** Đã áp chuỗi thẩm quyền mới (loại 5, 8 về tỉnh từ 29/5/2026; ủy quyền cho Giám đốc Sở từ 14/8/2026 tại QĐ 2848 - mục II.15a); mã TTHC đúng nhóm (loại 5,8 dùng 1.013340/50/51, KHÔNG dùng 1.01496x); với kiểm tra dùng NĐ 217/2025 ("kiểm tra" không phải "thanh tra")?
3. **Có số/ngày nào đang bịa không?** Kế hoạch/quyết định kiểm tra, số văn bản nội bộ - đã xác minh chưa? Căn cứ ủy quyền dẫn đúng "QĐ 1696/QĐ-UBND ngày 15/5/2026 (được sửa đổi, bổ sung tại QĐ 2848/QĐ-UBND ngày 14/8/2026)"? (mục VII dưới đây, điểm 10)
4. **Đã chạy lớp hóa chất chưa?** Hàng là hóa chất (loại 5, 8, 2.3…) thì đã đối chiếu Biện pháp phòng ngừa, ứng phó sự cố hóa chất trong vận chuyển, Điều 26 NĐ 25/2026, Phiếu an toàn hóa chất và tình trạng hóa chất của doanh nghiệp theo `hc-sct-vn` chưa? (mục VI-a, nguyên tắc 29)

## VI-a. BẮT BUỘC KẾT HỢP PLUGIN HÓA CHẤT `hc-sct-vn` KHI THẨM ĐỊNH, NHẬN XÉT (Bạn chốt 02/11/2026)

Bạn chốt: "phải kết hợp cả hóa chất để nhận xét và thẩm định hồ sơ". Hồ sơ HHNH mà hàng là hóa chất (loại 5, loại 8, khí độc 2.3, và hóa chất ở các loại khác) thẩm định hai lớp: lớp 1 là Nghị định 161/2024 (hồ sơ Điều 15, điều kiện Điều 6 - 10); lớp 2 là pháp luật hóa chất áp cho khâu vận chuyển, đọc toàn văn trong `hc-sct-vn/skills/hc-sct-vn/van-ban-goc/` (Luật Hóa chất 69/2025/QH15, Nghị định 25/2026/NĐ-CP, Nghị định 24/2026/NĐ-CP) và ref 06, 12, 16 của plugin đó. Danh mục soát lớp 2 (chi tiết nguyên tắc 29):

| Điểm soát | Căn cứ | Đưa vào công văn hoàn thiện? |
|---|---|---|
| Biện pháp phòng ngừa, ứng phó sự cố hóa chất trong vận chuyển: ban hành trước khi vận chuyển, mang theo xe; đủ 04 nội dung | điểm c khoản 1 Điều 38 Luật 69/2025; điểm b khoản 1, khoản 3 Điều 35 NĐ 25/2026; điểm d khoản 1 Điều 15 NĐ 161 | Có |
| Bao bì, nhãn, trang bị bảo hộ và thiết bị ứng phó trên từng xe, kiểm tra phương tiện trước chuyến | khoản 3 - 7 Điều 26 NĐ 25/2026; Điều 6, 7 NĐ 161 | Có |
| Phương án khớp Phiếu an toàn hóa chất: phương tiện chữa cháy, chất kỵ nhau khi xếp, dỡ, bảo hộ, thu gom nước chữa cháy; nồng độ để tra đúng dòng Phụ lục I | SDS của doanh nghiệp; khoản 1, 2 Điều 10 NĐ 161 | Có |
| Kho đích: ngưỡng Phụ lục IV NĐ 24/2026, Kế hoạch phòng ngừa, ứng phó sự cố hóa chất đã phê duyệt, GCN kinh doanh hóa chất, điều kiện kinh doanh tiền chất | Điều 37, khoản 2 Điều 39 Luật 69/2025; điểm c khoản 3 Điều 43 Luật 42/2024 | KHÔNG - ghi Biên bản, kế hoạch kiểm tra, công văn riêng theo đường hóa chất (nguyên tắc 32) |
| Lịch sử hóa chất của doanh nghiệp (từ chối GCN, Kế hoạch chưa được thông qua…) | `hc-sct-vn` ref 16, 17; sổ theo dõi của Phòng | KHÔNG - dùng để chọn trọng tâm nhận xét (dỡ hàng, lưu kho) và kiểm tra sau |

## VII. NGUYÊN TẮC NGHIỆP VỤ BẤT BIẾN — ⭐ BẮT BUỘC đọc `references/19-nguyen-tac-nghiep-vu-bat-bien.md` trước khi thẩm định / soạn văn bản

Toàn văn 34 nguyên tắc ở ref 19; SKILL.md chỉ giữ mục lục để định vị, KHÔNG được coi là đủ.

- **1** — Số lượng hồ sơ: 01 bộ
- **2** — Hình thức nộp
- **3** — Thời hạn giải quyết
- **4** — Hồ sơ thiếu/sai
- **5** — Từ chối cấp phép phải trả lời bằng văn bản nêu rõ lý do
- **6** — Sau khi cấp
- **7** — CẤM cấp phép
- **8** — Không tự thêm điều kiện
- **9** — Người áp tải
- **10** — TUYỆT ĐỐI không bịa số/ngày văn bản pháp luật
- **11** — Thời hạn Giấy phép - phân biệt căn cứ luật và biện pháp nghiệp vụ
- **12** — Biên bản thẩm định dùng MẪU MỚI từ 20/7/2026
- **13** — Tổ hợp bồn chở khí biển Trung Quốc: kiểm định BỒN tách riêng kiểm định XE
- **14** — Cột trọng tải trong bảng phương tiện của GP - khi số liệu không sạch thì ghi chung
- **15** — VĂN PHONG CÔNG VĂN GỬI DOANH NGHIỆP - 02 quy tắc bất biến
- **16** — Đối chiếu MÔI CHẤT của bồn với hàng đề nghị cấp phép
- **17** — Xe biển Việt Nam
- **18** — Cột "Khối lượng vận chuyển" của Danh mục kèm Giấy phép - chọn cách ghi theo DẠNG CHỨA HÀNG, không copy máy …
- **19** — Doanh nghiệp nộp NHIỀU bộ hồ sơ cùng đợt: soát chéo để hai Giấy phép không lệch nhau
- **20** — BIỂN KIỂM SOÁT ghi KHÔNG kèm hậu tố trên đăng ký xe
- **21** — Rà soát bộ hồ sơ doanh nghiệp nộp: soát chéo cả 04 tệp, không đọc từng tệp rời
- **22** — Hàng đi bằng container bồn trên sơ mi rơ moóc chở container: bảng "Danh sách phương tiện vận chuyển và thiết bị chứa hàng", mỗi xe, mỗi bồn một dòng
- **23** — Khối lượng vận chuyển với container bồn: ghi "Theo giấy tờ của phương tiện" (chốt lại 08/10/2026)
- **24** — Công văn hoàn thiện hồ sơ: bỏ qua lỗi chính tả; đã chốt thời hạn thì không viết mục thời hạn
- **25** — Thời hạn Giấy phép cấp đúng khoản 3 Điều 13 NĐ 161 (24 tháng theo đề nghị), không khống chế theo mốc kiểm định, tập huấn
- **26** — Biên bản thẩm định viết ngắn gọn - Mẫu 7 bản gọn, chuẩn từ 08/10/2026
- **27** — Bảng trong Biên bản, Giấy phép rộng đúng bằng khổ chữ (9071 dxa)
- **28** — KHÔNG cấp trùng phương tiện cho các đơn vị khác nhau: soát biển số với mọi Giấy phép còn hiệu lực trước khi thẩm định
- **29** — Hàng là hóa chất: thẩm định, nhận xét kết hợp plugin `hc-sct-vn` (mục VI-a)
- **30** — Tiền chất thuốc nổ loại 5.1 VẪN cấp Giấy phép HHNH loại 5, song song giấy phép của Công an; câu "không thay thế…"
- **31** — Hợp đồng trong hồ sơ không ghi "vật liệu nổ công nghiệp", "tiền chất thuốc nổ"; hợp đồng với chủ xe ghi biển số, có đủ giấy ủy quyền
- **32** — Công văn hoàn thiện chỉ nêu điều thuộc thủ tục vận chuyển; nghĩa vụ kho đích, hồ sơ hóa chất cũ xử lý đường khác
- **33** — Giọng văn công văn hoàn thiện hồ sơ HHNH: giọng chỉ đạo, tổng quan, không quá chi tiết
- **34** — Giấy phép KHÔNG kèm danh sách người lái xe, người áp tải (chỉ bảng hàng hóa và bảng phương tiện)

## VIII. BỐI CẢNH LÀO CAI

- Đối tượng điển hình trên địa bàn: vận chuyển oxy lỏng, nitơ lỏng, khí công nghiệp (loại 2); xăng, dầu, nhiên liệu lỏng dễ cháy (loại 3); LPG/LNG/CNG (loại 2); một số hóa chất công nghiệp.
- Lào Cai là tỉnh biên giới với Trung Quốc (cửa khẩu quốc tế Lào Cai, Kim Thành) - cần lưu ý quy định vận chuyển xuyên biên giới (Nghị định thư Việt - Trung) khi doanh nghiệp có hoạt động qua cửa khẩu.
- Vật liệu nổ công nghiệp (phục vụ khai thác apatit, đá, khoáng sản) là lĩnh vực riêng do Phó Giám đốc Hoàng Văn Thuân phụ trách (từ 17/11/2026, QĐ 7750/QĐ-SCT ngày 17/11/2026 thay QĐ 6320/QĐ-SCT ngày 06/10/2026; 05/10–16/11/2026 PGĐ Nguyễn Đình Chiến — lịch sử), theo pháp luật chuyên ngành VLNCN - KHÔNG thuộc thủ tục cấp phép vận chuyển HHNH. Tiền chất thuốc nổ nhập qua Cửa khẩu quốc tế Lào Cai (amoni nitrat và các muối clorat, perclorat, nitrat - loại 5.1) thì VẪN cấp Giấy phép vận chuyển HHNH loại 5 (nguyên tắc 30), song song với giấy phép của Công an.
