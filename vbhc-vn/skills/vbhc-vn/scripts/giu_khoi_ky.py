#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""giu_khoi_ky.py — khóa khối Nơi nhận - ký không nhảy, không gãy trang, và ĐO khoảng dư cuối trang ký.

Vụ 01/12/2026 (sổ lỗi L021): công văn dựng xong vừa khít 2 trang trên bản dựng kiểm tra (LibreOffice); mở bằng Word
thì khối ký nhảy sang trang 3. Trong một ngày lặp lại nhiều lần vì chỉ rút từng dòng cho "vừa trang". Hai nguyên nhân:
(1) Word và LibreOffice ngắt dòng lệch nhau vài dòng mỗi trang, bản dựng vừa khít không bảo đảm Word cũng vừa;
(2) hàng bảng ký không khóa nên tên người ký rớt riêng sang trang sau.

Script làm hai việc:
  A. KHÓA (sửa tại chỗ): hàng bảng Nơi nhận - ký `cantSplit`; mọi đoạn trong bảng ký `keepNext`; CHỈ đoạn thân cuối
     (câu kết) và dòng trống trước bảng ký `keepNext` — nếu tràn thì câu kết đi cùng khối ký, không rớt riêng tên
     người ký. KHÔNG khóa dài hơn: vụ 01/12/2026 lần 2, khóa cả đề mục cuối + các gạch đầu dòng + câu kết thành một
     chuỗi keepNext thì Word đẩy nguyên mục cuối sang trang sau, để trống nửa trang trước.
  B. ĐO: dựng PDF, tìm trang có tên người ký, tính số dòng còn dư dưới khối ký. Mức dư tối thiểu = 3 dòng nhân số
     trang tính đến trang ký (2 trang cần 6 dòng) vì Word lệch bản dựng LibreOffice 1-2 dòng mỗi trang và đề mục
     cuối trang có thể bị đẩy sang trang sau. Dư dưới mức → KHÔNG ĐẠT: rút thân, dồn trang, không giao bản "vừa khít".

    python3 scripts/giu_khoi_ky.py file.docx              # khóa + đo
    python3 scripts/giu_khoi_ky.py file.docx --check      # chỉ đo, không sửa
    python3 scripts/giu_khoi_ky.py file.docx --du 8       # đặt mức dư tối thiểu (dòng) thay cho 3 dòng x số trang

Thoát mã 0 = đạt; 1 = khối ký gãy trang, đứng một mình đầu trang, hoặc dư cuối trang dưới mức; 2 = lỗi đọc file.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph

CHUC_DANH = re.compile(r"^(KT\.|TM\.|TL\.|TUQ\.|Q\.)?\s*(GIÁM ĐỐC|PHÓ GIÁM ĐỐC|CHỦ TỊCH|PHÓ CHỦ TỊCH|TRƯỞNG PHÒNG|"
                       r"PHÓ TRƯỞNG PHÒNG|CHÁNH VĂN PHÒNG|TRƯỞNG ĐOÀN|TRƯỞNG BAN)\b")


def nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s or "")


def bang_ky(doc):
    """Bảng có ô 'Nơi nhận' (ưu tiên) hoặc bảng cuối có dòng chức danh ký."""
    for t in doc.tables:
        if re.search(r"Nơi\s+nhận", nfc(t._tbl.xpath("string(.)"))):
            return t
    for t in reversed(doc.tables):
        if any(CHUC_DANH.match(nfc(p.text).strip()) for r in t.rows for c in r.cells for p in c.paragraphs):
            return t
    return None


def ten_nguoi_ky(t) -> str:
    """Đoạn có chữ cuối cùng của ô ký (ô có dòng chức danh)."""
    for r in t.rows:
        for c in r.cells:
            ds = [nfc(p.text).strip() for p in c.paragraphs]
            if any(CHUC_DANH.match(x) for x in ds):
                co_chu = [x for x in ds if x]
                return co_chu[-1] if co_chu else ""
    return ""


def khoa(doc) -> int:
    """Khóa khối ký. Trả về số thuộc tính đã thêm."""
    t = bang_ky(doc)
    if t is None:
        return 0
    n = 0
    for row in t.rows:
        tr_pr = row._tr.get_or_add_trPr()
        if tr_pr.find(qn("w:cantSplit")) is None:
            tr_pr.append(OxmlElement("w:cantSplit"))
            n += 1
        for c in row.cells:
            for p in c.paragraphs:
                if not p.paragraph_format.keep_with_next:
                    p.paragraph_format.keep_with_next = True
                    n += 1
    el, co_chu = t._tbl.getprevious(), 0
    while el is not None and el.tag == qn("w:p") and co_chu < 1:
        p = Paragraph(el, t._parent)
        if not p.paragraph_format.keep_with_next:
            p.paragraph_format.keep_with_next = True
            n += 1
        if p.text.strip():
            co_chu += 1
        el = el.getprevious()
    return n


def dung_pdf(docx: Path, thu_muc: Path) -> Path | None:
    try:
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(thu_muc), str(docx)],
                       capture_output=True, timeout=180)
    except (OSError, subprocess.TimeoutExpired):
        return None
    pdf = thu_muc / (docx.stem + ".pdf")
    return pdf if pdf.exists() else None


