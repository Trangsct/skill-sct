# CHANGELOG — hc-sct-vn

## 1.17.0 — 04/12/2026 — Sở không kết luận sự phù hợp Chiến lược; khuôn ý kiến điều chỉnh nâng công suất dự án hóa chất

- **Sổ lỗi L002** (Bạn chỉ ra 04/12/2026 theo ý kiến chuyên viên Loan): công văn tham gia ý kiến chủ trương đầu tư dự án hóa chất không kết luận sự phù hợp với Chiến lược ngành; căn cứ khoản 4 Điều 9, khoản 3 Điều 14 Nghị định 25/2026/NĐ-CP — cơ quan chấp thuận chủ trương đầu tư xem xét, cần thiết thì lấy ý kiến Bộ Công Thương. Bỏ cách dẫn khoản 3 Điều 2 Quyết định 726/QĐ-TTg.
- **ref 19 mục 6.1, mục 5; SKILL.md mục 13 và dòng ref 19:** viết lại theo L002.
- **ref 16 mục 5e (mới):** khuôn ý kiến khi dự án hóa chất xin điều chỉnh nâng công suất — thị trường, tính khả thi (đối chiếu thông báo tạm dừng sản xuất, mâu thuẫn trong hồ sơ); điều chỉnh Kế hoạch phòng ngừa (điểm a khoản 3 Điều 36 NĐ 25), thẩm quyền theo đối tượng khoản 2 Điều 33 (Bảng A vượt ngưỡng → Bộ Công Thương); GCN cấp trước 2026 có ghi quy mô → cấp GCN theo Điều 9 NĐ 26 trước khi vận hành công suất mới; đề nghị ghi điều kiện vào Quyết định chấp thuận.
- **scripts/check_facts.py** (gốc kho): rule `so-khong-ket-luan-phu-hop-chien-luoc-hoa-chat` (WARN).
- `plugin.json` 1.16.1 → 1.17.0.

## 1.12.0 — 22/11/2026 — Loại bỏ lập luận cũ không đúng pháp lý; đánh giá lại Văn bản 1709/SCT-CN

- **ref 16 mục 1 (viết lại):** bỏ "8 lỗi điển hình, bài học vàng"; thay bằng bảng đánh giá lại từng lý do của Văn bản 1709/SCT-CN ngày 01/4/2026 (2 lý do hết căn cứ từ 29/4/2026, 3 lý do không vững, 1 trùng, 1 dẫn sai điểm; 2 lý do còn dùng: phân khu, thiết bị rửa mắt). **Mục 1a (mới):** 10 nguyên tắc thẩm định.
- **SKILL.md, ref 01, 02, 03, 04, 06, 07, 14, 15:** sửa các câu "viện dẫn văn bản cũ → hồ sơ không đạt", "hợp đồng lao động, quyết định bổ nhiệm phải logic thời gian → không đạt", "Kế hoạch phải có kịch bản lưu chứa đồng thời" (khi thẩm định cấp phép), "mẫu chuẩn công văn từ chối"; thêm trình tự hai bước, thẩm quyền trả lời không cấp, phạm vi Kế hoạch, Biện pháp cho hạng mục thay đổi (khoản 5 Điều 36 NĐ 25), ghi chú (***) Mẫu 07.
- **`vi-du-thuc-te/gcn-tu-choi/`:** xóa công văn phúc đáp tháng 3/2026 và bài tham khảo cấp GCN sản xuất (Mẫu 10a cũ); gỡ dự thảo Văn bản 1709 (văn bản nội bộ, toàn văn tra ở sổ văn bản đi); thêm tệp ghi chú.
- `plugin.json` 1.11.0 → 1.12.0.

## v1.10.1 — 13/11/2026 — Hình thức xử lý giấy phép, giấy chứng nhận đã ban hành mà sai theo đề nghị của doanh nghiệp

