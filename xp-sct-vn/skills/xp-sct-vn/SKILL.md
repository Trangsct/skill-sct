---
name: xp-sct-vn
description: "XỬ PHẠT VPHC và KIỂM TRA CHUYÊN NGÀNH đa lĩnh vực, Sở Công Thương Lào Cai. Kích hoạt: xử phạt, mức phạt, thời hiệu, biên bản VPHC, QĐ-XPHC, tước giấy phép, đình chỉ, chuyển hồ sơ, kiến nghị xử lý, thẩm quyền Giám đốc Sở, Trưởng đoàn kiểm tra, QĐ kiểm tra Mẫu 03, kế hoạch kiểm tra, biên bản kiểm tra, báo cáo kết quả, kiểm tra sau kết luận thanh tra, báo cáo thực hiện KLTT. Trục: Luật XLVPHC (sđ 2020, 2025), NĐ 118/2021, NĐ 189/2025 + NĐ 311/2026, NĐ 217/2025, TT 56/2025. Nhánh: hóa chất + VLNCN (NĐ 275/2026, NĐ 71/2019 — Sở XỬ); kho VLNCN, thiết kế kho; vận chuyển HHNH (NĐ 168/2024 giao thông, NĐ 106/2025 PCCC); CCN (NĐ 122/2021 + 288/2026 đầu tư, NĐ 16/2022 xây dựng, NĐ 123/2024 + 281/2026 đất đai, NĐ 412/2026 môi trường); PCCC ngành CT; khoáng sản NĐ 36/2020; ATTP NĐ 115/2018; ATVSLĐ NĐ 283/2026; điện lực NĐ 133/2026; xăng dầu NĐ 99/2020; QLTT NĐ 98/2020; SHCN, hàng giả mạo nhãn hiệu NĐ 99/2013 + 186/2026. NQ 66.25/2026: xử phạt khoáng sản NĐ 36/2020 về Sở CT từ 15/9/2026."
---

# xp-sct-vn — Xử phạt VPHC và kiểm tra chuyên ngành đa lĩnh vực (Sở Công Thương Lào Cai)

> **Tra văn bản gốc (Bạn chốt 09/10/2026, áp dụng mọi plugin):** đọc `van-ban-goc/00-DANH-MUC-CHUNG.md` và chạy `python3 scripts/tim_van_ban.py "<số hiệu hoặc cụm từ>"` TRƯỚC khi kết luận văn bản nào chưa có trong kho. Văn bản đã có trong danh mục thì phải mở toàn văn `.txt` cùng tên đặt cạnh bản gốc để trích; cấm trả lời "không có tài liệu", "chưa có trong gói", "không mở được toàn văn", "tra mạng khi cần nguyên văn". Khi Bạn gửi văn bản quy phạm pháp luật trong phiên: (a) đọc số, ngày, cơ quan, người ký bằng script (GATE), không đọc bằng mắt; (b) đặt tên `YYYY.MM.DD-SỐ.KÝ.HIỆU-Tên-trích-yếu-ngắn`, giữ nguyên định dạng gốc; (c) lưu vào `van-ban-goc/` của plugin chủ theo lĩnh vực, không nhân bản sang plugin khác; (d) sinh `.txt` bằng `scripts/trich_chu_van_ban_goc.py`; (e) chạy `scripts/build_so_cai_van_ban_goc.py` ở gốc kho để cập nhật danh mục; (f) cập nhật reference tóm tắt + CHANGELOG; (g) push, mở PR. Phiên không có quyền ghi kho thì nói ngay ở câu đầu và hướng dẫn Bạn dùng Hộp thư nạp kho `_inbox/` trên GitHub (`_inbox/README.md`, 6 bước), không được chỉ tóm tắt rồi bỏ qua tệp.

