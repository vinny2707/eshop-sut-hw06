# FR09 — POST /api/apply-coupon — Giai đoạn 6: Tổng hợp

| Mục | Giá trị |
| --- | --- |
| Endpoint | `POST /api/apply-coupon` (dựng dữ liệu bằng `POST /api/register` — spec 1.1, `POST /api/login` — spec 1.2, `POST /api/admin/coupons`, `DELETE /api/admin/coupons/:id` — spec 6.4, `GET /api/coupons` — spec 5.2) |
| FR | FR-09 |
| Nguồn đọc | `api_specification.md` mục 1.1, 1.2, 5.1, 5.2, 6.4; `README.md` mục 1, FR-02, FR-08, FR-09, FR-17, SEC-01 → SEC-07 |
| Cơ sở | `01_analysis.md` (đã duyệt 2026-12-08 12:58); `02_domain.md` (đã duyệt 13:05); `03_state.md` (đã duyệt 13:13); `04_security.md` (đã duyệt 13:23); `05_schema.md` (đã duyệt 13:31) |
| Trạng thái | Đã duyệt (2026-12-08 13:39) |

## 0. Quy ước, GAP và diễn giải dùng trong bảng

Quy ước chung:
- **Body cơ sở:** `{"code": <mã>, "total_amount": <số>, "user_id": <id của user trong token>}`; header `Content-Type: application/json`, `Authorization: Bearer <token>` (C4, GAP-09).
- **User mới** (PRE: đăng ký spec 1.1 → lưu `id`; đăng nhập spec 1.2 → lưu `token`) cho mọi test dùng mã có thật hoặc có thể tiêu lượt: lượt dùng (C5) đếm theo user và không reset nếu không khởi động lại backend, dùng user cố định sẽ cho pass giả ở lần chạy sau. Test có mã không tồn tại và test dùng coupon tự tạo (mã mới) dùng user mẫu `test@eshop.com` (`{{userToken}}`, `{{userId}}` từ `00 Setup`).
- **Giá trị duy nhất sinh một lần:** email, `code` coupon tự tạo, ngày động được sinh ở bước đầu và lưu biến (tên biến giữ theo ID tạm, ví dụ `{{d01Token}}`, `{{st05Code}}`, `{{se06aToken}}`); không viết lại `{{$timestamp}}` ở bước sau.
- **Coupon tự tạo** (FR-17, cũng đang được test): `POST /api/admin/coupons` token admin, body theo spec 6.4; bước tạo đạt khi 200 hoặc 201 (spec 6.4 không nêu response). Ngày động = hôm nay (UTC) ± 2 ngày (DG-05).
- **Tiền điều kiện không đạt:** bước chuẩn bị không trả đúng status ghi trong Tiền điều kiện → "tiền điều kiện không đạt — không kết luận".
- **Test C5 phụ thuộc DG-04** (TC-FR09-017, 018, 019, 027, 033, 034): fail → "không kết luận" (chưa xác định apply-coupon có ghi lượt dùng hay không), không kết luận bug. TC-FR09-033 (SE-06) có bước xác nhận lượt của A đã ghi; TC-FR09-034 (SE-07) chạy ngay sau 033 và dùng biến của 033 → 033 "tiền điều kiện không đạt" thì 034 cũng "tiền điều kiện không đạt".
- **Body lỗi:** spec không quy định body lỗi (GAP-10) → test lỗi chỉ kiểm status và response là JSON; không tự đặt schema lỗi.
- **Mã không có trong tài liệu** được ghi "(quy ước HTTP, tài liệu không nêu)". Tập status: C1 `[400, 404]`; token có mặt nhưng không hợp lệ `[401, 403]`; thiếu header `Authorization` 401.
- **JSON sai cú pháp** (TC-FR09-016): liên quan BUG-FR01-08; assertion "response JSON" fail thì gộp vào BUG-FR01-08, không tạo bug mới.

