# FR17 — POST /api/admin/coupons, DELETE /api/admin/coupons/:id, GET /api/coupons — Giai đoạn 8: Run

| Mục | Giá trị |
| --- | --- |
| Lần chạy | **2** (hiện hành) — sau lần export 2 (sửa đọc token 039, 042, EXT-05; nới `COUPON_LIST` của 048). Lần chạy 1 giữ ở mục 4 để truy vết |
| Backend | `http://localhost:3000` phản hồi `GET /api/products` → 200 lúc 2026-12-08 22:27 |
| Lệnh | `hw06/newman/run_newman.ps1 -Folder "FR-17 Coupon Management" -Label fr17` (folder `00 Setup` được script tự thêm) |
| Reset dữ liệu | Có — người dùng xác nhận đã khởi động lại backend ("Đã khởi động lại", 2026-12-08 22:27) |
| Report | `hw06/newman/reports/20261208-222738_fr17/report.html`, `results.json`, `cli.txt` (kèm `environment.json`) |
| Host | `VINNY2707` (dòng `Host:` đầu `cli.txt`, chạy lúc 2026-12-08 22:27:38) |
| Tóm tắt | `node .claude/skills/api-test-generator/scripts/summarize_run.js --results hw06/newman/reports/20261208-222738_fr17/results.json --prefix TC-FR17` (chép nguyên văn ở mục 1) |
| Trạng thái | Lần chạy 2 đã duyệt (2026-12-08 22:30); lượt 1 không duyệt (2026-12-08 22:24). Đề xuất regression CI đã duyệt (2026-12-08 22:32), đã ghi `hw06/ci/regression_FR17.txt` |

Kết quả theo **test** (57 test = 51 AI + 6 EXT; một test Pass khi mọi request test và `[kiểm tra sau]` của nó pass): **27 Pass**, **30 Fail** — cả 30 nghi bug SUT; 0 nghi test sai; 0 tiền điều kiện không đạt. `00 Setup` và 23 request PRE đều pass; 10 request "Lấy id … qua GET" tự bỏ qua vì E1 trả `id`. Newman: 97 request chạy, 0 lỗi request, 357 assertion, 43 fail.

Trong 27 test Pass có 6 test quan sát (008, 014, 021, 029, 033, 034) — không có kỳ vọng cứng.

So với lần chạy 1: chỉ 4 test đổi, đúng các test sửa ở lần export 2 — **039**, **042** từ "tiền điều kiện không đạt" (giả) sang **Pass** (403, coupon không bị tạo / còn); **048** Fail → **Pass** (chỉ kiểm phần tử là object); **EXT-05** vẫn Pass nhưng nay có giá trị kết luận (gửi đúng token admin sửa chữ ký, đã kiểm header trong `results.json`). Mọi test khác cùng kết quả, cùng status.

## 1. Kết quả theo test — lần chạy 2 (output `summarize_run.js`)

Nguồn: `hw06/newman/reports/20261208-222738_fr17/results.json` — prefix `TC-FR17`

### 1.1 Kết quả theo request test

