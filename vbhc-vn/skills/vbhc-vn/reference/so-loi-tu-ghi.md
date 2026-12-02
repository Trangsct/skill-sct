# Sổ lỗi tự ghi — vbhc-vn

Lỗi Bạn chỉ ra trong phiên, Claude ghi ngay theo CLAUDE.md mục "Tự ghi lỗi" (Bạn chốt 17/10/2026). Đọc tệp này trước khi
soạn văn bản thuộc lĩnh vực của plugin. Định dạng mỗi mục và cách kiểm: `scripts/check_anti_error_format.py` ở gốc kho.
Lỗi kiểm được bằng máy thì kèm quy tắc trong `qa_rules.py` (vbhc-vn) hoặc `check_facts.py` và ghi mã ở dòng "Máy kiểm".
Yêu cầu riêng cho MỘT văn bản không ghi ở đây mà ghi vào `trang-thai/<hồ sơ>.md` mục "Yêu cầu riêng một lần".

### L001 — 17/10/2026 — Khoảng cách sau "Kính gửi" và ô ký tên
- Lỗi: thân văn bản bắt đầu ngay sát dưới khối "Kính gửi" (không có dòng trống); ô ký tên hẹp, thấp hơn hẳn khối Nơi nhận nên lãnh đạo không đủ chỗ ký.
- Cách đúng: sau dòng "Kính gửi" (cả khối nhiều nơi nhận) cách đúng 1 dòng trống rồi mới vào thân văn bản; ô ký tên rộng rãi, chiều cao tương ứng các dòng của khối Nơi nhận (≥ 3 dòng trống giữa chức danh và tên người ký — H13).
- Ví dụ: "Kính gửi: Ủy ban nhân dân tỉnh Lào Cai" → (1 dòng trống) → "Thực hiện …".
- Máy kiểm: `ra_soat_doc_lap.py` mục [3]; tự sửa dòng trống sau Kính gửi: `kiem_tra_truoc_khi_giao.py --tu-sua`; checklist_ra_soat.txt dòng 4, 5.

### L002 — 18/10/2026 — Doanh nghiệp chung dòng với cơ quan nhà nước ở Nơi nhận
- Lỗi: Nơi nhận ghép doanh nghiệp vào cùng dòng với cơ quan nhà nước ("Chi cục Hải quan khu vực VII; Công ty Điện lực Lào Cai") và xếp doanh nghiệp xen giữa các cơ quan. Bạn bác ngày 04/10/2026 khi rà Kế hoạch Bài toán lớn số 2 (PR 116); ghi sổ khi chuyển lên bản 2.34.0.
- Cách đúng: Nơi nhận xếp theo vị thế: cấp trên (b/c) → sở, ban, ngành → cơ quan ngành dọc → UBND xã, phường → doanh nghiệp đứng RIÊNG dòng, sau cùng → Văn phòng → Lưu.
- Ví dụ: "- UBND các xã, phường có cụm công nghiệp;" → "- Công ty Điện lực Lào Cai;" → "- CVP, PCVP UBND tỉnh;" → "- Lưu: VT, KT."
- Máy kiểm: R25 (FAIL khi chung dòng; WARN khi cơ quan nhà nước đứng sau doanh nghiệp); R06, R22.

### L003 — 18/10/2026 — "Ủy ban nhân dân" viết đủ chữ ở Nơi nhận và bảng phụ lục
- Lỗi: dòng Nơi nhận và ô bảng phụ lục của Kế hoạch viết "Ủy ban nhân dân tỉnh" thay vì "UBND tỉnh" (Bạn chốt 04/10/2026, PR 116). Thân văn bản vẫn viết đầy đủ theo checklist rà soát dòng 12 (17/10/2026); phần căn cứ chờ Bạn chốt phạm vi.
- Cách đúng: Nơi nhận "- UBND tỉnh (b/c);", "- UBND các xã, phường …;"; ô bảng phụ lục "UBND xã …"; đầu trang và khối ký "TM. ỦY BAN NHÂN DÂN" giữ đủ chữ.
- Ví dụ: "- Ủy ban nhân dân tỉnh (để b/c);" → "- UBND tỉnh (để b/c);".
- Máy kiểm: R24 (WARN).

