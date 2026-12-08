# FR09 — POST /api/apply-coupon — Giai đoạn 7: Export

| Mục | Giá trị |
| --- | --- |
| Đầu vào | `hw06/testcases/audited/FR09_audited.md` (39 test AI: 29 VALID, 10 INCOMPLETE, 0 INVALID — bản sửa sau lần chạy `20261208-140339_fr09`; mục 5: 6 test EXT `TC-FR09-EXT-01` → `06`) |
| Collection | `hw06/postman/collections/23120409_HW06_API_Testing.postman_collection.json`, folder `FR-09 Apply Coupon` |
| Items | `hw06/testcases/ai_generated/FR09/07_items.json` (130 request) |
| merge_folder.js | Lần export 2: `Requests : before 130 -> after 130 (PRE: 85, TC: 45)`; `JSON valid : yes (re-parsed after write)` (lần 1: `before 0 -> after 130`) |
| Data file | Không dùng (mỗi test có user / coupon riêng nên không chung một khuôn request) |
| JSON hợp lệ | Có (đã parse lại sau khi ghi). Đã so với bản commit: `info`, script cấp collection (`X-Student-Id`), biến collection, `00 Setup`, `FR-01 Register`, `FR-17 Coupon Management` giữ nguyên; chỉ folder `FR-09 Apply Coupon` thay đổi |
| Trạng thái | Đã duyệt (lần export 2: 2026-12-08 14:21; lần export 1: 2026-12-08 13:57) |

Cách dựng request:
- **Không đọc `backend/`**; request và assertion lấy từ cột Request / Kết quả mong đợi của file audited (bản đã sửa với test INCOMPLETE: 013 dùng coupon tự tạo `percent` 10 %, ngưỡng 0; 023, 024 coupon `percent`; 029 → 032 tập `[401, 403]`; 032 header `Bearer ` token rỗng).
- **User mới** (mục 0 của file audited): `PRE TC-FR09-NNN Đăng ký user <tag>` (email `<tag>.<Date.now()>@domain.com` sinh một lần ở pre-request, lưu `{{<tag>Email}}`, `{{<tag>UserId}}` = `id` trả về) và `PRE TC-FR09-NNN Đăng nhập user <tag>` (lưu `{{<tag>Token}}`). Tên biến theo ID tạm (`d01`, `st03a`, `se06b`, `ext03`…). Test 028, 029, 032 chỉ đăng ký (không đăng nhập), 033 đăng ký `se06b` không đăng nhập (034 đăng nhập sau).
- **User mẫu** `{{userToken}}`, `{{userId}}` và `{{adminToken}}` lấy từ `00 Setup` (`run_newman.ps1 -Folder` tự thêm): TC-FR09-008, 009, 010, 016, 039 và các test dùng coupon tự tạo (013, 021 → 026).
- **Coupon tự tạo** (FR-17): `PRE ... Tạo coupon <tag>` gọi `POST /api/admin/coupons` token admin, body spec 6.4, đạt khi 200 hoặc 201; `code` = `<TAG><Date.now()>` lưu `{{<tag>Code}}`. Ngày động TC-FR09-021, 022: `new Date(Date.now() ± 2 × 86400000).toISOString().slice(0, 10)` (UTC, DG-05), lưu `{{st05ExpiredAt}}`, `{{st06ExpiredAt}}`.
- **TC-FR09-025:** bước tạo lưu `{{st09CouponId}}` nếu response có `id` (hoặc `coupon.id`); nếu không, `PRE ... Lấy id coupon st09 qua GET /api/coupons` tìm theo `code` (response là mảng hoặc `{coupons: [...]}`); request này tự bỏ qua bằng `pm.execution.skipRequest()` khi đã có id. Rồi `DELETE /api/admin/coupons/{{st09CouponId}}` đạt khi 200 hoặc 204.
- **Cờ tiền điều kiện** `tcNNN_pre_ok` / `extNN_pre_ok`: bước PRE đầu tiên reset `'no'` rồi đặt `'yes'` khi đúng status; mỗi bước PRE sau đặt lại `'no'` nếu sai status (hoặc thiếu `id` / `token`). Nếu cờ không phải `'yes'`, request test chỉ ghi **một** assertion fail `TC-FR09-NNN tiền điều kiện không đạt — không kết luận` (không dùng skip vì `summarize_run.js` tính skip là pass). TC-FR09-034 lấy cờ khởi đầu từ `tc033_pre_ok`: 033 không đạt thì 034 cũng "tiền điều kiện không đạt".
- **Bước xác nhận lượt đã ghi** (DG-04): 019, 027, 033 có PRE áp lại `SAVE10` kỳ vọng 400; không trả 400 → tiền điều kiện không đạt. 017, 018 ghi trong tên assertion status `(fail → không kết luận, DG-04)`.
- **Token xấu:** 030 đổi ký tự cuối của chữ ký `{{se03Token}}` sang ký tự có chỉ số base64url XOR 32 (đổi bit cao của ký tự, để byte chữ ký sau khi giải mã chắc chắn khác — đổi `A`→`B` chỉ đổi bit đệm, token có thể vẫn hợp lệ), lưu `{{se03BadToken}}`. 031 ghép header `{"alg":"none","typ":"JWT"}` (base64url `eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0`, tính sẵn khi sinh file) + payload của `{{se04Token}}` + `.`, lưu `{{se04NoneToken}}`.
- **Body thô:** 016 (`{"code": "SAVE10", "total_amount": 500000,`) và EXT-04 (`1e400`) giữ nguyên chuỗi như bản audit; `user_id` dạng `{{var}}` không có ngoặc kép để gửi số.
- **Test quan sát** (012 OPEN-03, 026 OPEN-05): chỉ kiểm không 5xx, ghi status (và giá trị) vào tên assertion + `console.log`; 012 kiểm 50 000 / 450 000 nếu 200.
- **Header `X-Student-Id`** không khai báo trong request; script cấp collection tự gắn.
- **Không 5xx:** `pm.expect(code).to.be.below(500)`. **Không lộ lỗi SQL** (035, 036, EXT-02): body không khớp `/sqlite|syntax error|sql error/i` (quy ước, tài liệu không nêu). **Không có `discount_amount`**: kiểm khi body là object (body không phải JSON coi như không có field).

