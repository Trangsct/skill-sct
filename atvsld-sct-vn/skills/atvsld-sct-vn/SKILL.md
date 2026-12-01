---
name: atvsld-sct-vn
description: "AN TOÀN, VỆ SINH LAO ĐỘNG (ATVSLĐ) phần ngành Công Thương, Sở Công Thương Lào Cai. Kích hoạt: an toàn lao động, ATVSLĐ, ATLĐ, máy thiết bị vật tư chất có yêu cầu nghiêm ngặt, thiết bị áp lực, nồi hơi, bình chịu áp lực, thiết bị nâng, kiểm định kỹ thuật an toàn, khai báo thiết bị, huấn luyện ATVSLĐ, thẻ an toàn, tai nạn lao động, sự cố kỹ thuật, điều tra tai nạn, Hội đồng ATVSLĐ, Tháng hành động, Luật 84/2015, NĐ 283/2026 (hiệu lực 10/9/2026, thay NĐ 12/2022), NĐ 44/2016, Sở Nội vụ. 6 nghiệp vụ: (1) thiết bị/chất thuộc Bộ Công Thương (điểm d k1 Đ33) và ranh giới Sở CT - Sở Nội vụ - Sở Y tế - xã; (2) hướng dẫn DN khai báo, kiểm định, hồ sơ kỹ thuật, huấn luyện; (3) tai nạn, sự cố trong mỏ, VLNCN, hóa chất, điện; (4) kiểm tra ATVSLĐ lồng ghép kiểm tra chuyên ngành; (5) xử phạt: NĐ 283/2026 Sở CT CHUYỂN Sở Nội vụ; KTAT mỏ/VLNCN/hóa chất Sở XỬ (NĐ 36/2020, 275/2026); (6) báo cáo, Tháng hành động, Hội đồng. Từ khóa: QCVN, PTBVCN, quan trắc, bệnh nghề nghiệp, CV Linh, PGĐ Thuân."
---

# atvsld-sct-vn — ATVSLĐ phần ngành Công Thương, Sở Công Thương Lào Cai

> **Tra văn bản gốc (Bạn chốt 09/10/2026, áp dụng mọi plugin):** đọc `van-ban-goc/00-DANH-MUC-CHUNG.md` và chạy `python3 scripts/tim_van_ban.py "<số hiệu hoặc cụm từ>"` TRƯỚC khi kết luận văn bản nào chưa có trong kho. Văn bản đã có trong danh mục thì phải mở toàn văn `.txt` cùng tên đặt cạnh bản gốc để trích; cấm trả lời "không có tài liệu", "chưa có trong gói", "không mở được toàn văn", "tra mạng khi cần nguyên văn". Khi Bạn gửi văn bản quy phạm pháp luật trong phiên: (a) đọc số, ngày, cơ quan, người ký bằng script (GATE), không đọc bằng mắt; (b) đặt tên `YYYY.MM.DD-SỐ.KÝ.HIỆU-Tên-trích-yếu-ngắn`, giữ nguyên định dạng gốc; (c) lưu vào `van-ban-goc/` của plugin chủ theo lĩnh vực, không nhân bản sang plugin khác; (d) sinh `.txt` bằng `scripts/trich_chu_van_ban_goc.py`; (e) chạy `scripts/build_so_cai_van_ban_goc.py` ở gốc kho để cập nhật danh mục; (f) cập nhật reference tóm tắt + CHANGELOG; (g) push, mở PR. Phiên không có quyền ghi kho thì nói ngay ở câu đầu và hướng dẫn Bạn dùng Hộp thư nạp kho `_inbox/` trên GitHub (`_inbox/README.md`, 6 bước), không được chỉ tóm tắt rồi bỏ qua tệp.

