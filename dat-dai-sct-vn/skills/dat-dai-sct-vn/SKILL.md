---
name: dat-dai-sct-vn
description: "ĐẤT ĐAI phục vụ dự án công nghiệp, Sở Công Thương Lào Cai: THU HỒI ĐẤT, BỒI THƯỜNG, HỖ TRỢ, TÁI ĐỊNH CƯ, giải phóng mặt bằng (GPMB). Kích hoạt: thu hồi đất, bồi thường, hỗ trợ, tái định cư, GPMB, mặt bằng sạch, kế hoạch thu hồi đất, thông báo thu hồi đất, kiểm đếm bắt buộc, phương án bồi thường, niêm yết, chi trả, cưỡng chế thu hồi đất, thưởng bàn giao mặt bằng trước thời hạn, trích đo địa chính, cho thuê đất, Hội đồng bồi thường, đơn vị tổ chức thực hiện nhiệm vụ bồi thường, UBND cấp xã. Nguồn: Sổ tay hướng dẫn trình tự, thủ tục bồi thường, hỗ trợ, tái định cư của Sở Nông nghiệp và Môi trường tỉnh Lào Cai (7/2026): quy trình 12 bước, thẩm quyền cấp xã, bảng mốc thời hạn, 10 tình huống phát sinh, 39 biểu mẫu. Dùng khi: đọc báo cáo GPMB KCN, CCN của xã và chủ đầu tư; xác định hồ sơ đang ở bước nào; viết phần vướng mắc GPMB trong báo cáo, tờ trình; trả lời doanh nghiệp. Từ khóa thêm: Luật Đất đai 31/2024/QH15, NĐ 88/2024, NĐ 102/2024, NĐ 151/2025, NĐ 49/2026, NQ 254/2025/QH15, QĐ 40, 47/2026/QĐ-UBND."
---

# dat-dai-sct-vn — Đất đai phục vụ dự án công nghiệp (Sở Công Thương Lào Cai)

> **Tra văn bản gốc (Bạn chốt 09/10/2026, áp dụng mọi plugin):** đọc `van-ban-goc/00-DANH-MUC-CHUNG.md` và chạy `python3 scripts/tim_van_ban.py "<số hiệu hoặc cụm từ>"` TRƯỚC khi kết luận văn bản nào chưa có trong kho. Văn bản đã có trong danh mục thì phải mở toàn văn `.txt` cùng tên đặt cạnh bản gốc để trích; cấm trả lời "không có tài liệu", "chưa có trong gói", "không mở được toàn văn", "tra mạng khi cần nguyên văn". Khi Bạn gửi văn bản quy phạm pháp luật trong phiên: (a) đọc số, ngày, cơ quan, người ký bằng script (GATE), không đọc bằng mắt; (b) đặt tên `YYYY.MM.DD-SỐ.KÝ.HIỆU-Tên-trích-yếu-ngắn`, giữ nguyên định dạng gốc; (c) lưu vào `van-ban-goc/` của plugin chủ theo lĩnh vực, không nhân bản sang plugin khác; (d) sinh `.txt` bằng `scripts/trich_chu_van_ban_goc.py`; (e) chạy `scripts/build_so_cai_van_ban_goc.py` ở gốc kho để cập nhật danh mục; (f) cập nhật reference tóm tắt + CHANGELOG; (g) push, mở PR. Phiên không có quyền ghi kho thì nói ngay ở câu đầu và hướng dẫn Bạn dùng Hộp thư nạp kho `_inbox/` trên GitHub (`_inbox/README.md`, 6 bước), không được chỉ tóm tắt rồi bỏ qua tệp.

