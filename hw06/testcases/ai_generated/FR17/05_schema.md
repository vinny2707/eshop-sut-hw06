# FR17 — POST /api/admin/coupons, DELETE /api/admin/coupons/:id, GET /api/coupons — Giai đoạn 5: Schema

| Mục | Giá trị |
| --- | --- |
| Endpoint | (E1) `POST /api/admin/coupons`; (E2) `DELETE /api/admin/coupons/:id`; (E3) `GET /api/coupons` |
| FR | FR-17 |
| Nguồn đọc | `api_specification.md` mục 5.2, 6, 6.4; `README.md` FR-09 (bảng mã mẫu), FR-17 |
| Cơ sở | `01_analysis.md` (đã duyệt 2026-12-08 17:23) — bảng mã phản hồi, GAP-12, DG-12; quy ước body cơ sở, `code` sinh một lần, "tiền điều kiện không đạt" của `02_domain.md` → `04_security.md` (đã duyệt, mới nhất 20:49) |
| Trạng thái | Đã duyệt (2026-12-08 21:04) |

Quy ước chung (giữ như giai đoạn 2–4):
- **Body lỗi:** spec không quy định body lỗi (GAP-12) → test lỗi chỉ kiểm status, `Content-Type` chứa `application/json` và body parse được thành JSON. Không tự đặt schema lỗi.
- **Response thành công E1, E2:** spec 6.4 không mô tả (GAP-12) → không đặt schema, không đưa `id` hay `message` vào `required`. (Lần chạy FR-09 thấy E1 trả `{"message", "id"}`; chỉ là quan sát, không dùng làm oracle.)
- **Response E3:** spec 5.2 không mô tả → schema `COUPON_LIST` theo giả định DG-12; chỉ `code` là bắt buộc trong phần tử; không dùng `additionalProperties: false` (spec không liệt kê đủ field).
- **Coupon tự tạo:** `fixed` 10 000, ngưỡng 0, hạn `2099-12-31`, 1 lần/người; không đụng `id` mã mẫu.

## 1. Schema mong đợi

| Response | Field | Kiểu | Bắt buộc | Nguồn |
| --- | --- | --- | --- | --- |
| E1 `[200, 201]` | (body) | JSON object, cấu trúc không quy định | — | spec 6.4; GAP-12 |
| E2 200 | (body) | JSON, cấu trúc không quy định | — | spec 6.4; GAP-12 |
| E2 204 | (body) | rỗng | — | quy ước HTTP |
| E3 200 | (gốc) | mảng phần tử coupon, hoặc object chứa một mảng như vậy | Có | spec 5.2; DG-12 |
| E3 200 | phần tử `.code` | string | Có | FR-17; DG-12 |
| E3 200 | phần tử `.type` | string, `percent` hoặc `fixed` | Không (spec không nêu) | FR-17; spec 6.4 |
| E3 200 | phần tử `.discount_value` | number | Không | FR-17; spec 6.4 |
| E3 200 | phần tử `.min_order_amount` | number | Không | FR-17; spec 6.4 |
| E3 200 | phần tử `.expired_at` | string | Không | FR-17; spec 6.4 |
| E3 200 | phần tử `.max_uses_per_user` | integer | Không | FR-17; spec 6.4 |
| E3 200 | phần tử `.id`, `.is_active`, field khác | không quy định | Không | spec không nêu |
| E1, E2, E3 4xx | (body) | JSON, cấu trúc không quy định | — | GAP-12 — spec không quy định body lỗi |

JSON Schema dùng cho giai đoạn 7 (`pm.response.to.have.jsonSchema(schema)`):

`COUPON` (áp cho phần tử là mã mẫu):

```json
{
  "type": "object",
  "required": ["code"],
  "properties": {
    "code": { "type": "string" },
    "type": { "type": "string", "enum": ["percent", "fixed"] },
    "discount_value": { "type": "number" },
    "min_order_amount": { "type": "number" },
    "expired_at": { "type": "string" },
    "max_uses_per_user": { "type": "integer" }
  }
}
```

