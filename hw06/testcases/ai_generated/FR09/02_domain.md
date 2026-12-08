# FR09 — POST /api/apply-coupon — Giai đoạn 2: Domain

| Mục | Giá trị |
| --- | --- |
| Endpoint | `POST /api/apply-coupon` |
| FR | FR-09 |
| Nguồn đọc | `api_specification.md` mục 5.1 (và 1.1, 1.2 cho user mới); `README.md` FR-09 |
| Cơ sở | `01_analysis.md` (đã duyệt 2026-12-08 12:58) — tham số, GAP-04, GAP-09 → GAP-11, DG-04 → DG-06, OPEN-03, OPEN-04 |
| Trạng thái | Đã duyệt (2026-12-08 13:05) |

Quy ước chung cho bảng test:
- **Body cơ sở hợp lệ:** `{"code": "SAVE10", "total_amount": 500000, "user_id": <id của user trong token>}` (theo ví dụ spec 5.1). Mỗi test chỉ thay **một** yếu tố so với body cơ sở (mã, tổng tiền, hoặc một field).
- **User mới cho mọi test dùng mã có thật:** lượt dùng (C5) đếm theo user và không reset nếu không khởi động lại backend. Nếu dùng chung `test@eshop.com`, một lần áp mã thành công (ở test trước, lần chạy trước, hoặc do server có bug) sẽ làm các test sau bị từ chối vì C5 chứ không vì điều kiện đang kiểm → pass giả. Vì vậy mọi test có mã tồn tại (`SAVE10`, `VIP100`, `BIGBUY`, `EXPIRED`, `save10`) dùng user mới tạo trong PRE, `user_id` trong body là `id` của chính user đó (không phụ thuộc GAP-04). Test có mã không tồn tại / không hợp lệ dùng `test@eshop.com` (không thể tiêu lượt).
- **Tiền điều kiện không đạt:** nếu PRE đăng ký hoặc đăng nhập user mới thất bại thì test là "tiền điều kiện không đạt — không kết luận", không phải fail của FR-09.
- **Header:** `Content-Type: application/json`, `Authorization: Bearer <token>` (C4, GAP-09). Các lớp của `Authorization` thuộc giai đoạn 4.
- **Kỳ vọng lỗi:** 400 (quy ước HTTP, tài liệu không nêu), riêng C1 thuộc `[400, 404]`; response là JSON; không 2xx, không 5xx; spec không quy định body lỗi (GAP-10).
- **Kỳ vọng thành công:** 200 (quy ước HTTP, GAP-11); `discount_amount`, `final_amount` theo công thức README FR-09. Các giá trị tổng tiền được chọn để kết quả là số nguyên (OPEN-04): ngưỡng + 1 chỉ dùng với mã `fixed` (`VIP100`).
- **Không phụ thuộc DG-04:** mỗi test áp mã tối đa một lần trên user mới, nên kết quả không phụ thuộc việc apply-coupon có ghi lượt dùng hay không.

## 1. Bảng phân vùng

