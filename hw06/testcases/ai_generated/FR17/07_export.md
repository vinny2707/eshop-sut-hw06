# FR17 — POST /api/admin/coupons, DELETE /api/admin/coupons/:id, GET /api/coupons — Giai đoạn 7: Export

| Mục | Giá trị |
| --- | --- |
| Đầu vào | `hw06/testcases/audited/FR17_audited.md` (51 test AI: 46 VALID, 5 INCOMPLETE, 0 INVALID; mục 5: 6 test EXT `TC-FR17-EXT-01` → `06`) |
| Collection | `hw06/postman/collections/23120409_HW06_API_Testing.postman_collection.json`, folder `FR-17 Coupon Management` |
| Items | `hw06/testcases/ai_generated/FR17/07_items.json` (105 request: 31 PRE, 57 request test, 17 `[kiểm tra sau]`) |
| merge_folder.js | Lần export 2: `Requests : before 105 -> after 105 (PRE: 31, TC: 74)`; `JSON valid : yes (re-parsed after write)` (lần 1: `before 0 -> after 105`; TC = 57 request test + 17 `[kiểm tra sau]`) |
| Data file | Không dùng (mỗi test Domain đổi một trường khác nhau và có `code` sinh động riêng, không chung một khuôn request) |
| JSON hợp lệ | Có (đã parse lại sau khi ghi). Đã so với bản commit: `info`, script cấp collection (`X-Student-Id`), biến collection, `00 Setup`, `FR-01 Register`, `FR-09 Apply Coupon` giữ nguyên; chỉ folder `FR-17 Coupon Management` thay đổi |
| Trạng thái | Lần export 2 chờ duyệt (2026-12-08 22:24, theo phản hồi 08_run lượt 1); lần export 1 đã duyệt (2026-12-08 22:07) |

Cách dựng request:
- **Không đọc `backend/`**; request và assertion lấy từ cột Request / Kết quả mong đợi của file audited (5 test INCOMPLETE dùng bản đã sửa ở điểm dừng duyệt: 004 PRE kiểm chưa có `code` rỗng; 031 thêm đối chứng dương 60 000; 046 tập `[200, 204, 400, 404]`, kết luận SEC-05 chỉ ở bước kiểm sau; 047 thêm kiểm `is_active` qua E3; 048 đủ schema chỉ cho 4 mã mẫu).
- **`code` sinh động** một lần ở pre-request: `F17` + ID tạm viết hoa + `Date.now()` (ví dụ `F17D06…`, `F17ST05…`), lưu `{{<tag>Code}}`; TC-FR17-005 lưu số `{{d05CodeNum}}` = `Date.now()` và gửi không ngoặc kép; TC-FR17-029 lưu thêm `{{st03CodeLower}}`; TC-FR17-045 = `F17SE10<Date.now()>' OR '1'='1`.
- **Token** `{{adminToken}}`, `{{userToken}}`, `{{userId}}` lấy từ `00 Setup` (`run_newman.ps1 -Folder` tự thêm). Header `X-Student-Id` do script cấp collection gắn.
- **Coupon tự tạo:** `PRE TC-FR17-NNN Tạo coupon <tag> (fixed 10000, ngưỡng 0, hạn 2099-12-31)` (031: ngưỡng 50 000), đạt khi 200 hoặc 201. Khi cần `id`: bước tạo lưu `{{<tag>CouponId}}` nếu response có `id` (hoặc `coupon.id`); nếu không, `PRE … Lấy id coupon <tag> qua GET /api/coupons` tìm theo `code` (tự bỏ qua bằng `pm.execution.skipRequest()` khi đã có id). Xóa trong PRE: `DELETE /api/admin/coupons/{{<tag>CouponId}}` đạt khi 200 hoặc 204. Không request nào dùng `id` của mã mẫu.
- **Danh sách E3** (DG-12): hàm `couponList` nhận body là mảng, hoặc object có **đúng một** field mảng; dùng chung cho PRE lấy id, kiểm sau và test E3.
- **Cờ tiền điều kiện** `tcNNN_pre_ok`: PRE đầu reset `'no'` rồi đặt `'yes'` khi đúng status; PRE sau đặt lại `'no'` nếu sai status / không tìm được id. Cờ không phải `'yes'` → request test chỉ ghi một assertion fail `TC-FR17-NNN tiền điều kiện không đạt — không kết luận`.
- **`[kiểm tra sau]`** là request riêng tên `TC-FR17-NNN [kiểm tra sau] …` đặt ngay sau request test:
  - luôn chạy (khi cờ PRE đạt): 028 (mã gốc không bị ghi đè), 031 (đối chứng dương), 036 → 039 và EXT-05, EXT-06 (`GET /api/coupons` — coupon không bị tạo thật), 040 → 042 (apply-coupon — coupon còn), 046 (coupon A còn);
  - chỉ chạy khi request test trả 2xx (lưu status vào `{{tcNNN_main}}` / `{{extNN_main}}`, ngược lại `skipRequest()`): 045 (`code` lưu nguyên văn), 047 (apply-coupon và `is_active` ≠ 0), EXT-03 (`expired_at` lưu thành gì), EXT-04 (`discount_value` hữu hạn).
