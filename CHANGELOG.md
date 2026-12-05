## 05/12/2026 (lần 7) — tra-cuu-sct-vn 1.4.1, kccn-sct-vn 1.80.4: soát đến từng điều, khoản đã bị sửa đổi

- **tra-cuu-sct-vn 1.4.1**: máy chủ sct-mcp 1.9.0 — `kiem_tra_du_kien` báo chỗ dự thảo dẫn một khoản đã bị văn bản khác sửa đổi, bổ sung, thay cụm từ, bãi bỏ (đọc bản `.txt` toàn văn của văn bản sửa đổi), kèm vị trí sửa, cách dẫn gợi ý, câu chữ mới; SKILL.md bước 4 quy trình soạn văn bản.
- **kccn-sct-vn 1.80.4**: bản chữ Nghị định 303/2026/NĐ-CP sửa lỗi nhận dạng "Điêu 1§" → "Điều 18", "Hiệu 19" → "Điều 19" (đối chiếu ảnh bản gốc).

## 05/12/2026 (lần 6) — tra-cuu-sct-vn 1.4.0: đọc, tìm toàn văn văn bản đi, đến

- **tra-cuu-sct-vn 1.4.0**: máy chủ sct-mcp 1.8.0 có 24 công cụ, thêm `doc_van_ban_den_di` (đọc toàn văn văn bản đi, đến) và `tim_toan_van` (tìm theo câu chữ trong ~7.650 văn bản khi không biết số; chỉ mục dựng 06:20, 17:20 ở kho văn bản); nhận số ký hiệu lệch hậu tố (10349/UBND-KT ↔ 10349/UBND-TH) và tự suy ngày từ câu chữ văn bản khác. SKILL.md thêm mục cách dùng.
- **hc-sct-vn 1.18.5**: reference 21 ghi 24 công cụ.

## 05/12/2026 (lần 5) — tra-cuu-sct-vn 1.3.0: bao_xong_viec

- **tra-cuu-sct-vn 1.3.0**: máy chủ sct-mcp 1.6.0 có 22 công cụ, thêm `bao_xong_viec` (báo xong việc trong Sổ nhiệm vụ của Phòng, hai bước, Bạn đồng ý mới ghi); SKILL.md thêm mục cách dùng.
- **hc-sct-vn 1.18.4**: reference 21 ghi 22 công cụ.

## 05/12/2026 (lần 4) — tra-cuu-sct-vn 1.2.0: ghi_nhat_ky_ho_so

- **tra-cuu-sct-vn 1.2.0**: máy chủ sct-mcp 1.5.0 có 21 công cụ, thêm `ghi_nhat_ky_ho_so` (ghi nhật ký hồ sơ qua hàng chờ `_nhat-ky-cho/`); SKILL.md thêm mục cách dùng.
- **ho-so-sct-vn 1.0.13**: mục "Kết thúc phiên" ưu tiên `ghi_nhat_ky_ho_so` khi phiên không có quyền ghi kho; `--tam` chỉ còn là đường dự phòng.
- **hc-sct-vn 1.18.3**: reference 21 ghi 21 công cụ.
- Đã thử quy trình `nap-nhat-ky.yml` trên kho: tệp sai hồ sơ bị từ chối và xóa đúng thiết kế.

## 05/12/2026 (lần 3) — hàng chờ nhật ký `_nhat-ky-cho/` (không đổi bản plugin)

- **Chung**: thư mục `_nhat-ky-cho/`, `scripts/nap_nhat_ky_cho.py` (kiểm chặt tệp, chỉ hồ sơ đã có, không nhận `tao_moi`, tệp hỏng không giữ nội dung) và workflow `nap-nhat-ky.yml` để máy chủ sct-mcp ghi nhật ký hồ sơ cho phiên không có quyền ghi kho; CLAUDE.md thêm mục hướng dẫn.

## 05/12/2026 (lần 2) — tra-cuu-sct-vn 1.1.1: kiem_tra_du_kien soát hiệu lực tại ngày ký

- **tra-cuu-sct-vn 1.1.1**: máy chủ sct-mcp 1.4.0 thêm tham số `ngay_ky` cho `kiem_tra_du_kien` (hết hiệu lực, chưa có hiệu lực, sắp bị thay thế, đã hoặc sắp được sửa đổi tại ngày ký); SKILL.md bước 4 quy trình soạn văn bản ghi cách dùng và cách xử lý từng cảnh báo.

## 05/12/2026 — tra-cuu-sct-vn 1.1.0, hc-sct-vn 1.18.2: máy chủ tra cứu 20 công cụ (so_nhiem_vu, yeu_cau_bot_lay)

- **tra-cuu-sct-vn 1.1.0**: máy chủ sct-mcp bản 1.3.0 thêm `so_nhiem_vu` (việc quá hạn, đến hạn trong Sổ nhiệm vụ của Phòng) và `yeu_cau_bot_lay` (công cụ ghi duy nhất: ghi yêu cầu cho bot tải toàn văn, tệp gốc văn bản kho chưa có, khóa ghi riêng); SKILL.md thêm hai mục cách dùng, bảng công cụ đủ 20; README `/mcp` thấy 20 công cụ.
- **hc-sct-vn 1.18.2**: ref 21 mục 3 ghi 20 công cụ, thay số 17 cũ.

## 05/12/2026 — hnh-sct-vn 1.21.0: tuyến xe Trung Quốc và giấy phép loại D; nạp NĐ 218/2026/NĐ-CP, TT 26/2025/TT-BXD

- **hnh-sct-vn 1.21.0**: nạp bản gốc Nghị định 218/2026/NĐ-CP ngày 19/6/2026 (sửa NĐ 158/2024, hiệu lực 10/8/2026) và Thông tư 26/2025/TT-BXD (sửa TT 37/2023, hiệu lực 20/11/2025) kèm .txt; reference 17 mục 6: tuyến Việt - Trung qua cửa khẩu Lào Cai theo Phụ lục VIII (nhóm I khu vực biên giới và nhóm II vào sâu Côn Minh - Lào Cai - Hà Nội - Hải Phòng), phạm vi địa lý Phụ lục XI, bảng đối chiếu Điều 22 NĐ 218 ↔ Điều 47 NĐ 158 (GP HHNH là thành phần hồ sơ loại D); Văn bản 7984/SXD-QLVT ngày 01/12/2026 của Sở Xây dựng chỉ trích nhóm I.

## 05/12/2026 — hc-sct-vn 1.18.1: sct-mcp đủ 17 công cụ

- **hc-sct-vn 1.18.1**: ref 21 mục 3 ghi máy chủ tra cứu sct-mcp đủ 17 công cụ (có `lay_tep_goc` từ 03/12/2026), thay số 16 cũ. Bộ plugin không còn chỗ nào ghi 16 công cụ ngoài CHANGELOG lịch sử.

## 04/12/2026 (lần 3) — vbhc-vn 2.47.0: bộ biểu thanh toán kinh phí xây dựng VBQPPL; nạp Nghị quyết 01/2026/NQ-HĐND

- **vbhc-vn 2.47.0**: reference `thanh-toan-kinh-phi-vbqppl.md` (mức khoán chi Nghị quyết 01/2026/NQ-HĐND, chuyển tiếp Nghị quyết 03/2023, cấu trúc bộ biểu, cách chia, người ký, lỗi đã gặp); script `build_thanh_toan_vbqppl.py` + cấu hình mẫu; bản gốc Nghị quyết 01/2026/NQ-HĐND ngày 09/02/2026 vào `van-ban-goc/` (Word, PDF, .txt).

## 04/12/2026 — Quyết định 4514/QĐ-UBND ngày 03/12/2026 ủy quyền Giám đốc Sở Công Thương: hc-sct-vn 1.18.0, sd-vlncn-sct-vn 2026.12.04, kho-vlncn-sct-vn 1.17.1, hl-vlncn-sct-vn 1.8.4, attp-sct-vn 1.13.1, sct-laocai-org-vn 2.19.0, quy-hoach-ct-vn 1.12.1

- **hc-sct-vn 1.18.0**: nạp bản ký **Quyết định 4514/QĐ-UBND ngày 03/12/2026** (ủy quyền Giám đốc Sở lĩnh vực xuất nhập khẩu, thương mại quốc tế, thương mại điện tử, đa cấp, hóa chất, VLNCN và tiền chất thuốc nổ) vào `van-ban-goc/` kèm bản chữ toàn văn; **ref 24 (mới)** chính văn 5 điều, bảng 13 nhiệm vụ hóa chất được ủy quyền, danh mục đủ Phụ lục I (32), Phụ lục II (18), quan hệ với QĐ 1883, 2867, 1696, 68, 2508. Bỏ toàn bộ nội dung "đến 10/2026 chưa ủy quyền, trình Chủ tịch UBND tỉnh ký" ở SKILL.md, ref 01 mục 4, ref 04, 05, 14, 16, 18, 23, `mau-ho-so/00`: từ 03/12/2026 Giám đốc Sở là chủ thể ban hành GCN, giấy phép, văn bản trả lời không cấp, công văn lấy ý kiến tỉnh khác; hồ sơ nhận trước 03/12/2026 do Sở giải quyết tiếp.
- **sd-vlncn-sct-vn 2026.12.04**: **ref 16 (mới)** Quyết định 4514/QĐ-UBND ngày 03/12/2026 — 08 nhiệm vụ VLNCN, tiền chất thuốc nổ được ủy quyền (thu hồi giấy phép GP-SCT, văn bản đề nghị GP dịch vụ nổ mìn, tiếp nhận thông báo gửi kho, phê duyệt PANM và văn bản đồng ý, GP xuất nhập khẩu, GP kinh doanh VLNCN, GCN sản xuất tiền chất thuốc nổ, nhiệm vụ nghiên cứu). Sửa SKILL.md (bảng thẩm quyền, thể thức, quy trình PANM), ref 01, 02, 03, 04, 09, 10 (mục A, A-bis, thêm A-quater, B4, G), 11; mẫu 01, 02, 03, 04, 05 (thu hồi: khuôn Sở), 06, 07 (ngừng dùng), 10 (đổi chủ thể sang Giám đốc Sở, /QĐ-SCT), 11, 20: bỏ nội dung "PANM, thu hồi không được ủy quyền, vẫn Chủ tịch UBND tỉnh"; chỉ thu hồi giấy phép GP-UBND còn trình UBND tỉnh.
- **kho-vlncn-sct-vn 1.17.1**: SKILL.md, ref 07, ref 09, mẫu 06–07: từ 03/12/2026 Giám đốc Sở phê duyệt PANM, có văn bản đồng ý và tiếp nhận thông báo gửi kho theo ủy quyền Quyết định 4514/QĐ-UBND ngày 03/12/2026; mẫu Tờ trình, Quyết định của Chủ tịch UBND tỉnh ghi là khuôn lịch sử.
- **hl-vlncn-sct-vn 1.8.4**: ref 01: Quyết định 4514/QĐ-UBND ngày 03/12/2026 không gồm huấn luyện, không bãi bỏ QĐ 1883 — căn cứ ủy quyền của plugin giữ nguyên, hạn 28/02/2027 giữ nguyên.
- **attp-sct-vn 1.13.1**: SKILL.md, ref 11: QĐ 68/QĐ-UBND bị Quyết định 4514/QĐ-UBND ngày 03/12/2026 bãi bỏ số 1–9 Mục VI, số 3–6 Mục XI, số 1–3 Mục XII; Mục IX an toàn thực phẩm không bị bãi bỏ, căn cứ ủy quyền không đổi.
- **sct-laocai-org-vn 2.19.0**: SKILL.md: bảng **các quyết định ủy quyền của UBND tỉnh cho Giám đốc Sở** tại 03/12/2026 (4514, 2867, 1696 và 2848, 68, 2508, 1883) kèm thời hạn và nơi tra chi tiết.
- **quy-hoach-ct-vn 1.12.1**: ref 17: sửa ngày Quyết định 2508/QĐ-UBND thành 24/12/2025 (theo phần bãi bỏ của Quyết định 4514/QĐ-UBND và sổ văn bản đến).
- **Chung**: `registry/trang-thai.csv` thêm QĐ 4514/QĐ-UBND, QĐ 2508/QĐ-UBND, sửa dòng QĐ 68, QĐ 2867; `scripts/check_facts.py` thêm rule `hoa-chat-chua-uy-quyen-sau-4514`, `panm-thu-hoi-sau-4514`; `trang-thai/uy-quyen-gd-sct.md` ghi Quyết định đã ban hành, việc tiếp theo.
## 04/12/2026 (lần 2) — hc-sct-vn 1.17.0: sổ lỗi L002, khuôn ý kiến điều chỉnh dự án hóa chất

- **hc-sct-vn 1.17.0**: Sở không kết luận sự phù hợp của dự án hóa chất với Chiến lược (khoản 4 Điều 9, khoản 3 Điều 14 NĐ 25/2026; sổ lỗi L002, ref 19 mục 6.1); ref 16 mục 5e khuôn ý kiến nâng công suất (Kế hoạch điều chỉnh, thẩm quyền Bộ/tỉnh theo khoản 2 Điều 33, GCN cũ có ghi quy mô); rule check_facts `so-khong-ket-luan-phu-hop-chien-luoc-hoa-chat`.

## 04/12/2026 — kccn-sct-vn 1.80.3: sổ lỗi L005 (không tiếp thu máy móc ý kiến chỉ có lợi cho địa phương)

- **kccn-sct-vn 1.80.3**: sổ lỗi L005 (Bạn chỉ ra 04/12/2026, Tờ trình phê duyệt Đề án di dời CCN Đầm Hồng) — ý kiến đề nghị chuyển việc sang cơ quan khác phải đối chiếu văn bản giao việc gốc và ý kiến của cơ quan bị đề nghị giao; không khớp thì ghi "Giải trình".

## 03/12/2026 (lần 4) — hc-sct-vn 1.16.1: sổ lỗi tự ghi, L001 thẩm định GP nhập khẩu nhóm 1

- **hc-sct-vn 1.16.1**: sổ lỗi `references/so-loi-tu-ghi.md` (mới) với L001 — thẩm định Giấy phép nhập khẩu hóa chất cần kiểm soát đặc biệt nhóm 1 chỉ kiểm thành phần khoản 5 Điều 14 NĐ 26/2026 và việc đã công bố mục đích sử dụng; không đặt thêm yêu cầu định mức, kế hoạch năm sau, phương án kho.

## 03/12/2026 (lần 3) — tra-cuu-sct-vn 1.0.7: công cụ lay_tep_goc

- **tra-cuu-sct-vn 1.0.7**: máy chủ tra cứu có công cụ thứ 17 `lay_tep_goc` — lấy tệp gốc PDF, Word của văn bản đến, văn bản đi theo số ký hiệu bằng liên kết tải có chữ ký, sống 10 phút; không cần gắn kho vào phiên. SKILL.md thêm quy trình dùng.

## 03/12/2026 (lần 2) — kccn-sct-vn 1.80.2: bản gốc Nghị quyết 51/NQ-HĐND

- Nạp bản gốc Nghị quyết số 51/NQ-HĐND ngày 09/12/2025 (kế hoạch đầu tư công năm 2026) vào van-ban-goc; kế hoạch vốn 2026 cho 05 dự án hạ tầng cụm công nghiệp, cộng 210.000 triệu đồng.

## 03/12/2026 — kccn-sct-vn 1.80.1

- Nạp toàn văn Quyết định số 105/2009/QĐ-TTg (Quy chế quản lý cụm công nghiệp, lịch sử — đã hết hiệu lực) vào van-ban-goc; cập nhật sổ đăng ký.

## 02/12/2026 (lần 9) — ho-so-sct-vn 1.0.11: nhiệm vụ trọng tâm Quý IV/2026 (TB 6769/TB-SCT, TB 1146-TB/TU)

