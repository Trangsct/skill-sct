# CHANGELOG

## 1.80.0 — 02/12/2026 — Ref 56 mục H: Báo cáo 700/BC-TGV ngày 21/10/2026 (GPMB đường sắt đến 18/10/2026)

- Ref 56 mục H: bảng đối chiếu 700 với 727 (diện tích, phường Lào Cai, giải ngân); dự án thành phần 1 còn 0,44 ha Công ty TNHH Tân Bình Minh; điểm lệch QĐ 1889/QĐ-BXD (29/10 hay 30/10/2025), TB 153/158, 279-TB/BCD. Toàn văn ở kho riêng tư. Trạng thái hồ sơ di dời KCN Đông Phố Mới ghi thêm văn bản 700.
- `plugin.json` 1.79.0 → 1.80.0.

## 1.66.0 — 12/11/2026 — Đường sắt Lào Cai - Hà Nội - Hải Phòng: di dời KCN, CCN Đông Phố Mới, CCN Sơn Mãn (ref 56)

- Ref 56: Báo cáo 727/BC-TGV ngày 02/11/2026 (GPMB đến 30/10/2026), QĐ 4093/QĐ-UBND ngày 02/11/2026 (Tổ hỗ trợ doanh nghiệp), TB 279-TB/VPTU mục 4; ref 17, ref 12, sổ lỗi L002 cập nhật; 2 rule check_facts. Chi tiết: `CHANGELOG-v2026.11.12.md`.
- `plugin.json` 1.64.1 → 1.66.0.

## 1.65.0 — 05/11/2026 — Thông tư 69/2026/TT-BCT sửa TT 14/2024 (ref 55); Hội đồng CCN Phú Thịnh 6 QĐ 4154/QĐ-UBND (ref 54 mục I)

- Chi tiết: `CHANGELOG-v2026.11.05.md`.
- `plugin.json` 1.64.0 → 1.65.0.

## 1.63.0 — 04/11/2026 — CCN Bát Xát: xã thông báo tiếp nhận hồ sơ thành lập (ref 54 mục H)

- Ref 54 mục H: TB 693/TB-UBND 03/11/2026 của UBND xã Bát Xát (54 ha theo QĐ 1958/QĐ-TTg; hồ sơ Công ty CP Đầu tư và Phát triển Tân Kim Thành; nhận hồ sơ khác 04/11–17h 18/11/2026); việc tiếp theo; anti-error KCN Bát Xát. Chi tiết: `CHANGELOG-v2026.11.04.md`.
- `plugin.json` 1.62.0 → 1.63.0.

## 1.62.0 — 03/11/2026 — Văn bản KCN, CCN 27/10–03/11/2026 từ bản tin egov1 (ref 54 mục G)

- Ref 54 mục G: QĐ 4056/QĐ-UBND khu tái định cư CCN Yên Hợp; Đề án di dời CCN Đầm Hồng; 8830/STC-TĐ danh mục khởi công, khánh thành; Tờ trình Hội đồng lựa chọn chủ đầu tư CCN An Thịnh (7215/TTr-SCT), Phú Thịnh 6 (7233/TTr-SCT); việc khác. SKILL.md dòng ref 54. Chi tiết: `CHANGELOG-v2026.11.03.md`.
- `plugin.json` 1.61.1 → 1.62.0.

## 1.61.1 — 28/10/2026 — Sổ lỗi tự ghi L001, L002 (bài phát biểu BCH: thiếu KCN đang hoạt động; Đông Phố Mới di dời về Khu Bản Qua)

- `references/so-loi-tu-ghi.md` (mới): L001 danh sách KCN đang hoạt động phải đủ 06 khu (Tằng Loỏng, Đông Phố Mới, Bắc Duyên Hải, Phía Nam, Âu Lâu, Minh Quân); L002 nơi di dời KCN Đông Phố Mới là Khu san gạt MB + HTKT Khu Bản Qua (95 ha) và Lô SX1, SX2 Kim Thành - Bản Vược, không phải CCN Bát Xát; bài học "áp dụng plugin, không tin mặc nhiên bản lãnh đạo sửa". check_facts thêm 2 rule `kcn-dang-hoat-dong-thieu-khu`, `dong-pho-moi-di-doi-khong-phai-ccn-bat-xat`. SKILL.md thêm dòng dẫn sổ lỗi.
- `plugin.json` → 1.61.1.

## 1.61.0 — 28/10/2026 — Ref 54 mục F: TB 192/TB-VPUBND (Đề án KCN sinh thái Tằng Loỏng); số liệu và quy tắc Giám đốc duyệt bài phát biểu BCH

- Ref 54: tóm tắt TB 192/TB-VPUBND 28/10/2026 (7 đầu việc, mốc tháng 12/2026, dự toán 2027; việc của Sở Công Thương là phối hợp hướng dẫn sản xuất sạch hơn); mục D số liệu đọc trước BCH (12 KCN ≈ 3.600 ha; ba dự án QĐ 767 nêu tên Phía Nam, Minh Quân, Âu Lâu); E.6 an ninh trật tự viết mềm "(nếu có)", E.7 không đề nghị vượt cấp trước Hội nghị Tỉnh ủy.
- `plugin.json` → 1.61.0. Chi tiết: `CHANGELOG-v2026.10.28-4.md`.

## [1.60.0] - 28/10/2026 — TBKL 1173-TB/TU Thường trực Tỉnh ủy (mốc GPMB từng xã, phường), bộ máy BCĐ GPMB (QĐ 01-QĐ/TU, QĐ 2029, 2030/QĐ-UBND bản gốc), Hội nghị Chủ tịch với 45 DN 27/10, mẫu 11 công văn UBND tỉnh triển khai kết luận (ref 54)

- Chi tiết: `CHANGELOG-v2026.10.28-3.md`.

## [1.58.0] - 28/10/2026 — Luật Đầu tư 143/2025/QH15 bản gốc (PDF + Word + .txt), ref 53: điểm b khoản 8 Điều 24 — hạ tầng CCN không chấp thuận CTĐT; công văn đăng ký sửa Quy chế CCN theo NĐ 303 (rút gọn)

- Chi tiết: `CHANGELOG-v2026.10.28.md` (phần v1.58.0).

## [1.57.0] - 28/10/2026 — Luật Đầu tư 143/2025/QH15 bản gốc (PDF + Word + .txt), ref 52: điểm b khoản 8 Điều 24 — hạ tầng CCN không chấp thuận CTĐT; công văn đăng ký sửa Quy chế CCN theo NĐ 303 (rút gọn)

- Chi tiết: `CHANGELOG-v2026.10.28.md`.

## [1.56.0] - 23/10/2026 — QĐ 3936/QĐ-HĐ ngày 22/10/2026 ban hành Quy định tiêu chí lựa chọn CĐT CCN Tân Hợp (ref 51, khuôn chuẩn, khối ký TM. HỘI ĐỒNG)

- Chi tiết: `CHANGELOG-v2026.10.23.md`.

## [1.55.0] - 19/10/2026 — Chương trình 130-CTr/TU: báo cáo UBND tỉnh gửi Thường trực Tỉnh ủy (ref 49, mẫu 09), tài liệu Giám đốc đón đoàn và báo cáo tổng hợp của Sở (ref 50, mẫu 10); 10 mẫu thật; tệp trạng thái hồ sơ

- Gộp nhánh `claude/ctr130-thuong-truc-tinh-uy-18-10` (phiên claude.ai, đánh số 1.53.0/1.54.0 trên nền cũ); ref đánh lại 48 → 49, 49 → 50 vì ref 48 đã là QĐ 3865 Xuân Ái.
- Chi tiết: `CHANGELOG-v2026.10.19-2.md`.

## [1.54.0] - 19/10/2026 — QĐ 3865/QĐ-UBND ngày 17/10/2026 thành lập CCN Xuân Ái (ref 48, bản gốc + .txt, tọa độ 18 mốc)

- Chi tiết: `CHANGELOG-v2026.10.19.md`.

## [1.53.0] - 18/10/2026 — Bản gốc NĐ 303/2026/NĐ-CP (PDF quét + OCR .txt); bảng đối chiếu 18 khoản đọc từ bản gốc

- Chi tiết: `CHANGELOG-v2026.10.18-2.md`.

## [1.51.1] - 18/10/2026 — Căn cứ chức năng Sở: QĐ 3628/QĐ-UBND ngày 02/10/2026 thay QĐ 05/2025/QĐ-UBND (chuyển từ PR 112/115)

- Thay dẫn QĐ 05/2025/QĐ-UBND → **QĐ 3628/QĐ-UBND ngày 02/10/2026** (Quy định CNNV, quyền hạn, cơ cấu tổ chức Sở Công Thương — 06 phòng, có Phòng Quản lý khoáng sản; không có khu công nghiệp) trong mẫu văn bản, reference: `references/01-khung-phap-ly.md`. Dòng nói về văn bản đã ký trước 02/10/2026 giữ nguyên dẫn cũ, ghi "lịch sử". Nguồn: `sct-laocai-org-vn` ref 04; bản gốc + `.txt`: `sct-laocai-org-vn/skills/sct-laocai-org-vn/van-ban-goc/2026.10.02-QD-3628-QD-UBND.pdf`. Máy kiểm: rule `qd-05-2025-da-thay-bang-qd-3628` trong `scripts/check_facts.py`.
- `plugin.json` 1.51.0 → 1.51.1.
## [1.52.0] - 18/10/2026 — Địa bàn ưu đãi đầu tư QĐ 2167/QĐ-UBND (thay QĐ 1894), QĐ 2752 vùng DTTS và miền núi — chuyển từ PR 127

- **references/47 (mới)**: QĐ 2167/QĐ-UBND 23/6/2026 (căn cứ NĐ 96/2026/NĐ-CP, QĐ 2752) thay QĐ 1894/QĐ-UBND 07/11/2025; danh mục 87 + 08 xã, phường nguyên văn; bảng nơi đặt từng KCN, CCN; QĐ 2752/QĐ-UBND 31/12/2025; hồ sơ vụ CV 232/CV-LCIDI-HT (phần ref 46 mục D chưa có, dẫn chéo).
- **van-ban-goc**: 5 PDF + 5 `.txt` cùng tên (QĐ 1894, QĐ 2167 + Phụ lục, QĐ 2752 + Phụ lục II). **references/16**: sửa căn cứ QĐ 2167 thành NĐ 96/2026/NĐ-CP. **SKILL.md**: mục I.17, dòng ref 47. `scripts/check_facts.py`: rule `qd-1894-dia-ban-uu-dai-thay-boi-qd-2167`.
- `plugin.json` → 1.52.0. Chi tiết: `CHANGELOG-v2026.10.18.md`.

## [1.51.0] - 17/10/2026 — Tệp trạng thái hồ sơ dùng chung; dàn ý mặc định (GATE 0b vbhc-vn)

- `scripts/trang_thai_cum.py` in đường dẫn `trang-thai/ccn-<cụm>.md` ở gốc kho và lấy bậc theo tệp đó khi tài liệu plugin đã cũ; SKILL.md mục 0 ghi quy tắc đọc tệp trạng thái; ref 26 đính chính ngày QĐ 2736/QĐ-UBND (06/8/2026).
- `plugin.json` → 1.51.0.

Chi tiết: `CHANGELOG-v2026.10.17.md`.

## [1.49.2] - 09/10/2026 — Sổ cái văn bản gốc dùng chung, bản .txt toàn văn, tim_van_ban.py, quy tắc "không được nói không có"

- `SKILL.md`: thêm khối **Tra văn bản gốc** ngay dưới tiêu đề — đọc `van-ban-goc/00-DANH-MUC-CHUNG.md`, chạy `scripts/tim_van_ban.py` trước khi kết luận văn bản chưa có; văn bản đã có thì mở bản `.txt`; cấm trả lời "chưa có trong gói", "không mở được toàn văn", "tra mạng khi cần nguyên văn"; 7 bước (a)–(g) khi Bạn gửi văn bản quy phạm; không có quyền ghi thì hướng dẫn Hộp thư `_inbox/`.
- `van-ban-goc/00-DANH-MUC-CHUNG.md` (máy sinh bởi `scripts/build_so_cai_van_ban_goc.py` ở gốc kho, giống nhau ở mọi plugin): danh mục toàn bộ văn bản gốc của 24 plugin (số hiệu, ngày, tên, plugin chủ, đường dẫn, có .txt), danh sách trùng số hiệu nhiều plugin, tệp đặt tên chưa chuẩn.
- `scripts/tim_van_ban.py` (bản chép từ gốc kho): tìm theo số hiệu/cụm từ trong danh mục, toàn văn .txt/.md mọi plugin và reference; chạy được trong gói claude.ai.
- `van-ban-goc/`: mọi tệp gốc .pdf/.doc/.docx/.xlsx có bản trích chữ `.txt` cùng tên đặt cạnh (hiện 13 tệp .txt), sinh bằng `scripts/trich_chu_van_ban_goc.py` (NFC; bản quét OCR đánh dấu `[OCR]`, số/ngày phải đối chiếu bản gốc).
- `plugin.json` → 1.49.2.

Chi tiết: `CHANGELOG-v2026.10.09.md`.

## [1.48.2] - 07/10/2026 — Liên kết sang plugin dat-dai-sct-vn

- SKILL.md bảng plugin liên kết: thêm dòng `dat-dai-sct-vn` (trình tự thu hồi đất, bồi thường, hỗ trợ, tái định cư ở cấp xã; mốc thời hạn; cách tách số liệu GPMB).
- `plugin.json` → 1.48.2.

## [1.48.1] - 06/10/2026 — Tỷ lệ lấp đầy bình quân CCN tính trên đất công nghiệp đã GPMB

- Bạn chốt sau cuộc họp UBND tỉnh 06/10/2026: mẫu số là đất công nghiệp đã giải phóng mặt bằng (có mặt bằng cho thuê); 26,96% (203,76/755,81 ha) là cách tính cũ, bị phê bình — không dùng lại. Ref 44 mục B.6, C, K; SKILL.md VII.11; check_facts `ccn-lap-day-binh-quan-tren-dat-da-gpmb`.
- `plugin.json` → 1.48.1.

## [1.48.0] - 06/10/2026 — Báo cáo tình hình triển khai các CCN đến 05/10/2026 phục vụ cuộc họp UBND tỉnh (Giấy mời 565/GM-UBND)

- **Nguồn:** Giấy mời 565/GM-UBND ngày 05/10/2026; chỉ đạo của Giám đốc Sở qua Zalo (05–06/10/2026); BC 214/BC-LCIDI 29/9/2026 (Thống Nhất 1); BC 499/BC-SNNMT 05/6/2026, BC 1107/BC-SNNMT 02/10/2026, QĐ 505/QĐ-UBND 23/3/2016, QĐ 1505/QĐ-UBND 26/7/2016 (đất Chè Văn Hưng); báo cáo CĐT, xã, phường trả lời CV 6059. Bản gốc không đưa vào kho.
- **ref 44 (mới):** khung Báo cáo CCN gửi UBND tỉnh do Giám đốc chốt — bố cục 05 phần, thứ tự 09 cụm (Thống Nhất 1 → Phú Thịnh 1, 2, 3 → Minh Quân → Y Can → Bảo Minh → Mông Sơn → Yên Hợp 2), khung cố định từng cụm, nguyên nhân "trước hết thuộc về chủ đầu tư…" + "Trách nhiệm chính thuộc…, sau đó là…", 03 nhóm nguyên nhân, câu "UBND tỉnh đã nhiều lần chỉ đạo", chỉ quy trách nhiệm khi có căn cứ, các cụm từ đã bỏ, ước hiệu quả 1.500 lao động/cụm 75 ha (không ghi cách tính), dẫn nguồn đủ lần đầu; hiện trạng 25 cụm đến 05/10/2026; đất Chè Văn Hưng 72,23 ha theo BC 499 (khác 40,97 ha của phường ở ref 42 — khác phạm vi); mốc giao việc; quy ước tin Zalo nhóm lãnh đạo Sở; hỏi đáp QHCT 1/500 không tự miễn GPXD (Điều 21 NĐ 32/2024; điểm e khoản 2 Điều 43 Luật Xây dựng 135/2025).
- **SKILL.md:** mục I.2 thêm dạng Báo cáo họp UBND tỉnh; bảng reference thêm ref 44, ref 43 bỏ nhãn "MỚI NHẤT" về hiện trạng; mục VII thêm nguyên tắc 10 (nguyên nhân, trách nhiệm).
- `vi-du-thuc-te/`: `2026.10.05. Báo cáo tình hình triển khai các cụm công nghiệp trên địa bàn tỉnh đến ngày 05.10.2026.docx` (bản cuối, GĐ ký).
- check_facts: `ccn-thu-tu-phu-thinh-1-2-3` (FAIL — không viết "Phú Thịnh 3, 2, 1"), `ccn-lao-dong-uoc-80-8-ld-ha` (FAIL — không dùng lại 80 hay 8 lao động/ha), `che-van-hung-40-97-ha-khac-pham-vi` (WARN).
- Mốc 08 cụm NSNN đổi: xã gửi đủ hồ sơ trước 10/10, Sở trình UBND tỉnh trước 15/10/2026 (thay mốc 31/12/2026 của VB 8854 ở ref 41, 42 — lịch sử).
- `plugin.json` → 1.48.0.

## [1.47.0] - 04/10/2026 — Danh mục thu hút đầu tư các CCN, các KCN và tin báo cáo Lãnh đạo, số chốt hết 01/10/2026

- **Nguồn:** 02 file Excel của Phòng (CCN cập nhật 02/10/2026; KCN đến 21/8/2026) và các mốc Bạn chốt 04/10/2026.
- **ref 43 (mới):** phân nhóm 52 CCN và số cộng từng nhóm; Bản Phiệt 1 lên nhóm đã nộp hồ sơ (TTr 351/TTr-UBND ngày 25/9/2026), Bảo Hưng 2 vào nhóm hồ sơ tại xã, phường; 22 cụm kêu gọi (bỏ CCN Thống Nhất 35 ha); KCN Cam Đường chưa khởi công, quy hoạch phân khu KCN Đông An chưa phê duyệt; bảng 10 lỗi đã bắt trong file nguồn; 05 điểm vênh còn mở; mẫu tin báo cáo Lãnh đạo.
- **Rà thông tin cũ:** ref 34 (CCN Minh Quân khởi công dự kiến 11/2026), ref 36 (mốc khởi công KCN Cam Đường 9/2026 là kế hoạch cũ), ref 41, 42 trỏ sang ref 43; SKILL.md bỏ nhãn "MỚI NHẤT" của ref 42 về phân nhóm.
- **ref 31 mục 13:** chưa rõ thì bỏ khỏi bản trình; Mông Sơn 496,651 tỷ; tên 02 file cùng kiểu.
- `vi-du-thuc-te/`: 02 file `2026.10.01. Danh mục thu hút đầu tư các CCN / các KCN …`.
- check_facts: `kcn-cam-duong-chua-khoi-cong`, `ccn-mong-son-tmdt-496-651` (FAIL).
- `plugin.json` → 1.47.0.

## [1.46.0] - 01/10/2026 — Danh mục 38 nhóm ngành, nghề thu hút đầu tư KCN Phú Xuân, Phú Xuân 1 (VB 9813/UBND-XD); chi tiết QĐ 3480 tuyến 4E

- **Nguồn:** bản PDF ký số Văn bản 9813/UBND-XD ngày 27/9/2026 của UBND tỉnh (PCT Phan Trung Bá; chữ ký hợp lệ, số/ngày đọc bằng `extract_metadata.py`) và bản gốc QĐ 3480/QĐ-UBND ngày 27/9/2026, người dùng gửi 01/10/2026.
- **ref 15 mục IV-ter (mới):** căn cứ xét (0909/CV-CNLL ngày 09/9/2026; 297/BC-BQL ngày 17/9/2026), 03 điểm chỉ đạo, **bảng đủ 38 nhóm ngành** (mã ngành QĐ 36/2025/QĐ-TTg; STT Phụ lục II NĐ 48/2026/NĐ-CP), 4 lưu ý khi Sở góp ý dự án thứ cấp (ba nhóm có loại trừ; 11 nhóm có nguy cơ ô nhiễm; văn bản không thay QĐ chấp thuận CTĐT; chép nguyên mã ngành hệ mới). Tiêu đề ref 15 cập nhật đến 27/9/2026.
- **ref 23:** chi tiết QĐ 3480 — mặt cắt Bnền 31 m, kết cấu mặt đường, nút giao, cơ cấu TMĐT 130 tỷ (bồi thường 33,743 tỷ; xây dựng 83,291 tỷ…), tư vấn, nguồn vốn.
- SKILL.md dòng ref 15; `plugin.json` → 1.46.0.
- Trang congnghieplaocai.vn: Trangsct/ccn-laocai#105 (38 ngành Phú Xuân), #106 (QĐ 3480 Thống Nhất 1).

## [1.45.1] - 01/10/2026 — Bạn chốt 12 điểm vênh của ref 42: lấy số liệu theo báo cáo của xã, phường, chủ đầu tư (mới hơn)