`COUPON_LIST` (SC-02): nếu body là mảng thì dùng mảng đó; nếu là object → lấy field duy nhất có giá trị mảng (không có hoặc có nhiều hơn một field mảng → fail và ghi cấu trúc thực tế để xét lại DG-12). Trên mảng đó:
- **mọi phần tử:** là object có `code` kiểu string (schema bên dưới);
- **chỉ phần tử có `code` thuộc 4 mã mẫu** `SAVE10`, `BIGBUY`, `VIP100`, `EXPIRED`: khớp đủ `COUPON` (`type` enum, kiểu số, `max_uses_per_user` integer). Lý do: test Domain / Security có thể để lại coupon giá trị lạ nếu server nhận nhầm (D-08 `PERCENT`, `type` sai, `max_uses_per_user` 1.5, `discount_value` chuỗi…); dữ liệu này còn qua các lần chạy không reset backend và làm SC-02 fail vì dữ liệu rác chứ không vì schema E3 — lỗi đó đã được test Domain bắt. Mã mẫu không test nào sửa nên là mẫu ổn định.

```json
{
  "type": "array",
  "items": {
    "type": "object",
    "required": ["code"],
    "properties": { "code": { "type": "string" } }
  }
}
```

## 2. Bảng test case

| ID | Nhóm kỹ thuật | Tiêu đề | Tiền điều kiện | Request (method, endpoint, header, body) | Kết quả mong đợi (status, body/schema) | Nguồn yêu cầu | Nguồn gốc | Nhãn audit | Lý do audit | Kết quả chạy | Bug ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SC-01 | Schema | E1: response tạo mã thành công là JSON | Sinh `{{sc01Code}}` một lần; token admin `{{adminToken}}` (`admin@eshop.com`, vai trò admin) từ `00 Setup` | `POST /api/admin/coupons`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{adminToken}}`<br>Body: `{"code": "{{sc01Code}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}` | Status thuộc `[200, 201]` (quy ước HTTP, tài liệu không nêu); `Content-Type` chứa `application/json`; body parse được thành JSON object. Không assert field (spec không mô tả response — GAP-12) | spec 6.4; FR-17; GAP-12 | AI |  |  |  |  |
| SC-02 | Schema | E3: danh sách coupon đúng cấu trúc `COUPON_LIST` | Token admin `{{adminToken}}` từ `00 Setup`; 4 mã mẫu README FR-09 có sẵn nên danh sách không rỗng | `GET /api/coupons`<br>Header: `Authorization: Bearer {{adminToken}}` | 200; `Content-Type` chứa `application/json`; body khớp `COUPON_LIST` (giả định DG-12): mảng, hoặc object có đúng một field là mảng; **mọi** phần tử có `code` kiểu string; phần tử có `code` thuộc `SAVE10`, `BIGBUY`, `VIP100`, `EXPIRED` khớp đủ `COUPON` (`type` enum, kiểu số); danh sách có `SAVE10`. Phần tử khác không kiểm thêm (có thể là dữ liệu do test khác để lại) | spec 5.2; FR-17 (Xem); README FR-09 (bảng mã mẫu); DG-12; GAP-12 | AI |  |  |  |  |
| SC-03 | Schema | E3: giá trị coupon vừa tạo được trả về đúng như đã gửi | 1. Sinh `{{sc03Code}}` một lần<br>2. `POST /api/admin/coupons` (token admin) body `{"code": "{{sc03Code}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}` → `[200, 201]`<br>Bước chuẩn bị không đúng status → tiền điều kiện không đạt | `GET /api/coupons`<br>Header: `Authorization: Bearer {{adminToken}}` | 200; phần tử có `code` = `{{sc03Code}}`; với mỗi field có mặt trong phần tử: `type` = `fixed`, `discount_value` = 10000, `min_order_amount` = 0, `max_uses_per_user` = 1, `expired_at` bắt đầu bằng `2099-12-31` (chấp nhận dạng ngày-giờ). Field vắng mặt → ghi "không quan sát được", không fail (giả định DG-12) | FR-17 (trường bắt buộc); spec 6.4, 5.2; DG-12 | AI |  |  |  |  |
| SC-04 | Schema | E2: response xóa thành công | 1. Sinh `{{sc04Code}}` một lần<br>2. `POST /api/admin/coupons` (token admin) body `{"code": "{{sc04Code}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}` → `[200, 201]`<br>3. lấy `id` từ response, không có thì tìm theo `code` qua `GET /api/coupons` (token admin) → lưu `{{sc04CouponId}}`<br>Bước chuẩn bị không đúng status → tiền điều kiện không đạt | `DELETE /api/admin/coupons/{{sc04CouponId}}`<br>Header: `Authorization: Bearer {{adminToken}}` | Status thuộc `[200, 204]` (quy ước HTTP, tài liệu không nêu). 200 → `Content-Type` chứa `application/json`, body parse được thành JSON; 204 → body rỗng. Không assert field (GAP-12) | spec 6.4; FR-17; GAP-12 | AI |  |  |  |  |
| SC-05 | Schema | E1: response lỗi dữ liệu là JSON, không lộ chi tiết nội bộ | Sinh `{{sc05Code}}` một lần; token admin từ `00 Setup` | `POST /api/admin/coupons`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{adminToken}}`<br>Body: `{"code": "{{sc05Code}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 0, "expired_at": "2099-12-31"}` (thiếu `max_uses_per_user`) | 400 (quy ước HTTP, tài liệu không nêu); `Content-Type` chứa `application/json`; body parse được thành JSON; body không chứa stack trace hay lỗi CSDL (`at /`, `SQLITE_`, `NOT NULL constraint`). Spec không quy định body lỗi | FR-17 (`max_uses_per_user` bắt buộc); GAP-12 | AI |  |  |  |  |

## 3. Kiểm quota nhóm Schema

| Quota | Thực tế | Theo endpoint chính (mỗi test một lần) | Ghi chú |
| --- | --- | --- | --- |
| 5 | 5 | E1: 2 (SC-01, SC-05), E2: 1 (SC-04), E3: 2 (SC-02, SC-03) | Thành công của cả 3 endpoint (SC-01, SC-02, SC-04), dữ liệu khứ hồi E1 → E3 (SC-03), một đường lỗi (SC-05). Các đường lỗi khác (401, 403, 404, 400) đã kiểm JSON trong test Domain / Security. Có thể gộp ở giai đoạn 6: SC-01 ~ D-02 (cùng loại request tạo mã `fixed` hợp lệ, khác `min_order_amount`; thêm assertion `Content-Type`), SC-05 ~ D-22 (cùng request thiếu `max_uses_per_user`; thêm assertion "không lộ chi tiết nội bộ"), SC-04 ~ D-26 (cùng chuỗi tạo → xóa), SC-03 ~ ST-04 (cùng chuỗi tạo → E3; thêm assertion giá trị) |

## Ghi chú cho giai đoạn trước

(Không có.)

## Phản hồi người duyệt

### Lượt 1 — 2026-12-08 21:00 (chưa duyệt)

Phản hồi nguyên văn:

> Sửa: 
> SC-02: mọi phần tử chỉ kiểm có `code` kiểu string; kiểm đủ schema COUPON (type enum, kiểu số) chỉ cho phần tử có code thuộc 4 mã mẫu SAVE10, BIGBUY, VIP100, EXPIRED. Lý do: test Domain/Security (D-08 PERCENT, type sai, max_uses_per_user 1.5, discount_value chuỗi…) có thể để lại coupon giá trị lạ trong CSDL nếu server nhận nhầm — dữ liệu này còn qua các lần chạy không reset backend, làm SC-02 fail vì dữ liệu rác chứ không vì schema E3; lỗi đó đã được test Domain bắt. Mã mẫu không test nào sửa nên là mẫu ổn định. Cập nhật mô tả COUPON_LIST ở mục 1 cho khớp.
> Ghi thay đổi vào Phản hồi người duyệt. Số test giữ 5.

Thay đổi đã áp dụng:
- SC-02: mọi phần tử chỉ kiểm `code` kiểu string; đủ schema `COUPON` chỉ cho phần tử có `code` thuộc 4 mã mẫu.
- Mục 1: mô tả `COUPON_LIST` ghi hai mức kiểm và lý do; JSON Schema `COUPON_LIST` đổi `items` thành chỉ yêu cầu `code` string; `COUPON` ghi rõ áp cho phần tử là mã mẫu.
- Số test giữ 5.

### Lượt 2 — 2026-12-08 21:04

> Duyệt

Thay đổi đã áp dụng: không có. Giai đoạn 5 đã duyệt; file không sửa thêm.
