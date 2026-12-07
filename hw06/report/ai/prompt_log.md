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


## AI-010

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-07 23:04 (UTC+07:00)

**Loại:** Tạo file — ART-003.

### Prompt

`````markdown
# Yêu cầu: viết Agent Skill "api-test-generator" cho HW06

## 1. Bối cảnh
- SUT: EShop backend (`http://localhost:3000`). Tài liệu: `api_specification.md` (spec) và `README.md` (FR-xx, SEC-01→07).
- Skill sinh test case cho MỘT endpoint mỗi lần chạy, chia nhiều giai đoạn, dừng chờ người duyệt sau mỗi giai đoạn.
- Thiết kế do tôi tự vẽ: `hw06/agent-skill/design/diagram.png` và `hw06/agent-skill/design/pseudocode.md`. Viết skill bám đúng thiết kế này, không tự thêm/bớt giai đoạn.

## 2. Đầu vào
- Tham số khi gọi: endpoint + FR tương ứng. Ví dụ: `POST /api/register FR-01`.
- Chỉ đọc `api_specification.md` và `README.md`. KHÔNG đọc thư mục `backend/` (sinh test từ đặc tả, không từ code).
- README là oracle. Khi spec lệch README: ghi thành GAP, kết quả mong đợi lấy theo README; nếu README không nói rõ thì theo spec và ghi chú điều đó.

## 3. Các giai đoạn
| # | Giai đoạn | Nội dung | File output |
| --- | --- | --- | --- |
| 1 | Phân tích | Tham số, kiểu, ràng buộc, mã phản hồi, FR/SEC liên quan, GAP spec↔README | `01_analysis.md` |
| 2 | Domain | Phân vùng tương đương + giá trị biên cho từng tham số | `02_domain.md` |
| 3 | State / nghiệp vụ | Test phụ thuộc trạng thái dữ liệu (trùng email, coupon hết lượt, coupon đã xóa…) | `03_state.md` |
| 4 | Security | Các SEC-01→07 áp dụng được (thiếu token, sai role, IDOR, SQL injection…), ghi rõ mã SEC | `04_security.md` |
| 5 | Schema | Cấu trúc response thành công và lỗi so với spec | `05_schema.md` |
| 6 | Tổng hợp | Loại trùng, đánh ID chính thức, kiểm quota | `06_summary.md` |

Giai đoạn 2–5 dùng kết quả đã duyệt của giai đoạn 1 làm cơ sở.

## 4. Điểm dừng duyệt (sau MỖI giai đoạn)
- Ghi file của giai đoạn, hiển thị tóm tắt, rồi hỏi: "Duyệt / Sửa / Bỏ test nào?".
- Chỉ sang giai đoạn tiếp khi người dùng duyệt. Phản hồi phải được áp dụng vào file trước khi đi tiếp.
- Cuối mỗi file có mục "Phản hồi người duyệt": ghi nguyên văn phản hồi và các thay đổi đã áp dụng.
- File đã duyệt thì không sửa lại; nếu phát hiện cần sửa ở giai đoạn sau, ghi chú trong file của giai đoạn hiện tại.

## 5. Quota mỗi endpoint (mục tiêu ~35, mức sàn mềm)
| Nhóm | Số TC |
| --- | --- |
| Domain | 14 |
| State / nghiệp vụ | 6 |
| Security | 10 |
| Schema | 5 |
Nếu một nhóm không đủ trường hợp có ý nghĩa: ghi lý do và chuyển phần thiếu sang nhóm khác. Không sinh test cho đủ số.

## 6. Đầu ra
Thư mục: `hw06/testcases/ai_generated/FR0x/`
- `01_analysis.md`: bảng tham số, ràng buộc, mã phản hồi, FR/SEC liên quan, bảng GAP.
- `02_domain.md` → `05_schema.md`: bảng test case của nhóm, ID tạm theo nhóm (`D-NN`, `ST-NN`, `SEC-NN`, `SC-NN`).
- `06_summary.md`: bảng tổng hợp sau khi loại trùng, ID chính thức `TC-FR0x-NNN` kèm cột "ID tạm"; bảng kiểm quota (số TC mỗi nhóm, lý do nếu thiếu).

