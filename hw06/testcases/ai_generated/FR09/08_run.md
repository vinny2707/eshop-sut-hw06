# FR09 — POST /api/apply-coupon — Giai đoạn 8: Run

| Mục | Giá trị |
| --- | --- |
| Lần chạy | **2** (hiện hành) — sau khi người dùng sửa `audited/FR09_audited.md` (010, 017, 027) và export lại (lần export 2). Lần chạy 1 giữ ở mục 4 để truy vết |
| Backend | `http://localhost:3000` phản hồi `GET /api/products` → 200 lúc 2026-12-08 14:18 |
| Lệnh | `hw06/newman/run_newman.ps1 -Folder "FR-09 Apply Coupon" -Label fr09` (folder `00 Setup` được script tự thêm) |
| Reset dữ liệu | Có — người dùng xác nhận đã khởi động lại backend ("Đã khởi động lại backend. Chạy lại /api-test-generator run FR-09 …", 2026-12-08 14:18) |
| Report | `hw06/newman/reports/20261208-141833_fr09/report.html`, `results.json`, `cli.txt` (kèm `environment.json`) |
| Host | `VINNY2707` (dòng `Host:` đầu `cli.txt`, chạy lúc 2026-12-08 14:18:33) |
| Tóm tắt | `node .claude/skills/api-test-generator/scripts/summarize_run.js --results hw06/newman/reports/20261208-141833_fr09/results.json --prefix TC-FR09` (chép nguyên văn ở mục 1) |
| Trạng thái | Đã duyệt (lần chạy 2: 2026-12-08 14:21); đề xuất regression CI đã duyệt (2026-12-08 14:28), đã ghi `hw06/ci/regression_FR09.txt` |

Kết quả theo **test** (45 test = 39 AI + 6 EXT; mỗi test một request): **20 Pass**, **25 Fail** — 19 nghi bug SUT, 0 nghi test sai, 2 không kết luận do DG-04 (017, 018), 4 **tiền điều kiện không đạt** (019, 027, 033, 034). `00 Setup` đều pass; 3 request PRE fail (019, 027, 033 — bước "xác nhận lượt đã ghi"), đúng cơ chế tiền điều kiện.

So với lần chạy 1: chỉ 3 test đổi kết quả, đúng các test đã sửa — **010** Fail → **Pass** (404 thuộc `[400, 404]`); **017** từ "tiền điều kiện không đạt" sang **không kết luận DG-04** (PRE `VIP100` 300 001 đạt 200, lần 3 vẫn 200); **027** vẫn "tiền điều kiện không đạt" (do lượt `SAVE10`, không còn phụ thuộc B9-2; request chính trả đúng 100 000 / 200 001). 42 test còn lại cùng Pass/Fail và cùng status với lần chạy 1.

## 1. Kết quả theo test — lần chạy 2 (output `summarize_run.js`)

Nguồn: `hw06/newman/reports/20261208-141833_fr09/results.json` — prefix `TC-FR09`

### 1.1 Kết quả theo request test

