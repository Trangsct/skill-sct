# CHANGELOG vbhc-vn

## 2.46.0 — 02/12/2026 — Khối Kính gửi nhiều nơi nhận theo bản Bạn sửa tay, áp dụng cả công văn UBND tỉnh

- Sổ lỗi L022; mẫu vàng `examples/ubnd/cong-van-ubnd-chap-thuan-dang-ky-xay-dung-vbqppl.docx`; script `scripts/dung_kinh_gui.py`; `build_vb.py` tỷ lệ cột 3681 : 9090 và luôn thay bảng Kính gửi cũ; R29 mở rộng sang /UBND. Chi tiết: `CHANGELOG-v2026.12.02.md`.

## 2.44.3 — 01/12/2026 — Xác định đúng nơi nhận bài tham gia ý kiến

- Sổ lỗi tự ghi L019: bài tham gia ý kiến phải ghi "Kính gửi" đơn vị soạn dự thảo (xem dòng Lưu, ký hiệu, người lưu tệp của dự thảo), không mặc định gửi người chuyển dự thảo (Bạn chốt 01/12/2026). `reference/the-thuc-van-phong.md` thêm dòng quy ước ở mục công văn nội bộ Phòng.
- `plugin.json` → 2.44.3.

## 2.44.2 — 29/11/2026 — Văn bản gốc NĐ 101/2026/NĐ-CP

- Lưu bản gốc Nghị định số 101/2026/NĐ-CP ngày 31/3/2026 quy định chi tiết, hướng dẫn thi hành Luật Chuyển giao công nghệ (PDF + bản trích chữ OCR): `van-ban-goc/2026.03.31-101.2026.ND.CP-Huong-dan-Luat-Chuyen-giao-cong-nghe.pdf`. Văn bản ngoài lĩnh vực công thương, được Sở Khoa học và Công nghệ dẫn (Phụ lục II công nghệ hạn chế chuyển giao) khi góp ý ngành nghề thu hút vào khu công nghiệp.
- `plugin.json` → 2.44.2.

## 2.41.0 — 17/11/2026 — Đánh số trang file từ 2 trang trở lên

- Script mới `scripts/them_so_trang.py`: đánh số trang cho file Word từ 2 trang trở lên theo Nghị định 30/2020/NĐ-CP (cỡ 13, canh giữa lề trên, ẩn trang 1); `--check` để chỉ kiểm.
- Sổ lỗi tự ghi L016: file từ 2 trang trở lên phải có số trang (Bạn chốt 17/11/2026). SKILL.md thêm dòng lệnh vào bảng công cụ.

## v2.39.1 — 10/11/2026 — do_trich_yeu.py xử lý mẫu nội bộ phòng; đo 9 template; quét R27 toàn kho

- Chi tiết: `CHANGELOG-v2026.11.10.md`.

## v2.39.0 — 10/11/2026 — R27 trích yếu công văn một đoạn liền, tự xuống dòng, tối đa 3-4 dòng; do_trich_yeu.py; sổ lỗi L015

- Chi tiết: `CHANGELOG-v2026.11.10.md`.

## v2.37.1 — 28/10/2026 — Sổ lỗi L012–L014 (công văn UBND tỉnh chép khẩu hiệu văn bản Đảng; mốc thời gian đã qua trong văn bản ban hành sau ngày soạn; câu việc không có chủ thể)

- `reference/so-loi-tu-ghi.md`: L012 công văn chỉ đạo của UBND tỉnh triển khai kết luận cấp ủy phải bỏ khẩu hiệu, mỗi mục = cơ quan + việc + sản phẩm + hạn (Bạn chốt 28/10/2026; mẫu kccn-sct-vn 11); L013 soát mốc thời gian theo ngày ban hành/đọc, bỏ mốc đã qua hoặc sát ngày; L014 mọi câu ở phần đề xuất, phân công phải có chủ thể (Giám đốc đánh "Ai?"). Đề xuất R30, R31 cho `qa_rules.py` — chưa viết hàm kiểm (chưa có file lỗi trong tests/fail).
- `plugin.json` 2.37.0 → 2.37.1.

## v2.37.0 — 23/10/2026 — R26 khối Nơi nhận - ký căn trên; sửa lỗi tự sửa áp căn giữa dọc lên bảng ký

- **R26 (WARN) mới:** bảng Nơi nhận - chữ ký không được đặt ô căn giữa/dưới theo chiều dọc; dòng "Nơi nhận:" phải ngang dòng chức vụ người ký (Bạn chỉ ra 23/10/2026 ở dự thảo Công văn UBND tỉnh và Tờ trình hồ sơ hóa chất). File lỗi `tests/fail/r26-khoi-ky-can-giua-doc.docx`.
- `kiem_tra_truoc_khi_giao.py --tu-sua`: thêm `sua_khoi_ky` (đặt vAlign top cho mọi ô bảng ký); sửa lỗi `sua_bang` so sánh bảng bằng `is` nên không nhận ra bảng ký và áp căn giữa dọc nhầm lên khối ký — nay so sánh `_tbl`.
- Sổ lỗi tự ghi L011; `tests/rule-inventory.md` thêm R26; SKILL.md Nhóm G và các chỗ "R01–R25" → "R01–R26".
- `plugin.json` 2.36.2 → 2.37.0.

## v2.36.1 — 22/10/2026 — data/vbpl.json: NĐ 392/2026/NĐ-CP, NĐ 96/2016, NĐ 149/2024

- `data/vbpl.json` sinh lại bằng `scripts/build_vbpl.py` từ `registry/trang-thai.csv`: thêm NĐ 392/2026/NĐ-CP (ban hành 20/10/2026, hiệu lực 15/11/2026 — R05 sẽ báo nếu văn bản ký trước 15/11/2026 viện dẫn như đang có hiệu lực), NĐ 96/2016 và NĐ 149/2024 (bị sửa bởi NĐ 392/2026); NĐ 347/2026 ghi bị sửa bởi Điều 50 NĐ 392/2026. Bản gốc ở `sd-vlncn-sct-vn/van-ban-goc/`, tóm tắt `sd-vlncn-sct-vn` ref 13.
- `plugin.json` 2.36.0 → 2.36.1.

## v2.36.0 — 19/10/2026 — Nhóm Q (báo cáo của UBND tỉnh gửi Thường trực Tỉnh ủy) và Nhóm R (tài liệu dài, báo cáo tổng hợp, tài liệu nội bộ đón đoàn); sổ lỗi L004–L010

- Gộp nhánh `claude/ctr130-thuong-truc-tinh-uy-18-10` (phiên claude.ai, đánh số 2.35.0/2.36.0 trên nền cũ).
- Chi tiết: `CHANGELOG-v2026.10.19.md`.

## v2.35.0 — 18/10/2026 — Bản gốc NĐ 30/2020 (Word) và NĐ 74/2026 vào van-ban-goc/

