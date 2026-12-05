#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""nap_nhat_ky_cho.py — nạp các tệp nhật ký trong hàng chờ `_nhat-ky-cho/` vào `trang-thai/` (Bạn đồng ý 05/12/2026).

Máy chủ tra cứu sct-mcp (công cụ ghi_nhat_ky_ho_so) thả mỗi lần một tệp `<ngày-giờ>-<slug>.json` dạng nhật ký tạm.
Script này kiểm chặt từng tệp rồi gọi `ghi_nhat_ky.py --nap-tam`; tệp đã nạp thì xóa, tệp hỏng bị xóa, chỉ để lại
`_nhat-ky-cho/loi/<tên>.txt` ghi lý do (không trích nội dung). Chỉ ghi vào hồ sơ ĐÃ CÓ: không tạo hồ sơ mới, không nhận đường dẫn.

    python3 scripts/nap_nhat_ky_cho.py            # nạp mọi tệp đang chờ
    python3 scripts/nap_nhat_ky_cho.py --thu      # tự kiểm phần kiểm tệp (không đụng kho)

Mã thoát: 0 (kể cả khi không có tệp hoặc có tệp bị chuyển sang loi/); 1 khi script tự hỏng.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys

sys.dont_write_bytecode = True
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CHO = REPO / "_nhat-ky-cho"
LOI = CHO / "loi"
TRANG_THAI = REPO / "trang-thai"
TRUONG = ("viec", "van_ban", "quyet_dinh", "viec_do", "cau_hoi", "xong", "tiep_theo", "vuong_mac", "giai_quyet",
          "mot_lan", "phat_hanh")
RX_SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
RX_NGAY = re.compile(r"\d{2}/\d{2}/\d{4}")
DAI_MUC = 600          # một ý tối đa 600 ký tự
TONG = 6000            # cả tệp tối đa 6.000 ký tự nội dung
TOI_DA_TEP = 20        # một lượt nạp tối đa 20 tệp


def kiem(du_lieu, co_ho_so) -> str | None:
    """Trả lý do từ chối, hoặc None nếu tệp hợp lệ. `co_ho_so(slug)` cho biết hồ sơ đã có tệp trạng thái chưa."""
    if not isinstance(du_lieu, list) or not 1 <= len(du_lieu) <= 5:
        return "tệp phải là danh sách 1-5 mục"
    tong = 0
    for muc in du_lieu:
        if not isinstance(muc, dict):
            return "mỗi mục phải là một đối tượng"
        la = set(muc) - {"ho_so", "ngay", *TRUONG}
        if la:
            return "trường không được phép: " + ", ".join(sorted(la))      # kể cả tao_moi, bi_danh, plugin
        hs, ngay = muc.get("ho_so"), muc.get("ngay")
        if not isinstance(hs, str) or not RX_SLUG.fullmatch(hs):
            return "ho_so phải là slug tệp trạng thái (chữ thường, số, gạch nối)"
        if not co_ho_so(hs):
            return f"chưa có hồ sơ '{hs}' trong trang-thai/ (đường này không tạo hồ sơ mới)"
        if not isinstance(ngay, str) or not RX_NGAY.fullmatch(ngay):
            return "ngay phải dạng dd/mm/yyyy"
        if not muc.get("viec"):
            return "thiếu 'viec'"
        for k in TRUONG:
            v = muc.get(k, [])
            if not isinstance(v, list) or not all(isinstance(x, str) and x.strip() for x in v):
                return f"'{k}' phải là danh sách chuỗi không rỗng"
            for x in v:
                if len(x) > DAI_MUC or "\n" in x or "\r" in x:
                    return f"một ý của '{k}' dài quá {DAI_MUC} ký tự hoặc có xuống dòng"
                tong += len(x)
    if tong > TONG:
        return f"nội dung dài quá {TONG} ký tự"
    return None


def _thu() -> int:
    co = lambda s: s == "ccn-a"  # noqa: E731
    tot = [{"ho_so": "ccn-a", "ngay": "05/12/2026", "viec": ["Soạn công văn"], "xong": ["Gửi công văn"]}]
    assert kiem(tot, co) is None
    xau = [
        ({}, "danh sách"), ([], "danh sách"), (tot * 6, "danh sách"),
        ([{**tot[0], "tao_moi": "X"}], "không được phép"), ([{**tot[0], "plugin": ["x"]}], "không được phép"),
        ([{**tot[0], "ho_so": "../CLAUDE"}], "slug"), ([{**tot[0], "ho_so": "CCN-A"}], "slug"),
        ([{**tot[0], "ho_so": "ccn-b"}], "chưa có hồ sơ"), ([{**tot[0], "ngay": "5/12/2026"}], "dd/mm/yyyy"),
        ([{"ho_so": "ccn-a", "ngay": "05/12/2026"}], "thiếu 'viec'"), ([{**tot[0], "viec": "chuỗi"}], "danh sách chuỗi"),
        ([{**tot[0], "viec": ["a\nb"]}], "xuống dòng"), ([{**tot[0], "viec": ["x" * 601]}], "dài quá"),
        ([{**tot[0], "viec": ["x" * 600] * 11}], "dài quá 6000"),
    ]
    for d, cum in xau:
        ly = kiem(d, co)
        assert ly and cum in ly, (d if len(str(d)) < 80 else cum, ly)
    print(f"nap_nhat_ky_cho --thu: 1 tệp hợp lệ, {len(xau)} tệp xấu bị từ chối đúng lý do")
    return 0


def main() -> int:
    if "--thu" in sys.argv:
        return _thu()
    tep = sorted(p for p in CHO.glob("*.json") if p.is_file())[:TOI_DA_TEP] if CHO.is_dir() else []
    if not tep:
        print("Hàng chờ nhật ký trống.")
        return 0
    da, hong = [], []
    for p in tep:
        ly = None
        try:
            du_lieu = json.loads(p.read_text(encoding="utf-8"))
        except (ValueError, UnicodeDecodeError) as e:
            du_lieu, ly = None, f"không đọc được JSON: {e}"
        if ly is None:
            ly = kiem(du_lieu, lambda s: (TRANG_THAI / f"{s}.md").is_file())
        if ly is None:
            r = subprocess.run([sys.executable, str(REPO / "scripts" / "ghi_nhat_ky.py"), "--nap-tam", str(p)],
                               capture_output=True, text=True, cwd=REPO)
            if r.returncode != 0:
                ly = "ghi_nhat_ky.py từ chối: " + (r.stderr.strip() or r.stdout.strip() or f"mã {r.returncode}")[-500:]
        if ly is None:
            da.append(p.name + ": " + "; ".join(sorted({m["ho_so"] for m in du_lieu})))
            p.unlink()
        else:
            # Kho công khai: không giữ lại nội dung tệp hỏng (có thể chứa thông tin riêng), chỉ giữ lý do đã bỏ phần trích.
            ly = re.sub(r":\s*'[^']*'", "", ly)
            LOI.mkdir(exist_ok=True)
            p.unlink()
            (LOI / (p.stem + ".txt")).write_text(ly + "\n", encoding="utf-8")
            hong.append(f"{p.name}: {ly}")
    print(f"Đã nạp {len(da)} tệp, từ chối {len(hong)} tệp (lý do ở _nhat-ky-cho/loi/).")
    for x in da:
        print("  nạp  " + x)
    for x in hong:
        print("  LỖI  " + x)
    return 0


if __name__ == "__main__":
    sys.exit(main())