### L004 — 17/10/2026 — CCN đã thành lập ghi "thành lập theo Nghị quyết"
- Lỗi: đánh giá chung báo cáo UBND tỉnh viết "Cụm công nghiệp Mông Sơn được thành lập năm 2026 theo Nghị quyết số 34-NQ/TU".
- Cách đúng: cụm đã có Quyết định thành lập thì chỉ ghi "thành lập tại Quyết định số 3426/QĐ-UBND ngày 23/9/2026"; nghị quyết chỉ là định hướng, không phải văn bản thành lập.
- Ví dụ: "Cụm công nghiệp Mông Sơn đã được thành lập tại Quyết định số 3426/QĐ-UBND ngày 23/9/2026".
- Máy kiểm: `qa_rules.py --forbid "thành lập theo Nghị quyết"` (đề xuất R26); Nhóm Q8.

### L005 — 17/10/2026 — Báo cáo của UBND tỉnh viết kiến nghị kiểu Sở kiến nghị tỉnh
- Lỗi: điểm "Kiến nghị Thường trực Tỉnh ủy chỉ đạo" ghi "Đảng ủy Ủy ban nhân dân tỉnh chỉ đạo Sở Tài chính bố trí vốn…", tức UBND tỉnh kiến nghị Tỉnh ủy chỉ đạo chính mình làm việc thuộc thẩm quyền mình.
- Cách đúng: việc thuộc thẩm quyền UBND tỉnh đưa lên "Hướng giải quyết: Ủy ban nhân dân tỉnh chỉ đạo: …"; phần kiến nghị chỉ còn Đảng ủy xã, phường; Đảng đoàn HĐND tỉnh; chủ trương lớn; ý kiến với Trung ương (Nhóm Q2, Q3).
- Ví dụ: "d) Kiến nghị Thường trực Tỉnh ủy chỉ đạo: Đảng ủy xã Gia Phú tập trung lãnh đạo giải phóng mặt bằng…; Đảng đoàn Hội đồng nhân dân tỉnh thống nhất chủ trương bố trí vốn khu tái định cư Phú Xuân khi Ủy ban nhân dân tỉnh trình."
- Máy kiểm: `qa_rules.py --forbid "Đảng ủy Ủy ban nhân dân tỉnh chỉ đạo" ` trong đoạn bắt đầu "d) Kiến nghị" (đề xuất R27); `ra_soat_doc_lap.py` mục giọng chủ thể.

### L006 — 17/10/2026 — Lặp kiến nghị bằng mục III riêng
- Lỗi: báo cáo có điểm d) kiến nghị ở từng dự án nhưng vẫn thêm "III. ĐỀ XUẤT, KIẾN NGHỊ THƯỜNG TRỰC TỈNH ỦY CHỈ ĐẠO" gom lại.
- Cách đúng: bỏ mục III; đánh giá chung kết bằng cam kết của UBND tỉnh; sửa đồng bộ công văn trình và phiếu trình mô tả bố cục.
- Ví dụ: phiếu trình ghi "kiến nghị Thường trực Tỉnh ủy chỉ đạo được nêu ngay tại từng dự án, không lập mục đề xuất, kiến nghị riêng".
- Máy kiểm: thủ công (GATE 0b dàn ý); Nhóm Q4.

### L007 — 19/10/2026 — Đường kẻ dưới tên cơ quan, tiêu ngữ kẻ sai độ rộng
- Lỗi: kẻ viền dưới ngay trong đoạn chữ, lề trái/phải tính theo số twips cố định không gắn với bề rộng ô; LibreOffice nhìn tạm được nhưng Word kẻ tràn rộng hơn chữ "Độc lập – Tự do – Hạnh phúc", kẻ dưới "SỞ CÔNG THƯƠNG" lệch.
- Cách đúng: đoạn trống riêng có viền dưới, cỡ chữ 1 pt, lề hai bên = (bề rộng ô − chiều dài kẻ)/2; ô trái 6 cm kẻ ~2,3 cm, ô phải 10 cm kẻ ~5,6 cm (Nhóm R6).
- Ví dụ: `build_bctl.py` hàm `ke(cell, after_par, cell_tw, line_tw)` (kccn-sct-vn ví dụ 2026-10-19).
- Máy kiểm: thủ công — chụp trang 1 ở 110 dpi, so chiều dài kẻ với chữ; đề xuất R28 cho `qa_rules.py` (kiểm `w:ind` của đoạn có `w:pBdr` trong ô tiêu đề).

