# HW06 — AI-driven API Test Generator (Agent Skill, G9.5)

> Sơ đồ phải do sinh viên **tự vẽ** (tự quyết định thiết kế, không để AI sinh sơ đồ) theo mục 11 của đề.

## 1. Mục tiêu

Đầu vào: đặc tả API (`api_specification.md`) và yêu cầu (`README.md`: FR-xx, SEC-01→07), cho một FR mỗi lần chạy.

- **Giai đoạn 1–6 (sinh bảng):** bảng test case có nguồn yêu cầu, chia theo Domain / State / Security / Schema, tổng hợp thành `06_summary.md`.
- **Giai đoạn 7–8 (export và chạy, gọi riêng sau khi sinh viên audit):** đưa test đã audit vào folder FR của Postman collection, chạy bằng Newman và báo cáo kết quả.

Sau mỗi giai đoạn có điểm dừng để người duyệt.

## 2. Sơ đồ thiết kế (tự vẽ)

![Sơ đồ test generator](design/diagram.png)

Công cụ vẽ: _TODO_. File nguồn: `design/` _TODO_.

## 3. Các thành phần và quyết định thiết kế

| Thành phần | Vai trò | Quyết định |
| --- | --- | --- |
| | | |

## 4. Pseudocode

Xem [`design/pseudocode.md`](design/pseudocode.md) (_TODO_).

## 5. Agent Skill

- Vị trí: `.claude/skills/api-test-generator/`; bản sao trong [`api-test-generator/`](api-test-generator/SKILL.md):

  ```
  api-test-generator/
  ├── SKILL.md                 Quy trình 8 giai đoạn, điểm dừng duyệt, quota, ghi log
  ├── reference/templates.md   Mẫu file 01–08, mẫu request Postman v2.1, PRE, pm.test, jsonSchema
  └── scripts/
      ├── merge_folder.js      Giai đoạn 7: gộp 07_items.json vào đúng folder FR của collection
      └── summarize_run.js     Giai đoạn 8: tóm tắt results.json của Newman thành bảng Markdown
  ```
- Cách gọi trong Claude Code, mỗi lần một FR:

  ```text
  # Giai đoạn 1–6: sinh bảng test case
  /api-test-generator POST /api/register FR-01
  /api-test-generator POST /api/apply-coupon FR-09
  /api-test-generator POST /api/admin/coupons, DELETE /api/admin/coupons/:id, GET /api/coupons FR-17

  # Giai đoạn 7: export sang Postman (cần hw06/testcases/audited/FR0x_audited.md)
  /api-test-generator export FR-01

  # Giai đoạn 8: chạy Newman (cần 07_export.md đã duyệt, backend đang chạy)
  /api-test-generator run FR-01
  ```

- Đầu vào: chỉ `api_specification.md` và `README.md` (không đọc `backend/`); README là oracle, chỗ lệch ghi thành GAP. Tiền điều kiện dùng tài khoản README (`admin@eshop.com`, `test@eshop.com`), mật khẩu lấy từ biến environment.
- Giai đoạn 1–6: Phân tích → Domain (`D-NN`) → State / nghiệp vụ (`ST-NN`) → Security (`SE-NN`) → Schema (`SC-NN`) → Tổng hợp (`TC-FR0x-NNN`).
- Giai đoạn 7 — Export: test VALID, INCOMPLETE (bản đã bổ sung, theo report §4.3) và `TC-FR0x-EXT-NN` trong file audited; bỏ qua INVALID và test chưa có nhãn (liệt kê lý do trong `07_export.md`); sinh `07_items.json` rồi gộp bằng `scripts/merge_folder.js` (chỉ thay folder của FR, giữ `00 Setup` và script `X-Student-Id`; cấm sửa collection cách khác); request chuẩn bị `PRE TC-...`; data file `hw06/postman/data/fr0x.csv` nếu cần; body lỗi spec không mô tả thì chỉ kiểm status + JSON.
- Giai đoạn 8 — Run: kiểm tra backend (không tự khởi động), hỏi người dùng đã khởi động lại backend để reset dữ liệu chưa, chạy `hw06/newman/run_newman.ps1 -Folder "<FR folder>" -Label fr0x` (reporter cli, htmlextra, json), tóm tắt `results.json` bằng `scripts/summarize_run.js`, phân loại test fail "nghi bug SUT" / "nghi test sai"; không tự sửa file audited hay tạo bug. Sau khi `08_run.md` được duyệt: đề xuất `hw06/ci/regression_FR0x.txt` (test có mọi request pass, kèm PRE / `[kiểm tra sau]`), chờ người dùng duyệt mới ghi file; workflow `.github/workflows/api-tests.yml` tự đọc mọi `hw06/ci/regression_*.txt`.
- Sau mỗi giai đoạn skill ghi file, ghi prompt log, hỏi "Duyệt / Sửa / Bỏ test nào?" và chỉ đi tiếp khi được duyệt.
- Quota mỗi lần chạy (một FR, mức sàn mềm): Domain 14, State 6, Security 10, Schema 5 (~35); FR nhiều endpoint chia chung quota.
- Output: `hw06/testcases/ai_generated/FR0x/01_analysis.md` → `08_run.md` (kèm `07_items.json`); report Newman trong `hw06/newman/reports/<thời điểm>_fr0x/` (`report.html`, `results.json`, `cli.txt`); sau khi duyệt giai đoạn 8: `hw06/ci/regression_FR0x.txt` cho CI.
- Video demo (YouTube unlisted): _TODO_