- Chi tiết: `CHANGELOG-v2026.10.18-3.md`.

## v2.34.0 — 18/10/2026 — Chuyển PR 116: Nhóm P (kế hoạch UBND tỉnh triển khai bài toán lớn), R24 "UBND" ở Nơi nhận/phụ lục, R25 Nơi nhận theo vị thế

- Chi tiết: `CHANGELOG-v2026.10.18-2.md`. R24 thu hẹp phạm vi so với nhánh (thân viết đầy đủ theo checklist 17/10/2026; phần căn cứ chờ Bạn chốt).

## v2.33.0 — 18/10/2026 — CI render thật (QA_DIR), WIDOW/SIGSPLIT trong ô ký hạ WARN theo mẫu thật, 12 ngày hiệu lực từ bản gốc

- Chi tiết: `CHANGELOG-v2026.10.18.md`.

## v2.32.0 — 17/10/2026 — Sửa SIGSPLIT báo nhầm phụ lục và bỏ sót khối ký gãy; cite_check tra sổ cái; build_vb thẻ chữ tím, Kính gửi không chấm

- Chi tiết: `CHANGELOG-v2026.10.17-2.md`.

## v2.31.0 — 17/10/2026 — GATE 0 kế hoạch soạn thảo (R23), GATE 0b dàn ý, GATE cuối rà soát độc lập, sổ lỗi tự ghi

- Chi tiết: `CHANGELOG-v2026.10.17.md`.

## v2.28.2 — 09/10/2026 — Sổ cái văn bản gốc dùng chung, bản .txt toàn văn, tim_van_ban.py, quy tắc "không được nói không có"

- `SKILL.md`: thêm khối **Tra văn bản gốc** ngay dưới tiêu đề — đọc `van-ban-goc/00-DANH-MUC-CHUNG.md`, chạy `scripts/tim_van_ban.py` trước khi kết luận văn bản chưa có; văn bản đã có thì mở bản `.txt`; cấm trả lời "chưa có trong gói", "không mở được toàn văn", "tra mạng khi cần nguyên văn"; 7 bước (a)–(g) khi Bạn gửi văn bản quy phạm; không có quyền ghi thì hướng dẫn Hộp thư `_inbox/`.
- `van-ban-goc/00-DANH-MUC-CHUNG.md` (máy sinh bởi `scripts/build_so_cai_van_ban_goc.py` ở gốc kho, giống nhau ở mọi plugin): danh mục toàn bộ văn bản gốc của 24 plugin (số hiệu, ngày, tên, plugin chủ, đường dẫn, có .txt), danh sách trùng số hiệu nhiều plugin, tệp đặt tên chưa chuẩn.
- `scripts/tim_van_ban.py` (bản chép từ gốc kho): tìm theo số hiệu/cụm từ trong danh mục, toàn văn .txt/.md mọi plugin và reference; chạy được trong gói claude.ai.
- `van-ban-goc/`: mọi tệp gốc .pdf/.doc/.docx/.xlsx có bản trích chữ `.txt` cùng tên đặt cạnh (hiện 0 tệp .txt), sinh bằng `scripts/trich_chu_van_ban_goc.py` (NFC; bản quét OCR đánh dấu `[OCR]`, số/ngày phải đối chiếu bản gốc).
- `plugin.json` → 2.28.2.

Chi tiết: `CHANGELOG-v2026.10.09.md`.

## v2.27.0 — 22/9/2026

- Quy tắc máy kiểm mới R17 (đánh số kép "(1) Một là", nhiều ý dồn một đoạn) và R18 (đề mục La Mã lệch tab); sửa `is_bold` để R11 tính đậm kế thừa từ kiểu đoạn. Chi tiết: `CHANGELOG-v2026.09.22.md`.

## v2.26.0 — 20/9/2026

- Thêm **Nhóm O** (reference/phong-tranh-sai-lam.md): viết tên loại hình doanh nghiệp — luôn "Công ty TNHH", "Công ty TNHH MTV"; không viết "Công ty trách nhiệm hữu hạn", kể cả khi hồ sơ nguồn viết đủ chữ; nhất quán trong cả bộ hồ sơ.
- Bổ sung dòng [O] vào checklist bắt buộc trước khi trình tham mưu.
- Nguồn: chỉ đạo PTP Trần Trọng Trang ngày 20/9/2026 khi rà bộ giấy phép sử dụng VLNCN cấp lại (Bắc Hà, Duy Cương). Quy tắc chuyên ngành tương ứng: sd-vlncn-sct-vn anti-error 33.

## [2.25.1] - 17/9/2026 — normalize_body.py: ba vùng bảo vệ (đoạn trống kề bảng, đoạn chứa shape/ngắt trang, khối Kính gửi)

- **Nguồn:** chạy lại script Nhóm N trên hai văn bản đã giao (công văn hướng dẫn 08 CCN có phụ lục mẫu Thông báo; Thông báo CCN Đông An) thì script đòi xóa nhầm: 2 đoạn trống kẹp khối Nơi nhận - chữ ký và bảng phụ lục; đoạn rỗng chứa **đường kẻ dưới trích yếu** (v:line) của mẫu Thông báo; và đòi ép lùi đầu dòng khối **Kính gửi** (left=1134, firstLine=0) về mức chung.
- **scripts/normalize_body.py**: (1) giữ mọi đoạn trống có anh chị em liền kề là `w:tbl`; (2) "đoạn rỗng" định nghĩa lại = không chữ VÀ không chứa `w:pict`, `w:drawing`, `w:br`, `w:object`, `mc:AlternateContent`; (3) hàm `khoi_kinh_gui()` bỏ qua đoạn "Kính gửi", các dòng tiếp theo còn lề trái riêng và dòng trống ngay dưới khối. Kiểm lại: hai văn bản đã chuẩn → 0/0/0/0; file gốc của UBND xã vẫn bắt 3 numPr, 36 ind lệch, 24 tab, 6 đoạn trống thừa.
- **reference/phong-tranh-sai-lam.md — Nhóm N**: thêm đoạn "Ba vùng script KHÔNG được đụng vào".
- `plugin.json` → 2.25.1.

## [2.24.0] - 17/9/2026 — Quy tắc soạn thảo kiểm bằng máy, hồi quy trên CI, kho VBPL, trình biên dịch, SKILL.md gọn 71%

Chi tiết đầy đủ: `CHANGELOG-v2026.09.16.md`. Tóm tắt: `scripts/qa_rules.py` 15 quy tắc R01–R15 nối vào `qa_all.py` mục 1b (thêm `--final`); `tests/` hồi quy hai lớp, job CI `qa-evals`; `data/vbpl.json` sinh từ `registry/trang-thai.csv` + `scripts/cite_check.py`; `scripts/build_vb.py` dựng 8 loại từ nội dung dạng thẻ; SKILL.md 62 KB → 17,8 KB theo mô hình lõi + định tuyến, ba khối lớn chuyển sang `reference/quy-tac-bat-bien.md` (đủ 28 quy tắc, gồm Quy tắc 28 của bản 2.23.0), `the-thuc-van-phong.md`, `quy-trinh-hai-che-do.md`. Gộp đủ Nhóm M, N và hai script `normalize_body.py`, `fit_pages.py` của 2.22.1–2.23.1.

