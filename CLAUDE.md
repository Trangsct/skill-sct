# Quy tắc làm việc với repo skill-sct

## Quy trình giao nộp (Bạn chốt 15/8/2026 - áp dụng vĩnh viễn)

- **Sau khi hoàn thành việc nâng cấp/cập nhật skill hoặc plugin** (sửa SKILL.md, references, văn bản gốc, plugin.json...): commit, push lên nhánh làm việc, **LUÔN mở Pull Request gộp nhánh đó vào `main` VÀ MERGE NGAY, KHÔNG cần hỏi lại**. Ghi rõ trong PR: plugin nào, phiên bản mới, nội dung thay đổi chính.
- Lý do Bạn chốt: cần hiệu quả công việc, đã có nhiều bản sao lưu nên ưu tiên nhanh, không lo sai lệch dữ liệu.
- Quy tắc merge-ngay này áp dụng cho việc nâng cấp skill/plugin; việc khác ngoài phạm vi đó thì vẫn hỏi trước khi merge.

## Trần 512 MB archive của claude.ai — export-ignore (phát hiện 29/9/2026)

claude.ai đồng bộ marketplace bằng cách **tải archive (zip) của kho từ GitHub**, tự chạy mỗi khi có
push hoặc PR merge vào `main` (nút *Re-sync* trên marketplace để chạy tay). Giới hạn mặc định (docs
Cowork → Install plugins → Limits): **archive kho ≤ 512 MB, mỗi gói plugin ≤ 200 MB, ≤ 5.000 tệp/plugin**.
Vụ 11/9/2026: archive nén lên 512,8 MB (10/9 mới 503,6 MB) → claude.ai báo "Sync failed", **mọi plugin
trên claude.ai đứng ở bản 10/9 suốt 18 ngày** dù kho vẫn cập nhật đều và CI vẫn xanh.

Cách xử lý đã chốt: `.gitattributes` đánh `export-ignore` cho **mọi tệp ≥ 3 MB** — tệp vẫn nằm trong kho
(git clone, Claude Code, GitHub) nhưng **không đi vào gói claude.ai**; archive còn ~207 MB.

- `.gitattributes` là file **tự sinh** bởi `python3 scripts/export_ignore.py` — không sửa tay. Sau khi
  thêm/xóa tệp nặng: chạy script rồi commit `.gitattributes` cùng đợt. `check_descriptions.py` gọi
  `export_ignore.py --check` nên CI đỏ nếu quên, hoặc nếu archive dự tính vượt 400 MB (dư địa trước 512).
- Hệ quả: Claude trên claude.ai **không mở được PDF/DOCX ≥ 3 MB** của plugin. Văn bản gốc nặng phải có
  **bản trích chữ `.txt`/`.md` đặt cạnh** (pdftotext / `extract_metadata.py`) và reference dẫn bản trích đó;
  mục lục văn bản gốc ghi rõ tệp nào chỉ có trên GitHub.
- Muốn giữ nguyên PDF trong gói claude.ai thì phải chuyển bản gốc sang kho riêng — chưa làm, chờ Bạn chốt.

## Nguồn cập nhật plugin hằng tuần (Bạn chốt 12/9/2026)

Bot Data360X quét **cả văn bản đi lẫn văn bản đến** của Sở (11h30 thứ Tư hằng tuần, hoặc bấm tay ở Actions
kho `vlncn-laocai` → *Quet Data360X (may co quan)*), xếp theo lĩnh vực của từng plugin ở đây, tải bản gốc về
`theo-doi/` của kho **riêng tư** `vlncn-laocai` kèm bản tin `theo-doi/bao-cao/<ngày>.md`.

Cách tra kho và cách sai bot vào Data360X lấy đúng văn bản đang cần: plugin **`data360x-sct-vn`** (scripts `tim_trong_kho.py`, `goi_bot.py`; workflow `lay-van-ban.yml`). Tra kho trước, sai bot sau.

**Đầu mỗi phiên làm việc với bộ plugin: đọc bản tin mới nhất đó trước.** Cùng lúc nạp văn bản pháp luật công khai mà bot đã lọc:
`python3 scripts/nap_vbpl_data360x.py ../vlncn-laocai/theo-doi/de-xuat-vbpl.csv` (thêm dòng mới vào
`registry/trang-thai.csv`, không ghi đè dòng đã đối chiếu tay, hiệu lực để trống; sinh lại `vbpl.json`). Mỗi mục trong bản tin ghi rõ văn
bản thuộc plugin nào và đường dẫn PDF. Đọc PDF → có quy định/số liệu mới thì sửa plugin tương ứng theo quy
trình dưới đây; không có gì mới thì báo lại một dòng cho Bạn là đã rà.

**Lượt nâng cấp plugin tự động chỉ chạy MỘT lần mỗi tuần, 21:07 thứ Ba (Bạn chốt 15/11/2026: hạn mức tuần của Bạn làm mới 14h
thứ Tư, dồn việc nặng vào cuối chu kỳ).** Lượt đó đọc MỌI bản tin từ lần nâng cấp trước (cả tuần, không giới hạn 3 ngày) và báo cáo
rà pháp luật trên mạng cùng ngày (14:17 thứ Ba). Trong tuần Bạn cần gấp thì Bạn bảo, làm tay trong phiên.

**Quy tắc HAI TẦNG cho lượt thứ Ba (Bạn chốt 15/11/2026: "một lần nhưng phải thật kỹ và đầy đủ", rồi đồng ý "quy tắc 2 tầng").**
Từ bot 0.4.21 bản tin gồm MỌI văn bản đi, đến thuộc lĩnh vực plugin (tới 120 văn bản một lượt quét). Plugin cần quy định và trạng thái
hồ sơ, không cần nội dung từng vụ việc, nên:

- **Tầng 1 — đọc TOÀN VĂN, soát lại, không được bỏ sót:** (a) mục gắn nhãn **[quy định]** (văn bản quy phạm, chỉ đạo, hướng dẫn);
  (b) văn bản thuộc một hồ sơ đang theo dõi — số ký hiệu hoặc trích yếu khớp tên/bí danh trong `trang-thai/*.md`
  (`python3 scripts/tim_ho_so.py "<trích yếu>"`); (c) văn bản Lãnh đạo giao đích danh cho Bạn (có trong
  `vlncn-laocai/theo-doi/viec-cho-xu-ly/`). Cách làm: (1) lập danh sách mọi mục tầng 1 của cả tuần, đếm theo plugin, trước khi đọc;
  (2) đọc toàn văn từng mục, không đọc lướt trích yếu — nhiều thì chia theo plugin cho agent con đọc song song; (3) mỗi mục phải có
  kết luận "đã cập nhật <tệp>" hoặc "không có gì mới so với <reference>"; mục (a) → reference/SKILL.md; mục (b), (c) → `trang-thai/`
  bằng `scripts/ghi_nhat_ky.py` (văn bản đã phát hành, bước đã xong, bước tiếp theo) và sửa dữ kiện plugin đã lỗi thời (người ký, tên
  cơ quan, thẩm quyền), không đưa nội dung vụ việc vào reference; (4) tự soát lại từng chỗ sửa với văn bản nguồn (số, ngày, điều
  khoản, người ký) trước khi đẩy; (5) không dừng vì "hết giờ" hay "bản tin dài" — thật sự không đọc hết thì nêu đích danh từng mục
  còn lại để lượt sau đọc trước tiên.
- **Tầng 2 — KHÔNG đọc trước, chỉ lưu để tra:** mọi công văn vụ việc còn lại. Toàn văn đã nằm ở kho riêng tư (plugin van-ban-sct-vn
  `tim.py`, MCP `tra_van_ban_den_di`); phiên nào soạn văn bản, thẩm định thì tra lúc đó. Lượt thứ Ba chỉ đếm số mục tầng 2 theo plugin.
  Cái giá Bạn đã chấp nhận: cách làm mới chỉ xuất hiện trong công văn vụ việc không tự vào plugin, tới khi dùng đến hoặc Bạn chỉ ra.
- **Bảng đối chiếu** `theo-doi/nang-cap-plugin/<YYYY-MM-DD>.md` ở kho riêng tư vlncn-laocai, đẩy lên mỗi lượt: từng mục tầng 1 → plugin
  → kết luận; tổng tầng 1 đã đọc / tổng tầng 1; số mục tầng 2 theo plugin; văn bản không mở được và lý do. Thông báo cuối lượt nêu:
  N/N mục tầng 1 đã đọc, M mục tầng 2 lưu để tra, plugin đã nâng cấp.
- Đọc thêm báo cáo rà pháp luật trên mạng cùng ngày ở `vlncn-laocai/theo-doi/ra-phap-luat/` (lịch 14:17 thứ Ba): văn bản ở mục
  "CẦN BẠN TẢI VỀ" chưa có bản gốc thì chỉ ghi `registry/trang-thai.csv` (ghi_chu "chưa đối chiếu bản gốc"), không sửa nghiệp vụ
  plugin theo bài báo.

Ba điều bắt buộc:

- **Không chép văn bản nội bộ sang kho này.** `skill-sct` công khai ra Internet; bản gốc văn bản đi/đến chỉ
  nằm ở kho riêng tư. Cập nhật plugin thì viết lại nội dung quy định, dẫn số hiệu và ngày, không đính kèm bản gốc.
- **Không bịa số, ngày, tên.** Đọc được gì trong PDF thì ghi nấy; PDF ký số phải chạy
  `vbhc-vn/skills/vbhc-vn/scripts/extract_metadata.py` trước khi ghi số/ngày (xem mục dưới).
- Mục *"Chưa xếp được vào plugin nào"* trong bản tin: chủ đề nào lặp lại nhiều lần là dấu hiệu cần **lập
  plugin mới** — đề xuất với Bạn.

## Dây chuyền quy tắc máy kiểm của vbhc-vn (Bạn chốt 16/9/2026)

Plugin `vbhc-vn` từ bản 2.23.0 **không nhận thêm quy tắc dưới dạng văn xuôi nữa**. Phát hiện lỗi
soạn thảo mới thì thêm một hàm kiểm và một trường hợp thử, theo 4 bước ghi trong
`vbhc-vn/skills/vbhc-vn/HUONG_DAN_CAP_NHAT.md` mục "Quy trình khi phát hiện lỗi mới":

1. Lưu file lỗi vào `vbhc-vn/skills/vbhc-vn/tests/fail/` kèm file `.expect` cùng tên (ghi mã quy
   tắc bắt buộc FAIL/WARN và dòng `nguon:` trỏ mẫu thật gốc).
2. Viết hàm `rule_Rnn(doc, ctx)` trong `vbhc-vn/skills/vbhc-vn/scripts/qa_rules.py`, đăng ký vào
   bảng `RULES`. Docstring bắt buộc ghi: mã, nội dung tiếng Việt, nguồn (số quy tắc trong SKILL.md
   hoặc nhóm A–L + ngày Bạn chốt), mức FAIL/WARN. Quy tắc chỉ là danh sách cụm từ thì thêm dòng
   vào `data/` chứ không sửa code.