> **Lấy toàn văn văn bản quy phạm pháp luật từ thuvienphapluat.vn — TỰ ĐỘNG, không chờ Bạn nhắc (Bạn chốt 27/11/2026; quy trình đã chạy được 26/11/2026; áp dụng mọi plugin):** cần toàn văn một luật, nghị định, thông tư, quyết định… mà MCP `sct-tra-cuu` (`tra_phap_luat`, `tra_van_ban`, `tra_reference`) và `scripts/tim_van_ban.py` đều không có (thường là văn bản ngoài lĩnh vực công thương, vd Nghị định 335/2025/NĐ-CP về đánh giá công chức) thì tự lấy qua trình duyệt trên máy Bạn, không hỏi lại: (1) WebSearch chỉ dùng để tìm đường dẫn trang văn bản trên thuvienphapluat.vn (bản tóm tắt của báo không thay được toàn văn); WebFetch bị chặn ở thuvienphapluat.vn, luatnguyen, congbao.chinhphu.vn — không thử lại, không vòng qua bằng curl; (2) nạp công cụ Claude in Chrome trong MỘT lần ToolSearch (`list_connected_browsers`, `select_browser`, `tabs_context_mcp`, `tabs_create_mcp`, `navigate`, `get_page_text`, `javascript_tool`, `computer`, `tabs_close_mcp`); máy có 2 Chrome kết nối thì `select_browser` trước, Bạn không chỉ định thì chọn Browser 1; Chrome không kết nối thì làm y các bước bằng trình duyệt tích hợp của ứng dụng Claude; (3) mở tab mới (`tabs_context_mcp` createIfEmpty) → `navigate` tới trang văn bản → `get_page_text`; (4) `get_page_text` cắt ở 50.000 ký tự nên thường mất Phụ lục, mẫu biểu ở cuối — đây là giới hạn công cụ, KHÔNG phải trang chặn, không vội kết luận phải đăng nhập; lấy phần còn thiếu bằng `javascript_tool`: đọc `document.body.innerText`, cắt từ mốc (vd `lastIndexOf('PHỤ LỤC II')`), chuẩn hóa bớt xuống dòng và chuỗi dấu chấm, gán vào biến `window.__vb` rồi trả từng khúc khoảng 1.000–1.600 ký tự, ghép đủ đến hết văn bản; (5) trang đòi đăng nhập: tài khoản cơ quan đã lưu sẵn trong Chrome, chỉ bấm nút Đăng nhập, KHÔNG BAO GIỜ gõ mật khẩu; tài khoản dùng chung tối đa 5 người — hiện cảnh báo "có 1 người khác bị Đăng xuất" thì bấm Đồng ý luôn, không hỏi Bạn (quy tắc cơ quan: nhiều người đăng nhập thì ưu tiên người đăng nhập sau, người đang làm; người đăng nhập trước thường lấy văn bản xong để treo — Bạn chốt 27/11/2026); (6) lấy xong đóng tab (`tabs_close_mcp`); (7) đối chiếu số, ngày, cơ quan ban hành, trích yếu trên trang với văn bản cần tìm (số trùng khác năm là văn bản khác: 303/2025 ≠ 303/2026); (8) lưu vào kho để lần sau không phải lấy lại: tệp `.txt` toàn văn đặt tên `YYYY.MM.DD-SỐ.KÝ.HIỆU-Tên-trích-yếu-ngắn.txt`, dòng đầu ghi "Nguồn: thuvienphapluat.vn, lấy ngày dd/mm/yyyy", vào `van-ban-goc/` của plugin chủ theo lĩnh vực (ngoài mọi lĩnh vực → `vbhc-vn`), chạy `scripts/build_so_cai_van_ban_goc.py`, push, mở PR và merge; phiên không có quyền ghi kho thì vẫn giao tệp và hướng dẫn Bạn nạp qua Hộp thư `_inbox/`; (8b) VĂN BẢN DÀI (Bạn chốt 27/11/2026, đã chạy được): `javascript_tool` chỉ trả khoảng 1.100 ký tự mỗi lần, `get_page_text` 50.000 ký tự, máy ảo đám mây bị thuvienphapluat, luatvietnam chặn, nút "Tải về" không ra tệp đọc được — nên chuyển qua Google Docs: (i) trong trang thuvienphapluat dùng `javascript_tool` `fetch` (credentials include) các trang văn bản cần lấy, lấy chữ phần tử `.content1` (đổi `br`, `p`, `tr` thành xuống dòng), nối nhiều văn bản vào một chuỗi có dòng phân cách `=====VANBAN <số hiệu> =====`, đặt vào một `textarea`, chọn hết rồi `computer` phím ctrl+c; (ii) tạo Google Docs bằng `mcp__Google_Drive__create_file` (mimeType document) trong thư mục Drive "Văn bản QPPL tải từ thuvienphapluat" (id 1fgC7yr2I49TH7Te6Mu8KL--V-p7R8fwJ), mở tài liệu trong Chrome, bấm vào thân rồi ctrl+shift+v; (iii) chờ khoảng 10 giây, `mcp__Google_Drive__download_file_content` exportMimeType text/plain — tệp tự lưu vào máy ảo, tách theo dòng phân cách; tài liệu giữ lại trong thư mục Drive cho Bạn; (9) Bạn cần file thì dựng Word: Times New Roman 13, lề trên, dưới 2 cm, trái 3 cm, phải 2 cm; Chương, Mục, tiêu đề in đậm căn giữa; "Điều n." in đậm; soi bản PDF kiểm tra trang trắng rồi mới giao. Chỉ khi cả Chrome lẫn trình duyệt tích hợp không kết nối được, hoặc trang không có văn bản, mới báo Bạn tải bổ sung.

