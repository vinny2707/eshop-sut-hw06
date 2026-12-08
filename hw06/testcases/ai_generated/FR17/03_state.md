# FR17 — POST /api/admin/coupons, DELETE /api/admin/coupons/:id, GET /api/coupons — Giai đoạn 3: State / nghiệp vụ

| Mục | Giá trị |
| --- | --- |
| Endpoint | (E1) `POST /api/admin/coupons`; (E2) `DELETE /api/admin/coupons/:id`; (E3) `GET /api/coupons`; kiểm tác dụng qua `POST /api/apply-coupon` (spec 5.1) |
| FR | FR-17 (gián tiếp FR-09) |
| Nguồn đọc | `api_specification.md` mục 5.1, 5.2, 6.4; `README.md` FR-09 (C1, C3, bảng mã mẫu), FR-17 |
| Cơ sở | `01_analysis.md` (đã duyệt 2026-12-08 17:23) — chiến lược dữ liệu, GAP-12, DG-12, OPEN-09, OPEN-11; `02_domain.md` (đã duyệt 2026-12-08 17:32) — body cơ sở, lớp C5 (trùng `code`) và I4 (`id` đã xóa) chuyển sang đây |
| Trạng thái | Đã duyệt (2026-12-08 20:38) |

Quy ước chung (giữ như giai đoạn 2):
- **Coupon tự tạo:** `POST /api/admin/coupons` với token admin, `type` `fixed`, `discount_value` 10 000, `min_order_amount` 0, `expired_at` `2099-12-31`, `max_uses_per_user` 1 (trừ khi test ghi khác). `fixed` để tránh B9-1 (công thức `percent` của apply-coupon), ngày tương lai để C2 không làm fail giả.
- **`code` sinh động một lần** ở bước đầu (`F17ST` + ID + thời điểm), lưu `{{stNNCode}}`; không sinh lại ở bước sau.
- **`id` để xóa:** từ response bước tạo nếu có, nếu không tìm theo `code` trong `GET /api/coupons` (GAP-12).
- **Kiểm tác dụng qua apply-coupon:** user mẫu `test@eshop.com` (`{{userToken}}`, `{{userId}}` từ `00 Setup`), `total_amount` 100 000. Mã mới nên user chưa dùng (C5 không ảnh hưởng). Chỉ dựa vào status và giá trị mã `fixed`, không dựa vào việc kiểm JWT (B9-3).
- **Không đụng mã mẫu:** không xóa, không gửi `id` của `SAVE10`, `BIGBUY`, `VIP100`, `EXPIRED`. ST-01 chỉ gửi `code` = `SAVE10` để thử trùng (body trùng thuộc tính mã mẫu).
- **Tiền điều kiện không đạt:** bước chuẩn bị không đúng status ghi trong Tiền điều kiện → "tiền điều kiện không đạt — không kết luận", không phải Pass / Fail của FR-17.
- **Kỳ vọng lỗi:** 400 (quy ước HTTP, tài liệu không nêu), trùng `code` `[400, 409]`; response JSON; spec không quy định body lỗi (GAP-12). Thành công: E1 `[200, 201]`, E2 `[200, 204]`, E3 200.

## 1. Bảng test case

