# HW06 — Prompt Log

> Mỗi tương tác ghi công cụ, time, prompt và output. Time là thời điểm gửi prompt, lấy từ transcript phiên Claude Code, theo UTC+07:00. Sao chép mục AI-001 cho các tương tác tiếp theo.

## AI-001

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-07 21:41 (UTC+07:00)

**Loại:** Hỏi đáp, không tạo/sửa file.

### Prompt

````text
đọc yêu cầu của hw06 trong thư mục references
````

### Hành động công cụ

Đọc `hw06/references/2026.HW06.API Testing_En.pdf` (8 trang). Không sửa file.

### Output (tóm tắt)

Tóm tắt đề HW06: chọn 3 API (Pool A/B/C, không trùng trong nhóm); với mỗi API: sinh ≥ 35 test case bằng AI theo từng bước (domain partition, state transition, security SEC-01 → SEC-07, schema), audit VALID/INVALID/INCOMPLETE, bổ sung ≥ 5 test case AI bỏ sót, chạy Postman + Newman với header `X-Student-Id`, báo bug lên GitHub Issues. Yêu cầu chung: dùng nhiều tính năng Postman, CI/CD (2 commit: all pass / 1 fail), Agent Skill test generator (sơ đồ tự vẽ + pseudocode), AI Audit Report, AI Critique 200–300 từ, git log, ràng buộc chống gian lận và quy định nộp bài.

## AI-002

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-07 21:42 (UTC+07:00)

**Loại:** Hỏi đáp, không tạo/sửa file.

### Prompt

````text
Mình dự tính chọn đăng kí, mã giảm giá với quản lí mã giảm giá cho 3 pool trong bài này.
````

### Hành động công cụ

Đọc `api_specification.md` và tìm FR-01, FR-09, FR-17, SEC-01 → SEC-07 trong `README.md`. Không sửa file.

### Output (tóm tắt)

Xác nhận bộ 3 hợp lệ (mỗi pool một API). Liệt kê endpoint: `POST /api/register`; `POST /api/apply-coupon`; `POST /api/admin/coupons`, `DELETE /api/admin/coupons/:id`, `GET /api/coupons`. Gợi ý: domain partition theo ràng buộc FR-01/FR-17 và điều kiện C1–C5 của FR-09; state transition tự xây (vòng đời coupon, đăng ký trùng email); security SEC-02/03/05, IDOR qua `user_id` trong body, SEC-01, gửi `role` khi đăng ký. Chỉ ra chỗ lệch spec/README: thiếu trường xác nhận mật khẩu, `GET /api/coupons` không thuộc `/api/admin`, không có endpoint sửa coupon.

## AI-003

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-07 21:43 (UTC+07:00)

**Loại:** Kiểm tra môi trường, không tạo/sửa file.

### Prompt

````text
Mình đã cài đặt postman và newman nodejs trên máy kiểm tra các công cụ trước
````

### Hành động công cụ

Chạy `node -v`, `npm -v`, `newman -v`, `npm ls -g --depth=0`, kiểm tra thư mục cài Postman.

### Output (tóm tắt)

Node.js v24.22.3, npm 11.19.1, Newman 6.2.3, newman-reporter-htmlextra 1.23.1, Postman desktop 12.40.0 (`%LOCALAPPDATA%\Postman`). Chưa kiểm tra backend ở `http://localhost:3000`.

## AI-004

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-07 21:46 (UTC+07:00)

**Loại:** Tạo file — ART-001.

### Prompt

````text
Dựng bộ khung tài liệu cho bài tập này dựa trên các bài tập trước
````

### Hành động công cụ

Đọc cấu trúc và tài liệu HW04, HW05 (README, báo cáo chính, AI Audit, prompt log, Disclosure, Privacy, Critique, Bug Report). Tạo khung tài liệu trong `hw06/`.

### Output (tóm tắt)

Tạo `hw06/README.md`, `report/23120409_HW06_Report.md`, `report/Bug_Report.md`, `report/CICD_Report.md`, `report/ai/` (AI_Audit_Report, prompt_log, AI_Disclosure_Form, AI_Privacy_Checklist, AI_Critique_Report), `testcases/README.md`, `agent-skill/README.md`; thêm `.gitkeep` cho thư mục evidence/postman/newman còn trống.

## AI-005

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-07 21:54 (UTC+07:00)

**Loại:** Sửa file — bổ sung ART-001.

### Prompt

````text
prompt log điền giờ luôn chứ bạn
````

### Hành động công cụ

