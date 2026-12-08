# FR01 — POST /api/register — Giai đoạn 6: Tổng hợp

| Mục | Giá trị |
| --- | --- |
| Endpoint | `POST /api/register` (kiểm tra sau bằng `POST /api/login` — spec 1.2, `GET /api/admin/users` — spec 6.1) |
| FR | FR-01 |
| Nguồn đọc | `api_specification.md` mục 1.1, 1.2, 6.1; `README.md` mục 1, FR-01, FR-02, FR-04, FR-19, SEC-01 → SEC-07 |
| Cơ sở | `01_analysis.md` (đã duyệt 2026-12-07 23:58); `02_domain.md` (đã duyệt 2026-12-08 00:06); `03_state.md` (đã duyệt 2026-12-08 00:13); `04_security.md` (đã duyệt 2026-12-08 00:22); `05_schema.md` (đã duyệt 2026-12-08 08:21) |
| Trạng thái | Đã duyệt (2026-12-08 08:33) |

## 0. Quy ước, GAP và diễn giải dùng trong bảng

Quy ước chung:
- **Body cơ sở hợp lệ:** `{"name": "Nguyen Van A", "email": "<email>", "password": "Password123!", "confirm_password": "Password123!"}`; header `Content-Type: application/json`; API công khai, không cần token (spec 1.1). "body cơ sở với …" nghĩa là chỉ thay field được nêu.
- **Email:** test một bước dùng `<id tạm>.{{$timestamp}}@domain.com`; test nhiều bước sinh email **một lần** ở bước đầu, lưu biến (ví dụ `{{st04Email}}`, `{{sc04Email}}`), các bước sau dùng biến — không viết lại `{{$timestamp}}`. Tên biến giữ theo ID tạm để truy vết.
- **Tiền điều kiện không đạt:** bước chuẩn bị không trả đúng status ghi trong Tiền điều kiện → ghi "tiền điều kiện không đạt", không kết luận Pass/Fail.
- **Login:** chỉ đăng nhập trên tài khoản vừa tạo trong chính test; không đăng nhập sai trên `admin@eshop.com` / `test@eshop.com` (tránh khóa tài khoản, FR-02). Tài khoản mẫu chỉ ghi email + vai trò; mật khẩu/token nằm trong environment (`{{adminPassword}}`, `{{userPassword}}`, `{{adminToken}}`, `{{userToken}}`).
- **Body lỗi:** spec không quy định body lỗi (GAP-05) → test lỗi chỉ kiểm tra status và response là JSON; không tự đặt schema lỗi.
- **Mã không có trong tài liệu** được ghi "(quy ước HTTP, tài liệu không nêu)".

| ID | Loại | Nội dung tóm tắt | Nguồn |
| --- | --- | --- | --- |
| GAP-01 | GAP | README yêu cầu trường xác nhận mật khẩu, spec 1.1 không có → theo README, tên field `confirm_password` | `01_analysis.md` |
| GAP-05 | GAP | Spec không mô tả mã lỗi / body lỗi → 400 (trùng email 409 hoặc 400) theo quy ước HTTP; chỉ kiểm status + JSON | `01_analysis.md` |
| GAP-06 | GAP | Spec không nêu ràng buộc tham số → theo README FR-01 | `01_analysis.md` |
| GAP-07 | GAP | `role` trong body đăng ký: theo spec, README không quy định → bị bỏ qua, tài khoản là user | `01_analysis.md` |
| GAP-08 | GAP | Thành công trả 200 (spec), không phải 201 | `01_analysis.md` |
| DG-01 | Diễn giải | Tập ký tự đặc biệt `@ $ ! % * ? &` là danh sách đóng (`#` không được tính) | `01_analysis.md` |
| DG-02 | Diễn giải | `name` chỉ gồm khoảng trắng coi là thiếu | `01_analysis.md` |
| DG-03 | Diễn giải | Mật khẩu được chứa ký tự ngoài tập (ví dụ `'`, `=`): không được tính là ký tự đặc biệt nhưng không làm mật khẩu bị từ chối | `04_security.md` mục 3 |
| OPEN-01 | Điểm mở | Email trùng khác hoa thường: README không quy định → chỉ test quan sát (TC-FR01-031) | `01_analysis.md` |
| GĐ-6.1 | Giả định | Spec 6.1 không mô tả response `GET /api/admin/users` → giả định mảng user, mỗi phần tử có `id`, `email` — dùng ở TC-FR01-035, TC-FR01-050; TC-FR01-041, TC-FR01-045 giả định thêm `name` | `03_state.md` ST-08, `05_schema.md` |

JSON Schema dùng cho giai đoạn 7 (`pm.response.to.have.jsonSchema(schema)`):