### L008 — 19/10/2026 — Khối ký tách sang trang sau (lặp lại lỗi cũ ở báo cáo 48 trang)
- Lỗi: bảng ký rơi sang trang mới, trang trước kết bằng câu kết và dòng trống.
- Cách đúng: đoạn kết và dòng trống keep_with_next; hàng bảng ký cantSplit; mọi dòng trong ô Nơi nhận keep_with_next (Nhóm R7); kiểm ảnh hai trang cuối trước khi giao.
- Ví dụ: báo cáo tổng hợp Sở 19/10/2026 trang 28–29 sau sửa liền nhau.
- Máy kiểm: `qa_pdf_check.py` (trang cuối chỉ có khối ký → FAIL); kiểm thêm trang kế cuối kết bằng câu "./." mà không có bảng ký.

### L009 — 19/10/2026 — Lùi đầu dòng lẫn ba kiểu trong một tài liệu
- Lỗi: ghép nội dung từ ba lần dựng (docx-js, python-docx, chèn đoạn) nên 137 đoạn thụt lề trái 0,5 cm, 89 đoạn không lùi, 57 đoạn lùi 1 cm.
- Cách đúng: trước khi xuất, quét mọi đoạn không căn giữa: left_indent 0, first_line_indent 1 cm, căn đều (Nhóm R5).
- Ví dụ: tài liệu 7 dự án bản đầy đủ 19/10/2026 sau khi chuẩn hóa 291 đoạn.
- Máy kiểm: đề xuất R29 cho `qa_rules.py` (đếm kiểu thụt đầu dòng của đoạn thân; >1 kiểu → WARN).

### L010 — 18/10/2026 — Ghi mốc chốt số liệu thừa trong tài liệu chuẩn bị
- Lỗi: tiêu đề phụ "(Số liệu đến ngày 17/10/2026…)", nhãn "Về GPMB (đến 16/10/2026)", "sản lượng đến 15/10/2026" trong tài liệu nội bộ chuẩn bị đón đoàn.
- Cách đúng: bỏ mốc chốt, viết "đến nay"; chỉ giữ ngày của văn bản viện dẫn và mốc tiến độ (Nhóm R2). Bạn: "giai đoạn chuẩn bị báo cáo này không cần quá tính toán một vài ngày".
- Ví dụ: "Về GPMB:" ; "sản lượng đến nay khoảng 286.000 tấn".
- Máy kiểm: grep "số liệu đến ngày", "(đến \d\d/\d\d/20" trong tài liệu nội bộ → WARN (đề xuất gộp vào R29).

### L011 — 23/10/2026 — Dòng "Nơi nhận:" thấp hơn dòng chức vụ người ký
- Lỗi: hai ô của bảng khối ký đặt căn giữa theo chiều dọc (mẫu thật cũ sẵn có, hoặc bị bước chuẩn hóa "mọi ô bảng căn giữa dọc" áp nhầm vì so sánh đối tượng bảng bằng `is` không nhận ra bảng ký); ô ký cao 8 dòng, ô Nơi nhận 5 dòng nên "Nơi nhận:" tụt xuống ngang "PHÓ CHỦ TỊCH".
- Cách đúng: bảng khối ký mọi ô vAlign top; quy ước "mọi ô bảng căn giữa dọc" chỉ áp cho bảng nội dung, không áp cho bảng tiêu đề, bảng Kính gửi, bảng Nơi nhận - ký; ô ký rộng rãi bằng dòng trống trong ô ký.
- Ví dụ: dự thảo Công văn UBND tỉnh gửi UBND thành phố Bắc Ninh và Tờ trình kèm theo (23/10/2026) sau sửa "Nơi nhận:" ngang "KT. CHỦ TỊCH", "GIÁM ĐỐC".
- Máy kiểm: R26 (WARN) trong `qa_rules.py`; `kiem_tra_truoc_khi_giao.py --tu-sua` hàm `sua_khoi_ky` đặt top và `sua_bang` không còn đụng bảng ký.


