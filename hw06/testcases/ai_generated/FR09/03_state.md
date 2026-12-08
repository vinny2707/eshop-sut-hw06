# FR09 — POST /api/apply-coupon — Giai đoạn 3: State / nghiệp vụ

| Mục | Giá trị |
| --- | --- |
| Endpoint | `POST /api/apply-coupon` (dựng dữ liệu bằng `POST /api/register` — spec 1.1, `POST /api/login` — spec 1.2, `POST /api/admin/coupons`, `DELETE /api/admin/coupons/:id` — spec 6.4, `GET /api/coupons` — spec 5.2) |
| FR | FR-09 |
| Nguồn đọc | `api_specification.md` mục 1.1, 1.2, 5.1, 5.2, 6.4; `README.md` FR-09, FR-17 |
| Cơ sở | `01_analysis.md` (đã duyệt 2026-12-08 12:58) — DG-04, DG-05, DG-06, OPEN-05, OPEN-07, GAP-10, GAP-11; `02_domain.md` (đã duyệt 2026-12-08 13:05) — body cơ sở, quy ước user mới, T6 / T7 chuyển sang đây |
| Trạng thái | Đã duyệt (2026-12-08 13:13) |

Quy ước chung (giữ như giai đoạn 2):
- **Body cơ sở:** `{"code": <mã>, "total_amount": <số>, "user_id": <id của user trong token>}`; header `Content-Type: application/json`, `Authorization: Bearer <token>`.
- **Giá trị duy nhất sinh một lần:** email user mới và `code` coupon tự tạo được sinh **một lần** ở bước đầu (pre-request), lưu vào biến (`{{stNNEmail}}`, `{{stNNCode}}`); mọi bước sau dùng biến, **không** viết lại `{{$timestamp}}` (giá trị này tính lại ở mỗi request).
- **User mới** (khi cần): `POST /api/register` với email `{{stNNEmail}}`, mật khẩu hợp lệ theo FR-01 → 200, lưu `id` vào `{{stNNUserId}}`; `POST /api/login` → 200, lưu `token` vào `{{stNNToken}}`.
- **Coupon tự tạo** (FR-17, cũng đang được test): `POST /api/admin/coupons` với `Authorization: Bearer {{adminToken}}`, body theo spec 6.4, `expired_at` mặc định `2099-12-31`. Spec 6.4 không nêu response → bước tạo coi là đạt khi status 200 hoặc 201. Coupon tự tạo là mới nên chưa ai dùng → test dùng user mẫu `test@eshop.com` (`{{userToken}}`, `{{userId}}` từ `00 Setup`).
- **Ngày động (DG-05):** tính theo **UTC** trong pre-request, dạng `YYYY-MM-DD`, lệch ± 2 ngày so với hôm nay; lưu vào `{{stNNExpiredAt}}`.
- **Chuỗi bước** nằm trong cột Tiền điều kiện; cột Request là request được đánh giá chính.
- **Tiền điều kiện không đạt:** bước chuẩn bị không trả đúng status ghi trong Tiền điều kiện → "tiền điều kiện không đạt — không kết luận", không phải Pass/Fail của FR-09.
- **Phụ thuộc DG-04:** test C5 (ST-01, ST-02, ST-03, ST-11) chỉ có nghĩa nếu mỗi lần apply thành công được ghi là một lượt dùng. Spec 5.1 gọi endpoint là "Tính toán tổng tiền sau khi giảm" (bằng chứng ngược). Test C5 fail → phân loại **"không kết luận"** (chưa xác định được apply-coupon có ghi lượt hay không), **không** kết luận bug.
- **Kỳ vọng lỗi:** 400 (quy ước HTTP, tài liệu không nêu), riêng C1 thuộc `[400, 404]`; response JSON; spec không quy định body lỗi (GAP-10). **Kỳ vọng thành công:** 200 (GAP-11), `discount_amount`, `final_amount` theo công thức README FR-09.

## 1. Bảng test case