`REGISTER_200` (TC-FR01-046):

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

`LOGIN_200` (TC-FR01-049):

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

`ADMIN_USERS_200` (TC-FR01-050, giả định):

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

## 1. Bảng test case chính thức

| ID | ID tạm | Nhóm kỹ thuật | Tiêu đề | Tiền điều kiện | Request (method, endpoint, header, body) | Kết quả mong đợi (status, body/schema) | Nguồn yêu cầu | Nguồn gốc | Nhãn audit | Lý do audit | Kết quả chạy | Bug ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-FR01-001 | D-01 | Domain | Đăng ký hợp lệ với body cơ sở | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d01.{{$timestamp}}@domain.com", "password": "Password123!", "confirm_password": "Password123!"}` | 200, `{"message": "User registered successfully", "id": <integer>}` | FR-01; spec 1.1; GAP-01; GAP-08 | AI |  |  |  |  |
| TC-FR01-002 | D-02 | Domain | Thiếu field `name` | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"email": "d02.{{$timestamp}}@domain.com", "password": "Password123!", "confirm_password": "Password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 ("phải cung cấp Họ Tên"); GAP-05 | AI |  |  |  |  |
| TC-FR01-003 | D-03 | Domain | `name` rỗng | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "", "email": "d03.{{$timestamp}}@domain.com", "password": "Password123!", "confirm_password": "Password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01; GAP-05 | AI |  |  |  |  |
| TC-FR01-004 | D-04 | Domain | `name` chỉ gồm khoảng trắng | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "   ", "email": "d04.{{$timestamp}}@domain.com", "password": "Password123!", "confirm_password": "Password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 (diễn giải DG-02); GAP-05 | AI |  |  |  |  |
| TC-FR01-005 | D-05 | Domain | `name` sai kiểu (số) | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": 12345, "email": "d05.{{$timestamp}}@domain.com", "password": "Password123!", "confirm_password": "Password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); không được 5xx; response JSON | FR-01; spec 1.1 (`name` là chuỗi trong ví dụ); GAP-05 | AI |  |  |  |  |
| TC-FR01-006 | D-06 | Domain | Thiếu field `email` | — | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "password": "Password123!", "confirm_password": "Password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 ("phải cung cấp Email"); GAP-05 | AI |  |  |  |  |
| TC-FR01-007 | D-07 | Domain | Email thiếu ký tự `@` | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d07.{{$timestamp}}domain.com", "password": "Password123!", "confirm_password": "Password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 (định dạng `user@domain.com`); GAP-06 | AI |  |  |  |  |
| TC-FR01-008 | D-08 | Domain | Email thiếu phần tên trước `@` | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "@d08{{$timestamp}}.com", "password": "Password123!", "confirm_password": "Password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 (định dạng `user@domain.com`); GAP-06 | AI |  |  |  |  |
| TC-FR01-009 | D-09 | Domain | Email thiếu domain sau `@` | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d09.{{$timestamp}}@", "password": "Password123!", "confirm_password": "Password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 (định dạng `user@domain.com`); GAP-06 | AI |  |  |  |  |
| TC-FR01-010 | D-10 | Domain | Email chứa khoảng trắng | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d10 {{$timestamp}}@domain.com", "password": "Password123!", "confirm_password": "Password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 (định dạng `user@domain.com`); GAP-06 | AI |  |  |  |  |
| TC-FR01-011 | D-11 | Domain | Thiếu field `password` | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d11.{{$timestamp}}@domain.com", "confirm_password": "Password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 ("phải cung cấp Mật khẩu"); GAP-05 | AI |  |  |  |  |
| TC-FR01-012 | D-12 | Domain | Mật khẩu 7 ký tự (min − 1), đủ 4 loại ký tự | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d12.{{$timestamp}}@domain.com", "password": "Abc12!x", "confirm_password": "Abc12!x"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 (tối thiểu 8 ký tự); GAP-06 | AI |  |  |  |  |
| TC-FR01-013 | D-13 | Domain | Mật khẩu đúng 8 ký tự (min), đủ 4 loại ký tự | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d13.{{$timestamp}}@domain.com", "password": "Abcd12!x", "confirm_password": "Abcd12!x"}` | 200, `{"message": "User registered successfully", "id": <integer>}` | FR-01 (tối thiểu 8 ký tự); spec 1.1; GAP-08 | AI |  |  |  |  |
| TC-FR01-014 | D-14 | Domain | Mật khẩu 9 ký tự (min + 1), đủ 4 loại ký tự | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d14.{{$timestamp}}@domain.com", "password": "Abcd123!x", "confirm_password": "Abcd123!x"}` | 200, `{"message": "User registered successfully", "id": <integer>}` | FR-01; spec 1.1; GAP-08 | AI |  |  |  |  |
| TC-FR01-015 | D-15 | Domain | Mật khẩu thiếu chữ hoa | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d15.{{$timestamp}}@domain.com", "password": "abcd123!", "confirm_password": "abcd123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 (ít nhất 1 chữ hoa); GAP-06 | AI |  |  |  |  |
| TC-FR01-016 | D-16 | Domain | Mật khẩu thiếu chữ thường | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d16.{{$timestamp}}@domain.com", "password": "ABCD123!", "confirm_password": "ABCD123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 (ít nhất 1 chữ thường); GAP-06 | AI |  |  |  |  |
| TC-FR01-017 | D-17 | Domain | Mật khẩu thiếu chữ số | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d17.{{$timestamp}}@domain.com", "password": "Abcdefg!", "confirm_password": "Abcdefg!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 (ít nhất 1 chữ số); GAP-06 | AI |  |  |  |  |
| TC-FR01-018 | D-19 | Domain | Mật khẩu chỉ có ký tự đặc biệt ngoài tập (`#`) | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d19.{{$timestamp}}@domain.com", "password": "Abcd123#", "confirm_password": "Abcd123#"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 (diễn giải DG-01); GAP-06 | AI |  |  |  |  |
| TC-FR01-019 | D-20 | Domain | Mật khẩu có ký tự đặc biệt `@` (thuộc tập cho phép) | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d20.{{$timestamp}}@domain.com", "password": "Abcd123@", "confirm_password": "Abcd123@"}` | 200, `{"message": "User registered successfully", "id": <integer>}` | FR-01 (tập ký tự đặc biệt `@ $ ! % * ? &`); spec 1.1; GAP-08 | AI |  |  |  |  |
| TC-FR01-020 | D-21 | Domain | Mật khẩu có ký tự đặc biệt `$` (thuộc tập cho phép) | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d21.{{$timestamp}}@domain.com", "password": "Abcd123$", "confirm_password": "Abcd123$"}` | 200, `{"message": "User registered successfully", "id": <integer>}` | FR-01 (tập ký tự đặc biệt `@ $ ! % * ? &`); spec 1.1; GAP-08 | AI |  |  |  |  |
| TC-FR01-021 | D-22 | Domain | Mật khẩu có ký tự đặc biệt `!` (thuộc tập cho phép) | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d22.{{$timestamp}}@domain.com", "password": "Abcd123!", "confirm_password": "Abcd123!"}` | 200, `{"message": "User registered successfully", "id": <integer>}` | FR-01 (tập ký tự đặc biệt `@ $ ! % * ? &`); spec 1.1; GAP-08 | AI |  |  |  |  |
| TC-FR01-022 | D-23 | Domain | Mật khẩu có ký tự đặc biệt `%` (thuộc tập cho phép) | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d23.{{$timestamp}}@domain.com", "password": "Abcd123%", "confirm_password": "Abcd123%"}` | 200, `{"message": "User registered successfully", "id": <integer>}` | FR-01 (tập ký tự đặc biệt `@ $ ! % * ? &`); spec 1.1; GAP-08 | AI |  |  |  |  |
| TC-FR01-023 | D-24 | Domain | Mật khẩu có ký tự đặc biệt `*` (thuộc tập cho phép) | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d24.{{$timestamp}}@domain.com", "password": "Abcd123*", "confirm_password": "Abcd123*"}` | 200, `{"message": "User registered successfully", "id": <integer>}` | FR-01 (tập ký tự đặc biệt `@ $ ! % * ? &`); spec 1.1; GAP-08 | AI |  |  |  |  |
| TC-FR01-024 | D-25 | Domain | Mật khẩu có ký tự đặc biệt `?` (thuộc tập cho phép) | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d25.{{$timestamp}}@domain.com", "password": "Abcd123?", "confirm_password": "Abcd123?"}` | 200, `{"message": "User registered successfully", "id": <integer>}` | FR-01 (tập ký tự đặc biệt `@ $ ! % * ? &`); spec 1.1; GAP-08 | AI |  |  |  |  |
| TC-FR01-025 | D-26 | Domain | Mật khẩu có ký tự đặc biệt `&` (thuộc tập cho phép) | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d26.{{$timestamp}}@domain.com", "password": "Abcd123&", "confirm_password": "Abcd123&"}` | 200, `{"message": "User registered successfully", "id": <integer>}` | FR-01 (tập ký tự đặc biệt `@ $ ! % * ? &`); spec 1.1; GAP-08 | AI |  |  |  |  |
| TC-FR01-026 | D-27 | Domain | Thiếu field `confirm_password` | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d27.{{$timestamp}}@domain.com", "password": "Password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 ("phải có trường Xác nhận mật khẩu"); GAP-01; GAP-05 | AI |  |  |  |  |
| TC-FR01-027 | D-28 | Domain | `confirm_password` khác `password` | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d28.{{$timestamp}}@domain.com", "password": "Password123!", "confirm_password": "Password123?"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 ("từ chối nếu hai trường không khớp"); GAP-01; GAP-05 | AI |  |  |  |  |
| TC-FR01-028 | D-29 | Domain | `confirm_password` chỉ khác hoa thường | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d29.{{$timestamp}}@domain.com", "password": "Password123!", "confirm_password": "password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 ("hai trường không khớp"); GAP-01; GAP-05 | AI |  |  |  |  |
| TC-FR01-029 | D-30 | Domain | Body JSON sai cú pháp | — | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body (raw): `{"name": "Nguyen Van A", "email": ` | 400 (quy ước HTTP, tài liệu không nêu); không được 5xx | spec 1.1 (Body JSON); GAP-05 | AI |  |  |  |  |
| TC-FR01-030 | ST-03 | State | Đăng ký trùng email tài khoản mặc định | Tài khoản mặc định `test@eshop.com` (role user) đã tồn tại (README mục 1) | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "test@eshop.com", "password": "Password123!", "confirm_password": "Password123!"}` | 4xx — 409 hoặc 400 (quy ước HTTP, tài liệu không nêu); **không** 2xx, **không** 5xx; response JSON | FR-01 (email duy nhất); README mục 1; GAP-05 | AI |  |  |  |  |
| TC-FR01-031 | ST-04 | State | Đăng ký email trùng nhưng khác hoa thường (test quan sát) | 1. Sinh email `st04.<timestamp>@domain.com`, lưu vào `{{st04Email}}`<br>2. `POST /api/register` body cơ sở với email `{{st04Email}}` → 200<br>3. Pre-request: chuyển `{{st04Email}}` sang chữ hoa, lưu vào `{{st04EmailUpper}}` (ví dụ `ST04.<timestamp>@DOMAIN.COM`) | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với email `{{st04EmailUpper}}` | **Ghi nhận hành vi** (200 hoặc 4xx), không đặt kỳ vọng pass/fail cứng; chỉ yêu cầu **không** 5xx | FR-01 — không quy định (OPEN-01) | AI |  |  |  |  |
| TC-FR01-032 | ST-05 | State | Đăng ký bị từ chối thì không tạo tài khoản (login thất bại) | 1. Sinh email `st05.<timestamp>@domain.com`, lưu vào `{{st05Email}}`<br>2. `POST /api/register` với email `{{st05Email}}`, `password` = `confirm_password` = `abcd123!` (thiếu chữ hoa) → 400. Nếu bước này không trả 400 → **tiền điều kiện không đạt**, không kết luận test | `POST /api/login`<br>Header: `Content-Type: application/json`<br>Body: `{"email": "{{st05Email}}", "password": "abcd123!"}` | Không phải 200; không có `token` (401 theo quy ước HTTP, tài liệu không nêu) | FR-01 (mật khẩu mạnh); FR-02; spec 1.2 | AI |  |  |  |  |
| TC-FR01-033 | ST-06 | State | Email của lần đăng ký bị từ chối vẫn dùng được | 1. Sinh email `st06.<timestamp>@domain.com`, lưu vào `{{st06Email}}`<br>2. `POST /api/register` với email `{{st06Email}}`, `password` = `confirm_password` = `Abc12!x` (7 ký tự, dưới độ dài tối thiểu) → 400. Nếu bước này không trả 400 → **tiền điều kiện không đạt**, không kết luận test | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với email `{{st06Email}}` | 200, `{"message": "User registered successfully", "id": <integer>}` | FR-01 (email duy nhất chỉ áp dụng cho tài khoản đã tạo; mật khẩu tối thiểu 8 ký tự); spec 1.1; GAP-08 | AI |  |  |  |  |
| TC-FR01-034 | ST-07 | State | Hai lần đăng ký liên tiếp nhận `id` khác nhau | 1. `POST /api/register` body cơ sở với email `st07a.{{$timestamp}}@domain.com` → 200, lưu `id` | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với email `st07b.{{$timestamp}}@domain.com` | 200; `id` là số nguyên **khác** `id` ở bước 1 (quy ước HTTP, tài liệu không nêu — `id` định danh tài khoản) | spec 1.1 (`id` trong response) | AI |  |  |  |  |
| TC-FR01-035 | ST-08 | State | Tài khoản vừa đăng ký xuất hiện trong danh sách người dùng của admin | 1. Sinh email `st08.<timestamp>@domain.com`, lưu vào `{{st08Email}}`<br>2. `POST /api/register` body cơ sở với email `{{st08Email}}` → 200, lưu `id` vào `{{st08Id}}`<br>3. Admin `admin@eshop.com` (role admin) đã đăng nhập, token `{{adminToken}}` | `GET /api/admin/users`<br>Header: `Authorization: Bearer {{adminToken}}` | 200; danh sách có phần tử với `email` = `{{st08Email}}` và `id` = `{{st08Id}}`. Ghi chú: spec 6.1 không mô tả response — giả định response là mảng user, mỗi phần tử có `id`, `email` | FR-19 (admin xem danh sách người dùng); spec 6.1; FR-01 | AI |  |  |  |  |
| TC-FR01-036 | SE-01 | Security | Response đăng ký thành công không trả mật khẩu | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với email `se01.{{$timestamp}}@domain.com` | 200; body **không** có field `password`, `confirm_password`; chuỗi body **không** chứa `Password123!` | SEC-01; spec 1.1 | AI |  |  |  |  |
| TC-FR01-037 | SE-02 | Security | Đăng nhập tài khoản mới không trả mật khẩu gốc | 1. Sinh email `se02.<timestamp>@domain.com`, lưu `{{se02Email}}`<br>2. `POST /api/register` body cơ sở, email `{{se02Email}}`, `password` = `confirm_password` = `Se02Plain!9` → 200 | `POST /api/login`<br>Header: `Content-Type: application/json`<br>Body: `{"email": "{{se02Email}}", "password": "Se02Plain!9"}` | 200; có `token`; chuỗi body **không** chứa `Se02Plain!9`; nếu `user` có field `password` thì giá trị **khác** `Se02Plain!9` (spec 1.2 không liệt kê field của `user`) | SEC-01; FR-02; spec 1.2 | AI |  |  |  |  |
| TC-FR01-038 | SE-03 | Security | Danh sách người dùng của admin không chứa mật khẩu gốc của tài khoản mới | 1. Sinh email `se03.<timestamp>@domain.com`, lưu `{{se03Email}}`<br>2. `POST /api/register` body cơ sở, email `{{se03Email}}`, `password` = `confirm_password` = `Se03Plain!9` → 200<br>3. Admin `admin@eshop.com` (role admin) đã đăng nhập, token `{{adminToken}}` | `GET /api/admin/users`<br>Header: `Authorization: Bearer {{adminToken}}` | 200; chuỗi body **không** chứa `Se03Plain!9`. Ghi chú: spec 6.1 không mô tả response | SEC-01; FR-19; spec 6.1 | AI |  |  |  |  |
| TC-FR01-039 | SE-04 | Security | SQL injection dạng tautology trong `email` | — | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với `"email": "' OR '1'='1"` | 400 (email sai định dạng — quy ước HTTP, tài liệu không nêu); **không** 2xx, **không** 5xx; response JSON, không chứa thông báo lỗi SQL. Ghi chú: test này kiểm **lớp validate định dạng email** — payload bị chặn trước khi tới CSDL nên kết quả Pass **không chứng minh** SEC-05 | SEC-05; FR-01 (định dạng email); GAP-05 | AI |  |  |  |  |
| TC-FR01-040 | SE-05 | Security | Email đúng định dạng chứa dấu nháy đơn đi tới truy vấn CSDL | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với `"email": "se05'{{$timestamp}}@domain.com"` | 200 (dấu `'` hợp lệ trong phần local của email) **hoặc** 400 (bị lớp validate từ chối — quy ước HTTP, tài liệu không nêu); **không** 5xx; response JSON, không chứa thông báo lỗi SQL. Nếu nối chuỗi, dấu `'` làm vỡ cú pháp truy vấn kiểm tra trùng / insert → 5xx | SEC-05; FR-01 (định dạng email); GAP-05 | AI |  |  |  |  |
| TC-FR01-041 | SE-06 | Security | Payload SQL (không phá hủy) trong `name` được lưu như dữ liệu | 1. Sinh email `se06.<timestamp>@domain.com`, lưu `{{se06Email}}`<br>2. Admin `admin@eshop.com` (role admin) đã đăng nhập, token `{{adminToken}}` | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với email `{{se06Email}}` và `"name": "O'Brien'); --"` | 200, `{"message": "User registered successfully", "id": <integer>}` (README chỉ yêu cầu `name` bắt buộc, không giới hạn ký tự); **không** 5xx (nếu nối chuỗi, payload làm vỡ cú pháp truy vấn insert → 5xx).<br>**Kiểm tra sau:** `GET /api/admin/users` với `{{adminToken}}` → 200, có phần tử `email` = `{{se06Email}}`, `name` = `O'Brien'); --` nguyên văn (giả định spec 6.1 trả mảng user có `email`, `name`) | SEC-05; FR-01; FR-19; spec 6.1 | AI |  |  |  |  |
| TC-FR01-042 | SE-07 | Security | Payload SQL trong `password` được xử lý như dữ liệu | 1. Sinh email `se07.<timestamp>@domain.com`, lưu `{{se07Email}}` | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "{{se07Email}}", "password": "Abcd123!'OR'1'='1", "confirm_password": "Abcd123!'OR'1'='1"}` | 200 (mật khẩu thỏa đủ điều kiện README: ≥ 8 ký tự, có hoa, thường, số, `!`; các ký tự `'`, `=` ngoài tập được phép theo diễn giải DG-03); **không** 5xx.<br>**Kiểm tra sau:** `POST /api/login` với `{{se07Email}}` và đúng mật khẩu trên → 200, có `token` | SEC-05; FR-01 (mật khẩu mạnh, diễn giải DG-03); FR-02 | AI |  |  |  |  |
| TC-FR01-043 | SE-08 | Security | Gửi `role: admin` khi đăng ký không tạo được tài khoản admin | 1. Sinh email `se08.<timestamp>@domain.com`, lưu `{{se08Email}}` | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với email `{{se08Email}}` và thêm `"role": "admin"` | 200 (field `role` ngoài spec bị bỏ qua — GAP-07) **hoặc** 400 (từ chối field thừa); **không** 5xx.<br>**Kiểm tra sau (nếu 200):** 1. `POST /api/login` với `{{se08Email}}` / `Password123!` → 200, lưu token vào `{{se08Token}}`; 2. `GET /api/admin/users` với `Authorization: Bearer {{se08Token}}` → 403 (quy ước HTTP, tài liệu không nêu), **không** 200 | GAP-07 (theo spec, README không quy định); SEC-03; FR-04 (gián tiếp); spec 1.1, 1.2, 6.1 | AI |  |  |  |  |
| TC-FR01-044 | SE-09 | Security | Response lỗi không lặp lại mật khẩu đã gửi | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với email `se09.{{$timestamp}}@domain.com`, `"password": "se09plain!9"`, `"confirm_password": "se09plain!9"` (thiếu chữ hoa) | 400 (quy ước HTTP, tài liệu không nêu); response JSON; chuỗi body **không** chứa `se09plain!9`; spec không quy định body lỗi. Status 400 là điều kiện để kiểm phần body lỗi: nếu không trả 400 → **tiền điều kiện không đạt**, không kết luận phần SEC-01 (việc chấp nhận mật khẩu thiếu chữ hoa đã được kiểm ở TC-FR01-015) | SEC-01; FR-01 (mật khẩu mạnh); GAP-05 | AI |  |  |  |  |
| TC-FR01-045 | SE-10 | Security | Payload script trong `name` được nhận và lưu nguyên văn (SEC-04 một phần) | 1. Sinh email `se10.<timestamp>@domain.com`, lưu `{{se10Email}}`<br>2. Admin `admin@eshop.com` (role admin) đã đăng nhập, token `{{adminToken}}` | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với email `{{se10Email}}` và `"name": "<script>alert('xss')</script>"` | 200; **không** 5xx.<br>**Kiểm tra sau:** `GET /api/admin/users` với `{{adminToken}}` → 200, `Content-Type` chứa `application/json` (không phải `text/html`); phần tử `email` = `{{se10Email}}` có `name` là chuỗi payload nguyên văn. Việc escape khi hiển thị thuộc UI, không kiểm ở mức API | SEC-04 (một phần); FR-01; FR-19; spec 6.1 | AI |  |  |  |  |
| TC-FR01-046 | SC-02 (+SC-01) | Schema | Đăng ký thành công: `Content-Type` JSON và body đúng schema `REGISTER_200` | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với email `sc02.{{$timestamp}}@domain.com` | 200; header `Content-Type` chứa `application/json`; body khớp `REGISTER_200`: đúng 2 field `message` (= `User registered successfully`) và `id` (integer, không phải chuỗi); không có field khác | spec 1.1 (liệt kê đủ field → `additionalProperties: false`); GAP-08 | AI |  |  |  |  |
| TC-FR01-047 | SC-03 (+D-18) | Schema | Mật khẩu thiếu ký tự đặc biệt bị từ chối, response lỗi là JSON | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với email `sc03.{{$timestamp}}@domain.com`, `password` = `confirm_password` = `Abcd1234` (thiếu ký tự đặc biệt) | 400 (quy ước HTTP, tài liệu không nêu); không được 2xx hay 5xx; `Content-Type` chứa `application/json`; body parse được thành JSON; spec không quy định body lỗi | FR-01 (ít nhất 1 ký tự đặc biệt); GAP-05; GAP-06 | AI |  |  |  |  |
| TC-FR01-048 | SC-04 (+ST-02) | Schema | Đăng ký lại email vừa đăng ký bị từ chối, response lỗi là JSON | 1. Sinh email `sc04.<timestamp>@domain.com`, lưu `{{sc04Email}}`<br>2. `POST /api/register` body cơ sở với email `{{sc04Email}}` → 200 | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van B", "email": "{{sc04Email}}", "password": "Password456!", "confirm_password": "Password456!"}` | 4xx — 409 hoặc 400 (quy ước HTTP, tài liệu không nêu); **không** 2xx, **không** 5xx; `Content-Type` chứa `application/json`; body parse được thành JSON; spec không quy định body lỗi | FR-01 (email duy nhất); GAP-05 | AI |  |  |  |  |
| TC-FR01-049 | SC-05 (+ST-01) | Schema | Tài khoản vừa đăng ký đăng nhập được, response đúng schema `LOGIN_200` | 1. Sinh email `sc05.<timestamp>@domain.com`, lưu `{{sc05Email}}`<br>2. `POST /api/register` body cơ sở với email `{{sc05Email}}` → 200 | `POST /api/login`<br>Header: `Content-Type: application/json`<br>Body: `{"email": "{{sc05Email}}", "password": "Password123!"}` | 200; `Content-Type` chứa `application/json`; body khớp `LOGIN_200`: `token` là chuỗi khuôn JWT, `user` là object (field bên trong `user` spec không nêu → không kiểm; việc lộ mật khẩu gốc ở login do TC-FR01-037 kiểm) | FR-01; FR-02 (đăng nhập thành công trả JWT); spec 1.2 | AI |  |  |  |  |
| TC-FR01-050 | SC-06 | Schema | Danh sách người dùng của admin đúng schema `ADMIN_USERS_200` (giả định) | 1. Sinh email `sc06.<timestamp>@domain.com`, lưu `{{sc06Email}}`<br>2. `POST /api/register` body cơ sở với email `{{sc06Email}}` → 200<br>3. Admin `admin@eshop.com` (role admin) đã đăng nhập, token `{{adminToken}}` | `GET /api/admin/users`<br>Header: `Authorization: Bearer {{adminToken}}` | 200; `Content-Type` chứa `application/json`; body khớp `ADMIN_USERS_200`: mảng, **mọi** phần tử có `id` (integer), `email` (string) và **không** có field `password`. Ghi chú: spec 6.1 không mô tả response — schema là giả định | FR-19; spec 6.1; SEC-01 | AI |  |  |  |  |