- **Token xấu:**
  - 039, 042: pre-request đọc `pm.environment.get('userToken')` (`00 Setup` lưu token bằng `pm.environment.set`), giải mã payload, đổi `role` thành `admin`, ghép header `{"alg":"none","typ":"JWT"}` (base64url `eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0`) và chữ ký rỗng → `{{se04NoneAdminToken}}`, `{{se07NoneAdminToken}}`. Không dựng được → cờ `'no'` và lý do lưu vào `{{tc039_pre_ok_why}}` / `{{tc042_pre_ok_why}}`, hiện trong assertion "tiền điều kiện không đạt": "không đọc được userToken từ environment", "payload của userToken không có trường role", "không giải mã được payload userToken: …"; 042 thêm "PRE tạo / lấy id coupon se07 không đạt". `atob` / `btoa` dùng bản toàn cục, không có thì `require('atob')` / `require('btoa')`.
  - EXT-05: đọc `pm.environment.get('adminToken')`, đổi **ký tự đầu** của phần chữ ký sang ký tự kế tiếp trong bảng base64url → `{{ext05BadSigToken}}` (ký tự đầu mang đủ 6 bit dữ liệu, chữ ký chắc chắn khác). Không đọc được token 3 phần → cờ `ext05_pre_ok` = `'no'`, request test báo "tiền điều kiện không đạt" và bước kiểm sau tự bỏ qua (lần export 1 không có cờ này nên gửi `Bearer ..B` mà vẫn pass).
- **Body thô:** 024 (`{"code": "F17D25", "type": "percent",`) và EXT-04 (`"discount_value": 1e400`) giữ nguyên chuỗi; EXT-06 gửi body JSON với `Content-Type: text/plain`.
- **`:id` SQL (046):** path `/api/admin/coupons/{{se11bCouponId}}%20OR%20id%3D{{se11aCouponId}}` (URL-encode khoảng trắng và `=`).
- **Test quan sát** (008, 014, 021, 029, 033, 034): kiểm không 5xx (033: status 200 + JSON), ghi status / dữ liệu vào tên assertion + `console.log`; không có kỳ vọng cứng.
- **Schema (048):** `COUPON_LIST` = `{"type": "array", "items": {"type": "object"}}` — mọi phần tử chỉ kiểm là object (lần export 2 bỏ yêu cầu `code` kiểu string: E1 nhận body thiếu `code` (B17-1) nên 003 tạo phần tử `code` = `null` ngay trong cùng lần chạy, fail đó thuộc B17-1, không phản ánh cấu trúc E3); `pm.expect(c).to.have.jsonSchema(COUPON)` cho từng mã mẫu có trong danh sách; danh sách có `SAVE10`. Response thành công E1, E2 không assert field (GAP-12).
- **Không lộ lỗi SQL** (045, 046): body không khớp `/SQLITE_ERROR|syntax error/i`. **Không lộ chi tiết nội bộ** (051): body không khớp `/at \/|SQLITE_|NOT NULL constraint/`.

## 1. Ánh xạ test → request