## [2.23.1] - 17/9/2026 — Nhóm N: định dạng ẩn trong file .docx do cơ quan khác gửi đến + scripts/normalize_body.py

- **Nguồn:** vụ thật 17/9/2026 — rà soát, sửa Thông báo tiếp nhận hồ sơ đề nghị làm chủ đầu tư CCN Đông An do UBND xã Đông Cuông gửi. Sửa xong nội dung, bản render vẫn lỗi trình bày vì định dạng ẩn của file gốc; người dùng phải chỉ lại hai lượt ("- -" hai dấu gạch, thụt lề lệch, khoảng trắng trên mục 5).
- **reference/phong-tranh-sai-lam.md — Nhóm N (mới)**: N1 `w:numPr` danh sách tự động làm Word sinh thêm dấu gạch, hiển thị "- -" (trích xuất text KHÔNG thấy); N2 `w:ind` lẫn lộn giữa các nhóm đoạn (left=720 / left=0 / không có) gây thụt lề bậc thang; N3 `w:tab` đầu đoạn chồng lên firstLine; N4 đoạn trống thừa giữa thân đẩy đề mục xuống, tạo mảng trắng. Kèm quy trình bắt buộc 4 bước khi nhận file cơ quan khác gửi và 3 câu tự nhủ bắt lỗi sớm. Tiêu đề file → "14 nhóm sai lầm A–N".
- **scripts/normalize_body.py (mới)**: gỡ `w:numPr`; xóa `w:ind` rồi đặt lại left=0, right=0, firstLine đồng nhất; gỡ `w:tab` đầu run; xóa đoạn trống thừa (giữ 1 đoạn dưới trích yếu + 2 đoạn trước khối ký). Có `--check` (chỉ đếm) và `--indent` (567 hoặc 720). Không dùng `run.text=` nên không làm mất shape `v:line` ở header (bài học vụ Thành Hương 29/7/2026). Chạy thử trên chính file của UBND xã: bắt 3 numPr, 36 ind lệch, 24 tab, 8 đoạn trống thừa; sau chuẩn hóa về 0.
- **SKILL.md**: thêm `scripts/normalize_body.py` vào danh mục tham chiếu; tóm tắt Nhóm N vào đoạn "Luôn áp dụng…"; đổi A–M → A–N.
- `plugin.json` → 2.23.1.

## [2.23.0] - 17/9/2026 — Quy tắc 28: căn trang hợp đồng bằng giãn dòng Exactly 17–21pt + scripts/fit_pages.py

- **Nguồn:** bộ 04 hợp đồng tư vấn ngày 17/9/2026 (QHCT 1/500 và BCNCKT, TKBVTC CCN Mông Sơn; BCNCKT KCN Minh Quân mở rộng) — bản đầu để khối chữ ký trơ trọi một trang, trang cuối gần như trắng.
- **SKILL.md — Quy tắc 28 MỚI:** phạm vi chỉ hợp đồng, phụ lục hợp đồng và văn bản dài (VBHC theo NĐ 30/2020 và báo cáo định kỳ của Phòng vẫn giãn dòng đơn); mức hợp lệ 340–420 dxa `lineRule="exact"` (17–21pt), dưới 17pt cắt dấu tiếng Việt; cách dò mức theo số trang và độ đầy của trang cuối; gán keepNext/keepLines cho đề mục "Điều N." và keepNext cho các đoạn cuối trước bảng ký; bắt buộc sửa lại câu "Hợp đồng gồm … trang" sau khi đổi giãn dòng; QA bằng ảnh render trang đầu, trang cuối.
- **scripts/fit_pages.py (MỚI):** `sweep` dò các mức 17 / 17,5 / 18 / 19 / 20 / 21pt và in số trang; `apply <pt> -o <file>` xuất bản đã chọn; tự gán keepNext/keepLines; chặn mức ngoài khoảng 17–21pt; nhắc sửa số trang sau khi xuất.
- Mức đã dùng cho bộ 4 hợp đồng: QHCT Mông Sơn 19pt, BCNCKT Mông Sơn 18pt, TKBVTC Mông Sơn 17,5pt, BCNCKT Minh Quân mở rộng 17,5pt.
- `plugin.json` → 2.23.0.


## [2.22.1] - 17/9/2026 — Nhóm M: trạng thái hồ sơ vụ việc (vụ công văn cử cán bộ CCN Châu Quế)

- **Nguồn:** vụ thật 17/9/2026 — sửa công văn cử cán bộ tham gia Hội đồng đánh giá lựa chọn chủ đầu tư cho CCN Châu Quế theo mẫu của CCN Phú Thịnh 6, Xuân Ái (CV 5348/SCT-CN ngày 28/8/2026), trong khi CCN Châu Quế đã có Quyết định thành lập Hội đồng. Người dùng phải nhận lỗi với Lãnh đạo Sở.
- **`reference/phong-tranh-sai-lam.md`:** thêm **Nhóm M** (M1-M6): xác định bước hiện tại của vụ việc trước khi viết; đã có Quyết định thì không soạn văn bản của bước trước đó mà soạn văn bản kiện toàn, sửa đổi, thay thế; mẫu mượn được, trạng thái không mượn được; người dùng gửi file là giao việc chứ không xác nhận trạng thái; tra trước - hỏi sau - không suy đoán; ghi giả định vào phần trao đổi chứ không vào văn bản. Thêm dòng checklist [M], 3 dấu hiệu tự bắt lỗi, cách QA nhanh (`--forbid "để có cơ sở tham mưu"`). Tiêu đề mục đổi thành 13 nhóm A-M.
- **`SKILL.md`:** cập nhật hai chỗ nêu bộ nhóm sai lầm (A-L → A-M) kèm tóm tắt Nhóm M và chỉ dẫn chạy `kccn-sct-vn/scripts/trang_thai_cum.py` với hồ sơ CCN/KCN.
- `plugin.json` → 2.22.1.

## [2.22.0] - 16/9/2026 — Quy tắc 26, 27: văn bản thể thức Đảng, bộ văn bản cá nhân đảng viên sau giám sát; Kính gửi cân giữa; bản xuất bản không chỗ trống