### L012 — 28/10/2026 — Công văn chỉ đạo của UBND tỉnh chép khẩu hiệu của văn bản Đảng
- Lỗi: dự thảo công văn UBND tỉnh triển khai Thông báo kết luận của Thường trực Tỉnh ủy chép gần nguyên văn các câu định hướng ("xác định đây là nhiệm vụ trọng tâm, cấp bách", "không đánh đổi môi trường… lấy tăng trưởng đơn thuần", "tiếp tục phát huy cơ chế luồng xanh", "tăng cường", "nâng cao", "quyết liệt", "đồng hành", "(nếu có)"), dùng "đề nghị", "quan tâm" với cơ quan cấp dưới; Bạn: "bỏ khẩu hiệu đi, sao cho chỉ đạo mạnh mẽ hơn, đúng phong cách văn bản UBND".
- Cách đúng: văn bản Đảng viết định hướng, công văn UBND tỉnh viết lệnh — mỗi mục = cơ quan + việc + sản phẩm ("trình UBND tỉnh…", "báo cáo…") + hạn; đề mục danh từ ngắn; trách nhiệm cá nhân gắn ở đầu mục chính, mục thủ tục và câu kết ("cơ quan, địa phương nào chậm mốc phải báo cáo rõ nguyên nhân, trách nhiệm và chịu trách nhiệm trước Chủ tịch UBND tỉnh"); mốc của cấp ủy đã qua ngày ban hành đổi thành hạn mới, không chép mốc đã qua; cơ quan được giao việc phải có ở Kính gửi.
- Ví dụ: kccn-sct-vn `mau-van-ban/11`, `vi-du-thuc-te/2026-10-28-tbkl-1173-thuong-truc-tinh-uy/` (dự thảo ban đầu của Văn phòng UBND tỉnh và bản Sở hoàn thiện).
- Máy kiểm: đề xuất R30 (WARN) cho `qa_rules.py`: văn bản ký hiệu `/UBND-` có cụm "không đánh đổi", "phát huy hiệu quả cơ chế", "xác định đây là nhiệm vụ trọng tâm", "quan tâm tham mưu", "(nếu có)" → WARN; tạm kiểm bằng grep.

### L013 — 28/10/2026 — Mốc thời gian đã qua hoặc sát ngày trong văn bản ban hành, đọc sau ngày soạn
- Lỗi: bài phát biểu soạn 28/10 để đọc sau đó còn ghi "tiến độ đến giữa tháng 10", "cấp giấy phép xây dựng trong tháng 10/2026", "bàn giao 28 ha trước ngày 05/11/2026"; công văn UBND tỉnh chép ba mốc "hoàn thành trước ngày 30/10/2026" của Thường trực Tỉnh ủy dù văn bản ban hành sau 28/10. Bạn: "để ý hôm nay là 28/10 rồi; ngày sếp phát biểu sẽ sau đây, nên các mốc thời gian tháng 10 phải cẩn thận hoặc không nêu nữa".
- Cách đúng: trước khi xuất, lấy ngày hôm nay và ngày dự kiến ban hành/đọc; mốc giao việc đã qua hoặc rơi trong khoảng đó thì bỏ, đổi "ngay"/"đến nay", hoặc đặt hạn mới sau ngày ban hành (công văn UBND: "trình UBND tỉnh trước ngày 05/11/2026"); ngày của sự kiện đã diễn ra vẫn dẫn bình thường. Mốc sớm nhất còn lại trong bài phát biểu phải sau ngày đọc.
- Ví dụ: bpb-sct-vn `kho-bai-mau/bpb-bch-dang-bo-tinh-2026-10-28-…` (bản cuối không còn mốc tháng 10); kccn-sct-vn `mau-van-ban/11` mục 11.3.
- Máy kiểm: đề xuất R31 (WARN) cho `qa_rules.py`: mốc "trước ngày dd/mm/yyyy", "trong tháng mm/yyyy" nhỏ hơn hoặc bằng ngày hệ thống (hoặc ngày Bạn khai) → WARN "mốc đã qua".

### L014 — 28/10/2026 — Câu việc không có chủ thể trong phần đề xuất, phân công
- Lỗi: "sớm quyết định Đề án chuyển sang khu công nghiệp sinh thái", "bố trí kịp thời kinh phí bồi thường", "cấp ngay giấy phép xây dựng Cụm công nghiệp Phú Thịnh 3", "đề nghị ưu tiên bố trí vốn" — Giám đốc đánh "Ai?" vào từng câu khi sửa tay bài phát biểu.
- Cách đúng: mọi câu ở phần đề xuất, phân công, kiến nghị phải mở bằng cơ quan chủ trì (hoặc "đề nghị + cơ quan"); tra cơ quan từ mục "Trách nhiệm" của báo cáo UBND tỉnh gần nhất (kccn-sct-vn ref 49, mẫu 09) hoặc quyết định giao việc; không tra được thì bôi tím hỏi Bạn.
- Ví dụ: bpb-sct-vn `kho-bai-mau/bpb-bch-dang-bo-tinh-2026-10-28-khu-cum-cong-nghiep-gd-sua-tay.docx` ↔ bản cuối.
- Máy kiểm: thủ công — đọc lại phần đề xuất, gạch chủ ngữ từng câu; đề xuất bổ sung vào GATE cuối `ra_soat_doc_lap.py` câu hỏi "câu việc nào không có chủ thể?".

