# FR09 — POST /api/apply-coupon — Giai đoạn 5: Schema

| Mục | Giá trị |
| --- | --- |
| Endpoint | `POST /api/apply-coupon` (dựng dữ liệu bằng `POST /api/register` — spec 1.1, `POST /api/login` — spec 1.2) |
| FR | FR-09 |
| Nguồn đọc | `api_specification.md` mục 5.1, 1.1, 1.2; `README.md` FR-09 |
| Cơ sở | `01_analysis.md` (đã duyệt 2026-12-08 12:58) — mục 2 (mã phản hồi), GAP-09, GAP-10, GAP-11; quy ước user mới và "tiền điều kiện không đạt" của `02_domain.md` → `04_security.md` (đã duyệt, mới nhất 13:23) |
| Trạng thái | Đã duyệt (2026-12-08 13:31) |

Quy ước chung (giữ như giai đoạn 2–4):
- **Body cơ sở:** `{"code": <mã>, "total_amount": <số>, "user_id": <id của user trong token>}`; header `Content-Type: application/json`, `Authorization: Bearer <token>`.
- **User mới** cho test dùng mã có thật (tránh C5 che kết quả ở lần chạy sau): PRE đăng ký (spec 1.1, lưu `{{scNNUserId}}`) và đăng nhập (spec 1.2, lưu `{{scNNToken}}`); email sinh một lần, lưu `{{scNNEmail}}`. PRE không đạt → tiền điều kiện không đạt.
- **Body lỗi:** spec không quy định body lỗi (GAP-10) → test lỗi chỉ kiểm status, `Content-Type` chứa `application/json` và body parse được thành JSON. Không tự đặt schema lỗi.
- **Field spec không nêu:** spec 5.1 nói response "chứa" `discount_amount` và `final_amount`, không nói chỉ có hai field → không dùng `additionalProperties: false`.

## 1. Schema mong đợi

| Response | Field | Kiểu | Bắt buộc | Nguồn |
| --- | --- | --- | --- | --- |
| `POST /api/apply-coupon` 200 | (object gốc) | object; có thể có field khác (spec không liệt kê đủ) | — | spec 5.1 ("chứa") → không dùng `additionalProperties: false` |
| `POST /api/apply-coupon` 200 | `discount_amount` | number (không phải chuỗi số) | Có | spec 5.1; README FR-09 (công thức) |
| `POST /api/apply-coupon` 200 | `final_amount` | number (không phải chuỗi số) | Có | spec 5.1; README FR-09 (công thức) |
| `POST /api/apply-coupon` 4xx (C1, C3, dữ liệu sai) | (body) | JSON, cấu trúc không quy định | — | GAP-10 — spec không quy định body lỗi |
| `POST /api/apply-coupon` 401 (C4) | (body) | JSON, cấu trúc không quy định | — | GAP-09, GAP-10 |

Kiểu `number` (không phải `integer`): README không quy định làm tròn khi giảm theo phần trăm (OPEN-04), nên giá trị có thể có phần thập phân.

JSON Schema dùng cho giai đoạn 7 (`pm.response.to.have.jsonSchema(schema)`):

`APPLY_200` (SC-02):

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

## 2. Bảng test case