Plugin **trục – nhánh**: trục là thủ tục chung theo Luật XLVPHC + quy trình kiểm tra NĐ 217/2025 – TT 56/2025 (dùng cho mọi lĩnh vực); mỗi nhánh trả lời *hành vi – điều khoản – mức – ai phạt – Sở XỬ hay CHUYỂN*. Kế thừa toàn bộ plugin `xp-hc-vlncn-sct-vn` (giữ nguyên trong `references/01-vlncn-hoachat/`); plugin cũ vẫn dùng song song cho đến khi Bạn quyết định gỡ.

## 0. GATE PDF — chạy TRƯỚC mọi việc khi nhận PDF văn bản nhà nước (QĐ, CV, KL thanh tra, biên bản…)

```bash
python3 "/mnt/skills/plugins/vbhc-vn:vbhc-vn/scripts/extract_metadata.py" "<file.pdf>"
```
Số/ngày/người ký/trích yếu chỉ được lấy từ JSON của script (hoặc `pdftotext -layout`, OCR, render ảnh). PDF ký số của Sở đặt số và ngày trong trường chữ ký nên **context luôn hiển thị "Số: /QĐ-SCT" trống** — đó KHÔNG phải bản dự thảo. Vụ 02/9/2026: QĐ 5116/QĐ-SCT ngày 20/8/2026 (giao lập biên bản khoáng sản) bị ghi nhầm "bản dự thảo chưa điền số" vì bỏ qua bước này; script đọc đúng ngay lần đầu. Chi tiết: plugin `vbhc-pdf-reader-vn`.

## I. ĐỊNH TUYẾN — đọc file nào