3. Chạy `python3 tests/run_regression.py` tại thư mục plugin — phải xanh.
4. Tăng version, ghi CHANGELOG, chạy `sync_marketplace.py --bump` như thường lệ.

Ba điều bắt buộc khi làm việc với dây chuyền này:

- **Mẫu thật là chuẩn.** 26 file trong `examples/` phải PASS mọi quy tắc. Quy tắc nào làm mẫu thật
  FAIL thì quy tắc viết sai hoặc hiểu sai — **sửa quy tắc, tuyệt đối không sửa mẫu**. Đã có tiền lệ:
  R01, R04, R12 đều phải thu hẹp phạm vi vì bắt nhầm mẫu thật (xem `tests/rule-inventory.md` mục D).
- **Chỉ rút văn xuôi khỏi SKILL.md sau khi hàm kiểm đã bắt đúng lỗi trên ít nhất một file trong
  `tests/fail/` VÀ PASS trên toàn bộ `examples/`.** Chưa đủ hai điều kiện thì giữ nguyên văn xuôi.
- **Quy tắc máy không kiểm được** (nội dung pháp lý, suy diễn nhiệm vụ, giọng văn tổng thể) giữ
  nguyên văn xuôi và ghi là loại N trong `tests/rule-inventory.md` — không ép thành regex.

CI: job `qa-evals` trong `.github/workflows/validate-plugins.yml` chạy hồi quy lớp 1 mỗi lần có
thay đổi; job đỏ thì không merge.

## Sổ cái văn bản gốc dùng chung, bản .txt toàn văn, Hộp thư nạp kho (Bạn chốt 09/10/2026)

Vụ 09/10/2026: hỏi khoảng cách an toàn nổ mìn theo QCVN 01:2019/BCT, phiên trả lời "không mở được toàn văn" dù tệp
`.doc` 109 trang nằm ở `kho-vlncn-sct-vn/skills/kho-vlncn-sct-vn/van-ban-goc/TT-32-2019-BCT_QCVN-01-2019.doc`.
Ba nguyên nhân: (1) `.doc` không có bản `.txt` nên grep không ra; (2) 18 thư mục `van-ban-goc/` không có danh mục chung,
phiên chỉ tìm trong plugin đang mở; (3) gói claude.ai KHÔNG gồm `CLAUDE.md` và `scripts/` ở gốc kho — quy tắc muốn mọi
phiên thấy phải nằm trong từng plugin. Từ nay:

- **Sổ cái dùng chung:** `python3 scripts/build_so_cai_van_ban_goc.py` quét mọi `*/skills/*/van-ban-goc/` (+ văn bản có
  số hiệu trong `vi-du-thuc-te/`), sinh `DANH-MUC-VAN-BAN-GOC.csv` ở gốc kho và `van-ban-goc/00-DANH-MUC-CHUNG.md`
  trong TỪNG plugin (nội dung giống nhau, máy sinh, không sửa tay), đồng thời chép `scripts/tim_van_ban.py` vào
  `skills/<plugin>/scripts/`. Cuối tệp danh mục liệt kê văn bản cùng số hiệu ở nhiều plugin (nguyên tắc một nguồn —
  đợt đầu chỉ cảnh báo, Bạn quyết plugin chủ) và tệp đặt tên chưa chuẩn. `--check` chạy kèm `check_descriptions.py`
  → CI đỏ khi danh mục lệch với kho hoặc tài liệu plugin còn câu "chưa có trong gói"/"tra mạng khi cần nguyên văn".
- **Bản .txt cho MỌI tệp gốc:** `scripts/trich_chu_van_ban_goc.py` xử lý `.pdf` (pdftotext; bản quét → tesseract tiếng
  Việt, đầu tệp `[OCR]`), `.docx` (bóc `word/document.xml`), `.doc` (soffice → docx rồi bóc; KHÔNG dùng `--convert-to txt`
  vì hỏng mã tiếng Việt), `.xlsx` (openpyxl). Bản `.txt` cùng tên gốc, đặt cạnh, NFC, UTF-8; chỉ ghi khi đạt kiểm tra
  chất lượng (tỷ lệ "?" < 0,5 %; có "CỘNG HÒA XÃ HỘI CHỦ NGHĨA" / "Điều 1" / "Căn cứ" / "ĐẢNG CỘNG SẢN VIỆT NAM"; phụ lục,
  danh mục, phiếu sao y, ghi chú chấp nhận "Phụ lục", "Mẫu số", "Kính gửi", "Danh mục", "Sao y", "Quy trình", "Điều n"…). `--check` chạy kèm `check_descriptions.py` → CI đỏ khi tệp gốc thiếu `.txt` hoặc
  `.txt` không đạt. Máy chạy cần `poppler-utils`, `tesseract-ocr-vie`, `libreoffice-writer`, `openpyxl`.
- **Trước khi nói "chưa có":** đọc `van-ban-goc/00-DANH-MUC-CHUNG.md` và chạy `python3 scripts/tim_van_ban.py "<số hiệu
  hoặc cụm từ>"` (3 lớp: danh mục → toàn văn .txt/.md mọi plugin → nhắc đến trong reference; chạy được cả trong gói
  claude.ai). Văn bản đã có trong danh mục thì phải mở bản `.txt` để trích; CẤM trả lời "không có tài liệu", "chưa có
  trong gói", "không mở được toàn văn", "tra mạng khi cần nguyên văn" (rule `khong-noi-chua-co-trong-goi` của
  `check_facts.py`). Chỉ khi `tim_van_ban.py` trả mã 1 mới được nói "chưa có bản gốc trong kho" và hướng dẫn Bạn nạp
  qua Hộp thư. Khối quy tắc này đã chèn vào đầu SKILL.md của mọi plugin.