| Tham số | Lớp | Loại (hợp lệ / không hợp lệ / biên) | Giá trị đại diện | Test ID |
| --- | --- | --- | --- | --- |
| `code` | K1 — mã mẫu percent còn hạn | Hợp lệ | `SAVE10` | D-01, D-05, D-06 |
| `code` | K2 — mã mẫu fixed còn hạn | Hợp lệ | `VIP100`, `BIGBUY` | D-02 → D-04, D-07, D-08 |
| `code` | K3 — mã không tồn tại (C1) | Không hợp lệ | `NOTEXIST999` | D-09 |
| `code` | K4 — chuỗi rỗng (C1) | Không hợp lệ | `""` | D-10 |
| `code` | K5 — thiếu field | Không hợp lệ | (không gửi `code`) | D-11 |
| `code` | K6 — sai kiểu (số) | Không hợp lệ | `12345` | D-12 |
| `code` | K7 — mã hết hạn (C2) | Không hợp lệ | `EXPIRED` | D-13 |
| `code` | K8 — khác hoa thường (OPEN-03) | Chưa xác định | `save10` | D-14 |
| `total_amount` | T1 — `< min_order_amount` (C3) | Biên min − 1 | 299 999 (`VIP100`, `SAVE10`), 499 999 (`BIGBUY`) | D-02, D-05, D-07 |
| `total_amount` | T2 — `= min_order_amount` (C3, ">=") | Biên min | 300 000 (`VIP100`, `SAVE10`), 500 000 (`BIGBUY`) | D-03, D-06, D-08 |
| `total_amount` | T3 — `> min_order_amount` (C3) | Biên min + 1 / hợp lệ | 300 001 (`VIP100`); 500 000 (`SAVE10`) | D-04, D-01 |
| `total_amount` | T4 — thiếu field (DG-06) | Không hợp lệ | (không gửi `total_amount`) | D-15 |
| `total_amount` | T5 — sai kiểu chuỗi (DG-06) | Không hợp lệ | `"500000"` | D-16 |
| `total_amount` | T6 — âm (DG-06) | Không hợp lệ | `-500000` | Chuyển sang giai đoạn 3 (coupon tự tạo `min_order_amount = 0`) |
| `total_amount` | T7 — bằng 0 (DG-06) | Không hợp lệ | `0` | Chuyển sang giai đoạn 3 (coupon tự tạo `min_order_amount = 0`) |
| `user_id` | U1 — trùng user của token | Hợp lệ | `{{dNNUserId}}` | D-01 → D-08, D-13 → D-16 |
| `user_id` | U2 — thiếu field (GAP-04: user lấy từ token) | Hợp lệ theo README | (không gửi `user_id`) | D-18 |
| `Content-Type` / body | B1 — JSON hợp lệ | Hợp lệ | body cơ sở | D-01 |
| `Content-Type` / body | B2 — JSON sai cú pháp | Không hợp lệ | `{"code": "SAVE10", "total_amount": 500000,` | D-19 |
| `Authorization` | — | — | Thiếu / sai / hết hạn token và `user_id` của người khác thuộc giai đoạn 4 (SEC-02, GAP-04) | — |

Ghi chú:
- `total_amount` âm (T6) và bằng 0 (T7): với mã mẫu (ngưỡng > 0) C3 từ chối trước, oracle không phân biệt được server có kiểm DG-06 hay không. Hai ca này chuyển sang giai đoạn 3, dùng coupon tự tạo `min_order_amount = 0` bằng `POST /api/admin/coupons` (FR-17), có cờ tiền điều kiện. ID D-17 bỏ trống (không đánh lại số để khớp phản hồi người duyệt).
- `user_id` sai kiểu / không tồn tại: theo GAP-04 server không được dùng `user_id` trong body, nên kỳ vọng phụ thuộc cách hiểu GAP-04; để sang giai đoạn 4 cùng ca `user_id` của người khác.
- Biên hạn dùng (C2, hôm nay ± 2 ngày, DG-05) và `max_uses_per_user` (C5) thuộc giai đoạn 3 vì cần tạo coupon / chuỗi thao tác.

## 2. Bảng test case