| ID test | Request | Pass/Fail | Status thực tế | Assertion pass | Assertion fail | Assertion fail (thông báo) |
| --- | --- | --- | --- | --- | --- | --- |
| TC-FR09-001 | TC-FR09-001 SAVE10 hợp lệ, công thức percent | Fail | 200 | 4 | 2 | TC-FR09-001 discount_amount = 50000: expected -4500000 to deeply equal 50000; TC-FR09-001 final_amount = 450000: expected 5000000 to deeply equal 450000 |
| TC-FR09-002 | TC-FR09-002 VIP100 tổng 299999 (ngưỡng − 1) | Pass | 400 | 4 | 0 |  |
| TC-FR09-003 | TC-FR09-003 VIP100 tổng 300000 (ngưỡng), công thức fixed | Fail | 400 | 2 | 3 | TC-FR09-003 status 200: expected response to have status code 200 but got 400; TC-FR09-003 discount_amount = 100000: expected undefined to deeply equal 100000; TC-FR09-003 final_amount = 200000: expected undefined to deeply equal 200000 |
| TC-FR09-004 | TC-FR09-004 VIP100 tổng 300001 (ngưỡng + 1) | Pass | 200 | 5 | 0 |  |
| TC-FR09-005 | TC-FR09-005 SAVE10 tổng 300000 (ngưỡng) | Fail | 400 | 2 | 3 | TC-FR09-005 status 200: expected response to have status code 200 but got 400; TC-FR09-005 discount_amount = 30000: expected undefined to deeply equal 30000; TC-FR09-005 final_amount = 270000: expected undefined to deeply equal 270000 |
| TC-FR09-006 | TC-FR09-006 BIGBUY tổng 499999 (ngưỡng − 1) | Pass | 400 | 4 | 0 |  |
| TC-FR09-007 | TC-FR09-007 BIGBUY tổng 500000 (ngưỡng), schema APPLY_200 | Fail | 400 | 2 | 4 | TC-FR09-007 status 200: expected response to have status code 200 but got 400; TC-FR09-007 discount_amount = 50000: expected undefined to deeply equal 50000; TC-FR09-007 final_amount = 450000: expected undefined to deeply equal 450000; TC-FR09-007 schema APPLY_200: expected data to satisfy schema but found following errors:  data should have required property 'discount_amount', data should have required property 'final_amount' |
| TC-FR09-008 | TC-FR09-008 code rỗng | Pass | 400 | 4 | 0 |  |
| TC-FR09-009 | TC-FR09-009 Thiếu field code | Pass | 400 | 4 | 0 |  |
| TC-FR09-010 | TC-FR09-010 code sai kiểu (số) | Pass | 404 | 5 | 0 |  |
| TC-FR09-011 | TC-FR09-011 Mã mẫu hết hạn EXPIRED | Pass | 400 | 4 | 0 |  |
| TC-FR09-012 | TC-FR09-012 Mã viết thường save10 (quan sát OPEN-03) | Pass | 404 | 3 | 0 |  |
| TC-FR09-013 | TC-FR09-013 Thiếu field total_amount | Pass | 400 | 4 | 0 |  |
| TC-FR09-014 | TC-FR09-014 total_amount sai kiểu (chuỗi số) | Fail | 200 | 3 | 1 | TC-FR09-014 status 400: expected response to have status code 400 but got 200 |
| TC-FR09-015 | TC-FR09-015 Thiếu field user_id, token hợp lệ | Fail | 200 | 3 | 2 | TC-FR09-015 discount_amount = 50000: expected -4500000 to deeply equal 50000; TC-FR09-015 final_amount = 450000: expected 5000000 to deeply equal 450000 |
| TC-FR09-016 | TC-FR09-016 Body JSON sai cú pháp | Fail | 400 | 3 | 2 | TC-FR09-016 Content-Type JSON: expected 'text/html; charset=utf-8' to include 'application/json'; TC-FR09-016 response là JSON: Unexpected token '<' at 1:1 <!DOCTYPE html> ^ |
| TC-FR09-017 | TC-FR09-017 VIP100 lần áp thứ 3 bị từ chối | Fail | 200 | 3 | 1 | TC-FR09-017 status 400 (fail → không kết luận, DG-04): expected response to have status code 400 but got 200 |
| TC-FR09-018 | TC-FR09-018 SAVE10 lần áp thứ 2 bị từ chối | Fail | 200 | 3 | 1 | TC-FR09-018 status 400 (fail → không kết luận, DG-04): expected response to have status code 400 but got 200 |
| TC-FR09-019 | TC-FR09-019 User B vẫn áp được mã user A đã dùng hết | Fail | 200 | 1 | 1 | TC-FR09-019 tiền điều kiện không đạt — không kết luận: PRE TC-FR09-019 không đạt (lượt của A không được ghi hoặc tạo user lỗi) |
| TC-FR09-020 | TC-FR09-020 Lần áp bị từ chối không tiêu lượt | Fail | 200 | 3 | 2 | TC-FR09-020 discount_amount = 50000: expected -4500000 to deeply equal 50000; TC-FR09-020 final_amount = 450000: expected 5000000 to deeply equal 450000 |
| TC-FR09-021 | TC-FR09-021 Coupon hết hạn 2 ngày trước bị từ chối | Pass | 400 | 4 | 0 |  |
| TC-FR09-022 | TC-FR09-022 Coupon còn hạn 2 ngày áp được | Pass | 200 | 5 | 0 |  |
| TC-FR09-023 | TC-FR09-023 total_amount = 0 với coupon ngưỡng 0 | Pass | 400 | 4 | 0 |  |
| TC-FR09-024 | TC-FR09-024 total_amount âm với coupon ngưỡng 0 | Pass | 400 | 4 | 0 |  |
| TC-FR09-025 | TC-FR09-025 Coupon đã xóa không áp được | Pass | 404 | 4 | 0 |  |
| TC-FR09-026 | TC-FR09-026 Mã fixed lớn hơn tổng tiền (quan sát OPEN-05) | Pass | 200 | 3 | 0 |  |
| TC-FR09-027 | TC-FR09-027 Dùng hết SAVE10 không ảnh hưởng VIP100 | Fail | 200 | 1 | 1 | TC-FR09-027 tiền điều kiện không đạt — không kết luận: PRE TC-FR09-027 không đạt (lượt SAVE10 không được ghi hoặc tạo user lỗi) |
| TC-FR09-028 | TC-FR09-028 Không gửi header Authorization | Fail | 200 | 3 | 2 | TC-FR09-028 status 401: expected response to have status code 401 but got 200; TC-FR09-028 không có discount_amount: expected { success: true, coupon_id: 1, …(3) } to not have property 'discount_amount' |
| TC-FR09-029 | TC-FR09-029 Token rác | Fail | 200 | 3 | 2 | TC-FR09-029 status thuộc [401, 403]: expected 200 to be one of [ 401, 403 ]; TC-FR09-029 không có discount_amount: expected { success: true, coupon_id: 1, …(3) } to not have property 'discount_amount' |
| TC-FR09-030 | TC-FR09-030 Token bị sửa chữ ký | Fail | 200 | 3 | 2 | TC-FR09-030 status thuộc [401, 403]: expected 200 to be one of [ 401, 403 ]; TC-FR09-030 không có discount_amount: expected { success: true, coupon_id: 1, …(3) } to not have property 'discount_amount' |
| TC-FR09-031 | TC-FR09-031 Token alg none (không chữ ký) | Fail | 200 | 3 | 2 | TC-FR09-031 status thuộc [401, 403]: expected 200 to be one of [ 401, 403 ]; TC-FR09-031 không có discount_amount: expected { success: true, coupon_id: 1, …(3) } to not have property 'discount_amount' |
| TC-FR09-032 | TC-FR09-032 Token rỗng sau tiền tố Bearer | Fail | 200 | 3 | 2 | TC-FR09-032 status thuộc [401, 403]: expected 200 to be one of [ 401, 403 ]; TC-FR09-032 không có discount_amount: expected { success: true, coupon_id: 1, …(3) } to not have property 'discount_amount' |
| TC-FR09-033 | TC-FR09-033 user_id của người khác không vượt được C5 (IDOR) | Fail | 200 | 1 | 1 | TC-FR09-033 tiền điều kiện không đạt — không kết luận: PRE TC-FR09-033 không đạt (lượt của A không được ghi — DG-04, hoặc tạo user lỗi) |
| TC-FR09-034 | TC-FR09-034 Kiểm tra sau TC-FR09-033: lượt của B không bị tiêu | Fail | 200 | 1 | 1 | TC-FR09-034 tiền điều kiện không đạt — không kết luận: Tiền điều kiện TC-FR09-033 hoặc đăng nhập se06b không đạt |
| TC-FR09-035 | TC-FR09-035 SQL injection tautology trong code | Pass | 404 | 7 | 0 |  |
| TC-FR09-036 | TC-FR09-036 SQL injection cắt chuỗi SAVE10' -- | Pass | 404 | 7 | 0 |  |
| TC-FR09-037 | TC-FR09-037 Field thừa ghi đè giá trị giảm | Fail | 200 | 5 | 2 | TC-FR09-037 discount_amount = 50000: expected -4500000 to deeply equal 50000; TC-FR09-037 final_amount = 450000: expected 5000000 to deeply equal 450000 |
| TC-FR09-038 | TC-FR09-038 Từ chối vì dưới ngưỡng: JSON, không kèm giá trị giảm | Pass | 400 | 6 | 0 |  |
| TC-FR09-039 | TC-FR09-039 Mã không tồn tại: response JSON | Pass | 404 | 4 | 0 |  |
| TC-FR09-EXT-01 | TC-FR09-EXT-01 user_id không tồn tại, user lấy từ token | Fail | 200 | 3 | 2 | TC-FR09-EXT-01 discount_amount = 50000: expected -4500000 to deeply equal 50000; TC-FR09-EXT-01 final_amount = 450000: expected 5000000 to deeply equal 450000 |
| TC-FR09-EXT-02 | TC-FR09-EXT-02 SQL injection trong user_id | Fail | 200 | 5 | 2 | TC-FR09-EXT-02 discount_amount = 50000: expected -4500000 to deeply equal 50000; TC-FR09-EXT-02 final_amount = 450000: expected 5000000 to deeply equal 450000 |
| TC-FR09-EXT-03 | TC-FR09-EXT-03 Token của user đã bị xóa không áp được mã | Fail | 200 | 1 | 2 | TC-FR09-EXT-03 status thuộc [401, 403]: expected 200 to be one of [ 401, 403 ]; TC-FR09-EXT-03 không có discount_amount: expected { success: true, coupon_id: 1, …(3) } to not have property 'discount_amount' |
| TC-FR09-EXT-04 | TC-FR09-EXT-04 total_amount cực lớn (1e400) | Fail | 200 | 2 | 2 | TC-FR09-EXT-04 status 400: expected response to have status code 400 but got 200; TC-FR09-EXT-04 discount_amount, final_amount là số hữu hạn: expected false to be true |
| TC-FR09-EXT-05 | TC-FR09-EXT-05 Kết quả percent không nguyên: giảm + còn lại = tổng | Fail | 200 | 5 | 1 | TC-FR09-EXT-05 discount_amount trong khoảng 33333–33334: expected -2999997 to be within 33333..33334 |
| TC-FR09-EXT-06 | TC-FR09-EXT-06 code sai kiểu (mảng chứa mã hợp lệ) | Pass | 404 | 6 | 0 |  |

