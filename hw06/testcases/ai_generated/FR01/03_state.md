# FR01 — POST /api/register — Giai đoạn 3: State / nghiệp vụ

| Mục | Giá trị |
| --- | --- |
| Endpoint | `POST /api/register` (kiểm tra sau bằng `POST /api/login` — spec 1.2, `GET /api/admin/users` — spec 6.1) |
| FR | FR-01 |
| Nguồn đọc | `api_specification.md` mục 1.1, 1.2, 6.1; `README.md` mục 1 (tài khoản mặc định), FR-01, FR-02, FR-19 |
| Cơ sở | `01_analysis.md` (đã duyệt 2026-12-07 23:58) — GAP-05, GAP-08, OPEN-01; `02_domain.md` (đã duyệt 2026-12-08 00:06) — body cơ sở và quy ước email |
| Trạng thái | Đã duyệt (2026-12-08 00:13) |

Quy ước chung (giữ như giai đoạn 2):
- **Body cơ sở hợp lệ:** `{"name": "Nguyen Van A", "email": "<email>", "password": "Password123!", "confirm_password": "Password123!"}`; header `Content-Type: application/json`.
- **Email cho test nhiều bước:** sinh **một lần** ở bước 1 theo khuôn `st<NN>.<timestamp>@domain.com` và lưu vào biến `{{stNNEmail}}` (ví dụ `{{st02Email}}`); mọi bước sau dùng biến này, **không** viết lại `{{$timestamp}}` (giá trị `$timestamp` được tính lại ở mỗi request nên có thể lệch giây giữa các bước).
- **Email cho test một bước:** dùng trực tiếp `st<NN>.{{$timestamp}}@domain.com`.
- **Chuỗi bước** nằm trong cột Tiền điều kiện; cột Request là request được đánh giá chính.
- **Tiền điều kiện không đạt:** nếu một bước chuẩn bị không trả đúng status ghi trong Tiền điều kiện thì ghi kết quả là "tiền điều kiện không đạt", không kết luận Pass/Fail cho test.
- **Login trong kiểm tra sau:** chỉ đăng nhập bằng mật khẩu đúng trên tài khoản vừa tạo, hoặc vào email chưa từng tồn tại, để không kích hoạt cơ chế khóa tài khoản của FR-02.
- **Kỳ vọng lỗi:** spec không quy định body lỗi (GAP-05) → chỉ kiểm tra status và response là JSON.

## 1. Bảng test case

