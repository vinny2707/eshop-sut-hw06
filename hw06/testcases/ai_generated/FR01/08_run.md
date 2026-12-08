# FR01 — POST /api/register — Giai đoạn 8: Run

| Mục | Giá trị |
| --- | --- |
| Backend | `http://localhost:3000` phản hồi `GET /api/products` → 200 lúc 2026-12-08 09:31 |
| Lệnh | `hw06/newman/run_newman.ps1 -Folder "FR-01 Register" -Label fr01` (folder `00 Setup` được script tự thêm) |
| Reset dữ liệu | Có — người dùng xác nhận đã khởi động lại backend ("Rồi, chạy đi", 2026-12-08 09:35) |
| Report | `hw06/newman/reports/20261208-093537_fr01/report.html`, `results.json`, `cli.txt` (kèm `environment.json`) |
| Host | `VINNY2707` (dòng `Host:` đầu `cli.txt`, chạy lúc 2026-12-08 09:35:37) |
| Tóm tắt | `node .claude/skills/api-test-generator/scripts/summarize_run.js --results hw06/newman/reports/20261208-093537_fr01/results.json --prefix TC-FR01` (chép nguyên văn ở mục 1) |
| Trạng thái | Đã duyệt (2026-12-08 10:19) |

Kết quả theo **test** (56 test = 50 AI + 6 EXT; các request "[kiểm tra sau]" gộp vào test của chúng): **24 Pass** (trong đó EXT-01 và 031 pass nhưng không kết luận, xem mục 2), **32 Fail**, trong đó 29 fail nghi bug SUT trực tiếp/hệ quả và 3 fail là **tiền điều kiện không đạt** (không kết luận). Không có test nào phân loại "nghi test sai". `00 Setup` đều pass; 2 request PRE fail (032, 033) đúng như cơ chế tiền điều kiện.

## 1. Kết quả theo test (output `summarize_run.js`)

Nguồn: `hw06/newman/reports/20261208-093537_fr01/results.json` — prefix `TC-FR01`

### 1.1 Kết quả theo request test