| ID | Nhóm kỹ thuật | Tiêu đề | Tiền điều kiện | Request (method, endpoint, header, body) | Kết quả mong đợi (status, body/schema) | Nguồn yêu cầu | Nguồn gốc | Nhãn audit | Lý do audit | Kết quả chạy | Bug ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SC-01 | Schema | Response áp mã thành công có `Content-Type` JSON | User mới `sc01` (PRE đăng ký + đăng nhập; lưu `{{sc01Token}}`, `{{sc01UserId}}`) | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{sc01Token}}`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{sc01UserId}}}` | 200; header `Content-Type` chứa `application/json`; body parse được thành JSON object | spec 5.1 ("trả về cấu trúc JSON"); GAP-11 | AI | | | | |
| SC-02 | Schema | Body áp mã thành công đúng schema `APPLY_200` | User mới `sc02` (PRE đăng ký + đăng nhập; lưu `{{sc02Token}}`, `{{sc02UserId}}`) | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{sc02Token}}`<br>Body: `{"code": "BIGBUY", "total_amount": 500000, "user_id": {{sc02UserId}}}` | 200; body khớp `APPLY_200`: có `discount_amount`, `final_amount` kiểu number (không phải chuỗi số) | spec 5.1; README FR-09; GAP-11 | AI | | | | |
| SC-03 | Schema | Response từ chối vì dưới ngưỡng là JSON, không kèm giá trị giảm | User mới `sc03` (PRE đăng ký + đăng nhập; lưu `{{sc03Token}}`, `{{sc03UserId}}`) | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{sc03Token}}`<br>Body: `{"code": "SAVE10", "total_amount": 299999, "user_id": {{sc03UserId}}}` | 400 (quy ước HTTP, tài liệu không nêu); `Content-Type` chứa `application/json`; body parse được thành JSON; không có `discount_amount`, `final_amount` (spec không quy định body lỗi — chỉ kiểm không trả giá trị giảm khi điều kiện không thỏa) | FR-09 C3 ("tất cả phải thỏa mãn"); GAP-10 | AI | | | | |
| SC-04 | Schema | Response thiếu token là JSON | 1. Đăng ký user mới `sc04` → 200, lưu `{{sc04UserId}}` (không đăng nhập) | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{sc04UserId}}}` | 401 (quy ước HTTP, tài liệu không nêu); `Content-Type` chứa `application/json`; body parse được thành JSON | FR-09 C4; SEC-02; GAP-09; GAP-10 | AI | | | | |
| SC-05 | Schema | Response mã không tồn tại là JSON | User mẫu `test@eshop.com` (vai trò user), token `{{userToken}}`, id `{{userId}}` từ `00 Setup` | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": "SC05NOTEXIST", "total_amount": 500000, "user_id": {{userId}}}` | Status thuộc `[400, 404]` (quy ước HTTP, tài liệu không nêu); `Content-Type` chứa `application/json`; body parse được thành JSON | FR-09 C1; GAP-10 | AI | | | | |

## 3. Kiểm quota nhóm Schema

| Quota | Thực tế | Ghi chú |
| --- | --- | --- |
| 5 | 5 | SC-01, SC-02 cho response thành công (header và schema, hai mã khác loại: percent, fixed); SC-03 → SC-05 cho ba đường lỗi khác nhau (C3, C4, C1), chỉ kiểm status + JSON. Có thể gộp với test domain / security cùng request ở giai đoạn 6 (SC-01 ~ D-01, SC-02 ~ D-08, SC-03 ~ D-05, SC-04 ~ SE-01, SC-05 ~ D-09). Cặp SC-02 ~ D-08 cùng request `BIGBUY` 500 000: khi gộp, thêm assertion schema `APPLY_200` của SC-02 vào D-08 (D-08 đã kiểm giá trị 50 000 / 450 000) |

## Ghi chú cho giai đoạn trước

(Không có.)

## Phản hồi người duyệt

### Lượt 1 — 2026-12-08 13:30

> Sửa: ghi chú quota mục 3 thêm cặp SC-02 ~ D-08 (cùng request BIGBUY 500000). Khi gộp ở giai đoạn 6, assertion schema APPLY_200 của SC-02 thêm vào D-08 (D-08 đã kiểm giá trị 50000 / 450000).

Thay đổi đã áp dụng:
- Mục 3, ghi chú quota: thêm cặp SC-02 ~ D-08 và ghi cách gộp (assertion `APPLY_200` của SC-02 thêm vào D-08).

### Lượt 2 — 2026-12-08 13:31

> Duyệt

Thay đổi đã áp dụng: không có. Giai đoạn 5 đã duyệt; file không sửa thêm.