- **ref 42 mục C:** cột cuối thành "Cách viết đã chốt" — Yên Thế lấp đầy 59,5% (23,78/39,97 ha), 05 DN, lựa chọn nhà đầu tư hạ tầng vốn ngoài NSNN; Hưng Khánh 32,75% (6,55/20 ha); Bắc Văn Yên viên nén 10,76 ha (CN.06), điện sinh khối Yên Bái 1 (EREX Sakura Biomass) 06 ha (CN.07, CN.08); Y Can khởi công dự kiến 11/2026; Chè Văn Hưng theo QĐ 1505/QĐ-UBND ngày 26/7/2016 (phường). Thêm mục "Hệ quả của mục C": lấp đầy bình quân 23 cụm tính lại **30,49%** (203,76/668,31 ha).
- **ref 31 mục 12 (mới):** nguyên tắc lấy số của xã, chủ đầu tư khi mới hơn; 29,02% thành lịch sử.
- **ref 41:** lấp đầy Yên Thế 40,24, Hưng Khánh 29, bình quân 29,02%, mốc Y Can 10/2026 ghi là lịch sử, trỏ sang ref 42.
- **check_facts.py:** thêm `ccn-yen-the-lap-day-59-5`, `ccn-hung-khanh-lap-day-32-75` (FAIL); `ccn-y-can-khoi-cong-11-2026` nâng WARN → FAIL.
- Trang congnghieplaocai.vn đã cập nhật theo các số đã chốt (Trangsct/ccn-laocai#104).
- `plugin.json` → 1.45.1.

## [1.45.0] - 01/10/2026 — Kỳ cập nhật 01/10/2026: báo cáo của UBND cấp xã và chủ đầu tư hạ tầng theo CV 6059/SCT-CN ngày 28/9/2026

- **Nguồn:** 09 tệp người dùng gửi 01/10/2026 — BC 604/BC-TCT (28/9, Bắc Duyên Hải, kèm Phụ biểu 01), 585/BC-UBND (29/9, phường Văn Phú), 590/BC-UBND (29/9, xã Lục Yên, bản scan), 364/BC-UBND (30/9, xã Đông Cuông), 388/BC-UBND (29/9, xã Hưng Khánh), 30/BC-THDA (29/9, Công ty 888, bản scan), 37/2026/TB-BC (29/9, Công ty Tây Bắc, bản scan). Số/ngày bản ký số đọc bằng `extract_metadata.py`; bản scan soi ảnh từng trang. Bản gốc và Phụ biểu (số điện thoại, nợ từng cơ sở) không chép vào kho.
- **`references/42-ky-cap-nhat-01-10-2026-bao-cao-xa-cv-6059.md` (mới):** bảng văn bản đầu vào; số liệu GPMB phần thuộc phường Văn Phú của các CCN Phú Thịnh 1 (23,3%), Phú Thịnh 2 (74,9%), Phú Thịnh 3 (~59%); báo cáo Công ty 888 (chi trả 54,49 ha/60,496 tỷ đến 22/9; đơn xin thuê đất GĐ1 37,38 ha, chưa có QĐ cho thuê, hạn 15/11/2026; 2,3 ha đất dôi dư; điều chỉnh cục bộ QHCT 1/500); đất Chè Văn Hưng 40,97 ha, Ban QLDA khu vực Yên Bình giải thể 15/5/2026; Y Can (6,8 ha, 14,3 tỷ; giao đất 10/2026; khởi công dự kiến 11/2026); Yên Thế (05 DN 23,78 ha, 10 DN chờ 27,18 ha, thiếu XLNT và bãi thải bột đá, xã lựa chọn nhà đầu tư hạ tầng vốn ngoài NSNN 204,242 tỷ); Hưng Khánh (02 DN thuê 3,81 ha, HTX Hưng Thành, BHT VINA; TTr 68, 76, 565/TTr-UBND); Bắc Văn Yên (đường vào 320 m 36,5 tỷ; lô CN.06–CN.09), Đông An (lô CN.01–CN.07, CN.05 còn trống; điều chỉnh QHCT), An Bình (tích hợp QH chung xã); Bắc Duyên Hải (105 cơ sở; 83/105 đã kiểm tra; 06 nhóm vướng mắc; kiến nghị theo cơ quan). **Mục C: 12 điểm vênh chờ người dùng chốt**; mục D: kiến nghị theo cơ quan; mục E: văn bản liên quan trong bản tin Data360X 30/9/2026.
- **ref 41:** thêm dòng trỏ sang ref 42; làm rõ "thuê đất 37 ha" của Phú Thịnh 2 là đơn xin thuê; ghi mốc khởi công Y Can theo báo cáo CĐT bên cạnh mốc 10/2026.
- **SKILL.md:** description nêu ref 42 là mới nhất về hiện trạng; thêm dòng ref 42, đổi nhãn ref 41.
- **check_facts.py:** thêm rule `ccn-phu-thinh-2-chua-co-qd-thue-dat` (FAIL) và `ccn-y-can-khoi-cong-11-2026` (WARN).
- `plugin.json` → 1.45.0.

## [1.44.0] - 28/9/2026 — Kỳ cập nhật 28/9/2026: Mông Sơn, Yên Hợp 2 đã có Quyết định thành lập; tuyến Quốc lộ 4E phê duyệt dự án; bản gốc QĐ 2071; bộ tài liệu họp Chủ tịch UBND tỉnh về CCN

- **Nguồn:** Báo cáo 5945/BC-SCT ngày 23/9/2026 (bản ban hành); bản gốc QĐ 2071/QĐ-UBND ngày 15/6/2026 và QĐ 3480/QĐ-UBND ngày 27/9/2026 (đọc bằng `extract_metadata.py`); bản scan Thông báo khởi công 43/TBKC-LCI ngày 25/4/2026; Excel Phòng 28/9/2026; sổ văn bản đi Data360X 09–28/9/2026; hồ sơ họp 19/6/2026 của VP UBND tỉnh; các mốc Bạn chốt 17–25/9/2026.
- **`references/41-ky-cap-nhat-28-9-2026-hop-chu-tich-ccn.md` (mới):** bảng văn bản mới (QĐ 3426, 3427 thành lập Mông Sơn, Yên Hợp 2; CV 6020, 6021 triển khai; TTr 5957 lập Hội đồng Tân Hợp; TTr 5723 trình thành lập Xuân Ái; GP 5913 nổ mìn đường trục chính Phú Thịnh; CV 5828, 5831, 6065 khu TĐC phục vụ CCN; QĐ 2071 — TMĐT IC18 260 tỷ, địa điểm phường Cam Đường; QĐ 3480 — tuyến 4E 1,2 km, 130 tỷ, 2026–2028; TB khởi công 43/TBKC-LCI — Thống Nhất 1 khởi công 07/5, 11 tháng); trạng thái 25 CCN theo bậc ref 39 (09 DN làm CĐT; Xuân Ái bậc 9; Tân Hợp bậc 5; Phú Thịnh 6 lập lại theo CCN công nghệ cao; Cam Đường 1 đủ 40 ha phân kỳ, kho hóa chất Long Biên là dự án riêng ngoài cụm; 08 CCN vốn NSNN do UBND xã làm CĐT); số liệu lấp đầy 29,02%, 234 dự án, lấp đầy từng cụm; 08 quy ước viết bộ tài liệu họp Chủ tịch; việc theo dõi kỳ sau.
- **Rà soát, loại thông tin cũ:** ref 22 (tuyến 4E đã phê duyệt dự án; QĐ 2071 có bản gốc); ref 23 (bảng văn bản thêm QĐ 2071 người ký, QĐ 3480, TB khởi công 43; mục D.2 viết theo bản gốc; **gỡ cờ đỏ địa danh** — phường Cam Đường là địa điểm tuyến đường IC18 theo QĐ 2071, CCN vẫn ở xã Gia Phú theo QĐ 3480); ref 12 (Mông Sơn, Yên Hợp 2 ghi ĐÃ THÀNH LẬP); ref 30 (đầu file ghi rõ phần đã bị thay thế; dòng Zalo Mông Sơn đánh dấu lịch sử); ref 31 thêm mục 9 (Mông Sơn, Yên Hợp 2 bậc 10), 10 (hai tuyến đường đã phê duyệt dự án; cấm viết "4E chưa được phê duyệt chủ trương"), 11 (cách đếm 10/08 cụm chưa có QĐ thành lập; lấp đầy 29,02%); ref 39 bậc 10, 11 có mẫu văn bản thật.
- **SKILL.md:** description viết lại (dưới 1024 ký tự) nêu ref 41 là mới nhất; dòng ref 26, 30, 37 đổi nhãn "MỚI NHẤT" thành lịch sử; thêm dòng ref 41.
- **check_facts.py:** thêm rule `duong-4e-da-phe-duyet-du-an` và `ccn-mong-son-yen-hop-2-da-thanh-lap`.
- **`vi-du-thuc-te/`:** thêm 04 file `2026.09.28.*` (Bài phát biểu khai mạc, Chương trình, Kết luận của Chủ tịch UBND tỉnh; Báo cáo của Sở kèm 02 phụ lục) + dòng README.
- `plugin.json` → 1.44.0.

## [1.43.1] - 24/9/2026 — NĐ 347/2026 (nghiệm thu PCCC)
- ref 01 dòng PCCC: NĐ 105, 106 sửa bởi NĐ 347/2026; chủ đầu tư tự nghiệm thu PCCC, không còn văn bản chấp thuận của Công an.

## [1.43.0] - 22/9/2026 — Báo cáo NQ 34-NQ/TU tháng 9/2026: số chốt GPMB và các điểm vênh giữa báo cáo các Ban

- **Nguồn:** rà soát dự thảo Báo cáo tháng 9/2026 thực hiện NQ 34 của Sở cùng Bạn ngày 22/9/2026; 06 báo cáo đầu vào đọc số/ngày từ trường ký số.
- **`references/40-bao-cao-nq34-thang-9-2026.md` (mới):** bảng nguồn; số chốt (03 KCN Phía Nam, Minh Quân, Âu Lâu **626,24 ha** thay 627,89 của bảng tháng 7; GPMB 2026 35,86 ha; Trấn Yên 140 ha và Cam Đường 90 ha lấy theo báo cáo chủ đầu tư — khác BQL; tổng GPMB 597,74 ha, mặt bằng sạch 361,47 ha = 72,29%); 8 điểm vênh và cách viết (Y Can/Đông An "trước 30/9/2026"; Âu Lâu, Minh Quân đã phê duyệt QHPK; KCN Thống Nhất đã có QHPK 1/2000 QĐ 1828/QĐ-UBND 31/12/2021; Châu Quế TTr 196/TTr-UBND; STC nhầm QĐ Võ Lao 1463 → 2463).
- **check_facts.py:** thêm rule `kcn-3-khu-626-24-ha`.
- `SKILL.md`: thêm dòng ref 40 vào bảng reference. `plugin.json` → 1.43.0.

## [1.42.0] - 22/9/2026 — QĐ 264/QĐ-BQLCKCN ngày 11/9/2026 phê duyệt QHPK KCN Minh Quân (160 ha); chốt được số/ngày của cả cặp 263 - 264

- **Nguồn:** bản PDF ký số *Quyết định phê duyệt Quy hoạch phân khu Khu công nghiệp Minh Quân, tỉnh Lào Cai* Bạn cung cấp 22/9/2026 — CÙNG văn bản của đợt 18/9 (ký số Trưởng ban 17/9/2026 22:19, ký số cơ quan 18/9/2026 08:00) nhưng lần này đọc được ô số/ngày trong trường ký số: **số 264, ngày 11/9/2026**. Bỏ ghi chú "số chưa xác định" của bản 1.40.0.
- ✅ **Gỡ nghi vấn vênh ngày của QĐ 263 (Âu Lâu):** hai quyết định số liền nhau 263 và 264 **cùng ghi ngày 11/9/2026** — đúng ngày cặp tờ trình 118 và 119/TTr-BQLCKCN — dù ký số lệch nhau (Minh Quân 17–18/9, Âu Lâu 20–21/9). Kết luận: BQLCKCN cấp số và ngày theo ngày trình hồ sơ, ký số sau vài ngày. Viện dẫn theo số/ngày trên văn bản; dùng mốc ký số khi cần ngày phát hành thực tế.
- **`references/34-kcn-minh-quan-qhpk-tham-dinh.md` — viết lại mục H.1** theo bản ban hành: phạm vi (chỉ phường Âu Lâu, Tây giáp QL32C), 160 ha, 8.675 lao động; **bảng cơ cấu sử dụng đất 06 loại** (SXCN và kho bãi 106,81 ha = 66,76%; cây xanh 26,29 + mặt nước 0,92; HTKT 5,18; giao thông 16,42 gồm bãi đỗ xe 1,81); mật độ xây dựng; **chỉ giới xây dựng 6 m — không có ngoại lệ 5 m như Âu Lâu**; bảng hạ tầng kỹ thuật (**06 mặt cắt đường, 1A-1A lộ giới 55 m**; san nền +36,50 đến +55,00 m; cấp nước 7.900 m³/ngđ nguồn dọc QL32C, ống D110–D400; **XLNT 4.000 m³/ngđ, giai đoạn 1 ~500**; cống nước thải D300–D500; **thoát nước hạ lưu đập Đá Mài bằng cống hộp B3000 → mương hở 3×7 m ra sông Hồng**; **TBA 110 kV Minh Quân, 29,2 MVA**; 1.743 thuê bao); căn cứ nền riêng (QĐ 2077, QĐ 02/QĐ-UBND 04/01/2021, **QĐ 51/QĐ-UBND 07/01/2022 của Chủ tịch UBND huyện Trấn Yên**, QĐ 109/QĐ-BQLCKCN 27/6/2025); Điều 2 — Điều 3 và nơi nhận.
- ⚠️ **ĐÍNH CHÍNH bản 1.40.0:** QĐ phê duyệt **không** ghi tách "hiện có 107,89 ha + mở rộng 52,11 ha" — toàn văn chỉ có 160 ha; 107,887 ha là quy mô theo QĐ 02/QĐ-UBND 04/01/2021 (nguồn khác).
- **Ngành nghề Minh Quân khác hẳn Âu Lâu** — nhóm nặng (vật liệu xây dựng, chế biến khoáng sản, chế biến nông lâm sản, hóa chất và hàng tiêu dùng, kim loại, plastic; "thuộc hệ thống các khu công nghiệp Quốc gia") so với nhóm sạch của Âu Lâu. Ghi vào reference để không áp nhầm danh mục khi thẩm định mục tiêu dự án thứ cấp.
- **`references/33-...md`, `references/12-...md`, `SKILL.md`**: thay cảnh báo vênh ngày bằng kết luận đã đối chứng; ghi đủ số/ngày của cả hai quyết định.
- ⚠️ Bản gốc PDF **không chép sang kho này** (kho công khai) theo quy tắc CLAUDE.md.
- `plugin.json` → 1.42.0.

## [1.41.0] - 22/9/2026 — QĐ 263/QĐ-BQLCKCN phê duyệt Quy hoạch phân khu KCN Âu Lâu (118,35 ha)

- **Nguồn:** bản PDF ký số Bạn cung cấp 22/9/2026 — *Quyết định phê duyệt Quy hoạch phân khu Khu công nghiệp Âu Lâu, tỉnh Lào Cai*, Trưởng Ban Quản lý các khu công nghiệp Đỗ Việt Bách ký. **Số 263 và ngày 11 nằm trong trường ký số của văn thư, lớp text của bản in để trống** — đọc bằng cách render có bật form field (`may_draw_forms`) sau khi `extract_metadata.py` không chạy được do máy thiếu poppler. Đúng vết cảnh báo GATE PDF ký số của CLAUDE.md: nếu chỉ đọc lớp text sẽ kết luận sai là "dự thảo chưa điền số".
- ⚠️ **Cảnh báo vênh ngày:** ô ngày điền **11/9/2026** trong khi ký số Trưởng ban **20/9/2026 22:31** và ký số cơ quan **21/9/2026 08:46**. Văn bản không thể ban hành trước ngày người có thẩm quyền ký ⇒ phải đối chiếu sổ văn bản đến trên Data360X trước khi viện dẫn ngày; số 263 khớp mạch số của BQLCKCN (QĐ 257 ngày 10/9/2026).
- **`references/33-kcn-au-lau-du-an-mundus-stones.md` — thêm mục I** (7 phần): phạm vi và ranh giới tứ cận; **quy mô đồ án chốt 118,35 ha** (phân biệt với 120 ha hiện hữu theo QHCT 2008 và 155 ha theo QĐ 525 — ba số không thay thế nhau); bảng cơ cấu sử dụng đất 06 loại (đất SXCN, kho bãi 83,69 ha = 70,72%; cây xanh, mặt nước 14,00 ha; giao thông 14,34 ha; dịch vụ 2,39 ha; an ninh 2,51 ha; HTKT 1,43 ha); mật độ xây dựng và tầng cao từng loại đất; **chỉ giới xây dựng 6 m, riêng dọc đường trục I KCN Âu Lâu là 5 m** (ngoại lệ đặc thù, dùng khi trả lời doanh nghiệp); bảng hạ tầng kỹ thuật (mặt cắt đường 19,0/27,0/19,5 m; san nền +37,30 đến +57,30 m; cấp nước 3.600 m³/ngđ, ống D110–D350, trụ cứu hỏa 120–150 m; **XLNT tập trung 2.000 m³/ngđ, giai đoạn 1 khoảng 500 m³/ngđ**; điện đấu nối tuyến 35 kV, trung thế 22 kV mạch vòng vận hành hở, **32,2 MVA**; viễn thông 1.382 thuê bao); danh mục ngành nghề thu hút; **bộ 03 văn bản khâu phê duyệt** (SXD 5946/SXD-QHKT 10/9 — ý kiến thống nhất, TTr 118/TTr-BQLCKCN 11/9, BC thẩm định 273/BC-BQLCKCN 07/9) đặt cạnh bộ của Minh Quân (5947, 119, 272); Điều 2 — Điều 3 và việc của SCT.
- **Cơ cấu sử dụng đất được duyệt KHÔNG có hạng mục đất nhà ở công nhân** dù Hội đồng thẩm định (TB 78/TB-HĐTĐ) yêu cầu kiểm tra phần điều chỉnh cục bộ QĐ 594/QĐ-UBND 08/4/2019 — phù hợp NĐ 35/2022 (quỹ đất nhà ở chỉ bắt buộc với KCN từ 200 ha trở lên).
- **Bẫy lặp:** "QCVN 40:2021/BTNMT (Cột A)" xuất hiện lần thứ hai (sau QĐ phê duyệt Minh Quân) ⇒ lỗi hệ thống của hồ sơ tư vấn, nâng thành ý kiến bắt buộc khi SCT góp ý Y Can, Đông An, Việt Hồng 1, Việt Hồng 2; "Luật Xây dựng số 135/2026/QH15" sai lần thứ ba (đúng: 135/2025/QH15).
- **Căn cứ thẩm quyền mới ghi nhận:** QĐ 2031/QĐ-UBND ngày 10/6/2026 của UBND tỉnh phân công trách nhiệm giữa cơ quan quản lý khu chức năng và UBND cấp xã về phê duyệt, thẩm định quy hoạch trong khu chức năng — chưa có trong bộ căn cứ của TB 76/77/78.
- **`references/34-kcn-minh-quan-qhpk-tham-dinh.md`**: quy trình QHPK KCN nâng từ 10 lên **12 bước** (tách bước 11 xin ý kiến thống nhất của Sở Xây dựng và bước 12 trình - phê duyệt); thêm mục H.4 và cập nhật trạng thái bảng tra nhanh 03 đồ án ngày 04/9/2026.
- **`references/12-danh-muc-kcn-ccn-lao-cai.md`**: dòng Âu Lâu và Minh Quân ghi trạng thái QHPK đã phê duyệt.
- **`SKILL.md`**: cập nhật mục 12 và bảng reference (ref 33, ref 34).
- ⚠️ Bản gốc PDF **không chép sang kho này** (kho công khai) theo quy tắc CLAUDE.md.
- `plugin.json` → 1.41.0.

## [1.40.0] - 21/9/2026 — QHPK KCN đợt 18/9/2026: Minh Quân đã phê duyệt; Y Can và Đông An xin ý kiến sở ngành (hạn 23/9/2026)

- **Nguồn:** 04 bản PDF ký số Bạn cung cấp ngày 21/9/2026 — Quyết định phê duyệt QHPK KCN Minh Quân; VB 5947/SXD-QHKT ngày 10/9/2026 của Sở Xây dựng (ý kiến THỐNG NHẤT); 02 công văn `/BQLCKCN-NV` xin ý kiến đồ án QHPK KCN Y Can và KCN Đông An. **Cả 04 bản để trống ô số và ngày trên bản in (trống cả lớp text lẫn ảnh render)** — mốc lấy từ trường ký số: Trưởng ban Đỗ Việt Bách ký 17/9/2026, ký số cơ quan 18/9/2026. Số hiệu phải tra sổ văn bản đến, KHÔNG suy số.
- **`references/34-kcn-minh-quan-qhpk-tham-dinh.md` — thêm mục H** (3 phần):
  - H.1 QĐ phê duyệt QHPK KCN Minh Quân ban hành 18/9/2026, khép bước 10 của quy trình. **Phát hiện BƯỚC 11 của quy trình QHPK KCN: trước khi phê duyệt phải có ý kiến THỐNG NHẤT bằng văn bản của Sở Xây dựng** theo khoản 4 Điều 41 Luật Quy hoạch đô thị và nông thôn 47/2024 (sửa tại điểm b khoản 29 Điều 1 Luật 144/2025) — khác với bước 4 xin ý kiến tham gia; hai văn bản khác nhau của Sở Xây dựng (5352/SXD-QHKT 18/8 và 5947/SXD-QHKT 10/9). Thêm TTr 119/TTr-BQLCKCN 11/9 và BC 272/BC-BQLCKCN 07/9. Chép trọn số liệu Điều 1 (cơ cấu SDĐ 06 loại, lao động 8.675, cấp nước 7.900 m³/ngđ, XLNT 4.000 m³/ngđ, TBA 110 kV Minh Quân 29,2 MVA, 1.743 thuê bao, cao độ san nền).
  - **⚠️ BẪY QUY CHUẨN MỚI: bản gốc ghi "QCVN 40:2021/BTNMT" — KHÔNG CÓ quy chuẩn mang ký hiệu này.** Quy chuẩn nước thải công nghiệp đang hiệu lực là **QCVN 40:2025/BTNMT** (TT 06/2025/TT-BTNMT ngày 28/02/2025, hiệu lực 01/9/2025, thay QCVN 40:2011/BTNMT). Đã thành một ý bắt buộc trong khung ý kiến của SCT.
  - H.2 bảng so sánh 02 đồ án Y Can (349,76 ha — **lệch 0,24 ha** so với 350 ha tại QĐ 525) và Đông An (350 ha, khớp); nơi nhận; hạn 23/9/2026 kèm điều khoản *quá hạn không trả lời được hiểu là đồng ý*. Hai chỗ trong mô tả ranh giới phải rà: Y Can ghi phía Nam giáp **CCN Âu Lâu** (CCN này ở phường Âu Lâu, còn đồ án ở xã Lương Thịnh + Quy Mông) trong khi cùng xã Quy Mông có **CCN Y Can 75 ha trùng tên**; Đông An ghi **"đường sắt cao tốc Côn Minh - Hải Phòng"** (tên đúng: tuyến đường sắt Lào Cai - Hà Nội - Hải Phòng) và không nhắc **CCN Đông An** (trùng tên, 34 → 50 ha) lẫn **CCN Bắc Văn Yên** (55 ha) cùng xã Đông Cuông.
  - H.3 **khung 10 ý kiến của SCT đối với một đồ án QHPK KCN**, dùng lại cho Việt Hồng 1 và Việt Hồng 2. Điểm riêng có của SCT: ranh giới với CCN cùng địa bàn. Điểm hay bỏ sót: **quỹ đất nhà ở, dịch vụ, tiện ích cho người lao động bắt buộc với KCN từ 200 ha trở lên** (NĐ 35/2022) — Minh Quân 160 ha và Âu Lâu 120 ha không thuộc diện, Y Can/Đông An/Việt Hồng 1 thì có.
- **`SKILL.md`**: cập nhật mô tả ref 34 trong bảng reference.
- Dự thảo 02 công văn của SCT (kèm bảng giải trình từng ý) lưu ở kho riêng tư `vlncn-laocai`: `du-thao/2026.09.21-QHPK-KCN-Y-Can/`, `du-thao/2026.09.21-QHPK-KCN-Dong-An/`.
- ⚠️ Bản gốc PDF **không chép sang kho này** (kho công khai) theo quy tắc CLAUDE.md.
- `plugin.json` → 1.40.0.

## [1.39.0] - 21/9/2026 — Đường kết nối nút giao IC18 – CCN Thống Nhất 1: phê duyệt dự án QĐ 3382/QĐ-UBND ngày 18/9/2026 (TMĐT 260 tỷ)

- **Nguồn:** bản gốc PDF ký số **Quyết định 3382/QĐ-UBND ngày 18/9/2026** của UBND tỉnh Lào Cai phê duyệt dự án *Đường kết nối từ nút giao IC18 đến Cụm công nghiệp Thống Nhất 1* (KT. Chủ tịch — Phó Chủ tịch Phan Trung Bá). Số và ngày **không có ở lớp text**, phải soi trường ký số của văn thư (ký số 18/9/2026 11:56) — đúng cảnh báo GATE PDF ký số của CLAUDE.md.
- **`references/23-ccn-thong-nhat-1-ho-so-goc.md` — viết lại mục D** thành chuỗi 03 quyết định:
  - D.1 chủ trương đầu tư **1955/QĐ-UBND ngày 19/6/2025** (giữ nguyên, đánh dấu TMĐT 210.000 triệu đã bị thay).
  - D.2 **điều chỉnh chủ trương đầu tư 2071/QĐ-UBND ngày 15/6/2026 — VĂN BẢN MỚI, CHƯA CÓ BẢN GỐC** (chỉ biết qua căn cứ của QĐ 3382); ghi rõ không suy đoán nội dung điều chỉnh.
  - D.3 **phê duyệt dự án 3382/QĐ-UBND ngày 18/9/2026**: nhóm B, công trình giao thông **cấp II**, mã định danh **1526416844900**, địa điểm **phường Cam Đường**, CĐT Ban QLDA ĐTXD công trình giao thông tỉnh, 02 bước thiết kế, 2026–2028, NSTW + NS tỉnh; **TMĐT 260.000.000.000 đồng** với đủ 06 khoản (GPMB 72.012.450.608; xây dựng 162.085.719.350; QLDA 3.146.405.900; tư vấn 7.396.694.355; khác 3.702.354.569; dự phòng 11.656.375.218 — cộng đúng tuyệt đối); quy mô kỹ thuật (2,6 km, 04 làn, Bnền 19,5 m, Bmặt 15,0 m, Vtk 60 km/h, cấp cao A1 Eyc ≥ 155 MPa, P = 4%, nút giao **vòng xuyến**, **03 hầm chui dân sinh** 4,0 x 3,5 m tại Km0+072,69 / Km0+905,07 / Km1+920, hoàn trả 03 đường dân sinh ~1.000 m); nhà thầu tư vấn CTCP Tư vấn xây dựng giao thông Lào Cai (MSDN 5300212646) và khảo sát Viện Kiến trúc quy hoạch xây dựng tỉnh Lào Cai (MSDN 5300215534); căn cứ thẩm định VB 5392/SXD-PTĐT 19/8/2026, VB 5887/SXD-PTĐT 08/9/2026, TTr 418/TTr-SXD 09/9/2026.
  - **Nhiệm vụ của Sở Công Thương** tại Điều 2 khoản 4: cùng Sở Nông nghiệp và Môi trường hướng dẫn chủ đầu tư thủ tục khi phát hiện **quặng apatit** và khoáng sản có giá trị cao hơn VLXD thông thường (liên kết `qlks-sct-vn`).
  - **CỜ ĐỎ ĐỊA DANH:** QĐ 3382 ghi tuyến và ranh giới CCN thuộc **phường Cam Đường**, trong khi ref 12, 13 và báo cáo của Sở ghi CCN Thống Nhất 1 ở **xã Gia Phú** — chưa đối chiếu được, đề nghị Phòng QLCN xác minh; trước mắt viện dẫn theo bản gốc, không tự sửa.
  - Bảng đầu reference thêm 02 dòng (QĐ 2071, QĐ 3382); mục E thêm 03 dòng số chuẩn của tuyến IC18; mục F thêm cảnh báo 6 (**không dùng lại số 210.000 triệu một mình**) và cảnh báo 7 (mốc "hoàn thành trước 6/2027" là định hướng chỉ đạo, quyết định ghi 2026–2028).
- **`references/22-dtc-trung-han-2026-2030-kcn-ccn.md`**: giữ nguyên số **kế hoạch** 210.000 triệu theo QĐ 2390, thêm khối cập nhật 18/9/2026 và ghi chú ở bảng tổng hợp vốn ngành — **phân bổ trung hạn 02 tuyến vẫn 340.000 triệu**, **tổng TMĐT đã phê duyệt/chủ trương của 02 tuyến nay là 390.000 triệu**, chênh **50.000 triệu** phải nêu khi báo cáo nhu cầu vốn.
- **`SKILL.md`**: cập nhật mô tả ref 23 trong bảng reference.
- ⚠️ **Bản gốc PDF chưa đính kèm vào `van-ban-goc/`** (thao tác sao chép tệp bị chặn trong phiên) — cần bổ sung `QD-3382-2026-phe-duyet-du-an-duong-IC18-CCN-Thong-Nhat-1.pdf` ở đợt sau.
- `plugin.json` → 1.39.0.

## [1.38.0] - 17/9/2026 — Thông báo của UBND cấp xã ở bước lựa chọn chủ đầu tư: không có mẫu bắt buộc + checklist 12 nội dung + 08 lỗi thật

- **Nguồn:** vụ thật 17/9/2026 — Sở hướng dẫn 08 CCN hình thành trước đây có hạ tầng kỹ thuật đầu tư bằng nguồn vốn NSNN (Âu Lâu, Báo Đáp, Hưng Khánh, Thịnh Hưng, Sơn Thịnh, Yên Thế, Bắc Văn Yên, Đông An — 433,73 ha) và rà soát bản Thông báo của UBND xã Đông Cuông.
- **`mau-van-ban/08-thong-bao-tiep-nhan-ho-so-ubnd-xa.md` (MỚI)**:
  - Mục A: **KHÔNG có mẫu bắt buộc** — Điều 10 NĐ 32/2024 (sửa đổi tại NĐ 303/2026) chỉ yêu cầu thông báo rộng rãi trong 02 ngày làm việc, nhận hồ sơ 05 ngày làm việc; TT 14/2024 Phụ lục II chỉ có 04 mẫu (01 văn bản đề nghị làm CĐT, 02 QĐ thành lập, 03 Quy chế cấp tỉnh, 04 Quy chế dịch vụ công cộng); QĐ 16/2026/QĐ-UBND không ban hành mẫu. Ràng buộc chỉ gồm thể thức NĐ 30/2020 + nội dung bảo đảm công khai, minh bạch.
  - Mục B: 03 văn bản của xã trong bước lựa chọn CĐT kèm mốc thời gian; CCN cũ có hạ tầng NSNN thì tên Thông báo bắt buộc có chữ **"hoàn thiện"**; mẫu thật bước 2 là TB 831 của UBND phường Cam Đường (dẫn chiếu TB bước 1 số 711/TB-UBND ngày 22/7/2026).
  - Mục C: checklist **12 nội dung bắt buộc** (ranh giới, hiện trạng hạ tầng từ NSNN, hạng mục còn phải hoàn thiện, phương thức nộp, câu xử lý khi hết hạn không có đơn vị nộp, đầu mối đăng tải trong Nơi nhận, lưu chứng cứ đăng tải).
  - Mục D: **08 lỗi thật** — viện dẫn Điều 11 NĐ 139/2025 (các Điều 6, 11, 12 hết hiệu lực từ 15/9/2026 theo khoản 2 Điều 3 NĐ 303/2026); nhầm 15 ngày của Điều 10 bản gốc với 05 ngày làm việc của bản sửa đổi; yêu cầu 03 bộ thay vì 01 bộ; quên điểm c khoản 1 Điều 9 đã bị bãi bỏ; trùng số đề mục, thiếu điểm b; mâu thuẫn nguồn vốn NSNN với vốn chủ đầu tư; khái toán lệch tổng mức đầu tư; thiếu 5 nội dung bắt buộc.
  - Mục E: **UBND cấp xã phê duyệt điều chỉnh quy hoạch chi tiết CCN là ĐÚNG thẩm quyền** (điểm c khoản 2 Điều 8 Quy chế kèm QĐ 16/2026/QĐ-UBND) — khỏi tra lại; thuật ngữ sau 15/9/2026 ("phương hướng phát triển", "quy hoạch chi tiết").
- `SKILL.md`: thêm mục I.16 và hàng bộ mẫu 08 trong bảng biểu mẫu; `mau-van-ban/00-MUC-LUC.md` cập nhật.
- Liên kết: định dạng ẩn của file .docx do xã gửi xử lý bằng `vbhc-vn/scripts/normalize_body.py` (Nhóm N).
- `plugin.json` → 1.38.0.

## [1.37.0] - 17/9/2026 — GATE TRẠNG THÁI HỒ SƠ: bậc thủ tục của từng cụm, bảng cấm ngược, script trang_thai_cum.py

- **Vụ thật 17/9/2026 (CCN Châu Quế):** soạn công văn đề nghị Công an tỉnh cử cán bộ "để có cơ sở tham mưu UBND tỉnh thành lập Hội đồng và Tổ giúp việc" cho CCN Châu Quế, trong khi **cụm đã có Quyết định của UBND tỉnh thành lập Hội đồng**. Mẫu dùng để sửa là Công văn 5348/SCT-CN ngày 28/8/2026 của hai cụm Phú Thịnh 6, Xuân Ái — hai cụm này mới trình lập Hội đồng ngày 04/9/2026, KHÁC bậc với Châu Quế (đã trình từ TTr 4299/SCT-TTr ngày 17/7/2026, ref 17). Người dùng phải nhận lỗi với Lãnh đạo Sở. Nguyên nhân gốc: lấy mẫu cụm A áp cho cụm B mà không tra trạng thái cụm B.
- **`references/39-gate-trang-thai-ho-so-cum.md` (MỚI):** GATE 4 bước bắt buộc trước khi soạn hoặc sửa văn bản gắn tên một CCN/KCN cụ thể; **bảng 11 bậc thủ tục** thành lập CCN và lựa chọn chủ đầu tư kèm văn bản đặc trưng từng bậc (bậc 5 cử cán bộ - trình lập Hội đồng, bậc 6 QĐ thành lập Hội đồng, bậc 7 QĐ tiêu chí của Chủ tịch Hội đồng, bậc 10 QĐ thành lập cụm); **bảng cấm ngược** (đã có văn bản nào thì cấm soạn văn bản nào và soạn gì thay thế); mẫu câu hỏi người dùng khi thiếu dữ kiện; quy tắc mượn mẫu từ cụm khác (mượn thể thức, không mượn trạng thái).
- **`scripts/trang_thai_cum.py` (MỚI):** quét references, vi-du-thuc-te, checklists, mau-van-ban; lọc dòng nhắc tên cụm có số văn bản; tách dòng liệt kê nhiều cụm ra khỏi dòng nói riêng về cụm (chỉ dòng riêng mới dùng xếp bậc); kết luận bậc cao nhất, cảnh báo văn bản bị cấm ở bậc đó, cảnh báo dòng "thay thế/đổi vị trí" (hồ sơ làm lại, hai chuỗi chạy song song) và cảnh báo khi dòng mới nhất quá 07 ngày.
- **`SKILL.md`:** thêm **mục 0 — GATE TRẠNG THÁI HỒ SƠ** đặt trước mọi nghiệp vụ; thêm dòng ref 39 trong bảng reference; thêm Nguyên tắc bất biến số 9 (trạng thái hồ sơ phải tra trước khi soạn).
- Liên kết: `vbhc-vn` Nhóm M (bản rút gọn cho mọi lĩnh vực). `plugin.json` → 1.37.0.

## [1.36.0] - 16/9/2026 — ref 38: CCN Khánh Yên Thượng, dự án thứ cấp Nhà máy sản xuất giày da xuất khẩu (QĐ 3319/QĐ-UBND ngày 15/9/2026)

- **`references/38-ccn-khanh-yen-thuong-du-an-giay-da-van-bao.md` (MỚI):** toàn bộ nội dung **Quyết định số 3319/QĐ-UBND ngày 15/9/2026** của Chủ tịch UBND tỉnh Lào Cai (KT. Chủ tịch — Phó Chủ tịch **Phan Trung Bá** ký) chấp thuận **điều chỉnh chủ trương đầu tư lần thứ nhất** dự án *Nhà máy sản xuất giày da xuất khẩu* (cấp lần đầu tại **QĐ 2428/QĐ-UBND ngày 14/7/2026**).
  - **Mục A — nền CCN Khánh Yên Thượng:** 5,17 ha (QĐ 525 cho tăng lên 17,17 ha), QĐ thành lập 2971/QĐ-UBND 09/9/2016, UBND xã Văn Bàn quản lý; cảnh báo cụm này KHÔNG thuộc danh sách 08 CCN vốn NSNN họp 15/9/2026 ở ref 37 mục E.
  - **Mục B — nhà đầu tư và tổ chức kinh tế:** ông **HUANG, YU - CHIEH** (nam, sinh 06/11/1971, Trung Quốc/Đài Loan); **CÔNG TY TNHH CÔNG NGHIỆP VĂN BẢO** (TNHH một thành viên, trụ sở tại CCN Khánh Yên Thượng, MST **5300854562**). Chuỗi pháp lý 5 mốc: QĐ 2428 (14/7) → hồ sơ nộp 07/8, bổ sung 21/8 → **BC 844/BC-STC 11/8** và **BC 915/BC-STC 21/8** của Sở Tài chính → QĐ 3319 (15/9). Bộ căn cứ 04 khoản (Luật 72/2025, Luật Đầu tư 143/2025, NĐ 96/2026, TT 55/2026).
  - **Mục C — hai nội dung điều chỉnh:** (1) **bổ sung** tổ chức kinh tế thực hiện dự án vào Điều 1 QĐ 2428; (2) **bãi bỏ** gạch đầu dòng thứ 2 khoản 1 Điều 2 QĐ 2428.
  - **Mục D — Điều 2:** 06 trách nhiệm của nhà đầu tư (ký quỹ; thủ tục môi trường, đất đai, PCCC; **tổ chức kinh tế kế thừa quyền, nghĩa vụ và được giao đất, cho thuê đất**; báo cáo giám sát đánh giá đầu tư 06 tháng/năm gửi Sở Tài chính, Sở NN&MT, Sở Xây dựng, UBND xã Văn Bàn; báo cáo quý/năm theo **Điều 94 NĐ 96/2026** trên Hệ thống thông tin quốc gia về đầu tư); Sở Công Thương có tên tại Điều 2 khoản 2.
  - **Mục E — Điều 3:** hiệu lực từ ngày ký, **là bộ phận không tách rời QĐ 2428** (viện dẫn phải dẫn cả hai); UBKT Tỉnh ủy, Ban Nội chính Tỉnh ủy, Kiểm toán khu vực VII giám sát; chuyên viên VP UBND tỉnh thụ lý: XD (Thái).
  - **Mục F — mẫu quy trình 07 bước** bổ sung tổ chức kinh tế khi nhà đầu tư cá nhân lập doanh nghiệp để thực hiện dự án; thời gian xử lý thực tế **39 ngày** (07/8 → 15/9, có 01 lần bổ sung hồ sơ).
  - **Mục G — cảnh báo số liệu:** QĐ 3319 KHÔNG có diện tích, tổng vốn, công suất, tiến độ, lao động (đều ở QĐ 2428 mà kho chưa có bản gốc) → **cấm suy đoán**, **cấm nâng số doanh nghiệp/tỷ lệ lấp đầy của cụm** (hiện 35%, 01 dự án gạch không nung của HTX Mường Thát) cho tới khi có QĐ 2428 và xác nhận vị trí đất trong cụm.
- ⚠️ **GATE ký số:** lớp text của PDF để trống toàn bộ 05 ô số/ngày; số **3319** và ngày **15/9/2026** đọc từ trường ký số bằng `extract_metadata.py` (PCT ký 19:14:16, văn thư điền số 21:50). Không lặp lại lỗi QĐ 5116/QĐ-SCT ngày 02/9/2026.
- **Phân vai mới:** dự án thứ cấp **ngoài KCN** → **Sở Tài chính** thẩm định, **Chủ tịch UBND tỉnh** quyết định (khác dự án thứ cấp trong KCN do BQLCKCN quyết định — ref 33).
- `SKILL.md`: thêm nghiệp vụ 15 (tra hồ sơ dự án thứ cấp trong CCN) + dòng ref 38 trong bảng reference; rút gọn description để còn chỗ cho nội dung mới. `plugin.json` → 1.36.0.
- Theo quy tắc kho 12/9/2026: **không đưa bản gốc văn bản vào kho công khai này**. Bản ghi dự án tương ứng ở `dacn-sct-vn` (CBCT-081).

## [1.35.0] - 16/9/2026 — ref 31 mục 7, 8: CCN Thống Nhất không thu hút đầu tư; phân biệt địa điểm KCN Võ Lao giữa QĐ 525 và QĐ 2463

- **`references/31-so-chot-du-kien-cung.md`:**
  - **Mục 7 (MỚI)** — CCN Thống Nhất (35 ha, xã Gia Phú, nhóm IV Phụ lục III QĐ 525) **KHÔNG thuộc diện thu hút, kêu gọi nhà đầu tư hạ tầng**; mục tiêu là bố trí mặt bằng di chuyển các cơ sở sản xuất từ 02 CCN Đông Phố Mới và Sơn Mãn (rút khỏi quy hoạch do dự án đường sắt Lào Cai - Hà Nội - Hải Phòng). Người dùng chốt 16/9/2026 sau trao đổi với Lãnh đạo Sở. Cấm đưa dòng "Thống Nhất 35 ha/420 tỷ" ở nhóm III ref 14 vào danh mục kêu gọi đầu tư và cấm viết "chưa có nhà đầu tư nên là dư địa kêu gọi đầu tư". Liên quan QHCT Khu vực SXCN Thống Nhất tại QĐ 763/QĐ-UBND ngày 23/3/2026 (ref 22).
  - **Mục 8 (MỚI)** — đã soi bản gốc Phụ lục II QĐ 525 (bản scan có dấu): địa điểm **KCN Võ Lao (giai đoạn 1) chỉ ghi "Xã Võ Lao"**, điều chỉnh 200 → 500 ha; địa danh **"xã Võ Lao và xã Tằng Loỏng" là theo QĐ 2463/QĐ-UBND ngày 16/7/2026** (chấp thuận CTĐT 482,6 ha). Không gán địa danh hai xã cho QĐ 525.
- `references/14-qd1382-danh-muc-thu-hut.md`: gắn cảnh báo vào dòng 17 nhóm III (CCN Thống Nhất).
- `references/12-danh-muc-kcn-ccn-lao-cai.md`: ghi chú tương ứng ở bảng CCN trọng điểm.
- `SKILL.md`: cập nhật mô tả ref 31. `plugin.json` → 1.35.0.

## [1.34.0] - 12/9/2026 — ref 37: kỳ cập nhật tiến độ thủ tục CCN từ dây chuyền tự động Data360X (Xuân Ái, Châu Quế, Tân Hợp, báo cáo tuần, 08 CCN vốn NSNN)

- **`references/37-ky-cap-nhat-12-9-2026-data360x.md` (MỚI):** nguồn là lượt quét tự động Data360X ngày 12/9/2026 (1.000 văn bản đi + đến, giai đoạn 20/8 – 11/9/2026); mọi dữ kiện đọc từ bản gốc, không lấy từ trích yếu.
  - **Mục A — CCN Xuân Ái vào bước chấm điểm:** QĐ **3226/QĐ-UBND ngày 09/9/2026** thành lập Hội đồng và Tổ giúp việc; CV **5511/SCT-CN 09/9** xin ý kiến dự thảo Quy định tiêu chí; **SXD 5928/SXD-PTĐT** và **SNNMT 8782/SNNMT-QLĐĐ** (kèm yêu cầu BVMT theo k3 Đ.52 Luật BVMT 2020 sửa tại k16 Đ.1 Luật sửa đổi 15 luật NN&MT 2025) thống nhất; **Sở Tài chính 561/PG-VBNB2026 đề nghị chỉnh sửa theo Phụ lục** — phải tiếp thu, giải trình trước họp; **GM 5615/GM-HĐ: họp chấm điểm 14h00 thứ Hai 14/9/2026** tại Phòng họp số 1 tầng 3 UBND tỉnh, PCT Thường trực **Ngô Hạnh Phúc** chủ trì.
  - **Mục B — CCN Châu Quế:** **TTr 196/TTr-UBND ngày 11/9/2026 THAY THẾ TTr 68/TTr-UBND ngày 11/5/2026**; chốt **31 ha tại thôn Khe Pháo**; CĐT đăng ký **Công ty CP Thịnh Vượng Long (VB 08/CV-TVL 10/9/2026)**; 04 lý do chuyển vị trí (ranh cũ cách hầm và tuyến đường sắt Lào Cai – Hà Nội – Hải Phòng ~40 m; cao độ TB 144 m, chênh Tỉnh lộ 163 tới 74 m; khối lượng đào đắp lớn; chi phí tăng). ⚠️ Tờ trình **không viện dẫn NĐ 303/2026** (hiệu lực 15/9) → thẩm định phải chạy GATE chuyển tiếp k2 Đ.35; ⚠️ **chỉ dùng số 196/TTr-UBND ngày 11/9/2026**, thay cho "Tờ trình số 187 ngày 27/8" còn ngỏ ở ref 30.
  - **Mục C — CCN Tân Hợp:** **đơn 02/CV-GR ngày 12/8/2026 của Công ty CP PH Group** (trong hồ sơ TTr 200/TTr-UBND 10/9 của xã): GCN ĐKDN 5200959441, đại diện bà Nguyễn Thị Thu Huyền, vốn điều lệ 120 tỷ; dự án **75 ha, TMĐT 794,267 tỷ = vốn tự có 119,141 tỷ (15%) + vay 675,126 tỷ (85%)**, tiến độ **24 tháng** từ ngày thành lập cụm, 9 nhóm ngành nghề. ⚠️ Vốn CSH đúng ngưỡng 15% và gần trọn vốn điều lệ → bắt buộc kiểm chứng số dư tài khoản, bảo lãnh; ⚠️ đơn ghi sai **"QĐ 525/QĐ-TTg"** (đúng: QĐ 525/QĐ-UBND ngày 25/02/2026 của UBND tỉnh).
  - **Mục D — chế độ báo cáo TUẦN mới của chủ đầu tư hạ tầng CCN (CV 5563/SCT-CN ngày 10/9/2026):** tiến độ chi tiết theo tuần đến hết 2026; **báo cáo trước 16h00 thứ Năm, số liệu chốt hết thứ Tư, tuần đầu trước 17/9/2026**; 7 nhóm nội dung, tuần đầu bổ sung GTSXCN, lao động, tỷ lệ lấp đầy theo năm; **chế tài: báo cáo UBND tỉnh điều chỉnh, bãi bỏ QĐ thành lập theo k2 Đ.12 NĐ 32/2024**. Đây là nguồn số tươi cho bộ 04 sản phẩm thứ Sáu (ref 30 mục G) và biểu Thống kê (ref 36 mục I).
  - **Mục E — 08 CCN vốn ngân sách nhà nước:** GM **5562/GM-SCT 10/9** (theo VB 8854/UBND-KT 28/8 và CV 5541/SCT-CN 09/9): họp **14h00 thứ Ba 15/9/2026** tại Sở với UBND 07 xã, phường (Âu Lâu, Trấn Yên, Hưng Khánh, Yên Bình, Văn Chấn, Lục Yên, Đông Cuông); rà soát hồ sơ thành lập **08 CCN: Âu Lâu, Báo Đáp, Hưng Khánh, Thịnh Hưng, Sơn Thịnh, Yên Thế, Bắc Văn Yên, Đông An**; **hạn trình UBND tỉnh trước 15/10/2026**.
  - **Mục F** — 05 việc theo dõi kỳ sau.
- `SKILL.md`: thêm hàng ref 37 vào bảng reference. `plugin.json` → 1.34.0.

## [1.33.0] - 12/9/2026 — ref 36: số liệu KCN kỳ 12/9/2026 (Đề án 08 tháng 8/2026 của 02 Ban Quản lý), hồ sơ điều chỉnh cục bộ QHPK KCN Trấn Yên, công thức ước giá trị quý và bảng mã ngành VSIC

- **`references/36-kcn-so-lieu-de-an-08-thang-8-2026-va-tran-yen.md` (MỚI):**
  - **Mục A** — KCN Trấn Yên số chốt tháng 8/2026 theo Biểu 01: GPMB **109 ha** (thay 107,9 ha ở ref 25), giải ngân GPMB 220 tỷ, san nền 109 ha **đạt 65% = 65 tỷ**, nền đường 3,5 km = 20 tỷ, thoát nước 1.000 m = 23 tỷ, **tổng khối lượng xây dựng 108 tỷ**; khu phía Đông 145,59 ha đang kiểm kê; còn 01 hộ chưa GPMB. Biểu 02: TMĐT 2.184 tỷ, giải ngân trong quý **80 tỷ**, lũy kế **350 tỷ** (16,02%). **Quy tắc mới: giải ngân ≠ khối lượng xây dựng, không cộng gộp.**
  - **Mục B** — tỷ lệ lấp đầy tách theo từng KCN: Phía Nam 91,54%, Minh Quân 94,65%, Âu Lâu 81,15% (ref 25 chỉ có số gộp 90,74%).
  - **Mục C** — bảng giải ngân 09 dự án hạ tầng KCN vốn NSNN + cảnh báo vênh TMĐT với QĐ 2390 ở ref 22.
  - **Mục D** — tồn tại: 28 công trình đang GPMB; nhà đầu tư thứ cấp phải ứng tiền GPMB; **QĐ 2345/QĐ-UBND 12/12/2025 ghi sai địa bàn kinh phí quan trắc môi trường**; TB 39/TB-BQLCKCN 22/5/2026 phân công Đề án 08.
  - **Mục E** — **BC 257/BC-BQL ngày 13/8/2026** của BQL Khu kinh tế: cấp mới 03 dự án, thu hồi 01, nhà máy nghiền xỉ 1 triệu tấn/năm vào hoạt động; nhiệm vụ tháng 9 là khởi công Phú Xuân, Phú Xuân 1; Tằng Loỏng chiếm 95% giá trị SXCN các KCN phía Bắc; TTr 1001/TTr-UBND 30/7/2026 và CV 3808/STC-THQH 04/6/2026.
  - **Mục F** — trọn bộ hồ sơ điều chỉnh cục bộ QHPK 1/2000 KCN Trấn Yên (GĐ I): **QĐ 1506/QĐ-UBND ngày 31/8/2022** của UBND tỉnh Yên Bái (339 ha nghiên cứu, 254,59 ha GĐ I, cơ cấu SDĐ gốc, hạ tầng, **vốn hạ tầng 2.353 tỷ**, 03 phân kỳ, VB 91/TTg-CN 24/01/2021); **chuỗi 20 mốc thủ tục** từ 29/01/2026 đến QĐ 161/QĐ-BQLCKCN 12/6/2026 (BC thẩm định **149/BC-BQLCKCN 02/6/2026**, TTr **290/TTr-BQL-DALC 06/6/2026**, ý kiến SCT **1490/SCT-CN 24/3/2026**, lấy ý kiến dân cư 40 phiếu/39 đồng ý); **nội dung điều chỉnh QH1-QH5 + HT1**; cập nhật hướng tuyến đường sắt Lào Cai - Hà Nội - Hải Phòng.
  - **Mục G** — mã số thuế: Viglacera 0100108173, Chi nhánh Ban QLDA ĐTXD 0100108173-033, Trung tâm điều hành KCN Trấn Yên 0100108173-021 (02 mã sau cần đối chiếu); mã số doanh nghiệp 04 nhà đầu tư KCN mới.
  - **Mục H** — hiện trạng GPMB **Phú Xuân 4,3 ha; Phú Xuân 1 đang kiểm đếm**; đính chính cách hiểu "~100 ha" ở ref 15 và ref 17 là diện tích trích đo, không phải mặt bằng đã bàn giao.
  - **Mục I** — bộ số 06 KCN cho biểu ước giá trị xây dựng gửi Thống kê tỉnh theo **VB 9240/UBND-TH ngày 11/9/2026** (hạn 18/9/2026), quý III cộng 159.000 triệu đồng. **I.1: 04 quy tắc chọn số** (lấy giải ngân làm giá trị; chốt 109 ha; lấy số lớn nhất khi nhiều nguồn; chỉ đạo Lãnh đạo Sở — GPMB, tư vấn lập quy hoạch, thiết kế đều tính là giá trị, không ghi 0 cho KCN đã có CTĐT). **I.2: công thức ước dùng chung** = 0,5% TMĐT + diện tích GPMB x **2,02 tỷ đồng/ha**; suất phụ trợ san nền **0,92 tỷ đồng/ha**; cả hai lấy ngược từ số thật của Trấn Yên. Kèm phương án dự phòng theo giá trị khối lượng thực hiện.
  - **Mục K** — **bảng mã ngành VSIC cho biểu giá trị xây dựng:** hạ tầng KCN, CCN = **42990** (nhóm 4299, cấp 2 là 42); thủy điện, lưới điện = 42210; nhà xưởng = 41020; nhà ở công nhân, tái định cư = 41010; phá dỡ, chuẩn bị mặt bằng, lắp đặt = 43. Hai lỗi thường gặp: điền 42210 cho dòng KCN; và nhầm mã công trình với **mã ngành nghề kinh doanh 6810 của chủ đầu tư hạ tầng** (6810 có trong mục tiêu dự án tại QĐ 2548 KCN Cam Đường nhưng biểu Thống kê chỉ nhận nhóm 41, 42, 43).
  - **Mục J** — 07 cảnh báo: KCN "Sinh thái Gia Phú - Bảo Thắng" có trong danh mục VB 9240 nhưng KHÔNG có trong QĐ 525, không gán số liệu; ba con số TMĐT Trấn Yên; báo cáo Đề án 08 của BQLCKCN chưa cấp số; văn bản SXD chưa cấp số phải chạy GATE; phân biệt 02 Ban Quản lý theo địa bàn; cột "Tổng giá trị công trình" đang điền bằng tổng vốn đầu tư theo QĐ chấp thuận CTĐT.
- `references/12`: dòng KCN Trấn Yên bổ sung QHPK GĐ I 254,59 ha, QĐ 1506, QĐ 161 và hiện trạng GPMB. `SKILL.md`: thêm hàng ref 36 vào bảng reference và mục I.14. `plugin.json` → 1.33.0.

## [1.32.0] - 11/9/2026 — Chỉ tiêu 2030 về KCN/CCN theo Kết luận 75-KL/TW, CTr 31-CTr/TW và CTr 104-CTr/TU (Tỉnh ủy, 30/8/2026)

- **`references/35-chi-tieu-bvmt-kcn-ccn-kl75-ctr104.md` (MỚI):** ba văn bản (viện dẫn đúng cơ quan ban hành; GATE số 104/ngày 30/8/2026 từ ảnh vì lớp text trống); bảng chỉ tiêu quốc gia ↔ tỉnh: **100% CCN có XLNT tập trung đạt QC** (Đảng ủy Bộ Công Thương theo dõi chỉ tiêu quốc gia; PCT Phan Trung Bá phụ trách ở tỉnh), 100% nguồn thải lớn tại KCN/CCN quan trắc tự động, **KCN Tằng Loỏng → KCN sinh thái** (PL2 số 20, 2026–2030), Nhà máy xử lý CTCN&NH Tằng Loỏng; đối chiếu NQ 26 (41,7% KCN năm 2026); 05 hệ quả nghiệp vụ (tiêu chí cứng XLNT khi thẩm định/chấm điểm CĐT, bảng theo dõi từng CCN, báo cáo Bộ, lộ trình Tằng Loỏng, cách viện dẫn).
- `SKILL.md`: mục I thêm trường hợp dùng; bảng reference thêm dòng 35; `references/01` mục E thêm CTr 104-CTr/TU. `plugin.json` → 1.32.0. Bản gốc PDF và phân tích đầy đủ đặt ở bvmt-sct-vn (ref 11, `van-ban-goc/dang/`).

## [1.31.0] - 10/9/2026 — KCN Âu Lâu / Mundus Stones: vụ điều chỉnh CTĐT lần 3 KẾT THÚC bằng QĐ 257/QĐ-BQLCKCN 10/9/2026 + bộ mẫu 07 điều chỉnh CTĐT dự án thứ cấp trong KCN

- **`references/33` — 03 mục MỚI từ trọn bộ hồ sơ Bạn cung cấp 10/9/2026:**
  - **Mục F:** toàn bộ **Báo cáo kết quả thẩm định ngày 20/8/2026** của Tổ thẩm định dự án đầu tư (BQLCKCN) — thể thức không số văn bản, ký 03 khối (người lập Hán Duy Thắng / Tổ trưởng Phí Quang Trường / 04 thành viên Bùi Thu Hạnh, An Thị Lan Anh, Đặng Hoài Nam, Đỗ Ngọc Anh); bộ căn cứ 09 khoản; bố cục 07 phần (I–VI, VIII — bản gốc thiếu mục VII); bảng 04 kết luận thẩm định theo Mẫu I.2.1/I.2.7 TT 55/2026/TT-BTC; mục V ký quỹ 562,5 triệu (bổ sung 437,5 triệu ngày 15/8/2026 giữa kỳ thẩm định) + 04 lớp chấp hành pháp luật; mục VI 07 quy định với nhà đầu tư và điểm khác biệt so với QĐ 257.
  - **Mục G:** **VB 1908/CV-MundusStones ngày 19/8/2026** — cam kết tiến độ, kết cấu **4 lớp** (thực hiện đúng tiến độ / tự nguyện chấp nhận CHẤM DỨT hoạt động dự án nếu chậm do lỗi chủ quan / giữ quyền điều chỉnh khi chậm do khách quan / nghĩa vụ tài chính khi bị chấm dứt); bài học "cam kết chỉ có lớp 1 là không đủ".
  - **Mục H:** **QĐ 257/QĐ-BQLCKCN ngày 10/9/2026** (Trưởng ban Đỗ Việt Bách) — thể thức Mẫu I.2.7 TT 55/2026/TT-BTC (KHÔNG có dòng địa danh - ngày, ngày nằm trong ngoặc dưới tên loại); 09 căn cứ (có QĐ 2078/QĐ-UBND 25/12/2008 QHCT KCN Âu Lâu, CV 9109/UBND-KT; NQ Đảng ủy KHÔNG vào phần căn cứ); Điều 2 khoản 1 điểm h "khóa" cam kết 1908; khoản 2 giám sát theo Điều 45/47 Luật Đầu tư 2025 + NĐ 19/2026/NĐ-CP 14/01/2026; nơi nhận có **Sở Công Thương** → việc của Phòng QLCN.
- **`references/33` cập nhật:** B.3 thêm dòng điều chỉnh lần 3; B.4 thành 08 bước (thêm bước cam kết 6b, chốt bước 7, còn treo GCN ĐKĐT lần 3); B.5 thêm **bảng đối chiếu tiến độ CŨ (QĐ 140) ↔ MỚI (QĐ 257)** 09 dòng + kế hoạch triển khai chi tiết theo quý; B.6 thêm nguyên văn điểm b k4 Đ.33 Luật 143/2025 và điểm b k1 Đ.28 NĐ 96/2026 + khung lý do khách quan/chủ quan; C thêm nhịp thời gian thực tế **35 ngày** (xin ý kiến Đảng ủy chiếm 20 ngày) và 04 lưu ý mới (3 việc DN phải xong trước khi hồ sơ được quyết; NQ Đảng không làm căn cứ QĐ hành chính; phải "khóa" cam kết trong QĐ).
- **`references/33` mục D — 07 cảnh báo mới:** số 257 + ngày 10/9/2026 CHỈ có trên bản ký số (bản .docx dự thảo để trống — GATE `extract_metadata.py` bắt buộc, vết lỗi QĐ 5116/QĐ-SCT); BC thẩm định không có số văn bản, đừng bịa; BC thẩm định cũng nhảy VI → VIII; lỗi "báo cáo tài chính năm 2024, năm 2026"; **VÊNH dòng "Tiến độ khởi công xây dựng: Quý II/2026" có trong BC thẩm định + GCN ĐKĐT nhưng KHÔNG có trong QĐ 257**; bẫy phường Trần Phú ↔ Phường Hoàng Mai; bẫy lần thay đổi ĐKDN (lần 4/2019 ↔ lần 6/2022 ↔ lần 8/14-01-2026).
- **`mau-van-ban/07-bo-mau-dieu-chinh-ctdt-du-an-thu-cap-kcn.md` (MỚI):** checklist 10 điểm tiếp nhận hồ sơ; **Mẫu 07.1** Báo cáo kết quả thẩm định của Tổ thẩm định (đủ 7 phần, có câu chuẩn cho từng loại kết luận); **Mẫu 07.2** văn bản cam kết tiến độ 4 lớp của nhà đầu tư; **Mẫu 07.3** QĐ chấp thuận điều chỉnh CTĐT đồng thời chấp thuận nhà đầu tư (Điều 1 kỹ thuật sửa đổi từng phần, Điều 2 điểm a–h, Điều 3, nơi nhận); GATE đọc PDF ký số.
- **`van-ban-goc/QD-257-QD-BQLCKCN-10-9-2026-dieu-chinh-CTDT-lan-3-Mundus-TEXT.txt` (MỚI):** toàn văn quyết định trích từ bản PDF ký số.
- `mau-van-ban/00-MUC-LUC.md`: thêm hàng bộ mẫu 07 + bản đồ tình huống. `SKILL.md`: mục I.12 và description cập nhật. `plugin.json` → 1.31.0.

## [1.30.0] - 08/9/2026 — Điều chỉnh QHPK KCN Phía Nam (Khu A) qua Hội đồng thẩm định (TB 77/TB-HĐTĐ 04/9/2026) — mục G ref 34 + bảng tra nhanh 03 đồ án

- **`references/34` mục G (MỚI):** đồ án ĐIỀU CHỈNH QHPK KCN Phía Nam (Khu A) 399,24 ha, phường Văn Phú (ranh giới theo QĐ 770/QĐ-UBND 20/4/2020 + QĐ 525; cảnh báo không làm tròn lẫn 400 ha ↔ 399,24 ha); Hội đồng RIÊNG theo **QĐ 228/QĐ-HĐTĐ 14/8/2026** (khác QĐ 229; thân văn bản có chỗ ghi nhầm 228/QĐ-UBND); thống nhất thông qua, 04 nội dung hoàn thiện (cắt lối mở trục I ra QL 2D hạn chế GPMB; giải trình dải cây xanh cách ly do dự án hiện hữu đã cấp CTĐT; bổ sung căn cứ - nguyên tắc điều chỉnh; chuẩn xác vị trí Khu XLNT tập trung — gắn dự án trạm XLNT vốn NSNN quý IV/2026); 09 ý kiến sở ngành có thêm Chi cục Kiểm lâm 1973/CCKL-QLR; bộ 03 văn bản SCT: 4901 (Minh Quân), 4902 (Phía Nam), 5138 (Âu Lâu); bảng tra nhanh đợt thẩm định 04/9/2026 (03 đồ án, TB 76-77-78, QĐ 228/229, tiếp thu 1222/1223/1224).
- Metadata PDF đã GATE: 77/TB-HĐTĐ ngày 04/9/2026 (bản ký số, ô số trống).
- `references/28` mục V: bổ sung QĐ 228/QĐ-HĐTĐ — bẫy 03 quyết định cùng ngày 14/8/2026 (226/228/229) và 03 TB cùng ngày 04/9/2026. `references/12`: dòng KCN Phía Nam. `SKILL.md`: hàng ref 34 và mục I.12. `plugin.json` → 1.30.0.

## [1.29.0] - 08/9/2026 — QHPK KCN Âu Lâu qua Hội đồng thẩm định (TB 78/TB-HĐTĐ 04/9/2026) — bổ sung mục E ref 33

- **`references/33` mục E (MỚI):** đồ án QHPK KCN Âu Lâu quy mô **120 ha theo ranh giới HIỆN HỮU** (QĐ 2078/QĐ-UBND 2008 + điều chỉnh cục bộ QĐ 1949/2015, QĐ 594/2019; nghiên cứu kết nối phần mở rộng lên 155 ha theo QĐ 525 — cảnh báo KHÔNG viết "QHPK 155 ha"); thống nhất thông qua tại họp 04/9/2026, TB 78/TB-HĐTĐ; 03 nội dung hoàn thiện (đất nhà ở công nhân QĐ 594, thống nhất quy mô XLNT giữa bản vẽ - thuyết minh, hiện trạng SDĐ); mốc riêng (dân cư thôn Cống Đá, 1145/BQLCKCN-NV, 1223/BQLCKCN-QLDA, TB 59/TB, VB 1702/UBND-KTHT); 08 ý kiến sở ngành — SCT tại **5138/SCT-CN 21/8/2026** (khác 4901 của Minh Quân); STC 6356 và CA 5577 dùng chung 01 văn bản cho cả 02 đồ án; trạng thái chờ QĐ phê duyệt.
- Metadata PDF đã GATE: 78/TB-HĐTĐ ngày 04/9/2026 (bản ký số, ô số trống).
- `references/34`: cập nhật mục F — Âu Lâu đã họp cùng ngày, trỏ ref 33 mục E. `references/12`: dòng KCN Âu Lâu ghi thêm QHPK. `SKILL.md`: hàng ref 33 và mục I.12 cập nhật. `plugin.json` → 1.29.0.

## [1.28.0] - 08/9/2026 — ref 34 QHPK KCN Minh Quân qua Hội đồng thẩm định (TB 76/TB-HĐTĐ 04/9/2026)

- **`references/34-kcn-minh-quan-qhpk-tham-dinh.md` (MỚI):** đồ án QHPK KCN Minh Quân (160 ha, phường Âu Lâu; cơ quan lập + phê duyệt: BQLCKCN) thống nhất thông qua tại họp HĐTĐ 04/9/2026, TB kết luận 76/TB-HĐTĐ (Chủ tịch HĐ Đỗ Việt Bách); 03 nội dung hoàn thiện trước phê duyệt (đất an ninh, số liệu hiện trạng SDĐ, hoàn trả đường dân sinh); mẫu quy trình 10 bước (QĐ 2107/QĐ-UBND 27/11/2025 giao danh mục; HĐ tư vấn 03/2026/HĐ-TV; lấy ý kiến dân cư 25/6-15/7/2026; 08 ý kiến sở ngành — SCT tại 4901/SCT-CN 13/8/2026; tiếp thu 1222/BQLCKCN-QLDA 25/8; QĐ 229/QĐ-HĐTĐ 14/8/2026 danh sách HĐTĐ 02 đồ án Minh Quân + Âu Lâu; GM 101; họp + biên bản 04/9); bộ căn cứ pháp lý QHPK theo Luật 47/2024; bẫy số hiệu bản gốc (Luật XD ghi nhầm 135/2026/QH15; NĐ 178/2025 ≠ NĐ 178/2026; "229/QĐ-UBND" → 229/QĐ-HĐTĐ; "13/8/206"); trạng thái chờ QĐ phê duyệt đồ án.
- Metadata PDF đã GATE bằng `extract_metadata.py`: 76/TB-HĐTĐ ngày 04/9/2026 (ô số/ngày bản in trống — bản ký số).
- `SKILL.md`: bảng reference thêm ref 34; mục I.12 bổ sung. `references/12`: dòng KCN Minh Quân trỏ ref 34. `references/28`: mục V mới — QĐ 229/QĐ-HĐTĐ và hoạt động đầu tiên của Hội đồng. `plugin.json` → 1.28.0.

## [1.27.0] - 08/9/2026 — ref 33 KCN Âu Lâu: điều chỉnh CTĐT lần 3 dự án Mundus Stones + mẫu quy trình dự án thứ cấp vượt 24 tháng

- **`references/33-kcn-au-lau-du-an-mundus-stones.md` (MỚI):** nền KCN Âu Lâu (155 ha, phường Âu Lâu + xã Quy Mông, BQLCKCN quản lý, vốn hạ tầng 77 tỷ); dự án Nhà máy SX thiết bị điện dân dụng và điện chiếu sáng của Công ty CP Tập đoàn ĐT&TM Mundus Stones (50 tỷ, 19.999,1 m², 20.000 bộ SP/năm, mã ngành 2740, ký quỹ 562,5 triệu); chuỗi pháp lý QĐ 622/503/140-QĐ-BQLCKCN, thuê đất QĐ 33/QĐ-UBND 08/01/2025, bàn giao đất 26/3/2026, GPXD 02/GPXD 13/4/2026, GXN MT 02/GXN-STNMT, PCCC 1430/PC07-Đ1; hồ sơ điều chỉnh lần 3 (4 nội dung; tiến độ QIII/2026 → QIV/2027, +48 tháng so lần đầu — ngoại lệ điểm b k4 Đ.33 Luật Đầu tư 143/2025, Đ.28 NĐ 96/2026): TTr 109/TTr-BQLCKCN 23/8/2026 (Đỗ Việt Bách) → TTr 1199/TTr-UBND 28/8/2026 → NQ 1073-NQ/ĐU 07/9/2026 (Bí thư Nguyễn Tuấn Anh) → CV 9109/UBND-KT 08/9/2026 (PCT Ngô Hạnh Phúc); trạng thái chờ BQLCKCN ban hành QĐ điều chỉnh lần 3; mẫu quy trình 7 bước + 5 lưu ý nghiệp vụ; cảnh báo số NQ trống trên PDF ký số, TTr 109 thiếu mục VII.
- Metadata 03 PDF đã GATE bằng `extract_metadata.py` (vbhc-pdf-reader-vn): 109/TTr-BQLCKCN 23/8/2026; NQ ngày 07/9/2026 (số 1073 theo viện dẫn CV 9109); 9109/UBND-KT 08/9/2026.
- `SKILL.md`: bảng reference thêm ref 33; mục I.12 mở rộng "CCN/dự án cụ thể". `references/12`: dòng KCN Âu Lâu trỏ ref 33. `plugin.json` → 1.27.0.

## [1.26.1] - 08/9/2026 — đính chính ref 32: kỳ THỨ 4 là dây chuyền TỰ ĐỘNG Data360X (bot + GitHub Actions cập nhật web và reference), kỳ THỨ 6 làm tay bộ 04 file + Zalo; lưu ý PR bot còn treo chưa tính là hiện trạng. `plugin.json` → 1.26.1.

## [1.26.0] - 08/9/2026 — ref 32 Chế độ cập nhật định kỳ thứ 4 và thứ 6; skill là nguồn hiện trạng

- **`references/32-che-do-cap-nhat-dinh-ky-va-nguon-hien-trang.md` (MỚI):** nhịp cập nhật 02 lần/tuần (thứ 4 giữa tuần, thứ 6 báo cáo Lãnh đạo — Bạn chốt 08/9/2026); bộ 04 sản phẩm + tin Zalo; quy tắc mới: reference kỳ cập nhật MỚI NHẤT là nguồn hiện trạng đủ tin cậy (ghi ngày chốt; quá 04 ngày hoặc có thể có văn bản mới thì hỏi; không nội suy giữa hai kỳ). Thay quy tắc cũ "hiện trạng phải hỏi Bạn".
- `SKILL.md`: bảng reference thêm ref 32; ghi chú ở mục 8 cập nhật theo. Ref 30 mục G ghi thêm kỳ thứ 4. `plugin.json` → 1.26.0.

## [1.25.0] - 08/9/2026 — ref 31 Sổ chốt dữ kiện cứng (chuyển từ ghi nhớ cá nhân sang skill)

- **`references/31-so-chot-du-kien-cung.md` (MỚI):** CCN Yên Hợp (12 ha, QĐ 2201/QĐ-UBND 06/11/2024) và CCN Yên Hợp 1 (63 ha) là 02 dự án độc lập tại xã Xuân Ái, không gọi "giai đoạn I/II"; Yên Hợp 1, 2 đều xã Xuân Ái (tóm tắt QĐ 1382 ghi "xã Yên Hợp" là sai); CCN Tân Nguyên tại xã Bảo Ái; 04 CCN đã có NĐT đề xuất (8/2026); CCN Bản Phung sau khi NĐT rút — quy tắc hiển thị Bạn chốt 02/9/2026; KCN Phú Xuân và Phú Xuân 1 đều xã Gia Phú (QĐ 525 Mục III, IV; tổng 5.797 ha); cơ quan quản lý KCN theo địa bàn (BQL KKT / BQL các KCN).
- `SKILL.md`: bảng reference thêm ref 31. `plugin.json` → 1.25.0.

## [1.24.0] - 06/9/2026 — Kỳ cập nhật 06/9/2026: biểu tiến độ KCN/CCN năm 2026, 02 danh mục thu hút đầu tư, bảng tiến độ CCN Mông Sơn, chế độ báo cáo Lãnh đạo hằng tuần (ref 30)

- **`references/30` (MỚI):** chỉ đạo GĐ Sở 06/9/2026 (biểu tiến độ dự kiến các dự án KCN, CCN thành lập, khởi công, hoàn thành năm 2026 — nhiệm vụ định kỳ thứ 6); số liệu chuẩn chốt 06/9 (CCN 6 nhóm, KCN 3 nhóm, mốc hoàn thành 2026); bảng nguồn TMĐT và nhà đầu tư đã chốt (Thống Nhất 1, Phú Thịnh 1/2/3, Minh Quân, Y Can, Bảo Minh, Mông Sơn, Yên Hợp 2, Tân Nguyên, Phú Thịnh 6, Xuân Ái, Tân Hợp, Châu Quế 31 ha, Bản Phiệt 1 66 ha, An Thịnh, KCN Trấn Yên 2.184,33 tỷ); văn bản viện dẫn cố định 25/8–05/9/2026 (5342/BC-SCT, 5343/TTr-SCT, 5420/5421/5424/TTr-SCT, 8854/UBND-KT, QĐ 3105/3116/3117/QĐ-UBND…); 8 quy tắc trình bày chốt với Bạn (tên biểu, 4 nhóm CCN, 11 cột, không ô trống, KHÔNG freeze panes, danh mục thêm sheet mới đặt đầu); mẫu tin Zalo 5 mục; quy trình cập nhật tuần; cảnh báo vênh số liệu (Cam Đường 1/Bảo Hưng 2, Tờ trình 187 Châu Quế 2 ký hiệu, Tân Nguyên mốc ước).
- **`vi-du-thuc-te/`** thêm 04 file 06/9/2026: Biểu tiến độ; Danh mục CCN; Danh mục KCN; Bảng tiến độ CCN Mông Sơn (mốc QĐ 15/9/2026, khởi công 15/6/2027, vận hành 25/7/2028).
- `SKILL.md`: bảng reference thêm ref 30; description bổ sung. `plugin.json` → 1.24.0.

## [1.23.0] - 05/9/2026 — NQ 66.25/2026/NQ-CP: QLNN về KCN Bộ Tài chính → Bộ Công Thương (ref 29)

- **`references/29` (MỚI):** Điều 2 NQ 66.25/2026/NQ-CP ngày 04/9/2026 (hiệu lực 15/9/2026 – 28/02/2027): điểm k k2 Đ44 Luật Đầu tư 143/2025 và Đ7, 13, 40, 53, 57, 68 NĐ 35/2022 do Bộ Công Thương thực hiện; Phụ lục Mục I (4 văn bản sửa, gồm điểm n k2 Đ68 NĐ 35: Ban Quản lý báo cáo định kỳ cả Bộ Công Thương); Điều 7 k5 UBND tỉnh phân công lại cơ quan chuyên môn; TT 37/2025/TT-BCT dự kiến bổ sung thẩm quyền KCN cho Sở Công Thương và UBND xã; 02 Ban Quản lý không đổi; CCN ngoài phạm vi; GATE hành văn khi chưa có QĐ phân công của tỉnh; 3 việc Sở làm ngay. Bản gốc lưu tại qlks-sct-vn (ref 23 toàn văn).
- `SKILL.md`: bảng reference thêm ref 29; description bổ sung. `plugin.json` → 1.23.0.

## [1.22.3] - 02/9/2026 — sửa theo scripts/check_facts.py (CI dữ kiện lỗi thời)
- Sửa các vi phạm do scripts/check_facts.py quét: nơi nộp hồ sơ → motcua-tthc.moit.gov.vn; tiêu ngữ en dash trong mẫu; trỏ xp-hc-vlncn-sct-vn → xp-sct-vn; CN(M.Cường) trong mẫu → CN(Khôi), trong ví dụ lịch sử chú thích "lịch sử"; ký hiệu /GP-SCT bỏ chữ "dự kiến". Không đổi nghiệp vụ.

## [1.22.2] - 02/9/2026 — rà soát tổng thể
- Ref 22 (ĐTC trung hạn) dòng 388: giữ nguyên tên nguồn "giai đoạn I" nhưng chú thích hồ sơ Sở chỉ dùng "CCN Yên Hợp" (12 ha), Yên Hợp 1 là dự án độc lập — tránh dùng lại cách gọi "giai đoạn I/II" (nguyên tắc bất biến 11).
- plugin.json 1.22.1 → **1.22.2**.

## v1.22.0 — 21/8/2026: QĐ 2978/QĐ-UBND điều chỉnh CTĐT lần 01 KCN Phú Xuân 1 (bổ sung mục tiêu VSIC 3513)

Bạn cung cấp bản PDF ký số ngày 21/8/2026 (số/ngày điền qua trường ký số — đã render trang thành ảnh để GATE số/ngày/người ký từ bản gốc):

| Văn bản | Số, ngày | Cơ quan | Người ký |
|---|---|---|---|
| QĐ chấp thuận điều chỉnh chủ trương đầu tư (điều chỉnh lần thứ 01) dự án Đầu tư xây dựng và kinh doanh kết cấu hạ tầng KCN Phú Xuân 1 | **2978/QĐ-UBND, 21/8/2026** | Chủ tịch UBND tỉnh Lào Cai | KT. Chủ tịch, Phó Chủ tịch **Phan Trung Bá** |

- **`references/15-kcn-chap-thuan-ctdt-2026.md`**: thêm mục **IV-bis** (điều chỉnh lần 01 QĐ 2338): nội dung điều chỉnh duy nhất là bổ sung mục tiêu *"Truyền tải và phân phối điện, mã ngành theo VSIC 3513"* vào Mục 3 Điều 1 QĐ 2338/QĐ-UBND (các nội dung khác giữ nguyên); hiệu lực từ ngày ký, là bộ phận không tách rời QĐ 2338; ràng buộc Điều 2 — mục tiêu VSIC 3513 KHÔNG thay thế giấy phép hoạt động điện lực, thỏa thuận đấu nối và thủ tục chuyên ngành điện lực; căn cứ: KL 748-KL/ĐU + NQ 998-NQ/ĐU cùng ngày 20/8/2026, hồ sơ NĐT nộp 10/8/2026, BC thẩm định 259/BC-BQL ngày 13/8/2026 của BQL KKT.
- **`references/15` mục VII**: cập nhật lưu ý thẩm quyền (QĐ 2978 do Chủ tịch UBND tỉnh, PCT Phan Trung Bá ký KT.); cách viện dẫn chuẩn từ 21/8/2026: "QĐ số 2338/QĐ-UBND ngày 02/7/2026 (được điều chỉnh tại QĐ số 2978/QĐ-UBND ngày 21/8/2026)"; cảnh báo KCN Phú Xuân (QĐ 2336) CHƯA có điều chỉnh tương tự — không suy diễn áp cho cả hai.
- `SKILL.md`: mục I.8 + description bổ sung từ khóa QĐ 2978.
- `van-ban-goc/`: lưu bản gốc `QD-2978-2026-dieu-chinh-CTDT-KCN-Phu-Xuan-1.pdf`.
- plugin.json → 1.22.0.

## v1.21.0 — 19/8/2026: Hội đồng thẩm định Quy hoạch các KCN do BQL các khu công nghiệp tỉnh quản lý (QĐ 7 + QĐ 226/QĐ-BQLCKCN)

Bạn cung cấp 02 file PDF bản scan ngày 19/8/2026. Đã GATE số/ngày/người ký từ bản gốc (số và ngày điền tay — render ảnh để đọc):

| Văn bản | Số, ngày | Cơ quan | Người ký |
|---|---|---|---|
| QĐ thành lập Hội đồng thẩm định Quy hoạch các KCN do BQLCKCN quản lý | **7/QĐ-BQLCKCN, 15/01/2026** | BQL các khu công nghiệp tỉnh Lào Cai | Trưởng Ban **Đỗ Việt Bách** |
| QĐ điều chỉnh, bổ sung thành viên Hội đồng thẩm định | **226/QĐ-BQLCKCN, 14/8/2026** | BQL các khu công nghiệp tỉnh Lào Cai | Trưởng Ban **Đỗ Việt Bách** |

- **`references/28-hdtd-quy-hoach-kcn-bqlckcn.md` (MỚI)**: phạm vi thẩm định (nhiệm vụ QH, đồ án QH các KCN + đồ án QHCT dự án đầu tư trong KCN khối BQLCKCN — vùng Yên Bái cũ); phân biệt với Hội đồng lựa chọn CĐT CCN (ref 06/27) và Hội đồng GPMT; nguyên tắc làm việc Điều 2 (chế độ tập thể, kết luận theo đa số, kết luận là MỘT TRONG NHỮNG cơ sở để cơ quan thẩm định tổng hợp); BQLCKCN thường trực, Phòng Nghiệp vụ thư ký; danh sách Phụ lục QĐ 7 đầy đủ (Chủ tịch Đỗ Việt Bách; 02 Phó Chủ tịch Vũ Minh Tuấn + Nguyễn Tiến Nam; thành viên 6 nhóm) kèm đánh dấu người đã bị thay.
- **06 điều chỉnh theo QĐ 226 (bảng kèm SĐT)**: Nguyễn Đình Chiến (PGĐ SCT) thay Hoàng Văn Thuận; **Trần Trọng Trang (Phó TP QLCN SCT) thay Nguyễn Hồng Vân**; Trịnh Thị Thu Huyền (PGĐ SNNMT) thay Phạm Bình Minh; Nguyễn Ngọc Quân (CV QLĐĐ SNNMT) thay Nông Thị Quỳnh Hoa; bổ sung mới Nguyễn Phùng Hưng (PCT xã Việt Hồng) + Nguyễn Duy Khương (CV phòng Kinh tế xã Việt Hồng) — gắn bối cảnh chuẩn bị thẩm định QH KCN Việt Hồng 1, Việt Hồng 2 (04 KCN chưa thành lập, ref 25). Căn cứ cử người: **VB 4926/SCT-CN 14/8/2026**, VB 7735/SNN&MT 12/8/2026, VB 795/UBND-KT 12/8/2026.
- **Bẫy số văn bản trùng** ghi thành bảng: NĐ 178/**2025** (chi tiết Luật QH đô thị nông thôn) ≠ NĐ 178/**2026** (tài sản KCHT, ref 18); QĐ 16/**2025**/QĐ-UBND (tổ chức BQLCKCN) ≠ QĐ 16/**2026**/QĐ-UBND (Quy chế CCN, ref 04).
- `SKILL.md`: mục I thêm điểm 11 (đánh lại số 12 cho tra hồ sơ gốc CCN); bảng reference thêm dòng 28; nguyên tắc VII.8 trỏ ref 28; description thêm từ khóa.
- `van-ban-goc/`: lưu 02 bản gốc `QD-7-QD-BQLCKCN-15-01-2026-thanh-lap-HDTD-quy-hoach-KCN.pdf`, `QD-226-QD-BQLCKCN-14-8-2026-dieu-chinh-bo-sung-HDTD-quy-hoach-KCN.pdf`.
- plugin.json → 1.21.0.

## v1.20.0 — 18/8/2026: Bộ tiêu chí CHUẨN lựa chọn CĐT hạ tầng CCN (Tân Nguyên + Mông Sơn) + quy trình thay thế QĐ 2778/QĐ-HĐ

Kỳ làm việc 18/8/2026: phân tích bộ tiêu chí do Sở Tài chính xây dựng (18/8) so với bộ đã ban hành cho Tân Nguyên; hoàn chỉnh bộ tiêu chí chuẩn thống nhất cho 02 CCN trên địa bàn xã Bảo Ái theo ý kiến chỉ đạo của đ/c Ngô Hạnh Phúc - PCT TT UBND tỉnh, Chủ tịch Hội đồng.

- **`references/27-bo-tieu-chi-cdt-18-8-2026.md` (MỚI)**: bộ tiêu chí chuẩn — Điều 3 với 05 điều kiện tiên quyết (ngành nghề kinh doanh BĐS; vốn CSH ≥20% TVĐT dự án <20 ha, ≥15% dự án ≥20 ha; không bị cấm KD BĐS; không giải thể/thu hồi GCN/truy cứu TNHS; đất đai); bảng gộp Phần A (Đạt/Không đạt) + Phần B thang 100 (I.30: kinh nghiệm 15 giữ 4 loại dự án + nhân sự 15, bỏ diễn đạt "công trình HTKT tương tự"; II.40: vốn CSH 10 nhị phân, bảo đảm đủ nguồn vốn 5, vốn vay 10, kế hoạch bố trí vốn 5, kế hoạch thu hút đầu tư 10 với quỹ đất DNNVV/công nghệ cao/khởi nghiệp; III.15: HTKT 6 kèm 6 hạng mục theo SXD, đấu nối 2, GPMB-TĐC 2, nhà ở lao động 1, tiến độ 4 mốc 24/36 tháng; IV.15: môi trường theo SNNMT, trừ 1,5đ và 0,75đ mỗi nội dung thiếu); nội dung bộ STC KHÔNG tiếp thu (NPV/IRR, chỉ tính kinh nghiệm KCN/CCN, bỏ nhân sự, mốc 30 tháng) kèm lý do Điều 12 NĐ 32/2024.
- **Thể thức chốt mới**: Quyết định do **CHỦ TỊCH Hội đồng ban hành trực tiếp** (không "TM. HỘI ĐỒNG"), theo đúng QĐ 2778/QĐ-HĐ 10/8/2026 đã ban hành; các dòng "(Kèm theo... của Chủ tịch Hội đồng...)".
- **Quy trình thay thế QĐ đã ban hành** (Tân Nguyên): Tờ trình đề nghị thay thế QĐ 2778/QĐ-HĐ với thân 3 đoạn (quá trình cũ - lý do - đề nghị); Điều 3 QĐ mới có câu thay thế; **Phụ lục tiếp thu ý kiến gộp vào Tờ trình** thay Báo cáo riêng.
- **`vi-du-thuc-te/`**: 05 file 18/8/2026 — 02 Dự thảo QĐ (Tân Nguyên 28 trang có điều khoản thay thế; Mông Sơn 28 trang), 02 Tờ trình kèm Phụ lục tiếp thu, 01 Phân tích so sánh bộ tiêu chí.
- `references/06`, `SKILL.md`: chỉ dẫn sang reference 27; description bổ sung từ khóa.
- Số văn bản đã GATE trong kỳ: VB 4779/SCT-CN 07/8; SXD 5169 + SNNMT 7696 + xã Bảo Ái 1278 (11/8); CA tỉnh 2279/ANKT-Đ1 14/8 (số viết tay — đối chiếu bản giấy); QĐ 2778/QĐ-HĐ 10/8/2026; TTr 4784/TTr-SCT 07/8.

## v1.19.0 — 15/8/2026: gộp PR #14 (soạn 07/8/2026) — QĐ 2736 thành lập Hội đồng lựa chọn CĐT CCN Mông Sơn + TB 831 CCN Cam Đường 1 nhận 01 hồ sơ CĐT

(Nhánh PR #14 tạo 07/8 song song với chuỗi v1.16.0-v1.18.2 trên main; nội dung dưới đây là phần riêng của PR, gộp vào main ngày 15/8/2026. Lưu ý: reference 26 mục C ghi QĐ 2736 và TB 831 ngày 07/8 - bản GATE file gốc trong PR này ghi 06/8/2026; khi trích dẫn chính thức dùng ngày trên bản gốc PDF trong van-ban-goc/.)

Bạn cung cấp 02 file PDF bản scan. Đã GATE file gốc trên đĩa:

| Văn bản | Số, ngày | Cơ quan | Người ký |
|---|---|---|---|
| QĐ thành lập Hội đồng đánh giá lựa chọn CĐT + Tổ giúp việc CCN Mông Sơn | **2736/QĐ-UBND, 06/8/2026** | UBND tỉnh Lào Cai | Chủ tịch **Nguyễn Tuấn Anh** (theo Tờ trình 4534/TTr-SCT 29/7/2026; Lưu VT, KT (T.Q.Hùng)) |
| TB kết quả tiếp nhận hồ sơ đề nghị làm CĐT hạ tầng CCN Cam Đường 1 | **831/TB-UBND, 06/8/2026** | UBND phường Cam Đường | Chủ tịch **Nguyễn Xuân Nhẫn** |

- `references/06`: cơ cấu Hội đồng + Tổ giúp việc cập nhật theo **mẫu hiện hành QĐ 2736 (CCN Mông Sơn, xã Bảo Ái)** — đầy đủ họ tên chức danh 9 thành viên Hội đồng + 10 thành viên Tổ giúp việc; **bảng so sánh 5 điểm khác mẫu Bảo Minh cũ** (Giám đốc SCT làm Phó Chủ tịch Thường trực thay Phó Giám đốc; Thư ký là Trưởng phòng QLCN; Chủ tịch UBND xã thay Phó Chủ tịch; Tổ giúp việc có 02 Tổ phó; các Phó Chủ tịch HĐ dùng con dấu cơ quan mình); ghi chú tiệm cận NĐ 303/2026.
- `references/14`: dòng Mông Sơn (TT 3 nhóm 5 CCN đã có NĐT) gắn QĐ 2736; thêm mục cập nhật 8/2026 CCN Cam Đường 1 — đợt tiếp nhận theo TB 711/TB-UBND 22/7/2026 (22/7 - 17h00 05/8/2026), kết quả **01 hồ sơ duy nhất của Công ty CP 289 Trường Sơn** (GCN ĐKDN 0106028855, phường Nghĩa Đô, TP Hà Nội) đề nghị làm CĐT hạ tầng **giai đoạn 1 — 11,36 ha**; bước tiếp theo UBND phường lập hồ sơ gửi SCT thẩm định theo Đ.10 NĐ 32/2024.
- `references/25`: chú thích cập nhật sau kỳ báo cáo 05/8/2026 cho Mông Sơn + Cam Đường 1.
- `SKILL.md`: mục I.3 + bảng reference 06/14 + từ khóa description.
- `van-ban-goc/`: lưu 02 bản gốc `QD-2736-2026-HD-lua-chon-CDT-CCN-Mong-Son.pdf`, `TB-831-2026-UBND-Cam-Duong-tiep-nhan-ho-so-CCN-Cam-Duong-1.pdf`.
- Website congnghieplaocai.vn đã cập nhật song song (repo ccn-laocai, SW v67).

## v1.18.2 — 07/8/2026: đính chính mục I.2 Báo cáo gửi UBND tỉnh — 23 cụm = 16 UBND xã + 07 doanh nghiệp

- Mục I.2 báo cáo viết lại theo chốt của Bạn: "23 cụm đã thành lập, đang hoạt động, gồm 16 cụm do UBND cấp xã quản lý (hạ tầng đầu tư từ ngân sách nhà nước) và 07 cụm do doanh nghiệp làm chủ đầu tư hạ tầng"; các cụm thành lập mới trình bày riêng (09 đang thẩm định; 07 đang hoàn thiện hồ sơ; còn lại kêu gọi).
- Reference 26 mục B.2: bổ sung cảnh báo HAI CON SỐ 23 KHÁC NGHĨA (23 "đã có nhà đầu tư" trong tin Zalo ≠ 23 "đã thành lập" = 16+7 trong văn bản chính thức) — văn bản chính thức dùng cách 16+7.
- `vi-du-thuc-te/`: thay file báo cáo bản cuối.

## v1.18.1 — 07/8/2026: viết lại Báo cáo gửi UBND tỉnh theo khuôn thống nhất + 2 đính chính của Bạn

- Bản BC-SCT gửi UBND tỉnh viết lại toàn bộ theo khuôn hành chính thống nhất, 4 trang: mục II tái cấu trúc theo 4 nhóm tiến độ (04 cụm đã có Hội đồng → 03 cụm đang lấy ý kiến ghi rõ x/06 cơ quan → 07 cụm tiếp nhận/hoàn thiện hồ sơ → 03 cụm chuẩn bị quy hoạch, hạ tầng); mục IV gom đủ 07 cụm doanh nghiệp làm CĐT theo cùng khuôn (địa điểm - quy mô - TMĐT - mốc - tiến độ - vướng mắc, bổ sung Bảo Minh); mục V nhiệm vụ 4 điểm; mục VI kiến nghị 5 điểm; khối ký trọn trang cuối (đã nén spacing after 120→80 để hết gãy trang).
- ĐÍNH CHÍNH (ghi vào ref 26): (1) CCN Phú Thịnh 6 — vướng mắc ĐÃ THÁO GỠ XONG, NĐT đã nộp hồ sơ, phường Văn Phú đang bước Thông báo tiếp nhận (không viết "đang vướng mắc" nữa); (2) CCN Đầm Hồng di dời sang CCN Âu Lâu, KHÔNG liên quan Phú Thịnh 4 — cấm đưa nội dung "Phú Thịnh 4 gắn di dời Đầm Hồng" vào báo cáo.
- `vi-du-thuc-te/`: thay file báo cáo bằng bản viết lại.

## v1.18.0 — 07/8/2026: Báo cáo BC-SCT chính thức gửi UBND tỉnh (chuyển từ bản theo dõi nội bộ)

- `vi-du-thuc-te/`: thêm `2026.08.07. Báo cáo tình hình, tiến độ phát triển CCN, KCN trên địa bàn tỉnh (gửi UBND tỉnh).docx` — dựng Chế độ B từ mẫu thật vbhc-vn (bao-cao-ccn-gui-bct-ban-chuan-nguoi-dung.docx), giữ nguyên header 2 Line + khối ký PGĐ Nguyễn Đình Chiến; 6 mục I-VI, kết bằng Đề xuất, kiến nghị 5 điểm với UBND tỉnh; nơi nhận Như trên/TT. Tỉnh ủy (b/c)/02 BQL (p/h)/Lưu VT CN(Trung); m³ superscript; QA render 5/5 trang.
- Quy tắc chuyển thể ghi nhận tại reference 26 mục H.6: bản nội bộ → bản gửi UBND tỉnh phải đổi giọng ("Phòng" → "Sở"; "chưa phát hành ý kiến/tồn đọng" → "đang tham gia ý kiến"), bỏ mục "cần làm rõ" nội bộ, thay bằng kiến nghị.

## v1.17.2 — 07/8/2026: hoàn thiện TMĐT phụ lục CCN — bổ sung Bảo Minh 500 tỷ

- Phụ lục CCN: điền TMĐT CCN Bảo Minh = 500 tỷ đồng (Báo cáo đầu tư 14/10/2025, vốn CSH 75 tỷ = 15% + BIDV cam kết 425 tỷ; nguồn case study reference 05/07; ghi chú đối chiếu bản gốc QĐ 1397/QĐ-UBND 25/4/2026). Nhóm cụm đã thành lập tổng hợp được 1.360,01 tỷ (02/07 cụm có CĐT); tổng cột TMĐT toàn phụ lục 25.714,01 tỷ. 05 cụm còn lại (Minh Quân, Phú Thịnh 1, 2, 3, Y Can) gắn ghi chú "TMĐT: bổ sung theo QĐ chấp thuận CTĐT (hồ sơ gốc)" và để trống — quy tắc KHÔNG tạm tính theo suất vốn để tránh lẫn số liệu pháp lý.
- Reference 26 mục B: cập nhật khối TMĐT CCN + quy tắc số tham khảo lịch sử không đưa vào cột (Bản Phung 242 tỷ hồ sơ đã rút; An Thịnh 350 tỷ/30 ha hồ sơ liên danh FDI giai đoạn trước).
- `vi-du-thuc-te/`: thay file phụ lục CCN bản hoàn thiện.

## v1.17.1 — 07/8/2026: bản Word chuyển thể Bảng theo dõi tiến độ

- `vi-du-thuc-te/`: thêm `2026.08.07. Báo cáo theo dõi tiến độ CCN, KCN (cập nhật đến 07.8.2026).docx` — chuyển thể toàn bộ bảng theo dõi thành văn xuôi 4 mục (13 mục CCN; 7 mục KCN mở đầu bằng Phú Xuân/Phú Xuân 1 sau QĐ 129+130/QĐ-BQL; 07 CCN doanh nghiệp làm CĐT; nội dung cần làm rõ), thể thức trùng bản Nhiệm vụ tuần.
- Reference 26 mục H: đăng ký sản phẩm thứ 5; chốt bộ sản phẩm chuẩn hằng tuần = bảng Excel + bản Word chuyển thể + tin Zalo.

## v1.17.0 — 07/8/2026 (tối): KCN Phú Xuân + Phú Xuân 1 được phê duyệt Điều chỉnh cục bộ QHPK (QĐ 129 + 130/QĐ-BQL ngày 06/8/2026)

Bạn cung cấp 02 bản scan có dấu; đã GATE file gốc: QĐ 129/QĐ-BQL (Phú Xuân, 300 ha) và QĐ 130/QĐ-BQL (Phú Xuân 1, 200 ha) cùng ngày 06/8/2026 của BQL Khu kinh tế tỉnh, Trưởng ban Vương Trinh Quốc ký; căn cứ Tờ trình 32.7 + 31.7/TTr-CNLL ngày 31/7/2026 của Công ty CP công nghiệp Linh Linh và Báo cáo thẩm định 39 + 40/BC-QHXD ngày 06/8/2026.

- `references/26` mục C.13 (mới): tóm tắt nội dung then chốt 02 QĐ — Phú Xuân: đất SXCN giảm 7,73 ha còn 175,48 ha; XLNT tập trung CHUNG 02 KCN 45.000 m3/ngđ đặt tại Phú Xuân (cột A QCVN 40:2025/BTNMT); gộp còn 01 TBA 110kV 2x63MVA (khớp phương án Sở 4607/SCT-NL). Phú Xuân 1: đất SXCN TĂNG 8,22 ha lên 126,98 ha (63,49%); bỏ XLNT; Trạm cấp nước sạch + nhà máy nước 70.000 m3/ngđ cấp cho 02 KCN và dân cư; dải cây xanh IC17 - ĐT.152. Ghi rõ chuỗi căn cứ nền (QĐ 94/95/QĐ-BQL 18/6/2026; QĐ 880/881/QĐ-UBND 15/6/2026 xã Gia Phú; QĐ 2031/QĐ-UBND 10/6/2026) và bảng văn bản viện dẫn cố định.
- `van-ban-goc/`: lưu 02 file QD-129-QD-BQL và QD-130-QD-BQL (bản scan có dấu).
- `vi-du-thuc-te/`: cập nhật 03 file kỳ 07/8 (bảng theo dõi: 02 dòng Phú Xuân/Phú Xuân 1 chuyển trạng thái "ĐÃ CÓ KẾT QUẢ"; phụ lục KCN: cột tiến độ 02 dòng; nhiệm vụ tuần 10.8-16.8: gạch đầu dòng mục Khu công nghiệp).

## v1.16.1 — 07/8/2026 (chiều): bổ sung cột Tổng mức đầu tư vào 02 phụ lục thu hút đầu tư

- 02 phụ lục KCN/CCN nâng lên bảng 8 cột (thêm "Tổng mức đầu tư (tỷ đồng)" sau cột Diện tích, có SUM nhóm + tổng): KCN tổng hợp 38.350,01 tỷ cho 14/21 khu (05 KCN mới theo QĐ CTĐT = 13.990,01 tỷ, báo cáo dùng 13.989 tỷ theo ref 15; 08 KCN kêu gọi theo QĐ 1382 = 24.360 tỷ; Lục Yên và các KCN hiện hữu chưa có số liệu); CCN 37 cụm giai đoạn 2026-2030 = 24.354 tỷ (ref 14) + Thống Nhất 1 = 860,008 tỷ (ref 23).
- CCN Gia Hội điền 50 ha/600 tỷ theo BC 18/6/2026 → tổng diện tích 56 CCN thay đổi 3.002,81 → 3.052,81 ha (đã sửa đồng bộ reference 26 mục B, khối tổng hợp phụ lục và tin Zalo).
- Tin Zalo báo cáo GĐ bổ sung vốn: KCN "1.255,29 ha, tổng vốn đăng ký 13.989 tỷ đồng" + "09 KCN kêu gọi ~24.360 tỷ"; CCN "37 cụm giai đoạn 2026-2030 ~24.354 tỷ đồng".
- Reference 26: mục B thêm khối "Tổng mức đầu tư" + danh sách thiếu cần Bạn bổ sung tài liệu (TMĐT KCN hiện hữu, Trấn Yên/Viglacera, Lục Yên; QĐ CTĐT 06 CCN đã có CĐT); mục D cập nhật cấu trúc 8 cột.
- `vi-du-thuc-te/`: thay 02 file phụ lục bằng bản 8 cột.

## v1.16.0 — 07/8/2026: reference 26 — kỳ cập nhật 07/8/2026 + chuẩn hóa phụ lục thu hút đầu tư theo mẫu năng lượng + báo cáo Zalo thứ 6 hằng tuần

Phiên 07/8/2026: Bạn cung cấp Sổ văn bản đến/đi kết xuất 07/8/2026, bộ theo dõi bản 03/8 và mẫu Phụ lục dự án năng lượng (Phòng QLNL). GĐ Sở Hoàng Chí Hiền chỉ đạo qua Zalo: Phòng QLCN tổng hợp báo cáo thu hút dự án KCN, CCN tương tự mảng năng lượng, báo cáo THỨ 6 HẰNG TUẦN.

- **Mới `references/26-ky-cap-nhat-07-8-2026.md`**: (A) chỉ đạo + mẫu tin Zalo chuẩn văn phong QLNL, quy tắc soạn kỳ sau, hai cách đếm 23/56 và 16/56; (B) số liệu tổng hợp chuẩn 21 KCN 5.677,47 ha (bảng 6 nhóm + tên NĐT 5 KCN mới kèm số QĐ) và 56 CCN 3.002,81 ha (bảng 4 nhóm; sửa lỗi Yên Thế 39.397→39,97 ha); (C) 13 diễn biến 30/7-07/8 đã GATE từ sổ văn bản: Yên Hợp 2 họp chấm điểm (4760/GM-HĐ 07/8, GĐ ký), Tân Nguyên đủ 5 ý kiến + BC tiếp thu 4764/BC-SCT 07/8, Mông Sơn có Hội đồng (2736/QĐ-UBND 07/8), Hưng Khánh 4/6 ý kiến, Cam Đường 1 (TB 831 07/8), Phú Thịnh 1 Hội đồng GPMT (678/QĐ-SNNMT 06/8), Phú Thịnh 6 vướng mắc lần 2 (443/BC-UBND 04/8), Tân Hợp mới phát sinh (4936/SXD-PTĐT 04/8), triển khai NĐ 303 (4679/SCT-CN 04/8 + sao y 839/SY-VPUBND 05/8), họp KCN (410/GM-UBND 04/8), Tằng Loỏng 2 văn bản SCT-KH 03/8, Võ Lao 7493/SNNMT-CCMT 06/8, danh sách 4 việc tồn đọng; (D) cấu trúc chuẩn phụ lục thu hút đầu tư 7 cột theo mẫu năng lượng (khối tổng hợp + công thức SUM nhóm + TEXT nối chuỗi tự cập nhật); (E) 6 cảnh báo số liệu vênh (6 CCN 2 diện tích; TB 831 chưa rõ cơ quan; VB 4830/CAT-PA04 chưa rõ cụm; Cam Đường 200/196,3 ha + 2 cách ghi tên Lê Premium; địa danh Đông An); (F) quy trình cập nhật thứ 6 hằng tuần 5 bước; (G) bảng 21 văn bản viện dẫn cố định phát sinh trong kỳ; (H) danh mục 4 file sản phẩm.
- `vi-du-thuc-te/`: lưu 04 file gốc kỳ 07/8/2026 (theo dõi tiến độ 5 sheet — thêm dòng CCN Tân Hợp; 02 phụ lục thu hút đầu tư KCN/CCN cấu trúc mới; nhiệm vụ tuần 10.8-16.8.2026) + đăng ký case trong README.
- `SKILL.md`: mục I.8 + bảng reference bổ sung reference 26.
- Lưu ý kế thừa: reference 26 MỚI HƠN reference 17 (20/7) và 25 (31/7) về tiến độ CCN/danh mục thu hút đầu tư; số liệu SXKD/GPMB/lấp đầy chi tiết vẫn theo reference 25.

## v1.15.0 — 05/8/2026: reference 25 — Báo cáo KCN/CCN họp UBND tỉnh 05/8/2026 (số liệu chốt 31/7/2026)

Bạn hoàn thiện và cung cấp bản chuẩn 02 văn bản ngày 05/8/2026: Báo cáo Sở Công Thương gửi UBND tỉnh về tình hình phát triển KCN, CCN (họp theo Giấy mời 410/GM-UBND 04/8/2026 + VB 1309/VPUBND-KT 31/7/2026; PGĐ Nguyễn Đình Chiến ký, CN(Trung)) và Bài phát biểu của Giám đốc Sở tại cuộc họp (chủ trì: Chủ tịch UBND tỉnh Nguyễn Tuấn Anh; dự: PCT Nguyễn Thành Sinh).

- **Mới `references/25-bc-kcn-ccn-hop-ubnd-05-8-2026.md`**: khung 08 KCN do BQL các KCN tỉnh quản lý (2.254 ha, bảng vị trí/hiện trạng + phân biệt CCN cùng địa bàn); thu hút đầu tư đến 31/7/2026 (93 dự án = 75 DDI + 18 FDI, 15.360,36 tỷ, lấp đầy 90,74%: Phía Nam 91,54% - Minh Quân 91,94% - Âu Lâu 84,15%); SXKD 7 tháng (GTSXCN 5.199,827 tỷ; XK 209,737 triệu USD; NSNN 99,796 tỷ; 6.835 lao động); GPMB 04 KCN (880,84 ha đủ điều kiện; 510,43 ha hết 2025; 51,6 ha 7 tháng 2026; mục tiêu 147,31 ha/227,45 ha sạch; Trấn Yên - Viglacera 107,9/254,59 ha, giải ngân 220 tỷ); QH phân khu (QĐ 161/QĐ-BQLCKCN 12/6/2026; mốc tháng 8-9/2026 và 20/10/2026); bảng 09 dự án vốn NSNN 2.103,161 tỷ/trung hạn 664,753 tỷ (QĐ 767/QĐ-UBND 23/3/2026 — phê duyệt tháng 9, khởi công tháng 12/2026); XLNT 4 trạm (hạn hợp đồng 2027-2028 → chỉ tiêu 100% năm 2026 khó hoàn thành); vi phạm theo Tổ công tác QĐ 1186/QĐ-UBND (37 đầu tư, 17 đất đai, 14 môi trường, 43+23+26 xây dựng, 16 PCCC; VB 730/BQLCKCN-NV 10/6/2026; cơ chế NQ 170/2024/QH15 + NQ 29/2026/QH16); 04 KCN chưa thành lập (1.200 ha/14.400 tỷ; QĐ 2573/QĐ-UBND 27/7/2026; QĐ 536/QĐ-UBND 31/7/2026 của UBND xã Việt Hồng); CCN cập nhật (Bảo Minh 60 ha thành lập 3/2026; Thống Nhất 1 khởi công 07/5; **Phú Thịnh 3 khởi công 16/7/2026**; 05 CCN lựa chọn CĐT gồm An Thịnh; lấy ý kiến Báo Đáp - Bắc Văn Yên - Đông An; hướng dẫn xã Bản Phiệt 1 - Phú Thịnh 4 - Phú Thịnh 6); vai trò SCT; 5 khó khăn + 5 kiến nghị; lưu ý nghiệp vụ (12 KCN toàn tỉnh ≠ 08 KCN phạm vi BQL; 90,74% chỉ tính 03 KCN hoạt động; các mẫu số GPMB khác nhau).
- `references/17`: gắn cờ trỏ sang reference 25 cho số liệu mới hơn; bổ sung mốc CCN Phú Thịnh 3 khởi công 16/7/2026.
- `SKILL.md`: mục I.8 + bảng reference bổ sung reference 25.
- `vi-du-thuc-te/`: lưu file gốc `2026.08.05-bao-cao-kcn-ccn-hop-ubnd-tinh.docx` + đăng ký case trong README.

## v1.14.0 — 04/8/2026: KCN Cam Đường đã có QĐ chấp thuận CTĐT — nâng tổng 12 KCN

Bạn cung cấp bản scan QĐ chấp thuận CTĐT đồng thời chấp thuận nhà đầu tư KCN Cam Đường. Đã GATE: OCR file gốc xác minh **số 2548/QĐ-UBND, ngày 23/7/2026, Chủ tịch UBND tỉnh Nguyễn Tuấn Anh ký** (cấp lần đầu 23/7/2026).

- `references/15`: thêm mục VI — bảng chi tiết KCN Cam Đường (196,3 ha, phường Cam Đường; NĐT Công ty CP đầu tư Lê Premium, GCN ĐKDN 4601571012 Thái Nguyên, TGĐ Lê Đăng Khoa; tổng vốn 1.996 tỷ = 300 tỷ vốn góp 15% + 1.696 tỷ vay 85%; 50 năm; tiến độ 51 tháng QIII/2026-QIV/2030, GĐ1 90 ha/GĐ2 106,3 ha; KCN sinh thái; căn cứ KL 320-KL/TU 15/7/2026, NQ 731-NQ/ĐU 13/7/2026, BC thẩm định 237/BC-BQL 22/7/2026; 99 mốc múi 3 + 99 mốc múi 6); mục I cập nhật tổng **12 KCN**, 05 KCN mới **1.255,29 ha/13.989 tỷ đồng**; mục lưu ý đổi thành VII, bổ sung QĐ 2548 do Chủ tịch UBND tỉnh ký; V-bis chuyển Cam Đường từ "đang trình" sang "đã có QĐ".
- `references/12`: chuyển Cam Đường từ bảng "quy hoạch còn lại" lên bảng "KCN mới được chấp thuận" (200 ha QH / 196,3 ha chấp thuận); tổng 12 KCN đến 23/7/2026.
- `references/17`: mục IV cập nhật trạng thái Cam Đường ✅ đã có QĐ 2548.
- `SKILL.md`: mục I.8 và bảng reference 15/17 cập nhật tương ứng.
- Số liệu đã dùng thống nhất trong "2026.08.05. Báo cáo tình hình triển khai các khu công nghiệp trên địa bàn tỉnh" (Mục I.2: 12 KCN; 05 KCN mới 1.255,29 ha/13.989 tỷ).

## v1.12.0 — 28/7/2026: bổ sung reference 23 — hồ sơ pháp lý gốc CCN Thống Nhất 1; SỬA LỖI tổng mức đầu tư 485 tỷ → 860 tỷ

Bạn cung cấp 04 file PDF bản scan có dấu. Đã GATE file gốc trên đĩa (3/4 file không có lớp text, phải render ảnh soi từng trang then chốt):

| Văn bản | Số, ngày | Cơ quan | Người ký |
|---|---|---|---|
| Thành lập CCN Thống Nhất 1 | **298/QĐ-UBND, 20/02/2025** | UBND tỉnh Lào Cai | Chủ tịch **Trịnh Xuân Trường** |
| Chấp thuận CTĐT đồng thời chấp thuận nhà đầu tư | **630/QĐ-UBND, 06/3/2025** (sao y ký số 07/3/2025) | UBND tỉnh Lào Cai | Chủ tịch **Trịnh Xuân Trường** |
| CTĐT đường IC18 – CCN Thống Nhất 1 | **1955/QĐ-UBND, 19/6/2025** | UBND tỉnh Lào Cai | Chủ tịch **Trịnh Xuân Trường** |
| Phê duyệt QHCT 1/500 | **1311/QĐ-UBND, 23/6/2025** | UBND **thành phố** Lào Cai | Chủ tịch **Nguyễn Quốc Huy** |

### Sửa lỗi số liệu (quan trọng)

- **Tổng mức đầu tư CCN Thống Nhất 1: 485 tỷ đồng là SAI.** Bản gốc QĐ 298 và QĐ 630 đều ghi **860.008.000.000 đồng**, có bảng chi tiết 6 khoản chi phí và cơ cấu vốn CSH 15% / vay 85%. Đã sửa tại `references/08-dieu-kien-khoi-cong.md` (case study khởi công) và `vi-du-thuc-te/README.md`.
- Chuẩn hoá cách dùng **74,95 ha** (pháp lý: QĐ thành lập, CTĐT, QHCT) — **75 ha** (làm tròn theo Phụ lục III QĐ 525) — **74,97 ha** (GPMB thực hiện theo báo cáo tiến độ). Không lẫn ba con số trong cùng bảng mà không chú thích.
- **Chốt dứt điểm QĐ 1955/QĐ-UBND ngày 19/6/2025** bằng bản gốc scan (KH 134/KH-UBND ghi 19/6/2026 là lỗi đánh máy). Cờ đỏ nêu tại v1.9.0 và tạm xử lý tại reference 22 nay đóng hoàn toàn.

### Thêm mới

- `references/23-ccn-thong-nhat-1-ho-so-goc.md`: 6 mục A-F — (A) QĐ thành lập 298 với chuỗi hồ sơ dẫn đến quyết định (TTr 09/TTr-UBND 13/01/2025 của UBND TP; TB 11/TB-HĐ 17/02/2025 của Hội đồng chấm điểm; BC thẩm định 39/BC-SCT 18/02/2025), TMĐT và cơ cấu vốn, tiến độ, mục tiêu lấp đầy 50-85-100%, điều khoản 12 tháng không triển khai; (B) QĐ CTĐT 630 — mô hình CCN sinh thái, mã ngành 6810, thời gian hoạt động đến 01/11/2073, ràng buộc khu vực dự trữ khoáng sản quốc gia (QĐ 1277/QĐ-TTg, NĐ 51/2021 sửa bởi NĐ 10/2025, cấm san cos dưới 0m), 27 mốc tọa độ VN2000 múi 3 và múi 6; (C) QHCT 1/500 — bảng sử dụng đất tổng 749.504,1 m² (đất CN 516.130,3 m², 4 lô A-D, 35 thửa; DV 14.278,5; HTKT 22.548,4; CX 96.919,8; giao thông 99.627,2), chỉ tiêu đối chiếu quy chuẩn, lao động 3.747 người, XLNT 3.000 m³/ngđ tại HTKT-1 đạt cột A, cấp điện từ TBA 110kV Nam TP Lào Cai, trục T1 Bnền 35m và T2 Bnền 25m, rác 27 tấn/ngày; (D) đường IC18 — 2,6 km, 4 làn, nhóm B, 210.000 triệu, CĐT Ban QLDA ĐTXD Công trình giao thông tỉnh, 2026-2028, kèm căn cứ TB 4612-TB/TU 05/6/2025 và NQ 48/NQ-HĐND 06/6/2025; (E) bảng tổng hợp nhanh dùng khi soạn văn bản; (F) 5 cảnh báo nghiệp vụ.
- SKILL.md: thêm nghiệp vụ 11 (tra hồ sơ pháp lý gốc của CCN cụ thể), thêm dòng reference 23 vào bảng tra, bổ sung từ khoá; rút gọn description còn 984 ký tự.

### Lưu ý địa danh và thẩm quyền

Cả 04 quyết định ghi "xã Thống Nhất, thành phố Lào Cai" (địa danh trước 01/7/2025). Văn bản mới ghi **xã Gia Phú, tỉnh Lào Cai**; khi viện dẫn nguyên trích yếu thì giữ nguyên tên cũ. QHCT 1/500 do UBND thành phố Lào Cai phê duyệt — sau khi bỏ cấp huyện, không mặc định UBND xã Gia Phú kế thừa thẩm quyền điều chỉnh, phải rà theo Luật Xây dựng 135/2025 và phân cấp hiện hành.

## v1.11.0 — 27/7/2026: bổ sung 02 công văn triển khai NĐ 178/2026 (CV 8388/BTC-QLCS + CV 7103/UBND-TH)

Bạn cung cấp 2 file PDF. Đã GATE file gốc trên đĩa:

| | CV Bộ Tài chính | CV UBND tỉnh Lào Cai |
|---|---|---|
| Số, ngày | 8388/BTC-QLCS, 19/6/2026 | 7103/UBND-TH, 10/7/2026 |
| Người ký | KT. Bộ trưởng — Thứ trưởng **Tạ Anh Tuấn** | KT. Chủ tịch — Phó Chủ tịch **Ngô Hạnh Phúc** |
| Ghi chú | Scan 4 trang, chữ ký số BTC 19/06/2026, Lưu VT, QLCS | Lưu VT, TH(Dũng); bản render context TRỐNG số/ngày — đọc từ đĩa mới ra 7103 — 10/7/2026 (đúng kịch bản vbhc-pdf-reader-vn) |

### Nội dung cập nhật

- **Ref 18 thêm mục J** (J.1 CV 8388, J.2 CV 7103): bảng phân công bộ quản lý chuyên ngành danh mục TSKCHT (⚠️ CCN + hạ tầng thương mại → Bộ Công Thương, nhưng KCN/KKT/KCX → **Bộ Tài chính**, đầu mối Cục Đầu tư nước ngoài); bảng phân công sở chuyên ngành tại Lào Cai (SCT chủ trì CCN + hạ tầng thương mại; BQL KKT/BQL các KCN chủ trì KKT, KCN); 5 trách nhiệm SCT (a-đ mục 2 CV 7103); vai trò UBND xã, Thanh tra tỉnh, Sở Tài chính.
- **Bảng mốc thời hạn mục H** thêm chế độ báo cáo theo CV 7103: 6 tháng trước 05/7 gửi STC (STC báo cáo UBND tỉnh trước 10/7); năm trước 15/12 (STC trước 20/12); **riêng 2026 chỉ làm báo cáo năm**.
- **Lộ trình mục I**: bước 1 (tham mưu văn bản chỉ đạo của tỉnh) đánh dấu ĐÃ HOÀN THÀNH bằng CV 7103; thêm bước 7 chuẩn bị báo cáo năm 2026 trước 15/12 + rà soát VBQPPL/TTHC.
- **van-ban-goc** thêm: `CV-8388-BTC-QLCS-19-6-2026-trien-khai-ND178.pdf`, `CV-7103-UBND-TH-10-7-2026-trien-khai-ND178.pdf` + bản TEXT.txt.
- **SKILL.md**: mục 9 và mục khung pháp lý số 7 bổ sung 2 công văn triển khai; description thêm từ khóa CV 8388 BTC, CV 7103 UBND (993 ký tự).

## v1.10.0 — 26/7/2026: ref 22 — vốn đầu tư công trung hạn 2026-2030 cho KCN/CCN (QĐ 2390/QĐ-UBND)

Bạn cung cấp hồ sơ kế hoạch đầu tư công trung hạn giai đoạn 2026-2030 (bản .doc dự thảo, bản PDF đã ký, 05 biểu PDF và file Excel gốc). Đã GATE bản PDF và chưng cất phần KCN/CCN thành **reference 22 mới**.

### Định danh đã kiểm chứng qua GATE PDF

| | Nội dung |
|---|---|
| Số, ngày | **2390/QĐ-UBND, ngày 09/7/2026** |
| Cơ quan, người ký | UBND tỉnh Lào Cai — TM. UBND — CHỦ TỊCH — **Nguyễn Tuấn Anh** |
| Căn cứ HĐND | **NQ 25/NQ-HĐND ngày 29/6/2026**; NQ 51/NQ-HĐND ngày 09/12/2025; Tờ trình 536/TTr-STC ngày 19/6/2026 |

### 🔴 BẪY ĐỌC FILE lặp lại lần thứ hai

Bản `.doc` lưu hành nội bộ là **dự thảo trình ký**, ô số và ngày TRỐNG ("Số: /QĐ-UBND … ngày tháng năm 2026"). Nếu viện dẫn từ bản .doc thì không có số văn bản; nếu đoán số thì vi phạm nguyên tắc bất biến. Chỉ `pdftotext -layout` trên bản PDF đã ký mới ra số 2390 và ngày 09/7/2026. Đây đúng kịch bản `vbhc-pdf-reader-vn` sinh ra để chặn — lần trước xảy ra với KH 134/KH-UBND (CHANGELOG v1.9.0). Đã ghi cảnh báo vào ref 22 mục I và mục VII.

### ✅ GIẢI QUYẾT CỜ ĐỎ tồn từ v1.9.0 — QĐ 1955/QĐ-UBND

v1.9.0 nêu cờ đỏ: KH 134/KH-UBND ban hành 26/3/2026 nhưng viện dẫn "QĐ số 1955/QĐ-UBND **ngày 19/6/2026**" — sau ngày ban hành 3 tháng, nghi lỗi đánh máy, tạm cấm viện dẫn. Biểu 02.1 QĐ 2390 (dòng 22, dự án Đường kết nối từ nút giao IC18 đến CCN Thống Nhất 1, TMĐT 210.000 triệu) ghi rõ **1955/QĐ-UBND ngày 19/06/2025**.

→ Kết luận: **ngày đúng là 19/6/2025**; bản KH 134 ghi 2026 là lỗi đánh máy. Đã mở khoá viện dẫn, ghi vào ref 22 mục IV.B.

### Nội dung ref 22

- **Tổng mức và cơ cấu 05 nguồn** (Điều 1, Điều 2): tổng 57.157.900 triệu đồng, phân bổ chi tiết kỳ này 29.405.429, còn lại chưa phân bổ 27.752.471. Nhận định dùng được khi tham mưu: hơn 82,8% tổng nguồn là **tiền sử dụng đất** → vốn hạ tầng KCN/CCN phụ thuộc tiến độ đấu giá đất, là lập luận giải trình chậm tiến độ. Kèm 09 mức thứ tự ưu tiên phân bổ, lưu ý dự án khởi công mới đứng **cuối** (mức i).
- **Bảng KCN vùng Yên Bái cũ (BQL các KCN)** — 06 dự án chuyển tiếp, cộng 364.753 triệu: hạ tầng KCN Âu Lâu 70.031; HTKT KCN Minh Quân 43.000; HTKT KCN phía Nam 126.722; chỉnh trang KCN phía Nam 30.000; XLNT tập trung KCN Âu Lâu 45.000; XLNT tập trung KCN Minh Quân 50.000. Đủ TMĐT, lũy kế đến 2025, tách XDCB / tiền SDĐ, số-ngày QĐ đầu tư từng dự án.
- **KCN Tằng Loỏng**: XLNT giai đoạn 2 (10.000), đường gom nước thải (1.265), khu TĐC Hợp Xuân + khu B (15.491); cộng thêm đường T2 (20.000) và T12, T19 (50.000) từ **nguồn thu khoáng sản** — biểu 04.
- **Bảng CCN chuyển tiếp** — 10 dự án, cộng 324.374 triệu: CCN Yên Hợp giai đoạn I 30.000 và QHCT CCN Yên Hợp 2.423 (**đều ghi xã Xuân Ái — khớp dữ liệu đã chốt**), CCN Bắc Văn Yên 5.000, mở rộng CCN Âu Lâu 40.000, hạ tầng CCN Yên Thế 500, đường tránh Yên Thế đoạn CCN 65.145, đường trục CCN Phú Thịnh 100.000, đường vào CCN Phố Ràng 2.306, tiểu dự án GPMB Khu-cụm công nghiệp 70.000, quỹ đất TĐC CCN Phú Thịnh 1-2-3 9.000.
- **Dự án khởi công mới (biểu 02.1)**: mục II "Lĩnh vực Hạ tầng khu kinh tế, khu, cụm công nghiệp" 05 dự án, TMĐT 1.890.000, phân bổ 439.856 — trong đó **một QĐ 767/QĐ-UBND ngày 23/3/2026 phê duyệt CTĐT cho cả 03 dự án** hoàn thiện hạ tầng + GPMB KCN phía Nam / Minh Quân / Âu Lâu (mỗi dự án 100.000). Thêm 02 đường kết nối CCN Thống Nhất 1 (QL4E 130.000 theo QĐ 1693/QĐ-UBND 15/5/2026; IC18 210.000 theo QĐ 1955/QĐ-UBND 19/6/2025) và khu TĐC phục vụ GPMB các KCN 50.000 (QĐ 1967/QĐ-UBND 04/6/2026).
- **QHCT Khu vực sản xuất công nghiệp Thống Nhất** (QĐ 763/QĐ-UBND ngày 23/3/2026, phân bổ 109) — nhiệm vụ quy hoạch phục vụ di dời cơ sở trong Khu, cụm công nghiệp Đông Phố Mới và CCN Sơn Mãn để GPMB đường sắt Lào Cai – Hà Nội – Hải Phòng, nối tiếp nội dung ref 17.
- **Bảng tổng hợp vốn ngành**: cộng ≈1.475.992 triệu cho KCN/CCN (chưa tính 139.856 hạ tầng khu cửa khẩu Bản Vược). Đối chiếu NQ 34-NQ/TU (NSNN dự kiến 1.280 tỷ) — phần NSNN đã bố trí **vượt** dự kiến, kèm hướng dẫn nói rõ hai con số khác phạm vi để không bị bắt lỗi.
- **07 cảnh báo sử dụng**: không viết "đã được cấp vốn" mà viết "đã được bố trí trong kế hoạch đầu tư công trung hạn…"; kế hoạch có thể điều chỉnh giữa kỳ → hỏi Bạn; **cột "Địa điểm xây dựng" trong biểu có lỗi nhập liệu** (QHCT Thống Nhất ghi "Xã Bát Xát" trong khi khu vực Thống Nhất thuộc xã Gia Phú; nhiều dòng ghi chung "Tỉnh Lào Cai") → không dùng cột này xác định vị trí xã, tra ref 12 và 13; tên dự án giữ địa danh cũ; **phân biệt CCN Yên Hợp (12 ha, QĐ 2201/2024) với CCN Yên Hợp 1 và Yên Hợp 2 đang thẩm định** — QĐ 2390 chỉ bố trí vốn cho CCN Yên Hợp, cách ghi "(giai đoạn I)" trong biểu dễ gây nhầm.

### Thay đổi khác

- SKILL.md: thêm mục kích hoạt số 10 (tra vốn đầu tư công trung hạn cho KCN/CCN); thêm dòng ref 22 vào bảng mục IV; rút gọn `description` xuống 966/1024 ký tự và bổ sung từ khoá "QĐ 2390/2026 vốn đầu tư công trung hạn 2026-2030".
- `van-ban-goc/`: bổ sung **QD-2390-2026-KH-dau-tu-cong-trung-han-2026-2030.pdf** (bản đã ký, dùng để GATE lại khi cần tra 570 dòng biểu 02 và biểu 02.2 phân bổ 99 xã/phường).
- Liên kết chéo: nguồn thu khoáng sản → `qlks-sct-vn` ref 15; dự án cấp điện nông thôn do Sở Công Thương làm chủ đầu tư → `quy-hoach-ct-vn` ref 09.

## v1.9.0 — 25/7/2026: ref 19 qua GATE tài liệu gốc, phát hiện 3 nội dung gán sai cho NQ 34

Bạn cung cấp bản gốc NQ 34-NQ/TU và Kế hoạch 134/KH-UBND. Đã GATE cả hai và **viết lại toàn bộ ref 19**.

### Định danh đã kiểm chứng

| | NQ 34-NQ/TU | KH 134/KH-UBND |
|---|---|---|
| Cơ quan | Ban Thường vụ Tỉnh ủy Lào Cai | UBND tỉnh Lào Cai |
| Số, ngày | 34-NQ/TU, 27/12/2025 | 134/KH-UBND, 26/3/2026 |
| Người ký | T/M BAN THƯỜNG VỤ — PHÓ BÍ THƯ THƯỜNG TRỰC — **Hoàng Giang** | TM. UBND — KT. CHỦ TỊCH — PHÓ CHỦ TỊCH — **Nguyễn Thế Phước** |

### 🔴 LỖI NẶNG NHẤT: 3 nội dung bản cũ GÁN SAI cho NQ 34

Bản chưng cất cũ ghi NQ 34 có các mục tiêu "đến năm 2030 cơ cấu Công nghiệp - Xây dựng chiếm **45,3% GRDP**", "tăng trưởng GRDP bình quân **từ 11%/năm** trở lên", "đưa Lào Cai trở thành **tỉnh phát triển khá** trong vùng Trung du và Miền núi phía Bắc".

Rà toàn văn 5 trang NQ 34: các cụm **"45,3", "11%", "GRDP", "phát triển khá", "Trung du" KHÔNG xuất hiện ở bất kỳ trang nào**. NQ 34 chỉ nói "tăng trưởng kinh tế trên 10% năm 2026". Ba nội dung trên nhiều khả năng thuộc **Đề án 08** (được NQ 34 dẫn chiếu) hoặc NQ Đại hội Đảng bộ tỉnh. **Đã loại khỏi ref 19** kèm cảnh báo tuyệt đối không viện dẫn cùng NQ 34.

### 🔴 BẪY ĐỌC FILE: số và ngày KH 134 bị nuốt khi render

Khi nạp PDF Kế hoạch vào context, dòng số/ngày hiển thị **trống** ("Số: /KH-UBND ... ngày tháng 3 năm 2026"). Đọc từ đĩa bằng `pdftotext -layout` và `extract_metadata.py` cho ra đầy đủ **"Số: 134/KH-UBND — Lào Cai, ngày 26 tháng 3 năm 2026"**. Đúng kịch bản mà `vbhc-pdf-reader-vn` sinh ra để chặn. Tên file ghi "trình ký ngày 24/3/2026" là ngày trình ký, KHÔNG phải ngày ban hành. Đã ghi cảnh báo vào ref 19 mục I và mục sai lầm.

### 🔴 CỜ ĐỎ trong chính bản gốc KH 134

KH ban hành 26/3/2026 nhưng viện dẫn *"Quyết định số 1955/QĐ-UBND **ngày 19/6/2026**; hiện đang triển khai"* — sau ngày ban hành 3 tháng. Nghi lỗi đánh máy (có thể là 19/6/2025). Ref 19 ghi cờ đỏ: không viện dẫn QĐ 1955 kèm ngày này cho tới khi tra được bản gốc.

### Bổ sung nội dung bản cũ thiếu

- **07 mục tiêu 2026 của NQ 34 đầy đủ** — bản cũ thiếu hẳn chỉ tiêu (1) *06 KCN + 20 CCN đang hoạt động* và (6) *tỷ lệ lấp đầy KCN trên 70%, CCN 60-70%*; nay có đủ, kèm tên 02 KCN (Bản Qua, Võ Lao) và 05 CCN (Bảo Minh, Bảo Hưng 2, An Thịnh, Bản Phung, Yên Hợp giai đoạn II).
- **Vốn đầu tư KH 134:** khái toán **7.080 tỷ đồng** = NSNN 1.280 tỷ + doanh nghiệp 5.800 tỷ, kèm chi tiết 285 tỷ hạ tầng KCN (Tằng Loỏng 70, phía Nam 70, Minh Quân 68, Âu Lâu 77 — QĐ 1902/QĐ-UBND 16/6/2025 và QĐ 2339/QĐ-UBND 12/12/2025), 447 tỷ CCN (VB 1289/UBND-TH 23/02/2026), 3 dự án đường kết nối.
- **10 đầu mối tổ chức thực hiện**, trong đó **Sở Công Thương là CƠ QUAN THƯỜNG TRỰC**.
- **Hai mốc báo cáo khác nhau:** trước ngày **20** hằng tháng các sở gửi SCT (KH 134); trước ngày **25** hằng tháng UBND tỉnh báo cáo BTV Tỉnh ủy qua VP Tỉnh ủy (NQ 34).
- Di dời CCN Đầm Hồng (UBND phường Yên Bái chủ trì, phê duyệt phương án trong 2026); danh sách CCN mở rộng; Tằng Loỏng gắn di dời trên 400 hộ dân.

### Lưu ý nghiệp vụ mới ghi vào ref 19

- **"Yên Hợp giai đoạn II"** trong NQ 34 không khớp hồ sơ thực tế (Yên Hợp, Yên Hợp 1, Yên Hợp 2 là dự án độc lập) — trích nguyên văn thì giữ, soạn nghiệp vụ thì dùng đúng tên theo hồ sơ.
- **CCN Bản Phung** có tên trong NQ 34 nhưng nhà đầu tư đã rút hồ sơ 7/2026 — loại khỏi bảng theo dõi tiến độ.
- Bản gốc NQ 34 đánh mục **I → III → IV, không có mục II**; trích theo số mục phải giữ đúng.
- Bản gốc KH 134 lặp tên **"Yên Thế" 02 lần** trong danh sách CCN mở rộng — giữ nguyên khi trích.

### Văn bản gốc bổ sung

`NQ-34-NQ-TU-27-12-2025.pdf` (nén 3,9 MB → 0,96 MB), `KH-134-KH-UBND-26-3-2026.pdf`, `KH-134-KH-UBND-26-3-2026-TEXT.txt` (bản text layout để tra nhanh).

`plugin.json` v1.8.0 → **v1.9.0**.

## v1.8.0 — 25/7/2026: Merge 03 reference tồn đọng từ skill cũ, có kiểm chứng bản gốc

Hoàn tất việc "cân nhắc merge đợt sau" đã ghi từ v1.0. Ba reference cuối của skill `kcn-ccn-vn` nay đã vào plugin, **đối chiếu bản gốc trước khi merge chứ không bê nguyên**.

### references/21 — NQ 26-NQ/TU (MỚI, đã qua GATE tài liệu gốc)

Đối chiếu bản scan 62 trang bằng OCR tiếng Việt 200 dpi + soi ảnh 300 dpi từng vùng số liệu.

- **Xác nhận định danh:** Số 26-NQ/TU, Tỉnh ủy Lào Cai, ngày 05/12/2025, người ký T/M TỈNH ỦY — BÍ THƯ Trịnh Việt Hùng (trang 13).
- 🔴 **SỬA LỖI OCR CỦA BẢN CŨ:** mục tiêu tổng quát ghi "tăng trưởng từ **107%** trở lên" — bản gốc là **"từ 10% trở lên"**. Bản cũ tự mâu thuẫn với chính chỉ tiêu (2) "GRDP đạt trên 10%".
- Xác nhận 28/28 chỉ tiêu khớp bản gốc, gồm chỉ tiêu (14) "72,4 tuổi / 66,5 năm" (OCR máy đọc nhầm thành %, bản cũ đúng).
- Xác nhận đoạn KCN/CCN mục 3.1 nguyên văn, trong đó **"Quy hoạch điện VIII điều chỉnh"** (OCR đọc nhầm VII).
- **BỔ SUNG phần bản cũ đã bỏ hoàn toàn:** phụ lục biểu phân công — trích được "Thành lập mới 03 khu công nghiệp: KCN Y Can, KCN Đông An, **KCN Bản Qua**, tháng 12/2026" (khớp văn bản gốc KCN Bản Qua đã có trong plugin) và dòng đầu tư hạ tầng KCN/CCN hạn 12/2026. Cột cơ quan chủ trì/phối hợp/lãnh đạo phụ trách KHÔNG chưng cất (bảng ngang, rủi ro gán sai trách nhiệm) — ghi rõ phải mở PDF gốc trang 18, 24-25.
- Cảnh báo CCN Bản Phung: NQ 26 nêu tên nhưng nhà đầu tư đã rút hồ sơ 7/2026 — giữ khi trích nguyên văn, loại khỏi bảng theo dõi tiến độ.

### references/20 — Suất vốn đầu tư QĐ 425/QĐ-BXD (MỚI, đã qua GATE tài liệu gốc)

Đọc trực tiếp file gốc QĐ 425/QĐ-BXD ngày 30/3/2026 (công bố suất vốn **năm 2025**).

- Xác nhận 4 con số của bản cũ ĐỀU ĐÚNG: KCN <100ha 9.716; 100-300ha 8.948; >300ha 8.241; CCN 5-75ha 7.611 (triệu đồng/ha). Bổ sung mã hiệu 13300.01-08, cột chi phí xây dựng/thiết bị, và 4 dòng khu đô thị.
- 🔴 **SỬA LỖI THỰC CHẤT 1:** bản cũ **gộp phạm vi KCN và CCN làm một**. QĐ 425 quy định khác nhau — với KCN "trạm xử lý" nằm trong chi phí xây dựng; với CCN thì không, chỉ có "trạm bơm chuyển bậc" và thiết bị chuyển nước thải *về* trạm xử lý. Bản cũ còn tự thêm "khu điều hành", "chi phí dự phòng" cho CCN.
- 🔴 **SỬA LỖI THỰC CHẤT 2:** bản cũ liệt kê "chi phí bồi thường, GPMB, tái định cư" là khoản **QĐ 425 không tính vào suất vốn**. Nguyên văn QĐ 425 chỉ có **đúng 03 khoản** và KHÔNG có GPMB — viện dẫn như bản cũ là gán sai văn bản.
- **BỔ SUNG điều kiện pháp lý bản cũ thiếu hẳn:** Bảng 51 chỉ dùng **khi UBND cấp tỉnh chưa công bố suất vốn riêng**, theo **NĐ 49/2026/NĐ-CP ngày 31/01/2026**. Phải kiểm tra tỉnh đã công bố chưa trước khi áp. Thêm lưu ý suất vốn là bình quân cả nước, áp theo địa giới **trước hợp nhất** (quan trọng với Lào Cai + Yên Bái).

### references/19 — Nội dung NQ 34-NQ/TU + KH 134/KH-UBND (MỚI, CHƯA qua GATE)

- Tách vai rõ với ref 17: ref 19 = **nội dung tĩnh**, ref 17 = **tiến độ động**. Đã loại bỏ toàn bộ "Kết quả Quý I/2026" của bản cũ (số liệu đã lỗi thời).
- ⚠️ **Bản gốc NQ 34 và KH 134 chưa có trong `van-ban-goc/`** — reference ghi banner cảnh báo ngay đầu file: số liệu chi tiết chưa đối chiếu bản gốc, phải kiểm trước khi trình ký. Khi có bản gốc, bổ sung và cập nhật lại.

### Phát hiện chéo: mâu thuẫn chỉ tiêu XLNT

Chỉ tiêu tỷ lệ KCN có hệ thống xử lý nước thải tập trung: **KH 134 đặt 100%**, **NQ 26 đặt 41,7%**. Hai văn bản khác phạm vi, không được trộn. Đã ghi cảnh báo chéo ở cả ref 19, ref 21 và dẫn tới ref 17 mục VII.

### Văn bản gốc bổ sung (`van-ban-goc/`)

- `NQ-26-NQ-TU-05-12-2025.pdf` — bản scan 62 trang, đã nén từ 44 MB xuống 8,7 MB (ảnh xám, cạnh dài 1400 px), kiểm chứng lại sau nén vẫn đọc sạch số/ngày/người ký.
- `NQ-26-NQ-TU-05-12-2025-OCR.txt` — bản OCR toàn văn theo trang để tra nhanh, kèm cảnh báo không dùng để viện dẫn số liệu.
- `QD-425-QD-BXD-30-3-2026-suat-von-dau-tu.docx`.

### Khác

- SKILL.md: bảng reference 18 → **21 mục**; frontmatter description thêm từ khoá suất vốn đầu tư, QĐ 425, NQ 34, KH 134, NQ 26 (1015/1024 ký tự).
- `plugin.json` v1.7.0 → **v1.8.0**, description 488/500 ký tự.
 — kccn-sct-vn

## v1.7.0 — 2026-07-23 (Nghị định 178/2026/NĐ-CP — tài sản kết cấu hạ tầng CCN)

### Thêm mới
- `references/18-nd178-2026-tai-san-kcht-ccn.md`: chưng cất toàn văn NĐ 178/2026/NĐ-CP ngày 20/5/2026 (hiệu lực 06/7/2026, 4 chương 49 điều) — nghị định khung ĐẦU TIÊN về quản lý, sử dụng, khai thác tài sản kết cấu hạ tầng CCN/KCN do Nhà nước đầu tư. Nội dung: phạm vi và 5 nhóm loại trừ (khoản 2 Đ.1 — DN vốn nhà nước, CPH, NQ 198/2025, hạ tầng có NĐ riêng); hai chế độ quản lý song song (khoản 3 Đ.1 — chế độ NĐ 186/2025 vs chế độ NĐ 178, thủ tục chuyển khoản 6 Đ.10); SCT = cơ quan quản lý chuyên ngành hạ tầng cấp tỉnh với CCN (điểm b khoản 2 Đ.2) chủ trì hồ sơ giao + có ý kiến trước khi Chủ tịch UBND tỉnh quyết định (điểm a khoản 5 Đ.47); trình tự giao Đ.10 (phân loại 5 nhóm, hồ sơ Mẫu 01B, quyết định 12 ngày làm việc, biên bản Mẫu 01); nguyên tắc Đ.7 (QP-AN, đất đai theo Luật Đất đai không theo NĐ 178, bảo hiểm); 4 phương thức khai thác (Đ.16-22); 9 hình thức xử lý (Đ.23-31); kê khai 30 ngày, báo cáo trước 28/02 - 15/3, CSDL (Đ.33-34); mốc 06/01/2027 (BCT công bố danh mục chi tiết TSKCHT CCN) và 06/7/2028 (hạn hoàn thành giao tài sản hiện có); chuyển tiếp Đ.48; lộ trình khuyến nghị 6 bước cho Phòng QLCN quý III/2026.
- `van-ban-goc/ND-178-2026-tai-san-ket-cau-ha-tang.docx`: toàn văn Nghị định 178/2026/NĐ-CP.

### Cập nhật
- `references/01-khung-phap-ly.md`: mở rộng dòng NĐ 178/2026 tại bảng D (vai trò SCT, 2 mốc thời hạn, trỏ reference 18 + văn bản gốc).
- `SKILL.md`: description bổ sung từ khóa "NĐ 178/2026 tài sản hạ tầng"; mục I thêm trigger 9 (tài sản kết cấu hạ tầng CCN); mục III thêm điểm 7 khung pháp lý; mục IV thêm dòng reference 18.
- `plugin.json`: version 1.7.0; description bổ sung NĐ 178/2026.

## v1.6.0 — 2026-07-22 (tiến độ NQ 34-NQ/TU đến 20/7/2026 + hồ sơ KCN Cam Đường)

### Thêm mới
- `references/17-tien-do-nq34-thang7-2026.md`: chưng cất 2 báo cáo tháng 7/2026 (BC Sở Công Thương gửi UBND tỉnh, số liệu chốt đến 20/7/2026, PGĐ Nguyễn Đình Chiến ký; BC Ban Quản lý Khu kinh tế gửi Sở, Trưởng ban Vương Trinh Quốc ký). Nội dung: GPMB **500,30 ha = 80,24%** KH năm 623,49 ha; mặt bằng sạch **280,33 ha = 56,06%** mục tiêu 500 ha; bảng 15 khu/cụm trọng điểm (Trấn Yên 142 ha; Khu Bản Qua 85,60 ha; Kim Thành - Bản Vược 19,50 ha; Thống Nhất 1 GPMB xong 74,97 ha + 5 ha sạch; Phú Thịnh 2: 62/75 + 3 ha; Phú Thịnh 3: 43/75 + 5 ha…); trạng thái thủ tục 10 CCN mới (Yên Hợp 2 — TTr 4213/TTr-SCT 15/7; Tân Nguyên — TTr 4290 16/7; Châu Quế — TTr 4299 17/7; Báo Đáp, Bắc Văn Yên, Đông An, Bản Phiệt 1, Phú Thịnh 6, Phú Thịnh 4, An Thịnh); tiến độ 04 KCN sau CTĐT + 02 BCĐ (PCT Nguyễn Thành Sinh, PCT Phan Trung Bá); di dời KCN Đông Phố Mới (2 dự án hạ tầng, kiểm đếm 38/39 tổ chức, TB thu hồi đất 84 hộ); Tằng Loỏng (Đề án sinh thái — VB 3413/UBND-KT 04/5, TTr 33/TTr-BQL 16/6; GPMT 493/GPMT-BNNMT; di dân ~1.300 tỷ; GTSXCN 6 tháng 14.426 tỷ = 58% KH, +20%); XLNT KCN đạt chuẩn 33,33%; 4 dự án trọng tâm (Lao Kay hoạt động từ 10/7/2026); khó khăn - kiến nghị; 5 lưu ý nghiệp vụ (phân biệt GPMB ≠ mặt bằng sạch, 2 mẫu số 80,24%/56,06%).

### Cập nhật
- `references/15`: tiêu đề cập nhật đến 22/7/2026; thêm mục V-bis — tiến độ sau chấp thuận CTĐT của 4 KCN (VB hướng dẫn 879/964/965/1052/BQL-QHXD; hợp đồng Đại Hồng Phát, ACUD, đo đạc Miền Bắc; GPMB ~100 ha Cù Hà + Phẻo) và hồ sơ **KCN Cam Đường** (196,3 ha; QH phân khu QĐ 96/QĐ-BQL 18/6/2026; NĐT đề xuất Công ty CP đầu tư Lê Premium; thẩm định BC 204 + 221/BC-BQL; ý kiến Bộ Công an CV 12783/ANKT-ANTCĐT 21/7/2026; ĐANG TRÌNH — chưa viện dẫn như KCN đã chấp thuận; mục tiêu khởi công 8/2026).
- `SKILL.md`: mục lục + trigger 8 thêm reference 17.
- Website congnghieplaocai.vn đồng bộ cùng ngày (tin 22/7/2026 + cập nhật 16 đơn vị trong ccn-data.json/unit-details.json + chatbot context, SW v66).

## v1.5.0 — 2026-07-21 (chính sách ưu đãi đầu tư trong CCN)

### Thêm mới
- `references/16-uu-dai-dau-tu-ccn.md`: chính sách ưu đãi đầu tư trong CCN theo Tài liệu Sở 21/7/2026 (thuế TNDN, tiền thuê đất, hỗ trợ hạ tầng ≤30%, danh mục xã ĐBKK/KK theo QĐ 2167/QĐ-UBND). (Ghi bổ sung hồi cứu — bản phát hành 1.5.0 thiếu entry CHANGELOG.)

## v1.4.0 — 2026-07-20 (KCN Võ Lao được chấp thuận chủ trương đầu tư)

### Thêm mới
- `references/15`: bổ sung mục V — KCN Võ Lao được chấp thuận CTĐT đồng thời chấp thuận NĐT tại **QĐ 2463/QĐ-UBND ngày 16/7/2026 của UBND tỉnh** (TM. UBND, Chủ tịch Nguyễn Tuấn Anh ký): 482,6 ha (quy hoạch GĐ1 500 ha), địa điểm **xã Võ Lao VÀ xã Tằng Loỏng**, NĐT Công ty CP đầu tư hạ tầng Châu Giang (Tổng Giám đốc Bùi Trung Hiếu), tổng vốn 5.171,344 tỷ đồng, 70 năm, 2 giai đoạn (GĐ1 200 ha hoàn thành QIII/2029; GĐ2 282,6 ha sau 2030, hoàn thành QIV/2032); căn cứ KL 301-KL/TU 03/7/2026, VB 12258/ANKT-ANTCĐT 14/7/2026 Bộ Công an, BC thẩm định 17/BC-BQL 23/01/2026 + BC bổ sung 217/BC-BQL 09/7/2026. Thêm lưu ý 6 (2 xã), lưu ý 7 (hoàn thành vượt mục tiêu 02 KCN của NQ 34-NQ/TU: 04 KCN được chấp thuận trong năm 2026).
- `van-ban-goc/QD-2463-2026-CTDT-KCN-Vo-Lao.pdf`: bản gốc đã cấp số, ký ban hành.

### Cập nhật
- Tổng số KCN đã thành lập/có QĐ chấp thuận CTĐT: 10 → **11 KCN** (07 hiện hữu + Bản Qua + Phú Xuân + Phú Xuân 1 + Võ Lao) — đồng bộ references 12, 15 và SKILL.md.
- `references/12`: chuyển Võ Lao từ bảng "chưa thành lập" sang bảng "KCN mới được chấp thuận CTĐT (04)"; ghi kép 500 ha QH / 482,6 ha chấp thuận.
- `references/14`: chú thích trạng thái CTĐT mới cho dòng Võ Lao (bảng 13 KCN thu hút đầu tư).
- `references/15`: lưu ý 1 về thẩm quyền — QĐ 2463 do UBND tỉnh ban hành (cùng nhóm QĐ 2170), khác QĐ 2336/2338 do Chủ tịch UBND tỉnh.


## v1.3.1 — 2026-07-09 (loại 02 CCN khỏi danh mục theo dõi)

### Cập nhật
- `references/13-qd525-quy-hoach-tinh.md` (mục III.1): loại vĩnh viễn **CCN Bảo Hưng** (Phường Âu Lâu, 75 ha — đã bãi bỏ QĐ thành lập tại QĐ 2100/QĐ-UBND ngày 24/10/2024) và **CCN Võ Lao** (Xã Võ Lao, 14 ha) khỏi danh mục theo dõi; mục III.1 còn 04 CCN đã thành lập (Đầm Hồng, Tây Cầu Mậu A, Đông Phố Mới, Sơn Mãn). Giữ chú thích đối chiếu: nguyên văn QĐ 525 mục III liệt kê 06 CCN đã thành lập. KHÔNG nhầm với CCN Bảo Hưng 2 (Phường Âu Lâu, 50 ha — vẫn trong quy hoạch) và KCN Võ Lao (giai đoạn 1, 500 ha — vẫn trong quy hoạch).
- Đồng bộ với file theo dõi tọa độ `Toa_do_KCN_CCN_Lao_Cai_sapxep.xlsx` (danh mục còn 22 KCN + 60 CCN).


## v1.3.0 — 2026-07-06 (cập nhật 03 KCN được chấp thuận chủ trương đầu tư)

### Thêm mới
- `references/15-kcn-chap-thuan-ctdt-2026.md`: chi tiết 03 QĐ chấp thuận CTĐT đồng thời chấp thuận NĐT — KCN Bản Qua (QĐ 2170/QĐ-UBND 23/6/2026 của UBND tỉnh, 76,39 ha, NĐT Công ty CP ĐT phát triển công nghiệp Lào Cai, GCN ĐKĐT mã 4275604886 ngày 30/6/2026); KCN Phú Xuân (QĐ 2336/QĐ-UBND 02/7/2026 của Chủ tịch UBND tỉnh, 300 ha) và KCN Phú Xuân 1 (QĐ 2338/QĐ-UBND 02/7/2026, 200 ha) — cùng NĐT Công ty CP công nghiệp Linh Linh, xã Gia Phú. Nâng tổng số KCN đã thành lập/có QĐ CTĐT lên 10. Kèm 5 lưu ý nghiệp vụ (thẩm quyền ban hành khác nhau, chênh lệch 76,39/107 ha Bản Qua, không gộp Phú Xuân + Phú Xuân 1).
- `van-ban-goc/`: bổ sung 4 file gốc đã ký: QD-2170, QD-2336, QD-2338, GCN-DKDT-KCN-Ban-Qua.

### Cập nhật
- `references/12`: tách bảng "KCN mới được chấp thuận CTĐT (03)" khỏi nhóm "chưa thành lập"; tổng 10 KCN đến 7/2026.
- `references/14`: chú thích trạng thái CTĐT mới cho 3 dòng Bản Qua, Phú Xuân, Phú Xuân 1 trong bảng 13 KCN thu hút đầu tư.
- `SKILL.md`: mục lục + trigger 8 thêm reference 15.

## v1.2.0 — 2026-07-06 (merge dữ liệu tra cứu từ skill cũ kcn-ccn-vn)

### Thêm mới
- `references/13-qd525-quy-hoach-tinh.md`: TOÀN VĂN Phụ lục II (20 KCN) + Phụ lục III (54 CCN, đủ 6 nhóm: giữ nguyên / điều chỉnh / rút / bổ sung / tiến độ / sau 2030) của QĐ 525/QĐ-UBND ngày 25/02/2026; căn cứ ban hành, mục tiêu KT-XH; đối soát số liệu 54 CCN (QĐ 525) vs 56 CCN (Báo cáo 18/6/2026) vs 52 CCN (bản docx dự thảo thiếu Châu Quế + Châu Quế Thượng); tầm nhìn 2050. Chuyển từ reference 17 của skill kcn-ccn-vn.
- `references/14-qd1382-danh-muc-thu-hut.md`: QĐ 1382/QĐ-UBND ngày 23/4/2026 — 431 danh mục thu hút đầu tư; chi tiết 13 KCN (40.044 tỷ) + 35 CCN (22.854 tỷ) kèm TMĐT, nhà đầu tư, phân 3 nhóm tiến độ; suất vốn QĐ 425/QĐ-BXD ngày 30/3/2026. Chuyển từ reference 16 của skill kcn-ccn-vn, bổ sung cảnh báo dữ liệu động (cột nhà đầu tư/tiến độ).

### Sửa lỗi nghiêm trọng (vị trí xã sai trong reference 12 cũ)
Reference 12 v1.1.0 suy tên xã từ tên KCN, SAI so với Phụ lục II QĐ 525 (bản PDF đã ký, khớp QĐ 1382):
- KCN Bản Qua: ~~Xã Bản Qua~~ → **Xã Bát Xát**
- KCN Y Can: ~~Xã Y Can~~ → **Xã Lương Thịnh, xã Quy Mông**
- KCN Đông An: ~~Xã Đông An~~ → **Xã Đông Cuông**
- KCN Thịnh Hưng: ~~Xã Thịnh Hưng~~ → **Xã Yên Bình, phường Văn Phú**
- KCN Lục Yên: ~~Xã Tân Lĩnh~~ → **Xã Lục Yên, xã Tân Lĩnh**
- KCN Cốc Mỳ - Trịnh Tường: ~~Xã Cốc Mỳ, Trịnh Tường~~ → **Xã Trịnh Tường**
- Bổ sung KCN Việt Hồng 2 (200 ha, xã Việt Hồng) bị thiếu trong bảng.
- CCN Y Can: chốt **Xã Quy Mông** (khác vị trí KCN Y Can); CCN Đông An: **Xã Đông Cuông**; CCN Bảo Hưng 2: **Phường Âu Lâu** (75→50 ha); CCN Đầm Hồng: các phường Yên Bái, Văn Phú (rút khỏi QH).

### Cập nhật
- `references/12`: chuyển thành bảng tra NHANH, trỏ sang reference 13 (toàn văn QĐ 525) và 14 (QĐ 1382); thêm quy tắc "KHÔNG suy tên xã từ tên KCN"; thêm phân biệt CCN Y Can vs KCN Y Can; cập nhật website congnghieplaocai.vn.
- `SKILL.md`: mục lục thêm reference 13, 14; trigger 8 mở rộng tra cứu quy hoạch + thu hút đầu tư; nguyên tắc bất biến 4 và 6 cập nhật; description thêm từ khóa "QĐ 525 quy hoạch tỉnh, QĐ 1382 danh mục thu hút đầu tư".

### Không merge (chủ đích)
- Reference 15, 18 (hiện trạng lấp đầy/tiến độ theo Báo cáo 18/6/2026) và các bảng lấp đầy trong reference 12 skill cũ: giữ nguyên tắc plugin "hiện trạng là số liệu tĩnh — HỎI Bạn", tránh dùng số liệu lỗi thời khi soạn văn bản.
- Reference 11 (NQ 34/KH 134), 13 (suất vốn chi tiết), 14 (NQ 26) skill cũ: cân nhắc merge đợt sau nếu cần.
  **[Cập nhật 25/7/2026]** Thư mục `kcn-ccn-vn/` đã được XOÁ khỏi nhánh main (xem CHANGELOG gốc repo). Ba reference tồn đọng nêu trên vẫn nằm nguyên trong lịch sử git, lấy lại bằng:
  ```bash
  git show 07dd33e:kcn-ccn-vn/references/11-nq34-kh134.md        > /tmp/11-nq34-kh134.md
  git show 07dd33e:kcn-ccn-vn/references/13-suat-von-dau-tu.md   > /tmp/13-suat-von-dau-tu.md
  git show 07dd33e:kcn-ccn-vn/references/14-nq26-nhiem-vu-2026.md > /tmp/14-nq26.md
  git show 07dd33e --stat        # xem toàn bộ 23 file bản cũ
  ```
  ⚠️ Khi merge lại phải RÀ SỐ LIỆU TRƯỚC: bảng suất vốn ref 13 cũ lập theo **QĐ 409/QĐ-BXD (2025)**, đã có **QĐ 425/QĐ-BXD ngày 30/3/2026** thay thế (xem ref 07 mục suất vốn). Ref 14 (NQ 26) là bản OCR, mọi số liệu chỉ tiêu phải đối chiếu bản gốc.

## v1.1.0 — 2026-07-05
- Sửa lỗi nghiêm trọng quy trình Điều 10 NĐ 32/2024; bổ sung bài học thực tế KCN Phú Xuân, CCN Tân Nguyên, Minh Quân, Y Can.

## v1.0.0 — 2026-07
- Phát hành lần đầu: 12 references, 3 checklists, 7 bộ mẫu văn bản, văn bản gốc, ví dụ thực tế.