Cột bảng test case:
ID | Nhóm kỹ thuật | Tiêu đề | Tiền điều kiện | Request (method, endpoint, header, body) | Kết quả mong đợi (status, body/schema) | Nguồn yêu cầu | Nguồn gốc | Nhãn audit | Lý do audit | Kết quả chạy | Bug ID

- Nguồn gốc = `AI`; Nhãn audit, Lý do audit, Kết quả chạy, Bug ID để trống.
- Mỗi test case bắt buộc có Nguồn yêu cầu (FR-xx / SEC-0x / mục spec); không được tự bịa yêu cầu.
- Không sinh Postman collection, không gọi API thật.

## 7. Ghi log
Sau mỗi giai đoạn, thêm một mục vào `hw06/report/ai/prompt_log.md` theo định dạng sẵn có trong file:
- mã `AI-NNN` tiếp theo, tên tool + model, ngày giờ thực;
- prompt nguyên văn, tóm tắt output;
- đường dẫn file output của giai đoạn (ví dụ `ai_generated/FR01/02_domain.md`).

## 8. Quy trình sau skill (không thuộc skill, để tham chiếu)
- Tôi copy `06_summary.md` sang `hw06/testcases/audited/FR0x_audited.md`, gán nhãn VALID / INVALID / INCOMPLETE kèm lý do, sửa test sai/thiếu và thêm test tự viết (`TC-FR0x-EXT-NN`, Nguồn gốc = `SV`).
- Từ các file `audited/` tổng hợp vào Excel (`23120409_HW06_TestCases.xlsx`) và Postman collection.

## 9. Sản phẩm cần tạo
- `.claude/skills/api-test-generator/SKILL.md` (và file tham chiếu nếu cần, ví dụ mẫu bảng).
- Bản sao trong `hw06/agent-skill/`.
- Cập nhật `hw06/agent-skill/README.md` mục 5 (vị trí, cách gọi).
- Cập nhật `hw06/testcases/README.md` theo cấu trúc `ai_generated/FR0x/` và `audited/`.
`````

### Hành động công cụ

Kiểm tra `hw06/agent-skill/design/`: chưa có `diagram.png` và `pseudocode.md`, nên viết skill theo bảng giai đoạn trong prompt; không tạo sơ đồ hay pseudocode thay sinh viên. Không đọc `backend/`. Tạo skill, sao chép vào `hw06/agent-skill/`, sửa hai README.

### Output (tóm tắt)

- `.claude/skills/api-test-generator/SKILL.md`: đầu vào `<METHOD> <path> <FR-xx>` (FR-17 cho phép nhiều endpoint), quy tắc cứng (chỉ đọc spec + README, README là oracle, GAP, bắt buộc Nguồn yêu cầu, không gọi API, không sinh collection), 6 giai đoạn, điểm dừng "Duyệt / Sửa / Bỏ test nào?" sau mỗi giai đoạn, quy tắc không sửa file đã duyệt, quota 14/6/10/5, ghi log AI-NNN mỗi giai đoạn (giờ lấy từ transcript).
- `.claude/skills/api-test-generator/reference/templates.md`: mẫu đầu file, bảng cho 01–06, mục "Ghi chú cho giai đoạn trước" và "Phản hồi người duyệt".
- Bản sao `hw06/agent-skill/api-test-generator/`.
- `hw06/agent-skill/README.md` mục 5: vị trí, cách gọi cho FR-01, FR-09, FR-17, tóm tắt giai đoạn, quota, output.
- `hw06/testcases/README.md`: cấu trúc `ai_generated/FR0x/` và `audited/`, bảng giai đoạn → file → ID.


## AI-011

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-07 23:11 (UTC+07:00)

**Loại:** Sửa file — ART-004 (cập nhật skill ART-003).

### Prompt

`````markdown
# Yêu cầu: cập nhật skill "api-test-generator"

Sửa `.claude/skills/api-test-generator/SKILL.md` và `reference/templates.md`, rồi đồng bộ bản sao trong `hw06/agent-skill/api-test-generator/`. Giữ nguyên các phần không nêu dưới đây.

