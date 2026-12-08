# FR01 — POST /api/register — Giai đoạn 7: Export

| Mục | Giá trị |
| --- | --- |
| Đầu vào | `hw06/testcases/audited/FR01_audited.md` (50 test AI: 27 VALID, 23 INCOMPLETE, 0 INVALID; mục 5: 6 test EXT `TC-FR01-EXT-01` → `06`) |
| Collection | `hw06/postman/collections/23120409_HW06_API_Testing.postman_collection.json`, folder `FR-01 Register` |
| Items | `hw06/testcases/ai_generated/FR01/07_items.json` (73 request) |
| merge_folder.js | Lần export 2: `Requests : before 65 -> after 73 (PRE: 12, TC: 61)`; `JSON valid : yes (re-parsed after write)` (lần 1: `before 0 -> after 65 (PRE: 10, TC: 55)`) |
| Data file | Không dùng (TC-FR01-019 → 025 là 7 request riêng theo bản audit) |
| JSON hợp lệ | Có (đã parse lại sau khi ghi). Đã so với bản commit: `info`, script cấp collection (`X-Student-Id`), biến collection, `00 Setup`, `FR-09 Apply Coupon`, `FR-17 Coupon Management` giữ nguyên; chỉ folder `FR-01 Register` thay đổi |
| Trạng thái | Đã duyệt (lần export 2: 2026-12-08 09:28; lần export 1: 2026-12-08 09:18) |

Cách dựng request:
- **Không đọc `backend/`**; request và assertion lấy từ cột Request / Kết quả mong đợi của file audited (bản đã sửa với test INCOMPLETE).
- **Email biến:** test nhiều bước sinh email một lần trong pre-request (`pm.collectionVariables.set('st04Email', 'st04.' + Date.now() + '@domain.com')`) và mọi bước sau dùng `{{st04Email}}`; test một bước dùng `{{$timestamp}}` như bản audit. TC-FR01-031 tạo `{{st04EmailUpper}}` bằng `.toUpperCase()` trong pre-request.
- **Request `PRE TC-FR01-NNN`** đặt ngay trước test, kiểm status kỳ vọng của bước chuẩn bị và đặt cờ `tcNNN_pre_ok = 'yes'` khi đạt (cờ được reset `'no'` ở pre-request mỗi lần chạy).
- **Tiền điều kiện không đạt:** nếu cờ không phải `'yes'`, request test chỉ ghi **một** assertion fail tên `TC-FR01-NNN tiền điều kiện không đạt — không kết luận` thay cho các assertion thật. Lý do: `summarize_run.js` tính assertion bị `skip` là pass, nên dùng fail có tên rõ để giai đoạn 8 nhận ra và phân loại "tiền điều kiện không đạt", không coi là bug SUT. TC-FR01-044 áp dụng cùng cách khi chính request trả khác 400.
- **EXT:** export mọi test `TC-FR01-EXT-NN` theo SKILL.md (cột Nhãn audit của EXT để trống — không dùng làm điều kiện). Cờ tiền điều kiện của EXT: `ext01_pre_ok`, `ext06_pre_ok`. TC-FR01-EXT-01 dựng mật khẩu bằng code (`'Aa1!' + 'x'×76` và `'Aa1!' + 'x'×68 + 'y'×8`, đã kiểm 80 ký tự, 72 ký tự đầu trùng nhau) và khớp chuỗi trong file audited. TC-FR01-EXT-05 gửi header `Content-Type: text/plain`, không kiểm `Content-Type` response (bản audit không yêu cầu JSON).
- **Kiểm tra sau** (TC-FR01-041, 042, 043, 045): request riêng tên `TC-FR01-NNN [kiểm tra sau] ...` (cùng ID nên `summarize_run.js` hiện thành nhiều dòng cùng ID test). Bước đăng ký đặt cờ `tcNNN_main_ok` / `tc043_registered`; bước kiểm tra sau fail "tiền điều kiện không đạt" (041, 045) hoặc bị bỏ qua bằng `pm.execution.skipRequest()` (042, 043 — theo bản audit "kiểm tra sau (nếu 200)").
- **Token:** `{{adminToken}}` lấy từ `SETUP-01 Login admin` (folder `00 Setup`, `run_newman.ps1 -Folder` tự thêm). Không có request nào đăng nhập sai trên `admin@eshop.com` / `test@eshop.com`. TC-FR01-043 lưu token tài khoản mới vào `{{se08Token}}`.
- **Header `X-Student-Id`** không khai báo trong request; script cấp collection tự gắn.
- **Không 5xx:** `pm.expect(code).to.be.below(500)`. **Không lộ lỗi SQL** (039, 040): body không khớp `/sqlite|syntax error|sql error/i` (quy ước, tài liệu không nêu).