- **reference/van-ban-dang-ca-nhan.md (MỚI)**: thể thức Đảng (tiêu đề ĐẢNG CỘNG SẢN VIỆT NAM + gạch dưới cân, không Quốc hiệu, không số, khối ký NGƯỜI BÁO CÁO); khối Kính gửi thẳng cột bằng tab + hanging indent và cân giữa trang; trích yếu viết hoa chữ đầu, chia dòng cân; mọi đoạn thân lùi 1,27 cm đồng đều; cấm chỗ trống "……" trong bản xuất bản; kết cấu đã duyệt của 4 văn bản (ý kiến phát biểu, báo cáo giải trình tiếp thu, kế hoạch khắc phục bảng 5 cột, báo cáo kết quả khắc phục). Nguồn: Bạn duyệt 4 lượt bộ văn bản sau giám sát của BTV Đảng ủy UBND tỉnh ngày 16/9/2026.
- **scripts/build_vb_dang.js (MỚI)**: dựng 3 văn bản bằng docx-js với hàm `header`, `kg`, `sign`, `P/C/H1`; nội dung ví dụ đã thay tên thật bằng biến NGUOI/CHI_BO/CHUC_VU/PHONG (repo công khai, không chép văn bản nội bộ).
- SKILL.md: Quy tắc 26 (thể thức Đảng, bộ 4 văn bản), Quy tắc 27 (Kính gửi nhiều nơi cân giữa; lùi đầu dòng đồng đều; bản xuất bản không chỗ trống, không chữ tím); bảng tham chiếu thêm dòng reference mới. `plugin.json` → 2.22.0, description đồng bộ.

## [2.21.0] - 15/9/2026 — Nhóm L: công văn cho ý kiến, xin gia hạn, hướng dẫn bổ sung hồ sơ

- **reference/phong-tranh-sai-lam.md — Nhóm L MỚI (L1–L3)**. Nguồn: Công văn số **9060/UBND-TH ngày 07/9/2026** của Chủ tịch UBND tỉnh Lào Cai (Nguyễn Tuấn Anh ký) về chấn chỉnh, nâng cao chất lượng, trách nhiệm trong công tác tham mưu — mục 4 và mục 5.
  - **L1** ý kiến phối hợp phải ghi rõ nhất trí hay không nhất trí kèm lý do; cấm dùng "căn cứ theo quy định của pháp luật để thực hiện" và biến thể làm toàn bộ nội dung trả lời; nội dung ngoài thẩm quyền phải chỉ rõ thuộc cơ quan nào.
  - **L2** xin gia hạn không quá 01 lần, tối đa 10 ngày, gửi trước thời hạn, có mốc ngày hoàn thành cụ thể; không có lần gia hạn thứ hai.
  - **L3** công văn hướng dẫn hoàn thiện hồ sơ (xã, phường, doanh nghiệp) phải liệt kê đủ đầu mục còn thiếu trong một lần.
  - Lệnh QA `qa_all.py --forbid` cho 4 cụm chung chung; checklist thêm ô [L]; mục "Khi tự phát hiện sắp mắc lỗi" thêm 3 dòng L1–L3.
- SKILL.md: "11 nhóm A–K" → **"12 nhóm A–L"** tại 3 vị trí, thêm tóm tắt Nhóm L vào mục "Luôn áp dụng"; tiêu đề reference đổi theo; plugin.json 2.20.0 → 2.21.0, description đồng bộ.
- Các nội dung khác của Công văn 9060/UBND-TH (chủ động thẩm định từ 05/9/2026, quy tắc người đứng đầu trực tiếp ký, 07 chỉ số KPI tham mưu) chưa đưa vào plugin lần này theo yêu cầu.

## [2.20.0] - 13/9/2026 — Quy tắc 25 công thức hóa học chỉ số dưới

- **SKILL.md Quy tắc 25 (mới)**: chữ số trong công thức hóa học (P₂O₅, H₂SO₄, AlF₃...) phải là run subscript thật; cách làm Chế độ A/B và cách QA. Nguồn: Bạn phát hiện P2O5 viết thường trong Kế hoạch Bài toán lớn số 2 ngày 13/9/2026.
- `plugin.json` → 2.20.0.

## [2.19.0] - 13/9/2026 — Quy tắc 24 căn lề ô bảng phụ lục

- **SKILL.md Quy tắc 24 (mới)**: ô nhiều chữ trong bảng phụ lục/phụ biểu căn đều hai bên; ô ít chữ, cột TT, cột ngày tháng căn giữa; cấm căn trái. Ngưỡng 1 dòng ≈ 4,5 ký tự/cm bề rộng cột. Nguồn: Bạn phát hiện trên Phụ lục I Kế hoạch Bài toán lớn số 2 ngày 13/9/2026.
- Mẫu code đã áp dụng: `dacn-sct-vn/.../bai-toan-lon-2/build_kh_bt2.py` (`cell_par(justify=)`, `make_table`) và `edit_bc.py`.
- `plugin.json` → 2.19.0.

## [2.18.1] - 11/9/2026 — Nhóm A, D bổ sung từ vụ CV mở rộng KCN Minh Quân (Create Capital)

- **reference/phong-tranh-sai-lam.md Nhóm A**: cấm ghép 2 dữ kiện trong reference plugin thành kết luận mới về vụ việc (viết "52 ha thuộc phạm vi dự án QĐ 767" khi không có căn cứ); hiện trạng KCN do BQL quản lý chỉ viết dạng đề nghị rà soát; mỗi câu khẳng định trong bản trình ký phải có đúng 1 nguồn gốc. Ghi lại 3 lỗi thật 11/9/2026 (52 ha nằm trong 160 ha QĐ 525 — Bạn đính chính; suy diễn phạm vi dự án đầu tư công; ghi hiện trạng XLNT từ số liệu 31/7 vào văn bản tháng 9).
- **Nhóm D**: không viện dẫn văn bản CHƯA có hiệu lực tại ngày ký; bỏ nội dung không liên quan trực tiếp (vụ NQ 66.25/2026 hiệu lực 15/9/2026).
- SKILL.md mục A, D cập nhật tương ứng. `plugin.json` → 2.18.1.

## [2.18.0] - 10/9/2026 — Quy tắc 23 giọng văn công văn xin ý kiến

- SKILL.md Quy tắc 23: giọng đề nghị ("kính đề nghị quý cơ quan", "xin gửi về", "rất mong nhận được sự quan tâm, phối hợp"); cấm tuyệt đối câu "quá thời hạn không có ý kiến được hiểu là thống nhất"; hạn gửi kèm lý do mềm. Nguồn: Bạn sửa công văn xin ý kiến Bài toán lớn số 2 ngày 10/9/2026.
- `plugin.json` → 2.18.0.

## [2.17.1] - 09/9/2026 — chốt lại số dòng trống ô ký theo bản Bạn sửa tay

- Quy tắc 22 (b), (c) và Nhóm H13: ô ký công văn Sở giữ **5 paragraph trống của mẫu thật** (hiển thị 3–4 dòng), không dùng công thức "ngang dòng Lưu" để bớt dòng; tên lãnh đạo ngang hoặc thấp hơn dòng Lưu. Nguồn: file Bạn sửa tay gửi lại 09/9/2026 sau bản 3 dòng vẫn bị chê hẹp.
- `plugin.json` → 2.17.1.