| Câu hỏi / việc | Đọc |
|---|---|
| Thời hiệu, thời hạn lập biên bản – giải trình – ra QĐ – nộp phạt, tình tiết tăng nặng/giảm nhẹ, mức trung bình khung, giao quyền, nhiều hành vi nhiều ngành, hình sự, hồ sơ | `references/00-phan-chung-luat-xlvphc.md` |
| Hóa chất, VLNCN, tiền chất: hành vi – mức – thẩm quyền – chuyển tiếp 25/8/2026 – đối chiếu NĐ 71/2019 – phân định NĐ 282/2025 | `references/01-vlncn-hoachat/01…06` |
| **Quy trình kiểm tra chuyên ngành** (Mẫu 03–08 TT 56), kiểm tra sau kết luận thanh tra, thể thức chuẩn của Sở, 7 quyết định biên tập kế hoạch | `references/01-vlncn-hoachat/07-quy-trinh-kiem-tra-chuyen-nganh-tt56.md` — **áp dụng cho mọi lĩnh vực** |
| Vận chuyển HHNH: nghị định nào (giao thông, hóa chất, PCCC, hàng hóa), Sở phạt được phần nào, thu hồi GP | `references/02-hhnh-van-chuyen.md` |
| CCN: chủ đầu tư hạ tầng / thứ cấp vi phạm đầu tư, xây dựng, đất đai, môi trường, PCCC → chuyển ai; 3 công cụ mạnh hơn phạt | `references/03-ccn-dau-tu-xay-dung-dat-dai.md` |
| PCCC cơ sở SXCN: 3 việc của Sở (từ 15/9/2026 không còn kiểm tra nghiệm thu PCCC), điểm g–h Đ13 NĐ 105, chế tài NĐ 106/2025 sửa bởi NĐ 347/2026 | `references/04-pccc-nganh-cong-thuong.md` |
| Kho VLNCN, thiết kế kho: đứng trước tồn tại X → điểm-khoản-điều nào, bẫy tố tụng | `references/05-kho-vlncn-thiet-ke-hanh-vi.md` |
| Khoáng sản, môi trường: nhận diện – chuyển hồ sơ; cách viết công văn chuyển; tiền lệ KL 45, KL 48 | `references/06-khoang-san-moi-truong-chuyen-ho-so.md` |
| ATTP, ATVSLĐ, điện lực, xăng dầu – LPG, thương mại/QLTT | `references/07-attp-atvsld-dien-xangdau.md` |
| **Đối chiếu bản gốc 8 nhánh** (điện lực, xăng dầu – khí, thương mại, khoáng sản, môi trường, đất đai, xây dựng, đầu tư): thời hiệu, mức, hành vi, ai lập biên bản, ai phạt; bảng "Sở lập BB được không / xử được không"; mục K: 2 điểm Bạn chốt (GĐ Sở 80% trần; lập BB khoáng sản theo QĐ 5116) | `references/09-doi-chieu-ban-goc-cac-nhanh.md` |
| **Luật 88/2025 và NĐ 118/2021 — số điều, khoản nguyên văn** (thời hiệu Đ6, trần Đ24, chức danh Đ37a/53/54, không lập BB Đ56, lập BB Đ58 + Đ12 NĐ 118, định giá Đ60, chuyển tội phạm Đ62, gửi QĐ Đ70 = 03 ngày làm việc, cưỡng chế Đ87, tạm giữ Đ125; 72 biểu mẫu MQĐ/MBB) | `references/10-luat-88-2025-nd-118-doi-chieu-nguyen-van.md` |
| **Sở hữu công nghiệp** — hàng giả mạo nhãn hiệu, chỉ dẫn địa lý, tem nhãn giả, hàng "nhái", biển hiệu xâm phạm, cạnh tranh không lành mạnh: NĐ 99/2013 sđ 126/2021, 46/2024, **186/2026** (VBHN 25/2026/VBHN-NĐ-BKHCN); Chi cục QLTT xử Đ12, 13, (6, 9, 11, 14 khâu lưu thông); GĐ Sở CT không có thẩm quyền | `references/11-so-huu-cong-nghiep-vbhn-25-2026.md` |
| **Cập nhật 01/12/2026** — báo cáo thực hiện **KLTT 176/KL-TTCP (khoáng sản Yên Bái 2006–2012), 2681/KL-TTCP** gửi Thanh tra tỉnh trước 05/12/2026 (CV 2505/TT-P8); **số hóa hồ sơ thanh tra Nhóm II** (từ 2010, PDF/A ≥ 200 dpi, 10 thành phần; Phụ lục 02, 03, 05 chậm nhất 02/12; scan 05–15/12/2026); rà soát NĐ 99/2013, **NĐ 214/2026** theo **Luật SHTT 61/2026/QH16** (CV 4035/TTTN-PC); chuỗi luật sửa Luật XLVPHC đến **Luật 11/2026/QH16** (chưa đối chiếu bản gốc); định hướng thanh tra 2027 (KL 455-KL/TU: 80 cuộc, tránh trùng lặp) | `references/12-cap-nhat-tu-van-ban-den-di-01-12-2026.md` |
| **Ai phạt đến bao nhiêu** theo chức danh (NĐ 189/2025 + 311/2026 bản gốc): xã 50%, GĐ sở 80%, QLTT 30/50%; Điều 21 chuyển tiếp; Trưởng đoàn kiểm tra của Sở không có thẩm quyền | `references/08-tham-quyen-chuc-danh-nd189-nd311.md` |
| Tra nhanh 20 lĩnh vực → nghị định → thời hiệu → ai phạt → XỬ/CHUYỂN (dòng 20 mới 24/11/2026: **NĐ 415/2026/NĐ-CP** KH&CN, chuyển giao công nghệ, hiệu lực 05/01/2027 — Sở CHUYỂN, Chi cục QLTT xử 3 hành vi); việc còn nợ | `references/90-ma-tran-linh-vuc-nghi-dinh-tham-quyen.md` |
| Soạn văn bản: QĐ kiểm tra, KH, TB, BB công bố, BB kiểm tra, BB VPHC, QĐ-XPHC, BC kết quả, CV chuyển hồ sơ, TTr UBND tỉnh, QĐ tạm dừng/đình chỉ, BC thực hiện KLTT, **QĐ giao nhiệm vụ lập biên bản VPHC theo lĩnh vực (khuôn QĐ 5116)** | `mau-van-ban/00-README-quy-uoc.md` → mẫu 01–13 |
| Khung kiểm tra theo lĩnh vực (nội dung – căn cứ – hành vi – XỬ/CHUYỂN) | `checklists/00-README.md` → 01–08 |
| Bản gốc nghị định, thông tư | `van-ban-goc/INDEX.md` |
| Hồ sơ mẫu thật | `vi-du-thuc-te/` (Khí công nghiệp — đã ký; HCM Tây Bắc — sau KL 48; KL 45 Viglacera) |