## 1. Ánh xạ test → request

| ID test | Tên request | Request chuẩn bị (PRE) | Assertion chính | Data file (cột) |
| --- | --- | --- | --- | --- |
| TC-FR01-001 | `TC-FR01-001 Đăng ký hợp lệ với body cơ sở` | — | status 200; Content-Type JSON; message đúng spec 1.1; id là số nguyên | không dùng |
| TC-FR01-002 | `TC-FR01-002 Thiếu field name` | — | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-003 | `TC-FR01-003 name rỗng` | — | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-004 | `TC-FR01-004 name chỉ gồm khoảng trắng` | — | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-005 | `TC-FR01-005 name sai kiểu (số)` | — | status 400; Content-Type JSON; response là JSON; không 5xx | không dùng |
| TC-FR01-006 | `TC-FR01-006 Thiếu field email` | — | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-007 | `TC-FR01-007 Email thiếu @` | — | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-008 | `TC-FR01-008 Email thiếu phần tên trước @` | — | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-009 | `TC-FR01-009 Email thiếu domain sau @` | — | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-010 | `TC-FR01-010 Email chứa khoảng trắng` | — | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-011 | `TC-FR01-011 Thiếu field password` | — | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-012 | `TC-FR01-012 Mật khẩu 7 ký tự (min - 1)` | — | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-013 | `TC-FR01-013 Mật khẩu 8 ký tự (min)` | — | status 200; Content-Type JSON; message đúng spec 1.1; id là số nguyên | không dùng |
| TC-FR01-014 | `TC-FR01-014 Mật khẩu 9 ký tự (min + 1)` | — | status 200; Content-Type JSON; message đúng spec 1.1; id là số nguyên | không dùng |
| TC-FR01-015 | `TC-FR01-015 Mật khẩu thiếu chữ hoa` | — | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-016 | `TC-FR01-016 Mật khẩu thiếu chữ thường` | — | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-017 | `TC-FR01-017 Mật khẩu thiếu chữ số` | — | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-018 | `TC-FR01-018 Mật khẩu chỉ có ký tự đặc biệt ngoài tập (#)` | — | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-019 | `TC-FR01-019 Mật khẩu có ký tự đặc biệt @` | — | status 200; Content-Type JSON; message đúng spec 1.1; id là số nguyên | không dùng |
| TC-FR01-020 | `TC-FR01-020 Mật khẩu có ký tự đặc biệt $` | — | status 200; Content-Type JSON; message đúng spec 1.1; id là số nguyên | không dùng |
| TC-FR01-021 | `TC-FR01-021 Mật khẩu có ký tự đặc biệt !` | — | status 200; Content-Type JSON; message đúng spec 1.1; id là số nguyên | không dùng |
| TC-FR01-022 | `TC-FR01-022 Mật khẩu có ký tự đặc biệt %` | — | status 200; Content-Type JSON; message đúng spec 1.1; id là số nguyên | không dùng |
| TC-FR01-023 | `TC-FR01-023 Mật khẩu có ký tự đặc biệt *` | — | status 200; Content-Type JSON; message đúng spec 1.1; id là số nguyên | không dùng |
| TC-FR01-024 | `TC-FR01-024 Mật khẩu có ký tự đặc biệt ?` | — | status 200; Content-Type JSON; message đúng spec 1.1; id là số nguyên | không dùng |
| TC-FR01-025 | `TC-FR01-025 Mật khẩu có ký tự đặc biệt &` | — | status 200; Content-Type JSON; message đúng spec 1.1; id là số nguyên | không dùng |
| TC-FR01-026 | `TC-FR01-026 Thiếu field confirm_password` | — | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-027 | `TC-FR01-027 confirm_password khác password` | — | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-028 | `TC-FR01-028 confirm_password chỉ khác hoa thường` | — | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-029 | `TC-FR01-029 Body JSON sai cú pháp` | — | status 400; không 5xx | không dùng |
| TC-FR01-030 | `TC-FR01-030 Đăng ký trùng email tài khoản mặc định` | — | status thuộc [400, 409]; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-031 | `TC-FR01-031 Email trùng khác hoa thường (quan sát OPEN-01)` | `PRE TC-FR01-031 Đăng ký email st04` | không 5xx; quan sát OPEN-01: status | không dùng |
| TC-FR01-032 | `TC-FR01-032 Đăng ký bị từ chối thì login thất bại` | `PRE TC-FR01-032 Đăng ký bị từ chối (thiếu chữ hoa)` | không phải 200; không có token | không dùng |
| TC-FR01-033 | `TC-FR01-033 Email của lần đăng ký bị từ chối vẫn dùng được` | `PRE TC-FR01-033 Đăng ký bị từ chối (mật khẩu 7 ký tự)` | status 200; Content-Type JSON; message đúng spec 1.1; id là số nguyên | không dùng |
| TC-FR01-034 | `TC-FR01-034 Hai lần đăng ký nhận id khác nhau` | `PRE TC-FR01-034 Đăng ký tài khoản st07a` | status 200; id là số nguyên; id khác lần đăng ký trước | không dùng |
| TC-FR01-035 | `TC-FR01-035 Tài khoản mới có trong danh sách admin` | `PRE TC-FR01-035 Đăng ký email st08` | status 200; response là mảng (giả định GĐ-6.1); có tài khoản vừa đăng ký; id khớp id lúc đăng ký | không dùng |
| TC-FR01-036 | `TC-FR01-036 Response đăng ký không trả mật khẩu` | — | status 200; không có field password, confirm_password; body không chứa `Password123!` | không dùng |
| TC-FR01-037 | `TC-FR01-037 Login tài khoản mới không trả mật khẩu gốc` | `PRE TC-FR01-037 Đăng ký email se02` | status 200; có token; body không chứa `Se02Plain!9`; user.password (nếu có) khác mật khẩu gốc | không dùng |
| TC-FR01-038 | `TC-FR01-038 Danh sách admin không chứa mật khẩu gốc` | `PRE TC-FR01-038 Đăng ký email se03` | status 200; body không chứa `Se03Plain!9` | không dùng |
| TC-FR01-039 | `TC-FR01-039 SQLi tautology trong email (lớp validate)` | — | status 400; Content-Type JSON; response là JSON; body không chứa thông báo lỗi SQL | không dùng |
| TC-FR01-040 | `TC-FR01-040 Email hợp lệ chứa dấu nháy đơn` | — | status thuộc [200, 400]; không 5xx; response là JSON; body không chứa thông báo lỗi SQL | không dùng |
| TC-FR01-041 | `TC-FR01-041 Payload SQL trong name được lưu như dữ liệu`<br>`TC-FR01-041 [kiểm tra sau] name lưu nguyên văn trong danh sách admin` | — | không 5xx; status 200; Content-Type JSON; message đúng spec 1.1; id là số nguyên; response là mảng (giả định GĐ-6.1); có tài khoản vừa đăng ký; name nguyên văn | không dùng |
| TC-FR01-042 | `TC-FR01-042 Payload SQL trong password`<br>`TC-FR01-042 [kiểm tra sau] login bằng đúng mật khẩu chứa payload` | — | status 200; không 5xx; có token; (bỏ qua nếu bước trước không 200) | không dùng |
| TC-FR01-043 | `TC-FR01-043 Gửi role admin khi đăng ký`<br>`TC-FR01-043 [kiểm tra sau] login tài khoản se08`<br>`TC-FR01-043 [kiểm tra sau] token se08 gọi API admin` | — | status thuộc [200, 400]; không 5xx; status 200; (bỏ qua nếu bước trước không 200); token se08 không dùng được API admin (403); không phải 200 | không dùng |
| TC-FR01-044 | `TC-FR01-044 Response lỗi không lặp lại mật khẩu` | — | status 400; response là JSON; body không chứa `se09plain!9` | không dùng |
| TC-FR01-045 | `TC-FR01-045 Payload script trong name`<br>`TC-FR01-045 [kiểm tra sau] name lưu nguyên văn, response JSON` | — | status 200; không 5xx; Content-Type JSON; response là mảng (giả định GĐ-6.1); có tài khoản vừa đăng ký; name nguyên văn | không dùng |
| TC-FR01-046 | `TC-FR01-046 Schema REGISTER_200` | — | status 200; Content-Type JSON; schema REGISTER_200 | không dùng |
| TC-FR01-047 | `TC-FR01-047 Thiếu ký tự đặc biệt, response lỗi là JSON` | — | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-048 | `TC-FR01-048 Đăng ký lại email vừa đăng ký` | `PRE TC-FR01-048 Đăng ký email sc04` | status thuộc [400, 409]; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-049 | `TC-FR01-049 Login tài khoản mới, schema LOGIN_200` | `PRE TC-FR01-049 Đăng ký email sc05` | status 200; Content-Type JSON; schema LOGIN_200 | không dùng |
| TC-FR01-050 | `TC-FR01-050 Danh sách admin, schema ADMIN_USERS_200` | `PRE TC-FR01-050 Đăng ký email sc06` | status 200; Content-Type JSON; schema ADMIN_USERS_200 (giả định) | không dùng |
| TC-FR01-EXT-01 | `TC-FR01-EXT-01 Mật khẩu dài hơn 72 byte, đổi phần đuôi thì không đăng nhập được` | `PRE TC-FR01-EXT-01 Đăng ký mật khẩu 80 ký tự` | không phải 200 (nếu 200: chỉ so 72 byte đầu); không có token | không dùng |
| TC-FR01-EXT-02 | `TC-FR01-EXT-02 email sai kiểu (mảng)` | — | status 400; không 5xx; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-EXT-03 | `TC-FR01-EXT-03 password và confirm_password là null` | — | status 400; không 5xx; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-EXT-04 | `TC-FR01-EXT-04 Body rỗng` | — | status 400; không 5xx; Content-Type JSON; response là JSON | không dùng |
| TC-FR01-EXT-05 | `TC-FR01-EXT-05 Content-Type text/plain với body JSON hợp lệ` | — | status thuộc [400, 415]; không 5xx | không dùng |
| TC-FR01-EXT-06 | `TC-FR01-EXT-06 Tên tiếng Việt có dấu lưu nguyên văn` | `PRE TC-FR01-EXT-06 Đăng ký tên tiếng Việt có dấu` | status 200; response là mảng (giả định GĐ-6.1); có tài khoản vừa đăng ký; name đúng từng ký tự | không dùng |

