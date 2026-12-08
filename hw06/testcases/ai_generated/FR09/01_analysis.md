# FR09 — POST /api/apply-coupon — Giai đoạn 1: Phân tích

| Mục | Giá trị |
| --- | --- |
| Endpoint | `POST /api/apply-coupon` |
| FR | FR-09 |
| Nguồn đọc | `api_specification.md` mục 5.1 (endpoint chính); mục 1.1, 1.2 (tạo user mới, lấy token và `id`); mục 6.4 (tạo / xóa coupon riêng cho test); `README.md` mục 1 (tài khoản mặc định), FR-08, FR-09, FR-12, FR-17, mục 9 SEC-01→07; báo cáo chính mục 2.3 (GAP-04 đã có) |
| Cơ sở | — (giai đoạn đầu) |
| Trạng thái | Đã duyệt (2026-12-08 12:58) |

## 1. Tham số

| Tham số | Vị trí | Kiểu | Bắt buộc | Ràng buộc | Nguồn |
| --- | --- | --- | --- | --- | --- |
| `Authorization` | header | string `Bearer <JWT>` | Có (theo README) | JWT hợp lệ của người dùng đã đăng nhập (C4) | README FR-09 C4, FR-02, SEC-02; **spec 5.1 không ghi header** → GAP-09 |
| `Content-Type` | header | string | Có (body JSON) | `application/json` | spec 5.1 (Body JSON) |
| `code` | body | string | Có | C1: mã tồn tại trong CSDL và `is_active = 1`; C2: ngày hiện tại trước `expired_at`; C5: số lần user đã dùng mã < `max_uses_per_user`. README không quy định độ dài, ký tự, phân biệt hoa thường (OPEN-03) | README FR-09 C1, C2, C5; spec 5.1 |
| `total_amount` | body | number | Có | C3: `total_amount >= min_order_amount` của mã. README không quy định kiểu, giá trị âm / 0, phần thập phân (DG-06) | README FR-09 C3; spec 5.1 |
| `user_id` | body | integer | Có trong ví dụ spec | Theo README, user phải xác định từ JWT (C4, C5 đếm lượt theo user), không phải từ body | spec 5.1; README FR-09 C4, C5 → GAP-04 (báo cáo chính mục 2.3) |

Ghi chú về miền giá trị (dùng cho giai đoạn 2):
- `total_amount` (C3) có biên theo `min_order_amount` của từng mã: min − 1 / min / min + 1. Với mã mẫu: `SAVE10` 300 000 (299 999 / 300 000 / 300 001), `BIGBUY` 500 000, `VIP100` 300 000. Biên `>=` là điểm README nhấn mạnh ("lớn hơn **hoặc bằng**").
- `code` (C1): lớp hợp lệ là 3 mã mẫu còn hạn; lớp không hợp lệ là mã không tồn tại, chuỗi rỗng, thiếu field, sai kiểu. Vế "không hoạt động" (`is_active = 0`) chỉ kiểm được gián tiếp qua mã đã xóa (OPEN-07).
- `code` (C2): test chính dùng mã mẫu `EXPIRED` (README FR-09, hạn 2020-01-01); coupon tự tạo chỉ dùng cho test biên bổ sung (DG-05).
- Công thức (README FR-09): `percent` → `discount_amount = total × discount_value / 100`; `fixed` → `discount_amount = discount_value`; `final_amount = total − discount_amount`. Kỳ vọng số chọn giá trị cho kết quả nguyên (ví dụ `SAVE10` với 500 000 → 50 000 / 450 000) để tránh vấn đề làm tròn (OPEN-04).
- Kiểu sai (chuỗi thay số, `null`, mảng), thiếu field, `total_amount` âm hoặc 0: README không nêu riêng → DG-06.

## 2. Mã phản hồi

