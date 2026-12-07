# HW06 — AI Audit Report

Khoa Công nghệ Thông tin (FIT) — Trường Đại học Khoa học Tự nhiên (HCMUS)

> Theo mẫu AI-02, chính sách AI 2026 v1.0. Nhật ký đầy đủ tại [prompt_log.md](prompt_log.md); bảng mục 3 ghi **một mục cho mỗi prompt tạo/sửa artifact**. Các lượt chỉ hỏi đáp được giữ trong prompt log.

I use AI tools for the following tasks (tôi có dùng công cụ AI cho các việc dưới đây).

## 1. Thông tin sinh viên

| Mục | Giá trị |
| --- | --- |
| Họ tên sinh viên (IN HOA) | NGUYỄN KHẮC VƯỢNG |
| MSSV | 23120409 |
| Lớp / khóa | Software Testing CQ2023/3 — nhóm 10 |
| Môn học | CS423 / CSC13003 — Kiểm chứng Phần mềm |
| Mã bài tập / tên bài | HW06-AI — API Testing |
| Ngày làm bài | 07/12/2026 → _TODO_ (UTC+07:00) |
| Múi giờ | Asia/Bangkok — UTC+07:00 |
| Có dùng AI? | [x] Có / [ ] Không |
| Công cụ AI / model hiển thị | Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`) |

| Công cụ thực sự dùng | Phiên bản / model | Mục đích | Thời gian | Minh chứng |
| --- | --- | --- | --- | --- |
| Claude Code (desktop app) | Claude Opus 5.5 (`claude-opus-5-5`) | _TODO_ | 2026-12-07 – _TODO_ | [prompt_log.md](prompt_log.md) AI-001 → _TODO_ |

## 2. Quy ước ghi nhận

- Một mục ART cho mỗi nhóm đầu ra của một prompt tạo/sửa artifact; nếu prompt tạo nhiều file, liệt kê chung trong một mục.
- Prompt trích nguyên văn kèm công cụ và timestamp; output đầy đủ hoặc tóm tắt nằm trong Phụ lục A.1.
- Gắn đúng một verdict: **VALID** (đúng, dùng nguyên), **INVALID** (sai, loại bỏ), **INCOMPLETE** (chấp nhận sau khi sửa).
- Lý do verdict dẫn chiếu bằng chứng kiểm chứng được: đặc tả API, README FR/SEC, code SUT (`backend/server.js`), kết quả Newman.
- Audit từng test case nằm trong báo cáo chính mục 5.2, 6.2, 7.2 và file Excel; bảng dưới đây audit ở mức artifact.
- Mã artifact `ART-001...`; tương tác `AI-001...`.

## 3. Bảng Audit — một mục / artifact

| (1) Prompt + Công cụ | (2) Output AI | (3) Verdict | (4) Lý do | (5) Bản SV sửa |
| --- | --- | --- | --- | --- |
| **ART-001** — AI-004, Claude Code (Claude Opus 5.5), 2026-12-07 21:46: “Dựng bộ khung tài liệu cho bài tập này dựa trên các bài tập trước”. Sửa tiếp ở AI-005 (điền giờ prompt log). | Khung tài liệu `hw06/README.md`, `report/*.md`, `report/ai/*.md`, `testcases/README.md`, `agent-skill/README.md` | **VALID** | Khung phủ đủ các thành phần nộp bài ở mục 14 của đề (báo cáo chính, CI/CD report, Excel test case, Newman report, danh sách tính năng Postman, sơ đồ + pseudocode test generator, bug report, AI Critique, AI Audit, git log, README có bảng tự đánh giá và test summary); bảng tự đánh giá đúng mục 15 (30/30/30/10); mỗi API có đủ 5 bước generate, audit, extend, execute, bug theo mục 6; quy ước phụ lục AI giống HW05. Giờ trong prompt log khớp timestamp transcript (AI-005). | Không sửa khung. Sinh viên tự điền nội dung: mục 2.3 GAP-01 → GAP-04 (quy ước README là test oracle, kết luận bug/không bug), hostname `VINNY2707` và workspace Postman `HW06-23120409` ở mục 3.1 |
| **ART-002** — AI-008, Claude Code (Claude Opus 5.5), 2026-12-07 22:25: “Đã commit tiếp theo setup môi trường cho postman, newman” | Environment `23120409_HW06_local.postman_environment.json`; collection `23120409_HW06_API_Testing.postman_collection.json` (pre-request `X-Student-Id`, test chung, folder `00 Setup`, 3 folder FR trống); `newman/run_newman.ps1`; `.gitignore`; báo cáo mục 3.2. Smoke run 2 request, 6 assertion pass | **VALID** | Pre-request script cấp collection gắn header `X-Student-Id: 23120409` cho mọi request, đúng mục 6.4 của đề; test chung xác nhận header sau mỗi request; Setup dùng đúng tài khoản seed trong `backend/database.js`; Newman chạy trên `localhost`, hostname VINNY2707 khớp mục 11 của đề. Kiểm chứng bằng smoke run (2 request, 6/6 assertion pass) và ảnh Postman Console do sinh viên tự chụp. | Không sửa nội dung AI sinh. Sinh viên bổ sung: dòng Host và thời điểm chạy ở đầu `cli.txt` trong `run_newman.ps1`; ảnh `evidence/x-student-id/postman_console_check.png` và các mục evidence trong báo cáo chính |

## 4. Tổng kết độ chính xác AI

| Chỉ số | Số lượng | Tỷ lệ |
| --- | --- | --- |
| Tổng artifact AI sinh đã audit | 2 (ART-001 → ART-002) | 100 % |
| VALID | 2 (ART-001, 002) | 100 % |
| INVALID | 0 | 0 % |
| INCOMPLETE | 0 | 0 % |

| Test case AI sinh | FR-01 | FR-09 | FR-17 | Tổng |
| --- | --- | --- | --- | --- |
| Tổng | | | | |
| VALID | | | | |
| INVALID | | | | |
| INCOMPLETE | | | | |

## 5. Kết luận — khi nào nên / không nên dùng AI? (80–150 chữ)

_TODO_

**Số chữ:**

## 6. Mandatory Disclosure

_TODO_

## Chữ ký

| Mục | Giá trị |
| --- | --- |
| Họ tên sinh viên (IN HOA) | NGUYỄN KHẮC VƯỢNG |
| MSSV | 23120409 |
| Lớp / khóa | Software Testing CQ2023/3 — nhóm 10 |
| Môn học | CS423 / CSC13003 — Kiểm chứng Phần mềm |
| Giảng viên | Lâm Quang Vũ |
| Ngày | _TODO_ |
| Chữ ký | NGUYỄN KHẮC VƯỢNG |

## Tài liệu tham khảo đã xác minh

| Số IEEE | Tài liệu / tác giả | Phiên bản, mục, URL và ngày truy cập | Artifact áp dụng |
| --- | --- | --- | --- |
| [1] | Khoa CNTT, ĐH KHTN TP.HCM, *HW06 — API Testing* (đề bài) | 2026, file `references/2026.HW06.API Testing_En.pdf` | |