## 2. Test bị bỏ qua

| ID test | Nhãn audit | Lý do bỏ qua |
| --- | --- | --- |
| — | — | Không có: 50/50 test AI có nhãn VALID hoặc INCOMPLETE, không có INVALID hay chưa có nhãn; 6/6 test EXT được export |

Test lỗi chỉ kiểm status + JSON vì **spec không quy định body lỗi** (GAP-05): TC-FR01-002 → 012, 015 → 018, 026 → 028, 030, 039, 047, 048 (status + `Content-Type` JSON + parse JSON), 044 (thêm không chứa mật khẩu), 040 (200/400, parse JSON). TC-FR01-EXT-02 → EXT-04 cũng chỉ kiểm status 400 + không 5xx + JSON; EXT-05 chỉ kiểm 400/415 + không 5xx. TC-FR01-029 (JSON sai cú pháp) chỉ kiểm 400 và không 5xx, không ép body JSON (theo bản audit).

Assertion phụ thuộc giả định **GĐ-6.1** (response `GET /api/admin/users` là mảng user có `id`, `email`, `name`): TC-FR01-035, 041, 045, 050, EXT-06. Nếu giả định sai, các test này fail ở assertion "response là mảng (giả định GĐ-6.1)" / schema — cần xét lại giả định trước khi ghi bug.