- **Quy trình trong phiên khi Bạn gửi văn bản quy phạm pháp luật (mục 4.1):** (a) đọc số, ngày, cơ quan, người ký bằng
  script (GATE), không đọc bằng mắt; (b) đặt tên `YYYY.MM.DD-SỐ.KÝ.HIỆU-Tên-trích-yếu-ngắn` (ví dụ
  `2026.08.17-2867.QD.UBND-Uy-quyen-GD-SCT-linh-vuc-VLNCN.pdf`), giữ nguyên định dạng gốc; (c) lưu vào `van-ban-goc/`
  của plugin chủ theo lĩnh vực, không nhân bản sang plugin khác; (d) sinh `.txt`; (e) chạy `build_so_cai_van_ban_goc.py`
  để cập nhật danh mục ở gốc và trong mọi plugin; (f) cập nhật reference tóm tắt của plugin chủ và CHANGELOG; (g) push,
  mở PR. Phiên không có quyền ghi kho thì nói ngay ở câu đầu và hướng dẫn Bạn dùng Hộp thư nạp kho, không được chỉ tóm
  tắt rồi bỏ qua tệp.
- **Hộp thư nạp kho `_inbox/`** (`_inbox/README.md`; workflow `.github/workflows/nap-kho.yml` → `scripts/nap_kho.py`):
  Bạn kéo thả tệp lên GitHub, máy đọc số/ngày/tên, đoán plugin chủ theo bảng từ khóa `TU_KHOA` (không đoán được →
  `vbhc-vn/skills/vbhc-vn/van-ban-goc/chua-phan-loai/`), đổi tên chuẩn, chuyển vào `van-ban-goc/`, sinh `.txt`, dựng lại
  danh mục, xóa khỏi `_inbox/`, mở PR "Nạp kho: [số hiệu] [tên]" (mô tả: số, ngày, plugin chủ, kết quả kiểm tra `.txt`,
  cảnh báo tệp > 3 MB không vào gói claude.ai, kho > 480 MB). Cách Bạn dùng, 6 bước: (1) mở `github.com/Trangsct/skill-sct`
  → thư mục `_inbox`; (2) **Add file → Upload files**; (3) kéo thả tệp `.docx/.doc/.pdf/.xlsx`; (4) Commit ghi
  "nạp [số hiệu]", chọn *Commit directly to main* (main chặn thì tạo nhánh — workflow vẫn chạy); (5) chờ 2–5 phút, vào
  **Pull requests** thấy PR "Nạp kho: …"; (6) đọc mô tả PR, bấm **Merge**. Cần bật một lần: Settings → Actions → General →
  Workflow permissions → *Read and write* + *Allow GitHub Actions to create and approve pull requests*. Sau merge, phiên
  Claude kế tiếp làm bước (f) ở trên cho văn bản vừa nạp.
- Dung lượng: tệp ≥ 3 MB vẫn bị export-ignore (bản gốc chỉ có trên GitHub), bản `.txt` nhỏ luôn vào gói nên toàn văn vẫn
  tra được trong mọi phiên; kho vượt 480 MB thì PR nạp kho cảnh báo (trần 512 MB).

## Trạng thái hồ sơ dùng chung — GATE "Đọc trạng thái hồ sơ" (Bạn chốt 17/10/2026)

Thư mục `trang-thai/` ở gốc kho: mỗi hồ sơ đang làm một tệp `<slug>.md` theo `trang-thai/MAU.md` (tên hồ sơ, dòng
`Bí danh:`, `Plugin liên quan:`, 7 mục: Văn bản đã phát hành · Bước đã xong · Bước tiếp theo · Vướng mắc, câu hỏi còn mở ·
Quyết định của Bạn · Yêu cầu riêng một lần · Nhật ký phiên). Khởi tạo 17/10/2026: `ccn-phu-thinh-1`, `ccn-thong-nhat-1`,
`ccn-mong-son`, `ccn-chau-que`, `uy-quyen-gd-sct`, `bai-toan-lon-so-2`, `tan-thu-da-thai-lang-cang-2`,
`kh-130-cong-nghiep-vat-lieu` (hai tệp cuối chưa có dữ kiện trong kho — ghi "chưa có thông tin trong kho").

- **GATE:** Bạn nhắc đến một hồ sơ (tên cụm, tên dự án, "BT2", "ủy quyền"…) → chạy
  `python3 scripts/tim_ho_so.py "<câu yêu cầu của Bạn>"`, đọc tệp nó chỉ ra **trước khi làm**, dùng ngay nội dung đó.
  **Không tóm tắt lại hồ sơ cho Bạn** (Bạn đã biết hồ sơ của mình). Chỉ nêu MỘT dòng khi tệp mâu thuẫn với yêu cầu
  (tệp ghi bước đã xong mà Bạn yêu cầu làm lại; tệp ghi Bạn đã quyết khác).
- **Chưa có tệp** → tạo ngay từ mẫu, không hỏi: `python3 scripts/ghi_nhat_ky.py --tao-moi "<Tên hồ sơ>" --bi-danh "a; b"
  --plugin <plugin>`; điền văn bản, bước hiện tại từ tài liệu plugin; chỗ chưa biết ghi "chưa có thông tin trong kho".
- Tổng hợp mọi hồ sơ: `python3 scripts/trang_thai_ho_so.py [--plugin kccn-sct-vn]`. CCN/KCN: `kccn-sct-vn/scripts/trang_thai_cum.py`
  vẫn dùng như cũ, tự in đường dẫn tệp trạng thái trùng tên cụm và lấy bậc theo tệp đó thay vì hỏi lại Bạn.
