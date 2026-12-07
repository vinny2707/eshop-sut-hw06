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
| Video demo Agent Skill (YouTube unlisted) | _TODO_ |

## 2. Mục lục hồ sơ

- [Báo cáo chính](report/23120409_HW06_Report.md)
- [Bug Report](report/Bug_Report.md)
- [CI/CD Report](report/CICD_Report.md)
- [Test case Excel và test summary](testcases/) — `23120409_HW06_TestCases.xlsx` (_TODO_)
- [Postman collection](postman/collections/) và [Newman HTML report](newman/)
- [Thiết kế AI test generator: sơ đồ và pseudocode](agent-skill/README.md)
- [AI Audit Report — mẫu AI-02, Phụ lục A](report/ai/AI_Audit_Report.md)
- [Nhật ký prompt/output — Phụ lục A.1](report/ai/prompt_log.md)
- [AI Use Disclosure Form — mẫu AI-03, Phụ lục B](report/ai/AI_Disclosure_Form.md)
- [Privacy Checklist — mẫu AI-05, Phụ lục C](report/ai/AI_Privacy_Checklist.md)
- [AI Critique — đoạn văn 200–300 từ](report/ai/AI_Critique_Report.md)
- Git commit log: [git-commit-log.txt](git-commit-log.txt) (_TODO: xuất lúc nộp_)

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
| TC do AI sinh | | | | |
| — VALID | | | | |
| — INVALID (đã sửa/loại) | | | | |
| — INCOMPLETE (đã sửa) | | | | |
| TC sinh viên bổ sung | | | | |
| TC cuối cùng | | | | |
| TC đã chạy (Newman) | | | | |
| Pass | | | | |
| Fail | | | | |
| Bug | | | | |

Newman run chính thức: _TODO_ (link HTML report trong `newman/`).

## 5. Bug

| ID | Tên bug | API | Severity | GitHub Issue |
| --- | --- | --- | --- | --- |
| | | | | |

Chi tiết tại [Bug Report](report/Bug_Report.md).

## 6. Bảng tự đánh giá

| No. | Criteria | Grade | Self-Assessed Grade | Minh chứng |
| --- | --- | --- | --- | --- |
| 1 | API 1 — FR-01 Đăng ký: full pipeline (generate + audit + extend + execute + bugs) | 30 | | |
| 2 | API 2 — FR-09 Áp mã giảm giá: full pipeline | 30 | | |
| 3 | API 3 — FR-17 Quản lý mã giảm giá: full pipeline | 30 | | |
| 4 | Agent Skills (AI-driven test generator) | 10 | | |
| | **Total** | **100** | | |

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
├── testcases/                   Excel test case + test summary; bản Markdown theo từng giai đoạn
├── postman/
│   ├── collections/             Collection .json
│   ├── environments/            Environment .json
│   └── data/                    File dữ liệu cho data-driven run
├── newman/                      Newman HTML report (htmlextra) + output CLI
├── evidence/
│   ├── x-student-id/            Ảnh console pre-request script có header X-Student-Id
│   ├── bugs/                    Ảnh GitHub Issue
│   ├── cicd/                    Ảnh GitHub Actions (run pass / run fail)
│   └── postman/                 Ảnh các tính năng Postman đã dùng
├── agent-skill/                 Thiết kế test generator: sơ đồ tự vẽ, pseudocode, skill
└── references/                  Đề bài và mẫu AI của môn (không nộp, nằm trong .gitignore)
```