> **Lấy toàn văn văn bản quy phạm pháp luật từ thuvienphapluat.vn — TỰ ĐỘNG, không chờ Bạn nhắc (Bạn chốt 27/11/2026; quy trình đã chạy được 26/11/2026; áp dụng mọi plugin):** cần toàn văn một luật, nghị định, thông tư, quyết định… mà MCP `sct-tra-cuu` (`tra_phap_luat`, `tra_van_ban`, `tra_reference`) và `scripts/tim_van_ban.py` đều không có (thường là văn bản ngoài lĩnh vực công thương, vd Nghị định 335/2025/NĐ-CP về đánh giá công chức) thì tự lấy qua trình duyệt trên máy Bạn, không hỏi lại: (1) WebSearch chỉ dùng để tìm đường dẫn trang văn bản trên thuvienphapluat.vn (bản tóm tắt của báo không thay được toàn văn); WebFetch bị chặn ở thuvienphapluat.vn, luatnguyen, congbao.chinhphu.vn — không thử lại, không vòng qua bằng curl; (2) nạp công cụ Claude in Chrome trong MỘT lần ToolSearch (`list_connected_browsers`, `select_browser`, `tabs_context_mcp`, `tabs_create_mcp`, `navigate`, `get_page_text`, `javascript_tool`, `computer`, `tabs_close_mcp`); máy có 2 Chrome kết nối thì `select_browser` trước, Bạn không chỉ định thì chọn Browser 1; Chrome không kết nối thì làm y các bước bằng trình duyệt tích hợp của ứng dụng Claude; (3) mở tab mới (`tabs_context_mcp` createIfEmpty) → `navigate` tới trang văn bản → `get_page_text`; (4) `get_page_text` cắt ở 50.000 ký tự nên thường mất Phụ lục, mẫu biểu ở cuối — đây là giới hạn công cụ, KHÔNG phải trang chặn, không vội kết luận phải đăng nhập; lấy phần còn thiếu bằng `javascript_tool`: đọc `document.body.innerText`, cắt từ mốc (vd `lastIndexOf('PHỤ LỤC II')`), chuẩn hóa bớt xuống dòng và chuỗi dấu chấm, gán vào biến `window.__vb` rồi trả từng khúc khoảng 1.000–1.600 ký tự, ghép đủ đến hết văn bản; (5) trang đòi đăng nhập: tài khoản cơ quan đã lưu sẵn trong Chrome, chỉ bấm nút Đăng nhập, KHÔNG BAO GIỜ gõ mật khẩu; tài khoản dùng chung tối đa 5 người — hiện cảnh báo "có 1 người khác bị Đăng xuất" thì bấm Đồng ý luôn, không hỏi Bạn (quy tắc cơ quan: nhiều người đăng nhập thì ưu tiên người đăng nhập sau, người đang làm; người đăng nhập trước thường lấy văn bản xong để treo — Bạn chốt 27/11/2026); (6) lấy xong đóng tab (`tabs_close_mcp`); (7) đối chiếu số, ngày, cơ quan ban hành, trích yếu trên trang với văn bản cần tìm (số trùng khác năm là văn bản khác: 303/2025 ≠ 303/2026); (8) lưu vào kho để lần sau không phải lấy lại: tệp `.txt` toàn văn đặt tên `YYYY.MM.DD-SỐ.KÝ.HIỆU-Tên-trích-yếu-ngắn.txt`, dòng đầu ghi "Nguồn: thuvienphapluat.vn, lấy ngày dd/mm/yyyy", vào `van-ban-goc/` của plugin chủ theo lĩnh vực (ngoài mọi lĩnh vực → `vbhc-vn`), chạy `scripts/build_so_cai_van_ban_goc.py`, push, mở PR và merge; phiên không có quyền ghi kho thì vẫn giao tệp và hướng dẫn Bạn nạp qua Hộp thư `_inbox/`; (8b) VĂN BẢN DÀI (Bạn chốt 27/11/2026, đã chạy được): `javascript_tool` chỉ trả khoảng 1.100 ký tự mỗi lần, `get_page_text` 50.000 ký tự, máy ảo đám mây bị thuvienphapluat, luatvietnam chặn, nút "Tải về" không ra tệp đọc được — nên chuyển qua Google Docs: (i) trong trang thuvienphapluat dùng `javascript_tool` `fetch` (credentials include) các trang văn bản cần lấy, lấy chữ phần tử `.content1` (đổi `br`, `p`, `tr` thành xuống dòng), nối nhiều văn bản vào một chuỗi có dòng phân cách `=====VANBAN <số hiệu> =====`, đặt vào một `textarea`, chọn hết rồi `computer` phím ctrl+c; (ii) tạo Google Docs bằng `mcp__Google_Drive__create_file` (mimeType document) trong thư mục Drive "Văn bản QPPL tải từ thuvienphapluat" (id 1fgC7yr2I49TH7Te6Mu8KL--V-p7R8fwJ), mở tài liệu trong Chrome, bấm vào thân rồi ctrl+shift+v; (iii) chờ khoảng 10 giây, `mcp__Google_Drive__download_file_content` exportMimeType text/plain — tệp tự lưu vào máy ảo, tách theo dòng phân cách; tài liệu giữ lại trong thư mục Drive cho Bạn; (9) Bạn cần file thì dựng Word: Times New Roman 13, lề trên, dưới 2 cm, trái 3 cm, phải 2 cm; Chương, Mục, tiêu đề in đậm căn giữa; "Điều n." in đậm; soi bản PDF kiểm tra trang trắng rồi mới giao. Chỉ khi cả Chrome lẫn trình duyệt tích hợp không kết nối được, hoặc trang không có văn bản, mới báo Bạn tải bổ sung.