- Kho CÔNG KHAI: trong tệp trạng thái chỉ ghi tên công ty và số giấy phép nhà nước cấp; KHÔNG số điện thoại, tài khoản,
  người đại diện, thông tin đăng ký doanh nghiệp, sức khỏe, đời tư. `scripts/check_trang_thai.py` (chạy kèm
  `check_descriptions.py` → CI đỏ) kiểm đủ mục, nhật ký cuối có ngày, không quá 10 mục nhật ký, không lộ các mẫu trên.
- Gói claude.ai: plugin **`ho-so-sct-vn`** (từ 18/10/2026) mang bản chép `trang-thai/` + 5 script, máy sinh bởi
  `python3 scripts/build_ho_so_plugin.py` (ghi_nhat_ky.py tự gọi; `--check` chạy kèm check_descriptions.py → CI đỏ khi lệch).
  Không sửa tay bản chép; phiên claude.ai ghi nhật ký bằng `--tam` rồi đưa Bạn dán (mục "Kết thúc phiên").
- Ngày hiệu lực trống trong `registry/trang-thai.csv`: `python3 scripts/trich_hieu_luc.py --ghi` điền từ bản .txt gốc trong
  kho (ghi_chu "hiệu lực máy trích"); `python3 scripts/thong_ke_so_loi.py` đếm lỗi Bạn chỉ ra theo tuần từ sổ lỗi tự ghi.

## Kết thúc phiên — nhật ký tự động (Bạn chốt 17/10/2026)

Khi Bạn nói xong, cảm ơn, chuyển sang việc khác, hoặc khi giao văn bản cuối cùng của phiên, KHÔNG chờ Bạn nhắc:

1. Ghi nhật ký vào tệp trạng thái của hồ sơ liên quan bằng MỘT lệnh (không sửa tay tệp):
   `python3 scripts/ghi_nhat_ky.py "<slug/tên/bí danh>" --viec "…" --van-ban "<tên tệp> (bản N)" --quyet-dinh "…"
   --viec-do "…" --cau-hoi "…" --xong "…" --tiep-theo "…" [--vuong-mac "…"] [--giai-quyet "<cụm của vướng mắc đã xong>"]
   [--mot-lan "…"] [--phat-hanh "số|ngày|cơ quan|trích yếu|tệp"]`. Script chèn mục `### dd/mm/yyyy` (cùng ngày thì gộp),
   cập nhật "Bước đã xong", "Bước tiếp theo", "Vướng mắc", "Quyết định của Bạn"; quá 10 mục nhật ký thì tự gộp các mục cũ
   thành "Tóm tắt đến ngày …" (giữ 5 mục mới nhất); từ chối ghi (mã 3) khi có số điện thoại, tài khoản, người đại diện,
   thông tin đăng ký doanh nghiệp, sức khỏe, đời tư.
2. Đưa thay đổi `trang-thai/` vào cùng PR với văn bản/plugin của phiên.
3. Không báo riêng: "đã ghi nhật ký" là một vế trong câu báo cuối khi giao file.
4. Phiên không có quyền ghi kho: chạy với `--tam` (ghi `nhat-ky-tam.json` ở thư mục làm việc) và đưa Bạn nội dung đoạn
   nhật ký hoặc tệp `.patch`, nói rõ. Bạn rời đi khi chưa kịp ghi: cũng ghi `--tam`. **Đầu phiên**: thấy `nhat-ky-tam.json`
   trong thư mục làm việc thì nạp ngay `python3 scripts/ghi_nhat_ky.py --nap-tam nhat-ky-tam.json`, commit, rồi xóa tệp tạm.
   (Phiên đám mây Claude Code bị thu hồi container khi kết thúc — tệp tạm chỉ còn nếu phiên chạy trên máy Bạn.)
5. Dữ liệu nhật ký chỉ nằm trong kho này, không dùng dịch vụ ghi nhớ bên ngoài. Kho công khai: chỉ tên công ty và số giấy
   phép nhà nước cấp.

## Hàng chờ nhật ký `_nhat-ky-cho/` — phiên không có quyền ghi kho vẫn ghi được nhật ký (Bạn đồng ý 05/12/2026)

Công cụ `ghi_nhat_ky_ho_so` của máy chủ sct-tra-cuu (sct-mcp ≥ 1.5.0) thả một tệp `<ngày-giờ>-<slug>.json` (dạng nhật ký tạm) vào
`_nhat-ky-cho/`; workflow `.github/workflows/nap-nhat-ky.yml` chạy `scripts/nap_nhat_ky_cho.py` → `ghi_nhat_ky.py --nap-tam`, xóa
tệp, kiểm `check_trang_thai.py`, commit thẳng `main` (thường 1–2 phút). Thay cho việc ghi `--tam` rồi đưa Bạn dán ở phiên chat.

- Chỉ ghi vào hồ sơ ĐÃ CÓ (`ho_so` là slug tệp); tạo hồ sơ mới vẫn làm ở phiên có quyền ghi kho bằng `--tao-moi`.
- Máy chủ lọc thông tin riêng tư TRƯỚC khi ghi (cùng bảng `CAM` của `trang_thai_lib.py` — sửa bảng này thì sửa
  `sct_mcp/tools/ghi_nhat_ky_ho_so.py` ở kho sct-mcp cùng lúc; kho đó có phép thử đối chiếu). Tệp bị script từ chối thì bị xóa,
  chỉ còn `_nhat-ky-cho/loi/<tên>.txt` ghi lý do, không trích nội dung.