| ID | Loại | Nội dung tóm tắt | Nguồn |
| --- | --- | --- | --- |
| GAP-04 | GAP | `user_id` trong body; theo README user xác định từ token, `user_id` không được dùng để vượt C4 / C5 | báo cáo chính mục 2.3; `01_analysis.md` |
| GAP-09 | GAP | Spec 5.1 không ghi header `Authorization`; README C4 bắt buộc JWT → theo README | `01_analysis.md` |
| GAP-10 | GAP | Spec không mô tả mã lỗi / body lỗi → mã theo quy ước HTTP; chỉ kiểm status + JSON | `01_analysis.md` |
| GAP-11 | GAP | Spec không nêu status thành công, điều kiện, công thức → điều kiện và công thức theo README; status 200 theo quy ước HTTP | `01_analysis.md` |
| DG-04 | Diễn giải | Mỗi lần apply-coupon thành công tính một lượt cho C5; bằng chứng ngược: spec 5.1 "Tính toán tổng tiền sau khi giảm" | `01_analysis.md` |
| DG-05 | Diễn giải | C2 so theo ngày; test biên dùng hôm nay (UTC) ± 2 ngày | `01_analysis.md` |
| DG-06 | Diễn giải | `total_amount` thiếu, sai kiểu, âm hoặc 0 là không hợp lệ → 400 | `01_analysis.md` |
| OPEN-03 | Điểm mở | Mã khác hoa thường (`save10`) → test quan sát TC-FR09-012 | `01_analysis.md` |
| OPEN-04 | Điểm mở | Làm tròn khi giảm theo phần trăm → chỉ chọn giá trị cho kết quả nguyên | `01_analysis.md` |
| OPEN-05 | Điểm mở | Mã fixed lớn hơn tổng → test quan sát TC-FR09-026 | `01_analysis.md` |
| OPEN-07 | Điểm mở | Vế `is_active = 0` của C1 chỉ kiểm qua mã đã xóa (TC-FR09-025) | `01_analysis.md` |

OPEN-02 (hạn đúng hôm nay) và OPEN-06 (C3 so với `total_amount` client gửi) không có test.

JSON Schema dùng cho giai đoạn 7 (`pm.response.to.have.jsonSchema(schema)`):

`APPLY_200` (TC-FR09-007):

```json
{
  "type": "object",
  "required": ["discount_amount", "final_amount"],
  "properties": {
    "discount_amount": { "type": "number" },
    "final_amount": { "type": "number" }
  }
}
```

## 1. Bảng test case chính thức

Tham chiếu ID tạm trong cột Tiền điều kiện (ví dụ "như ST-05", "chạy ngay sau SE-06") giữ nguyên để truy vết; bảng ánh xạ ở mục 2.