- Bổ sung vào phần xử lý khi giấy phép, giấy chứng nhận đã ban hành mà sai: **hình thức xử lý theo đề nghị bằng văn bản của doanh nghiệp** (Bạn chốt 13/11/2026), Sở không tự chọn thay; chưa có đề nghị thì thông báo chỗ sai và hướng xử lý để doanh nghiệp đề nghị.

## v1.10.0 — 13/11/2026 — GATE cấp Giấy phép, Giấy chứng nhận: đúng thông tin, đúng mẫu

- Thêm khối GATE vào SKILL.md (dữ kiện nhận dạng tổ chức đọc từ bản gốc đăng ký kinh doanh; dựng đúng mẫu quy định;
  xử lý khi đã ban hành mà sai theo khoản 3 Điều 18 NĐ 30/2020/NĐ-CP) và script `kiem_tra_dkdn.py`.
  Chi tiết: `CHANGELOG-v2026.11.13.md`.

## 1.8.1 — 05/11/2026 — Rà hồ sơ doanh nghiệp hoàn thiện (kho thuê ở tỉnh khác)

- **ref 16 mục 5c điểm 10:** 8 lỗi mới khi doanh nghiệp nộp lại hồ sơ: phụ lục hợp đồng chưa ký, ghi lùi ngày; ghi thêm hóa chất cần kiểm soát đặc biệt; điều khoản linh hoạt vị trí còn hiệu lực; cam kết "gia hạn" GCN dịch vụ tồn trữ; câu "mua thẳng bán thẳng" mâu thuẫn với thuê kho; bản vẽ không ký; danh mục gửi kèm cũ; HĐLĐ, phân công xuất trình tại kiểm tra thực tế. **ref 03 mục 6a:** yêu cầu đối với phụ lục nộp bổ sung.

## 1.8.0 — 26/10/2026 — Khuôn Công văn yêu cầu hoàn thiện hồ sơ theo phong cách phản biện (ref 14 mục 4)

- **ref 14 mục 4:** khuôn Công văn yêu cầu hoàn thiện hồ sơ cấp GCN theo phong cách phản biện Bạn chốt 26/10/2026 (mở đầu đặt khung; mỗi điểm 4 nhịp hồ sơ ghi gì → quy định → vì sao chưa đủ cơ sở → đề nghị; đề nghị gộp theo tài liệu phải nộp; chỉ yêu cầu đúng thành phần hồ sơ, tài liệu ngoài thành phần ghi "xuất trình tại buổi kiểm tra thực tế"; không đặt điều kiện ngoài quy định; kết nêu bổ sung một lần và hai bước kế tiếp; 3 trang). Bảng tra thêm dòng mẫu.
- **ref 16 mục 5c điểm 9:** 8 lỗi của dự thảo chuyên viên và hai lần Bạn chê để rút khuôn.
- **Mẫu mới (ẩn danh):** `vi-du-thuc-te/gcn-kd-kho-thue-tinh-khac/CV-de-nghi-hoan-thien-ho-so-GCN-KD-kho-thue-tinh-khac.docx`.
- `plugin.json` 1.7.0 → 1.8.0.

## 1.7.0 — 23/10/2026 — Vụ GCN kinh doanh lưu huỳnh, kho thuê ở thành phố Bắc Ninh (ref 16 mục 5c, 3 mẫu mới)