## II. VĂN BẢN LÕI

1. **Luật XLVPHC** 15/2012 (sđ Luật 67/2020, **Luật 88/2025** — hiệu lực 01/7/2025; VBHN 63/VBHN-VPQH 2025). Viện dẫn: *"Luật Xử lý vi phạm hành chính (sửa đổi, bổ sung năm 2020 và năm 2025)"*.
2. **NĐ 118/2021** (sđ NĐ 68/2025, NĐ 190/2025) — mẫu biên bản số 01, mẫu quyết định số 02, xử phạt điện tử.
3. **NĐ 189/2025** (bản gốc `van-ban-goc/chung/`): Chủ tịch xã 50%, **GĐ sở 80%**, tỉnh 100%; Điều 21 chuyển tiếp thay mức cũ; **sửa bởi NĐ 311/2026 ngày 06/8/2026 — hiệu lực 26/9/2026** (Chánh Thanh tra tỉnh cùng nhóm GĐ sở; không dẫn NĐ 311 trong QĐ ký trước 26/9/2026) — `references/08`.
4. **NĐ 217/2025 + TT 56/2025/TT-BCT** — kiểm tra chuyên ngành; **TT 56 chỉ có 01 mẫu biên bản (Mẫu 05)**.
5. **NĐ 275/2026** (hóa chất + VLNCN, hiệu lực 25/8/2026; NĐ 71/2019 cho hành vi kết thúc trước mốc) — bản gốc trong `van-ban-goc/`; GĐ Sở đích danh Đ63.
6. **NĐ 106/2025** (PCCC, hiệu lực 01/7/2025; **k3, k4 Điều 18 sửa bởi Điều 32 NĐ 347/2026/NĐ-CP, hiệu lực 15/9/2026** — đưa vào sử dụng khi chưa tự nghiệm thu PCCC / chưa có văn bản thẩm định; bản gốc NĐ 347 ở `pccc-sct-vn/.../van-ban-goc/`) — bản gốc `van-ban-goc/pccc/`, bảng hành vi ref 04 mục B.
7. **Đã có bản gốc, đối chiếu xong**: NĐ 168/2024 (giao thông — Sở không lập BB, Đ46); NĐ 283/2026 (lao động — **hiệu lực 10/9/2026**, trước đó NĐ 12/2022; Sở không lập BB, Đ54); NĐ 115/2018 + NĐ 124/2021 (ATTP — công chức Sở lập BB k2 Đ27; "Chánh TT Sở CT" 50 tr → GĐ Sở 80 tr theo k2 Đ21 NĐ 189).
8. **Đã có bản gốc, đối chiếu xong (ref 09)**: NĐ 133/2026 (điện — GĐ Sở 80/160 tr, Đ25); NĐ 99/2020 (xăng dầu, khí — mức tổ chức, Sở lập BB k2 Đ55); NĐ 98/2020 + 24/2025 (QLTT); **NĐ 36/2020 (khoáng sản — Đ65: thanh tra CT xử Đ36, 38, 39, 55–62)**; **NĐ 412/2026 (môi trường, thay NĐ 45/2022 từ 14/11/2026 — Sở CT không có thẩm quyền xử phạt, không lập biên bản; Đ46 KNK chỉ cấp Bộ)**; NĐ 123/2024 + 281/2026 (đất đai — xã 250 tr; Sở không lập BB); NĐ 16/2022 (xây dựng — k4 Đ72 lập BB); NĐ 122/2021 + 288/2026 (**đầu tư thời hiệu 01 năm**; k4 Đ79 lập BB). **Văn bản sửa đổi đã đối chiếu (v1.3.0)**: NĐ 17/2022 (NĐ 98, 99: Đ56/61/62/63, Đ80/82/87 viết lại — Chánh TT Sở CT đích danh k2 Đ62 NĐ 99), NĐ 04/2022 (NĐ 36: Đ65 thêm Đ48; Đ5b thời hiệu 02 năm; Đ38 k3 mở rộng). Không còn nhánh "chưa hợp nhất". NĐ 16/2022 (dự thảo thay); NĐ 123/2024 + 281/2026; NĐ 45/2022 (dự thảo thay); NĐ 36/2020 + 04/2022 (dự thảo thay); NĐ 115/2018 + 124/2021; NĐ 283/2026; NĐ 133/2026; NĐ 99/2020 + 17/2022; NĐ 98/2020 + 24/2025; NĐ 282/2025.
9. **QĐ 3628/QĐ-UBND** (chức năng Sở); **QĐ 1094/QĐ-SCT 09/3/2026** (giao quyền xử phạt PGĐ).