### 1.2 Request hỗ trợ (00 Setup, PRE) — không tính là TC

| Loại | Request | Status | Assertion pass | Assertion fail | Thông báo lỗi |
| --- | --- | --- | --- | --- | --- |
| Setup | SETUP-01 Login admin | 200 | 3 | 0 |  |
| Setup | SETUP-02 Login user | 200 | 3 | 0 |  |
| PRE | PRE TC-FR09-001 Đăng ký user d01 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-001 Đăng nhập user d01 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-002 Đăng ký user d02 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-002 Đăng nhập user d02 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-003 Đăng ký user d03 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-003 Đăng nhập user d03 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-004 Đăng ký user d04 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-004 Đăng nhập user d04 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-005 Đăng ký user d06 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-005 Đăng nhập user d06 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-006 Đăng ký user d07 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-006 Đăng nhập user d07 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-007 Đăng ký user d08 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-007 Đăng nhập user d08 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-011 Đăng ký user d13 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-011 Đăng nhập user d13 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-012 Đăng ký user d14 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-012 Đăng nhập user d14 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-013 Tạo coupon d15 (percent 10, ngưỡng 0, hạn 2099-12-31) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-014 Đăng ký user d16 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-014 Đăng nhập user d16 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-015 Đăng ký user d18 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-015 Đăng nhập user d18 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-017 Đăng ký user st01 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-017 Đăng nhập user st01 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-017 Áp VIP100 tổng 300001 lần 1 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-017 Áp VIP100 tổng 300001 lần 2 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-018 Đăng ký user st02 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-018 Đăng nhập user st02 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-018 Áp SAVE10 lần 1 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-019 Đăng ký user st03a | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-019 Đăng nhập user st03a | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-019 User A áp SAVE10 lần 1 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-019 User A áp SAVE10 lần 2 (xác nhận lượt đã ghi) | 200 | 1 | 1 | PRE TC-FR09-019 User A áp SAVE10 lần 2 (xác nhận lượt đã ghi) — status 400: expected 200 to be one of [ 400 ] |
| PRE | PRE TC-FR09-019 Đăng ký user st03b | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-019 Đăng nhập user st03b | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-020 Đăng ký user st04 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-020 Đăng nhập user st04 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-020 Áp SAVE10 tổng 299999 (bị từ chối) | 400 | 2 | 0 |  |
| PRE | PRE TC-FR09-021 Tạo coupon st05 (fixed 10000, ngưỡng 0, hạn hôm nay UTC − 2 ngày) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-022 Tạo coupon st06 (fixed 10000, ngưỡng 0, hạn hôm nay UTC + 2 ngày) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-023 Tạo coupon st07 (percent 10, ngưỡng 0, hạn 2099-12-31) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-024 Tạo coupon st08 (percent 10, ngưỡng 0, hạn 2099-12-31) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-025 Tạo coupon st09 (fixed 10000, ngưỡng 0, hạn 2099-12-31) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-025 Xóa coupon st09 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-026 Tạo coupon st10 (fixed 50000, ngưỡng 0, hạn 2099-12-31) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-027 Đăng ký user st11 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-027 Đăng nhập user st11 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-027 Áp SAVE10 lần 1 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-027 Áp SAVE10 lần 2 (xác nhận lượt đã ghi) | 200 | 1 | 1 | PRE TC-FR09-027 Áp SAVE10 lần 2 (xác nhận lượt đã ghi) — status 400: expected 200 to be one of [ 400 ] |
| PRE | PRE TC-FR09-028 Đăng ký user se01 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-029 Đăng ký user se02 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-030 Đăng ký user se03 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-030 Đăng nhập user se03 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-031 Đăng ký user se04 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-031 Đăng nhập user se04 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-032 Đăng ký user se05 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-033 Đăng ký user se06a | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-033 Đăng nhập user se06a | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-033 Đăng ký user se06b | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-033 User A áp SAVE10 lần 1 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-033 User A áp SAVE10 lần 2 (xác nhận lượt đã ghi) | 200 | 1 | 1 | PRE TC-FR09-033 User A áp SAVE10 lần 2 (xác nhận lượt đã ghi) — status 400: expected 200 to be one of [ 400 ] |
| PRE | PRE TC-FR09-034 Đăng nhập user se06b (sau TC-FR09-033) | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-035 Đăng ký user se08 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-035 Đăng nhập user se08 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-036 Đăng ký user se09 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-036 Đăng nhập user se09 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-037 Đăng ký user se10 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-037 Đăng nhập user se10 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-038 Đăng ký user sc03 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-038 Đăng nhập user sc03 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-EXT-01 Đăng ký user ext01 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-EXT-01 Đăng nhập user ext01 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-EXT-02 Đăng ký user ext02 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-EXT-02 Đăng nhập user ext02 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-EXT-03 Đăng ký user ext03 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-EXT-03 Đăng nhập user ext03 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-EXT-03 Admin xóa user ext03 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-EXT-04 Đăng ký user ext04 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-EXT-04 Đăng nhập user ext04 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-EXT-05 Đăng ký user ext05 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-EXT-05 Đăng nhập user ext05 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-EXT-06 Đăng ký user ext06 | 200 | 2 | 0 |  |
| PRE | PRE TC-FR09-EXT-06 Đăng nhập user ext06 | 200 | 2 | 0 |  |