- **ref 16 mục 5c (mới):** vụ thẩm định GCN đủ điều kiện kinh doanh lưu huỳnh với kho thuê dịch vụ tồn trữ tại thành phố Bắc Ninh — 8 điểm Bạn chốt: trình tự lấy ý kiến UBND cấp tỉnh nơi đặt kho (đoạn 2 điểm d khoản 5 Điều 9 NĐ 26: 03 + 09 + 03 ngày, Sở không kiểm tra kho ở tỉnh khác); kiểm tra thực tế tại trụ sở chính, cơ sở kinh doanh kèm 4 cam kết của doanh nghiệp; 5 lỗi điển hình của hợp đồng dịch vụ tồn trữ theo nguyên tắc "GCN không cho phép linh hoạt" và cách xử lý (mục "Nội dung Đoàn làm rõ", yêu cầu phụ lục có xác nhận chủ kho); bằng "Công nghệ hóa học" tương đương "Kỹ thuật hóa học" Phụ lục III NĐ 25; hợp đồng lao động, văn bản phân công đối chiếu tại biên bản; soi QĐ huấn luyện của tổ chức tư vấn (Điều 19, k2 Đ31, k3-4 Đ32 NĐ 25); lỗi "gửi kèm" theo mẫu cũ ở văn bản đề nghị; cấu trúc biên bản theo Mẫu 7 HHNH, bôi tím nội dung cần làm rõ; Bắc Ninh là thành phố trực thuộc Trung ương từ 20/9/2026.
- **ref 03:** thêm trình tự kho thuê ở tỉnh khác; checklist thêm 6a (hợp đồng dịch vụ tồn trữ), 6b (HĐLĐ, phân công đối chiếu tại biên bản).
- **ref 14:** 2 dòng mẫu mới. **`vi-du-thuc-te/gcn-kd-kho-thue-tinh-khac/`** (3 mẫu ẩn danh): Biên bản thẩm định hồ sơ và kiểm tra thực tế; Tờ trình Sở đề nghị UBND tỉnh lấy ý kiến; dự thảo Công văn UBND tỉnh gửi UBND nơi đặt kho.
- `plugin.json` 1.6.2 → 1.7.0 (description nhắc mục 5c).

## 1.6.1 — 18/10/2026 — Căn cứ chức năng Sở: QĐ 3628/QĐ-UBND ngày 02/10/2026 thay QĐ 05/2025/QĐ-UBND (chuyển từ PR 112/115)

- Thay dẫn QĐ 05/2025/QĐ-UBND → **QĐ 3628/QĐ-UBND ngày 02/10/2026** (Quy định CNNV, quyền hạn, cơ cấu tổ chức Sở Công Thương — 06 phòng, có Phòng Quản lý khoáng sản; không có khu công nghiệp) trong mẫu văn bản, reference: `references/10-kiem-tra-chuyen-nganh.md`; `references/14-bo-mau-van-ban.md`. Dòng nói về văn bản đã ký trước 02/10/2026 giữ nguyên dẫn cũ, ghi "lịch sử". Nguồn: `sct-laocai-org-vn` ref 04; bản gốc + `.txt`: `sct-laocai-org-vn/skills/sct-laocai-org-vn/van-ban-goc/2026.10.02-QD-3628-QD-UBND.pdf`. Máy kiểm: rule `qd-05-2025-da-thay-bang-qd-3628` trong `scripts/check_facts.py`.
- `plugin.json` 1.6.0 → 1.6.1.

## 1.6.0 — 17/10/2026 — Sửa tim_van_ban.py không tìm được số hiệu có chữ Đ

- `scripts/tim_van_ban.py` (bản chép từ gốc kho, đồng bộ bằng `build_so_cai_van_ban_goc.py`): sửa lỗi biểu thức tìm — chữ "đ" bị thay hai lần thành `[đ[dđ]]` nên MỌI số hiệu có chữ Đ (NĐ-CP, QĐ-UBND, QĐ-TTg) không bao giờ khớp và script kết luận sai "chưa có trong kho" (phát hiện 17/10/2026 khi kiểm thử GATE 0). Sau khi sửa: "181/2024/NĐ-CP" khớp 3 mục danh mục.
- `plugin.json` → 1.6.0. Chi tiết: `CHANGELOG-v2026.10.17.md`.

## [1.5.0] - 12/10/2026 — Lớp cắt giảm, phân cấp NQ 19/2026/NQ-CP + TT 26/2026/TT-BCT (ref 18); Chiến lược QĐ 726/QĐ-TTg (ref 19); 13 biểu mẫu mới

