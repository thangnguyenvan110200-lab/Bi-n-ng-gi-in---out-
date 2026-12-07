# Định nghĩa chỉ số

| Chỉ số | Cách tính |
|---|---|
| Gross FCA | Giá Nikon. BB/PMD: FCA của PO bundle (gồm phụ kiện tặng). NKD: FCA bảng giá tháng bán (`Fact_Rebate`). |
| Rebate | BB/PMD: rebate thực nhận trên PO. NKD: rebate mặc định trong bảng giá. |
| Net FCA | Gross FCA − Rebate. Bảng giá thiếu tháng bán → lấy tháng gần nhất trước đó. |
| Giá bán (ASP) | Doanh thu ÷ SL, bình quân theo SL. |
| Lãi/máy | Giá bán − Net FCA. Top 10: AVG giá bán − AVG Net Cost (theo sheet). |
| Lãi đóng góp | Lãi/máy × SL. Biên = Lãi đóng góp ÷ Doanh thu. |
| Tỷ lệ đáp ứng | SL bán (NKD) hoặc PO thực tế (Xuất) ÷ nhu cầu Monthly PO. |
| Tối ưu phân bổ | Net FCA = Gross FCA + phụ kiện − rebate. Giao SL tối thiểu trước (khách lãi cao trước), phần còn lại cho khách lãi/máy cao nhất, không giao thêm cho khách lỗ. So sánh với chia theo tỷ lệ nhu cầu. |

Lãi ở đây là chênh lệch giá bán và giá FCA; chưa trừ logistics, công nợ, chiết khấu thanh toán.
