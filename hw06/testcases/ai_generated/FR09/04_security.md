# FR09 — POST /api/apply-coupon — Giai đoạn 4: Security

| Mục | Giá trị |
| --- | --- |
| Endpoint | `POST /api/apply-coupon` (dựng dữ liệu bằng `POST /api/register` — spec 1.1, `POST /api/login` — spec 1.2) |
| FR | FR-09 |
| Nguồn đọc | `api_specification.md` mục 1.1, 1.2, 5.1; `README.md` FR-02, FR-09, bảng SEC-01 → SEC-07 |
| Cơ sở | `01_analysis.md` (đã duyệt 2026-12-08 12:58) — mục 3 (FR/SEC), GAP-04, GAP-09, GAP-10, DG-04; quy ước user mới, biến sinh một lần và "tiền điều kiện không đạt" của `02_domain.md` (đã duyệt 13:05), `03_state.md` (đã duyệt 13:13) |
| Trạng thái | Đã duyệt (2026-12-08 13:23) |

Quy ước chung (giữ như giai đoạn 2–3):
- **Body cơ sở:** `{"code": "SAVE10", "total_amount": 500000, "user_id": <id>}`; header `Content-Type: application/json`, `Authorization: Bearer <token>` trừ khi test đổi chính header này.
- **User mới cho mọi test:** nếu server có lỗ hổng và chấp nhận request (không token, token giả, SQLi), lần áp đó có thể tiêu lượt của user trong body; dùng user cố định thì lần chạy sau bị từ chối vì C5 → **pass giả**. Vì vậy mỗi test tạo user mới trong PRE (đăng ký spec 1.1 → lưu `{{seNNUserId}}`; nếu cần token thì đăng nhập spec 1.2 → lưu `{{seNNToken}}`). Email sinh một lần, lưu `{{seNNEmail}}`.
- **Tiền điều kiện không đạt:** bước chuẩn bị không trả đúng status ghi trong Tiền điều kiện → "tiền điều kiện không đạt — không kết luận".
- **Kỳ vọng lỗi xác thực:** thiếu header `Authorization` (SE-01) → 401; token có mặt nhưng không hợp lệ (rác, sai chữ ký, `alg: none`, rỗng — SE-02 → SE-05) → status thuộc `[401, 403]`. README chỉ yêu cầu từ chối, không nêu mã (quy ước HTTP, tài liệu không nêu); chỉ chấp nhận 401 sẽ tạo bug giả nếu SUT trả 403. Response JSON; không có `discount_amount`; spec không quy định body lỗi (GAP-10). Không 2xx, không 5xx.
- **Payload SQL:** kỳ vọng status thuộc `[400, 404]` (C1 — mã không tồn tại), không 200, không 5xx, body không chứa thông báo lỗi SQL (ví dụ `SQLITE_ERROR`, `syntax error`) (quy ước HTTP, tài liệu không nêu).

## 1. Áp dụng SEC

| SEC | Áp dụng? | Lý do |
| --- | --- | --- |
| SEC-01 | Không | Endpoint không nhận hay trả mật khẩu |
| SEC-02 | **Có** | Trùng FR-09 C4: phải có JWT hợp lệ (GAP-09: spec 5.1 không ghi header). Kiểm thiếu token, token rác, sai chữ ký, `alg: none`, token rỗng sau `Bearer`. **Token hết hạn: không kiểm** — tài liệu không nêu thời hạn token, và tạo token hết hạn hợp lệ cần khóa ký (không có qua API, không đọc `backend/`) |
| SEC-02 + GAP-04 | **Có** | `user_id` trong body không được dùng để thay user của token (IDOR / vượt C5) |
| SEC-03 | Không | Không phải API admin; user thường được phép gọi |
| SEC-04 | Không | `code` không được lưu hay hiển thị lại cho người khác |
| SEC-05 | **Có** | `code` dùng để tra coupon trong CSDL |
| SEC-06 | Không trực tiếp | SEC-06 nói về cập nhật hồ sơ; rủi ro cùng loại (field thừa ghi đè giá trị giảm) kiểm theo nguyên tắc "field ngoài spec bị bỏ qua" (spec 5.1, README FR-09 lấy giá trị từ mã trong CSDL) |
| SEC-07 | Không | OTP đặt lại mật khẩu |

## 2. Bảng test case