| ID test | Request | Pass/Fail | Status thực tế | Assertion pass | Assertion fail | Assertion fail (thông báo) |
| --- | --- | --- | --- | --- | --- | --- |
| TC-FR17-001 | TC-FR17-001 Body cơ sở hợp lệ (percent 15, ngưỡng 200000) | Pass | 200 | 3 | 0 |  |
| TC-FR17-002 | TC-FR17-002 type = fixed hợp lệ | Pass | 200 | 4 | 0 |  |
| TC-FR17-003 | TC-FR17-003 Thiếu field code | Fail | 200 | 3 | 1 | TC-FR17-003 status 400: expected response to have status code 400 but got 200 |
| TC-FR17-004 | TC-FR17-004 code rỗng | Fail | 200 | 3 | 1 | TC-FR17-004 status 400: expected response to have status code 400 but got 200 |
| TC-FR17-005 | TC-FR17-005 code sai kiểu (số) | Fail | 200 | 3 | 1 | TC-FR17-005 status 400: expected response to have status code 400 but got 200 |
| TC-FR17-006 | TC-FR17-006 Thiếu field type | Fail | 200 | 3 | 1 | TC-FR17-006 status 400: expected response to have status code 400 but got 200 |
| TC-FR17-007 | TC-FR17-007 type ngoài tập (amount) | Fail | 200 | 3 | 1 | TC-FR17-007 status 400: expected response to have status code 400 but got 200 |
| TC-FR17-008 | TC-FR17-008 type chữ hoa PERCENT (quan sát DG-08) | Pass | 200 | 3 | 0 |  |
| TC-FR17-009 | TC-FR17-009 Thiếu field discount_value | Fail | 200 | 3 | 1 | TC-FR17-009 status 400: expected response to have status code 400 but got 200 |
| TC-FR17-010 | TC-FR17-010 discount_value = -1 | Fail | 200 | 3 | 1 | TC-FR17-010 status 400: expected response to have status code 400 but got 200 |
| TC-FR17-011 | TC-FR17-011 discount_value = 0 (biên không hợp lệ) | Fail | 200 | 3 | 1 | TC-FR17-011 status 400: expected response to have status code 400 but got 200 |
| TC-FR17-012 | TC-FR17-012 discount_value = 1 (biên hợp lệ) | Pass | 200 | 3 | 0 |  |
| TC-FR17-013 | TC-FR17-013 discount_value sai kiểu (chuỗi "15") | Fail | 200 | 3 | 1 | TC-FR17-013 status 400: expected response to have status code 400 but got 200 |
| TC-FR17-014 | TC-FR17-014 percent 150 (quan sát OPEN-08) | Pass | 200 | 3 | 0 |  |
| TC-FR17-015 | TC-FR17-015 Thiếu field min_order_amount | Fail | 200 | 3 | 1 | TC-FR17-015 status 400: expected response to have status code 400 but got 200 |
| TC-FR17-016 | TC-FR17-016 min_order_amount = -1 | Fail | 200 | 3 | 1 | TC-FR17-016 status 400: expected response to have status code 400 but got 200 |
| TC-FR17-017 | TC-FR17-017 min_order_amount = 0 (biên hợp lệ) | Pass | 200 | 3 | 0 |  |
| TC-FR17-018 | TC-FR17-018 Thiếu field expired_at | Fail | 200 | 3 | 1 | TC-FR17-018 status 400: expected response to have status code 400 but got 200 |
| TC-FR17-019 | TC-FR17-019 expired_at không phải ngày (abc) | Fail | 200 | 3 | 1 | TC-FR17-019 status 400: expected response to have status code 400 but got 200 |
| TC-FR17-020 | TC-FR17-020 expired_at ngày không tồn tại (2025-13-45) | Fail | 200 | 3 | 1 | TC-FR17-020 status 400: expected response to have status code 400 but got 200 |
| TC-FR17-021 | TC-FR17-021 expired_at quá khứ 2020-01-01 (quan sát OPEN-10) | Pass | 200 | 3 | 0 |  |
| TC-FR17-022 | TC-FR17-022 max_uses_per_user = 0 (biên không hợp lệ) | Fail | 200 | 3 | 1 | TC-FR17-022 status 400: expected response to have status code 400 but got 200 |
| TC-FR17-023 | TC-FR17-023 max_uses_per_user = 1.5 | Fail | 200 | 3 | 1 | TC-FR17-023 status 400: expected response to have status code 400 but got 200 |
| TC-FR17-024 | TC-FR17-024 Body JSON sai cú pháp | Fail | 400 | 2 | 2 | TC-FR17-024 Content-Type JSON: expected 'text/html; charset=utf-8' to include 'application/json'; TC-FR17-024 response là JSON: Unexpected token '<' at 1:1 <!DOCTYPE html> ^ |
| TC-FR17-025 | TC-FR17-025 id không tồn tại (999999999) | Fail | 200 | 3 | 1 | TC-FR17-025 status 404 (quy ước HTTP, không trích FR-17): expected response to have status code 404 but got 200 |
| TC-FR17-026 | TC-FR17-026 id sai định dạng (abc) | Fail | 200 | 3 | 2 | TC-FR17-026 status thuộc [400, 404]: expected 200 to be one of [ 400, 404 ]; TC-FR17-026 không 2xx: expected false to be true |
| TC-FR17-027 | TC-FR17-027 Tạo mã trùng mã mẫu SAVE10 bị từ chối | Fail | 500 | 3 | 1 | TC-FR17-027 status thuộc [400, 409]: expected 500 to be one of [ 400, 409 ] |
| TC-FR17-028 | TC-FR17-028 Tạo mã trùng code vừa tạo bị từ chối | Fail | 500 | 3 | 1 | TC-FR17-028 status thuộc [400, 409]: expected 500 to be one of [ 400, 409 ] |
| TC-FR17-028 | TC-FR17-028 [kiểm tra sau] mã gốc không bị ghi đè | Pass | 200 | 5 | 0 |  |
| TC-FR17-029 | TC-FR17-029 Tạo mã chỉ khác hoa thường (quan sát OPEN-09) | Pass | 200 | 3 | 0 |  |
| TC-FR17-030 | TC-FR17-030 Mã fixed vừa tạo áp dụng được | Pass | 200 | 5 | 0 |  |
| TC-FR17-031 | TC-FR17-031 Ngưỡng 50000 được lưu: tổng 49999 bị từ chối | Pass | 400 | 4 | 0 |  |
| TC-FR17-031 | TC-FR17-031 [kiểm tra sau] đối chứng dương: tổng 60000 áp được | Pass | 200 | 5 | 0 |  |
| TC-FR17-032 | TC-FR17-032 Mã đã xóa không áp dụng được | Pass | 404 | 4 | 0 |  |
| TC-FR17-033 | TC-FR17-033 Mã đã xóa còn trong danh sách không (quan sát OPEN-11) | Pass | 200 | 4 | 0 |  |
| TC-FR17-034 | TC-FR17-034 Xóa lần 2 cùng id (quan sát OPEN-11) | Pass | 200 | 3 | 0 |  |
| TC-FR17-035 | TC-FR17-035 Xóa một mã không ảnh hưởng mã khác | Pass | 200 | 5 | 0 |  |
| TC-FR17-036 | TC-FR17-036 E1 thiếu header Authorization | Pass | 401 | 5 | 0 |  |
| TC-FR17-036 | TC-FR17-036 [kiểm tra sau] coupon không bị tạo thật | Pass | 200 | 4 | 0 |  |
| TC-FR17-037 | TC-FR17-037 E1 token role user | Fail | 200 | 3 | 2 | TC-FR17-037 status 403: expected response to have status code 403 but got 200; TC-FR17-037 không 2xx: expected false to be true |
| TC-FR17-037 | TC-FR17-037 [kiểm tra sau] coupon không bị tạo thật | Fail | 200 | 3 | 1 | TC-FR17-037 danh sách không có code đã gửi (có → coupon bị tạo thật): expected true to be false |
| TC-FR17-038 | TC-FR17-038 E1 token rác | Pass | 403 | 4 | 0 |  |
| TC-FR17-038 | TC-FR17-038 [kiểm tra sau] coupon không bị tạo thật | Pass | 200 | 4 | 0 |  |
| TC-FR17-039 | TC-FR17-039 E1 token alg none tự gán role admin | Pass | 403 | 4 | 0 |  |
| TC-FR17-039 | TC-FR17-039 [kiểm tra sau] coupon không bị tạo thật | Pass | 200 | 4 | 0 |  |
| TC-FR17-040 | TC-FR17-040 E2 thiếu header Authorization | Pass | 401 | 5 | 0 |  |
| TC-FR17-040 | TC-FR17-040 [kiểm tra sau] coupon còn, áp dụng được | Pass | 200 | 3 | 0 |  |
| TC-FR17-041 | TC-FR17-041 E2 token role user | Fail | 200 | 3 | 2 | TC-FR17-041 status 403: expected response to have status code 403 but got 200; TC-FR17-041 không 2xx: expected false to be true |
| TC-FR17-041 | TC-FR17-041 [kiểm tra sau] coupon còn, áp dụng được | Fail | 404 | 1 | 2 | TC-FR17-041 coupon còn: apply-coupon status 200 (không 200 → coupon bị xóa thật): expected response to have status code 200 but got 404; TC-FR17-041 discount_amount = 10000: expected undefined to deeply equal 10000 |
| TC-FR17-042 | TC-FR17-042 E2 token alg none tự gán role admin | Pass | 403 | 4 | 0 |  |
| TC-FR17-042 | TC-FR17-042 [kiểm tra sau] coupon còn, áp dụng được | Pass | 200 | 3 | 0 |  |
| TC-FR17-043 | TC-FR17-043 E3 thiếu header Authorization | Pass | 401 | 6 | 0 |  |
| TC-FR17-044 | TC-FR17-044 E3 token role user | Fail | 200 | 3 | 3 | TC-FR17-044 status 403: expected response to have status code 403 but got 200; TC-FR17-044 không 2xx: expected false to be true; TC-FR17-044 body không chứa danh sách coupon: expected true to be false |
| TC-FR17-045 | TC-FR17-045 code chứa payload SQL | Pass | 200 | 4 | 0 |  |
| TC-FR17-045 | TC-FR17-045 [kiểm tra sau] code được lưu đúng nguyên văn | Pass | 200 | 3 | 0 |  |
| TC-FR17-046 | TC-FR17-046 id nối điều kiện SQL chỉ chạm coupon tự tạo | Pass | 200 | 5 | 0 |  |
| TC-FR17-046 | TC-FR17-046 [kiểm tra sau] coupon A còn áp được (kết luận SEC-05) | Pass | 200 | 3 | 0 |  |
| TC-FR17-047 | TC-FR17-047 Field thừa is_active 0 không ghi đè trạng thái | Pass | 200 | 3 | 0 |  |
| TC-FR17-047 | TC-FR17-047 [kiểm tra sau] coupon còn, áp dụng được | Pass | 200 | 3 | 0 |  |
| TC-FR17-047 | TC-FR17-047 [kiểm tra sau] is_active trong danh sách khác 0 | Pass | 200 | 4 | 0 |  |
| TC-FR17-048 | TC-FR17-048 Danh sách coupon đúng cấu trúc COUPON_LIST | Pass | 200 | 10 | 0 |  |
| TC-FR17-049 | TC-FR17-049 Giá trị coupon vừa tạo trả về đúng như đã gửi | Pass | 200 | 8 | 0 |  |
| TC-FR17-050 | TC-FR17-050 Response xóa thành công | Pass | 200 | 4 | 0 |  |
| TC-FR17-051 | TC-FR17-051 Lỗi thiếu max_uses_per_user là JSON, không lộ chi tiết nội bộ | Fail | 200 | 4 | 1 | TC-FR17-051 status 400: expected response to have status code 400 but got 200 |
| TC-FR17-EXT-01 | TC-FR17-EXT-01 code = null | Fail | 200 | 3 | 2 | TC-FR17-EXT-01 status 400: expected response to have status code 400 but got 200; TC-FR17-EXT-01 không 2xx: expected false to be true |
| TC-FR17-EXT-02 | TC-FR17-EXT-02 discount_value = null | Fail | 200 | 3 | 2 | TC-FR17-EXT-02 status 400: expected response to have status code 400 but got 200; TC-FR17-EXT-02 không 2xx: expected false to be true |
| TC-FR17-EXT-03 | TC-FR17-EXT-03 expired_at ngày không tồn tại 2099-02-30 | Fail | 200 | 3 | 1 | TC-FR17-EXT-03 status 400: expected response to have status code 400 but got 200 |
| TC-FR17-EXT-03 | TC-FR17-EXT-03 [kiểm tra sau] expired_at được lưu thành gì | Pass | 200 | 4 | 0 |  |
| TC-FR17-EXT-04 | TC-FR17-EXT-04 discount_value cực lớn (1e400) | Fail | 200 | 2 | 1 | TC-FR17-EXT-04 status 400: expected response to have status code 400 but got 200 |
| TC-FR17-EXT-04 | TC-FR17-EXT-04 [kiểm tra sau] discount_value lưu là số hữu hạn | Fail | 200 | 3 | 1 | TC-FR17-EXT-04 discount_value là số hữu hạn (không null): expected false to be true |
| TC-FR17-EXT-05 | TC-FR17-EXT-05 Token admin bị sửa chữ ký | Pass | 403 | 5 | 0 |  |
| TC-FR17-EXT-05 | TC-FR17-EXT-05 [kiểm tra sau] coupon không bị tạo thật | Pass | 200 | 4 | 0 |  |
| TC-FR17-EXT-06 | TC-FR17-EXT-06 Body không phải JSON (Content-Type text/plain) | Fail | 500 | 2 | 2 | TC-FR17-EXT-06 status thuộc [400, 415]: expected 500 to be one of [ 400, 415 ]; TC-FR17-EXT-06 không 5xx: expected 500 to be below 500 |
| TC-FR17-EXT-06 | TC-FR17-EXT-06 [kiểm tra sau] coupon không bị tạo thật | Pass | 200 | 4 | 0 |  |