| Tình huống | Status | Body | Nguồn |
| --- | --- | --- | --- |
| Áp dụng thành công (C1–C5 đều thỏa) | 200 (quy ước HTTP, tài liệu không nêu mã) | JSON có `discount_amount`, `final_amount` đúng công thức | spec 5.1 (cấu trúc), README FR-09 (công thức); GAP-11 |
| Không có token / token sai, hết hạn (C4) | 401 (quy ước HTTP, tài liệu không nêu) | spec không quy định body lỗi | README FR-09 C4, SEC-02; GAP-09, GAP-10 |
| Mã không tồn tại hoặc không hoạt động (C1) | 400 hoặc 404 (quy ước HTTP, tài liệu không nêu) — tập chấp nhận đúng `[400, 404]`; mã khác (kể cả 401, 2xx, 5xx) là không đạt | spec không quy định body lỗi | README FR-09 C1; GAP-10 |
| Mã hết hạn (C2) | 400 (quy ước HTTP, tài liệu không nêu) | spec không quy định body lỗi | README FR-09 C2; GAP-10 |
| Tổng đơn dưới ngưỡng (C3) | 400 (quy ước HTTP, tài liệu không nêu) | spec không quy định body lỗi | README FR-09 C3; GAP-10 |
| Đã dùng hết lượt (C5) | 400 (quy ước HTTP, tài liệu không nêu) | spec không quy định body lỗi | README FR-09 C5; GAP-10 |
| Thiếu field / sai kiểu / `total_amount` không hợp lệ | 400 (quy ước HTTP, tài liệu không nêu) | spec không quy định body lỗi | spec 5.1; DG-06; GAP-10 |
| Body không phải JSON hợp lệ | 400 (quy ước HTTP, tài liệu không nêu) | spec không quy định body lỗi | spec 5.1 (Body JSON) |
| Mọi lỗi đầu vào | Không được là 5xx | — | quy ước HTTP, tài liệu không nêu |

## 3. FR / SEC liên quan

| Mã | Nội dung tóm tắt | Áp dụng cho endpoint |
| --- | --- | --- |
| FR-09 | Áp mã giảm giá khi thỏa đủ 5 điều kiện C1–C5; công thức `percent` / `fixed`; bảng 4 mã mẫu | **Có** — yêu cầu chính |
| FR-08 | Chỉ người đã đăng nhập mới thanh toán; backend tự tính lại tổng tiền, không chấp nhận `total_amount` client gửi | **Gián tiếp** — câu "không chấp nhận `total_amount` client gửi" viết cho checkout; apply-coupon theo spec 5.1 nhận `total_amount` từ body → OPEN-06 |
| FR-17 | Admin thêm / xem / xóa coupon; trường `code` (duy nhất), `type`, `discount_value` (dương), `expired_at`, `min_order_amount` (>= 0), `max_uses_per_user` (>= 1) | **Gián tiếp** — `POST /api/admin/coupons`, `DELETE /api/admin/coupons/:id` (spec 6.4) là API của FR-17, cũng đang được test; chỉ dùng để dựng dữ liệu cho test **bổ sung** (biên hạn dùng, mã đã xóa), có cờ tiền điều kiện: nếu tạo / xóa coupon thất bại thì test FR-09 là "tiền điều kiện không đạt", không kết luận. Test chính của C1, C2, C3, C5 dùng mã mẫu |
| FR-01, FR-02 | Đăng ký; đăng nhập trả JWT | **Gián tiếp** — tạo user mới cho mỗi test C5 (lượt dùng đếm theo user, dữ liệu seed không reset giữa các lần chạy nếu không khởi động lại backend) |
| FR-12 | API admin và API ảnh hưởng dữ liệu `/api/coupons` cần token admin | **Không** trực tiếp — apply-coupon không phải API admin; liên quan ở chỗ token user thường phải dùng được endpoint này |
| SEC-01 | Mật khẩu không lưu plaintext | **Không** — endpoint không xử lý mật khẩu |
| SEC-02 | API có tính bảo mật phải yêu cầu JWT hợp lệ | **Có** — trùng C4 |
| SEC-03 | API Admin kiểm tra `role = 'admin'` | **Không** — không phải API admin |
| SEC-04 | Escape dữ liệu người dùng khi hiển thị trên UI | **Không** — `code` không được lưu hay hiển thị lại cho người khác |
| SEC-05 | Parameterized query, không nối chuỗi | **Có** — `code` (và `user_id`) dùng để truy vấn CSDL |
| SEC-06 | API cập nhật hồ sơ không cho đổi `role` | **Không** |
| SEC-07 | OTP đặt lại mật khẩu | **Không** |

## 4. GAP spec ↔ README