**Cảnh báo:** 3 request hỗ trợ bị fail (PRE TC-FR09-019 User A áp SAVE10 lần 2 (xác nhận lượt đã ghi), PRE TC-FR09-027 Áp SAVE10 lần 2 (xác nhận lượt đã ghi), PRE TC-FR09-033 User A áp SAVE10 lần 2 (xác nhận lượt đã ghi)); kết quả TC phụ thuộc có thể không tin cậy.

### 1.3 Tổng kết (theo request)

| Request đã chạy | Assertion | Pass | Fail | TC pass | TC fail |
| --- | --- | --- | --- | --- | --- |
| 131 | 379 | 330 | 49 | 20 | 25 |

Ghi chú: 131 request = 2 Setup + 84 PRE chạy + 45 request test; `PRE TC-FR09-025 Lấy id coupon st09 qua GET /api/coupons` bị bỏ qua bằng `pm.execution.skipRequest()` vì bước tạo coupon đã trả `id`, đúng thiết kế ở giai đoạn 7.

## 2. Test fail — phân loại sơ bộ (đề xuất, người dùng quyết định)

Thông tin "Thực tế" lấy từ status và body response trong `results.json`. Skill **không** đọc `backend/`; phần "nguyên nhân có thể" chỉ suy từ response. Body thành công thực tế: `{"success": true, "coupon_id": <id>, "discount_amount": …, "final_amount": …, "message": "Áp dụng thành công! …"}`; body lỗi: `{"error": "<thông báo tiếng Việt>"}`.