### 1.2 Request hỗ trợ (00 Setup, PRE) — không tính là TC

| Loại | Request | Status | Assertion pass | Assertion fail | Thông báo lỗi |
| --- | --- | --- | --- | --- | --- |
| Setup | SETUP-01 Login admin | 200 | 3 | 0 |  |
| Setup | SETUP-02 Login user | 200 | 3 | 0 |  |
| PRE | PRE TC-FR17-004 GET /api/coupons — chưa có coupon code rỗng | 200 | 3 | 0 |  |
| PRE | PRE TC-FR17-028 Tạo coupon st02 (fixed 10000, ngưỡng 0, hạn 2099-12-31) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR17-029 Tạo coupon st03 (fixed 10000, ngưỡng 0, hạn 2099-12-31) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR17-030 Tạo coupon st05 (fixed 10000, ngưỡng 0, hạn 2099-12-31) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR17-031 Tạo coupon st06 (fixed 10000, ngưỡng 50000, hạn 2099-12-31) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR17-032 Tạo coupon st07 (fixed 10000, ngưỡng 0, hạn 2099-12-31) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR17-032 Xóa coupon st07 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR17-033 Tạo coupon st08 (fixed 10000, ngưỡng 0, hạn 2099-12-31) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR17-033 Xóa coupon st08 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR17-034 Tạo coupon st09 (fixed 10000, ngưỡng 0, hạn 2099-12-31) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR17-034 Xóa coupon st09 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR17-035 Tạo coupon st10a (fixed 10000, ngưỡng 0, hạn 2099-12-31) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR17-035 Tạo coupon st10b (fixed 10000, ngưỡng 0, hạn 2099-12-31) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR17-035 Xóa coupon st10a | 200 | 2 | 0 |  |
| PRE | PRE TC-FR17-040 Tạo coupon se05 (fixed 10000, ngưỡng 0, hạn 2099-12-31) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR17-041 Tạo coupon se06 (fixed 10000, ngưỡng 0, hạn 2099-12-31) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR17-042 Tạo coupon se07 (fixed 10000, ngưỡng 0, hạn 2099-12-31) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR17-046 Tạo coupon se11a (fixed 10000, ngưỡng 0, hạn 2099-12-31) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR17-046 Tạo coupon se11b (fixed 10000, ngưỡng 0, hạn 2099-12-31) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR17-049 Tạo coupon sc03 (fixed 10000, ngưỡng 0, hạn 2099-12-31) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR17-050 Tạo coupon sc04 (fixed 10000, ngưỡng 0, hạn 2099-12-31) | 200 | 2 | 0 |  |

