# FR01 — POST /api/register — Giai đoạn 4: Security

| Mục | Giá trị |
| --- | --- |
| Endpoint | `POST /api/register` (kiểm tra sau bằng `POST /api/login` — spec 1.2, `GET /api/admin/users` — spec 6.1) |
| FR | FR-01 |
| Nguồn đọc | `api_specification.md` mục 1.1, 1.2, 6.1; `README.md` FR-01, FR-02, FR-04, FR-19, bảng SEC-01 → SEC-07 |
| Cơ sở | `01_analysis.md` (đã duyệt 2026-12-07 23:58) — mục 3 (FR/SEC), GAP-05, GAP-07; quy ước email/biến và "tiền điều kiện không đạt" của `03_state.md` (đã duyệt 2026-12-08 00:13) |
| Trạng thái | Đã duyệt (2026-12-08 00:22) |

Quy ước chung (giữ như giai đoạn 2–3):
- **Body cơ sở hợp lệ:** `{"name": "Nguyen Van A", "email": "<email>", "password": "Password123!", "confirm_password": "Password123!"}`; header `Content-Type: application/json`.
- **Email:** test một bước dùng `se<NN>.{{$timestamp}}@domain.com`; test nhiều bước sinh email một lần, lưu `{{seNNEmail}}`, các bước sau dùng biến.
- **Tiền điều kiện không đạt:** bước chuẩn bị không trả đúng status ghi trong Tiền điều kiện → ghi "tiền điều kiện không đạt", không kết luận test.
- **Login:** chỉ đăng nhập trên tài khoản vừa tạo trong chính test; không đăng nhập sai trên `admin@eshop.com` / `test@eshop.com` (tránh khóa tài khoản, FR-02).
- **Kỳ vọng lỗi:** spec không quy định body lỗi (GAP-05) → chỉ kiểm tra status và response là JSON.
- **"Không 5xx" cho payload tấn công:** lỗi server khi gặp payload SQL là dấu hiệu truy vấn nối chuỗi; kỳ vọng không 5xx và body không chứa thông báo lỗi SQL (quy ước HTTP, tài liệu không nêu).

## 1. Áp dụng SEC

| SEC | Áp dụng? | Lý do |
| --- | --- | --- |
| SEC-01 | **Có** (gián tiếp) | Endpoint ghi mật khẩu. Qua API không đọc được CSDL, nên kiểm tra: response đăng ký/đăng nhập/danh sách admin không trả mật khẩu gốc; response lỗi không lặp lại mật khẩu. Không kết luận được cách băm |
| SEC-02 | Không | Đăng ký là API công khai (spec 1.1 không có header `Authorization`) |
| SEC-03 | **Có** (kiểm tra sau) | Không phải API admin, nhưng tài khoản tạo qua đăng ký phải **không** dùng được API admin — dùng làm oracle cho SE-08 (leo thang quyền qua field `role`) |
| SEC-04 | **Một phần** | `name` được lưu và hiển thị lại (hồ sơ, danh sách admin). Ở mức API chỉ kiểm tra payload được nhận và lưu nguyên văn, không gây lỗi; việc escape thuộc UI, không kiểm ở đây |
| SEC-05 | **Có** | `name`, `email`, `password` đi vào truy vấn CSDL (kiểm tra trùng email, insert) |
| SEC-06 | Không trực tiếp | SEC-06 nói về API cập nhật hồ sơ; rủi ro tương tự khi đăng ký (gửi `role`) được kiểm theo **GAP-07** (field ngoài spec bị bỏ qua, role mặc định user) |
| SEC-07 | Không | OTP đặt lại mật khẩu, không liên quan đăng ký |

## 2. Bảng test case