## I. KHI NÀO DÙNG PLUGIN NÀY

Sở Công Thương KHÔNG phải cơ quan quản lý đất đai và KHÔNG thực hiện thu hồi đất, bồi thường. Plugin này phục vụ ba việc của Phòng Quản lý công nghiệp:

1. **Đọc hiểu báo cáo GPMB** của UBND cấp xã, chủ đầu tư hạ tầng KCN, CCN, Ban Quản lý: xác định dự án đang ở bước nào trong 12 bước, còn bao nhiêu bước, mốc thời hạn tối thiểu còn lại → reference `03`, `04`, checklist `checklist-doc-bao-cao-gpmb.md`.
2. **Viết đúng thuật ngữ, đúng chủ thể** phần GPMB trong báo cáo, tờ trình, thông báo kết luận họp, công văn đôn đốc về KCN, CCN, dự án công nghiệp → reference `02`, `09`.
3. **Trả lời doanh nghiệp, chủ đầu tư** về trình tự, ai làm gì, hồ sơ chủ đầu tư phải cung cấp → reference `03` mục Bước 1, reference `09`.

Không dùng plugin này để: tính tiền bồi thường, áp giá đất, xác định loại đất, nguồn gốc đất của trường hợp cụ thể (thuộc UBND cấp xã, đơn vị tổ chức thực hiện nhiệm vụ bồi thường, Sở Nông nghiệp và Môi trường).

## II. NGUỒN VÀ MỨC ĐỘ TIN CẬY — ĐỌC TRƯỚC

Toàn bộ nội dung lấy từ **Sổ tay hướng dẫn trình tự, thủ tục bồi thường, hỗ trợ, tái định cư khi Nhà nước thu hồi đất** của Sở Nông nghiệp và Môi trường tỉnh Lào Cai (bìa ghi Ủy ban nhân dân tỉnh Lào Cai - Sở Nông nghiệp và Môi trường; file PDF tạo ngày 27/7/2026; 119 trang in, 61 trang PDF dạng trang đôi).

- Sổ tay là **tài liệu hướng dẫn, tuyên truyền**: không có số, ký hiệu, ngày ban hành, người ký. **CẤM viện dẫn Sổ tay làm căn cứ pháp lý** trong văn bản của Sở; chỉ viện dẫn luật, nghị định, nghị quyết, quyết định mà Sổ tay dẫn tới.
- Ngày 02/10/2026 đã đối chiếu **toàn bộ** điều khoản Sổ tay dẫn với bản gốc (bản Word trong `van-ban-goc/trung-uong/` và `van-ban-goc/tinh/`), kể cả QĐ 40/2026, QĐ 18/2025, QĐ 43/2026 của UBND tỉnh và NĐ 101/2024. Phần lớn khớp; 07 điểm Sổ tay dẫn chưa đúng hoặc chưa đủ và 11 quy định Sổ tay chưa nêu ghi ở reference `11` — **đọc reference `11` trước khi viện dẫn điều khoản**.
- Các mốc 02 ngày, 03 ngày làm việc, 05 ngày làm việc, 30 ngày làm việc trong quy trình là hướng dẫn riêng của Sổ tay: không có trong luật, nghị định và cũng không có trong QĐ 47/2026/QĐ-UBND của tỉnh.
- Bản gốc Luật Đất đai trong kho là bản ban hành lần đầu, chưa hợp nhất các luật sửa đổi sau Luật 43/2024.
- Sổ tay có 18 điểm chưa thống nhất hoặc dẫn chưa đúng (số biểu mẫu, thời hạn niêm yết ghi trong mẫu, tên phòng chuyên môn, mẫu NĐ 151 đã hết hiệu lực, Điều 39 NĐ 102) → reference `10`. Gặp các điểm này lấy theo phần thân quy trình và điều luật được dẫn.
- Bản gốc Sổ tay: `van-ban-goc/So-tay-BTHTTDC-SNNMT-Lao-Cai-7-2026.pdf` (13,4 MB, chỉ có trên GitHub); bản trích chữ bằng máy: `van-ban-goc/So-tay-BTHTTDC-SNNMT-Lao-Cai-7-2026-OCR.txt` (có lỗi nhận dạng, chỉ dùng để tìm kiếm).