### 1.3 Tổng kết (theo request)

| Request đã chạy | Assertion | Pass | Fail | TC pass | TC fail |
| --- | --- | --- | --- | --- | --- |
| 97 | 357 | 314 | 43 | 41 | 33 |

### 1.4 Ghi nhận từ test quan sát và bước kiểm sau

| Test | Ghi nhận |
| --- | --- |
| 008 (DG-08) | `type` = `PERCENT` → 200, tạo được |
| 014 (OPEN-08) | `percent` 150 → 200, tạo được |
| 021 (OPEN-10) | `expired_at` 2020-01-01 → 200, tạo được |
| 029 (OPEN-09) | `code` chữ thường của mã vừa tạo → 200: `code` phân biệt hoa thường |
| 033 (OPEN-11) | Mã đã xóa **không còn** trong danh sách E3 → xóa hẳn |
| 034 (OPEN-11) | Xóa lần 2 cùng `id` → 200 `{"message":"Coupon deleted"}` (cùng hiện tượng với 025: E2 không kiểm `id` có tồn tại) |
| 046 | `:id` `N%20OR%20id%3DM` → 200 (parse lỏng, ghi quan sát); coupon A vẫn áp được → **không** có dấu hiệu nối chuỗi SQL (SEC-05 đạt ở điểm này) |
| 045 | `code` chứa `' OR '1'='1` → 200; E3 có phần tử `code` đúng nguyên văn |
| 047 | `is_active: 0` → 200; mã vẫn áp được; E3 `is_active` = 1 (field thừa bị bỏ qua) |
| EXT-03 | `expired_at` `2099-02-30` → 200, lưu nguyên văn `"2099-02-30"` |
| 037 [kiểm tra sau] | Token role user tạo coupon → coupon **được tạo thật** (có trong E3) |
| 039, 042 | Token `alg: none` dựng từ `userToken` (payload `role` = `admin`, chữ ký rỗng) → 403 `{"error":"Forbidden"}`; kiểm sau: 039 coupon không bị tạo, 042 coupon còn → API admin **không** nhận token không chữ ký |
| EXT-05 | Token admin sửa ký tự đầu chữ ký (header, payload giữ nguyên — đã kiểm header gửi đi trong `results.json`) → 403 `{"error":"Forbidden"}`; coupon không bị tạo |
| 041 [kiểm tra sau] | Token role user xóa coupon tự tạo `se06` → coupon **bị xóa thật** (apply-coupon 404) |
| 048 | E3 trả mảng (40 phần tử); phần tử `id` 7 có `code` = `null` (coupon do TC-FR17-003 tạo — B17-1); lần export 2 chỉ kiểm phần tử là object nên 048 Pass; 4 mã mẫu khớp `COUPON` |
| 027, 028 | Body lỗi: `{"error":"SQLITE_CONSTRAINT: UNIQUE constraint failed: coupons.code"}` (500); 028 kiểm sau: mã gốc vẫn giảm 10 000 (không bị ghi đè) |
| EXT-06 | 500, trang HTML `TypeError: Cannot destructure property 'code' of 'req.body' as it is undefined.` (lộ stack trace) |