- Phiên có quyền ghi kho vẫn dùng `ghi_nhat_ky.py` trực tiếp như mục "Kết thúc phiên". Thấy tệp trong `_nhat-ky-cho/loi/` thì
  đọc lý do, ghi lại nhật ký đúng cách rồi xóa tệp `.txt`.

## Phiên Claude Code chạy trên máy Bạn (IDE Antigravity, VS Code…) — Bạn chốt 16/11/2026

Cùng tài khoản nhưng **không chung lịch sử**: phiên trên máy chỉ lưu ở `%USERPROFILE%\.claude\projects\`, không lên claude.ai;
phiên đám mây không thấy (vụ biên bản kiểm tra hóa chất Apatit 16/11/2026). Kho GitHub là nơi chung duy nhất, nên phiên trên máy:

- Đầu phiên `git pull` hai kho; cuối phiên làm đủ mục "Kết thúc phiên" ở trên KHÔNG dùng `--tam` (máy có quyền ghi kho), đồng thời
  chép tệp đã giao vào `du-thao/<YYYY.MM.DD>-<Ten-ngan>/` của kho riêng tư vlncn-laocai (kèm `README.md`, `du-thao.md`), commit,
  push, PR theo quy tắc từng kho; báo Bạn vế "đã đẩy lên kho". Văn bản nội bộ không vào kho này.
- Quy tắc đầy đủ: mục cùng tên trong `CLAUDE.md` kho vlncn-laocai; tệp `CLAUDE-tren-may.md` ở gốc kho đó chép vào
  `%USERPROFILE%\.claude\CLAUDE.md` trên từng máy để áp dụng cả khi IDE mở thư mục không phải kho.
- Phiên đám mây được hỏi "đã nhờ ở chat nào" mà `list_sessions`, `du-thao/`, `trang-thai/` không có → nói rõ có thể là phiên IDE,
  Bạn gõ `/resume` trong khung Claude của IDE.

## Tự ghi lỗi vào plugin ngay trong phiên (Bạn chốt 17/10/2026)

Khi Bạn chỉ ra một lỗi trong văn bản đã soạn (câu chữ, thể thức, số liệu, cách viện dẫn, cách viết tên…), trong CÙNG
phiên và KHÔNG chờ Bạn bảo "ghi vào plugin":

1. Sửa văn bản.
2. Xác định plugin chịu trách nhiệm: quy tắc thể thức, trình bày chung → `vbhc-vn`; quy tắc nghiệp vụ → plugin lĩnh vực.
3. Ghi lỗi vào **sổ lỗi tự ghi** của plugin đó — `skills/<plugin>/references/so-loi-tu-ghi.md` (vbhc-vn:
   `reference/so-loi-tu-ghi.md`); chưa có thì `python3 scripts/check_anti_error_format.py --tao <plugin>` rồi thêm dòng
   dẫn tệp vào bảng reference của SKILL.md. Mỗi lỗi một mục: `### L<số kế tiếp> — dd/mm/yyyy — Tiêu đề` (lấy số bằng
   `--so-tiep <plugin>`), các dòng `- Lỗi:`, `- Cách đúng:`, `- Ví dụ:` (đã ẩn danh), `- Máy kiểm:`. Các mục anti-error
   văn xuôi có từ trước giữ nguyên, không viết lại.
4. Lỗi kiểm được bằng máy → thêm rule vào `qa_rules.py` (vbhc-vn, theo 4 bước của `HUONG_DAN_CAP_NHAT.md`, kèm file lỗi
   trong `tests/fail/`) hoặc vào RULES của `scripts/check_facts.py`, kèm trường hợp thử; ghi mã vào dòng "Máy kiểm".
5. Tăng bản plugin, CHANGELOG, đưa vào cùng PR với văn bản; phiên không có quyền ghi kho thì giao tệp `.patch` và nói rõ.
6. Báo Bạn MỘT dòng: "Đã ghi lỗi này vào [plugin] bản [số]".

Yêu cầu Bạn nói rõ "chỉ lần này" hoặc gắn với một văn bản cụ thể → KHÔNG thành quy tắc; chỉ ghi vào
`trang-thai/<hồ sơ>.md` mục "Yêu cầu riêng một lần" (`ghi_nhat_ky.py --mot-lan "…"`).
`scripts/check_anti_error_format.py` (chạy kèm `check_descriptions.py` → CI) kiểm sổ lỗi đủ số thứ tự liên tục, ngày hợp
lệ, "Lỗi", "Cách đúng", không lộ thông tin riêng.

## Nơi nhận, dòng Lưu và thư gửi chuyên viên khi hoàn thiện (Bạn chốt 16/11/2026)

- Mọi văn bản của Sở: Nơi nhận có "- Ban Giám đốc Sở;", dòng Lưu ghi tên chuyên viên soạn thảo `Lưu: VT, CN(Tên).`
  (nội bộ Phòng `Lưu: CN(Tên).`) — khôi phục quy ước trước 01/10/2026. Ngoại lệ duy nhất: Giấy phép, Giấy chứng nhận của
  thủ tục hành chính (`Lưu: VT, BP1C, CN.`, không gửi Ban Giám đốc Sở). Quy ước 01/10 (bỏ tên) và 13/10/2026 (thủ tục
  hành chính không gửi Ban Giám đốc) là lịch sử. Máy kiểm: vbhc-vn R07, R22, R28; `check_facts.py` rule
  `luu-ghi-ten-chuyen-vien`, `chi-gp-gcn-khong-gui-ban-giam-doc-so`.