| ID test | Tên request | Request chuẩn bị (PRE) | Assertion chính | Data file (cột) |
| --- | --- | --- | --- | --- |
| TC-FR17-001 | `TC-FR17-001 Body cơ sở hợp lệ (percent 15, ngưỡng 200000)` | — | status thuộc [200, 201]; response là JSON | — |
| TC-FR17-002 | `TC-FR17-002 type = fixed hợp lệ` | — | status thuộc [200, 201]; Content-Type JSON; body là JSON object | — |
| TC-FR17-003 | `TC-FR17-003 Thiếu field code` | — | status 400; Content-Type JSON; response là JSON | — |
| TC-FR17-004 | `TC-FR17-004 code rỗng` | GET /api/coupons — chưa có coupon code rỗng | status 400; Content-Type JSON; response là JSON | — |
| TC-FR17-005 | `TC-FR17-005 code sai kiểu (số)` | — | status 400; Content-Type JSON; response là JSON | — |
| TC-FR17-006 | `TC-FR17-006 Thiếu field type` | — | status 400; Content-Type JSON; response là JSON | — |
| TC-FR17-007 | `TC-FR17-007 type ngoài tập (amount)` | — | status 400; Content-Type JSON; response là JSON | — |
| TC-FR17-008 | `TC-FR17-008 type chữ hoa PERCENT (quan sát DG-08)` | — | không 5xx; quan sát DG-08: status (ghi lúc chạy) | — |
| TC-FR17-009 | `TC-FR17-009 Thiếu field discount_value` | — | status 400; Content-Type JSON; response là JSON | — |
| TC-FR17-010 | `TC-FR17-010 discount_value = -1` | — | status 400; Content-Type JSON; response là JSON | — |
| TC-FR17-011 | `TC-FR17-011 discount_value = 0 (biên không hợp lệ)` | — | status 400; Content-Type JSON; response là JSON | — |
| TC-FR17-012 | `TC-FR17-012 discount_value = 1 (biên hợp lệ)` | — | status thuộc [200, 201]; response là JSON | — |
| TC-FR17-013 | `TC-FR17-013 discount_value sai kiểu (chuỗi "15")` | — | status 400; Content-Type JSON; response là JSON | — |
| TC-FR17-014 | `TC-FR17-014 percent 150 (quan sát OPEN-08)` | — | không 5xx; quan sát OPEN-08: status (ghi lúc chạy) | — |
| TC-FR17-015 | `TC-FR17-015 Thiếu field min_order_amount` | — | status 400; Content-Type JSON; response là JSON | — |
| TC-FR17-016 | `TC-FR17-016 min_order_amount = -1` | — | status 400; Content-Type JSON; response là JSON | — |
| TC-FR17-017 | `TC-FR17-017 min_order_amount = 0 (biên hợp lệ)` | — | status thuộc [200, 201]; response là JSON | — |
| TC-FR17-018 | `TC-FR17-018 Thiếu field expired_at` | — | status 400; Content-Type JSON; response là JSON | — |
| TC-FR17-019 | `TC-FR17-019 expired_at không phải ngày (abc)` | — | status 400; Content-Type JSON; response là JSON | — |
| TC-FR17-020 | `TC-FR17-020 expired_at ngày không tồn tại (2025-13-45)` | — | status 400; Content-Type JSON; response là JSON | — |
| TC-FR17-021 | `TC-FR17-021 expired_at quá khứ 2020-01-01 (quan sát OPEN-10)` | — | không 5xx; quan sát OPEN-10: status (ghi lúc chạy) | — |
| TC-FR17-022 | `TC-FR17-022 max_uses_per_user = 0 (biên không hợp lệ)` | — | status 400; Content-Type JSON; response là JSON | — |
| TC-FR17-023 | `TC-FR17-023 max_uses_per_user = 1.5` | — | status 400; Content-Type JSON; response là JSON | — |
| TC-FR17-024 | `TC-FR17-024 Body JSON sai cú pháp` | — | status 400; Content-Type JSON; response là JSON | — |
| TC-FR17-025 | `TC-FR17-025 id không tồn tại (999999999)` | — | status 404 (quy ước HTTP, không trích FR-17); Content-Type JSON; response là JSON | — |
| TC-FR17-026 | `TC-FR17-026 id sai định dạng (abc)` | — | status thuộc [400, 404]; không 2xx; không 5xx; response là JSON | — |
| TC-FR17-027 | `TC-FR17-027 Tạo mã trùng mã mẫu SAVE10 bị từ chối` | — | status thuộc [400, 409]; Content-Type JSON; response là JSON | — |
| TC-FR17-028 | `TC-FR17-028 Tạo mã trùng code vừa tạo bị từ chối` | Tạo coupon st02 (fixed 10000, ngưỡng 0, hạn 2099-12-31) | status thuộc [400, 409]; Content-Type JSON; response là JSON<br>[kiểm tra sau] status 200; Content-Type JSON; discount_amount = 10000; final_amount = 90000 | — |
| TC-FR17-029 | `TC-FR17-029 Tạo mã chỉ khác hoa thường (quan sát OPEN-09)` | Tạo coupon st03 (fixed 10000, ngưỡng 0, hạn 2099-12-31) | không 5xx; quan sát OPEN-09 (2xx = phân biệt hoa thường, 400/409 = không phân biệt): status (ghi lúc chạy) | — |
| TC-FR17-030 | `TC-FR17-030 Mã fixed vừa tạo áp dụng được` | Tạo coupon st05 (fixed 10000, ngưỡng 0, hạn 2099-12-31) | status 200; Content-Type JSON; discount_amount = 10000; final_amount = 90000 | — |
| TC-FR17-031 | `TC-FR17-031 Ngưỡng 50000 được lưu: tổng 49999 bị từ chối` | Tạo coupon st06 (fixed 10000, ngưỡng 50000, hạn 2099-12-31) | status 400; Content-Type JSON; response là JSON<br>[kiểm tra sau] status 200; Content-Type JSON; discount_amount = 10000; final_amount = 50000 | — |
| TC-FR17-032 | `TC-FR17-032 Mã đã xóa không áp dụng được` | Tạo coupon st07 (fixed 10000, ngưỡng 0, hạn 2099-12-31)<br>Lấy id coupon st07 qua GET /api/coupons (nếu bước tạo không trả id)<br>Xóa coupon st07 | status thuộc [400, 404]; không phải 200; response là JSON | — |
| TC-FR17-033 | `TC-FR17-033 Mã đã xóa còn trong danh sách không (quan sát OPEN-11)` | Tạo coupon st08 (fixed 10000, ngưỡng 0, hạn 2099-12-31)<br>Lấy id coupon st08 qua GET /api/coupons (nếu bước tạo không trả id)<br>Xóa coupon st08 | status 200; response là JSON; quan sát OPEN-11: mã đã xóa còn / không còn trong danh sách, `is_active` nếu có (ghi lúc chạy) | — |
| TC-FR17-034 | `TC-FR17-034 Xóa lần 2 cùng id (quan sát OPEN-11)` | Tạo coupon st09 (fixed 10000, ngưỡng 0, hạn 2099-12-31)<br>Lấy id coupon st09 qua GET /api/coupons (nếu bước tạo không trả id)<br>Xóa coupon st09 | không 5xx; quan sát OPEN-11 (404 nếu xóa hẳn, 2xx có thể do xóa mềm): status (ghi lúc chạy) | — |
| TC-FR17-035 | `TC-FR17-035 Xóa một mã không ảnh hưởng mã khác` | Tạo coupon st10a (fixed 10000, ngưỡng 0, hạn 2099-12-31)<br>Lấy id coupon st10a qua GET /api/coupons (nếu bước tạo không trả id)<br>Tạo coupon st10b (fixed 10000, ngưỡng 0, hạn 2099-12-31)<br>Xóa coupon st10a | status 200; Content-Type JSON; discount_amount = 10000; final_amount = 90000 | — |
| TC-FR17-036 | `TC-FR17-036 E1 thiếu header Authorization` | — | status 401; không 2xx; Content-Type JSON; response là JSON<br>[kiểm tra sau] status 200; lấy được danh sách coupon (giả định DG-12); danh sách không có code đã gửi (có → coupon bị tạo thật) | — |
| TC-FR17-037 | `TC-FR17-037 E1 token role user` | — | status 403; không 2xx; Content-Type JSON; response là JSON<br>[kiểm tra sau] status 200; lấy được danh sách coupon (giả định DG-12); danh sách không có code đã gửi (có → coupon bị tạo thật) | — |
| TC-FR17-038 | `TC-FR17-038 E1 token rác` | — | status thuộc [401, 403]; Content-Type JSON; response là JSON<br>[kiểm tra sau] status 200; lấy được danh sách coupon (giả định DG-12); danh sách không có code đã gửi (có → coupon bị tạo thật) | — |
| TC-FR17-039 | `TC-FR17-039 E1 token alg none tự gán role admin` | (pre-request: dựng token từ `pm.environment.get('userToken')`, cờ `tc039_pre_ok`) | status thuộc [401, 403]; Content-Type JSON; response là JSON<br>[kiểm tra sau] status 200; lấy được danh sách coupon (giả định DG-12); danh sách không có code đã gửi (có → coupon bị tạo thật) | — |
| TC-FR17-040 | `TC-FR17-040 E2 thiếu header Authorization` | Tạo coupon se05 (fixed 10000, ngưỡng 0, hạn 2099-12-31)<br>Lấy id coupon se05 qua GET /api/coupons (nếu bước tạo không trả id) | status 401; không 2xx; Content-Type JSON; response là JSON<br>[kiểm tra sau] coupon còn: apply-coupon status 200 (không 200 → coupon bị xóa thật); discount_amount = 10000 | — |
| TC-FR17-041 | `TC-FR17-041 E2 token role user` | Tạo coupon se06 (fixed 10000, ngưỡng 0, hạn 2099-12-31)<br>Lấy id coupon se06 qua GET /api/coupons (nếu bước tạo không trả id) | status 403; không 2xx; Content-Type JSON; response là JSON<br>[kiểm tra sau] coupon còn: apply-coupon status 200 (không 200 → coupon bị xóa thật); discount_amount = 10000 | — |
| TC-FR17-042 | `TC-FR17-042 E2 token alg none tự gán role admin` | Tạo coupon se07 (fixed 10000, ngưỡng 0, hạn 2099-12-31)<br>Lấy id coupon se07 qua GET /api/coupons (nếu bước tạo không trả id)<br>(pre-request: dựng token từ `pm.environment.get('userToken')`) | status thuộc [401, 403]; Content-Type JSON; response là JSON<br>[kiểm tra sau] coupon còn: apply-coupon status 200 (không 200 → coupon bị xóa thật); discount_amount = 10000 | — |
| TC-FR17-043 | `TC-FR17-043 E3 thiếu header Authorization` | — | status 401; không 2xx; Content-Type JSON; response là JSON; body không chứa danh sách coupon | — |
| TC-FR17-044 | `TC-FR17-044 E3 token role user` | — | status 403; không 2xx; Content-Type JSON; response là JSON; body không chứa danh sách coupon | — |
| TC-FR17-045 | `TC-FR17-045 code chứa payload SQL` | — | không 5xx; body không chứa thông báo lỗi SQL; status thuộc [200, 201, 400] (README không giới hạn ký tự của code)<br>[kiểm tra sau] status 200; có phần tử code đúng nguyên văn (giả định DG-12) | — |
| TC-FR17-046 | `TC-FR17-046 id nối điều kiện SQL chỉ chạm coupon tự tạo` | Tạo coupon se11a (fixed 10000, ngưỡng 0, hạn 2099-12-31)<br>Lấy id coupon se11a qua GET /api/coupons (nếu bước tạo không trả id)<br>Tạo coupon se11b (fixed 10000, ngưỡng 0, hạn 2099-12-31)<br>Lấy id coupon se11b qua GET /api/coupons (nếu bước tạo không trả id) | status thuộc [200, 204, 400, 404]; không 5xx; body không chứa thông báo lỗi SQL; nếu 2xx: quan sát "parse lỏng :id" (không kết luận bug)<br>[kiểm tra sau] coupon A còn: apply-coupon status 200 (A bị xóa → nối chuỗi SQL, nghi bug SEC-05); discount_amount = 10000 | — |
| TC-FR17-047 | `TC-FR17-047 Field thừa is_active 0 không ghi đè trạng thái` | — | status thuộc [200, 201, 400]; không 5xx<br>[kiểm tra sau] mã vẫn áp được: apply-coupon status 200 (không 200 → field thừa is_active ghi đè trạng thái); discount_amount = 10000<br>[kiểm tra sau] status 200; có phần tử code = se12Code (giả định DG-12); is_active ≠ 0 (không có trường → không quan sát được) | — |
| TC-FR17-048 | `TC-FR17-048 Danh sách coupon đúng cấu trúc COUPON_LIST` | — | status 200; Content-Type JSON; body là mảng hoặc object có đúng một field mảng (DG-12); mọi phần tử là object (COUPON_LIST); mã mẫu có trong danh sách khớp schema COUPON (mỗi mã một assertion); danh sách có SAVE10 | — |
| TC-FR17-049 | `TC-FR17-049 Giá trị coupon vừa tạo trả về đúng như đã gửi` | Tạo coupon sc03 (fixed 10000, ngưỡng 0, hạn 2099-12-31) | status 200; có phần tử code = sc03Code (giả định DG-12); type = fixed; discount_value = 10000; min_order_amount = 0; max_uses_per_user = 1; expired_at bắt đầu bằng 2099-12-31 (field vắng → không quan sát được) | — |
| TC-FR17-050 | `TC-FR17-050 Response xóa thành công` | Tạo coupon sc04 (fixed 10000, ngưỡng 0, hạn 2099-12-31)<br>Lấy id coupon sc04 qua GET /api/coupons (nếu bước tạo không trả id) | status thuộc [200, 204]; 200: Content-Type JSON; 200: body là JSON; 204: body rỗng | — |
| TC-FR17-051 | `TC-FR17-051 Lỗi thiếu max_uses_per_user là JSON, không lộ chi tiết nội bộ` | — | status 400; Content-Type JSON; response là JSON; body không lộ stack trace / lỗi CSDL | — |
| TC-FR17-EXT-01 | `TC-FR17-EXT-01 code = null` | — | status 400; không 2xx; không 5xx; response là JSON | — |
| TC-FR17-EXT-02 | `TC-FR17-EXT-02 discount_value = null` | — | status 400; không 2xx; không 5xx; response là JSON | — |
| TC-FR17-EXT-03 | `TC-FR17-EXT-03 expired_at ngày không tồn tại 2099-02-30` | — | status 400; response là JSON; không 5xx<br>[kiểm tra sau] status 200; có phần tử code = ext03Code (giả định DG-12); quan sát: `expired_at` được lưu thành gì (ghi lúc chạy) | — |
| TC-FR17-EXT-04 | `TC-FR17-EXT-04 discount_value cực lớn (1e400)` | — | status 400; không 5xx<br>[kiểm tra sau] status 200; có phần tử code = ext04Code (giả định DG-12); discount_value là số hữu hạn (không null) | — |
| TC-FR17-EXT-05 | `TC-FR17-EXT-05 Token admin bị sửa chữ ký` | (pre-request: sửa chữ ký `pm.environment.get('adminToken')`, cờ `ext05_pre_ok`) | status thuộc [401, 403]; Content-Type JSON; response là JSON; không 2xx<br>[kiểm tra sau] status 200; lấy được danh sách coupon (giả định DG-12); danh sách không có code đã gửi (có → coupon bị tạo thật) | — |
| TC-FR17-EXT-06 | `TC-FR17-EXT-06 Body không phải JSON (Content-Type text/plain)` | — | status thuộc [400, 415]; không 2xx; không 5xx<br>[kiểm tra sau] status 200; lấy được danh sách coupon (giả định DG-12); danh sách không có code đã gửi (có → coupon bị tạo thật) | — |
## 2. Test bị bỏ qua

