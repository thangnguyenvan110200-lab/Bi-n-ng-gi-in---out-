# Nikon Top 10 Body – Dashboard combo BB & PMD

Dashboard trình bày sheet **Top 10 Body** (lịch sử combo theo tháng, 06–11/2026, 4,672 máy, 49 cấu hình).

## Xem dashboard
Mở `index.html` bằng trình duyệt (file tự chứa, không cần server). Nếu bật GitHub Pages (Settings → Pages → Deploy from branch `main`, thư mục `/`), dashboard có link web riêng.

## Tính năng
- Bộ lọc **Mã Body**, **Khách hàng** (BB / PMD), **Loại cấu hình** (bán riêng / kit + phụ kiện / body + phụ kiện, lens), tìm theo SKU.
- Chọn mã body → thẻ chi tiết (giá bán, FCA gốc, Net FCA theo tháng) và bảng các combo/bundle hoặc bán riêng của mã đó.
- **Trực quan từng combo/bundle** của mã body đang chọn: biểu đồ so sánh các combo theo tháng (Giá bán, FCA gốc, Rebate, Net FCA, Giá bán − Net), biểu đồ số máy theo combo, và thẻ riêng cho từng combo (cột FCA / Rebate / Giá bán + đường Net FCA theo tháng). Trỏ chuột để xem chi tiết.
- Bấm ▸ ở mỗi cấu hình để xem cấu phần trên PO (kit gốc, tham chiếu trong kit, phụ kiện).
- Sắp xếp bảng theo cột, giao diện sáng/tối, link giữ trạng thái lọc (`#body=…&kh=…`).

## Cập nhật dữ liệu
```bash
pip install openpyxl
python3 scripts/extract.py Nikon_Top10_Body_Combo_BB_PMD.xlsx data.json
python3 scripts/build.py data.json
```

## Kế hoạch nâng cấp UX/UI
Xem [IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md) – áp dụng nguyên tắc Liquid Glass (Apple) cho dashboard.