- Bạn bảo "hoàn thiện" một văn bản → gửi thư (Gmail của Bạn) cho chuyên viên phụ trách, đính kèm tệp. Chỉ gửi tới
  địa chỉ Gmail, không gửi hộp thư công vụ (Bạn chốt 17/11/2026; quy ước 16/11/2026 gửi cả hai hộp là lịch sử); người chưa có
  Gmail thì soạn tin Zalo để Bạn tự gửi. Địa chỉ ở plugin riêng tư `dong-nghiep-sct-vn` (kho vlncn-laocai), không chép địa
  chỉ sang kho công khai này. Máy kiểm: `check_facts.py` rule `thu-chi-gui-gmail`.

## Lấy toàn văn văn bản QPPL từ thuvienphapluat.vn — tự động (Bạn chốt 27/11/2026)

Bạn hướng dẫn 26/11/2026, phiên đã lấy được toàn văn; 27/11/2026 Bạn yêu cầu ghi vào mọi plugin và **từ nay tự động làm khâu này**.
Khối "Lấy toàn văn văn bản quy phạm pháp luật từ thuvienphapluat.vn" đã chèn vào đầu SKILL.md của cả 28 plugin (ngay sau khối
"Tra văn bản gốc"), nội dung giống nhau — sửa thì sửa đồng loạt cả 28. Tóm tắt: kho (MCP `sct-tra-cuu`, `tim_van_ban.py`) không có →
tự mở thuvienphapluat.vn bằng Claude in Chrome (2 Chrome kết nối: `select_browser`, mặc định Browser 1; không có Chrome thì trình duyệt
tích hợp), `get_page_text` (cắt 50.000 ký tự — không phải trang chặn), phần Phụ lục lấy bằng `javascript_tool` từng khúc 1.000–1.600 ký tự;
tài khoản cơ quan lưu sẵn trong Chrome, chỉ bấm Đăng nhập, không gõ mật khẩu, hiện cảnh báo đẩy người khác ra (tối đa
5 người) thì bấm Đồng ý luôn, không hỏi — quy tắc cơ quan ưu tiên người đăng nhập sau (Bạn chốt 27/11/2026 lần 2); đóng tab; lưu `.txt` vào `van-ban-goc/` plugin chủ (ngoài lĩnh vực → vbhc-vn) để lần sau không lấy lại. WebFetch bị chặn ở
thuvienphapluat.vn, luatnguyen, congbao.chinhphu.vn. Máy kiểm: `check_facts.py` rule `thuvienphapluat-khong-dung-webfetch`.
Văn bản dài (27/11/2026, đã chạy được): fetch các trang trong Chrome, gộp vào textarea, ctrl+c, dán (ctrl+shift+v) vào Google Docs tạo bằng connector trong thư mục Drive "Văn bản QPPL tải từ thuvienphapluat" (id 1fgC7yr2I49TH7Te6Mu8KL--V-p7R8fwJ), rồi `download_file_content` text/plain. Lịch tự động: scheduled task "Lấy toàn văn văn bản QPPL mới" 15:43 thứ Ba (cần máy cơ quan bật, Chrome mở) đọc mục "CẦN BẠN TẢI VỀ" của `vlncn-laocai/theo-doi/ra-phap-luat/<ngày>.md` lượt 14:17, lấy toàn văn, lưu `van-ban-goc/`, sửa plugin, PR và merge.

## Quy tắc nghiệp vụ chung