- **trang-thai/** hồ sơ mới `nhiem-vu-trong-tam-quy-iv-2026-cua-so-cong-thuong-phong-qlcn`: nhiệm vụ Phòng QLCN chủ trì (ít nhất 02 CCN thành lập — Xuân Ái đã tính 01; GPMB 100 ha, tạo lập 100 ha mặt bằng sạch; CCN tồn đọng Phú Thịnh 1, Phú Thịnh 2, Phú Thịnh 3, Y Can, Minh Quân), báo cáo Phòng Kế hoạch - Tổng hợp trước 15/12/2026, số liệu định lượng trước 02/01/2027; Đề án 08 không tính vào Phòng QLCN (Bạn chốt 01/11/2026). Nhật ký `ccn-tan-hop`, `ccn-dam-hong`: mốc Biểu 01 (30/11, 15/12/2026).
- **ho-so-sct-vn 1.0.11**: bản chép sinh lại.

## 02/12/2026 (lần 8) — kccn-sct-vn 1.80.0, dacn-sct-vn 1.22.1, qlks-sct-vn 2.17.0: bản gốc Quy chế 19-QC/TU

- **kccn-sct-vn 1.80.0**: nạp bản gốc Quy chế số 19-QC/TU ngày 15/10/2026 của Tỉnh ủy (bản quét 52 trang + bản chữ OCR); ref 67 (mới) bảng thẩm quyền cho chủ trương: thành lập, mở rộng CCN, hạ tầng KCN — Ban Thường vụ Tỉnh ủy (điểm 7.4 khoản 7 Điều 2); điều chỉnh nội dung CCN, mọi dự án trong KCN, CCN — Ban Thường vụ Đảng ủy UBND tỉnh; ngưỡng 500 tỷ / 300 tỷ / 05 ha; khoáng sản; thời hạn. Ref 60 dẫn sang ref 67.
- **dacn-sct-vn 1.22.1**: ref 18 mục E viết lại theo bản gốc (sửa dẫn chiếu, bỏ ghi chú "chưa có bản gốc").
- **qlks-sct-vn 2.17.0**: SKILL.md thêm thẩm quyền cho chủ trương dự án khoáng sản theo Quy chế 19-QC/TU.
- **check_facts.py**: rule `quy-che-19-qc-tu-da-co-ban-goc`.

## 02/12/2026 (lần 7) — xp-sct-vn 1.12.0: NQ 40/2026/NQ-HĐND mức chi quản lý nhà nước về thi hành pháp luật XLVPHC

- **xp-sct-vn 1.12.0**: nạp `van-ban-goc/chung/` Nghị quyết 40/2026/NQ-HĐND ngày 15/10/2026 của HĐND tỉnh Lào Cai (hiệu lực 01/11/2026; bãi bỏ NQ 13/2017/NQ-HĐND, NQ 16/2019/NQ-HĐND) — bản quét PDF + `.txt` đã soát; ref 00 mục J (500.000 đồng/hồ sơ xử phạt phức tạp; dẫn TT 19/2017/TT-BTC); INDEX.

## 02/12/2026 (lần 6) — kccn-sct-vn 1.79.0, dacn-sct-vn 1.22.0: trang thông tin KCN, CCN (TB 181); Kế hoạch 496/KH-UBND

- **kccn-sct-vn 1.79.0**: ref 66 (mới) — trang thông tin KCN, CCN tích hợp trí tuệ nhân tạo theo TB 181/TB-VPUBND: Báo cáo 8132/BC-SCT ngày 29/11/2026, phương án hai giai đoạn, việc Sở làm ngay (khoản 4 Điều 33 NĐ 32/2024), rà trùng lặp hồ sơ bổ sung danh mục chuyển đổi số theo CV 3724/SKHCN-CĐS; tệp trạng thái hồ sơ mới.
- **dacn-sct-vn 1.22.0**: nạp bản gốc + .txt Kế hoạch 496/KH-UBND ngày 19/10/2026 (KH,CN&ĐMST 2026–2030); ref 25 (mới) — Sở chủ trì nhiệm vụ 20 Phụ lục II, phối hợp nhiệm vụ 21, 30.

## 02/12/2026 (lần 5) — dacn-sct-vn 1.20.0, kccn-sct-vn 1.78.0: Đề án 08 tháng 11/2026

- **dacn-sct-vn 1.20.0**: ref 24 (mới) — Đề án 08-ĐA/TU: chế độ báo cáo hằng tháng trước ngày 20 gửi Ủy ban Kiểm tra Tỉnh ủy (CV 815-CV/UBKTTU, 3056-CV/ĐU, 11439/UBND-TH) và đề cương; bảng chỉ tiêu (hiện trạng 2025, mục tiêu 2030, kế hoạch 2026, lũy kế tháng 11/2026); nhu cầu vốn KH 113/KH-UBND; ref 05 thêm chế độ báo cáo thứ ba.
- **kccn-sct-vn 1.78.0**: ref 65 (mới) — số liệu KCN, CCN Báo cáo 7822/BC-SCT ngày 19/11/2026: 12 KCN 3.474,88 ha, 26 CCN 1.103,78 ha; KCN Trấn Yên mốc tháng 11/2026; KCN Minh Quân mở rộng QĐ 3899/QĐ-UBND; giải ngân hạ tầng 04 KCN mới; ref 36 ghi chú số mới.

## 02/12/2026 (lần 4) — dacn-sct-vn 1.19.0: Nhà máy xi măng Yên Bái nâng công suất

- **dacn-sct-vn 1.19.0**: ref 23 (mới) — GCN đăng ký đầu tư điều chỉnh lần thứ nhất ngày 30/11/2026 (Sở Tài chính) Dự án cải tạo, nâng công suất Nhà máy xi măng Yên Bái lên 800.000 tấn clinker/năm và 910.000 tấn xi măng/năm (xã Yên Bình; vận hành giai đoạn 2 Quý IV/2028); Kết luận 447-KL/TU ngày 18/11/2026; Văn bản 12294/UBND-XD ngày 27/11/2026; khuôn ý kiến của Sở qua 2079, 3269, 5282/SCT-KH; sổ dự án thêm CBCT-084.

## 02/12/2026 (lần 3) — xd-sct-vn 1.10.6: BIM — QĐ 1986/QĐ-BXD và Điều 8 NĐ 217/2026

- **xd-sct-vn 1.10.6**: nạp `van-ban-goc/` QĐ 1986/QĐ-BXD ngày 18/11/2026 công bố Hướng dẫn chung áp dụng BIM (thay QĐ 348/QĐ-BXD ngày 02/4/2021) + Hướng dẫn kèm theo 189 trang (PDF ≥ 3 MB export-ignore, có bản .txt); ghi nhận sao y 1238/SY-VPUBND ngày 25/11/2026 (văn bản đến, không lưu kho công khai). Ref 13 mới: Điều 8 NĐ 217/2026 (đối tượng bắt buộc, dữ liệu IFC nộp CQCM, CDE, BIM hỗ trợ thẩm định - KTCTNT, mô hình hoàn công vào CSDL quốc gia) + mục 1.3, 3.6, 3.9, 3.3.9b Hướng dẫn; cách áp dụng tại Sở. SKILL.md mục II (3c), anti-error 16, mục VIII; ref 03, 04 trỏ sang ref 13.

## 02/12/2026 (lần 2) — kccn-sct-vn 1.77.0: GCN đăng ký đầu tư điều chỉnh KCN Võ Lao

- **kccn-sct-vn 1.77.0**: ref 15 mục V-ter — GCN ĐKĐT KCN Võ Lao (mã 1708417038; lần đầu 09/10/2026, điều chỉnh lần 01 ngày 01/12/2026): tiến độ liền khối 482,6 ha Quý III/2026 – Quý IV/2032, khởi công từ Quý IV/2026, tối thiểu 200 ha đến Quý III/2029; tiến độ 2 giai đoạn của QĐ 2463 thành lịch sử; nhà đầu tư Công ty Cổ phần Tập đoàn Châu Giang; sửa ref 12, 14, 26, 45, 49 (ngày GCN lần đầu 09/10/2026).
- **dacn-sct-vn 1.18.1**, **qlks-sct-vn 2.16.1**: sửa tên nhà đầu tư KCN Võ Lao (dacn ref 10 + du-an-hoan-thanh-2026.json; qlks ref 21).
- **check_facts.py**: rule `vo-lao-nha-dau-tu-tap-doan-chau-giang`.

## 02/12/2026 — vbhc-vn 2.46.0: khối Kính gửi nhiều nơi nhận theo bản Bạn sửa tay

- **vbhc-vn 2.46.0**: sổ lỗi L022 — khối Kính gửi nhiều nơi nhận (cả công văn cấp UBND tỉnh do Sở dự thảo) dựng khung bảng 2 cột không viền 3681 : 5409 twip, "Kính gửi:" căn phải ô trái, cơ quan nhận mỗi hàng ở ô phải từ hàng 2; mẫu vàng `examples/ubnd/cong-van-ubnd-chap-thuan-dang-ky-xay-dung-vbqppl.docx`; script mới `scripts/dung_kinh_gui.py`; `build_vb.py` luôn thay bảng Kính gửi cũ; R29 mở rộng sang /UBND, file lỗi r29b.

## 01/12/2026 (lần 9) — Lượt nâng cấp thứ Ba: 16 plugin từ bản tin EGOV 25/11–01/12/2026 (quy tắc hai tầng)

- **quy-hoach-ct-vn 1.12.0**: ref 17 (mới): Quy hoạch điện VIII điều chỉnh đợt lấy ý kiến 2 (10013/BCT-ĐL; 12126/UBND-KT; bảng ý kiến sở, ngành, Điện lực Lào Cai, các xã); điện mặt trời mái nhà (thông báo Mẫu 01 cấp xã, rà soát trụ sở cơ quan, Nghị quyết HĐND chuyển sang Sở Tư pháp thẩm định); Báo cáo 44/BC-ĐĐBQH giám sát điện lực; chấp thuận nhà đầu tư lưới điện theo NQ 253/2025/QH15, NĐ 272/2026/NĐ-CP (khung ý kiến 7947/SCT-KH); góp ý dự thảo Thông tư an toàn đập lần 2; đề xuất điều chỉnh quy hoạch tỉnh của xã Yên Bình (KCN, CCN Thịnh Hưng); SKILL.md ghi QĐ 768/QĐ-TTg đang điều chỉnh (bản thảo lần 4); ref 11 dẫn sang ref 17.
- **qlks-sct-vn 2.16.0**: ref 32 (mới): Nghị định 419/2026/NĐ-CP xử phạt vi phạm hành chính lĩnh vực khoáng sản (hiệu lực 15/01/2027, bãi bỏ phần khoáng sản NĐ 36/2020/NĐ-CP; lưu bản gốc PDF + bản chữ OCR); Hội đồng thẩm định đề án thăm dò kiện toàn theo QĐ 4167/QĐ-UBND ngày 05/11/2026 (thay QĐ 777, Sở Công Thương là cơ quan thường trực); đấu giá 02 khu vực nhóm II; lấy ý kiến cấp giấy phép khai thác — bãi bỏ quy định "quá hạn không trả lời coi như đồng ý" (khoản 26 Điều 2 NĐ 21/2026); nghĩa vụ sau cấp phép theo TT 54/2026/TT-BCT; khoáng sản nhóm IV; đóng cửa mỏ; Kết luận thanh tra 708/KL-TTCP; dự thảo QĐ tỷ lệ khoáng sản nguyên khai. Sửa dữ kiện lỗi thời ở SKILL.md (nghiệp vụ 6, 11) và ref 01, 08, 10, 21, 25, 26, 28.
- **kccn-sct-vn 1.76.0**: ref 64 (mới): bản trình lại CCN Tân Hợp, Bản Phiệt 1 (7983, 7984/BC-SCT, 8009, 8011/TTr-SCT) và việc lấy ý kiến Ủy viên UBND tỉnh; khuôn Tờ trình 11 mục, khuôn dự thảo QĐ thành lập sau NĐ 303/2026 (lỗi chép nhầm Nơi nhận); ý kiến Sở Xây dựng về CCN Bát Xát; rà soát đề xuất KCN, CCN phát sinh sau QĐ 525 (10199/UBND-TH); CCN Thịnh Hưng chuyển sang doanh nghiệp làm chủ đầu tư (533/TTr-UBND); Phú Thịnh 6 hoàn thiện hồ sơ; ý kiến tiêu chí lựa chọn chủ đầu tư CCN An Thịnh; khu tái định cư CCN Ngòi A (khoảng cách an toàn); CCN Y Can lùi khởi công 12/2026; chương trình gặp mặt doanh nghiệp KCN, CCN (9625, 9640, 9661/STC).
- **dacn-sct-vn 1.18.0**: ref 22 (mới): chủ trương đầu tư thủy điện Chu Linh 8,6 MW (QĐ 4401) và Sim San 8,0 MW (QĐ 4389); khuôn ý kiến của Sở về phương án cấp điện (7892/SCT-KH) và khi nội dung không thuộc lĩnh vực Sở (7725/SCT-KH); dự án vật liệu xây dựng xã Yên Bình chờ ý kiến Sở (9028/STC-TĐ).
- **attp-sct-vn 1.13.0**: ref 14 (mới): Sở Y tế đề nghị tạm dừng trình thành lập Chi cục An toàn thực phẩm (739/BC-SYT) nên Sở Công Thương vẫn làm đủ nhiệm vụ ATTP; ý kiến của Sở (7888/SCT-CN); dự thảo sửa QĐ 3628; lộ trình theo KL 114-KL/TW; thẩm quyền cấp GCN cơ sở HTX Dược liệu xanh Tả Phìn (8054/SCT-CN, 6489/CV-SYT).
- **sct-laocai-org-vn 2.18.0**: ref 08 (mới): vị trí việc làm theo KL 131-KL/TW (mốc 28/11–05/12/2026) và lỗi kê khai Trung ương chỉ ra; kiểm điểm, xếp loại năm 2026 (hạn gửi Sở Nội vụ 14h 02/12/2026); QĐ 4482/QĐ-UBND.
- **atvsld-sct-vn 1.4.0**: ref 07 (mới): Thông tư 77/2026/TT-BCT ngày 30/11/2026 sửa TT 09/2017/TT-BCT về kiểm định kỹ thuật an toàn lao động (hiệu lực 15/02/2027); lưu bản gốc PDF + bản chữ OCR vào van-ban-goc/.
- **xp-sct-vn 1.11.0**: ref 12 (mới): báo cáo thực hiện kết luận thanh tra 176/KL-TTCP, 2681/KL-TTCP (hạn 05/12/2026); số hóa hồ sơ thanh tra Nhóm II; rà soát nghị định xử phạt theo Luật Sở hữu trí tuệ 61/2026/QH16; cảnh báo viện dẫn Luật Xử lý vi phạm hành chính.
- **bvmt-sct-vn 1.14.0**: ref 16 (mới): Ban Chỉ đạo tín chỉ carbon; báo cáo công tác bảo vệ môi trường năm 2026 (12358/UBND-KT); dự thảo Chương trình hành động quốc gia cải thiện ô nhiễm môi trường tại cụm công nghiệp (12345/UBND-KT).
- **sd-vlncn-sct-vn 2026.12.01**: ref 15 (mới): Luật sửa đổi Luật 42/2024/QH15 và Luật PCCC (Quốc hội thông qua 20/11/2026, hiệu lực 01/3/2027 — theo dự thảo kế hoạch kèm 12191/UBND-NC, chưa có toàn văn Luật); lộ trình sửa văn bản phân cấp VLNCN năm 2027; nhiệm vụ dịp Tết 2027.
- **kho-vlncn-sct-vn 1.17.0**: ref 12 (mới): Luật sửa đổi Luật 42/2024/QH15 (hiệu lực 01/3/2027, chưa có toàn văn) và tác động tới kho VLNCN; lộ trình văn bản 2027.
- **pccc-sct-vn 1.8.0**: ref 17 (mới): Luật sửa đổi Luật PCCC và CNCH thông qua 20/11/2026 (hiệu lực 01/3/2027, chưa có toàn văn); kế hoạch triển khai của tỉnh (12191/UBND-NC; ý kiến Sở 8075/SCT-CN); tăng cường phòng, chống cháy, nổ (12137/UBND-NC).
- **hc-sct-vn 1.16.0**: ref 23 (mới): kiến nghị cấp giấy phép nhập khẩu hóa chất nhóm 1 theo kỳ (1586/PC-VPUBND); đối chiếu NĐ 24/2026/NĐ-CP — styrene thuộc nhóm 1, hỗn hợp trên 1% phải có giấy phép; phúc đáp hồ sơ 8192, 8193/SCT-CN.
- **dat-dai-sct-vn 1.5.0**: ref 14 (mới): hồ trong danh mục không được san lấp thì không được lấn làm cụm công nghiệp (3443/TNN-HTB); đất sau đóng cửa mỏ do Chủ tịch UBND xã thu hồi.
- **vbhc-vn 2.45.2**: reference/the-thuc-van-phong.md: thêm 5 điểm thể thức dự thảo nghị quyết HĐND theo ý kiến thẩm định của Sở Tư pháp (2714/STP-XDVBQPPL).
- **xd-sct-vn 1.10.5**: ref 08 mục B: thẩm quyền thẩm định công trình mỏ khoáng sản nhóm II, III còn chờ Bộ hướng dẫn.
- **ho-so-sct-vn 1.0.10**: chép lại trang-thai/ — tạo 3 hồ sơ (trả lời kiến nghị sau giám sát của Đoàn ĐBQH về điện lực; đề xuất điều chỉnh quy hoạch tỉnh của xã Yên Bình; thành lập CCN Thịnh Hưng), ghi nhật ký 15 hồ sơ.
- **registry**: NĐ 419/2026 đã đối chiếu bản gốc (hiệu lực 15/01/2027; thay phần khoáng sản NĐ 36/2020); thêm TT 77/2026/TT-BCT (hiệu lực 15/02/2027).

## 01/12/2026 (lần 8) — qlks-sct-vn 2.15.0 — Thông tư 54/2026/TT-BCT (khai thác, thu hồi khoáng sản)

- **qlks-sct-vn 2.15.0**: lưu bản gốc (Word, PDF, `.txt`) Thông tư 54/2026/TT-BCT ngày 15/9/2026; ref 31 mới — mẫu hồ sơ thu hồi khoáng sản Phụ lục IV (mẫu 02 chép lại), báo cáo định kỳ mẫu 06 Phụ lục V, đối chiếu với Phụ lục III TT 36/2025 (lịch sử); ref 16 cập nhật căn cứ mẫu và thời hạn NĐ 21/2026; ref 25 sửa thẩm quyền đăng ký thu hồi vụ KCN Phú Xuân.

## 01/12/2026 (lần 7) — vbhc-vn 2.45.1 — Khối ký: chỉ câu kết đi cùng, mức dư 3 dòng x số trang

- **vbhc-vn 2.45.1**: `giu_khoi_ky.py` chỉ giữ câu kết + dòng trống đi cùng khối ký (bản 2.45.0 khóa cả mục cuối làm Word để trống nửa trang — Bạn chỉ ra 01/12/2026); mức dư tối thiểu trên trang ký = 3 dòng x số trang. Sổ lỗi L021 bổ sung.

## 01/12/2026 (lần 6) — vbhc-vn 2.45.0 — Khóa khối ký, trang ký dư tối thiểu 3 dòng (L021)

- **vbhc-vn 2.45.0**: `scripts/giu_khoi_ky.py` (mới) khóa khối Nơi nhận - ký không gãy, không nhảy trang và đo số dòng dư dưới tên người ký; `kiem_tra_truoc_khi_giao.py --tu-sua` tự khóa, thêm mục 4 `[FAIL KHOIKY]` khi trang ký dư dưới 3 dòng (bản dựng vừa khít thì mở bằng Word khối ký nhảy trang — Bạn chỉ ra 01/12/2026). Sổ lỗi L021, checklist dòng 6a.

## 01/12/2026 (lần 5) — dacn-sct-vn 1.17.0, qlks-sct-vn 2.14.2 — Thông báo 1244-TB/TU (kết luận Thường trực Tỉnh ủy làm việc với Sở Công Thương)

- **dacn-sct-vn 1.17.0**: ref 21 — phần ngoài khu, cụm công nghiệp của TB 1244-TB/TU ngày 11/11/2026: hạn chế kèm số liệu, nhiệm vụ có mốc (172 giấy phép khai thác, Hồ Bốn 2, Lán Bò, 16 thôn bản, Kim Thành, giải ngân 100%), kiến nghị (XNK 2026 4.171 triệu USD, thanh tra 02 dự án, cát bão số 10). Phần KCN, CCN giữ ở kccn ref 57.
- **qlks-sct-vn 2.14.2**: ref 09 mục II thêm TB 1244-TB/TU (phần khoáng sản).
- **trang-thai/trien-khai-thong-bao-1244-tb-tu-phong-qlcn**: nhật ký 01/12/2026.

## 01/12/2026 (lần 4) — kccn-sct-vn 1.75.0, registry — Quyết định 3127/QĐ-BCT (thủ tục thành lập, mở rộng cụm công nghiệp); rà pháp luật tuần 01/12

- **kccn-sct-vn 1.75.0**: lưu bản gốc (Word, `.txt`) Quyết định 3127/QĐ-BCT ngày 23/11/2026 công bố thủ tục "Thành lập, mở rộng cụm công nghiệp" sửa đổi, hiệu lực 18/12/2026, thay mục 64B phần A Phụ lục I QĐ 1040/QĐ-BCT; ref 63 — trình tự, thời hạn (tổng 37 ngày làm việc), hồ sơ, mẫu, điều kiện.
- **registry**: cập nhật theo lượt rà pháp luật trên mạng 01/12/2026 (chi tiết ở báo cáo `theo-doi/ra-phap-luat/2026-12-01.md` kho riêng tư).

## 01/12/2026 — vbhc-vn 2.44.4 — Sổ lỗi L020: trình bày tiêu đề "Phần"

- **vbhc-vn 2.44.4**: "Phần I", "Phần II" đứng riêng một dòng canh giữa, tiêu đề in hoa đậm ở dòng dưới (Phụ lục I Nghị định 30/2020/NĐ-CP); không viết "PHẦN THỨ NHẤT. …" liền đoạn thân.

## 01/12/2026 (lần 2) — vbhc-vn 2.44.3 — Xác định đúng nơi nhận bài tham gia ý kiến

- **vbhc-vn 2.44.3**: sổ lỗi L019 và quy ước tại `reference/the-thuc-van-phong.md` — "Kính gửi" của bài tham gia ý kiến là đơn vị soạn dự thảo, xác định từ dòng Lưu, ký hiệu, người lưu tệp của dự thảo.

## 01/12/2026 — kccn-sct-vn 1.74.0 — Bản gốc Nghị định 35/2022/NĐ-CP và các văn bản sửa đổi; khu công nghiệp sinh thái

- **kccn-sct-vn 1.74.0**: lưu bản gốc (Word, PDF, `.txt`) NĐ 35/2022/NĐ-CP, NĐ 70/2023/NĐ-CP, NĐ 129/2025/NĐ-CP; ref 62 — bảng đối chiếu văn bản sửa đổi, tiêu chí khu công nghiệp sinh thái (Điều 37), trách nhiệm cơ sở dữ liệu của Ban Quản lý (khoản 3, khoản 5 Điều 36), cách phân vai Sở và Ban.
- **registry**: NĐ 35/2022 ghi hiệu lực 15/7/2022.

## 29/11/2026 (lần 6) — kccn-sct-vn 1.73.0, ho-so-sct-vn — Giấy phép môi trường CCN Phú Thịnh 1

- **kccn-sct-vn 1.73.0**: lưu bản gốc ký số Giấy phép môi trường 4421/GPMT-UBND ngày 27/11/2026 (KT. Chủ tịch UBND tỉnh, PCT Phan Trung Bá) cấp Liên danh Đông Đô – Số 9 Bắc Giang cho hạ tầng CCN Phú Thịnh 1, kèm `.txt`; ref 61 tóm tắt nội dung cấp phép; rule `phu-thinh-1-da-co-gpmt`.
- **trang-thai/ccn-phu-thinh-1**: thêm văn bản đã phát hành, bước đã xong.

## 29/11/2026 (lần 5) — hc-sct-vn 1.15.0, pccc-sct-vn 1.7.0, dat-dai-sct-vn 1.4.0, kccn-sct-vn 1.72.3, xd-sct-vn 1.10.4 — Văn bản gốc từ hồ sơ kho chứa hóa chất Bát Xát

- **hc-sct-vn 1.15.0**: lưu bản gốc QCVN 05A:2020/BCT (bản 2020); reference 05 thêm mục kho tồn trữ dùng công-ten-nơ, kho dạng bãi (đối chiếu Sửa đổi 1:2024, NĐ 26/2026, QCVN 06:2022/BXD).
- **pccc-sct-vn 1.7.0**: lưu bản gốc QCVN 06:2022/BXD; reference 09 ghi phạm vi áp dụng với nhà kho, cơ sở lưu trữ công-ten-nơ.
- **dat-dai-sct-vn 1.4.0**: lưu bản gốc NQ 08/2026/NQ-HĐND, NQ 36/2026/NQ-HĐND (sửa Bảng giá đất), QĐ 56/2025/QĐ-UBND; reference 12 ghi quy tắc vị trí, chiều sâu, tuyến đường còn lại.
- **kccn-sct-vn 1.72.3**: lưu bản gốc QĐ 409/QĐ-BXD ngày 11/4/2025; reference 20 ghi hệ số vùng 1 và suất vốn kho chuyên dụng.
- **xd-sct-vn 1.10.4**: lưu bản gốc TCVN 4604:2012.

## 29/11/2026 (lần 4) — bvmt-sct-vn 1.13.0, vbhc-vn 2.44.2, dacn-sct-vn 1.16.5 — Văn bản gốc từ hồ sơ bổ sung ngành nghề KCN Trấn Yên

- **bvmt-sct-vn 1.13.0**: lưu bản gốc NĐ 05/2025/NĐ-CP ngày 06/01/2025 (sửa NĐ 08/2022; .txt OCR). Ref 03: GATE 0b bổ sung NQ 66.19 mục III khoản 3 phần A Phụ lục IX (KCN đang hoạt động tự quyết định bổ sung ngành nghề, tích hợp báo cáo BVMT định kỳ) và phần B mục II (phân quyền cấp GPMT cho Chủ tịch UBND tỉnh từ 01/7/2026); mục 4.2 ghi rõ khung Luật gốc tạm thời bị NQ 66.19 thay thế.
- **vbhc-vn 2.44.2**: lưu bản gốc NĐ 101/2026/NĐ-CP ngày 31/3/2026 hướng dẫn Luật Chuyển giao công nghệ (.txt OCR).
- **dacn-sct-vn 1.16.5**: lưu bản gốc QĐ 1710/QĐ-UBND ngày 16/5/2026 ban hành danh mục nhu cầu công nghệ tỉnh Lào Cai giai đoạn 2026-2030.

## 29/11/2026 (lần 3) — qlks-sct-vn 2.14.1 — Chỉnh 3 chỗ trong bảng giấy phép khai thác

- Số giấy phép 1319/GP-UBND; diện tích dòng 568/XN-UBND chờ đối chiếu; thay khối thống kê cũ bằng bảng tổng hợp toàn tỉnh (tệp `.xlsx` trong `du-lieu/`).

## 29/11/2026 (lần 2) — qlks-sct-vn 2.14.0 — Danh sách giấy phép khai thác khoáng sản bảng 03/9/2026

- Lưu bản gốc `.xls` và CSV 222 dòng vào `du-lieu/`; reference 10 mục I.4 (thống kê, giấy phép quá hạn, sắp hết hạn, cấp mới).

## 29/11/2026 — quy-hoach-ct-vn 1.11.0, qlks-sct-vn 2.13.0 — Dự thảo trình phê duyệt điều chỉnh Quy hoạch khoáng sản nhóm I (bản 10/2026): phần Lào Cai

- **quy-hoach-ct-vn 1.11.0**: lưu bản gốc 06 Phụ lục (PDF + `.txt`) Bạn gửi 29/11/2026; tệp trích nguyên văn phần Lào Cai; CSV tọa độ khép góc 1.433 điểm, 149 khu vực; reference 16. Dự thảo, chưa ký — chỉ tham khảo, góp ý, rà chồng lấn.
- **qlks-sct-vn 2.13.0**: reference 30 (bản trỏ sang quy-hoach-ct-vn ref 16).

## 27/11/2026 (lần 4) — kccn-sct-vn 1.72.2

- Ref 60: thêm Tờ trình của UBND tỉnh xin ý kiến Thường trực, Ban Thường vụ Đảng ủy UBND tỉnh về thành lập CCN (bộ ba văn bản).

## 27/11/2026 (lần 4) — Văn bản dài từ thuvienphapluat chuyển qua Google Docs (28 plugin)

- **Cả 28 plugin** (bản vá): khối "Lấy toàn văn…" thêm bước (8b): fetch trang trong Chrome → textarea → ctrl+c → Google Docs trong thư mục Drive "Văn bản QPPL tải từ thuvienphapluat" → `download_file_content` text/plain. Lý do: javascript_tool chỉ trả ~1.100 ký tự, get_page_text 50.000 ký tự, máy ảo bị các trang luật chặn.
- **CLAUDE.md**: bổ sung vào mục "Lấy toàn văn văn bản QPPL từ thuvienphapluat.vn"; lịch tự động thứ Ba 15:43.

## 27/11/2026 (lần 3) — Lượt cập nhật văn bản pháp luật mới, toàn văn lấy tự động từ thuvienphapluat.vn (6 plugin + máy kiểm)

Nguồn danh sách: báo cáo rà pháp luật tuần 24/11/2026. Toàn văn lấy qua Chrome của Bạn (thuvienphapluat.vn), chuyển qua Google Docs, đối chiếu số, ngày trên văn bản. Chưa lấy được trong lượt này: TT 47/2026/TT-BNNMT, VBHN 116/2026/VBHN-TT-BCT.

- **xp-sct-vn 1.10.0**: NĐ 412/2026/NĐ-CP (thay NĐ 45/2022): ref 09 mục E viết lại theo bản gốc (Đ5, 6, 15 k3, 72, 77 k1 l, 80 k2, 85, 86); ref 06 mục B, 00, 03, 08, 10, 90, checklist 03, 05, INDEX: Sở Công Thương không có thẩm quyền xử phạt, không lập biên bản môi trường từ 14/11/2026; mẫu 13 bỏ nhánh môi trường; lưu toàn văn .txt vào van-ban-goc/moi-truong/.
- **bvmt-sct-vn 1.12.0**: NĐ 412/2026/NĐ-CP thay NĐ 45/2022: SKILL.md, README, ref 01, 02, 06 — mức phạt, Đ72, Đ77 k1 l (công thương chỉ Đ46 KNK), Đ80 k2; bỏ mục dự thảo sửa NĐ 45.
- **kccn-sct-vn 1.72.0**: VBHN 137/2026/VBHN-TT-BCT ngày 10/11/2026 (hợp nhất TT 14/2024 + TT 69/2026): toàn văn vào van-ban-goc, ghi chú ref 55, SKILL.md; ref 34: NĐ 145/2025 bị bãi bỏ từ 01/12/2026 (NĐ 356/2026).
- **qlks-sct-vn 2.12.0**: NĐ 402/2026/NĐ-CP ngày 06/11/2026 sửa NĐ 114/2018 (hiệu lực 20/12/2026): toàn văn vào van-ban-goc; ref 17 bổ sung (bỏ nghĩa vụ Sở báo cáo vận hành hồ chứa thủy điện k5 Đ13; Sở được lấy ý kiến phương án cắm mốc chỉ giới đập thủy điện); ghi chú mẫu 07.
- **atvsld-sct-vn 1.3.0**: NĐ 418/2026/NĐ-CP ngày 20/11/2026 sửa NĐ 143/2024 (hiệu lực 05/01/2027): toàn văn vào van-ban-goc; ref 03 bổ sung UBND cấp xã báo tai nạn chết người trong 24 giờ.
- **vbhc-vn 2.44.0**: NĐ 356/2026/NĐ-CP ngày 14/9/2026 bãi bỏ 18 nghị định, một phần 6 nghị định (hiệu lực 01/12/2026): toàn văn vào van-ban-goc.
- **Máy kiểm** `scripts/check_facts.py` rule `nd-45-2022-moi-truong-thay-boi-nd-412-2026` (WARN); `registry/trang-thai.csv`: NĐ 412, 418, 402, 356/2026, VBHN 137/2026, NĐ 114/2018, NĐ 145/2025.

## 27/11/2026 — kccn-sct-vn 1.71.3, dacn-sct-vn 1.16.3

- kccn-sct-vn ref 60: khuôn Tờ trình Đảng ủy UBND tỉnh xin chủ trương Tỉnh ủy thành lập CCN + Phiếu trình Văn phòng UBND tỉnh; căn cứ Quy chế 19-QC/TU ngày 15/10/2026, 05-QC/ĐU ngày 12/01/2026; sổ lỗi L004; check_facts 2 rule mới; trang-thai Tân Hợp, Bản Phiệt 1 (mới).
- dacn-sct-vn ref 18: ngày Quy chế 19-QC/TU là 15/10/2026.

## 27/11/2026 (lần 2) — Bạn chốt: tài khoản thuvienphapluat luôn bấm Đồng ý khi đẩy người khác ra (28 plugin)

- **Cả 28 plugin** (nâng bản vá; sd-vlncn-sct-vn → 2026.11.27.2): khối lấy toàn văn trong SKILL.md — hiện cảnh báo "có 1 người khác bị Đăng xuất" thì bấm Đồng ý luôn, không hỏi Bạn (quy tắc cơ quan: ưu tiên người đăng nhập sau, người đang làm). Quy ước "hỏi Bạn trước" ở mục dưới là lịch sử.
- **CLAUDE.md**: sửa mục "Lấy toàn văn văn bản QPPL từ thuvienphapluat.vn".

## 27/11/2026 — Bạn chốt: tự động lấy toàn văn văn bản QPPL từ thuvienphapluat.vn (28 plugin + máy kiểm)

Bạn hướng dẫn quy trình ngày 26/11/2026 (phiên đã lấy được toàn văn), 27/11/2026 yêu cầu ghi vào mọi plugin và tự động làm khâu này.

- **Cả 28 plugin** (nâng bản vá; sd-vlncn-sct-vn → 2026.11.27): SKILL.md thêm khối "Lấy toàn văn văn bản quy phạm pháp luật từ thuvienphapluat.vn — TỰ ĐỘNG": kho không có → Claude in Chrome (hoặc trình duyệt tích hợp), `get_page_text` + `javascript_tool` lấy phần Phụ lục sau mốc 50.000 ký tự, tài khoản cơ quan chỉ bấm Đăng nhập, hỏi Bạn trước khi đẩy người khác ra, đóng tab, đối chiếu số hiệu, lưu `.txt` vào `van-ban-goc/`, dựng Word khi cần. Mỗi plugin có `CHANGELOG-v2026.11.27.md`.
- **CLAUDE.md**: mục mới cùng tên.
- **Máy kiểm** `scripts/check_facts.py` rule `thuvienphapluat-khong-dung-webfetch` (WARN).

## 26/11/2026 (lần 2) — Bạn chốt: KCN Trấn Yên chuyển sang nhóm đang hoạt động (2 plugin + máy kiểm)

- **kccn-sct-vn 1.71.0**: 07 KCN đang hoạt động (Tằng Loỏng, Đông Phố Mới, Bắc Duyên Hải, Phía Nam, Âu Lâu, Minh Quân, Trấn Yên); nhóm đang GPMB còn 05 khu (Cam Đường, Võ Lao, Phú Xuân, Phú Xuân 1, Bản Qua). Sửa sổ lỗi L001, reference 59, SKILL.md.
- **bpb-sct-vn 1.8.3**: ghi chú trong mẫu bài phát biểu 28/10/2026 — chia nhóm cũ là lịch sử.
- **Máy kiểm** `scripts/check_facts.py` rule `kcn-dang-hoat-dong-thieu-khu`: bắt thêm danh sách thiếu Trấn Yên.

## 26/11/2026 — Số liệu ước cả năm 2026, chỉ tiêu 2027 và hiện trạng KCN, CCN theo dự thảo Báo cáo KTXH trình kỳ họp thứ 9 HĐND tỉnh (2 plugin)

Bạn gửi gói tài liệu Tờ trình số 1451-TTr/ĐU ngày 25/11/2026 của Đảng ủy UBND tỉnh kèm dự thảo Báo cáo (chưa có số) và biểu chỉ tiêu.

- **dacn-sct-vn 1.16.0**: reference 20 — ước cả năm 2026, chỉ tiêu 2027 (IIP 112%, GTSXCN 85.171 tỷ, XNK 7.100 triệu USD — Sở đề xuất 4.800), dự án mới, năng lượng, 5 cảnh báo số liệu; mốc mới nhất chuyển từ ref 12 sang ref 20.
- **kccn-sct-vn 1.70.0**: reference 59 — 12 KCN / 26 CCN, 4.578,66 ha, lấp đầy 81,4% / 62%, 04 CCN mới; cảnh báo 07 ≠ 06 khu đang hoạt động (L001).

## 25/11/2026 (lần 3) — Ranh giới số hóa 09 sơ đồ quy hoạch khoáng sản nhóm I tỉnh Lào Cai (2 plugin)

Bạn gửi file KMZ tổng hợp ranh giới 123 khu vực (bản vẽ 3.3, 3.4, 4.6, 8.4, 8.5, 9.3, 11.2, 11.3, 12), yêu cầu lưu cả file gốc vào plugin quy hoạch và plugin khoáng sản.

- **quy-hoach-ct-vn 1.10.0**: `du-lieu/` (KMZ gốc, CSV 1.129 điểm, bảng Word), reference 15, script `tra_toa_do_quy_hoach.py`; đối chiếu Phụ lục VI dự thảo điều chỉnh QĐ 866: 113/123 khu vực khớp, 10 khu vực lệch.
- **qlks-sct-vn 2.11.0**: bản chép dữ liệu và script, reference 29 (dùng trong rà chồng lấn dự án, CCN, khu đấu giá).

## 25/11/2026 (lần 2) — Bạn chốt: vận chuyển hàng hóa nguy hiểm, PCCC chuyển sang PGĐ Hoàng Văn Thuân (6 plugin)

QĐ 7750/QĐ-SCT không ghi đích danh hai lĩnh vực này; Bạn chốt 25/11/2026 chuyển sang PGĐ Thuân cùng hóa chất, vật liệu nổ công nghiệp. Khu công nghiệp,
an toàn ngành khác, chất lượng sản phẩm hàng hóa vẫn giữ "dự kiến PGĐ Chiến".

- **sct-laocai-org-vn 2.17.0**: SKILL.md (lưu ý cốt lõi, bảng routing, khối người ký, hướng dẫn mục 5, sai lầm thường gặp, bảng liên kết plugin), reference 07 mục E, F, `data/phan-cong-ky.json` (HHNH, PCCC → Hoàng Văn Thuân): vận chuyển hàng hóa nguy hiểm và PCCC ngành Công Thương do **PGĐ Hoàng Văn Thuân** ký — Bạn chốt 25/11/2026 (QĐ 7750/QĐ-SCT không ghi đích danh hai lĩnh vực này). Giấy phép vận chuyển 07/10–16/11/2026 do PGĐ Nguyễn Đình Chiến ký là lịch sử.
- **hnh-sct-vn 1.20.0**: Người ký Giấy phép, công văn hoàn thiện hồ sơ HHNH: **KT. GIÁM ĐỐC - PHÓ GIÁM ĐỐC Hoàng Văn Thuân** — Bạn chốt 25/11/2026 (cùng hóa chất, VLNCN theo QĐ 7750/QĐ-SCT). Giấy phép 07/10–16/11/2026 (6369/GP-SCT … 7680/GP-SCT) do PGĐ Nguyễn Đình Chiến ký — lịch sử. Sửa SKILL.md, reference 14, 16.
- **pccc-sct-vn 1.6.0**: Reference 01 mục 3.1, mẫu 01: PCCC ngành Công Thương do **PGĐ Hoàng Văn Thuân** ký — Bạn chốt 25/11/2026; giai đoạn 05/10–24/11/2026 ghi dự kiến PGĐ Nguyễn Đình Chiến là lịch sử.
- **vbhc-vn 2.43.5**: SKILL.md điều cấm 5, `reference/quy-tac-bat-bien.md` quy tắc 6, `reference/cong-thuc-thuc-chien.md`: vận chuyển HHNH, PCCC do PGĐ Hoàng Văn Thuân ký (Bạn chốt 25/11/2026).
- **hc-sct-vn 1.14.1**: SKILL.md: Giấy phép vận chuyển HHNH, PCCC → PGĐ Hoàng Văn Thuân (Bạn chốt 25/11/2026).
- **sd-vlncn-sct-vn 2026.11.25.2**: Mẫu 01: ghi chú về QĐ 1696 / QĐ 2848 (HHNH) — nay PGĐ Hoàng Văn Thuân ký (Bạn chốt 25/11/2026); 07/10–16/11/2026 PGĐ Nguyễn Đình Chiến — lịch sử.
- **Máy kiểm** `scripts/check_facts.py`: rule `pgd-thuan-ky-hoa-chat-vlncn-tu-17-11` áp thêm cho hnh-sct-vn, pccc-sct-vn.

## 25/11/2026 — 18 plugin: Quyết định 7750/QĐ-SCT ngày 17/11/2026 phân công Ban Giám đốc Sở (thay QĐ 6320/QĐ-SCT)

Bạn gửi bản PDF ký số ngày 25/11/2026. Thay đổi làm đổi người ký từ 17/11/2026: **hóa chất, vật liệu nổ công nghiệp** và **xây dựng chuyên ngành Công Thương**
(trừ dự án năng lượng) về PGĐ Hoàng Văn Thuân; **Phòng Quản lý Khoáng sản** về PGĐ Phạm Năng Chung; PGĐ Nguyễn Đình Chiến vẫn phụ trách Phòng QLCN (cụm công
nghiệp, an toàn thực phẩm, khuyến công, phòng chống thiên tai). Vận chuyển hàng hóa nguy hiểm, PCCC, khu công nghiệp: QĐ 7750 không ghi đích danh — giữ
"dự kiến PGĐ Chiến", chờ Bạn xác nhận lại. Kiểm chứng trên sổ văn bản đi: 7937/GP-SCT, 7910/KH-SCT, 7908/SCT-CN ngày 23/11/2026 do PGĐ Thuân ký.

- **sct-laocai-org-vn 2.16.0**: reference 07 mới — tóm tắt, bảng đối chiếu QĐ 6320 ↔ QĐ 7750; viết lại mục Ban Giám đốc, bảng routing, khối người ký; `data/phan-cong-ky.json` thêm giai đoạn từ 17/11/2026.
- **vbhc-vn 2.43.4**: SKILL.md điều cấm 5, `reference/quy-tac-bat-bien.md` quy tắc 6, `reference/cong-thuc-thuc-chien.md`, `reference/bao-cao-dinh-ky-phong-qlcn.md`: người ký theo lĩnh vực từ 17/11/2026 theo QĐ 7750/QĐ-SCT (thay QĐ 6320/QĐ-SCT) — hóa chất, VLNCN, thẩm định - nghiệm thu công trình công nghiệp về PGĐ Hoàng Văn Thuân; địa chất, khoáng sản và Phòng Quản lý Khoáng sản về PGĐ Phạm Năng Chung; CCN, ATTP, khuyến công, PCTT vẫn PGĐ Nguyễn Đình Chiến. Không thêm quy tắc máy kiểm trong `qa_rules.py`.
- **hc-sct-vn 1.14.0**: Từ 17/11/2026 PGĐ phụ trách và người ký KT. GIÁM ĐỐC lĩnh vực hóa chất là **Hoàng Văn Thuân** (QĐ 7750/QĐ-SCT ngày 17/11/2026, thay QĐ 6320/QĐ-SCT); giai đoạn 05/10–16/11/2026 PGĐ Nguyễn Đình Chiến ghi là lịch sử; Thuân vắng → PGĐ Phạm Năng Chung. Sửa SKILL.md, ref 01, 10, 11, 14 (cột Người ký, khối ký mẫu, Trưởng đoàn kiểm tra), 16, `mau-ho-so/00`.
- **sd-vlncn-sct-vn 2026.11.25.1**: Từ 17/11/2026 Phiếu trình, Giấy phép `/GP-SCT`, công văn, báo cáo, kế hoạch kiểm tra VLNCN ký **KT. GIÁM ĐỐC / PHÓ GIÁM ĐỐC Hoàng Văn Thuân** (QĐ 7750/QĐ-SCT, thay QĐ 6320/QĐ-SCT). Viết lại đủ ba giai đoạn: đến 04/10/2026 PGĐ Thuân; 05/10–16/11/2026 PGĐ Chiến (lịch sử); từ 17/11/2026 PGĐ Thuân. Thuân vắng → PGĐ Phạm Năng Chung. Kiểm chứng: 7937/GP-SCT ngày 23/11/2026 do PGĐ Thuân ký; 7827/SCT-CN ngày 19/11/2026 còn do PGĐ Chiến ký.
- **kho-vlncn-sct-vn 1.16.0**: Từ 17/11/2026 văn bản kho VLNCN và kiểm tra công tác nghiệm thu kho ký **KT. GIÁM ĐỐC / PHÓ GIÁM ĐỐC Hoàng Văn Thuân** (QĐ 7750/QĐ-SCT ghi đích danh "vật liệu nổ công nghiệp" và "xây dựng chuyên ngành Công Thương"; thay QĐ 6320/QĐ-SCT); 05/10–16/11/2026 PGĐ Chiến là lịch sử; Thuân vắng → PGĐ Phạm Năng Chung. Kiểm chứng: 7908/SCT-CN ngày 23/11/2026 do PGĐ Thuân ký.
- **hl-vlncn-sct-vn 1.8.0**: Từ 17/11/2026 Kế hoạch, Thông báo, Công văn, Quyết định công nhận kết quả ký **KT. GIÁM ĐỐC / PHÓ GIÁM ĐỐC Hoàng Văn Thuân** (QĐ 7750/QĐ-SCT, thay QĐ 6320/QĐ-SCT). Kiểm chứng: KH 7910/KH-SCT ngày 23/11/2026 do PGĐ Thuân ký; KH 6421/KH-SCT, KH 6670/KH-SCT do PGĐ Chiến ký là lịch sử (05/10–16/11/2026). Thuân vắng → PGĐ Phạm Năng Chung.
- **xd-sct-vn 1.10.0**: QĐ 7750/QĐ-SCT ngày 17/11/2026 (thay QĐ 6320/QĐ-SCT) ghi đích danh "xây dựng chuyên ngành Công Thương (trừ các dự án thuộc lĩnh vực Năng lượng)" cho PGĐ Hoàng Văn Thuân ⇒ thẩm định BCNCKT, thiết kế, kiểm tra công tác nghiệm thu mọi công trình công nghiệp (mỏ, kho VLNCN, kho hóa chất, nhà máy) do PGĐ Thuân ký; công trình thuộc dự án năng lượng → PGĐ Nguyễn Trường Giang; Thuân vắng → PGĐ Phạm Năng Chung.
- **qlks-sct-vn 2.10.0**: Người ký theo QĐ 7750/QĐ-SCT ngày 17/11/2026 (thay QĐ 6320/QĐ-SCT): PGĐ Phạm Năng Chung phụ trách **Phòng Quản lý Khoáng sản** và "địa chất, khoáng sản (trừ lĩnh vực PGĐ Thuân phụ trách)"; PGĐ Hoàng Văn Thuân giữ "công nghiệp khai thác mỏ và chế biến khoáng sản", luyện kim, thiết kế mỏ, an toàn. Giai đoạn 05/10–16/11/2026 (PGĐ Thuân phụ trách Phòng) là lịch sử.
- **hnh-sct-vn 1.19.3**: Người ký Giấy phép vận chuyển HHNH giữ "dự kiến PGĐ Nguyễn Đình Chiến (phụ trách Phòng QLCN; Bạn chốt 06/10/2026)"; căn cứ đổi sang QĐ 7750/QĐ-SCT ngày 17/11/2026 (thay QĐ 6320/QĐ-SCT); QĐ 7750 không ghi đích danh HHNH — chờ Bạn xác nhận lại.
- **pccc-sct-vn 1.5.3**: Bảng lãnh đạo phụ trách (reference 01 mục 3.1) theo QĐ 7750/QĐ-SCT ngày 17/11/2026 (thay QĐ 6320/QĐ-SCT): PCCC ngành Công Thương giữ "dự kiến PGĐ Nguyễn Đình Chiến" (QĐ 7750 không ghi đích danh — chờ Bạn xác nhận lại); hóa chất, VLNCN, kho VLNCN, thẩm định - nghiệm thu công trình công nghiệp về PGĐ Hoàng Văn Thuân. Sửa mẫu 01.
- **tkm-sct-vn 1.5.5**: Người ký thẩm định thiết kế, dự án mỏ vẫn PGĐ Hoàng Văn Thuân; căn cứ đổi sang QĐ 7750/QĐ-SCT ngày 17/11/2026 (thay QĐ 6320/QĐ-SCT). Phòng Quản lý Khoáng sản từ 17/11/2026 do PGĐ Phạm Năng Chung phụ trách.
- **atvsld-sct-vn 1.2.1**: Người ký vẫn PGĐ Hoàng Văn Thuân; QĐ 7750/QĐ-SCT ngày 17/11/2026 ghi "vệ sinh an toàn lao động (trừ lĩnh vực Năng lượng)"; phần thuộc lĩnh vực năng lượng → PGĐ Nguyễn Trường Giang; Thuân vắng → PGĐ Phạm Năng Chung.
- **bvmt-sct-vn 1.11.1**: BVMT, công nghiệp môi trường, khí nhà kính vẫn trình PGĐ Hoàng Văn Thuân; căn cứ đổi sang QĐ 7750/QĐ-SCT ngày 17/11/2026 (thay QĐ 6320/QĐ-SCT). Hóa chất từ 17/11/2026 cũng do PGĐ Thuân (05/10–16/11/2026 PGĐ Chiến — lịch sử). Sửa SKILL.md, README.md, reference 07.
- **quy-hoach-ct-vn 1.9.1**: SKILL.md mục VI: ý kiến quy hoạch khoáng sản — PGĐ Hoàng Văn Thuân (khai thác mỏ, chế biến) hoặc PGĐ Phạm Năng Chung (địa chất, khoáng sản còn lại; phụ trách Phòng Quản lý Khoáng sản); ý kiến về VLNCN — PGĐ Thuân từ 17/11/2026; quy hoạch điện — PGĐ Nguyễn Trường Giang. Căn cứ: QĐ 7750/QĐ-SCT ngày 17/11/2026 (thay QĐ 6320/QĐ-SCT).
- **dacn-sct-vn 1.15.1**: Mẫu 02 công văn đôn đốc dự án: dự án hóa chất chuyển sang PGĐ Hoàng Văn Thuân từ 17/11/2026; PGĐ Nguyễn Đình Chiến giữ CCN, chế biến chế tạo; KCN ghi "QĐ 7750 không ghi đích danh". Reference 13 đổi căn cứ sang QĐ 7750/QĐ-SCT ngày 17/11/2026 (thay QĐ 6320/QĐ-SCT).
- **xp-sct-vn 1.9.1**: Reference 07 mục C, reference 01-vlncn-hoachat/07, mẫu 02 Kế hoạch kiểm tra: văn bản phân công Ban Giám đốc để viện dẫn từ 17/11/2026 là QĐ 7750/QĐ-SCT (thay QĐ 6320/QĐ-SCT); hóa chất, VLNCN, khai thác mỏ, ATVSLĐ → PGĐ Hoàng Văn Thuân; ATTP, CCN → PGĐ Nguyễn Đình Chiến; điện → PGĐ Nguyễn Trường Giang.
- **xp-hc-vlncn-sct-vn 1.7.2**: Reference 07: văn bản phân công Ban Giám đốc từ 17/11/2026 là QĐ 7750/QĐ-SCT (thay QĐ 6320/QĐ-SCT); hóa chất, VLNCN do PGĐ Hoàng Văn Thuân phụ trách.
- **kccn-sct-vn 1.69.1**: Reference 45: QĐ 7750/QĐ-SCT ngày 17/11/2026 thay QĐ 6320/QĐ-SCT, vẫn giao PGĐ Nguyễn Đình Chiến phụ trách Phòng QLCN và quản lý cụm công nghiệp.
- **Máy kiểm** `scripts/check_facts.py`: bỏ rule `pgd-chien-ky-hoa-chat-vlncn-hhnh` (mốc 05/10/2026, QĐ 6320); thêm `pgd-thuan-ky-hoa-chat-vlncn-tu-17-11`
  (dòng nói PGĐ Chiến ký hóa chất, VLNCN phải là câu lịch sử) và `qd-6320-da-thay-bang-7750` (dòng dẫn QĐ 6320 phải nêu kèm QĐ 7750 hoặc ghi "lịch sử").
- **Sổ đăng ký** `registry/trang-thai.csv`: thêm QĐ 7750/QĐ-SCT; QĐ 6320/QĐ-SCT ghi bị thay thế.

## 24/11/2026 (lượt nâng cấp thứ Ba) — 10 plugin theo bản tin EGOV 18–24/11/2026; nạp NĐ 415/2026/NĐ-CP; trạng thái 13 hồ sơ

Quy tắc hai tầng: tầng 1 đọc toàn văn 91/118 mục (27 mục chưa có toàn văn trong kho), tầng 2 lưu để tra 142 mục. Bảng đối chiếu ở kho riêng tư.

- **quy-hoach-ct-vn 1.9.0**: ref 14 mới — tổng hợp góp ý dự thảo Nghị quyết HĐND hỗ trợ điện mặt trời mái nhà (theo từng điều), vai trò Sở khi kiểm tra
  dự án điện đang vận hành, giấy phép hoạt động điện lực thủy điện, QH chung đô thị liên phường Nghĩa Lộ (phần cấp điện), 6 lỗi cần tránh.
- **qlks-sct-vn 2.9.0**: ref 28 mới — thẩm quyền mỏ nhóm II, III; Kế hoạch đấu giá đợt 3 (QĐ 4309/QĐ-UBND); lấy ý kiến khu vực đấu giá; lựa chọn tổ chức
  ở khu vực không đấu giá (Điều 59a NĐ 193/2025); cát sỏi sông Hồng; khoáng sản trong thẩm định chủ trương đầu tư (NĐ 96/2026); việc hạn 30/11.
- **kccn-sct-vn 1.69.0**: ref 58 mới — khuôn Báo cáo thẩm định cụm do doanh nghiệp làm chủ đầu tư (Tân Hợp) và cụm vốn ngân sách (4 cụm), CCN Bát Xát
  (bậc 4), tiêu chí lựa chọn chủ đầu tư Phú Thịnh 6, đề án di dời, KCN Tằng Loỏng, QĐ 4368/QĐ-UBND; danh mục KCN, CCN ghi chú 6 cụm.
- **dacn-sct-vn 1.15.0**: ref 19 mới — ý kiến phối hợp thẩm định phải nêu rõ thống nhất/không thống nhất; khuôn ý kiến nguồn nguyên liệu khoáng sản; ngưỡng xin chủ trương.
- **attp-sct-vn 1.12.0**: ref 13 — lịch Đề án thành lập Chi cục An toàn thực phẩm (KH 394/KH-SYT), bảng nhiệm vụ chuyển giao.
- **sct-laocai-org-vn 2.15.0**: ref 06 mới — tạm dừng tuyển dụng, điều chuyển (12027/UBND-NC), đầu mối đơn thư, chỉ tiêu 2027 (NQ 116-NQ/TU).
- **bvmt-sct-vn 1.11.0**: ref 15 mới — rà soát quan trắc môi trường, quy định bao bì EU (PPWR), đất đá thải mỏ, chỉ tiêu môi trường 2027.
- **xp-sct-vn 1.9.0**: ref 90 dòng 20 — NĐ 415/2026/NĐ-CP ngày 19/11/2026 (xử phạt khoa học và công nghệ, chuyển giao công nghệ; hiệu lực 05/01/2027);
  `van-ban-goc/` thêm bản gốc Word, PDF ký số, toàn văn `.txt`.
- **hc-sct-vn 1.13.0**: ref 22 — đề cương báo cáo kiểm tra phòng ngừa, ứng phó sự cố hóa chất; diễn tập.
- **kho-vlncn-sct-vn 1.15.0**: SKILL.md căn cứ 11 — cảnh báo QĐ 92/2026/QĐ-UBND có thể thay QĐ 11/2026/QĐ-UBND (chưa có bản ký).
- **Trạng thái hồ sơ** `trang-thai/`: tạo 3 hồ sơ (thanh-lap-cum-cong-nghiep-bat-xat; bao-cao-thuc-hien-nhiem-vu-tai-nghi-quyet-111…; bao-cao-kiem-diem-chi-dao-dieu-hanh…);
  ghi nhật ký 10 hồ sơ (ccn-tan-hop, thanh-lap-08-cum…, ccn-phu-thinh-1, ccn-thong-nhat-1, ccn-phu-thinh-6, chuyen-giao-quan-ly-an-toan-thuc-pham…, kho Lương Hà,
  huấn luyện Sông Đà 10.1, rà soát vị trí việc làm); gói claude.ai ho-so-sct-vn 1.0.3.
- **Sổ đăng ký**: nạp đề xuất từ bản tin EGOV; thêm NĐ 415/2026 (đã đối chiếu bản gốc) và 14 văn bản được viện dẫn (chưa đối chiếu bản gốc).

## 24/11/2026 — qlks-sct-vn 2.8.0: nạp Quyết định 95/2026/QĐ-UBND (phòng, chống thiên tai ở khu khai thác khoáng sản, khu công nghiệp); sổ đăng ký rà mạng tuần 24/11

- **qlks-sct-vn 2.8.0**: `van-ban-goc/` thêm QĐ 95/2026/QĐ-UBND ngày 29/10/2026 của UBND tỉnh Lào Cai (PDF bản quét + `.txt` OCR; hiệu lực 08/11/2026;
  bãi bỏ QĐ 09/2022/QĐ-UBND Lào Cai, QĐ 21/2022, 21/2023/QĐ-UBND Yên Bái); ref 27 mới (nghĩa vụ chủ mỏ khoản 2 Điều 3, trách nhiệm Sở khoản 3 Điều 7).
- **Sổ đăng ký** `registry/trang-thai.csv`: NĐ 412/2026/NĐ-CP thay NĐ 45/2022/NĐ-CP (xử phạt bảo vệ môi trường, 14/11/2026); NĐ 418/2026/NĐ-CP;
  VBHN 137/2026/VBHN-TT-BCT; TT 47/2026/TT-BNNMT; QĐ 46/2026/QĐ-TTg (hiệu lực 01/11/2026); các luật Quốc hội thông qua 20–21/11/2026 chưa có số
  hiệu ghi ở cột dự thảo của luật bị sửa (Luật 42/2024, 55/2024, 84/2015, 31/2024, 15/2012, Luật Bảo vệ môi trường) — đều "chưa đối chiếu bản gốc". Bổ sung: NĐ 114/2018 sửa bởi NĐ 402/2026 (an toàn đập, 20/12/2026); TT 26/2016/TT-BCT đã thay bằng TT 31/2025/TT-BCT; NĐ 356/2026 (bãi bỏ 18 nghị định, 01/12/2026).

## 23/11/2026 — xd-sct-vn 1.9.0, kho-vlncn-sct-vn 1.14.0: nạp Thông tư 32/2026/TT-BXD

- **xd-sct-vn 1.9.0**: `van-ban-goc/` thêm Thông tư số 32/2026/TT-BXD ngày 22/6/2026 (Word, PDF ký số, toàn văn `.txt`); ref 07 mục VI
  (bảng đối chiếu với NĐ 207/2026, Điều 4 kiểm định xây dựng, bãi bỏ các điều 2-9 và 19 TT 10/2021/TT-BXD); sổ đăng ký thêm TT 32/2026.
- **kho-vlncn-sct-vn 1.14.0**: ref 11 mục V, ref 01, ref 05, SKILL.md dẫn Điều 4 TT 32/2026 theo bản gốc, bỏ cảnh báo chưa xác minh; mẫu 11 mới
  (công văn hướng dẫn kho hiện hữu theo khung 01/7/2026), mẫu 03, 04 gắn cảnh báo khung cũ.

## 22/11/2026 (lần 4) — hc-sct-vn 1.12.0: đánh giá lại Văn bản 1709/SCT-CN, loại bỏ lập luận cũ không đúng pháp lý

- **hc-sct-vn 1.12.0**: ref 16 mục 1 viết lại (bảng đánh giá từng lý do của Văn bản 1709/SCT-CN ngày 01/4/2026), thêm mục 1a (10 nguyên tắc
  thẩm định cấp GCN, GP: trình tự hai bước, thẩm quyền trả lời không cấp, phạm vi Kế hoạch, Biện pháp cho hạng mục thay đổi, Mẫu 07);
  sửa SKILL.md và ref 01, 02, 03, 04, 06, 07, 14, 15; gỡ 3 tệp cũ trong `vi-du-thuc-te/gcn-tu-choi/`.

## 22/11/2026 (lần 3) — vbhc-vn 2.43.3: nạp Nghị định 22/2026/NĐ-CP

- **vbhc-vn 2.43.3**: `van-ban-goc/chua-phan-loai/` thêm Nghị định số 22/2026/NĐ-CP ngày 16/01/2026 (quy định chi tiết Luật Tiêu chuẩn và Quy chuẩn
  kỹ thuật) — Word, PDF, toàn văn `.txt`; sổ đăng ký thêm NĐ 22/2026.

## 22/11/2026 (lần 2) — vbhc-vn 2.43.2: nạp Nghị định 37/2026/NĐ-CP, Nghị quyết 22/2026/NQ-CP

- **vbhc-vn 2.43.2**: `van-ban-goc/chua-phan-loai/` thêm Nghị định số 37/2026/NĐ-CP ngày 23/01/2026 (quy định chi tiết Luật Chất lượng sản phẩm,
  hàng hóa; bản Word + toàn văn `.txt`) và Nghị quyết số 22/2026/NQ-CP ngày 29/4/2026 (cắt giảm thủ tục hành chính thuộc Bộ Công an; Word, PDF, `.txt`).

## 22/11/2026 — vbhc-vn 2.43.1, attp-sct-vn 1.11.1: nạp Thông tư 33/2026/TT-BCT, 34/2026/TT-BCT về chất lượng sản phẩm, hàng hóa

- **vbhc-vn 2.43.1**: `van-ban-goc/chua-phan-loai/` thêm Thông tư số 33/2026/TT-BCT (Danh mục sản phẩm, hàng hóa có mức độ rủi ro trung bình,
  mức độ rủi ro cao) và Thông tư số 34/2026/TT-BCT (quản lý chất lượng sản phẩm, hàng hóa), cùng ngày 30/6/2026, hiệu lực 01/7/2026 — Word, PDF, toàn văn `.txt`.
- **attp-sct-vn 1.11.1**: ref 08 ghi hiệu lực, văn bản bị thay thế của Thông tư 34/2026/TT-BCT theo bản gốc. Sổ đăng ký: TT 33/2026, TT 41/2023, TT 36/2019.

## 21/11/2026 (lần 3) — sct-laocai-org-vn 2.14.0: lãnh đạo Chi cục Quản lý thị trường; mã vị trí việc làm và cách lập hồ sơ

- **sct-laocai-org-vn 2.14.0**: ref 04 mục D — phân công lãnh đạo Chi cục theo QĐ 149/QĐ-QLTT ngày 08/9/2025; ref 05 mục 8 — mã vị trí
  việc làm, quỹ giờ 1.904, mức thời gian dùng chung, cách chạy bộ 09 biểu. Hồ sơ trạng thái mới `ra-soat-vi-tri-viec-lam-2027-2031`.

## 21/11/2026 (lần 2) — kccn-sct-vn 1.68.1: quản lý dự án CCN vốn ngân sách do UBND xã quyết định

- **kccn-sct-vn 1.68.1**: Bạn chốt 21/11/2026 — giao Ban Quản lý dự án hay Trung tâm Dịch vụ tổng hợp do UBND xã quyết định; dự thảo
  QĐ thành lập các cụm nhỏ vùng đặc biệt khó khăn không ấn định diện tích tối thiểu cho doanh nghiệp công nghệ cao (ref 11 mục C).

## 21/11/2026 — kccn-sct-vn 1.68.0: Luật Đầu tư công 58/2024/QH15; UBND cấp xã là chủ đầu tư CCN vốn ngân sách

- **kccn-sct-vn 1.68.0**: lưu bản gốc Luật Đầu tư công số 58/2024/QH15 (Word, PDF, .txt) Bạn gửi; Bạn chốt 21/11/2026 UBND xã,
  phường là chủ đầu tư dự án hoàn thiện hạ tầng CCN vốn ngân sách nhà nước theo Luật Đầu tư công (khoản 7 Điều 4, khoản 4 Điều 38);
  ref 01, ref 11; rule `ccn-ngan-sach-chu-dau-tu-ubnd-xa` trong `check_facts.py`.

## 19/11/2026 (lần 3) — vbhc-vn 2.43.0: cấm lề đoạn âm ở trích yếu công văn

- **vbhc-vn 2.43.0**: trích yếu nới bằng lề đoạn âm bị Word cắt chữ hai bên khi xuất PDF → `noi_o_trich_yeu.py` nới ô bằng lưới bảng;
  R30 (FAIL) + file lỗi; sổ lỗi L018; L015 sửa cách chỉnh.

## 19/11/2026 (lần 2) — vbhc-vn 2.42.0: khung khối Kính gửi nhiều nơi nhận

- **vbhc-vn 2.42.0**: Kính gửi từ hai cơ quan trở lên dựng khung bảng 2 cột không viền, ô trái "Kính gửi:" căn phải, cơ quan đầu
  thấp hơn một dòng (Bạn chốt 19/11/2026 theo bản sửa tay). `build_vb.py` tự dựng khung; R29 (WARN) + file lỗi; sổ lỗi L017; Quy tắc 27(a).

## 19/11/2026 — kccn-sct-vn 1.67.4: bản gốc QĐ 2927/QĐ-HĐ tiêu chí lựa chọn chủ đầu tư CCN Tân Nguyên

- **kccn-sct-vn 1.67.4**: lưu `van-ban-goc/2026.08.19-2927.QD.HD-Tieu-chi-lua-chon-CDT-CCN-Tan-Nguyen.pdf` + `.txt` (export-ignore, ≥ 3 MB);
  ref 27 mục A ghi Điều 3 (05 điều kiện tiên quyết, khoản 2 vốn chủ sở hữu đã kiểm toán), Điều 6. Sổ cái văn bản gốc dựng lại.
- `trang-thai/ccn-tan-nguyen.md`: công văn trả hồ sơ bản 2 dẫn khoản 2 Điều 3 Quy định kèm QĐ 2927.

## 18/11/2026 (lần 3) — kccn-sct-vn 1.67.3: thẩm quyền, điều kiện thu hồi đất khi di dời cụm công nghiệp

- **kccn-sct-vn 1.67.3**: ref 45 mục 16–19 — Điều 5, 9, 10 NĐ 151/2025 hết hiệu lực từ 31/01/2026 (NĐ 49/2026); thẩm quyền theo Điều 83 Luật
  Đất đai, khoản 1 Điều 14 NĐ 49/2026, Điều 3 QĐ 40/2026/QĐ-UBND; điều kiện Điều 80; quản lý hiện trạng; giảm tiền thuê lại đất cho DNNVV.
- `check_facts.py`: rule `nd151-dieu-5-9-10-het-hieu-luc`. `trang-thai/ccn-dam-hong.md`: bản 6 hồ sơ trình Đề án.

## 18/11/2026 (lần 2) — kccn-sct-vn 1.67.2: căn cứ bảo vệ doanh nghiệp thứ cấp khi di dời cụm công nghiệp

- **kccn-sct-vn 1.67.2**: ref 45 — điểm m khoản 3 Điều 124 Luật Đất đai, Điều 44a NĐ 102/2024 (NĐ 49/2026); phạm vi khoản 6 Điều 202; thẩm quyền
  hỗ trợ khác chuyển UBND cấp xã (khoản 12 Điều 3 NQ 254/2025/QH15); thông báo thu hồi 120 ngày; phân định trách nhiệm có lợi cho Sở.

## 18/11/2026 — kccn-sct-vn 1.67.1: điểm soát Đề án di dời CCN sau tổng hợp ý kiến; trạng thái Đầm Hồng

- **kccn-sct-vn 1.67.1**: ref 45 thêm 5 điểm soát Đề án di dời (căn cứ bị thay: Luật Đầu tư 143/2025/QH15, Luật Xây dựng 135/2025/QH15,
  QĐ 49/2026/QĐ-UBND bãi bỏ QĐ 15/2024/QĐ-UBND tỉnh Yên Bái; phạm vi Sở Tài chính; công nghệ lạc hậu; ranh giới từng phường) và cách lập
  Phụ lục tổng hợp ý kiến; `trang-thai/ccn-dam-hong.md` ghi 7 văn bản trả lời 7485/SCT-CN.

## 18/11/2026 — attp-sct-vn 1.11.0, sct-laocai-org-vn 2.13.0: QĐ 68, 53, 1436/QĐ-UBND; Đề án Chi cục ATTP

- **attp-sct-vn 1.11.0**: lưu bản gốc QĐ 68/QĐ-UBND ngày 09/01/2026 (ủy quyền đến hết 28/02/2027; Mục IX: 3 nhiệm vụ, 10 TTHC ATTP) — ref 11; ref 13 mục bổ sung Đề án thành lập Chi cục ATTP trực thuộc Sở Y tế (KL 114-KL/TW, CV 6211/SYT-TCCB).
- **sct-laocai-org-vn 2.13.0**: lưu bản gốc QĐ 53/QĐ-UBND ngày 01/7/2025 (Chi cục QLTT) — ref 04 mục C; QĐ 1436/QĐ-UBND ngày 29/4/2026 (56 vị trí việc làm) — ref 05 mục 7.
- `trang-thai/`: hồ sơ chuyển giao ATTP về Sở Y tế — ghi nhật ký bản hoàn thiện.

## 17/11/2026 — Lượt nâng cấp thứ Ba (hai tầng): 9 plugin (kccn, dacn, quy-hoach, attp, bvmt, qlks, xd, hc, sct-laocai-org)

- Đọc toàn văn mục tầng 1 bản tin egov1 13, 16, 17/11/2026; bảng đối chiếu ở kho riêng tư (`theo-doi/nang-cap-plugin/2026-11-17.md`).
- **kccn-sct-vn 1.67.0**: ref 57 (TB 1244-TB/TU, 11721/UBND-KT, 7668/SCT-KH; QĐ 4274, 4268/QĐ-UBND; khuôn ý kiến sở, ngành; Đề án KCN Tằng Loỏng sinh thái lần 4), ref 12 (An Thịnh, Tân Hợp, Bản Phiệt 1).
- **dacn-sct-vn 1.14.0**: ref 18 (khuyến công đợt 2 năm 2026; chủ trương đầu tư thủy điện Khe Mạng, Trung Chải, nhà máy gỗ CCN Thịnh Hưng), sổ danh mục dự án +3.
- **quy-hoach-ct-vn 1.8.0**: ref 13 (điện mặt trời mái nhà hộ gia đình, NĐ 407/2026/NĐ-CP — lưu bản gốc, an toàn đập phân cấp xã, giấy phép hoạt động điện lực, Bộ tiêu chí giám sát quy hoạch tỉnh); SKILL.md bổ sung Luật Quy hoạch 112/2025/QH15, NĐ 70/2026/NĐ-CP.
- **attp-sct-vn 1.10.0**: ref 13 (truyền thông Luật ATTP sửa đổi — chưa thông qua; Thông báo 150/2026 Hải quan Trung Quốc).
- **bvmt-sct-vn 1.10.0**: ref 14 (KH 503/KH-UBND, QĐ 2805/QĐ-BCT, phân công 7688/SCT-CN; QĐ 4256/QĐ-UBND bãi bỏ QĐ 3459).
- **qlks-sct-vn 2.7.0**: ref 26 (thông báo kế hoạch thăm dò sau cấp phép; dự thảo Thông tư xuất khẩu khoáng sản; kế hoạch đấu giá 2026).
- **xd-sct-vn 1.8.0**: ref 12 (từ chối, dừng thẩm định Báo cáo nghiên cứu khả thi theo Điều 35–36 NĐ 217/2026).
- **hc-sct-vn 1.11.0**: ref 22 (đợt kiểm tra phòng ngừa, ứng phó sự cố hóa chất; Hội nghị phổ biến Luật Hóa chất 20/11/2026).
- **sct-laocai-org-vn 2.12.0**: ref 05 (vị trí việc làm, biên chế 2027–2031).
- `trang-thai/`: tạo 4 hồ sơ (CCN An Thịnh; triển khai TB 1244 Phòng QLCN; góp ý Đề án KCN Tằng Loỏng sinh thái; trả lời phỏng vấn Báo Tiền Phong về KCN, CCN), ghi nhật ký 6 hồ sơ. Registry: NĐ 407/2026.

## 17/11/2026 — vbhc-vn 2.41.1: thư gửi chuyên viên chỉ tới Gmail

- **vbhc-vn 2.41.1**: quy tắc 6 — khi Bạn bảo "hoàn thiện", thư gửi chuyên viên chỉ tới Gmail, không gửi hộp thư công vụ; người chưa có Gmail thì soạn tin Zalo. `check_facts.py` thêm rule `thu-chi-gui-gmail`; CLAUDE.md cập nhật mục Nơi nhận, dòng Lưu và thư gửi chuyên viên.

## 17/11/2026 — skcn-vn 1.3.0: phần Quản lý thuốc

- skcn-vn 1.3.0: nhận diện thuốc từ ảnh, liều theo tờ hướng dẫn, rà trùng hoạt chất và va chạm nền bệnh, theo dõi đợt kháng sinh (mốc ngày 3, không ngừng sớm), đặt nhắc uống thuốc trên điện thoại, tủ thuốc gia đình; lịch sử thêm mục Đợt điều trị. Chi tiết: `skcn-vn/skills/skcn-vn/CHANGELOG-v2026.11.17.md`.

## 17/11/2026 — vbhc-vn 2.41.0: đánh số trang file từ 2 trang trở lên

- **vbhc-vn 2.41.0**: script `them_so_trang.py` (thêm và kiểm số trang), sổ lỗi L016 — Bạn chốt luôn đánh số trang với file từ 2 trang trở lên.

## 17/11/2026 — bvmt-sct-vn 1.9.0: Thông tư 09/2026/TT-BNNMT, sổ lỗi tự ghi

- **bvmt-sct-vn 1.9.0**: lưu Thông tư số 09/2026/TT-BNNMT (Word, PDF, bản trích chữ); lập sổ lỗi tự ghi với L001 (báo cáo GPMT nhóm III không phải đánh giá, dự báo tác động; khu, cụm công nghiệp không phải đánh giá hiện trạng) và L002 (thiếu văn bản gốc thì báo Bạn tải bổ sung ngay).

## 17/11/2026 — bvmt-sct-vn 1.8.2: bản gốc Nghị định 48/2026/NĐ-CP

- **bvmt-sct-vn 1.8.2**: lưu Nghị định số 48/2026/NĐ-CP (PDF + bản trích chữ OCR) vào `van-ban-goc/`; ref 03 ghi nguyên văn STT 4 Phụ lục II về phân bón hóa học đã đối chiếu bản gốc.

## 17/11/2026 — bvmt-sct-vn 1.8.1: bản gốc phụ lục Nghị định 08/2022

- **bvmt-sct-vn 1.8.1**: lưu Phụ lục I–XXXIV kèm Nghị định số 08/2022/NĐ-CP (bản 2022, .doc + .txt) vào `van-ban-goc/`; ref 03 thêm ghi chú đối chiếu STT 4 Phụ lục II về phân bón hóa học.

## 16/11/2026 — bvmt-sct-vn 1.8.0: phong cách phiếu nhận xét hội đồng thẩm định

- **bvmt-sct-vn 1.8.0**: ref 13 mới — phiếu nhận xét của thành viên Hội đồng (GPMT, ĐTM, quy chuẩn kỹ thuật) viết đúng mẫu, ngắn gọn, xứng tầm; góp ý chi tiết ba phần "hồ sơ ghi gì - thiếu gì - đề nghị sửa thế nào"; chuẩn căn lề, khối ký. SKILL.md và ref 08 dẫn sang ref 13.

## 16/11/2026 — kccn-sct-vn 1.66.3: thẩm định, trình Đề án di dời CCN Đầm Hồng

- **kccn-sct-vn 1.66.3**: ref 45 sửa căn cứ Quy chế quản lý CCN thành khoản 1 Điều 16 QĐ 16/2026/QĐ-UBND; hình thức thẩm định Đề án
  di dời (không lập Hội đồng, Tổ thẩm định; lấy ý kiến bằng văn bản rồi trình UBND tỉnh), bố cục Tờ trình; trạng thái hồ sơ Đầm Hồng.

## 16/11/2026 — vbhc-vn 2.40.1: R02 không bắt nhầm KOH, NaOH

- **vbhc-vn 2.40.1**: R02 bỏ qua công thức hóa học không có chữ số (KOH, NaOH, CaO, NaCl, MgO, ZnO) — trước đây báo FAIL dù viết đúng (vụ bảng hóa chất biên bản kiểm tra phòng ngừa, ứng phó sự cố hóa chất). Phép thử `tests/test_r02.py`, mục 8 hồi quy.

## 16/11/2026 — Nơi nhận có Ban Giám đốc Sở, dòng Lưu ghi lại tên chuyên viên; thư gửi chuyên viên khi hoàn thiện

- **vbhc-vn 2.40.0**: Nơi nhận có "Ban Giám đốc Sở", dòng Lưu ghi lại tên chuyên viên soạn thảo `CN(Tên)` (trừ Giấy phép, Giấy chứng nhận thủ tục hành chính). Máy kiểm: R07 đảo (WARN khi thiếu tên), R22 thu hẹp còn GP/GCN, R28 mới (WARN khi thiếu Ban Giám đốc Sở). `build_vb.py --nguoi-soan`, `TemplateDoc.save(ra, nguoi_soan=)` điền tên; `chuan_hoa_dong_luu` không còn xóa tên; `kiem_tra_truoc_khi_giao.py` báo dòng Lưu thiếu tên. File lỗi mẫu r07b, r22, r28; baseline WARN chốt lại (13 cảnh báo R07 trên mẫu thật biến mất vì mẫu thật vốn ghi tên). Quy tắc mới: Bạn bảo "hoàn thiện" → gửi thư cho chuyên viên phụ trách.
- attp-sct-vn 1.9.2, bvmt-sct-vn 1.7.3, dacn-sct-vn 1.13.1, data360x-sct-vn 1.4.1, hc-sct-vn 1.10.2, hl-vlncn-sct-vn 1.7.2, hnh-sct-vn 1.19.2, kccn-sct-vn 1.66.2, kho-vlncn-sct-vn 1.13.4, pccc-sct-vn 1.5.2, quy-hoach-ct-vn 1.7.1, sct-laocai-org-vn 2.11.1, sd-vlncn-sct-vn 2026.11.16.1, tkm-sct-vn 1.5.4, xd-sct-vn 1.7.3, xp-sct-vn 1.8.3: Đồng bộ quy ước Bạn chốt 16/11/2026: mẫu văn bản ghi dòng Lưu `CN(Tên)` (tên chuyên viên soạn thảo) và gửi Ban Giám đốc Sở; chỉ Giấy phép, Giấy chứng nhận thủ tục hành chính không gửi Ban Giám đốc Sở, không ghi tên.
- `scripts/check_facts.py`: thay rule `luu-khong-ghi-ten-chuyen-vien` bằng `luu-ghi-ten-chuyen-vien`, thay `tthc-khong-gui-ban-giam-doc-so` bằng `chi-gp-gcn-khong-gui-ban-giam-doc-so` (lịch sử: quy ước 01/10 và 13/10/2026).
- `CLAUDE.md`: mục "Nơi nhận, dòng Lưu và thư gửi chuyên viên khi hoàn thiện".

## 13/11/2026 — kccn-sct-vn 1.66.1: căn cứ khoản 4 Điều 32 NĐ 32/2024 sau NĐ 303/2026; điểm soát Đề án di dời CCN

- **kccn-sct-vn 1.66.1**: ref 45 sửa căn cứ thẩm định Đề án di dời CCN Đầm Hồng — khoản 4 Điều 32 NĐ 32/2024 đã được thay bởi điểm c
  khoản 16 Điều 1 NĐ 303/2026 (15/9/2026), không dẫn câu cũ về cụm hình thành trước QĐ 105/2009; không để NĐ 139/2025 trong căn cứ về
  CCN; 5 điểm phải soát trong Đề án di dời. Sổ lỗi L003; rule check_facts `khoan-4-dieu-32-nd32-da-thay-boi-nd303`.

## 13/11/2026 — Hình thức xử lý giấy phép, giấy chứng nhận đã ban hành mà sai: theo đề nghị của doanh nghiệp

attp-sct-vn 1.9.1, hc-sct-vn 1.10.1, hl-vlncn-sct-vn 1.7.1, hnh-sct-vn 1.19.1, qlks-sct-vn 2.6.1, sd-vlncn-sct-vn 2026.11.13.2: doanh nghiệp là bên sử dụng văn bản nên đề xuất bằng văn bản hình thức cần xử lý (văn bản thay thế hay công văn đính chính); Sở giải quyết theo đề nghị đó trong khuôn khổ khoản 3 Điều 18 NĐ 30/2020/NĐ-CP, không tự chọn thay doanh nghiệp.

## 13/11/2026 — GATE cấp Giấy phép, Giấy chứng nhận cho 5 plugin cấp phép

attp-sct-vn 1.9.0, hc-sct-vn 1.10.0, hl-vlncn-sct-vn 1.7.0, hnh-sct-vn 1.19.0, qlks-sct-vn 2.6.0: thêm khối GATE
"cấp Giấy phép, Giấy chứng nhận — đúng thông tin, đúng mẫu" vào SKILL.md và script `kiem_tra_dkdn.py`. Nội dung: dữ kiện
nhận dạng tổ chức đọc từ bản gốc đăng ký kinh doanh và viết lại cả cụm (cấm chép từ giấy phép cũ, hồ sơ doanh nghiệp;
cơ quan cấp từ 2025 là Sở Tài chính; kiểm đầu mã số theo tỉnh); dựng đúng mẫu tại văn bản quy phạm, không tự sáng tạo;
đã ban hành mà sai thì xử lý theo khoản 3 Điều 18 NĐ 30/2020/NĐ-CP. Nguồn: vụ giấy phép VLNCN ghi sai mã số doanh nghiệp
(anti-error 38 sd-vlncn-sct-vn).

## 13/11/2026 — sd-vlncn-sct-vn 2026.11.13.1

Anti-error 38: dữ kiện nhận dạng doanh nghiệp tại Điều 1 Giấy phép sử dụng VLNCN phải đọc từ bản gốc Giấy chứng nhận
đăng ký doanh nghiệp, viết lại cả cụm; cấm chép từ giấy phép cũ, báo cáo, phương án nổ mìn. Kèm ref 02 mục G (xử lý
giấy phép đã ban hành có sai sót theo khoản 3 Điều 18 NĐ 30/2020/NĐ-CP), ref 07 mục P, sổ lỗi tự ghi L001 và script
`kiem_tra_dkdn.py`. Nguồn: doanh nghiệp báo GP 5890/GP-SCT ngày 21/9/2026 ghi sai mã số doanh nghiệp.

## 12/11/2026 — kccn-sct-vn 1.66.0: đường sắt Lào Cai - Hà Nội - Hải Phòng, di dời KCN, CCN Đông Phố Mới, CCN Sơn Mãn

- **kccn-sct-vn 1.66.0**: ref 56 mới (Báo cáo 727/BC-TGV ngày 02/11/2026 của Tổ Giúp việc BCĐ GPMB đường sắt; QĐ 4093/QĐ-UBND
  ngày 02/11/2026 thành lập Tổ hỗ trợ doanh nghiệp KCN Đông Phố Mới; TB 279-TB/VPTU); hạ tầng tiếp nhận do Ban QLDA ĐTXD tỉnh làm chủ
  đầu tư (SX1-SX2 xong, Bản Qua ~70 %, Khu Thống Nhất ~68 %, Vạn Hòa không đầu tư); sổ lỗi L002 sửa chủ đầu tư; rule check_facts
  `tb-279-vptu-khong-phai-tb-bcd`, `ha-tang-khu-ban-qua-chu-dau-tu-ban-qlda-dtxd-tinh`; tệp trạng thái `di-doi-kcn-dong-pho-moi-duong-sat`.

## 12/11/2026 (lần 2) — qlks-sct-vn 2.5.0, atvsld-sct-vn 1.2.0, vbhc-vn: TTHC khoáng sản sau chuyển giao; ủy quyền kiểm tra hàng nhập khẩu ATVSLĐ; nạp văn bản pháp luật từ egov1

- **qlks-sct-vn 2.5.0**: ref 23 mục VII — QĐ 4217/QĐ-UBND ngày 10/11/2026 công bố 09 TTHC nội bộ khoáng sản của Sở Công Thương; QĐ 4231/QĐ-UBND
  ngày 11/11/2026 bãi bỏ 39 TTHC, 08 TTHC nội bộ của Sở NN&MT và 08 quyết định công bố cũ.
- **atvsld-sct-vn 1.2.0**: ref 01 mục D — QĐ 3754/QĐ-UBND ngày 12/10/2026 ủy quyền Giám đốc Sở Nội vụ kiểm tra chất lượng hàng hóa nhập khẩu
  lĩnh vực ATVSLĐ rủi ro cao đến 31/12/2027 (bãi bỏ QĐ 1255/QĐ-UBND ngày 26/9/2025).
- `registry/trang-thai.csv`, `vbhc-vn/.../data/vbpl.json`: nạp 262 văn bản pháp luật công khai mới từ `de-xuat-vbpl.csv` (bản tin egov1), ngày hiệu lực để trống.

## 10/11/2026 (lần 4) — kccn-sct-vn 1.64.1: thẩm định Đề án di dời CCN Đầm Hồng

- **kccn-sct-vn 1.64.1**: sửa ngày VB 9514/UBND-KT thành 18/9/2026 (ref 45, 54; rule check_facts `vb-9514-ubnd-kt-ngay-18-9`); ref 45 thêm
  cách thẩm định Đề án di dời (lấy ý kiến bằng văn bản, khuôn nội dung theo từng sở, ngành); tệp trạng thái `trang-thai/ccn-dam-hong.md`.

## 10/11/2026 (lần 3) — hnh-sct-vn 1.18.2: Giấy phép HHNH không kèm danh sách người lái xe, người áp tải

- **hnh-sct-vn 1.18.2**: nguyên tắc 34, sổ lỗi L003 (Bạn chốt 10/11/2026) - mẫu Phụ lục VII, VIII Nghị định số 161/2024/NĐ-CP không có nội dung người lái xe, người áp tải; Danh mục kèm Giấy phép chỉ gồm bảng hàng hóa và bảng phương tiện.

## 10/11/2026 (lần 2) — vbhc-vn 2.39.1, tkm-sct-vn 1.5.3, sd-vlncn-sct-vn 2026.11.10.1: rà trích yếu trên template và ví dụ thực tế

- **vbhc-vn 2.39.1**: `do_trich_yeu.py` xử lý mẫu công văn nội bộ phòng; đo 9 template (01, 08 đạt với trích yếu thật, giữ nguyên); quét R27 trên 323 tệp .docx.
- **tkm-sct-vn 1.5.3**: 5 ví dụ thực tế bỏ khoảng trắng không ngắt ở ô V/v; ref 07 thêm bảng trích yếu rút gọn khi soạn mới.
- **sd-vlncn-sct-vn 2026.11.10.1**: ví dụ dự thảo công văn UBND tỉnh gộp trích yếu thành một đoạn liền.

## 10/11/2026 — vbhc-vn 2.39.0, hl-vlncn-sct-vn 1.6.1: trích yếu công văn một đoạn liền, tự xuống dòng, tối đa 3-4 dòng

- **vbhc-vn 2.39.0**: quy tắc máy kiểm R27 (ô V/v tách nhiều đoạn hoặc có khoảng trắng không ngắt → FAIL; dài quá 140 ký tự → WARN), `scripts/do_trich_yeu.py` đo số dòng, cân tâm với khối tên cơ quan, khoảng cách tới chữ "CỘNG"; sổ lỗi L015 (Bạn chốt 10/11/2026).
- **hl-vlncn-sct-vn 1.6.1**: mẫu 09, 10 đổi trích yếu, bỏ cách ngắt bằng khoảng trắng không ngắt; mẫu 09 thêm mục từ ngữ chuẩn theo Nghị định số 181/2024/NĐ-CP.

## 09/11/2026 — vbhc-vn 2.38.1: nạp danh sách văn bản pháp luật từ bản tin egov1

- Lượt nâng cấp plugin tự động buổi tối, rà bản tin egov1 09/11/2026: không có văn bản quy phạm pháp luật công khai nào có toàn văn
  mới; chỉ nạp danh sách văn bản pháp luật bot đã lọc vào `registry/trang-thai.csv` và dựng lại `vbhc-vn/.../data/vbpl.json`.
- Văn bản đi, đến nội bộ của Sở ngày 06–09/11 (KCN Mậu A, Thủy điện Si Ma Cai, KCN Việt Hồng 1, 2…) chưa đưa vào kho này: chờ Bạn
  chốt nơi lưu tóm tắt văn bản nội bộ (kho riêng tư hay công khai).

## 07/11/2026 (lần 5) — attp-sct-vn 1.8.0: rượu theo NQ 66.18/2026/NQ-CP

- ref 07 mục 0: không thực hiện thủ tục cấp Giấy phép phân phối, bán buôn, bán lẻ, sản xuất rượu và các điều kiện kinh doanh rượu (01/7/2026 - 28/02/2027); khoảng trống khoản 1 Điều 30 NĐ 105/2017 khi nhập khẩu rượu; rule check_facts mới; sửa lỗi mã hóa ref 06, 09.

## 07/11/2026 (lần 4) — hc-sct-vn 1.9.4: bước kiểm tra web tự động hằng tuần vào quy trình (ref 21 mục 3)

- Lịch Claude 00:59 thứ Tư trên đám mây chạy `kiem_tra_he_thong.py` kho riêng (Vercel, web thật, sct-mcp, plugin, TAY); bài học vụ web nội bộ đứng bản 10/10 suốt 4 tuần.

## 07/11/2026 (lần 3) — hc-sct-vn 1.9.3, tra-cuu-sct-vn 1.0.3: ghi quy trình tự động của sổ theo dõi hóa chất

- **hc-sct-vn 1.9.3**: ref 21 — sơ đồ dây chuyền Bạn gửi GP/GCN → Claude nạp CSDL web → workflow kho riêng xuất sổ đủ cột vào plugin van-ban-sct-vn → MCP `tra_doanh_nghiep`; hai việc Claude làm trong phiên, việc cấm làm tay, cách kiểm tra dây chuyền, lỗi lượt 641 đã sửa (PR #163 kho riêng), ranh giới công khai – riêng tư.
- **tra-cuu-sct-vn 1.0.3**: SKILL.md mục "Sổ theo dõi hóa chất đi đường tự động".

## 07/11/2026 (lần 2) — hc-sct-vn 1.9.2, tra-cuu-sct-vn 1.0.2: sổ theo dõi hóa chất đủ cột đi đường tự động (web nội bộ → plugin riêng → MCP)

- Bạn chốt "mọi thứ phải tự động": không chép CSV tay sang kho công khai; MCP `tra_doanh_nghiep` 1.0.2 đọc `data/so-theo-doi-hoa-chat.csv` của plugin riêng van-ban-sct-vn (workflow xuất từ CSDL web), trả `so_theo_doi_hoa_chat`, mã số DN, địa chỉ.

## 07/11/2026 — hc-sct-vn 1.9.1: sổ theo dõi hóa chất kèm mã số DN, địa chỉ cơ sở (Bạn chốt 06/11/2026)

- `data/so-theo-doi-hoa-chat.csv` thêm cột `ma_so_dn`, `dia_chi`; ref 20 ghi quyết định; vẫn không điện thoại, người đại diện.

## 06/11/2026 — hc-sct-vn 1.9.0: sổ theo dõi cơ sở, GCN/GP hóa chất (ref 20 + data CSV); tra-cuu-sct-vn 1.0.1

- **hc-sct-vn 1.9.0**: ref 20 sổ theo dõi 52 cơ sở hoạt động hóa chất — 17 DN còn GCN cấp trước 2026 (đến 31/12/2027), 5 GP nhập khẩu nhóm 1 UBND tỉnh, GP Cục cấp Triều Dương 1844/GP-HC, GP Thái Nguyên gửi về, kết quả kiểm tra 04 đơn vị 2026 (QĐ XPHC 3364), DN đã/chưa báo cáo 2025, KH/BP theo dõi; `data/so-theo-doi-hoa-chat.csv` (chỉ tên công ty, số giấy phép); GATE số 0 tra sổ / MCP `tra_doanh_nghiep` trước khi trả lời về một DN hóa chất; ref 16 mục 5d.
- **tra-cuu-sct-vn 1.0.1**: máy chủ sct-mcp 1.0.1 — `tra_doanh_nghiep` đọc thêm sổ theo dõi dạng CSV trong `data/` của các plugin (hóa chất) và sổ văn bản nay có bản chữ OCR 39 giấy phép, GCN hóa chất 2018–2026.

## 05/11/2026 (lần 3) — tra-cuu-sct-vn 1.0.0 (plugin mới): gắn máy chủ MCP tra cứu; kccn-sct-vn 1.64.0, sct-laocai-org-vn 2.11.0, vbhc-vn 2.38.0

- **tra-cuu-sct-vn 1.0.0**: `.mcp.json` khai báo máy chủ `sct-tra-cuu` (kho mã `sct-mcp`, chạy trên Vercel; url `${SCT_MCP_URL}`, header `Authorization: Bearer ${SCT_MCP_TOKEN}`); SKILL.md: gọi công cụ máy chủ trước, dự phòng script khi mất kết nối, không coi kết quả rỗng là "không có văn bản" khi chưa tra cả hai cách; quy trình bắt buộc khi soạn (goi_boi_canh_soan_thao → nguoi_ky_va_luong_trinh → viết → kiem_tra_du_kien → vbhc-vn), thẩm định (checklist_tham_dinh → doi_chieu_ho_so), báo cáo (so_lieu_bao_cao), việc chờ xử lý (viec_cho_xu_ly); README cách `setx` hai biến và kiểm `/mcp`. 16 công cụ chỉ đọc.
- **kccn-sct-vn 1.64.0**: `data/danh-muc-kcn-ccn-qd525.csv` máy đọc (20 KCN + 54 CCN, tổng diện tích đã kiểm); SKILL mục 0c ưu tiên công cụ máy chủ khi kết nối.
- **sct-laocai-org-vn 2.11.0**: `data/phan-cong-ky.json` bảng phân công ký theo giai đoạn hiệu lực (QĐ 6320/QĐ-SCT; QĐ 766 lịch sử).
- **vbhc-vn 2.38.0**: GATE máy chủ tra cứu bổ sung trước GATE cuối (không xóa GATE cũ).

## 05/11/2026 (lần 2) — hc-sct-vn 1.8.1: rà hồ sơ doanh nghiệp hoàn thiện, GCN kinh doanh hóa chất kho thuê ở tỉnh khác

- ref 16 mục 5c điểm 10 và ref 03 mục 6a: phụ lục hợp đồng chưa ký, ghi lùi ngày; ghi thêm axit sulfuric (kiểm soát đặc biệt nhóm 2) ngoài phạm vi GCN; điều khoản linh hoạt vị trí còn hiệu lực; cam kết "gia hạn" GCN dịch vụ tồn trữ; câu "mua thẳng bán thẳng" mâu thuẫn với thuê kho; bản vẽ không ký; HĐLĐ, phân công xuất trình tại kiểm tra thực tế.

## 05/11/2026 — hnh-sct-vn 1.18.1: sổ lỗi L002, Kế hoạch phòng ngừa kho Lô F19 (QĐ 221/QĐ-HC)

- Không bắt lỗi dạng chứa hàng chỉ theo tên loại xe "container" trên bản dịch đăng ký xe Trung Quốc (ref 11 lỗi 31, ref 16 mục 13.2); kho Lô F19 có Kế hoạch phê duyệt tại QĐ 221/QĐ-HC ngày 25/8/2025 (ref 16 mục 13.3).

## 04/11/2026 — Nâng cấp từ bản tin egov1 04/11/2026: kccn-sct-vn 1.63.0, qlks-sct-vn 2.4.1, cong-ty-tay-bac-vn 1.2.1

- Lượt nâng cấp plugin tự động buổi tối; bản tin 04/11/2026 có 28 văn bản lần đầu ghi nhận, 6 tệp toàn văn mới.
- **kccn-sct-vn 1.63.0** (ref 54 mục H): CCN Bát Xát — TB 693/TB-UBND 03/11/2026 của UBND xã Bát Xát tiếp nhận hồ sơ thành lập (54 ha theo QĐ 1958/QĐ-TTg, trong KKT cửa khẩu), đã có hồ sơ Tân Kim Thành, nhận hồ sơ khác đến 17h 18/11/2026; anti-error không nhầm KCN Bát Xát 76 ha.
- **qlks-sct-vn 2.4.1** (ref 25 mục G.8): QĐ 4147/QĐ-UBND 04/11/2026 điều chỉnh công suất mỏ đá Bản Cầm 200.000 → tối đa 350.000 m³/năm theo cơ chế đặc thù khoản 1a Điều 55 Luật Địa chất và khoáng sản (Tờ trình 7168/TTr-SCT).
- **cong-ty-tay-bac-vn 1.2.1** (ref 04): tiến độ hồ sơ CCN Bát Xát theo thông báo công khai của xã.

## 03/11/2026 (lần 3) — Nâng cấp từ bản tin egov1 29/10–03/11/2026: qlks-sct-vn 2.4.0, kccn-sct-vn 1.62.0, quy-hoach-ct-vn 1.7.0

- Lượt nâng cấp plugin tự động buổi tối, rà 4 bản tin (29/10, 30/10, 02/11, 03/11/2026; lượt trước theo bản tin là 10/10/2026), 132 văn bản có toàn văn.
- **qlks-sct-vn 2.4.0** (ref 25 mục G): Hội đồng thẩm định Đề án đóng cửa mỏ QĐ 4094/QĐ-UBND 02/11/2026 thay QĐ 2718 (Sở là cơ quan Thường trực); VB 11050/UBND-KT kiện toàn các Hội đồng thẩm định; khu vực không đấu giá Khọ Bửa QĐ 4062/QĐ-UBND; cao lanh Thái Niên vào kế hoạch đấu giá; chấm dứt dự án chì – kẽm Cây Luồng TB 776/TB-STC; góp ý dự thảo QĐ tỷ lệ khoáng sản nguyên khai.
- **kccn-sct-vn 1.62.0** (ref 54 mục G): QĐ 4056/QĐ-UBND khu tái định cư CCN Yên Hợp; Đề án di dời CCN Đầm Hồng; 8830/STC-TĐ danh mục khởi công, khánh thành; Tờ trình Hội đồng lựa chọn chủ đầu tư CCN An Thịnh, Phú Thịnh 6.
- **quy-hoach-ct-vn 1.7.0** (ref 12 mới): thủy điện Tung Chung QĐ 3938/QĐ-UBND; Nậm Lành TB 793/TB-STC; ĐMT Nậm Đông IV TB 765/TB-STC; Tờ trình 1659/TTr-UBND đăng ký Nghị quyết HĐND hỗ trợ hộ gia đình lắp điện mặt trời mái nhà 2027–2030.

## 03/11/2026 (lần 2) — sd-vlncn-sct-vn 2026.11.03.1: thống kê tổ chức sử dụng VLNCN, dịch vụ nổ mìn (ref 14)

- Từ dự thảo Báo cáo Sở gửi UBND tỉnh 02/11/2026: 43 GP còn hiệu lực / 33 tổ chức (Bộ 02, UBND 22, Sở 19), theo lĩnh vực, 06 tổ chức dịch vụ nổ mìn, 11 GP hết hạn đến 31/12/2026; đối chiếu CSDL: 31 GP khớp, 10 GP chưa lên CSDL; 5 ô còn trống của dự thảo.

## 03/11/2026 — dacn-sct-vn 1.13.0: tính giá trị sản xuất, tăng trưởng kinh tế tỉnh (ref 17)

- Nạp Phụ lục Sở Tài chính rà soát SXKD, đầu tư, xây dựng quý IV/2026 (940 đơn vị, 595 công trình, 46 trọng điểm; chốt 26/10/2026) và 23 bảng nền 2025 trước sáp nhập (Yên Bái cũ 31/5/2025, Lào Cai cũ 6/2025), đã ẩn danh; script `tinh_tang_truong.py` ước GTSXCN cả năm, quý IV cần đạt, đóng góp GRDP, độ phủ (≈ 1/3 GTSXCN 9 tháng, vắng 20/37 DN CV 10349). Bản đầy đủ số điện thoại ở plugin riêng tư dong-nghiep-sct-vn.

## 02/11/2026 — hnh-sct-vn 1.18.0: kết hợp plugin hóa chất khi thẩm định HHNH; tiền chất thuốc nổ loại 5.1 vẫn cấp Giấy phép

- SKILL.md mục VI-a, nguyên tắc 29 - 33 (ref 19): lớp hóa chất bắt buộc (Luật 69/2025 Điều 38, NĐ 25/2026 Điều 26, 35, SDS); tiền chất loại 5.1 thụ lý như loại 5, song song giấy phép Công an; hợp đồng không ghi VLNCN, tiền chất; phạm vi công văn hoàn thiện; giọng văn.
- Sửa các câu loại trừ tiền chất thuốc nổ chung chung ở SKILL.md và ref 01, 07, 08, 09, 10, 11, 15; ref 16 mục 13; sổ lỗi L001; rule check_facts `hnh-tien-chat-loai-5-van-cap-phep`; tệp trạng thái hồ sơ mới.

## 01/11/2026 (lần 5) — cong-ty-tay-bac-vn 1.2.0: hợp đồng giám sát ảnh hưởng nổ mìn đầu vào, đầu ra

- Ref 05 mới: hợp đồng khung với Công ty Công nghiệp Hóa chất mỏ Tây Bắc (Tây Bắc thuê đo) và hợp đồng Tây Bắc nhận đo cho đơn vị nổ mìn; điều khoản bảo vệ Tây Bắc, khớp nối hai hợp đồng; mẫu ẩn thông tin liên hệ, tài khoản, giá trị.

## 01/11/2026 (lần 4) — cong-ty-tay-bac-vn 1.1.2: VAT theo từng đợt thanh toán hợp đồng tư vấn CCN

- Bạn chốt: đợt 1 cũng cộng thuế giá trị gia tăng tương ứng; ref 04 ghi thêm dạng số hợp đồng và dòng số tài khoản để điền tay.

## 01/11/2026 (lần 3) — cong-ty-tay-bac-vn 1.1.1: hỗ trợ sau Tờ trình 01 tháng

- Hợp đồng tư vấn thành lập CCN: Công ty Tây Bắc hỗ trợ bổ sung tài liệu thêm 01 tháng sau khi Sở Công Thương có Tờ trình (Bạn chốt), cập nhật ref 04 và mẫu.

## 01/11/2026 (lần 2) — cong-ty-tay-bac-vn 1.1.0: mẫu hợp đồng tư vấn thành lập cụm công nghiệp, điều khoản bảo vệ Công ty Tây Bắc

- Ref 04 mới: khung hợp đồng tư vấn lập hồ sơ thành lập CCN theo NĐ 32/2024 sửa đổi tại NĐ 303/2026; 9 điều khoản bảo vệ bên tư vấn rút từ lần rà soát Hợp đồng tư vấn CCN Bát Xát; mẫu đã bỏ thông tin liên hệ, tài khoản, số tiền.

## 01/11/2026 — cong-ty-tay-bac-vn 1.0.0 (plugin mới): Công ty TNHH Năng lượng và Điện lực Tây Bắc, tập huấn an toàn hàng hóa nguy hiểm

- Plugin riêng cho Công ty Tây Bắc: thông tin pháp nhân, quy ước số hợp đồng theo ngày ký, danh mục việc đã làm (ref 01).
- Nghiệp vụ tập huấn an toàn hàng hóa nguy hiểm theo Điều 8 NĐ 161/2024 (ref 02): doanh nghiệp vận tải ra Quyết định cử người và phê duyệt tài liệu, Công ty Tây Bắc tổ chức, kiểm tra, ra quyết định công nhận và ký Giấy chứng nhận Phụ lục VI; hồ sơ tối giản theo khoản 7 (mỗi doanh nghiệp 01 quyết định, 01 danh sách, 01 bảng kết quả, 01 biên bản bàn giao); ngày sinh ghi đủ; 12 giờ chung + 04 giờ riêng mỗi loại, nhóm; đề 12 + 8 câu.
- Lớp 10/2026 Hương Tấn (nhóm 2.1), Toàn Phát TQ (nhóm 2.3, 5.1, loại 8, loại 1): số, ngày văn bản, việc còn dở (ref 03, không ghi thông tin cá nhân).
- Script dựng trọn bộ (hồ sơ, Giấy chứng nhận, hợp đồng người tập huấn, 6 mẫu đề, đáp án, tài liệu bổ sung loại 1, đồng bộ tài liệu dùng chung) với khối dữ liệu mẫu ẩn danh; ví dụ ẩn danh chia 3 nhóm giao.

## 01/11/2026 — dacn-sct-vn 1.12.0: Phụ biểu khởi công, khánh thành 11/2026–2027 (ref 16), nhãn nguồn số liệu

- Ref 16 mới: giá trị SXCN một năm khi hoạt động ổn định (Trưởng phòng QLCN góp ý 01/11), NSNN 2%, lao động 10/25 người/ha, hệ số 1,368; bảng từng dự án gắn nhãn [TC]/[BC-DN]/[BÁO]/[ƯỚC]; ô còn thiếu. Bạn chốt: có số liệu thật thì cập nhật ngay vào plugin. check_facts thêm rule `phu-bieu-sxcn-nha-may-gia-tri-nam`.

## 29/10/2026 — bpb-sct-vn 1.8.2: khẩu hiệu hành động kết bài phát biểu BCH (R22), bản in cuối

- Bạn chốt sáng 29/10 trước giờ in: kết bài bằng khẩu hiệu hai vế có vần "Mặt bằng sạch đến đâu, dự án về đến đó; công nghiệp vươn xa, Lào Cai bứt phá!" (riêng đoạn, đậm nghiêng, căn giữa, hai dòng); câu Bạn nêu làm ví dụ nhịp điệu không dùng nguyên văn. File mẫu gd-duyet cập nhật.

## 29/10/2026 — data360x-sct-vn 1.4.0: bot đã đọc EGOV (egov1.laocai.gov.vn), bản tin hằng ngày, việc chờ xử lý thay vOffice

- Bạn chuyển sang trang quản lý văn bản mới egov1; bot `bot-data360x.py` (ccn-laocai PR #114) đọc egov1 làm cổng mặc định, TAY 0.2.0
  quét 7 ngày mỗi chiều thứ Hai–Sáu và lấy việc chờ xử lý 07:30. Plugin ghi lại nơi để kết quả, cách sai bot, lịch mới.

## 28/10/2026 (lần 5) — kccn-sct-vn 1.61.1 + bpb-sct-vn 1.8.1: sổ lỗi tự ghi kccn L001, L002; bản in cuối bài phát biểu BCH

- Bạn soát bản in: thiếu Bắc Duyên Hải, Âu Lâu trong nhóm KCN đang hoạt động (L001); Đông Phố Mới di dời về Khu Bản Qua, xã Bát Xát (dự án san gạt MB + HTKT 95 ha), không phải CCN Bát Xát (L002) — "áp dụng plugin chứ sếp không đúng hết đâu" → bpb R21. check_facts thêm 2 rule. File mẫu gd-duyet là bản in cuối.

## 28/10/2026 (lần 4) — bpb-sct-vn 1.8.0 + kccn-sct-vn 1.61.0: bản Giám đốc duyệt bài phát biểu BCH Đảng bộ tỉnh (sửa cuối trên Zalo), TB 192/TB-VPUBND Đề án KCN sinh thái Tằng Loỏng

- **bpb-sct-vn 1.8.0:** kho-bai-mau thêm `bpb-bch-dang-bo-tinh-2026-10-28-khu-cum-cong-nghiep-gd-duyet.docx` (Giám đốc sửa trực tiếp trên Zalo 20h29, chốt "Lấy bản a sửa này", 5 trang) — mẫu chuẩn mới; reference ghi từng chỗ Giám đốc sửa cuối; quy tắc R18 an ninh trật tự viết mềm "(nếu có)", R19 bản Zalo dán toàn văn là bản duyệt (diff, chỉ sửa lỗi gõ, điền chỗ đánh dấu), R20 dẫn quyết định nhiều dự án phải nêu tên từng dự án.
- **kccn-sct-vn 1.61.0:** ref 54 mục F tóm tắt TB 192/TB-VPUBND 28/10/2026 (PCT Thường trực Ngô Hạnh Phúc; BQL KKT hoàn thiện Đề án gửi UBND tỉnh tháng 12/2026; Sở Tài chính dự toán 2027; Sở Công Thương + KH&CN + Xây dựng hướng dẫn sản xuất sạch hơn — văn bản đến, chỉ tóm tắt); mục D số liệu đọc trước BCH (12 KCN ≈ 3.600 ha; ba dự án QĐ 767 nêu tên); E.6–E.7.
- trang-thai/ctr-130: nhật ký 28/10 (bản Giám đốc duyệt); marketplace 4.11.178.

## 28/10/2026 (lần 3) — bpb-sct-vn 1.7.0 + kccn-sct-vn 1.60.0 + vbhc-vn 2.37.1: bài phát biểu Giám đốc tại Hội nghị BCH Đảng bộ tỉnh về vướng mắc KCN, CCN; TBKL 1173-TB/TU; bộ máy BCĐ GPMB; công văn UBND tỉnh triển khai kết luận

- **bpb-sct-vn 1.7.0:** kho-bai-mau thêm bản cuối 28/10/2026 (4 trang rưỡi), bản Giám đốc sửa tay (có dấu "Ai?") và bản đầu 27/10 (8 trang); reference mới `bpb-bch-dang-bo-tinh-khu-cum-cong-nghiep-28-10-2026.md` (12 ý kiến Giám đốc qua Zalo, 7 kiểu Giám đốc sửa tay, quy tắc R8–R17: giọng ngang cấp ở phần phân công, việc lớn Tỉnh ủy - UBND đã làm trước, mốc theo ngày đọc, độ dài tối đa và thứ tự cắt, dễ đọc trên bục, đối chiếu tên số lãnh đạo nhắn Zalo, không chép chữ sai của báo, giữ chỗ Giám đốc sửa tay, mỗi việc có chủ thể, nêu vấn đề và giao việc luôn); SKILL.md mục 4 kính thưa có Ban Đảng Trung ương, mục 7, 8.
- **kccn-sct-vn 1.60.0:** ref 54 (TBKL 1173-TB/TU 27/10/2026 — 7 nhóm nhiệm vụ, bảng mốc GPMB 12 dự án theo xã, phường; CV 2968-CV/ĐU; BCĐ GPMB Tỉnh ủy QĐ 01-QĐ/TU — Phó Bí thư Nguyễn Thế Phước; 02 BCĐ phát triển KCN QĐ 2029, 2030/QĐ-UBND; Hội nghị Chủ tịch với 45 DN 27/10; 5 quy tắc viết sau 28/10); van-ban-goc thêm 4 văn bản UBND/BCĐ kèm .txt (văn bản Đảng không lưu); mẫu 11 công văn UBND tỉnh triển khai kết luận Thường trực Tỉnh ủy (bỏ khẩu hiệu, cơ quan + việc + sản phẩm + hạn, có lợi cho Sở) + vi-du-thuc-te bản Sở hoàn thiện và dự thảo Văn phòng; trang-thai/ctr-130 nhật ký 28/10.
- **vbhc-vn 2.37.1:** sổ lỗi L012 (công văn UBND tỉnh chép khẩu hiệu văn bản Đảng), L013 (mốc thời gian đã qua trong văn bản ban hành sau ngày soạn), L014 (câu việc không có chủ thể); đề xuất R30, R31.
- marketplace 4.11.177.

## 28/10/2026 (lần 2) — kccn-sct-vn 1.59.0: bản gốc chuỗi quyết định CCN Phú Thịnh 2 (QĐ 1454, 2193, 1335) và QHCT Phú Thịnh 3 (QĐ 839)

- Bạn gửi 5 PDF; lưu 4 quyết định vào van-ban-goc kccn-sct-vn kèm .txt (OCR tiếng Việt); ref 52 mục F chuỗi văn bản, tiến độ hiện hành CCN Phú Thịnh 2 theo QĐ 1335/QĐ-UBND 21/4/2026 (GĐ1 Quý IV/2026, GĐ2 Quý III/2027); ref 30 sửa ghi chú TMĐT; trang-thai/ccn-phu-thinh-2.md cập nhật.

## 28/10/2026 — kccn-sct-vn 1.58.0: Luật Đầu tư 143/2025/QH15 bản gốc (ref 53, điểm b khoản 8 Điều 24 — hạ tầng CCN không chấp thuận CTĐT); công văn đăng ký sửa Quy chế CCN QĐ 16/2026 theo NĐ 303 (rút gọn)

- Bạn gửi Luật Đầu tư 143/2025/QH15 (PDF + Word) trong phiên soạn công văn gửi Sở Tư pháp đăng ký xây dựng QĐ sửa đổi Quy chế quản lý CCN theo NĐ 303/2026 (TB 181/TB-VPUBND, Quý IV/2026). Nạp `van-ban-goc/` (PDF + Word + 2 .txt), ref 53, sửa SKILL.md mục III.5, ref 01, ref 04 từ "đối chiếu điều khoản chính thức" thành điểm b khoản 8 Điều 24; sổ cái danh mục dựng lại; tệp trạng thái hồ sơ sửa Quy chế.
- Quy tắc Bạn chốt 28/10/2026: mọi văn bản QPPL Bạn gửi trong phiên phải được đẩy lên kho này (CLAUDE.md mục 4.1 — phiên có `add_repo` thì clone, push, mở PR, merge ngay).

## 28/10/2026 — kccn-sct-vn 1.57.0: CV 8668/STC-TĐ — ưu đãi đầu tư và thời gian xây dựng cơ bản CCN Phú Thịnh 2

- Bạn gửi CV 8668/STC-TĐ ngày 27/10/2026 của Sở Tài chính (trả lời Sở NN&MT về miễn tiền thuê đất của CĐT hạ tầng CCN Phú Thịnh 2), yêu cầu tóm tắt báo cáo Lãnh đạo và ghi plugin.
- **kccn-sct-vn 1.57.0:** ref 52 (mới) — dự án hạ tầng CCN thuộc ngành, nghề đặc biệt ưu đãi đầu tư (khoản 1 Điều 25 NĐ 32/2024, Phụ lục II NĐ 96/2026); thời gian xây dựng cơ bản lấy theo tiến độ tại QĐ thành lập CCN và QĐ điều chỉnh, Sở Tài chính đề nghị lấy ý kiến Sở Công Thương (Luật Đầu tư 2025 bỏ chấp thuận chủ trương với hạ tầng CCN); cách Sở Công Thương trả lời; mẫu tin Zalo. `trang-thai/ccn-phu-thinh-2.md` mới.

## 27/10/2026 — hl-vlncn-sct-vn 1.6.0: QĐ công nhận chung cả lớp người quản lý; CV trả lời văn bằng nước ngoài theo TT 65/2026/TT-BGDĐT

- Bạn sửa tay QĐ công nhận (26/10/2026) và CV trả lời Cty R.K Việt Nam (27/10/2026) của lớp người quản lý 17, 18/10/2026 (KH 6670/KH-SCT), yêu cầu ghi nhớ vào plugin.
- **hl-vlncn-sct-vn 1.6.0:** mẫu 05 mục A (QĐ chung, căn cứ đến QĐ 1883, "Theo đề nghị của Trưởng phòng Quản lý công nghiệp", Nơi nhận có Trung tâm Phục vụ hành chính công tỉnh, PGĐ Chiến ký KT. GĐ, phụ lục không cột điểm, nhóm theo đơn vị); mẫu 09 thêm 5 tinh chỉnh + biến thể văn bằng nước ngoài; ref 01 mục E (TT 65/2026/TT-BGDĐT); ref 07 sửa ghi chú hậu tố "BQP", thêm kỳ 17, 18/10; sổ lỗi mới L001–L004.

## 26/10/2026 — hc-sct-vn 1.8.0: khuôn Công văn yêu cầu hoàn thiện hồ sơ theo phong cách phản biện

- **hc-sct-vn 1.8.0:** ref 14 mục 4 — khuôn CV yêu cầu hoàn thiện hồ sơ cấp GCN (Bạn chốt 26/10/2026): mở đầu đặt khung; mỗi điểm 4 nhịp hồ sơ ghi gì → quy định → vì sao chưa đủ cơ sở → đề nghị; đề nghị gộp theo tài liệu phải nộp; chỉ yêu cầu đúng thành phần hồ sơ, tài liệu ngoài thành phần ghi "xuất trình tại buổi kiểm tra thực tế"; không đặt điều kiện ngoài quy định; kết nêu bổ sung một lần và hai bước kế tiếp; 3 trang. ref 16 mục 5c điểm 9 (8 lỗi của dự thảo chuyên viên). Mẫu ẩn danh `vi-du-thuc-te/gcn-kd-kho-thue-tinh-khac/CV-de-nghi-hoan-thien-ho-so-GCN-KD-kho-thue-tinh-khac.docx`.
- `trang-thai/gcn-hoa-chat-quang-huy.md` nhật ký 26/10; marketplace 4.11.169.

## 23/10/2026 — hc-sct-vn 1.7.0 + vbhc-vn 2.37.0 + sct-laocai-org-vn 2.10.1: vụ GCN kinh doanh lưu huỳnh với kho thuê ở thành phố Bắc Ninh; R26 khối Nơi nhận - ký; Bắc Ninh thành phố trực thuộc Trung ương

- **hc-sct-vn 1.7.0:** ref 16 mục 5c (8 điểm Bạn chốt khi thẩm định hồ sơ GCN kinh doanh hóa chất có kho thuê ở tỉnh khác: trình tự lấy ý kiến UBND nơi đặt kho theo đoạn 2 điểm d khoản 5 Điều 9 NĐ 26, Sở không kiểm tra kho ở tỉnh khác; kiểm tra thực tế tại trụ sở + 4 cam kết; 5 lỗi hợp đồng dịch vụ tồn trữ theo nguyên tắc "GCN không cho phép linh hoạt"; bằng "Công nghệ hóa học" tương đương "Kỹ thuật hóa học"; HĐLĐ, phân công đối chiếu tại biên bản; soi QĐ huấn luyện của tổ chức tư vấn; lỗi "gửi kèm" theo mẫu cũ; biên bản theo Mẫu 7 HHNH, bôi tím nội dung cần làm rõ); ref 03 bổ sung trình tự và checklist 6a, 6b; ref 14 + thư mục `vi-du-thuc-te/gcn-kd-kho-thue-tinh-khac/` 3 mẫu ẩn danh (Biên bản thẩm định và kiểm tra thực tế; Tờ trình; dự thảo Công văn UBND tỉnh).
- **vbhc-vn 2.37.0:** R26 (WARN) bảng Nơi nhận - ký không đặt ô căn giữa/dưới theo chiều dọc, dòng "Nơi nhận:" ngang dòng chức vụ; `kiem_tra_truoc_khi_giao.py --tu-sua` thêm `sua_khoi_ky` và sửa lỗi `sua_bang` so sánh bảng bằng `is` (áp căn giữa dọc nhầm lên bảng ký); sổ lỗi L011; test `tests/fail/r26-khoi-ky-can-giua-doc.docx`.
- **sct-laocai-org-vn 2.10.1:** ref 02 mục 2a — Bắc Ninh thành phố trực thuộc Trung ương từ 20/9/2026, Quảng Ninh từ 01/9/2026 (chưa dẫn số Nghị quyết Quốc hội vì chưa có bản gốc).
- `trang-thai/gcn-hoa-chat-quang-huy.md` (mới) + bản chép trong `ho-so-sct-vn`; marketplace 4.11.168.

## 23/10/2026 — kccn-sct-vn 1.56.0: QĐ 3936/QĐ-HĐ tiêu chí lựa chọn chủ đầu tư hạ tầng CCN Tân Hợp

- Bạn gửi bản ký PDF và bản Word trình ký QĐ 3936/QĐ-HĐ ngày 22/10/2026 của Hội đồng đánh giá lựa chọn CĐT CCN Tân Hợp (PCT UBND tỉnh Ngô Hạnh Phúc ký, TM. Hội đồng).
- **kccn-sct-vn 1.56.0**: ref 51 mới (khuôn chuẩn Quy định tiêu chí, thể thức bản ký, căn cứ NĐ 303/2026, NĐ 48/2026); bản gốc PDF + .txt; bản Word trong vi-du-thuc-te; ref 27, 39, 46, mẫu 03.2 cập nhật.
- `trang-thai/ccn-tan-hop.md` mới (bậc 7 xong, chờ họp Hội đồng chấm điểm); `ho-so-sct-vn` sinh lại bản chép.

## 22/10/2026 (đợt 2) — sct-laocai-org-vn 2.10.0 + 16 plugin PATCH: QĐ 6226/QĐ-SCT (chức năng các phòng), chốt số phân công Ban Giám đốc QĐ 6320/QĐ-SCT

- Bạn gửi bản PDF ký số QĐ 6320/QĐ-SCT ngày 06/10/2026 (phân công GĐ, PGĐ), QĐ 6226/QĐ-SCT ngày 02/10/2026 (Quy định chức năng Văn phòng và các phòng, thay QĐ 59/QĐ-SCT) và QĐ 3628/QĐ-UBND (trùng tệp đã có). Số, ngày, người ký đọc bằng `extract_metadata.py`. Hai QĐ của Sở là văn bản nội bộ — chỉ viết lại nội dung, không lưu bản gốc vào kho công khai.
- **sct-laocai-org-vn 2.10.0**: ref 01 viết lại theo QĐ 6226 (Điều 3–8, giữ số mục để viện dẫn; bảng thay đổi so với QĐ 59); SKILL.md căn cứ, tóm tắt phòng, lĩnh vực của PGĐ Thuân tại Phòng QLCN (dầu khí, luyện kim, BVMT - CN môi trường, ATVSLĐ), bảng routing; ref 03 mục A chốt số 6320; ref 04 mục B ghi kết quả ban hành 03 dự thảo.
- Đổi số dẫn "QĐ 6286/QĐ-SCT ngày 05/10/2026" (phân công) → "QĐ 6320/QĐ-SCT ngày 06/10/2026" ở 16 plugin, mỗi plugin tăng một bậc PATCH: attp 1.7.2 (kèm căn cứ ATTP theo QĐ 6226), bvmt 1.7.2, dacn 1.11.2, hc 1.6.2, hl-vlncn 1.5.2, hnh 1.17.1, kccn 1.55.1, kho-vlncn 1.13.3, pccc 1.5.1, qlks 2.3.2, quy-hoach 1.6.1, sd-vlncn 2026.10.22.2, tkm 1.5.2, vbhc 2.36.2, xd 1.7.2, xp 1.8.2.
- `scripts/check_facts.py`: rule `qd-phan-cong-bgd-la-6320`, `qd-59-sct-da-thay-bang-6226` (FAIL). `registry/trang-thai.csv`: thêm QĐ 59, 6226, 766, 6320, 6286/QĐ-SCT; sinh lại `registry/`, `vbpl.json`.

## 22/10/2026 — sd-vlncn-sct-vn 2026.10.22.1, pccc-sct-vn 1.5.0, kho-vlncn-sct-vn 1.13.2, vbhc-vn 2.36.1: Nghị định 392/2026/NĐ-CP (điều kiện an ninh, trật tự)

- Bạn gửi NĐ 392/2026/NĐ-CP ngày 20/10/2026 (hiệu lực 15/11/2026) — sửa NĐ 96/2016 (điều kiện ANTT), NĐ 99/2016, NĐ 137/2020, NĐ 69/2024, NĐ 70/2024, NĐ 149/2024, NĐ 356/2025; Điều 50 sửa khoản 2 Điều 41 NĐ 347/2026. Bản Word + PDF + `.txt` lưu ở plugin chủ `sd-vlncn-sct-vn/skills/sd-vlncn-sct-vn/van-ban-goc/2026.10.20-392.2026.ND.CP-Sua-doi-cac-ND-TTHC-dieu-kien-kinh-doanh-an-ninh-trat-tu.*`.
- **sd-vlncn-sct-vn 2026.10.22.1**: ref 13 mới (GCN ANTT: ngành nghề có sử dụng VLNCN và TCTN, thẩm quyền Phòng CSQLHC Công an tỉnh / Cục C06, cấp đổi khi hết hạn, 04/03 ngày làm việc, tài liệu PCCC, ngừng kinh doanh; bảng đối chiếu điều khoản); SKILL.md, ref 01, 02, 04, 10, INDEX.
- **pccc-sct-vn 1.5.0**: ref 16 mục B.9 (bãi bỏ Mẫu PC19–PC21 lùi hiệu lực cùng Luật sửa đổi; nghiệm thu PCCC không đổi); ref 08.
- **kho-vlncn-sct-vn 1.13.2**: ref 06 mục III (tài liệu PCCC kho trong hồ sơ GCN ANTT ≠ văn bản nghiệm thu PCCC trong hồ sơ GP sử dụng).
- `scripts/check_facts.py`: rule `nd-96-2016-kem-nd-392` (WARN). `registry/trang-thai.csv`: thêm NĐ 392/2026, NĐ 96/2016, NĐ 149/2024; NĐ 347/2026 ghi bị sửa bởi Điều 50 NĐ 392/2026.
- **vbhc-vn 2.36.1**: `data/vbpl.json` sinh lại từ `registry/trang-thai.csv` (thêm NĐ 392/2026, NĐ 96/2016, NĐ 149/2024).

## 21/10/2026 — data360x-sct-vn 1.3.0: từ 10/10/2026 văn bản đi, đến nằm trên EGOV

- Bạn báo 21/10/2026: từ 10/10/2026 văn bản của Sở chuyển sang nền tảng chính quyền số EGOV (`egov1.laocai.gov.vn`), Data360X dừng ở lượt quét 10/10.
- **data360x-sct-vn 1.3.0**: khối cảnh báo đầu `SKILL.md` (kho `theo-doi/` dừng ở 10/10/2026, văn bản sau đó chưa có — không kết luận "không có"); ref 03 mục 7 (công cụ soi EGOV `egov_soi.py` + `soi-egov.bat` ở kho `ccn-laocai` PR #113, kết quả `vlncn-laocai/theo-doi/egov/soi/`; bot EGOV giữ nguyên đầu ra cũ).
- `scripts/check_facts.py`: rule `data360x-sau-10-10-2026-la-egov` (WARN).

## 19/10/2026 (đợt 3) — hnh-sct-vn 1.17.0: không cấp trùng phương tiện cho các đơn vị khác nhau

- **Nguyên tắc 28 (ref 19) mới:** KHÔNG cấp trùng phương tiện cho các đơn vị khác nhau (Bạn chốt 19/10/2026). Một phương tiện chỉ có tên trong Giấy phép còn hiệu lực của một người vận tải; soát biển số với mọi Giấy phép còn hiệu lực ngay khi nhận hồ sơ; trùng thì đề nghị đơn vị nộp sau bỏ phương tiện trùng, hoặc đơn vị đang có Giấy phép làm thủ tục điều chỉnh trước; Sở không tự rút phương tiện khỏi Giấy phép đã cấp; văn bản gửi doanh nghiệp viết theo dữ kiện, không viết như thể Nghị định 161/2024 cấm; Biên bản ghi kết quả soát trùng. Tiền lệ: hồ sơ axit nitric Toàn Phát TQ trùng 03 đầu kéo, 03 sơ mi rơ moóc, 04 container bồn với Giấy phép số 5216/GP-SCT ngày 24/8/2026.
- **Ref 11:** thêm dòng soát trùng vào checklist đối chiếu nhóm Phương tiện; lỗi thẩm định thường gặp 28.
- **SKILL.md:** mục lục nguyên tắc thêm 28; "27 nguyên tắc" → "28 nguyên tắc".
- `scripts/check_facts.py`: rule `hnh-cap-trung-khong-dan-nd161` (WARN, chỉ hnh-sct-vn).
- `plugin.json` 1.16.0 → 1.17.0.

## 19/10/2026 (đợt 2) — kccn-sct-vn 1.55.0, vbhc-vn 2.36.0, ho-so-sct-vn 1.0.2: Chương trình 130-CTr/TU — Thường trực Tỉnh ủy kiểm tra 15 dự án KCN, CCN, khoáng sản

- Gộp nhánh `claude/ctr130-thuong-truc-tinh-uy-18-10` của phiên claude.ai (không đẩy được từ phiên đó; Bạn gửi bundle). Nhánh dựng trên `204fc21` nên đánh lại số cho khớp `main`: ref 48 → **49**, ref 49 → **50**; kccn 1.53.0/1.54.0 → **1.55.0**; vbhc 2.35.0/2.36.0 → **2.36.0**.
- **kccn-sct-vn 1.55.0**: ref 49 (hiện trạng 15 dự án đến 17/10/2026; quy tắc báo cáo của UBND tỉnh gửi Thường trực Tỉnh ủy; rà bài phát biểu Chủ tịch, Bí thư), ref 50 (tài liệu Giám đốc đón đoàn theo khung 14 nhãn; báo cáo tổng hợp của Sở; số QLNL, QLKS; QĐ 2548 Cam Đường); mẫu 09, 10; 10 mẫu thật `.docx` trong `vi-du-thuc-te/`. Hồ sơ mới `trang-thai/ctr-130-thuong-truc-tinh-uy-kiem-tra-du-an.md` (ho-so-sct-vn 1.0.2 chép lại).
- **vbhc-vn 2.36.0**: Nhóm Q, Nhóm R trong `phong-tranh-sai-lam.md`; sổ lỗi L004–L010 (đề xuất R26–R29 cho `qa_rules.py`, chưa cài).

## 19/10/2026 — kccn-sct-vn 1.54.0, dacn-sct-vn 1.11.1: QĐ 3865/QĐ-UBND ngày 17/10/2026 thành lập CCN Xuân Ái

- **kccn-sct-vn 1.54.0**: bản gốc QĐ 3865/QĐ-UBND (Bạn gửi 19/10/2026) + `.txt` vào `van-ban-goc/`; ref 48 (mới) tóm tắt Điều 1–4, bảng tọa độ 18 mốc VN-2000 + WGS84 (tính lại 75,00 ha), hệ quả 26 CCN đã thành lập / 10 cụm doanh nghiệp làm CĐT; ref 12, 31, 39 cập nhật; 10 dòng "đang trình" ở ref 30, 41, 43, 44 ghi "lịch sử". Hồ sơ mới `trang-thai/ccn-xuan-ai.md`.
- **dacn-sct-vn 1.11.1**: ref 12 số CCN hiện hành 26 cụm/1.103,78 ha.
- `scripts/check_facts.py`: rule `ccn-xuan-ai-da-thanh-lap-qd-3865` (FAIL); tách lại 2 rule `qd-05-2025-…`, `ubnd-viet-tat-…` bị dồn chung dict nên trước đó không chạy.
- Website ccn-laocai cập nhật cùng ngày (CCN Xuân Ái sang danh sách đã thành lập, ranh giới 18 mốc).

## 18/10/2026 (đợt 3) — Nạp 3 văn bản quy phạm Bạn gửi: NĐ 303/2026 (kccn 1.53.0), NĐ 30/2020, NĐ 74/2026 (vbhc-vn 2.35.0)

- **kccn-sct-vn 1.53.0**: bản gốc NĐ 303/2026/NĐ-CP 01/8/2026 (PDF quét 6 MB export-ignore + OCR .txt); ref 24 bảng đối chiếu 18 khoản Điều 1 đọc từ bản gốc, hết "thiếu bản gốc". Chưa có bản Word.
- **vbhc-vn 2.35.0**: NĐ 30/2020/NĐ-CP (Word + PDF + .txt), NĐ 74/2026/NĐ-CP (Word + PDF + .txt) vào `van-ban-goc/`; registry thêm NĐ 74/2026.

## 18/10/2026 — sct-laocai-org-vn 2.9.0 + 14 plugin bậc PATCH: chuyển PR 115/112 lên bản hiện tại — bản gốc NĐ 351/2026, TT 50/2026, QĐ 3628/QĐ-UBND; căn cứ chức năng Sở QĐ 05/2025 → QĐ 3628

- **sct-laocai-org-vn 2.9.0** — `van-ban-goc/`: NĐ 351/2026/NĐ-CP 11/9/2026 (+ .txt), TT 50/2026/TT-BCT 13/9/2026 (bản quét + .txt OCR), QĐ 3628/QĐ-UBND 02/10/2026 (3,9 MB — export-ignore, chỉ trên GitHub; + .txt OCR có dấu). `references/04-qd-3628-chuc-nang-co-cau-so-2026.md` (nhánh 115 để ở số 03, main đã dùng 03): tóm lược từng điều NĐ 351 (Đ1, k11–13 Đ2), TT 50 sửa TT 37 (bảng đối chiếu khoản ↔ điều; điểm y k2 Đ4 địa chất - khoáng sản; Đ3 chuyển tiếp ATTP), QĐ 3628 (Đ1 chức năng không có KCN; Đ2 k12; Đ3 06 phòng + Chi cục QLTT; Đ8; không có điều khoản bãi bỏ QĐ 05/2025), QĐ 3589 bổ nhiệm PGĐ Phạm Năng Chung; mục B/C của nhánh (03 dự thảo 04/10, việc còn chờ) đã lỗi thời vì QĐ 6286 05/10/2026 trên main đã chốt → chỉ một đoạn lịch sử. SKILL.md: cơ cấu 06 phòng theo Đ3 QĐ 3628 (thay "QĐ 05/2025 — 5 phòng"), NĐ 40/2025 → lịch sử (hiện hành NĐ 351/2026), routing "Địa chất, khoáng sản → Phòng QLKS", KCN không thuộc chức năng Sở theo QĐ 3628/TT 50 (đối chiếu NQ 66.25: UBND tỉnh đã phân công tại QĐ 3628 không có KCN — ghi theo văn bản mới hơn, nêu rõ), 3 dòng ❌ mới, GATE hành văn cập nhật. Chi tiết: `CHANGELOG-v2026.10.18.md`.
- Rule `qd-05-2025-da-thay-bang-qd-3628` (FAIL) vào `scripts/check_facts.py`. Thay dẫn QĐ 05/2025/QĐ-UBND → QĐ 3628/QĐ-UBND ngày 02/10/2026 trên bản main của 44 tệp ở 14 plugin (dòng về văn bản ký trước 02/10/2026 giữ nguyên, ghi "lịch sử"): **attp 1.7.1, bvmt 1.7.1, hc 1.6.1, hl-vlncn 1.5.1, hnh 1.15.1, kccn 1.51.1, kho-vlncn 1.13.1, pccc 1.4.1, qlks 2.3.1, sd-vlncn 2026.10.18.1, tkm 1.5.1, xd 1.7.1, xp-hc-vlncn 1.7.1, xp 1.8.1**. `.gitattributes` sinh lại (`export_ignore.py`). Chưa chạy `sync_marketplace.py`, `build_registry.py`, `build_so_cai_van_ban_goc.py` — chạy gộp sau khi merge.
## 18/10/2026 (đợt 2) — Chuyển PR 116 lên main: vbhc-vn 2.34.0 (Nhóm P, R24, R25), dacn-sct-vn 1.11.0 (Kế hoạch Bài toán lớn số 2 bản trình ký 04/10/2026)

- **vbhc-vn 2.34.0** — nội dung PR 116 (nhánh `vbhc-2.29.0-nhom-p-r19-r20`, Bạn chốt 04/10/2026) chuyển lên bản hiện tại, mã quy tắc đổi R19→**R24**, R20→**R25** (main đã có R19–R23 khác). R25: Nơi nhận theo vị thế, doanh nghiệp riêng dòng sau cùng (FAIL khi chung dòng cơ quan nhà nước; baseline WARN chốt lại cho mẫu VP UBND `thong-bao-ket-luan-ubnd`). R24 **thu hẹp phạm vi**: "Ủy ban nhân dân" → "UBND" chỉ ở khối Nơi nhận và ô bảng phụ lục; thân văn bản viết đầy đủ theo checklist rà soát độc lập dòng 12 (17/10/2026); **phần căn cứ chờ Bạn chốt phạm vi**. Nhóm P (P1–P9, 16 nhóm A–P), 2 mục mới `cong-thuc-thuc-chien.md` (phụ lục bảng; khối ký cùng trang, chuỗi keep_with_next, đo fill%), sổ lỗi L002, L003. Chi tiết: `vbhc-vn/skills/vbhc-vn/CHANGELOG-v2026.10.18-2.md`.
- **dacn-sct-vn 1.11.0** — ref 11 mục III.2 "Kế hoạch bản trình ký 04/10/2026": TTr 5728/TTr-SCT 15/9/2026 → CV 9958/UBND-NC 30/9/2026 → mẫu KH 467/KH-UBND; căn cứ 4 nhóm + KL 83-KL/TW; cấu trúc 7 mục, 06 nội dung, 14 dự án; điểm Bạn chốt. `trang-thai/bai-toan-lon-so-2.md`: thêm 2 văn bản đã phát hành, bước bản trình ký 04/10/2026, bỏ vướng mắc "PR 116 chưa gộp".
- `scripts/check_facts.py`: rule WARN `ubnd-viet-tat-noi-nhan-trong-mau` (chỉ dòng Nơi nhận "(b/c)" trong mẫu .md). Không chuyển `registry/`, `marketplace.json` của nhánh — sinh lại bằng script theo quy trình chung khi gộp.
## 18/10/2026 — chuyển PR 114 (kccn-sct-vn ref 43 mục F) và PR 135 (`scripts/xuat_gemini.py`)

- kccn-sct-vn: chuyển PR 114 — ref 43 mục F khung tin Zalo báo cáo CCN hằng tuần (bản 1.52.0 ở cùng đợt): khung 03 mục Giám đốc Sở yêu cầu 04/10/2026, quy tắc gõ `1)` `+` không dùng danh sách tự động, tin mẫu kỳ 04/10/2026 ghi rõ là ví dụ (số mới nhất xem ref 44, 46); ref 32 thêm dòng trỏ sang.
- Gốc kho: chuyển PR 135 — `scripts/xuat_gemini.py` xuất bộ plugin thành gói Markdown (Gem) + bản .txt văn bản gốc (NotebookLM) cho tài khoản Gemini dự phòng; danh sách NHOM đối chiếu với 24 plugin hiện có (22 xuất, bỏ data360x-sct-vn và skcn-vn có chủ đích), script tự cảnh báo plugin chưa xếp nhóm; CLAUDE.md mục Quy tắc nghiệp vụ chung thêm dòng hướng dẫn.
## 18/10/2026 — kccn-sct-vn 1.52.0: địa bàn ưu đãi đầu tư cấp xã QĐ 2167/QĐ-UBND (thay QĐ 1894), QĐ 2752 vùng DTTS và miền núi — chuyển từ PR 127

- **kccn-sct-vn 1.52.0** — ref 47 (mới, chuyển từ nhánh `kccn-1.50.0-dia-ban-uu-dai-qd-2167`): QĐ 2167/QĐ-UBND ngày 23/6/2026 công bố địa bàn ưu đãi đầu tư cấp xã (87 ĐBKK + 08 KK; căn cứ **NĐ 96/2026/NĐ-CP**, QĐ 2752/QĐ-UBND) thay thế QĐ 1894/QĐ-UBND ngày 07/11/2025; danh mục nguyên văn; 04 phường Văn Phú, Yên Bái, Nam Cường, Âu Lâu không có tên; bảng nơi đặt từng KCN, CCN; QĐ 2752/QĐ-UBND ngày 31/12/2025 (95 xã: 12 KV I, 36 KV II, 47 KV III); hồ sơ vụ CV 232/CV-LCIDI-HT bổ sung cho ref 46 mục D (CV 6468/SCT-CN). `van-ban-goc/`: 5 PDF + 5 `.txt` cùng tên (QĐ 1894, QĐ 2752 ≥ 3 MB export-ignore). Ref 16 sửa căn cứ QĐ 2167 (không phải NĐ 31/2021). SKILL.md mục I.17.
- `scripts/check_facts.py`: rule `qd-1894-dia-ban-uu-dai-thay-boi-qd-2167` (FAIL). `trang-thai/ccn-thong-nhat-1.md`: câu hỏi mở về số QĐ 636/QĐ-UBND cho thuê đất giai đoạn 1.
## 18/10/2026 — hnh-sct-vn 1.16.0: chuyển PR 129 — Mẫu 7, 8 container bồn; nguyên tắc 22–27; rule hnh-* check_facts

- **hnh-sct-vn 1.16.0**: chuyển nội dung PR 129 (gồm PR 111) lên bản hiện hành — Mẫu 7 Biên bản thẩm định bản gọn, Mẫu 8 Giấy phép cho hàng đi bằng container bồn (đã chuẩn hóa theo quy tắc 13/10/2026); nguyên tắc 22–27 ở ref 19; ref 16 mục 11, 12; ref 11 lỗi 20–27; 3 rule `hnh-*` (WARN) trong `scripts/check_facts.py`. Chi tiết: `hnh-sct-vn/skills/hnh-sct-vn/CHANGELOG-v2026.10.18.md`.
## 18/10/2026 — Nâng cấp tiếp theo 8 đề xuất: ho-so-sct-vn 1.0.0, mau-dgrr-khuc-vlncn 1.0.0, vbhc-vn 2.33.0, ngày hiệu lực từ bản gốc, thống kê sổ lỗi

- **ho-so-sct-vn 1.0.0** (mới): gói claude.ai của `trang-thai/` + script trạng thái hồ sơ; `scripts/build_ho_so_plugin.py` đồng bộ (ghi_nhat_ky.py tự gọi, CI `--check`); `trang_thai_lib.py` chạy được trong gói.
- **mau-dgrr-khuc-vlncn 1.0.0** (mới): user skill Báo cáo đánh giá rủi ro / Kế hoạch ứng cứu khẩn cấp (TT 23/2024 Phụ lục VI, IX) đưa vào kho.
- **vbhc-vn 2.33.0**: `qa_all.py` ghi PDF vào thư mục ghi được (`VBHC_QA_DIR`) → CI render thật, WIDOW/SIGSPLIT chạy trên GitHub; WIDOW và SIGSPLIT-trong-ô-ký hạ WARN theo mẫu thật.
- `scripts/trich_hieu_luc.py`: điền ngày ban hành, hiệu lực còn trống trong `registry/trang-thai.csv` từ bản .txt gốc (12 dòng, ghi_chu "hiệu lực máy trích"); `scripts/thong_ke_so_loi.py`: đếm lỗi Bạn chỉ ra theo tuần từ sổ lỗi tự ghi.

## 17/10/2026 (đợt 2) — vbhc-vn 2.32.0: sửa các lỗi có từ trước phát hiện khi kiểm thử

- **vbhc-vn 2.32.0** — `qa_pdf_check.check_sig_split` viết lại theo khối ký thật trong .docx: hết báo nhầm văn bản có phụ lục, bắt được khối ký gãy giữa "KT. GIÁM ĐỐC" và tên người ký; `tests/test_sigsplit.py`. `cite_check.py` tra thêm sổ cái văn bản gốc. `build_vb.py`: thẻ `[[…]]` → chữ tím; "Kính gửi" một nơi nhận không chấm cuối; nhắc phần còn là của mẫu.

## 17/10/2026 — Nâng cấp hệ plugin theo bản giao việc 17/10/2026: trạng thái hồ sơ dùng chung, nhật ký cuối phiên, tự ghi lỗi, GATE 0 kế hoạch soạn thảo, GATE 0b dàn ý, rà soát độc lập bản cuối

- **Mục 5 — `trang-thai/`** (mới, gốc kho): mẫu `MAU.md`, 8 tệp khởi tạo (4 CCN, ủy quyền GĐ Sở, Bài toán lớn số 2, Làng Cang 2, KH 130); `scripts/tim_ho_so.py` (chọn tệp từ câu yêu cầu theo dòng "Bí danh:"), `scripts/trang_thai_ho_so.py` (bảng tổng hợp, lọc `--plugin`), `scripts/check_trang_thai.py` (chạy kèm `check_descriptions.py` → CI), `scripts/trang_thai_lib.py`; CLAUDE.md GATE "Đọc trạng thái hồ sơ". **kccn-sct-vn 1.51.0**: `trang_thai_cum.py` dẫn sang tệp trạng thái; ref 26 đính chính ngày QĐ 2736/QĐ-UBND.
- **Mục 6 — nhật ký cuối phiên**: `scripts/ghi_nhat_ky.py` (một lệnh ghi nhật ký + cập nhật Bước đã xong / Bước tiếp theo / Vướng mắc / Quyết định; tự gộp khi quá 10 mục; chặn thông tin riêng tư; `--tam`, `--nap-tam`, `--tao-moi`); CLAUDE.md mục "Kết thúc phiên".
- **Mục 4 — tự ghi lỗi**: CLAUDE.md mục "Tự ghi lỗi"; sổ lỗi có cấu trúc `references/so-loi-tu-ghi.md` từng plugin (L001 — ngày — tiêu đề; Lỗi; Cách đúng; Ví dụ; Máy kiểm); `scripts/check_anti_error_format.py` (`--tao`, `--so-tiep`; chạy kèm `check_descriptions.py` → CI). Mục anti-error văn xuôi cũ giữ nguyên.
- **Mục 1 — GATE 0 kế hoạch soạn thảo** (**vbhc-vn 2.31.0**): SKILL.md mục GATE 0 (a–f; kế hoạch ghi `ke-hoach-soan.txt`, không gửi duyệt; mẫu `templates/ke-hoach-soan-mau.txt`); `qa_rules.py` **R23** WARN — số hiệu văn bản quy phạm phải khớp tệp gốc trong kho hoặc căn cứ của phiên (`can-cu-phien.txt`); `tests/test_gate0.py` + file lỗi r23; baseline WARN cập nhật có chủ đích (+33 WARN R23 trên 10 mẫu thật dẫn văn bản quy phạm chưa có bản gốc).
- **Mục 2 — GATE 0b dàn ý**: vbhc-vn SKILL.md GATE 0b + `reference/dan-y-mac-dinh.md` (14 loại, nguồn từ mẫu thật, Phụ lục VI/VII/IX TT 23/2024/TT-BCT); dẫn chiếu kèm dàn ý mặc định ở **bpb-sct-vn 1.6.0**, **kccn-sct-vn 1.51.0**, **dacn-sct-vn 1.10.0**, **sd-vlncn-sct-vn 2026.10.17.1** (plugin mau-dgrr-khuc-vlncn không nằm trong kho này — dàn ý đánh giá rủi ro, ứng cứu khẩn cấp đặt ở sd-vlncn và vbhc-vn).
- **Mục 3 — GATE cuối rà soát độc lập** (vbhc-vn 2.31.0): `scripts/checklist_ra_soat.txt` (30 điểm), `scripts/ra_soat_doc_lap.py` (16 số đo), `scripts/kiem_tra_truoc_khi_giao.py` (một lệnh gộp qa_all + cite_check + rà soát, `--tu-sua` lỗi hình thức, tối đa 2 vòng; **1,5 giây** trên công văn mẫu, mục tiêu < 30 giây); tác tử phụ chạy nền song song; sổ lỗi L001 (sau Kính gửi 1 dòng, ô ký cao tương ứng Nơi nhận); `tests/test_ra_soat.py`.
- **Sửa lỗi có từ trước, phát hiện khi kiểm thử C3**: `scripts/tim_van_ban.py` (và 24 bản chép trong plugin) không tìm được số hiệu có chữ Đ (NĐ-CP, QĐ-UBND) do biểu thức `[đ[dđ]]`, kết luận sai "chưa có trong kho". Nâng bậc minor 19 plugin chỉ đổi bản chép: attp 1.7.0, atvsld 1.1.0, bvmt 1.7.0, dat-dai 1.3.0, data360x 1.2.0, hc 1.6.0, hl-vlncn 1.5.0, hnh 1.15.0, kho-vlncn 1.13.0, pccc 1.4.0, qlks 2.3.0, quy-hoach-ct 1.6.0, sct-laocai-org 2.8.0, skcn 1.2.0, tkm 1.5.0, vbhc-pdf-reader 2.1.0, xd 1.7.0, xp-hc-vlncn 1.7.0, xp 1.8.0.

## 13/10/2026 — vbhc-vn 2.30.0, hnh-sct-vn 1.14.0, hl-vlncn-sct-vn 1.4.8, tkm-sct-vn 1.4.4, sd-vlncn-sct-vn 2026.10.13.1: thủ tục hành chính không gửi Ban Giám đốc Sở; Nơi nhận cỡ 11; khối ký cách thân 1 dòng; quét phông Times New Roman trước khi xuất

- Bạn chốt 13/10/2026 (vụ 3 công văn hoàn thiện hồ sơ vận chuyển HHNH Toàn Phát TQ, An Bình, Tân Phúc Hưng trình trên hệ thống quản lý văn bản mới, PGĐ ký số báo lỗi): văn bản giải quyết thủ tục hành chính **không gửi Ban Giám đốc Sở**, chỉ gửi trực tiếp các đơn vị theo đúng quy định; các dòng Nơi nhận cỡ 11; khối Nơi nhận - ký cách thân đúng 1 dòng; toàn bộ file phông Times New Roman. Máy kiểm và công cụ sửa ở vbhc-vn 2.30.0 (R19–R22, `scripts/chuan_hoa_xuat_ban.py`).
- **vbhc-vn 2.30.0** — `scripts/chuan_hoa_xuat_ban.py` (mới; `TemplateDoc.save()`, `build_vb.py` tự gọi); R19–R22 trong `qa_rules.py` + 4 file lỗi; bỏ "- Ban Giám đốc Sở;" ở 2 mẫu thật thủ tục hành chính; baseline WARN cập nhật có chủ đích; SKILL.md Quy tắc 11.
- **hnh-sct-vn 1.14.0** — ref 16 + Mẫu 5 Giấy phép (Sở): bỏ Ban GĐ Sở, chuẩn phông, Nơi nhận cỡ 11.
- **hl-vlncn-sct-vn 1.4.8**, **tkm-sct-vn 1.4.4**, **sd-vlncn-sct-vn 2026.10.13.1** — mẫu văn bản thủ tục hành chính bỏ Ban Giám đốc Sở ở Nơi nhận.
- `scripts/check_facts.py`: rule `tthc-khong-gui-ban-giam-doc-so` (FAIL khi dòng Nơi nhận có BP1C/Một cửa mà vẫn gửi Ban Giám đốc Sở).

## 12/10/2026 — hc-sct-vn 1.5.0: Nghị quyết 19/2026/NQ-CP + Thông tư 26/2026/TT-BCT (cắt giảm, phân cấp TTHC hóa chất), Chiến lược QĐ 726/QĐ-TTg, 13 biểu mẫu mới

- **hc-sct-vn 1.5.0** — Bạn gửi 10 PDF (bản quét, OCR + soi ảnh): 7 văn bản đã có bản Word trong plugin (không lưu trùng); nạp **TT 26/2026/TT-BCT 20/5/2026** (bản ký số, hiệu lực 29/5/2026) vào `van-ban-goc/03-thong-tu/`, **QĐ 726/QĐ-TTg 16/6/2022 + CV 3698/BCT-HC** vào `van-ban-goc/07-chien-luoc/` (kèm .txt); **NQ 19/2026/NQ-CP 29/4/2026** dùng bản đã có ở hnh-sct-vn. **ref 18 (mới)**: lớp sửa đổi đè lên NĐ 25, 26, TT 01, 02 — GP XNK kiểm soát đặc biệt nhóm 1, GP nhập khẩu hóa chất cấm, GCN dịch vụ tồn trữ mọi cơ sở về UBND cấp tỉnh; điều kiện kinh doanh viết lại (bằng cấp "tương đương", Phụ lục III NĐ 25); hồ sơ GCN/GP **bỏ Thông báo nghiệm thu, Phiếu ATHC**; GP kiểm soát đặc biệt 14 ngày, tồn trữ 10 ngày, XNK 05 ngày, cấp lại 03 ngày; Hội đồng KH tách luồng dự án/cơ sở, KH điều chỉnh chuyển thẳng bước phê duyệt; miễn trừ ≤ 1 %, thí nghiệm ≤ 1 mg, XNK tại chỗ, miễn xuất trình GP đến 31/12/2026; NQ 19 hết hiệu lực 01/3/2027. **ref 19 (mới)**: Chiến lược ngành hóa chất đến 2030, tầm nhìn 2040. `mau-ho-so/TT-26-2026/`: 13 mẫu Mẫu 01–13 Phần III TT 26 tách từ bản Word (thay Mẫu 06a-c, 10a-c, 11a-c, PL IX TT 01; 01c, 03a, 03đ TT 02); xóa mẫu cũ. Sửa ref 01–06, 09, 13–16, SKILL.md. Phát hiện bản Word TT 26 ở qlks-sct-vn thiếu chữ "cấp," tại điểm c khoản 1 Điều 3 TT 01 (khoản 5 Điều 24) — lấy theo bản ký số.
- Việc chờ Bạn: sửa số khoản Điều 24 TT 26 tại mục 40, 42, 43 dự thảo Quyết định ủy quyền chung (dự thảo đã gồm ba nhiệm vụ mới về tỉnh — đính chính 13/10/2026); nạp Quyết định công bố TTHC hóa chất sau TT 26 để có mã TTHC.

## 12/10/2026 — dacn-sct-vn 1.9.0: CV 10349/UBND-KT theo dõi SXKD doanh nghiệp hằng tháng; GCN ĐKĐT điều chỉnh lần 5 Nhà máy bao bì thùng phuy KCN Tằng Loỏng

- **dacn-sct-vn 1.9.0** — ref 15 (mới): **CV 10349/UBND-KT ngày 09/10/2026** của Chủ tịch UBND tỉnh Nguyễn Tuấn Anh — Sở Công Thương chủ trì theo dõi, nắm bắt tình hình SXKD **37 DN công nghiệp + 41 DN thương mại** (Phụ lục), gửi **Thống kê tỉnh + Sở Tài chính trước ngày 10 hằng tháng** (Thống kê tỉnh tổng hợp trước ngày 12; cấp bách báo ngay); không phát sinh TTHC, ưu tiên CSDL sẵn có. Ref 08 + sổ dự án **CBCT-082**: **GCN ĐKĐT 8280788124 điều chỉnh lần 5 ngày 09/10/2026** (BQL Khu kinh tế; căn cứ VB 10320/UBND-KT) — Công ty TNHH SX&XNK Bao Bì, Lô CN3 KCN Tằng Loỏng, 300.000 thùng phuy/năm, 16,133 tỷ, bổ sung 600 m² nhà xưởng vận hành Quý III/2027 (khép vụ 4639/SCT-KH 03/8/2026 ở kccn ref 26). Hai tệp gốc Bạn gửi trong phiên lưu `van-ban-goc/` kèm `.txt` (CV 10349 bản quét 4,6 MB → export-ignore; máy phiên không có tesseract nên bản `.txt` do Claude đọc ảnh gõ lại, số 10349 và ngày 09 khớp trường điền điện tử).
- ⚠️ Ký hiệu CV: trang ký ghi UBND-KT, trang Phụ lục in UBND-TH — dùng **10349/UBND-KT**.

## 12/10/2026 — Nạp 23 văn bản pháp luật công khai từ lượt quét Data360X 10/10/2026 vào sổ đăng ký; vbhc-vn 2.28.3

- `registry/trang-thai.csv` + `vbhc-vn/skills/vbhc-vn/data/vbpl.json` (155 → 178 văn bản) qua `nap_vbpl_data360x.py`: QĐ 3725/QĐ-UBND (điều chỉnh CCN Phú Thịnh 1), QĐ 80, 81, 84, 86/2026/QĐ-UBND, QĐ 2469/QĐ-BCT, QĐ 177, 178/QĐ-BQL, 11 QĐ quy chế vận hành liên hồ chứa và các QĐ-UBND khác. Ngày hiệu lực để trống, chưa đối chiếu bản gốc.
- Dây chuyền: bot đã gỡ dấu "đã gom" cho 111 văn bản chạm trần (10/10); đã ra lệnh lượt *Quet Data360X (may co quan)* 45 ngày để lấy lại — chờ máy ở Lào Cai bật.

## 10/10/2026 — Cập nhật 07 plugin từ bản tin Data360X 10/10/2026 (bot quét 738 văn bản từ 28/9, tải 30 tệp): kccn 1.50.0, qlks 2.2.0, sct-laocai-org 2.7.0, hc 1.4.0, dacn 1.8.0, quy-hoach-ct 1.5.0, hl-vlncn 1.4.7

- **kccn-sct-vn 1.50.0** — ref 46: kết luận Chủ tịch UBND tỉnh về các CCN (**TB 181/TB-VPUBND 08/10/2026**: cam kết tiến độ 09 CĐT; 08 cụm NSNN trình trước 15/10; trang thông tin KCN/CCN tích hợp AI; sửa Quy chế CCN Quý IV; khu TĐC cách KCN/CCN trên 1,5 km; Minh Quân, Y Can khởi công tháng 11/2026); **QĐ 3725/QĐ-UBND 09/10/2026** điều chỉnh CCN Phú Thịnh 1 (địa điểm, bổ sung giấy công nghệ cao, hợp kim nhôm; tiến độ 03 giai đoạn); mẫu trả lời miễn tiền thuê đất Thống Nhất 1 (CV 6468/SCT-CN; **QĐ 2167/QĐ-UBND 23/6/2026 thay QĐ 1894 về địa bàn ưu đãi**); tiêu chí Tân Hợp; mục lục việc tuần.
- **qlks-sct-vn 2.2.0** — ref 25: **Chỉ thị 17/CT-UBND 09/10/2026** của Chủ tịch UBND tỉnh về QLNN địa chất, khoáng sản (15 nhiệm vụ giao Sở; thay Chỉ thị hai tỉnh cũ; báo cáo về Sở trước 15/12; xã báo cáo 10/7 và 15/12; Thuế gửi số thu hằng quý); vụ thu hồi khoáng sản khi san nền KCN Phú Xuân (6452/SCT-KS); QĐ 3676/QĐ-UBND mỏ apatit Tam Đỉnh – Làng Phúng; danh sách 8 đơn vị khai thác apatit; tọa đàm Luật ĐC&KS 13/10; **Phòng Quản lý Khoáng sản ký hiệu `/SCT-KS`, `Lưu: VT, KS.`**.
- **sct-laocai-org-vn 2.7.0** — ref 03: chuỗi văn bản sắp xếp tổ chức 29/9–09/10 (QĐ 3620, **QĐ 3628/QĐ-UBND 02/10/2026**, QĐ 3589, QĐ 6231 bổ nhiệm PTP Phòng QLKS Nguyễn Hồng Vân, 10 QĐ điều động, QĐ 6478); Phòng QLKS vận hành (TP Lưu Đức Cường; ký hiệu SCT-KS); ⚠️ **sổ văn bản ghi QĐ phân công BGĐ là 6320/QĐ-SCT 06/10/2026, còn 6286./QĐ-SCT 05/10 là Quy chế làm việc — chờ bản gốc để chốt**; 6426/SCT-KH điều chỉnh phân công Đề án 08.
- **hc-sct-vn 1.4.0** — ref 16 mục 5b: **CV 6395/SCT-CN 08/10/2026** hướng dẫn chung DN hóa chất (GCN cũ đến 31/12/2027; hóa chất mới vào danh mục và Biện pháp → Kế hoạch trước 31/12/2026; kho mượn của bên mua, bên bán không thay thế điều kiện kho; CSDL).
- **dacn-sct-vn 1.8.0** — ref 14: khuyến công 2026–2030 theo **TB 504/TB-CN 08/10/2026** (NĐ 235/2025; TT 139/2026/TT-BTC 25/9/2026; TT 66/2026/TT-BCT 06/10/2026; 05 nhiệm vụ); Đề án cụm liên kết ngành CN chuyên môn hóa (CV 6194/SCT-CN; 1505/BQLCKCN).
- **quy-hoach-ct-vn 1.5.0** — ref 11: Điều chỉnh QH điện VIII bước 1 (VB 8151/BCT-ĐL; 10251/UBND-KT; CV 6415/SCT-NL; báo cáo trước 12/10/2026); Đề án CN ứng dụng năng lượng nguyên tử (VB 7832/BCT-CLCS; CV 6220/SCT-CN; 14 ý kiến, xã Bản Liền đề nghị bổ sung 4 nội dung).
- **hl-vlncn-sct-vn 1.4.7** — ref 07: KH 6421/KH-SCT 09/10/2026 (kỳ kiểm tra 10/10, PGĐ Chiến ký, căn cứ QĐ 3628, bảng phân công 9 việc).
- Dây chuyền: bot `ccn-laocai` sửa 3 lỗi trong ngày (QuickEdit làm bot đứng; GitHub 422 ghi tệp trùng; văn bản chạm trần tệp/lượt bị đánh dấu đã gom → 111 văn bản của ba lượt 12/9, 30/9, 10/10 đã gỡ dấu để lấy lại; trần 30 → 60). Văn bản quan trọng còn chờ lượt sau: QĐ 3628, 3620/QĐ-UBND; QĐ 6286, 6320/QĐ-SCT; 10 QĐ điều động; Chỉ thị 16/CT-UBND; TT 63, 66/2026/TT-BCT; KH 462, 285/KH-UBND; QĐ 3661/QĐ-UBND.
- Ghi nhận để Bạn xem: dòng Lưu các văn bản phát hành 08–09/10/2026 (6468, 6395/SCT-CN; 6417/SCT-KS; 6415/SCT-NL) vẫn ghi tên chuyên viên trong ngoặc — trái quy ước "Lưu: VT, CN." chốt 01/10/2026 (rule `luu-khong-ghi-ten-chuyen-vien`).

## 09/10/2026 — Sổ cái văn bản gốc dùng chung, bản .txt toàn văn cho mọi tệp gốc, công cụ tìm, Hộp thư nạp kho `_inbox/`; nâng patch 24 plugin

- Bạn chốt 09/10/2026 (sau vụ hỏi khoảng cách an toàn nổ mìn theo QCVN 01:2019/BCT, phiên trả lời "không mở được toàn văn" dù tệp .doc có trong kho-vlncn-sct-vn): văn bản quy phạm gửi MỘT LẦN là nằm trong kho, có toàn văn tra được bằng máy, mọi phiên đều tìm thấy.
- `scripts/build_so_cai_van_ban_goc.py` (mới): quét mọi `van-ban-goc/` + văn bản có số hiệu trong `vi-du-thuc-te/`, đọc số hiệu, ngày, tên từ tên tệp (quy ước `YYYY.MM.DD-SỐ.KÝ.HIỆU-Tên`) hoặc 3.000 ký tự đầu bản .txt; sinh `DANH-MUC-VAN-BAN-GOC.csv` ở gốc kho và `van-ban-goc/00-DANH-MUC-CHUNG.md` trong từng plugin (giống nhau); chép `scripts/tim_van_ban.py` vào mọi plugin; cảnh báo cùng số hiệu ở nhiều plugin (18 trường hợp, chưa xóa — Bạn chốt plugin chủ); `--check` chạy kèm `check_descriptions.py` (CI đỏ khi lệch hoặc còn câu "chưa có trong gói").
- `scripts/trich_chu_van_ban_goc.py` (viết lại): bản .txt cùng tên cho MỌI tệp .pdf/.doc/.docx/.xlsx trong `van-ban-goc/` (.doc qua soffice → docx rồi bóc `word/document.xml`, không dùng `--convert-to txt` vì hỏng mã tiếng Việt; PDF quét OCR tiếng Việt, đánh dấu `[OCR]`; NFC); kiểm tra chất lượng (tỷ lệ "?" < 0,5 %, phải có "CỘNG HÒA XÃ HỘI CHỦ NGHĨA"/"Điều 1"/"Căn cứ"); `--check` chặn CI khi thiếu hoặc không đạt. Sinh mới 248 bản .txt (trước: 18/266 tệp gốc có .txt cùng tên).
- `scripts/tim_van_ban.py` (mới, chép vào `skills/<plugin>/scripts/` của 24 plugin): tìm số hiệu/cụm từ qua 3 lớp (danh mục → toàn văn .txt/.md mọi plugin → nhắc đến trong reference), NFC, không phân biệt hoa thường, dấu ngăn tương đương; chạy được trong gói claude.ai.
- SKILL.md của 24 plugin: khối "Tra văn bản gốc" dưới tiêu đề (tra danh mục + chạy tim_van_ban trước khi nói chưa có; cấm "chưa có trong gói", "không mở được toàn văn", "tra mạng khi cần nguyên văn"; 7 bước nạp văn bản trong phiên; không có quyền ghi thì hướng dẫn Hộp thư). `check_facts.py` rule `khong-noi-chua-co-trong-goi` (FAIL). Sửa INDEX/00-MUC-LUC của sd-vlncn-sct-vn, xp-sct-vn, xp-hc-vlncn-sct-vn, kho-vlncn-sct-vn, xd-sct-vn — bỏ các câu đó, dẫn đúng đường dẫn.
- Hộp thư nạp kho: `_inbox/README.md` (6 bước kéo thả trên GitHub), `.github/workflows/nap-kho.yml` + `scripts/nap_kho.py` (đọc số/ngày/cơ quan bằng script, đoán plugin chủ theo bảng từ khóa, đổi tên chuẩn, chuyển vào `van-ban-goc/`, sinh .txt, dựng lại danh mục, xóa khỏi `_inbox/`, mở PR "Nạp kho: …" kèm cảnh báo tệp > 3 MB và kho > 480 MB). Cần bật Settings → Actions → Workflow permissions (Read and write + Allow GitHub Actions to create PR).
- `CLAUDE.md`: mục "Sổ cái văn bản gốc dùng chung, bản .txt toàn văn, Hộp thư nạp kho (Bạn chốt 09/10/2026)".
- 24 plugin nâng patch (attp 1.6.1, atvsld 1.0.2, bpb 1.5.1, bvmt 1.6.3, dacn 1.7.1, dat-dai 1.2.1, data360x 1.1.2, hc 1.3.3, hl-vlncn 1.4.6, hnh 1.11.4, kccn 1.49.2, kho-vlncn 1.12.3, pccc 1.3.3, qlks 2.1.3, quy-hoach-ct 1.4.3, sct-laocai-org 2.6.2, sd-vlncn 2026.10.9.1, skcn 1.1.1, tkm 1.4.3, vbhc-pdf-reader 2.0.5, vbhc 2.28.2, xd 1.6.3, xp-hc-vlncn 1.6.3, xp 1.7.1); mỗi plugin có `CHANGELOG-v2026.10.09.md`.

## 08/10/2026 (lần 2) — Bản trích chữ toàn văn cho mọi PDF văn bản quy phạm trong van-ban-goc; CI chặn khi thiếu

- Bạn chốt: PDF gốc đẩy lên GitHub là được, nhưng Claude phải nắm trọn nội dung trong gói claude.ai. `CLAUDE.md` bổ sung quy tắc; `scripts/trich_chu_van_ban_goc.py` mới (pdftotext hoặc tesseract tiếng Việt, đánh dấu [OCR]); `check_descriptions.py` gọi `--check` → CI đỏ khi còn PDF thiếu .txt.
- Sinh 15 bản .txt (≈ 7,5 MB) cho hnh-sct-vn (NĐ 105/2025, NQ 19/2026, TT 23/2024), kccn-sct-vn (QĐ 16/2026, 2170, 2336, 2338, 2390, 2463, 2736, 2978), sd-vlncn-sct-vn (NĐ 17/2022), xd-sct-vn (NĐ 217/2026, QĐ 11/2026), xp-sct-vn (Luật 88/2025 bản quét). Bản OCR có thể sai số, ngày — trích nguyên văn phải đối chiếu PDF gốc.

## 08/10/2026 — Quy tắc chung: văn bản quy phạm pháp luật Bạn gửi phải lưu bản Word; kccn-sct-vn 1.49.1, sct-laocai-org-vn 2.6.1

- `CLAUDE.md`: Bạn chốt 08/10/2026 — văn bản quy phạm pháp luật Bạn gửi phải lưu bản Word vào `van-ban-goc/` ngay trong phiên, reference ghi đường dẫn file gốc và bảng đối chiếu khoản sửa đổi; đọc số, năm từ chính file trước khi lưu. Script rà tồn đọng `scripts/check_ban_word_vbqppl.py`.
- kccn-sct-vn ref 24: Nghị định 303/2026/NĐ-CP thiếu bản gốc; bảng đối chiếu khoản của Điều 1 (chưa đủ); bẫy trùng số 303/2025 ≠ 303/2026.
- sct-laocai-org-vn: lưu bản Word, PDF Nghị định 303/2025/NĐ-CP ngày 19/11/2025. `registry/trang-thai.csv`: thêm NĐ 303/2025; ghi ngày ban hành NĐ 303/2026.

## sd-vlncn-sct-vn 2026.10.7.2 — 07/10/2026: Giấy phép dịch vụ nổ mìn 46/GP-ATMT (Công ty TNHH Đồng Tiến) — thông tin và kinh nghiệm

- Ref 07 mục Q: GP dịch vụ nổ mìn do Cục KTAT&MTCN cấp lại ngày 02/10/2026 (hạn 01/10/2028); bốn điều kiện khác chuẩn của Cục; hồ sơ cấp lại k5 Đ40 không cần văn bản đề nghị của UBND tỉnh; phí 50% = 2 triệu; khoảng trống GP 10/5 – 01/10/2026 cần lưu ý khi rà hoạt động dịch vụ của DN.
- Ref 01: dòng hồ sơ cấp lại GP dịch vụ nổ mìn. Ref 12 (máy sinh): mục E2 GP dịch vụ nổ mìn — trang web vlncn-laocai đã nhập GP và script đồng bộ thêm loại `dich_vu_no_min`.

## kccn-sct-vn 1.49.0 — 07/10/2026: CCN Đầm Hồng (BC 541/BC-UBND phường Yên Bái); Ban Chỉ đạo KCN Võ Lao, Bản Qua (QĐ 2029/QĐ-UBND); kết luận Chủ tịch UBND tỉnh về KCN Võ Lao (TB 173/TB-VPUBND)

- Reference 45 mới: hiện trạng CCN Đầm Hồng đến 29/9/2026 (lấp đầy 100%, 23 cơ sở, chưa có QĐ thành lập, Đề án di dời 42,9 tỷ về Âu Lâu 2028–2029, Sở thẩm định 10/2026); thành phần, nhiệm vụ Ban Chỉ đạo KCN Võ Lao, Bản Qua (PGĐ Chiến thành viên, BQL KKT thường trực); mốc chỉ đạo KCN Võ Lao: bàn giao ≥ 20 ha tháng 10, ~100 ha cuối tháng 11, khởi công tháng 11/2026.
- Ref 12, 15, 30 trỏ sang ref 45; check_facts rule `vo-lao-khoi-cong-thang-11-2026` (WARN). Bản gốc 03 văn bản không đưa vào kho công khai.

## xp-sct-vn 1.7.0 — 07/10/2026: xử phạt VPHC lĩnh vực sở hữu công nghiệp (VBHN 25/2026/VBHN-NĐ-BKHCN; NĐ 99/2013 sđ 126/2021, 46/2024, 186/2026)

- Reference 11 mới: Sở xử phạt hàng giả mạo nhãn hiệu, chỉ dẫn địa lý, tem nhãn giả (Đ12, 13) và xâm phạm quyền, cạnh tranh không lành mạnh khâu lưu thông (Đ6, 9, 11, 14) qua Chi cục QLTT (Đ18: KSV 25, Đội trưởng 75, Chi cục trưởng 125 tr — mức cá nhân, tổ chức ×2); GĐ Sở CT không có thẩm quyền; GĐ Sở KH&CN 200 tr; NĐ 186/2026 bãi bỏ thẩm quyền thanh tra (Đ16, 17) từ 15/7/2026; thủ tục Chương IV; câu viện dẫn chuẩn.
- Văn bản gốc: PDF bản sao y UBND tỉnh (18,7 MB, export-ignore) + bản trích chữ .md + phiếu sao y. Ma trận ref 90 thêm dòng 19. `registry/trang-thai.csv`: NĐ 186/2026, NĐ 99/2013.

## attp-sct-vn 1.6.0 — 07/10/2026: Thông tư 63/2026/TT-BCT về cơ sở dữ liệu thực phẩm, truy xuất nguồn gốc (thay TT 11/2026/TT-BCT từ 15/11/2026)

- Reference 12 mới: TT 63/2026/TT-BCT ngày 30/9/2026 (hiệu lực 15/11/2026) — 8 nhóm dữ liệu; việc của Sở tham mưu UBND tỉnh (Điều 15: số hóa GCN ATTP còn hiệu lực, hồ sơ công bố, hậu kiểm, báo cáo); nghĩa vụ truy xuất của cơ sở (Điều 9-11: hồ sơ phải lưu, lưu 12/60 tháng, cung cấp trong 24 giờ, các bước, Mẫu báo cáo Phụ lục); khung công văn yêu cầu truy xuất.
- Ref 08, 05, SKILL.md cập nhật; bản gốc .docx + text trong van-ban-goc. TT 63 vẫn dẫn NĐ 15/2018 + NQ 15/2026 — củng cố kết luận áp dụng NĐ 15/2018.
- `scripts/check_facts.py`: rule `tt-11-2026-bct-thay-boi-tt-63` (FAIL). `registry/trang-thai.csv`: thêm TT 63/2026; dựng lại registry.

## 07/10/2026 — sd-vlncn-sct-vn 2026.10.7.1, hnh-sct-vn 1.11.3: báo cáo VLNCN tháng 9/2026 của Công ty TNHH Huy Hoàng Lục Yên; đồng bộ CSDL trang vlncn-laocai

- sd-vlncn-sct-vn ref 12 (máy sinh): thêm báo cáo 51/2026/BC-HHLY ngày 01/10/2026 kỳ tháng 9/2026 (Amonit AD1 43 kg, ANFO 475 kg, kíp điện K8 261 cái; tồn 156 kg / 200 kg / 338 cái); GP sử dụng VLNCN cập nhật đến 07/10/2026 (thêm 5466, 5467, 5468/GP-SCT; 1285/GP-UBND hết hiệu lực).
- hnh-sct-vn ref 20 (máy sinh): thêm 5622/GP-SCT ngày 11/9/2026, tổng 16 GP.
- Nguồn: PDF lưu `Trangsct/vlncn-laocai-files` (`uploads/bao_cao/51_BC-HHLY.pdf`), CSDL trang nạp qua `import_bao_cao.py`.

## dacn-sct-vn 1.7.0 — 07/10/2026: mốc số liệu 9 tháng năm 2026; thế mạnh công nghiệp và đề xuất hợp tác với Trung Quốc

- Reference 12 mới: số liệu 9 tháng năm 2026 từ BC 998/BC-TKT ngày 30/9/2026, BC 432-BC/ĐU ngày 16/9/2026, báo cáo giao ban tháng 10 của Sở — bảng hai nguồn lệch nhau (GRDP 9,53% / 9,09%; công nghiệp - xây dựng 38,21% / 37,58%), số khớp (GTSXCN 56.678 tỷ +9,9%; IIP +7,7%; XNK 2.993,05 triệu USD +34,83%; 12 KCN lấp đầy 73,9%), diễn biến dự án đã xác nhận (Quý Xa hoạt động lại 10/9/2026).
- Reference 13 mới: khung 12 mục công văn cung cấp thế mạnh công nghiệp, đề xuất hợp tác với Trung Quốc (Văn bản 10073/UBND-NC ngày 03/10/2026); Bạn chốt 07/10/2026: không nêu tên riêng doanh nghiệp, dựng bản đầy đủ, không đưa đất hiếm vào đề xuất hợp tác; QĐ 453/QĐ-TTg ngày 18/3/2026 đối chiếu bản gốc.
- Rà thông tin cũ: SKILL.md, ref 02, 08, 09, 10. check_facts: `dacn-moc-ktxh-moi-nhat-9-thang` (FAIL), `qd-453-ten-de-an-day-du` (WARN).

## 06/10/2026 — Phân công Ban Giám đốc mới (QĐ 6286/QĐ-SCT ngày 05/10/2026): PGĐ Chiến ký hóa chất, VLNCN thay PGĐ Thuân (15 plugin)

- QĐ 6286/QĐ-SCT ngày 05/10/2026 của Giám đốc Sở (thay QĐ 766/QĐ-SCT ngày 12/02/2026): GĐ + 6 PGĐ. **PGĐ Nguyễn Đình Chiến** phụ trách Phòng QLCN, nhận thêm **hóa chất, VLNCN, PCTT-TKCN**; **PGĐ Hoàng Văn Thuân** phụ trách **Phòng Quản lý Khoáng sản** (mới), giữ khai thác - chế biến khoáng sản, thiết kế mỏ, luyện kim, CN môi trường, ATVSLĐ, địa chất; **PGĐ Phạm Năng Chung** (mới) — thăm dò, trữ lượng, cấp phép, đóng cửa mỏ, tiền cấp quyền, đấu giá, KS làm VLXD. Xử lý thay khi vắng: Chiến ↔ Giang, Thuân ↔ Chung, Thành ↔ Tưởng.
- Bạn chốt 06/10/2026: dự kiến PGĐ Chiến ký thay PGĐ Thuân cả các việc Phòng QLCN mà QĐ không ghi đích danh (HHNH, PCCC, an toàn ngành ngoài ATVSLĐ, KTCTNT công trình CN không thuộc mỏ). Văn bản đã ký trước 05/10/2026 giữ nguyên (lịch sử).
- sct-laocai-org-vn 2.6.0 (viết lại mục Ban Giám đốc, routing, khối ký, xã theo dõi); đổi khối ký, Phiếu trình, trưởng đoàn sang PGĐ Chiến: sd-vlncn-sct-vn 2026.10.6.1, kho-vlncn-sct-vn 1.12.2, hl-vlncn-sct-vn 1.4.5, hc-sct-vn 1.3.2, hnh-sct-vn 1.11.2, pccc-sct-vn 1.3.2; quy tắc người ký: vbhc-vn 2.28.1, xd-sct-vn 1.6.2; khoáng sản tách Thuân/Chung: qlks-sct-vn 2.1.2, tkm-sct-vn 1.4.2, quy-hoach-ct-vn 1.4.2; sửa ghi cũ gán năng lượng/hóa chất cho PGĐ Thuân: bvmt-sct-vn 1.6.2, dacn-sct-vn 1.6.3, xp-sct-vn 1.6.2.
- `scripts/check_facts.py`: rule `pgd-chien-ky-hoa-chat-vlncn-hhnh` (FAIL — 6 plugin hóa chất, VLNCN, HHNH, PCCC), `phan-cong-bgd-du-thao-lan-4` (FAIL); thêm khóa `skip_rel` bỏ qua từng file. `registry/trang-thai.csv`: ghi chú người ký QĐ 2867.

## kccn-sct-vn 1.48.1 — 06/10/2026: tỷ lệ lấp đầy bình quân CCN tính trên đất công nghiệp đã GPMB

- Bạn chốt sau cuộc họp UBND tỉnh 06/10/2026: tỷ lệ lấp đầy bình quân tính trên diện tích đất công nghiệp đã giải phóng mặt bằng, không chia cho toàn bộ đất CN quy hoạch của 25 cụm; 26,96% trong Báo cáo 05/10/2026 là cách tính cũ, bị phê bình. Ref 44 mục B.6; SKILL.md VII.11; check_facts `ccn-lap-day-binh-quan-tren-dat-da-gpmb` (FAIL).

## kccn-sct-vn 1.48.0, bpb-sct-vn 1.5.0 — 06/10/2026: Báo cáo và bài phát biểu tóm tắt phục vụ cuộc họp UBND tỉnh về các CCN (Giấy mời 565/GM-UBND ngày 05/10/2026)

- kccn-sct-vn 1.48.0 — Reference 44 mới: **khung Báo cáo CCN gửi UBND tỉnh do Giám đốc chốt** (bố cục 05 phần; thứ tự Thống Nhất 1 → Phú Thịnh 1, 2, 3 → Minh Quân → Y Can → Bảo Minh → Mông Sơn → Yên Hợp 2; khung cố định từng cụm với "* Đề nghị UBND tỉnh chỉ đạo:" in đậm + mỗi việc một gạch đầu dòng; nguyên nhân "trước hết thuộc về chủ đầu tư…", "Trách nhiệm chính thuộc…, sau đó là…"; 03 nhóm nguyên nhân; "UBND tỉnh đã nhiều lần chỉ đạo"; chỉ quy trách nhiệm khi có căn cứ; ước 1.500 lao động/cụm 75 ha không ghi cách tính; dẫn nguồn đủ lần đầu; Phụ lục I chỉ 09 cụm vốn doanh nghiệp; khối ký cùng trang câu kết); hiện trạng 25 cụm đến 05/10/2026; đất Chè Văn Hưng 72,23 ha theo BC 499/BC-SNNMT ngày 05/6/2026 (03 đề xuất chưa được cho ý kiến) và BC 1107/BC-SNNMT ngày 02/10/2026 (2,3 ha dôi dư Phú Thịnh 2); BC 214/BC-LCIDI (Thống Nhất 1 thi công từ 01/10/2026); mốc 08 cụm NSNN: hồ sơ 10/10, trình 15/10/2026; quy ước tin Zalo; hỏi đáp QHCT 1/500 không tự miễn GPXD. SKILL.md mục I.2, bảng reference, mục VII.10. `vi-du-thuc-te/`: Báo cáo bản cuối 05/10/2026.
- bpb-sct-vn 1.5.0 — kho-bai-mau thêm bài phát biểu tóm tắt 03 trang của Giám đốc tại cuộc họp 06/10/2026 (mẫu "phát biểu tóm tắt đi kèm Báo cáo đầy đủ", SKILL.md mục 7); `build_bpb.py` thẻ `[BREAK]` thụt dòng đầu (mục 6).
- `scripts/check_facts.py`: `ccn-thu-tu-phu-thinh-1-2-3` (FAIL), `ccn-lao-dong-uoc-80-8-ld-ha` (FAIL), `che-van-hung-40-97-ha-khac-pham-vi` (WARN).

## kccn-sct-vn 1.47.0 — 04/10/2026: danh mục thu hút đầu tư các CCN, các KCN và tin báo cáo Lãnh đạo, số chốt hết 01/10/2026

- Reference 43 mới: phân nhóm, số cộng danh mục CCN (09 cụm doanh nghiệp làm chủ đầu tư 634,95 ha, 5.158,58 tỷ; 05 cụm đã nộp hồ sơ, có Bản Phiệt 1; 22 cụm kêu gọi sau khi bỏ CCN Thống Nhất 35 ha); 14 KCN (Cam Đường chưa khởi công; quy hoạch phân khu Đông An chưa phê duyệt); 10 lỗi đã bắt trong file nguồn; 05 điểm vênh còn mở; mẫu tin báo cáo Lãnh đạo.
- Bạn chốt 04/10/2026: chưa rõ thì bỏ khỏi bản trình; tên 02 file danh mục cùng một kiểu (ref 31 mục 13). Rà thông tin cũ ở ref 32, 34, 36, 41, 42.
- check_facts: `kcn-cam-duong-chua-khoi-cong`, `ccn-mong-son-tmdt-496-651` (FAIL).

## dat-dai-sct-vn 1.2.0 — 02/10/2026: nạp QĐ 40, 43, 47/2026 và QĐ 18, 20/2025 của tỉnh, Luật 43/2024, Luật 146/2025, NĐ 101/2024, NĐ 226/2025; hoàn tất đối chiếu Sổ tay

- Reference 13 mới: phân cấp cho Chủ tịch UBND cấp xã (QĐ 40/2026/QĐ-UBND, hiệu lực 01/6/2026) và trình tự, thủ tục đất đai của tỉnh (QĐ 47/2026/QĐ-UBND, hiệu lực 28/6/2026; cho thuê đất không quá 15 ngày làm việc).
- Reference 12 thêm mức thưởng bàn giao mặt bằng sớm, hỗ trợ ổn định sản xuất kinh doanh (QĐ 18/2025), cây trồng vật nuôi (QĐ 20/2025), nghiệm thu sản phẩm đo đạc (QĐ 43/2026).
- Reference 11: các mốc 02, 03, 05 ngày làm việc và 30 ngày làm việc là hướng dẫn riêng của Sổ tay; hiệu lực Luật Đất đai 01/8/2024.
- `registry/trang-thai.csv` thêm 9 văn bản.

## dat-dai-sct-vn 1.1.0 — 02/10/2026: nạp bản gốc 14 văn bản đất đai, đối chiếu Sổ tay với bản gốc, thêm văn bản của tỉnh

- Bản gốc (Word): Luật Đất đai 31/2024/QH15; NQ 254/2025/QH15; NĐ 71, 88, 102/2024; NĐ 151/2025; NĐ 49, 50/2026; NQ 66.3/2025, 66.11/2026; Văn bản 1153/BNNMT-QLĐĐ; NQ 19/2025/NQ-HĐND; QĐ 21/2025/QĐ-UBND; QĐ 49/2026/QĐ-UBND.
- Reference 11 mới: kết quả đối chiếu — 07 điểm Sổ tay dẫn chưa đúng hoặc chưa đủ, 11 quy định Sổ tay chưa nêu, bảng hiệu lực. Reference 12 mới: Bảng giá đất Lào Cai (có giá đất từng KCN, CCN), bồi thường nhà xưởng và di chuyển máy móc, diện tích tối thiểu tách thửa.
- Sửa reference 01 đến 10, SKILL.md; `registry/trang-thai.csv` thêm 12 văn bản đã đối chiếu.
- Còn thiếu bản gốc: QĐ 40/2026/QĐ-UBND, QĐ 18/2025/QĐ-UBND, QĐ 43/2026/QĐ-UBND (Lào Cai), NĐ 101/2024, NĐ 226/2025.

## dat-dai-sct-vn 1.0.0 — 02/10/2026: plugin mới về đất đai phục vụ dự án công nghiệp (thu hồi đất, bồi thường, hỗ trợ, tái định cư)

- Nguồn: Sổ tay hướng dẫn trình tự, thủ tục bồi thường, hỗ trợ, tái định cư khi Nhà nước thu hồi đất của Sở Nông nghiệp và Môi trường tỉnh Lào Cai (file tạo 27/7/2026; không số, ngày, người ký — không dùng làm căn cứ viện dẫn).
- 10 reference: văn bản viện dẫn; thẩm quyền UBND, Chủ tịch UBND cấp xã, Hội đồng bồi thường, chủ đầu tư; quy trình 12 bước; bảng mốc thời hạn; kiểm đếm bắt buộc, cưỡng chế; thưởng bàn giao sớm, khiếu nại, hồ sơ địa chính; 10 tình huống phát sinh; 39 biểu mẫu và bảng quy đổi số mẫu; áp dụng cho Sở Công Thương (đọc báo cáo GPMB KCN, CCN); 14 điểm chưa thống nhất trong Sổ tay. Checklist đọc báo cáo GPMB.
- Bản gốc PDF 13,4 MB (export-ignore, chỉ trên GitHub) kèm bản trích chữ bằng máy.
- Chưa đối chiếu bản gốc các luật, nghị định, quyết định Sổ tay viện dẫn; chưa ghi `registry/trang-thai.csv`.
- kccn-sct-vn 1.48.2: thêm dòng liên kết sang `dat-dai-sct-vn`.
- marketplace: thêm entry `dat-dai-sct-vn`. Trên claude.ai có thể phải Remove rồi Add lại marketplace để entry mới hiện ra.
## 01/10/2026 — Dòng Lưu không ghi tên chuyên viên (20 plugin)

- Bạn chốt 01/10/2026: từ nay không ghi tên chuyên viên ở cuối văn bản — dòng Lưu chỉ ghi `Lưu: VT, CN.` (công văn nội bộ Phòng `Lưu: CN.`), thay quy ước cũ "Lưu: VT, CN(tên)".
- vbhc-vn 2.28.0: `fill_template.chuan_hoa_dong_luu()` tự bỏ tên khi dựng từ mẫu thật cũ (`build_vb.py`, `TemplateDoc.save()`); R07 WARN khi còn tên; template trắng 02–06, 08 sửa dòng Lưu; mẫu thật `examples/` giữ nguyên.
- sct-laocai-org-vn 2.5.0: bảng chuyên viên ↔ lĩnh vực chỉ còn để phân việc, không đưa tên vào văn bản.
- Mọi plugin nghiệp vụ: mẫu văn bản, hướng dẫn về `Lưu: VT, CN.`; chỗ nêu chuyên viên tham mưu đổi "CN(Tên)" thành "CV Tên". Ví dụ thực tế, văn bản gốc, CHANGELOG cũ giữ nguyên (lịch sử).
- `scripts/check_facts.py`: rule mới `luu-khong-ghi-ten-chuyen-vien` (FAIL), bỏ rule `cn-m-cuong-vlncn`.
- Phiên bản: attp-sct-vn 1.5.2, atvsld-sct-vn 1.0.1, bvmt-sct-vn 1.6.1, dacn-sct-vn 1.6.2, data360x-sct-vn 1.1.1, hc-sct-vn 1.3.1, hl-vlncn-sct-vn 1.4.4, hnh-sct-vn 1.11.1, kccn-sct-vn 1.46.1, kho-vlncn-sct-vn 1.12.1, pccc-sct-vn 1.3.1, qlks-sct-vn 2.1.1, quy-hoach-ct-vn 1.4.1, sct-laocai-org-vn 2.5.0, sd-vlncn-sct-vn 2026.10.1.1, tkm-sct-vn 1.4.1, vbhc-vn 2.28.0, xd-sct-vn 1.6.1, xp-hc-vlncn-sct-vn 1.6.2, xp-sct-vn 1.6.1.

## kccn-sct-vn 1.46.0 — 01/10/2026: 38 nhóm ngành, nghề thu hút đầu tư KCN Phú Xuân, Phú Xuân 1 (VB 9813/UBND-XD ngày 27/9/2026); chi tiết QĐ 3480 tuyến 4E

- Ref 15 mục IV-ter mới: bảng 38 nhóm ngành (mã ngành QĐ 36/2025/QĐ-TTg, STT Phụ lục II NĐ 48/2026/NĐ-CP), điều kiện BVMT, lưu ý khi góp ý dự án thứ cấp.
- Ref 23: mặt cắt, cơ cấu tổng mức đầu tư 130 tỷ của tuyến QL4E – CCN Thống Nhất 1 theo bản gốc QĐ 3480.

## kccn-sct-vn 1.45.1 — 01/10/2026: Bạn chốt lấy số liệu theo báo cáo của xã, chủ đầu tư (mới hơn)

- Ref 42 mục C đã chốt: Yên Thế lấp đầy 59,5%, 05 DN; Hưng Khánh 32,75%; Bắc Văn Yên theo danh sách xã; Y Can khởi công dự kiến 11/2026; lấp đầy bình quân 23 cụm tính lại 30,49%. Ref 31 mục 12 mới; ref 41 đánh dấu số cũ là lịch sử.
- check_facts: `ccn-yen-the-lap-day-59-5`, `ccn-hung-khanh-lap-day-32-75` (FAIL); `ccn-y-can-khoi-cong-11-2026` lên FAIL.

## kccn-sct-vn 1.45.0 — 01/10/2026: báo cáo của UBND cấp xã và chủ đầu tư hạ tầng theo CV 6059/SCT-CN ngày 28/9/2026

- Reference 42 mới: 07 báo cáo (Bắc Duyên Hải; phường Văn Phú — Phú Thịnh 1, 2, 3; xã Lục Yên — Yên Thế; xã Đông Cuông — Bắc Văn Yên, Đông An, An Bình; xã Hưng Khánh; Công ty 888 — Phú Thịnh 2; Công ty Tây Bắc — Y Can): số liệu GPMB, doanh nghiệp, hạ tầng, kiến nghị; bảng 12 điểm vênh chờ chốt.
- Ref 41 trỏ sang ref 42; check_facts thêm `ccn-phu-thinh-2-chua-co-qd-thue-dat` (FAIL), `ccn-y-can-khoi-cong-11-2026` (WARN).
- Kèm theo: sinh lại `vbhc-vn/.../data/vbpl.json` từ `registry/trang-thai.csv` (bước nạp VBPL đầu phiên; không có dòng mới).

## bvmt-sct-vn 1.6.0 — 01/10/2026: Quy chế dữ liệu tài nguyên và môi trường tỉnh Lào Cai (QĐ 3556/QĐ-UBND ngày 30/9/2026)

- Reference 12 mới: phần việc của Sở Công Thương theo Quy chế kèm QĐ 3556/QĐ-UBND — giao nộp dữ liệu (≤ 30 ngày sau nghiệm thu nhiệm vụ; 01 năm; 03–04 tháng hồ sơ XDCB), biên bản BM.01 TT 03/2022, metadata, Mẫu 01 và báo cáo Mẫu 05 NĐ 73/2017 trước 15/12 hằng năm; bảng dữ liệu TNMT đang ở Sở; điểm vênh về khoáng sản với NQ 66.25/2026/NQ-CP; lịch việc đề xuất.
- Bản gốc + bản trích chữ tại `bvmt-sct-vn/.../van-ban-goc/tinh/`; ref 01, 02, SKILL.md, INDEX cập nhật.
- QĐ 44/2021/QĐ-UBND (Lào Cai) và QĐ 23/2011/QĐ-UBND (Yên Bái) bị bãi bỏ từ 30/9/2026: rule check_facts `qd-44-2021-ubnd-du-lieu-tnmt-bai-bo`, ghi vào `registry/trang-thai.csv`.
- Kèm theo: nạp 4 văn bản pháp luật mới từ `vlncn-laocai/theo-doi/de-xuat-vbpl.csv` (QĐ 2405/QĐ-BCT, QĐ 3430, 3433, 3443/QĐ-UBND) vào `registry/trang-thai.csv`, sinh lại `vbhc-vn/.../data/vbpl.json`.

## sd-vlncn-sct-vn 2026.9.30.1 — 30/9/2026: PANM bản đầy đủ có bìa, đường kẻ quốc hiệu; kíp theo thiết kế đã thẩm định (Kim Thành)

- Anti-error 37 (references/11): PANM giao doanh nghiệp phải đầy đủ, dài theo Phụ lục VII TT 23/2024; bìa viền kép, đường kẻ Straight Connector dưới tên DN và tiêu ngữ (gạch ngang dài), đánh số trang từ trang nội dung; kíp tính theo chỉ tiêu thiết kế đã thẩm định, không tự dựng tỷ lệ kíp/kg; bỏ câu đối chiếu thừa dễ làm DN bị bắt lỗi; viện dẫn thiết kế bằng văn bản thẩm định của Sở.
- mau-van-ban/22: thêm mục "Trình bày bắt buộc khi xuất PANM cho doanh nghiệp"; references/07 mục K: sửa chuỗi thiết kế 2021 (Sơn Thái, 88/BCTT-AH, VB 897/SCT-KTATMT ngày 18/5/2021), thêm giai đoạn 2.
- Ví dụ thực tế: script dựng PANM Kim Thành và bản .docx đầy đủ 42 trang (57.115 kíp/năm, 40.480 kg thuốc nổ/năm).
- scripts/check_facts.py: rule `kim-thanh-tham-tra-2021-88-bctt`.

## data360x-sct-vn 1.1.0 — 30/9/2026: hàng đợi TAY thay runner

- Reference 05 mới: tiến trình TAY (`ccn-laocai/tay/tay.py`) trên laptop/máy bàn tự kéo việc từ `vlncn-laocai/yeu-cau/*.json` mỗi 10 phút; định dạng tệp yêu cầu, 3 cách ghi, chờ/đọc kết quả, nhịp tim `trang-thai/tay.json`. `goi_bot.py --qua-tay`. SKILL.md: ưu tiên TAY, bốn workflow runner chỉ còn dự phòng.
- Bối cảnh: bot ngừng 11 ngày (18–29/9), runner lên laptop hỏng 3 lần, lượt online bị cổng từ chối; Bạn chốt 30/9/2026 xây lại bộ công cụ (`ccn-laocai/bot/KE-HOACH-XAY-LAI.md`).

## 29/9/2026 — marketplace: sửa lỗi claude.ai ngừng đồng bộ từ 11/9 (archive kho vượt trần 512 MB)

- Nguyên nhân: claude.ai tải archive zip của kho khi đồng bộ, trần 512 MB (docs Cowork → Limits). Archive nén: 503,6 MB ở commit 10/9 (đồng bộ được), 512,8 MB ở commit 11/9 (bvmt 1.5.0 thêm 5 PDF), 520,1 MB ngày 28/9 → "Sync failed", mọi plugin trên claude.ai đứng ở bản 10/9 trong khi kho và CI vẫn bình thường.
- Sửa: `scripts/export_ignore.py` (mới) sinh `.gitattributes` đánh `export-ignore` cho 55 tệp ≥ 3 MB → archive còn 207 MB; tệp vẫn nằm trong kho cho git clone / Claude Code. `check_descriptions.py` gọi thêm `export_ignore.py --check` (CI đỏ nếu `.gitattributes` lệch hoặc archive dự tính > 400 MB, plugin > 150 MB).
- CLAUDE.md, README: ghi cơ chế đồng bộ của claude.ai (tự chạy khi push/merge vào main, nút Re-sync) và quy tắc kèm bản trích chữ cho văn bản gốc nặng.
- Không đổi nội dung hay version plugin nào.

## data360x-sct-vn 1.0.6 — 28/9/2026: sửa lỗi "Sync failed" trên claude.ai

- Description SKILL.md của data360x-sct-vn có `danh-muc-<năm>.json` — ký tự `<` `>` làm claude.ai từ chối đồng bộ marketplace; đổi thành `danh-muc-NĂM.json`.
- `scripts/check_descriptions.py`: chặn ký tự `<` `>` trong description plugin.json và mọi SKILL.md.

## kccn-sct-vn 1.44.0 — 28/9/2026

- Kỳ cập nhật 28/9/2026 (ref 41): Mông Sơn, Yên Hợp 2 đã thành lập (QĐ 3426, 3427 ngày 23/9/2026); tuyến Quốc lộ 4E phê duyệt dự án QĐ 3480 ngày 27/9/2026; bản gốc QĐ 2071 (IC18 260 tỷ, gỡ cờ đỏ địa danh); lấp đầy CCN 29,02%; 08 quy ước bộ tài liệu họp Chủ tịch UBND tỉnh; rà lại ref 12, 22, 23, 30, 31, 39; 02 rule check_facts mới; 04 ví dụ thực tế.

## 25/9/2026 — kho-vlncn-sct-vn 1.12.0: ref 03 theo khung 01/7/2026; mẫu 10 hướng dẫn trình tự 3 đối tượng kho

- ref 03: thẩm định BCNCKT tại Sở, thiết kế triển khai do chủ đầu tư thẩm định (Đ41 NĐ 217), năng lực NĐ 212/2026, báo cáo hoàn thành k4 Đ27 NĐ 207; bỏ NĐ 175/2024 và Điều 23 NĐ 06/2021 khỏi hướng dẫn hiện hành.
- mẫu 10 mới: công văn hướng dẫn trình tự kho cố định xây mới, kho tạm (kể cả container), kho hiện hữu.

## 24/9/2026 (đợt 3) — sd-vlncn-sct-vn 2026.9.24.2: sửa nơi nộp hồ sơ GĐ6

- ref 04 GĐ6: nơi nộp hồ sơ GP sử dụng VLNCN là https://motcua-tthc.moit.gov.vn/ (bỏ Trung tâm PVHCC / Cổng DVC / bưu chính).

## 24/9/2026 (đợt 2) — NĐ 347/2026 lan sang 6 plugin + mẫu công văn triển khai; sửa mức phạt tổ chức

- **pccc-sct-vn 1.3.0:** mẫu 01 — công văn Sở hướng dẫn chủ đầu tư thực hiện NĐ 347/2026 + CV 6501/CAT-PCCC; sửa mức phạt k3 Đ18 NĐ 106 (tổ chức 60–100 triệu, đình chỉ 3–6 tháng); sửa nhận định "UBND tỉnh chưa phân cấp kiểm tra định kỳ" — Điều 17 khoản 1 QĐ 11/2026/QĐ-UBND đã giao.
- **xp-sct-vn 1.6.0:** k3, k4 Điều 18 NĐ 106 theo NĐ 347; Sở còn 3 việc về PCCC; checklist 01, 05, 06.
- **sd-vlncn-sct-vn 2026.9.24.1:** hồ sơ PCCC kho cố định trong hồ sơ GP sử dụng = biên bản nghiệm thu của chủ đầu tư.
- **kho-vlncn-sct-vn 1.11.1, dacn-sct-vn 1.6.1, kccn-sct-vn 1.43.1:** mức phạt tổ chức; bỏ "Công an tỉnh nghiệm thu PCCC".
- **check_facts.py:** rule `pccc-nghiem-thu-nd347` quét thêm xp, sd-vlncn, dacn, kccn, hc, tkm, attp.

## 24/9/2026 — pccc-sct-vn 1.2.0 + kho-vlncn-sct-vn 1.11.0 + xd-sct-vn 1.6.0: NĐ 347/2026/NĐ-CP và CV 6501/CAT-PCCC (chủ đầu tư tự nghiệm thu PCCC)

- Nguồn: NĐ 347/2026/NĐ-CP ngày 08/9/2026 (hiệu lực 15/9/2026) sửa NĐ 105/2025, NĐ 106/2025; CV 6501/CAT-PCCC ngày 23/9/2026 của Công an tỉnh Lào Cai phối hợp triển khai NQ 66.18/2026/NQ-CP.
- **pccc-sct-vn 1.2.0:** ref 16 mới; bãi bỏ k5 Đ6, Đ10 NĐ 105 → không còn kiểm tra nghiệm thu PCCC của Sở lẫn Công an, CĐT tự nghiệm thu; thẩm định PCCC chỉ trong BCNCKT; trình tự kiểm tra định kỳ mới (trước 15/12, 03 ngày làm việc, PC03, Công an chủ trì khi phối hợp); Phụ lục III mới; ref 04 viết lại, ref 05 và 9 ref khác sửa.
- **kho-vlncn-sct-vn 1.11.0:** đầu mục PCCC của kho = biên bản nghiệm thu PCCC của CĐT; mẫu 01, 02, 08 và checklist bỏ yêu cầu văn bản chấp thuận của Công an.
- **xd-sct-vn 1.6.0:** PCCC trong KTCTNT; Điều 74 NĐ 217/2026 bị Điều 39 NĐ 347 bãi bỏ; anti-error 15.
- **check_facts.py:** rule `pccc-nghiem-thu-nd347` (chỉ quét 3 plugin trên).

## 22/9/2026 — kccn-sct-vn 1.43.0 + vbhc-vn 2.27.0: rà soát Báo cáo NQ 34-NQ/TU tháng 9/2026

- **kccn-sct-vn 1.43.0:** ref 40 (mới) — 06 báo cáo đầu vào kỳ tháng 9/2026; số chốt bảng GPMB (03 KCN 626,24 ha; tổng GPMB 597,74 ha; mặt bằng sạch 361,47 ha = 72,29%; Trấn Yên, Cam Đường theo báo cáo chủ đầu tư); 8 điểm vênh giữa báo cáo các Ban và cách viết đã chốt (Y Can/Đông An trước 30/9; Âu Lâu, Minh Quân đã duyệt QHPK; KCN Thống Nhất đã có QHPK 1/2000; Châu Quế TTr 196/TTr-UBND).
- **vbhc-vn 2.27.0:** R17 (WARN) đánh số kép "(1) Một là"/nhiều ý dồn một đoạn; R18 (WARN) đề mục La Mã lẫn tab với thụt dòng đầu; `is_bold` tính đậm kế thừa kiểu đoạn (R11 hết bắt nhầm "KT. GIÁM ĐỐC" kiểu Heading 1); 2 file lỗi nhân tạo mới trong tests/fail.
- **check_facts.py:** rule `kcn-3-khu-626-24-ha`.

## 22/9/2026 — sd-vlncn-sct-vn 2026.9.22.2: kinh nghiệm kiểm tra chuyên đề VLNCN của Cục ATMT (CV 1994/ATMT-ATKV ngày 17/9/2026)

- Nguồn: CV 1994/ATMT-ATKV ngày 17/9/2026 của Cục Kỹ thuật an toàn và Môi trường công nghiệp (Bộ Công Thương), Cục trưởng Phạm Tuấn Anh ký, gửi Công ty Công nghiệp hóa chất mỏ Tây Bắc — nơi nhận có SCT tỉnh Lào Cai.
- ref 05 thêm mục G: chuỗi mốc kiểm tra chuyên đề cấp Bộ đặt cạnh chuỗi 6 bước của Sở (QĐ 338/QĐ-BCT 25/02/2026 → QĐ 154/QĐ-ATMT 07/8/2026 → kiểm tra 10–11/9 → báo cáo 15/9 → CV 17/9); mẫu văn bản kết luận khi đơn vị không có vi phạm; 04 yêu cầu sau kiểm tra, nhấn yêu cầu doanh nghiệp tự kiểm tra theo tầng có thời hạn khắc phục và phúc tra.
- ⚠️ Bẫy viện dẫn: CV 1994 dẫn "Điều 45 Luật Quản lý, sử dụng vũ khí, vật liệu nổ và công cụ hỗ trợ" nhưng Điều 45 hiện hành là thủ tục cấp GP kinh doanh tiền chất thuốc nổ; điều đúng nội dung là Điều 42 (trách nhiệm của tổ chức, doanh nghiệp trong quản lý, sử dụng VLNCN; lưu trữ sổ sách, chứng từ 10 năm).
- Bổ sung một dòng hỏi về hồ sơ tự kiểm tra nội bộ vào checklist kiểm tra hiện trường.