## 2. Test fail — phân loại sơ bộ (đề xuất, người dùng quyết định)

### 2.1 Nghi bug SUT

| Nhóm đề xuất | Test | Status thực tế | Hiện tượng | Căn cứ |
| --- | --- | --- | --- | --- |
| B17-1: E1 không kiểm ràng buộc trường | 003, 004, 005, 006, 007, 009, 010, 011, 013, 015, 016, 018, 019, 020, 022, 023, 051, EXT-01, EXT-02, EXT-03, EXT-04 | 200 | Thiếu field, rỗng, `null`, sai kiểu, âm, 0, ngoài tập, ngày sai, số không nguyên, `1e400` đều tạo được coupon (`{"message":"Coupon created"}`). EXT-04 kiểm sau: `discount_value` lưu `null` | README FR-17 (trường bắt buộc, `type` percent/fixed, `discount_value` dương, `min_order_amount` >= 0, `max_uses_per_user` >= 1); DG-07, DG-09, DG-10; EXT-04 cùng dạng BUG-FR09-04 |
| B17-2: trùng `code` trả 500 và lộ lỗi CSDL | 027, 028 | 500 | Mã trùng bị từ chối (không tạo bản trùng, mã gốc không đổi) nhưng trả 500 với thông báo `SQLITE_CONSTRAINT …` | README FR-17 (`code` duy nhất — chặn đúng); quy ước HTTP (lỗi đầu vào không phải 5xx); lộ chi tiết CSDL |
| B17-3: API coupon nhận token role user | 037, 041, 044 | 200 | User thường tạo coupon (tạo thật), xóa coupon (xóa thật), xem danh sách coupon | README FR-12, SEC-03; spec 5.2, mục 6; GAP-02. Cùng gốc BUG-FR01-07 (API admin nhận token user) — đề xuất ghi bug riêng cho coupon vì mức ảnh hưởng là tạo / xóa dữ liệu thật, tham chiếu BUG-FR01-07 |
| B17-4: E2 không kiểm `id` | 025, 026 | 200 | `id` 999999999 và `abc` → 200 `{"message":"Coupon deleted"}` (034: xóa lần 2 cũng 200) | Quy ước HTTP (404 / 400) — **lệch quy ước HTTP**, README không yêu cầu, không ghi vi phạm FR-17 |
| BUG-FR01-08 (gộp) | 024 | 400 | JSON sai cú pháp → 400 nhưng trang HTML | Như ghi chú bảng audited: gộp vào BUG-FR01-08 |
| BUG-FR01-08 (đề xuất gộp) hoặc bug mới | EXT-06 | 500 | `Content-Type: text/plain` → 500 HTML lộ stack trace; coupon không bị tạo | Quy ước HTTP (400 / 415); cùng nhóm "lỗi đọc body trả HTML" với BUG-FR01-08 nhưng khác status (500) — người dùng quyết |

Ghi chú B17-1: 004 tạo được coupon `code` = `""` → lần chạy sau không reset backend, PRE của 004 sẽ báo "tiền điều kiện không đạt" (đúng thiết kế). 003 tạo coupon `code` = `null` (thấy trong danh sách E3 ở 048).

### 2.2 Nghi test sai

Không có. Ba test lỗi script ở lần chạy 1 (039, 042, EXT-05) đã sửa ở lần export 2 và cho kết quả có kết luận (mục 4).

## 3. Tổng kết

| Test | Pass | Fail | Nghi bug SUT | Nghi test sai | Tiền điều kiện không đạt |
| --- | --- | --- | --- | --- | --- |
| 57 | 27 (trong đó 6 quan sát) | 30 | 30 (B17-1: 21, B17-2: 2, B17-3: 3, B17-4: 2, BUG-FR01-08: 2) | 0 | 0 |