| ID | Spec nói | README nói | Kỳ vọng chọn theo | Ghi chú |
| --- | --- | --- | --- | --- |
| GAP-04 | Body có `user_id` (spec 5.1) | C4 yêu cầu JWT hợp lệ, C5 đếm lượt dùng theo user (FR-09) | **README**: user xác định từ token; `user_id` trong body không được dùng để vượt C4 / C5 | Đã có trong báo cáo chính mục 2.3. Token user A + `user_id` của B → server phải tính lượt cho A (hoặc từ chối); không token mà có `user_id` → 401 |
| GAP-09 | Mục 5.1 không ghi header `Authorization` (mục 4 có dòng "Yêu cầu Header", mục 5 thì không) | C4 "Người dùng phải có JWT Token hợp lệ" (FR-09); SEC-02 | **README**: thiếu / sai token → từ chối (401) | |
| GAP-10 | Mục 5.1 không mô tả mã lỗi hay body lỗi | Yêu cầu từ chối khi vi phạm C1–C5 nhưng không nêu mã HTTP | **README** cho việc *phải từ chối*; mã theo quy ước HTTP (401 cho C4; 400 cho C2, C3, C5, dữ liệu sai; C1 thuộc tập `[400, 404]`) | Test lỗi chỉ kiểm status và response là JSON; "spec không quy định body lỗi". Không chấp nhận 2xx hay 5xx; với C1 không dùng "mọi 4xx" để tránh 401 (lỗi token) lọt qua |
| GAP-11 | Mục 5.1 chỉ nói "trả về JSON chứa `discount_amount` và `final_amount`", không nêu status, không nêu 5 điều kiện, không nêu công thức | Định nghĩa C1–C5, công thức `percent` / `fixed` và bảng mã mẫu (FR-09) | **README** cho điều kiện và giá trị số; status thành công 200 (quy ước HTTP, tài liệu không nêu) | Không tự đặt field khác ngoài `discount_amount`, `final_amount` vào schema bắt buộc |

## 5. Diễn giải và điểm mở

| ID | Loại | Nội dung | Cách xử lý trong test |
| --- | --- | --- | --- |
| DG-04 | Diễn giải | "Đã dùng" ở C5 được hiểu là **mỗi lần `POST /api/apply-coupon` thành công** tính một lượt: spec 4.3 (checkout) không có field mã giảm giá, nên apply-coupon là API duy nhất nhận mã | Bằng chứng ngược: spec 5.1 mô tả endpoint là "Tính toán tổng tiền sau khi giảm", đọc như API xem trước, không tiêu lượt. Test C5: user mới áp mã `n` lần liên tiếp; lần thứ `max_uses_per_user + 1` kỳ vọng bị từ chối. Nguồn yêu cầu ghi "README FR-09 C5 (diễn giải DG-04)". Nếu test C5 fail thì phân loại **"không kết luận"** (chưa xác định được apply-coupon có ghi lượt dùng hay không), **không** kết luận bug |
| DG-05 | Diễn giải | C2 "ngày hiện tại phải trước `expired_at`": mã có `expired_at` trước hôm nay → hết hạn; sau hôm nay → còn hạn | Test chính dùng mã mẫu `EXPIRED`. Test biên bổ sung tạo coupon bằng `POST /api/admin/coupons` với `expired_at` = hôm nay **− 2 ngày** / **+ 2 ngày**, tính theo UTC, để máy local (UTC+7) và CI (UTC) không lệch ngày; có cờ tiền điều kiện. Ngày hôm nay → OPEN-02 |
| DG-06 | Diễn giải | `total_amount` thiếu, sai kiểu (chuỗi, `null`), âm hoặc bằng 0 là đầu vào không hợp lệ | Kỳ vọng 400 (quy ước HTTP, tài liệu không nêu); Nguồn yêu cầu "spec 5.1 (diễn giải DG-06)" |
| OPEN-02 | Điểm mở | `expired_at` bằng đúng ngày hôm nay: `expired_at` là ngày (không có giờ), README không nói so sánh theo ngày hay theo thời điểm | Không đặt kỳ vọng cứng; nếu có test thì ghi là test quan sát |
| OPEN-03 | Điểm mở | Mã khác hoa thường (`save10` so với `SAVE10`) có hợp lệ không: README không quy định | Test quan sát, không kỳ vọng pass/fail cứng |
| OPEN-04 | Điểm mở | Kết quả `percent` không nguyên (ví dụ 300 001 × 10 % = 30 000,1): README không quy định làm tròn | Chọn `total_amount` cho kết quả nguyên trong test có kỳ vọng số; ca không nguyên chỉ ghi nhận |
| OPEN-05 | Điểm mở | Mã `fixed` có `discount_value` lớn hơn `total_amount` (chỉ xảy ra với coupon tự tạo có ngưỡng thấp): công thức cho `final_amount` âm, README không chặn | Test quan sát (`final_amount` âm hay bị chặn ở 0); không kết luận bug |
| OPEN-06 | Điểm mở | C3 so ngưỡng với `total_amount` do client gửi; FR-08 cấm tin `total_amount` của client nhưng chỉ viết cho checkout | Theo spec 5.1: server dùng `total_amount` trong body. Không viết test kỳ vọng server tự tính lại tổng; nếu cần, ghi là rủi ro trong báo cáo |
| OPEN-07 | Điểm mở | Vế "đang hoạt động (`is_active = 1`)" của C1: dữ liệu mẫu không có mã `is_active = 0` và spec không có API vô hiệu hóa mã | Chỉ kiểm được qua mã đã xóa bằng `DELETE /api/admin/coupons/:id`, và chỉ có nghĩa nếu DELETE là xóa mềm (đặt `is_active = 0`); spec 6.4 không nói xóa mềm hay xóa hẳn. Test này là test bổ sung có cờ tiền điều kiện; kỳ vọng `[400, 404]` đúng cho cả hai cách xóa |

