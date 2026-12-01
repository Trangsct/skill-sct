# 10 — Dữ liệu mỏ trên địa bàn tỉnh Lào Cai (ảnh chụp dữ liệu)

⚠️ NGUYÊN TẮC SỬ DỤNG: đây là ẢNH CHỤP DỮ LIỆU tại thời điểm lập bảng của cơ quan quản lý, dùng để TRA CỨU NỀN (định vị mỏ, GP, đơn vị) khi soạn thảo. Giấy phép có thể đã gia hạn/thu hồi/cấp đổi, hiện trạng đã thay đổi. TUYỆT ĐỐI không đưa số liệu vào văn bản chính thức khi chưa được Bạn xác nhận. Con số tổng hợp dưới đây tính từ dữ liệu gốc, kèm mốc thời gian.

**SỐ LIỆU CHÍNH THỨC ưu tiên trích dẫn** (nguồn: Báo cáo của UBND tỉnh về công tác QLNN về địa chất, khoáng sản năm 2025 — reference 13): đến 31/12/2025, toàn tỉnh có **178 GP khai thác còn hiệu lực** (Bộ NNMT cấp 70; Chủ tịch UBND tỉnh cấp 108) và **02 GP thăm dò còn hiệu lực** (đều là đá VLXDTT, tỉnh cấp). CSV dưới đây 208 dòng vì gồm cả GP đã hết hạn — khi cần con số "còn hiệu lực" dùng 178, khi cần tra chi tiết từng mỏ dùng CSV.

## I. CÁC FILE DỮ LIỆU (thư mục `du-lieu/`)

### 1. `ds-gp-khai-thac-31-10-2025.csv` — Danh sách GP khai thác toàn tỉnh, chốt 31/10/2025 (bảng theo dõi cập nhật đến 17/11/2025)

- Tổng: **208 giấy phép khai thác** (mỗi dòng 1 GP; một đơn vị có thể nhiều GP).
- Theo vùng: 137 GP vùng Yên Bái cũ; 71 GP vùng Lào Cai cũ.
- Theo cơ quan cấp: **137 GP tỉnh cấp; 70 GP Bộ cấp** (1 dòng thiếu dữ liệu).
- Theo loại khoáng sản (nhiều nhất): đá làm VLXDTT 50; cát sỏi 37; đá vôi trắng 35; quặng sắt 29; apatit 12; chì - kẽm 7; quặng đồng 5; felspat 4; đất làm gạch 4; vàng 3; grafit 3; sét 3; than 2; thạch anh 2; đất hiếm 1; nước khoáng nóng 1; serpentin 1...
- Hiện trạng (cột Hien_trang, thời điểm chốt): Đang KT ~78; Chưa KT ~28; Dừng KT (các dạng) ~20; nhiều GP ghi "Hết hạn" tại cột Ghi chú (28 GP).
- Cột: TT, Tên đơn vị, Tên mỏ - xã, Huyện (tên cũ trước sáp nhập — khi đưa vào văn bản phải quy đổi về xã mới + "tỉnh Lào Cai"), Loại KS, Số GP, Ngày cấp, Ngày hết hạn, Diện tích (ha), Cơ quan cấp, Ghi chú, Công suất (m3/tấn/năm), Hiện trạng, Thời gian XDCB, Mức sâu, Trữ lượng khai thác, Trữ lượng được phép.

### 2. `ds-gp-tham-do-yen-bai-6-2025.csv` — GP thăm dò vùng Yên Bái cũ, bảng 6/2025

- **43 GP thăm dò** (23 Bộ cấp, 20 tỉnh cấp) — tại thời điểm thống kê **toàn bộ ghi "Hết hạn"**.
- Loại: đá vôi trắng 13; cát sỏi 8; đá VLXDTT 8; đá ốp lát - mỹ nghệ 3; đất làm gạch 3; thạch anh 2; kaolin 2; mangan, chì - kẽm, grafit... 1.
- Dùng khi: rà quá khứ thăm dò của một khu vực; trả lời "khu này đã ai thăm dò chưa"; đối chiếu quyền ưu tiên cấp phép khai thác sau thăm dò (K2a Đ73 Luật, bổ sung bởi Luật 147/2025).

### 3. `theo-doi-phap-ly-mo-khai-thac-4-2026.csv` — Bảng theo dõi hồ sơ pháp lý 209 mỏ, cập nhật ~28/4/2026