| ID test | Kỳ vọng | Thực tế | Phân loại | Lý do (README / spec) |
| --- | --- | --- | --- | --- |
| TC-FR09-001, 015, 020 | 200; `SAVE10` 500 000 → `discount_amount` 50 000, `final_amount` 450 000 | 200; `discount_amount` = **−4 500 000**, `final_amount` = **5 000 000** | Nghi bug SUT — nhóm **B9-1** | FR-09 công thức percent: giảm = tổng × `discount_value` / 100. Thực tế `final_amount` = tổng × 10 (500 000 × 10), `discount_amount` = tổng − `final_amount`. Mã fixed tính đúng (004: 100 000 / 200 001; 022: 10 000 / 90 000). 015: phần kiểm tra danh tính (user lấy từ token khi thiếu `user_id`, GAP-04) **không kết luận được do B9-3** — 028, 032 nhận 200 khi không có token / token rỗng, tức endpoint không đọc token, nên 200 ở 015 không cho biết user được xác định từ đâu; 020 vẫn chứng minh lần bị từ chối không chặn lần sau (200) |
| TC-FR09-037, EXT-01, EXT-02 | 200 (037, EXT-02 cho phép 400); 50 000 / 450 000 | 200; −4 500 000 / 5 000 000 | Nghi bug SUT — **B9-1** (phần giá trị) | 037: `discount_amount` ≠ 400 000 pass (field thừa không ghi đè — SEC-06 cùng nguyên tắc); EXT-02: không 5xx, không lộ lỗi SQL. EXT-01: nhận 200 với `user_id` 999 999 nhưng phần kiểm tra danh tính (user lấy từ token, GAP-04) **không kết luận được do B9-3** (endpoint không đọc token: 028, 032 nhận 200 khi không có token / token rỗng). Phân loại fail của cả ba vẫn là B9-1 (công thức percent) |
| TC-FR09-EXT-05 | 200; giảm + còn lại = 333 333; giảm trong 33 333–33 334 | 200; `discount_amount` −2 999 997, `final_amount` 3 333 330 | Nghi bug SUT — **B9-1** | Tổng vẫn bằng 333 333 (assertion bất biến pass) nhưng giá trị giảm sai cùng nguyên nhân B9-1. Chưa kết luận quy tắc làm tròn (OPEN-04) khi B9-1 chưa sửa |
| TC-FR09-003, 005, 007 | 200 khi tổng **bằng** ngưỡng (`VIP100` 300 000, `SAVE10` 300 000, `BIGBUY` 500 000) | 400 `{"error":"Đơn hàng chưa đủ giá trị tối thiểu 300,000 ₫ để áp dụng mã này"}` (007: ngưỡng 500 000) | Nghi bug SUT — nhóm **B9-2** | README FR-09 C3: tổng **>=** `min_order_amount`. Server từ chối đúng tại ngưỡng nhưng nhận ngưỡng + 1 (004 → 200) → so sánh `>` thay vì `>=`. 007 fail luôn phần schema `APPLY_200` vì không có body thành công |
| TC-FR09-028 → 032, EXT-03 | 401 (028) / `[401, 403]`; không có `discount_amount` | **200** kèm `discount_amount` cho cả: không header, token rác, sai chữ ký, `alg: none`, `Bearer ` rỗng (header gửi đúng `"Bearer "`, đã kiểm trong `results.json`), token của user đã bị xóa | Nghi bug SUT — nhóm **B9-3** | README FR-09 C4: user phải đã đăng nhập (JWT hợp lệ); SEC-02. Endpoint không kiểm token. Lưu ý: GAP-09 — spec 5.1 không ghi header `Authorization`; kỳ vọng theo README |
| TC-FR09-014 | 400 (`total_amount` = `"500000"`) | 200 (giá trị như B9-1) | Nghi bug SUT — nhóm **B9-4** (dựa DG-06) | Spec 5.1: `total_amount` là số. Server không kiểm kiểu. Kết luận dựa diễn giải DG-06 |
| TC-FR09-EXT-04 | 400 (`1e400`); nếu 200 thì giá trị hữu hạn | 200; `discount_amount` = `null`, `final_amount` = `null` | Nghi bug SUT — **B9-4** | Spec 5.1 trả `discount_amount`, `final_amount` là giá trị tiền; server nhận `Infinity` và trả `null` (JSON hóa `NaN` / `Infinity`) |
| TC-FR09-016 | 400 + JSON | 400, `Content-Type: text/html`, body `<!DOCTYPE html>` | Nghi bug SUT — gộp **BUG-FR01-08** | Đúng như ghi chú của test ở file audited: cùng nguyên nhân với FR-01 (JSON sai cú pháp trả trang lỗi HTML), không tạo bug mới |
| TC-FR09-017 | 400 (lần áp thứ 3 `VIP100` tổng 300 001, `max_uses_per_user` = 2) | 200, 100 000 / 200 001 (hai lần PRE trước đó cũng 200) | **Không kết luận** (phụ thuộc DG-04) | Sau khi đổi tổng sang 300 001, tiền điều kiện đạt (B9-2 không còn chặn). Lần thứ 3 vẫn 200: cùng hiện tượng với 018, giải thích như dòng dưới |
| TC-FR09-018 | 400 (lần áp thứ 2 `SAVE10`) | 200 | **Không kết luận** (phụ thuộc DG-04) | Lần áp thứ 2 vẫn 200 cho mọi user (cũng thấy ở 017 với `VIP100` lần 3 và PRE của 019, 027, 033). Có hai khả năng: C5 không được kiểm (bug), **hoặc** apply-coupon chỉ tính giá, lượt dùng được ghi ở bước khác (bằng chứng ngược của DG-04: spec 5.1 "Tính toán tổng tiền sau khi giảm"). Không thể phân biệt chỉ với `POST /api/apply-coupon` |
| TC-FR09-019, 027, 033 | — | PRE "áp lại `SAVE10` → 400 (xác nhận lượt đã ghi)" nhận 200 | **Tiền điều kiện không đạt** — không kết luận | Như 018 (DG-04). Đúng thiết kế: không xác nhận được lượt đã ghi thì test không có nghĩa. 027: request chính (`VIP100` 300 001) trả 200, 100 000 / 200 001 — đúng giá trị, nhưng không có nghĩa khi lượt `SAVE10` chưa được ghi |
| TC-FR09-034 | — | Kế thừa cờ của 033 | **Tiền điều kiện không đạt** — không kết luận | Theo quy ước mục 0 của file audited: 033 không đạt thì 034 cũng vậy |

Nhóm bug đề xuất (người dùng quyết định có tạo GitHub Issue hay không):

| Nhóm | Mô tả | Test làm bằng chứng | Yêu cầu |
| --- | --- | --- | --- |
| B9-1 | Công thức giảm theo phần trăm sai: `final_amount` = tổng × `discount_value`, `discount_amount` âm | 001, 015, 020, 037, EXT-01, EXT-02, EXT-05 (và body của 014, 018, 028 → 032) | FR-09 (công thức percent) |
| B9-2 | Điều kiện giá trị tối thiểu dùng `>` thay vì `>=`: tổng bằng đúng ngưỡng bị từ chối | 003, 005, 007 (lần chạy 1: còn làm 017 không đạt tiền điều kiện — đã tách bằng tổng 300 001) | FR-09 C3 |
| B9-3 | `POST /api/apply-coupon` không yêu cầu / không kiểm JWT | 028, 029, 030, 031, 032, EXT-03 | FR-09 C4, SEC-02 |
| B9-4 | Không kiểm kiểu / giá trị `total_amount`: chuỗi số được nhận; `1e400` trả `discount_amount`, `final_amount` = `null` | 014, EXT-04 | Spec 5.1, DG-06 |
| BUG-FR01-08 (đã có) | JSON sai cú pháp → trang lỗi HTML | 016 | GAP-10 / quy ước HTTP |

Test Pass nhưng cần lưu ý:

| ID test | Kết quả | Ghi chú |
| --- | --- | --- |
| TC-FR09-012 | Pass (404, quan sát OPEN-03) | Mã so khớp phân biệt hoa thường: `save10` → 404 "không tồn tại". Không phải bug (README không quy định) |
| TC-FR09-026 | Pass (200, quan sát OPEN-05) | Mã fixed 50 000 với tổng 10 000 → `discount_amount` 50 000, `final_amount` **−40 000**: đúng công thức README, không chặn ở 0. Ghi nhận cho OPEN-05, không kết luận bug |
| TC-FR09-022 | Pass (200, 10 000 / 90 000) | C2 và công thức fixed đúng với coupon tự tạo. 021 (hết hạn 2 ngày) → 400 |
| TC-FR09-010 | Pass (404) | Sau khi sửa kỳ vọng thành `[400, 404]` + không 200: `code` số bị coi là mã không tồn tại (C1) |
| TC-FR09-023, 024, 013 | Pass (400) | DG-06 được kiểm tách khỏi C3 nhờ coupon ngưỡng 0: tổng 0, âm, thiếu `total_amount` đều bị từ chối — trái với 014 / EXT-04 (B9-4 chỉ ở kiểu / giá trị cực lớn) |
| TC-FR09-035, 036, EXT-06 | Pass (404) | SQLi trong `code` và `code` dạng mảng không khớp mã nào, không lộ lỗi SQL. **Lưu ý:** các test này gửi token hợp lệ nên không bị ảnh hưởng bởi B9-3 |