## A. Sửa 4 chỗ
1. **ID tạm nhóm Security:** đổi `SEC-NN` → `SE-NN` ở mọi chỗ (SKILL.md, templates.md, `hw06/testcases/README.md`) để không trùng mã yêu cầu SEC-01→07.
2. **Quota:** đổi "mỗi endpoint" → "mỗi lần chạy (một FR)". FR có nhiều endpoint (FR-17) vẫn dùng chung quota ~35, chia hợp lý giữa các endpoint và ghi phân bổ trong bảng kiểm quota.
3. **Tài khoản mẫu cho Tiền điều kiện:** dùng tài khoản trong `README.md` (admin `admin@eshop.com`, user `test@eshop.com`); trong bảng chỉ ghi email và vai trò, không ghi mật khẩu (mật khẩu nằm trong biến environment `{{adminPassword}}`, `{{userPassword}}`).
4. **`hw06/agent-skill/README.md`:** sửa mục 1 và mục 5 cho khớp skill mới (giai đoạn 1–6 sinh bảng; giai đoạn 7–8 export và chạy).

## B. Thêm 2 giai đoạn, gọi riêng SAU khi người dùng audit
Giai đoạn 1–6 giữ nguyên luồng hiện tại. Giai đoạn 7–8 chỉ chạy khi người dùng gọi riêng, và chỉ khi `hw06/testcases/audited/FR0x_audited.md` đã tồn tại. Nếu chưa có file audited thì dừng và báo, không lấy `06_summary.md` thay thế.

Cách gọi:
```
/api-test-generator export FR-01
/api-test-generator run FR-01
```

### Giai đoạn 7 — Export
- Đầu vào: `audited/FR0x_audited.md`. Chỉ lấy test có Nhãn audit = `VALID` (gồm bản đã sửa của INVALID/INCOMPLETE nếu người dùng đã đổi nhãn thành VALID) và test `TC-FR0x-EXT-NN`. Test chưa có nhãn hoặc còn INVALID/INCOMPLETE thì bỏ qua và liệt kê lý do.
- Ghi vào collection chung `hw06/postman/collections/23120409_HW06_API_Testing.postman_collection.json`:
  - chỉ thay nội dung folder của FR (`FR-01 Register`, `FR-09 Apply Coupon`, `FR-17 Coupon Management`);
  - giữ nguyên `00 Setup`, script cấp collection (`X-Student-Id`), biến và folder FR khác.
- Mỗi test là một request, tên `TC-FR0x-NNN <tiêu đề ngắn>`; dùng `{{baseUrl}}`, `{{adminToken}}`, `{{userToken}}`; có `pm.test` cho status và body/schema đúng cột Kết quả mong đợi (schema dùng `pm.response.to.have.jsonSchema`).
- Tiền điều kiện cần dữ liệu riêng (tạo coupon, dùng hết lượt…) thì dựng bằng request chuẩn bị đặt ngay trước, tên `PRE TC-FR0x-NNN ...`; không phụ thuộc thứ tự ngầm giữa các test.
- Dữ liệu chạy nhiều giá trị (domain) được phép tách sang data file `hw06/postman/data/fr0x.csv` cho data-driven run; ghi rõ request nào dùng data file.
- Kiểm tra collection là JSON hợp lệ sau khi ghi.
- Ghi `hw06/testcases/ai_generated/FR0x/07_export.md`: bảng ánh xạ ID test → tên request → assertion chính, danh sách test bị bỏ qua và lý do.

### Giai đoạn 8 — Run
- Kiểm tra backend đang chạy (`{{baseUrl}}` phản hồi); nếu không, dừng và nhắc người dùng chạy `node server.js` trong terminal riêng. Không tự khởi động server.
- Chạy `hw06/newman/run_newman.ps1 -Folder "<tên folder FR>" -Label fr0x` (thêm `-Data` nếu có data file).
- Đọc kết quả, ghi `hw06/testcases/ai_generated/FR0x/08_run.md`: đường dẫn report (`report.html`, `cli.txt`), bảng ID test → Pass/Fail → status thực tế → ghi chú; với test Fail, phân loại sơ bộ "nghi bug SUT" hoặc "nghi test sai".
- Không tự sửa file audited, không tự tạo bug; chỉ đề xuất. Người dùng quyết định cập nhật cột Kết quả chạy / Bug ID.

### Điểm dừng
Giai đoạn 7 và 8 cũng dừng duyệt như giai đoạn 1–6: ghi file, ghi log, hỏi "Duyệt / Sửa / Bỏ test nào?". Giai đoạn 8 chỉ được chạy khi giai đoạn 7 đã được duyệt.