Không tự sửa file audited, không tạo bug / GitHub Issue. Không test nào đụng `id` mã mẫu; 4 mã mẫu còn nguyên (048). CSDL có thêm coupon rác (`code` `""`, `null`, …) tới khi khởi động lại backend.

## 4. Lần chạy 1 — `20261208-221109_fr17` (giữ để truy vết lý do export lại)

| Mục | Giá trị |
| --- | --- |
| Reset dữ liệu | Có ("Đã khởi động lại", 2026-12-08 22:11) |
| Report | `hw06/newman/reports/20261208-221109_fr17/` (`report.html`, `results.json`, `cli.txt`, `environment.json`) |
| Kết quả | 95 request, 346 assertion (300 pass, 46 fail); theo test 24 Pass / 33 Fail |

Khác biệt so với lần chạy 2 (các test còn lại cùng kết quả):

| Test | Lần chạy 1 | Nguyên nhân | Sửa ở lần export 2 |
| --- | --- | --- | --- |
| 039, 042 | Fail — "tiền điều kiện không đạt: payload của userToken không có trường role" (sai) | Script đọc `pm.collectionVariables.get('userToken')`, `00 Setup` lưu bằng `pm.environment.set` → chuỗi rỗng. Payload thật có `id`, `role`, `iat` | Đọc `pm.environment.get`; tách lý do |
| EXT-05 | Pass (403) nhưng không kết luận | Cùng nguyên nhân với `adminToken`: header gửi `Bearer ..B` (token rác) | Đọc `pm.environment.get`; thêm cờ tiền điều kiện |
| 048 | Fail — `data[6].code should be string` | Phần tử `code` = `null` do 003 tạo (B17-1) trong cùng lần chạy, không phải lỗi cấu trúc E3 | `COUPON_LIST` chỉ kiểm phần tử là object |

## Đề xuất regression CI

Nguồn: `hw06/newman/reports/20261208-222738_fr17/results.json` (lần chạy 2, đã duyệt). Tiêu chí: test mà **mọi** request (PRE, request test, `[kiểm tra sau]`) đều pass, và test có kết luận (có kỳ vọng cứng). Đã kiểm: 52 request được chọn không dùng biến do request bị loại tạo ra (biến chỉ đến từ PRE / pre-request của chính test hoặc `00 Setup`). Theo lần chạy 2: 45 request thực chạy, 164 assertion, 0 fail. Kỳ vọng CI (cùng FR-01, FR-09): 75 + 45 = 120 request thực chạy.

Nội dung file `hw06/ci/regression_FR17.txt` (đã duyệt 2026-12-08 22:32 và ghi đúng nguyên văn khối dưới):