## III. QUY TẮC CHỐT (không suy đoán lại)

- **Thời hiệu**: hóa chất, VLNCN, HHNH, PCCC, lao động, ATTP, điện = **01 năm**; đất đai, xây dựng, môi trường, khoáng sản, hàng hóa, đầu tư = **02 năm** (Điều 6 Luật sđ 88/2025). Lĩnh vực theo **nghị định điều chỉnh hành vi**. Hành vi "không thực hiện nghĩa vụ" đang tồn tại = đang thực hiện → tính từ ngày phát hiện. Hết thời hiệu → điểm c khoản 1 Điều 65: không lập BB VPHC, không ra QĐ.
- **XỬ / CHUYỂN** — 3 câu hỏi (`references/90`): (1) hành vi thuộc nghị định nào; (2) nghị định/NĐ 189+311 có trao thẩm quyền cho GĐ Sở hoặc QLTT không; (3) mức tổ chức và hình thức bổ sung có vượt trần GĐ Sở không. Sở tự phạt: hóa chất, VLNCN (kho, sử dụng, huấn luyện), hóa chất trong vận chuyển, điện lực (Đ25 NĐ 133), ATTP ngành CT (qua Đ21 NĐ 189), xăng dầu – khí và hàng hóa qua QLTT, sở hữu công nghiệp (hàng giả mạo nhãn hiệu, chỉ dẫn địa lý) qua QLTT (ref 11), **khoáng sản phần thiết kế mỏ – GĐĐH mỏ – KTAT khai thác (Đ36, 38, 39, 48, 55–62 NĐ 36/2020 qua Đ65; lập BB theo QĐ 5116/QĐ-SCT 20/8/2026)**, môi trường: từ 14/11/2026 Sở không có thẩm quyền (NĐ 412/2026 thay NĐ 45/2022). **Chức danh "Chánh Thanh tra Sở CT" trong nghị định cũ → Giám đốc Sở, phạt đến 80% trần lĩnh vực (k2 Đ6 + k2 Đ21 NĐ 189 — Bạn chốt 02/9/2026, ref 09 mục K).** Sở **không** ra QĐ phạt: giao thông, PCCC, ANTT, đầu tư, xây dựng, đất đai, môi trường, khoáng sản, lao động → chuyển bằng `mau-van-ban/09`, luôn yêu cầu "thông báo kết quả về Sở". **Riêng PCCC**: công chức Sở (CQCM về xây dựng) **được lập BB VPHC** theo k2 Đ29 NĐ 106/2025 → lập rồi chuyển Chủ tịch UBND tỉnh/Công an trong 24h.
- **Thể thức**: bám hồ sơ đã ban hành trong `vi-du-thuc-te/` trước mọi suy luận từ mẫu trong thông tư; khối ký Đoàn "TM. ĐOÀN KIỂM TRA / TRƯỞNG ĐOÀN"; BB VPHC 01 người lập, đủ 10 mục; QĐ-XPHC đủ 12 dòng căn cứ gồm Điều 57, 68, 70, 78, 85 Luật và QĐ 1094; mức = trung bình khung tổ chức; "10 ngày làm việc" cho thời hạn kiểm tra theo cách Sở đã thống nhất.
- **Kiểm tra sau kết luận thanh tra** (KL 48, KL 45): KLTT không thay biên bản VPHC; lập đoàn kiểm tra riêng đối tượng bên thứ ba; không "kiểm tra lại" nội dung đã kết luận; dẫn chiếu đúng mục/trang KLTT; thời hiệu chạy song song. Sở nằm trong bảng trách nhiệm KLTT → báo cáo theo Điều 54 Luật Thanh tra 2025 bằng `mau-van-ban/12`.
- **Chuyển tiếp 25/8/2026** (hóa chất, VLNCN): hành vi kết thúc trước → NĐ 71/2019; đang diễn ra/sau → NĐ 275/2026 (k1 Đ74); khiếu nại QĐ cũ → quy định thời điểm ban hành.
- **GATE bản gốc**: chỉ ghi điểm-khoản-điều vào biên bản/QĐ khi đã đối chiếu bản gốc trong `van-ban-goc/` hoặc vbpl.vn; chưa có → mô tả hành vi + "xử lý theo quy định pháp luật về xử phạt VPHC trong lĩnh vực …". Không bịa số/ngày văn bản; không tự điền số QĐ chưa ban hành.