| ID | Nhóm kỹ thuật | Tiêu đề | Tiền điều kiện | Request (method, endpoint, header, body) | Kết quả mong đợi (status, body/schema) | Nguồn yêu cầu | Nguồn gốc | Nhãn audit | Lý do audit | Kết quả chạy | Bug ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SE-01 | Security | Response đăng ký thành công không trả mật khẩu | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với email `se01.{{$timestamp}}@domain.com` | 200; body **không** có field `password`, `confirm_password`; chuỗi body **không** chứa `Password123!` | SEC-01; FR-19 (không lộ mật khẩu); spec 1.1 | AI | | | | |
| SE-02 | Security | Đăng nhập tài khoản mới không trả mật khẩu gốc | 1. Sinh email `se02.<timestamp>@domain.com`, lưu `{{se02Email}}`<br>2. `POST /api/register` body cơ sở, email `{{se02Email}}`, `password` = `confirm_password` = `Se02Plain!9` → 200 | `POST /api/login`<br>Header: `Content-Type: application/json`<br>Body: `{"email": "{{se02Email}}", "password": "Se02Plain!9"}` | 200; có `token`; chuỗi body **không** chứa `Se02Plain!9`; nếu `user` có field `password` thì giá trị **khác** `Se02Plain!9` (spec 1.2 không liệt kê field của `user`) | SEC-01; FR-02; spec 1.2 | AI | | | | |
| SE-03 | Security | Danh sách người dùng của admin không chứa mật khẩu gốc của tài khoản mới | 1. Sinh email `se03.<timestamp>@domain.com`, lưu `{{se03Email}}`<br>2. `POST /api/register` body cơ sở, email `{{se03Email}}`, `password` = `confirm_password` = `Se03Plain!9` → 200<br>3. Admin `admin@eshop.com` (role admin) đã đăng nhập, token `{{adminToken}}` | `GET /api/admin/users`<br>Header: `Authorization: Bearer {{adminToken}}` | 200; chuỗi body **không** chứa `Se03Plain!9`. Ghi chú: spec 6.1 không mô tả response | SEC-01; FR-19; spec 6.1 | AI | | | | |
| SE-04 | Security | SQL injection dạng tautology trong `email` | — | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với `"email": "' OR '1'='1"` | 400 (email sai định dạng — quy ước HTTP, tài liệu không nêu); **không** 2xx, **không** 5xx; response JSON, không chứa thông báo lỗi SQL. Ghi chú: test này kiểm **lớp validate định dạng email** — payload bị chặn trước khi tới CSDL nên kết quả Pass **không chứng minh** SEC-05 | SEC-05; FR-01 (định dạng email); GAP-05 | AI | | | | |
| SE-05 | Security | Email đúng định dạng chứa dấu nháy đơn đi tới truy vấn CSDL | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với `"email": "se05'{{$timestamp}}@domain.com"` | 200 (dấu `'` hợp lệ trong phần local của email) **hoặc** 400 (bị lớp validate từ chối — quy ước HTTP, tài liệu không nêu); **không** 5xx; response JSON, không chứa thông báo lỗi SQL. Nếu nối chuỗi, dấu `'` làm vỡ cú pháp truy vấn kiểm tra trùng / insert → 5xx | SEC-05; FR-01 (định dạng email); GAP-05 | AI | | | | |
| SE-06 | Security | Payload SQL (không phá hủy) trong `name` được lưu như dữ liệu | 1. Sinh email `se06.<timestamp>@domain.com`, lưu `{{se06Email}}`<br>2. Admin `admin@eshop.com` (role admin) đã đăng nhập, token `{{adminToken}}` | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với email `{{se06Email}}` và `"name": "O'Brien'); --"` | 200, `{"message": "User registered successfully", "id": <integer>}` (README chỉ yêu cầu `name` bắt buộc, không giới hạn ký tự); **không** 5xx (nếu nối chuỗi, payload làm vỡ cú pháp truy vấn insert → 5xx).<br>**Kiểm tra sau:** `GET /api/admin/users` với `{{adminToken}}` → 200, có phần tử `email` = `{{se06Email}}`, `name` = `O'Brien'); --` nguyên văn (giả định spec 6.1 trả mảng user có `email`, `name`) | SEC-05; FR-01; FR-19; spec 6.1 | AI | | | | |
| SE-07 | Security | Payload SQL trong `password` được xử lý như dữ liệu | 1. Sinh email `se07.<timestamp>@domain.com`, lưu `{{se07Email}}` | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "{{se07Email}}", "password": "Abcd123!'OR'1'='1", "confirm_password": "Abcd123!'OR'1'='1"}` | 200 (mật khẩu thỏa đủ điều kiện README: ≥ 8 ký tự, có hoa, thường, số, `!`; các ký tự `'`, `=` ngoài tập được phép theo diễn giải DG-03); **không** 5xx.<br>**Kiểm tra sau:** `POST /api/login` với `{{se07Email}}` và đúng mật khẩu trên → 200, có `token` | SEC-05; FR-01 (mật khẩu mạnh, diễn giải DG-03); FR-02 | AI | | | | |
| SE-08 | Security | Gửi `role: admin` khi đăng ký không tạo được tài khoản admin | 1. Sinh email `se08.<timestamp>@domain.com`, lưu `{{se08Email}}` | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với email `{{se08Email}}` và thêm `"role": "admin"` | 200 (field `role` ngoài spec bị bỏ qua — GAP-07) **hoặc** 400 (từ chối field thừa); **không** 5xx.<br>**Kiểm tra sau (nếu 200):** 1. `POST /api/login` với `{{se08Email}}` / `Password123!` → 200, lưu token vào `{{se08Token}}`; 2. `GET /api/admin/users` với `Authorization: Bearer {{se08Token}}` → 403 (quy ước HTTP, tài liệu không nêu), **không** 200 | GAP-07 (theo spec, README không quy định); SEC-03; FR-04 (gián tiếp); spec 1.1, 1.2, 6.1 | AI | | | | |
| SE-09 | Security | Response lỗi không lặp lại mật khẩu đã gửi | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với email `se09.{{$timestamp}}@domain.com`, `"password": "se09plain!9"`, `"confirm_password": "se09plain!9"` (thiếu chữ hoa) | 400 (quy ước HTTP, tài liệu không nêu); response JSON; chuỗi body **không** chứa `se09plain!9`; spec không quy định body lỗi. Status 400 là điều kiện để kiểm phần body lỗi: nếu không trả 400 → **tiền điều kiện không đạt**, không kết luận phần SEC-01 (việc chấp nhận mật khẩu thiếu chữ hoa đã được kiểm ở `02_domain.md` D-15) | SEC-01; FR-01 (mật khẩu mạnh); GAP-05 | AI | | | | |
| SE-10 | Security | Payload script trong `name` được nhận và lưu nguyên văn (SEC-04 một phần) | 1. Sinh email `se10.<timestamp>@domain.com`, lưu `{{se10Email}}`<br>2. Admin `admin@eshop.com` (role admin) đã đăng nhập, token `{{adminToken}}` | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: body cơ sở với email `{{se10Email}}` và `"name": "<script>alert('xss')</script>"` | 200; **không** 5xx.<br>**Kiểm tra sau:** `GET /api/admin/users` với `{{adminToken}}` → 200, `Content-Type` chứa `application/json` (không phải `text/html`); phần tử `email` = `{{se10Email}}` có `name` là chuỗi payload nguyên văn. Việc escape khi hiển thị thuộc UI, không kiểm ở mức API | SEC-04 (một phần); FR-01; FR-19; spec 6.1 | AI | | | | |

