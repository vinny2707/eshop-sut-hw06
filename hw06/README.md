# HW06 — API Testing

## 1. Thông tin sinh viên

| Nội dung | Giá trị |
| --- | --- |
| MSSV | 23120409 |
| Họ và tên | Nguyễn Khắc Vượng |
| Lớp | Software Testing CQ2023/3 |
| Nhóm | 10 |
| Ngày bắt đầu làm bài | 07/12/2026 |
| Repository bài làm | [vinny2707/eshop-sut-hw06](https://github.com/vinny2707/eshop-sut-hw06) |
| SUT commit được kiểm thử | `85af3ba` |
| Công cụ và phiên bản | Postman desktop 12.40.0, Newman 6.2.3, newman-reporter-htmlextra 1.23.1, Node.js v24.22.3, npm 11.19.1 |
| GitHub Issues | [vinny2707/eshop-sut-hw06/issues](https://github.com/vinny2707/eshop-sut-hw06/issues) |
| Video demo Agent Skill | Không thực hiện (đề mục 7 chỉ khuyến khích) |

## 2. Mục lục hồ sơ

- [Báo cáo chính](report/23120409_HW06_Report.md)
- [Bug Report](report/Bug_Report.md)
- [CI/CD Report](report/CICD_Report.md)
- [Test case Excel và test summary](testcases/23120409_HW06_TestCases.xlsx) — sheet Summary, FR-01, FR-09, FR-17, Bugs; sinh bằng [`testcases/scripts/build_excel.py`](testcases/scripts/build_excel.py) từ bảng audited
- [OpenAPI 3.0 spec cho các endpoint HW06](openapi/eshop_hw06.openapi.yaml) (tùy chọn, AI sinh, đã audit ở ART-019)
- [Postman collection](postman/collections/) và [Newman HTML report](newman/)
- [Thiết kế AI test generator: sơ đồ và pseudocode](agent-skill/README.md)
- [AI Audit Report — mẫu AI-02, Phụ lục A](report/ai/AI_Audit_Report.md)
- [Nhật ký prompt/output — Phụ lục A.1](report/ai/prompt_log.md)
- [AI Use Disclosure Form — mẫu AI-03, Phụ lục B](report/ai/AI_Disclosure_Form.md)
- [Privacy Checklist — mẫu AI-05, Phụ lục C](report/ai/AI_Privacy_Checklist.md)
- [AI Critique — đoạn văn 200–300 từ](report/ai/AI_Critique_Report.md)
- Git commit log: [git-commit-log.txt](git-commit-log.txt) (`git log --stat --date=iso`)

## 3. API được chọn

| Pool | Feature | Endpoint |
| --- | --- | --- |
| A | FR-01 Đăng ký tài khoản | `POST /api/register` |
| B | FR-09 Áp dụng mã giảm giá | `POST /api/apply-coupon` |
| C | FR-17 Quản lý mã giảm giá (CRUD) | `POST /api/admin/coupons`, `DELETE /api/admin/coupons/:id`, `GET /api/coupons` |

**Không trùng trong nhóm:** xem báo cáo chính mục 2.2.

## 4. Test summary

| Chỉ số | FR-01 | FR-09 | FR-17 | Tổng |
| --- | --- | --- | --- | --- |
| TC do AI sinh | 50 | 39 | 51 | 140 |
| — VALID | 27 (54.0 %) | 29 (74.4 %) | 46 (90.2 %) | 102 (72.9 %) |
| — INVALID (đã sửa/loại) | 0 | 0 | 0 | 0 |
| — INCOMPLETE (đã sửa) | 23 (46.0 %) | 10 (25.6 %) | 5 (9.8 %) | 38 (27.1 %) |
| TC sinh viên bổ sung (EXT) | 6 | 6 | 6 | 18 |
| TC cuối cùng | 56 | 45 | 57 | 158 |
| TC đã chạy (Newman) | 56 | 45 | 57 | 158 |
| Pass | 24 | 20 | 27 | 71 |
| Fail | 32 | 25 | 30 | 87 |
| Bug mới | 8 | 4 | 3 | 15 |

Pass gồm cả test quan sát và test "không kết luận"; Fail gồm cả test có tiền điều kiện không đạt do bug khác (chi tiết ở báo cáo chính mục 8 và sheet Summary của file Excel). Bug được đếm theo FR phát hiện đầu tiên; các test FR-09, FR-17 trùng bug cũ được gộp vào BUG-FR01-07, BUG-FR01-08.

Newman run chính thức (htmlextra):

| FR | HTML report |
| --- | --- |
| FR-01 | [newman/reports/20261208-093537_fr01/report.html](newman/reports/20261208-093537_fr01/report.html) |
| FR-09 | [newman/reports/20261208-141833_fr09/report.html](newman/reports/20261208-141833_fr09/report.html) |
| FR-17 | [newman/reports/20261208-222738_fr17/report.html](newman/reports/20261208-222738_fr17/report.html) |
| Regression CI (chạy cục bộ) | [newman/reports/20261208-225414_ci-local/report.html](newman/reports/20261208-225414_ci-local/report.html) |

## 5. Bug

| ID | Tên bug | API | Severity | GitHub Issue |
| --- | --- | --- | --- | --- |
| BUG-FR01-01 | Đăng ký không kiểm tra Họ Tên (`name`) | `POST /api/register` | Medium | [#1](https://github.com/vinny2707/eshop-sut-hw06/issues/1) |
| BUG-FR01-02 | Đăng ký không kiểm tra Email (thiếu, sai định dạng, sai kiểu) | `POST /api/register` | High | [#2](https://github.com/vinny2707/eshop-sut-hw06/issues/2) |
| BUG-FR01-03 | Đăng ký không kiểm tra độ mạnh / sự có mặt của mật khẩu | `POST /api/register` | High | [#3](https://github.com/vinny2707/eshop-sut-hw06/issues/3) |
| BUG-FR01-04 | Đăng ký bỏ qua trường Xác nhận mật khẩu (`confirm_password`) | `POST /api/register` | Medium | [#4](https://github.com/vinny2707/eshop-sut-hw06/issues/4) |
| BUG-FR01-05 | Đăng ký không kiểm tra email trùng | `POST /api/register` | High | [#5](https://github.com/vinny2707/eshop-sut-hw06/issues/5) |
| BUG-FR01-06 | Mật khẩu lưu dạng plaintext, login trả về mật khẩu gốc | `POST /api/login` | Critical | [#6](https://github.com/vinny2707/eshop-sut-hw06/issues/6) |
| BUG-FR01-07 | API admin chấp nhận token của user thường | `GET /api/admin/users`, `POST /api/admin/coupons`, `DELETE /api/admin/coupons/:id`, `GET /api/coupons` | Critical | [#7](https://github.com/vinny2707/eshop-sut-hw06/issues/7) |
| BUG-FR01-08 | Lỗi đầu vào trả trang lỗi HTML lộ stack trace (500 khi body không phải JSON) | `POST /api/register`, `POST /api/apply-coupon`, `POST /api/admin/coupons` | Medium | [#8](https://github.com/vinny2707/eshop-sut-hw06/issues/8) |
| BUG-FR09-01 | Công thức giảm theo phần trăm sai: `discount_amount` âm, `final_amount` lớn hơn tổng tiền | `POST /api/apply-coupon` | Critical | [#9](https://github.com/vinny2707/eshop-sut-hw06/issues/9) |
| BUG-FR09-02 | Tổng đơn bằng đúng ngưỡng tối thiểu bị từ chối (`>` thay vì `>=`) | `POST /api/apply-coupon` | Medium | [#10](https://github.com/vinny2707/eshop-sut-hw06/issues/10) |
| BUG-FR09-03 | Áp mã giảm giá không cần JWT hợp lệ | `POST /api/apply-coupon` | High | [#11](https://github.com/vinny2707/eshop-sut-hw06/issues/11) |
| BUG-FR09-04 | Không kiểm kiểu / giá trị `total_amount` (chuỗi được nhận, `1e400` trả `null`) | `POST /api/apply-coupon` | Medium | [#12](https://github.com/vinny2707/eshop-sut-hw06/issues/12) |
| BUG-FR17-01 | Tạo coupon không kiểm ràng buộc trường (thiếu, rỗng, `null`, sai kiểu, âm, 0, ngoài tập, ngày sai) | `POST /api/admin/coupons` | High | [#13](https://github.com/vinny2707/eshop-sut-hw06/issues/13) |
| BUG-FR17-02 | Tạo mã trùng `code` trả 500 và lộ lỗi CSDL | `POST /api/admin/coupons` | Medium | [#14](https://github.com/vinny2707/eshop-sut-hw06/issues/14) |
| BUG-FR17-03 | Xóa coupon không kiểm `id` (không tồn tại, sai định dạng vẫn 200) | `DELETE /api/admin/coupons/:id` | Low | [#15](https://github.com/vinny2707/eshop-sut-hw06/issues/15) |

Chi tiết tại [Bug Report](report/Bug_Report.md).

## 6. Bảng tự đánh giá

| No. | Criteria | Grade | Self-Assessed Grade | Minh chứng |
| --- | --- | --- | --- | --- |
| 1 | API 1 — FR-01 Đăng ký: full pipeline (generate + audit + extend + execute + bugs) | 30 | 30 | `testcases/ai_generated/FR01/`, `audited/FR01_audited.md`, report FR-01 run, BUG-FR01-01 → 08 (#1–#8), báo cáo chính mục 5 |
| 2 | API 2 — FR-09 Áp mã giảm giá: full pipeline | 30 | 30 | `testcases/ai_generated/FR09/`, `audited/FR09_audited.md`, report FR-09 run, BUG-FR09-01 → 04 (#9–#12), báo cáo chính mục 6 |
| 3 | API 3 — FR-17 Quản lý mã giảm giá: full pipeline | 30 | 30 | `testcases/ai_generated/FR17/`, `audited/FR17_audited.md`, report FR-17 run, BUG-FR17-01 → 03 (#13–#15), báo cáo chính mục 7 |
| 4 | Agent Skills (AI-driven test generator) | 10 | 10 | `agent-skill/` (skill, sơ đồ Graphviz tự vẽ, pseudocode), báo cáo chính mục 10 |
| | **Total** | **100** | **100** | |

## 7. Cấu trúc bài nộp

```
hw06/
├── README.md                    Thông tin, test summary, bảng tự đánh giá (file này)
├── git-commit-log.txt           Git commit log (text)
├── report/
│   ├── 23120409_HW06_Report.md / .pdf   Báo cáo chính
│   ├── Bug_Report.md            Bug kèm ảnh GitHub Issue
│   ├── CICD_Report.md           Cấu hình pipeline + 2 run (pass / 1 fail)
│   └── ai/                      AI Audit, prompt log, Disclosure, Privacy, Critique (MD + PDF)
├── testcases/                   Chi tiết: testcases/README.md
│   ├── ai_generated/FR0x/       Output skill: 01_analysis.md → 06_summary.md, 07_export.md, 07_items.json, 08_run.md
│   ├── audited/                 FR01/09/17_audited.md: nhãn audit, bản sửa, test EXT, kết quả chạy
│   ├── scripts/build_excel.py   Sinh file Excel từ audited/ + Bug_Report.md
│   └── 23120409_HW06_TestCases.xlsx   Excel test case + test summary
├── openapi/                     OpenAPI 3.0 spec cho 8 endpoint HW06 (tùy chọn)
├── ci/                          Danh sách test regression cho GitHub Actions (regression_FR0x.txt)
├── postman/
│   ├── collections/             Collection .json
│   └── environments/            Environment .json
├── newman/
│   ├── run_newman.ps1           Script chạy Newman (cli, htmlextra, json)
│   └── reports/<thời điểm>_<nhãn>/   report.html, results.json, cli.txt, environment.json
├── evidence/
│   ├── x-student-id/            Ảnh console pre-request script có header X-Student-Id
│   ├── bugs/FR-01, FR-09, FR-17/  Ảnh GitHub Issue
│   ├── cicd/                    Ảnh GitHub Actions (run pass / run fail)
│   └── postman/                 Ảnh các tính năng Postman đã dùng
├── agent-skill/
│   ├── README.md                Thiết kế, thành phần, cách gọi skill
│   ├── design/                  ai_test_generator.png (sơ đồ Graphviz tự vẽ) + ai_test_generator.md (mã DOT, pseudocode)
│   └── api-test-generator/      Bản sao skill: SKILL.md, reference/, scripts/
└── references/                  Đề bài và mẫu AI của môn (không nộp, nằm trong .gitignore)
```

Workflow CI nằm ở gốc repo: `.github/workflows/api-tests.yml`.