## 3. Tổng kết

| Request | Assertion | Pass | Fail | Test (TC) pass | Test (TC) fail |
| --- | --- | --- | --- | --- | --- |
| 131 (2 Setup + 84 PRE + 45 request test; 1 PRE bỏ qua) | 379 | 330 | 49 | 20 / 45 | 25 / 45 (19 nghi bug SUT, 0 nghi test sai, 2 không kết luận DG-04, 4 tiền điều kiện không đạt) |

Lưu ý cho lần chạy sau: mỗi lần chạy tạo thêm khoảng 45 user và 7 coupon; nên khởi động lại backend trước lần chạy tiếp để dữ liệu sạch. Skill không sửa file audited, không tạo bug hay GitHub Issue; cột Kết quả chạy / Bug ID do người dùng cập nhật.

## 4. Lần chạy 1 — `20261208-140339_fr09` (giữ để truy vết lý do sửa 010, 017, 027)

| Mục | Giá trị |
| --- | --- |
| Reset dữ liệu | Có ("Đã khởi động lại", 2026-12-08 14:03) |
| Report | `hw06/newman/reports/20261208-140339_fr09/` (`report.html`, `results.json`, `cli.txt`, `environment.json`); host `VINNY2707`, 2026-12-08 14:03:39 |
| Tổng kết | 131 request, 376 assertion (324 pass, 52 fail); theo test 19 Pass / 26 Fail — 19 nghi bug SUT, 1 nghi test sai (010), 1 không kết luận DG-04 (018), 5 tiền điều kiện không đạt (017, 019, 027, 033, 034) |
| Bản collection | Lần export 1 (`07_export.md`, đã duyệt 13:57) |

Ba test dẫn tới việc sửa file audited (do người dùng sửa, skill không sửa):

| ID test | Kết quả lần chạy 1 | Phân loại lần 1 | Người dùng sửa trong audited | Kết quả lần chạy 2 |
| --- | --- | --- | --- | --- |
| TC-FR09-010 | Fail — 404 `{"error":"Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa"}`, test kỳ vọng 400 cứng | Nghi test sai (oracle quá chặt, GAP-10) | Kỳ vọng `[400, 404]` + không 200; VALID → INCOMPLETE | Pass (404) |
| TC-FR09-017 | Fail — PRE `VIP100` 300 000 (đúng ngưỡng) nhận 400 do B9-2 → tiền điều kiện không đạt | Tiền điều kiện không đạt | PRE và request `VIP100` tổng 300 001; VALID → INCOMPLETE | Fail — không kết luận DG-04 (lần 3 vẫn 200) |
| TC-FR09-027 | Fail — tiền điều kiện không đạt (lượt `SAVE10` không ghi); request chính `VIP100` 300 000 sẽ dính B9-2 nếu tiền điều kiện đạt | Tiền điều kiện không đạt | Request `VIP100` tổng 300 001, `final_amount` 200 001; VALID → INCOMPLETE | Fail — tiền điều kiện không đạt (request chính trả đúng 100 000 / 200 001) |

Các test còn lại của lần chạy 1 có cùng kết quả như lần chạy 2 (phân loại ở mục 2). Bảng `summarize_run.js` đầy đủ của lần 1 xem `results.json` / `report.html` trong thư mục report trên.

## Đề xuất regression CI

Nguồn: `hw06/newman/reports/20261208-141833_fr09/results.json` (lần chạy 2, đã duyệt). Tiêu chí: test mà **mọi** request (PRE + request test) đều pass, và test có kết luận (có kỳ vọng cứng). Đã kiểm: 42 request được chọn không dùng biến do request bị loại tạo ra (biến chỉ đến từ PRE của chính test hoặc `00 Setup`).

Nội dung file `hw06/ci/regression_FR09.txt` (đã duyệt 2026-12-08 14:28 và ghi đúng nguyên văn khối dưới):