## III. TÓM TẮT CỐT LÕI

**Chủ thể** (reference `02`): Chủ tịch UBND cấp xã ban hành thông báo thu hồi đất, quyết định kiểm đếm bắt buộc, quyết định phê duyệt phương án bồi thường, hỗ trợ, tái định cư, quyết định thu hồi đất, quyết định cưỡng chế; quyết định thành lập Hội đồng bồi thường, hỗ trợ, tái định cư theo từng dự án. Đơn vị, tổ chức thực hiện nhiệm vụ bồi thường, hỗ trợ, tái định cư lập kế hoạch, kiểm đếm, lập phương án, chi trả. Phòng Kinh tế (xã) hoặc Phòng Kinh tế, Hạ tầng và Đô thị (phường) hoặc Phòng Nông nghiệp và Môi trường thẩm định, trình. Chủ đầu tư có văn bản đề nghị kèm hồ sơ dự án, cung cấp bản vẽ ranh giới, bảo đảm kinh phí.

**12 bước** (reference `03`): (1) xây dựng kế hoạch thu hồi đất, điều tra, khảo sát, đo đạc, kiểm đếm; (2) họp với người có đất trong khu vực thu hồi; (3) thông báo thu hồi đất; (4) điều tra, khảo sát, đo đạc, kiểm đếm, xác định nguồn gốc đất; (5) lập phương án; (6) niêm yết, lấy ý kiến; (7) thẩm định, phê duyệt phương án; (8) niêm yết, gửi phương án đã phê duyệt; (9) chi trả; (10) quyết định thu hồi đất; (11) vận động bàn giao mặt bằng; (12) quản lý quỹ đất đã thu hồi.

**Mốc thời hạn hay dùng** (đủ bảng tại reference `04`):

| Việc | Thời hạn theo Sổ tay |
|---|---|
| Xây dựng kế hoạch thu hồi đất | 10 ngày kể từ ngày nhận văn bản đề nghị của chủ đầu tư kèm hồ sơ dự án (k1 Đ28 NĐ 102/2024) |
| Gửi thông báo thu hồi đất trước khi ban hành quyết định thu hồi đất | chậm nhất 60 ngày với đất nông nghiệp, 120 ngày với đất phi nông nghiệp (điểm a k9 Đ3 NQ 254/2025/QH15); không áp dụng khi người có đất đồng ý thu hồi trước thời hạn hoặc khi thông báo được ban hành lại |
| Hiệu lực thông báo thu hồi đất | 12 tháng kể từ ngày ban hành |
| Niêm yết công khai phương án | 10 ngày (điểm b k9 Đ3 NQ 254/2025/QH15) |
| Đối thoại với trường hợp còn ý kiến không đồng ý | trong 30 ngày kể từ ngày tổ chức lấy ý kiến |
| Thẩm định phương án | không quá 30 ngày kể từ ngày nhận đủ hồ sơ (k3 Đ3 NĐ 88/2024; Sổ tay ghi 30 ngày làm việc) |
| Phê duyệt phương án | không quá 05 ngày làm việc (theo Sổ tay) |
| Chi trả tiền bồi thường, hỗ trợ | 30 ngày kể từ ngày quyết định phê duyệt phương án có hiệu lực (điểm a k3 Đ94 Luật Đất đai) |
| Cho thuê đất, giao đất sau khi có mặt bằng | không quá 15 ngày làm việc (Đ10 QĐ 47/2026/QĐ-UBND) |
| Ban hành quyết định thu hồi đất | 10 ngày kể từ ngày đủ một trong 07 điều kiện (reference `03` Bước 10) |

## IV. QUY TẮC HÀNH VĂN KHI SỞ VIẾT VỀ GPMB