```text
# Regression subset FR-17 cho CI — mỗi dòng là tên một request trong folder "FR-17 Coupon Management" (khớp nguyên văn).
# Nguồn: hw06/newman/reports/20261208-222738_fr17/results.json — chỉ lấy test mà mọi request (PRE, test, [kiểm tra sau]) đều pass và có kết luận.
# Request PRE và [kiểm tra sau] của một test đi cùng test đó. "00 Setup" do run_newman.ps1 tự thêm, không ghi ở đây.
# Newman chạy theo thứ tự trong collection (không theo thứ tự file), nên PRE luôn đứng trước test của nó.
# Dòng bắt đầu bằng # và dòng trống bị bỏ qua.
# 21 test, 52 request. Bị loại (fail, có trong Bug Report): 003, 004, 005, 006, 007, 009, 010, 011, 013, 015, 016, 018, 019, 020, 022, 023, 024, 025, 026, 027, 028, 037, 041, 044, 051, EXT-01, EXT-02, EXT-03, EXT-04, EXT-06
# Bị loại (pass nhưng là test quan sát, không có kỳ vọng cứng): 008 (DG-08), 014 (OPEN-08), 021 (OPEN-10), 029 (OPEN-09), 033, 034 (OPEN-11)
# 7 request "PRE ... Lấy id coupon ... qua GET /api/coupons" là bước dự phòng, tự bỏ qua (skipRequest) khi bước tạo coupon đã trả id (45 request thực chạy).
TC-FR17-001 Body cơ sở hợp lệ (percent 15, ngưỡng 200000)
TC-FR17-002 type = fixed hợp lệ
TC-FR17-012 discount_value = 1 (biên hợp lệ)
TC-FR17-017 min_order_amount = 0 (biên hợp lệ)
PRE TC-FR17-030 Tạo coupon st05 (fixed 10000, ngưỡng 0, hạn 2099-12-31)
TC-FR17-030 Mã fixed vừa tạo áp dụng được
PRE TC-FR17-031 Tạo coupon st06 (fixed 10000, ngưỡng 50000, hạn 2099-12-31)
TC-FR17-031 Ngưỡng 50000 được lưu: tổng 49999 bị từ chối
TC-FR17-031 [kiểm tra sau] đối chứng dương: tổng 60000 áp được
PRE TC-FR17-032 Tạo coupon st07 (fixed 10000, ngưỡng 0, hạn 2099-12-31)
PRE TC-FR17-032 Lấy id coupon st07 qua GET /api/coupons (nếu bước tạo không trả id)
PRE TC-FR17-032 Xóa coupon st07
TC-FR17-032 Mã đã xóa không áp dụng được
PRE TC-FR17-035 Tạo coupon st10a (fixed 10000, ngưỡng 0, hạn 2099-12-31)
PRE TC-FR17-035 Lấy id coupon st10a qua GET /api/coupons (nếu bước tạo không trả id)
PRE TC-FR17-035 Tạo coupon st10b (fixed 10000, ngưỡng 0, hạn 2099-12-31)
PRE TC-FR17-035 Xóa coupon st10a
TC-FR17-035 Xóa một mã không ảnh hưởng mã khác
TC-FR17-036 E1 thiếu header Authorization
TC-FR17-036 [kiểm tra sau] coupon không bị tạo thật
TC-FR17-038 E1 token rác
TC-FR17-038 [kiểm tra sau] coupon không bị tạo thật
TC-FR17-039 E1 token alg none tự gán role admin
TC-FR17-039 [kiểm tra sau] coupon không bị tạo thật
PRE TC-FR17-040 Tạo coupon se05 (fixed 10000, ngưỡng 0, hạn 2099-12-31)
PRE TC-FR17-040 Lấy id coupon se05 qua GET /api/coupons (nếu bước tạo không trả id)
TC-FR17-040 E2 thiếu header Authorization
TC-FR17-040 [kiểm tra sau] coupon còn, áp dụng được
PRE TC-FR17-042 Tạo coupon se07 (fixed 10000, ngưỡng 0, hạn 2099-12-31)
PRE TC-FR17-042 Lấy id coupon se07 qua GET /api/coupons (nếu bước tạo không trả id)
TC-FR17-042 E2 token alg none tự gán role admin
TC-FR17-042 [kiểm tra sau] coupon còn, áp dụng được
TC-FR17-043 E3 thiếu header Authorization
TC-FR17-045 code chứa payload SQL
TC-FR17-045 [kiểm tra sau] code được lưu đúng nguyên văn
PRE TC-FR17-046 Tạo coupon se11a (fixed 10000, ngưỡng 0, hạn 2099-12-31)
PRE TC-FR17-046 Lấy id coupon se11a qua GET /api/coupons (nếu bước tạo không trả id)
PRE TC-FR17-046 Tạo coupon se11b (fixed 10000, ngưỡng 0, hạn 2099-12-31)
PRE TC-FR17-046 Lấy id coupon se11b qua GET /api/coupons (nếu bước tạo không trả id)
TC-FR17-046 id nối điều kiện SQL chỉ chạm coupon tự tạo
TC-FR17-046 [kiểm tra sau] coupon A còn áp được (kết luận SEC-05)
TC-FR17-047 Field thừa is_active 0 không ghi đè trạng thái
TC-FR17-047 [kiểm tra sau] coupon còn, áp dụng được
TC-FR17-047 [kiểm tra sau] is_active trong danh sách khác 0
TC-FR17-048 Danh sách coupon đúng cấu trúc COUPON_LIST
PRE TC-FR17-049 Tạo coupon sc03 (fixed 10000, ngưỡng 0, hạn 2099-12-31)
TC-FR17-049 Giá trị coupon vừa tạo trả về đúng như đã gửi
PRE TC-FR17-050 Tạo coupon sc04 (fixed 10000, ngưỡng 0, hạn 2099-12-31)
PRE TC-FR17-050 Lấy id coupon sc04 qua GET /api/coupons (nếu bước tạo không trả id)
TC-FR17-050 Response xóa thành công
TC-FR17-EXT-05 Token admin bị sửa chữ ký
TC-FR17-EXT-05 [kiểm tra sau] coupon không bị tạo thật
```

Test được đưa vào (21):

| Nhóm | Test | Ghi chú |
| --- | --- | --- |
| Domain — E1 tạo hợp lệ | 001, 002, 012, 017 | Body cơ sở, `fixed`, biên hợp lệ `discount_value` = 1, `min_order_amount` = 0 |
| State — tác dụng tạo / xóa qua apply-coupon | 030, 031, 032, 035 | Mã mới áp được; ngưỡng được lưu (49 999 từ chối, 60 000 áp được); mã đã xóa không áp được; xóa A không ảnh hưởng B |
| Security — thiếu token / token xấu | 036, 038, 039, 040, 042, 043, EXT-05 | E1, E2, E3 thiếu token → 401; token rác, `alg: none` tự gán admin, token admin sửa chữ ký → 403; kiểm sau coupon không bị tạo / còn |
| Security — SEC-05, DG-11 | 045, 046, 047 | `code` chứa SQL lưu nguyên văn; `:id` nối điều kiện không xóa A; `is_active: 0` bị bỏ qua |
| Schema | 048, 049, 050 | Danh sách E3 (mã mẫu khớp `COUPON`), giá trị khứ hồi E1 → E3, response xóa thành công |

Test bị loại và lý do:

| Test | Lý do |
| --- | --- |
| 003 → 007, 009 → 011, 013, 015, 016, 018 → 020, 022, 023, 051, EXT-01 → EXT-04 | Fail — B17-1 (E1 không kiểm ràng buộc trường) |
| 027, 028 | Fail — B17-2 (trùng `code` trả 500) |
| 037, 041, 044 | Fail — B17-3 (API coupon nhận token role user) |
| 025, 026 | Fail — B17-4 (E2 không kiểm `id`) |
| 024, EXT-06 | Fail — BUG-FR01-08 (body lỗi trả HTML) |
| 008, 014, 021, 029, 033, 034 | Pass nhưng là test quan sát (DG-08, OPEN-08, OPEN-10, OPEN-09, OPEN-11): chỉ kiểm không 5xx (033: 200 + JSON), không có kỳ vọng cứng. **Ý kiến:** không đưa vào (đúng tiêu chí "có kết luận", như 012, 026 của FR-09) |