> **Lấy toàn văn văn bản quy phạm pháp luật từ thuvienphapluat.vn — TỰ ĐỘNG, không chờ Bạn nhắc (Bạn chốt 27/11/2026; quy trình đã chạy được 26/11/2026; áp dụng mọi plugin):** cần toàn văn một luật, nghị định, thông tư, quyết định… mà MCP `sct-tra-cuu` (`tra_phap_luat`, `tra_van_ban`, `tra_reference`) và `scripts/tim_van_ban.py` đều không có (thường là văn bản ngoài lĩnh vực công thương, vd Nghị định 335/2025/NĐ-CP về đánh giá công chức) thì tự lấy qua trình duyệt trên máy Bạn, không hỏi lại: (1) WebSearch chỉ dùng để tìm đường dẫn trang văn bản trên thuvienphapluat.vn (bản tóm tắt của báo không thay được toàn văn); WebFetch bị chặn ở thuvienphapluat.vn, luatnguyen, congbao.chinhphu.vn — không thử lại, không vòng qua bằng curl; (2) nạp công cụ Claude in Chrome trong MỘT lần ToolSearch (`list_connected_browsers`, `select_browser`, `tabs_context_mcp`, `tabs_create_mcp`, `navigate`, `get_page_text`, `javascript_tool`, `computer`, `tabs_close_mcp`); máy có 2 Chrome kết nối thì `select_browser` trước, Bạn không chỉ định thì chọn Browser 1; Chrome không kết nối thì làm y các bước bằng trình duyệt tích hợp của ứng dụng Claude; (3) mở tab mới (`tabs_context_mcp` createIfEmpty) → `navigate` tới trang văn bản → `get_page_text`; (4) `get_page_text` cắt ở 50.000 ký tự nên thường mất Phụ lục, mẫu biểu ở cuối — đây là giới hạn công cụ, KHÔNG phải trang chặn, không vội kết luận phải đăng nhập; lấy phần còn thiếu bằng `javascript_tool`: đọc `document.body.innerText`, cắt từ mốc (vd `lastIndexOf('PHỤ LỤC II')`), chuẩn hóa bớt xuống dòng và chuỗi dấu chấm, gán vào biến `window.__vb` rồi trả từng khúc khoảng 1.000–1.600 ký tự, ghép đủ đến hết văn bản; (5) trang đòi đăng nhập: tài khoản cơ quan đã lưu sẵn trong Chrome, chỉ bấm nút Đăng nhập, KHÔNG BAO GIỜ gõ mật khẩu; tài khoản dùng chung tối đa 5 người — hiện cảnh báo "có 1 người khác bị Đăng xuất" thì bấm Đồng ý luôn, không hỏi Bạn (quy tắc cơ quan: nhiều người đăng nhập thì ưu tiên người đăng nhập sau, người đang làm; người đăng nhập trước thường lấy văn bản xong để treo — Bạn chốt 27/11/2026); (6) lấy xong đóng tab (`tabs_close_mcp`); (7) đối chiếu số, ngày, cơ quan ban hành, trích yếu trên trang với văn bản cần tìm (số trùng khác năm là văn bản khác: 303/2025 ≠ 303/2026); (8) lưu vào kho để lần sau không phải lấy lại: tệp `.txt` toàn văn đặt tên `YYYY.MM.DD-SỐ.KÝ.HIỆU-Tên-trích-yếu-ngắn.txt`, dòng đầu ghi "Nguồn: thuvienphapluat.vn, lấy ngày dd/mm/yyyy", vào `van-ban-goc/` của plugin chủ theo lĩnh vực (ngoài mọi lĩnh vực → `vbhc-vn`), chạy `scripts/build_so_cai_van_ban_goc.py`, push, mở PR và merge; phiên không có quyền ghi kho thì vẫn giao tệp và hướng dẫn Bạn nạp qua Hộp thư `_inbox/`; (8b) VĂN BẢN DÀI (Bạn chốt 27/11/2026, đã chạy được): `javascript_tool` chỉ trả khoảng 1.100 ký tự mỗi lần, `get_page_text` 50.000 ký tự, máy ảo đám mây bị thuvienphapluat, luatvietnam chặn, nút "Tải về" không ra tệp đọc được — nên chuyển qua Google Docs: (i) trong trang thuvienphapluat dùng `javascript_tool` `fetch` (credentials include) các trang văn bản cần lấy, lấy chữ phần tử `.content1` (đổi `br`, `p`, `tr` thành xuống dòng), nối nhiều văn bản vào một chuỗi có dòng phân cách `=====VANBAN <số hiệu> =====`, đặt vào một `textarea`, chọn hết rồi `computer` phím ctrl+c; (ii) tạo Google Docs bằng `mcp__Google_Drive__create_file` (mimeType document) trong thư mục Drive "Văn bản QPPL tải từ thuvienphapluat" (id 1fgC7yr2I49TH7Te6Mu8KL--V-p7R8fwJ), mở tài liệu trong Chrome, bấm vào thân rồi ctrl+shift+v; (iii) chờ khoảng 10 giây, `mcp__Google_Drive__download_file_content` exportMimeType text/plain — tệp tự lưu vào máy ảo, tách theo dòng phân cách; tài liệu giữ lại trong thư mục Drive cho Bạn; (9) Bạn cần file thì dựng Word: Times New Roman 13, lề trên, dưới 2 cm, trái 3 cm, phải 2 cm; Chương, Mục, tiêu đề in đậm căn giữa; "Điều n." in đậm; soi bản PDF kiểm tra trang trắng rồi mới giao. Chỉ khi cả Chrome lẫn trình duyệt tích hợp không kết nối được, hoặc trang không có văn bản, mới báo Bạn tải bổ sung.