## 2. Test bị gộp / loại trùng

Nguyên tắc: chỉ gộp khi hai test gửi **cùng request** (cùng chuỗi bước) và một test có oracle **bao trùm** test kia; test còn lại giữ ID tạm của test mạnh hơn và nhận thêm assertion của test bị gộp. Các test cùng request nhưng kiểm **tín hiệu lỗi khác nhau** thì giữ cả hai (bảng dưới, phần "Giữ riêng").

| ID tạm bị loại | Gộp vào | Lý do |
| --- | --- | --- |
| SC-01 | SC-02 → TC-FR01-046 | Cùng request đăng ký hợp lệ; kiểm `Content-Type` JSON là một phần của kiểm schema response thành công |
| D-18 | SC-03 → TC-FR01-047 | Cùng mật khẩu `Abcd1234` (thiếu ký tự đặc biệt); D-18 kỳ vọng 400 + JSON, SC-03 kỳ vọng 400 + `Content-Type` JSON + parse JSON → SC-03 bao trùm. Bỏ ghi chú "tiền điều kiện không đạt … D-18" của SC-03 vì nay chính nó là test của lớp P9 |
| ST-02 | SC-04 → TC-FR01-048 | Cùng chuỗi "đăng ký → đăng ký lại cùng email"; SC-04 thêm `Content-Type`. Request lấy theo ST-02 (khác `name`, `password` so với lần đầu — chỉ trùng email) |
| ST-01 | SC-05 → TC-FR01-049 | Cùng chuỗi "đăng ký → đăng nhập"; ST-01 kỳ vọng 200 + `token` + `user`, SC-05 kiểm thêm `Content-Type`, khuôn JWT, `user` là object → SC-05 bao trùm |

