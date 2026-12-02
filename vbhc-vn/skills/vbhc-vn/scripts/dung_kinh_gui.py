#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""dung_kinh_gui.py — Dựng lại khối "Kính gửi" của một file .docx đã có theo khung chuẩn.

Vì sao có script này: build_vb.py chỉ dựng khung Kính gửi khi văn bản được biên dịch từ file nội dung
có dòng [K]. Văn bản dựng tay trên mẫu thật (vd mẫu công văn cấp UBND tỉnh xếp danh sách cơ quan bằng
dấu cách trong một ô) hoặc file Bạn gửi để sửa thì phải gọi script này, KHÔNG tự chế bảng một cột, tab,
lề treo (vụ 02/12/2026, sổ lỗi L022).

Khung chuẩn (Bạn sửa tay 02/12/2026; L017, L022; R29; Quy tắc bất biến 27(a)):
  - gửi MỘT nơi: một dòng "Kính gửi: Tên cơ quan" căn giữa, không chấm cuối, không bảng;
  - gửi HAI nơi trở lên: bảng 2 cột không viền rộng hết phần thân (cột trái : cột phải ≈ 3681 : 5409 twip);
    hàng 1 ô trái "Kính gửi:" căn phải, ô phải trống; từ hàng 2 ô trái trống, ô phải mỗi cơ quan một hàng
    "- A;" … "- Z.", căn trái. "Kính gửi:" kết thúc đúng mép cột, các gạch đầu dòng thẳng hàng ngay dưới,
    cả khối cân giữa trang. Áp dụng cho cả văn bản của Sở và văn bản cấp UBND tỉnh do Sở dự thảo.
  - khối cách thân văn bản đúng một dòng trống.

CÁCH DÙNG
    python3 scripts/dung_kinh_gui.py <file>.docx "Sở Công Thương; Sở Tư pháp."
    python3 scripts/dung_kinh_gui.py <file>.docx "Sở Công Thương; Sở Tư pháp." -o ra.docx
Danh sách cơ quan ngăn bằng dấu chấm phẩy; có thể ghi kèm "Kính gửi:" ở đầu.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from docx import Document  # noqa: E402

import build_vb as bv  # noqa: E402


def _khuon(doc):
    """Đoạn thân đầu tiên có chữ, đứng sau khối Kính gửi — dùng làm khuôn phông chữ."""
    da_qua = False
    for p in doc.paragraphs:
        t = bv.nfc(p.text).strip()
        if re.match(r"^Kính\s+gửi", t):
            da_qua = True
            continue
        if t and (da_qua or bv.bang_kinh_gui(doc) is not None):
            return p
    return next(p for p in doc.paragraphs if bv.nfc(p.text).strip())


def _mot_dong_trong_sau(doc, khuon) -> None:
    """Sau khối Kính gửi (đoạn hoặc bảng) đúng một dòng trống."""
    pt = bv._phan_tu_than(doc)
    for i, (k, el) in enumerate(pt):
        la_kg = (k == "t" and any(re.match(r"^Kính\s+gửi", bv.nfc(c.text).strip())
                                  for r in el.rows for c in r.cells)) or \
                (k == "p" and re.match(r"^Kính\s+gửi", bv.nfc(el.text).strip()))
        if not la_kg:
            continue
        nut = el._tbl if k == "t" else el._p
        j, trong = i + 1, []
        while j < len(pt) and bv._trong(pt[j]):
            trong.append(pt[j][1]); j += 1
        if not trong:
            nut.addnext(bv._p_moi_tu_khuon(khuon, "", cang_giua=False)._p)
        for p_thua in trong[1:]:
            p_thua._p.getparent().remove(p_thua._p)
        return


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("noi_nhan", help='"A; B; C." — các cơ quan nhận, ngăn bằng dấu chấm phẩy')
    ap.add_argument("-o", "--ra", help="file ra (mặc định ghi đè file vào)")
    a = ap.parse_args()
    doc = Document(a.file)
    if bv.bang_kinh_gui(doc) is None and bv.p_kinh_gui(doc) is None:
        print("LỖI: không tìm thấy khối 'Kính gửi' trong file", file=sys.stderr)
        return 2
    khuon = _khuon(doc)
    dong = a.noi_nhan if re.match(r"^\s*Kính\s+gửi", a.noi_nhan) else "Kính gửi: " + a.noi_nhan
    bv.dat_kinh_gui(doc, dong, khuon)
    _mot_dong_trong_sau(doc, khuon)
    ra = a.ra or a.file
    doc.save(ra)
    so = len(bv.tach_noi_nhan(dong))
    print(f"Đã dựng khối Kính gửi {so} nơi nhận ({'khung 2 cột' if so > 1 else 'một dòng căn giữa'}) → {ra}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