> **GATE PDF (áp dụng mọi plugin nghiệp vụ):** nhận PDF văn bản nhà nước → chạy `python3 "/mnt/skills/plugins/vbhc-vn:vbhc-vn/scripts/extract_metadata.py" "<file.pdf>"` TRƯỚC khi dẫn số/ngày/người ký. Context trống "Số: /…", "ngày … tháng …" là PDF ký số, KHÔNG phải bản dự thảo (vụ QĐ 5116/QĐ-SCT 02/9/2026). Chi tiết: plugin `vbhc-pdf-reader-vn`.

## I. KHI NÀO DÙNG — và khi nào KHÔNG

**Dùng** khi câu hỏi về ATVSLĐ liên quan đến cơ sở công nghiệp, thương mại thuộc quản lý của Sở Công Thương (mỏ, nhà máy hóa chất, kho VLNCN, nhà máy luyện kim, thủy điện, xăng dầu – khí, CCN…) hoặc về máy, thiết bị, vật tư, chất có yêu cầu nghiêm ngặt về ATVSLĐ thuộc trách nhiệm Bộ Công Thương.

**Không dùng / chuyển plugin khác:**
- Huấn luyện, cấp GCN kỹ thuật an toàn **VLNCN, tiền chất thuốc nổ** → `hl-vlncn-sct-vn`; huấn luyện an toàn **hóa chất** → `hc-sct-vn`.
- Kiểm tra thiết kế – nghiệm thu **kho VLNCN** → `kho-vlncn-sct-vn`; thiết kế mỏ, KTAT khai thác mỏ (Đ55–62 NĐ 36/2020) → `tkm-sct-vn`, `qlks-sct-vn`, `xp-sct-vn`.
- Xử phạt VPHC (biên bản, quyết định, thẩm quyền chi tiết, thời hạn) → `xp-sct-vn` (ref 07 mục ATVSLĐ đã liên kết về đây).
- Quan hệ lao động, tiền lương, BHXH, người lao động nước ngoài: **không thuộc Sở Công Thương** (Sở Nội vụ) — chỉ trả lời ranh giới, không tham mưu nội dung.

## II. RANH GIỚI THẨM QUYỀN — đọc trước khi trả lời bất kỳ câu nào (bản gốc: `references/01`)

