# HW06 — Test cases

```
testcases/
├── ai_generated/                Output skill api-test-generator (bước Generate), giữ nguyên sau khi duyệt
│   ├── FR01/  01_analysis.md, 02_domain.md, 03_state.md, 04_security.md, 05_schema.md, 06_summary.md,
│   │          07_export.md, 07_items.json, 08_run.md (giai đoạn 7–8, gọi riêng sau khi audit)
│   ├── FR09/  (cùng cấu trúc)
│   └── FR17/  (cùng cấu trúc)
├── audited/                     Bước Audit + Extend do sinh viên làm
│   ├── FR01_audited.md          Copy từ ai_generated/FR01/06_summary.md, gán nhãn, sửa, thêm TC-FR01-EXT-NN
│   ├── FR09_audited.md
│   └── FR17_audited.md
├── scripts/
│   └── build_excel.py           Sinh file Excel từ audited/ + Bug_Report.md, đối chiếu báo cáo chính mục 8
└── 23120409_HW06_TestCases.xlsx File nộp: sheet Summary, FR-01, FR-09, FR-17, Bugs (chạy lại: python hw06/testcases/scripts/build_excel.py)
```

| Giai đoạn skill | File | Nội dung | ID |
| --- | --- | --- | --- |
| 1 Phân tích | `01_analysis.md` | Tham số, ràng buộc, mã phản hồi, FR/SEC, GAP spec↔README | `GAP-NN` |
| 2 Domain | `02_domain.md` | EP + BVA từng tham số | `D-NN` |
| 3 State / nghiệp vụ | `03_state.md` | Test phụ thuộc trạng thái dữ liệu | `ST-NN` |
| 4 Security | `04_security.md` | SEC-01→07 áp dụng được | `SE-NN` |
| 5 Schema | `05_schema.md` | Cấu trúc response thành công / lỗi | `SC-NN` |
| 6 Tổng hợp | `06_summary.md` | Loại trùng, ID chính thức, kiểm quota (theo FR, phân bổ theo endpoint) | `TC-FR0x-NNN` (+ cột ID tạm) |
| 7 Export (sau audit) | `07_export.md`, `07_items.json` | Test VALID + INCOMPLETE (bản đã bổ sung) + EXT trong `audited/FR0x_audited.md` → folder FR trong Postman collection; ánh xạ test → request, test bỏ qua (INVALID, chưa có nhãn) kèm lý do | `TC-FR0x-NNN`, `PRE TC-FR0x-NNN` |
| 8 Run | `08_run.md` | Reset dữ liệu (xác nhận), chạy folder FR bằng Newman, tóm tắt `results.json` bằng `summarize_run.js`; Pass/Fail, status thực tế, phân loại sơ bộ test fail | — |

## Cột của bảng test case

| Cột | Ghi chú |
| --- | --- |
| ID | `TC-FR01-NNN`; test sinh viên bổ sung: `TC-FR01-EXT-NN` |
| ID tạm | ID ở giai đoạn 2–5 (`D-NN`, `ST-NN`, `SE-NN`, `SC-NN`); test EXT ghi `—` |
| Nhóm kỹ thuật | Domain / State / Security / Schema |
| Tiêu đề | |
| Tiền điều kiện | Dữ liệu seed, token, trạng thái coupon |
| Request | Method, endpoint, header, body |
| Kết quả mong đợi | Status code, body / schema |
| Nguồn yêu cầu | FR-xx, SEC-0x, spec mục x |
| Nguồn gốc | AI / SV |
| Nhãn audit | VALID / INVALID / INCOMPLETE |
| Lý do audit | |
| Kết quả chạy | Pass / Fail kèm status thực tế; ghi rõ test quan sát, không kết luận, tiền điều kiện không đạt |
| Bug ID | |

`07_items.json` là mảng request Postman v2.1 do giai đoạn 7 sinh ra, được gộp vào folder FR của collection bằng `.claude/skills/api-test-generator/scripts/merge_folder.js`. Kết quả chạy giai đoạn 8 nằm trong `hw06/newman/reports/<thời điểm>_fr0x/` (`report.html`, `results.json`, `cli.txt`, `environment.json`).