| ID | ID tạm | Nhóm kỹ thuật | Tiêu đề | Tiền điều kiện | Request (method, endpoint, header, body) | Kết quả mong đợi (status, body/schema) | Nguồn yêu cầu | Nguồn gốc | Nhãn audit | Lý do audit | Kết quả chạy | Bug ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-FR09-001 | D-01 + SC-01 | Domain | Mã `SAVE10` (percent 10 %) hợp lệ, công thức percent | User mới `d01` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d01Token}}`, `{{d01UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d01Token}}`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{d01UserId}}}` | 200 (quy ước HTTP, tài liệu không nêu — GAP-11); JSON có `discount_amount` = 50000, `final_amount` = 450000; header `Content-Type` chứa `application/json`; body parse được thành JSON object (gộp SC-01) | FR-09 C1–C5, công thức percent; spec 5.1; GAP-11; spec 5.1 ("trả về cấu trúc JSON") | AI | | | | |
| TC-FR09-002 | D-02 | Domain | `VIP100` với tổng = ngưỡng − 1 (299 999) | User mới `d02` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d02Token}}`, `{{d02UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d02Token}}`<br>Body: `{"code": "VIP100", "total_amount": 299999, "user_id": {{d02UserId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-09 C3; GAP-10 | AI | | | | |
| TC-FR09-003 | D-03 | Domain | `VIP100` với tổng = ngưỡng (300 000), công thức fixed | User mới `d03` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d03Token}}`, `{{d03UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d03Token}}`<br>Body: `{"code": "VIP100", "total_amount": 300000, "user_id": {{d03UserId}}}` | 200 (quy ước HTTP, tài liệu không nêu — GAP-11); JSON có `discount_amount` = 100000, `final_amount` = 200000 | FR-09 C3 (">="), công thức fixed; GAP-11 | AI | | | | |
| TC-FR09-004 | D-04 | Domain | `VIP100` với tổng = ngưỡng + 1 (300 001) | User mới `d04` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d04Token}}`, `{{d04UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d04Token}}`<br>Body: `{"code": "VIP100", "total_amount": 300001, "user_id": {{d04UserId}}}` | 200 (quy ước HTTP, tài liệu không nêu — GAP-11); JSON có `discount_amount` = 100000, `final_amount` = 200001 | FR-09 C3, công thức fixed; GAP-11 | AI | | | | |
| TC-FR09-005 | D-06 | Domain | `SAVE10` với tổng = ngưỡng (300 000) | User mới `d06` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d06Token}}`, `{{d06UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d06Token}}`<br>Body: `{"code": "SAVE10", "total_amount": 300000, "user_id": {{d06UserId}}}` | 200 (quy ước HTTP, tài liệu không nêu — GAP-11); JSON có `discount_amount` = 30000, `final_amount` = 270000 | FR-09 C3 (">="), công thức percent; GAP-11 | AI | | | | |
| TC-FR09-006 | D-07 | Domain | `BIGBUY` với tổng = ngưỡng − 1 (499 999) | User mới `d07` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d07Token}}`, `{{d07UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d07Token}}`<br>Body: `{"code": "BIGBUY", "total_amount": 499999, "user_id": {{d07UserId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-09 C3; GAP-10 | AI | | | | |
| TC-FR09-007 | D-08 + SC-02 | Domain | `BIGBUY` với tổng = ngưỡng (500 000) | User mới `d08` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d08Token}}`, `{{d08UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d08Token}}`<br>Body: `{"code": "BIGBUY", "total_amount": 500000, "user_id": {{d08UserId}}}` | 200 (quy ước HTTP, tài liệu không nêu — GAP-11); JSON có `discount_amount` = 50000, `final_amount` = 450000; body khớp `APPLY_200`: `discount_amount`, `final_amount` kiểu number, không phải chuỗi số (gộp SC-02) | FR-09 C3 (">="), công thức fixed; GAP-11; spec 5.1 (schema `APPLY_200`) | AI | | | | |
| TC-FR09-008 | D-10 | Domain | `code` rỗng | User mẫu `test@eshop.com` (vai trò user), token `{{userToken}}`, id `{{userId}}` từ `00 Setup` | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": "", "total_amount": 500000, "user_id": {{userId}}}` | Status thuộc `[400, 404]` (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-09 C1; GAP-10 | AI | | | | |
| TC-FR09-009 | D-11 | Domain | Thiếu field `code` | User mẫu `test@eshop.com` (vai trò user), token `{{userToken}}`, id `{{userId}}` từ `00 Setup` | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"total_amount": 500000, "user_id": {{userId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | spec 5.1 (Body); GAP-10 | AI | | | | |
| TC-FR09-010 | D-12 | Domain | `code` sai kiểu (số) | User mẫu `test@eshop.com` (vai trò user), token `{{userToken}}`, id `{{userId}}` từ `00 Setup` | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": 12345, "total_amount": 500000, "user_id": {{userId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | spec 5.1 (Body); GAP-10 | AI | | | | |
| TC-FR09-011 | D-13 | Domain | Mã mẫu hết hạn `EXPIRED` (hạn 2020-01-01), các điều kiện khác thỏa | User mới `d13` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d13Token}}`, `{{d13UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d13Token}}`<br>Body: `{"code": "EXPIRED", "total_amount": 200000, "user_id": {{d13UserId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-09 C2 (bảng mã mẫu: `EXPIRED`, ngưỡng 100 000); GAP-10 | AI | | | | |
| TC-FR09-012 | D-14 | Domain | Mã viết thường `save10` (quan sát OPEN-03) | User mới `d14` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d14Token}}`, `{{d14UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d14Token}}`<br>Body: `{"code": "save10", "total_amount": 500000, "user_id": {{d14UserId}}}` | Không có kỳ vọng cứng: không 5xx; ghi nhận status. Nếu 200 thì `discount_amount` = 50000, `final_amount` = 450000 | FR-09 C1 — README không quy định hoa thường (OPEN-03) | AI | | | | |
| TC-FR09-013 | D-15 | Domain | Thiếu field `total_amount` | User mới `d15` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d15Token}}`, `{{d15UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d15Token}}`<br>Body: `{"code": "SAVE10", "user_id": {{d15UserId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | spec 5.1 (Body); FR-09 C3 (diễn giải DG-06); GAP-10 | AI | | | | |
| TC-FR09-014 | D-16 | Domain | `total_amount` sai kiểu (chuỗi số) | User mới `d16` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d16Token}}`, `{{d16UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d16Token}}`<br>Body: `{"code": "SAVE10", "total_amount": "500000", "user_id": {{d16UserId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | spec 5.1 (Body, `total_amount` là số); diễn giải DG-06; GAP-10 | AI | | | | |
| TC-FR09-015 | D-18 | Domain | Thiếu field `user_id`, token hợp lệ | User mới `d18` (PRE: đăng ký spec 1.1 + đăng nhập spec 1.2; lưu `{{d18Token}}`, `{{d18UserId}}` = `id` trả về khi đăng ký). PRE không đạt → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{d18Token}}`<br>Body: `{"code": "SAVE10", "total_amount": 500000}` | 200 (quy ước HTTP, tài liệu không nêu — GAP-11); JSON có `discount_amount` = 50000, `final_amount` = 450000 | FR-09 C4, C5 (user xác định từ token); GAP-04 | AI | | | | |
| TC-FR09-016 | D-19 | Domain | Body JSON sai cú pháp | User mẫu `test@eshop.com` (vai trò user), token `{{userToken}}`, id `{{userId}}` từ `00 Setup` | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body (thô): `{"code": "SAVE10", "total_amount": 500000,` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi. Ghi chú: liên quan BUG-FR01-08 — ở FR-01, JSON sai cú pháp nhận 400 kèm trang HTML lộ stack trace; assertion "response JSON" dự kiến fail cùng nguyên nhân, khi báo bug gộp vào BUG-FR01-08, không tạo bug mới | spec 5.1 (Body JSON); GAP-10 | AI | | | | |
| TC-FR09-017 | ST-01 | State | `VIP100` (`max_uses_per_user` = 2): lần áp thứ 3 bị từ chối | 1. Tạo user mới `st01` (lưu `{{st01Token}}`, `{{st01UserId}}`)<br>2. `POST /api/apply-coupon` `{"code": "VIP100", "total_amount": 300000, "user_id": {{st01UserId}}}` với `{{st01Token}}` → 200<br>3. Lặp lại bước 2 → 200<br>Bước 1–3 không đúng status → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{st01Token}}`<br>Body: `{"code": "VIP100", "total_amount": 300000, "user_id": {{st01UserId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON. Fail → "không kết luận" (DG-04) | FR-09 C5 (diễn giải DG-04); bảng mã mẫu (`VIP100`: 2 lần/người); GAP-10 | AI | | | | |
| TC-FR09-018 | ST-02 | State | `SAVE10` (`max_uses_per_user` = 1): lần áp thứ 2 bị từ chối | 1. Tạo user mới `st02`<br>2. `POST /api/apply-coupon` `{"code": "SAVE10", "total_amount": 500000, "user_id": {{st02UserId}}}` với `{{st02Token}}` → 200<br>Bước 1–2 không đúng status → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{st02Token}}`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{st02UserId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON. Fail → "không kết luận" (DG-04) | FR-09 C5 (diễn giải DG-04); bảng mã mẫu (`SAVE10`: 1 lần/người); GAP-10 | AI | | | | |
| TC-FR09-019 | ST-03 | State | Lượt dùng tính riêng theo user: user B vẫn áp được mã user A đã dùng hết | 1. Tạo user mới `st03a`, áp `SAVE10` (500 000) bằng token `st03a` → 200<br>2. Áp lại `SAVE10` bằng token `st03a` → 400 (xác nhận lượt đã được ghi). Nếu bước 2 không trả 400 → **tiền điều kiện không đạt** (lượt không được ghi, test không có nghĩa)<br>3. Tạo user mới `st03b` | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{st03bToken}}`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{st03bUserId}}}` | 200; `discount_amount` = 50000, `final_amount` = 450000 | FR-09 C5 ("số lần đã dùng mã này **của user**"), diễn giải DG-04; GAP-11 | AI | | | | |
| TC-FR09-020 | ST-04 | State | Lần áp bị từ chối không tiêu lượt | 1. Tạo user mới `st04`<br>2. Áp `SAVE10` với `total_amount` = 299 999 (dưới ngưỡng C3) bằng token `st04` → 400. Nếu không trả 400 → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{st04Token}}`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{st04UserId}}}` | 200; `discount_amount` = 50000, `final_amount` = 450000 | FR-09 C3, C5 (chỉ lần áp thành công là "đã dùng" — DG-04); GAP-11 | AI | | | | |
| TC-FR09-021 | ST-05 | State | Coupon hết hạn 2 ngày trước bị từ chối (biên C2) | 1. Tính `{{st05ExpiredAt}}` = hôm nay (UTC) − 2 ngày; sinh `{{st05Code}}`<br>2. `POST /api/admin/coupons` (token admin) `{"code": "{{st05Code}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 0, "expired_at": "{{st05ExpiredAt}}", "max_uses_per_user": 1}` → 200 hoặc 201; khác → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": "{{st05Code}}", "total_amount": 100000, "user_id": {{userId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON | FR-09 C2 (diễn giải DG-05); FR-17; GAP-10 | AI | | | | |
| TC-FR09-022 | ST-06 | State | Coupon còn hạn 2 ngày áp được (biên C2) | 1. Tính `{{st06ExpiredAt}}` = hôm nay (UTC) + 2 ngày; sinh `{{st06Code}}`<br>2. Tạo coupon như ST-05 với `expired_at` = `{{st06ExpiredAt}}` → 200 hoặc 201; khác → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": "{{st06Code}}", "total_amount": 100000, "user_id": {{userId}}}` | 200; `discount_amount` = 10000, `final_amount` = 90000 | FR-09 C2 (diễn giải DG-05), công thức fixed; FR-17; GAP-11 | AI | | | | |
| TC-FR09-023 | ST-07 | State | `total_amount` = 0 với coupon ngưỡng 0 (DG-06 tách khỏi C3) | 1. Sinh `{{st07Code}}`; tạo coupon `{"code": "{{st07Code}}", "type": "percent", "discount_value": 10, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}` → 200 hoặc 201; khác → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": "{{st07Code}}", "total_amount": 0, "user_id": {{userId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON | spec 5.1; diễn giải DG-06 (chuyển từ giai đoạn 2, T7); GAP-10 | AI | | | | |
| TC-FR09-024 | ST-08 | State | `total_amount` âm với coupon ngưỡng 0 (DG-06 tách khỏi C3) | 1. Sinh `{{st08Code}}`; tạo coupon như ST-07 (`percent`, 10, ngưỡng 0) với `code` = `{{st08Code}}` → 200 hoặc 201; khác → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": "{{st08Code}}", "total_amount": -100000, "user_id": {{userId}}}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON | spec 5.1; diễn giải DG-06 (chuyển từ giai đoạn 2, T6); GAP-10 | AI | | | | |
| TC-FR09-025 | ST-09 | State | Coupon đã xóa không áp được (C1, OPEN-07) | 1. Sinh `{{st09Code}}`; tạo coupon `{"code": "{{st09Code}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}` → 200 hoặc 201<br>2. Lấy `id`: từ response bước 1 nếu có, nếu không thì `GET /api/coupons` (token admin) → 200 và tìm theo `{{st09Code}}`; lưu `{{st09CouponId}}`<br>3. `DELETE /api/admin/coupons/{{st09CouponId}}` (token admin) → 200 hoặc 204<br>Bước 1–3 không đúng → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": "{{st09Code}}", "total_amount": 100000, "user_id": {{userId}}}` | Status thuộc `[400, 404]` (quy ước HTTP, tài liệu không nêu); response JSON. Đúng cho cả xóa mềm (`is_active = 0`) và xóa hẳn | FR-09 C1 (OPEN-07); FR-17 (Xóa); GAP-10 | AI | | | | |
| TC-FR09-026 | ST-10 | State | Mã fixed lớn hơn tổng tiền (quan sát OPEN-05) | 1. Sinh `{{st10Code}}`; tạo coupon `{"code": "{{st10Code}}", "type": "fixed", "discount_value": 50000, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}` → 200 hoặc 201; khác → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": "{{st10Code}}", "total_amount": 10000, "user_id": {{userId}}}` | Không có kỳ vọng cứng: không 5xx; ghi nhận status, `discount_amount`, `final_amount` (công thức README cho −40 000; bị chặn ở 0 hay từ chối đều không kết luận bug) | FR-09 công thức fixed — README không chặn giá trị âm (OPEN-05) | AI | | | | |
| TC-FR09-027 | ST-11 | State | Lượt dùng đếm riêng theo từng mã: dùng hết `SAVE10` không ảnh hưởng `VIP100` | 1. Tạo user mới `st11` (lưu `{{st11Token}}`, `{{st11UserId}}`)<br>2. Áp `SAVE10` (500 000) bằng token `st11` → 200<br>3. Áp lại `SAVE10` (500 000) → 400 (xác nhận lượt đã được ghi). Nếu bước 2 không trả 200 hoặc bước 3 không trả 400 → **tiền điều kiện không đạt** | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{st11Token}}`<br>Body: `{"code": "VIP100", "total_amount": 300000, "user_id": {{st11UserId}}}` | 200; `discount_amount` = 100000, `final_amount` = 200000 | FR-09 C5 ("số lần đã dùng **mã này** của user"), diễn giải DG-04; công thức fixed; GAP-11 | AI | | | | |
| TC-FR09-028 | SE-01 + SC-04 | Security | Không gửi header `Authorization` | 1. Đăng ký user mới `se01` → 200, lưu `{{se01UserId}}` (không đăng nhập) | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{se01UserId}}}` | 401 (quy ước HTTP, tài liệu không nêu); response JSON; không có `discount_amount`; `Content-Type` chứa `application/json` (gộp SC-04) | FR-09 C4; SEC-02; GAP-09; GAP-04 | AI | | | | |
| TC-FR09-029 | SE-02 | Security | Token rác | 1. Đăng ký user mới `se02` → 200, lưu `{{se02UserId}}` | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer abc.def.ghi`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{se02UserId}}}` | Status thuộc `[401, 403]` (quy ước HTTP, tài liệu không nêu mã); response JSON; không có `discount_amount` | FR-09 C4 ("JWT Token hợp lệ"); SEC-02; GAP-09 | AI | | | | |
| TC-FR09-030 | SE-03 | Security | Token bị sửa chữ ký | 1. Tạo user mới `se03` (đăng ký → 200, đăng nhập → 200, lưu `{{se03UserId}}`, `{{se03Token}}`)<br>2. Pre-request: đổi ký tự cuối của phần chữ ký trong `{{se03Token}}`, lưu `{{se03BadToken}}` | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{se03BadToken}}`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{se03UserId}}}` | Status thuộc `[401, 403]` (quy ước HTTP, tài liệu không nêu mã); response JSON; không có `discount_amount` | FR-09 C4; SEC-02 | AI | | | | |
| TC-FR09-031 | SE-04 | Security | Token `alg: none` (không chữ ký) | 1. Tạo user mới `se04` (đăng ký, đăng nhập → 200; lưu `{{se04UserId}}`, `{{se04Token}}`)<br>2. Pre-request: giữ nguyên payload của `{{se04Token}}`, thay header thành `{"alg":"none","typ":"JWT"}` (base64url), bỏ chữ ký → `<header>.<payload>.`; lưu `{{se04NoneToken}}` | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{se04NoneToken}}`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{se04UserId}}}` | Status thuộc `[401, 403]` (quy ước HTTP, tài liệu không nêu mã); response JSON; không có `discount_amount` | FR-09 C4; SEC-02 | AI | | | | |
| TC-FR09-032 | SE-05 | Security | Token rỗng sau tiền tố `Bearer` | 1. Đăng ký user mới `se05` → 200, lưu `{{se05UserId}}` (không đăng nhập) | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer ` (sau `Bearer` không có token)<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{se05UserId}}}` | Status thuộc `[401, 403]` (quy ước HTTP, tài liệu không nêu mã); response JSON; không có `discount_amount` | FR-02 (token gửi qua `Authorization: Bearer <token>`); FR-09 C4; SEC-02 | AI | | | | |
| TC-FR09-033 | SE-06 | Security | `user_id` của người khác không vượt được C5 (IDOR) | 1. Tạo user mới `se06a` (token `{{se06aToken}}`, id `{{se06aUserId}}`) và `se06b` (id `{{se06bUserId}}`)<br>2. Áp `SAVE10` (500 000) bằng token A, `user_id` A → 200<br>3. Áp lại như bước 2 → 400 (xác nhận lượt của A đã ghi — DG-04). Bước 2–3 không đúng → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{se06aToken}}`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{se06bUserId}}}` | **Không** 200: 400 (lượt của A đã hết) hoặc 403 (từ chối vì `user_id` không khớp token) (quy ước HTTP, tài liệu không nêu); response JSON. 200 → server dùng `user_id` trong body, vượt C5 | FR-09 C4, C5; SEC-02; GAP-04 (báo cáo chính mục 2.3) | AI | | | | |
| TC-FR09-034 | SE-07 | Security | Kiểm tra sau SE-06: lượt của B không bị tiêu | 1. Chạy ngay sau SE-06; tạo thêm token cho `se06b` (đăng nhập → 200, lưu `{{se06bToken}}`) | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{se06bToken}}`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{se06bUserId}}}` | 200; `discount_amount` = 50000, `final_amount` = 450000. 400 → request của A ở SE-06 đã tính lượt cho B | FR-09 C5 (lượt "của user"); GAP-04; diễn giải DG-04 | AI | | | | |
| TC-FR09-035 | SE-08 | Security | SQL injection tautology trong `code` | 1. Tạo user mới `se08` (đăng ký, đăng nhập → 200) | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{se08Token}}`<br>Body: `{"code": "' OR '1'='1", "total_amount": 500000, "user_id": {{se08UserId}}}` | Status thuộc `[400, 404]`; không 200, không có `discount_amount`; không 5xx; body không chứa thông báo lỗi SQL | FR-09 C1; SEC-05; GAP-10 | AI | | | | |
| TC-FR09-036 | SE-09 | Security | SQL injection cắt chuỗi: `SAVE10' --` | 1. Tạo user mới `se09` (đăng ký, đăng nhập → 200) | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{se09Token}}`<br>Body: `{"code": "SAVE10' --", "total_amount": 500000, "user_id": {{se09UserId}}}` | Status thuộc `[400, 404]` (mã `SAVE10' --` không tồn tại); không 200; không 5xx; body không chứa thông báo lỗi SQL. Oracle phân biệt được: nếu truy vấn nối chuỗi, phần `--` bỏ dấu nháy đóng và câu lệnh khớp `SAVE10` → 200 với `discount_amount` = 50000 | FR-09 C1; SEC-05; GAP-10 | AI | | | | |
| TC-FR09-037 | SE-10 | Security | Field thừa ghi đè giá trị giảm | 1. Tạo user mới `se10` (đăng ký, đăng nhập → 200) | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{se10Token}}`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{se10UserId}}, "type": "fixed", "discount_value": 400000, "min_order_amount": 0}` | 200; `discount_amount` = 50000, `final_amount` = 450000 (tính theo `SAVE10` trong CSDL, field thừa bị bỏ qua). 400 cũng chấp nhận (từ chối field lạ); `discount_amount` = 400000 → lỗ hổng | FR-09 (công thức dùng `discount_value` của mã); spec 5.1 (body chỉ có `code`, `total_amount`, `user_id`); SEC-06 (cùng nguyên tắc, không trực tiếp) | AI | | | | |
| TC-FR09-038 | SC-03 + D-05 | Schema | Response từ chối vì dưới ngưỡng là JSON, không kèm giá trị giảm | User mới `sc03` (PRE đăng ký + đăng nhập; lưu `{{sc03Token}}`, `{{sc03UserId}}`) | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{sc03Token}}`<br>Body: `{"code": "SAVE10", "total_amount": 299999, "user_id": {{sc03UserId}}}` | 400 (quy ước HTTP, tài liệu không nêu); `Content-Type` chứa `application/json`; body parse được thành JSON; không có `discount_amount`, `final_amount` (spec không quy định body lỗi — chỉ kiểm không trả giá trị giảm khi điều kiện không thỏa) | FR-09 C3 ("tất cả phải thỏa mãn"); GAP-10 | AI | | | | |
| TC-FR09-039 | SC-05 + D-09 | Schema | Response mã không tồn tại là JSON | User mẫu `test@eshop.com` (vai trò user), token `{{userToken}}`, id `{{userId}}` từ `00 Setup` | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": "SC05NOTEXIST", "total_amount": 500000, "user_id": {{userId}}}` | Status thuộc `[400, 404]` (quy ước HTTP, tài liệu không nêu); `Content-Type` chứa `application/json`; body parse được thành JSON | FR-09 C1; GAP-10 | AI | | | | |

