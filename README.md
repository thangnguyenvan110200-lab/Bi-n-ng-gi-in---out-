# Nikon Top 10 Body – Giá nhập, giá bán & rebate

Dashboard cho nhà phân phối độc quyền Nikon: FCA Nikon (giá nhập), giá bán cho khách BB/PMD, rebate theo body/cấu hình, T6–T11/2026 (4,672 máy, 49 cấu hình, 76 dòng PO).

## Xem dashboard
Mở `index.html` bằng trình duyệt (tự chứa, không cần server). Hoặc bật GitHub Pages: Settings → Pages → nhánh `main`, thư mục `/`.

## Các phần
1. **Tổng quan BOD** – lãi gộp sau rebate, doanh thu, Net FCA, rebate, số máy; cầu giá 1 máy; điểm cần quyết định.
2. **Giá nhập vs giá bán** theo tháng (10 body hoặc 1 body chi tiết, tách BB/PMD).
3. **Giao hàng cho khách nào** – lãi/máy BB vs PMD theo body + đề xuất.
4. **Đàm phán FCA với Nikon** – biên mục tiêu → số tiền cần giảm FCA / tăng rebate.
5. **Biến động rebate** – heatmap theo tháng (% FCA hoặc $/máy).
6. **Phụ kiện tặng kèm** – chi phí ẩn so với lãi.
7. **Chi tiết cấu hình** – biểu đồ từng combo/bundle, bảng có dòng PO và cấu phần.
8. **Chất lượng dữ liệu** – dòng REVIEW, rebate lệch.

Bộ lọc nằm ở thanh bên trái, luôn hiển thị (trên điện thoại mở bằng nút “☰ Bộ lọc”): kỳ dữ liệu + so sánh kỳ trước, Mã Body, phân khúc, loại cấu hình, quà tặng kèm, tìm SKU, khách hàng, biên mục tiêu, lọc dòng lãi/lỗ, chất lượng dữ liệu, xuất CSV. Định nghĩa chỉ số: [METRICS.md](METRICS.md).

## Cập nhật dữ liệu
```bash
pip install openpyxl
python3 scripts/extract.py Nikon_Top10_Body_Combo_BB_PMD.xlsx data.json
python3 scripts/build.py data.json
```

## Kế hoạch UX/UI
[IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md) – áp dụng nguyên tắc Liquid Glass (Apple).

## Logo
`assets/nikon.svg` lấy từ bộ [Simple Icons](https://simpleicons.org) (bộ sưu tập CC0). Logo và nhãn hiệu Nikon thuộc Nikon Corporation; sử dụng theo hướng dẫn thương hiệu của Nikon (https://www.nikon.com/usage/group-info).