| ID | Nhóm kỹ thuật | Tiêu đề | Tiền điều kiện | Request (method, endpoint, header, body) | Kết quả mong đợi (status, body/schema) | Nguồn yêu cầu | Nguồn gốc | Nhãn audit | Lý do audit | Kết quả chạy | Bug ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ST-01 | State | `VIP100` (`max_uses_per_user` = 2): lần áp thứ 3 bị từ chối | 1. Tạo user mới `st01` (lưu `{{st01Token}}`, `{{st01UserId}}`)<br>2. `POST /api/apply-coupon` `{"code": "VIP100", "total_amount": 300000, "user_id": {{st01UserId}}}` với `{{st01Token}}` → 200<br>3. Lặp lại bước 2 → 200<br>Bước 1–3 không đúng status → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{st01Token}}`<br>Body: `{"code": "VIP100", "total_amount": 300000, "user_id": {{st01UserId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON. Fail → "không kết luận" (DG-04) | FR-09 C5 (diễn giải DG-04); bảng mã mẫu (`VIP100`: 2 lần/người); GAP-10 | AI | | | | |
| ST-02 | State | `SAVE10` (`max_uses_per_user` = 1): lần áp thứ 2 bị từ chối | 1. Tạo user mới `st02`<br>2. `POST /api/apply-coupon` `{"code": "SAVE10", "total_amount": 500000, "user_id": {{st02UserId}}}` với `{{st02Token}}` → 200<br>Bước 1–2 không đúng status → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{st02Token}}`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{st02UserId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON. Fail → "không kết luận" (DG-04) | FR-09 C5 (diễn giải DG-04); bảng mã mẫu (`SAVE10`: 1 lần/người); GAP-10 | AI | | | | |
| ST-03 | State | Lượt dùng tính riêng theo user: user B vẫn áp được mã user A đã dùng hết | 1. Tạo user mới `st03a`, áp `SAVE10` (500 000) bằng token `st03a` → 200<br>2. Áp lại `SAVE10` bằng token `st03a` → 400 (xác nhận lượt đã được ghi). Nếu bước 2 không trả 400 → **tiền điều kiện không đạt** (lượt không được ghi, test không có nghĩa)<br>3. Tạo user mới `st03b` | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{st03bToken}}`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{st03bUserId}}}` | 200; `discount_amount` = 50000, `final_amount` = 450000 | FR-09 C5 ("số lần đã dùng mã này **của user**"), diễn giải DG-04; GAP-11 | AI | | | | |
| ST-04 | State | Lần áp bị từ chối không tiêu lượt | 1. Tạo user mới `st04`<br>2. Áp `SAVE10` với `total_amount` = 299 999 (dưới ngưỡng C3) bằng token `st04` → 400. Nếu không trả 400 → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{st04Token}}`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{st04UserId}}}` | 200; `discount_amount` = 50000, `final_amount` = 450000 | FR-09 C3, C5 (chỉ lần áp thành công là "đã dùng" — DG-04); GAP-11 | AI | | | | |
| ST-05 | State | Coupon hết hạn 2 ngày trước bị từ chối (biên C2) | 1. Tính `{{st05ExpiredAt}}` = hôm nay (UTC) − 2 ngày; sinh `{{st05Code}}`<br>2. `POST /api/admin/coupons` (token admin) `{"code": "{{st05Code}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 0, "expired_at": "{{st05ExpiredAt}}", "max_uses_per_user": 1}` → 200 hoặc 201; khác → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": "{{st05Code}}", "total_amount": 100000, "user_id": {{userId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON | FR-09 C2 (diễn giải DG-05); FR-17; GAP-10 | AI | | | | |
| ST-06 | State | Coupon còn hạn 2 ngày áp được (biên C2) | 1. Tính `{{st06ExpiredAt}}` = hôm nay (UTC) + 2 ngày; sinh `{{st06Code}}`<br>2. Tạo coupon như ST-05 với `expired_at` = `{{st06ExpiredAt}}` → 200 hoặc 201; khác → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": "{{st06Code}}", "total_amount": 100000, "user_id": {{userId}}}` | 200; `discount_amount` = 10000, `final_amount` = 90000 | FR-09 C2 (diễn giải DG-05), công thức fixed; FR-17; GAP-11 | AI | | | | |
| ST-07 | State | `total_amount` = 0 với coupon ngưỡng 0 (DG-06 tách khỏi C3) | 1. Sinh `{{st07Code}}`; tạo coupon `{"code": "{{st07Code}}", "type": "percent", "discount_value": 10, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}` → 200 hoặc 201; khác → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": "{{st07Code}}", "total_amount": 0, "user_id": {{userId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON | spec 5.1; diễn giải DG-06 (chuyển từ giai đoạn 2, T7); GAP-10 | AI | | | | |
| ST-08 | State | `total_amount` âm với coupon ngưỡng 0 (DG-06 tách khỏi C3) | 1. Sinh `{{st08Code}}`; tạo coupon như ST-07 (`percent`, 10, ngưỡng 0) với `code` = `{{st08Code}}` → 200 hoặc 201; khác → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": "{{st08Code}}", "total_amount": -100000, "user_id": {{userId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON | spec 5.1; diễn giải DG-06 (chuyển từ giai đoạn 2, T6); GAP-10 | AI | | | | |
| ST-09 | State | Coupon đã xóa không áp được (C1, OPEN-07) | 1. Sinh `{{st09Code}}`; tạo coupon `{"code": "{{st09Code}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}` → 200 hoặc 201<br>2. Lấy `id`: từ response bước 1 nếu có, nếu không thì `GET /api/coupons` (token admin) → 200 và tìm theo `{{st09Code}}`; lưu `{{st09CouponId}}`<br>3. `DELETE /api/admin/coupons/{{st09CouponId}}` (token admin) → 200 hoặc 204<br>Bước 1–3 không đúng → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": "{{st09Code}}", "total_amount": 100000, "user_id": {{userId}}}` | Status thuộc `[400, 404]` (quy ước HTTP, tài liệu không nêu); response JSON. Đúng cho cả xóa mềm (`is_active = 0`) và xóa hẳn | FR-09 C1 (OPEN-07); FR-17 (Xóa); GAP-10 | AI | | | | |
| ST-10 | State | Mã fixed lớn hơn tổng tiền (quan sát OPEN-05) | 1. Sinh `{{st10Code}}`; tạo coupon `{"code": "{{st10Code}}", "type": "fixed", "discount_value": 50000, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}` → 200 hoặc 201; khác → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": "{{st10Code}}", "total_amount": 10000, "user_id": {{userId}}}` | Không có kỳ vọng cứng: không 5xx; ghi nhận status, `discount_amount`, `final_amount` (công thức README cho −40 000; bị chặn ở 0 hay từ chối đều không kết luận bug) | FR-09 công thức fixed — README không chặn giá trị âm (OPEN-05) | AI | | | | |
| ST-11 | State | Lượt dùng đếm riêng theo từng mã: dùng hết `SAVE10` không ảnh hưởng `VIP100` | 1. Tạo user mới `st11` (lưu `{{st11Token}}`, `{{st11UserId}}`)<br>2. Áp `SAVE10` (500 000) bằng token `st11` → 200<br>3. Áp lại `SAVE10` (500 000) → 400 (xác nhận lượt đã được ghi). Nếu bước 2 không trả 200 hoặc bước 3 không trả 400 → **tiền điều kiện không đạt** | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{st11Token}}`<br>Body: `{"code": "VIP100", "total_amount": 300000, "user_id": {{st11UserId}}}` | 200; `discount_amount` = 100000, `final_amount` = 200000 | FR-09 C5 ("số lần đã dùng **mã này** của user"), diễn giải DG-04; công thức fixed; GAP-11 | AI | | | | |

## 2. Kiểm quota nhóm State / nghiệp vụ

| Quota | Thực tế | Ghi chú |
| --- | --- | --- |
| 6 | 11 | C5 (ST-01 → ST-04, ST-11), biên C2 (ST-05, ST-06), DG-06 tách khỏi C3 (ST-07, ST-08 — chuyển từ giai đoạn 2), mã đã xóa (ST-09), quan sát OPEN-05 (ST-10). Không viết test cho OPEN-02 (hạn đúng hôm nay) vì không có kỳ vọng và dễ lệch múi giờ |

Ghi chú:
- ST-05 → ST-10 phụ thuộc `POST /api/admin/coupons` (và ST-09 thêm `DELETE`, có thể `GET /api/coupons`) của FR-17. Nếu FR-17 có bug khiến tạo / xóa coupon không đúng, các test này báo "tiền điều kiện không đạt" chứ không fail FR-09.
- ST-07, ST-08 dùng coupon `percent` (10 %, ngưỡng 0): giảm theo phần trăm không thể vượt tổng, nên kết quả chỉ phụ thuộc DG-06, không bị OPEN-05 (giảm vượt tổng) che.
- ST-03, ST-11 có bước kiểm "lượt đã được ghi" trước khi đánh giá; ST-04 có kỳ vọng 200 đúng dù DG-04 đúng hay sai, nhưng chỉ phát hiện lỗi "đếm cả lần bị từ chối" khi server có ghi lượt.

## Ghi chú cho giai đoạn trước

(Không có.)

## Phản hồi người duyệt

### Lượt 1 — 2026-12-08 13:10

> Sửa:
> 1. ST-07, ST-08: coupon tự tạo đổi sang type "percent" (discount_value 10, min_order_amount 0). Với fixed 10000, total 0 / âm cho final_amount âm, server có thể từ chối vì giảm giá vượt tổng (OPEN-05) và test pass mà không chứng minh được kiểm DG-06. Percent không có tình huống giảm vượt tổng nên kết quả chỉ phụ thuộc DG-06.
> 2. Thêm test C5 đếm theo từng mã (README: "số lần đã dùng mã này của user"): user mới áp SAVE10 → 200, áp lại SAVE10 → 400 (xác nhận lượt được ghi; không trả 400 → tiền điều kiện không đạt), rồi áp VIP100 (300000) → kỳ vọng 200, discount_amount = 100000, final_amount = 200000. Phụ thuộc DG-04 như ST-03.

Thay đổi đã áp dụng:
- ST-07, ST-08: coupon tự tạo `type` = `percent`, `discount_value` = 10, `min_order_amount` = 0; thêm ghi chú lý do (percent không giảm vượt tổng, không bị OPEN-05 che).
- ST-09: ghi rõ body coupon `fixed` riêng (trước đây "như ST-07") để không đổi theo ST-07.
- Thêm ST-11: dùng hết `SAVE10` (có bước xác nhận lượt đã ghi) rồi áp `VIP100` 300 000 → 200, giảm 100 000, còn 200 000; phụ thuộc DG-04.
- Kiểm quota: 11 test (quota 6).

### Lượt 2 — 2026-12-08 13:13

> Duyệt

Thay đổi đã áp dụng: không có. Giai đoạn 3 đã duyệt; file không sửa thêm.
