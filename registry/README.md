# Sổ đăng ký văn bản pháp luật dùng chung (tự sinh — không sửa tay file này)

- Tổng số văn bản được trích dẫn trong 20 plugin: **1092** (Luật 42, NĐ 276, TT 146, QĐ 522, NQ 58, khác 48).
- Có trạng thái do người duy trì ghi (`trang-thai.csv`): **241**.
- Dựng lại: `python3 scripts/build_registry.py`; kiểm dẫn chiếu văn bản đã bị thay thế: `--check`.

## Văn bản dùng ở nhiều plugin nhất (khi thay đổi phải rà tất cả plugin trong cột)

| Mã | Số plugin | Plugins | Hiệu lực | Bị sửa đổi bởi | Bị thay thế bởi / dự thảo |
|---|---|---|---|---|---|
| NĐ 335/2025 | 28 | attp-sct-vn, atvsld-sct-vn, bpb-sct-vn, bvmt-sct-vn, cong-ty-tay-bac-vn, dacn-sct-vn, dat-dai-sct-vn, data360x-sct-vn, hc-sct-vn, hl-vlncn-sct-vn, hnh-sct-vn, ho-so-sct-vn, kccn-sct-vn, kho-vlncn-sct-vn, mau-dgrr-khuc-vlncn, pccc-sct-vn, qlks-sct-vn, quy-hoach-ct-vn, sct-laocai-org-vn, sd-vlncn-sct-vn, skcn-vn, tkm-sct-vn, tra-cuu-sct-vn, vbhc-pdf-reader-vn, vbhc-vn, xd-sct-vn, xp-hc-vlncn-sct-vn, xp-sct-vn |  |  |  |
| QĐ 7750/QĐ-SCT | 19 | atvsld-sct-vn, bvmt-sct-vn, dacn-sct-vn, hc-sct-vn, hl-vlncn-sct-vn, hnh-sct-vn, ho-so-sct-vn, kccn-sct-vn, kho-vlncn-sct-vn, pccc-sct-vn, qlks-sct-vn, quy-hoach-ct-vn, sct-laocai-org-vn, sd-vlncn-sct-vn, tkm-sct-vn, vbhc-vn, xd-sct-vn, xp-hc-vlncn-sct-vn, xp-sct-vn | 17/11/2026 |  |  |
| QĐ 6320/QĐ-SCT | 17 | bvmt-sct-vn, dacn-sct-vn, hc-sct-vn, hl-vlncn-sct-vn, hnh-sct-vn, ho-so-sct-vn, kccn-sct-vn, kho-vlncn-sct-vn, pccc-sct-vn, qlks-sct-vn, quy-hoach-ct-vn, sct-laocai-org-vn, sd-vlncn-sct-vn, tkm-sct-vn, vbhc-vn, xd-sct-vn, xp-sct-vn | 06/10/2026 |  | QĐ 7750/QĐ-SCT (17/11/2026) |
| NĐ 30/2020 | 16 | attp-sct-vn, bvmt-sct-vn, cong-ty-tay-bac-vn, dacn-sct-vn, hc-sct-vn, hl-vlncn-sct-vn, hnh-sct-vn, kccn-sct-vn, kho-vlncn-sct-vn, qlks-sct-vn, sct-laocai-org-vn, sd-vlncn-sct-vn, tkm-sct-vn, vbhc-vn, xd-sct-vn, xp-hc-vlncn-sct-vn | 05/3/2020 |  |  |
| QĐ 3628/QĐ-UBND | 16 | attp-sct-vn, bvmt-sct-vn, dacn-sct-vn, hc-sct-vn, hl-vlncn-sct-vn, hnh-sct-vn, kccn-sct-vn, kho-vlncn-sct-vn, pccc-sct-vn, qlks-sct-vn, sct-laocai-org-vn, sd-vlncn-sct-vn, tkm-sct-vn, xd-sct-vn, xp-hc-vlncn-sct-vn, xp-sct-vn |  |  |  |
| Luật 42/2024 | 12 | atvsld-sct-vn, hc-sct-vn, hl-vlncn-sct-vn, hnh-sct-vn, kho-vlncn-sct-vn, pccc-sct-vn, qlks-sct-vn, sct-laocai-org-vn, sd-vlncn-sct-vn, vbhc-vn, xp-hc-vlncn-sct-vn, xp-sct-vn | 01/01/2025 | Luật 118/2025 (01/7/2026) | Luật sửa đổi, bổ sung Luật Quản lý, sử dụng vũ khí, vật liệu nổ và công cụ hỗ trợ và Luật PCCC và CNCH — Quốc hội thông qua 20/11/2026, chưa có số hiệu; hiệu lực 01/3/2027 theo đa số nguồn (một nguồn ghi 01/7/2027) |
| NĐ 181/2024 | 12 | atvsld-sct-vn, hc-sct-vn, hl-vlncn-sct-vn, ho-so-sct-vn, kho-vlncn-sct-vn, mau-dgrr-khuc-vlncn, qlks-sct-vn, sct-laocai-org-vn, sd-vlncn-sct-vn, vbhc-vn, xp-hc-vlncn-sct-vn, xp-sct-vn | 01/01/2025 | NĐ 146/2025 |  |
| QCVN 01:2019/BCT | 12 | cong-ty-tay-bac-vn, hl-vlncn-sct-vn, kho-vlncn-sct-vn, mau-dgrr-khuc-vlncn, pccc-sct-vn, qlks-sct-vn, quy-hoach-ct-vn, sd-vlncn-sct-vn, tkm-sct-vn, xd-sct-vn, xp-hc-vlncn-sct-vn, xp-sct-vn |  |  |  |
| NĐ 105/2025 | 11 | dacn-sct-vn, hc-sct-vn, hnh-sct-vn, kccn-sct-vn, kho-vlncn-sct-vn, pccc-sct-vn, sd-vlncn-sct-vn, tkm-sct-vn, vbhc-vn, xd-sct-vn, xp-sct-vn | 01/7/2025 | NĐ 347/2026 (15/9/2026) |  |
| NĐ 217/2025 | 11 | atvsld-sct-vn, bvmt-sct-vn, hc-sct-vn, hl-vlncn-sct-vn, hnh-sct-vn, kho-vlncn-sct-vn, qlks-sct-vn, sd-vlncn-sct-vn, vbhc-vn, xp-hc-vlncn-sct-vn, xp-sct-vn | 05/8/2025 |  |  |
| TT 38/2025 | 11 | attp-sct-vn, hl-vlncn-sct-vn, hnh-sct-vn, kccn-sct-vn, kho-vlncn-sct-vn, mau-dgrr-khuc-vlncn, pccc-sct-vn, qlks-sct-vn, sct-laocai-org-vn, sd-vlncn-sct-vn, vbhc-vn |  |  |  |
| TT 23/2024 | 11 | hc-sct-vn, hl-vlncn-sct-vn, hnh-sct-vn, kho-vlncn-sct-vn, mau-dgrr-khuc-vlncn, qlks-sct-vn, sct-laocai-org-vn, sd-vlncn-sct-vn, vbhc-vn, xp-hc-vlncn-sct-vn, xp-sct-vn |  |  |  |
| NĐ 32/2024 | 10 | cong-ty-tay-bac-vn, dacn-sct-vn, ho-so-sct-vn, kccn-sct-vn, pccc-sct-vn, qlks-sct-vn, quy-hoach-ct-vn, sct-laocai-org-vn, vbhc-vn, xp-sct-vn | 01/5/2024 | NĐ 303/2026 (15/9/2026) |  |
| QĐ 5/2025/QĐ-UBND | 10 | attp-sct-vn, dacn-sct-vn, hl-vlncn-sct-vn, hnh-sct-vn, kccn-sct-vn, pccc-sct-vn, sct-laocai-org-vn, sd-vlncn-sct-vn, tkm-sct-vn, xp-sct-vn | 01/7/2025 |  |  |
| NĐ 207/2026 | 9 | hc-sct-vn, ho-so-sct-vn, kccn-sct-vn, kho-vlncn-sct-vn, pccc-sct-vn, qlks-sct-vn, tkm-sct-vn, xd-sct-vn, xp-sct-vn | 01/7/2026 |  |  |
| QĐ 525/QĐ-UBND | 9 | bvmt-sct-vn, cong-ty-tay-bac-vn, dacn-sct-vn, hc-sct-vn, kccn-sct-vn, qlks-sct-vn, quy-hoach-ct-vn, tkm-sct-vn, xd-sct-vn |  |  |  |
| NQ 66.18/2026/NQ-CP | 9 | attp-sct-vn, atvsld-sct-vn, hc-sct-vn, hnh-sct-vn, kccn-sct-vn, kho-vlncn-sct-vn, pccc-sct-vn, sd-vlncn-sct-vn, xd-sct-vn |  |  |  |
| Luật 118/2025 | 8 | hc-sct-vn, hl-vlncn-sct-vn, kho-vlncn-sct-vn, pccc-sct-vn, qlks-sct-vn, sd-vlncn-sct-vn, xd-sct-vn, xp-sct-vn | 01/7/2026 |  |  |
| NĐ 217/2026 | 8 | dacn-sct-vn, kccn-sct-vn, kho-vlncn-sct-vn, pccc-sct-vn, qlks-sct-vn, tkm-sct-vn, xd-sct-vn, xp-sct-vn | 01/7/2026 | NĐ 347/2026 (bãi bỏ Điều 74; 15/9/2026) |  |
| NĐ 275/2026 | 8 | atvsld-sct-vn, bpb-sct-vn, hc-sct-vn, hl-vlncn-sct-vn, kho-vlncn-sct-vn, sd-vlncn-sct-vn, xp-hc-vlncn-sct-vn, xp-sct-vn | 25/8/2026 |  |  |
| NĐ 189/2025 | 8 | attp-sct-vn, atvsld-sct-vn, hc-sct-vn, hnh-sct-vn, qlks-sct-vn, sd-vlncn-sct-vn, xp-hc-vlncn-sct-vn, xp-sct-vn | 01/7/2025 | NĐ 311/2026 (hiệu lực 26/9/2026) |  |
| NĐ 17/2022 | 8 | attp-sct-vn, hc-sct-vn, hl-vlncn-sct-vn, hnh-sct-vn, kho-vlncn-sct-vn, sd-vlncn-sct-vn, xp-hc-vlncn-sct-vn, xp-sct-vn | 31/01/2022 |  |  |
| NĐ 71/2019 | 8 | hc-sct-vn, hl-vlncn-sct-vn, hnh-sct-vn, kho-vlncn-sct-vn, qlks-sct-vn, sd-vlncn-sct-vn, xp-hc-vlncn-sct-vn, xp-sct-vn | 15/10/2019 | NĐ 17/2022 (Điều 1) | NĐ 275/2026 (25/8/2026) |
| TT 26/2026 | 8 | hc-sct-vn, hl-vlncn-sct-vn, hnh-sct-vn, ho-so-sct-vn, kho-vlncn-sct-vn, qlks-sct-vn, sd-vlncn-sct-vn, vbhc-vn | 29/5/2026 (một phần) |  |  |
| NQ 66.25/2026/NQ-CP | 8 | bvmt-sct-vn, kccn-sct-vn, qlks-sct-vn, quy-hoach-ct-vn, sct-laocai-org-vn, tkm-sct-vn, vbhc-vn, xp-sct-vn | 15/9/2026 → 28/02/2027 |  |  |