## 2. Test bị gộp / loại trùng

Nguyên tắc: gộp khi hai test gửi **cùng request** (cùng chuỗi bước), hoặc **cùng phân vùng và cùng tiền điều kiện, chỉ khác giá trị đại diện** (D-09 → TC-FR09-039). Nếu oracle của một test **bao trùm** test kia thì giữ test đó; nếu không bên nào bao trùm thì giữ test chức năng (Domain / Security) và thêm assertion của test Schema vào (theo phản hồi giai đoạn 5 cho cặp SC-02 ~ D-08).

| ID tạm bị loại | Gộp vào | Lý do |
| --- | --- | --- |
| SC-01 | D-01 → TC-FR09-001 | Cùng request `SAVE10` 500 000 (user mới). D-01 kiểm giá trị 50 000 / 450 000, SC-01 kiểm `Content-Type` JSON; không bên nào bao trùm → D-01 nhận thêm assertion `Content-Type` |
| SC-02 | D-08 → TC-FR09-007 | Cùng request `BIGBUY` 500 000; D-08 kiểm giá trị, SC-02 kiểm schema `APPLY_200` → D-08 nhận thêm assertion `APPLY_200` (phản hồi giai đoạn 5) |
| SC-04 | SE-01 → TC-FR09-028 | Cùng request không token (user mới chỉ đăng ký). SE-01 kiểm 401 + JSON + không có `discount_amount`, SC-04 thêm `Content-Type` → SE-01 nhận thêm assertion `Content-Type` |
| D-05 | SC-03 → TC-FR09-038 | Cùng request `SAVE10` 299 999 (user mới). D-05 kỳ vọng 400 + JSON; SC-03 kỳ vọng 400 + `Content-Type` JSON + parse JSON + không có giá trị giảm → SC-03 bao trùm |
| D-09 | SC-05 → TC-FR09-039 | Cùng lớp mã không tồn tại, cùng user mẫu (khác chuỗi mã: `NOTEXIST999` / `SC05NOTEXIST`). D-09 kỳ vọng `[400, 404]` + JSON; SC-05 thêm `Content-Type` → SC-05 bao trùm |