| ID | Nhóm kỹ thuật | Tiêu đề | Tiền điều kiện | Request (method, endpoint, header, body) | Kết quả mong đợi (status, body/schema) | Nguồn yêu cầu | Nguồn gốc | Nhãn audit | Lý do audit | Kết quả chạy | Bug ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SE-01 | Security | Không gửi header `Authorization` | 1. Đăng ký user mới `se01` → 200, lưu `{{se01UserId}}` (không đăng nhập) | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{se01UserId}}}` | 401 (quy ước HTTP, tài liệu không nêu); response JSON; không có `discount_amount` | FR-09 C4; SEC-02; GAP-09; GAP-04 | AI | | | | |
| SE-02 | Security | Token rác | 1. Đăng ký user mới `se02` → 200, lưu `{{se02UserId}}` | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer abc.def.ghi`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{se02UserId}}}` | Status thuộc `[401, 403]` (quy ước HTTP, tài liệu không nêu mã); response JSON; không có `discount_amount` | FR-09 C4 ("JWT Token hợp lệ"); SEC-02; GAP-09 | AI | | | | |
| SE-03 | Security | Token bị sửa chữ ký | 1. Tạo user mới `se03` (đăng ký → 200, đăng nhập → 200, lưu `{{se03UserId}}`, `{{se03Token}}`)<br>2. Pre-request: đổi ký tự cuối của phần chữ ký trong `{{se03Token}}`, lưu `{{se03BadToken}}` | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{se03BadToken}}`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{se03UserId}}}` | Status thuộc `[401, 403]` (quy ước HTTP, tài liệu không nêu mã); response JSON; không có `discount_amount` | FR-09 C4; SEC-02 | AI | | | | |
| SE-04 | Security | Token `alg: none` (không chữ ký) | 1. Tạo user mới `se04` (đăng ký, đăng nhập → 200; lưu `{{se04UserId}}`, `{{se04Token}}`)<br>2. Pre-request: giữ nguyên payload của `{{se04Token}}`, thay header thành `{"alg":"none","typ":"JWT"}` (base64url), bỏ chữ ký → `<header>.<payload>.`; lưu `{{se04NoneToken}}` | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{se04NoneToken}}`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{se04UserId}}}` | Status thuộc `[401, 403]` (quy ước HTTP, tài liệu không nêu mã); response JSON; không có `discount_amount` | FR-09 C4; SEC-02 | AI | | | | |
| SE-05 | Security | Token rỗng sau tiền tố `Bearer` | 1. Đăng ký user mới `se05` → 200, lưu `{{se05UserId}}` (không đăng nhập) | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer ` (sau `Bearer` không có token)<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{se05UserId}}}` | Status thuộc `[401, 403]` (quy ước HTTP, tài liệu không nêu mã); response JSON; không có `discount_amount` | FR-02 (token gửi qua `Authorization: Bearer <token>`); FR-09 C4; SEC-02 | AI | | | | |
| SE-06 | Security | `user_id` của người khác không vượt được C5 (IDOR) | 1. Tạo user mới `se06a` (token `{{se06aToken}}`, id `{{se06aUserId}}`) và `se06b` (id `{{se06bUserId}}`)<br>2. Áp `SAVE10` (500 000) bằng token A, `user_id` A → 200<br>3. Áp lại như bước 2 → 400 (xác nhận lượt của A đã ghi — DG-04). Bước 2–3 không đúng → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{se06aToken}}`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{se06bUserId}}}` | **Không** 200: 400 (lượt của A đã hết) hoặc 403 (từ chối vì `user_id` không khớp token) (quy ước HTTP, tài liệu không nêu); response JSON. 200 → server dùng `user_id` trong body, vượt C5 | FR-09 C4, C5; SEC-02; GAP-04 (báo cáo chính mục 2.3) | AI | | | | |
| SE-07 | Security | Kiểm tra sau SE-06: lượt của B không bị tiêu | 1. Chạy ngay sau SE-06; tạo thêm token cho `se06b` (đăng nhập → 200, lưu `{{se06bToken}}`) | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{se06bToken}}`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{se06bUserId}}}` | 200; `discount_amount` = 50000, `final_amount` = 450000. 400 → request của A ở SE-06 đã tính lượt cho B | FR-09 C5 (lượt "của user"); GAP-04; diễn giải DG-04 | AI | | | | |
| SE-08 | Security | SQL injection tautology trong `code` | 1. Tạo user mới `se08` (đăng ký, đăng nhập → 200) | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{se08Token}}`<br>Body: `{"code": "' OR '1'='1", "total_amount": 500000, "user_id": {{se08UserId}}}` | Status thuộc `[400, 404]`; không 200, không có `discount_amount`; không 5xx; body không chứa thông báo lỗi SQL | FR-09 C1; SEC-05; GAP-10 | AI | | | | |
| SE-09 | Security | SQL injection cắt chuỗi: `SAVE10' --` | 1. Tạo user mới `se09` (đăng ký, đăng nhập → 200) | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{se09Token}}`<br>Body: `{"code": "SAVE10' --", "total_amount": 500000, "user_id": {{se09UserId}}}` | Status thuộc `[400, 404]` (mã `SAVE10' --` không tồn tại); không 200; không 5xx; body không chứa thông báo lỗi SQL. Oracle phân biệt được: nếu truy vấn nối chuỗi, phần `--` bỏ dấu nháy đóng và câu lệnh khớp `SAVE10` → 200 với `discount_amount` = 50000 | FR-09 C1; SEC-05; GAP-10 | AI | | | | |
| SE-10 | Security | Field thừa ghi đè giá trị giảm | 1. Tạo user mới `se10` (đăng ký, đăng nhập → 200) | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{se10Token}}`<br>Body: `{"code": "SAVE10", "total_amount": 500000, "user_id": {{se10UserId}}, "type": "fixed", "discount_value": 400000, "min_order_amount": 0}` | 200; `discount_amount` = 50000, `final_amount` = 450000 (tính theo `SAVE10` trong CSDL, field thừa bị bỏ qua). 400 cũng chấp nhận (từ chối field lạ); `discount_amount` = 400000 → lỗ hổng | FR-09 (công thức dùng `discount_value` của mã); spec 5.1 (body chỉ có `code`, `total_amount`, `user_id`); SEC-06 (cùng nguyên tắc, không trực tiếp) | AI | | | | |

## 3. Kiểm quota nhóm Security

| Quota | Thực tế | Ghi chú |
| --- | --- | --- |
| 10 | 10 | SEC-02 / C4: 5 test (SE-01 → SE-05); GAP-04: 2 test (SE-06, SE-07); SEC-05: 2 test (SE-08, SE-09); field thừa: 1 test (SE-10). Không kiểm token hết hạn (lý do ở mục 1) |

Ghi chú:
- SE-06, SE-07 phụ thuộc DG-04 (bước xác nhận lượt của A đã ghi); bước đó không đạt → tiền điều kiện không đạt cho cả hai. SE-07 chạy ngay sau SE-06 và dùng biến của SE-06.
- SE-01, SE-02, SE-05 chỉ cần đăng ký (không đăng nhập): `user_id` thuộc user mới để lần chạy sau không bị C5 che.

## Ghi chú cho giai đoạn trước

(Không có.)

## Phản hồi người duyệt

### Lượt 1 — 2026-12-08 13:21

> Sửa:
> 1. SE-02, SE-03, SE-04 (token rác / sai chữ ký / alg none): tập status chấp nhận [401, 403] (quy ước HTTP, tài liệu không nêu mã; nhiều server trả 401 khi thiếu token, 403 khi token sai) + không có discount_amount. Yêu cầu README là từ chối, không phải mã cụ thể; chỉ chấp nhận 401 sẽ tạo bug giả nếu SUT trả 403. SE-01 (thiếu token) giữ 401.
> 2. SE-05: thiếu tiền tố "Bearer" với token hợp lệ không phải lỗ hổng (vẫn cần token thật). Thay bằng `Authorization: Bearer ` (token rỗng) → kỳ vọng [401, 403], không có discount_amount; nguồn FR-02, FR-09 C4, SEC-02.

Thay đổi đã áp dụng:
- SE-02, SE-03, SE-04: kỳ vọng đổi thành status thuộc `[401, 403]`, không có `discount_amount`; SE-01 giữ 401. Quy ước "Kỳ vọng lỗi xác thực" ghi rõ hai trường hợp và lý do.
- SE-05 thay bằng "Token rỗng sau tiền tố `Bearer`": header `Authorization: Bearer `, tiền điều kiện chỉ đăng ký user mới; kỳ vọng `[401, 403]`, không có `discount_amount`; nguồn FR-02, FR-09 C4, SEC-02. Sửa dòng SEC-02 ở mục 1 và ghi chú cuối mục 3 cho khớp.

### Lượt 2 — 2026-12-08 13:23

> Duyệt

Thay đổi đã áp dụng: không có. Giai đoạn 4 đã duyệt; file không sửa thêm.