Lưu ý:
- Các test được chọn không đụng `id` mã mẫu, nên không ảnh hưởng bộ FR-09 (folder FR-09 chạy trước FR-17 trong collection). 048 cần 4 mã mẫu còn nguyên và `SAVE10` có trong danh sách.
- 030, 031, 032, 035, 040, 042, 046, 047 kiểm qua apply-coupon (đường `fixed`); nếu FR-09 đổi hành vi đường này thì các test FR-17 có thể fail theo.
- 048 sau lần export 2 vẫn chịu dữ liệu do test khác tạo (phần tử `code` = `null` từ 003), nhưng 003 không có trong bộ regression và 048 chỉ kiểm phần tử là object nên không bị ảnh hưởng.
- Khi bug được sửa, có thể thêm lại test bị loại tương ứng; không đổi request / assertion để test lọt vào bộ regression.

## Ghi chú cho giai đoạn trước

- `07_export.md` (đã duyệt): script dựng token xấu (039, 042, EXT-05) đọc token qua `pm.collectionVariables` thay vì `pm.environment` — xem mục 4. Đã sửa ở lần export 2 (`07_export.md`, mục "Lần export 2").
- `audited/FR17_audited.md`: dòng 048 và mục 0 (`COUPON_LIST` yêu cầu `code` string) chưa khớp lần export 2; EXT-05 chưa ghi cờ tiền điều kiện — người dùng quyết định cập nhật.

## Phản hồi người duyệt

### Lượt 1 — 2026-12-08 22:24 (không duyệt)

> Không duyệt 08_run lượt 1. Sửa rồi export lại:
> 1. 039, 042, EXT-05: script dựng token đọc pm.environment.get('userToken') / pm.environment.get('adminToken') (00 Setup lưu bằng pm.environment.set; đọc collectionVariables ra rỗng → EXT-05 gửi "Bearer ..B", 039/042 tiền điều kiện không đạt giả). Sửa thông báo lỗi PRE của 039/042: tách "không đọc được userToken" với "payload không có role".
> 2. 048: bỏ assertion "mọi phần tử có code kiểu string"; thay bằng "mọi phần tử là object" + giữ schema COUPON cho 4 mã mẫu + có SAVE10. Lý do: E1 nhận body thiếu code (B17-1) nên 003 tạo phần tử code = null trong cùng lần chạy → 048 fail theo B17-1, không phản ánh cấu trúc E3, và sẽ fail mọi lần chạy CI. Cập nhật mục JSON Schema / COUPON_LIST trong 07_export.md cho khớp.
> Ghi vào Phản hồi người duyệt của 08_run và 07_export. Sau khi export lại, chờ tôi khởi động lại backend rồi chạy lượt 2 cả folder FR-17.

Thay đổi đã áp dụng:
- Đã export lại folder `FR-17 Coupon Management` (lần export 2, chi tiết ở `07_export.md`): 039, 042, EXT-05 đọc token từ environment, thông báo "tiền điều kiện không đạt" tách lý do, EXT-05 có cờ tiền điều kiện; 048 chỉ kiểm mọi phần tử là object + schema `COUPON` cho 4 mã mẫu + có `SAVE10`. 5 request đổi, `merge_folder.js` `before 105 -> after 105`, JSON hợp lệ.
- Chưa chạy lượt 2: chờ người dùng khởi động lại backend. Kết quả lượt 1 ở trên giữ nguyên; khi chạy lượt 2, lượt 1 sẽ chuyển xuống một mục riêng để truy vết.

### Lần chạy 2 — 2026-12-08 22:27

> Đã khởi động lại

Thay đổi đã áp dụng: chạy lại cả folder `FR-17 Coupon Management` (report `20261208-222738_fr17`); cập nhật mục đầu, mục 1 → 3 theo lần chạy 2; chuyển lần chạy 1 xuống mục 4 (bảng khác biệt và nguyên nhân). Kết quả: 27 Pass / 30 Fail, cả 30 nghi bug SUT; 039, 042, 048 chuyển Pass, EXT-05 có kết luận.

### Lượt 2 — 2026-12-08 22:30

> Duyệt

Thay đổi đã áp dụng: duyệt lần chạy 2 (`20261208-222738_fr17`); không sửa kết quả. Theo bước 7 giai đoạn 8, thêm mục "Đề xuất regression CI" (21 test, 52 request); chưa ghi `hw06/ci/regression_FR17.txt`, chờ người dùng duyệt danh sách.

### Lượt 3 — 2026-12-08 22:32

> Duyệt

Thay đổi đã áp dụng: duyệt đề xuất regression CI; ghi `hw06/ci/regression_FR17.txt` đúng nguyên văn khối trong mục "Đề xuất regression CI" (21 test, 52 request). Không sửa workflow `.github/workflows/api-tests.yml` (workflow tự đọc mọi `hw06/ci/regression_*.txt`). Chưa chạy thử cục bộ bộ regression.