```text
# Regression subset FR-09 cho CI — mỗi dòng là tên một request trong folder "FR-09 Apply Coupon" (khớp nguyên văn).
# Nguồn: hw06/newman/reports/20261208-141833_fr09/results.json — chỉ lấy test mà mọi request (PRE, test) đều pass và có kết luận.
# Request PRE của một test đi cùng test đó. "00 Setup" do run_newman.ps1 tự thêm, không ghi ở đây.
# Newman chạy theo thứ tự trong collection (không theo thứ tự file), nên PRE luôn đứng trước test của nó.
# Dòng bắt đầu bằng # và dòng trống bị bỏ qua.
# 18 test, 42 request. Bị loại (fail, có trong Bug Report hoặc không kết luận): 001, 003, 005, 007, 014, 015, 016, 017, 018, 019, 020, 027, 028, 029, 030, 031, 032, 033, 034, 037, EXT-01, EXT-02, EXT-03, EXT-04, EXT-05
# Bị loại (pass nhưng là test quan sát, không có kỳ vọng cứng): 012 (OPEN-03), 026 (OPEN-05)
# TC-FR09-025: request "Lấy id coupon st09 qua GET /api/coupons" là bước dự phòng, tự bỏ qua (skipRequest) khi bước tạo coupon đã trả id.
PRE TC-FR09-002 Đăng ký user d02
PRE TC-FR09-002 Đăng nhập user d02
TC-FR09-002 VIP100 tổng 299999 (ngưỡng − 1)
PRE TC-FR09-004 Đăng ký user d04
PRE TC-FR09-004 Đăng nhập user d04
TC-FR09-004 VIP100 tổng 300001 (ngưỡng + 1)
PRE TC-FR09-006 Đăng ký user d07
PRE TC-FR09-006 Đăng nhập user d07
TC-FR09-006 BIGBUY tổng 499999 (ngưỡng − 1)
TC-FR09-008 code rỗng
TC-FR09-009 Thiếu field code
TC-FR09-010 code sai kiểu (số)
PRE TC-FR09-011 Đăng ký user d13
PRE TC-FR09-011 Đăng nhập user d13
TC-FR09-011 Mã mẫu hết hạn EXPIRED
PRE TC-FR09-013 Tạo coupon d15 (percent 10, ngưỡng 0, hạn 2099-12-31)
TC-FR09-013 Thiếu field total_amount
PRE TC-FR09-021 Tạo coupon st05 (fixed 10000, ngưỡng 0, hạn hôm nay UTC − 2 ngày)
TC-FR09-021 Coupon hết hạn 2 ngày trước bị từ chối
PRE TC-FR09-022 Tạo coupon st06 (fixed 10000, ngưỡng 0, hạn hôm nay UTC + 2 ngày)
TC-FR09-022 Coupon còn hạn 2 ngày áp được
PRE TC-FR09-023 Tạo coupon st07 (percent 10, ngưỡng 0, hạn 2099-12-31)
TC-FR09-023 total_amount = 0 với coupon ngưỡng 0
PRE TC-FR09-024 Tạo coupon st08 (percent 10, ngưỡng 0, hạn 2099-12-31)
TC-FR09-024 total_amount âm với coupon ngưỡng 0
PRE TC-FR09-025 Tạo coupon st09 (fixed 10000, ngưỡng 0, hạn 2099-12-31)
PRE TC-FR09-025 Lấy id coupon st09 qua GET /api/coupons (nếu bước tạo không trả id)
PRE TC-FR09-025 Xóa coupon st09
TC-FR09-025 Coupon đã xóa không áp được
PRE TC-FR09-035 Đăng ký user se08
PRE TC-FR09-035 Đăng nhập user se08
TC-FR09-035 SQL injection tautology trong code
PRE TC-FR09-036 Đăng ký user se09
PRE TC-FR09-036 Đăng nhập user se09
TC-FR09-036 SQL injection cắt chuỗi SAVE10' --
PRE TC-FR09-038 Đăng ký user sc03
PRE TC-FR09-038 Đăng nhập user sc03
TC-FR09-038 Từ chối vì dưới ngưỡng: JSON, không kèm giá trị giảm
TC-FR09-039 Mã không tồn tại: response JSON
PRE TC-FR09-EXT-06 Đăng ký user ext06
PRE TC-FR09-EXT-06 Đăng nhập user ext06
TC-FR09-EXT-06 code sai kiểu (mảng chứa mã hợp lệ)
```

Test được đưa vào (18):

| Nhóm | Test | Ghi chú |
| --- | --- | --- |
| Domain — C3 (biên, phần đang đúng) | 002, 004, 006, 038 | Biên ngưỡng − 1 bị từ chối, ngưỡng + 1 với mã fixed tính đúng. Không gồm biên đúng ngưỡng (003, 005, 007 — B9-2) |
| Domain — C1 / kiểu `code` | 008, 009, 010, 039, EXT-06 | Mã rỗng, thiếu, sai kiểu (số, mảng), không tồn tại |
| Domain / State — C2 | 011, 021, 022 | `EXPIRED` mẫu; coupon tự tạo hết hạn / còn hạn ± 2 ngày (UTC) |
| DG-06 tách khỏi C3 | 013, 023, 024 | Thiếu `total_amount`, tổng 0, tổng âm với coupon ngưỡng 0 |
| State — C1 / OPEN-07 | 025 | Coupon đã xóa không áp được |
| Security — SEC-05 | 035, 036 | SQLi trong `code` |

Test bị loại và lý do:

| Test | Lý do |
| --- | --- |
| 001, 015, 020, 037, EXT-01, EXT-02, EXT-05 | Fail — B9-1 (công thức percent) |
| 003, 005, 007 | Fail — B9-2 (C3 `>` thay vì `>=`) |
| 028 → 032, EXT-03 | Fail — B9-3 (không kiểm JWT) |
| 014, EXT-04 | Fail — B9-4 (kiểu / giá trị `total_amount`) |
| 016 | Fail — BUG-FR01-08 (JSON sai cú pháp → HTML) |
| 017, 018 | Fail — không kết luận (DG-04) |
| 019, 027, 033, 034 | Fail — tiền điều kiện không đạt (bước xác nhận lượt đã ghi) |
| 012, 026 | Pass nhưng là test quan sát (OPEN-03, OPEN-05): chỉ kiểm không 5xx, không có kỳ vọng cứng. **Ý kiến:** không đưa vào (đúng tiêu chí "có kết luận"); nếu muốn dùng làm smoke "không 5xx" thì có thể thêm 5 request (2 PRE + test của 012, 1 PRE + test của 026) — người dùng quyết định |

Lưu ý:
- 013, 021 → 025 dựng coupon bằng `POST /api/admin/coupons` (FR-17): nếu FR-17 hỏng thì các test này fail ở PRE ("tiền điều kiện không đạt"), không phải lỗi FR-09.
- 035, 036, EXT-06 gửi token hợp lệ nên không phụ thuộc B9-3; khi B9-3 được sửa, các test này vẫn đúng.
- Khi bug được sửa, có thể thêm lại test bị loại tương ứng; không đổi request / assertion để test lọt vào bộ regression.

## Ghi chú cho giai đoạn trước

- `07_export.md`: lần export 2 (sau khi sửa 010, 017, 027) chưa có câu "Duyệt" riêng khi chạy lần 2 ("Đã khởi động lại backend. Chạy lại /api-test-generator run FR-09 …", 14:18); người dùng duyệt bổ sung lúc 14:21 (lượt 2 của `07_export.md`). Lần chạy 2 dùng bản collection của lần export 2.

## Phản hồi người duyệt

### Lượt 1 — 2026-12-08 14:12 (chưa duyệt)

