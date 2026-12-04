#!/usr/bin/env python3
"""Quét dữ kiện lỗi thời / quy ước cũ còn sót trong toàn bộ plugin.

Mỗi khi Bạn chốt một quy ước mới hoặc một dữ kiện đổi (ủy quyền mới, đổi chuyên viên,
đổi nơi nộp hồ sơ...), thêm MỘT mục vào danh sách RULES bên dưới; CI (validate-plugins.yml)
sẽ đỏ ở bất kỳ plugin nào còn dùng cách cũ.

    python3 scripts/check_facts.py            # quét, in vi phạm, exit 1 nếu có FAIL
    python3 scripts/check_facts.py --warn     # in cả WARN (không làm CI đỏ)
    python3 scripts/check_facts.py --list     # liệt kê các quy tắc đang áp dụng

Phạm vi quét: mọi file .md trong <plugin>/skills/<plugin>/ (SKILL.md, references, mau-van-ban,
checklists, INDEX), TRỪ CHANGELOG*, van-ban-goc/*.md (văn bản gốc), vi-du-thuc-te/ (lịch sử thật)
và các dòng chứa từ khóa lịch sử/ngoại lệ (xem ALLOW_LINE).

Cách viết một rule:
  {
    "id": "gp-ubnd-2867",           # mã ngắn, duy nhất
    "pattern": r"...",              # regex (Python, IGNORECASE), so khớp trên từng dòng (NFC)
    "why": "...",                   # vì sao sai, và cách ghi đúng
    "since": "2026-08-20",          # mốc dữ kiện đổi
    "level": "FAIL" | "WARN",
    "only": ["sd-vlncn-sct-vn"],    # (tùy chọn) chỉ quét các plugin này
    "skip": ["vbhc-vn"],            # (tùy chọn) bỏ qua các plugin này
    "skip_rel": ["references/07-vi-du-thuc-te.md"],  # (tùy chọn) bỏ qua các file này (đường dẫn trong skill)
  }
"""
import re
import sys
import unicodedata
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

# Dòng có các cụm này được coi là đang nói về LỊCH SỬ / ngoại lệ có chủ ý → không báo
ALLOW_LINE = re.compile(
    r"(đến 19/8/2026|trước 20/8/2026|đến hết 19/8|trước đây|lịch sử|cũ\)|\(cũ\)|đã bãi bỏ|"
    r"không sửa lại|giữ nguyên lịch sử|không dùng|KHÔNG ghi|không ghi|cấm|CẤM|sai:|SAI|"
    r"→ đúng|-> đúng|thay vì|đã sửa|đã thay|từng ghi|trước 10/7/2026|đến 14/7/2026|"
    r"quy ước cố định|check_facts|ghi nhầm|trích luật|nguyên văn\)|theo luật|nguồn ghi|cách gọi|NQ 34 \(12/2025\)|"
    r"không \"giai đoạn|vụ (QĐ )?5116|bị bác|bôi đỏ|KHÔNG viết|Không cài|không cài)",
    re.I,
)