| ID test | Nhãn audit | Lý do bỏ qua |
| --- | --- | --- |
| — | — | Không có: 51/51 test AI có nhãn VALID hoặc INCOMPLETE, không có INVALID hay chưa có nhãn; 6/6 test EXT được export (cột Nhãn audit của EXT để trống — không dùng làm điều kiện, theo SKILL.md) |

Test lỗi chỉ kiểm status + JSON vì **spec không quy định body lỗi** (GAP-12): TC-FR17-003 → 007, 009 → 011, 013, 015, 016, 018 → 020, 022 → 024, 031 (400 + `Content-Type` JSON + parse JSON); 025 (404); 026, 032 (`[400, 404]`); 027, 028 (`[400, 409]`); 036, 040, 043 (401); 037, 041, 044 (403); 038, 039, 042, EXT-05 (`[401, 403]`); EXT-01, EXT-02 (400 + không 2xx / 5xx). 051 kiểm thêm không lộ chi tiết nội bộ; 043, 044 kiểm thêm body không chứa danh sách.

Ghi chú khi chạy (giai đoạn 8):
- TC-FR17-024: assertion `Content-Type` / "response là JSON" dự kiến fail cùng nguyên nhân BUG-FR01-08 → gộp vào BUG-FR01-08, không tạo bug mới.
- Test kiểm qua apply-coupon (028, 030 → 032, 035, 040 → 042, 046, 047) phụ thuộc FR-09 đường `fixed`; apply-coupon không kiểm JWT (BUG-FR09-03) nên các bước này chỉ dựa vào status và `discount_amount`.
- Dữ liệu: mọi coupon tự tạo (và coupon do server nhận nhầm body sai, ví dụ `code` = `null` ở EXT-01) còn trong CSDL tới khi khởi động lại backend; `code` sinh động nên chạy lại không trùng, trừ 004 (PRE kiểm `code` rỗng — chạy lại sau khi server nhận `""` sẽ "tiền điều kiện không đạt") và 027 (gửi `SAVE10`).
- 039, 042 phụ thuộc payload JWT có trường `role`; nếu không có thì "tiền điều kiện không đạt".

