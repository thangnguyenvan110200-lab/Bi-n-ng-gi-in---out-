# Bộ chỉ số dashboard – rà soát B.A Director × BOD

Mục tiêu: biết **giá nhập (FCA Nikon)**, **giá bán cho khách**, **rebate** của từng body / cấu hình → quyết định **giao hàng cho khách nào** và **đàm phán FCA/rebate với Nikon**.

## Nguồn & độ hạt
- `PO Combo`: các dòng PO (body × khách × tháng × cấu hình), có SL, giá bán, FCA chính, FCA lens, FCA phụ kiện, rebate. Đây là **bảng fact**, mọi số bình quân tính theo số máy.
- `Top 10 Body`: tên combo, loại cấu hình, cấu phần (kit gốc, tham chiếu trong kit, phụ kiện).

## Định nghĩa
| Chỉ số | Công thức (trên mỗi dòng PO, cộng dồn theo SL) |
|---|---|
| Doanh thu | Giá bán/máy × SL |
| FCA gốc | (FCA chính + FCA lens + FCA phụ kiện) × SL |
| Phụ kiện tặng kèm | FCA phụ kiện × SL (bán cho khách giá 0) |
| Rebate | Rebate/máy × SL |
| Rebate % | Rebate ÷ FCA gốc |
| Net FCA (giá nhập ròng) | FCA gốc − Rebate |
| Lãi gộp | Doanh thu − Net FCA |
| Lãi/máy, Biên | Lãi gộp ÷ SL; Lãi gộp ÷ Doanh thu |
| Net tối đa (đàm phán) | Giá bán/máy × (1 − biên mục tiêu) |
| Cần đàm phán | max(0, Net FCA/máy − Net tối đa) × SL |
| Lãi nếu không tặng phụ kiện | Lãi gộp + Phụ kiện tặng kèm (giả định giá bán & rebate không đổi) |

## Phân tầng hiển thị (BOD)
1. **To nhất**: Lãi gộp sau rebate (kèm biên %, lãi/máy, cột lãi/lỗ theo tháng).
2. **Hàng KPI**: Doanh thu · Net FCA · Rebate (% FCA) · Số máy (kèm chi phí phụ kiện so với lãi).
3. **Cầu giá 1 máy**: FCA thân máy → + phụ kiện → FCA gốc → − rebate → Net FCA → Giá bán → Lãi.
4. **Điểm cần quyết định** (tự sinh theo bộ lọc): phân bổ khách, body lỗ, phụ kiện, rebate biến động.

## Phân tích hỗ trợ quyết định (B.A)
- **Giá nhập vs giá bán theo tháng**: small multiples 10 body; chọn body → biểu đồ lớn + bảng tháng + tách BB/PMD.
- **Giao cho khách nào**: dumbbell lãi/máy BB vs PMD theo body + đề xuất.
- **Đàm phán Nikon**: thanh trượt biên mục tiêu → $ cần giảm FCA/tăng rebate theo body hoặc cấu hình; so với phương án Nikon tài trợ phụ kiện.
- **Biến động rebate**: heatmap body/cấu hình × tháng (% FCA hoặc $/máy), biên độ, thay đổi đầu → cuối.
- **Phụ kiện tặng kèm**: phụ kiện/máy so với lãi/máy.
- **Drill-down cấu hình**: so sánh combo theo tháng, thẻ từng combo, bảng có dòng PO & cấu phần.
- **Chất lượng dữ liệu**: dòng REVIEW, rebate lệch/thiếu.

## Bộ lọc (thanh bên trái, luôn hiển thị)
| Nhóm | Bộ lọc | Ai dùng / để làm gì |
|---|---|---|
| Kỳ dữ liệu | Nút nhanh (Cả kỳ, Tháng gần nhất, 3 tháng gần nhất, Quý 3, T6–T8, T9–T11), Từ–Đến tháng, chọn lẻ tháng | BOD xem nhanh tháng mới nhất; B.A cắt kỳ tuỳ ý |
| | So sánh với kỳ trước cùng độ dài | BOD: KPI tổng quan hiện ▲▼ so với kỳ trước (khi kỳ chọn liền mạch) |
| Sản phẩm | Mã Body, Phân khúc (Full-frame / APS-C / Compact), Loại cấu hình, Quà tặng kèm (FTZ II, pin, lens, không quà), Tìm SKU | B.A khoanh cấu hình; BOD nhìn theo phân khúc |
| Khách hàng | Tất cả / BB / PMD | Phân bổ hàng |
| Hiệu quả & dữ liệu | Biên lãi mục tiêu (dùng cho phần đàm phán & đánh dấu cấu hình dưới mục tiêu), lọc dòng PO có lãi / dưới mục tiêu / lỗ, chất lượng dữ liệu (bỏ REVIEW, chỉ dòng OK, chỉ dòng cần kiểm tra) | B.A kiểm tra; BOD chỉ xem điểm nóng |
| Tiện ích | Chip bộ lọc đang bật (bấm ✕ để bỏ), Xoá bộ lọc, phạm vi (số dòng PO, số máy), Xuất CSV dòng PO đã lọc, Sáng/tối | Cả hai |

## Giới hạn
- File không có chi phí logistics, công nợ, chiết khấu thanh toán → “lãi gộp” là lãi trên giá FCA, chưa phải lợi nhuận ròng.
- Dòng PO trạng thái REVIEW có thể làm lệch lãi; dùng bộ lọc “Chất lượng dữ liệu → Bỏ dòng REVIEW” để xem số đã loại.