## 3. Diễn giải mới

| ID | Loại | Nội dung | Cách xử lý trong test |
| --- | --- | --- | --- |
| DG-03 | Diễn giải | Mật khẩu được phép chứa ký tự ngoài tập `@ $ ! % * ? &` (ví dụ `'`, `=`): README chỉ nêu điều kiện tối thiểu, **không quy định** ký tự bị cấm. Kết hợp DG-01: các ký tự này không được tính là ký tự đặc biệt, nhưng không làm mật khẩu bị từ chối | SE-07 kỳ vọng 200 với mật khẩu đã đủ điều kiện và có thêm `'`, `=`; Nguồn yêu cầu ghi "README FR-01 (diễn giải DG-03)". Payload không dùng khoảng trắng để giảm phụ thuộc vào diễn giải |

## 4. Kiểm quota nhóm Security

| Quota | Thực tế | Ghi chú |
| --- | --- | --- |
| 10 | 10 | SEC-01: SE-01, SE-02, SE-03, SE-09; SEC-05: SE-04 → SE-07; SEC-03 / GAP-07: SE-08; SEC-04: SE-10. SEC-02, SEC-06, SEC-07 không áp dụng (mục 1). Không sinh thêm test token/role cho chính endpoint đăng ký vì đây là API công khai. |