| ID | Nhóm kỹ thuật | Tiêu đề | Tiền điều kiện | Request (method, endpoint, header, body) | Kết quả mong đợi (status, body/schema) | Nguồn yêu cầu | Nguồn gốc | Nhãn audit | Lý do audit | Kết quả chạy | Bug ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ST-01 | State | Tài khoản vừa đăng ký đăng nhập được | 1. Sinh email `st01.<timestamp>@domain.com`, lưu vào `{{st01Email}}`<br>2. `POST /api/register` body cơ sở với email `{{st01Email}}` → 200 | `POST /api/login`<br>Header: `Content-Type: application/json`<br>Body: `{"email": "{{st01Email}}", "password": "Password123!"}` | 200; body có `token` (chuỗi JWT) và `user` (spec 1.2) | FR-01; FR-02 (đăng nhập thành công trả JWT); spec 1.2 | AI | | | | |
| ST-02 | State | Đăng ký lại email vừa đăng ký | 1. Sinh email `st02.<timestamp>@domain.com`, lưu vào `{{st02Email}}`<br>2. `POST /api/register` body cơ sở với email `{{st02Email}}` → 200 | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van B", "email": "{{st02Email}}", "password": "Password456!", "confirm_password": "Password456!"}` | 4xx — 409 hoặc 400 (quy ước HTTP, tài liệu không nêu); **không** 2xx, **không** 5xx; response JSON; spec không quy định body lỗi | FR-01 (email duy nhất); GAP-05 | AI | | | | |
| ST-03 | State | Đăng ký trùng email tài khoản mặc định | Tài khoản mặc định `test@eshop.com` (role user) đã tồn tại (README mục 1) | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "test@eshop.com", "password": "Password123!", "confirm_password": "Password123!"}` | 4xx — 409 hoặc 400 (quy ước HTTP, tài liệu không nêu); **không** 2xx, **không** 5xx; response JSON | FR-01 (email duy nhất); README mục 1; GAP-05 | AI | | | | |
| ST-04 | State | Đăng ký email trùng nhưng khác hoa thường (test quan sát) | 1. Sinh email `st04.<timestamp>@domain.com`, lưu vào `{{st04Email}}`<br>2. `POST /api/register` body cơ sở với email `{{st04Email}}` → 200<br>3. Pre-request: chuyển `{{st04Email}}` sang chữ hoa, lưu vào `{{st04EmailUpper}}` (ví dụ `ST04.<timestamp>@DOMAIN.COM`) | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với email `{{st04EmailUpper}}` | **Ghi nhận hành vi** (200 hoặc 4xx), không đặt kỳ vọng pass/fail cứng; chỉ yêu cầu **không** 5xx | FR-01 — không quy định (OPEN-01) | AI | | | | |
| ST-05 | State | Đăng ký bị từ chối thì không tạo tài khoản (login thất bại) | 1. Sinh email `st05.<timestamp>@domain.com`, lưu vào `{{st05Email}}`<br>2. `POST /api/register` với email `{{st05Email}}`, `password` = `confirm_password` = `abcd123!` (thiếu chữ hoa) → 400. Nếu bước này không trả 400 → **tiền điều kiện không đạt**, không kết luận test | `POST /api/login`<br>Header: `Content-Type: application/json`<br>Body: `{"email": "{{st05Email}}", "password": "abcd123!"}` | Không phải 200; không có `token` (401 theo quy ước HTTP, tài liệu không nêu) | FR-01 (mật khẩu mạnh); FR-02; spec 1.2 | AI | | | | |
| ST-06 | State | Email của lần đăng ký bị từ chối vẫn dùng được | 1. Sinh email `st06.<timestamp>@domain.com`, lưu vào `{{st06Email}}`<br>2. `POST /api/register` với email `{{st06Email}}`, `password` = `confirm_password` = `Abc12!x` (7 ký tự, dưới độ dài tối thiểu) → 400. Nếu bước này không trả 400 → **tiền điều kiện không đạt**, không kết luận test | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với email `{{st06Email}}` | 200, `{"message": "User registered successfully", "id": <integer>}` | FR-01 (email duy nhất chỉ áp dụng cho tài khoản đã tạo; mật khẩu tối thiểu 8 ký tự); spec 1.1; GAP-08 | AI | | | | |
| ST-07 | State | Hai lần đăng ký liên tiếp nhận `id` khác nhau | 1. `POST /api/register` body cơ sở với email `st07a.{{$timestamp}}@domain.com` → 200, lưu `id` | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với email `st07b.{{$timestamp}}@domain.com` | 200; `id` là số nguyên **khác** `id` ở bước 1 (quy ước HTTP, tài liệu không nêu — `id` định danh tài khoản) | spec 1.1 (`id` trong response) | AI | | | | |
| ST-08 | State | Tài khoản vừa đăng ký xuất hiện trong danh sách người dùng của admin | 1. Sinh email `st08.<timestamp>@domain.com`, lưu vào `{{st08Email}}`<br>2. `POST /api/register` body cơ sở với email `{{st08Email}}` → 200, lưu `id` vào `{{st08Id}}`<br>3. Admin `admin@eshop.com` (role admin) đã đăng nhập, token `{{adminToken}}` | `GET /api/admin/users`<br>Header: `Authorization: Bearer {{adminToken}}` | 200; danh sách có phần tử với `email` = `{{st08Email}}` và `id` = `{{st08Id}}`; phần tử đó **không** có field mật khẩu. Ghi chú: spec 6.1 không mô tả response — giả định response là mảng user, mỗi phần tử có `id`, `email` | FR-19 (admin xem danh sách, không lộ mật khẩu); spec 6.1; FR-01 | AI | | | | |

## 2. Kiểm quota nhóm State / nghiệp vụ

| Quota | Thực tế | Ghi chú |
| --- | --- | --- |
| 6 | 8 | Đủ quota. ST-04 là test quan sát cho OPEN-01 (không có kỳ vọng cứng); nếu bỏ ST-04 vẫn còn 7. ST-08 có phần chồng với SEC-01 (không lộ mật khẩu) — giai đoạn 4 sẽ ghi nhận để giai đoạn 6 xử lý trùng. |

## Ghi chú cho giai đoạn trước

(Không có.)

## Phản hồi người duyệt

### Lượt 1 — 2026-12-08 00:11

> Sửa:
> 1. Các test nhiều bước (ST-01, 02, 04, 05, 06, 08): ở bước 1 sinh email một lần và lưu vào biến (vd `{{st02Email}}`), các bước sau dùng biến đó thay vì viết lại `{{$timestamp}}` (vì $timestamp tính lại mỗi request → có thể lệch giây). ST-04: bước 2 dùng email đã lưu chuyển sang chữ hoa trong pre-request.
> 2. ST-06: đổi lý do từ chối ở bước 1 sang mật khẩu yếu (vd `Abc12!x`) để không phụ thuộc GAP-01. ST-05, ST-06: ghi rõ nếu bước 1 không trả 400 thì là "tiền điều kiện không đạt", không kết luận test.
> 3. ST-08: ghi chú "spec 6.1 không mô tả response — giả định mảng user có `id`, `email`".

Thay đổi đã áp dụng:
- Quy ước chung: thêm quy tắc sinh email một lần và lưu biến `{{stNNEmail}}` cho test nhiều bước; thêm quy tắc "tiền điều kiện không đạt".
- ST-01, ST-02, ST-04, ST-05, ST-06, ST-08: bước đầu sinh email và lưu vào `{{st01Email}}`, `{{st02Email}}`, `{{st04Email}}`, `{{st05Email}}`, `{{st06Email}}`, `{{st08Email}}`; các bước sau và request chính dùng biến đó. ST-08 lưu thêm `{{st08Id}}`.
- ST-04: thêm bước pre-request chuyển `{{st04Email}}` sang chữ hoa, lưu `{{st04EmailUpper}}`; request chính dùng biến này.
- ST-06: bước 1 đổi sang mật khẩu yếu `Abc12!x` (7 ký tự); bỏ GAP-01 khỏi Nguồn yêu cầu, thêm "mật khẩu tối thiểu 8 ký tự". Dòng Cơ sở không còn nhắc GAP-01.
- ST-05, ST-06: ghi rõ bước 1 không trả 400 → tiền điều kiện không đạt, không kết luận test.
- ST-08: thêm ghi chú spec 6.1 không mô tả response, giả định mảng user có `id`, `email`.
- ST-03, ST-07 không đổi (ST-03 một bước; ST-07 dùng hai email khác nhau nên không cần dùng lại biến).

### Lượt 2 — 2026-12-08 00:13

> Duyệt

Thay đổi đã áp dụng: không có. Giai đoạn 3 đã duyệt; file không sửa thêm.