| Việc | Cơ quan | Căn cứ nguyên văn |
|---|---|---|
| QLNN chung về ATVSLĐ tại địa phương; **thanh tra, kiểm tra, xử lý vi phạm** ATVSLĐ | UBND tỉnh; cơ quan QLNN về lao động cấp tỉnh = **Sở Nội vụ** (từ 01/3/2025 nhận nhiệm vụ Sở LĐTBXH) | Đ86, Đ89 Luật 84/2015; Đ54 k2, Đ61 k1, Đ63 k8 NĐ 283/2026 |
| QLNN đối với **máy, thiết bị, vật tư, chất có yêu cầu nghiêm ngặt** liên quan **thiết bị áp lực, thiết bị nâng đặc thù chuyên ngành công nghiệp, hóa chất, VLNCN, trang thiết bị khai thác mỏ, dầu khí** (trừ thiết bị thăm dò, khai thác trên biển) | **Bộ Công Thương** → tại tỉnh: **Sở Công Thương** (cơ quan chuyên môn tương ứng) | **điểm d k1 Đ33** Luật 84/2015; k2 Đ30 (khai báo với cơ quan chuyên môn cấp tỉnh "theo thẩm quyền quy định tại khoản 1 và khoản 2 Điều 33") |
| Máy, thiết bị trong **thi công xây dựng** | Bộ/Sở Xây dựng | điểm đ k1 Đ33 |
| Danh mục máy, thiết bị nghiêm ngặt; danh mục công việc nghiêm ngặt | Bộ trưởng LĐTBXH (nay Bộ Nội vụ) ban hành trên cơ sở đề nghị các bộ | k2 Đ28; k6 Đ14 |
| Khai báo tai nạn chết người / ≥2 người bị thương nặng | NSDLĐ khai báo **cơ quan QLNN về lao động cấp tỉnh** (+ Công an); sự cố trong **dầu khí, phóng xạ, vận tải, LLVT** theo luật chuyên ngành | điểm b, c k1 Đ34 |
| Điều tra TNLĐ cấp tỉnh | Trưởng đoàn = thanh tra chuyên ngành ATVSLĐ cấp tỉnh; thành viên Sở Y tế, LĐLĐ và "một số thành viên khác" → **Sở Công Thương tham gia** khi tai nạn trong mỏ, VLNCN, hóa chất, điện (theo mời) | k2 Đ35 |
| Thanh tra ATVSLĐ trong **dầu khí, phóng xạ, vận tải, LLVT** | cơ quan QLNN lĩnh vực đó, phối hợp thanh tra ATVSLĐ | k2 Đ89 |
| **Kiểm tra chất lượng hàng hóa nhập khẩu** lĩnh vực ATVSLĐ có mức độ rủi ro cao (TT 16/2026/TT-BNV) | **Giám đốc Sở Nội vụ** (UBND tỉnh ủy quyền đến hết 31/12/2027) — không phải Sở Công Thương | QĐ 3754/QĐ-UBND ngày 12/10/2026 (bãi bỏ QĐ 1255/QĐ-UBND ngày 26/9/2025) — `references/01` mục D |
| **Xử phạt** ATVSLĐ (Đ31–38 NĐ 283/2026) | Chủ tịch UBND xã 37,5 tr / tỉnh 75 tr; **Giám đốc Sở Nội vụ 60 tr**; Công an một số điểm; **Sở Công Thương: KHÔNG có tên** ở Đ54 (lập biên bản) lẫn Đ55–62 (xử phạt) | Đ54, 55, 61, 63 NĐ 283/2026 |

⚠️ **Khai báo máy, thiết bị nghiêm ngặt — mâu thuẫn văn bản, hỏi Bạn thực tiễn Lào Cai trước khi hướng dẫn DN:** k2 Đ30 Luật nói khai báo với cơ quan chuyên môn cấp tỉnh **theo thẩm quyền Đ33** (thiết bị nhóm Công Thương → Sở Công Thương), nhưng **k1 Đ35 NĐ 283/2026** phạt hành vi "không khai báo với **Sở Nội vụ** tại địa phương trong 30 ngày kể từ ngày đưa vào sử dụng". NĐ 44/2016 (chưa có bản gốc) quy định thủ tục cụ thể. Khi trả lời: nêu cả hai căn cứ, đề nghị DN khai báo với Sở Nội vụ **và** gửi Sở Công Thương biết đối với thiết bị nhóm Công Thương — không kết luận một chiều.

## III. SÁU NGHIỆP VỤ

1. **Xác định thiết bị/chất thuộc nhóm Công Thương và ranh giới** — `references/02`. Trả lời theo cặp (thiết bị → điểm d k1 Đ33 → có/không thuộc Sở CT); danh mục cụ thể theo TT của Bộ (chưa có bản gốc → GATE, không tự liệt kê mã thiết bị).
2. **Hướng dẫn doanh nghiệp**: khai báo (k2 Đ30), kiểm định trước khi đưa vào sử dụng và định kỳ bởi tổ chức kiểm định (k1 Đ31), hồ sơ kỹ thuật an toàn (k3 Đ30), huấn luyện 6 nhóm và thẻ an toàn (Đ14), phương án bảo đảm ATVSLĐ khi xây mới/mở rộng (Đ29) — `references/02`, `05`. Nơi nộp TTHC (nếu là thủ tục của Sở): https://motcua-tthc.moit.gov.vn/ (duy nhất, đăng nhập VNeID).
3. **Tai nạn lao động, sự cố kỹ thuật** trong cơ sở ngành Công Thương: khai báo (Đ34), điều tra (Đ35), thống kê – báo cáo (Đ36); quan hệ với sự cố hóa chất (`hc-sct-vn`), sự cố VLNCN (`sd-vlncn-sct-vn`), sự cố mỏ (`qlks-sct-vn`) — `references/03`.
4. **Kiểm tra ATVSLĐ lồng ghép** vào kiểm tra chuyên ngành của Sở (NĐ 217/2025, TT 56/2025): nội dung kiểm tra máy thiết bị, huấn luyện, PTBVCN, quy chuẩn; phát hiện vi phạm Đ31–38 NĐ 283 → **biên bản làm việc + chuyển Sở Nội vụ** — `references/04`.
5. **Xử phạt**: Sở Công Thương **CHUYỂN** mọi hành vi NĐ 283/2026 (kể cả không kiểm định thiết bị nhóm Công Thương — Đ35) sang Sở Nội vụ/Chủ tịch UBND; hành vi **KTAT khai thác mỏ (Đ55–62 NĐ 36/2020), VLNCN, hóa chất (NĐ 275/2026)** Sở **XỬ** — ranh giới tại `references/04`; thủ tục tại `xp-sct-vn`.
6. **Báo cáo, Tháng hành động ATVSLĐ, Hội đồng ATVSLĐ tỉnh**: Sở CT báo cáo phần ngành theo yêu cầu Sở Nội vụ/UBND tỉnh (Đ86) — `references/06` (mẫu, kỳ hạn: hỏi Bạn vì chưa có văn bản của tỉnh trong plugin).