## IV. QUY TRÌNH CHUẨN MỘT VỤ VIỆC (mọi lĩnh vực)

```
Phát hiện (kế hoạch / đột xuất / chỉ đạo / KLTT)
→ QĐ kiểm tra (Mẫu 01)  → KH kiểm tra (02, người ra QĐ duyệt) → TB Điều 7 trong 3 ngày LV (03)
→ Công bố (04) → Kiểm tra theo checklist lĩnh vực → BB kiểm tra Mẫu 05 (05) + Phụ lục hồ sơ
   + mục 4.5 xác định hành vi – thời hiệu – thẩm quyền
→ Rẽ nhánh từng hành vi:
   a) còn thời hiệu, thuộc Sở → BB VPHC (06) trong 2 ngày LV → giải trình 2/5 ngày LV
      → QĐ-XPHC (07) trong 7 ngày LV (GĐ hoặc PGĐ theo QĐ 1094) → giao QĐ 2 ngày LV → nộp 10 ngày
   b) vượt thẩm quyền → BB VPHC + TTr Chủ tịch UBND tỉnh (10) trong 10 ngày LV
   c) thuộc cơ quan khác → CV chuyển hồ sơ (09) trong 24 giờ (nếu đã lập BB) / ngay sau kiểm tra
   d) hết thời hiệu → ghi nhận, không BB VPHC; khắc phục hậu quả nếu cần (k2 Đ65)
   e) dấu hiệu tội phạm → chuyển cơ quan điều tra trước (Đ62)
→ BC kết quả Mẫu 06 (08) ≤ 10 ngày LV → văn bản nhận xét của người ra QĐ ≤ 15 ngày
→ Theo dõi thi hành, khắc phục; cưỡng chế; [BC thực hiện KLTT (12)]; lưu HSKT
```
Thời hạn chi tiết: `references/00` mục C. Trùng thanh tra/kiểm toán → tạm dừng/đình chỉ (Mẫu 11).