## 1. Ánh xạ test → request

| ID test | Tên request | Request chuẩn bị (PRE) | Assertion chính | Data file (cột) |
| --- | --- | --- | --- | --- |
| TC-FR09-001 | `TC-FR09-001 SAVE10 hợp lệ, công thức percent` | `PRE TC-FR09-001 Đăng ký user d01`<br>`PRE TC-FR09-001 Đăng nhập user d01` | status 200; Content-Type JSON; discount_amount = 50000; final_amount = 450000; body là JSON object | không dùng |
| TC-FR09-002 | `TC-FR09-002 VIP100 tổng 299999 (ngưỡng − 1)` | `PRE TC-FR09-002 Đăng ký user d02`<br>`PRE TC-FR09-002 Đăng nhập user d02` | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR09-003 | `TC-FR09-003 VIP100 tổng 300000 (ngưỡng), công thức fixed` | `PRE TC-FR09-003 Đăng ký user d03`<br>`PRE TC-FR09-003 Đăng nhập user d03` | status 200; Content-Type JSON; discount_amount = 100000; final_amount = 200000 | không dùng |
| TC-FR09-004 | `TC-FR09-004 VIP100 tổng 300001 (ngưỡng + 1)` | `PRE TC-FR09-004 Đăng ký user d04`<br>`PRE TC-FR09-004 Đăng nhập user d04` | status 200; Content-Type JSON; discount_amount = 100000; final_amount = 200001 | không dùng |
| TC-FR09-005 | `TC-FR09-005 SAVE10 tổng 300000 (ngưỡng)` | `PRE TC-FR09-005 Đăng ký user d06`<br>`PRE TC-FR09-005 Đăng nhập user d06` | status 200; Content-Type JSON; discount_amount = 30000; final_amount = 270000 | không dùng |
| TC-FR09-006 | `TC-FR09-006 BIGBUY tổng 499999 (ngưỡng − 1)` | `PRE TC-FR09-006 Đăng ký user d07`<br>`PRE TC-FR09-006 Đăng nhập user d07` | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR09-007 | `TC-FR09-007 BIGBUY tổng 500000 (ngưỡng), schema APPLY_200` | `PRE TC-FR09-007 Đăng ký user d08`<br>`PRE TC-FR09-007 Đăng nhập user d08` | status 200; Content-Type JSON; discount_amount = 50000; final_amount = 450000; schema APPLY_200 | không dùng |
| TC-FR09-008 | `TC-FR09-008 code rỗng` | — | status thuộc [400, 404]; Content-Type JSON; response là JSON | không dùng |
| TC-FR09-009 | `TC-FR09-009 Thiếu field code` | — | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR09-010 | `TC-FR09-010 code sai kiểu (số)` | — | status thuộc [400, 404]; không phải 200; Content-Type JSON; response là JSON | không dùng |
| TC-FR09-011 | `TC-FR09-011 Mã mẫu hết hạn EXPIRED` | `PRE TC-FR09-011 Đăng ký user d13`<br>`PRE TC-FR09-011 Đăng nhập user d13` | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR09-012 | `TC-FR09-012 Mã viết thường save10 (quan sát OPEN-03)` | `PRE TC-FR09-012 Đăng ký user d14`<br>`PRE TC-FR09-012 Đăng nhập user d14` | không 5xx; quan sát OPEN-03 (ghi status, không có kỳ vọng cứng); nếu 200: discount_amount = 50000, final_amount = 450000 | không dùng |
| TC-FR09-013 | `TC-FR09-013 Thiếu field total_amount` | `PRE TC-FR09-013 Tạo coupon d15 (percent 10, ngưỡng 0, hạn 2099-12-31)` | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR09-014 | `TC-FR09-014 total_amount sai kiểu (chuỗi số)` | `PRE TC-FR09-014 Đăng ký user d16`<br>`PRE TC-FR09-014 Đăng nhập user d16` | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR09-015 | `TC-FR09-015 Thiếu field user_id, token hợp lệ` | `PRE TC-FR09-015 Đăng ký user d18`<br>`PRE TC-FR09-015 Đăng nhập user d18` | status 200; Content-Type JSON; discount_amount = 50000; final_amount = 450000 | không dùng |
| TC-FR09-016 | `TC-FR09-016 Body JSON sai cú pháp` | — | status 400; Content-Type JSON; response là JSON; không 5xx | không dùng |
| TC-FR09-017 | `TC-FR09-017 VIP100 lần áp thứ 3 bị từ chối` | `PRE TC-FR09-017 Đăng ký user st01`<br>`PRE TC-FR09-017 Đăng nhập user st01`<br>`PRE TC-FR09-017 Áp VIP100 tổng 300001 lần 1`<br>`PRE TC-FR09-017 Áp VIP100 tổng 300001 lần 2` | status 400 (fail → không kết luận, DG-04); Content-Type JSON; response là JSON | không dùng |
| TC-FR09-018 | `TC-FR09-018 SAVE10 lần áp thứ 2 bị từ chối` | `PRE TC-FR09-018 Đăng ký user st02`<br>`PRE TC-FR09-018 Đăng nhập user st02`<br>`PRE TC-FR09-018 Áp SAVE10 lần 1` | status 400 (fail → không kết luận, DG-04); Content-Type JSON; response là JSON | không dùng |
| TC-FR09-019 | `TC-FR09-019 User B vẫn áp được mã user A đã dùng hết` | `PRE TC-FR09-019 Đăng ký user st03a`<br>`PRE TC-FR09-019 Đăng nhập user st03a`<br>`PRE TC-FR09-019 User A áp SAVE10 lần 1`<br>`PRE TC-FR09-019 User A áp SAVE10 lần 2 (xác nhận lượt đã ghi)`<br>`PRE TC-FR09-019 Đăng ký user st03b`<br>`PRE TC-FR09-019 Đăng nhập user st03b` | status 200; Content-Type JSON; discount_amount = 50000; final_amount = 450000 | không dùng |
| TC-FR09-020 | `TC-FR09-020 Lần áp bị từ chối không tiêu lượt` | `PRE TC-FR09-020 Đăng ký user st04`<br>`PRE TC-FR09-020 Đăng nhập user st04`<br>`PRE TC-FR09-020 Áp SAVE10 tổng 299999 (bị từ chối)` | status 200; Content-Type JSON; discount_amount = 50000; final_amount = 450000 | không dùng |
| TC-FR09-021 | `TC-FR09-021 Coupon hết hạn 2 ngày trước bị từ chối` | `PRE TC-FR09-021 Tạo coupon st05 (fixed 10000, ngưỡng 0, hạn hôm nay UTC − 2 ngày)` | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR09-022 | `TC-FR09-022 Coupon còn hạn 2 ngày áp được` | `PRE TC-FR09-022 Tạo coupon st06 (fixed 10000, ngưỡng 0, hạn hôm nay UTC + 2 ngày)` | status 200; Content-Type JSON; discount_amount = 10000; final_amount = 90000 | không dùng |
| TC-FR09-023 | `TC-FR09-023 total_amount = 0 với coupon ngưỡng 0` | `PRE TC-FR09-023 Tạo coupon st07 (percent 10, ngưỡng 0, hạn 2099-12-31)` | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR09-024 | `TC-FR09-024 total_amount âm với coupon ngưỡng 0` | `PRE TC-FR09-024 Tạo coupon st08 (percent 10, ngưỡng 0, hạn 2099-12-31)` | status 400; Content-Type JSON; response là JSON | không dùng |
| TC-FR09-025 | `TC-FR09-025 Coupon đã xóa không áp được` | `PRE TC-FR09-025 Tạo coupon st09 (fixed 10000, ngưỡng 0, hạn 2099-12-31)`<br>`PRE TC-FR09-025 Lấy id coupon st09 qua GET /api/coupons (nếu bước tạo không trả id)`<br>`PRE TC-FR09-025 Xóa coupon st09` | status thuộc [400, 404]; Content-Type JSON; response là JSON | không dùng |
| TC-FR09-026 | `TC-FR09-026 Mã fixed lớn hơn tổng tiền (quan sát OPEN-05)` | `PRE TC-FR09-026 Tạo coupon st10 (fixed 50000, ngưỡng 0, hạn 2099-12-31)` | không 5xx; quan sát OPEN-05 (ghi status, discount_amount, final_amount; không có kỳ vọng cứng) | không dùng |
| TC-FR09-027 | `TC-FR09-027 Dùng hết SAVE10 không ảnh hưởng VIP100` | `PRE TC-FR09-027 Đăng ký user st11`<br>`PRE TC-FR09-027 Đăng nhập user st11`<br>`PRE TC-FR09-027 Áp SAVE10 lần 1`<br>`PRE TC-FR09-027 Áp SAVE10 lần 2 (xác nhận lượt đã ghi)` | status 200; Content-Type JSON; discount_amount = 100000; final_amount = 200001 | không dùng |
| TC-FR09-028 | `TC-FR09-028 Không gửi header Authorization` | `PRE TC-FR09-028 Đăng ký user se01` | status 401; Content-Type JSON; response là JSON; không có discount_amount | không dùng |
| TC-FR09-029 | `TC-FR09-029 Token rác` | `PRE TC-FR09-029 Đăng ký user se02` | status thuộc [401, 403]; Content-Type JSON; response là JSON; không có discount_amount | không dùng |
| TC-FR09-030 | `TC-FR09-030 Token bị sửa chữ ký` | `PRE TC-FR09-030 Đăng ký user se03`<br>`PRE TC-FR09-030 Đăng nhập user se03` | status thuộc [401, 403]; Content-Type JSON; response là JSON; không có discount_amount | không dùng |
| TC-FR09-031 | `TC-FR09-031 Token alg none (không chữ ký)` | `PRE TC-FR09-031 Đăng ký user se04`<br>`PRE TC-FR09-031 Đăng nhập user se04` | status thuộc [401, 403]; Content-Type JSON; response là JSON; không có discount_amount | không dùng |
| TC-FR09-032 | `TC-FR09-032 Token rỗng sau tiền tố Bearer` | `PRE TC-FR09-032 Đăng ký user se05` | status thuộc [401, 403]; Content-Type JSON; response là JSON; không có discount_amount | không dùng |
| TC-FR09-033 | `TC-FR09-033 user_id của người khác không vượt được C5 (IDOR)` | `PRE TC-FR09-033 Đăng ký user se06a`<br>`PRE TC-FR09-033 Đăng nhập user se06a`<br>`PRE TC-FR09-033 Đăng ký user se06b`<br>`PRE TC-FR09-033 User A áp SAVE10 lần 1`<br>`PRE TC-FR09-033 User A áp SAVE10 lần 2 (xác nhận lượt đã ghi)` | không phải 200; status thuộc [400, 403]; Content-Type JSON; response là JSON; không có discount_amount | không dùng |
| TC-FR09-034 | `TC-FR09-034 Kiểm tra sau TC-FR09-033: lượt của B không bị tiêu` | `PRE TC-FR09-034 Đăng nhập user se06b (sau TC-FR09-033)` | status 200; Content-Type JSON; discount_amount = 50000; final_amount = 450000 | không dùng |
| TC-FR09-035 | `TC-FR09-035 SQL injection tautology trong code` | `PRE TC-FR09-035 Đăng ký user se08`<br>`PRE TC-FR09-035 Đăng nhập user se08` | status thuộc [400, 404]; không phải 200; không 5xx; response là JSON; không có discount_amount; body không chứa thông báo lỗi SQL | không dùng |
| TC-FR09-036 | `TC-FR09-036 SQL injection cắt chuỗi SAVE10' --` | `PRE TC-FR09-036 Đăng ký user se09`<br>`PRE TC-FR09-036 Đăng nhập user se09` | status thuộc [400, 404]; không phải 200; không 5xx; response là JSON; không có discount_amount; body không chứa thông báo lỗi SQL | không dùng |
| TC-FR09-037 | `TC-FR09-037 Field thừa ghi đè giá trị giảm` | `PRE TC-FR09-037 Đăng ký user se10`<br>`PRE TC-FR09-037 Đăng nhập user se10` | status thuộc [200, 400]; Content-Type JSON; response là JSON; discount_amount khác 400000 (field thừa không ghi đè); discount_amount = 50000; final_amount = 450000 (assertion giá trị chỉ khi 200) | không dùng |
| TC-FR09-038 | `TC-FR09-038 Từ chối vì dưới ngưỡng: JSON, không kèm giá trị giảm` | `PRE TC-FR09-038 Đăng ký user sc03`<br>`PRE TC-FR09-038 Đăng nhập user sc03` | status 400; Content-Type JSON; response là JSON; không có discount_amount; không có final_amount | không dùng |
| TC-FR09-039 | `TC-FR09-039 Mã không tồn tại: response JSON` | — | status thuộc [400, 404]; Content-Type JSON; response là JSON | không dùng |
| TC-FR09-EXT-01 | `TC-FR09-EXT-01 user_id không tồn tại, user lấy từ token` | `PRE TC-FR09-EXT-01 Đăng ký user ext01`<br>`PRE TC-FR09-EXT-01 Đăng nhập user ext01` | status 200; Content-Type JSON; discount_amount = 50000; final_amount = 450000 | không dùng |
| TC-FR09-EXT-02 | `TC-FR09-EXT-02 SQL injection trong user_id` | `PRE TC-FR09-EXT-02 Đăng ký user ext02`<br>`PRE TC-FR09-EXT-02 Đăng nhập user ext02` | status thuộc [200, 400]; không 5xx; response là JSON; body không chứa thông báo lỗi SQL; discount_amount = 50000; final_amount = 450000 (assertion giá trị chỉ khi 200) | không dùng |
| TC-FR09-EXT-03 | `TC-FR09-EXT-03 Token của user đã bị xóa không áp được mã` | `PRE TC-FR09-EXT-03 Đăng ký user ext03`<br>`PRE TC-FR09-EXT-03 Đăng nhập user ext03`<br>`PRE TC-FR09-EXT-03 Admin xóa user ext03` | status thuộc [401, 403]; không có discount_amount | không dùng |
| TC-FR09-EXT-04 | `TC-FR09-EXT-04 total_amount cực lớn (1e400)` | `PRE TC-FR09-EXT-04 Đăng ký user ext04`<br>`PRE TC-FR09-EXT-04 Đăng nhập user ext04` | status 400; không 5xx; discount_amount, final_amount là số hữu hạn (assertion giá trị chỉ khi 200) | không dùng |
| TC-FR09-EXT-05 | `TC-FR09-EXT-05 Kết quả percent không nguyên: giảm + còn lại = tổng` | `PRE TC-FR09-EXT-05 Đăng ký user ext05`<br>`PRE TC-FR09-EXT-05 Đăng nhập user ext05` | status 200; Content-Type JSON; discount_amount, final_amount kiểu number; discount_amount + final_amount = 333333 (sai số < 1); discount_amount trong khoảng 33333–33334 | không dùng |
| TC-FR09-EXT-06 | `TC-FR09-EXT-06 code sai kiểu (mảng chứa mã hợp lệ)` | `PRE TC-FR09-EXT-06 Đăng ký user ext06`<br>`PRE TC-FR09-EXT-06 Đăng nhập user ext06` | status thuộc [400, 404]; không phải 200; không 5xx; response là JSON; không có discount_amount | không dùng |

