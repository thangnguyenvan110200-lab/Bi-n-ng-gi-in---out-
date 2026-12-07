# Implementation Plan – Nâng cấp UX/UI dashboard “Nikon Top 10 Body” theo tinh thần Liquid Glass

> Phạm vi: dashboard web `index.html` trong repo này (HTML/CSS/JS thuần, không framework).
> Nguồn tham khảo đã review (07/12/2026): Apple Developer – *Liquid Glass* và *Adopting Liquid Glass*
> (developer.apple.com/documentation/technologyoverviews/liquid-glass, …/adopting-liquid-glass).
>
> Lưu ý: Liquid Glass là vật liệu native của SwiftUI / UIKit / AppKit. Trên web không có API tương đương,
> nên plan này **dịch nguyên tắc thiết kế** sang CSS (`backdrop-filter`, `color-mix`, bo góc đồng tâm,
> media query trợ năng), không cố sao chép pixel-perfect giao diện của Apple.

---

## 1. Tóm tắt những gì Apple khuyến nghị (diễn giải lại)

| # | Nguyên tắc | Ý nghĩa với dashboard này |
|---|---|---|
| P1 | Kính là **một lớp chức năng riêng** cho điều hướng & điều khiển, nằm *trên* nội dung | Chỉ thanh lọc, thanh tab/sidebar, popover mới dùng kính. Thẻ KPI, bảng, biểu đồ là “nội dung” → nền đặc. |
| P2 | **Dùng tiết chế** – kính phủ khắp nơi làm phân tán khỏi nội dung | Tối đa 2–3 bề mặt kính trên màn hình cùng lúc. |
| P3 | Bỏ bớt nền tuỳ biến trên thanh điều hướng/control, để vật liệu tự quyết định | Bỏ border/đổ bóng nặng trên filter bar; dùng một token `--glass-*` duy nhất. |
| P4 | **Hiệu ứng mép cuộn** giữ chữ dễ đọc khi nội dung trượt dưới thanh điều khiển | Filter bar dính (sticky) cần dải mờ/gradient ở mép dưới khi trang đã cuộn. |
| P5 | Màu trong control phải **tiết chế**, có biến thể sáng/tối và chế độ tương phản cao | Màu thương hiệu chỉ cho trạng thái “đang chọn”; thêm `prefers-contrast: more`. |
| P6 | **Bo góc đồng tâm** – bán kính của phần tử con khớp với container | Hệ token bán kính: `r-outer = r-inner + padding`. |
| P7 | Control mềm, tròn hơn, **phản hồi khi tương tác** (knob/nút “hoá kính” khi nhấn, nút morph thành menu) | Segmented control có “thumb” trượt; nút mở menu biến hình thành popover. |
| P8 | Không chồng nhiều lớp kính lên nhau; giữ khoảng cách chuẩn, tránh chật | Popover mở từ filter bar có nền đặc hơn, không xếp kính-trên-kính. |
| P9 | Điều hướng rõ ràng, tách khỏi nội dung; tab bar có thể thu nhỏ khi cuộn; sidebar/inspector | Thêm cấu trúc: sidebar danh sách body + inspector chi tiết thay vì cuộn dọc dài. |
| P10 | List/table: **hàng cao hơn, padding rộng hơn, section bo góc lớn hơn; tiêu đề section viết hoa kiểu Title** (không ALL CAPS) | Bỏ `text-transform: uppercase` ở header bảng & nhãn filter. |
| P11 | Action sheet / popover **mọc ra từ chính control** gọi nó | Menu chọn body, menu xuất file neo vào nút bấm. |
| P12 | Icon chuẩn cho hành động phổ biến, **luôn có nhãn trợ năng** | Nút icon (theme, export, reset) có `aria-label`; không trộn chữ & icon trong cùng nhóm. |
| P13 | Tôn trọng cài đặt **Reduce Transparency / Reduce Motion**, test nhiều cấu hình hiển thị | `prefers-reduced-transparency`, `prefers-reduced-motion`, `forced-colors`. |
| P14 | Hỗ trợ **mọi kích thước cửa sổ**, layout tự reflow mượt | Breakpoint theo container query, sidebar co thành drawer trên mobile. |
| P15 | Gộp hiệu ứng kính để **tối ưu hiệu năng** | Giới hạn số phần tử có `backdrop-filter`; không đặt trên từng hàng bảng. |

---

## 2. Hiện trạng dashboard (audit nhanh)