## V. LIÊN KẾT PLUGIN

- Nghĩa vụ gốc, điều kiện, cấp phép, kỹ thuật: `sd-vlncn-sct-vn`, `kho-vlncn-sct-vn`, `hl-vlncn-sct-vn`, `hc-sct-vn`, `hnh-sct-vn`, `kccn-sct-vn`, `xd-sct-vn`, `pccc-sct-vn`, `qlks-sct-vn`, `tkm-sct-vn`, `bvmt-sct-vn`, `attp-sct-vn`. Plugin này chỉ lo chế tài + quy trình kiểm tra dẫn tới chế tài.
- Soạn/render docx: `vbhc-vn`; người ký, dòng Lưu, phân công phòng: `sct-laocai-org-vn`; đọc PDF văn bản đến/KLTT: `vbhc-pdf-reader-vn`.
- Các plugin `hnh-sct-vn` (đang trỏ `xlvphc-sct-vn`), `qlks-sct-vn/08`, `bvmt-sct-vn/06`, `pccc-sct-vn` cần sửa trỏ về `xp-sct-vn` ở phiên sau.

## VI. CẤU TRÚC

```
xp-sct-vn/skills/xp-sct-vn/
├── SKILL.md
├── CHANGELOG.md, CHANGELOG-v2026.09.01.md
├── references/
│   ├── 00-phan-chung-luat-xlvphc.md
│   ├── 01-vlncn-hoachat/ (01–07 kế thừa xp-hc-vlncn-sct-vn v1.6.0; 07 = quy trình kiểm tra dùng chung)
│   ├── 02-hhnh-van-chuyen.md · 03-ccn-dau-tu-xay-dung-dat-dai.md · 04-pccc-nganh-cong-thuong.md
│   ├── 05-kho-vlncn-thiet-ke-hanh-vi.md · 06-khoang-san-moi-truong-chuyen-ho-so.md
│   ├── 07-attp-atvsld-dien-xangdau.md · 08-tham-quyen-chuc-danh-nd189-nd311.md · 09-doi-chieu-ban-goc-cac-nhanh.md · 10-luat-88-2025-nd-118-doi-chieu-nguyen-van.md · 90-ma-tran-linh-vuc-nghi-dinh-tham-quyen.md
├── mau-van-ban/ 00-README + 01–13 (13 = QĐ giao nhiệm vụ lập BB VPHC theo lĩnh vực)
├── checklists/ 00-README + 01–08
├── vi-du-thuc-te/ (Khí công nghiệp mẫu thật 7 file; HCM Tây Bắc 10 file; KL 45 Viglacera; KH PGĐ duyệt)
└── van-ban-goc/ (NĐ 275/2026, NĐ 282/2025, TT 56/2025, VBHN 78/2026; chung/ 189+311; pccc/ 106; giao-thong/ 168; lao-dong/ 283; attp/ 115+124; dien-luc/ 133; xang-dau-khi/ 99; thuong-mai/ 98+24; khoang-san/ 36+04/2022; chung/ +17/2022; moi-truong/ 45; dat-dai/ 123+281; xay-dung/ 16; dau-tu/ 122+288 + INDEX)
```