def do(docx: Path, pdf: Path | None = None) -> dict:
    """Đo trên bản dựng PDF. Trả dict: tim_thay, trang_ky, tong_trang, gay (chức danh và tên khác trang),
    mot_minh (trang ký không có dòng thân nào trước khối ký), du_dong (số dòng còn dư dưới tên người ký)."""
    doc = Document(str(docx))
    t = bang_ky(doc)
    kq = {"tim_thay": t is not None, "trang_ky": None, "tong_trang": None, "gay": False, "mot_minh": False,
          "du_dong": None, "ten": ""}
    if t is None:
        return kq
    ten = ten_nguoi_ky(t)
    kq["ten"] = ten
    sec = doc.sections[-1]
    le_duoi = sec.bottom_margin.pt if sec.bottom_margin else 56.7
    with tempfile.TemporaryDirectory() as tmp:
        if pdf is None or not Path(pdf).exists():
            pdf = dung_pdf(docx, Path(tmp))
        if pdf is None:
            return kq
        r = subprocess.run(["pdftotext", "-bbox-layout", str(pdf), "-"], capture_output=True, text=True)
    trang = re.split(r"<page ", r.stdout)[1:]
    kq["tong_trang"] = len(trang)
    tu_ten = [w for w in nfc(ten).split() if w]
    trang_ten = trang_cd = None
    y_ten = y_cd = None
    for i, tr in enumerate(trang):
        cao = float(re.search(r'height="([\d.]+)"', tr).group(1))
        dong = [(float(m.group(1)), float(m.group(2)), nfc(re.sub(r"<[^>]+>", " ", m.group(3))).split())
                for m in re.finditer(r'<line [^>]*yMin="([\d.]+)"[^>]*yMax="([\d.]+)"[^>]*>(.*?)</line>', tr, flags=re.S)]
        for y0, y1, chu in dong:
            cau = " ".join(chu)
            if CHUC_DANH.match(cau.strip()) and trang_cd is None or (CHUC_DANH.match(cau.strip()) and i >= (trang_cd or 0)):
                trang_cd, y_cd = i, y0
            if tu_ten and cau.strip().endswith(" ".join(tu_ten)):
                trang_ten, y_ten = i, y1
                kq["du_dong"] = round((cao - le_duoi - y1) / 16.0, 1)  # 1 dòng cỡ 13-14 ≈ 16 pt
                kq["mot_minh"] = not any(y1b < (y_cd if trang_cd == i and y_cd else y0) - 2 and len(" ".join(c)) > 30
                                         for _, y1b, c in dong)
    kq["trang_ky"] = None if trang_ten is None else trang_ten + 1
    kq["gay"] = trang_ten is not None and trang_cd is not None and trang_ten != trang_cd
    return kq


def muc_du(trang_ky: int | None) -> float:
    """Mức dư tối thiểu: 3 dòng cho mỗi trang tính đến trang ký, trần 9 dòng."""
    return float(min(9, 3 * max(1, trang_ky or 1)))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("docx")
    ap.add_argument("--check", action="store_true", help="chỉ đo, không sửa file")
    ap.add_argument("--du", type=float, default=None, help="số dòng dư tối thiểu dưới khối ký (mặc định 3 x số trang tính đến trang ký)")
    a = ap.parse_args()
    path = Path(a.docx)
    if not path.exists():
        print(f"LỖI: không tìm thấy {path}", file=sys.stderr)
        return 2
    if not a.check:
        doc = Document(str(path))
        n = khoa(doc)
        if n:
            doc.save(str(path))
        print(f"khóa khối ký: thêm {n} thuộc tính (cantSplit, keepNext)")
    kq = do(path)
    if not kq["tim_thay"]:
        print("không tìm thấy bảng Nơi nhận - ký (kiểm tra thủ công)")
        return 0
    if kq["trang_ky"] is None:
        print("không dựng được PDF hoặc không thấy tên người ký trên bản dựng (kiểm tra thủ công)")
        return 0
    loi = []
    if kq["gay"]:
        loi.append("khối ký GÃY trang: chức danh và tên người ký khác trang")
    if kq["mot_minh"] and kq["tong_trang"] > 1:
        loi.append("khối ký đứng MỘT MÌNH đầu trang, không có dòng thân nào đi kèm — rút thân cho dồn về trang trước")
    muc = a.du if a.du is not None else muc_du(kq["trang_ky"])
    if kq["du_dong"] is not None and kq["du_dong"] < muc:
        loi.append(f"trang ký chỉ dư {kq['du_dong']} dòng (tối thiểu {muc:g}) — bản dựng vừa khít, mở bằng Word khối ký sẽ "
                   f"nhảy trang: rút thân hoặc dồn trang cho đủ dư")
    print(f"khối ký ở trang {kq['trang_ky']}/{kq['tong_trang']}, dư {kq['du_dong']} dòng dưới tên '{kq['ten']}'")
    for x in loi:
        print("  [KHÔNG ĐẠT] " + x)
    if not loi:
        print("  ĐẠT")
    return 1 if loi else 0


if __name__ == "__main__":
    sys.exit(main())