| Khu vực | Hiện tại | Khoảng cách so với nguyên tắc |
|---|---|---|
| Filter bar | Sticky, đã có `backdrop-filter` blur 20px | Thiếu hiệu ứng mép cuộn (P4); nhãn ALL CAPS (P10); select hệ thống chưa đồng bộ bo góc (P6). |
| Segmented BB/PMD | Nút đổi nền tức thì | Chưa có thumb trượt / phản hồi nhấn (P7). |
| KPI cards | 4 thẻ nền trắng, đổ bóng | Ổn (nội dung = nền đặc). Cần bo góc đồng tâm với thanh split bên trong (P6). |
| Biểu đồ body | Hàng bấm được để lọc | Tốt. Thiếu bàn phím mũi tên lên/xuống; trạng thái chọn nên “nổi” hơn bằng lớp kính mỏng (P1, tiết chế). |
| Chi tiết body | Card bên phải, 3 biểu đồ nhỏ | Nên là **inspector** dính bên phải khi màn rộng (P9). |
| Bảng combo | Header ALL CAPS, mở rộng cấu phần trong dòng | Hàng hơi chật (P10); header nên title-case; mở cấu phần nên có animation chiều cao tôn trọng reduce-motion. |
| Theme | Toggle sáng/tối | Thiếu chế độ tương phản cao & reduced transparency (P5, P13). |
| Mobile | Filter bar xếp dọc, cuộn thường | Nên gom filter vào một nút “Bộ lọc” mở **sheet** từ dưới, inset khỏi mép (P11, “half sheet”). |

---

## 3. Kế hoạch triển khai theo giai đoạn

### Giai đoạn 0 – Nền móng design token (0,5 ngày)
**Mục tiêu:** một nguồn sự thật cho kính, bán kính, khoảng cách.

- [ ] Tạo khối token trong `:root`:
  ```css
  --space-1:4px; --space-2:8px; --space-3:12px; --space-4:16px; --space-5:24px;
  --r-control: 12px;               /* nút, input, chip */
  --r-card: calc(var(--r-control) + var(--space-4));   /* đồng tâm: 28px */
  --r-shell: calc(var(--r-card) + var(--space-3));     /* container ngoài */
  --glass-bg: color-mix(in srgb, var(--surface) 62%, transparent);
  --glass-stroke: color-mix(in srgb, #fff 45%, transparent);   /* viền sáng mảnh */
  --glass-shadow: 0 8px 32px rgb(0 0 0 / .10);
  --glass-blur: saturate(180%) blur(24px);
  ```
- [ ] Tạo class duy nhất `.glass` (nền + viền trong `inset 0 0 0 .5px` + highlight trên đỉnh bằng `linear-gradient`). Mọi bề mặt kính chỉ dùng class này (P3, P15).
- [ ] Thay mọi `border-radius` cứng bằng token (P6).

**Tiêu chí xong:** `grep "border-radius:[0-9]"` chỉ còn trong file token.

### Giai đoạn 1 – Phân lớp nội dung vs. điều khiển (1 ngày)
- [ ] Filter bar → `.glass`, bỏ viền xám đặc hiện tại (P1, P3).
- [ ] **Scroll edge effect** (P4): dùng `IntersectionObserver` trên một sentinel đầu trang; khi đã cuộn, thêm class `.is-scrolled` để bật `mask-image: linear-gradient(to bottom, #000 80%, transparent)` + tăng độ đặc nền kính lên 78%.
- [ ] Giữ KPI, biểu đồ, bảng ở nền đặc `--surface` — **không** áp kính (P2).
- [ ] Tối đa 3 phần tử `.glass` đồng thời: filter bar, inspector header, popover đang mở (P2, P15).

### Giai đoạn 2 – Control “sống” (1 ngày)
- [ ] Segmented control Khách hàng: thêm `<span class="thumb">` định vị bằng `transform`, trượt 220ms `cubic-bezier(.2,.8,.2,1)`; khi `:active` thumb phóng 1.04 và chuyển sang `.glass` (P7).
- [ ] Chip “Loại cấu hình”: trạng thái chọn dùng màu nhấn nhạt + dấu ✓, không đổi màu chữ sang màu series (P5).
- [ ] Thay `<select>` Mã Body bằng **nút morph thành popover** (P7, P11): popover neo ngay dưới nút, có ô tìm nhanh, danh sách 10 body kèm số máy; `Esc` đóng, focus quay về nút.
- [ ] Kích thước chạm tối thiểu 44×44px cho mọi control (HIG).

### Giai đoạn 3 – Điều hướng sidebar + inspector (1,5 ngày)
- [ ] Màn ≥ 1200px: layout 3 cột — **sidebar** (danh sách 10 body, kính mỏng) · **nội dung** (KPI + bảng) · **inspector** (chi tiết body, biểu đồ giá) (P9).
- [ ] Inspector dính (`position: sticky`), có nút đóng; khi đóng nội dung giãn ra mượt (P14).
- [ ] 768–1199px: sidebar thu thành thanh tab ngang trên cùng; inspector thành sheet từ phải.
- [ ] < 768px: filter gom vào nút “Bộ lọc (n)” mở **half sheet** inset 8px khỏi mép, kéo lên full thì nền đặc dần (P11, mục “Windows and modals”).
- [ ] Dùng **container query** (`@container`) thay vì chỉ media query để card tự reflow theo cột chứa nó (P14).
- [ ] Đồng bộ trạng thái lọc vào URL hash (đã có) để chia sẻ link đúng view.