## Văn bản đã bị thay thế hoặc đang có dự thảo thay thế — theo dõi

| Mã | Plugins đang dẫn | Bị thay thế bởi | Dự thảo thay thế | Ghi chú |
|---|---|---|---|---|
| Luật 31/2024 | dat-dai-sct-vn |  | Luật Đất đai số 47/2026/QH16 (số hiệu theo vietnamplus.vn, chưa đối chiếu bản gốc), 13 chương 112 điều — Quốc hội thông qua 21/11/2026; hiệu lực 01/7/2027 trừ khoản 4, 5 Điều 109; bảng giá đất mới áp dụng từ 01/01/2028 | Luật Đất đai; hiệu lực 01/8/2024 theo k2 Đ1 Luật 43/2024; bản gốc ban hành lần đầu tại dat-dai-sct-vn/van-ban-goc/trung-uong, chưa hợp nhất; rà mạng 24/11/2026, nguồn xaydungchinhsach.chinhphu.vn, baotintuc.vn, luatvietnam.vn; chưa có bản gốc |
| Luật 42/2024 | atvsld-sct-vn, hc-sct-vn, hl-vlncn-sct-vn, hnh-sct-vn, kho-vlncn-sct-vn, pccc-sct-vn, qlks-sct-vn, sct-laocai-org-vn, sd-vlncn-sct-vn, vbhc-vn, xp-hc-vlncn-sct-vn, xp-sct-vn |  | Luật sửa đổi, bổ sung Luật Quản lý, sử dụng vũ khí, vật liệu nổ và công cụ hỗ trợ và Luật PCCC và CNCH — Quốc hội thông qua 20/11/2026, chưa có số hiệu; hiệu lực 01/3/2027 theo đa số nguồn (một nguồn ghi 01/7/2027) | Luật Quản lý sử dụng vũ khí VLNCN CCHT; VBHN 78/VBHN-VPQH; uỷ quyền cấp GP sử dụng VLNCN cho Sở: QĐ 2867/QĐ-UBND từ 20/8/2026; rà mạng 24/11/2026: luật sửa đổi đã thông qua 20/11/2026 (tuoitre.vn, nhandan.vn, luatvietnam.vn), chưa có bản gốc; rà mạng 01/12/2026: luật sửa đổi thông qua 20/11/2026 vẫn chưa có số hiệu, chưa có lệnh công bố; hiệu lực vẫn mâu thuẫn 01/3/2027 (đa số) và 01/7/2027 (một trang Công an tỉnh) |
| Luật 55/2024 | kho-vlncn-sct-vn, pccc-sct-vn, xp-sct-vn |  | Luật sửa đổi, bổ sung Luật Quản lý, sử dụng vũ khí, vật liệu nổ và công cụ hỗ trợ và Luật PCCC và CNCH — Quốc hội thông qua 20/11/2026, chưa có số hiệu; hiệu lực 01/3/2027 theo đa số nguồn (một nguồn ghi 01/7/2027) | Luật PCCC và CNCH; rà mạng 24/11/2026: luật sửa đổi đã thông qua 20/11/2026 (bỏ thủ tục kiểm tra công tác nghiệm thu về PCCC theo báo chí), chưa có bản gốc |
| Luật 84/2015 | atvsld-sct-vn, xp-sct-vn |  | Luật sửa đổi, bổ sung một số điều của Luật An toàn, vệ sinh lao động — Quốc hội thông qua 21/11/2026, chưa có số hiệu, chưa có lệnh công bố; hiệu lực 01/3/2027 theo đề nghị của Chính phủ, sau khi thông qua chưa có nguồn xác nhận lại (rà 01/12/2026) | Luật ATVSLĐ; rà mạng 24/11/2026, nguồn daibieunhandan.vn, vov.vn; chưa có bản gốc |
| Luật 15/2012 | hl-vlncn-sct-vn, sd-vlncn-sct-vn |  | Luật Xử lý vi phạm hành chính (sửa đổi), 6 chương 131 điều — Quốc hội thông qua 20/11/2026, chưa có số hiệu; hiệu lực 01/01/2028 trừ khoản 1 Điều 131 | Luật XLVPHC; bản hợp nhất 63/VBHN-VPQH 2025; Luật 88 bãi bỏ Đ38–49, 51 — thẩm quyền theo NĐ 189/2025; rà mạng 24/11/2026, nguồn xaydungchinhsach.chinhphu.vn, congthuong.vn, luatvietnam.vn; chưa có bản gốc; rà mạng 01/12/2026: chưa có số hiệu, chưa có lệnh công bố |
| NĐ 46/2026 | attp-sct-vn, xp-sct-vn |  | TẠM NGƯNG theo NQ 15/2026 | ATTP — đọc attp-sct-vn reference 08 trước khi dẫn |
| NĐ 145/2025 | kccn-sct-vn | Bãi bỏ toàn bộ từ 01/12/2026 (NĐ 356/2026) |  | Phân định thẩm quyền chính quyền địa phương 02 cấp lĩnh vực quy hoạch đô thị và nông thôn; đối chiếu bản gốc 27/11/2026 (toàn văn thuvienphapluat.vn trong van-ban-goc) |
| NĐ 16/2022 | xp-sct-vn |  | Dự thảo NĐ thay thế | Xử phạt xây dựng — kiểm tra khi có nghị định mới; hiệu lực máy trích từ ND-16-2022-NDCP-xu-phat-xay-dung.txt; rà mạng 24/11/2026: kết quả tìm kiếm ghi NĐ 339/2026/NĐ-CP thay NĐ 16/2022 (hiệu lực 26/8/2026) — một lượt tra, chưa đối chiếu bản gốc, cần kiểm trước khi dẫn |
| NĐ 45/2022 | bvmt-sct-vn, xp-sct-vn | NĐ 412/2026 (14/11/2026) |  | Xử phạt BVMT; Sở CT chỉ Đ45–46 (k4 Đ64); lập BB cần QĐ giao (Đ71 không liệt kê Sở CT); rà mạng 24/11/2026: NĐ 412/2026/NĐ-CP bãi bỏ, thay NĐ 45/2022 (chinhphu.vn, nhandan.vn, luatvietnam.vn khớp nhau), chưa đối chiếu bản gốc — chưa sửa điều khoản trong plugin |
| NĐ 36/2020 | atvsld-sct-vn, qlks-sct-vn, xp-sct-vn | NĐ 419/2026 (phần khoáng sản, từ 15/01/2027) | NĐ 419/2026/NĐ-CP ngày 23/11/2026 (xử phạt khoáng sản, hiệu lực 15/01/2027) — chưa đọc bản gốc nên chưa ghi cột thay thế | Xử phạt tài nguyên nước, khoáng sản; Đ65 (bản 04/2022): thanh tra CT xử Đ36, 38, 39, 48, 55–62; lập BB theo QĐ 5116/QĐ-SCT |
| NĐ 71/2019 | hc-sct-vn, hl-vlncn-sct-vn, hnh-sct-vn, kho-vlncn-sct-vn, qlks-sct-vn, sd-vlncn-sct-vn, xp-hc-vlncn-sct-vn, xp-sct-vn | NĐ 275/2026 (25/8/2026) |  | Xử phạt hóa chất, VLNCN — đã thay thế; chỉ dẫn cho hành vi trước 25/8/2026; hiệu lực máy trích từ ND-71-2019-xu-phat-VPHC-hoachat-VLNCN.txt |
| TT 41/2023 | attp-sct-vn | TT 33/2026 (01/7/2026) |  | TT-BCT Danh mục sản phẩm, hàng hóa có khả năng gây mất an toàn; hết hiệu lực theo khoản 2 Điều 6 TT 33/2026/TT-BCT |
| TT 36/2019 | attp-sct-vn, atvsld-sct-vn | TT 34/2026 (01/7/2026) |  | TT-BCT quản lý chất lượng sản phẩm, hàng hóa; hết hiệu lực theo khoản 2 Điều 18 TT 34/2026/TT-BCT ngày 30/6/2026 (hiệu lực 01/7/2026; cùng hết hiệu lực: TT 46/2015/TT-BCT, Điều 10 TT 38/2025/TT-BCT); đối chiếu bản gốc 22/11/2026 (vbhc-vn/van-ban-goc/chua-phan-loai). Mã TT 34/2026 trùng thông tư của bộ khác nên không lập dòng riêng |
| TT 26/2016 | tkm-sct-vn | TT 31/2025 (01/7/2025) |  | Nội dung thiết kế cơ sở dự án khai thác khoáng sản, thiết kế mỏ; rà mạng 24/11/2026: TT 31/2025/TT-BCT ngày 16/5/2025, hiệu lực 01/7/2025 bãi bỏ TT 26/2016 — khớp tkm-sct-vn SKILL.md mục II (ghi theo bản gốc TT 31/2025 trong kho); TT 26/2016 chỉ áp cho hồ sơ 25/01/2017–30/6/2025 |
| QĐ 6320/QĐ-SCT | bvmt-sct-vn, dacn-sct-vn, hc-sct-vn, hl-vlncn-sct-vn, hnh-sct-vn, ho-so-sct-vn, kccn-sct-vn, kho-vlncn-sct-vn, pccc-sct-vn, qlks-sct-vn, quy-hoach-ct-vn, sct-laocai-org-vn, sd-vlncn-sct-vn, tkm-sct-vn, vbhc-vn, xd-sct-vn, xp-sct-vn | QĐ 7750/QĐ-SCT (17/11/2026) |  | Phân công nhiệm vụ GĐ, PGĐ (lịch sử, áp dụng 05/10–16/11/2026) — thay bằng QĐ 7750/QĐ-SCT ngày 17/11/2026; đối chiếu bản gốc 22/10/2026 |
| QĐ 44/2021/QĐ-UBND | bvmt-sct-vn | QĐ 3556/QĐ-UBND (bãi bỏ từ 30/9/2026) |  | Quy chế dữ liệu TNMT tỉnh Lào Cai cũ — đã bãi bỏ |
| QĐ 1131/QĐ-TTG | dacn-sct-vn | QĐ 21/2026/QĐ-TTg (01/7/2026) |  | Danh mục công nghệ chiến lược cũ (11 nhóm, 35 sản phẩm) — KHÔNG dẫn sau 01/7/2026 |
| QĐ 154/QĐ-TTG | qlks-sct-vn, quy-hoach-ct-vn | QĐ 1626/QĐ-TTg (15/12/2023 — hết điều kiện kéo dài) |  | Kéo dài kỳ quy hoạch KS làm VLXD (QĐ 152/2008 + QĐ 45/2012) và KS làm xi măng (QĐ 105/2008 + QĐ 1065/2010) ĐẾN KHI QH VLXD 2021-2030 được phê duyệt → hết vai trò từ 15/12/2023. Việc hiện nay dẫn QĐ 1626; chỉ dùng giải trình hồ sơ 29/01/2022 → 15/12/2023. ref 10 mục V; qlks-sct-vn ref 24 mục IV |
| QĐ 59/QĐ-SCT | attp-sct-vn, sct-laocai-org-vn, sd-vlncn-sct-vn | QĐ 6226/QĐ-SCT (02/10/2026) |  | Quy định CNNV Văn phòng và các phòng thuộc Sở Công Thương (lịch sử) — thay bằng QĐ 6226/QĐ-SCT ngày 02/10/2026 |
| QĐ 766/QĐ-SCT | sct-laocai-org-vn, sd-vlncn-sct-vn | QĐ 6320/QĐ-SCT (06/10/2026) |  | Phân công nhiệm vụ GĐ, PGĐ (lịch sử) — thay bằng QĐ 6320/QĐ-SCT ngày 06/10/2026 |
| QĐ 866/QĐ-TTG | dacn-sct-vn, kccn-sct-vn, qlks-sct-vn, quy-hoach-ct-vn, tkm-sct-vn |  | Dự thảo điều chỉnh toàn diện (Cục ĐC&KS, 3/2026 — chưa ký) | Quy hoạch thăm dò, khai thác, chế biến, sử dụng các loại khoáng sản (nhóm I). KH thực hiện: QĐ 333/QĐ-TTg 23/4/2024. Bản thuyết minh QHT 07/6/2026 ghi nhầm ngày 17/8/2023 — ngày đúng 18/7/2023. Từ 15/9/2026 kiến nghị điều chỉnh gửi Bộ Công Thương |
| NQ 13/2017/NQ-HĐND | xp-sct-vn | NQ 40/2026/NQ-HĐND (bãi bỏ từ 01/11/2026) |  | HĐND tỉnh Lào Cai — mức chi quản lý nhà nước về thi hành pháp luật XLVPHC; hết hiệu lực 01/11/2026 theo k2 Đ4 NQ 40/2026/NQ-HĐND |