1. Hiện trạng GPMB do UBND cấp xã, chủ đầu tư quản lý: số liệu diện tích đã thu hồi, đã chi trả, số hộ còn vướng lấy từ báo cáo của xã, chủ đầu tư (kỳ cập nhật mới nhất trong `kccn-sct-vn`); không tự suy ra từ mốc thời hạn.
2. Giao việc đúng chủ thể: việc ban hành thông báo, quyết định, tổ chức kiểm đếm, cưỡng chế ghi "đề nghị UBND xã (phường)…"; việc hướng dẫn nghiệp vụ đất đai, kiểm tra, ký duyệt bản đồ địa chính ghi "đề nghị Sở Nông nghiệp và Môi trường…"; không giao cho Sở Công Thương.
3. Dùng đúng tên gọi: "thông báo thu hồi đất", "quyết định kiểm đếm bắt buộc", "quyết định cưỡng chế thực hiện quyết định kiểm đếm bắt buộc", "phương án bồi thường, hỗ trợ, tái định cư", "quyết định thu hồi đất", "quyết định cưỡng chế thực hiện quyết định thu hồi đất", "đơn vị, tổ chức thực hiện nhiệm vụ bồi thường, hỗ trợ, tái định cư".
4. Khi ước tiến độ: cộng các mốc tối thiểu ở reference `04` mục B, ghi rõ là thời gian tối thiểu theo trình tự, chưa kể thời gian vận động, kiểm đếm bắt buộc, cưỡng chế.
5. Không chép số biểu mẫu trong phần thân Sổ tay (mẫu số 01 đến 17) sang văn bản; số biểu mẫu đúng theo danh mục 39 mẫu ở Phụ lục → reference `08`.
6. Không dẫn Điều 5 và các mẫu số 45 đến 48 NĐ 151/2025/NĐ-CP (hết hiệu lực từ 31/01/2026 theo NĐ 49/2026/NĐ-CP); không dẫn Điều 39 NĐ 102/2024/NĐ-CP cho cưỡng chế thu hồi đất thực hiện dự án.
7. Thẩm quyền của Chủ tịch UBND cấp xã dẫn Điều 3 Quyết định số 40/2026/QĐ-UBND ngày 31/5/2026; với cho thuê đất phải xác định dự án nằm trong một xã hay nhiều xã trước khi ghi cơ quan có thẩm quyền (reference `13`).
8. Giá đất, đơn giá bồi thường, mức hỗ trợ, mức thưởng, diện tích tối thiểu tách thửa chỉ lấy từ văn bản của tỉnh ở reference `12`; khu, cụm công nghiệp chưa có trong Phụ lục IV Bảng giá đất thì không tự suy giá.

## V. CÁC REFERENCE FILES