## [2.17.0] - 09/9/2026 — Quy tắc 22 khối ký chuẩn + kiểm SIGSPACE

- **SKILL.md Quy tắc 22 (mới)** — khối ký chuẩn: đúng 1 dòng trống trước bảng ký/nơi nhận; ô ký ≥ 3 dòng trống 13pt; tên lãnh đạo ngang dòng "Lưu:" (công thức số dòng trống; dòng Nơi nhận ≤ 45 ký tự, viết tắt phòng); không co khối ký để ép trang — rút thân, gộp mục, chuyển phòng nội bộ xuống Nơi nhận; keep_with_next 2 đoạn cuối + dòng trống, cantSplit hàng ký vì Word ngắt trang khác LibreOffice. Quy tắc 14 bổ sung "không co dòng trống ô ký". Mục QA nhắc SIGSPACE.
- **reference/phong-tranh-sai-lam.md Nhóm H13 (mới)** — vụ 09/9/2026 (công văn xin ý kiến Bài toán lớn số 2 sửa 4 lượt): 4 triệu chứng, quy tắc a–e, số dòng trống theo từng mẫu (công văn PGĐ 3; tờ trình GĐ 3; kế hoạch UBND 6), mẫu code.
- **scripts/qa_all.py** — hàm `check_sig_block()` → tag **SIGSPACE** (FAIL): thiếu/thừa dòng trống trước bảng ký; ô ký < 3 dòng trống giữa chức danh và tên; dòng Nơi nhận > 45 ký tự. Đã chạy thử trên 3 file thật (công văn, tờ trình, kế hoạch UBND) — bắt đúng lỗi, PASS sau khi sửa.
- `plugin.json` → 2.17.0.

## 2.16.0 — 08/9/2026 — Nhóm G bổ sung 4 quy tắc từ ghi nhớ cá nhân của Bạn

- **reference/phong-tranh-sai-lam.md Nhóm G** thêm: (1) THỨ TỰ NƠI NHẬN văn bản gửi doanh nghiệp (Bạn chốt 07/9/2026): UBND tỉnh (b/c) → cơ quan phối hợp → Trung tâm PVHCC → Ban Giám đốc Sở → doanh nghiệp (gần cuối, ngay trên Lưu) → Lưu: VT, CN (Tên); tuyệt đối không đặt doanh nghiệp dòng đầu; (2) Kính gửi chung doanh nghiệp ngành viết gọn 1 dòng; (3) công văn nội bộ Phòng: 1 dòng trống giữa "PHÒNG QLCN" và "V/v", rà xóa hết nội dung vụ cũ trên mẫu thật, QA soi đến hết văn bản; (4) biên bản thẩm định có ô Đạt/Không đạt, ô đánh dấu X: giữ nguyên, không tự điền.
- `SKILL.md`: tóm tắt Nhóm G cập nhật tương ứng. `plugin.json` → 2.16.0.

## 2.15.0 — 06/9/2026 — Báo cáo định kỳ Phòng QLCN, phụ biểu giao ban, script build_bao_cao_phong.py