Chiến lược dữ liệu (ghi lại cho giai đoạn 3, 7):
- Lượt dùng (C5) đếm theo user và không reset nếu không khởi động lại backend → test C5 và mọi test thành công có thể làm tăng lượt dùng nên dùng **user mới** (đăng ký + đăng nhập trong request PRE), lấy `id` từ response đăng ký (spec 1.1).
- Test chính của C1, C2 (`EXPIRED`), C3, C5 và công thức dùng **mã mẫu** README. Coupon tạo bằng `POST /api/admin/coupons` (FR-17, cũng đang được test) chỉ dùng cho test biên bổ sung (hạn ± 2 ngày, mã đã xóa), `code` sinh động, có cờ tiền điều kiện.

## Ghi chú cho giai đoạn trước

(Không có — giai đoạn đầu.)

## Phản hồi người duyệt

### Lượt 1 — 2026-12-08 12:55

> Sửa:
> 1. DG-04: ghi thêm bằng chứng ngược — spec 5.1 mô tả endpoint là "Tính toán tổng tiền sau khi giảm" (đọc như API xem trước, không tiêu lượt). Test C5 phụ thuộc DG-04; nếu fail thì phân loại "không kết luận" (chưa xác định được apply-coupon có ghi lượt dùng hay không), không kết luận bug.
> 2. C2: test chính dùng mã seed EXPIRED (README FR-09, hạn 2020-01-01). Coupon tạo bằng POST /api/admin/coupons (API của FR-17, cũng đang được test) chỉ dùng cho test biên bổ sung, có cờ tiền điều kiện. Thêm điểm mở: seed không có mã is_active = 0 và spec không có API vô hiệu hóa mã, nên vế "không hoạt động" của C1 chỉ kiểm được qua mã đã xóa (nếu DELETE là xóa mềm).
> 3. DG-05: ngày động dùng ±2 ngày (hoặc tính theo UTC) để tránh lệch múi giờ giữa máy local (UTC+7) và CI (UTC).
> 4. C1: tập mã chấp nhận là [400, 404], không phải mọi 4xx (tránh 401 lọt qua).
> 5. Đánh số lại OPEN-03 → 07 thành OPEN-02 → 06 (FR-01 chỉ dùng tới OPEN-01).

Thay đổi đã áp dụng:
- DG-04: thêm bằng chứng ngược (spec 5.1 "Tính toán tổng tiền sau khi giảm" — API xem trước); test C5 fail → "không kết luận", không kết luận bug.
- C2: test chính dùng mã mẫu `EXPIRED`; coupon tự tạo (FR-17) chỉ cho test biên bổ sung, có cờ tiền điều kiện (ghi chú miền giá trị, dòng FR-17 mục 3, chiến lược dữ liệu). Thêm OPEN-07: vế `is_active = 0` của C1 chỉ kiểm được qua mã đã xóa, có nghĩa khi DELETE là xóa mềm.
- DG-05: ngày động = hôm nay ± 2 ngày, tính theo UTC.
- C1: tập status chấp nhận đúng `[400, 404]` (bảng mã phản hồi, GAP-10).
- Đánh số lại OPEN-03 → OPEN-07 thành OPEN-02 → OPEN-06; OPEN mới về `is_active` là OPEN-07.

### Lượt 2 — 2026-12-08 12:58

> Duyệt

Thay đổi đã áp dụng: không có. Giai đoạn 1 đã duyệt; file không sửa thêm.
