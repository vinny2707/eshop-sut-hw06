# FR01 — POST /api/register — Giai đoạn 5: Schema

| Mục | Giá trị |
| --- | --- |
| Endpoint | `POST /api/register` (kiểm tra sau bằng `POST /api/login` — spec 1.2, `GET /api/admin/users` — spec 6.1) |
| FR | FR-01 |
| Nguồn đọc | `api_specification.md` mục 1.1, 1.2, 6.1; `README.md` FR-01, FR-02, FR-19, SEC-01 |
| Cơ sở | `01_analysis.md` (đã duyệt 2026-12-07 23:58) — mục 2 (mã phản hồi), GAP-05, GAP-08; quy ước email/biến và "tiền điều kiện không đạt" của `03_state.md` (đã duyệt 2026-12-08 00:13); giả định spec 6.1 của ST-08 / SE-06 / SE-10 |
| Trạng thái | Đã duyệt (2026-12-08 08:21) |

Quy ước chung (giữ như giai đoạn 2–4):
- **Body cơ sở hợp lệ:** `{"name": "Nguyen Van A", "email": "<email>", "password": "Password123!", "confirm_password": "Password123!"}`; header `Content-Type: application/json`.
- **Email:** test một bước dùng `sc<NN>.{{$timestamp}}@domain.com`; test nhiều bước sinh email một lần, lưu `{{scNNEmail}}`, các bước sau dùng biến.
- **Tiền điều kiện không đạt:** bước chuẩn bị không trả đúng status ghi trong Tiền điều kiện → ghi "tiền điều kiện không đạt", không kết luận test.
- **Body lỗi:** spec không quy định body lỗi (GAP-05) → test lỗi chỉ kiểm tra status, `Content-Type` chứa `application/json` và body parse được thành JSON. Không tự đặt schema lỗi.
- **Field spec không nêu:** không đưa vào `required`; `additionalProperties: false` chỉ dùng khi spec liệt kê đủ field của object.

## 1. Schema mong đợi

| Response | Field | Kiểu | Bắt buộc | Nguồn |
| --- | --- | --- | --- | --- |
| `POST /api/register` 200 | (object gốc) | object, chỉ gồm `message`, `id` | — | spec 1.1 liệt kê đủ field → được dùng `additionalProperties: false` |
| `POST /api/register` 200 | `message` | string, giá trị `User registered successfully` | Có | spec 1.1 |
| `POST /api/register` 200 | `id` | integer (không phải chuỗi số) | Có | spec 1.1 (ví dụ `"id": 1`) |
| `POST /api/register` 4xx | (body) | JSON, cấu trúc không quy định | — | GAP-05 — spec không quy định body lỗi |
| `POST /api/login` 200 | `token` | string, khuôn JWT (3 đoạn ngăn bởi `.`) | Có | spec 1.2; FR-02 ("trả về JWT") |
| `POST /api/login` 200 | `user` | object; field bên trong **spec không nêu** → không đặt `required`, không dùng `additionalProperties: false` | Có | spec 1.2 |
| `POST /api/login` 200 | `user.password` | Không kiểm ở schema — xem SE-02 (kiểm theo giá trị: body không chứa mật khẩu gốc) | — | README không cấm field này ở response login (SEC-01 nói về lưu trữ; FR-19 chỉ cho danh sách admin) |
| `GET /api/admin/users` 200 | (gốc) | array | — | **Giả định** — spec 6.1 không mô tả response (cùng giả định với ST-08) |
| `GET /api/admin/users` 200 | phần tử `id` | integer | Có (giả định) | Giả định ST-08 |
| `GET /api/admin/users` 200 | phần tử `email` | string | Có (giả định) | Giả định ST-08 |
| `GET /api/admin/users` 200 | phần tử `password` | **không được có** | — | FR-19 ("không lộ mật khẩu") |