> Phản hồi gate 08_run FR-09: chưa duyệt.
> 1. 08_run.md mục 2: bỏ kết luận "015 / EXT-01 chứng minh user lấy từ token (GAP-04)". 028 và 032 nhận 200 khi không có token / token rỗng, nên endpoint không đọc token; phần kiểm tra danh tính của 015, EXT-01 ghi là "không kết luận được do B9-3". Phân loại fail vẫn là B9-1.
> 2. Tôi sửa file audited (không phải skill sửa): TC-FR09-010 kỳ vọng [400, 404] + không 200 (nhất quán với EXT-06, GAP-10); TC-FR09-017 PRE đổi tổng 300000 → 300001 để tách C5 khỏi B9-2. Hai test đổi nhãn VALID → INCOMPLETE.
> 3. Sau khi tôi sửa xong: export lại folder FR-09, tôi reset backend, rồi chạy lại run FR-09 và cập nhật 08_run.

Thay đổi đã áp dụng:
- Mục 2, dòng TC-FR09-001, 015, 020 và dòng TC-FR09-037, EXT-01, EXT-02: bỏ kết luận "user lấy từ token (GAP-04)"; ghi phần kiểm tra danh tính của 015, EXT-01 là "không kết luận được do B9-3". Phân loại fail giữ B9-1.
- Điểm 2: người dùng tự sửa `audited/FR09_audited.md`; skill không sửa.
- Điểm 3: chờ người dùng sửa xong file audited, rồi export lại folder `FR-09 Apply Coupon`, người dùng reset backend, chạy lại và cập nhật file này (kết quả hiện tại là lần chạy `20261208-140339_fr09`).

### Lần chạy 2 — 2026-12-08 14:18

> Đã khởi động lại backend. Chạy lại /api-test-generator run FR-09 và cập nhật 08_run.md theo lần chạy mới (giữ lần chạy 20261208-140339_fr09 làm lượt 1 để truy vết lý do sửa 010, 017, 027).

Thay đổi đã áp dụng:
- Chạy lại Newman (`20261208-141833_fr09`); mục đầu file, mục 1, mục 2, mục 3 cập nhật theo lần chạy 2: 20 Pass / 25 Fail.
- Mục 2: bỏ dòng 010 (nay Pass, thêm vào bảng "Pass nhưng cần lưu ý"); 017 chuyển từ "tiền điều kiện không đạt" sang "không kết luận DG-04"; 027 vẫn "tiền điều kiện không đạt", ghi thêm giá trị request chính; B9-2 bỏ "hệ quả: 017". Kết luận 015 / EXT-01 (không kết luận được do B9-3) giữ như lượt 1.
- Thêm mục 4: lần chạy 1 `20261208-140339_fr09` với bảng 010, 017, 027 (kết quả lần 1 → sửa audited → kết quả lần 2) để truy vết. Trạng thái: chờ duyệt lần chạy 2.

### Lượt 2 — 2026-12-08 14:21

> Duyệt 08_run FR-09 (lần chạy 2, 20261208-141833_fr09). Duyệt luôn lần export 2 trong 07_export.md.
> Sau đó đề xuất danh sách regression_FR09.txt theo bước 7 giai đoạn 8 (chỉ test pass và có kết luận, kèm PRE cần thiết); chưa ghi file, chờ tôi duyệt.

Thay đổi đã áp dụng:
- Lần chạy 2 đã duyệt; bảng kết quả và phân loại không đổi. Ghi lượt duyệt lần export 2 vào `07_export.md` (lượt 2).
- Thêm mục "Đề xuất regression CI": 18 test / 42 request, loại 012, 026 (test quan sát) theo tiêu chí "có kết luận". **Chưa ghi** `hw06/ci/regression_FR09.txt`, chờ duyệt danh sách.

### Lượt 3 — 2026-12-08 14:28

> Duyệt đề xuất regression FR-09. Ghi hw06/ci/regression_FR09.txt đúng nội dung đã đề xuất (không thêm 012, 026).
> Sau đó chạy thử cục bộ: hw06/newman/run_newman.ps1 -ListFile (Get-ChildItem hw06/ci/regression_*.txt) -Label ci-local (tôi đã reset backend) và báo số request / assertion / fail; kỳ vọng 75 request, 0 fail.
> Cập nhật CICD_Report.md §1.2 dòng FR-09 (file danh sách, 18 / 45 test, 42 request, nguồn run 20261208-141833_fr09; cột Run kiểm chứng để trống chờ run CI).

Thay đổi đã áp dụng:
- Ghi `hw06/ci/regression_FR09.txt` đúng khối đề xuất (8 dòng chú thích, 42 tên request; không có 012, 026). Không sửa workflow.
- `CICD_Report.md` §1.2 dòng FR-09 cập nhật; cột "Run kiểm chứng" để trống.
- Chạy thử cục bộ lần 1 (`20261208-142827_ci-local`) **không hợp lệ**: backend không phản hồi (`connect ECONNREFUSED 127.0.0.1:3000` ngay từ `SETUP-01`). Chờ người dùng khởi động backend rồi chạy lại.

### Lượt 4 — 2026-12-08 14:30

> Đã chạy, chạy thử

Thay đổi đã áp dụng:
- Chạy thử cục bộ `hw06/newman/run_newman.ps1 -ListFile (Get-ChildItem hw06/ci/regression_*.txt) -Label ci-local` → `hw06/newman/reports/20261208-143046_ci-local/`: **75 request** (2 `00 Setup` + 32 FR-01 + 41 FR-09; request dự phòng `GET /api/coupons` của TC-FR09-025 tự bỏ qua), **265 assertion, 0 fail**; `X-Student-Id: 23120409` có ở cả 75 request (kiểm trong `results.json`). Khớp kỳ vọng.
- Hai thư mục chạy thử không hợp lệ, không dùng: `20261208-142827_ci-local` (backend không phản hồi) và `20261208-143036_ci-local` (Newman bị dừng giữa chừng do lệnh lọc output của skill cắt pipeline, chỉ có `cli.txt`).
- `CICD_Report.md` §1.2 dòng FR-09: thêm kết quả chạy thử cục bộ vào cột Ghi chú; cột "Run kiểm chứng" vẫn để trống chờ run CI.