- **ref 18 (mới):** thẩm quyền mới từ 29/5/2026 (GP XNK kiểm soát đặc biệt nhóm 1, GP nhập khẩu hóa chất cấm, GCN dịch vụ tồn trữ mọi cơ sở → UBND cấp tỉnh); điều kiện kinh doanh viết lại; hồ sơ GCN/GP **bỏ Thông báo nghiệm thu và Phiếu ATHC**; thời hạn 14/10/05/03 ngày; Hội đồng KH tách luồng; miễn trừ ≤ 1 %; bảng 13 mẫu TT 26; checklist mới. Sửa ref 01–06, 09, 13–16 theo.
- **ref 19 (mới):** Chiến lược phát triển ngành CN hóa chất đến 2030, tầm nhìn 2040 (QĐ 726/QĐ-TTg 16/6/2022 + CV 3698/BCT-HC 30/6/2022).
- `van-ban-goc/`: TT 26/2026 bản ký số (thân văn bản) + .txt; `07-chien-luoc/` QĐ 726 + .txt. NQ 19/2026 dùng bản ở `hnh-sct-vn` (không nhân bản).
- `mau-ho-so/TT-26-2026/`: 13 mẫu Phần III TT 26 tách từ bản Word; xóa mẫu cũ TT 01/TT 02.
- SKILL.md mục I–VI, description; `plugin.json` → 1.5.0.

Chi tiết: `CHANGELOG-v2026.10.12.md`.

## [1.3.3] - 09/10/2026 — Sổ cái văn bản gốc dùng chung, bản .txt toàn văn, tim_van_ban.py, quy tắc "không được nói không có"

- `SKILL.md`: thêm khối **Tra văn bản gốc** ngay dưới tiêu đề — đọc `van-ban-goc/00-DANH-MUC-CHUNG.md`, chạy `scripts/tim_van_ban.py` trước khi kết luận văn bản chưa có; văn bản đã có thì mở bản `.txt`; cấm trả lời "chưa có trong gói", "không mở được toàn văn", "tra mạng khi cần nguyên văn"; 7 bước (a)–(g) khi Bạn gửi văn bản quy phạm; không có quyền ghi thì hướng dẫn Hộp thư `_inbox/`.
- `van-ban-goc/00-DANH-MUC-CHUNG.md` (máy sinh bởi `scripts/build_so_cai_van_ban_goc.py` ở gốc kho, giống nhau ở mọi plugin): danh mục toàn bộ văn bản gốc của 24 plugin (số hiệu, ngày, tên, plugin chủ, đường dẫn, có .txt), danh sách trùng số hiệu nhiều plugin, tệp đặt tên chưa chuẩn.
- `scripts/tim_van_ban.py` (bản chép từ gốc kho): tìm theo số hiệu/cụm từ trong danh mục, toàn văn .txt/.md mọi plugin và reference; chạy được trong gói claude.ai.
- `van-ban-goc/`: mọi tệp gốc .pdf/.doc/.docx/.xlsx có bản trích chữ `.txt` cùng tên đặt cạnh (hiện 0 tệp .txt), sinh bằng `scripts/trich_chu_van_ban_goc.py` (NFC; bản quét OCR đánh dấu `[OCR]`, số/ngày phải đối chiếu bản gốc).
- `plugin.json` → 1.3.3.

Chi tiết: `CHANGELOG-v2026.10.09.md`.