RULES = [
    {
        "id": "so-khong-ket-luan-phu-hop-chien-luoc-hoa-chat",
        # Bạn chốt 04/12/2026 theo ý kiến chuyên viên Loan: sự phù hợp của dự án hóa chất với Chiến lược do cơ quan chấp thuận
        # chủ trương đầu tư xem xét (khoản 4 Điều 9 NĐ 25/2026; khoản 3 Điều 14 lấy ý kiến Bộ) — hc-sct-vn ref 19 mục 6.1, sổ lỗi L002.
        "pattern": r"(lấy ý kiến Bộ Công Thương[^\n]{0,120}khoản 3 Điều 2\b|khoản 3 Điều 2[^\n]{0,40}726/QĐ-TTg|Sở Công Thương (?:nhất trí|thống nhất)[^\n]{0,100}phù hợp[^\n]{0,60}Chiến lược)",
        "why": "Sở không kết luận sự phù hợp của dự án hóa chất với Chiến lược; căn cứ lấy ý kiến Bộ là khoản 3 Điều 14 NĐ 25/2026, không phải khoản 3 Điều 2 QĐ 726 (hc-sct-vn ref 19 mục 6.1).",
        "since": "2026-12-04",
        "level": "WARN",
        "skip_rel": ["CHANGELOG.md", "references/so-loi-tu-ghi.md"],
    },
    {
        "id": "vo-lao-nha-dau-tu-tap-doan-chau-giang",
        # GCN ĐKĐT điều chỉnh lần 01 KCN Võ Lao (mã 1708417038) ngày 01/12/2026 của BQL KKT: nhà đầu tư là Công ty Cổ phần
        # Tập đoàn Châu Giang (QĐ 2463 cấp cho Công ty Cổ phần Đầu tư Châu Giang); tiến độ không chia giai đoạn — kccn ref 15 mục V-ter.
        "pattern": r"^(?!.*(?:Tập đoàn Châu Giang|lịch sử)).*[Hh]ạ tầng Châu Giang",
        "why": "Nhà đầu tư KCN Võ Lao là Công ty Cổ phần Tập đoàn Châu Giang (GCN ĐKĐT điều chỉnh 01/12/2026, kccn-sct-vn ref 15 mục V-ter).",
        "since": "2026-12-01",
        "level": "WARN",
        "skip_rel": ["CHANGELOG.md"],
    },
    {
        "id": "phu-thinh-1-da-co-gpmt",
        # GPMT 4421/GPMT-UBND ngày 27/11/2026 cấp hạ tầng CCN Phú Thịnh 1 (kccn-sct-vn ref 61, Bạn gửi bản ký số 29/11/2026).
        "pattern": r"^(?!.*(?:4421/GPMT|lịch sử|không viết|không còn viết|trước 27/11/2026)).*Phú Thịnh 1[^\n]{0,150}(?:đang trình|chưa có) (?:ĐTM|GPMT|giấy phép môi trường)",
        "why": "Từ 27/11/2026 CCN Phú Thịnh 1 đã có Giấy phép môi trường 4421/GPMT-UBND (kccn-sct-vn ref 61).",
        "since": "2026-11-27",
        "level": "WARN",
    },
    {
        "id": "nd-45-2022-moi-truong-thay-boi-nd-412-2026",
        # NĐ 412/2026/NĐ-CP ngày 14/11/2026 (hiệu lực từ ngày ký) thay NĐ 45/2022/NĐ-CP (k2 Đ86); đối chiếu bản gốc 27/11/2026
        # (xp-sct-vn/van-ban-goc/moi-truong/2026.11.14-412...txt): Sở Công Thương không có chức danh xử phạt (Đ72), không lập biên bản (Đ80 k2).
        "pattern": r"^(?!.*(?:412/2026|lịch sử|hết hiệu lực|trước 14/11/2026)).*(?:NĐ|Nghị định số|Nghị định) 45/2022",
        "why": "Từ 14/11/2026 xử phạt môi trường theo NĐ 412/2026/NĐ-CP (thay NĐ 45/2022); Sở Công Thương không có thẩm quyền xử phạt, lập biên bản môi trường — xp-sct-vn ref 09 mục E.",
        "since": "2026-11-14",
        "level": "WARN",
    },
    {
        "id": "thuvienphapluat-khong-dung-webfetch",
        # Bạn chốt 27/11/2026 (quy trình chạy được 26/11/2026): WebFetch bị chặn ở thuvienphapluat.vn; toàn văn văn bản QPPL
        # ngoài kho lấy TỰ ĐỘNG qua Claude in Chrome (get_page_text + javascript_tool), khối "Lấy toàn văn…" ở đầu SKILL.md mọi plugin.
        "pattern": r"^(?!.*(?:bị chặn|không dùng|không thử|lịch sử)).*WebFetch[^\n]{0,80}thuvienphapluat",
        "why": "WebFetch bị chặn ở thuvienphapluat.vn; lấy toàn văn qua Claude in Chrome theo khối 'Lấy toàn văn văn bản quy phạm pháp luật từ thuvienphapluat.vn' (Bạn chốt 27/11/2026).",
        "since": "2026-11-27",
        "level": "WARN",
    },
    {
        "id": "dkdn-khong-con-so-ke-hoach-va-dau-tu",
        "pattern": r"[Gg]iấy chứng nhận đăng ký doanh nghiệp(?![^\n]*Sở Tài chính)[^\n]{0,160}Sở Kế hoạch và Đầu tư",
        "why": ("Từ 2025 Giấy chứng nhận đăng ký doanh nghiệp do Phòng Doanh nghiệp và Đăng ký kinh doanh "
                "- Sở Tài chính cấp. Trong mẫu và hướng dẫn chỉ ghi cơ quan in trên chính bản được viện dẫn; "
                "không để 'Sở Kế hoạch và Đầu tư' làm cách ghi mặc định (anti-error 38 sd-vlncn-sct-vn)."),
        "since": "2025-03-01",
        "level": "WARN",
        "skip_rel": ["references/07-vi-du-thuc-te.md", "references/so-loi-tu-ghi.md",
                     "references/11-anti-error.md"],
    },
    {
        "id": "tb-279-vptu-khong-phai-tb-bcd",
        # Vụ 12/11/2026 (kccn-sct-vn ref 56): Báo cáo 727/BC-TGV ghi "Thông báo số 279-TB/BCĐ ngày 12/10/2026"; bản gốc và
        # QĐ 4093/QĐ-UBND ghi 279-TB/VPTU (Văn phòng Tỉnh ủy, kết luận Trưởng BCĐ GPMB các dự án trọng điểm).
        "pattern": r"^(?!.*(?:lịch sử|BC 727 ghi|727/BC-TGV ghi)).*279-TB/BCĐ",
        "why": "Thông báo kết luận GPMB đường sắt ngày 12/10/2026 là số 279-TB/VPTU của Văn phòng Tỉnh ủy, không phải 279-TB/BCĐ (kccn-sct-vn ref 56).",
        "since": "2026-11-12",
        "level": "FAIL",
    },
    {
        "id": "ha-tang-khu-ban-qua-chu-dau-tu-ban-qlda-dtxd-tinh",
        # Vụ 12/11/2026 (kccn-sct-vn ref 56, sổ lỗi L002): chủ đầu tư dự án san gạt MB + HTKT Khu Bản Qua, SX1-SX2, Khu Thống Nhất
        # là Ban QLDA ĐTXD tỉnh (727/BC-TGV); Ban Quản lý Khu kinh tế chỉ giới thiệu địa điểm, hướng dẫn thủ tục cho doanh nghiệp.
        "pattern": r"^(?!.*(?:lịch sử|sai|L002)).*(?:Ban Quản lý Khu kinh tế|BQL KKT)[^.;]{0,40}(?:hoàn thành|đầu tư)[^.;]{0,30}hạ tầng (?:kỹ thuật )?Khu Bản Qua",
        "why": "Hạ tầng tiếp nhận cơ sở di dời tại Khu Bản Qua do Ban Quản lý dự án đầu tư xây dựng tỉnh làm chủ đầu tư, không giao Ban Quản lý Khu kinh tế (kccn-sct-vn ref 56).",
        "since": "2026-11-12",
        "level": "FAIL",
    },
    {
        "id": "vb-9514-ubnd-kt-ngay-18-9",
        # Vụ 10/11/2026 (kccn-sct-vn ref 45, 54): ngày VB 9514/UBND-KT chép theo văn bản của UBND phường Yên Bái ("14/9/2026")
        # thay vì sổ văn bản đến. Đúng: 18/9/2026 (khớp dãy số UBND tỉnh 9507–9554 cùng ngày 18/9/2026).
        "pattern": r"9514/UBND-KT[^.;]{0,20}14/9",
        "why": "VB 9514/UBND-KT (Đề án di dời CCN Đầm Hồng) ban hành ngày 18/9/2026; văn bản của phường ghi nhầm 14/9 (kccn-sct-vn ref 45).",
        "since": "2026-11-10",
        "level": "FAIL",
    },
    {
        "id": "quy-che-lam-viec-tinh-uy-02-qc-tu-da-thay",
        # Vụ 27/11/2026 (kccn-sct-vn ref 60, L004): Tờ trình -TTr/ĐU xin chủ trương thành lập CCN Tân Hợp, Bản Phiệt 1 dẫn Quy chế
        # 02-QC/TU ngày 24/10/2025 và 01-QC/TU ngày 18/7/2025 theo mẫu cũ; hiện hành là 19-QC/TU ngày 15/10/2026 và 05-QC/ĐU ngày 12/01/2026.
        "pattern": r"^(?!.*(?:lịch sử|19-QC/TU|L004|quy-che-lam-viec)).*(?:Quy chế(?: số)? 02-QC/TU|01-QC/TU ngày 18/7/2025)",
        "why": "Quy chế làm việc hiện hành: 19-QC/TU ngày 15/10/2026 của Tỉnh ủy và 05-QC/ĐU ngày 12/01/2026 của Đảng ủy UBND tỉnh (kccn-sct-vn ref 60).",
        "since": "2026-11-27",
        "level": "FAIL",
    },
    {
        "id": "quy-che-19-qc-tu-sai-nam",
        # Phiếu trình kèm QĐ 4291 ghi nhầm "19-QC/TU ngày 15/10/2025"; đúng là 15/10/2026 (Văn phòng UBND tỉnh xác nhận 27/11/2026).
        "pattern": r"^(?!.*(?:nhầm|lịch sử|L004|sai-nam)).*19-QC/TU ngày 15/10/2025",
        "why": "Quy chế 19-QC/TU ban hành ngày 15/10/2026, không phải 2025 (kccn-sct-vn ref 60).",
        "since": "2026-11-27",
        "level": "FAIL",
    },
    {
        "id": "quy-che-19-qc-tu-da-co-ban-goc",
        # Bạn gửi bản gốc Quy chế 19-QC/TU (bản quét 52 trang) ngày 02/12/2026; lưu kccn-sct-vn van-ban-goc + bản chữ OCR, bảng thẩm quyền
        # ref 67. Trước đó dacn ref 18 ghi "dẫn lại từ Phiếu trình, chưa có bản gốc" (lịch sử).
        "pattern": r"^(?!.*(?:lịch sử|đã đối chiếu)).*(?:chưa có bản gốc(?: Quy chế)?[^\n]{0,30}19-QC/TU|19-QC/TU[^\n]{0,60}chưa có bản gốc)",
        "why": "Đã có bản gốc Quy chế 19-QC/TU ngày 15/10/2026 trong kccn-sct-vn van-ban-goc (bản chữ .txt) — tra ref 67, không ghi 'chưa có bản gốc'.",
        "since": "2026-12-02",
        "level": "FAIL",
        "skip_rel": ["CHANGELOG.md"],
    },
    {
        "id": "khoan-4-dieu-32-nd32-da-thay-boi-nd303",
        # Vụ 13/11/2026 (kccn-sct-vn ref 45): dẫn khoản 4 Điều 32 NĐ 32/2024 với câu "cụm hình thành trước QĐ 105/2009/QĐ-TTg, không có
        # chủ đầu tư hạ tầng" làm căn cứ thẩm định Đề án di dời CCN Đầm Hồng. Điểm c khoản 16 Điều 1 NĐ 303/2026 (hiệu lực 15/9/2026)
        # đã thay toàn bộ khoản 4, câu đó không còn.
        "pattern": r"^(?!.*(?:303/2026|lịch sử|trước 15/9/2026|đã bị thay|không dẫn nữa)).*khoản 4\s+Điều 32[^.]{0,120}105/2009",
        "why": "Khoản 4 Điều 32 NĐ 32/2024 đã được thay bởi điểm c khoản 16 Điều 1 NĐ 303/2026 từ 15/9/2026; câu về cụm hình thành trước QĐ 105/2009 không còn (kccn-sct-vn ref 45).",
        "since": "2026-11-13",
        "level": "FAIL",
    },
    {
        "id": "nd151-dieu-5-9-10-het-hieu-luc",
        # Vụ 18/11/2026 (kccn-sct-vn ref 45 mục 16): Đề án di dời CCN Đầm Hồng dẫn điểm b, d khoản 1 Điều 5; khoản 2 Điều 10; điểm a
        # khoản 1 Điều 9 NĐ 151/2025 làm căn cứ thẩm quyền thu hồi đất. Các điều này hết hiệu lực từ 31/01/2026 (điểm đ khoản 3 Điều 16
        # NĐ 49/2026); căn cứ hiện hành: khoản 1 Điều 14 NĐ 49/2026, Điều 3 QĐ 40/2026/QĐ-UBND, Điều 83 Luật Đất đai.
        "pattern": r"^(?!.*(?:hết hiệu lực|lịch sử|trước 31/01/2026|[Tt]ừng|căn cứ trước đây|KHÔNG dẫn|không dẫn)).*(?:Điều 10|điểm [a-h] khoản 1 Điều 5|điểm [a-h] khoản 1 Điều 9)\s+(?:của\s+)?(?:Nghị định số|NĐ)\s*151/2025",
        "why": "Điều 5 (trừ điểm i k1, điểm g k2, điểm d k5), Điều 9 (trừ k3, điểm i, m k4), Điều 10 NĐ 151/2025 hết hiệu lực từ 31/01/2026 (điểm đ khoản 3 Điều 16 NĐ 49/2026); dẫn khoản 1 Điều 14 NĐ 49/2026 và Điều 3 QĐ 40/2026/QĐ-UBND (dat-dai-sct-vn ref 02, 13; kccn-sct-vn ref 45).",
        "since": "2026-11-18",
        "level": "FAIL",
    },
    {
        "id": "giay-phep-ruou-khong-thuc-hien-nq-66-18",
        # Vụ 07/11/2026 (attp-sct-vn ref 07 mục 0): Hải quan đòi Giấy phép phân phối rượu khi nhập rượu 53 độ; NQ 66.18/2026/NQ-CP
        # (01/7/2026 - 28/02/2027) không thực hiện thủ tục cấp Giấy phép phân phối, bán buôn, bán lẻ rượu (khoản B Tiểu mục 3.1
        # Mục 3 Phụ lục I.2). Không hướng dẫn doanh nghiệp xin, nộp hồ sơ các giấy phép này mà không nhắc NQ 66.18.
        "pattern": r"^(?!.*(?:66\.18|lịch sử|[Kk]hông thực hiện|KHÔNG thực hiện|trước ngày|trước 01/7/2026)).*(?:cấp|nộp hồ sơ|xin)[^.]{0,40}Giấy phép (?:phân phối|bán buôn|bán lẻ) rượu",
        "why": "Từ 01/7/2026 đến hết 28/02/2027 không thực hiện thủ tục cấp Giấy phép phân phối, bán buôn, bán lẻ rượu (NQ 66.18/2026/NQ-CP, attp-sct-vn ref 07 mục 0).",
        "since": "2026-11-07",
        "level": "FAIL",
    },
    {
        "id": "stc-sxkd-quy-iv-khong-phai-gtsxcn",
        # dacn-sct-vn ref 17 (03/11/2026): 7.358,80 tỷ là tổng QIV của 202 đơn vị công nghiệp + 02 công trình do xã báo cáo
        # (Sở Tài chính tổng hợp) — doanh thu/giá trị giá hiện hành, chỉ phủ ≈ 1/3 ngành; không gọi là GTSXCN quý IV của tỉnh.
        "pattern": r"^(?!.*(?:lịch sử|không|KHÔNG|danh sách|đơn vị|xã)).*(?:GTSXCN|[Gg]iá trị sản xuất công nghiệp)[^.]{0,40}quý IV[^.]{0,40}7\.358",
        "why": "7.358,80 tỷ là tổng QIV của danh sách đơn vị công nghiệp xã báo cáo (Sở Tài chính tổng hợp 26/10/2026), không phải GTSXCN quý IV của tỉnh (dacn-sct-vn ref 17).",
        "since": "2026-11-03",
        "level": "FAIL",
    },
    {
        "id": "phu-bieu-sxcn-nha-may-gia-tri-nam",
        # Trưởng phòng QLCN góp ý 01/11/2026 (dacn-sct-vn ref 16): cột giá trị SXCN của Phụ biểu khởi công, khánh thành là giá trị
        # một năm khi hoạt động ổn định; không dùng phần đóng góp năm 2026 chia 1,368 (axit điện tử Đức Giang 658, DCP 79...).
        "pattern": r"^(?!.*(?:lịch sử|[Bb]ỏ|năm 2026|LỊCH SỬ)).*(?:axit điện tử|Đức Giang).*\b658\b",
        "why": "SXCN axit điện tử Đức Giang trong Phụ biểu là giá trị năm khi hoạt động ổn định (1.320 tỷ, ref 16 dacn-sct-vn); 658 là phần đóng góp năm 2026 đã bỏ.",
        "since": "2026-11-01",
        "level": "FAIL",
    },
    {
        "id": "dong-pho-moi-di-doi-khong-phai-ccn-bat-xat",
        # Bạn chỉ ra 28/10/2026 (kccn-sct-vn sổ lỗi L002): nơi tiếp nhận di dời KCN Đông Phố Mới là Khu san gạt MB + HTKT Khu Bản Qua
        # (95 ha) và Lô SX1, SX2 Kim Thành - Bản Vược (ref 17), không phải CCN Bát Xát (76 ha, mới là quy hoạch).
        "pattern": r"^(?!.*(?:lịch sử|sai|L002)).*Đông Phố Mới.*(?:Cụm công nghiệp|CCN) Bát Xát|^(?!.*(?:lịch sử|sai|L002)).*(?:Cụm công nghiệp|CCN) Bát Xát.*Đông Phố Mới",
        "why": "Di dời KCN Đông Phố Mới về Khu Bản Qua (dự án san gạt mặt bằng, HTKT 95 ha) và Lô SX1, SX2 Kim Thành - Bản Vược, không phải CCN Bát Xát (kccn-sct-vn sổ lỗi L002, ref 17).",
        "since": "2026-10-28",
        "level": "FAIL",
    },
    {
        "id": "kcn-dang-hoat-dong-thieu-khu",
        # Bạn chỉ ra 28/10/2026 (kccn-sct-vn sổ lỗi L001): bài phát biểu BCH liệt kê KCN đang hoạt động thiếu Bắc Duyên Hải, Âu Lâu.
        # 07 KCN đang hoạt động: Tằng Loỏng, Đông Phố Mới, Bắc Duyên Hải, Phía Nam, Âu Lâu, Minh Quân, Trấn Yên
        # (Bạn chốt 26/11/2026 chuyển Trấn Yên từ nhóm đang GPMB sang nhóm đang hoạt động; trước đó 06 khu — lịch sử).
        "pattern": r"^(?!.*lịch sử)(?=.*[Kk]hu công nghiệp đang hoạt động:)(?!(?=.*Bắc Duyên Hải)(?=.*Âu Lâu)(?=.*Trấn Yên)).*",
        "why": "Danh sách 'khu công nghiệp đang hoạt động' phải đủ 07 khu: Tằng Loỏng, Đông Phố Mới, Bắc Duyên Hải, Phía Nam, Âu Lâu, Minh Quân, Trấn Yên (kccn-sct-vn sổ lỗi L001, Bạn chốt 26/11/2026).",
        "since": "2026-10-28",
        "level": "FAIL",
    },
    {
        "id": "qd-05-2025-da-thay-bang-qd-3628",
        # Bạn cung cấp 04/10/2026 (chuyển từ PR 115 ngày 18/10/2026): QĐ 3628/QĐ-UBND ngày 02/10/2026 ban hành Quy định CNNV, cơ cấu
        # tổ chức Sở (06 phòng, có Phòng Quản lý khoáng sản) dùng thay QĐ 05/2025/QĐ-UBND làm căn cứ chức năng Sở trong mọi văn bản
        # ký từ 02/10/2026. Bản gốc: sct-laocai-org-vn/.../van-ban-goc/2026.10.02-QD-3628-QD-UBND.pdf (+ .txt); tóm tắt ref 04.
        "pattern": r"^(?!.*(?:3628|lịch sử|trước 02/10/2026|ký trước|bị thay|đến 01/10/2026|đã ban hành\))).*05/2025/QĐ-UBND",
        "why": "Từ 02/10/2026 căn cứ chức năng Sở là QĐ 3628/QĐ-UBND ngày 02/10/2026 (sct-laocai-org-vn ref 04); QĐ 05/2025/QĐ-UBND chỉ còn ở văn bản ký trước đó — ghi kèm 'lịch sử' nếu cố ý nhắc.",
        "since": "2026-10-02",
        "level": "FAIL",
        "skip": ["vbhc-vn"],
    },
    {
        "id": "ubnd-viet-tat-noi-nhan-trong-mau",
        # Bạn chốt 04/10/2026 (PR 116, chuyển lên main 18/10/2026): khối Nơi nhận viết "UBND tỉnh (b/c)". Chỉ bắt dòng
        # Nơi nhận nhận biết chắc chắn — dòng "- …" có "(b/c)"/"(để b/c)"; thân văn bản, Kính gửi viết đầy đủ
        # "Ủy ban nhân dân" (checklist rà soát độc lập dòng 12, 17/10/2026) nên KHÔNG quét; phần căn cứ chờ Bạn chốt.
        # Chỉ nhắc (WARN) vì mẫu lấy từ văn bản đã ban hành; văn bản mới phải sạch (vbhc-vn R24).
        "pattern": r"^(?!.*lịch sử)\s*-\s*(?:Ủy|Uỷ) ban nhân dân tỉnh[^\n]{0,40}\((?:để )?b/c\)",
        "why": "Khối Nơi nhận viết 'UBND tỉnh (b/c)' — chữ đầy đủ chỉ ở đầu trang, khối ký và thân văn bản (vbhc-vn R24, Nhóm P9).",
        "since": "2026-10-04",
        "level": "WARN",
    },
    {
        "id": "qd-1894-dia-ban-uu-dai-thay-boi-qd-2167",
        # QĐ 2167/QĐ-UBND ngày 23/6/2026 (công bố địa bàn ưu đãi đầu tư cấp xã, căn cứ NĐ 96/2026/NĐ-CP) thay thế
        # QĐ 1894/QĐ-UBND ngày 07/11/2025 (Điều 3). kccn-sct-vn ref 47 (chuyển từ PR 127 ngày 18/10/2026).
        "pattern": r"^(?!.*(?:2167|lịch sử|thay thế|bị thay)).*1894/QĐ-UBND",
        "why": "QĐ 1894/QĐ-UBND ngày 07/11/2025 (địa bàn ưu đãi đầu tư) đã bị QĐ 2167/QĐ-UBND ngày 23/6/2026 thay thế; dòng nào nhắc QĐ 1894 phải nêu kèm QĐ 2167 (kccn-sct-vn ref 47).",
        "since": "2026-10-08",
        "level": "FAIL",
    },
    {
        "id": "ccn-xuan-ai-da-thanh-lap-qd-3865",
        # QĐ 3865/QĐ-UBND ngày 17/10/2026 thành lập CCN Xuân Ái (xã Xuân Ái, 75 ha, CĐT Công ty CP LAMSEN Industrial
        # Lào Cai) — Bạn gửi bản gốc 19/10/2026; kccn-sct-vn ref 48, van-ban-goc/2026.10.17-3865.QD.UBND-…pdf.
        # Bắt dòng còn ghi cụm Xuân Ái đang trình/chờ QĐ/chưa thành lập; "xã Xuân Ái" (địa danh) không tính.
        "pattern": r"^(?!.*(?:3865|lịch sử|ref 48)).*(?<!xã )Xuân Ái\b[^\n]{0,120}(?:chờ Quyết định|chờ QĐ|chưa có QĐ|đang trình|đã trình UBND|trình thành lập|chưa thành lập)",
        "why": "CCN Xuân Ái đã thành lập theo QĐ 3865/QĐ-UBND ngày 17/10/2026 (kccn-sct-vn ref 48); dòng nói 'đang trình/chờ QĐ' phải ghi kèm 'lịch sử' hoặc nêu QĐ 3865.",
        "since": "2026-10-17",
        "level": "FAIL",
        "only": ["kccn-sct-vn", "dacn-sct-vn", "bpb-sct-vn", "quy-hoach-ct-vn"],
    },
    {
        "id": "chi-gp-gcn-khong-gui-ban-giam-doc-so",
        # Bạn chốt 16/11/2026: bổ sung Nơi nhận "Ban Giám đốc Sở" cho mọi văn bản, trừ Giấy phép, Giấy chứng nhận của
        # thủ tục hành chính — thu hẹp quy tắc 13/10/2026 (mọi văn bản thủ tục hành chính không gửi, nay là lịch sử).
        # Bắt câu còn nói "văn bản thủ tục hành chính (…) không gửi Ban Giám đốc Sở" mà không giới hạn ở GP, GCN.
        "pattern": r"^(?!.*(?:lịch sử|Giấy phép|Giấy chứng nhận|GP/GCN|GP, GCN|16/11/2026|thu hẹp)).*(?:văn bản )?thủ tục hành chính[^\n]{0,60}không gửi (?:Ban )?(?:Giám đốc|GĐ) Sở",
        "why": "Từ 16/11/2026 chỉ Giấy phép, Giấy chứng nhận của thủ tục hành chính không gửi Ban Giám đốc Sở; công văn hoàn thiện, bổ sung, trả hồ sơ và mọi văn bản khác đều gửi (vbhc-vn R22, R28). Dòng nói về giai đoạn 13/10–16/11/2026 thì thêm chữ 'lịch sử'.",
        "since": "2026-11-16",
        "level": "FAIL",
    },
    {
        "id": "hc-nq19-tt26-thong-bao-nghiem-thu-khong-con-trong-ho-so",
        # NQ 19/2026/NQ-CP (29/4/2026) PL III C.II, C.III; PL I A.3: hồ sơ GCN có điều kiện, GP kiểm soát đặc biệt, GCN dịch vụ
        # tồn trữ KHÔNG còn Thông báo kết quả kiểm tra công tác nghiệm thu và Phiếu an toàn hóa chất (hc-sct-vn ref 18).
        "pattern": r"^(?!.*(?:đã bỏ|bỏ Thông báo|không còn|không đòi|không yêu cầu|NQ 19|Nghị quyết 19|xd-sct-vn|lịch sử)).*(thiếu|bắt buộc|phải có|thành phần hồ sơ)[^\n]{0,60}Thông báo kết quả kiểm tra công tác nghiệm thu",
        "why": "Từ 29/4/2026 Thông báo kết quả kiểm tra công tác nghiệm thu không còn là thành phần hồ sơ GCN/GP hóa chất (NQ 19/2026/NQ-CP; hc-sct-vn ref 18) — chỉ ghi kèm 'đã bỏ'/'lịch sử'.",
        "since": "2026-04-29",
        "level": "WARN",
        "only": ["hc-sct-vn"],
    },
    {
        "id": "hc-mau-tt01-da-thay-boi-tt26",
        # TT 26/2026/TT-BCT (29/5/2026) k10 Đ24 thay Mẫu 06a-c, 10a-c, 11a-c, PL IX TT 01 bằng Mẫu 04–13 Phần III; k3 Đ23 thay 01c, 03a, 03đ TT 02.
        # Tên mẫu bên trong bản TT 26 vẫn ghi "Mẫu 10c", "Mẫu 03a"… nên chỉ báo khi tên mẫu được gắn với TT 01/TT 02 hoặc Phụ lục VI/X/XI mà không nhắc TT 26.
        "pattern": r"^(?!.*(?:TT 26|Thông tư 26|26/2026|thay|đã xóa|lịch sử|cũ)).*(Mẫu 10[abc]|Mẫu 11[abc]|Mẫu 06[abc]|Mẫu 03a|Mẫu 03đ)\b[^\n]{0,40}(TT 01|TT 02|Thông tư 01|Thông tư 02|PL (?:VI|X|XI)\b|Phụ lục (?:VI|X|XI)\b)",
        "why": "Mẫu 06a-c, 10a-c, 11a-c, Phụ lục IX TT 01/2026 và Mẫu 01c, 03a, 03đ TT 02/2026 đã bị thay bằng Mẫu 01–13 Phần III Phụ lục TT 26/2026 từ 29/5/2026 (mau-ho-so/TT-26-2026/) — dẫn mẫu phải theo TT 26.",
        "since": "2026-05-29",
        "level": "WARN",
        "only": ["hc-sct-vn"],
        "skip_rel": ["references/18-nq-19-2026-tt-26-2026-cat-giam-phan-cap-tthc-hoa-chat.md"],
    },
    {
        "id": "hc-mien-tru-nguong-1-phan-tram",
        # NQ 19/2026 PL III C.V khoản 1, 5: ngưỡng miễn GCN/GP SX-KD và GCN tồn trữ với hóa chất có điều kiện, kiểm soát đặc biệt là ≤ 1 % (cũ < 0,1 %).
        "pattern": r"^(?!.*(?:cũ|NQ 19|hóa chất cấm|lịch sử|đã nâng)).*(có điều kiện|kiểm soát đặc biệt)[^\n]{0,80}(< ?0,1 ?%|dưới 0,1 ?%|nồng độ 0,1 ?%)",
        "why": "Ngưỡng miễn cấp GCN/GP SX-KD, GCN tồn trữ với hóa chất có điều kiện, kiểm soát đặc biệt là hàm lượng ≤ 1 % từ 29/4/2026 (NQ 19/2026; ref 09, 18); 0,1 % chỉ còn cho hóa chất cấm.",
        "since": "2026-04-29",
        "level": "WARN",
        "only": ["hc-sct-vn"],
        "skip_rel": ["references/18-nq-19-2026-tt-26-2026-cat-giam-phan-cap-tthc-hoa-chat.md"],
    },
    {
        "id": "khong-noi-chua-co-trong-goi",
        # Bạn chốt 09/10/2026 (vụ QCVN 01:2019/BCT): mọi văn bản gốc có trong DANH-MUC-VAN-BAN-GOC.csv / van-ban-goc/00-DANH-MUC-CHUNG.md
        # phải được mở toàn văn .txt; tài liệu plugin không được viết "chưa có trong gói", "tra mạng khi cần nguyên văn"…
        # (build_so_cai_van_ban_goc.py --check quét cả van-ban-goc/INDEX.md, 00-MUC-LUC.md mà rule này không tới).
        "pattern": r"(chưa có trong gói|không có trong gói|tra mạng[^\n]{0,40}nguyên văn|hỏi Bạn khi cần nguyên văn|không mở được toàn văn)",
        "why": "Trước khi nói văn bản chưa có phải tra van-ban-goc/00-DANH-MUC-CHUNG.md và chạy scripts/tim_van_ban.py; văn bản đã có thì mở bản .txt để trích. Câu đúng khi thật sự thiếu: 'chưa có bản gốc trong kho, Bạn nạp qua Hộp thư _inbox/'.",
        "since": "2026-10-09",
        "level": "FAIL",
    },
    {
        "id": "vo-lao-khoi-cong-thang-11-2026",
        # TB 173/TB-VPUBND ngày 01/10/2026 (kết luận Chủ tịch UBND tỉnh họp 29/9/2026): KCN Võ Lao khởi công trong tháng 11/2026
        # (xã bàn giao ≥ 20 ha tháng 10, ~100 ha cuối tháng 11). Nhận định "khởi công quý II/2027" (báo cáo BQL 9/2026) là lịch sử.
        "pattern": r"^(?!.*(?:lịch sử|173/TB|11/2026)).*Võ Lao[^\n]{0,80}khởi công[^\n]{0,20}quý II/2027",
        # Từ 01/12/2026: GCN ĐKĐT điều chỉnh lần 01 ghi khởi công từ Quý IV/2026 (kccn ref 15 mục V-ter).
        "why": "KCN Võ Lao khởi công từ Quý IV/2026 theo GCN ĐKĐT điều chỉnh lần 01 ngày 01/12/2026 (kccn-sct-vn ref 15 mục V-ter; mốc chỉ đạo tháng 11/2026 tại TB 173/TB-VPUBND); 'quý II/2027' chỉ ghi kèm 'lịch sử'.",
        "since": "2026-10-01",
        "level": "WARN",
    },
    {
        "id": "tt-11-2026-bct-thay-boi-tt-63",
        # TT 63/2026/TT-BCT ngày 30/9/2026 (CSDL thực phẩm, truy xuất nguồn gốc) thay thế TT 11/2026/TT-BCT ngày 27/02/2026
        # từ 15/11/2026 (khoản 2 Điều 19). Chỉ khớp ký hiệu TT-BCT — TT 11/2026/TT-BNNMT, TT-BXD là văn bản khác.
        "pattern": r"^(?!.*(?:63/2026|lịch sử)).*11/2026/TT-BCT",
        "why": "TT 11/2026/TT-BCT (truy xuất nguồn gốc thực phẩm) bị TT 63/2026/TT-BCT ngày 30/9/2026 thay thế từ 15/11/2026; dòng nào nhắc TT 11/2026/TT-BCT phải nêu kèm TT 63/2026 (attp-sct-vn ref 12).",
        "since": "2026-10-07",
        "level": "FAIL",
    },
    {
        "id": "pgd-thuan-ky-hoa-chat-vlncn-tu-17-11",
        # QĐ 7750/QĐ-SCT ngày 17/11/2026 (phân công BGĐ, thay QĐ 6320/QĐ-SCT ngày 06/10/2026; Bạn gửi bản gốc 25/11/2026):
        # hóa chất, vật liệu nổ công nghiệp, xây dựng chuyên ngành Công Thương về PGĐ Hoàng Văn Thuân; PGĐ Nguyễn Đình Chiến
        # vẫn phụ trách Phòng QLCN (CCN, ATTP, khuyến công, PCTT). Dòng nói PGĐ Chiến ký hóa chất, VLNCN phải là câu lịch sử
        # (05/10–16/11/2026) — có chữ "lịch sử" hoặc mốc "16/11/2026". HHNH, PCCC: QĐ 7750 không ghi đích danh; Bạn chốt 25/11/2026 chuyển
        # sang PGĐ Thuân (giấy phép HHNH 07/10–16/11/2026 do PGĐ Chiến ký là lịch sử) — rule áp thêm cho hnh-sct-vn, pccc-sct-vn.
        # (Rule trước đó `pgd-chien-ky-hoa-chat-vlncn-hhnh`, mốc 05/10/2026 theo QĐ 6320, đã bỏ ngày 25/11/2026.)
        "pattern": r"^(?!.*(?:16/11/2026|24/11/2026|lịch sử|trước đó|Phòng QLCN|Phòng Quản lý công nghiệp|vắng)).*(KT\.? ?(GĐ|GIÁM ĐỐC)[^\n]{0,40}Chiến|PGĐ (Nguyễn Đình )?Chiến\**[^\n]{0,20}(ký|phụ trách|chủ trì)|Kính gửi[^\n]{0,40}Nguyễn Đình Chiến|Trưởng đoàn[^\n]{0,20}Nguyễn Đình Chiến|Chiến — Phó Giám đốc)",
        "why": "Từ 17/11/2026 (QĐ 7750/QĐ-SCT, thay QĐ 6320/QĐ-SCT) hóa chất, VLNCN (GP sử dụng /GP-SCT, kho, huấn luyện), tiền chất, thẩm định - nghiệm thu công trình công nghiệp do PGĐ Hoàng Văn Thuân phụ trách và ký KT.GĐ; vận chuyển HHNH, PCCC cũng PGĐ Thuân (Bạn chốt 25/11/2026); giai đoạn 05/10–16/11/2026 PGĐ Nguyễn Đình Chiến ký phải ghi rõ 'lịch sử' (sct-laocai-org-vn ref 07).",
        "since": "2026-11-17",
        "level": "FAIL",
        "only": ["hc-sct-vn", "sd-vlncn-sct-vn", "kho-vlncn-sct-vn", "hl-vlncn-sct-vn", "hnh-sct-vn", "pccc-sct-vn"],
        "skip_rel": ["references/07-vi-du-thuc-te.md"],  # nhật ký văn bản đã ký — lịch sử
    },
    {
        "id": "qd-6320-da-thay-bang-7750",
        # QĐ 7750/QĐ-SCT ngày 17/11/2026 thay QĐ 6320/QĐ-SCT ngày 06/10/2026 (Điều 3). Dòng còn dẫn 6320 phải nêu kèm 7750
        # hoặc ghi "lịch sử".
        "pattern": r"^(?!.*(?:7750|lịch sử)).*6320/QĐ-SCT",
        "why": "Phân công nhiệm vụ Ban Giám đốc hiện hành là QĐ 7750/QĐ-SCT ngày 17/11/2026, thay QĐ 6320/QĐ-SCT ngày 06/10/2026; dòng dẫn QĐ 6320 phải nêu kèm QĐ 7750 hoặc ghi 'lịch sử' (sct-laocai-org-vn ref 07).",
        "since": "2026-11-17",
        "level": "FAIL",
    },
    {
        "id": "phan-cong-bgd-du-thao-lan-4",
        # Phân công BGĐ hiện hành là QĐ 7750/QĐ-SCT ngày 17/11/2026 (thay QĐ 6320/QĐ-SCT); "Dự thảo Lần 4" (thành QĐ 766 ngày 12/02/2026) đã bị thay từ 05/10/2026.
        "pattern": r"^(?!.*(?:7750|6320|lịch sử|trước đây)).*(Dự thảo Lần 4|QĐ 3488/QĐ-SCT)[^\n]{0,60}(hiện hành|phân công)",
        "why": "Phân công nhiệm vụ Ban Giám đốc hiện hành là QĐ 7750/QĐ-SCT ngày 17/11/2026 (GĐ + 6 PGĐ; thay QĐ 6320/QĐ-SCT ngày 06/10/2026, bản này trước đó thay QĐ 766/QĐ-SCT ngày 12/02/2026) (sct-laocai-org-vn).",
        "since": "2026-10-05",
        "level": "FAIL",
    },
    {
        "id": "qd-tieu-chi-ccn-ky-tm-hoi-dong",
        # Bạn gửi bản ký 23/10/2026: QĐ 3936/QĐ-HĐ ngày 22/10/2026 (tiêu chí lựa chọn CĐT CCN Tân Hợp) do Hội đồng ban hành,
        # khối ký "TM. HỘI ĐỒNG / CHỦ TỊCH / PHÓ CHỦ TỊCH UBND TỈNH". Dòng nói "không TM. HỘI ĐỒNG" phải ghi "lịch sử"/"dự thảo".
        "pattern": r"^(?!.*(?:lịch sử|dự thảo)).*(?:[Kk]hông|KHÔNG)(?: dùng| DÙNG| có)? [\"“]?TM\. HỘI ĐỒNG",
        "why": "Quy định tiêu chí lựa chọn CĐT CCN theo bản ký QĐ 3936/QĐ-HĐ ngày 22/10/2026: Hội đồng ban hành, khối ký TM. HỘI ĐỒNG / CHỦ TỊCH / PHÓ CHỦ TỊCH UBND TỈNH (kccn-sct-vn ref 51 mục B).",
        "since": "2026-10-23",
        "level": "FAIL",
    },
    {
        "id": "qd-phan-cong-bgd-la-6320",
        # Bạn gửi bản gốc 22/10/2026: QĐ phân công nhiệm vụ GĐ, PGĐ là 6320/QĐ-SCT ngày 06/10/2026 (nay đã thay bằng QĐ 7750/QĐ-SCT ngày 17/11/2026); số 6286/QĐ-SCT
        # ngày 05/10/2026 là Quy chế làm việc của Sở. Dòng nhắc 6286 phải là Quy chế làm việc hoặc ghi "lịch sử"/"nhầm".
        "pattern": r"^(?!.*(?:[Qq]uy chế|lịch sử|nhầm)).*6286\.?/QĐ-SCT",
        "why": "QĐ 6286/QĐ-SCT ngày 05/10/2026 là Quy chế làm việc của Sở; phân công nhiệm vụ Ban Giám đốc là QĐ 7750/QĐ-SCT ngày 17/11/2026 (thay QĐ 6320/QĐ-SCT ngày 06/10/2026) (sct-laocai-org-vn, đối chiếu bản gốc 22/10 và 25/11/2026).",
        "since": "2026-10-22",
        "level": "FAIL",
    },
    {
        "id": "qd-59-sct-da-thay-bang-6226",
        # QĐ 6226/QĐ-SCT ngày 02/10/2026 (Quy định CNNV Văn phòng và các phòng, có Phòng Quản lý khoáng sản) thay QĐ 59/QĐ-SCT ngày 01/7/2025.
        "pattern": r"^(?!.*(?:6226|lịch sử)).*59/QĐ-SCT",
        "why": "Chức năng, nhiệm vụ Văn phòng và các phòng thuộc Sở theo QĐ 6226/QĐ-SCT ngày 02/10/2026 (thay QĐ 59/QĐ-SCT ngày 01/7/2025); dòng nhắc QĐ 59 phải ghi 'lịch sử' hoặc nêu kèm QĐ 6226 (sct-laocai-org-vn ref 01).",
        "since": "2026-10-22",
        "level": "FAIL",
    },
    {
        "id": "dacn-moc-ktxh-moi-nhat-9-thang",
        # 07/10/2026: đã nạp mốc 9 tháng năm 2026 (dacn-sct-vn ref 12); mốc 6 tháng (ref 09) không còn là "mới nhất".
        "pattern": r"^(?!.*(?:lịch sử|9 tháng|ref(?:erence)? `?12)).*[Mm]ốc (?:6 tháng )?mới nhất[^\n]{0,40}6 tháng",
        "why": "Mốc số liệu KTXH mới nhất là 9 tháng năm 2026 (BC 998/BC-TKT ngày 30/9/2026 — dacn-sct-vn ref 12); ref 09 chỉ còn là mốc 6 tháng để so sánh.",
        "since": "2026-10-07",
        "level": "FAIL",
        "only": ["dacn-sct-vn"],
    },
    {
        "id": "qd-453-ten-de-an-day-du",
        # 07/10/2026 đối chiếu bản gốc QĐ 453/QĐ-TTg ngày 18/3/2026: mục tiêu 2030 là "khoảng 9 tỷ USD qua hai lối thông quan",
        # không phải kim ngạch toàn tỉnh.
        "pattern": r"^(?!.*(?:lịch sử|hai lối thông quan|Kim Thành)).*453/QĐ-TTg[^\n]*9 tỷ USD",
        "why": "QĐ 453/QĐ-TTg ngày 18/3/2026: khoảng 9 tỷ USD là tổng giá trị XNK qua lối thông quan cầu đường bộ Kim Thành và lối thông quan Bản Vược (dacn-sct-vn ref 13 mục D).",
        "since": "2026-10-07",
        "level": "WARN",
    },
    {
        "id": "ccn-lap-day-binh-quan-tren-dat-da-gpmb",
        # Bạn chốt 06/10/2026: tỷ lệ lấp đầy bình quân CCN tính trên đất công nghiệp ĐÃ GPMB; 26,96% (chia cho toàn bộ
        # đất CN quy hoạch, Báo cáo 05/10/2026) bị phê bình — mọi chỗ nhắc 26,96% phải kèm "lịch sử"/"bị phê bình"/"không dùng".
        "pattern": r"^(?!.*(?:lịch sử|bị phê bình|không dùng|cách cũ)).*26,96 ?%",
        "why": "Tỷ lệ lấp đầy bình quân CCN tính trên diện tích đất công nghiệp đã giải phóng mặt bằng, không chia cho toàn bộ đất CN quy hoạch; 26,96% là cách tính cũ bị phê bình (Bạn chốt 06/10/2026 — kccn-sct-vn ref 44 mục B.6).",
        "since": "2026-10-06",
        "level": "FAIL",
        "only": ["kccn-sct-vn", "dacn-sct-vn", "bpb-sct-vn"],
    },
    {
        "id": "ccn-thu-tu-phu-thinh-1-2-3",
        # Bạn chốt 05/10/2026 (Báo cáo họp UBND tỉnh 06/10): ba cụm Phú Thịnh xếp theo thứ tự 1, 2, 3 — "đừng 3, 2, 1".
        "pattern": r"^(?!.*(?:lịch sử|KHÔNG viết|không viết|đừng)).*Phú Thịnh 3,? (?:Phú Thịnh )?2,? (?:Phú Thịnh )?1\b",
        "why": "Ba cụm Phú Thịnh viết theo thứ tự 'các Cụm công nghiệp Phú Thịnh 1, Phú Thịnh 2, Phú Thịnh 3' (Bạn chốt 05/10/2026 — kccn-sct-vn ref 44 mục B.2, ref 41 mục D.2).",
        "since": "2026-10-05",
        "level": "FAIL",
        "only": ["kccn-sct-vn", "dacn-sct-vn", "bpb-sct-vn"],
    },
    {
        "id": "ccn-lao-dong-uoc-80-8-ld-ha",
        # Giám đốc bác 80 lao động/ha rồi 8 lao động/ha (06/10/2026); chốt ước mỗi cụm 75 ha khoảng 1.500 lao động, không ghi cách tính.
        "pattern": r"^(?!.*(?:lịch sử|bị bác|không dùng|KCN|khu công nghiệp)).*(?:cụm|CCN)[^\n]*\b(?:80|8) lao động ?/ ?ha",
        "why": "Ước lao động khi lấp đầy: cụm 75 ha khoảng 1.500 lao động (Bảo Minh 60 ha 1.200; Mông Sơn 50 ha 1.000), ghi kết quả 'khoảng', không ghi suất 80 hay 8 lao động/ha (Giám đốc chốt 06/10/2026 — kccn-sct-vn ref 44 mục B.3).",
        "since": "2026-10-06",
        "level": "FAIL",
        "only": ["kccn-sct-vn", "dacn-sct-vn", "bpb-sct-vn"],
    },
    {
        "id": "che-van-hung-40-97-ha-khac-pham-vi",
        # 40,97 ha là số của UBND phường Văn Phú (BC 585, chỉ phần trên địa bàn phường); toàn bộ ba cụm + đường trục chính
        # theo BC 499/BC-SNNMT 05/6/2026 là 72,23 ha. Dùng 40,97 phải ghi rõ "trên địa bàn phường Văn Phú".
        "pattern": r"^(?!.*(?:phường|ref 42|lịch sử|72,23)).*Chè Văn Hưng[^\n]{0,80}40,97",
        "why": "40,97 ha đất Chè Văn Hưng là phần trên địa bàn phường Văn Phú (BC 585/BC-UBND); toàn bộ ba cụm + đường trục chính là 72,23 ha (BC 499/BC-SNNMT 05/6/2026) — ghi rõ phạm vi (kccn-sct-vn ref 44 mục D).",
        "since": "2026-10-06",
        "level": "WARN",
        "only": ["kccn-sct-vn", "dacn-sct-vn", "bpb-sct-vn"],
    },
    {
        "id": "kcn-cam-duong-chua-khoi-cong",
        # Bạn chốt 04/10/2026: KCN Cam Đường chưa khởi công; mốc "khởi công tháng 9/2026" là kế hoạch cũ.
        "pattern": r"^(?!.*(?:chưa khởi công|lịch sử|kế hoạch|ref 43|Cam Đường 1)).*KCN Cam Đường[^\n]{0,80}khởi công[^\n]{0,30}9/2026",
        "why": "KCN Cam Đường chưa khởi công (Bạn chốt 04/10/2026) — viết 'đang thực hiện GPMB', không ghi mốc khởi công tháng 9/2026 (kccn-sct-vn ref 43 mục A, ref 31 mục 13).",
        "since": "2026-10-04",
        "level": "FAIL",
        "only": ["kccn-sct-vn", "dacn-sct-vn", "bpb-sct-vn"],
    },
    {
        "id": "ccn-mong-son-tmdt-496-651",
        # File Excel của Phòng 02/10/2026 ghi nhầm 596,651 tỷ ở dòng chi tiết; QĐ 3426/QĐ-UBND ngày 23/9/2026: 496,651 tỷ.
        "pattern": r"^(?!.*(?:496,651|lịch sử)).*Mông Sơn[^\n]{0,80}596,651",
        "why": "Tổng mức đầu tư CCN Mông Sơn là 496,651 tỷ đồng (QĐ 3426/QĐ-UBND ngày 23/9/2026) — kccn-sct-vn ref 43 mục D, ref 41 mục A.",
        "since": "2026-10-04",
        "level": "FAIL",
        "only": ["kccn-sct-vn", "dacn-sct-vn", "bpb-sct-vn"],
    },
    {
        "id": "ccn-yen-the-lap-day-59-5",
        # Bạn chốt 01/10/2026: lấy số liệu theo xã (mới hơn) — BC 590/BC-UBND ngày 29/9/2026 của UBND xã Lục Yên:
        # 05 DN được giao/cho thuê 23,78/39,97 ha = 59,5%. Số 40,24% (Excel Phòng 28/9/2026) chỉ còn là lịch sử.
        "pattern": r"^(?!.*(?:59,5|lịch sử|ref 42|trước 01/10/2026)).*Yên Thế[^\n]{0,60}40,24",
        "why": "Lấp đầy CCN Yên Thế từ 01/10/2026 là 59,5% (23,78/39,97 ha, BC 590/BC-UBND ngày 29/9/2026 của UBND xã Lục Yên) — kccn-sct-vn ref 42 mục C.1, ref 31 mục 12.",
        "since": "2026-10-01",
        "level": "FAIL",
        "only": ["kccn-sct-vn", "dacn-sct-vn", "bpb-sct-vn"],
    },
    {
        "id": "ccn-hung-khanh-lap-day-32-75",
        # Bạn chốt 01/10/2026: BC 388/BC-UBND ngày 29/9/2026 của UBND xã Hưng Khánh — 6,55/20 ha = 32,75% (thay 29% và 49,3%).
        "pattern": r"^(?!.*(?:32,75|lịch sử|ref 42|trước 01/10/2026)).*Hưng Khánh[^\n]{0,40}(?:\b29(?:,0)? ?%|\b29;|49,3)",
        "why": "Lấp đầy CCN Hưng Khánh từ 01/10/2026 là 32,75% (6,55/20 ha, BC 388/BC-UBND ngày 29/9/2026 của UBND xã Hưng Khánh) — kccn-sct-vn ref 42 mục C.5.",
        "since": "2026-10-01",
        "level": "FAIL",
        "only": ["kccn-sct-vn", "dacn-sct-vn", "bpb-sct-vn"],
    },
    {
        "id": "ccn-phu-thinh-2-chua-co-qd-thue-dat",
        # Chốt 01/10/2026 theo BC 30/BC-THDA ngày 29/9/2026 của Công ty TNHH Lâm nghiệp 888 Yên Bái: "37 ha" là diện tích
        # đơn xin thuê đất GĐ1 (373.782,8 m², nộp 25/11/2025), CHƯA có quyết định cho thuê đất (hạn CĐT tự đặt 15/11/2026).
        "pattern": r"^(?!.*(?:đơn xin|chưa có QĐ|chưa có quyết định|ref 42|lịch sử)).*Phú Thịnh 2[^\n]{0,120}thuê đất \d{2}(?:[,.]\d+)? ha",
        "why": "CCN Phú Thịnh 2 chưa có quyết định cho thuê đất; 37,38 ha là diện tích đơn xin thuê đất giai đoạn 1 (25/11/2025) — viết 'đã nộp đơn xin thuê đất GĐ1 37,38 ha, chưa có QĐ cho thuê' (kccn-sct-vn ref 42 mục B.1, C.8).",
        "since": "2026-09-29",
        "level": "FAIL",
        "only": ["kccn-sct-vn", "dacn-sct-vn", "bpb-sct-vn"],
    },
    {
        "id": "ccn-y-can-khoi-cong-11-2026",
        # 01/10/2026: BC 37/2026/TB-BC ngày 29/9/2026 của Công ty CP Luyện kim hóa chất Tây Bắc — giao đất 10/2026, dự kiến
        # khởi công 11/2026 Bạn chốt 01/10/2026 lấy theo CĐT (thông tin mới hơn) → FAIL.
        "pattern": r"^(?!.*(?:11/2026|ref 42|lịch sử)).*Y Can[^\n]{0,120}khởi công[^\n]{0,30}10/2026",
        "why": "Chủ đầu tư CCN Y Can báo cáo 29/9/2026: làm thủ tục giao đất trong 10/2026, dự kiến khởi công 11/2026 — ghi kèm mốc này (kccn-sct-vn ref 42 mục B.2, C.11).",
        "since": "2026-09-29",
        "level": "FAIL",
        "only": ["kccn-sct-vn", "dacn-sct-vn", "bpb-sct-vn"],
    },
    {
        "id": "qd-44-2021-ubnd-du-lieu-tnmt-bai-bo",
        # Chốt 01/10/2026: QĐ 3556/QĐ-UBND ngày 30/9/2026 ban hành Quy chế dữ liệu TNMT tỉnh Lào Cai, bãi bỏ
        # QĐ 44/2021/QĐ-UBND (Lào Cai cũ) và QĐ 23/2011/QĐ-UBND (Yên Bái cũ). Dòng dẫn văn bản cũ phải nhắc 3556 hoặc "bãi bỏ".
        "pattern": r"^(?!.*(?:3556|bãi bỏ|BÃI BỎ|lịch sử|trước 30/9/2026)).*(?:QĐ|Quyết định)(?: số)? (?:44/2021|23/2011)/QĐ-UBND",
        "why": "QĐ 44/2021/QĐ-UBND (Lào Cai) và QĐ 23/2011/QĐ-UBND (Yên Bái) về quy chế dữ liệu tài nguyên và môi trường đã bị bãi bỏ từ 30/9/2026 — dẫn Quy chế ban hành kèm QĐ 3556/QĐ-UBND ngày 30/9/2026 (bvmt-sct-vn ref 12).",
        "since": "2026-09-30",
        "level": "FAIL",
    },
    {
        "id": "duong-4e-da-phe-duyet-du-an",
        # Chốt 28/9/2026: QĐ 3480/QĐ-UBND ngày 27/9/2026 phê duyệt dự án Đường kết nối từ Quốc lộ 4E đến CCN Thống Nhất 1
        # (CTĐT 1693/QĐ-UBND ngày 15/5/2026). Câu "chưa được phê duyệt chủ trương đầu tư" chỉ còn là lịch sử (báo cáo 6-7/2026).
        "pattern": r"^(?!.*(?:3480|1693|lịch sử|trước 15/5/2026|đến 14/5/2026|KHÔNG viết|không viết|Không còn|không còn)).*(?:đường|tuyến)[^\n]{0,40}4E[^\n]{0,120}chưa (?:được )?(?:phê duyệt|có) chủ trương",
        "why": "Tuyến đường từ Quốc lộ 4E đến CCN Thống Nhất 1 đã có chủ trương đầu tư (QĐ 1693/QĐ-UBND ngày 15/5/2026) và phê duyệt dự án (QĐ 3480/QĐ-UBND ngày 27/9/2026, 130 tỷ, 1,2 km, 2026–2028) — kccn-sct-vn ref 41 mục A, ref 22 mục B.",
        "since": "2026-09-27",
        "level": "FAIL",
        "only": ["kccn-sct-vn", "dacn-sct-vn", "bpb-sct-vn", "vbhc-vn", "quy-hoach-ct-vn"],
    },
    {
        "id": "ccn-mong-son-yen-hop-2-da-thanh-lap",
        # Chốt 24/9/2026: QĐ 3426 (Mông Sơn) và 3427/QĐ-UBND (Yên Hợp 2) cùng ngày 23/9/2026. Không còn "chờ/dự kiến ban hành QĐ thành lập".
        "pattern": r"^(?!.*(?:3426|3427|lịch sử|đã thành lập|ĐÃ THÀNH LẬP|trước 23/9/2026|KHÔNG viết|không viết)).*(?:CCN|[Cc]ụm công nghiệp) (?:Mông Sơn|Yên Hợp 2)[^\n]{0,160}(?:chờ|dự kiến|đang trình)[^\n]{0,40}(?:ban hành )?(?:Quyết định|QĐ) thành lập",
        "why": "CCN Mông Sơn (QĐ 3426/QĐ-UBND) và CCN Yên Hợp 2 (QĐ 3427/QĐ-UBND) đã được thành lập ngày 23/9/2026 — bậc 10 ref 39; viết theo trạng thái sau thành lập (kế hoạch, đường găng, QHCT, GPMB đợt 1) — kccn-sct-vn ref 41, ref 31 mục 9.",
        "since": "2026-09-23",
        "level": "FAIL",
        "only": ["kccn-sct-vn", "dacn-sct-vn", "bpb-sct-vn", "quy-hoach-ct-vn"],
    },
    {
        "id": "pccc-nghiem-thu-nd347",
        # Chốt 24/9/2026 (NĐ 347/2026/NĐ-CP ngày 08/9/2026, hiệu lực 15/9/2026 + CV 6501/CAT-PCCC ngày 23/9/2026):
        # bãi bỏ k5 Đ6, Đ10 NĐ 105/2025 và Mẫu PC15-PC17 → CĐT tự nghiệm thu PCCC; không đòi văn bản chấp thuận của Công an.
        "pattern": r"^(?!.*(?:347|66\.18|bãi bỏ|(?:không|còn) (?:yêu cầu|đòi|còn)|KHÔNG (?:đòi|yêu cầu)|hoặc văn bản chấp thuận|nghiệm thu PCCC/|trước 15/9/2026|lịch sử|đã (?:được )?cấp)).*(?:Mẫu (?:số )?PC1[567]\b|văn bản chấp thuận (?:kết quả )?(?:kiểm tra )?nghiệm thu (?:về )?(?:PCCC|phòng cháy))",
        "why": "Từ 15/9/2026 NĐ 347/2026/NĐ-CP bãi bỏ khoản 5 Điều 6, Điều 10 NĐ 105/2025 và Mẫu PC15, PC16, PC17: chủ đầu tư tự nghiệm thu PCCC (điểm đ k1 Đ12 mới), hồ sơ là biên bản nghiệm thu PCCC của chủ đầu tư; không yêu cầu văn bản chấp thuận kết quả nghiệm thu PCCC của Công an (CV 6501/CAT-PCCC ngày 23/9/2026) — pccc-sct-vn ref 16.",
        "since": "2026-09-15",
        "level": "FAIL",
        "only": ["pccc-sct-vn", "kho-vlncn-sct-vn", "xd-sct-vn", "xp-sct-vn", "sd-vlncn-sct-vn", "dacn-sct-vn", "kccn-sct-vn", "hc-sct-vn", "tkm-sct-vn", "attp-sct-vn"],
    },
    {
        "id": "kcn-3-khu-626-24-ha",
        # Chốt 22/9/2026 (BC 294/BC-BQLCKCN 18/9/2026): 03 KCN Phía Nam 400 + Minh Quân 107,89 + Âu Lâu 118,35 = 626,24 ha.
        # 627,89 chỉ còn trong bảng lịch sử tháng 7/2026 (ref 17, dòng dẫn BC 225).
        "pattern": r"^(?!.*(?:lịch sử|tháng 7|BC 225|225/BC|thay 627,89|thay bằng 626,24|trước ngày)).*627,89",
        "why": "Diện tích 03 KCN Phía Nam, Minh Quân, Âu Lâu dùng 626,24 ha theo BC 294/BC-BQLCKCN ngày 18/9/2026 (400 + 107,89 + 118,35) — kccn-sct-vn ref 40 mục B.",
        "since": "2026-09-22",
        "level": "FAIL",
    },
    {
        "id": "vlncn-cap-dieu-chinh-la-giay-phep",
        # Chốt 22/9/2026 (PTP Trang, bộ GTYB Đồng Tâm): cấp điều chỉnh GP sử dụng VLNCN → kết quả là GIẤY PHÉP /GP-SCT
        # có dòng "(Cấp điều chỉnh)", không còn dùng "Quyết định điều chỉnh (nội dung) Giấy phép" (anti-error 36, mẫu 04).
        "pattern": r"^(?!.*(?:lịch sử|cách cũ|cách làm cũ|anti-error 36|không dùng|KHÔNG dùng|chỉ còn|trước đây|Hỏm Dưới|thay bằng|thay toàn bộ|THAY toàn bộ)).*(?:QĐ|Quyết định) điều chỉnh (?:nội dung )?(?:Giấy phép|GP)\b",
        "why": "Từ 22/9/2026 cấp điều chỉnh Giấy phép sử dụng VLNCN ra kết quả là Giấy phép /GP-SCT có dòng \"(Cấp điều chỉnh)\" (anti-error 36 sd-vlncn-sct-vn, mẫu 04); không dùng hình thức Quyết định điều chỉnh nữa.",
        "since": "2026-09-22",
        "level": "FAIL",
        "only": ["sd-vlncn-sct-vn"],
    },
    {
        "id": "qcvn-40-nuoc-thai-cong-nghiep",
        # QCVN 40:2025/BTNMT (TT 06/2025/TT-BTNMT ngày 28/02/2025, hiệu lực 01/9/2025) thay QCVN 40:2011/BTNMT.
        # "QCVN 40:2021/BTNMT" là ký hiệu KHÔNG TỒN TẠI - lỗi có thật trong QĐ phê duyệt QHPK KCN Minh Quân 18/9/2026.
        "pattern": r"^(?!.*(?:40:2025|thay thế|đã hết hiệu lực|không tồn tại|ký hiệu sai|lịch sử|trước ngày|nguyên văn|bản gốc)).*QCVN\s*40:\s*20(?:11|21)/BTNMT",
        "why": "Quy chuẩn nước thải công nghiệp đang hiệu lực là QCVN 40:2025/BTNMT (Thông tư 06/2025/TT-BTNMT ngày 28/02/2025, hiệu lực 01/9/2025) thay QCVN 40:2011/BTNMT; ký hiệu QCVN 40:2021/BTNMT KHÔNG tồn tại (lỗi trong QĐ phê duyệt QHPK KCN Minh Quân ngày 18/9/2026) - xem kccn-sct-vn ref 34 mục H.1.",
        "since": "2026-09-21",
        "level": "FAIL",
    },
    {
        "id": "duong-ic18-tmdt-260-ty",
        # QĐ 3382/QĐ-UBND ngày 18/9/2026 phê duyệt dự án đường IC18 - CCN Thống Nhất 1: TMĐT 260.000 triệu đồng.
        # 210.000 chỉ còn đúng khi nói về CHỦ TRƯƠNG đầu tư (QĐ 1955) hoặc KẾ HOẠCH đầu tư công trung hạn (QĐ 2390).
        "pattern": r"^(?!.*(?:3382|260\.000|chủ trương|kế hoạch|trung hạn|2390|1955|lịch sử|trước ngày)).*IC18[^\n]{0,160}210\.000",
        "why": "Tổng mức đầu tư dự án Đường kết nối từ nút giao IC18 đến CCN Thống Nhất 1 là 260.000 triệu đồng theo QĐ 3382/QĐ-UBND ngày 18/9/2026; 210.000 chỉ dùng khi nói về chủ trương đầu tư (QĐ 1955/QĐ-UBND ngày 19/6/2025) hoặc phân bổ kế hoạch đầu tư công trung hạn (QĐ 2390) — kccn-sct-vn ref 23 mục D.3, ref 22 mục B.",
        "since": "2026-09-18",
        "level": "FAIL",
    },
    {
        "id": "ccn-chau-que-to-trinh-196",
        # Bản gốc lấy từ Data360X 12/9/2026: UBND xã Châu Quế trình Tờ trình 196/TTr-UBND ngày 11/9/2026,
        # chính nó ghi thay thế Tờ trình 68/TTr-UBND ngày 11/5/2026 (bản 75 ha). Số 187 là của xã Tân Hợp.
        "pattern": r"^(?!.*196/TTr-UBND)(?:.*Châu Quế[^\n]{0,120}Tờ trình số 187|.*Tờ trình số 187[^\n]{0,120}Châu Quế)",
        "why": "Hồ sơ thành lập CCN Châu Quế hiện hành là Tờ trình 196/TTr-UBND ngày 11/9/2026 của UBND xã Châu Quế (thay thế Tờ trình 68/TTr-UBND ngày 11/5/2026); Tờ trình số 187 ngày 04/9/2026 là của UBND xã Tân Hợp — xem kccn-sct-vn ref 37 mục B.",
        "since": "2026-09-11",
        "level": "FAIL",
    },
    {
        "id": "ccn-chau-que-31-ha",
        # Quy mô chốt tại Tờ trình 196: 31 ha tại thôn Khe Pháo (giảm từ 75 ha do vướng hầm, tuyến đường sắt)
        "pattern": r"^(?!.*(?:thay thế|quy mô cũ|giảm|68/TTr-UBND|31 ha)).*(?:CCN|[Cc]ụm công nghiệp) Châu Quế[^\n]{0,60}\b75\s*ha",
        "why": "CCN Châu Quế chốt 31 ha tại thôn Khe Pháo theo Tờ trình 196/TTr-UBND ngày 11/9/2026; 75 ha là quy mô cũ đã bị thay thế (kccn-sct-vn ref 37 mục B).",
        "since": "2026-09-11",
        "level": "FAIL",
    },
    {
        "id": "ctr-104-khong-phai-du-thao",
        # CTr 104-CTr/TU ngày 30/8/2026 của Tỉnh ủy đã ban hành (ký Hoàng Giang, có dấu); lớp text PDF để trống số/ngày nên dễ bị ghi nhầm "dự thảo" — GATE ảnh 11/9/2026
        "pattern": r"(dự thảo|chưa ban hành|chưa ký|chưa điền số|chưa có số)[^\n]{0,80}(104-CTr/TU|Chương trình hành động[^\n]{0,40}Tỉnh ủy[^\n]{0,60}(75-KL/TW|31-CTr/TW))|(104-CTr/TU)[^\n]{0,80}(dự thảo|chưa ban hành|chưa ký|chưa điền số|chưa có số)",
        "why": "Chương trình hành động số 104-CTr/TU ngày 30/8/2026 của Tỉnh ủy Lào Cai ĐÃ BAN HÀNH (Hoàng Giang ký, có dấu) — số/ngày chỉ có trên ảnh trang 1, lớp text trống; không kết luận dự thảo từ context (bvmt-sct-vn ref 11 mục 0).",
        "since": "2026-08-30",
        "level": "FAIL",
    },
    {
        "id": "kl-75-ngay-28-7-2026",
        # KL 75-KL/TW và CTr 31-CTr/TW đều ngày 28/7/2026; CTr 104-CTr/TU ngày 30/8/2026 — bắt ngày sai đi kèm số văn bản
        "pattern": r"(75-KL/TW|31-CTr/TW)[^\n]{0,12}ngày (?!28/7/2026)\d{1,2}/\d{1,2}/\d{4}|104-CTr/TU[^\n]{0,12}ngày (?!30/8/2026)\d{1,2}/\d{1,2}/\d{4}",
        "why": "Ngày đúng: KL 75-KL/TW và CTr 31-CTr/TW ngày 28/7/2026; CTr 104-CTr/TU ngày 30/8/2026 (bản có dấu tại bvmt-sct-vn/van-ban-goc/dang/).",
        "since": "2026-07-28",
        "level": "FAIL",
    },
    {
        "id": "kl-75-cua-bch-tw",
        # KL 75-KL/TW do Ban Chấp hành Trung ương (Hội nghị TW 3 khóa XIV) ban hành; CTr 31-CTr/TW mới là của Bộ Chính trị
        "pattern": r"(Kết luận|KL)[^\n]{0,8}75-KL/TW[^\n]{0,40}của Bộ Chính trị|31-CTr/TW[^\n]{0,40}của Ban Chấp hành Trung ương",
        "why": "KL 75-KL/TW là của Ban Chấp hành Trung ương Đảng khóa XIV (Tổng Bí thư Tô Lâm ký); Chương trình hành động 31-CTr/TW là của Bộ Chính trị (Trần Cẩm Tú ký) — bvmt-sct-vn ref 11 anti-error 1.",
        "since": "2026-07-28",
        "level": "FAIL",
    },
    {
        "id": "qua-thoi-han-mac-nhien",
        # Bạn chốt 10/9/2026: công văn xin ý kiến không dùng câu áp đặt "quá thời hạn không có ý kiến được hiểu là thống nhất"
        "pattern": r"quá thời hạn[^\n]{0,40}(không có ý kiến|không trả lời)[^\n]{0,40}(được hiểu|coi như|xem như) (là )?thống nhất",
        "why": "Quy tắc 23 vbhc-vn: giọng đề nghị, không ra lệnh — bỏ câu này, thay bằng hạn gửi kèm lý do mềm.",
        "since": "2026-09-10",
        "level": "WARN",
    },
    {
        "id": "ubnd-chi-dao-khong-cai-dieu-kien-cap-phep",
        # Văn bản chỉ đạo của UBND tỉnh không được đặt điều kiện tiên quyết vào thủ tục cấp phép của ngành khác (Lãnh đạo Sở bác 06/9/2026 — Nhóm K vbhc-vn)
        "pattern": r"chỉ cấp (Giấy phép|GP|Mệnh lệnh) vận chuyển[^\n]{0,120}(phối hợp|kiểm tra thực tế)",
        "why": "Điều kiện 'sau khi phối hợp Sở kiểm tra thực tế' bị Lãnh đạo bác 06/9/2026 (mơ hồ, không sản phẩm). Dạng chốt: 'chỉ thực hiện cấp phép khi được Sở Công Thương (cơ quan quản lý về phương án nổ mìn trên địa bàn tỉnh) xác nhận khu vực nổ mìn đảm bảo khoảng cách an toàn…' — vai trò giao trước ở mục 1đ (vbhc-vn Nhóm K1; sd-vlncn mẫu 23 B2).",
        "since": "2026-09-06",
        "level": "FAIL",
    },
    {
        "id": "qd-1131-thay-the-qd-21-2026",
        # QĐ 1131/QĐ-TTg (danh mục công nghệ chiến lược) bị thay thế bởi QĐ 21/2026/QĐ-TTg từ 01/7/2026 — dòng dẫn 1131 mà không nhắc 21/2026
        "pattern": r"^(?!.*(21/2026/QĐ-TTg|thay thế|lịch sử)).*1131/QĐ-TTg",
        "why": "QĐ 1131/QĐ-TTg đã bị thay thế bởi QĐ 21/2026/QĐ-TTg (hiệu lực 01/7/2026) — dẫn QĐ 21/2026 (dacn-sct-vn ref 11); chỉ nhắc 1131 kèm chữ 'thay thế'/'lịch sử'.",
        "since": "2026-07-01",
        "level": "FAIL",
    },
    {
        "id": "snnmt-cap-phep-sau-nq-66-25",
        # Từ 15/9/2026, cơ quan tham mưu cấp phép khoáng sản cấp tỉnh là Sở Công Thương (NQ 66.25/2026/NQ-CP); cảnh báo dòng còn viết SNNMT chủ trì tham mưu cấp phép mà không nhắc NQ 66.25/mốc 15/9/2026
        "pattern": r"^(?!.*(66\.25|15/9/2026|14/9/2026)).*(Sở Nông nghiệp và Môi trường|SNNMT|Sở NN&MT)[^\n]{0,40}(chủ trì|tham mưu)[^\n]{0,60}(cấp|gia hạn|thu hồi)[^\n]{0,30}(giấy phép|GP) (thăm dò|khai thác)",
        "why": "Từ 15/9/2026 Sở Công Thương tham mưu QLNN về địa chất, khoáng sản (NQ 66.25/2026/NQ-CP, hiệu lực đến 28/02/2027) — viết theo thời kỳ; câu về SNNMT phải kèm mốc 15/9/2026 hoặc chữ 'lịch sử'/'trước ngày'.",
        "since": "2026-09-15",
        "level": "WARN",
    },
    {
        "id": "mau-03-giay-de-nghi-su-dung",
        # Giấy đề nghị cấp GP SỬ DỤNG VLNCN là Mẫu số 04 PL III TT 23/2024; Mẫu số 03 là XNK. Vụ Thịnh Đạt 03/9/2026.
        "pattern": r"(Giấy đề nghị[^\n]{0,60}(sử dụng VLNCN|sử dụng vật liệu nổ)[^\n]{0,40}Mẫu số 03|Mẫu số 03[^\n]{0,40}Giấy đề nghị[^\n]{0,40}sử dụng (VLNCN|vật liệu nổ))",
        "why": "Giấy đề nghị cấp/cấp lại/cấp điều chỉnh GP sử dụng VLNCN là Mẫu số 04 Phụ lục III TT 23/2024 (Mẫu số 03 là xuất khẩu, nhập khẩu; Mẫu 04 không bị TT 26/2026 sửa) — chốt 03/9/2026.",
        "since": "2026-09-03",
        "level": "FAIL",
    },
    {
        "id": "gp-ubnd-sau-2867",
        # "dự thảo Giấy phép (GP-UBND)", "ký GP-UBND", "trình Chủ tịch UBND tỉnh ký GP" — sau 20/8/2026 GP sử dụng VLNCN là /GP-SCT
        "pattern": r"(dự thảo giấy phép \(GP-UBND\)|Chủ tịch UBND tỉnh ký GP-UBND|GP sử dụng vẫn do Chủ tịch|ký hiệu dự kiến `/GP-SCT`)",
        "why": "Từ 20/8/2026 GP sử dụng VLNCN do Sở cấp theo QĐ 2867/QĐ-UBND, ký hiệu /GP-SCT, KT. GĐ – PGĐ phụ trách VLNCN ký (người ký tra sct-laocai-org-vn; thu hồi GP-SCT, phê duyệt PANM từ 03/12/2026 cũng do Sở thực hiện theo QĐ 4514/QĐ-UBND).",
        "since": "2026-08-20",
        "level": "FAIL",
    },
    {
        "id": "noi-nop-pvhcc",
        "pattern": r"(đầu mối (tiếp nhận|nộp hồ sơ)[^.\n]{0,40}Trung tâm Phục vụ hành chính công|nộp (trực tiếp )?tại Trung tâm Phục vụ hành chính công|qua Trung tâm Phục vụ hành chính công tỉnh\) để được xem xét)",
        "why": "Nơi nộp TTHC ghi Cổng dịch vụ công một cửa Bộ Công Thương https://motcua-tthc.moit.gov.vn/ (quy ước 02/8/2026); Trung tâm PVHCC chỉ nêu là kênh phụ.",
        "since": "2026-08-02",
        "level": "FAIL",
    },
    {
        "id": "noi-nop-kenh-phu",
        "pattern": r"(kênh phụ[^\n]{0,30}Trung tâm Phục vụ|hoặc qua Trung tâm Phục vụ|Trung tâm Phục vụ [Hh]ành chính công[^\n]{0,20}(kênh phụ|hoặc (trực tiếp|Hệ thống))|nộp (hồ sơ )?(tại|qua) Trung tâm Phục vụ|(qua|tại) Trung tâm Phục vụ hành chính công tỉnh\))",
        "why": "Nơi nộp TTHC DUY NHẤT là https://motcua-tthc.moit.gov.vn/ (Bạn chốt lại 02/9/2026, đăng nhập VNeID) — không ghi Trung tâm PVHCC kể cả dạng 'kênh phụ'/'hoặc qua'.",
        "since": "2026-09-02",
        "level": "FAIL",
    },
    {
        "id": "noi-nop-dvcqg",
        "pattern": r"(nộp (hồ sơ )?(trên|qua|tại) Cổng (Dịch vụ công [Qq]uốc gia|DVC( quốc gia)?\b)|Nơi nộp[^\n]{0,40}(Hệ thống (thông tin giải quyết|TTGQ)|bưu chính))",
        "why": "Không hướng dẫn DN nộp qua Cổng DVCQG; ghi https://motcua-tthc.moit.gov.vn/ (trích dẫn nguyên văn luật thì thêm chữ 'theo luật' hoặc để trong ngoặc kép).",
        "since": "2026-08-02",
        "level": "FAIL",
    },
    {
        "id": "cong-hoa",
        "pattern": r"CỘNG HOÀ",
        "why": "Quốc hiệu viết 'CỘNG HÒA' (không 'HOÀ').",
        "since": "2026-06-01",
        "level": "FAIL",
    },
    {
        "id": "tieu-ngu-gach-noi",
        "pattern": r"Độc lập - Tự do - Hạnh phúc",
        "why": "Tiêu ngữ dùng en dash: 'Độc lập – Tự do – Hạnh phúc'.",
        "since": "2026-06-01",
        "level": "WARN",
    },
    {
        "id": "luu-ghi-ten-chuyen-vien",
        # Bạn chốt 16/11/2026: dòng Lưu GHI tên chuyên viên soạn thảo như quy ước trước đây — "Lưu: VT, CN(Tên)."
        # (nội bộ Phòng "Lưu: CN(Tên)."), trừ Giấy phép, Giấy chứng nhận thủ tục hành chính ("Lưu: VT, BP1C, CN.").
        # Thay quy ước 01/10/2026 bỏ tên (lịch sử). Bắt câu hướng dẫn còn bảo "không ghi tên chuyên viên".
        "pattern": r"^(?!.*(?:lịch sử|01/10–16/11|Giấy phép|Giấy chứng nhận|GP/GCN|BP1C|thiếu tên|16/11/2026)).*(?:không ghi tên (?:chuyên viên|người soạn|/mã người soạn)|bỏ tên chuyên viên)",
        "why": "Từ 16/11/2026 dòng Lưu ghi tên chuyên viên soạn thảo: 'Lưu: VT, CN(Tên).' (nội bộ Phòng 'Lưu: CN(Tên).'); chỉ Giấy phép, Giấy chứng nhận thủ tục hành chính 'Lưu: VT, BP1C, CN.' không tên. Dòng nói về giai đoạn 01/10–16/11/2026 thì thêm chữ 'lịch sử'.",
        "since": "2026-11-16",
        "level": "FAIL",
    },
    {
        "id": "thu-chi-gui-gmail",
        # Bạn chốt 17/11/2026: thư gửi chuyên viên, Trưởng phòng chỉ gửi tới Gmail, không gửi hộp thư công vụ.
        # Thay quy ước 16/11/2026 "gửi cả Gmail và hộp thư công vụ" (lịch sử).
        "pattern": r"^(?!.*(?:lịch sử|không gửi hộp thư công vụ|17/11/2026)).*(?:cả Gmail và hộp thư công vụ|Gmail \+ (?:hộp )?thư công vụ|Gmail và thư công vụ)",
        "why": "Từ 17/11/2026 thư gửi chuyên viên chỉ tới địa chỉ Gmail (cột email_gmail danh bạ), không gửi hộp thư công vụ; người chưa có Gmail thì soạn tin Zalo. Dòng nói về quy ước cũ thì thêm chữ 'lịch sử'.",
        "since": "2026-11-17",
        "level": "FAIL",
    },
    {
        "id": "ccn-ngan-sach-chu-dau-tu-ubnd-xa",
        # Bạn chốt 21/11/2026: CCN hạ tầng vốn NSNN — UBND cấp xã là chủ đầu tư theo Luật Đầu tư công 58/2024/QH15
        # (khoản 7 Điều 4, khoản 4 Điều 38); không giao Trung tâm Dịch vụ tổng hợp xã làm chủ đầu tư (Bạn chốt 16/11/2026).
        "pattern": r"^(?!.*(?:không giao|lịch sử|ghi chủ đầu tư là|sửa|đề nghị xã)).*(?:Trung tâm Dịch vụ tổng hợp[^.\n]{0,40}làm chủ đầu tư|[Cc]hủ đầu tư(?: xây dựng hạ tầng kỹ thuật)?(?: là|:) Trung tâm Dịch vụ tổng hợp)",
        "why": "CCN hạ tầng vốn ngân sách nhà nước: chủ đầu tư là UBND xã, phường theo Luật Đầu tư công 58/2024/QH15 (Bạn chốt 21/11/2026), không phải Trung tâm Dịch vụ tổng hợp xã. Dòng nói về hồ sơ cũ thì thêm chữ 'lịch sử'.",
        "since": "2026-11-21",
        "level": "WARN",
    },
    {
        "id": "yen-hop-giai-doan",
        "pattern": r"Yên Hợp[^|\n]{0,25}giai đoạn (I|II|1|2)\b",
        "why": "CCN Yên Hợp (12 ha) và CCN Yên Hợp 1 (63 ha) là 2 dự án độc lập; không dùng 'giai đoạn I/II' (nếu chép nguyên văn nguồn phải chú thích).",
        "since": "2026-07-01",
        "level": "WARN",
    },
    {
        "id": "so-tnmt-hien-hanh",
        "pattern": r"(chuyển|gửi|hỏi|lấy ý kiến|phối hợp với) Sở (Tài nguyên và Môi trường|TN&MT)\b",
        "why": "Sở TN&MT đã hợp nhất thành Sở Nông nghiệp và Môi trường (SNNMT) từ 01/3/2025; nếu trích nguyên văn nghị định cũ thì giữ nhưng chú thích '(nay là SNNMT)'.",
        "since": "2025-03-01",
        "level": "WARN",
    },
    {
        "id": "xp-hc-vlncn-cu",
        "pattern": r"→ plugin `xp-hc-vlncn-sct-vn`|dùng plugin xp-hc-vlncn-sct-vn",
        "why": "xp-hc-vlncn-sct-vn đã được xp-sct-vn kế thừa (02/9/2026); trỏ sang xp-sct-vn.",
        "since": "2026-09-02",
        "level": "WARN",
        "skip": ["xp-hc-vlncn-sct-vn"],
    },
    {
        "id": "ban-du-thao-pdf",
        "pattern": r"bản dự thảo chưa điền số|chưa điền số/ngày|PDF là bản dự thảo",
        "why": "Không kết luận PDF là 'bản dự thảo/chưa điền số' khi chưa chạy extract_metadata.py (vụ QĐ 5116/QĐ-SCT 02/9/2026).",
        "since": "2026-09-02",
        "level": "FAIL",
    },
    {
        "id": "mundus-ctdt-lan-3-da-ban-hanh",
        # Dự án Mundus Stones (KCN Âu Lâu): QĐ chấp thuận điều chỉnh CTĐT lần 3 ĐÃ ban hành
        # là QĐ 257/QĐ-BQLCKCN ngày 10/9/2026 — không còn dòng nào được ghi "chưa có/chưa ban hành".
        "pattern": r"(Quyết định|QĐ)[^\n]{0,80}điều chỉnh (CTĐT|chủ trương đầu tư)[^\n]{0,80}lần (thứ )?0?3[^\n]{0,80}(chưa có|chưa ban hành|chờ ban hành)",
        "why": "Điều chỉnh CTĐT lần 3 dự án Mundus Stones (KCN Âu Lâu) đã ban hành tại QĐ 257/QĐ-BQLCKCN ngày 10/9/2026 (kccn-sct-vn ref 33 mục H) — cập nhật số/ngày, chỉ còn GCN đăng ký đầu tư điều chỉnh lần 3 là chưa có.",
        "since": "2026-09-10",
        "level": "FAIL",
        "only": ["kccn-sct-vn"],
    },
    {
        "id": "mundus-tien-do-quy-3-2026",
        # Tiến độ hoàn thành dự án Mundus Stones nay là quý IV/2027 (QĐ 257); quý III/2026 là mốc CŨ theo QĐ 140
        "pattern": r"^(?!.*(QĐ 140|quyết định số 140|140/QĐ-BQLCKCN|IV/2027|257|cũ|lịch sử|đối chiếu)).*Mundus[^\n]{0,160}(quý|Quý) III/2026",
        "why": "Tiến độ hoàn thành dự án Mundus Stones sau điều chỉnh lần 3 là quý IV/2027 (QĐ 257/QĐ-BQLCKCN 10/9/2026); mốc quý III/2026 chỉ được nhắc kèm QĐ 140 hoặc chữ 'cũ'/'lịch sử' (kccn-sct-vn ref 33 mục B.5).",
        "since": "2026-09-10",
        "level": "FAIL",
        "only": ["kccn-sct-vn"],
    },
    {
        "id": "qd334-khong-phai-qd333",
        # QĐ 334/QĐ-TTg 01/4/2023 = CHIẾN LƯỢC địa chất, khoáng sản, công nghiệp khai khoáng.
        # QĐ 333/QĐ-TTg 23/4/2024 = Kế hoạch thực hiện Quy hoạch khoáng sản (QĐ 866). Hai văn bản hay bị gõ lẫn.
        "pattern": r"^(?!.*334).*(QĐ|Quyết định số) ?333[^\n]{0,60}Chiến lược|^(?!.*333).*(QĐ|Quyết định số) ?334[^\n]{0,60}Kế hoạch thực hiện Quy hoạch khoáng sản",
        "why": "QĐ 334/QĐ-TTg ngày 01/4/2023 = Chiến lược địa chất, khoáng sản và công nghiệp khai khoáng đến 2030, tầm nhìn 2045; QĐ 333/QĐ-TTg ngày 23/4/2024 = Kế hoạch thực hiện Quy hoạch khoáng sản (QĐ 866). Đừng gán nội dung chéo (quy-hoach-ct-vn ref 10 mục VI; qlks-sct-vn ref 24 mục V).",
        "since": "2026-09-13",
        "level": "FAIL",
    },
    {
        "id": "qd154-het-vai-tro",
        # QĐ 154/QĐ-TTg 29/01/2022 chỉ kéo dài kỳ QH KS làm VLXD, xi măng ĐẾN KHI QĐ 1626/QĐ-TTg 15/12/2023 ban hành.
        "pattern": r"^(?!.*(1626|lịch sử|hết vai trò|hết hiệu lực|hồ sơ cũ|trước 15/12/2023|giải trình|thanh tra|kéo dài|không dẫn|Trích yếu)).*(QĐ|Quyết định số) ?154/QĐ-TTg",
        "why": "QĐ 154/QĐ-TTg ngày 29/01/2022 (kéo dài kỳ quy hoạch KS làm VLXD, xi măng) đã hết vai trò khi QĐ 1626/QĐ-TTg ngày 15/12/2023 được phê duyệt. Việc hiện nay dẫn QĐ 1626; chỉ nhắc QĐ 154 kèm chữ 'lịch sử'/'hồ sơ cũ' hoặc kèm QĐ 1626 (quy-hoach-ct-vn ref 10 mục V; qlks-sct-vn ref 24 mục IV).",
        "since": "2026-09-13",
        "level": "FAIL",
    },
    {
        "id": "ta-phoi-cong-suat-thap-phan",
        # QĐ 2581 in "967.434"/"8.473"; phải đọc là 967,434 và 8,473 ×10³ tấn/năm (ref 07 mục A.1).
        "pattern": r"967\.434 ?(nghìn tấn|×?\s?10³ tấn|103 tấn)|8\.473 ?(nghìn tấn|×?\s?10³ tấn|103 tấn)",
        "why": "Công suất khai thác mỏ Tả Phời theo QĐ 2581/QĐ-TTg phải ghi 967,434 ×10³ tấn quặng/năm (≈ 967.434 tấn/năm) và 8,473 ×10³ tấn tinh quặng/năm — không ghi '967.434 nghìn tấn/năm' (sẽ thành 967 triệu tấn/năm). Xem quy-hoach-ct-vn ref 07 mục A.1.",
        "since": "2026-09-13",
        "level": "FAIL",
    },
    {
        "id": "qd2581-ba-tinh",
        "pattern": r"QĐ 2581[^\n]{0,40}(chỉ|duy nhất)[^\n]{0,30}(Tả Phời|Lào Cai)",
        "why": "QĐ 2581/QĐ-TTg 24/11/2025 điều chỉnh QĐ 866 tại 03 khu vực của 03 tỉnh: vonfram Núi Pháo (Thái Nguyên, Phụ lục I), mỏ đồng Tả Phời (Lào Cai, Phụ lục II), bôxit Thọ Sơn - Thống Nhất (Đồng Nai, Phụ lục III). Phần Lào Cai là Phụ lục II (quy-hoach-ct-vn ref 07 mục A).",
        "since": "2026-09-13",
        "level": "WARN",
    },
    {
        "id": "qd836-khong-phai-quy-hoach",
        # QĐ 836/QĐ-BXD 14/10/2019 là KẾ HOẠCH TỔ CHỨC LẬP quy hoạch KS làm VLXD, không phải quy hoạch.
        # Quy hoạch thật là QĐ 1626/QĐ-TTg 15/12/2023.
        "pattern": r"(theo|căn cứ|tại) [^\n]{0,40}836/QĐ-BXD[^\n]{0,60}(quy hoạch khoáng sản|danh mục mỏ|trữ lượng)|Quy hoạch[^\n]{0,50}(ban hành|phê duyệt)[^\n]{0,30}(QĐ|Quyết định số) ?836/QĐ-BXD",
        "why": "QĐ 836/QĐ-BXD ngày 14/10/2019 là KẾ HOẠCH tổ chức lập quy hoạch KS làm VLXD (nội bộ Bộ Xây dựng), không có danh mục mỏ/trữ lượng. Quy hoạch KS làm VLXD là QĐ 1626/QĐ-TTg ngày 15/12/2023; từ 15/9/2026 đầu mối là Bộ Công Thương. Xem quy-hoach-ct-vn ref 10 mục V.2 và ref 01 mục 5.",
        "since": "2026-09-14",
        "level": "FAIL",
    },
    {
        "id": "kim-thanh-tham-tra-2021-88-bctt",
        # Chốt 30/9/2026: thiết kế BVTC 2021 mỏ chì - kẽm Cao Phạ (Cty CP Kim Thành) do Cty TNHH tư vấn và đầu tư
        # Sơn Thái lập, thẩm tra tại Báo cáo 88/BCTT-AH ngày 06/5/2021, Sở Công Thương Yên Bái thông báo thẩm định
        # tại VB 897/SCT-KTATMT ngày 18/5/2021. Số "28/BCTT-AH" là đọc nhầm.
        "pattern": r"^(?!.*(88/BCTT|lịch sử|sai|nhầm)).*\b28/BCTT-AH",
        "why": "Thẩm tra thiết kế 2021 mỏ chì - kẽm Cao Phạ (Kim Thành) là Báo cáo 88/BCTT-AH ngày 06/5/2021, không phải 28/BCTT-AH; khi viện dẫn nên dẫn thẳng VB 897/SCT-KTATMT ngày 18/5/2021 của Sở Công Thương Yên Bái (sd-vlncn-sct-vn anti-error 37e).",
        "since": "2026-09-30",
        "level": "FAIL",
        "only": ["sd-vlncn-sct-vn"],
    },
    {
        "id": "hnh-khoi-luong-container-bon-theo-giay-to",
        # Bạn chốt lại 08/10/2026: cột "Khối lượng vận chuyển" với container bồn ghi "Theo giấy tờ của phương tiện";
        # cách ghi "Không quá ... kg/chuyến" (02/10/2026) là lịch sử — hnh-sct-vn nguyên tắc 23. (Chuyển từ PR 129/111, 18/10/2026.)
        "pattern": r"^(?!.*(?:lịch sử|Lịch sử|08/10/2026)).*Không quá[^\n]{0,20}kg/chuyến",
        "why": "Giấy phép HHNH cho hàng đi bằng container bồn: cột khối lượng ghi 'Theo giấy tờ của phương tiện' (Bạn chốt lại 08/10/2026 — hnh-sct-vn nguyên tắc 23); 'Không quá ... kg/chuyến' chỉ ghi kèm 'lịch sử'.",
        "since": "2026-10-08",
        "level": "WARN",
        "only": ["hnh-sct-vn"],
    },
    {
        "id": "hnh-thoi-han-gp-dung-khoan-3-dieu-13",
        # Bạn chốt 08/10/2026: thời hạn GP vận chuyển HHNH cấp đúng khoản 3 Điều 13 NĐ 161 (theo đề nghị, tối đa 24 tháng,
        # không quá niên hạn); không khống chế theo mốc kiểm định, tập huấn — hnh-sct-vn nguyên tắc 25.
        "pattern": r"^(?!.*(?:lịch sử|Lịch sử|08/10/2026|KHÔNG|không)).*khống chế[^\n]{0,40}(?:hạn kiểm định|GCN tập huấn)",
        "why": "Từ 08/10/2026 thời hạn Giấy phép vận chuyển HHNH cấp đúng khoản 3 Điều 13 NĐ 161/2024, không khống chế theo mốc kiểm định, tập huấn (hnh-sct-vn nguyên tắc 25); dòng nói cách làm cũ ghi kèm 'lịch sử'.",
        "since": "2026-10-08",
        "level": "WARN",
        "only": ["hnh-sct-vn"],
    },
    {
        "id": "hnh-container-bon-khong-ghep-smrm",
        # Bạn chốt 02/10/2026 (vụ amoniac khan bằng container bồn): trong Giấy phép, dòng sơ mi rơ moóc
        # chở container viết riêng, mỗi container bồn một dòng riêng — hnh-sct-vn nguyên tắc 22, ref 16 mục 11.2.
        "pattern": r"kèm container dạng bồn số",
        "why": "Giấy phép HHNH cho hàng đi bằng container bồn: sơ mi rơ moóc và container bồn ghi thành các dòng riêng trong bảng 'Danh sách phương tiện vận chuyển và thiết bị chứa hàng' (hnh-sct-vn nguyên tắc 22).",
        "since": "2026-10-02",
        "level": "WARN",
        "only": ["hnh-sct-vn"],
    },
    {
        "id": "hnh-cap-trung-khong-dan-nd161",
        # Bạn chốt 19/10/2026: không cấp trùng phương tiện cho các đơn vị khác nhau (hnh-sct-vn nguyên tắc 28).
        # Đây là quy tắc quản lý của Sở; NĐ 161/2024 không có điều khoản trực tiếp cấm cấp trùng -> không viện dẫn NĐ 161 làm căn cứ cấm.
        "pattern": r"^(?!.*(?:KHÔNG viết|không có điều khoản)).*(?:không được|cấm) cấp trùng[^\n]{0,80}(?:Nghị định số 161|NĐ 161)",
        "why": "Không cấp trùng phương tiện là quy tắc quản lý của Sở (Bạn chốt 19/10/2026, hnh-sct-vn nguyên tắc 28); Nghị định 161/2024 không có điều khoản trực tiếp cấm, không viết như thể Nghị định cấm.",
        "since": "2026-10-19",
        "level": "WARN",
        "only": ["hnh-sct-vn"],
    },
    {
        "id": "hnh-tien-chat-loai-5-van-cap-phep",
        # Bài học 02/11/2026 (hnh-sct-vn nguyên tắc 30, sổ lỗi L001): "trừ VLNCN, tiền chất thuốc nổ" chỉ loại trừ trong loại 1;
        # tiền chất thuốc nổ loại 5.1 (amoni nitrat, clorat, perclorat, nitrat) VẪN cấp Giấy phép HHNH loại 5.
        # Dòng nói tiền chất thuốc nổ "không thuộc thủ tục / không thụ lý / chuyển đầu mối" mà không giới hạn "loại 1" thì báo.
        "pattern": r"^(?!.*(?:[Ll]oại 1|5\.1|[Ll]oại 5|lịch sử|L001)).*[Tt]iền chất thuốc nổ[^\n]{0,80}(?:KHÔNG thuộc|không thuộc|không thụ lý|chuyển đúng đầu mối|ngoài thẩm quyền)",
        "why": "Tiền chất thuốc nổ thuộc loại 5.1 vẫn cấp Giấy phép vận chuyển HHNH loại 5 (khoản 1 Điều 8 TT 38/2025 sửa tại TT 26/2026; tiền lệ 516/GP-BCT, 112/GP-HC, 5869/GP-SCT) — phần 'trừ tiền chất thuốc nổ' chỉ áp trong loại 1 (hnh-sct-vn nguyên tắc 30).",
        "since": "2026-11-02",
        "level": "WARN",
        "only": ["hnh-sct-vn"],
    },
    {
        "id": "data360x-sau-10-10-2026-la-egov",
        # Bạn báo 21/10/2026: từ 10/10/2026 văn bản đi, đến của Sở nằm trên EGOV (egov1.laocai.gov.vn); Data360X dừng ở lượt quét 10/10.
        # Dòng mô tả dây chuyền Data360X như đang chạy hằng ngày/hằng tuần mà không nhắc EGOV hay mốc 10/10 thì nhắc rà lại.
        "pattern": r"^(?!.*(?:EGOV|egov1|10/10/2026|lịch sử|trước ngày)).*Data360X[^\n]{0,80}(?:hằng ngày|hằng tuần|mỗi tuần|mỗi ngày|18h)",
        "why": "Từ 10/10/2026 văn bản mới nằm trên EGOV (egov1.laocai.gov.vn), Data360X dừng ở lượt quét 10/10/2026 (Bạn báo 21/10/2026); dây chuyền Data360X không còn chạy hằng ngày/hằng tuần.",
        "since": "2026-10-21",
        "level": "WARN",
    },
    {
        "id": "nd-96-2016-kem-nd-392",
        # Bạn gửi 22/10/2026: NĐ 392/2026/NĐ-CP ngày 20/10/2026 (hiệu lực 15/11/2026) sửa NĐ 96/2016/NĐ-CP về điều kiện ANTT
        # (k10, k11 Đ3; Đ21 cấp đổi khi hết hạn; Đ24 thẩm quyền cấp GCN ANTT; k3 Đ19 tài liệu PCCC). Bản gốc + .txt:
        # sd-vlncn-sct-vn/van-ban-goc/2026.10.20-392.2026.ND.CP-…; tóm tắt sd-vlncn-sct-vn ref 13. Dòng dẫn NĐ 96/2016 mà không
        # nhắc NĐ 392/2026 thì nhắc rà (WARN — trước 15/11/2026 bản cũ vẫn hiệu lực).
        "pattern": r"^(?!.*(?:392/2026|lịch sử|trước 15/11/2026)).*(?:NĐ|Nghị định(?: số)?)\s*96/2016",
        "why": "NĐ 96/2016/NĐ-CP (điều kiện ANTT) được sửa bởi NĐ 392/2026/NĐ-CP ngày 20/10/2026, hiệu lực 15/11/2026: ngành nghề có sử dụng VLNCN và TCTN (k10 Đ3), GCN hết hạn thì cấp đổi (Đ21), thẩm quyền Đ24 — dẫn kèm NĐ 392/2026 (sd-vlncn-sct-vn ref 13).",
        "since": "2026-10-20",
        "level": "WARN",
    },
    {
        "id": "hoa-chat-chua-uy-quyen-sau-4514",
        "pattern": r"(đến 10/2026[^\n]{0,60}chưa (ban hành|ủy quyền|có Quyết định ủy quyền)|CHƯA ban hành Quyết định ủy quyền|chưa có trong hồ sơ ủy quyền)",
        "why": "Từ 03/12/2026 UBND tỉnh đã ủy quyền Giám đốc Sở lĩnh vực hóa chất tại QĐ 4514/QĐ-UBND ngày 03/12/2026 (đến hết 31/12/2030; hc-sct-vn ref 24) — nhiệm vụ có tên trong Phụ lục do Sở ban hành, không trình Chủ tịch UBND tỉnh ký.",
        "since": "2026-12-03",
        "level": "FAIL",
        "only": ["hc-sct-vn"],
    },
    {
        "id": "panm-thu-hoi-sau-4514",
        "pattern": r"(PANM KHÔNG được ủy quyền|Phê duyệt PANM[^\n]{0,30}KHÔNG được ủy quyền|Thu hồi GP — ĐIỂM HỞ|QĐ phê duyệt PANM vẫn do Chủ tịch UBND tỉnh ký|vẫn trình Chủ tịch UBND tỉnh\.\*\*$)",
        "why": "Từ 03/12/2026 Giám đốc Sở phê duyệt PANM, có văn bản đồng ý, xác nhận và thu hồi giấy phép GP-SCT theo ủy quyền QĐ 4514/QĐ-UBND (Phụ lục I số 32, 29; sd-vlncn-sct-vn ref 16); chỉ thu hồi giấy phép GP-UBND còn trình Chủ tịch UBND tỉnh.",
        "since": "2026-12-03",
        "level": "FAIL",
        "only": ["sd-vlncn-sct-vn", "kho-vlncn-sct-vn"],
    },
]