### Giai đoạn 4 – Bảng & danh sách thoáng hơn (0,5 ngày)
- [ ] Hàng bảng: padding 14px dọc (hiện 10px), header **Title case** thay ALL CAPS (P10).
- [ ] Section cấu phần mở rộng: nền `--surface-2`, bo góc `--r-control` ở đầu/cuối nhóm, animation `grid-template-rows: 0fr → 1fr`.
- [ ] Dòng “Tham chiếu” giữ màu chữ phụ nhưng tương phản ≥ 4.5:1.
- [ ] Hàng tổng cộng dính ở đáy bảng (sticky footer) cho SL bán.

### Giai đoạn 5 – Trợ năng & cài đặt hiển thị (0,5 ngày)
- [ ] `@media (prefers-reduced-transparency: reduce)` → `.glass` dùng nền đặc 100%, bỏ blur (P13).
- [ ] `@media (prefers-reduced-motion: reduce)` → tắt thumb trượt, morph, animation mở rộng.
- [ ] `@media (prefers-contrast: more)` → viền 1px đặc, chữ phụ đậm hơn, màu nhấn tối hơn một bậc (P5).
- [ ] `@media (forced-colors: active)` → bỏ nền kính, dùng `Canvas`/`CanvasText`; thanh BB/PMD thêm hoạ tiết sọc để không phụ thuộc màu.
- [ ] Mọi nút icon có `aria-label`; segmented dùng `role="radiogroup"`; popover dùng `aria-expanded` + `aria-controls` (P12).
- [ ] Điều hướng bàn phím trong biểu đồ body bằng ↑/↓.

### Giai đoạn 6 – Icon, toolbar & hành động (0,5 ngày)
- [ ] Gom các hành động trang (Sáng/Tối, Xuất CSV, Xoá lọc, Chia sẻ link) thành **một nhóm toolbar kính** góc phải, cùng kiểu (chỉ icon, có tooltip + aria-label), không trộn chữ với icon trong một nhóm (P12, mục “Menus and toolbars”).
- [ ] Thêm “Xuất CSV” theo bộ lọc hiện tại.
- [ ] Favicon/app icon: thiết kế lớp đơn giản (nền + biểu tượng ống kính), có biến thể sáng/tối qua `<link rel="icon" media="(prefers-color-scheme: dark)">`.

### Giai đoạn 7 – Kiểm thử & hiệu năng (0,5 ngày)
- [ ] Ma trận test: Safari/Chrome/Edge × sáng/tối × reduced transparency × reduced motion × tương phản cao × 390 / 768 / 1280 / 1920px.
- [ ] Safari cần tiền tố `-webkit-backdrop-filter`; fallback khi không hỗ trợ: `@supports not (backdrop-filter: blur(1px))` → nền đặc 92%.
- [ ] Lighthouse: Accessibility ≥ 95, Performance ≥ 90; không có layout shift khi mở inspector.
- [ ] Đo FPS khi cuộn bảng 49 dòng + mở hết cấu phần: ≥ 55fps trên laptop phổ thông (P15).

---

## 4. Ước lượng & thứ tự ưu tiên

| Ưu tiên | Giai đoạn | Công | Giá trị |
|---|---|---|---|
| P0 | 0 · 1 · 5 | 2 ngày | Nền móng + phân lớp + trợ năng – rủi ro thấp, thấy khác biệt ngay |
| P1 | 2 · 4 | 1,5 ngày | Control phản hồi, bảng thoáng |
| P2 | 3 · 6 | 2 ngày | Sidebar/inspector, toolbar – thay đổi bố cục lớn |
| P3 | 7 | 0,5 ngày | Kiểm thử chéo |
| **Tổng** | | **~6 ngày công** | |

## 5. Những điều **không** làm
- Không phủ kính lên thẻ KPI, biểu đồ hay từng hàng bảng (trái P1/P2/P15).
- Không dùng màu series (xanh BB, cam PMD) làm màu chữ hoặc màu nền control.
- Không dùng hiệu ứng khúc xạ/biến dạng SVG nặng chỉ để “giống Apple” – chi phí hiệu năng cao, lợi ích đọc số liệu thấp.

## 6. Định nghĩa hoàn thành
1. Mọi bề mặt kính dùng chung `.glass` và tối đa 3 cùng lúc.
2. Bật Reduce Transparency/Motion trên macOS/iOS → giao diện vẫn đọc tốt, không còn blur/animation.
3. Lọc Mã Body + Khách hàng vẫn hoạt động y như bản hiện tại (không hồi quy chức năng), link chia sẻ giữ đúng bộ lọc.
4. Đạt các ngưỡng Lighthouse ở Giai đoạn 7.