## 3. Thống kê

| Tổng trong audited | Export | Bỏ qua | Request PRE | Request dùng data file |
| --- | --- | --- | --- | --- |
| 50 + 6 EXT | 56 test → 61 request test (5 request "kiểm tra sau") | 0 | 12 | 0 |

## Ghi chú cho giai đoạn trước

- Lần export 2 do người dùng gọi lại `/api-test-generator export FR-01` sau khi thêm 6 test EXT vào mục 5 của file audited; file này được cập nhật lại cho lần export mới (lượt duyệt của lần 1 giữ nguyên bên dưới). Bảng 50 test AI và nhãn không đổi so với lần 1 (27 VALID, 23 INCOMPLETE).

## Phản hồi người duyệt

### Lượt 1 — 2026-12-08 09:18

> Duyệt

Thay đổi đã áp dụng: không có. Giai đoạn 7 đã duyệt; file và collection không sửa thêm. Chờ người dùng gọi `/api-test-generator run FR-01`.

### Lần export 2 — 2026-12-08 09:26

> /api-test-generator export FR-01

Thay đổi đã áp dụng:
- Thêm 6 test EXT (`TC-FR01-EXT-01` → `06`) vào `07_items.json`: 8 request (2 PRE, 6 test); gộp lại folder `FR-01 Register` bằng `merge_folder.js` (65 → 73 request). Các request TC-FR01-001 → 050 không đổi.
- Cập nhật bảng đầu file, mục 1 (thêm 6 dòng EXT), mục 2, mục 3, ghi chú. Trạng thái về "Chờ duyệt".

### Lượt 2 — 2026-12-08 09:28

> Duyệt

Thay đổi đã áp dụng: không có. Lần export 2 đã duyệt; file và collection không sửa thêm. Chờ người dùng gọi `/api-test-generator run FR-01`.