## 3. Thống kê

| Tổng trong audited | Export | Bỏ qua | Request PRE | Request `[kiểm tra sau]` | Request dùng data file |
| --- | --- | --- | --- | --- | --- |
| 51 + 6 EXT | 57 test → 57 request test | 0 | 31 | 17 | 0 |

## Ghi chú cho giai đoạn trước

- Lần export 2 làm theo phản hồi của người dùng ở `08_run.md` lượt 1 (không qua file audited mới). Hai điểm khác `audited/FR17_audited.md` hiện tại: TC-FR17-048 bỏ yêu cầu "mọi phần tử có `code` kiểu string" (bảng audited mục 0 và dòng 048 vẫn ghi `COUPON_LIST` có `required: ["code"]`, `code` string); TC-FR17-EXT-05 có thêm cờ tiền điều kiện. Người dùng quyết định cập nhật file audited (skill không sửa).

## Phản hồi người duyệt

### Lượt 1 — 2026-12-08 22:05 (chưa duyệt)

Phản hồi nguyên văn:

> Sửa:
> 1. TC-FR17-047 [kiểm tra sau] apply-coupon: đổi tên assertion thành "TC-FR17-047 mã vẫn áp được: apply-coupon status 200 (không 200 → field thừa is_active ghi đè trạng thái)" — bản hiện tại chép từ test E2 ("coupon bị xóa thật") sai nghĩa. Sửa ở 07_items.json, collection (chạy lại merge) và bảng ánh xạ.
> 2. Bảng ánh xạ 07_export.md: các ô có phần tên động bị cụt (008, 014, 021, 029, 033, 034 "status "/"mã đã xóa "; 048 "mã mẫu ;"; 049 "; ;"). Ghi mô tả đầy đủ, ví dụ "quan sát: status (ghi lúc chạy)", "mã mẫu có trong danh sách khớp schema COUPON", "type = fixed; discount_value = 10000; min_order_amount = 0; max_uses_per_user = 1 (field vắng → không quan sát được)".
> Ghi thay đổi vào Phản hồi người duyệt.