## C. Ghi log
Giai đoạn 7–8 ghi log vào `hw06/report/ai/prompt_log.md` giống giai đoạn 1–6, Loại: `Tạo file — skill api-test-generator, giai đoạn 7 (Export), FR-0x` / `Chạy test — ..., giai đoạn 8 (Run), FR-0x`.

## D. Cập nhật tài liệu
- `templates.md`: thêm mẫu `07_export.md` và `08_run.md`.
- `hw06/testcases/README.md`: thêm `07_export.md`, `08_run.md` vào cây thư mục và bảng giai đoạn.
- Sau khi sửa, chạy so sánh để đảm bảo `.claude/skills/api-test-generator/` và `hw06/agent-skill/api-test-generator/` giống hệt nhau.
`````

### Hành động công cụ

Viết lại `.claude/skills/api-test-generator/SKILL.md`, sửa `reference/templates.md` bằng script, sửa `hw06/agent-skill/README.md` và `hw06/testcases/README.md`. Xóa và chép lại bản sao `hw06/agent-skill/api-test-generator/`; so sánh hai thư mục bằng `git diff --no-index` và SHA-256: giống hệt nhau. Không đọc `backend/`, không chạy skill.

### Output (tóm tắt)

- 4 chỗ sửa: ID tạm Security `SEC-NN` → `SE-NN` (SKILL.md, templates.md, testcases README); quota tính theo lần chạy (một FR), FR nhiều endpoint chia chung ~35 và ghi bảng phân bổ theo endpoint; Tiền điều kiện dùng `admin@eshop.com` / `test@eshop.com` + vai trò, không ghi mật khẩu (biến `{{adminPassword}}`, `{{userPassword}}`); agent-skill README mục 1 và 5.
- Thêm giai đoạn 7 Export (`/api-test-generator export FR-0x`, cần `audited/FR0x_audited.md`, chỉ test VALID + EXT, chỉ thay folder FR trong collection chung, request `PRE TC-...`, data file `fr0x.csv`, kiểm JSON, `07_export.md`) và giai đoạn 8 Run (`/api-test-generator run FR-0x`, cần 07 đã duyệt, kiểm backend không tự khởi động, `run_newman.ps1`, `08_run.md`, phân loại "nghi bug SUT" / "nghi test sai", không sửa audited hay tạo bug); cả hai có điểm dừng duyệt và log riêng.
- `templates.md`: thêm mẫu `07_export.md`, `08_run.md`, bảng phân bổ quota theo endpoint.
- `testcases/README.md`: thêm `07_export.md`, `08_run.md` vào cây thư mục và bảng giai đoạn.
- Ghi chú lấy giờ log: dùng file `.jsonl` mới sửa gần nhất (phiên hiện tại), vì thư mục transcript đã có nhiều phiên.


## AI-012

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-07 23:26 (UTC+07:00)

**Loại:** Tạo/sửa file — ART-005 (bổ sung công cụ cho skill ART-003).

### Prompt

`````markdown
# Yêu cầu: bổ sung công cụ cho skill "api-test-generator"

Cập nhật `.claude/skills/api-test-generator/` rồi đồng bộ bản sao `hw06/agent-skill/api-test-generator/`. Giữ nguyên quy trình 8 giai đoạn và các quy tắc hiện có; chỉ thêm các phần dưới đây.

## 1. Script gộp request vào collection
Tạo `scripts/merge_folder.js` (Node.js, chỉ dùng module có sẵn, không cài thêm package).

- Cách gọi:
  ```
  node .claude/skills/api-test-generator/scripts/merge_folder.js --collection <path> --folder "<FR folder>" --items <items.json>
  ```
- `items.json`: mảng request theo Postman Collection v2.1 (giai đoạn 7 sinh ra, lưu cạnh `07_export.md`, ví dụ `ai_generated/FR01/07_items.json`).
- Hành vi:
  - đọc collection, tìm folder theo tên ở cấp gốc; không thấy thì báo lỗi và thoát mã khác 0, không tạo folder mới;
  - chỉ thay `item` của folder đó; giữ nguyên `info`, `event` cấp collection (pre-request `X-Student-Id`), `variable`, `00 Setup` và các folder khác;
  - kiểm tra mỗi request có `name` bắt đầu bằng `TC-FR` hoặc `PRE TC-FR`; tên trùng thì báo lỗi;
  - ghi lại file (UTF-8, thụt 2 dấu cách), parse lại để xác nhận JSON hợp lệ;
  - in tóm tắt: số request trước/sau của folder, số request `PRE`.