## Dùng ở ≥3 plugin nhưng chưa có trạng thái — cần rà bản gốc rồi ghi vào `trang-thai.csv`

- Luật 147/2025 (3 plugin: qlks-sct-vn, quy-hoach-ct-vn, tkm-sct-vn)
- Luật 69/2025 (4 plugin: hc-sct-vn, hnh-sct-vn, ho-so-sct-vn, xp-sct-vn)
- Luật 67/2020 (3 plugin: atvsld-sct-vn, xp-hc-vlncn-sct-vn, xp-sct-vn)
- Luật 6/2007 (3 plugin: hc-sct-vn, xp-hc-vlncn-sct-vn, xp-sct-vn)
- VBHN 78/VBHN-VPQH (3 plugin: hl-vlncn-sct-vn, kho-vlncn-sct-vn, sd-vlncn-sct-vn)
- NĐ 21/2026 (4 plugin: bvmt-sct-vn, kccn-sct-vn, qlks-sct-vn, tkm-sct-vn)
- NĐ 212/2026 (3 plugin: kccn-sct-vn, kho-vlncn-sct-vn, xd-sct-vn)
- NĐ 24/2026 (3 plugin: hc-sct-vn, hnh-sct-vn, xp-sct-vn)
- NĐ 25/2026 (5 plugin: hc-sct-vn, hnh-sct-vn, ho-so-sct-vn, xp-hc-vlncn-sct-vn, xp-sct-vn)
- NĐ 96/2026 (5 plugin: dacn-sct-vn, ho-so-sct-vn, kccn-sct-vn, qlks-sct-vn, quy-hoach-ct-vn)
- NĐ 136/2025 (3 plugin: attp-sct-vn, bvmt-sct-vn, qlks-sct-vn)
- NĐ 139/2025 (7 plugin: attp-sct-vn, hc-sct-vn, hl-vlncn-sct-vn, hnh-sct-vn, kccn-sct-vn, pccc-sct-vn, sd-vlncn-sct-vn)
- NĐ 140/2025 (3 plugin: kho-vlncn-sct-vn, tkm-sct-vn, xd-sct-vn)
- NĐ 144/2025 (3 plugin: kho-vlncn-sct-vn, tkm-sct-vn, xd-sct-vn)
- NĐ 178/2025 (3 plugin: kccn-sct-vn, quy-hoach-ct-vn, xd-sct-vn)
- NĐ 187/2025 (3 plugin: qlks-sct-vn, quy-hoach-ct-vn, vbhc-vn)
- NĐ 190/2025 (4 plugin: atvsld-sct-vn, hnh-sct-vn, xp-hc-vlncn-sct-vn, xp-sct-vn)
- NĐ 193/2025 (6 plugin: bvmt-sct-vn, ho-so-sct-vn, kccn-sct-vn, qlks-sct-vn, sct-laocai-org-vn, tkm-sct-vn)
- NĐ 282/2025 (5 plugin: pccc-sct-vn, qlks-sct-vn, sd-vlncn-sct-vn, xp-hc-vlncn-sct-vn, xp-sct-vn)
- NĐ 335/2025 (28 plugin: attp-sct-vn, atvsld-sct-vn, bpb-sct-vn, bvmt-sct-vn, cong-ty-tay-bac-vn, dacn-sct-vn, dat-dai-sct-vn, data360x-sct-vn, hc-sct-vn, hl-vlncn-sct-vn, hnh-sct-vn, ho-so-sct-vn, kccn-sct-vn, kho-vlncn-sct-vn, mau-dgrr-khuc-vlncn, pccc-sct-vn, qlks-sct-vn, quy-hoach-ct-vn, sct-laocai-org-vn, sd-vlncn-sct-vn, skcn-vn, tkm-sct-vn, tra-cuu-sct-vn, vbhc-pdf-reader-vn, vbhc-vn, xd-sct-vn, xp-hc-vlncn-sct-vn, xp-sct-vn)
- NĐ 40/2025 (3 plugin: qlks-sct-vn, sct-laocai-org-vn, tkm-sct-vn)
- NĐ 62/2025 (4 plugin: dacn-sct-vn, dat-dai-sct-vn, qlks-sct-vn, quy-hoach-ct-vn)
- NĐ 68/2025 (4 plugin: atvsld-sct-vn, hnh-sct-vn, xp-hc-vlncn-sct-vn, xp-sct-vn)
- NĐ 78/2025 (3 plugin: qlks-sct-vn, quy-hoach-ct-vn, vbhc-vn)
- NĐ 175/2024 (7 plugin: kccn-sct-vn, kho-vlncn-sct-vn, pccc-sct-vn, qlks-sct-vn, tkm-sct-vn, xd-sct-vn, xp-sct-vn)
- NĐ 53/2024 (3 plugin: dat-dai-sct-vn, ho-so-sct-vn, qlks-sct-vn)
- NĐ 96/2024 (3 plugin: ho-so-sct-vn, kccn-sct-vn, vbhc-vn)
- NĐ 35/2023 (3 plugin: kho-vlncn-sct-vn, tkm-sct-vn, xd-sct-vn)
- NĐ 56/2023 (3 plugin: pccc-sct-vn, sd-vlncn-sct-vn, xp-sct-vn)
- NĐ 70/2023 (3 plugin: atvsld-sct-vn, kccn-sct-vn, qlks-sct-vn)
- NĐ 8/2022 (3 plugin: bvmt-sct-vn, kccn-sct-vn, xp-sct-vn)
- NĐ 144/2021 (4 plugin: pccc-sct-vn, sd-vlncn-sct-vn, xp-hc-vlncn-sct-vn, xp-sct-vn)
- NĐ 15/2021 (3 plugin: pccc-sct-vn, qlks-sct-vn, tkm-sct-vn)
- NĐ 31/2021 (3 plugin: kccn-sct-vn, vbhc-vn, xp-sct-vn)
- NĐ 51/2021 (3 plugin: kccn-sct-vn, qlks-sct-vn, quy-hoach-ct-vn)
- NĐ 6/2021 (5 plugin: ho-so-sct-vn, kccn-sct-vn, kho-vlncn-sct-vn, tkm-sct-vn, xd-sct-vn)
- NĐ 15/2018 (3 plugin: attp-sct-vn, skcn-vn, xp-sct-vn)
- NĐ 105/2017 (3 plugin: attp-sct-vn, vbhc-vn, xp-sct-vn)
- TT 11/2026 (3 plugin: attp-sct-vn, bvmt-sct-vn, qlks-sct-vn)
- TT 34/2026 (5 plugin: attp-sct-vn, kccn-sct-vn, kho-vlncn-sct-vn, tkm-sct-vn, xd-sct-vn)
- TT 39/2026 (3 plugin: attp-sct-vn, kho-vlncn-sct-vn, xd-sct-vn)
- TT 55/2026 (4 plugin: dacn-sct-vn, ho-so-sct-vn, kccn-sct-vn, quy-hoach-ct-vn)
- TT 9/2026 (4 plugin: attp-sct-vn, bvmt-sct-vn, hl-vlncn-sct-vn, sd-vlncn-sct-vn)
- TT 2/2025 (4 plugin: bvmt-sct-vn, kho-vlncn-sct-vn, tkm-sct-vn, xd-sct-vn)
- TT 26/2025 (3 plugin: hnh-sct-vn, qlks-sct-vn, quy-hoach-ct-vn)
- TT 31/2025 (3 plugin: qlks-sct-vn, tkm-sct-vn, xp-sct-vn)
- TT 37/2025 (5 plugin: attp-sct-vn, kccn-sct-vn, pccc-sct-vn, qlks-sct-vn, sct-laocai-org-vn)
- TT 38/2025 (11 plugin: attp-sct-vn, hl-vlncn-sct-vn, hnh-sct-vn, kccn-sct-vn, kho-vlncn-sct-vn, mau-dgrr-khuc-vlncn, pccc-sct-vn, qlks-sct-vn, sct-laocai-org-vn, sd-vlncn-sct-vn, vbhc-vn)
- TT 5/2025 (4 plugin: dacn-sct-vn, ho-so-sct-vn, kccn-sct-vn, qlks-sct-vn)
- TT 23/2024 (11 plugin: hc-sct-vn, hl-vlncn-sct-vn, hnh-sct-vn, kho-vlncn-sct-vn, mau-dgrr-khuc-vlncn, qlks-sct-vn, sct-laocai-org-vn, sd-vlncn-sct-vn, vbhc-vn, xp-hc-vlncn-sct-vn, xp-sct-vn)
- TT 75/2024 (5 plugin: hl-vlncn-sct-vn, hnh-sct-vn, kho-vlncn-sct-vn, sd-vlncn-sct-vn, vbhc-vn)
- TT 98/2024 (3 plugin: hl-vlncn-sct-vn, sd-vlncn-sct-vn, vbhc-vn)
- TT 6/2021 (4 plugin: kho-vlncn-sct-vn, pccc-sct-vn, tkm-sct-vn, xd-sct-vn)
- TT 32/2019 (3 plugin: kho-vlncn-sct-vn, quy-hoach-ct-vn, sd-vlncn-sct-vn)
- QĐ 3226/QĐ-UBND (3 plugin: data360x-sct-vn, ho-so-sct-vn, kccn-sct-vn)
- QĐ 2872/QĐ-SCT (3 plugin: hc-sct-vn, xp-hc-vlncn-sct-vn, xp-sct-vn)
- QĐ 1958/QĐ-TTG (5 plugin: bpb-sct-vn, cong-ty-tay-bac-vn, dacn-sct-vn, ho-so-sct-vn, kccn-sct-vn)
- QĐ 1382/QĐ-UBND (4 plugin: dacn-sct-vn, ho-so-sct-vn, kccn-sct-vn, quy-hoach-ct-vn)
- QĐ 1086/QĐ-TTG (3 plugin: dacn-sct-vn, kccn-sct-vn, quy-hoach-ct-vn)
- QĐ 1050/QĐ-SCT (4 plugin: hl-vlncn-sct-vn, sd-vlncn-sct-vn, xp-hc-vlncn-sct-vn, xp-sct-vn)
- QĐ 316/QĐ-TTG (4 plugin: dacn-sct-vn, kccn-sct-vn, qlks-sct-vn, quy-hoach-ct-vn)
- QĐ 409/QĐ-BXD (4 plugin: ho-so-sct-vn, kccn-sct-vn, tkm-sct-vn, xd-sct-vn)
- QĐ 53/QĐ-UBND (3 plugin: attp-sct-vn, dacn-sct-vn, sct-laocai-org-vn)
- QĐ 767/QĐ-UBND (3 plugin: bpb-sct-vn, dacn-sct-vn, kccn-sct-vn)
- QĐ 768/QĐ-TTG (3 plugin: dacn-sct-vn, kccn-sct-vn, quy-hoach-ct-vn)
- NQ 19/2026/NQ-CP (4 plugin: attp-sct-vn, hc-sct-vn, hnh-sct-vn, kccn-sct-vn)
- NQ 66.18/2026/NQ-CP (9 plugin: attp-sct-vn, atvsld-sct-vn, hc-sct-vn, hnh-sct-vn, kccn-sct-vn, kho-vlncn-sct-vn, pccc-sct-vn, sd-vlncn-sct-vn, xd-sct-vn)
- NQ 66.19/2026/NQ-CP (3 plugin: bvmt-sct-vn, kccn-sct-vn, qlks-sct-vn)
- NQ 25/NQ-HĐND (3 plugin: kccn-sct-vn, qlks-sct-vn, quy-hoach-ct-vn)
- NQ 48/NQ-HĐND (3 plugin: dacn-sct-vn, kccn-sct-vn, sct-laocai-org-vn)
- NQ 5/NQ-HĐND (3 plugin: dacn-sct-vn, kccn-sct-vn, quy-hoach-ct-vn)
- QCVN 40:2025/BTNMT (3 plugin: bvmt-sct-vn, kccn-sct-vn, qlks-sct-vn)
- QCVN 06:2022/BXD (4 plugin: hc-sct-vn, kccn-sct-vn, kho-vlncn-sct-vn, pccc-sct-vn)
- QCVN 01:2021/BXD (3 plugin: bvmt-sct-vn, ho-so-sct-vn, kccn-sct-vn)
- QCVN 05A:2020/BCT (3 plugin: hc-sct-vn, pccc-sct-vn, xp-sct-vn)
- QCVN 01:2019/BCT (12 plugin: cong-ty-tay-bac-vn, hl-vlncn-sct-vn, kho-vlncn-sct-vn, mau-dgrr-khuc-vlncn, pccc-sct-vn, qlks-sct-vn, quy-hoach-ct-vn, sd-vlncn-sct-vn, tkm-sct-vn, xd-sct-vn, xp-hc-vlncn-sct-vn, xp-sct-vn)
- QCVN 04:2017/BCT (3 plugin: qlks-sct-vn, sd-vlncn-sct-vn, tkm-sct-vn)