Giữ riêng (gần giống nhưng khác request hoặc oracle):

| Test | Test gần giống | Lý do giữ |
| --- | --- | --- |
| TC-FR09-005 (D-06) | TC-FR09-001 (D-01) | Cùng `SAVE10` nhưng khác tổng (300 000 là biên min, 500 000 là giá trị trong miền) |
| TC-FR09-020 (ST-04) | TC-FR09-001 (D-01) | Bước cuối cùng request với D-01 nhưng sau một lần áp bị từ chối; kiểm lần bị từ chối không tiêu lượt |
| TC-FR09-019 (ST-03), TC-FR09-027 (ST-11), TC-FR09-033 (SE-06) | TC-FR09-018 (ST-02) | Đều bắt đầu bằng "dùng hết `SAVE10`" nhưng đánh giá khác: lần 2 bị từ chối (ST-02), user khác vẫn dùng được (ST-03), mã khác vẫn dùng được (ST-11), `user_id` của người khác không vượt C5 (SE-06) |

Ánh xạ ID tạm → ID chính thức:

| ID tạm | ID chính thức |
| --- | --- |
| D-01 | TC-FR09-001 |
| D-02 | TC-FR09-002 |
| D-03 | TC-FR09-003 |
| D-04 | TC-FR09-004 |
| D-06 | TC-FR09-005 |
| D-07 | TC-FR09-006 |
| D-08 | TC-FR09-007 |
| D-10 | TC-FR09-008 |
| D-11 | TC-FR09-009 |
| D-12 | TC-FR09-010 |
| D-13 | TC-FR09-011 |
| D-14 | TC-FR09-012 |
| D-15 | TC-FR09-013 |
| D-16 | TC-FR09-014 |
| D-18 | TC-FR09-015 |
| D-19 | TC-FR09-016 |
| ST-01 | TC-FR09-017 |
| ST-02 | TC-FR09-018 |
| ST-03 | TC-FR09-019 |
| ST-04 | TC-FR09-020 |
| ST-05 | TC-FR09-021 |
| ST-06 | TC-FR09-022 |
| ST-07 | TC-FR09-023 |
| ST-08 | TC-FR09-024 |
| ST-09 | TC-FR09-025 |
| ST-10 | TC-FR09-026 |
| ST-11 | TC-FR09-027 |
| SE-01 | TC-FR09-028 |
| SE-02 | TC-FR09-029 |
| SE-03 | TC-FR09-030 |
| SE-04 | TC-FR09-031 |
| SE-05 | TC-FR09-032 |
| SE-06 | TC-FR09-033 |
| SE-07 | TC-FR09-034 |
| SE-08 | TC-FR09-035 |
| SE-09 | TC-FR09-036 |
| SE-10 | TC-FR09-037 |
| SC-03 | TC-FR09-038 |
| SC-05 | TC-FR09-039 |

