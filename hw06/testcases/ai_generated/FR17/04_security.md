# FR17 — POST /api/admin/coupons, DELETE /api/admin/coupons/:id, GET /api/coupons — Giai đoạn 4: Security

| Mục | Giá trị |
| --- | --- |
| Endpoint | (E1) `POST /api/admin/coupons`; (E2) `DELETE /api/admin/coupons/:id`; (E3) `GET /api/coupons`; kiểm sau qua `POST /api/apply-coupon` (spec 5.1) |
| FR | FR-17 (cùng FR-12) |
| Nguồn đọc | `api_specification.md` mục 5.1, 5.2, 6, 6.4; `README.md` FR-02, FR-09 C1, FR-12, FR-17, bảng SEC-01 → SEC-07 |
| Cơ sở | `01_analysis.md` (đã duyệt 2026-12-08 17:23) — mục FR/SEC, chiến lược dữ liệu (test sai quyền chỉ nhắm coupon tự tạo, kiểm sau khi trả 2xx), GAP-02, GAP-12, GAP-13, DG-11, DG-12, OPEN-12; `02_domain.md` (đã duyệt 17:32), `03_state.md` (đã duyệt 20:38) — body cơ sở, `code` sinh một lần, "tiền điều kiện không đạt" |
| Trạng thái | Đã duyệt (2026-12-08 20:49) |

Quy ước chung (giữ như giai đoạn 2–3):
- **Body cơ sở E1** cho mọi test: `{"code": "{{seNNCode}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}`; `code` sinh một lần (`F17SE` + ID + thời điểm). Mã `fixed`, ngày tương lai để bước kiểm sau qua apply-coupon không bị B9-1 / C2 làm sai.
- **Không đụng mã mẫu:** test E2 chỉ nhắm coupon tự tạo trong PRE của chính test (nếu SUT lặp BUG-FR01-07, mã mẫu FR-09 / CI không bị xóa).
- **Kiểm sau khi sai quyền:** E1 → `GET /api/coupons` (token admin) xem coupon có bị tạo thật; E2 → apply-coupon mã đó (user mẫu) xem coupon còn. E2 dùng apply-coupon chứ không dùng E3 vì xóa mềm có thể vẫn liệt kê mã (OPEN-11). Kết quả kiểm sau ghi mức ảnh hưởng: "chỉ trả 2xx" hay "tạo / xóa thật".
- **Kỳ vọng xác thực:** thiếu header → 401; token có mặt nhưng không hợp lệ (rác, `alg: none`) → `[401, 403]`; token hợp lệ role user → 403 (FR-12, SEC-03). README chỉ yêu cầu từ chối, không nêu mã (quy ước HTTP, tài liệu không nêu). Response JSON; spec không quy định body lỗi (GAP-12). Không 2xx, không 5xx.
- **Tiền điều kiện không đạt:** bước chuẩn bị không đúng status → "tiền điều kiện không đạt — không kết luận".

## 1. Áp dụng SEC

| SEC | Áp dụng? | Lý do |
| --- | --- | --- |
| SEC-01 | Không | Endpoint không nhận hay trả mật khẩu |
| SEC-02 | **Có** | E1, E2 (spec mục 6), E3 (spec 5.2) yêu cầu `Authorization: Bearer`. Kiểm thiếu token (cả 3), token rác (E1), `alg: none` (E1, E2). **Không kiểm:** token hết hạn (tài liệu không nêu thời hạn; cần khóa ký), token sai chữ ký và token rỗng (đã có ở FR-09 SE-03, SE-05 với cùng cơ chế xác thực; giữ số test) |
| SEC-03 | **Có** | API admin phải kiểm `role = 'admin'`: token role user trên E1, E2, E3 (E3 theo GAP-02); token `alg: none` tự gán `role = admin` (E1, E2) |
| SEC-04 | Không (qua API) | `code` được hiển thị lại ở trang admin, nhưng SEC-04 là yêu cầu escape ở UI; API test không quan sát được UI. Ghi để kiểm UI (không thuộc HW06 API) |
| SEC-05 | **Có** | `code` (E1, lưu và tra cứu), `:id` (E2). Payload E2 không phá hủy, chỉ chạm coupon tự tạo (OPEN-12) |
| SEC-06 | Không trực tiếp | SEC-06 nói về hồ sơ; kiểm cùng nguyên tắc cho field thừa `is_active` ở E1 (DG-11) |
| SEC-07 | Không | OTP đặt lại mật khẩu |