Thay đổi đã áp dụng:
- TC-FR17-047 `[kiểm tra sau] coupon còn, áp dụng được`: assertion đổi thành "TC-FR17-047 mã vẫn áp được: apply-coupon status 200 (không 200 → field thừa is_active ghi đè trạng thái)" trong `07_items.json` (script sinh thêm tham số tên assertion; 040 → 042 giữ tên cũ); chạy lại `merge_folder.js`: `before 105 -> after 105 (PRE: 31, TC: 74)`, JSON hợp lệ; so với lần export trước chỉ request này đổi. Tên request giữ nguyên.
- Bảng ánh xạ: ô của 008, 014, 021, 029, 034 ghi "status (ghi lúc chạy)"; 033 ghi "mã đã xóa còn / không còn trong danh sách, `is_active` nếu có (ghi lúc chạy)"; 048 "mã mẫu có trong danh sách khớp schema COUPON (mỗi mã một assertion)"; 049 ghi đủ các field và "(field vắng → không quan sát được)"; 047 cập nhật tên assertion mới. Rà thêm cùng lỗi: 046 bổ sung "nếu 2xx: quan sát parse lỏng :id", EXT-03 bổ sung "quan sát: `expired_at` được lưu thành gì" (hai assertion quan sát trước đó bị lọc khỏi bảng).