## 3. Kiểm quota

Quota tính cho cả FR (một lần chạy), không nhân theo endpoint.

| Nhóm | Quota | Thực tế | Chênh | Lý do nếu thiếu / chuyển sang nhóm |
| --- | --- | --- | --- | --- |
| Domain | 14 | 16 (TC-FR09-001 → 016) | +2 | 18 test giai đoạn 2 (D-17 đã chuyển sang giai đoạn 3); D-05, D-09 gộp vào nhóm Schema (SC-03, SC-05). Vượt vì biên C3 cho 3 mã mẫu có ngưỡng khác nhau |
| State / nghiệp vụ | 6 | 11 (TC-FR09-017 → 027) | +5 | C5 (4 test + 1 theo từng mã), biên C2, DG-06 tách khỏi C3 (chuyển từ giai đoạn 2), mã đã xóa, quan sát OPEN-05 |
| Security | 10 | 10 (TC-FR09-028 → 037) | 0 | SC-04 gộp vào SE-01 |
| Schema | 5 | 2 (TC-FR09-038 → 039) | -3 | **Thiếu 3.** SC-01, SC-02, SC-04 gửi cùng request với D-01, D-08, SE-01 nên được gộp vào các test đó; assertion schema vẫn còn (`Content-Type` ở TC-FR09-001 và TC-FR09-028, `APPLY_200` ở TC-FR09-007) nhưng được đếm ở nhóm Domain / Security. Không sinh thêm test chỉ để đủ số |
| **Tổng** | **35** | **39** | **+4** | — |