| ID test | Request | Pass/Fail | Status thực tế | Assertion pass | Assertion fail | Assertion fail (thông báo) |
| --- | --- | --- | --- | --- | --- | --- |
| TC-FR01-001 | TC-FR01-001 Đăng ký hợp lệ với body cơ sở | Pass | 200 | 5 | 0 |  |
| TC-FR01-002 | TC-FR01-002 Thiếu field name | Fail | 200 | 3 | 1 | TC-FR01-002 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-003 | TC-FR01-003 name rỗng | Fail | 200 | 3 | 1 | TC-FR01-003 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-004 | TC-FR01-004 name chỉ gồm khoảng trắng | Fail | 200 | 3 | 1 | TC-FR01-004 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-005 | TC-FR01-005 name sai kiểu (số) | Fail | 200 | 4 | 1 | TC-FR01-005 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-006 | TC-FR01-006 Thiếu field email | Fail | 200 | 3 | 1 | TC-FR01-006 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-007 | TC-FR01-007 Email thiếu @ | Fail | 200 | 3 | 1 | TC-FR01-007 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-008 | TC-FR01-008 Email thiếu phần tên trước @ | Fail | 200 | 3 | 1 | TC-FR01-008 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-009 | TC-FR01-009 Email thiếu domain sau @ | Fail | 200 | 3 | 1 | TC-FR01-009 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-010 | TC-FR01-010 Email chứa khoảng trắng | Fail | 200 | 3 | 1 | TC-FR01-010 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-011 | TC-FR01-011 Thiếu field password | Fail | 200 | 3 | 1 | TC-FR01-011 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-012 | TC-FR01-012 Mật khẩu 7 ký tự (min - 1) | Fail | 200 | 3 | 1 | TC-FR01-012 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-013 | TC-FR01-013 Mật khẩu 8 ký tự (min) | Pass | 200 | 5 | 0 |  |
| TC-FR01-014 | TC-FR01-014 Mật khẩu 9 ký tự (min + 1) | Pass | 200 | 5 | 0 |  |
| TC-FR01-015 | TC-FR01-015 Mật khẩu thiếu chữ hoa | Fail | 200 | 3 | 1 | TC-FR01-015 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-016 | TC-FR01-016 Mật khẩu thiếu chữ thường | Fail | 200 | 3 | 1 | TC-FR01-016 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-017 | TC-FR01-017 Mật khẩu thiếu chữ số | Fail | 200 | 3 | 1 | TC-FR01-017 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-018 | TC-FR01-018 Mật khẩu chỉ có ký tự đặc biệt ngoài tập (#) | Fail | 200 | 3 | 1 | TC-FR01-018 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-019 | TC-FR01-019 Mật khẩu có ký tự đặc biệt @ | Pass | 200 | 5 | 0 |  |
| TC-FR01-020 | TC-FR01-020 Mật khẩu có ký tự đặc biệt $ | Pass | 200 | 5 | 0 |  |
| TC-FR01-021 | TC-FR01-021 Mật khẩu có ký tự đặc biệt ! | Pass | 200 | 5 | 0 |  |
| TC-FR01-022 | TC-FR01-022 Mật khẩu có ký tự đặc biệt % | Pass | 200 | 5 | 0 |  |
| TC-FR01-023 | TC-FR01-023 Mật khẩu có ký tự đặc biệt * | Pass | 200 | 5 | 0 |  |
| TC-FR01-024 | TC-FR01-024 Mật khẩu có ký tự đặc biệt ? | Pass | 200 | 5 | 0 |  |
| TC-FR01-025 | TC-FR01-025 Mật khẩu có ký tự đặc biệt & | Pass | 200 | 5 | 0 |  |
| TC-FR01-026 | TC-FR01-026 Thiếu field confirm_password | Fail | 200 | 3 | 1 | TC-FR01-026 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-027 | TC-FR01-027 confirm_password khác password | Fail | 200 | 3 | 1 | TC-FR01-027 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-028 | TC-FR01-028 confirm_password chỉ khác hoa thường | Fail | 200 | 3 | 1 | TC-FR01-028 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-029 | TC-FR01-029 Body JSON sai cú pháp | Pass | 400 | 3 | 0 |  |
| TC-FR01-030 | TC-FR01-030 Đăng ký trùng email tài khoản mặc định | Fail | 200 | 3 | 1 | TC-FR01-030 status thuộc [400, 409]: expected 200 to be one of [ 400, 409 ] |
| TC-FR01-031 | TC-FR01-031 Email trùng khác hoa thường (quan sát OPEN-01) | Pass | 200 | 3 | 0 |  |
| TC-FR01-032 | TC-FR01-032 Đăng ký bị từ chối thì login thất bại | Fail | 200 | 1 | 1 | TC-FR01-032 tiền điều kiện không đạt — không kết luận: PRE TC-FR01-032 không trả 400 |
| TC-FR01-033 | TC-FR01-033 Email của lần đăng ký bị từ chối vẫn dùng được | Fail | 200 | 1 | 1 | TC-FR01-033 tiền điều kiện không đạt — không kết luận: PRE TC-FR01-033 không trả 400 |
| TC-FR01-034 | TC-FR01-034 Hai lần đăng ký nhận id khác nhau | Pass | 200 | 4 | 0 |  |
| TC-FR01-035 | TC-FR01-035 Tài khoản mới có trong danh sách admin | Pass | 200 | 5 | 0 |  |
| TC-FR01-036 | TC-FR01-036 Response đăng ký không trả mật khẩu | Pass | 200 | 4 | 0 |  |
| TC-FR01-037 | TC-FR01-037 Login tài khoản mới không trả mật khẩu gốc | Fail | 200 | 3 | 2 | TC-FR01-037 body không chứa Se02Plain!9: expected '{"message":"Login successful","token"…' to not include 'Se02Plain!9'; TC-FR01-037 user.password (nếu có) khác mật khẩu gốc: expected 'Se02Plain!9' to not deeply equal 'Se02Plain!9' |
| TC-FR01-038 | TC-FR01-038 Danh sách admin không chứa mật khẩu gốc | Pass | 200 | 3 | 0 |  |
| TC-FR01-039 | TC-FR01-039 SQLi tautology trong email (lớp validate) | Fail | 200 | 4 | 1 | TC-FR01-039 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-040 | TC-FR01-040 Email hợp lệ chứa dấu nháy đơn | Pass | 200 | 5 | 0 |  |
| TC-FR01-041 | TC-FR01-041 Payload SQL trong name được lưu như dữ liệu | Pass | 200 | 6 | 0 |  |
| TC-FR01-041 | TC-FR01-041 [kiểm tra sau] name lưu nguyên văn trong danh sách admin | Pass | 200 | 5 | 0 |  |
| TC-FR01-042 | TC-FR01-042 Payload SQL trong password | Pass | 200 | 3 | 0 |  |
| TC-FR01-042 | TC-FR01-042 [kiểm tra sau] login bằng đúng mật khẩu chứa payload | Pass | 200 | 3 | 0 |  |
| TC-FR01-043 | TC-FR01-043 Gửi role admin khi đăng ký | Pass | 200 | 3 | 0 |  |
| TC-FR01-043 | TC-FR01-043 [kiểm tra sau] login tài khoản se08 | Pass | 200 | 2 | 0 |  |
| TC-FR01-043 | TC-FR01-043 [kiểm tra sau] token se08 gọi API admin | Fail | 200 | 1 | 2 | TC-FR01-043 token se08 không dùng được API admin (403): expected response to have status code 403 but got 200; TC-FR01-043 không phải 200: expected 200 to not deeply equal 200 |
| TC-FR01-044 | TC-FR01-044 Response lỗi không lặp lại mật khẩu | Fail | 200 | 1 | 1 | TC-FR01-044 tiền điều kiện không đạt — không kết luận phần SEC-01: status 200, không phải 400 (xem TC-FR01-015) |
| TC-FR01-045 | TC-FR01-045 Payload script trong name | Pass | 200 | 3 | 0 |  |
| TC-FR01-045 | TC-FR01-045 [kiểm tra sau] name lưu nguyên văn, response JSON | Pass | 200 | 6 | 0 |  |
| TC-FR01-046 | TC-FR01-046 Schema REGISTER_200 | Pass | 200 | 4 | 0 |  |
| TC-FR01-047 | TC-FR01-047 Thiếu ký tự đặc biệt, response lỗi là JSON | Fail | 200 | 3 | 1 | TC-FR01-047 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-048 | TC-FR01-048 Đăng ký lại email vừa đăng ký | Fail | 200 | 3 | 1 | TC-FR01-048 status thuộc [400, 409]: expected 200 to be one of [ 400, 409 ] |
| TC-FR01-049 | TC-FR01-049 Login tài khoản mới, schema LOGIN_200 | Pass | 200 | 4 | 0 |  |
| TC-FR01-050 | TC-FR01-050 Danh sách admin, schema ADMIN_USERS_200 | Fail | 200 | 3 | 1 | TC-FR01-050 schema ADMIN_USERS_200 (giả định): expected data to satisfy schema but found following errors:  data[7].email should be string |
| TC-FR01-EXT-01 | TC-FR01-EXT-01 Mật khẩu dài hơn 72 byte, đổi phần đuôi thì không đăng nhập được | Pass | 401 | 3 | 0 |  |
| TC-FR01-EXT-02 | TC-FR01-EXT-02 email sai kiểu (mảng) | Fail | 200 | 4 | 1 | TC-FR01-EXT-02 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-EXT-03 | TC-FR01-EXT-03 password và confirm_password là null | Fail | 200 | 4 | 1 | TC-FR01-EXT-03 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-EXT-04 | TC-FR01-EXT-04 Body rỗng | Fail | 200 | 4 | 1 | TC-FR01-EXT-04 status 400: expected response to have status code 400 but got 200 |
| TC-FR01-EXT-05 | TC-FR01-EXT-05 Content-Type text/plain với body JSON hợp lệ | Fail | 500 | 1 | 2 | TC-FR01-EXT-05 status thuộc [400, 415]: expected 500 to be one of [ 400, 415 ]; TC-FR01-EXT-05 không 5xx: expected 500 to be below 500 |
| TC-FR01-EXT-06 | TC-FR01-EXT-06 Tên tiếng Việt có dấu lưu nguyên văn | Pass | 200 | 5 | 0 |  |

### 1.2 Request hỗ trợ (00 Setup, PRE) — không tính là TC

| Loại | Request | Status | Assertion pass | Assertion fail | Thông báo lỗi |
| --- | --- | --- | --- | --- | --- |
| Setup | SETUP-01 Login admin | 200 | 3 | 0 |  |
| Setup | SETUP-02 Login user | 200 | 3 | 0 |  |
| PRE | PRE TC-FR01-031 Đăng ký email st04 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR01-032 Đăng ký bị từ chối (thiếu chữ hoa) | 200 | 1 | 1 | PRE TC-FR01-032 status 400: expected response to have status code 400 but got 200 |
| PRE | PRE TC-FR01-033 Đăng ký bị từ chối (mật khẩu 7 ký tự) | 200 | 1 | 1 | PRE TC-FR01-033 status 400: expected response to have status code 400 but got 200 |
| PRE | PRE TC-FR01-034 Đăng ký tài khoản st07a | 200 | 2 | 0 |  |
| PRE | PRE TC-FR01-035 Đăng ký email st08 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR01-037 Đăng ký email se02 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR01-038 Đăng ký email se03 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR01-048 Đăng ký email sc04 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR01-049 Đăng ký email sc05 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR01-050 Đăng ký email sc06 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR01-EXT-01 Đăng ký mật khẩu 80 ký tự | 200 | 2 | 0 |  |
| PRE | PRE TC-FR01-EXT-06 Đăng ký tên tiếng Việt có dấu | 200 | 2 | 0 |  |

**Cảnh báo:** 2 request hỗ trợ bị fail (PRE TC-FR01-032 Đăng ký bị từ chối (thiếu chữ hoa), PRE TC-FR01-033 Đăng ký bị từ chối (mật khẩu 7 ký tự)); kết quả TC phụ thuộc có thể không tin cậy.

### 1.3 Tổng kết (theo request)

| Request đã chạy | Assertion | Pass | Fail | TC pass | TC fail |
| --- | --- | --- | --- | --- | --- |
| 75 | 280 | 243 | 37 | 29 | 32 |

Ghi chú: bảng trên đếm theo **request** (61 request test). TC-FR01-041, 042, 043, 045 có thêm request "[kiểm tra sau]" nên xuất hiện nhiều dòng cùng ID. Đếm theo test: 56 test, 24 Pass, 32 Fail.

## 2. Test fail — phân loại sơ bộ (đề xuất, người dùng quyết định)

Thông tin "Thực tế" lấy từ status và body response trong `results.json`. Skill **không** đọc `backend/`; phần "nguyên nhân có thể" chỉ suy từ response.

| ID test | Kỳ vọng | Thực tế | Phân loại | Lý do (README / spec) |
| --- | --- | --- | --- | --- |
| TC-FR01-002 → 005 | 400 (thiếu / rỗng / khoảng trắng / sai kiểu `name`) | 200, tạo tài khoản | Nghi bug SUT — nhóm **B1** | FR-01: Họ Tên bắt buộc. Server không kiểm `name` |
| TC-FR01-006 | 400 (thiếu `email`) | 200, tạo tài khoản `id` 8 với `email` = `null` | Nghi bug SUT — B1 | FR-01: Email bắt buộc |
| TC-FR01-007 → 010, 039, EXT-02 | 400 (email sai định dạng / payload SQL / mảng) | 200 | Nghi bug SUT — B1 | FR-01: email đúng định dạng `user@domain.com`. 039 chỉ chứng minh thiếu validate, không chứng minh lỗi SQLi (xem ghi chú của test) |
| TC-FR01-011, 012, 015 → 018, 047, EXT-03 | 400 (thiếu / yếu / `null` mật khẩu) | 200 | Nghi bug SUT — B1 | FR-01: mật khẩu ≥ 8 ký tự, có hoa, thường, số, ký tự đặc biệt. 018 dựa DG-01 — mọi lớp mật khẩu yếu khác cũng nhận 200 nên không phải lỗi riêng của diễn giải |
| TC-FR01-026 → 028 | 400 (thiếu / không khớp `confirm_password`) | 200 | Nghi bug SUT — B1 (GAP-01) | README FR-01: phải có Xác nhận mật khẩu, từ chối nếu không khớp. Server bỏ qua `confirm_password` |
| TC-FR01-EXT-04 | 400 (body `{}`) | 200, tạo tài khoản rỗng | Nghi bug SUT — B1 | FR-01: Họ Tên, Email, Mật khẩu bắt buộc |
| TC-FR01-030, 048 | 409 / 400 (trùng email) | 200 (030: trùng `test@eshop.com`, tạo `id` 31) | Nghi bug SUT — nhóm **B2** | FR-01: email duy nhất. TC-FR01-031 (quan sát OPEN-01) nhận 200 nhưng **không kết luận được** khi B2 (không kiểm email trùng) chưa sửa |
| TC-FR01-037 | Body login không chứa mật khẩu gốc `Se02Plain!9` | 200; `user` gồm `id, name, email, password, role, login_attempts, locked_until, reset_token, shipping_address, phone`; `user.password` = mật khẩu gốc | Nghi bug SUT — nhóm **B3** | SEC-01: mật khẩu không lưu plaintext — giá trị trả về bằng đúng mật khẩu đã gửi cho thấy mật khẩu lưu dạng plaintext. Response còn lộ `reset_token` (liên quan SEC-07). TC-FR01-038 pass: danh sách admin không trả `password` |
| TC-FR01-043 | Token tài khoản mới gọi `GET /api/admin/users` → 403 | Đăng ký với `role: admin` → 200; login trả `role` = `user` (field `role` bị bỏ qua — GAP-07 đúng); nhưng `GET /api/admin/users` với token role user → **200** | Nghi bug SUT — nhóm **B4** | SEC-03: API admin phải kiểm `role = 'admin'`, không chỉ kiểm token. Lỗi nằm ở API admin, không phải ở đăng ký |
| TC-FR01-050 | Mọi phần tử có `email` là string, không có `password` | 200; `data[7]` (`id` 8) có `email` = `null`; không phần tử nào có `password` | Nghi bug SUT — **hệ quả của B1** | Phần tử lỗi là tài khoản do TC-FR01-006 tạo khi server nhận đăng ký thiếu email. Giả định GĐ-6.1 đúng (mảng user có `id`, `email`, `name`). Lưu ý: test phụ thuộc dữ liệu do test khác tạo trong cùng lần chạy |
| TC-FR01-EXT-05 | 400 / 415, không 5xx | **500**, body HTML có thông báo `TypeError: Cannot destructure property 'name' of 'req.body' as it is undefined` | Nghi bug SUT — nhóm **B5** | GAP-05: lỗi đầu vào không được trả 5xx. Response còn lộ chi tiết lỗi server |
| TC-FR01-032, 033 | — | PRE (mật khẩu yếu) nhận 200 thay vì 400 | **Tiền điều kiện không đạt** — không kết luận | Nguyên nhân là B1 (đã ghi ở 012, 015). Cần chạy lại sau khi B1 được sửa |
| TC-FR01-044 | — | Request mật khẩu yếu nhận 200 thay vì 400 | **Tiền điều kiện không đạt** — không kết luận phần SEC-01 | Như trên (TC-FR01-015) |

Nhóm bug đề xuất (người dùng quyết định có tạo GitHub Issue hay không):

| Nhóm | Mô tả | Test làm bằng chứng | Yêu cầu |
| --- | --- | --- | --- |
| B1 | `POST /api/register` không kiểm tra dữ liệu đầu vào (`name`, `email`, `password`, `confirm_password`) | 002–012, 015–018, 026–028, 039, 047, EXT-02 → EXT-04; hệ quả: 050, và 032 / 033 / 044 không kết luận được | FR-01, GAP-01 |
| B2 | Không kiểm email trùng | 030, 048; 031 (OPEN-01) không kết luận được khi B2 chưa sửa | FR-01 |
| B3 | Mật khẩu lưu plaintext; response login trả `password`, `reset_token`… | 037 | SEC-01 (và SEC-07 cho `reset_token`) |
| B4 | API admin cho phép token role user | 043 | SEC-03 |
| B5 | Lỗi đầu vào trả trang lỗi HTML lộ stack trace thay vì JSON: body không phải JSON → **500** (`TypeError: Cannot destructure property 'name' of 'req.body' …`); JSON sai cú pháp → **400** (`SyntaxError: Unexpected end of JSON input …`) | EXT-05 (500, fail); TC-FR01-029 (400 — pass vì test chỉ kiểm status, spec không quy định body lỗi) | GAP-05 (lỗi đầu vào không được 5xx, quy ước HTTP) |

Test Pass nhưng không kết luận / ghi chú thêm:

| ID test | Kết quả | Ghi chú |
| --- | --- | --- |
| TC-FR01-EXT-01 | Pass (401) | **Pass nhưng không kết luận về giới hạn 72 byte** — mật khẩu lưu plaintext (B3), không qua bcrypt nên không có cắt chuỗi 72 byte để kiểm. Chạy lại sau khi sửa B3 |
| TC-FR01-031 | Pass (200, test quan sát OPEN-01) | **Không kết luận được** khi B2 (không kiểm email trùng) chưa sửa: server nhận cả email trùng y hệt nên việc nhận email khác hoa thường không nói gì về OPEN-01. Chạy lại sau khi sửa B2 |
| TC-FR01-029 | Pass (400) | Status đúng nhưng body là trang lỗi HTML lộ stack trace — đã gộp vào **B5** |

## 3. Tổng kết

| Request | Assertion | Pass | Fail | Test (TC) pass | Test (TC) fail |
| --- | --- | --- | --- | --- | --- |
| 75 (2 Setup + 12 PRE + 61 request test) | 280 | 243 | 37 | 24 / 56 | 32 / 56 (29 nghi bug SUT, 3 tiền điều kiện không đạt, 0 nghi test sai) |

Lưu ý cho lần chạy sau: lần chạy này tạo thêm khoảng 50 tài khoản (kể cả tài khoản `email` = `null`), nên cần khởi động lại backend trước lần chạy tiếp để TC-FR01-050 không bị ảnh hưởng bởi dữ liệu cũ. Skill không sửa file audited, không tạo bug hay GitHub Issue; cột Kết quả chạy / Bug ID do người dùng cập nhật.

## Ghi chú cho giai đoạn trước

- `07_export.md` (đã duyệt): TC-FR01-050 kiểm schema trên **mọi** phần tử của `GET /api/admin/users`, nên kết quả phụ thuộc dữ liệu do test khác (TC-FR01-006) tạo trong cùng lần chạy. Nếu muốn tách lỗi, có thể cân nhắc ở bản audit: giữ nguyên (lỗi dữ liệu là hệ quả thật của B1) hoặc chạy 050 trên dữ liệu vừa reset.

## Phản hồi người duyệt

### Lượt 1 — 2026-12-08 10:14

> Sửa 08_run.md:
> 1. EXT-01: ghi "Pass nhưng không kết luận về giới hạn 72 byte — mật khẩu lưu plaintext (B3), không qua bcrypt; chạy lại sau khi sửa B3".
> 2. TC-031 (OPEN-01): ghi "không kết luận được khi B2 (không kiểm email trùng) chưa sửa".
> 3. Gộp quan sát TC-029 (400 kèm stack trace HTML) vào B5; mô tả B5: lỗi đầu vào trả trang lỗi HTML lộ stack trace (EXT-05: 500, TC-029: 400).

Thay đổi đã áp dụng:
- Thay đoạn "Quan sát thêm" bằng bảng "Test Pass nhưng không kết luận / ghi chú thêm": EXT-01 (không kết luận giới hạn 72 byte do B3), TC-FR01-031 (không kết luận khi B2 chưa sửa), TC-FR01-029 (gộp vào B5).
- Dòng phân loại TC-FR01-030, 048 và dòng B2 trong bảng nhóm bug: 031 ghi "không kết luận được khi B2 chưa sửa".
- B5: mô tả lại thành "lỗi đầu vào trả trang lỗi HTML lộ stack trace", bằng chứng EXT-05 (500) và TC-FR01-029 (400).
- Câu tóm tắt đầu file ghi rõ EXT-01 và 031 pass nhưng không kết luận. Số liệu Pass/Fail không đổi.

### Lượt 2 — 2026-12-08 10:19

> Duyệt

Thay đổi đã áp dụng: không có. Giai đoạn 8 đã duyệt; file không sửa thêm. Skill không sửa file audited, không tạo GitHub Issue — người dùng cập nhật cột Kết quả chạy / Bug ID.