### Lượt 2 — 2026-12-08 22:07

> Duyệt

Thay đổi đã áp dụng: không có. Giai đoạn 7 đã duyệt; file và collection không sửa thêm. Chờ người dùng gọi `/api-test-generator run FR-17`.

### Lần export 2 — 2026-12-08 22:24 (theo phản hồi `08_run.md` lượt 1)

> Không duyệt 08_run lượt 1. Sửa rồi export lại:
> 1. 039, 042, EXT-05: script dựng token đọc pm.environment.get('userToken') / pm.environment.get('adminToken') (00 Setup lưu bằng pm.environment.set; đọc collectionVariables ra rỗng → EXT-05 gửi "Bearer ..B", 039/042 tiền điều kiện không đạt giả). Sửa thông báo lỗi PRE của 039/042: tách "không đọc được userToken" với "payload không có role".
> 2. 048: bỏ assertion "mọi phần tử có code kiểu string"; thay bằng "mọi phần tử là object" + giữ schema COUPON cho 4 mã mẫu + có SAVE10. Lý do: E1 nhận body thiếu code (B17-1) nên 003 tạo phần tử code = null trong cùng lần chạy → 048 fail theo B17-1, không phản ánh cấu trúc E3, và sẽ fail mọi lần chạy CI. Cập nhật mục JSON Schema / COUPON_LIST trong 07_export.md cho khớp.
> Ghi vào Phản hồi người duyệt của 08_run và 07_export. Sau khi export lại, chờ tôi khởi động lại backend rồi chạy lượt 2 cả folder FR-17.