## IV. KHUNG PHÁP LÝ — chỉ 2 văn bản có bản gốc; còn lại là GATE

| Văn bản | Bản gốc | Dùng vào |
|---|---|---|
| **Luật ATVSLĐ 84/2015/QH13** ngày 25/6/2015 (hiệu lực 01/7/2016) | ✅ `van-ban-goc/` (.docx + .txt) | Đ14, 28–36, 82–89 (có Đ88 Hội đồng) — `references/01`, `02`, `03` |
| **NĐ 283/2026/NĐ-CP** ngày 15/7/2026 — xử phạt lao động, BHXH, NLĐ đi làm việc ở nước ngoài; **hiệu lực 10/9/2026**; thay NĐ 12/2022 (k4 Đ66); chuyển tiếp Đ67 | ✅ `van-ban-goc/` | Đ3 thời hiệu 01 năm; Đ7 mức cá nhân, tổ chức ×2; Đ31–38; Đ54–63 — `references/04` |
| NĐ 39/2016/NĐ-CP (chi tiết Luật ATVSLĐ: điều tra TNLĐ, khai báo, thống kê), NĐ 44/2016/NĐ-CP (kiểm định, huấn luyện, quan trắc; sđ NĐ 140/2018), TT 36/2019/TT-BLĐTBXH (danh mục máy thiết bị nghiêm ngặt), TT 06/2020/TT-BLĐTBXH (danh mục công việc nghiêm ngặt), TT 09/2017/TT-BCT (kiểm định KTAT thuộc Bộ Công Thương), QCVN thiết bị áp lực – thiết bị nâng của BCT/BLĐTBXH | ❌ **chưa có** | **GATE: chỉ nêu tên văn bản, KHÔNG dẫn điều khoản, mức, mã thiết bị cho đến khi Bạn cung cấp bản gốc** |
| **TT 77/2026/TT-BCT** ngày 30/11/2026 (KT. BT – Thứ trưởng Trương Thanh Hoài) sửa TT 09/2017/TT-BCT — **hiệu lực 15/02/2027** | ⏳ bản quét ở kho riêng tư, chưa lưu `van-ban-goc/` | Điều 9 (hồ sơ cấp, gia hạn, cấp lại GCN đủ điều kiện kiểm định nộp Cục KTAT&MTCN, bỏ k3), k6 Đ13, Đ15 (Cục kiểm tra, xử lý tổ chức kiểm định), Phụ lục 3 nơi nhận "Sở Nội vụ" — `references/07` |

Sau sắp xếp bộ máy 2025: "Bộ Lao động – Thương binh và Xã hội" trong Luật 84/2015 → Bộ Nội vụ; "Sở LĐTBXH" → **Sở Nội vụ** (NĐ 283/2026 đã dùng tên mới). Khi trích Luật giữ nguyên văn và chú thích "(nay là …)".

## V. QUY TẮC BẤT BIẾN