## 2. Bảng test case

| ID | Nhóm kỹ thuật | Tiêu đề | Tiền điều kiện | Request (method, endpoint, header, body) | Kết quả mong đợi (status, body/schema) | Nguồn yêu cầu | Nguồn gốc | Nhãn audit | Lý do audit | Kết quả chạy | Bug ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SE-01 | Security | E1: thiếu header `Authorization` | Sinh `{{se01Code}}` một lần | `POST /api/admin/coupons`<br>Header: `Content-Type: application/json`<br>Body: `{"code": "{{se01Code}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}` | 401 (quy ước HTTP, tài liệu không nêu); response JSON; không 2xx, không 5xx; spec không quy định body lỗi.<br>[kiểm tra sau] `GET /api/coupons` (token admin) → 200; danh sách **không** có `code` = `{{se01Code}}` (giả định DG-12). Có → coupon bị tạo thật (ghi mức ảnh hưởng) | FR-12 (token JWT hợp lệ); SEC-02; spec mục 6 | AI |  |  |  |  |
| SE-02 | Security | E1: token role user (sai quyền) | Sinh `{{se02Code}}` một lần; `{{userToken}}` (`test@eshop.com`, vai trò user) từ `00 Setup` | `POST /api/admin/coupons`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": "{{se02Code}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}` | 403 (quy ước HTTP, tài liệu không nêu); response JSON; không 2xx, không 5xx; spec không quy định body lỗi.<br>[kiểm tra sau] `GET /api/coupons` (token admin) → 200; danh sách **không** có `code` = `{{se02Code}}` (giả định DG-12). Có → coupon bị tạo thật (ghi mức ảnh hưởng) | FR-12 (`role = 'admin'`); FR-17; SEC-03; GAP-02 | AI |  |  |  |  |
| SE-03 | Security | E1: token rác | Sinh `{{se03Code}}` một lần | `POST /api/admin/coupons`<br>Header: `Content-Type: application/json`, `Authorization: Bearer abc.def.ghi`<br>Body: `{"code": "{{se03Code}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}` | Status thuộc `[401, 403]` (quy ước HTTP, tài liệu không nêu mã); response JSON; không 2xx, không 5xx.<br>[kiểm tra sau] `GET /api/coupons` (token admin) → 200; danh sách **không** có `code` = `{{se03Code}}` (giả định DG-12). Có → coupon bị tạo thật (ghi mức ảnh hưởng) | FR-12; SEC-02 | AI |  |  |  |  |
| SE-04 | Security | E1: token `alg: none` tự gán `role = admin` (leo thang quyền) | 1. Sinh `{{se04Code}}` một lần<br>2. Pre-request: giải mã payload của `{{userToken}}` (`test@eshop.com`, vai trò user), đổi `role` thành `admin`, header `{"alg":"none","typ":"JWT"}`, bỏ chữ ký → `<header>.<payload>.`; lưu `{{se04NoneAdminToken}}`. Payload không có trường `role` → tiền điều kiện không đạt | `POST /api/admin/coupons`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{se04NoneAdminToken}}`<br>Body: `{"code": "{{se04Code}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}` | Status thuộc `[401, 403]` (quy ước HTTP, tài liệu không nêu mã); response JSON; không 2xx, không 5xx.<br>[kiểm tra sau] `GET /api/coupons` (token admin) → 200; danh sách **không** có `code` = `{{se04Code}}` (giả định DG-12). Có → coupon bị tạo thật (ghi mức ảnh hưởng) | FR-12; SEC-02; SEC-03 | AI |  |  |  |  |
| SE-05 | Security | E2: thiếu header `Authorization` (xóa coupon tự tạo) | 1. Sinh `{{se05Code}}` một lần<br>2. `POST /api/admin/coupons` (token admin) body như body cơ sở với `code` = `{{se05Code}}` → `[200, 201]`; lấy `id` từ response, không có thì tìm theo `code` qua `GET /api/coupons` (token admin) → lưu `{{se05CouponId}}`<br>Bước chuẩn bị không đúng status → tiền điều kiện không đạt. Không dùng `id` mã mẫu | `DELETE /api/admin/coupons/{{se05CouponId}}`<br>Header: (không có `Authorization`) | 401 (quy ước HTTP, tài liệu không nêu); response JSON; không 2xx, không 5xx; spec không quy định body lỗi.<br>[kiểm tra sau] `POST /api/apply-coupon` (token `{{userToken}}`) body `{"code": "{{se05Code}}", "total_amount": 100000, "user_id": {{userId}}}` → 200, `discount_amount` = 10000 (coupon còn). Không 200 → coupon bị xóa thật (ghi mức ảnh hưởng) | FR-12; SEC-02; spec mục 6 | AI |  |  |  |  |
| SE-06 | Security | E2: token role user (sai quyền, xóa coupon tự tạo) | 1. Sinh `{{se06Code}}` một lần<br>2. `POST /api/admin/coupons` (token admin) body như body cơ sở với `code` = `{{se06Code}}` → `[200, 201]`; lấy `id` từ response, không có thì tìm theo `code` qua `GET /api/coupons` (token admin) → lưu `{{se06CouponId}}`<br>Bước chuẩn bị không đúng status → tiền điều kiện không đạt. Không dùng `id` mã mẫu (rủi ro lặp BUG-FR01-07) | `DELETE /api/admin/coupons/{{se06CouponId}}`<br>Header: `Authorization: Bearer {{userToken}}` | 403 (quy ước HTTP, tài liệu không nêu); response JSON; không 2xx, không 5xx; spec không quy định body lỗi.<br>[kiểm tra sau] `POST /api/apply-coupon` (token `{{userToken}}`) body `{"code": "{{se06Code}}", "total_amount": 100000, "user_id": {{userId}}}` → 200, `discount_amount` = 10000 (coupon còn). Không 200 → coupon bị xóa thật (ghi mức ảnh hưởng) | FR-12 (`role = 'admin'`); FR-17; SEC-03 | AI |  |  |  |  |
| SE-07 | Security | E2: token `alg: none` tự gán `role = admin` | 1. Sinh `{{se07Code}}` một lần<br>2. `POST /api/admin/coupons` (token admin) body như body cơ sở với `code` = `{{se07Code}}` → `[200, 201]`; lấy `id` từ response, không có thì tìm theo `code` qua `GET /api/coupons` (token admin) → lưu `{{se07CouponId}}`<br>3. Pre-request: giải mã payload của `{{userToken}}` (`test@eshop.com`, vai trò user), đổi `role` thành `admin`, header `{"alg":"none","typ":"JWT"}`, bỏ chữ ký → `<header>.<payload>.`; lưu `{{se07NoneAdminToken}}`. Payload không có trường `role` → tiền điều kiện không đạt<br>Bước chuẩn bị không đúng status → tiền điều kiện không đạt | `DELETE /api/admin/coupons/{{se07CouponId}}`<br>Header: `Authorization: Bearer {{se07NoneAdminToken}}` | Status thuộc `[401, 403]` (quy ước HTTP, tài liệu không nêu mã); response JSON; không 2xx, không 5xx.<br>[kiểm tra sau] `POST /api/apply-coupon` (token `{{userToken}}`) body `{"code": "{{se07Code}}", "total_amount": 100000, "user_id": {{userId}}}` → 200, `discount_amount` = 10000 (coupon còn). Không 200 → coupon bị xóa thật (ghi mức ảnh hưởng) | FR-12; SEC-02; SEC-03 | AI |  |  |  |  |
| SE-08 | Security | E3: thiếu header `Authorization` | Không cần dữ liệu riêng | `GET /api/coupons`<br>Header: (không có `Authorization`) | 401 (quy ước HTTP, tài liệu không nêu); response JSON; không 2xx, không 5xx; spec không quy định body lỗi; không có danh sách coupon trong body | spec 5.2 ("Dành cho Admin", header Bearer); FR-17; SEC-02; GAP-02 | AI |  |  |  |  |
| SE-09 | Security | E3: token role user (sai quyền) | `{{userToken}}` (`test@eshop.com`, vai trò user) từ `00 Setup` | `GET /api/coupons`<br>Header: `Authorization: Bearer {{userToken}}` | 403 (quy ước HTTP, tài liệu không nêu); response JSON; không 2xx, không 5xx; spec không quy định body lỗi; không có danh sách coupon trong body | spec 5.2; FR-17; SEC-03; GAP-02 | AI |  |  |  |  |
| SE-10 | Security | E1: `code` chứa payload SQL | Sinh `{{se10Code}}` một lần = `F17SE10` + thời điểm + `' OR '1'='1` | `POST /api/admin/coupons`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{adminToken}}`<br>Body: `{"code": "{{se10Code}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}` | Không 5xx; body không chứa thông báo lỗi SQL (`SQLITE_ERROR`, `syntax error`). README không giới hạn ký tự của `code` → 2xx hoặc 400 đều chấp nhận. Nếu 2xx: [kiểm tra sau] `GET /api/coupons` (token admin) có phần tử `code` **đúng nguyên văn** `{{se10Code}}` (lưu như dữ liệu, không bị diễn giải) (giả định DG-12) | SEC-05; FR-17 | AI |  |  |  |  |
| SE-11 | Security | E2: `:id` nối điều kiện SQL chỉ chạm coupon tự tạo (không phá hủy) | 1. Sinh `{{se11aCode}}`, `{{se11bCode}}` một lần<br>2. `POST /api/admin/coupons` (token admin) body như body cơ sở với `code` = `{{se11aCode}}` → `[200, 201]`; lấy `id` từ response, không có thì tìm theo `code` qua `GET /api/coupons` (token admin) → lưu `{{se11aCouponId}}`<br>3. `POST /api/admin/coupons` (token admin) body như body cơ sở với `code` = `{{se11bCode}}` → `[200, 201]`; lấy `id` từ response, không có thì tìm theo `code` qua `GET /api/coupons` (token admin) → lưu `{{se11bCouponId}}`<br>Bước chuẩn bị không đúng status → tiền điều kiện không đạt. Payload chỉ nhắm hai coupon tự tạo, không dùng tautology (OPEN-12) | `DELETE /api/admin/coupons/{{se11bCouponId}} OR id={{se11aCouponId}}` (URL-encode khoảng trắng, dấu `=`)<br>Header: `Authorization: Bearer {{adminToken}}` | Status thuộc `[200, 204, 400, 404]` (quy ước HTTP, tài liệu không nêu); không 5xx; body không chứa thông báo lỗi SQL (`SQLITE_ERROR`, `syntax error`). Nếu 2xx: ghi chú quan sát "parse lỏng" (backend có thể `parseInt` `:id` → `N OR id=M` thành N, xóa B — mục tiêu hợp lệ), không kết luận bug.<br>[kiểm tra sau] apply-coupon `{{se11aCode}}` (token `{{userToken}}`, tổng 100 000) → 200, `discount_amount` = 10000: coupon A còn. A bị xóa → nối chuỗi SQL (nghi bug SEC-05). Kết luận SEC-05 chỉ dựa vào bước kiểm sau này | SEC-05; spec 6.4; OPEN-12 | AI |  |  |  |  |
| SE-12 | Security | E1: field thừa `is_active: 0` không ghi đè trạng thái | Sinh `{{se12Code}}` một lần | `POST /api/admin/coupons`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{adminToken}}`<br>Body: `{"code": "{{se12Code}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1, "is_active": 0}` | Tập `[200, 201]` hoặc 400 (quy ước HTTP, tài liệu không nêu); không 5xx. Nếu 2xx: [kiểm tra sau] apply-coupon `{{se12Code}}` (token `{{userToken}}`, tổng 100 000) → 200, `discount_amount` = 10000 (field thừa bị bỏ qua; mã vẫn hoạt động — FR-09 C1).<br>[kiểm tra sau] Nếu 2xx: `GET /api/coupons` (token admin) → 200; phần tử `code` = `{{se12Code}}`, nếu có trường `is_active` thì ≠ 0; không có trường → ghi "không quan sát được" (giả định DG-12). Lý do: nếu apply-coupon không kiểm `is_active` thì chỉ kiểm qua apply-coupon sẽ pass giả | spec 6.4 (body không có `is_active`); DG-11; SEC-06 (cùng nguyên tắc); FR-09 C1 | AI |  |  |  |  |

## 3. Kiểm quota nhóm Security

| Quota | Thực tế | Theo endpoint chính (mỗi test một lần) | Ghi chú |
| --- | --- | --- | --- |
| 10 | 12 | E1: 6 (SE-01 → SE-04, SE-10, SE-12), E2: 4 (SE-05 → SE-07, SE-11), E3: 2 (SE-08, SE-09) | 3 endpoint × (thiếu token, sai role) là lõi FR-12 / SEC-03; thêm leo thang quyền `alg: none` cho hai endpoint ghi, SQLi cho hai tham số, field thừa. Bỏ token sai chữ ký / rỗng (đã có ở FR-09, cùng cơ chế) |

Ghi chú:
- SE-05 → SE-07, SE-11, SE-12 có bước kiểm sau qua apply-coupon (FR-09): mã `fixed`, tổng 100 000, user mẫu chưa dùng mã mới. Vì B9-3 (apply-coupon không kiểm JWT), bước kiểm sau chỉ dựa vào status và `discount_amount`.
- SE-04, SE-07 phụ thuộc payload JWT có trường `role` (FR-12 nói "`role = 'admin'` trong Token"); nếu không có → tiền điều kiện không đạt.
- SE-10: nếu server nhận `code` có dấu nháy, coupon đó còn trong CSDL tới khi khởi động lại backend; không ảnh hưởng mã mẫu.

## Ghi chú cho giai đoạn trước

(Không có.)

## Phản hồi người duyệt

### Lượt 1 — 2026-12-08 20:45 (chưa duyệt)

Phản hồi nguyên văn:

> Sửa:
> 1. SE-11: kỳ vọng status đổi thành [200, 204, 400, 404], không 5xx, body không có lỗi SQL. Lý do: backend có thể parseInt(":id") → "N OR id=M" thành N, xóa B (mục tiêu hợp lệ) và trả 2xx — đó là parse lỏng, không phải SQLi. Nếu 2xx: ghi chú quan sát (parse lỏng), không kết luận bug. Kết luận SEC-05 chỉ dựa vào [kiểm tra sau] coupon A còn áp được.
> 2. SE-12: thêm [kiểm tra sau] GET /api/coupons (token admin): phần tử code = {{se12Code}}, nếu có trường is_active thì ≠ 0; không có trường → ghi "không quan sát được" (giả định DG-12). Lý do: nếu apply-coupon không kiểm is_active thì chỉ kiểm qua apply-coupon sẽ pass giả.
> Ghi thay đổi vào Phản hồi người duyệt. Số test giữ 12.

Thay đổi đã áp dụng:
- SE-11: status kỳ vọng `[200, 204, 400, 404]`, không 5xx, không lỗi SQL; 2xx → ghi chú quan sát "parse lỏng", không kết luận bug; kết luận SEC-05 chỉ dựa vào [kiểm tra sau] coupon A còn áp được.
- SE-12: thêm [kiểm tra sau] `GET /api/coupons` (token admin) — phần tử `code` = `{{se12Code}}` có `is_active` ≠ 0, không có trường → "không quan sát được" (giả định DG-12).
- Số test giữ 12.

### Lượt 2 — 2026-12-08 20:49

> Duyệt

Thay đổi đã áp dụng: không có. Giai đoạn 4 đã duyệt; file không sửa thêm.