Cột theo dõi (dấu "a" = đã có/đã thực hiện tại thời điểm cập nhật):
- `Nop_TKM` nộp thiết kế mỏ: 105/209
- `TB_GDDH_mo` thông báo GĐĐH mỏ: 104/209
- `Ban_giao_moc` bàn giao mốc: 113/209
- `Tram_can` lắp trạm cân: 25/209 · `Camera`: 11/209
- `Ky_quy_PHMT`: 70/209 · `QD_thue_dat`: 86/209 · `GP_VLN` giấy phép sử dụng VLNCN: 29/209
(Ô trống = chưa có hoặc chưa cập nhật — không suy diễn "vi phạm" từ ô trống; chỉ dùng để LẬP DANH SÁCH RÀ SOÁT, kết luận phải qua kiểm tra thực tế.)

### 4. `ds-gp-khai-thac-03-9-2026.csv` — Danh sách giấy phép khai thác toàn tỉnh, bảng của Phòng Quản lý Khoáng sản lưu ngày 03/9/2026 (nhận 29/11/2026)

- **Bản gốc:** `du-lieu/2026.09.03-Danh-sach-giay-phep-khai-thac-khoang-san-Yen-Bai-Lao-Cai.xls` (trang tính `Loc_KT`; tiêu đề bảng còn ghi "trên địa bàn tỉnh Yên Bái" nhưng gồm cả hai vùng). Tệp thứ hai `…-ban-mo-lai-29.11.2026.xls` là cùng bảng mở lại ngày 29/11/2026: khác bản gốc ở ô ngày tính (29/11/2026), thêm chữ "Hết hạn" cho GP 216/GP-BTNMT (khai trường 25, hết hạn 10/11/2026) và mất số ở khối thống kê cuối bảng — không có dòng giấy phép nào khác.
- **222 dòng** (mỗi dòng 1 giấy phép hoặc giấy xác nhận; bảng 31/10/2025 có 208 dòng): vùng Yên Bái cũ 139; vùng Lào Cai cũ 72; mục "Mỏ cấp mới" 11 (cấp từ 22/10/2025 đến 14/7/2026).
- Theo cơ quan cấp (cột của bảng): Tỉnh cấp 144; Bộ cấp 75; Tỉnh xác nhận (thu hồi khoáng sản) 2; 1 dòng để trống.
- Theo loại khoáng sản (ghi đúng cách gọi trong bảng, hai vùng gọi khác nhau — "Đá làm VLXDTT" và "Đá XD", "Quặng sắt" và "Sắt"): Đá vôi trắng 37; Đá làm VLXDTT 30; Quặng sắt 27; Cát, sỏi 24; Đá XD 21; Cát XD 13; Apatit 12; Chì - kẽm 7; Felspat 4; Đất làm gạch 4; Sắt 4; Sét 4; Thạch anh 3; Vàng 3; Grafit 3; Đồng 3; Than 2; Quặng đồng 2; Đất hiếm 2; Granit bán phong hoá 1; Kaolin 1; Sét SX xi măng 1; cát, sỏi 1; Serpentin 1; Caolanh – felspat 1; Cao lanh – felspat 1; Nước khoáng nóng 1; Đá XD (gia hạn) 1; Đá quarzit hàm lượng thấp làm VLXDTT 1; Cát, sỏi XD (GP chuyển nhượng) 1; Cát XD (gia hạn) 1; Cát XD (Gian hạn) 1; Đá hoa trắng 1; Cát làm VLXDTT 1; Đất làm vật liệu san lấp 1; kaolin, felspat 1.
- Hiệu lực: cột Ghi chú của bảng ghi "Hết hạn" ở **36 dòng**. Cột máy tính `Tinh_den_29_11_2026` (so ngày hết hạn với 29/11/2026): **50 dòng quá ngày hết hạn, 172 dòng còn hạn**. 14 dòng quá ngày nhưng bảng chưa ghi "Hết hạn" (bảng lưu 03/9/2026; có thể đã gia hạn, cấp lại hoặc đang làm thủ tục — hỏi Phòng Quản lý Khoáng sản trước khi kết luận):
  - Công ty CP Tập đoàn hóa chất Đức Giang — Mỏ Apatit khai trường 25, xã Quang Kim, Ban Qua, huyện Bát X — 216/GP-BTNMT — hết hạn 10/11/2026
  - Công ty CP khoáng sản 3 — Mỏ sắt Kíp Tước - X. Hợp Thành, TP Lào Cai — 52/GP-BTNMT (Gia hạn Giấy — hết hạn 15/04/2026 [cập nhật 01/12/2026: Bộ Công Thương cấp lại GP 4/GP-BCT ngày 19/11/2026, 8,4 ha, đến 30/8/2030 — ref 32 mục F]
  - Công ty CP KS Đức Long — Mỏ sắt Tác Ái xã Sơn Thuỷ, H.Văn Bàn — 1725/QĐ-UBND — hết hạn 04/03/2026
  - Công ty TNHH TM Tây Bắc 1 — Mỏ đá Tân Quang xã Xuân Quang- BT — 5850/GP-UBND — hết hạn 14/03/2026
  - DNTN Đức Tiến — Mỏ sét khu vực xã Bản Qua và Bản Vược, H.Bát Xát — 582/GP-UBND — hết hạn 03/04/2026
  - Công ty TNHH Anh Nguyên — Mỏ đá Thôn Tả Hồ, xã Tà Chải, H Bắc Hà — 2021/GP-UBND — hết hạn 30/11/2025
  - Công ty TNHH XDTH Minh Đức — Điểm mỏ đá thôn Bắc Ngầm, xã Xuân Quang, H Bảo Thắng — 1015/GP-UBND (QĐ điều chỉ — hết hạn 21/06/2026
  - Công ty TNHH MTV XD 189 — Thôn Bản Mẹt Ngoài, X.Bảo Nhai, H. Bắc Hà — 2352/GP-UBND — hết hạn 21/06/2026
  - Công ty CP XD giao thông 18 — Thôn Khe Bàn 2, xã Tân An, H. Văn Bàn — 4716/GP-UBND (Gia hạn GP  — hết hạn 30/08/2025
  - Công ty TNHH MTV XD Quốc Đạt — Trên suối Chăn thuộc khu vực thôn 2, thôn 4 - xã Hòa Mạc và  — 4511/GP-UBND — hết hạn 19/10/2026
  - Công ty TNHH MTV Hậu Tươi — Trên suối Ngòi San thuộc thôn Làng San 2, xã Quang Kim và th — 234/GP-UBND — hết hạn 24/01/2026
  - Công ty TNHH Gia Hùng Thịnh — Trên sông Hồng thôn Soi Giá, thôn Giao Ngay - xã Gia Phú và  — 822/GP-UBND 13/4/2023 (gi — hết hạn 13/09/2025
  - HTX Phúc Minh Hoàn — Trên suối Quang Kim, xã Quang Kim và suối Sin Quyền, xã Bản  — 2185/GP-UBND — hết hạn 28/06/2026
  - Công ty TNHH Đồng Tiến — Thu hồi khoáng sản đá làm VLXDTT Khu vực xã Phong Dụ Thượng, — 568/XN-UBND — hết hạn 30/06/2026
- **21 giấy phép hết hạn từ 30/11/2026 đến 31/12/2027** (lập danh sách nhắc gia hạn, đóng cửa mỏ; cấp đổi theo Điều 154 NĐ 193/2025):
  - 27/12/2026 — Công ty CP đồng Tả Phời - Vinacomin — Mỏ đồng Tả Phời, xã Tả Phời - TP Lào Cai — Đồng — 2681/GP-BTNMT (Bộ cấp)
  - 08/02/2027 — Tổng Công ty Khoáng sản TKV - CTCP — KT lộ thiên mỏ đồng Sin Quyền - Xã Bản Vược và Cốc Mỳ H. Bát Xát (200h — Đồng — 1868/GP-BTNMT (thay thế GP:310 (Bộ cấp)
  - 11/02/2027 — Hợp tác xã Phú Quang — Điểm cát, sỏi sông Chảy, xã Tô Mậu — Cát, sỏi — 173/GP-UBND (Tỉnh cấp)
  - 20/02/2027 — Công ty TNHH Quang Hưng — Mỏ đá Na Pủ Sáo, thôn Na Khuy, thị trấn Mường Khương — Đá XD — 526/GP-UBND (Tỉnh cấp)
  - 20/04/2027 — Công ty Cổ phần Khai thác Sản xuất và Xây dựng huyện Văn Yên (tên cũ: Công ty Cổ phần SX&XD huyện Văn Yên) — Đá vôi xã Đại Phác (cấp lại) — Đá làm VLXDTT — 545/GP-UBND (Tỉnh cấp)
  - 15/05/2027 — HTX Mạnh Chiến — Mỏ đá Thôn Na Hô, xã Tà Chải, H. Bắc Hà — Đá XD — 16/GP-UBND (Gia hạn GP số 943/ (Tỉnh cấp)
  - 25/05/2027 — Cty TNHH KS và LK Việt Trung — Mỏ đá Mai Đào, xã Thượng Hà - H. Bảo Yên — Đá XD — 1788/GP-UBND (Tỉnh cấp)
  - 11/06/2027 — Công ty TNHH Anh Nguyên — Mỏ đá thôn Bản Làn, xã Lùng Vai, huyện Mường Khương — Đá XD — 3599/GP-UBND (Tỉnh cấp)
  - 30/06/2027 — Công ty TNHH Một thành viên Khai thác và Chế biến khoáng sản Thạch Sơn — 02 điểm thạch anh Nậm Cưởm - Nậm Pươi xã Nậm Búng — Thạch anh — 945/GP-UBND (Tỉnh cấp)
  - 13/07/2027 — Công ty TNHH MTV Hưng Phát — Mỏ đá thôn Mã Tuyển, Xã Mường Khương, H. Mường Khương — Đá XD — 3951/GP-UBND (gia hạn GP 2522/ (Tỉnh cấp)
  - 18/08/2027 — Công ty Cổ phần Xây dựng giao thông Yên Bái — Mỏ đá vôi Làng Mường 3, xã Tô Mậu (cấp lại, gia hạn) — Đá làm VLXDTT — 276/GP-UBND (Tỉnh cấp)
  - 06/09/2027 — Công ty TNHH HTQ Yên Bái — Đá vôi Gốc Sấu, xã Đại Sơn (gia hạn) — Đá làm VLXDTT — 230/GP-UBND (Tỉnh cấp)
  - 16/09/2027 — Công ty CP Khoáng sản Hà Nam 91 - 94 — Trên sông Chảy thuộc Khu 1, Khu 8 và Bản Cam, TT Phố Ràng - H. Bảo Yên — Cát, sỏi XD (GP chuyển nhượng) — 2878/GP-UBND (Tỉnh cấp)
  - 01/10/2027 — Công ty Cổ phần Khai thác Chế biến Khoáng sản Trường Phát — Mỏ cát, sỏi sông Chảy xã Hán Đà và xã Đại Minh — Cát, sỏi — 1639/GP-UBND (Tỉnh cấp)
  - 15/10/2027 — Công ty Cổ phần Hà Quang — Quặng sắt 409, xã Lương Thịnh — Quặng sắt — 1725/GP-UBND (Tỉnh cấp)
  - 16/10/2027 — Công ty CP SX vật liệu gốm XD Tân An — Mỏ đất sét thôn Tân Sơn và thôn Mai Hồng 1, xã Tân An, huyện Văn Bàn — Sét — 3395/GP-UBND (Tỉnh cấp)
  - 11/11/2027 — Công ty CP Công nghiệp Hoá chất Lào Cai — Mỏ Apatit khai trường 19b, xã Đồng Tuyển, TP Lào Cai — Apatit — 298/GP-BTNMT (Bộ cấp)
  - 22/11/2027 — Công ty Cổ phần Vật liệu xây dựng Yên Bái — Sét Minh Long, xã Tuy Lộc — Đất làm gạch — 876/GP-UBND (Tỉnh cấp)
  - 01/12/2027 — Công ty TNHH Linh Huy Hoàng — 02 điểm cát sông Hồng, xã Giới Phiên (chuyển nhượng, gia hạn) — Cát, sỏi — 2249/GP-UBND (Tỉnh cấp)
  - 15/12/2027 — Công ty CP Vạn lộc Vĩnh Phúc — Trên sông Chảy thuộc xã Việt Tiến và Long Khánh - H. Bảo Yên — Cát XD — 5651/GP-UBND (Tỉnh cấp)
  - 20/12/2027 — Công ty TNHH Xây dựng - Thương mại Phan Xi Păng — Đồng Phú, thị trấn Yên Thế (trước đây là xã Yên Thắng) — Đá vôi trắng — 2122/GP-BTNMT (Bộ cấp)
- **Mục "Mỏ cấp mới" (11 dòng, địa danh đã theo xã, phường mới):**
  - 1524/GP-UBND ngày 22/10/2025 (Tỉnh cấp), hết hạn 05/08/2032 — Công ty TNHH MTV Khoáng sản Phúc Hưng — Mỏ đá làm VLXDTT thôn Cán Cấu, xã Y Tý, tỉnh Lào Cai — Đá làm VLXDTT — 1,6 ha
  - 1525/GP-UBND ngày 22/10/2025 (Tỉnh cấp), hết hạn 22/10/2045 — Công ty Cổ phần Xây dựng giao thông Yên Bái — MỎ đá làm VLXDTT khu vực xã Yên Thành, tỉnh Lào Cai — Đá làm VLXDTT — 4,3 ha
  - 842/GP-BNNMT ngày 13/11/2025 (Bộ cấp), hết hạn 13/11/2055 — Công ty CP khai thác và Chế biến khoáng sản Vũ Gia Yên Bái — Mỏ đá hoa làm ốp lát và đá hoa trắng làm bột carbonat canxi tại các khu vực Phan Thanh 1 và Phan Thanh 2 thuộc xã Tân Lĩnh, tỉnh Lào Cai — Đá hoa trắng — 9,58 ha
  - 151/GP-UBND ngày 20/01/2026 (Tỉnh cấp), hết hạn 26/10/2032 — Hợp tác xã dịch vụ tổng hợp An Khánh — Mỏ cát làm vật liệu xây dựng thông thường trên suối Ngòi Bo thuộc xã Gia Phú, tỉnh Lào Cai — Cát làm VLXDTT — 2,13 ha
  - 568/XN-UBND ngày 03/04/2026 (Tỉnh xác nhận), hết hạn 30/06/2026 — Công ty TNHH Đồng Tiến — Thu hồi khoáng sản đá làm VLXDTT Khu vực xã Phong Dụ Thượng, tỉnh Lào Cai thuộc phạm vi diện tích thực hiện Dự án di dân khẩn cấp xã Phong Dụ Thượng, tỉnh Lào Cai — Đá làm VLXDTT — diện tích chờ đối chiếu (bảng gốc ghi "1483")
  - 130/GP-UBND ngày 18/01/2026 (Tỉnh cấp), hết hạn 30/05/2035 — Công ty Cổ phần vật liệu xây dựng Kiên Long — Mỏ cát, sỏi sông Hồng thuộc phường Âu Lâu, tỉnh Lào Cai — Cát, sỏi — 5,31 ha
  - 1319/GP-UBND ngày 21/04/2026 (Tỉnh cấp), hết hạn 21/04/2033 — Công ty TNHH thiết bị máy và xây dựng Hoàng long — Khu vực 4 điểm cát, sỏi — Cát, sỏi — 5,0 ha
  - 03/XN-UBND ngày 22/05/2026 (Tỉnh xác nhận), hết hạn 31/12/2028 — Công ty Cổ phần Minh Sơn — Dự án khu đô thị mới Tiểu khu đô thị số 10, khu đô thị mới Lào Cai - Cam Đường, phường Cam Đường, tỉnh Lào Cai — Đất làm vật liệu san lấp — 7,07 ha
  - 2209/GP-UBND ngày 24/06/2026 (Tỉnh cấp), hết hạn 24/12/2055 — Công ty Cổ phần Khoáng sản Ngọc Viễn Đông Xanh — Dự án “Đầu tư khai thác quặng Kaolin Felspat tại khu vực xã Báo Đáp, huyện Trấn Yên, tỉnh Yên Bái” — kaolin, felspat — 29,52 ha
  - 199/GP-BNNMT ngày 14/07/2026 (Bộ cấp), hết hạn 17/03/2041 — Công ty cổ phần Khai thác và Chế biến kim loại Thủ Đô — Dự án đầu tư khai thác quặng sắt tại mỏ sắt Quý Xa, xã Văn Bàn, tỉnh Lào Cai — Quặng sắt — 81,78 ha
  - 197/GP-BNNMT ngày 13/07/2026 (Bộ cấp), hết hạn 13/07/2046 — Công ty cổ phần Công nghiệp Khánh An — Dự án đầu tư xây dựng công trình khai thác đất hiếm tại khu vực Bến Đền, xã Gia Phú và xã Bảo Thắng, tỉnh Lào Cai — Đất hiếm — 394,58 ha
- Cột CSV: TT, Ten_don_vi (dòng con của đơn vị nhiều giấy phép đã điền lại tên đơn vị), Ten_mo_xa, Dia_ban_ghi_trong_bang (hai vùng cũ ghi huyện cũ — đưa vào văn bản phải quy đổi về xã, phường mới + "tỉnh Lào Cai"), Loai_KS, So_GP, Ngay_cap, Ngay_het_han, Dien_tich_ha, Co_quan_cap, Ghi_chu, CS_m3, CS_tan (công suất m³/năm, tấn/năm), Vung, Tinh_den_29_11_2026; cột Nhom_thong_ke (sau Loai_KS) là nhóm khoáng sản dùng để thống kê.
- **Đã chỉnh trong CSV và tệp tổng hợp ngày 29/11/2026 (bản gốc `.xls` giữ nguyên):** (1) số giấy phép "1319/GPUBND" sửa thành **1319/GP-UBND** (khớp sổ văn bản đến: 1319/GP-UBND ngày 21/4/2026); (2) dòng **568/XN-UBND** (thu hồi đá làm VLXDTT xã Phong Dụ Thượng): bảng gốc ghi diện tích "1483" ha — chưa có Giấy xác nhận để đối chiếu nên ô diện tích trong CSV để trống, ghi chú rõ; **không tự suy ra 1,483 hay 14,83 ha**, có bản Giấy xác nhận thì điền; (3) khối thống kê cuối bảng gốc (công thức cũ, chỉ vùng Yên Bái cũ, đến năm 2023) thay bằng bảng tổng hợp toàn tỉnh tính lại từ 222 dòng — tệp `du-lieu/2026.11.29. Danh sách giấy phép khai thác khoáng sản trên địa bàn tỉnh Lào Cai.xlsx` (trang "Danh sách" + trang "Thống kê"); tiêu đề bảng sửa thành "trên địa bàn tỉnh Lào Cai".
- **Bảng tổng hợp toàn tỉnh (tính đến 29/11/2026):** 222 dòng — Bộ cấp 76 (gồm GP 2920/GP-BTNMT nước khoáng nóng Pom Hán, bảng gốc để trống cột cơ quan cấp), Tỉnh cấp và xác nhận 146; còn hạn 172 (Bộ 69, Tỉnh 103), quá ngày hết hạn 50 (Bộ 7, Tỉnh 43); 182 đơn vị; tổng diện tích 4.253,87 ha (chưa gồm dòng Pom Hán và dòng 568/XN-UBND). Theo nhóm khoáng sản (cột `Nhom_thong_ke` gộp các cách gọi khác nhau của hai vùng: "Đá XD" vào đá làm VLXDTT; "Cát XD", "Cát làm VLXDTT" vào cát, sỏi; "Sắt" vào quặng sắt; "Đồng" vào quặng đồng; "Đá hoa trắng" vào đá vôi trắng): đá làm VLXDTT 53; cát, sỏi 42; đá vôi trắng 38; quặng sắt 31; apatit 12; chì - kẽm 7; quặng đồng 5; felspat 4; đất làm gạch 4; sét 4; thạch anh 3; vàng 3; grafit 3; kaolin - felspat 3; than 2; đất hiếm 2; granit bán phong hóa, kaolin, sét sản xuất xi măng, serpentin, nước khoáng nóng, đất san lấp mỗi loại 1.
- Số chính thức để trích dẫn vẫn theo báo cáo của Ủy ban nhân dân tỉnh (reference 13) hoặc số Phòng Quản lý Khoáng sản xác nhận tại thời điểm soạn.

## I-b. GIẤY PHÉP MỚI GHI NHẬN SAU MỐC CHỐT CSV (cập nhật thủ công, đã đối chiếu văn bản gốc)

| Mỏ / khoáng sản | Đơn vị | Giấy phép | Ghi chú với SCT |
|---|---|---|---|
| **Mỏ Quý Xa** — quặng sắt, xã Văn Bàn, tỉnh Lào Cai (**nhóm I**) | **Công ty cổ phần Khai thác và Chế biến kim loại Thủ Đô**, trụ sở KCN Tằng Loỏng, xã Tằng Loỏng, tỉnh Lào Cai | **GP 199/GP-BNNMT ngày 14/7/2026** của Bộ Nông nghiệp và Môi trường | Nguồn: CV 6795/SNNMT-KS ngày 17/7/2026 (đồng gửi SCT). Nhóm I → SCT thẩm định thiết kế mỏ, theo dõi KH quản lý rủi ro, huấn luyện KTAT, VLNCN, và **là nơi nhận báo cáo định kỳ**. Mở hồ sơ theo dõi theo reference 07 mục VI. Trụ sở khác địa chỉ mỏ → doanh nghiệp phải lưu 01 bộ bản sao sổ sách tại văn phòng mỏ (reference 14 mục V) |
| **Khu vực Bến Đền, xã Gia Phú và xã Bảo Thắng, tỉnh Lào Cai** — **tổng oxit đất hiếm (TR2O3), không bao gồm oxit xeri (CeO2)** (**nhóm I** — đất hiếm là khoáng sản chiến lược, quan trọng) | **Công ty Cổ phần Công nghiệp Khánh An**, địa chỉ Số 31, phố Tân Xuân 3, phường Đông Ngạc, thành phố Hà Nội | **GP 197/GP-BNNMT ngày 13/7/2026** của Bộ trưởng Bộ Nông nghiệp và Môi trường | Nguồn: CV 6987/SNNMT-KS ngày 23/7/2026 (đồng gửi SCT). Mỏ đất hiếm **thứ 2** trên bảng theo dõi toàn tỉnh (CSV 31/10/2025 mới ghi 1 GP đất hiếm). Nhóm I → SCT thẩm định thiết kế mỏ, theo dõi KH quản lý rủi ro, huấn luyện KTAT, VLNCN, nhận báo cáo định kỳ. Mỏ nằm trên địa bàn **2 xã** (Gia Phú, Bảo Thắng — vùng Lào Cai cũ); doanh nghiệp trụ sở Hà Nội → phải lưu 01 bộ bản sao sổ sách tại văn phòng mỏ (reference 14 mục V). Giấy phép cấp theo thành phần có ích kèm loại trừ CeO2 — trích dẫn phải chép nguyên cụm |

⚠️ Bảng này chỉ ghi giấy phép đã đối chiếu được văn bản gốc. Trước khi đưa vào văn bản chính thức vẫn phải xác nhận với Bạn về hiện trạng (đã XDCB chưa, đã thuê đất chưa...).

## II. CÁCH DÙNG TRONG NGHIỆP VỤ

1. **Chuẩn bị kiểm tra một mỏ:** lọc theo tên đơn vị/tên mỏ → lấy Số GP, ngày, diện tích, công suất, cột theo dõi pháp lý → in kèm checklist.
2. **Lập danh sách rà soát theo Chỉ thị 11:** lọc mỏ thiếu Nop_TKM (thiết kế mỏ) → danh sách đề xuất kiểm tra/tham mưu đình chỉ (sau khi xác minh lại với Bạn).
3. **Đối chiếu VLNCN:** mỏ có GP_VLN = "a" ↔ danh sách GP VLNCN của SCT; mỏ nổ mìn nhưng không có dấu → rà soát.
4. **Trả lời nhanh "mỏ X của ai, GP số mấy":** tra CSV, trả lời kèm chú thích "theo bảng theo dõi đến [mốc thời gian], đề nghị đối chiếu hồ sơ gốc".
5. **Thống kê báo cáo:** chỉ dùng làm số nền; số chính thức lấy từ SNNMT/Bạn cung cấp tại thời điểm báo cáo.

## III. LƯU Ý ĐỊA GIỚI

Cột Huyện ghi tên đơn vị hành chính CŨ (Lục Yên, Văn Yên, Trấn Yên, Yên Bình, Văn Chấn, Trạm Tấu, Mù Cang Chải, TP Yên Bái; Bát Xát, Văn Bàn, Bảo Thắng, Bảo Yên, Si Ma Cai...). Từ 01/7/2025 không còn cấp huyện — văn bản hành chính ghi "xã/phường ..., tỉnh Lào Cai". Tên xã có thể đã đổi sau sắp xếp: xác minh tên xã mới trước khi đưa vào văn bản.
