# Hàng chờ nhật ký hồ sơ (`_nhat-ky-cho/`)

Từ 05/12/2026 (Bạn đồng ý). Máy chủ tra cứu sct-mcp (công cụ `ghi_nhat_ky_ho_so`) thả vào đây mỗi lần một tệp
`<ngày-giờ>-<slug>.json` — đúng dạng tệp nhật ký tạm của `scripts/ghi_nhat_ky.py --tam`. Quy trình
`.github/workflows/nap-nhat-ky.yml` chạy `scripts/nap_nhat_ky_cho.py`: nạp từng tệp bằng `ghi_nhat_ky.py --nap-tam`
(bộ lọc thông tin riêng tư của script vẫn áp dụng), xóa tệp đã nạp, kiểm `check_trang_thai.py`, rồi commit thẳng `main`.

- Chỉ ghi vào hồ sơ ĐÃ CÓ trong `trang-thai/` (không tạo hồ sơ mới qua đường này); `ho_so` phải là slug của tệp.
- Tệp không nạp được bị xóa, chỉ để lại `_nhat-ky-cho/loi/<tên>.txt` ghi lý do (không trích nội dung); không chặn các tệp khác.
- Kho CÔNG KHAI: nội dung nhật ký chỉ nêu tên công ty và số giấy phép nhà nước cấp; không số điện thoại, tài khoản,
  người đại diện, thông tin đăng ký doanh nghiệp, sức khỏe, đời tư; không chép nội dung văn bản đi, đến.
- Không đặt tệp khác vào thư mục này. Phiên có quyền ghi kho vẫn ghi nhật ký trực tiếp bằng `ghi_nhat_ky.py` như cũ.