## [1.3.0] - 08/9/2026 — Sở là thành viên Hội đồng thẩm định KH của Cục Hóa chất; Phiếu Mẫu 03c; vụ DAP số 2
- **ref 17 (mới)** `17-thanh-vien-hoi-dong-tham-dinh-kh-cuc-hoa-chat.md`: phân biệt vai trò Sở (cơ quan thẩm định với điểm b / thành viên Hội đồng của Cục với điểm a); cách điền Phiếu Mẫu 03c (không tự đánh X ô lựa chọn, ngày để trống, chức vụ chuyên môn); checklist 8 điểm thẩm định nội dung KH theo Phụ lục II TT 02/2026 (KH điều chỉnh phải khớp Bảng 1.2 → 2.1 → 2.2 → mục 4.3 + diễn tập; bộ ngưỡng AEGL 60 phút; axit không bay hơi phải tính lượng tràn); điều kiện an toàn trạm xuất NH3 lỏng và trạm xuất axit (110% dung tích xe bồn, 17 m, vật liệu, không phun nước vào H2SO4 đặc); quan hệ KH điều chỉnh với thủ tục đầu tư - xây dựng - PCCC - môi trường; bán H2SO4 ra ngoài → GP kinh doanh hóa chất kiểm soát đặc biệt nhóm 2 (tỉnh) + phiếu kiểm soát mua bán; dữ kiện vụ DAP số 2 đã xác minh.
- **vi-du-thuc-te/ke-hoach-su-co/**: `Mau-03c-goc.docx`; `2026.09.08. Phieu-nhan-xet-Mau-03c-KH-su-co-DAP-so-2.docx` (bản hoàn thiện cho CV Loan, 10 nhóm yêu cầu); `build_phieu_03c.py` + `line_runs.txt` (script dựng Phiếu 03c trên mẫu gốc: A4 lề 2-2-3-2, header 13pt 2 đường Line shape, thân 14pt lùi 1 cm, subscript công thức, m2/m3 số mũ, nén chữ tránh chữ lẻ); `VB-de-nghi-1648-DAP2-KTh-tham-dinh-KH.pdf`.
- SKILL.md (mục I, IV, V), ref 06 (mục 3, 12), ref 15 (mục lục), ref 16 (mục 5a) trỏ sang ref 17; description plugin/SKILL thêm từ khóa Mẫu 03c, trạm xuất NH3, DAP số 2.

## [1.2.3] - 02/9/2026 — nơi nộp TTHC duy nhất motcua-tthc.moit.gov.vn
- Nơi nộp hồ sơ TTHC: DUY NHẤT Cổng dịch vụ công một cửa Bộ Công Thương https://motcua-tthc.moit.gov.vn/ (đăng nhập VNeID) — Bạn chốt lại 02/9/2026. Bỏ mọi cách ghi "kênh phụ"/"hoặc qua" Trung tâm Phục vụ hành chính công, bưu chính, trực tiếp, "Cổng DVCQG", "Hệ thống TTGQ TTHC tỉnh" trong hướng dẫn DN; trích luật thì ghi rõ là trích luật.

## [1.2.2] - 02/9/2026 — sửa theo scripts/check_facts.py (CI dữ kiện lỗi thời)
- Sửa các vi phạm do script quét: nơi nộp hồ sơ → motcua-tthc.moit.gov.vn; tiêu ngữ en dash trong mẫu; trỏ xp-hc-vlncn-sct-vn → xp-sct-vn; CN(M.Cường) trong mẫu → CN(Khôi), trong ví dụ lịch sử chú thích "lịch sử"; ký hiệu /GP-SCT bỏ chữ "dự kiến". Không đổi nghiệp vụ.

Nhật ký thay đổi của plugin (Quản lý nhà nước về hóa chất). Lịch sử trước 02/9/2026 xem CHANGELOG.md ở gốc repo (tìm theo tên plugin) và `git log -- hc-sct-vn/`.

## [1.2.1] - 02/9/2026 — khởi tạo CHANGELOG trong thư mục skill
- Rà soát tổng thể 02/9/2026: plugin đúng cấu trúc, description trong ngưỡng, không phát hiện dữ kiện lỗi thời cần sửa. Phiên bản giữ nguyên 1.2.1.
- Từ nay mỗi lần nâng cấp ghi mục mới lên đầu file này (theo CLAUDE.md của repo).