| ID | Nhóm kỹ thuật | Tiêu đề | Tiền điều kiện | Request (method, endpoint, header, body) | Kết quả mong đợi (status, body/schema) | Nguồn yêu cầu | Nguồn gốc | Nhãn audit | Lý do audit | Kết quả chạy | Bug ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D-01 | Domain | Mã `SAVE10` (percent 10 %) hợp lệ, công thức percent | User mới `d01` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d01Token}}`, `{{d01UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d01Token}}`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{d01UserId}}}` | 200 (quy ước HTTP, tài liệu không nêu — GAP-11); JSON có `discount_amount` = 50000, `final_amount` = 450000 | FR-09 C1–C5, công thức percent; spec 5.1; GAP-11 | AI | | | | |
| D-02 | Domain | `VIP100` với tổng = ngưỡng − 1 (299 999) | User mới `d02` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d02Token}}`, `{{d02UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d02Token}}`<br>Body: `{"code": "VIP100", "total_amount": 299999, "user_id": {{d02UserId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-09 C3; GAP-10 | AI | | | | |
| D-03 | Domain | `VIP100` với tổng = ngưỡng (300 000), công thức fixed | User mới `d03` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d03Token}}`, `{{d03UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d03Token}}`<br>Body: `{"code": "VIP100", "total_amount": 300000, "user_id": {{d03UserId}}}` | 200 (quy ước HTTP, tài liệu không nêu — GAP-11); JSON có `discount_amount` = 100000, `final_amount` = 200000 | FR-09 C3 (">="), công thức fixed; GAP-11 | AI | | | | |
| D-04 | Domain | `VIP100` với tổng = ngưỡng + 1 (300 001) | User mới `d04` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d04Token}}`, `{{d04UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d04Token}}`<br>Body: `{"code": "VIP100", "total_amount": 300001, "user_id": {{d04UserId}}}` | 200 (quy ước HTTP, tài liệu không nêu — GAP-11); JSON có `discount_amount` = 100000, `final_amount` = 200001 | FR-09 C3, công thức fixed; GAP-11 | AI | | | | |
| D-05 | Domain | `SAVE10` với tổng = ngưỡng − 1 (299 999) | User mới `d05` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d05Token}}`, `{{d05UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d05Token}}`<br>Body: `{"code": "SAVE10", "total_amount": 299999, "user_id": {{d05UserId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-09 C3; GAP-10 | AI | | | | |
| D-06 | Domain | `SAVE10` với tổng = ngưỡng (300 000) | User mới `d06` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d06Token}}`, `{{d06UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d06Token}}`<br>Body: `{"code": "SAVE10", "total_amount": 300000, "user_id": {{d06UserId}}}` | 200 (quy ước HTTP, tài liệu không nêu — GAP-11); JSON có `discount_amount` = 30000, `final_amount` = 270000 | FR-09 C3 (">="), công thức percent; GAP-11 | AI | | | | |
| D-07 | Domain | `BIGBUY` với tổng = ngưỡng − 1 (499 999) | User mới `d07` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d07Token}}`, `{{d07UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d07Token}}`<br>Body: `{"code": "BIGBUY", "total_amount": 499999, "user_id": {{d07UserId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-09 C3; GAP-10 | AI | | | | |
| D-08 | Domain | `BIGBUY` với tổng = ngưỡng (500 000) | User mới `d08` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d08Token}}`, `{{d08UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d08Token}}`<br>Body: `{"code": "BIGBUY", "total_amount": 500000, "user_id": {{d08UserId}}}` | 200 (quy ước HTTP, tài liệu không nêu — GAP-11); JSON có `discount_amount` = 50000, `final_amount` = 450000 | FR-09 C3 (">="), công thức fixed; GAP-11 | AI | | | | |
| D-09 | Domain | Mã không tồn tại | User mẫu `test@eshop.com` (vai trò user), token `{{userToken}}`, id `{{userId}}` từ `00 Setup` | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": "NOTEXIST999", "total_amount": 500000, "user_id": {{userId}}}` | Status thuộc `[400, 404]` (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-09 C1; GAP-10 | AI | | | | |
| D-10 | Domain | `code` rỗng | User mẫu `test@eshop.com` (vai trò user), token `{{userToken}}`, id `{{userId}}` từ `00 Setup` | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": "", "total_amount": 500000, "user_id": {{userId}}}` | Status thuộc `[400, 404]` (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-09 C1; GAP-10 | AI | | | | |
| D-11 | Domain | Thiếu field `code` | User mẫu `test@eshop.com` (vai trò user), token `{{userToken}}`, id `{{userId}}` từ `00 Setup` | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"total_amount": 500000, "user_id": {{userId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | spec 5.1 (Body); GAP-10 | AI | | | | |
| D-12 | Domain | `code` sai kiểu (số) | User mẫu `test@eshop.com` (vai trò user), token `{{userToken}}`, id `{{userId}}` từ `00 Setup` | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": 12345, "total_amount": 500000, "user_id": {{userId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | spec 5.1 (Body); GAP-10 | AI | | | | |
| D-13 | Domain | Mã mẫu hết hạn `EXPIRED` (hạn 2020-01-01), các điều kiện khác thỏa | User mới `d13` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d13Token}}`, `{{d13UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d13Token}}`<br>Body: `{"code": "EXPIRED", "total_amount": 200000, "user_id": {{d13UserId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-09 C2 (bảng mã mẫu: `EXPIRED`, ngưỡng 100 000); GAP-10 | AI | | | | |
| D-14 | Domain | Mã viết thường `save10` (quan sát OPEN-03) | User mới `d14` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d14Token}}`, `{{d14UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d14Token}}`<br>Body: `{"code": "save10", "total_amount": 500000, "user_id": {{d14UserId}}}` | Không có kỳ vọng cứng: không 5xx; ghi nhận status. Nếu 200 thì `discount_amount` = 50000, `final_amount` = 450000 | FR-09 C1 — README không quy định hoa thường (OPEN-03) | AI | | | | |
| D-15 | Domain | Thiếu field `total_amount` | User mới `d15` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d15Token}}`, `{{d15UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d15Token}}`<br>Body: `{"code": "SAVE10", "user_id": {{d15UserId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | spec 5.1 (Body); FR-09 C3 (diễn giải DG-06); GAP-10 | AI | | | | |
| D-16 | Domain | `total_amount` sai kiểu (chuỗi số) | User mới `d16` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d16Token}}`, `{{d16UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d16Token}}`<br>Body: `{"code": "SAVE10", "total_amount": "500000", "user_id": {{d16UserId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | spec 5.1 (Body, `total_amount` là số); diễn giải DG-06; GAP-10 | AI | | | | |
| D-18 | Domain | Thiếu field `user_id`, token hợp lệ | User mới `d18` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d18Token}}`, `{{d18UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d18Token}}`<br>Body: `{"code": "SAVE10", "total_amount": 500000}` | 200 (quy ước HTTP, tài liệu không nêu — GAP-11); JSON có `discount_amount` = 50000, `final_amount` = 450000 | FR-09 C4, C5 (user xác định từ token); GAP-04 | AI | | | | |
| D-19 | Domain | Body JSON sai cú pháp | User mẫu `test@eshop.com` (vai trò user), token `{{userToken}}`, id `{{userId}}` từ `00 Setup` | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body (thô): `{"code": "SAVE10", "total_amount": 500000,` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi. Ghi chú: liên quan BUG-FR01-08 — ở FR-01, JSON sai cú pháp nhận 400 kèm trang HTML lộ stack trace; assertion "response JSON" dự kiến fail cùng nguyên nhân, khi báo bug gộp vào BUG-FR01-08, không tạo bug mới | spec 5.1 (Body JSON); GAP-10 | AI | | | | |

## 3. Kiểm quota nhóm Domain

| Quota | Thực tế | Ghi chú |
| --- | --- | --- |
| 14 | 18 (D-01 → D-19, bỏ D-17) | C3 có 3 mã mẫu với ngưỡng khác nhau (biên min − 1 / min cho cả 3, thêm min + 1 cho `VIP100`); mỗi lớp không hợp lệ một test riêng |

## Ghi chú cho giai đoạn trước

(Không có.)

## Phản hồi người duyệt

### Lượt 1 — 2026-12-08 13:03

> Sửa:
> 1. D-17 (total_amount âm): -500000 < ngưỡng SAVE10 nên C3 từ chối trước, test pass dù server có kiểm DG-06 hay không (oracle không phân biệt được). Chuyển ca âm và ca total_amount = 0 sang giai đoạn 3, dùng coupon tự tạo min_order_amount = 0 (POST /api/admin/coupons, có cờ tiền điều kiện). Nếu giữ D-17 ở đây thì kỳ vọng chỉ là "không 5xx" và ghi rõ không tách được C3 / DG-06.
> 2. D-19: ghi chú test liên quan BUG-FR01-08 — ở FR-01, JSON sai cú pháp nhận 400 kèm trang HTML lộ stack trace (body-parser toàn cục); assertion "response JSON" dự kiến fail cùng nguyên nhân, khi báo bug gộp vào BUG-FR01-08, không tạo bug mới.

Thay đổi đã áp dụng:
- Bỏ D-17 khỏi giai đoạn 2 (không đánh lại số); bảng phân vùng: T6 (âm) và thêm T7 (bằng 0) ghi "chuyển sang giai đoạn 3 (coupon tự tạo `min_order_amount = 0`)"; ghi chú cuối mục 1 nêu lý do (C3 che DG-06) và yêu cầu cờ tiền điều kiện.
- D-19: thêm ghi chú liên quan BUG-FR01-08 vào cột Kết quả mong đợi (assertion JSON dự kiến fail cùng nguyên nhân; gộp vào BUG-FR01-08, không tạo bug mới).
- Kiểm quota: 18 test (quota 14).

### Lượt 2 — 2026-12-08 13:05

> Duyệt

Thay đổi đã áp dụng: không có. Giai đoạn 2 đã duyệt; file không sửa thêm.