### L015 — 10/11/2026 — Trích yếu công văn ngắt dòng cưỡng bức, quá nhiều dòng, không cân với khối tên cơ quan
- Lỗi: trích yếu "V/v …" của công văn tách thành 4-5 đoạn (mỗi dòng một đoạn), nối chữ bằng khoảng trắng không ngắt để ép chỗ xuống dòng; viết đủ câu thành 5 dòng; khi nới ô chỉ nới về phía giữa trang nên khối trích yếu lệch phải so với khối tên cơ quan, mép phải chạm đường thẳng đứng của chữ "CỘNG". Bạn: "tít này gọn gàng hơn, thường tối đa 3-4 dòng", "không xuống dòng cưỡng bức mà để xuống dòng tự nhiên", "rộng trái phải mỗi bên 0,5-1 cm", "cho thật cân đối với khối UBND tỉnh Lào Cai".
- Cách đúng: trích yếu là MỘT đoạn liền, khoảng trắng thường, để tự xuống dòng; tối đa 3-4 dòng (dài hơn thì rút gọn câu chữ, vẫn viết đủ tên, không viết tắt); tâm khối trích yếu trùng tâm khối tên cơ quan; dòng dài nhất rộng hơn khối tên cơ quan mỗi bên 0,5-1 cm; mép phải cách đường thẳng đứng của chữ "CỘNG" tối thiểu khoảng 0,2 cm, không chạm; dòng cuối không rớt riêng một chữ. Chỉnh bằng bề rộng ô (lưới bảng, `scripts/noi_o_trich_yeu.py`), không chỉnh bằng xuống dòng tay; cách lề trái đoạn âm dùng trước ngày 19/11/2026 là lịch sử — Word cắt chữ khi xuất PDF (L018, R30).
- Ví dụ: công văn giải quyết đề nghị cấp giấy chứng nhận huấn luyện kỹ thuật an toàn vật liệu nổ công nghiệp (10/11/2026): "V/v giải quyết đề nghị cấp giấy chứng / nhận huấn luyện kỹ thuật an toàn vật / liệu nổ công nghiệp" — 3 dòng tự xuống; lưới bảng đầu trang 3119 + 236 + 5820 twip thêm cột 283 twip cho ô V/v, lề trái đoạn -18,2 pt, lề phải +8 pt; đo được lệch tâm 0 pt, rộng hơn khối tên cơ quan 0,96 cm mỗi bên, cách chữ "CỘNG" 0,42 cm.
- Máy kiểm: R27 trong `qa_rules.py` (FAIL khi tách nhiều đoạn hoặc có U+00A0; WARN khi dài quá 140 ký tự), file lỗi `tests/fail/r27-trich-yeu-tach-nhieu-doan.docx`; `scripts/do_trich_yeu.py <file>.docx` đo trên bản dựng PDF số dòng, lệch tâm, khoảng cách tới chữ "CỘNG", dòng cuối (mã thoát 1 khi không đạt); thẻ `<w:br/>` trong ô V/v đã có HDR-BR.

### L016 — 17/11/2026 — File từ 2 trang trở lên không đánh số trang
- Lỗi: Bản nhận xét hội đồng 8 trang và bài đọc 3 trang giao cho Bạn không có số trang.
- Cách đúng: Bạn chốt 17/11/2026 — luôn đánh số trang với file từ 2 trang trở lên (văn bản, phiếu, bản nhận xét, bài đọc, phụ lục). Theo Nghị định 30/2020/NĐ-CP: chữ số Ả Rập, cỡ 13, kiểu chữ đứng, canh giữa trong phần lề trên, không hiển thị số ở trang thứ nhất. File 1 trang không đánh.
- Ví dụ: `python3 scripts/them_so_trang.py "2026.11.16. Bản nhận xét ....docx"` → "8 trang, đã thêm số trang (lề trên, canh giữa, ẩn trang 1)".
- Máy kiểm: `scripts/them_so_trang.py --check <file.docx>` (dựng PDF đếm trang, trả mã 1 khi file từ 2 trang trở lên chưa có trường PAGE ở đầu hoặc chân trang); chạy không kèm `--check` để tự thêm.

