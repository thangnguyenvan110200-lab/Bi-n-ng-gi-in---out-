# Nikon Việt Nam – Giá nhập, giá bán & phân bổ

Dashboard web cho nhà phân phối: Gross FCA, rebate, Net FCA, giá bán theo khách hàng trong 6 tháng, để đàm phán FCA với Nikon và phân bổ hàng cho khách có lợi nhất.

**Web:** https://thangnguyenvan110200-lab.github.io/Bi-n-ng-gi-in---out-/

## 6 trang
- **Ma trận deal** (trang đầu) – mã × khách × 6 tháng, ô màu theo lãi/máy; dòng bảng giá Nikon theo tháng; cột hành động tự tính (giá sàn theo biên mục tiêu, lỗ → tăng giá/xin rebate, rebate thấp hơn khách khác cùng bundle, FCA tăng, khách ngưng mua, khách lãi nhất → ưu tiên phân bổ); “Việc cần làm ngay” xếp theo $ (sao chép / CSV); phiếu đàm phán từng mã in được PDF; nhãn thiếu phân bổ/PO và ⚠ dòng PO chưa xác minh.
0. **Bảng giá trực diện** – mỗi mã một dòng: Gross FCA Nikon, rebate, Net FCA, giá bán, lãi/máy, thanh giá (Net + Rebate = FCA, vạch = giá bán), xu hướng 6 tháng; bấm để xem giá theo từng khách. Lọc kỳ, phạm vi Top 10 / tất cả SKU, nhóm khách.
1. **Top 10 Body** – cây nhiều lớp Body → Combo theo khách (nhóm Xuất BB+PMD / NKD) → Thành phần → Tham chiếu trong kit. Mỗi dòng có sparkline 6 tháng; bấm để xem biểu đồ Gross FCA / Net FCA / Giá bán / Rebate, bảng tháng và bản đồ lãi/máy từng combo.
2. **Dashboard sản phẩm** – chọn SKU bất kỳ: FCA, Net FCA, giá bán gần nhất; giá nhập vs giá bán theo tháng; rebate bảng giá vs thực tế; SL bán vs nhu cầu vs kế hoạch phân bổ; giá bán theo khách; lịch sử bundle; tỷ lệ đáp ứng.
3. **So sánh khách hàng** – chọn SKU + kỳ: xếp hạng khách theo lãi/máy, giá bán theo tháng của top khách, bảng hiệu quả kinh doanh.
4. **Tối ưu phân bổ** – nhập SL có sẵn, nhu cầu, giá, rebate, phụ kiện từng khách; dashboard giao SL tối thiểu rồi ưu tiên khách lãi/máy cao nhất, so với chia theo tỷ lệ nhu cầu.

## Nguồn dữ liệu (file .xlsm)
`Top 10 Body`, `Fact_Sales_Final` (bán NKD + PO bundle BB/PMD), `Fact_Rebate` (bảng giá tháng), `Fact_Allocation`, `Fact_Demand_Group`, `Allocation_Inputs`, `Dim_Customer`, `Dim_Product`.

## Cập nhật dữ liệu
```bash
pip install openpyxl
python3 scripts/extract.py Nikon_Allocation_System_Top10_All_Customers_Fixed.xlsm data.json
python3 scripts/build.py data.json
```

## Logo
`assets/nikon-logo.png` (logo do nhà phân phối cung cấp). Logo và nhãn hiệu Nikon thuộc Nikon Corporation.
