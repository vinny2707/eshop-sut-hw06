# HW06 — Bug Report

| Nội dung | Giá trị |
| --- | --- |
| MSSV / Họ tên | 23120409 — Nguyễn Khắc Vượng |
| GitHub Issues | [vinny2707/eshop-sut-hw06/issues](https://github.com/vinny2707/eshop-sut-hw06/issues) |
| SUT / môi trường | Backend commit `85af3ba`, `http://localhost:3000`, Node.js v24.22.3, SQLite; Postman 12.40.0, Newman 6.2.3 |
| Tổng số bug | 12 (FR-01: 8, FR-09: 4) |

Bằng chứng chạy (`report.html`, `results.json`, `cli.txt`; host `VINNY2707`, backend vừa khởi động lại trước mỗi lần chạy):
- FR-01: `hw06/newman/reports/20261208-093537_fr01/` (2026-12-08 09:35:37).
- FR-09: `hw06/newman/reports/20261208-141833_fr09/` (2026-12-08 14:18:33, lần chạy 2 sau khi sửa 3 test trong bản audit; lần chạy 1 `20261208-140339_fr09` cho cùng kết quả với các test bên dưới).

Request/response dưới đây chép từ `results.json` của các lần chạy này (token rút gọn); header `X-Student-Id: 23120409` có ở mọi request (gắn bởi pre-request script cấp collection). Oracle: `README.md` (FR-xx, SEC-xx); chỗ lệch với `api_specification.md` ghi ở báo cáo chính mục 2.3.

| ID | Tên bug | API | Loại | Severity | TC phát hiện | AI bỏ sót? | GitHub Issue |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BUG-FR01-01 | Đăng ký không kiểm tra Họ Tên (`name`) | `POST /api/register` | Validation | Medium | TC-FR01-002 → 005, EXT-04 | Không | [#1](https://github.com/vinny2707/eshop-sut-hw06/issues/1) |
| BUG-FR01-02 | Đăng ký không kiểm tra Email (thiếu, sai định dạng, sai kiểu) | `POST /api/register` | Validation | High | TC-FR01-006 → 010, 039, 050, EXT-02, EXT-04 | Không | [#2](https://github.com/vinny2707/eshop-sut-hw06/issues/2) |
| BUG-FR01-03 | Đăng ký không kiểm tra độ mạnh / sự có mặt của mật khẩu | `POST /api/register` | Validation / Security | High | TC-FR01-011, 012, 015 → 018, 047, EXT-03, EXT-04 | Không | [#3](https://github.com/vinny2707/eshop-sut-hw06/issues/3) |
| BUG-FR01-04 | Đăng ký bỏ qua trường Xác nhận mật khẩu (`confirm_password`) | `POST /api/register` | Validation | Medium | TC-FR01-026 → 028 | Không | [#4](https://github.com/vinny2707/eshop-sut-hw06/issues/4) |
| BUG-FR01-05 | Đăng ký không kiểm tra email trùng | `POST /api/register` | Business rule | High | TC-FR01-030, 048 | Không | [#5](https://github.com/vinny2707/eshop-sut-hw06/issues/5) |
| BUG-FR01-06 | Mật khẩu lưu dạng plaintext, login trả về mật khẩu gốc | `POST /api/login` | Security (SEC-01) | Critical | TC-FR01-037 | Không | [#6](https://github.com/vinny2707/eshop-sut-hw06/issues/6) |
| BUG-FR01-07 | API admin chấp nhận token của user thường | `GET /api/admin/users` | Security (SEC-03) | Critical | TC-FR01-043 | Không | [#7](https://github.com/vinny2707/eshop-sut-hw06/issues/7) |
| BUG-FR01-08 | Lỗi đầu vào trả trang lỗi HTML lộ stack trace (500 khi body không phải JSON) | `POST /api/register`, `POST /api/apply-coupon` | Error handling / Information disclosure | Medium | TC-FR01-EXT-05, 029; TC-FR09-016 | Có | [#8](https://github.com/vinny2707/eshop-sut-hw06/issues/8) |
| BUG-FR09-01 | Công thức giảm theo phần trăm sai: `discount_amount` âm, `final_amount` lớn hơn tổng tiền | `POST /api/apply-coupon` | Business rule (tính tiền) | Critical | TC-FR09-001, 015, 020, 037, EXT-01, EXT-02, EXT-05 | Không | [#9](https://github.com/vinny2707/eshop-sut-hw06/issues/9) |
| BUG-FR09-02 | Tổng đơn bằng đúng ngưỡng tối thiểu bị từ chối (`>` thay vì `>=`) | `POST /api/apply-coupon` | Business rule (biên) | Medium | TC-FR09-003, 005, 007 | Không | [#10](https://github.com/vinny2707/eshop-sut-hw06/issues/10) |
| BUG-FR09-03 | Áp mã giảm giá không cần JWT hợp lệ | `POST /api/apply-coupon` | Security (SEC-02) | High | TC-FR09-028 → 032, EXT-03 | Không | [#11](https://github.com/vinny2707/eshop-sut-hw06/issues/11) |
| BUG-FR09-04 | Không kiểm kiểu / giá trị `total_amount` (chuỗi được nhận, `1e400` trả `null`) | `POST /api/apply-coupon` | Validation | Medium | TC-FR09-014, EXT-04 | Không | [#12](https://github.com/vinny2707/eshop-sut-hw06/issues/12) |

---

## BUG-FR01-01 — Đăng ký không kiểm tra Họ Tên (`name`)

- **API / endpoint:** `POST /api/register`
- **TC phát hiện:** TC-FR01-002 (thiếu `name`), 003 (rỗng), 004 (chỉ khoảng trắng), 005 (sai kiểu số), EXT-04 (body `{}`)
- **Yêu cầu vi phạm:** README FR-01 — "Người dùng phải cung cấp: **Họ Tên**, Email, Mật khẩu"
- **Tiền điều kiện:** Backend vừa khởi động (dữ liệu seed); email trong body chưa tồn tại
- **Request:** (TC-FR01-002)

  ```http
  POST http://localhost:3000/api/register
  Content-Type: application/json
  X-Student-Id: 23120409

  {"email": "d02.1796697365@domain.com", "password": "Password123!", "confirm_password": "Password123!"}
  ```

- **Kỳ vọng:** 400 (quy ước HTTP; README không nêu mã), không tạo tài khoản
- **Thực tế:** 200, tài khoản được tạo với `name` = `null` (`GET /api/admin/users` trả phần tử `id` 4 có `"name": null`; TC-FR01-003 tạo `id` 5 có `"name": ""`)

  ```json
  {"message": "User registered successfully", "id": 4}
  ```

- **Severity / Priority:** Medium / P2 — dữ liệu người dùng không đầy đủ, hiển thị sai ở hồ sơ và trang quản trị
- **AI bỏ sót?** Không — 4 test Domain của AI (002–005) đều phát hiện; EXT-04 xác nhận thêm khi thiếu mọi field
- **Bằng chứng tái hiện (Postman):** ![BUG-FR01-01 repro](../evidence/bugs/FR-01/BUG-FR01-01_repro.png)
- **Bằng chứng GitHub Issue:** ![BUG-FR01-01](../evidence/bugs/FR-01/BUG-FR01-01.png)

## BUG-FR01-02 — Đăng ký không kiểm tra Email (thiếu, sai định dạng, sai kiểu)

- **API / endpoint:** `POST /api/register`
- **TC phát hiện:** TC-FR01-006 (thiếu `email`), 007 (thiếu `@`), 008 (thiếu phần tên), 009 (thiếu domain), 010 (có khoảng trắng), 039 (payload `' OR '1'='1`), EXT-02 (mảng), EXT-04 (body `{}`); hệ quả: TC-FR01-050 (schema danh sách admin fail vì phần tử có `email` = `null`)
- **Yêu cầu vi phạm:** README FR-01 — "Email phải có định dạng hợp lệ (`user@domain.com`)"; Email là trường bắt buộc
- **Tiền điều kiện:** Backend vừa khởi động
- **Request:** (TC-FR01-007)

  ```http
  POST http://localhost:3000/api/register
  Content-Type: application/json
  X-Student-Id: 23120409

  {"name": "Nguyen Van A", "email": "d07.1796697365domain.com", "password": "Password123!", "confirm_password": "Password123!"}
  ```

- **Kỳ vọng:** 400, không tạo tài khoản
- **Thực tế:** 200, tài khoản được tạo. Với TC-FR01-006 (không gửi `email`), server tạo tài khoản `id` 8 có `email` = `null`:

  ```json
  {"message": "User registered successfully", "id": 9}
  ```

  ```json
  {"id": 8, "name": "Nguyen Van A", "email": null, "role": "user", "login_attempts": 0, "locked_until": null, "shipping_address": null}
  ```

- **Severity / Priority:** High / P1 — tạo tài khoản không có email hợp lệ (không đăng nhập hay khôi phục mật khẩu được), làm hỏng dữ liệu danh sách người dùng (TC-FR01-050)
- **AI bỏ sót?** Không — các test Domain của AI phát hiện; EXT-02 bổ sung lớp sai kiểu
- **Bằng chứng tái hiện (Postman):** ![BUG-FR01-02 repro](../evidence/bugs/FR-01/BUG-FR01-02_repro.png)
- **Bằng chứng GitHub Issue:** ![BUG-FR01-02](../evidence/bugs/FR-01/BUG-FR01-02.png)

## BUG-FR01-03 — Đăng ký không kiểm tra độ mạnh / sự có mặt của mật khẩu

- **API / endpoint:** `POST /api/register`
- **TC phát hiện:** TC-FR01-011 (thiếu `password`), 012 (7 ký tự), 015 (thiếu chữ hoa), 016 (thiếu chữ thường), 017 (thiếu chữ số), 018 (chỉ có `#`), 047 (thiếu ký tự đặc biệt), EXT-03 (`null`), EXT-04 (body `{}`). Bug này cũng chặn TC-FR01-032, 033, 044 (tiền điều kiện cần một lần đăng ký bị từ chối)
- **Yêu cầu vi phạm:** README FR-01 — "Yêu cầu mật khẩu mạnh: Tối thiểu 8 ký tự, có ít nhất 1 chữ hoa, 1 chữ thường, 1 chữ số và 1 ký tự đặc biệt (`@`, `$`, `!`, `%`, `*`, `?`, `&`)"
- **Tiền điều kiện:** Backend vừa khởi động
- **Request:** (TC-FR01-015)

  ```http
  POST http://localhost:3000/api/register
  Content-Type: application/json
  X-Student-Id: 23120409

  {"name": "Nguyen Van A", "email": "d15.1796697366@domain.com", "password": "abcd123!", "confirm_password": "abcd123!"}
  ```

- **Kỳ vọng:** 400, không tạo tài khoản
- **Thực tế:** 200, tài khoản được tạo với mật khẩu yếu

  ```json
  {"message": "User registered successfully", "id": 17}
  ```

- **Severity / Priority:** High / P1 — cho phép mật khẩu yếu hoặc rỗng, tài khoản dễ bị đoán mật khẩu
- **AI bỏ sót?** Không — đủ 5 điều kiện mật khẩu và biên 7/8 đều do AI sinh; EXT-03 bổ sung trường hợp `null`
- **Bằng chứng tái hiện (Postman):** ![BUG-FR01-03 repro](../evidence/bugs/FR-01/BUG-FR01-03_repro.png)
- **Bằng chứng GitHub Issue:** ![BUG-FR01-03](../evidence/bugs/FR-01/BUG-FR01-03.png)

## BUG-FR01-04 — Đăng ký bỏ qua trường Xác nhận mật khẩu (`confirm_password`)

- **API / endpoint:** `POST /api/register`
- **TC phát hiện:** TC-FR01-026 (thiếu `confirm_password`), 027 (khác `password`), 028 (chỉ khác hoa thường)
- **Yêu cầu vi phạm:** README FR-01 — "Phải có trường **Xác nhận mật khẩu** — hệ thống từ chối nếu hai trường không khớp". `api_specification.md` mục 1.1 không có trường này (GAP-01, báo cáo chính mục 2.3); README là oracle
- **Tiền điều kiện:** Backend vừa khởi động
- **Request:** (TC-FR01-027)

  ```http
  POST http://localhost:3000/api/register
  Content-Type: application/json
  X-Student-Id: 23120409

  {"name": "Nguyen Van A", "email": "d28.1796697367@domain.com", "password": "Password123!", "confirm_password": "Password123?"}
  ```

- **Kỳ vọng:** 400, không tạo tài khoản
- **Thực tế:** 200, tài khoản được tạo dù hai mật khẩu không khớp

  ```json
  {"message": "User registered successfully", "id": 29}
  ```

- **Severity / Priority:** Medium / P2 — người dùng gõ nhầm mật khẩu sẽ không đăng nhập được tài khoản vừa tạo
- **AI bỏ sót?** Không — AI phát hiện GAP-01 ở giai đoạn phân tích và sinh 3 test
- **Bằng chứng tái hiện (Postman):** ![BUG-FR01-04 repro](../evidence/bugs/FR-01/BUG-FR01-04_repro.png)
- **Bằng chứng GitHub Issue:** ![BUG-FR01-04](../evidence/bugs/FR-01/BUG-FR01-04.png)

## BUG-FR01-05 — Đăng ký không kiểm tra email trùng

- **API / endpoint:** `POST /api/register`
- **TC phát hiện:** TC-FR01-030 (trùng email tài khoản mặc định `test@eshop.com`), 048 (đăng ký lại email vừa đăng ký). Bug này làm TC-FR01-031 (email trùng khác hoa thường, OPEN-01) không kết luận được
- **Yêu cầu vi phạm:** README FR-01 — "Email … là **duy nhất** trong hệ thống"
- **Tiền điều kiện:** Tài khoản mặc định `test@eshop.com` (README mục 1) đã tồn tại
- **Request:** (TC-FR01-030)

  ```http
  POST http://localhost:3000/api/register
  Content-Type: application/json
  X-Student-Id: 23120409

  {"name": "Nguyen Van A", "email": "test@eshop.com", "password": "Password123!", "confirm_password": "Password123!"}
  ```

- **Kỳ vọng:** 409 hoặc 400, không tạo tài khoản
- **Thực tế:** 200, tạo thêm tài khoản thứ hai cùng email `test@eshop.com`

  ```json
  {"message": "User registered successfully", "id": 31}
  ```

- **Severity / Priority:** High / P1 — hai tài khoản cùng email làm đăng nhập và đặt lại mật khẩu theo email không xác định được tài khoản; có thể chiếm đoạt luồng quên mật khẩu của tài khoản có sẵn
- **AI bỏ sót?** Không — TC-FR01-030 và 048 do AI sinh
- **Bằng chứng tái hiện (Postman):** ![BUG-FR01-05 repro](../evidence/bugs/FR-01/BUG-FR01-05_repro.png)
- **Bằng chứng GitHub Issue:** ![BUG-FR01-05](../evidence/bugs/FR-01/BUG-FR01-05.png)

## BUG-FR01-06 — Mật khẩu lưu dạng plaintext, login trả về mật khẩu gốc

- **API / endpoint:** `POST /api/login` (dữ liệu tạo bởi `POST /api/register`)
- **TC phát hiện:** TC-FR01-037
- **Yêu cầu vi phạm:** README SEC-01 — "Mật khẩu **không** được lưu dưới dạng plaintext". Response còn trả `reset_token` (liên quan SEC-07)
- **Tiền điều kiện:** `POST /api/register` với email `se02.1796697368325@domain.com`, mật khẩu `Se02Plain!9` → 200
- **Request:**

  ```http
  POST http://localhost:3000/api/login
  Content-Type: application/json
  X-Student-Id: 23120409

  {"email": "se02.1796697368325@domain.com", "password": "Se02Plain!9"}
  ```

- **Kỳ vọng:** 200 kèm `token`; body **không** chứa mật khẩu gốc
- **Thực tế:** 200; `user.password` bằng đúng mật khẩu đã gửi → mật khẩu được lưu và trả về dạng plaintext (token rút gọn)

  ```json
  {"message": "Login successful", "token": "eyJhbGciOiJIUzI1NiIs…", "user": {"id": 41, "name": "Nguyen Van A", "email": "se02.1796697368325@domain.com", "password": "Se02Plain!9", "role": "user", "login_attempts": 0, "locked_until": null, "reset_token": null, "shipping_address": null, "phone": null}}
  ```

- **Severity / Priority:** Critical / P1 — lộ CSDL hoặc lộ một response login là lộ mật khẩu gốc của người dùng (thường dùng lại ở dịch vụ khác)
- **AI bỏ sót?** Không — TC-FR01-037 do AI sinh, kiểm theo giá trị mật khẩu
- **Bằng chứng tái hiện (Postman):** ![BUG-FR01-06 repro](../evidence/bugs/FR-01/BUG-FR01-06_repro.png)
- **Bằng chứng GitHub Issue:** ![BUG-FR01-06](../evidence/bugs/FR-01/BUG-FR01-06.png)

## BUG-FR01-07 — API admin chấp nhận token của user thường

- **API / endpoint:** `GET /api/admin/users`
- **TC phát hiện:** TC-FR01-043 (bước kiểm tra sau). Dự kiến ảnh hưởng cả các API `/api/admin/*` khác, gồm `/api/admin/coupons` của FR-17 (sẽ kiểm lại ở phần FR-17)
- **Yêu cầu vi phạm:** README SEC-03 — "API Admin phải kiểm tra `role = 'admin'` trong Token, không chỉ kiểm tra sự tồn tại của Token"; FR-19 (chỉ Admin xem danh sách người dùng)
- **Tiền điều kiện:**
  1. `POST /api/register` với email `se08.1796697369266@domain.com` (kèm `"role": "admin"` trong body) → 200
  2. `POST /api/login` tài khoản trên → 200, `user.role` = `user` (field `role` khi đăng ký bị bỏ qua — đúng GAP-07); lưu token
- **Request:**

  ```http
  GET http://localhost:3000/api/admin/users
  Authorization: Bearer <token của se08, role user>
  X-Student-Id: 23120409
  ```

- **Kỳ vọng:** 403 (quy ước HTTP; README không nêu mã)
- **Thực tế:** 200, trả toàn bộ danh sách người dùng (email, role, trạng thái khóa…) cho tài khoản role user (rút gọn)

  ```json
  [{"id": 1, "name": "Admin User", "email": "admin@eshop.com", "role": "admin", "login_attempts": 0, "locked_until": null, "shipping_address": null},
   {"id": 2, "name": "Test User", "email": "test@eshop.com", "role": "user", "login_attempts": 0, "locked_until": null, "shipping_address": null}, "…"]
  ```

- **Severity / Priority:** Critical / P1 — mọi người dùng đã đăng ký đều đọc được dữ liệu quản trị; nếu các API admin khác cùng lỗi thì có thể leo thang quyền (xóa người dùng, tạo coupon…)
- **AI bỏ sót?** Không — TC-FR01-043 do AI sinh (leo thang quyền qua `role`, kiểm sau bằng API admin)
- **Bằng chứng tái hiện (Postman):** ![BUG-FR01-07 repro](../evidence/bugs/FR-01/BUG-FR01-07_repro.png)
- **Bằng chứng GitHub Issue:** ![BUG-FR01-07](../evidence/bugs/FR-01/BUG-FR01-07.png)

## BUG-FR01-08 — Lỗi đầu vào trả trang lỗi HTML lộ stack trace

- **API / endpoint:** `POST /api/register`
- **TC phát hiện:** TC-FR01-EXT-05 (`Content-Type: text/plain` → 500); TC-FR01-029 (JSON sai cú pháp → 400 đúng mã nhưng body là stack trace); TC-FR09-016 (JSON sai cú pháp ở `POST /api/apply-coupon`, cùng triệu chứng)
- **Yêu cầu vi phạm:** Lỗi đầu vào phải được xử lý như lỗi client (4xx), không trả 5xx (quy ước HTTP; `api_specification.md` không mô tả body lỗi — GAP-05). Body lộ đường dẫn mã nguồn và tên thư viện của server
- **Tiền điều kiện:** Backend vừa khởi động
- **Request:** (TC-FR01-EXT-05)

  ```http
  POST http://localhost:3000/api/register
  Content-Type: text/plain
  X-Student-Id: 23120409

  {"name": "Nguyen Van A", "email": "ext05.1796697371@domain.com", "password": "Password123!", "confirm_password": "Password123!"}
  ```

- **Kỳ vọng:** 400 hoặc 415, body JSON báo lỗi; không 5xx, không lộ chi tiết nội bộ
- **Thực tế:** 500, trang HTML kèm stack trace (rút gọn đường dẫn):

  ```html
  <pre>TypeError: Cannot destructure property 'name' of 'req.body' as it is undefined.
      at …\backend\server.js:21:11
      at Layer.handleRequest (…\backend\node_modules\router\lib\layer.js:152:17) …</pre>
  ```

  TC-FR01-029 (body `{"name": "Nguyen Van A", "email": `) nhận 400 với `<pre>SyntaxError: Unexpected end of JSON input at JSON.parse … body-parser\lib\types\json.js:72:19 …</pre>`.

  Cùng lỗi ở FR-09: TC-FR09-016 gửi `POST /api/apply-coupon` với body `{"code": "SAVE10", "total_amount": 500000,` → 400, `Content-Type: text/html`, body `<pre>SyntaxError: Expected double-quoted property name in JSON at position 42 … at parse (…\backend\node_modules\body-parser\lib\types\json.js:72:19) …</pre>`. Lỗi nằm ở tầng xử lý body chung của server nên được gộp vào bug này, không tạo bug mới.

- **Severity / Priority:** Medium / P2 — server lỗi khi nhận body không phải JSON; stack trace lộ cấu trúc thư mục, file và dòng code, giúp kẻ tấn công dò hệ thống
- **AI bỏ sót?** Có — AI luôn gửi đúng `Content-Type: application/json`, và TC-FR01-029 của AI chỉ kiểm status nên pass dù body lộ stack trace. Bug do test bổ sung EXT-05 của sinh viên phát hiện
- **Bằng chứng tái hiện (Postman):** ![BUG-FR01-08 repro](../evidence/bugs/FR-01/BUG-FR01-08_repro.png)
- **Bằng chứng GitHub Issue:** ![BUG-FR01-08](../evidence/bugs/FR-01/BUG-FR01-08.png)

## BUG-FR09-01 — Công thức giảm theo phần trăm sai: `discount_amount` âm, `final_amount` lớn hơn tổng tiền

- **API / endpoint:** `POST /api/apply-coupon`
- **TC phát hiện:** TC-FR09-001 (`SAVE10`, 500 000), 015 (thiếu `user_id`), 020 (áp lại sau một lần bị từ chối), 037 (field thừa), EXT-01 (`user_id` không tồn tại), EXT-02 (SQLi trong `user_id`), EXT-05 (tổng 333 333). Cùng giá trị sai xuất hiện trong body của 014, 018, 028 → 032 và EXT-03
- **Yêu cầu vi phạm:** README FR-09 — "Loại `percent`: `discount_amount = total × discount_value / 100`"; "`final_amount = total - discount_amount`"
- **Tiền điều kiện:** Backend vừa khởi động; user mới `d01` (đăng ký + đăng nhập), chưa dùng `SAVE10` (`percent` 10 %, ngưỡng 300 000)
- **Request:** (TC-FR09-001)

  ```http
  POST http://localhost:3000/api/apply-coupon
  Content-Type: application/json
  Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6Mywicm9s…
  X-Student-Id: 23120409

  {"code": "SAVE10", "total_amount": 500000, "user_id": 3}
  ```

- **Kỳ vọng:** 200, `discount_amount` = 500 000 × 10 / 100 = 50 000, `final_amount` = 450 000
- **Thực tế:** 200, giá trị sai: `final_amount` = 500 000 × 10 = 5 000 000 (gấp 10 lần tổng), `discount_amount` = 500 000 − 5 000 000 = −4 500 000

  ```json
  {"success": true, "coupon_id": 1, "discount_amount": -4500000, "final_amount": 5000000, "message": "Áp dụng thành công! Giảm 10%"}
  ```

  TC-FR09-EXT-05 (tổng 333 333) cho cùng quy luật: `discount_amount` −2 999 997, `final_amount` 3 333 330. Mã `fixed` tính đúng (TC-FR09-004: `VIP100`, 300 001 → 100 000 / 200 001; TC-FR09-022: coupon fixed 10 000, 100 000 → 10 000 / 90 000), nên lỗi chỉ ở nhánh `percent`.

- **Severity / Priority:** Critical / P1 — mọi mã giảm theo phần trăm làm số tiền phải trả tăng gấp `discount_value` lần thay vì giảm; nếu checkout dùng kết quả này, khách bị tính sai tiền
- **AI bỏ sót?** Không — TC-FR09-001 (test Domain cơ bản của AI) phát hiện; EXT-05 xác nhận với giá trị không nguyên (tổng giảm + còn lại vẫn bằng tổng tiền, chỉ giá trị giảm sai)
- **Bằng chứng tái hiện (Newman htmlextra report):** request ![BUG-FR09-01 request](../evidence/bugs/FR-09/BUG-FR09-01_request.png) response ![BUG-FR09-01 response](../evidence/bugs/FR-09/BUG-FR09-01_response.png)
- **Bằng chứng GitHub Issue:** ![BUG-FR09-01](../evidence/bugs/FR-09/BUG-FR09-01.png)

## BUG-FR09-02 — Tổng đơn bằng đúng ngưỡng tối thiểu bị từ chối

- **API / endpoint:** `POST /api/apply-coupon`
- **TC phát hiện:** TC-FR09-003 (`VIP100`, tổng 300 000 = ngưỡng), 005 (`SAVE10`, 300 000), 007 (`BIGBUY`, 500 000). Trong lần chạy 1, bug này còn làm bước chuẩn bị của TC-FR09-017 thất bại (đã đổi sang tổng 300 001 để tách C5 khỏi C3)
- **Yêu cầu vi phạm:** README FR-09 C3 — "Tổng đơn hàng **>= (lớn hơn hoặc bằng)** `min_order_amount`"
- **Tiền điều kiện:** Backend vừa khởi động; user mới `d03` (đăng ký + đăng nhập), chưa dùng `VIP100` (`fixed` 100 000, ngưỡng 300 000, 2 lần/người)
- **Request:** (TC-FR09-003)

  ```http
  POST http://localhost:3000/api/apply-coupon
  Content-Type: application/json
  Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6NSwicm9s…
  X-Student-Id: 23120409

  {"code": "VIP100", "total_amount": 300000, "user_id": 5}
  ```

- **Kỳ vọng:** 200, `discount_amount` = 100 000, `final_amount` = 200 000
- **Thực tế:** 400

  ```json
  {"error": "Đơn hàng chưa đủ giá trị tối thiểu 300,000 ₫ để áp dụng mã này"}
  ```

  Cùng mã với tổng 300 001 (TC-FR09-004) → 200, 100 000 / 200 001; tổng 299 999 (TC-FR09-002) → 400. Server so sánh `total > min_order_amount` thay vì `>=`.

- **Severity / Priority:** Medium / P2 — khách có đơn đúng bằng ngưỡng (giá trị tròn, thường gặp) bị từ chối mã hợp lệ; thông báo lỗi còn mâu thuẫn ("chưa đủ 300,000 ₫" khi tổng đúng 300 000)
- **AI bỏ sót?** Không — AI lập biên ngưỡng − 1 / ngưỡng / ngưỡng + 1 cho cả 3 mã mẫu (002 → 007)
- **Bằng chứng tái hiện (Newman htmlextra report):** request ![BUG-FR09-02 request](../evidence/bugs/FR-09/BUG-FR09-02_request.png) response ![BUG-FR09-02 response](../evidence/bugs/FR-09/BUG-FR09-02_response.png)
- **Bằng chứng GitHub Issue:** ![BUG-FR09-02](../evidence/bugs/FR-09/BUG-FR09-02.png)

## BUG-FR09-03 — Áp mã giảm giá không cần JWT hợp lệ

- **API / endpoint:** `POST /api/apply-coupon`
- **TC phát hiện:** TC-FR09-028 (không có header `Authorization`), 029 (token rác), 030 (sửa chữ ký), 031 (`alg: none`), 032 (`Bearer ` với token rỗng), EXT-03 (token của user đã bị admin xóa). Hệ quả: không kiểm được user có được xác định từ token hay không (GAP-04) — phần này của TC-FR09-015, EXT-01 là "không kết luận"
- **Yêu cầu vi phạm:** README FR-09 C4 — "Người dùng phải có JWT Token hợp lệ"; SEC-02 — "Các API có tính bảo mật phải yêu cầu JWT Token hợp lệ" (spec 5.1 không ghi header — GAP-09, theo README)
- **Tiền điều kiện:** Backend vừa khởi động; user mới `se01` đã đăng ký (lấy `id` 20), không đăng nhập
- **Request:** (TC-FR09-028)

  ```http
  POST http://localhost:3000/api/apply-coupon
  Content-Type: application/json
  X-Student-Id: 23120409

  {"code": "SAVE10", "total_amount": 500000, "user_id": 20}
  ```

- **Kỳ vọng:** 401 (quy ước HTTP; README không nêu mã), không có `discount_amount`
- **Thực tế:** 200, mã được áp như với user đã đăng nhập

  ```json
  {"success": true, "coupon_id": 1, "discount_amount": -4500000, "final_amount": 5000000, "message": "Áp dụng thành công! Giảm 10%"}
  ```

  Các token không hợp lệ đều cho cùng kết quả 200: token rác (029), token đổi một ký tự chữ ký (030), token header `{"alg":"none","typ":"JWT"}` không chữ ký (031), header `Authorization: Bearer ` rỗng (032). TC-FR09-EXT-03: admin xóa user `id` 33 (`DELETE /api/admin/users/33` → 200 `{"message":"User deleted"}`), sau đó token cũ của user này vẫn áp được `SAVE10` (200).

- **Severity / Priority:** High / P1 — người không đăng nhập (hoặc tài khoản đã bị xóa) vẫn dùng được chức năng chỉ dành cho người dùng đã đăng nhập; vì user lấy từ `user_id` trong body, giới hạn lượt dùng (C5) không thể gắn với người gọi thật
- **AI bỏ sót?** Không — 5 test Security của AI (028 → 032) phát hiện; EXT-03 bổ sung trường hợp token thật của user không còn tồn tại
- **Bằng chứng tái hiện (Newman htmlextra report):** request ![BUG-FR09-03 request](../evidence/bugs/FR-09/BUG-FR09-03_request.png) response ![BUG-FR09-03 response](../evidence/bugs/FR-09/BUG-FR09-03_response.png)
- **Bằng chứng GitHub Issue:** ![BUG-FR09-03](../evidence/bugs/FR-09/BUG-FR09-03.png)

## BUG-FR09-04 — Không kiểm kiểu / giá trị `total_amount`

- **API / endpoint:** `POST /api/apply-coupon`
- **TC phát hiện:** TC-FR09-014 (`total_amount` là chuỗi `"500000"`), EXT-04 (`total_amount` = `1e400`, JavaScript đọc thành `Infinity`)
- **Yêu cầu vi phạm:** `api_specification.md` mục 5.1 — `total_amount` là số; diễn giải DG-06 (giá trị sai kiểu hoặc không hợp lệ phải bị từ chối, 400); response phải trả giá trị tiền (`discount_amount`, `final_amount`)
- **Tiền điều kiện:** Backend vừa khởi động; user mới `d16` (đăng ký + đăng nhập), chưa dùng `SAVE10`
- **Request:** (TC-FR09-014)

  ```http
  POST http://localhost:3000/api/apply-coupon
  Content-Type: application/json
  Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6MTIsInJv…
  X-Student-Id: 23120409

  {"code": "SAVE10", "total_amount": "500000", "user_id": 12}
  ```

- **Kỳ vọng:** 400, không có `discount_amount`
- **Thực tế:** 200, chuỗi được nhận và tính như số (giá trị sai do BUG-FR09-01)

  ```json
  {"success": true, "coupon_id": 1, "discount_amount": -4500000, "final_amount": 5000000, "message": "Áp dụng thành công! Giảm 10%"}
  ```

  TC-FR09-EXT-04 (body thô `{"code": "SAVE10", "total_amount": 1e400, "user_id": 34}`) → 200, báo áp dụng thành công nhưng giá trị tiền là `null`:

  ```json
  {"success": true, "coupon_id": 1, "discount_amount": null, "final_amount": null, "message": "Áp dụng thành công! Giảm 10%"}
  ```

  Server vẫn từ chối đúng `total_amount` thiếu, bằng 0 hoặc âm (TC-FR09-013, 023, 024 → 400), nên lỗi chỉ ở phần kiểm kiểu và giá trị không hữu hạn.

- **Severity / Priority:** Medium / P2 — client gửi sai kiểu vẫn nhận "thành công"; với giá trị cực lớn, response báo thành công nhưng không có số tiền, phía gọi có thể hiểu sai thành 0
- **AI bỏ sót?** Không — TC-FR09-014 của AI phát hiện phần sai kiểu; EXT-04 của sinh viên bổ sung giá trị cực lớn (`Infinity` → `null`)
- **Bằng chứng tái hiện (Newman htmlextra report):** request ![BUG-FR09-04 request](../evidence/bugs/FR-09/BUG-FR09-04_request.png) response ![BUG-FR09-04 response](../evidence/bugs/FR-09/BUG-FR09-04_response.png)
- **Bằng chứng GitHub Issue:** ![BUG-FR09-04](../evidence/bugs/FR-09/BUG-FR09-04.png)