### L017 — 19/11/2026 — Khối Kính gửi nhiều nơi nhận không dựng khung, lệch cột, cơ quan đầu cùng dòng "Kính gửi:"
- Lỗi: công văn gửi ba cơ quan dựng trên mẫu công văn gửi một nơi; khối Kính gửi tự dựng bằng bảng hẹp căn giữa, đổi qua lại ba kiểu (cơ quan đầu cùng dòng "Kính gửi:"; bảng một cột lùi lề), cả khối lệch phải, "Kính gửi:" lệch với các cơ quan nhận. Bạn: "trình bày sai quy tắc", "nhiều cơ quan nhận thì phải xuống 1 dòng so với Kính gửi", rồi tự sửa tay và gửi lại bản chuẩn: "khối ô Kính gửi cần tạo khung thế này".
- Cách đúng: gửi từ hai cơ quan trở lên thì dựng KHUNG bảng 2 cột không viền, rộng hết phần thân (cột trái : cột phải khoảng 3369 : 5919 twip — tỷ lệ bản 19/11/2026, lịch sử; từ 02/12/2026 dùng 3681 : 5409 theo L022); hàng 1 ô trái "Kính gửi:" căn phải, ô phải trống; từ hàng 2 ô trái trống, ô phải mỗi cơ quan một hàng "- A;" … "- Z.", căn trái. Cơ quan đầu tiên vì thế thấp hơn "Kính gửi:" một dòng, các gạch đầu dòng thẳng cột ngay sau dấu hai chấm. Không xếp bằng đoạn rời, tab, lề treo, bảng một cột; không thu hẹp bảng rồi căn giữa. Gửi một cơ quan vẫn một dòng căn giữa (R16).
- Ví dụ: `examples/sct/cong-van-xin-y-kien-du-thao-vbqppl-bo-nganh.docx`, `examples/sct/cong-van-don-doc-tien-do-ha-tang-ccn-bao-cao-hang-tuan.docx` (khung đúng kiểu này); dòng nội dung `[K]Kính gửi: A; B; C.` → `build_vb.py` tự dựng khung kể cả khi mẫu chỉ có đoạn "Kính gửi".
- Máy kiểm: R29 trong `qa_rules.py` (WARN, văn bản ký hiệu của Sở), file lỗi `tests/fail/r29-kinh-gui-nhieu-noi-cung-dong.docx`; `build_vb.py` hàm `khung_kinh_gui()`.

### L018 — 19/11/2026 — Nới trích yếu bằng lề đoạn âm, Word cắt chữ hai bên khi xuất PDF
- Lỗi: để trích yếu công văn gọn 3 dòng, đặt lề trái và lề phải âm (-0,6 cm) cho đoạn "V/v" trong ô bảng đầu trang. Bản dựng kiểm tra trong phiên (LibreOffice) đủ chữ, nhưng khi Phó Giám đốc chuyển PDF bằng Word thì khối trích yếu bị che mất chữ hai bên. Bạn: "khối tiêu đề khi chuyển sang pdf bên máy anh Chiến lại bị che mất 2 bên".
- Cách đúng: không dùng lề đoạn âm ở bất kỳ đoạn nào trong bảng đầu trang (cách "lề trái đoạn âm" ghi ở L015 là lịch sử, trước ngày 19/11/2026). Muốn trích yếu rộng hơn khối tên cơ quan thì nới chính ô bằng lưới bảng, cân hai bên: thêm một cột lưới hẹp bên trái và một cột bên phải cột tên cơ quan, ô "V/v" gộp cả ba cột, các ô phía trên gộp cột trái và lùi đoạn dương đúng bằng bề rộng cột thêm để chữ đứng nguyên chỗ; lề đoạn trích yếu bằng 0. Bản dựng LibreOffice đạt không bảo đảm Word xuất PDF đúng — chữ phải nằm trọn trong ô.
- Ví dụ: `python3 scripts/noi_o_trich_yeu.py "<file>.docx" --them 300` rồi `python3 scripts/do_trich_yeu.py "<file>.docx"`: 3 dòng, lệch tâm 0 pt, cách chữ "CỘNG" 0,21 cm, không còn lề âm.
- Máy kiểm: R30 trong `qa_rules.py` (FAIL khi bảng đầu trang có lề đoạn âm), file lỗi `tests/fail/r30-trich-yeu-le-am.docx`; `scripts/noi_o_trich_yeu.py --check`.

