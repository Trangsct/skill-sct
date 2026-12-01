# CHANGELOG vbhc-vn v2.45.2 — 01/12/2026 (lượt nâng cấp thứ Ba)

- reference/the-thuc-van-phong.md: thêm 5 điểm thể thức dự thảo nghị quyết HĐND theo ý kiến thẩm định của Sở Tư pháp (2714/STP-XDVBQPPL).
- Nguồn: bản tin EGOV 25/11–01/12/2026 (quy tắc hai tầng), bảng đối chiếu ở kho riêng tư.

# vbhc-vn 2.44.3 — 01/12/2026 — Xác định đúng nơi nhận bài tham gia ý kiến

- Sổ lỗi tự ghi L019: bài tham gia ý kiến phải ghi "Kính gửi" đơn vị soạn dự thảo (xem dòng Lưu, ký hiệu, người lưu tệp của dự thảo), không mặc định gửi người chuyển dự thảo (Bạn chốt 01/12/2026). `reference/the-thuc-van-phong.md` thêm dòng quy ước ở mục công văn nội bộ Phòng.
- `plugin.json` → 2.44.3.
# vbhc-vn 2.44.4 — 01/12/2026

- Sổ lỗi tự ghi L020: tiêu đề "Phần" trình bày theo Phụ lục I Nghị định 30/2020/NĐ-CP.

# vbhc-vn 2.45.0 — 01/12/2026 — Khóa khối ký, trang ký dư tối thiểu 3 dòng

- Sổ lỗi tự ghi L021: bản dựng kiểm tra vừa khít trang thì mở bằng Word khối ký nhảy trang (Bạn chỉ ra 01/12/2026). `scripts/giu_khoi_ky.py` (mới) khóa khối ký và đo khoảng dư; `kiem_tra_truoc_khi_giao.py --tu-sua` tự khóa, mục 4 báo `[FAIL KHOIKY]` khi dư dưới 3 dòng. Checklist rà soát dòng 6a; SKILL.md Nhóm H.

# vbhc-vn 2.45.1 — 01/12/2026 — Khối ký: chỉ câu kết đi cùng, mức dư 3 dòng x số trang

- `giu_khoi_ky.py` không khóa cả mục cuối (gây trống nửa trang khi mở bằng Word, Bạn chỉ ra 01/12/2026); mức dư tối thiểu 3 dòng x số trang. Sổ lỗi L021 bổ sung.