| File | Nội dung |
|---|---|
| `references/01-nguon-va-van-ban-vien-dan.md` | Mô tả Sổ tay, mục lục theo trang in; danh mục văn bản pháp luật Sổ tay viện dẫn và điều khoản được dẫn; cảnh báo chưa đối chiếu bản gốc |
| `references/02-tham-quyen-cap-xa-va-hoi-dong.md` | Thẩm quyền, nhiệm vụ của UBND cấp xã, Chủ tịch UBND cấp xã; Hội đồng bồi thường, hỗ trợ, tái định cư; Tổ giúp việc kiểm đếm; vai trò chủ đầu tư |
| `references/03-quy-trinh-12-buoc.md` | Trình tự 12 bước: ai làm, hồ sơ, thời hạn, biểu mẫu từng bước |
| `references/04-bang-moc-thoi-han.md` | Bảng toàn bộ mốc thời hạn; cách cộng thời gian tối thiểu của một dự án |
| `references/05-kiem-dem-bat-buoc-va-cuong-che.md` | Kiểm đếm bắt buộc, cưỡng chế kiểm đếm bắt buộc, cưỡng chế thu hồi đất, xử lý tài sản khi cưỡng chế (có nội dung vật liệu nổ công nghiệp) |
| `references/06-thuong-khieu-nai-dia-chinh.md` | Thưởng bàn giao mặt bằng trước thời hạn; giải quyết khiếu nại; chỉnh lý hồ sơ địa chính; kiểm tra, nghiệm thu bản đồ địa chính, trích đo |
| `references/07-muoi-truong-hop-phat-sinh.md` | 10 tình huống phát sinh và cách xử lý |
| `references/08-danh-muc-39-bieu-mau.md` | Danh mục 39 biểu mẫu Phụ lục, trang in, cơ quan ký; bảng quy đổi số mẫu giữa phần thân và Phụ lục |
| `references/09-ap-dung-cho-so-cong-thuong.md` | Cách dùng cho KCN, CCN, dự án công nghiệp: đọc báo cáo xã, câu hỏi cần hỏi, mẫu câu |
| `references/10-diem-chua-thong-nhat-trong-so-tay.md` | Các điểm chưa thống nhất, lỗi in trong Sổ tay và cách xử lý |
| `references/11-doi-chieu-ban-goc-va-bo-sung.md` | Kết quả đối chiếu Sổ tay với bản gốc; 07 điểm dẫn chưa đúng; 11 quy định Sổ tay chưa nêu (ngoại lệ 75%, thu hồi trước khi phê duyệt phương án, thời gian không cưỡng chế, di dời cơ sở sản xuất…); bảng ngày ban hành, hiệu lực; văn bản còn thiếu |
| `references/12-van-ban-tinh-lao-cai-gia-dat-don-gia-tach-thua.md` | NQ 19/2025/NQ-HĐND Bảng giá đất (giá đất nông nghiệp, giá đất từng KCN, CCN); QĐ 21/2025 bồi thường nhà, công trình, di chuyển máy móc; QĐ 49/2026 diện tích tối thiểu tách thửa; QĐ 18/2025 chính sách bồi thường, mức thưởng bàn giao sớm, hỗ trợ ổn định sản xuất kinh doanh; QĐ 20/2025 cây trồng, vật nuôi; QĐ 43/2026 nghiệm thu sản phẩm đo đạc |
| `references/13-phan-cap-va-trinh-tu-thu-tuc-cua-tinh.md` | QĐ 40/2026/QĐ-UBND: 16 khoản phân cấp cho Chủ tịch UBND cấp xã (thu hồi đất, phê duyệt phương án, cho thuê đất trả tiền hằng năm cho tổ chức…); QĐ 47/2026/QĐ-UBND: trình tự thu hồi phần còn lại khi thỏa thuận trên 75%, thu hồi trước khi phê duyệt phương án, giao đất, cho thuê đất không quá 15 ngày làm việc |
| `references/14-cap-nhat-tu-van-ban-den-di-01-12-2026.md` | **(MỚI 01/12/2026)** CCN có đất mặt nước hồ chứa: hồ trong Danh mục không được san lấp (QĐ 114/QĐ-UBND 16/01/2026; điểm a k1 Đ56, k4 Đ58 NĐ 53/2024 bổ sung bởi NĐ 23/2026) chỉ được lấn, thu hẹp cho mục đích công cộng, QP-AN, an sinh, thiên tai hoặc khi Thủ tướng cho phép — không cho CCN (CV 3443/TNN-HTB, CV 11740/SNNMT-TNN&KTTV); đất sau đóng cửa mỏ do Chủ tịch UBND xã thu hồi (k6 Đ3 QĐ 40/2026), UBND xã quản lý (Đ221 Luật Đất đai) |
| `checklists/checklist-doc-bao-cao-gpmb.md` | Bảng kiểm khi đọc báo cáo GPMB của xã, chủ đầu tư |
| `van-ban-goc/00-MUC-LUC.md` | Mục lục văn bản gốc |

## VI. LIÊN KẾT PLUGIN

| Plugin | Khi nào chuyển sang |
|---|---|
| `kccn-sct-vn` | Hiện trạng GPMB từng KCN, CCN (kỳ cập nhật mới nhất), điều kiện khởi công, tiến độ NQ 34-NQ/TU |
| `dacn-sct-vn` | Điểm nghẽn GPMB của dự án động lực, báo cáo tăng trưởng |
| `xp-sct-vn` | Xử phạt vi phạm hành chính về đất đai trong CCN |
| `xd-sct-vn` | Điều kiện khởi công, giấy phép xây dựng sau khi có mặt bằng |
| `qlks-sct-vn` | Thu hồi khoáng sản, đất đá thải trong phạm vi dự án |
| `sd-vlncn-sct-vn`, `kho-vlncn-sct-vn` | Vật liệu nổ công nghiệp trên đất bị cưỡng chế thu hồi; nổ mìn phục vụ san gạt mặt bằng |
| `vbhc-vn`, `sct-laocai-org-vn` | Thể thức văn bản, người ký |