JSON Schema dùng cho giai đoạn 7 (`pm.response.to.have.jsonSchema(schema)`):

`REGISTER_200` (SC-02):

```json
{
  "type": "object",
  "required": ["message", "id"],
  "properties": {
    "message": { "type": "string", "const": "User registered successfully" },
    "id": { "type": "integer" }
  },
  "additionalProperties": false
}
```

`LOGIN_200` (SC-05):

```json
{
  "type": "object",
  "required": ["token", "user"],
  "properties": {
    "token": { "type": "string", "pattern": "^[A-Za-z0-9_-]+\\.[A-Za-z0-9_-]+\\.[A-Za-z0-9_-]*$" },
    "user": { "type": "object" }
  }
}
```

`ADMIN_USERS_200` (SC-06, giả định):

```json
{
  "type": "array",
  "items": {
    "type": "object",
    "required": ["id", "email"],
    "properties": {
      "id": { "type": "integer" },
      "email": { "type": "string" }
    },
    "not": { "required": ["password"] }
  }
}
```

## 2. Bảng test case

| ID | Nhóm kỹ thuật | Tiêu đề | Tiền điều kiện | Request (method, endpoint, header, body) | Kết quả mong đợi (status, body/schema) | Nguồn yêu cầu | Nguồn gốc | Nhãn audit | Lý do audit | Kết quả chạy | Bug ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SC-01 | Schema | Response đăng ký thành công có `Content-Type` JSON | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với email `sc01.{{$timestamp}}@domain.com` | 200; header `Content-Type` chứa `application/json`; body parse được thành JSON object | spec 1.1; GAP-08 | AI | | | | |
| SC-02 | Schema | Body đăng ký thành công đúng schema `REGISTER_200` | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với email `sc02.{{$timestamp}}@domain.com` | 200; body khớp `REGISTER_200`: đúng 2 field `message` (= `User registered successfully`) và `id` (integer, không phải chuỗi); không có field khác | spec 1.1; SEC-01 (không field thừa như `password`) | AI | | | | |
| SC-03 | Schema | Response lỗi validate là JSON | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với email `sc03.{{$timestamp}}@domain.com`, `password` = `confirm_password` = `Abcd1234` (thiếu ký tự đặc biệt) | 400 (quy ước HTTP, tài liệu không nêu); `Content-Type` chứa `application/json`; body parse được thành JSON; spec không quy định body lỗi. Không trả 400 → tiền điều kiện không đạt cho phần kiểm body lỗi (việc chấp nhận mật khẩu đã kiểm ở D-18) | FR-01 (mật khẩu mạnh); GAP-05 | AI | | | | |
| SC-04 | Schema | Response lỗi trùng email là JSON | 1. Sinh email `sc04.<timestamp>@domain.com`, lưu `{{sc04Email}}`<br>2. `POST /api/register` body cơ sở với email `{{sc04Email}}` → 200 | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với email `{{sc04Email}}` | 409 hoặc 400 (quy ước HTTP, tài liệu không nêu); `Content-Type` chứa `application/json`; body parse được thành JSON; spec không quy định body lỗi | FR-01 (email duy nhất); GAP-05 | AI | | | | |
| SC-05 | Schema | Đăng nhập tài khoản mới trả đúng schema `LOGIN_200` | 1. Sinh email `sc05.<timestamp>@domain.com`, lưu `{{sc05Email}}`<br>2. `POST /api/register` body cơ sở với email `{{sc05Email}}` → 200 | `POST /api/login`<br>Header: `Content-Type: application/json`<br>Body: `{"email": "{{sc05Email}}", "password": "Password123!"}` | 200; `Content-Type` chứa `application/json`; body khớp `LOGIN_200`: `token` là chuỗi khuôn JWT, `user` là object (field bên trong `user` spec không nêu → không kiểm; việc lộ mật khẩu gốc ở login do SE-02 kiểm) | spec 1.2; FR-02 | AI | | | | |
| SC-06 | Schema | Danh sách người dùng của admin đúng schema `ADMIN_USERS_200` (giả định) | 1. Sinh email `sc06.<timestamp>@domain.com`, lưu `{{sc06Email}}`<br>2. `POST /api/register` body cơ sở với email `{{sc06Email}}` → 200<br>3. Admin `admin@eshop.com` (role admin) đã đăng nhập, token `{{adminToken}}` | `GET /api/admin/users`<br>Header: `Authorization: Bearer {{adminToken}}` | 200; `Content-Type` chứa `application/json`; body khớp `ADMIN_USERS_200`: mảng, **mọi** phần tử có `id` (integer), `email` (string) và **không** có field `password`. Ghi chú: spec 6.1 không mô tả response — schema là giả định | FR-19; spec 6.1; SEC-01 | AI | | | | |