- Giai đoạn 7 trong SKILL.md: thay câu "Sửa bằng script (...)" bằng lệnh gọi script này; cấm sửa collection theo cách khác.

## 2. Mẫu request Postman và mẫu schema
Thêm vào `reference/templates.md` mục **"Request Postman (giai đoạn 7)"**:
- Mẫu một request v2.1 đầy đủ: `name`, `request` (method, header `Content-Type`, `Authorization: Bearer {{adminToken}}` khi cần, body raw, url dùng `{{baseUrl}}`), `event` test.
- Mẫu request `PRE TC-FR0x-NNN`: dựng dữ liệu, lưu biến bằng `pm.collectionVariables.set`, dữ liệu duy nhất dùng `{{$timestamp}}`.
- Mẫu đoạn test, mỗi assertion một `pm.test` có tiền tố ID:
  - status: `pm.response.to.have.status(...)`;
  - `Content-Type` chứa `application/json`;
  - schema: `pm.response.to.have.jsonSchema(schema)` với schema có `type`, `required`, `properties`, `additionalProperties: false` khi spec liệt kê đủ field;
  - không lộ field nhạy cảm (ví dụ `password`) khi test liên quan SEC-01.
- Mẫu `jsonSchema` cho response thành công lấy từ bảng schema của `05_schema.md`.

Thêm quy tắc vào giai đoạn 5 và 7 của SKILL.md:
- **Body lỗi:** spec không mô tả body khi lỗi → chỉ kiểm tra status và response là JSON; ghi chú "spec không quy định body lỗi". Không tự đặt schema lỗi.
- Field response mà spec không nêu (ví dụ `user` khi login): không đưa vào `required`, không dùng `additionalProperties: false` cho object đó.

## 3. Kết quả Newman dạng JSON
- Sửa `hw06/newman/run_newman.ps1`: thêm reporter `json` (`-r cli,htmlextra,json --reporter-json-export <outDir>/results.json`). Giữ nguyên dòng Host đầu `cli.txt`.
- Tạo `scripts/summarize_run.js` (Node.js, module có sẵn):
  ```
  node .claude/skills/api-test-generator/scripts/summarize_run.js --results <results.json> --prefix TC-FR01
  ```
  đọc `run.executions`, gom theo tên request: test ID, status thực tế, số assertion pass/fail, tên assertion fail kèm thông báo lỗi; bỏ qua request `00 Setup` và `PRE` khi tính TC (nhưng báo nếu PRE fail). In bảng Markdown để chép vào `08_run.md`.
- Giai đoạn 8 trong SKILL.md: dùng `results.json` + script này thay cho đọc `cli.txt`; `cli.txt` chỉ dùng để lấy hostname.

## 4. Reset dữ liệu trước lần chạy chính thức
Thêm vào giai đoạn 8, trước bước chạy:
- Nhắc người dùng: dữ liệu seed chỉ được nạp lại khi khởi động lại backend; các test phụ thuộc lượt dùng coupon (FR-09 C5) và mã duy nhất (FR-17) sẽ cho kết quả khác ở lần chạy sau. Hỏi: "Đã khởi động lại backend để reset dữ liệu chưa?" và chờ xác nhận.
- Skill không tự khởi động lại backend.
- Ghi vào `08_run.md` dòng "Reset dữ liệu: có / không (lý do)".

