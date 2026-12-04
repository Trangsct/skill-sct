#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_thanh_toan_vbqppl.py — Dựng BỘ BIỂU THANH TOÁN kinh phí xây dựng văn bản quy phạm pháp luật
(bảng kê chi tiết + các danh sách lĩnh tiền + bảng tổng hợp Excel) từ một tệp cấu hình JSON.

Dùng lại cho mọi lần thanh toán xây dựng VBQPPL (Nghị quyết HĐND tỉnh, Quyết định UBND tỉnh) do Sở chủ trì
soạn thảo. Quy trình, mức chi Nghị quyết 01/2026/NQ-HĐND, cách chia, người ký, các lỗi đã gặp:
reference/thanh-toan-kinh-phi-vbqppl.md (ĐỌC TRƯỚC). Cấu hình mẫu: examples/thanh-toan/vi-du-quyet-dinh-ubnd.json.

Chạy:  python3 scripts/build_thanh_toan_vbqppl.py <cau-hinh.json> <thư mục ra>
Sau đó: zip -d từng .docx '*/'; recalc.py (skill xlsx) cho tệp tổng hợp; render PDF xem lại trang.

Thể thức (Bạn chốt trong phiên 04/12/2026): Times New Roman; bảng nền trắng, mọi ô căn giữa dọc, dòng tiêu đề lặp;
gạch dưới tên cơ quan và tiêu ngữ; dòng ngày để trống ngày ("ngày      tháng 12 năm 2026"); khoảng ký giữa chức danh và
họ tên cao 4 cm; khối ký luôn đi cùng hai dòng cuối bảng (không để khối ký đứng riêng một trang).
"""
import argparse
import json
import os
import sys
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

FONT = "Times New Roman"
NGAY = ""
OUT = "."


def tien(n):
    return f"{n:,}".replace(",", ".")


def fnt(run, size=13, bold=False, italic=False):
    run.font.name = FONT
    run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), FONT)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic


def para(container, text="", size=13, bold=False, italic=False, align=None, before=0, after=0,
         line=None):
    p = container.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line if line else 1.0
    if align is not None:
        p.alignment = align
    if text:
        fnt(p.add_run(text), size, bold, italic)
    return p


def cell_text(cell, text, size=13, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.LEFT):
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing = 1.0
    p.alignment = align
    if text:
        fnt(p.add_run(text), size, bold, italic)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER


def set_borders(table, on=True):
    tblPr = table._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{side}")
        e.set(qn("w:val"), "single" if on else "nil")
        if on:
            e.set(qn("w:sz"), "4")
            e.set(qn("w:space"), "0")
            e.set(qn("w:color"), "000000")
        b.append(e)
    tblPr.append(b)


def widths(table, cms):
    table.autofit = False
    tblPr = table._tbl.tblPr
    lay = OxmlElement("w:tblLayout")
    lay.set(qn("w:type"), "fixed")
    tblPr.append(lay)
    for row in table.rows:
        for c, w in zip(row.cells, cms):
            c.width = Cm(w)
    grid = table._tbl.tblGrid
    for gc, w in zip(grid.findall(qn("w:gridCol")), cms):
        gc.set(qn("w:w"), str(int(w * 567)))


def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    e = OxmlElement("w:tblHeader")
    e.set(qn("w:val"), "true")
    trPr.append(e)


def cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    e = OxmlElement("w:cantSplit")
    e.set(qn("w:val"), "true")
    trPr.append(e)


def gach(cell, indent_cm):
    p = cell.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.left_indent = Cm(indent_cm)
    pf.right_indent = Cm(indent_cm)
    pPr = p._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    bot = OxmlElement("w:bottom")
    bot.set(qn("w:val"), "single")
    bot.set(qn("w:sz"), "6")
    bot.set(qn("w:space"), "1")
    bot.set(qn("w:color"), "000000")
    bdr.append(bot)
    pPr.append(bdr)
    r = p.add_run()
    fnt(r, 2)


def new_doc():
    d = Document()
    s = d.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    s.top_margin, s.bottom_margin = Cm(2), Cm(2)
    s.left_margin, s.right_margin = Cm(3), Cm(2)
    st = d.styles["Normal"]
    st.font.name = FONT
    st.element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), FONT)
    st.font.size = Pt(13)
    st.paragraph_format.space_after = Pt(0)
    # bỏ đoạn trống mặc định
    if d.paragraphs: d._body._body.remove(d.paragraphs[0]._p)
    return d


def quoc_hieu(d, ngay_o_dau=False):
    t = d.add_table(rows=2 if ngay_o_dau else 1, cols=2)
    set_borders(t, False)
    widths(t, [5.6, 10.4])
    L, R = t.rows[0].cells
    cell_text(L, "UBND TỈNH LÀO CAI", 13, align=WD_ALIGN_PARAGRAPH.CENTER)
    p = L.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fnt(p.add_run("SỞ CÔNG THƯƠNG"), 13, True)
    gach(L, 1.6)
    cell_text(R, "CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM", 12, True, align=WD_ALIGN_PARAGRAPH.CENTER)
    p = R.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fnt(p.add_run("Độc lập - Tự do - Hạnh phúc"), 14, True)
    gach(R, 2.15)
    for c in (L, R):
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
        for pp in c.paragraphs:
            pp.paragraph_format.space_before = Pt(0)
            pp.paragraph_format.space_after = Pt(0)
    if ngay_o_dau:
        c = t.rows[1].cells[1]
        cell_text(c, NGAY, 14, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER)
        c.paragraphs[0].paragraph_format.space_before = Pt(6)


def tieu_de(d, loai, trich):
    para(d, loai, 14, True, align=WD_ALIGN_PARAGRAPH.CENTER, before=18)
    para(d, trich, 14, True, align=WD_ALIGN_PARAGRAPH.CENTER, before=0, after=12)


def cell_margin0(table):
    tblPr = table._tbl.tblPr
    m = OxmlElement("w:tblCellMar")
    for side in ("left", "right"):
        e = OxmlElement(f"w:{side}")
        e.set(qn("w:w"), "28"); e.set(qn("w:type"), "dxa")
        m.append(e)
    tblPr.append(m)


def khoi_ky(d, ds, upper=False, truoc=None):
    if truoc:
        p = para(d, truoc, 14, italic=True, align=WD_ALIGN_PARAGRAPH.RIGHT, before=10, after=4)
        p.paragraph_format.keep_with_next = True
    else:
        p = para(d, "", 13)
        p.paragraph_format.keep_with_next = True
    n = len(ds)
    t = d.add_table(rows=3, cols=n)
    set_borders(t, False)
    cell_margin0(t)
    widths(t, [16.0 / n] * n)
    for i, (cd, ten) in enumerate(ds):
        cell_text(t.rows[0].cells[i], cd.upper() if upper else cd, 13, True, align=WD_ALIGN_PARAGRAPH.CENTER)
        t.rows[0].cells[i].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
        cell_text(t.rows[1].cells[i], "", 13)
        cell_text(t.rows[2].cells[i], ten, 13, True, align=WD_ALIGN_PARAGRAPH.CENTER)
    t.rows[1].height = Cm(4.0)
    for r in t.rows:
        cant_split(r)
        for c in r.cells:
            for pp in c.paragraphs:
                pp.paragraph_format.keep_with_next = True


C = WD_ALIGN_PARAGRAPH.CENTER
Rt = WD_ALIGN_PARAGRAPH.RIGHT
Lt = WD_ALIGN_PARAGRAPH.LEFT


def bang(d, header, cms):
    t = d.add_table(rows=1, cols=len(header))
    set_borders(t, True)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for c, h in zip(t.rows[0].cells, header):
        cell_text(c, h, 13, True, align=C)
    repeat_header(t.rows[0])
    t._cms = cms
    return t


def dong(t, vals, bold=False, italic=False, aligns=None, merge=None):
    r = t.add_row()
    cant_split(r)
    cells = r.cells
    if merge:
        a, b = merge
        cells[a].merge(cells[b])
    aligns = aligns or [C] * len(vals)
    done = set()
    for i, (v, al) in enumerate(zip(vals, aligns)):
        c = r.cells[i]
        if id(c._tc) in done:
            continue
        done.add(id(c._tc))
        b = bold[i] if isinstance(bold, (list, tuple)) else bold
        cell_text(c, v, 13, b, italic, align=al)
    return r


def xong_bang(t):
    widths(t, t._cms)
    for r in t.rows[-2:]:
        for c in r.cells:
            for pp in c.paragraphs:
                pp.paragraph_format.keep_with_next = True


def ghi(d, ten):
    path = os.path.join(OUT, ten)
    d.save(path)
    print("saved", path)




# ======================================================================
# Đọc số thành chữ (tiếng Việt), dùng cho dòng "Bằng chữ"
# ======================================================================
SO = ["không", "một", "hai", "ba", "bốn", "năm", "sáu", "bảy", "tám", "chín"]


def _ba_so(n, day_du):
    tr, ch, dv = n // 100, (n // 10) % 10, n % 10
    out = []
    if day_du or tr:
        out += [SO[tr], "trăm"]
    if ch == 0:
        if dv and (day_du or tr):
            out.append("linh")
    elif ch == 1:
        out.append("mười")
    else:
        out += [SO[ch], "mươi"]
    if dv:
        if dv == 1 and ch > 1:
            out.append("mốt")
        elif dv == 5 and ch > 0:
            out.append("lăm")
        elif dv == 4 and ch > 1:
            out.append("tư")
        else:
            out.append(SO[dv])
    return out


def bang_chu(n):
    """6.300.000 -> 'Sáu triệu ba trăm nghìn đồng'; số tròn triệu thêm 'chẵn'."""
    if n == 0:
        return "Không đồng"
    nhom = []
    x = n
    while x:
        nhom.append(x % 1000)
        x //= 1000
    don_vi = ["", "nghìn", "triệu", "tỷ"]
    words = []
    for i in range(len(nhom) - 1, -1, -1):
        g = nhom[i]
        if g == 0:
            continue
        words += _ba_so(g, day_du=(i != len(nhom) - 1))
        if don_vi[i]:
            words.append(don_vi[i])
    s = " ".join(words)
    s = s[0].upper() + s[1:] + " đồng"
    if n % 1_000_000 == 0:
        s += " chẵn"
    return s + "./."


# ======================================================================
# Chia tiền
# ======================================================================
def chia(muc, nguoi):
    """Trả [(tên, số tiền)] cho một mục.

    - muc["chia"] = {tên: số tiền} thì dùng nguyên (phải cộng đúng tổng).
    - Ngược lại: muc["ld"] (phần lãnh đạo Sở) chia đều cho người nhom "ld";
      phần còn lại chia đều cho người nhom "cv"; làm tròn xuống 100.000 đồng,
      phần lẻ cộng 100.000 đồng cho người xếp trên (thứ tự trong "nguoi").
    """
    tong = muc["tong"]
    if muc.get("chia"):
        out = [(n["ten"], muc["chia"][n["ten"]]) for n in nguoi if n["ten"] in muc["chia"]]
        assert sum(v for _, v in out) == tong, f"{muc['ma']}: chia tay không khớp tổng"
        return out

    def deu(so_tien, ds):
        if not ds or not so_tien:
            return []
        k = len(ds)
        moi = (so_tien // k) // 100_000 * 100_000
        du = (so_tien - moi * k) // 100_000
        assert moi * k + du * 100_000 == so_tien, "số tiền phải chẵn 100.000 đồng"
        return [(t, moi + (100_000 if i < du else 0)) for i, t in enumerate(ds)]

    ld = [n["ten"] for n in nguoi if n.get("nhom") == "ld"]
    cv = [n["ten"] for n in nguoi if n.get("nhom") == "cv"]
    phan_ld = muc.get("ld", 0) if ld else 0
    out = deu(phan_ld, ld) + deu(tong - phan_ld, cv)
    assert sum(v for _, v in out) == tong
    return out


def s(lst):
    return sum(v for _, v in lst)


# ======================================================================
# Dựng các tệp
# ======================================================================
def bang_ke(cfg, M):
    d = new_doc()
    quoc_hieu(d, ngay_o_dau=True)
    tieu_de(d, "BẢNG KÊ", "Chi tiết các khoản chi hỗ trợ xây dựng " + cfg["van_ban"])
    t = bang(d, ["STT", "Nội dung chi", "Thực hiện", "Mức chi (đồng)"], [1.3, 6.8, 4.9, 3.0])
    AL = [C, Lt, Lt, Rt]
    tong = 0
    for i, dong_bk in enumerate(cfg["bang_ke"], 1):
        if "nhom" in dong_bk:                 # mục có mục con (vd chỉnh lý 04 lần)
            con = [M[m] for m in dong_bk["nhom"]]
            st = sum(s(x["chia"]) for x in con)
            dong(t, [str(i), dong_bk["ten"], "", tien(st)], bold=True, aligns=AL)
            for x in con:
                dong(t, ["", x["ten_bk"], "", tien(s(x["chia"]))], bold=True, italic=True, aligns=AL)
                for ten, v in x["chia"]:
                    dong(t, ["", "", ten, tien(v)], aligns=AL)
        else:
            x = M[dong_bk["muc"]]
            st = s(x["chia"])
            dong(t, [str(i), dong_bk.get("ten", x["ten_bk"]), "", tien(st)], bold=True, aligns=AL)
            for ten, v in x["chia"]:
                dong(t, ["", "", ten, tien(v)], aligns=AL)
        tong += st
    dong(t, ["Tổng cộng", "", "", tien(tong)], bold=True, aligns=[C, C, C, Rt], merge=(0, 2))
    dong(t, ["Bằng chữ: " + bang_chu(tong), "", "", ""], italic=True, aligns=[Lt] * 4, merge=(0, 3))
    xong_bang(t)
    khoi_ky(d, [tuple(x) for x in cfg["ky_bang_ke"]], upper=True)
    ghi(d, cfg["tep_bang_ke"])
    return tong


def ds_don(cfg, ten_file, trich, lst):
    chuc = {n["ten"]: n["chuc"] for n in cfg["nguoi"]}
    d = new_doc()
    quoc_hieu(d)
    tieu_de(d, "DANH SÁCH", trich)
    t = bang(d, ["STT", "Người thực hiện", "Số tiền (đồng)", "Ký nhận"], [1.3, 8.2, 3.2, 3.3])
    for i, (ten, v) in enumerate(lst, 1):
        r = dong(t, [str(i), f"{ten} - {chuc[ten]}", tien(v), ""], aligns=[C, Lt, Rt, C])
        r.height = Cm(1.0)
    dong(t, ["Tổng cộng", "", tien(s(lst)), ""], bold=True, aligns=[C, C, Rt, C], merge=(0, 1))
    dong(t, ["Bằng chữ: " + bang_chu(s(lst)), "", "", ""], italic=True, aligns=[Lt] * 4, merge=(0, 3))
    xong_bang(t)
    khoi_ky(d, [tuple(x) for x in cfg["ky_ds"]], truoc=NGAY)
    ghi(d, ten_file)


def ds_nhieu(cfg, ten_file, trich, muc_list):
    thu_tu = [n["ten"] for n in cfg["nguoi"]]
    d = new_doc()
    quoc_hieu(d)
    tieu_de(d, "DANH SÁCH", trich)
    t = bang(d, ["STT", "Nội dung thực hiện", "Người thực hiện", "Số tiền (đồng)", "Ký nhận"],
             [1.3, 6.0, 4.5, 2.5, 1.7])
    AL = [C, Lt, Lt, Rt, C]
    tong = {}
    for i, (nd, lst) in enumerate(muc_list, 1):
        dong(t, [str(i), nd, "", tien(s(lst)), ""], bold=True, aligns=AL)
        for ten, v in lst:
            dong(t, ["", "", ten, tien(v), ""], aligns=AL)
            tong[ten] = tong.get(ten, 0) + v
    so = "+".join(str(i) for i in range(1, len(muc_list) + 1))
    tong_all = sum(s(l) for _, l in muc_list)
    dong(t, ["", f"Tổng cộng theo người thực hiện ({so})", "", tien(tong_all), ""], bold=True, aligns=AL)
    for ten in [x for x in thu_tu if x in tong]:
        r = dong(t, ["", "", ten, tien(tong[ten]), ""], aligns=AL)
        r.height = Cm(0.9)
    dong(t, ["Bằng chữ: " + bang_chu(tong_all), "", "", "", ""], italic=True, aligns=[Lt] * 5, merge=(0, 4))
    xong_bang(t)
    khoi_ky(d, [tuple(x) for x in cfg["ky_ds"]], truoc=NGAY)
    ghi(d, ten_file)


# Danh mục hoạt động nhiệm vụ soạn thảo, Phụ lục II Nghị quyết 01/2026/NQ-HĐND tỉnh Lào Cai (mục A, 1–12)
HOAT_DONG = [
    ("a", "TK", "Xây dựng báo cáo tổng kết thi hành pháp luật theo quy định tại điểm b, c, d khoản 1 Điều 21 của Luật Ban hành văn bản quy phạm pháp luật (gọi tắt là Luật)"),
    ("b", "TT_QHXH", "Xây dựng báo cáo đánh giá thực trạng quan hệ xã hội có liên quan đến dự thảo văn bản tại điểm b, c, d khoản 1 Điều 21 của Luật."),
    ("c", "TT", "Xây dựng Tờ trình"),
    ("d", "DT", "Xây dựng dự thảo văn bản quy phạm pháp luật"),
    ("e", "DGTD", "Xây dựng Báo cáo đánh giá tác động của chính sách trong dự thảo trong trường hợp soạn thảo Nghị quyết theo quy định tại điểm d khoản 1 Điều 21 Luật."),
    ("f", "SS", "Xây dựng bản so sánh, thuyết minh nội dung dự thảo"),
    ("g", "TTHC", "Xây dựng bản đánh giá thủ tục hành chính, việc phân cấp, thực hiện nhiệm vụ, quyền hạn được phân cấp, việc ứng dụng, thúc đẩy phát triển khoa học, công nghệ, đổi mới sáng tạo và chuyển đổi số (nếu có)"),
    ("h", "VB", "Tổ chức họp tham gia ý kiến hoặc lấy ý kiến tham gia bằng văn bản của các cơ quan, tổ chức khác ngoài cơ quan/đơn vị chủ trì soạn thảo. Trong đó lấy ý kiến của 04 cơ quan bắt buộc gồm Sở Tài chính, Sở Nội vụ, Sở Tư pháp, Sở Khoa học và Công nghệ"),
    ("i", "DANG", "Lấy ý kiến cơ quan Đảng có thẩm quyền"),
    ("k", "GY", "Xây dựng bản tổng hợp, tiếp thu, giải trình ý kiến góp ý"),
    ("l", "TD", "Xây dựng bản tổng hợp, tiếp thu giải trình ý kiến thẩm định"),
    ("m", "UB", "Chi lấy ý kiến thành viên UBND, Lãnh đạo UBND"),
]


def tong_hop_xlsx(cfg, M):
    """Bảng tổng hợp theo mẫu Phụ lục 'Kinh phí chi tiết các hoạt động…' (nghìn đồng).
    Mỗi bộ một tệp riêng — các bộ thanh toán khác nhau KHÔNG cộng chung (Bạn chốt 04/12/2026)."""
    import openpyxl
    from openpyxl.styles import Font, Alignment, Border, Side
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Tong hop"
    f = lambda **k: Font(name=FONT, size=k.pop("size", 12), **k)
    vien = Side(style="thin", color="000000")
    bd = Border(left=vien, right=vien, top=vien, bottom=vien)
    for col, w in zip("ABCDEFG", [6.9, 57.7, 35.4, 9.5, 9.5, 16, 10]):
        ws.column_dimensions[col].width = w
    ws.merge_cells("A1:G1"); ws["A1"] = "Phụ lục"
    ws.merge_cells("A2:G2"); ws["A2"] = cfg.get("tieu_de_tong_hop", "Kinh phí chi tiết các hoạt động thực hiện nhiệm vụ soạn thảo văn bản quy phạm pháp luật")
    for a, sz in (("A1", 14), ("A2", 13)):
        ws[a].font = f(size=sz, bold=True)
        ws[a].alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[2].height = 33
    ws.merge_cells("D3:G3"); ws["D3"] = "Đơn vị tính: nghìn đồng"
    ws["D3"].font = f(size=11, italic=True); ws["D3"].alignment = Alignment(horizontal="right", vertical="center")
    for rg, v in (("A4:A6", "STT"), ("B4:B6", "Hoạt động"), ("C4:C6", "Sản phẩm"),
                  ("D4:F5", cfg.get("cot_muc_chi", "Mức khoán chi theo Nghị quyết 01/2026/NQ-HĐND ngày 09/02/2026 của HĐND tỉnh Lào Cai")),
                  ("G4:G6", "Ghi chú")):
        ws.merge_cells(rg); ws[rg.split(":")[0]] = v
    ws["D6"], ws["E6"], ws["F6"] = "Sửa đổi, bổ sung", "Bãi bỏ", "Xây dựng mới hoặc ban hành thay thế"
    for r in range(4, 7):
        ws.row_dimensions[r].height = 33 if r < 6 else 48
    cot = {"sua_doi": "D", "bai_bo": "E", "moi": "F"}[cfg.get("loai_xay_dung", "moi")]
    ws["A7"] = 1; ws["B7"] = cfg["van_ban"]; ws[f"{cot}7"] = f"=SUM({cot}8:{cot}19)"
    san_pham = cfg.get("san_pham", {})
    for i, (ky, ma, hd) in enumerate(HOAT_DONG):
        r = 8 + i
        ws[f"A{r}"] = ky; ws[f"B{r}"] = hd; ws[f"C{r}"] = san_pham.get(ma)
        nhom = cfg.get("tong_hop_gop", {}).get(ma, [ma])
        so = sum(s(M[x]["chia"]) for x in nhom if x in M)
        if so:
            ws[f"{cot}{r}"] = so // 1000
        ws.row_dimensions[r].height = 47.25
    for row in ws.iter_rows(min_row=4, max_row=19, max_col=7):
        for c in row:
            c.border = bd
            c.font = f(bold=(c.row in (4, 5, 6, 7)))
            c.alignment = Alignment(horizontal="center" if c.column in (1, 3) or c.row < 7 else ("right" if c.column >= 4 else "left"),
                                    vertical="center", wrap_text=True)
            if c.column >= 4 and c.row >= 7:
                c.number_format = "#,##0"
    ws.print_title_rows = "4:6"
    ws.page_setup.orientation = "landscape"; ws.page_setup.paperSize = 9
    ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    p = os.path.join(OUT, cfg["tep_tong_hop"])
    wb.save(p)
    print("saved", p, "(chạy recalc.py của skill xlsx để có giá trị công thức)")


def main():
    global OUT, NGAY
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cau_hinh", help="tệp JSON cấu hình một bộ thanh toán")
    ap.add_argument("thu_muc_ra")
    a = ap.parse_args()
    cfg = json.load(open(a.cau_hinh, encoding="utf-8"))
    OUT = a.thu_muc_ra
    os.makedirs(OUT, exist_ok=True)
    NGAY = cfg["ngay"]
    M = {}
    for m in cfg["muc"]:
        m["chia"] = chia(m, cfg["nguoi"])
        M[m["ma"]] = m
    tong = bang_ke(cfg, M)
    assert tong == sum(s(m["chia"]) for m in cfg["muc"]), "bảng kê thiếu mục"
    for ds in cfg["danh_sach"]:
        muc = [M[x] for x in ds["muc"]]
        if len(muc) == 1:
            ds_don(cfg, ds["tep"], ds["tieu_de"], muc[0]["chia"])
        else:
            ds_nhieu(cfg, ds["tep"], ds["tieu_de"], [(x["ten_ds"], x["chia"]) for x in muc])
    if cfg.get("tep_tong_hop"):
        tong_hop_xlsx(cfg, M)
    # tổng theo người
    tn = {}
    for m in cfg["muc"]:
        for ten, v in m["chia"]:
            tn[ten] = tn.get(ten, 0) + v
    print("TỔNG BỘ:", tien(tong))
    for n in cfg["nguoi"]:
        if n["ten"] in tn:
            print(f"  {n['ten']}: {tien(tn[n['ten']])}")


if __name__ == "__main__":
    main()