Giữ riêng (cùng request nhưng oracle khác):

| Test | Test cùng request | Lý do giữ |
| --- | --- | --- |
| TC-FR01-001 (D-01) | TC-FR01-046 (SC-02), TC-FR01-036 (SE-01) | D-01 kiểm chức năng (200 + giá trị), SE-01 kiểm không lộ mật khẩu, SC-02 kiểm schema chặt (`additionalProperties: false`). Nếu server thêm một field vô hại: D-01, SE-01 Pass, SC-02 Fail — ba tín hiệu khác nhau |
| TC-FR01-015 (D-15) | TC-FR01-044 (SE-09) | Cùng lớp thiếu chữ hoa nhưng khác mật khẩu; SE-09 kiểm body lỗi không lặp lại mật khẩu |
| TC-FR01-049 (SC-05) | TC-FR01-037 (SE-02) | SC-05 kiểm cấu trúc login; SE-02 kiểm không trả mật khẩu gốc (mật khẩu riêng `Se02Plain!9`) |
| TC-FR01-035 (ST-08) | TC-FR01-038 (SE-03), TC-FR01-050 (SC-06) | Cùng `GET /api/admin/users`: ST-08 chỉ kiểm tài khoản mới có trong danh sách với đúng `id` / `email`; SE-03 kiểm không chứa giá trị mật khẩu gốc; SC-06 kiểm schema của **mọi** phần tử, gồm ràng buộc không có field `password` (FR-19) — assertion "không có field mật khẩu" của ST-08 đã bỏ vì SC-06 bao trùm |