### L019 — 01/12/2026 — Bài tham gia ý kiến ghi "Kính gửi" nhầm đơn vị: gửi người chuyển dự thảo thay vì đơn vị soạn dự thảo
- Lỗi: nhận 02 dự thảo báo cáo do trưởng một phòng chuyển qua Zalo kèm đề nghị rà soát, dựng luôn bài tham gia ý kiến "Kính gửi" phòng của người chuyển, câu mở đầu "Thực hiện đề nghị của Phòng …". Dự thảo thực tế do Văn phòng Sở soạn (dòng Lưu ghi "VT, VP (tên chuyên viên)", thông tin tệp ghi người lưu sau cùng là chuyên viên Văn phòng). Bạn phải hỏi lại "báo cáo ban đầu là Văn phòng làm hay phòng kia làm" rồi yêu cầu dựng lại.
- Cách đúng: trước khi dựng bài tham gia ý kiến đối với một dự thảo, xác định đơn vị SOẠN dự thảo bằng ba dấu hiệu, theo thứ tự: (1) dòng Lưu ở khối Nơi nhận của dự thảo (ký hiệu đơn vị và tên chuyên viên); (2) ký hiệu văn bản (SCT-VP, SCT-KH, BC/ĐU…); (3) thông tin tệp `docProps/core.xml` (`cp:lastModifiedBy`). "Kính gửi" ghi đơn vị soạn dự thảo; người chuyển dự thảo qua Zalo, thư không mặc nhiên là nơi nhận. Ba dấu hiệu không đủ rõ hoặc mâu thuẫn với người chuyển thì hỏi Bạn MỘT câu trước khi dựng.
- Ví dụ: dự thảo báo cáo kiểm điểm tập thể, Lưu "VT, VP (…)" → "Kính gửi: Văn phòng Sở", mở đầu "Sau khi rà soát dự thảo …", kết "đề nghị Văn phòng Sở xem xét, tổng hợp./.".
- Máy kiểm: không (loại N — phải đọc dự thảo gốc để đối chiếu); bước kiểm tay ghi tại `reference/the-thuc-van-phong.md` mục công văn nội bộ Phòng.

### L020 — 01/12/2026 — Tiêu đề "Phần" viết liền một dòng như đoạn thân, không theo Phụ lục I Nghị định 30
- Lỗi: báo cáo bố cục theo phần ghi "PHẦN THỨ NHẤT. <TIÊU ĐỀ>" liền một đoạn, căn đều hai bên, lùi đầu dòng như đoạn thân, số thứ tự viết bằng chữ; khi rà soát bản người dùng gửi đã không phát hiện.
- Cách đúng: theo điểm đ khoản 5 Mục II Phần I Phụ lục I Nghị định 30/2020/NĐ-CP — từ "Phần" và số thứ tự La Mã ("Phần I", "Phần II") đứng riêng một dòng, canh giữa, chữ in thường, đứng, đậm; tiêu đề của phần ở dòng ngay dưới, canh giữa, chữ in hoa, đứng, đậm; không lùi đầu dòng. Văn bản khác dẫn chiếu cũng ghi "Phần I", "Phần II". Áp dụng tương tự cho "Chương".
- Ví dụ: "Phần I" (dòng 1) / "THÔNG TIN PHỤC VỤ CÔNG TÁC KIỂM TRA…" (dòng 2), cả hai canh giữa, đậm.
- Máy kiểm: chưa có (loại N); khi rà file người dùng gửi phải soi các đoạn mở đầu bằng "PHẦN", "CHƯƠNG".