FR-09 chỉ có một endpoint chính nên không lập bảng phân bổ theo endpoint.

## Ghi chú cho giai đoạn trước

(Không có.)

## Phản hồi người duyệt

### Lượt 1 — 2026-12-08 13:34

> Sửa:
> 1. Quy ước "Test C5 phụ thuộc DG-04": thêm TC-FR09-033 (SE-06, có bước xác nhận lượt của A đã ghi) và TC-FR09-034 (SE-07, chạy ngay sau 033). Ghi rõ: 033 tiền điều kiện không đạt → 034 cũng "tiền điều kiện không đạt".
> 2. Mục 2, nguyên tắc gộp: sửa thành "gộp khi hai test gửi cùng request, hoặc cùng phân vùng và cùng tiền điều kiện chỉ khác giá trị đại diện (D-09 → TC-FR09-039)".

Thay đổi đã áp dụng:
- Mục 0, quy ước "Test C5 phụ thuộc DG-04": thêm TC-FR09-033, 034; ghi 033 "tiền điều kiện không đạt" thì 034 cũng "tiền điều kiện không đạt".
- Mục 2, nguyên tắc gộp: gộp khi cùng request, hoặc cùng phân vùng và cùng tiền điều kiện chỉ khác giá trị đại diện (D-09 → TC-FR09-039).

### Lượt 2 — 2026-12-08 13:39

> Duyệt

Thay đổi đã áp dụng: không có. Giai đoạn 6 đã duyệt; file không sửa thêm. Giai đoạn 1 → 6 của FR-09 hoàn tất; chờ người dùng audit vào `hw06/testcases/audited/FR09_audited.md` rồi gọi `/api-test-generator export FR-09`.