## 2. Test bị bỏ qua

| ID test | Nhãn audit | Lý do bỏ qua |
| --- | --- | --- |
| — | — | Không có: 39/39 test AI có nhãn VALID hoặc INCOMPLETE, không có INVALID hay chưa có nhãn; 6/6 test EXT được export (cột Nhãn audit của EXT để trống — không dùng làm điều kiện, theo SKILL.md) |

Test lỗi chỉ kiểm status + JSON vì **spec không quy định body lỗi** (GAP-10): TC-FR09-002, 006, 009, 011, 013, 014, 017, 018, 021, 023, 024 (400 + `Content-Type` JSON + parse JSON), 008, 010, 025, 039 (`[400, 404]` + `Content-Type` JSON + parse JSON), 016 (thêm không 5xx). 028 → 032 kiểm thêm không có `discount_amount`; 038 thêm không có `discount_amount`, `final_amount`; 010, 033, 035, 036, EXT-06 thêm không phải 200, không có `discount_amount`. EXT-03 chỉ kiểm `[401, 403]` + không có `discount_amount` (theo bản audit).

Ghi chú khi chạy (giai đoạn 8):
- TC-FR09-016: assertion `Content-Type` / "response là JSON" dự kiến fail cùng nguyên nhân BUG-FR01-08 → gộp vào BUG-FR01-08, không tạo bug mới.
- TC-FR09-032: header gửi đúng chuỗi `Bearer ` (có dấu cách, token rỗng); cần xem `results.json` để chắc Newman không cắt dấu cách trước khi kết luận.
- Test phụ thuộc DG-04 (017, 018, 019, 027, 033, 034): fail → "không kết luận", không kết luận bug.
- Dữ liệu seed: lượt dùng `SAVE10` / `VIP100` / `BIGBUY` đếm theo user; mọi test dùng mã có thật đều tạo user mới nên chạy lại không cần reset để đúng, nhưng coupon tự tạo và user mới sẽ tích lũy trong CSDL cho tới khi khởi động lại backend.