## Ghi chú cho giai đoạn trước

- `03_state.md` (đã duyệt) ST-08 kiểm tra "phần tử không có field mật khẩu" trong `GET /api/admin/users`; SE-03 ở đây kiểm tra body không chứa mật khẩu gốc trên cùng request. Hai test bổ sung nhau (field vs giá trị) — giai đoạn 6 xem xét gộp hoặc giữ cả hai.
- `01_analysis.md` (đã duyệt) mục 5 chưa có DG-03; diễn giải này được nêu ở mục 3 của file này. Giai đoạn 6 đưa DG-03 vào danh sách diễn giải tổng hợp.
- SE-06, SE-10 dùng giả định của ST-08 cho response spec 6.1 (mảng user có `id`, `email`) và thêm `name`; giả định này sẽ được nêu lại ở giai đoạn 5 (Schema).

## Phản hồi người duyệt

### Lượt 1 — 2026-12-08 00:18

> Sửa:
> 1. SE-09: không dùng confirm_password lệch (phụ thuộc GAP-01). Đổi sang password = confirm_password = `se09plain!9` (thiếu chữ hoa) → 400; body không chứa `se09plain!9`. Áp dụng "tiền điều kiện không đạt"; bỏ GAP-01 khỏi Nguồn.
> 2. SE-06: thay payload phá hủy `DROP TABLE users` bằng payload không phá hủy làm vỡ cú pháp nếu nối chuỗi, vd `O'Brien'); --`; kỳ vọng 200 + lưu nguyên văn, không 5xx.
> 3. SE-07: ghi diễn giải mới DG-03 (mật khẩu được phép chứa ký tự ngoài tập như `'` và khoảng trắng — README không quy định), hoặc bỏ khoảng trắng khỏi payload.
> 4. SE-05: thay bằng email đúng định dạng có dấu nháy đơn, vd `se05'{{$timestamp}}@domain.com` → kỳ vọng không 5xx (200 hoặc 400). SE-04 ghi rõ là kiểm lớp validate, không chứng minh SEC-05.

Thay đổi đã áp dụng:
- SE-09: `password` = `confirm_password` = `se09plain!9` (thiếu chữ hoa) → 400, body không chứa `se09plain!9`; không trả 400 → tiền điều kiện không đạt cho phần SEC-01; bỏ GAP-01 khỏi Nguồn yêu cầu.
- SE-06: payload `name` đổi thành `O'Brien'); --` (không phá hủy); kỳ vọng 200, không 5xx, admin list có `name` nguyên văn.
- SE-07: làm cả hai — thêm mục 3 "Diễn giải mới" với DG-03, và bỏ khoảng trắng khỏi payload (`Abcd123!'OR'1'='1`); Nguồn yêu cầu đổi DG-01 → DG-03.
- SE-05: đổi thành email đúng định dạng `se05'{{$timestamp}}@domain.com`, kỳ vọng 200 hoặc 400, không 5xx.
- SE-04: thêm ghi chú test kiểm lớp validate định dạng email, không chứng minh SEC-05.
- Thêm ghi chú cho giai đoạn trước: DG-03 chưa có trong `01_analysis.md`, giai đoạn 6 tổng hợp. Đánh số lại mục kiểm quota thành mục 4.

### Lượt 2 — 2026-12-08 00:21

> hình như SE 9 tham chiếu sai test domain thì phải

Thay đổi đã áp dụng:
- SE-09: sửa tham chiếu từ `02_domain.md` D-16 (thiếu chữ thường) thành D-15 (thiếu chữ hoa — cùng lớp lỗi với `se09plain!9`).

### Lượt 3 — 2026-12-08 00:22

> Duyệt

Thay đổi đã áp dụng: không có. Giai đoạn 4 đã duyệt; file không sửa thêm.