| ID | Nhóm kỹ thuật | Tiêu đề | Tiền điều kiện | Request (method, endpoint, header, body) | Kết quả mong đợi (status, body/schema) | Nguồn yêu cầu | Nguồn gốc | Nhãn audit | Lý do audit | Kết quả chạy | Bug ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ST-01 | State | E1: tạo mã trùng mã mẫu `SAVE10` bị từ chối | Token admin `{{adminToken}}` (`admin@eshop.com`, vai trò admin) từ `00 Setup`. Không cần dựng dữ liệu: `SAVE10` là mã mẫu README FR-09. Body **trùng toàn bộ thuộc tính** của `SAVE10` (percent 10, ngưỡng 300 000, hạn `2099-12-31`, 1 lần/người) để nếu server nhận nhầm và tạo bản trùng thì kết quả apply-coupon của `SAVE10` (FR-09, CI) không đổi | `POST /api/admin/coupons`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{adminToken}}`<br>Body: `{"code": "SAVE10", "type": "percent", "discount_value": 10, "min_order_amount": 300000, "expired_at": "2099-12-31", "max_uses_per_user": 1}` | Tập `[400, 409]` (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi. Nhận 2xx → nghi bug; ghi chú bản trùng còn trong CSDL tới khi khởi động lại backend | FR-17 (`code` duy nhất); bảng mã mẫu FR-09; GAP-12 | AI |  |  |  |  |
| ST-02 | State | E1: tạo mã trùng `code` vừa tạo bị từ chối, mã gốc không bị ghi đè | 1. Sinh `{{st02Code}}` một lần<br>2. `POST /api/admin/coupons` (token admin) body `{"code": "{{st02Code}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}` → `[200, 201]`<br>Bước chuẩn bị không đúng status → tiền điều kiện không đạt | `POST /api/admin/coupons`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{adminToken}}`<br>Body: `{"code": "{{st02Code}}", "type": "fixed", "discount_value": 20000, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}` | Tập `[400, 409]` (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi.<br>[kiểm tra sau] `POST /api/apply-coupon` Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}` Body: `{"code": "{{st02Code}}", "total_amount": 100000, "user_id": {{userId}}}` → 200, `discount_amount` = 10000, `final_amount` = 90000 (giá trị mã gốc, không bị ghi đè bởi 20 000) | FR-17 (`code` duy nhất); FR-09 (công thức `fixed`); GAP-12 | AI |  |  |  |  |
| ST-03 | State | E1: tạo mã chỉ khác hoa thường với mã vừa tạo (quan sát) | 1. Sinh `{{st03Code}}` một lần, toàn chữ hoa (`F17ST03` + thời điểm)<br>2. `POST /api/admin/coupons` (token admin) body `{"code": "{{st03Code}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}` → `[200, 201]`<br>Bước chuẩn bị không đúng status → tiền điều kiện không đạt. Dùng mã tự tạo, không dùng `save10`, để không tạo bản gần trùng mã mẫu | `POST /api/admin/coupons`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{adminToken}}`<br>Body: như bước 2 nhưng `code` = chữ thường của `{{st03Code}}` (`{{st03CodeLower}}`) | Quan sát (OPEN-09): không 5xx; ghi status (2xx = phân biệt hoa thường, `[400, 409]` = không phân biệt). Không kết luận bug | FR-17 (`code` duy nhất); OPEN-09 | AI |  |  |  |  |
| ST-04 | State | E3: mã vừa tạo xuất hiện trong danh sách | 1. Sinh `{{st04Code}}` một lần<br>2. `POST /api/admin/coupons` (token admin) body `{"code": "{{st04Code}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}` → `[200, 201]`<br>Bước chuẩn bị không đúng status → tiền điều kiện không đạt | `GET /api/coupons`<br>Header: `Authorization: Bearer {{adminToken}}` | 200; response JSON; danh sách có phần tử `code` = `{{st04Code}}` (giả định DG-12) | FR-17 (Admin Xem mã); spec 5.2; DG-12; GAP-12 | AI |  |  |  |  |
| ST-05 | State | E1 → FR-09: mã `fixed` vừa tạo áp dụng được với đúng giá trị | 1. Sinh `{{st05Code}}` một lần<br>2. `POST /api/admin/coupons` (token admin) body `{"code": "{{st05Code}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}` → `[200, 201]`<br>Bước chuẩn bị không đúng status → tiền điều kiện không đạt. User mẫu `test@eshop.com` (`{{userToken}}`, `{{userId}}`) chưa dùng mã mới | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": "{{st05Code}}", "total_amount": 100000, "user_id": {{userId}}}` | 200; `discount_amount` = 10000, `final_amount` = 90000 | FR-17 (Thêm mã); FR-09 C1–C5, công thức `fixed`; GAP-11 (FR-09) | AI |  |  |  |  |
| ST-06 | State | E1 → FR-09: `min_order_amount` của mã vừa tạo được lưu và áp dụng | 1. Sinh `{{st06Code}}` một lần<br>2. `POST /api/admin/coupons` (token admin) body `{"code": "{{st06Code}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 50000, "expired_at": "2099-12-31", "max_uses_per_user": 1}` → `[200, 201]`<br>Bước chuẩn bị không đúng status → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": "{{st06Code}}", "total_amount": 49999, "user_id": {{userId}}}` | Bị từ chối theo FR-09 C3: 400 (quy ước HTTP, tài liệu không nêu); response JSON. Nhận 200 → ngưỡng không được lưu (nghi bug FR-17). Dùng 49 999 (dưới ngưỡng) thay vì 50 000 để không bị B9-2 (`>` thay `>=`) che.<br>[kiểm tra sau] `POST /api/apply-coupon` Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}` Body: `{"code": "{{st06Code}}", "total_amount": 60000, "user_id": {{userId}}}` → 200, `discount_amount` = 10000, `final_amount` = 50000. Đối chứng dương: phân biệt "ngưỡng được lưu" với "mã vừa tạo không áp được vì lý do khác"; lần bị từ chối ở 49 999 không tính lượt dùng | FR-17 (`min_order_amount`); FR-09 C3; GAP-10 (FR-09) | AI |  |  |  |  |
| ST-07 | State | E2 → FR-09: mã đã xóa không áp dụng được | 1. Sinh `{{st07Code}}` một lần<br>2. `POST /api/admin/coupons` (token admin) body `{"code": "{{st07Code}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}` → `[200, 201]`<br>3. lấy `id` từ response bước tạo; không có thì `GET /api/coupons` (token admin) tìm theo `code` → lưu `{{st07CouponId}}`<br>4. `DELETE /api/admin/coupons/{{st07CouponId}}` (token admin) → `[200, 204]`<br>Bước chuẩn bị không đúng status → tiền điều kiện không đạt | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": "{{st07Code}}", "total_amount": 100000, "user_id": {{userId}}}` | Tập `[400, 404]` (FR-09 C1, quy ước HTTP, tài liệu không nêu); response JSON; không 200 | FR-17 (Xóa mã); FR-09 C1; OPEN-11; GAP-12 | AI |  |  |  |  |
| ST-08 | State | E3: mã đã xóa còn trong danh sách không (quan sát) | 1. Sinh `{{st08Code}}` một lần<br>2. `POST /api/admin/coupons` (token admin) body `{"code": "{{st08Code}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}` → `[200, 201]`<br>3. lấy `id` từ response bước tạo; không có thì `GET /api/coupons` (token admin) tìm theo `code` → lưu `{{st08CouponId}}`<br>4. `DELETE /api/admin/coupons/{{st08CouponId}}` (token admin) → `[200, 204]`<br>Bước chuẩn bị không đúng status → tiền điều kiện không đạt | `GET /api/coupons`<br>Header: `Authorization: Bearer {{adminToken}}` | 200; response JSON. Quan sát (OPEN-11): ghi `{{st08Code}}` còn hay không trong danh sách (và `is_active` nếu có). Không kết luận bug | FR-17 (Xem / Xóa); spec 5.2; OPEN-11; DG-12 | AI |  |  |  |  |
| ST-09 | State | E2: xóa lần 2 cùng `id` (quan sát) | 1. Sinh `{{st09Code}}` một lần<br>2. `POST /api/admin/coupons` (token admin) body `{"code": "{{st09Code}}", "type": "fixed", "discount_value": 10000, "min_order_amount": 0, "expired_at": "2099-12-31", "max_uses_per_user": 1}` → `[200, 201]`<br>3. lấy `id` từ response bước tạo; không có thì `GET /api/coupons` (token admin) tìm theo `code` → lưu `{{st09CouponId}}`<br>4. `DELETE /api/admin/coupons/{{st09CouponId}}` (token admin) → `[200, 204]`<br>Bước chuẩn bị không đúng status → tiền điều kiện không đạt | `DELETE /api/admin/coupons/{{st09CouponId}}`<br>Header: `Authorization: Bearer {{adminToken}}` | Quan sát (OPEN-11): không 5xx; ghi status. 404 là kỳ vọng nếu xóa hẳn; 2xx có thể do xóa mềm. Không kết luận bug | spec 6.4; OPEN-11; GAP-12 | AI |  |  |  |  |
| ST-10 | State | E2: xóa một mã không ảnh hưởng mã khác | 1. Sinh `{{st10aCode}}`, `{{st10bCode}}` một lần<br>2. Tạo mã A `{{st10aCode}}` và mã B `{{st10bCode}}` (body như ST-05, token admin) → `[200, 201]`<br>3. Lấy `id` của A → `{{st10aCouponId}}`<br>4. `DELETE /api/admin/coupons/{{st10aCouponId}}` (token admin) → `[200, 204]`<br>Bước chuẩn bị không đúng status → tiền điều kiện không đạt. Không dùng mã mẫu làm "mã khác" để không phụ thuộc lượt dùng của user mẫu | `POST /api/apply-coupon`<br>Header: `Content-Type: application/json`, `Authorization: Bearer {{userToken}}`<br>Body: `{"code": "{{st10bCode}}", "total_amount": 100000, "user_id": {{userId}}}` | 200; `discount_amount` = 10000, `final_amount` = 90000 | FR-17 (Xóa mã); FR-09 C1, công thức `fixed` | AI |  |  |  |  |

## 2. Kiểm quota nhóm State / nghiệp vụ

| Quota | Thực tế | Theo endpoint | Ghi chú |
| --- | --- | --- | --- |
| 6 | 10 (3 test quan sát: ST-03, ST-08, ST-09) | Đếm theo endpoint chính, mỗi test một lần: E1: 5 (ST-01, ST-02, ST-03, ST-05, ST-06), E2: 3 (ST-07, ST-09, ST-10), E3: 2 (ST-04, ST-08); ST-05, ST-06, ST-07, ST-10 kiểm tác dụng qua apply-coupon | Trùng `code` (ST-01, ST-02), tác dụng của tạo (ST-04 → ST-06), tác dụng của xóa (ST-07, ST-08, ST-10), xóa lặp (ST-09), OPEN-09 (ST-03). Không viết test "tạo lại `code` đã xóa": không có kỳ vọng (phụ thuộc OPEN-11). Không kiểm `max_uses_per_user` được lưu: phụ thuộc DG-04 của FR-09 (chưa xác định apply-coupon có ghi lượt) |

Ghi chú:
- ST-05, ST-06, ST-07, ST-10 phụ thuộc apply-coupon (FR-09). Từ lần chạy `20261208-141833_fr09`: mã `fixed`, tổng ≥ ngưỡng → apply-coupon tính đúng; B9-2 chỉ ảnh hưởng khi tổng bằng đúng ngưỡng (ST-06 tránh bằng 49 999).
- ST-01 có rủi ro: nếu server nhận mã trùng, bản `SAVE10` thứ hai còn trong CSDL tới khi khởi động lại backend. Body trùng thuộc tính nên apply-coupon `SAVE10` vẫn cho cùng kết quả; nên đặt ST-01 ngoài bộ regression CI nếu nó fail.
- ST-04, ST-08 dựa vào giả định DG-12 (cấu trúc danh sách); cấu trúc E3 được kiểm ở giai đoạn 5.

## Ghi chú cho giai đoạn trước

(Không có.)

## Phản hồi người duyệt

### Lượt 1 — 2026-12-08 20:36 (chưa duyệt)

Phản hồi nguyên văn:

> Sửa:
> 1. ST-06: thêm [kiểm tra sau] trên cùng {{st06Code}}: POST /api/apply-coupon (userToken) body {"code": "{{st06Code}}", "total_amount": 60000, "user_id": {{userId}}} → 200, discount_amount = 10000, final_amount = 50000. Lý do: đối chứng dương, phân biệt "ngưỡng được lưu" với "mã vừa tạo không áp được vì lý do khác"; lần bị từ chối ở 49 999 không tính lượt dùng.
> 2. Bảng quota: đếm theo endpoint chính, mỗi test một lần: E1 5 (ST-01, 02, 03, 05, 06), E2 3 (ST-07, 09, 10), E3 2 (ST-04, 08).
> Ghi thay đổi vào Phản hồi người duyệt. Số test giữ 10.

Thay đổi đã áp dụng:
- ST-06: thêm [kiểm tra sau] apply-coupon `{{st06Code}}` tổng 60 000 (token user) → 200, `discount_amount` = 10000, `final_amount` = 50000, kèm lý do đối chứng dương.
- Bảng quota: cột theo endpoint đếm theo endpoint chính, mỗi test một lần — E1 5, E2 3, E3 2.
- Số test giữ 10.

### Lượt 2 — 2026-12-08 20:38

> Duyệt

Thay đổi đã áp dụng: không có. Giai đoạn 3 đã duyệt; file không sửa thêm.