## 3. Thống kê

| Tổng trong audited | Export | Bỏ qua | Request PRE | Request dùng data file |
| --- | --- | --- | --- | --- |
| 39 + 6 EXT | 45 test → 45 request test | 0 | 85 | 0 |

## Ghi chú cho giai đoạn trước

- Lần export 2 do người dùng gọi lại sau khi sửa `audited/FR09_audited.md` theo lần chạy `20261208-140339_fr09`: TC-FR09-010 kỳ vọng `[400, 404]` + không 200; TC-FR09-017 hai bước PRE và request chính dùng `VIP100` tổng 300 001; TC-FR09-027 request chính dùng `VIP100` tổng 300 001, `final_amount` 200 001. Ba test đổi VALID → INCOMPLETE. File này được cập nhật cho lần export mới (lượt duyệt của lần 1 giữ nguyên bên dưới).
- So với lần export 1, chỉ 5 request đổi (`TC-FR09-010`, `PRE TC-FR09-017 Áp VIP100 … lần 1`, `… lần 2` — đổi tên, `TC-FR09-017`, `TC-FR09-027`); 125 request còn lại giống hệt.

## Phản hồi người duyệt

### Lượt 1 — 2026-12-08 13:57

> Duyệt

Thay đổi đã áp dụng: không có. Giai đoạn 7 đã duyệt; file và collection không sửa thêm. Chờ người dùng gọi `/api-test-generator run FR-09`.