## 3. Kiểm quota

Quota tính cho cả FR (một lần chạy), không nhân theo endpoint.

| Nhóm | Quota | Thực tế | Chênh | Lý do nếu thiếu / chuyển sang nhóm |
| --- | --- | --- | --- | --- |
| Domain | 14 | 29 (TC-FR01-001 → 029) | +15 | 30 test giai đoạn 2, D-18 gộp vào SC-03. Vượt vì 5 điều kiện mật khẩu tách riêng, biên độ dài 7/8/9, 7 ký tự đặc biệt hợp lệ, trường `confirm_password` (GAP-01) |
| State / nghiệp vụ | 6 | 6 (TC-FR01-030 → 035) | 0 | 8 test giai đoạn 3, ST-01 và ST-02 gộp vào nhóm Schema (SC-05, SC-04). TC-FR01-031 (ST-04) là test quan sát OPEN-01 |
| Security | 10 | 10 (TC-FR01-036 → 045) | 0 | — |
| Schema | 5 | 5 (TC-FR01-046 → 050) | 0 | 6 test giai đoạn 5, SC-01 gộp vào SC-02. TC-FR01-050 phụ thuộc giả định GĐ-6.1 |
| **Tổng** | **35** | **50** | **+15** | — |

FR-01 chỉ có một endpoint chính nên không lập bảng phân bổ theo endpoint.