## 5. Đồng bộ và kiểm tra
- Cập nhật mục "Sau skill" / cây thư mục trong `hw06/agent-skill/README.md` và `hw06/testcases/README.md` (thêm `07_items.json`, `results.json`).
- Kiểm tra `merge_folder.js` trên một bản sao tạm của collection với `items.json` mẫu 1 request: folder đúng được thay, `00 Setup` và pre-request giữ nguyên, JSON hợp lệ; rồi xóa bản tạm.
- Kiểm tra `summarize_run.js` với `results.json` từ một lần chạy `00 Setup`.
- So sánh để đảm bảo `.claude/skills/api-test-generator/` và `hw06/agent-skill/api-test-generator/` giống hệt nhau.
`````

### Hành động công cụ

Tạo `scripts/merge_folder.js`, `scripts/summarize_run.js`; sửa `SKILL.md` (giai đoạn 5, 7, 8), `reference/templates.md`, `hw06/newman/run_newman.ps1`, `hw06/agent-skill/README.md`, `hw06/testcases/README.md`. Kiểm thử:
- `merge_folder.js` trên bản sao tạm của collection với `items.json` 1 request: chỉ folder `FR-01 Register` bị thay (0 → 1 request); `info`, `event` (pre-request `X-Student-Id`), `variable`, `00 Setup`, `FR-09`, `FR-17` giữ nguyên; JSON parse lại được. Nhánh lỗi: folder không có → exit 1, không tạo folder; tên trùng và tên sai tiền tố → exit 1. Đã xóa bản tạm.
- Tạm khởi động backend, chạy `run_newman.ps1 -Label _scratch-summarize` (report nháp, nằm trong `.gitignore`): có `results.json`; `summarize_run.js --prefix TC-FR01` in đúng 2 request Setup (6/6 assertion pass), 0 TC. Thử thêm bản `results.json` giả lập assertion fail: Setup fail → có cảnh báo; request TC fail → dòng Fail kèm thông báo lỗi. Sau đó tắt backend, `git restore backend/database.sqlite`.
- Xóa và chép lại bản sao `hw06/agent-skill/api-test-generator/`; `git diff --no-index` và SHA-256 của 4 file: giống hệt.

### Output (tóm tắt)

- `scripts/merge_folder.js`: `--collection --folder --items`; chỉ thay `item` của folder gốc trùng tên, không tạo folder mới; kiểm tên `TC-FR` / `PRE TC-FR`, báo trùng; ghi UTF-8 thụt 2 dấu cách, parse lại; in số request trước/sau và số PRE.
- `scripts/summarize_run.js`: `--results --prefix`; gom `run.executions` theo tên request: ID, status, assertion pass/fail, thông báo lỗi; tách Setup/PRE khỏi TC và cảnh báo khi chúng fail; in bảng Markdown cho `08_run.md`.
- `templates.md`: mục "Request Postman (giai đoạn 7)" (request v2.1, request `PRE` với `pm.collectionVariables.set` và `{{$timestamp}}`, `pm.test` có tiền tố ID cho status / Content-Type / jsonSchema / không lộ `password`, mẫu `jsonSchema` từ `05_schema.md`); `07_export.md` thêm dòng Items và tóm tắt merge; `08_run.md` thêm dòng Reset dữ liệu, `results.json`, tóm tắt summarize.
- `SKILL.md`: giai đoạn 5 thêm quy tắc Body lỗi và Field spec không nêu; giai đoạn 7 sinh `07_items.json` và chỉ gộp bằng `merge_folder.js` (cấm cách khác); giai đoạn 8 thêm bước hỏi "Đã khởi động lại backend để reset dữ liệu chưa?" (không tự khởi động lại), đọc kết quả bằng `results.json` + `summarize_run.js`, `cli.txt` chỉ lấy hostname.
- `run_newman.ps1`: reporter `cli,htmlextra,json`, `--reporter-json-export <outDir>/results.json`; giữ dòng Host đầu `cli.txt`.
- READMEs: cây thư mục skill (scripts), `07_items.json`, `results.json`.

## AI-013

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-07 23:40 (UTC+07:00)

**Loại:** Sửa file — cập nhật bảng tổng kết audit.

### Prompt

````text
mình đã điền các audit cập nhật lại bảng thống kê
````

### Hành động công cụ

Đọc verdict sinh viên đã điền cho ART-001 → ART-005 trong `report/ai/AI_Audit_Report.md`; sửa bảng mục 4. So sánh hai bản skill (`.claude/skills/` và `hw06/agent-skill/`): giống hệt.

### Output (tóm tắt)

Tổng kết: 5 artifact (ART-001 → ART-005); VALID 2 (ART-001, 002) — 40 %; INVALID 0; INCOMPLETE 3 (ART-003, 004, 005) — 60 %. Bảng thống kê test case để trống cho đến khi sinh test.