### Lần export 2 — 2026-12-08 14:15

> Tôi đã sửa FR09_audited.md sau lần chạy 20261208-140339_fr09: TC-FR09-010 (kỳ vọng [400, 404] + không 200), TC-FR09-017 (bước chuẩn bị VIP100 tổng 300001), TC-FR09-027 (request VIP100 tổng 300001, final_amount 200001).
> 1. Export lại folder FR-09 theo file audited (/api-test-generator export FR-09), cập nhật 07_export.md.
> 2. Trong 08_run.md mục 2: bỏ kết luận "015 / EXT-01 chứng minh user lấy từ token (GAP-04)" vì 028 và 032 nhận 200 khi không có token / token rỗng; ghi phần danh tính của 015, EXT-01 là "không kết luận được do B9-3".
> 3. Tôi sẽ reset backend, sau đó chạy lại run FR-09 và cập nhật 08_run.

Thay đổi đã áp dụng:
- Sinh lại `07_items.json` theo bản audited mới (010, 017, 027) và gộp lại folder `FR-09 Apply Coupon` bằng `merge_folder.js` (130 → 130 request); các folder khác, `00 Setup`, script / biến cấp collection không đổi so với bản commit.
- Cập nhật bảng đầu file, mục 1 (dòng 010, 017, 027), mục 2, ghi chú cho giai đoạn trước. Trạng thái về "Chờ duyệt".
- Điểm 2 đã áp dụng ở lượt trước (`08_run.md`, lượt 1 lúc 14:12).

### Lượt 2 — 2026-12-08 14:21

> Duyệt 08_run FR-09 (lần chạy 2, 20261208-141833_fr09). Duyệt luôn lần export 2 trong 07_export.md.
> Sau đó đề xuất danh sách regression_FR09.txt theo bước 7 giai đoạn 8 (chỉ test pass và có kết luận, kèm PRE cần thiết); chưa ghi file, chờ tôi duyệt.

Thay đổi đã áp dụng: không có. Lần export 2 đã duyệt (lần chạy 2 của giai đoạn 8 đã dùng bản này); file và collection không sửa thêm.