- Mỗi lần nâng cấp plugin: tăng version trong `.claude-plugin/plugin.json`, thêm CHANGELOG theo mẫu `CHANGELOG-vYYYY.MM.DD.md` trong thư mục skill, và thêm mục mới lên ĐẦU `CHANGELOG.md` ở gốc repo.
- **TUYỆT ĐỐI KHÔNG sửa tay `.claude-plugin/marketplace.json`.** Chỉ sửa `plugin.json` của plugin, rồi chạy `python3 scripts/sync_marketplace.py --bump` để script tự đồng bộ description/version và **nâng `metadata.version`**. Lý do: script chỉ nâng `metadata.version` khi phát hiện lệch giữa hai file; nếu sửa tay marketplace.json cùng lúc thì không còn lệch, script bỏ qua, `metadata.version` đứng yên và **claude.ai không nhận ra catalog đã đổi** nên người dùng vẫn thấy bản cũ. Lỗi này đã xảy ra ngày 30/8/2026 (attp v1.4.0 và v1.5.0), phải nâng bù 2 bậc.
- Trước khi push: chạy `python3 scripts/sync_marketplace.py --check` và `python3 scripts/check_descriptions.py` (script này tự gọi tiếp `scripts/check_facts.py` — quét dữ kiện lỗi thời/quy ước cũ trên mọi plugin — và `scripts/export_ignore.py --check` — archive claude.ai dưới trần 512 MB; CI validate-plugins.yml vì thế cũng đỏ khi có vi phạm), cả hai phải trả về ok; và `find . -name __pycache__ -not -path "./.git/*"` phải rỗng (CI báo đỏ nếu còn — vụ 02/9/2026 sau khi chạy thử qa_all.py). **Mỗi khi Bạn chốt quy ước mới hoặc dữ kiện đổi, thêm một rule vào RULES của check_facts.py**; dòng nói về lịch sử thì kèm chữ "lịch sử"/"trước ngày…" để không bị báo. Lưu ý: PAT hiện dùng không có quyền `workflow`, không sửa được file trong .github/workflows/ — muốn sửa workflow phải dùng token có scope workflow.
- **Sổ đăng ký văn bản pháp luật** `registry/`: `van-ban-phap-luat.csv` + `README.md` do `python3 scripts/build_registry.py` tự sinh từ trích dẫn trong 20 plugin (không sửa tay); lớp trạng thái do người duy trì ghi ở `registry/trang-thai.csv` (ngày ban hành, hiệu lực, bị sửa đổi/thay thế bởi, dự thảo thay thế) — chỉ ghi khi đã đối chiếu bản gốc. Sau mỗi đợt nâng cấp plugin có thêm/bớt văn bản: chạy lại build_registry.py và commit cùng. Khi một nghị định bị thay thế: ghi vào trang-thai.csv → `--check` (chạy kèm check_descriptions.py trên CI, không chặn) liệt kê mọi dòng ở plugin còn dẫn văn bản cũ mà không nhắc văn bản mới. Cột `plugins` trong CSV cho biết phải rà plugin nào khi văn bản đổi.
- Văn bản pháp luật mới đưa vào plugin: lưu bản gốc vào thư mục `van-ban-goc/` tương ứng và cập nhật reference mục lục; tuyệt đối không bịa số/ngày văn bản.
- **Văn bản quy phạm pháp luật Bạn gửi: BẮT BUỘC lưu file Word (Bạn chốt 08/10/2026 — áp dụng cho MỌI plugin).** Luật, pháp lệnh, nghị quyết, nghị định, quyết định của Thủ tướng, thông tư, quyết định quy phạm của UBND tỉnh mà Bạn gửi trong phiên (kèm file hoặc dán nội dung) thì **ngay trong phiên đó** phải: (1) lưu **bản Word `.docx`** vào `van-ban-goc/` của plugin đúng lĩnh vực — Bạn gửi cả Word và PDF thì lưu cả hai; chỉ có PDF thì lưu PDF kèm bản trích chữ toàn văn `.txt`/`.md` cùng tên và báo Bạn là còn thiếu bản Word; (2) reference tóm tắt phải ghi **đường dẫn file gốc** và, với văn bản sửa đổi, bổ sung, **bảng đối chiếu "khoản … Điều … của văn bản sửa đổi ↔ điều, khoản của văn bản được sửa"** đọc từ file gốc; (3) không được kết thúc phiên khi mới chỉ có bản tóm tắt. Văn bản quy phạm pháp luật là văn bản công khai, **không thuộc diện "không chép văn bản nội bộ sang kho này"** (quy định đó chỉ áp dụng cho văn bản đi, đến của cơ quan). Trước khi lưu phải đọc số, ngày, trích yếu **từ chính file** và đối chiếu với văn bản Bạn gọi tên — số trùng khác năm là văn bản khác (303/2025/NĐ-CP ≠ 303/2026/NĐ-CP); lệch thì báo Bạn ngay. **PDF gốc đẩy lên GitHub là được, nhưng Claude phải NẮM TRỌN nội dung trong gói claude.ai (Bạn chốt 08/10/2026 lần 2):** mọi văn bản quy phạm chỉ có PDF trong `van-ban-goc/` bắt buộc có **bản trích chữ toàn văn `.txt` cùng tên** đặt cạnh (sinh bằng `python3 scripts/trich_chu_van_ban_goc.py` — pdftotext với PDF có lớp chữ, tesseract tiếng Việt với bản quét, đầu tệp ghi `[OCR]`); bản `.txt` nhỏ nên luôn vào gói claude.ai dù PDF bị export-ignore. Reference tóm tắt chỉ là lối vào; nội dung đầy đủ nằm ở bản Word hoặc bản `.txt`. Khi được hỏi về một văn bản đã có trong `van-ban-goc/` thì **mở bản Word/`.txt` ra đọc**, không được trả lời "chưa có thông tin" chỉ vì reference không ghi. `trich_chu_van_ban_goc.py --check` chạy kèm `check_descriptions.py` — còn PDF thiếu bản trích chữ thì CI đỏ. **Từ 09/10/2026 mở rộng cho MỌI tệp gốc `.pdf/.doc/.docx/.xlsx` trong `van-ban-goc/`** (xem mục Sổ cái văn bản gốc dùng chung ở trên). Rà tồn đọng: `python3 scripts/check_ban_word_vbqppl.py` (liệt kê văn bản quy phạm trong `van-ban-goc/` chưa có bản Word và reference ghi "Bạn cung cấp" mà không có file). Vụ 08/10/2026: Nghị định 303/2026/NĐ-CP Bạn gửi ngày 04/8/2026 chỉ được tóm tắt vào `kccn-sct-vn` reference 24, không lưu file; khi soạn công văn gấp phục vụ Đoàn đại biểu Quốc hội không tra được khoản nào của Điều 1 sửa Điều 8 Nghị định 32/2024/NĐ-CP, phải lấy từ nguồn thứ cấp.
- **Đọc PDF ký số** (số/ngày điền qua trường ký số): lớp text trong context bỏ rơi số/ngày - BẮT BUỘC chạy `vbhc-vn/skills/vbhc-vn/scripts/extract_metadata.py` (hoặc `pdftotext -layout`, hoặc render `pdftoppm` soi ảnh) TRƯỚC khi ghi số/ngày vào bất kỳ file nào của repo; không kết luận "để trống"/"bản dự thảo" chỉ từ context. Vụ 02/9/2026: QĐ 5116/QĐ-SCT ngày 20/8/2026 bị ghi nhầm "bản dự thảo chưa điền số" trong xp-sct-vn 1.3.1 vì bỏ bước này.
- Tài khoản Gemini dự phòng: `python3 scripts/xuat_gemini.py` xuất bộ plugin thành gói Markdown (Gem) + bản .txt văn bản gốc (NotebookLM) ra ngoài kho; chạy lại sau mỗi đợt nâng cấp plugin.