## 3. Kiểm quota nhóm Schema

| Quota | Thực tế | Ghi chú |
| --- | --- | --- |
| 5 | 6 | Đủ quota. SC-01, SC-02 cho response thành công của endpoint chính; SC-03, SC-04 cho hai đường lỗi khác nhau (validate, trùng dữ liệu) chỉ kiểm status + JSON; SC-05, SC-06 cho response của API kiểm tra sau. Nếu bỏ SC-06 (phụ thuộc giả định) vẫn còn 5. |

## Ghi chú cho giai đoạn trước

- Giả định response spec 6.1 (mảng user có `id`, `email`) dùng ở `03_state.md` ST-08 và `04_security.md` SE-06, SE-10 được gom thành schema `ADMIN_USERS_200` ở đây. SE-06 / SE-10 còn giả định có thêm `name` — không đưa vào `required` của schema chung.
- Trùng lặp cần xử lý ở giai đoạn 6:
  - SC-01 / SC-02 chồng với D-01 (cùng request hợp lệ) — SC chỉ kiểm cấu trúc, D-01 kiểm status + giá trị.
  - SC-04 chồng với ST-02 (cùng chuỗi trùng email) — SC-04 thêm kiểm `Content-Type`.
  - SC-05 chồng với ST-01 và SE-02 (cùng chuỗi đăng ký → đăng nhập).
  - SC-06 chồng với ST-08 và SE-03 (cùng `GET /api/admin/users`) — SC-06 kiểm mọi phần tử, ST-08 kiểm phần tử mới.

## Phản hồi người duyệt

### Lượt 1 — 2026-12-08 00:27

> Sửa: LOGIN_200 bỏ ràng buộc `"not": {"required": ["password"]}` của `user` — README không cấm field password ở response login (SEC-01 nói về lưu trữ, FR-19 chỉ cho danh sách admin); việc lộ mật khẩu gốc ở login đã được SE-02 kiểm theo giá trị. Bảng mục 1 bỏ dòng `user.password` (hoặc ghi "không kiểm ở schema — xem SE-02"); SC-05 chỉ kiểm `token` khuôn JWT và `user` là object. Giữ nguyên ràng buộc không có `password` ở ADMIN_USERS_200 (FR-19).

Thay đổi đã áp dụng:
- `LOGIN_200`: bỏ `"not": {"required": ["password"]}` khỏi `user`; `user` chỉ còn `{"type": "object"}`.
- Bảng mục 1: dòng `user.password` đổi thành "Không kiểm ở schema — xem SE-02", nguồn ghi README không cấm field này ở login.
- SC-05: kỳ vọng chỉ còn `token` khuôn JWT và `user` là object; bỏ SEC-01 khỏi Nguồn yêu cầu.
- `ADMIN_USERS_200` giữ nguyên ràng buộc không có `password` (FR-19).

### Lượt 2 — 2026-12-08 08:21

> Duyệt

Thay đổi đã áp dụng: không có. Giai đoạn 5 đã duyệt; file không sửa thêm.
