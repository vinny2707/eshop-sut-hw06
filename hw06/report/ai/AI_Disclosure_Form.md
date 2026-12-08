# HW06 — Biểu mẫu Khai báo Sử dụng AI

Khoa Công nghệ Thông tin (FIT) — Trường Đại học Khoa học Tự nhiên (HCMUS)

> Mẫu theo AI-03, chính sách AI 2026 v1.0. Cấp độ AI 1–5 lấy từ quy định môn học, tách biệt với Bloom-AI G9.x.

## 1. Thông tin môn học và sinh viên

| Mục | Giá trị |
| --- | --- |
| Môn học | CS423 / CSC13003 — Kiểm chứng Phần mềm |
| Mã bài tập | HW06-AI |
| Tên bài tập | API Testing |
| Cấp độ AI (1–5) | Cấp 4 (theo quy định môn học cho HW06) |
| Bloom-AI theo đề HW06 (thông tin riêng) | G9.2 Apply, G9.3 Analyse, G9.4 Collaborate, G9.5 Create |
| Ngày | 09/12/2026 |
| Họ tên sinh viên | Nguyễn Khắc Vượng |
| MSSV | 23120409 |

## 2. Câu hỏi khai báo

### 1. Công cụ AI đã dùng

- Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`).
- Không dùng công cụ AI nào khác. Postman, Newman, GitHub Actions là công cụ thường, không phải AI.

### 2. Giai đoạn nào của bài tập có dùng AI?

- [ ] Brainstorm
- [x] Outline
- [x] Viết nháp
- [x] Phản hồi
- [x] Sửa chữa
- [x] Code
- [x] Phân tích dữ liệu
- [ ] Thiết kế đồ họa

### 3. Prompt / nhiệm vụ chính cho AI

Dán nguyên văn 2–3 prompt quan trọng nhất; nhật ký đầy đủ tại [Phụ lục A.1 — prompt_log.md](prompt_log.md).

**Prompt 1 — Log ID AI-014, tool Claude Code (Claude Opus 5.5), ngày giờ 2026-12-07 23:51 (UTC+07:00):** gọi skill, giai đoạn 1 FR-01.

````text
/api-test-generator POST /api/register FR-01
````

**Prompt 2 — Log ID AI-015, 2026-12-07 23:56:** phản hồi ở điểm dừng duyệt giai đoạn 1.

````text
Sửa:
1. Giữ GAP-01; đánh số lại GAP-02→05 thành GAP-05→08 vì report §2.3 đã dùng GAP-02/03/04 cho FR-09/FR-17.
2. Tên field xác nhận mật khẩu dùng `confirm_password` (khớp report GAP-01), không dùng `confirmPassword`.
3. Ghi rõ "diễn giải" cho: tập ký tự đặc biệt coi là danh sách đóng (`#` không hợp lệ); `name` chỉ khoảng trắng coi là thiếu.
4. Thêm điểm mở: email trùng khác hoa thường — README không quy định.
````

**Prompt 3 — Log ID AI-082, 2026-12-08 22:10:** chạy Newman giai đoạn 8 cho FR-17.

````text
/api-test-generator run FR-17
````

### 4. Phần cụ thể AI đóng góp

| File / mục / Artifact ID | AI đóng góp cụ thể | Sinh viên sửa/bổ sung gì | Phần sinh viên tự viết / không dùng AI |
| --- | --- | --- | --- |
| Khung tài liệu `hw06/` (ART-001) | Dựng khung theo HW04/HW05 | Chỉnh mục theo đề HW06 | Nội dung phân tích, số liệu đã kiểm |
| Test case FR-01, FR-09, FR-17 | Sinh 140 test qua 6 giai đoạn của skill | Duyệt từng giai đoạn, gán nhãn, sửa 38 test INCOMPLETE | 18 test EXT (6 mỗi FR) |
| Postman collection, Newman | Sinh request bằng `merge_folder.js`, chạy và tóm tắt bằng `summarize_run.js` | Duyệt export, duyệt kết quả chạy, quyết định bug | Ảnh evidence, mock server, import OpenAPI, 15 GitHub Issue |
| CI/CD workflow | Viết workflow GitHub Actions, đề xuất danh sách regression | Duyệt danh sách regression | Tạo commit pass / commit fail, chụp ảnh, CI/CD report |
| Agent Skill test generator | Viết SKILL.md, templates.md và 2 script theo yêu cầu | Sửa quy tắc sau mỗi FR | **Sơ đồ thiết kế tự vẽ** (Graphviz), quyết định thiết kế |
| AI Critique, Mandatory Disclosure | — | — | Sinh viên tự viết |

### 5. Cách tôi rà soát / chỉnh sửa / xác minh đầu ra AI

- Duyệt ở điểm dừng sau mỗi giai đoạn; đối chiếu từng kỳ vọng với README (oracle) và `api_specification.md`, chỗ mơ hồ ghi thành GAP / DG.
- Gán nhãn VALID / INVALID / INCOMPLETE kèm lý do cho từng test AI sinh (file `audited/`), sửa test INCOMPLETE.
- Chạy Newman thật trên localhost, đối chiếu `results.json` với kỳ vọng trước khi kết luận bug.
- Đối chiếu chéo số liệu giữa báo cáo chính, Excel, AI Audit Report và GitHub Issue.
- Kiểm tra OpenAPI bằng Redocly lint.

### 6. Trích dẫn

| Số IEEE | Trích dẫn đã xác minh | Phạm vi sử dụng |
| --- | --- | --- |
| [1] | Anthropic, “Claude Opus 5.5 (`claude-opus-5-5`),” mô hình ngôn ngữ lớn, dùng qua Claude Code desktop app, 2026. [Online]. Available: https://claude.com/claude-code (truy cập 07/12/2026–09/12/2026). | Sinh test, script, báo cáo phân tích; chi tiết ở AI Audit Report |

## 3. Cam đoan trung thực

> Bằng việc ký tên dưới đây, tôi cam đoan thông tin khai báo ở trên là chính xác và đầy đủ. Tôi hiểu rằng việc không khai báo hoặc khai báo sai lệch về việc dùng AI sẽ bị coi là vi phạm liêm chính học thuật và có thể dẫn đến điểm 0 cho bài tập cùng việc bị chuyển lên hội đồng kỷ luật.

## Chữ ký

| Mục | Giá trị |
| --- | --- |
| Họ tên sinh viên (IN HOA) | NGUYỄN KHẮC VƯỢNG |
| MSSV | 23120409 |
| Lớp / khóa | Software Testing CQ2023/3 — nhóm 10 |
| Môn học | CS423 / CSC13003 — Kiểm chứng Phần mềm |
| Giảng viên | Lâm Quang Vũ |
| Ngày | 09/12/2026 |
| Chữ ký | NGUYỄN KHẮC VƯỢNG |

## Nguồn biểu mẫu

AI-03, FIT@HCMUS, Chính sách AI — 2026 v1.0; điều chỉnh từ Kharbach (2026), CC BY-NC-SA 4.0.