## Ghi chú cho giai đoạn trước

- `01_analysis.md` (đã duyệt) chưa có DG-03 và giả định GĐ-6.1; cả hai được tổng hợp ở mục 0 của file này.
- Tên biến email (`{{st04Email}}`, `{{sc04Email}}`…) giữ theo ID tạm để truy vết về file giai đoạn; khi export (giai đoạn 7) có thể giữ nguyên.

## Phản hồi người duyệt

### Lượt 1 — 2026-12-08 08:30

> Sửa:
> 1. TC-FR01-036: bỏ "FR-19" khỏi Nguồn yêu cầu (FR-19 chỉ áp dụng danh sách admin), giữ SEC-01. TC-FR01-046: bỏ "SEC-01 (không field thừa như password)" — additionalProperties: false căn cứ spec 1.1.
> 2. TC-FR01-035: bỏ assertion "phần tử đó không có field mật khẩu" (bị TC-FR01-050 bao trùm trên cùng request); chỉ giữ kiểm tài khoản mới có trong danh sách với đúng id/email. Cập nhật mục 2 "Giữ riêng" cho khớp.

Thay đổi đã áp dụng:
- TC-FR01-036: Nguồn yêu cầu còn `SEC-01; spec 1.1`.
- TC-FR01-046: Nguồn yêu cầu đổi thành `spec 1.1 (liệt kê đủ field → additionalProperties: false); GAP-08`.
- TC-FR01-035: bỏ assertion không có field mật khẩu; Nguồn yêu cầu đổi `FR-19 (admin xem danh sách người dùng)` (bỏ phần "không lộ mật khẩu").
- Mục 2 "Giữ riêng": dòng TC-FR01-035 cập nhật — ST-08 chỉ kiểm có mặt với đúng `id` / `email`; ràng buộc không có `password` do TC-FR01-050 bao trùm.

### Lượt 2 — 2026-12-08 08:33

> Duyệt

Thay đổi đã áp dụng: không có. Giai đoạn 6 đã duyệt; file không sửa thêm. Skill dừng ở đây, chờ người dùng audit (`hw06/testcases/audited/FR01_audited.md`) và gọi `/api-test-generator export FR-01`.