Đọc timestamp các tin nhắn của sinh viên trong file transcript phiên Claude Code (`~/.claude/projects/.../*.jsonl`), đổi từ UTC sang UTC+07:00, điền vào `prompt_log.md` và bảng audit.

### Output (tóm tắt)

Điền giờ AI-001 (21:41), AI-002 (21:42), AI-003 (21:43), AI-004 (21:46); thêm mục AI-005.

## AI-006

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-07 22:14 (UTC+07:00)

**Loại:** Hỏi đáp / review, không sửa nội dung báo cáo.

### Prompt

````text
mình đã điền phần gap trong report chính ngoài ra template các file có vẻ ổn rồi mình đã điền hostname và workspace postman
````

### Hành động công cụ

Đọc mục 2.3 (GAP-01 → GAP-04) và 3.1 của báo cáo chính do sinh viên tự điền; đối chiếu `README.md` FR-09 (C1–C5) và `api_specification.md` mục 1.1. Không sửa báo cáo.

### Output (tóm tắt)

Xác nhận các kết luận GAP khớp README (C4 yêu cầu JWT, C5 đếm lượt theo user; FR-17 chỉ liệt kê Thêm/Xem/Xóa). Lưu ý GAP-01 ghi đăng ký thành công trả 201, trong khi `api_specification.md` mục 1.1 ghi 200 OK.

## AI-007

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-07 22:18 (UTC+07:00)

**Loại:** Sửa file — ghi verdict ART-001 do sinh viên quyết định.

### Prompt

````text
cập nhật audit cho mình đi mục này valid
````

### Hành động công cụ

Sửa `report/ai/AI_Audit_Report.md`: ghi verdict VALID cho ART-001 theo quyết định của sinh viên, điền lý do, cột bản sửa, và bảng tổng kết mục 4.

### Output (tóm tắt)

ART-001 = VALID (khung phủ đủ mục 6, 14, 15 của đề; không sửa khung; sinh viên tự điền GAP-01 → GAP-04, hostname, workspace). Tổng kết: 1 artifact, 1 VALID (100 %), 0 INVALID, 0 INCOMPLETE.

## AI-008

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-07 22:25 (UTC+07:00)

**Loại:** Tạo file — ART-002.

### Prompt

````text
Đã commit tiếp theo setup môi trường cho postman, newman
````

### Hành động công cụ

Đọc `backend/database.js` (tài khoản seed, coupon seed, DB bị DROP và seed lại mỗi lần khởi động) và `backend/server.js` (route, `authenticateToken`, login lockout). Chạy `npm ci` trong `backend/`, khởi động `node server.js`, chạy smoke Newman 2 lần.

### Output (tóm tắt)

- `hw06/postman/environments/23120409_HW06_local.postman_environment.json`: `baseUrl`, `studentId`, tài khoản seed admin/user, biến `adminToken`, `userToken`, `adminId`, `userId`.
- `hw06/postman/collections/23120409_HW06_API_Testing.postman_collection.json`: pre-request script cấp collection gắn và log header `X-Student-Id`; test chung kiểm tra header; folder `00 Setup` (SETUP-01 login admin, SETUP-02 login user, lưu token); 3 folder trống FR-01, FR-09, FR-17.
- `hw06/newman/run_newman.ps1`: chạy Newman với `cli,htmlextra`, tham số `-Folder`, `-Label`, `-Data`; luôn chạy `00 Setup` trước folder được chọn; lưu `report.html`, `cli.txt`, `environment.json` vào `hw06/newman/reports/<thời điểm>_<label>/`.
- `.gitignore`: thêm `node_modules/` và thư mục report nháp `*_scratch*`.
- Báo cáo chính mục 3.2: vị trí và nội dung script `X-Student-Id`.
- Smoke run trên host VINNY2707: 2 request, 6 assertion, 0 fail. Lưu ý: một lần login sai khóa tài khoản 3 phút (`login_attempts + 2`), nên Setup phải dùng đúng mật khẩu seed.

## AI-009

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-07 22:45 (UTC+07:00)

**Loại:** Sửa file — ghi verdict ART-002 do sinh viên quyết định.

### Prompt

````text
mình đã điền các phần evidence rồi. mục này mình đánh giá valid
````

### Hành động công cụ

Kiểm tra `evidence/x-student-id/postman_console_check.png` và dòng bằng chứng trong báo cáo chính mục 3.2. Sửa `report/ai/AI_Audit_Report.md`: ghi verdict VALID cho ART-002, lý do, phần sinh viên bổ sung và bảng tổng kết.

### Output (tóm tắt)

ART-002 = VALID. Tổng kết: 2 artifact, 2 VALID (100 %), 0 INVALID, 0 INCOMPLETE.