1. **Không tự liệt kê danh mục thiết bị/mã kiểm định** khi chưa có bản gốc TT 36/2019, TT 09/2017 — nói "thuộc nhóm thiết bị áp lực/nâng đặc thù công nghiệp theo điểm d k1 Đ33" là đủ, phần danh mục ghi GATE.
2. **Sở Công Thương không lập biên bản VPHC, không ra QĐ xử phạt theo NĐ 283/2026** — kết luận này lấy từ nguyên văn Đ54, Đ61, Đ63; muốn khác phải có văn bản giao (như QĐ 5116/QĐ-SCT cho khoáng sản) mà NĐ 283 cũng không có "cửa" cho công chức Sở CT như Đ69 NĐ 36 → không đề xuất soạn QĐ giao cho ATVSLĐ.
3. Người ký: **KT. GIÁM ĐỐC – PHÓ GIÁM ĐỐC Hoàng Văn Thuân** (an toàn ngành, ATVSLĐ, máy – thiết bị nghiêm ngặt — QĐ 7750/QĐ-SCT ngày 17/11/2026 ghi PGĐ Thuân phụ trách "vệ sinh an toàn lao động (trừ lĩnh vực Năng lượng)"; phần thuộc lĩnh vực năng lượng → PGĐ Nguyễn Trường Giang; Thuân vắng → PGĐ Phạm Năng Chung); chuyên viên **CV Linh**; PTP kiểm duyệt **Trang** → TP Long (theo `sct-laocai-org-vn`). Báo cáo trọng yếu gửi UBND tỉnh: GIÁM ĐỐC Hoàng Chí Hiền.
4. Thời hiệu ATVSLĐ **01 năm** (điểm a k4 Đ3 NĐ 283) — khác khoáng sản/môi trường 02 năm; hành vi "không kiểm định", "không khai báo" là hành vi đang thực hiện cho đến khi chấm dứt (k5 Đ3 dẫn k1 Đ8 NĐ 118).
5. Mức phạt NĐ 283 là **mức cá nhân, tổ chức ×2** (k1 Đ7), trừ các khoản liệt kê tại k1 Đ7 là mức tổ chức (gồm k2, 4 Đ36; k1 Đ37; k1, 5–8 Đ38 — tổ chức huấn luyện, tổ chức kiểm định, quan trắc).
6. Thể thức văn bản theo `vbhc-vn` (Quốc hiệu "CỘNG HÒA", tiêu ngữ en dash, Số/ngày 13pt, 2 Line, Kính gửi không đậm); nơi nộp TTHC duy nhất https://motcua-tthc.moit.gov.vn/.
7. Mọi số/ngày văn bản của tỉnh (Hội đồng ATVSLĐ, kế hoạch Tháng hành động, phân công điều tra TNLĐ) — **hỏi Bạn**, không bịa.

## VI. CẤU TRÚC PLUGIN

```
atvsld-sct-vn/
├── .claude-plugin/plugin.json
└── skills/atvsld-sct-vn/
    ├── SKILL.md
    ├── CHANGELOG.md
    ├── references/
    │   ├── 01-khung-phap-ly-ranh-gioi.md       ← Luật 84/2015 nguyên văn Đ28–36, 82–89; NĐ 283 Đ54–63; ranh giới 4 cơ quan
    │   ├── 02-may-thiet-bi-nghiem-ngat-bct.md  ← điểm d k1 Đ33; khai báo, kiểm định, hồ sơ kỹ thuật; mâu thuẫn k2 Đ30 ↔ k1 Đ35 NĐ 283
    │   ├── 03-tai-nan-lao-dong-su-co.md        ← Đ34–36; vai trò Sở CT; liên hệ sự cố hóa chất/VLNCN/mỏ
    │   ├── 04-xu-phat-nd-283-2026.md           ← thời hiệu, mức, Đ31–38 bảng hành vi, thẩm quyền, XỬ/CHUYỂN
    │   ├── 05-huan-luyen-atvsld.md             ← Đ14 Luật; 6 nhóm; ranh giới với huấn luyện KTAT VLNCN/hóa chất
    │   ├── 06-bao-cao-thang-hanh-dong-hoi-dong.md ← Đ86; báo cáo phần ngành; Hội đồng; Tháng hành động (GATE thực tiễn)
    │   └── 07-cap-nhat-tu-van-ban-den-di-01-12-2026.md ← (MỚI 01/12/2026) TT 77/2026/TT-BCT sửa TT 09/2017 (hiệu lực 15/02/2027); giám sát ATVSLĐ 2027; lộ trình sửa Luật ATVSLĐ
    └── van-ban-goc/
        ├── INDEX.md
        ├── Luat-84-2015-QH13-An-toan-ve-sinh-lao-dong.docx (+ .txt)
        └── ND-283-2026-NDCP-xu-phat-lao-dong-BHXH-NLD-di-lam-viec-nuoc-ngoai.docx (+ .txt)
```