EXCLUDE_PARTS = ("van-ban-goc", "vi-du-thuc-te", "examples", "templates")
EXCLUDE_NAME = ("nd30-phu-luc",)  # bản chép nguyên văn VBQPPL — không sửa theo quy ước nội bộ


def iter_files():
    for pj in sorted(REPO.glob("*/.claude-plugin/plugin.json")):
        plugin = pj.parent.parent.name
        skill_dir = REPO / plugin / "skills" / plugin
        if not skill_dir.exists():
            continue
        for f in sorted(skill_dir.rglob("*.md")):
            rel = f.relative_to(skill_dir).as_posix()
            if rel.startswith("CHANGELOG") or any(p in rel.split("/") for p in EXCLUDE_PARTS) \
                    or any(x in f.name for x in EXCLUDE_NAME):
                continue
            yield plugin, f, rel


def main():
    args = sys.argv[1:]
    if "--list" in args:
        for r in RULES:
            print(f"[{r['level']}] {r['id']} (từ {r['since']}): {r['why']}")
        return 0
    show_warn = "--warn" in args
    compiled = [(r, re.compile(r["pattern"], re.I)) for r in RULES]
    fails, warns = [], []
    for plugin, f, rel in iter_files():
        try:
            lines = f.read_text(encoding="utf-8").split("\n")
        except UnicodeDecodeError:
            lines = f.read_text(encoding="utf-8", errors="ignore").split("\n")
        for n, raw in enumerate(lines, 1):
            line = unicodedata.normalize("NFC", raw)
            if ALLOW_LINE.search(line):
                continue
            for r, rx in compiled:
                if r.get("only") and plugin not in r["only"]:
                    continue
                if plugin in r.get("skip", []):
                    continue
                if rel in r.get("skip_rel", []):
                    continue
                m = rx.search(line)
                if m:
                    item = (r["id"], f"{plugin}/{rel}:{n}", m.group(0)[:60], r["why"])
                    (fails if r["level"] == "FAIL" else warns).append(item)
    for lv, items in (("FAIL", fails), ("WARN", warns if show_warn else [])):
        for rid, loc, hit, why in items:
            print(f"[{lv} {rid}] {loc}: «{hit}»\n    → {why}")
    print(f"\ncheck_facts: {len(fails)} FAIL, {len(warns)} WARN "
          f"({'hiện' if show_warn else 'ẩn — dùng --warn để xem'})")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