### L021 — 01/12/2026 — Khối ký nhảy sang trang sau khi mở bằng Word vì bản dựng "vừa khít" trang
- Lỗi: công văn trả lời kiến nghị doanh nghiệp được rút từng dòng cho tới khi bản dựng kiểm tra (LibreOffice) vừa đúng 2 trang rồi giao; Bạn mở bằng Word thì khối Nơi nhận - ký nhảy sang trang 3. Trong một ngày lặp lại nhiều lần (tên người ký rớt riêng, khối ký sang trang trắng). Bạn: "sao khối ký lại nhảy trang, hôm nay mắc lỗi này mấy lần rồi".
- Cách đúng: (1) Word và LibreOffice ngắt dòng lệch nhau vài dòng mỗi trang, nên trang có khối ký phải còn DƯ tối thiểu 3 dòng nhân số trang tính đến trang ký (văn bản 2 trang: 6 dòng) dưới tên người ký trên bản dựng kiểm tra — mức 3-4 dòng đã không đủ vì đề mục nằm cuối trang trước bị Word đẩy sang, kéo theo cả trang sau; dư ít hơn thì rút thân hoặc dồn trang (rút cả ở trang trước để đề mục và đoạn đầu mục dồn lên), không giao bản vừa khít. (2) Luôn khóa khối ký: hàng bảng Nơi nhận - ký `cantSplit`, các đoạn trong bảng ký `keepNext`, CHỈ câu kết và dòng trống trước bảng ký `keepNext` để nếu tràn thì câu kết đi cùng khối ký, không rớt riêng tên người ký. Không khóa dài hơn: lần sửa đầu trong ngày khóa cả đề mục cuối, các gạch đầu dòng và câu kết thành một chuỗi, Word đẩy nguyên mục cuối sang trang 3 và để trống nửa trang 2 (Bạn: "vẫn lỗi, cuối trang 2 đầu trang 3 trống 1 khoảng quá lớn"). (3) Không co ô ký, không bỏ dòng trống của ô ký để ép vừa trang (checklist dòng 5). Ngoại lệ của quy ước "keepNext chỉ cho đề mục" (Nhóm H): riêng câu kết và dòng trống trước khối ký.
- Ví dụ: `python3 scripts/giu_khoi_ky.py "<file>.docx"` → "khóa khối ký: thêm 19 thuộc tính", "khối ký ở trang 2/2, dư 4.0 dòng … ĐẠT"; bản vừa khít in "[KHÔNG ĐẠT] trang ký chỉ dư 0.7 dòng (tối thiểu 3)".
- Máy kiểm: `scripts/giu_khoi_ky.py` (`--check` chỉ đo; mã thoát 1 khi gãy trang, đứng một mình đầu trang hoặc dư dưới mức); `kiem_tra_truoc_khi_giao.py --tu-sua` tự khóa và in mục 4, mã `[FAIL KHOIKY]` làm kết quả FAIL.

### L022 — 02/12/2026 — Khối Kính gửi của công văn cấp UBND tỉnh dựng tay: giữ kiểu dấu cách của mẫu cũ, rồi tự chế bảng một cột
- Lỗi: dự thảo công văn của Ủy ban nhân dân tỉnh (gửi Sở Công Thương và Sở Tư pháp) dựng trên mẫu `examples/ubnd/cong-van-ubnd-tinh-chi-dao.docx` — mẫu cũ xếp "Kính gửi:" và danh sách cơ quan trong cùng một ô, căn bằng dấu cách; Claude chỉ thay chữ nên khối lệch; khi Bạn nhắc "khối kính gửi chưa đứng, chưa cân đối" lại tự chế bảng MỘT cột hẹp căn giữa, các cơ quan lùi lề 1,6 cm. Bạn tự sửa tay rồi gửi lại: "ghi nhớ cách dựng khối kính gửi như thế này", "ghi nhớ vào plugin". R29 khi đó chỉ xét văn bản ký hiệu của Sở nên không báo.
- Cách đúng: khối Kính gửi nhiều nơi nhận của MỌI văn bản Sở dựng, kể cả văn bản cấp UBND tỉnh do Sở dự thảo, theo khung bản Bạn sửa tay 02/12/2026: bảng không viền (kiểu Table Grid, tắt hết đường viền) rộng bằng vùng chữ (khoảng 9.090 twip), 2 cột khoảng 3.681 : 5.409 twip; hàng 1: ô trái "Kính gửi:" căn PHẢI, ô phải trống; từ hàng 2: ô trái trống, ô phải mỗi cơ quan một hàng "- A;" … "- Z.", căn trái. "Kính gửi:" kết thúc đúng mép cột, các gạch đầu dòng thẳng hàng ngay dưới, cả khối cân giữa trang; dưới khối đúng một dòng trống. Không căn bằng dấu cách, tab, lề treo, bảng một cột; không dùng khối Kính gửi của mẫu cũ cấp UBND tỉnh làm khuôn. Văn bản dựng tay hoặc file Bạn gửi để sửa: chạy `scripts/dung_kinh_gui.py`, không tự viết code dựng khối.
- Ví dụ: `examples/ubnd/cong-van-ubnd-chap-thuan-dang-ky-xay-dung-vbqppl.docx` (bản Bạn sửa tay — mẫu vàng); `python3 scripts/dung_kinh_gui.py <file>.docx "Sở Công Thương; Sở Tư pháp."` → "Đã dựng khối Kính gửi 2 nơi nhận (khung 2 cột)".
- Máy kiểm: R29 mở rộng sang văn bản ký hiệu /UBND (WARN), file lỗi `tests/fail/r29b-kinh-gui-ubnd-bang-mot-cot.docx`; `build_vb.py` (dòng [K]) và `dung_kinh_gui.py` luôn thay bảng Kính gửi cũ bằng khung chuẩn, tỷ lệ cột 3681 : 9090.