- **examples/sct/** thêm 3 mẫu chuẩn Bạn duyệt 06/9/2026: `bao-cao-thang-phong-qlcn.docx` (Báo cáo tháng 9/2026), `bao-cao-9-thang-phong-qlcn.docx` (Báo cáo 9 tháng đầu năm 2026), `phu-bieu-danh-gia-nhiem-vu-giao-ban-qlcn.docx` (Phụ biểu tháng 9/2026 phần Phòng QLCN).
- **scripts/build_bao_cao_phong.py** (MỚI): dựng báo cáo định kỳ trên mẫu thật từ file nội dung có thẻ [H]/[I]/[P]; tự chuẩn hóa header (13pt, đậm, 2 Line VML, Quốc hiệu 1 dòng), thân giãn dòng đơn + widowControl (KHÔNG Exactly — vụ trống nửa trang trong Word 06/9/2026), khối ký cantSplit, sửa widow bằng `--widow`, đổi tháng/năm dòng ngày bằng `--month/--year`.
- **reference/bao-cao-dinh-ky-phong-qlcn.md** (MỚI): kết cấu báo cáo tháng/9 tháng, cách đếm số liệu từ sổ văn bản đi Data360X và bảng GP VLNCN, quy tắc phụ biểu (X căn giữa, ghi chú dẫn số văn bản, gỡ highlight, tblHeader), quy ước bài phát biểu Trưởng phòng (lồng ghép 9 tháng + tháng trong từng lĩnh vực; không nhắc HHNH; không đưa NQ 66.25 vào bài giao ban).
- thu-vien-mau-that.md thêm 3 dòng; SKILL.md thêm liên kết reference/script; 26 mẫu thật.

# CHANGELOG — plugin vbhc-vn

## [2.12.4] - 02/9/2026 — nơi nộp TTHC duy nhất motcua-tthc.moit.gov.vn
- Nơi nộp hồ sơ TTHC: DUY NHẤT Cổng dịch vụ công một cửa Bộ Công Thương https://motcua-tthc.moit.gov.vn/ (đăng nhập VNeID) — Bạn chốt lại 02/9/2026. Bỏ mọi cách ghi "kênh phụ"/"hoặc qua" Trung tâm Phục vụ hành chính công, bưu chính, trực tiếp, "Cổng DVCQG", "Hệ thống TTGQ TTHC tỉnh" trong hướng dẫn DN; trích luật thì ghi rõ là trích luật.

## [2.12.3] - 02/9/2026 — sửa theo scripts/check_facts.py (CI dữ kiện lỗi thời)
- Sửa các vi phạm do scripts/check_facts.py quét: nơi nộp hồ sơ → motcua-tthc.moit.gov.vn; tiêu ngữ en dash trong mẫu; trỏ xp-hc-vlncn-sct-vn → xp-sct-vn; CN(M.Cường) trong mẫu → CN(Khôi), trong ví dụ lịch sử chú thích "lịch sử"; ký hiệu /GP-SCT bỏ chữ "dự kiến". Không đổi nghiệp vụ.

## [2.12.2] - 02/9/2026 — quy tắc bất biến 19 bổ sung vụ QĐ 5116/QĐ-SCT
- Context trống số/ngày = PDF ký số, cấm kết luận "bản dự thảo" khi chưa chạy extract_metadata.py; áp dụng cả khi chỉ lưu bản gốc vào plugin khác.

## [2.12.1] - 02/9/2026 — bổ sung nhóm J vào tóm tắt A–J; tách bài học XML Chế độ B
- Tóm tắt "Phòng tránh 10 nhóm A–J" trong SKILL.md thiếu **nhóm J** (giọng giải thích lọt vào thân văn bản, Bạn chốt 31/8/2026 — chỉ có trong reference) → bổ sung 1 dòng.
- 11 bài học XML Chế độ B tách nguyên văn sang `reference/cong-cu-ky-thuat.md`; SKILL.md giữ 1 đoạn tóm tắt + lệnh đọc trước khi sửa XML. SKILL.md 42,7k → 40.9k ký tự. Quy tắc bất biến (21 mục) và quy trình 5 bước giữ nguyên trong SKILL.md vì dùng ở mọi lượt.
- plugin.json 2.12.0 → **2.12.1**.

## [2.12.0] - 02/9/2026 — rà soát tổng thể: Quốc hiệu/tiêu ngữ, Kính gửi, nơi nộp TTHC
- **Phát hiện**: 19/23 mẫu thật trong `examples/` còn "CỘNG HOÀ" và/hoặc tiêu ngữ gạch nối "-" — Chế độ B kế thừa nguyên header nên văn bản xuất ra vi phạm quy ước cố định (HÒA + en dash), mà qa_all.py chưa bắt.
- **Script mới `scripts/fix_quoc_hieu.py`**: chuẩn hóa chỉ trong `<w:t>` (giữ run/shape/relationships); `--check` để kiểm. Đã chạy chuẩn hóa toàn bộ `examples/` (kiểm số shape Line trước/sau giữ nguyên).
- **qa_all.py**: thêm FAIL `QUOCHIEU` (HOÀ / gạch nối tiêu ngữ) và WARN `KINHGUI` ("Kính gửi" in đậm).
- SKILL.md: mục Thể thức thêm quy ước Quốc hiệu/tiêu ngữ/Kính gửi; **Quy tắc bất biến 21 — nơi nộp hồ sơ TTHC** ghi `https://motcua-tthc.moit.gov.vn/` (quy ước 02/8/2026, trước đây chỉ có ở attp-sct-vn, nay đưa vào plugin gốc).
- reference/templates-chi-tiet.md: ghi chú P0 template 07 là `CỘNG HÒA`.
- plugin.json 2.11.0 → **2.12.0**.

## v2.10.0 — 21/8/2026 (Phong cách chuẩn mới cho công văn nội bộ phòng tham gia ý kiến + 2 mẫu vàng)

Từ 2 văn bản Bạn chốt ngày 21/8/2026 (trả lời Phòng QLNL về đoạn tuyến ĐZ 110kV Âu Lâu qua CCN Bảo Hưng 2 và về hồ sơ thu hồi cát lòng hồ thủy điện Nậm Lúc):

- **2 mẫu thật mới** trong `examples/sct/`: `cong-van-noi-bo-phong-tham-gia-y-kien-tuyen-110kv-qua-ccn.docx` (bảo vệ pháp lý khi chấp thuận phương án từng phản đối) và `cong-van-noi-bo-phong-tham-gia-y-kien-thu-hoi-cat-long-ho.docx` (khoanh vùng phạm vi theo chức năng khi hồ sơ đa lĩnh vực). Cả hai file sạch, không track changes, đã QA PASS.
- **Phong cách chốt** (SKILL.md mục "Một số loại có quy ước riêng" + bảng `reference/thu-vien-mau-that.md`): TRƯỞNG PHÒNG Nguyễn Hữu Long ký; đề mục đậm 1., 2.; KHÔNG đề mục "3. Kết luận" (kết luận là đoạn thường cuối); ý kiến dạng gạch đầu dòng nhãn nghiêng `- Về ...:` thay a) b) c); hồ sơ đa lĩnh vực thì mục 1 = "Về phạm vi tham gia ý kiến" kèm câu "không tham gia ý kiến đối với các nội dung thuộc trách nhiệm của cơ quan, đơn vị khác".
- **Bộ 4 lớp bảo vệ pháp lý** thành quy ước dùng lại: (i) ghi nhận thành văn quan điểm nhất quán của Phòng tại các cuộc họp; (ii) quy nguồn lý do thay đổi phương án cho ý kiến các đơn vị liên quan; (iii) quy trách nhiệm hồ sơ, số liệu cho chủ đầu tư/tư vấn/đơn vị đăng ký; (iv) chốt "phương án tối ưu tại thời điểm hiện nay".
- Mẫu KCN Phú Xuân cũ giữ lại để tra khung header/footer; thân văn bản theo phong cách mới. Đếm lại: 23 mẫu thật (sct 17 + ubnd 6); plugin.json → 2.10.0.

## v2.9.0 — 08/8/2026 (ĐẠI TU: chống phình, hợp nhất trùng lặp, description trigger-only)

- **Gộp Nhóm K (vừa tạo v2.8.0) vào Nhóm H** thành "Toàn vẹn trình bày khi thao tác XML/run & lắp ghép văn bản" H1–H12: K1–K6 cũ = H6–H11; Quy tắc bất biến 20 (trHeight) chuyển chi tiết + code về H12. Còn **9 nhóm A–I**. Lý do: H và K cùng họ lỗi, để 2 nhóm dễ chồng lấn khi tra.
- **Nén Quy tắc bất biến 11–14 và 20** từ ~40 dòng còn ~6 dòng: giữ nguyên SỐ (các nơi khác đang tham chiếu "Quy tắc 11/12"), mỗi quy tắc 1-2 dòng cơ chế + con trỏ về Nhóm H chi tiết — hết cảnh một luật chép ở 2 nơi (SKILL.md + reference) phải sửa 2 lần.
- **Hòa giải 2 mâu thuẫn ngầm**: Quy tắc 3 (không thêm paragraph trong cell) ghi rõ ngoại lệ chừa chỗ ký tay của Quy tắc 20; Quy tắc 9 (nhãn a) nghiêng) nối với H11 kèm bảng chữ khoản a,b,c,d,đ,e,g. H9 ghi rõ 70/110pt là số thực chiến, nguyên lý là 1/3–1/2 dòng chữ — tránh over-fit.
- **Xóa 2 file lưu trữ** `reference/anti-error-sct-vn-goc.md` (201 dòng) và `reference/vbhc-pdf-reader-vn-goc.md` (247 dòng) — bản gốc trước hợp nhất 20/6/2026, thuần lịch sử, git giữ; giảm 448 dòng khỏi gói.
- **Description SKILL.md + plugin.json viết lại trigger-only**: chỉ mô tả TÌNH HUỐNG kích hoạt (loại văn bản, ký hiệu, từ khóa, "sửa lỗi trình bày file Word"), không chứa nội dung quy tắc — quy tắc ở thân skill và reference.
- Kiểm sau đại tu: 11/11 check nhất quán PASS; qa_pdf_check.py + qa_all.py syntax OK, chạy thật PASS trên file Báo cáo Yên Hợp 2.
- Nguyên tắc bảo trì ghi nhận: (i) mỗi quy tắc chỉ sống ở MỘT nơi, nơi khác trỏ tới; (ii) quy tắc từ vụ cụ thể phải kèm nguyên lý; (iii) vụ thật đã có script tự bắt thì rút narrative; (iv) CHANGELOG giữ lịch sử, SKILL/reference chỉ giữ luật đang hiệu lực.

## v2.4.0 — 24/7/2026 (Quy tắc 20: cấm chiều cao dòng cố định `<w:trHeight>` trong bảng nội dung)

### Vấn đề thật
Biên bản thẩm định hồ sơ cấp Giấy phép vận chuyển HHNH loại 2 (Công ty CP thương mại vận tải và tư vấn kỹ thuật, 24/7/2026): trang 4 kết thúc bằng đề mục `- Lái xe:` rồi bỏ trắng gần nửa trang, bảng danh sách lái xe nhảy nguyên khối sang trang 5. Soi XML: `</w:p><w:tbl>` liền nhau, KHÔNG có paragraph trống — thủ phạm là `<w:trHeight>` gán cứng cho từng dòng (tiêu đề 1623 twip, mỗi dòng dữ liệu 2002 twip) cộng `<w:cantSplit/>`, làm cụm "dòng tiêu đề + dòng dữ liệu đầu" cao ~7 cm, vượt phần giấy còn lại nên Word đẩy cả bảng sang trang mới.

### Khắc phục đã áp dụng và chuẩn hóa thành quy tắc
- Gỡ sạch `<w:trHeight>` trong bảng → dòng tự co theo nội dung.
- Siết giãn dòng trong ô bảng từ 360 exact (18pt, chuẩn thân văn bản) về **300 exact (15pt) cho chữ 13pt**, 320 cho chữ 14pt.
- Kết quả: cụm "tiêu đề + dòng 1" từ 6,96 cm còn 5,89 cm; bảng bám ngay dưới đề mục, hết khoảng trắng; giữ nguyên `<w:cantSplit/>` để không xẻ đôi dòng qua trang.

### SKILL.md
- **Quy tắc 20 mới** (nhóm anti-error): cấm `<w:trHeight>` ở Chế độ A; Chế độ B phải gỡ sạch khi sửa mẫu thật/file doanh nghiệp. Hai ngoại lệ: bảng header (bảng 1) giữ nguyên theo mẫu thật; chừa chỗ ký/điền tay thì dùng paragraph trống trong ô. Kèm mốc an toàn ≤ 6 cm cho cụm "tiêu đề + dòng 1" và đoạn code gỡ nhanh theo chỉ số bảng.
- Frontmatter: bổ sung "chiều cao dòng bảng" vào danh mục tiêu chí QA.

### Script
- `scripts/check_document.py`: thêm **nhóm [F]** — hàm `find_fixed_row_heights()` quét bảng cấp ngoài cùng, đếm `<w:trHeight>` theo từng bảng; bảng 1 (header) chỉ báo INFO, bảng 2 trở đi báo LỖI và đưa vào `has_critical` (fail `--strict`). In luôn hướng khắc phục.

### Reference
- `reference/phong-tranh-sai-lam.md`: thêm 1 dòng checklist trước khi trình ký, 2 dòng "bắt lỗi ngay khi đang hình thành" ([F-trHeight]), cập nhật mô tả phạm vi dò của `check_document.py`.

## v2.1.0 — 06/7/2026 (QA MỘT PHÁT — cắt thời gian hoàn thành 1 văn bản)

### Vấn đề
Quy trình Bước 4 cũ tốn thời gian: render PDF 2 lần (soi ảnh + qa_pdf_check tự render lại, mỗi lần soffice nguội 15-25s), 6-8 lượt tool rời rạc (inspect → build → validate → render → view 2-4 ảnh trang → qa_pdf_check → check_document), lặp render/view sau từng lỗi nhỏ.

### Script mới
- `scripts/qa_all.py` — **QA MỘT PHÁT, đường QA chính**: một lệnh gộp (1) kiểm XML: Line header + 13pt Số/Ngày (tái dùng hàm qa_pdf_check), `<w:br/>` header (Quy tắc 10), body căn giữa/thiếu firstLine 1cm/thụt treo (WARN — bài học Chế độ B); (2) check_document.py (hiệu lực VBQPPL, từ suy đoán, số đáng ngờ); (3) render PDF **đúng 1 lần** với profile soffice ấm (`-env:UserInstallation`) dùng lại cho widow word + khối ký gãy trang; (4) xuất **ảnh ghép mọi trang trong 1 file** `qa_sheet.png` → chỉ cần 1 lượt `view`. Đo thực tế: 3.0s lần nguội, 1.3-1.7s lần ấm (trước đây ≥ 30-50s cho chuỗi render đôi). Test PASS trên demo công văn + test âm tính FAIL đúng với `<w:br/>` cố ý trong header.

### Sửa script
- `qa_pdf_check.py`: thêm `--pdf <path>` — dùng PDF render sẵn, không render lại (hết cảnh render đôi khi chạy kèm soi ảnh).

### SKILL.md
- Bước 2: bỏ lượt inspect template khi `reference/templates-chi-tiet.md` đã có chỉ số.
- Bước 4 viết lại: một lệnh `build && qa_all`; view 1 ảnh ghép; sửa lỗi theo báo cáo text, gom hết mới render lại.
- Mục mới "Quy tắc tốc độ": văn bản thường xong trong 3-4 lượt tool; chất lượng vẫn là chốt chặn (không giao file chưa PASS).
- Chế độ B: assertion CENTER/firstLine/shape/br-header chuyển sang qa_all.py phủ; chỉ tự viết assertion phần nội dung vụ việc.
- Description frontmatter cập nhật "QA MỘT PHÁT qa_all.py".

## v2.0.2 — 06/7/2026 (gỡ phụ thuộc đường dẫn skill lẻ + phân vai với sentinel)

### Sửa lỗi
- `reference/vbhc-pdf-reader-vn-goc.md` (4 chỗ) và `reference/anti-error-sct-vn-goc.md` (1 chỗ): đường dẫn hardcode `/mnt/skills/user/vbhc-pdf-reader-vn/scripts/extract_metadata.py` → đường dẫn plugin `"/mnt/skills/plugins/vbhc-vn:vbhc-vn/scripts/extract_metadata.py"` (kèm ghi chú fallback khi có skill lẻ). Trước đây các lệnh này chỉ chạy được chừng nào skill lẻ vbhc-pdf-reader-vn còn cài — gỡ skill lẻ là thành đường dẫn chết.

### Phân vai với skill lẻ vbhc-pdf-reader-vn (nâng lên v2.0 cùng ngày)
- Skill lẻ giữ vai trò **SENTINEL**: description trigger mạnh + quy tắc cứng + script, thu gọn 250 → 70 dòng; toàn bộ chi tiết nghiệp vụ ủy quyền cho `reference/doc-pdf-metadata.md` của plugin này. Hai bên cùng trỏ một quy trình, không còn trùng ~250 dòng khi cả hai kích hoạt.
- **Quy ước đồng bộ**: `scripts/extract_metadata.py` tồn tại ở 2 nơi (plugin + skill lẻ) và phải GIỐNG TỪNG BYTE; mọi lần sửa script phải cập nhật đồng thời cả hai và ghi CHANGELOG. Đã kiểm chứng 06/7/2026: `diff` = 0.

## v2.0.1 — 05/7/2026 (vá SZ13 tận gốc + guard đầu vào QA)

### Sửa lỗi
- `fill_template.py`: thêm `_dominant_run()` — khi thay text, gán vào run có text DÀI NHẤT (run mang định dạng chủ đạo) thay vì run[0]; các run khác xóa trắng nên thứ tự hiển thị không đổi. Sửa lỗi mất `w:sz=26` (13pt tường minh) ở dòng Số/Ngày sau khi điền template (vi phạm Quy tắc bất biến 12) khi run[0] rỗng/ngắn không mang sz. Áp dụng cho cả `_replace_text_in_paragraph` và `_set_paragraph_text`. Không đụng run neo shape (giữ Quy tắc bất biến 11).
- **7/9 template** thiếu 13pt tường minh ở dòng Số/Ngày ngay trong file gốc (01, 02, 03, 04, 05, 07, 08 — chỉ 06 và 09 đạt sẵn): đã quét toàn bộ, đặt `w:sz=26` cho mọi text-run của dòng Số/Ngày + `w:i` cho dòng ngày; đã render kiểm không hồi quy Line shape.
- `qa_pdf_check.py`: thêm guard đầu vào — tool nhận `.docx` (tự render PDF bên trong), truyền nhầm `.pdf`/file không tồn tại nay báo lỗi thân thiện kèm hướng dẫn thay vì crash `PackageNotFoundError`.
- `demo_cong_van.py`: rút gọn nội dung mẫu để khối ký về trọn trang 1 (Quy tắc bất biến 14) — cả 3 demo nay tự thân đạt `qa_pdf_check` PASS 3/3.

### Kiểm chứng
- End-to-end: 3 demo → 3/3 QA PASS; render ảnh soi công văn + quyết định đạt thể thức (2 Line header, 13pt + nghiêng dòng ngày, khối ký trọn trang).

## v2.0.0 — 05/7/2026 (nâng cấp toàn diện, chuyển chuẩn plugin, cài mới thay bản cũ)

### Quy tắc mới vĩnh viễn (từ vụ 4 lỗi công văn HHNH 05/7/2026)
- **Quy tắc bất biến 11**: cấm gán `run.text` cho run neo shape Line (hàng Số/Ngày header) — shape bọc trong `mc:AlternateContent`, gán text xóa mất Line + định dạng; sửa qua node `w:t`, hỏng thì deep copy `<w:p>` từ gốc; QA đếm shape.
- **Quy tắc bất biến 12**: dòng "Số:" và "Địa danh, ngày..." 13pt tường minh (`w:sz`=26), dòng ngày in nghiêng.
- **Quy tắc bất biến 13**: không để widow word (1 chữ rơi dòng) — co chữ condensed hoặc nới; QA quét pdftotext.
- **Quy tắc bất biến 14**: khối chữ ký không gãy giữa 2 trang — `cantSplit` + co giãn toàn văn bản (space 6→4pt) để khối ký về trọn trang trước.
- **Nhóm anti-error H mới** (nâng 7 nhóm → 8 nhóm): toàn vẹn thể thức khi thao tác XML/run; bài học "render LibreOffice đẹp chưa chắc Word đẹp — QA dữ liệu song song soi ảnh".

### Script mới
- `scripts/qa_pdf_check.py`: QA tự động 4 kiểm tra (widow word, khối ký gãy trang, đủ Line header, cỡ 13pt dòng Số/Ngày); là đường QA chính khi tool view ảnh lỗi. Đã test PASS/FAIL trên vụ thật.

### Tích hợp bài học các phiên 25/6 – 05/7/2026
- Bài học XML mới: cấm `d.paragraphs[n]` sau chèn/xóa (vụ CV kho VLNCN 04/7 — 4 lỗi cùng gốc trôi chỉ số); clone body từ đoạn body chuẩn; join-runs phải né run có shape; assertion tự động sau build Chế độ B; `merge_runs.py` trước sửa XML.
- Bước 4 QA: bổ sung đường QA thay thế (`pdftotext -layout` + kiểm XML) khi view ảnh không truyền được.

### Sửa lỗi phát hiện trong plugin
- `check_document.py`: (1) 2 pattern "số trống/ngày trống" gây false positive trái quy ước — hạ thành mục [INFO] không tính cảnh báo; (2) bổ sung 10 VBQPPL hết hiệu lực mới (Luật XD 50/2014→135/2025, NĐ 06/2021→207/2026, NĐ 175/2024→217/2026, TT 06/2021→TT 34/2026, NĐ 71/2018→181/2024, Điều 3 TT 15/2026 bãi bỏ bởi TT 26/2026, NĐ 113/2017 + 82/2022 + TT 32/2017 → khung Luật Hóa chất 69/2025, cảnh báo "thanh tra chuyên ngành"→"kiểm tra chuyên ngành").
- Template: sửa "CỘNG HOÀ"→"CỘNG HÒA" + hyphen→en dash tiêu ngữ ở 02-to-trinh, 03-bao-cao, 07-gcn-attp, 09-bien-ban; chèn Line shape dưới Tiêu ngữ vào 07 (trước đây thiếu hẳn, đã render kiểm vị trí).
- `thu-vien-mau-that.md`: cảnh báo 2 mẫu thật dùng `w:pBdr` thay Line (bao-cao-tinh-hinh-trien-khai-ccn, bao-cao-vp-ubnd) — giữ nguyên tư liệu nhưng khi dựng mới phải thay bằng Line; bảng số Line chuẩn theo loại văn bản.
- `HUONG_DAN_CAP_NHAT.md`: viết mới (file cũ hỏng encoding mojibake, không đọc được).
- Đổi tên 2 file reference có dấu cách/ngoặc → `anti-error-sct-vn-goc.md`, `vbhc-pdf-reader-vn-goc.md`.
- Sửa mọi đường dẫn tuyệt đối `/mnt/skills/user/vbhc-vn` → đường dẫn plugin `/mnt/skills/plugins/vbhc-vn:vbhc-vn/` (kèm ghi chú fallback user skill).
- Description SKILL.md: 1246 bytes (vượt giới hạn 1024) → viết lại còn 998 bytes.

### Đóng gói
- Lần đầu đóng gói theo chuẩn plugin (`.claude-plugin/plugin.json` + `skills/vbhc-vn/`); kèm validator tự kiểm trước khi xuất.

## v1.x — trước 05/7/2026
- Bản user skill hợp nhất từ vbhc-vn + anti-error-sct-vn + vbhc-pdf-reader-vn + 3 Phụ lục NĐ 30/2020; 9 template trắng + 17 mẫu thật; 7 nhóm anti-error.