Thay đổi đã áp dụng:
- Script sinh `07_items.json`: 039, 042 đọc `pm.environment.get('userToken')`; lý do không dựng được token tách ba trường hợp (không đọc được `userToken` / payload không có `role` / không giải mã được), lưu biến `tcNNN_pre_ok_why` và hiện trong assertion "tiền điều kiện không đạt" (042 thêm trường hợp PRE tạo / lấy id coupon không đạt). EXT-05 đọc `pm.environment.get('adminToken')`; thêm cờ `ext05_pre_ok` để không pass khi không đọc được token (bước kiểm sau cũng theo cờ này).
- TC-FR17-048: `COUPON_LIST` đổi thành mảng các object (bỏ `required: ["code"]`, `code` string); giữ `COUPON` cho 4 mã mẫu và assertion có `SAVE10`.
- Kiểm thử script bằng dữ liệu giả: token có `role` → token `alg: none` payload `role = admin`; không có token → cờ `'no'` với lý do "không đọc được userToken từ environment".
- Chạy lại `merge_folder.js`: `before 105 -> after 105 (PRE: 31, TC: 74)`, JSON hợp lệ. So với lần export 1, chỉ 5 request đổi: `TC-FR17-039 …`, `TC-FR17-042 …`, `TC-FR17-048 …`, `TC-FR17-EXT-05 Token admin bị sửa chữ ký`, `TC-FR17-EXT-05 [kiểm tra sau] coupon không bị tạo thật`; 100 request còn lại giống hệt. Các folder khác không đổi.
- Cập nhật mục "Cách dựng request" (token xấu, Schema 048), bảng ánh xạ (039, 042, 048, EXT-05), dòng merge và trạng thái; thêm ghi chú lệch so với file audited (mục "Ghi chú cho giai đoạn trước").
