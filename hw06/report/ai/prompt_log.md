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

## AI-014

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-07 23:51 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 1 (Phân tích), FR-01

### Prompt

````text
/api-test-generator POST /api/register FR-01
````

### Hành động công cụ

Đọc `api_specification.md` mục 1.1, 1.2 và `README.md` (tài khoản mặc định, FR-01, FR-02, FR-04, FR-19, SEC-01→07). Không đọc `backend/`, không gọi API. Ghi `ai_generated/FR01/01_analysis.md`.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR01/01_analysis.md`.
- Tham số: header `Content-Type`; body `name` (bắt buộc), `email` (định dạng, duy nhất), `password` (≥ 8 ký tự, hoa, thường, số, ký tự đặc biệt thuộc `@ $ ! % * ? &`), trường xác nhận mật khẩu (theo README, tên field chưa xác định).
- Mã phản hồi: thành công 200 + `{message, id}` theo spec; lỗi theo quy ước HTTP (400; email trùng 409 hoặc 400), không được 5xx; spec không quy định body lỗi.
- FR/SEC: áp dụng FR-01, SEC-01, SEC-05; một phần SEC-04; gián tiếp FR-02, FR-04, FR-19, SEC-03, SEC-06; không áp dụng SEC-02, SEC-07.
- 5 GAP: GAP-01 spec thiếu trường xác nhận mật khẩu (tên giả định `confirmPassword`, cần duyệt); GAP-02 spec không mô tả mã/body lỗi; GAP-03 spec không nêu ràng buộc; GAP-04 field `role` khi đăng ký; GAP-05 mã thành công 200 theo spec.


## AI-015

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-07 23:56 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 1 (Phân tích), FR-01

### Prompt

````text
Sửa:
1. Giữ GAP-01; đánh số lại GAP-02→05 thành GAP-05→08 vì report §2.3 đã dùng GAP-02/03/04 cho FR-09/FR-17.
2. Tên field xác nhận mật khẩu dùng `confirm_password` (khớp report GAP-01), không dùng `confirmPassword`.
3. Ghi rõ "diễn giải" cho: tập ký tự đặc biệt coi là danh sách đóng (`#` không hợp lệ); `name` chỉ khoảng trắng coi là thiếu.
4. Thêm điểm mở: email trùng khác hoa thường — README không quy định.
````

### Hành động công cụ

Sửa `ai_generated/FR01/01_analysis.md` theo 4 điểm phản hồi; ghi phản hồi nguyên văn và thay đổi vào mục "Phản hồi người duyệt". Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR01/01_analysis.md` (vẫn chờ duyệt).
- GAP-01 giữ nguyên; GAP-02 → 05 đánh số lại thành GAP-05 → 08 (tránh trùng GAP-02/03/04 của báo cáo chính mục 2.3).
- Tên field xác nhận mật khẩu: `confirm_password`.
- Thêm diễn giải DG-01 (tập ký tự đặc biệt là danh sách đóng, `#` không hợp lệ), DG-02 (`name` chỉ khoảng trắng coi là thiếu).
- Thêm mục 5 "Diễn giải và điểm mở" với OPEN-01: email trùng khác hoa thường, README không quy định.

## AI-016

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-07 23:58 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 2 (Domain), FR-01

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt vào `ai_generated/FR01/01_analysis.md` (Trạng thái: Đã duyệt; mục "Phản hồi người duyệt" Lượt 2). Dựa trên `01_analysis.md` đã duyệt, ghi `ai_generated/FR01/02_domain.md`. Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR01/02_domain.md`.
- Bảng phân vùng 28 lớp cho `name` (5), `email` (6), `password` (11), `confirm_password` (4), body JSON (2).
- 24 test D-01 → D-24: 5 kỳ vọng 200 (D-01 cơ sở, D-13/D-14 biên 8/9 ký tự, D-20 data-driven 7 ký tự đặc biệt), 19 kỳ vọng 400 (thiếu field, rỗng, chỉ khoảng trắng DG-02, sai kiểu, email sai định dạng 4 dạng, mật khẩu 7 ký tự, thiếu từng loại ký tự, `#` ngoài tập DG-01, `confirm_password` thiếu / khác / chỉ khác hoa thường, JSON sai cú pháp).
- Quota Domain 14 → thực tế 24 (ghi lý do). Không có GAP mới.


## AI-017

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 00:03 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 2 (Domain), FR-01

### Prompt

````text
Sửa:
1. D-07→D-10: thêm {{$timestamp}} vào giá trị email sai (giữ đúng lớp lỗi), ví dụ `d07.{{$timestamp}}domain.com`, `@d08{{$timestamp}}.com`, `d09.{{$timestamp}}@`, `d10 {{$timestamp}}@domain.com` — tránh pass giả do trùng email khi chạy lại.
2. Tách D-20 thành 7 test riêng (mỗi ký tự @ $ ! % * ? & một test), đánh số lại các test sau cho liền mạch; cập nhật bảng phân vùng và kiểm quota.
3. Thống nhất cột Tiền điều kiện: các test có email trong body ghi "Email chưa tồn tại".
````

### Hành động công cụ

Sửa `ai_generated/FR01/02_domain.md` theo 3 điểm phản hồi bằng script; ghi phản hồi nguyên văn và thay đổi vào mục "Phản hồi người duyệt". Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR01/02_domain.md` (vẫn chờ duyệt).
- D-07 → D-10: email sai định dạng có `{{$timestamp}}`, giữ nguyên lớp lỗi.
- D-20 tách thành D-20 → D-26 (mỗi ký tự `@ $ ! % * ? &` một test, kỳ vọng 200); bảng phân vùng P11.1 → P11.7.
- Đánh số lại D-21 → D-24 thành D-27 → D-30.
- Tiền điều kiện thống nhất "Email chưa tồn tại" cho mọi test có email trong body (D-06, D-30 giữ "—").
- Tổng 30 test Domain (quota 14), 11 kỳ vọng 200, 19 kỳ vọng 400.

## AI-018

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 00:06 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 3 (State / nghiệp vụ), FR-01

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt vào mục "Phản hồi người duyệt" của `ai_generated/FR01/02_domain.md` và đổi trạng thái thành đã duyệt; sinh `ai_generated/FR01/03_state.md` từ `01_analysis.md` đã duyệt (chỉ dựa trên `api_specification.md` mục 1.1, 1.2, 6.1 và `README.md`). Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR01/03_state.md` (chờ duyệt); `02_domain.md` đã duyệt (2026-12-08 00:06).
- 8 test State (quota 6): ST-01 đăng ký rồi đăng nhập; ST-02 đăng ký lại email vừa tạo; ST-03 trùng email tài khoản mặc định `test@eshop.com`; ST-04 email khác hoa thường (test quan sát, OPEN-01); ST-05 đăng ký bị từ chối thì login thất bại; ST-06 email của lần bị từ chối vẫn đăng ký được; ST-07 hai lần đăng ký nhận `id` khác nhau; ST-08 tài khoản mới xuất hiện trong `GET /api/admin/users`, không lộ mật khẩu.
- Không có GAP mới. ST-08 chồng một phần với SEC-01 — ghi nhận để giai đoạn 6 xử lý trùng.

## AI-019

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 00:11 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 3 (State / nghiệp vụ), FR-01

### Prompt

````text
Sửa:
1. Các test nhiều bước (ST-01, 02, 04, 05, 06, 08): ở bước 1 sinh email một lần và lưu vào biến (vd `{{st02Email}}`), các bước sau dùng biến đó thay vì viết lại `{{$timestamp}}` (vì $timestamp tính lại mỗi request → có thể lệch giây). ST-04: bước 2 dùng email đã lưu chuyển sang chữ hoa trong pre-request.
2. ST-06: đổi lý do từ chối ở bước 1 sang mật khẩu yếu (vd `Abc12!x`) để không phụ thuộc GAP-01. ST-05, ST-06: ghi rõ nếu bước 1 không trả 400 thì là "tiền điều kiện không đạt", không kết luận test.
3. ST-08: ghi chú "spec 6.1 không mô tả response — giả định mảng user có `id`, `email`".
````

### Hành động công cụ

Sửa `ai_generated/FR01/03_state.md` theo 3 điểm phản hồi; ghi phản hồi nguyên văn và thay đổi vào mục "Phản hồi người duyệt". Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR01/03_state.md` (vẫn chờ duyệt), vẫn 8 test ST-01 → ST-08.
- ST-01, 02, 04, 05, 06, 08: email sinh một lần, lưu `{{stNNEmail}}`, các bước sau dùng biến; ST-04 thêm `{{st04EmailUpper}}` tạo trong pre-request; ST-08 lưu thêm `{{st08Id}}`.
- ST-06: bước 1 từ chối bằng mật khẩu yếu `Abc12!x`, không còn phụ thuộc GAP-01.
- ST-05, ST-06: bước 1 không trả 400 → "tiền điều kiện không đạt", không kết luận test (thêm thành quy ước chung).
- ST-08: ghi chú spec 6.1 không mô tả response, giả định mảng user có `id`, `email`.

## AI-020

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 00:13 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 4 (Security), FR-01

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt vào `ai_generated/FR01/03_state.md` và đổi trạng thái thành đã duyệt; sinh `ai_generated/FR01/04_security.md` từ `01_analysis.md` đã duyệt (mục 3 FR/SEC, GAP-05, GAP-07), chỉ dựa trên `api_specification.md` mục 1.1, 1.2, 6.1 và `README.md` (FR-01, FR-02, FR-04, FR-19, SEC-01 → SEC-07). Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR01/04_security.md` (chờ duyệt); `03_state.md` đã duyệt (2026-12-08 00:13).
- Bảng áp dụng SEC: SEC-01, SEC-05 có; SEC-03 dùng làm oracle kiểm tra sau; SEC-04 một phần; SEC-02, SEC-06, SEC-07 không (SEC-06 thay bằng GAP-07).
- 10 test Security (quota 10): SE-01 → SE-03, SE-09 (SEC-01: không trả/lặp lại mật khẩu gốc); SE-04 → SE-07 (SEC-05: SQL injection trong `email`, `name`, `password`); SE-08 (`role: admin` khi đăng ký, kiểm tra bằng API admin → 403); SE-10 (payload script trong `name`, SEC-04 một phần).
- Không có GAP mới. Ghi chú cho giai đoạn trước: ST-08 và SE-03 bổ sung nhau, giai đoạn 6 xem xét gộp; giả định response spec 6.1 nêu lại ở giai đoạn 5.

## AI-021

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 00:18 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 4 (Security), FR-01

### Prompt

````text
Sửa:
1. SE-09: không dùng confirm_password lệch (phụ thuộc GAP-01). Đổi sang password = confirm_password = `se09plain!9` (thiếu chữ hoa) → 400; body không chứa `se09plain!9`. Áp dụng "tiền điều kiện không đạt"; bỏ GAP-01 khỏi Nguồn.
2. SE-06: thay payload phá hủy `DROP TABLE users` bằng payload không phá hủy làm vỡ cú pháp nếu nối chuỗi, vd `O'Brien'); --`; kỳ vọng 200 + lưu nguyên văn, không 5xx.
3. SE-07: ghi diễn giải mới DG-03 (mật khẩu được phép chứa ký tự ngoài tập như `'` và khoảng trắng — README không quy định), hoặc bỏ khoảng trắng khỏi payload.
4. SE-05: thay bằng email đúng định dạng có dấu nháy đơn, vd `se05'{{$timestamp}}@domain.com` → kỳ vọng không 5xx (200 hoặc 400). SE-04 ghi rõ là kiểm lớp validate, không chứng minh SEC-05.
````

### Hành động công cụ

Sửa `ai_generated/FR01/04_security.md` theo 4 điểm phản hồi bằng script; ghi phản hồi nguyên văn và thay đổi vào mục "Phản hồi người duyệt". Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR01/04_security.md` (vẫn chờ duyệt), vẫn 10 test SE-01 → SE-10.
- SE-09: mật khẩu yếu `se09plain!9` ở cả hai field → 400, body không chứa mật khẩu; áp dụng "tiền điều kiện không đạt"; bỏ GAP-01.
- SE-06: payload `name` không phá hủy `O'Brien'); --`, kỳ vọng 200, lưu nguyên văn, không 5xx.
- SE-07: thêm diễn giải mới DG-03 (mật khẩu được chứa ký tự ngoài tập, README không quy định) và bỏ khoảng trắng khỏi payload (`Abcd123!'OR'1'='1`).
- SE-05: email đúng định dạng `se05'{{$timestamp}}@domain.com`, kỳ vọng 200 hoặc 400, không 5xx. SE-04: ghi chú chỉ kiểm lớp validate, không chứng minh SEC-05.
- GAP mới: không; diễn giải mới: DG-03.

## AI-022

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 00:21 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 4 (Security), FR-01

### Prompt

````text
hình như SE 9 tham chiếu sai test domain thì phải
````

### Hành động công cụ

Đối chiếu SE-09 với `ai_generated/FR01/02_domain.md` (D-15 thiếu chữ hoa, D-16 thiếu chữ thường); sửa tham chiếu trong `04_security.md` và ghi phản hồi vào mục "Phản hồi người duyệt". Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR01/04_security.md` (vẫn chờ duyệt), vẫn 10 test.
- SE-09: tham chiếu sửa từ D-16 thành D-15 (cùng lớp lỗi thiếu chữ hoa với `se09plain!9`).

## AI-023

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 00:22 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 5 (Schema), FR-01

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt vào `ai_generated/FR01/04_security.md` và đổi trạng thái thành đã duyệt; sinh `ai_generated/FR01/05_schema.md` từ `01_analysis.md` đã duyệt (mã phản hồi, GAP-05, GAP-08), chỉ dựa trên `api_specification.md` mục 1.1, 1.2, 6.1 và `README.md`. Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR01/05_schema.md` (chờ duyệt); `04_security.md` đã duyệt (2026-12-08 00:22).
- Bảng schema mong đợi và 3 JSON Schema cho giai đoạn 7: `REGISTER_200` (spec liệt kê đủ field → `additionalProperties: false`), `LOGIN_200` (`user` không đặt required, không có `password`), `ADMIN_USERS_200` (giả định spec 6.1).
- 6 test Schema (quota 5): SC-01 `Content-Type` JSON; SC-02 schema đăng ký thành công; SC-03, SC-04 response lỗi validate / trùng email chỉ kiểm status + JSON (spec không quy định body lỗi); SC-05 schema đăng nhập; SC-06 schema danh sách admin (giả định).
- Không có GAP mới. Ghi chú cho giai đoạn 6: các cặp trùng SC-01/02–D-01, SC-04–ST-02, SC-05–ST-01/SE-02, SC-06–ST-08/SE-03.

## AI-024

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 00:27 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 5 (Schema), FR-01

### Prompt

````text
Sửa: LOGIN_200 bỏ ràng buộc `"not": {"required": ["password"]}` của `user` — README không cấm field password ở response login (SEC-01 nói về lưu trữ, FR-19 chỉ cho danh sách admin); việc lộ mật khẩu gốc ở login đã được SE-02 kiểm theo giá trị. Bảng mục 1 bỏ dòng `user.password` (hoặc ghi "không kiểm ở schema — xem SE-02"); SC-05 chỉ kiểm `token` khuôn JWT và `user` là object. Giữ nguyên ràng buộc không có `password` ở ADMIN_USERS_200 (FR-19).
````

### Hành động công cụ

Sửa `ai_generated/FR01/05_schema.md` theo phản hồi bằng script; ghi phản hồi nguyên văn và thay đổi vào mục "Phản hồi người duyệt". Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR01/05_schema.md` (vẫn chờ duyệt), vẫn 6 test SC-01 → SC-06.
- `LOGIN_200`: `user` chỉ còn `{"type": "object"}`; bảng mục 1 ghi `user.password` "không kiểm ở schema — xem SE-02".
- SC-05: chỉ kiểm `token` khuôn JWT và `user` là object; bỏ SEC-01 khỏi Nguồn yêu cầu.
- `ADMIN_USERS_200` giữ ràng buộc không có `password` (FR-19).

## AI-025

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 08:21 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 6 (Tổng hợp), FR-01

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt vào `ai_generated/FR01/05_schema.md` và đổi trạng thái thành đã duyệt; đọc bảng test của `02_domain.md` → `05_schema.md` (đã duyệt), gộp bằng script, loại trùng, đánh ID chính thức và ghi `ai_generated/FR01/06_summary.md`. Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR01/06_summary.md` (chờ duyệt); `05_schema.md` đã duyệt (2026-12-08 08:21).
- 54 test tạm → 50 test chính thức TC-FR01-001 → TC-FR01-050 (Domain 001–029, State 030–035, Security 036–045, Schema 046–050), giữ cột "ID tạm".
- Gộp 4 cặp cùng request, oracle bao trùm: SC-01 → SC-02, D-18 → SC-03, ST-02 → SC-04, ST-01 → SC-05. Giữ riêng các test cùng request nhưng oracle khác (D-01/SE-01/SC-02, D-15/SE-09, SC-05/SE-02, ST-08/SE-03/SC-06).
- Quota: Domain 29/14, State 6/6, Security 10/10, Schema 5/5, tổng 50/35.
- Mục 0 tổng hợp quy ước, GAP-01/05/06/07/08, DG-01/02/03, OPEN-01, giả định spec 6.1 (GĐ-6.1) và 3 JSON Schema cho giai đoạn 7. Không có GAP mới.

## AI-026

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 08:30 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 6 (Tổng hợp), FR-01

### Prompt

````text
Sửa:
1. TC-FR01-036: bỏ "FR-19" khỏi Nguồn yêu cầu (FR-19 chỉ áp dụng danh sách admin), giữ SEC-01. TC-FR01-046: bỏ "SEC-01 (không field thừa như password)" — additionalProperties: false căn cứ spec 1.1.
2. TC-FR01-035: bỏ assertion "phần tử đó không có field mật khẩu" (bị TC-FR01-050 bao trùm trên cùng request); chỉ giữ kiểm tài khoản mới có trong danh sách với đúng id/email. Cập nhật mục 2 "Giữ riêng" cho khớp.
````

### Hành động công cụ

Sửa `ai_generated/FR01/06_summary.md` theo 2 điểm phản hồi bằng script; ghi phản hồi nguyên văn và thay đổi vào mục "Phản hồi người duyệt". Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR01/06_summary.md` (vẫn chờ duyệt), vẫn 50 test.
- TC-FR01-036: bỏ FR-19 khỏi Nguồn yêu cầu. TC-FR01-046: Nguồn yêu cầu căn cứ spec 1.1 cho `additionalProperties: false`, bỏ SEC-01.
- TC-FR01-035: bỏ assertion không có field mật khẩu (TC-FR01-050 bao trùm), chỉ kiểm có mặt với đúng `id` / `email`; cập nhật mục 2 "Giữ riêng".

## AI-027

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 08:33 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 6 (Tổng hợp), FR-01

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt vào mục "Phản hồi người duyệt" của `ai_generated/FR01/06_summary.md` và đổi trạng thái thành đã duyệt. Không sinh giai đoạn mới (giai đoạn 7 chỉ chạy khi có file audited và lệnh `export`). Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR01/06_summary.md` đã duyệt (2026-12-08 08:33); 50 test TC-FR01-001 → TC-FR01-050.
- Giai đoạn 1 → 6 của FR-01 hoàn tất; chờ người dùng audit vào `hw06/testcases/audited/FR01_audited.md` rồi gọi `/api-test-generator export FR-01`.

## AI-028

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-08 08:56 (UTC+07:00)

**Loại:** Sửa file — cập nhật skill api-test-generator (giai đoạn 7, quy tắc chọn test theo nhãn audit).

### Prompt

````text
Sửa SKILL.md giai đoạn 7 bước 1 (cả .claude/skills/api-test-generator và hw06/agent-skill/api-test-generator, giữ hai bản giống hệt): export lấy test có Nhãn audit VALID hoặc INCOMPLETE (INCOMPLETE = đã sửa và được chấp nhận, đúng định nghĩa ở report §4.3) cùng mọi test TC-FR0x-EXT-NN; bỏ qua INVALID và test chưa có nhãn, liệt kê lý do trong 07_export.md. Sửa mô tả tương ứng ở hw06/testcases/README.md và hw06/agent-skill/README.md nếu có.
````

### Hành động công cụ

Sửa giai đoạn 7 bước 1 trong `.claude/skills/api-test-generator/SKILL.md`, chép sang `hw06/agent-skill/api-test-generator/SKILL.md` và kiểm hai thư mục skill giống hệt (`diff -r`); sửa dòng giai đoạn 7 trong `hw06/agent-skill/README.md` và `hw06/testcases/README.md`.

### Output (tóm tắt)

- SKILL.md (hai bản giống hệt): export lấy test `VALID`, `INCOMPLETE` (bản đã bổ sung trong file audited, theo report §4.3) và mọi `TC-FR0x-EXT-NN`; bỏ qua `INVALID` và test chưa có nhãn, liệt kê từng test kèm lý do trong `07_export.md`.
- `hw06/agent-skill/README.md`, `hw06/testcases/README.md`: mô tả giai đoạn 7 cập nhật tương ứng.

## AI-029

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 09:08 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 7 (Export), FR-01

### Prompt

````text
/api-test-generator export FR-01
````

### Hành động công cụ

Đọc `hw06/testcases/audited/FR01_audited.md` (chỉ lấy test VALID / INCOMPLETE và EXT); sinh `ai_generated/FR01/07_items.json` bằng script Node, gộp vào collection **chỉ bằng** `merge_folder.js` (folder `FR-01 Register`); so collection với bản commit để xác nhận chỉ folder FR-01 thay đổi; ghi `ai_generated/FR01/07_export.md`. Không đọc `backend/`, không gọi API, không chạy Newman.

### Output (tóm tắt)

- Files: `hw06/testcases/ai_generated/FR01/07_items.json`, `hw06/testcases/ai_generated/FR01/07_export.md` (chờ duyệt); collection `hw06/postman/collections/23120409_HW06_API_Testing.postman_collection.json` (folder `FR-01 Register`: 0 → 65 request, 10 PRE, 55 request test).
- Export 50/50 test (27 VALID, 23 INCOMPLETE bản đã sửa); bỏ qua 0; EXT: 0 (mục 5 audited chưa có test). Không dùng data file.
- Tiền điều kiện không đạt → một assertion fail có tên rõ (không dùng skip vì `summarize_run.js` tính skip là pass); "kiểm tra sau" của TC-FR01-041/042/043/045 là request riêng cùng ID.
- `00 Setup`, script `X-Student-Id`, biến collection và folder FR-09/FR-17 giữ nguyên.

## AI-030

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 09:18 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 7 (Export), FR-01

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt vào mục "Phản hồi người duyệt" của `ai_generated/FR01/07_export.md` và đổi trạng thái thành đã duyệt. Không sửa collection, không chạy Newman (giai đoạn 8 chỉ chạy khi người dùng gọi `run`).

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR01/07_export.md` đã duyệt (2026-12-08 09:18); folder `FR-01 Register` giữ 65 request.
- Chờ người dùng gọi `/api-test-generator run FR-01`.

## AI-031

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 09:26 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 7 (Export), FR-01

### Prompt

````text
/api-test-generator export FR-01
````

### Hành động công cụ

Đọc lại `hw06/testcases/audited/FR01_audited.md` (nhãn 50 test AI không đổi; mục 5 có 6 test EXT); thêm EXT vào script sinh, tạo lại `ai_generated/FR01/07_items.json`, gộp vào collection **chỉ bằng** `merge_folder.js`; so collection với bản commit để xác nhận chỉ folder FR-01 thay đổi; cập nhật `ai_generated/FR01/07_export.md` cho lần export 2. Không đọc `backend/`, không gọi API, không chạy Newman.

### Output (tóm tắt)

- Files: `hw06/testcases/ai_generated/FR01/07_items.json`, `hw06/testcases/ai_generated/FR01/07_export.md` (chờ duyệt lần export 2); collection `hw06/postman/collections/23120409_HW06_API_Testing.postman_collection.json` (folder `FR-01 Register`: 65 → 73 request, 12 PRE, 61 request test).
- Export 50 test AI + 6 test EXT (`TC-FR01-EXT-01` → `06`); bỏ qua 0. Không dùng data file.
- EXT-01 (mật khẩu > 72 byte) và EXT-06 (tên tiếng Việt, giả định GĐ-6.1) có request PRE; EXT-05 gửi `Content-Type: text/plain`, kỳ vọng 400/415.

## AI-032

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 09:28 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 7 (Export), FR-01

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt lần export 2 vào mục "Phản hồi người duyệt" của `ai_generated/FR01/07_export.md` và đổi trạng thái thành đã duyệt. Không sửa collection, không chạy Newman.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR01/07_export.md` đã duyệt (lần export 2, 2026-12-08 09:28); folder `FR-01 Register` giữ 73 request (50 test AI + 6 EXT).
- Chờ người dùng gọi `/api-test-generator run FR-01`.

## AI-033

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 09:31 (UTC+07:00)

**Loại:** Chạy test — skill api-test-generator, giai đoạn 8 (Run), FR-01

### Prompt

````text
/api-test-generator run FR-01
````

### Hành động công cụ

Kiểm điều kiện giai đoạn 8: `ai_generated/FR01/07_export.md` đã duyệt (lần export 2); gọi `GET http://localhost:3000/api/products` để kiểm backend đang chạy. Hỏi người dùng đã khởi động lại backend để reset dữ liệu chưa, dừng lượt chờ xác nhận. Chưa chạy Newman; không tự khởi động backend.

### Output (tóm tắt)

- `07_export.md` đã duyệt; backend phản hồi `GET /api/products` → 200.
- Chờ người dùng xác nhận reset dữ liệu trước khi chạy `run_newman.ps1 -Folder "FR-01 Register" -Label fr01`.

## AI-034

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 09:35 (UTC+07:00)

**Loại:** Chạy test — skill api-test-generator, giai đoạn 8 (Run), FR-01

### Prompt

````text
Rồi, chạy đi
````

### Hành động công cụ

Chạy `hw06/newman/run_newman.ps1 -Folder "FR-01 Register" -Label fr01`; đọc kết quả bằng `summarize_run.js --prefix TC-FR01`; đọc status và body response trong `results.json` để phân loại test fail; ghi `ai_generated/FR01/08_run.md`. Không đọc `backend/`, không sửa file audited, không tạo GitHub Issue.

### Output (tóm tắt)

- Report: `hw06/newman/reports/20261208-093537_fr01/` (`report.html`, `results.json`, `cli.txt`, `environment.json`); host `VINNY2707`; reset dữ liệu: có.
- File: `hw06/testcases/ai_generated/FR01/08_run.md` (chờ duyệt).
- 75 request, 280 assertion (243 pass, 37 fail). Theo test: 24/56 Pass, 32 Fail (29 nghi bug SUT, 3 tiền điều kiện không đạt, 0 nghi test sai). `00 Setup` pass; PRE 032, 033 fail đúng cơ chế tiền điều kiện.
- 5 nhóm bug đề xuất: B1 không validate input đăng ký (FR-01, GAP-01); B2 không kiểm email trùng; B3 mật khẩu plaintext + login trả `password`, `reset_token` (SEC-01); B4 API admin nhận token role user (SEC-03); B5 body không phải JSON → 500 kèm stack trace (GAP-05).

## AI-035

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 10:14 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 8 (Run), FR-01

### Prompt

````text
Sửa 08_run.md:
1. EXT-01: ghi "Pass nhưng không kết luận về giới hạn 72 byte — mật khẩu lưu plaintext (B3), không qua bcrypt; chạy lại sau khi sửa B3".
2. TC-031 (OPEN-01): ghi "không kết luận được khi B2 (không kiểm email trùng) chưa sửa".
3. Gộp quan sát TC-029 (400 kèm stack trace HTML) vào B5; mô tả B5: lỗi đầu vào trả trang lỗi HTML lộ stack trace (EXT-05: 500, TC-029: 400).
````

### Hành động công cụ

Sửa `ai_generated/FR01/08_run.md` theo 3 điểm phản hồi bằng script; ghi phản hồi nguyên văn và thay đổi vào mục "Phản hồi người duyệt". Không chạy lại Newman, không sửa file audited.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR01/08_run.md` (vẫn chờ duyệt); số liệu 24/56 Pass, 32 Fail không đổi.
- EXT-01: pass nhưng không kết luận giới hạn 72 byte (mật khẩu plaintext — B3), chạy lại sau khi sửa B3.
- TC-FR01-031: không kết luận được OPEN-01 khi B2 chưa sửa.
- B5 mô tả lại: lỗi đầu vào trả trang lỗi HTML lộ stack trace (EXT-05: 500, TC-FR01-029: 400).

## AI-036

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 10:19 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 8 (Run), FR-01

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt vào mục "Phản hồi người duyệt" của `ai_generated/FR01/08_run.md` và đổi trạng thái thành đã duyệt. Không chạy lại Newman, không sửa file audited, không tạo GitHub Issue.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR01/08_run.md` đã duyệt (2026-12-08 10:19). Giai đoạn 1 → 8 của FR-01 hoàn tất.
- Việc còn lại thuộc người dùng: cập nhật cột Kết quả chạy / Bug ID trong `audited/FR01_audited.md`, quyết định tạo GitHub Issue cho B1–B5.

## AI-037

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-08 11:27 (UTC+07:00)

**Loại:** Sửa file — AI Audit Report, thêm mục audit cho sửa skill, export và run FR-01.

### Prompt

````text
điền audit cho các bước làm trong phần này đi bạn
````

### Hành động công cụ

Đọc `report/ai/AI_Audit_Report.md`, prompt log AI-027 → AI-036, mục "Phản hồi người duyệt" của `ai_generated/FR01/08_run.md` và `report/Bug_Report.md`; thêm 3 dòng vào bảng mục 3 và cập nhật bảng tổng kết mục 4.

### Output (tóm tắt)

- File: `hw06/report/ai/AI_Audit_Report.md`.
- ART-007 (AI-028, sửa SKILL.md giai đoạn 7): VALID. ART-008 (AI-029 → AI-032, export FR-01): VALID. ART-009 (AI-033 → AI-036, run FR-01): INCOMPLETE — EXT-01 và TC-FR01-031 ghi Pass mà không nêu là không kết luận được, bỏ sót stack trace ở TC-FR01-029, B1 gộp quá thô (SV tách thành BUG-FR01-01 → 04).
- Mục 4: 9 artifact — 4 VALID (44 %), 0 INVALID, 5 INCOMPLETE (56 %).

## AI-038

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-08 11:44 (UTC+07:00)

**Loại:** Tạo file — CI/CD (GitHub Actions) cho HW06, tích hợp FR-01; cập nhật skill api-test-generator giai đoạn 8.

### Prompt

````text
Dựng CI/CD cho HW06 bằng GitHub Actions, theo hướng tích hợp dần: lần này dựng pipeline và đưa FR-01 vào; FR-09, FR-17 sẽ thêm sau khi chạy xong Newman cho từng FR. Hai run mẫu chính thức (một run pass hết, một run fail đúng 1 test) và mục 2 của CICD_Report để làm cuối cùng.

1. Workflow `.github/workflows/api-tests.yml`
   - Trigger: push và pull_request vào main, thêm workflow_dispatch để chạy tay.
   - Runner: ubuntu-latest. Cài Node (LTS), chạy `npm ci` trong `backend/`, cài newman và newman-reporter-htmlextra.
   - Khởi động backend ở nền (`node server.js` trong `backend/`), chờ cổng 3000 sẵn sàng (có timeout), rồi mới chạy test.
   - Dữ liệu: dùng `backend/database.sqlite` đã commit (bản seed gốc). Không sửa, không commit file này.
   - Chạy newman với collection `hw06/postman/collections/23120409_HW06_API_Testing.postman_collection.json`, environment `hw06/postman/environments/23120409_HW06_local.postman_environment.json`, reporter cli + htmlextra + json. Nếu dùng lại được `hw06/newman/run_newman.ps1` qua `pwsh` (ubuntu runner có sẵn) thì ưu tiên dùng lại, không viết logic chạy thứ hai.
   - Upload report (HTML + JSON) làm artifact, kể cả khi bước test fail (`if: always()`).
   - Job fail khi newman có assertion fail.

2. Bộ test trong CI (regression subset, mỗi FR một file)
   - SUT có bug thật nên chạy toàn bộ collection thì không bao giờ pass hết, trong khi đề yêu cầu có 1 run pass hết. Vì vậy CI chỉ chạy `00 Setup` và các test đang pass, kèm các request PRE mà chúng cần. Test đang fail đã có trong Bug Report.
   - Mỗi FR có một file danh sách riêng: `hw06/ci/regression_FR01.txt` (bây giờ), sau này thêm `regression_FR09.txt`, `regression_FR17.txt`. Workflow tự đọc mọi file `hw06/ci/regression_*.txt`, để khi thêm FR mới chỉ cần thêm file, không phải sửa workflow.
   - FR-01: lấy danh sách test đang pass từ `hw06/newman/reports/20261208-093537_fr01/results.json`. Liệt kê test được đưa vào, test bị loại và lý do. Riêng TC-FR01-031 và EXT-01 ("pass nhưng không kết luận"): nêu ý kiến có nên đưa vào không, để tôi quyết.
   - Không nhân bản request trong collection, không đổi request hay assertion của test. Đề xuất cách chọn (dùng `--folder` nhiều lần, folder con, hay cách khác) và kiểm chứng newman chạy đúng thứ tự PRE → test. Cách nào buộc phải đổi cấu trúc collection thì hỏi tôi trước.

3. Cập nhật quy trình cho các FR sau
   - Thêm vào SKILL.md (cả bản `.claude/skills/` và bản sao `hw06/agent-skill/`) một bước cuối giai đoạn 8: sau khi tôi duyệt kết quả run, đề xuất nội dung `hw06/ci/regression_FRxx.txt` từ danh sách test pass, chờ tôi duyệt mới ghi file. Cập nhật `hw06/agent-skill/README.md` cho khớp.

4. Kiểm chứng
   - Chạy thử bộ regression FR-01 ở local trước (backend tôi tự chạy, tôi sẽ reset DB khi bạn yêu cầu) và cho tôi xem kết quả: phải pass 100 %, mọi request có X-Student-Id.
   - Không push, không commit. Đưa tôi xem diff, tôi tự commit và push rồi gửi bạn link run để kiểm tra run trên GitHub.

5. Tài liệu
   - `hw06/report/CICD_Report.md` mục 1: điền cấu hình pipeline (trigger, runner, cài đặt, khởi động SUT, lệnh chạy, artifact, khối yaml), lý do dùng regression subset, và bảng "API trong CI" (FR-01: số test; FR-09, FR-17: chưa tích hợp). Chưa điền mục 2.
   - Báo cáo chính mục 9: tóm tắt 2–3 câu.
   - Ghi prompt log và audit như các bước trước.

Ràng buộc: không đọc, không sửa code trong `backend/`, chỉ được khởi động nó; không commit `backend/database.sqlite` và `.gitignore`.
````

### Hành động công cụ

Đọc `run_newman.ps1`, environment, collection (tên request, script biến), `results.json` của run `20261208-093537_fr01`, mã nguồn postman-runtime (`extract-runnable-items.js`) trong Newman cài global để xác nhận `--folder` nhận tên request và chạy theo thứ tự collection. Sinh `hw06/ci/regression_FR01.txt` bằng script Node từ `results.json`; kiểm biến phụ thuộc giữa request được chọn và bị loại; chạy thử khô (baseUrl trỏ cổng không có server) để kiểm thứ tự PRE → test. Thêm tham số `-ListFile` và hostname đa nền tảng vào `run_newman.ps1`; viết `.github/workflows/api-tests.yml`; thêm bước 7 giai đoạn 8 vào hai bản SKILL.md (so `diff -r` giống hệt), cập nhật `hw06/agent-skill/README.md`; điền `CICD_Report.md` mục 1 và báo cáo chính mục 9. Không đọc, không sửa `backend/`; không commit, không push.

### Output (tóm tắt)

- Files: `.github/workflows/api-tests.yml`, `hw06/ci/regression_FR01.txt`, `hw06/newman/run_newman.ps1`, `.claude/skills/api-test-generator/SKILL.md` + bản sao `hw06/agent-skill/api-test-generator/SKILL.md`, `hw06/agent-skill/README.md`, `hw06/report/CICD_Report.md` (mục 1), `hw06/report/23120409_HW06_Report.md` (mục 9).
- Regression FR-01: 23/56 test (32 request + `00 Setup`); loại 32 test fail và TC-FR01-031 (đề xuất loại: assertion chính không có kỳ vọng cứng); giữ EXT-01 (đề xuất giữ: sẽ bắt lỗi cắt mật khẩu 72 byte khi sửa B3) — chờ người dùng quyết.
- Chạy thử khô: thứ tự đúng PRE → test → `[kiểm tra sau]`. Chạy thật ở local: chờ người dùng khởi động lại backend.

## AI-039

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-08 11:50 (UTC+07:00)

**Loại:** Chạy test — kiểm chứng regression subset FR-01 ở local trước khi đưa lên CI.

### Prompt

````text
Đã khởi động lại
````

### Hành động công cụ

Kiểm backend (`GET /api/products` → 200); chạy `hw06/newman/run_newman.ps1 -ListFile hw06/ci/regression_FR01.txt -Label fr01-regression`; tóm tắt bằng `summarize_run.js`; kiểm header `X-Student-Id` trên từng request trong `results.json`. Không đọc, không sửa `backend/`; không commit, không push.

### Output (tóm tắt)

- Report: `hw06/newman/reports/20261208-115044_fr01-regression/`; host `VINNY2707`; mã thoát Newman 0.
- 34 request (2 `00 Setup` + 32), 134 assertion, 0 fail; 23 test TC-FR01 đều Pass; 34/34 request có `X-Student-Id: 23120409` (assertion chung `[Common]` pass trên cả 34).
- `backend/database.sqlite` bị backend ghi khi chạy (git báo modified) — không commit.

## AI-040

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-08 11:59 (UTC+07:00)

**Loại:** Sửa file — CI/CD sau run GitHub #1 (chốt Node 24, nâng phiên bản action); chốt audit ART-010.

### Prompt

````text
Sửa nhỏ CI sau run GitHub đầu tiên (run #1, commit 3bd71d0, https://github.com/vinny2707/eshop-sut-hw06/actions/runs/47990377409: 34 request, 134 assertion, 0 fail; artifact newman-report-1).

1. Workflow `.github/workflows/api-tests.yml`
   - Đổi `node-version: lts/*` thành `node-version: 24`: run #1 dùng Node v26.13.1, khác máy local (Node 24).
   - Log run #1 cảnh báo actions/checkout@v4, actions/setup-node@v4, actions/upload-artifact@v4 đang nhắm Node 20 (deprecated). Nâng lên bản major mới nhất của từng action. Kiểm tra trên trang release chính thức của action rằng bản đó tồn tại và không đổi tham số đang dùng (`cache`, `cache-dependency-path`, `if-no-files-found`...); nếu không chắc thì giữ v4 và báo lại.
   - Không đổi bước nào khác.

2. `hw06/report/CICD_Report.md`
   - Mục 1, dòng "Cài đặt": ghi Node.js 24 (trùng phiên bản local).
   - Mục 1.3: cập nhật khối yaml đúng nguyên văn workflow mới.
   - Mục 1.2, bảng "API trong CI": thêm cột "Run kiểm chứng". Dòng FR-01 ghi run #1 (link trên, commit 3bd71d0): 34 request, 134 assertion, 0 fail, X-Student-Id có ở mọi request. Ghi chú thêm: run #1 chạy Node 26 do workflow dùng `lts/*`, đã chốt Node 24 ở commit sau.
   - Mục 2 (2 run mẫu): giữ trống, làm khi đủ 3 API.

3. AI Audit Report: chốt ART-010
   - Nhãn: INCOMPLETE. Lý do: pipeline, danh sách regression và kết quả đúng (local và run GitHub #1 đều 34/134/0 fail, thứ tự PRE → test đúng, đã kiểm cả khi truyền --folder ngược thứ tự); nhưng workflow để `node-version: lts/*` nên CI chạy Node 26, khác local (Node 24) và mâu thuẫn với câu "cùng phiên bản đang dùng ở máy local" trong CICD_Report; dùng actions v4 đã deprecated (Node 20).
   - Cột chỉnh sửa: SV yêu cầu chốt Node 24 và nâng phiên bản action (prompt log của lượt này). SV quyết định loại TC-FR01-031, giữ TC-FR01-EXT-01 trong regression.
   - Cập nhật bảng tổng kết mục 4 cho khớp.

4. Ghi prompt log lượt này như các bước trước.

Không push, không commit. Cho tôi xem diff; tôi tự commit, push rồi gửi bạn log run #2.
````

### Hành động công cụ

Mở trang release chính thức và `action.yml` của `actions/checkout`, `actions/setup-node`, `actions/upload-artifact` bằng trình duyệt tích hợp: bản major mới nhất của cả ba là v7 (checkout v7.0.1, setup-node v7.2.0, upload-artifact v7.0.2), `runs.using: node24`; các input đang dùng (`node-version`, `cache`, `cache-dependency-path`, `name`, `path`, `if-no-files-found`) vẫn có. Thay đổi breaking của checkout v7 (chặn checkout PR từ fork với `pull_request_target`, `workflow_run`) và setup-node v7 (ESM, `NODE_AUTH_TOKEN`) không ảnh hưởng workflow. Sửa workflow (3 dòng `uses`, `node-version: 24`); sửa `CICD_Report.md` mục 1, 1.2, 1.3 (khối yaml so khớp nguyên văn với workflow bằng script); chốt ART-010 và bảng tổng kết trong `AI_Audit_Report.md`. Không commit, không push.

### Output (tóm tắt)

- Files: `.github/workflows/api-tests.yml`, `hw06/report/CICD_Report.md`, `hw06/report/ai/AI_Audit_Report.md`.
- Workflow: `actions/checkout@v7`, `actions/setup-node@v7` với `node-version: 24`, `actions/upload-artifact@v7`; các bước khác không đổi.
- CICD_Report: dòng "Cài đặt" ghi Node.js 24 và action v7; bảng "API trong CI" thêm cột "Run kiểm chứng" (FR-01: run #1, commit `3bd71d0`, 34/134/0 fail, ghi chú Node 26 → chốt Node 24); mục 1.3 khớp workflow mới; mục 2 để trống.
- ART-010: INCOMPLETE. Mục 4: 10 artifact — 4 VALID (40 %), 0 INVALID, 6 INCOMPLETE (60 %).

## AI-041

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-08 12:48 (UTC+07:00)

**Loại:** Sửa file — kiểm chứng run GitHub #2 và ghi vào CICD_Report.

### Prompt

````text
run 2 đã xong và pass
````

### Hành động công cụ

Đọc run bằng `gh run list` / `gh run view 47996852102 --log` (chỉ đọc, không tải artifact): kiểm phiên bản Node, cảnh báo Node 20, bảng tổng kết Newman, bước upload artifact. Thêm run #2 vào cột "Run kiểm chứng" của `hw06/report/CICD_Report.md` mục 1.2. Không commit, không push.

### Output (tóm tắt)

- Run #2: https://github.com/vinny2707/eshop-sut-hw06/actions/runs/47996852102, commit `cf356c3`, kết luận `success`, job 19 s.
- Node v24.22.3 (`node-version: 24`); không còn cảnh báo action chạy Node 20, run không có annotation. Newman: 34 request, 68 test-script, 134 assertion, 0 fail (gồm assertion `[Common]` X-Student-Id trên mọi request). Artifact `newman-report-2` đã upload (86 691 byte).
- File: `hw06/report/CICD_Report.md` (dòng FR-01 bảng "API trong CI" ghi thêm run #2).

## AI-042

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 12:50 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 1 (Phân tích), FR-09

### Prompt

````text
/api-test-generator POST /api/apply-coupon FR-09
````

### Hành động công cụ

Đọc `api_specification.md` (mục 5.1; 1.1, 1.2, 4, 6.4 cho dữ liệu phụ trợ), `README.md` (mục 1, FR-08, FR-09, FR-12, FR-17, mục 9 SEC-01→07) và báo cáo chính mục 2.3 (đánh số GAP); ghi `ai_generated/FR09/01_analysis.md`. Không đọc `backend/`, không gọi API, không chạy server.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR09/01_analysis.md` (chờ duyệt).
- 5 tham số: header `Authorization` (C4), `Content-Type`; body `code` (C1, C2, C5), `total_amount` (C3, biên min − 1 / min / min + 1), `user_id` (GAP-04).
- GAP: dùng lại GAP-04 của báo cáo chính (`user_id` từ body); mới GAP-09 (spec 5.1 không ghi header token), GAP-10 (không mô tả mã / body lỗi), GAP-11 (spec không nêu status thành công, điều kiện, công thức).
- Diễn giải DG-04 (mỗi lần apply thành công tính một lượt cho C5 — cần người duyệt xác nhận), DG-05 (hạn theo ngày), DG-06 (`total_amount` sai kiểu / âm / 0); điểm mở OPEN-03 → OPEN-07.
- SEC áp dụng: SEC-02 (trùng C4), SEC-05; không áp dụng SEC-01, 03, 04, 06, 07.

## AI-043

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 12:55 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 1 (Phân tích), FR-09

### Prompt

````text
Sửa:
1. DG-04: ghi thêm bằng chứng ngược — spec 5.1 mô tả endpoint là "Tính toán tổng tiền sau khi giảm" (đọc như API xem trước, không tiêu lượt). Test C5 phụ thuộc DG-04; nếu fail thì phân loại "không kết luận" (chưa xác định được apply-coupon có ghi lượt dùng hay không), không kết luận bug.
2. C2: test chính dùng mã seed EXPIRED (README FR-09, hạn 2020-01-01). Coupon tạo bằng POST /api/admin/coupons (API của FR-17, cũng đang được test) chỉ dùng cho test biên bổ sung, có cờ tiền điều kiện. Thêm điểm mở: seed không có mã is_active = 0 và spec không có API vô hiệu hóa mã, nên vế "không hoạt động" của C1 chỉ kiểm được qua mã đã xóa (nếu DELETE là xóa mềm).
3. DG-05: ngày động dùng ±2 ngày (hoặc tính theo UTC) để tránh lệch múi giờ giữa máy local (UTC+7) và CI (UTC).
4. C1: tập mã chấp nhận là [400, 404], không phải mọi 4xx (tránh 401 lọt qua).
5. Đánh số lại OPEN-03 → 07 thành OPEN-02 → 06 (FR-01 chỉ dùng tới OPEN-01).
````

### Hành động công cụ

Sửa `ai_generated/FR09/01_analysis.md` theo 5 điểm bằng script; ghi phản hồi nguyên văn và thay đổi vào mục "Phản hồi người duyệt". Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR09/01_analysis.md` (vẫn chờ duyệt).
- DG-04 có bằng chứng ngược (spec 5.1 "Tính toán tổng tiền sau khi giảm"); test C5 fail → "không kết luận", không kết luận bug.
- C2: test chính dùng mã mẫu `EXPIRED`; coupon tạo qua FR-17 chỉ cho test biên bổ sung, có cờ tiền điều kiện. DG-05: hôm nay ± 2 ngày, tính theo UTC.
- C1: status chấp nhận đúng `[400, 404]`.
- Điểm mở đánh số lại OPEN-02 → OPEN-06; thêm OPEN-07 (vế `is_active = 0` của C1 chỉ kiểm được qua mã đã xóa, có nghĩa khi DELETE là xóa mềm).

## AI-044

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 12:58 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 2 (Domain), FR-09

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt vào `ai_generated/FR09/01_analysis.md` (đã duyệt 12:58). Đọc lại `01_analysis.md`, kiểm tên biến `userToken` / `userId` do `00 Setup` đặt trong collection; sinh `ai_generated/FR09/02_domain.md` bằng script. Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR09/02_domain.md` (chờ duyệt); `01_analysis.md` đã duyệt.
- 19 test D-01 → D-19 (quota 14): công thức percent / fixed; biên C3 min − 1 / min cho `SAVE10`, `VIP100`, `BIGBUY`, thêm min + 1 cho `VIP100` (chọn giá trị cho kết quả nguyên, OPEN-04); `code` không tồn tại / rỗng (`[400, 404]`), thiếu, sai kiểu; `EXPIRED` (C2); `save10` quan sát OPEN-03; `total_amount` thiếu / chuỗi / âm (DG-06); thiếu `user_id` (GAP-04, kỳ vọng 200); JSON sai cú pháp.
- Mọi test dùng mã có thật chạy trên user mới (PRE đăng ký + đăng nhập), `user_id` = id của chính user đó → không pass giả do C5, không phụ thuộc DG-04 hay GAP-04. Lớp `Authorization` và `user_id` của người khác để sang giai đoạn 4; biên hạn dùng và C5 để sang giai đoạn 3.

## AI-045

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 13:03 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 2 (Domain), FR-09

### Prompt

````text
Sửa:
1. D-17 (total_amount âm): -500000 < ngưỡng SAVE10 nên C3 từ chối trước, test pass dù server có kiểm DG-06 hay không (oracle không phân biệt được). Chuyển ca âm và ca total_amount = 0 sang giai đoạn 3, dùng coupon tự tạo min_order_amount = 0 (POST /api/admin/coupons, có cờ tiền điều kiện). Nếu giữ D-17 ở đây thì kỳ vọng chỉ là "không 5xx" và ghi rõ không tách được C3 / DG-06.
2. D-19: ghi chú test liên quan BUG-FR01-08 — ở FR-01, JSON sai cú pháp nhận 400 kèm trang HTML lộ stack trace (body-parser toàn cục); assertion "response JSON" dự kiến fail cùng nguyên nhân, khi báo bug gộp vào BUG-FR01-08, không tạo bug mới.
````

### Hành động công cụ

Sửa `ai_generated/FR09/02_domain.md` bằng script; ghi phản hồi nguyên văn và thay đổi vào mục "Phản hồi người duyệt". Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR09/02_domain.md` (vẫn chờ duyệt); 18 test (D-17 bỏ, không đánh lại số).
- Ca `total_amount` âm (T6) và bằng 0 (T7) chuyển sang giai đoạn 3 với coupon tự tạo `min_order_amount = 0`, có cờ tiền điều kiện.
- D-19 ghi chú liên quan BUG-FR01-08: assertion "response JSON" dự kiến fail cùng nguyên nhân, gộp vào BUG-FR01-08.

## AI-046

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 13:05 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 3 (State / nghiệp vụ), FR-09

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt vào `ai_generated/FR09/02_domain.md` (đã duyệt 13:05). Đọc `01_analysis.md`, `02_domain.md` đã duyệt và khuôn `FR01/03_state.md`; ghi `ai_generated/FR09/03_state.md`. Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR09/03_state.md` (chờ duyệt); `02_domain.md` đã duyệt.
- 10 test ST-01 → ST-10 (quota 6): C5 — `VIP100` lần 3 bị từ chối, `SAVE10` lần 2 bị từ chối, lượt tính riêng theo user (có bước xác nhận lượt đã ghi), lần bị từ chối không tiêu lượt; biên C2 hôm nay (UTC) ± 2 ngày; `total_amount` = 0 và âm với coupon ngưỡng 0 (chuyển từ giai đoạn 2); coupon đã xóa (`[400, 404]`, OPEN-07); quan sát mã fixed lớn hơn tổng (OPEN-05).
- Test C5 fail → "không kết luận" (DG-04). Test dùng coupon tự tạo (FR-17) có cờ tiền điều kiện; email và `code` sinh một lần, lưu biến.

## AI-047

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 13:10 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 3 (State / nghiệp vụ), FR-09

### Prompt

````text
Sửa:
1. ST-07, ST-08: coupon tự tạo đổi sang type "percent" (discount_value 10, min_order_amount 0). Với fixed 10000, total 0 / âm cho final_amount âm, server có thể từ chối vì giảm giá vượt tổng (OPEN-05) và test pass mà không chứng minh được kiểm DG-06. Percent không có tình huống giảm vượt tổng nên kết quả chỉ phụ thuộc DG-06.
2. Thêm test C5 đếm theo từng mã (README: "số lần đã dùng mã này của user"): user mới áp SAVE10 → 200, áp lại SAVE10 → 400 (xác nhận lượt được ghi; không trả 400 → tiền điều kiện không đạt), rồi áp VIP100 (300000) → kỳ vọng 200, discount_amount = 100000, final_amount = 200000. Phụ thuộc DG-04 như ST-03.
````

### Hành động công cụ

Sửa `ai_generated/FR09/03_state.md` bằng script; ghi phản hồi nguyên văn và thay đổi vào mục "Phản hồi người duyệt". Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR09/03_state.md` (vẫn chờ duyệt); 11 test.
- ST-07, ST-08: coupon tự tạo đổi sang `percent` 10 %, ngưỡng 0 (không bị OPEN-05 che DG-06). ST-09 ghi rõ body coupon `fixed` riêng thay vì "như ST-07".
- Thêm ST-11: dùng hết `SAVE10` (có bước xác nhận lượt đã ghi) rồi áp `VIP100` 300 000 → 200, giảm 100 000, còn 200 000; phụ thuộc DG-04.

## AI-048

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 13:13 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 4 (Security), FR-09

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt vào `ai_generated/FR09/03_state.md` (đã duyệt 13:13). Đọc `01_analysis.md` → `03_state.md` đã duyệt và khuôn `FR01/04_security.md`; ghi `ai_generated/FR09/04_security.md`. Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR09/04_security.md` (chờ duyệt); `03_state.md` đã duyệt.
- Bảng áp dụng SEC: SEC-02 (C4) và SEC-05 áp dụng; GAP-04 kiểm cùng SEC-02; SEC-06 không trực tiếp (kiểm field thừa theo nguyên tắc spec 5.1); SEC-01, 03, 04, 07 không áp dụng. Không kiểm token hết hạn (cần khóa ký).
- 10 test SE-01 → SE-10: không token, token rác, sửa chữ ký, `alg: none`, thiếu `Bearer` (401); `user_id` của người khác không vượt C5 (không 200) và kiểm tra sau lượt của B không bị tiêu; SQLi tautology và `SAVE10' --` (`[400, 404]`, oracle phân biệt được nối chuỗi); field thừa `type` / `discount_value` không ghi đè giá trị giảm.
- Mọi test dùng user mới để lần chạy sau không bị C5 che (tránh pass giả).

## AI-049

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 13:21 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 4 (Security), FR-09

### Prompt

````text
Sửa:
1. SE-02, SE-03, SE-04 (token rác / sai chữ ký / alg none): tập status chấp nhận [401, 403] (quy ước HTTP, tài liệu không nêu mã; nhiều server trả 401 khi thiếu token, 403 khi token sai) + không có discount_amount. Yêu cầu README là từ chối, không phải mã cụ thể; chỉ chấp nhận 401 sẽ tạo bug giả nếu SUT trả 403. SE-01 (thiếu token) giữ 401.
2. SE-05: thiếu tiền tố "Bearer" với token hợp lệ không phải lỗ hổng (vẫn cần token thật). Thay bằng `Authorization: Bearer ` (token rỗng) → kỳ vọng [401, 403], không có discount_amount; nguồn FR-02, FR-09 C4, SEC-02.
````

### Hành động công cụ

Sửa `ai_generated/FR09/04_security.md` bằng script; ghi phản hồi nguyên văn và thay đổi vào mục "Phản hồi người duyệt". Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR09/04_security.md` (vẫn chờ duyệt); 10 test.
- SE-02, SE-03, SE-04: kỳ vọng status thuộc `[401, 403]`, không có `discount_amount`; SE-01 giữ 401.
- SE-05 thay bằng token rỗng sau `Bearer` (chỉ đăng ký user mới), kỳ vọng `[401, 403]`; nguồn FR-02, FR-09 C4, SEC-02.

## AI-050

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 13:23 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 5 (Schema), FR-09

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt vào `ai_generated/FR09/04_security.md` (đã duyệt 13:23). Đọc `01_analysis.md` → `04_security.md` đã duyệt và khuôn `FR01/05_schema.md`; ghi `ai_generated/FR09/05_schema.md`. Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR09/05_schema.md` (chờ duyệt); `04_security.md` đã duyệt.
- Schema `APPLY_200`: object, `required` `discount_amount`, `final_amount` kiểu `number`; không dùng `additionalProperties: false` (spec 5.1 chỉ nói "chứa"); body lỗi không đặt schema (GAP-10).
- 5 test SC-01 → SC-05: thành công có `Content-Type` JSON (`SAVE10`), đúng `APPLY_200` (`BIGBUY`); lỗi C3 là JSON và không kèm giá trị giảm, lỗi 401 thiếu token là JSON, mã không tồn tại (`[400, 404]`) là JSON.

## AI-051

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 13:30 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 5 (Schema), FR-09

### Prompt

````text
Sửa: ghi chú quota mục 3 thêm cặp SC-02 ~ D-08 (cùng request BIGBUY 500000). Khi gộp ở giai đoạn 6, assertion schema APPLY_200 của SC-02 thêm vào D-08 (D-08 đã kiểm giá trị 50000 / 450000).
````

### Hành động công cụ

Sửa ghi chú quota mục 3 của `ai_generated/FR09/05_schema.md`; ghi phản hồi nguyên văn và thay đổi vào mục "Phản hồi người duyệt". Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR09/05_schema.md` (vẫn chờ duyệt); 5 test không đổi.
- Ghi chú gộp: thêm cặp SC-02 ~ D-08 (cùng request `BIGBUY` 500 000); khi gộp, assertion `APPLY_200` của SC-02 thêm vào D-08.

## AI-052

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 13:31 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 6 (Tổng hợp), FR-09

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt vào `ai_generated/FR09/05_schema.md` (đã duyệt 13:31). Đọc bảng test của `02_domain.md` → `05_schema.md` đã duyệt và khuôn `FR01/06_summary.md`; gộp, đánh ID và ghi `ai_generated/FR09/06_summary.md` bằng script (kiểm mỗi hàng đủ 13 cột). Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR09/06_summary.md` (chờ duyệt); `05_schema.md` đã duyệt.
- 39 test TC-FR09-001 → 039: Domain 16 (001 → 016), State 11 (017 → 027), Security 10 (028 → 037), Schema 2 (038 → 039).
- Gộp 5 cặp cùng request: SC-01 → D-01, SC-02 → D-08 (thêm `APPLY_200`, theo phản hồi giai đoạn 5), SC-04 → SE-01 (thêm `Content-Type`); D-05 → SC-03, D-09 → SC-05 (SC bao trùm).
- Quota Schema thiếu 3 (assertion schema vẫn nằm trong TC-FR09-001, 007, 028 nhưng đếm ở Domain / Security); không sinh thêm test để đủ số.

## AI-053

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 13:34 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 6 (Tổng hợp), FR-09

### Prompt

````text
Sửa:
1. Quy ước "Test C5 phụ thuộc DG-04": thêm TC-FR09-033 (SE-06, có bước xác nhận lượt của A đã ghi) và TC-FR09-034 (SE-07, chạy ngay sau 033). Ghi rõ: 033 tiền điều kiện không đạt → 034 cũng "tiền điều kiện không đạt".
2. Mục 2, nguyên tắc gộp: sửa thành "gộp khi hai test gửi cùng request, hoặc cùng phân vùng và cùng tiền điều kiện chỉ khác giá trị đại diện (D-09 → TC-FR09-039)".
````

### Hành động công cụ

Sửa `ai_generated/FR09/06_summary.md` (mục 0 và mục 2) bằng script; ghi phản hồi nguyên văn và thay đổi vào mục "Phản hồi người duyệt". Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR09/06_summary.md` (vẫn chờ duyệt); 39 test không đổi.
- Test phụ thuộc DG-04: thêm TC-FR09-033, 034; 033 "tiền điều kiện không đạt" thì 034 cũng vậy.
- Nguyên tắc gộp: cùng request, hoặc cùng phân vùng và cùng tiền điều kiện chỉ khác giá trị đại diện (D-09 → TC-FR09-039).

## AI-054

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 13:39 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 6 (Tổng hợp), FR-09

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt vào mục "Phản hồi người duyệt" của `ai_generated/FR09/06_summary.md` và đổi trạng thái thành đã duyệt. Không sinh giai đoạn mới (giai đoạn 7 chỉ chạy khi có file audited và lệnh `export`). Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR09/06_summary.md` đã duyệt (2026-12-08 13:39); 39 test TC-FR09-001 → TC-FR09-039.
- Giai đoạn 1 → 6 của FR-09 hoàn tất; chờ người dùng audit vào `hw06/testcases/audited/FR09_audited.md` rồi gọi `/api-test-generator export FR-09`.

## AI-055

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 13:46 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 7 (Export), FR-09

### Prompt

````text
/api-test-generator export FR-09
````

### Hành động công cụ

Đọc `hw06/testcases/audited/FR09_audited.md` (39 test AI có nhãn, 6 test EXT); sinh `07_items.json` bằng script tạm (mã hóa tay từ bảng audited, bản đã sửa với test INCOMPLETE); kiểm cú pháp script, tên trùng và biến dùng trước khi đặt (0 lỗi); gộp vào folder `FR-09 Apply Coupon` chỉ bằng `merge_folder.js`; so collection với bản commit (chỉ folder FR-09 đổi). Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR09/07_items.json` (130 request: 85 PRE, 45 test), `hw06/testcases/ai_generated/FR09/07_export.md`.
- Collection: `hw06/postman/collections/23120409_HW06_API_Testing.postman_collection.json`, folder `FR-09 Apply Coupon` 0 → 130 request; JSON hợp lệ; `00 Setup`, `FR-01 Register`, `FR-17 Coupon Management`, script / biến cấp collection không đổi.
- Export 45 test (32 VALID, 7 INCOMPLETE, 6 EXT); bỏ qua 0. Không dùng data file.
- Điểm đáng chú ý: TC-FR09-030 đổi ký tự cuối chữ ký theo XOR 32 trên bảng base64url (tránh chỉ đổi bit đệm); TC-FR09-025 lấy `id` coupon từ response hoặc `GET /api/coupons`; TC-FR09-034 kế thừa cờ tiền điều kiện của 033.

## AI-056

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 13:57 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 7 (Export), FR-09

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt vào mục "Phản hồi người duyệt" của `ai_generated/FR09/07_export.md` và đổi trạng thái thành đã duyệt. Không sửa collection, không chạy Newman (giai đoạn 8 chỉ chạy khi người dùng gọi `run`). Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR09/07_export.md` đã duyệt (2026-12-08 13:57); folder `FR-09 Apply Coupon` giữ 130 request (45 test, 85 PRE).
- Chờ người dùng gọi `/api-test-generator run FR-09`.

## AI-057

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 13:59 (UTC+07:00); người dùng xác nhận đã khởi động lại backend lúc 14:03 ("Đã khởi động lại")

**Loại:** Chạy test — skill api-test-generator, giai đoạn 8 (Run), FR-09

### Prompt

````text
/api-test-generator run FR-09
````

### Hành động công cụ

Kiểm backend (`GET http://localhost:3000/api/products` → 200); hỏi và chờ người dùng xác nhận reset dữ liệu; chạy `hw06/newman/run_newman.ps1 -Folder "FR-09 Apply Coupon" -Label fr09`; tóm tắt bằng `summarize_run.js`; đọc status / body response trong `results.json` để phân loại test fail. Không đọc `backend/`, không tự khởi động backend, không sửa file audited, không tạo GitHub Issue.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR09/08_run.md`; report `hw06/newman/reports/20261208-140339_fr09/` (`report.html`, `results.json`, `cli.txt`, `environment.json`); host `VINNY2707`.
- 131 request, 376 assertion (324 pass, 52 fail); theo test: 19 pass / 26 fail (19 nghi bug SUT, 1 nghi test sai — 010, 1 không kết luận DG-04 — 018, 5 tiền điều kiện không đạt — 017, 019, 027, 033, 034).
- Nhóm bug đề xuất: B9-1 công thức percent sai; B9-2 C3 dùng `>` thay vì `>=`; B9-3 không kiểm JWT (C4, SEC-02); B9-4 không kiểm kiểu / giá trị `total_amount`; 016 gộp BUG-FR01-08.

## AI-058

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 14:12 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 8 (Run), FR-09

### Prompt

````text
Phản hồi gate 08_run FR-09: chưa duyệt.
1. 08_run.md mục 2: bỏ kết luận "015 / EXT-01 chứng minh user lấy từ token (GAP-04)". 028 và 032 nhận 200 khi không có token / token rỗng, nên endpoint không đọc token; phần kiểm tra danh tính của 015, EXT-01 ghi là "không kết luận được do B9-3". Phân loại fail vẫn là B9-1.
2. Tôi sửa file audited (không phải skill sửa): TC-FR09-010 kỳ vọng [400, 404] + không 200 (nhất quán với EXT-06, GAP-10); TC-FR09-017 PRE đổi tổng 300000 → 300001 để tách C5 khỏi B9-2. Hai test đổi nhãn VALID → INCOMPLETE.
3. Sau khi tôi sửa xong: export lại folder FR-09, tôi reset backend, rồi chạy lại run FR-09 và cập nhật 08_run.
````

### Hành động công cụ

Sửa mục 2 của `ai_generated/FR09/08_run.md` (dòng 001/015/020 và 037/EXT-01/EXT-02); ghi phản hồi nguyên văn và thay đổi vào "Phản hồi người duyệt". Không sửa file audited, không export lại, không chạy Newman ở lượt này. Không đọc `backend/`.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR09/08_run.md` (chưa duyệt).
- 015, EXT-01: phần kiểm tra danh tính (GAP-04) "không kết luận được do B9-3"; phân loại fail vẫn B9-1.
- Chờ người dùng sửa `audited/FR09_audited.md` (010, 017), rồi export lại, reset backend và chạy lại.

## AI-059

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 14:15 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 7 (Export), FR-09

### Prompt

````text
Tôi đã sửa FR09_audited.md sau lần chạy 20261208-140339_fr09: TC-FR09-010 (kỳ vọng [400, 404] + không 200), TC-FR09-017 (bước chuẩn bị VIP100 tổng 300001), TC-FR09-027 (request VIP100 tổng 300001, final_amount 200001).
1. Export lại folder FR-09 theo file audited (/api-test-generator export FR-09), cập nhật 07_export.md.
2. Trong 08_run.md mục 2: bỏ kết luận "015 / EXT-01 chứng minh user lấy từ token (GAP-04)" vì 028 và 032 nhận 200 khi không có token / token rỗng; ghi phần danh tính của 015, EXT-01 là "không kết luận được do B9-3".
3. Tôi sẽ reset backend, sau đó chạy lại run FR-09 và cập nhật 08_run.
````

### Hành động công cụ

Đọc thay đổi của `audited/FR09_audited.md` (010, 017, 027; thống kê 29 VALID / 10 INCOMPLETE); sửa script sinh cho ba test đó, sinh lại `07_items.json`, so với bản trước (5 request đổi); gộp lại folder `FR-09 Apply Coupon` bằng `merge_folder.js`; so collection với bản commit. Cập nhật `07_export.md` (lần export 2). Điểm 2 đã làm ở lượt trước (AI-058). Không đọc `backend/`, không chạy Newman.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR09/07_items.json`, `07_export.md` (lần export 2, chờ duyệt); collection folder `FR-09 Apply Coupon` 130 → 130 request (85 PRE, 45 test), JSON hợp lệ, các phần khác không đổi.
- Thay đổi: 010 kỳ vọng `[400, 404]` + không 200; 017 PRE và request `VIP100` tổng 300 001; 027 request `VIP100` 300 001, `final_amount` 200 001.
- Chờ người dùng duyệt lần export 2 và reset backend trước khi chạy lại `run FR-09`.

## AI-060

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 14:18 (UTC+07:00)

**Loại:** Chạy test — skill api-test-generator, giai đoạn 8 (Run), FR-09

### Prompt

````text
Đã khởi động lại backend. Chạy lại /api-test-generator run FR-09 và cập nhật 08_run.md theo lần chạy mới (giữ lần chạy 20261208-140339_fr09 làm lượt 1 để truy vết lý do sửa 010, 017, 027).
````

### Hành động công cụ

Kiểm backend (`GET /api/products` → 200); chạy `hw06/newman/run_newman.ps1 -Folder "FR-09 Apply Coupon" -Label fr09` trên collection của lần export 2; tóm tắt bằng `summarize_run.js`; so kết quả từng test với lần chạy 1; đọc body response của 017, 027 trong `results.json`. Viết lại `08_run.md` theo lần chạy 2, thêm mục 4 giữ lần chạy 1. Không đọc `backend/`, không sửa file audited, không tạo GitHub Issue.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR09/08_run.md` (lần chạy 2, chờ duyệt); report `hw06/newman/reports/20261208-141833_fr09/`; host `VINNY2707`.
- 131 request, 379 assertion (330 pass, 49 fail); theo test 20 Pass / 25 Fail (19 nghi bug SUT, 0 nghi test sai, 2 không kết luận DG-04 — 017, 018, 4 tiền điều kiện không đạt — 019, 027, 033, 034).
- So với lần chạy 1 chỉ 010 (Fail → Pass), 017 (tiền điều kiện không đạt → không kết luận DG-04), 027 (vẫn tiền điều kiện không đạt) đổi; nhóm bug B9-1 → B9-4 và BUG-FR01-08 giữ nguyên.

## AI-061

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 14:21 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 8 (Run), FR-09

### Prompt

````text
Duyệt 08_run FR-09 (lần chạy 2, 20261208-141833_fr09). Duyệt luôn lần export 2 trong 07_export.md.
Sau đó đề xuất danh sách regression_FR09.txt theo bước 7 giai đoạn 8 (chỉ test pass và có kết luận, kèm PRE cần thiết); chưa ghi file, chờ tôi duyệt.
````

### Hành động công cụ

Ghi lượt duyệt vào `ai_generated/FR09/08_run.md` (lần chạy 2) và `07_export.md` (lần export 2). Từ `results.json` lần chạy 2, lấy test mà mọi request đều pass; loại test quan sát 012, 026; kiểm request được chọn không dùng biến do request bị loại tạo ra (0 lỗi). Ghi đề xuất vào mục "Đề xuất regression CI" của `08_run.md`. Chưa ghi `hw06/ci/regression_FR09.txt`, không sửa workflow. Không đọc `backend/`.

### Output (tóm tắt)

- `08_run.md` và `07_export.md` đã duyệt (14:21).
- Đề xuất regression FR-09: 18 test, 42 request (002, 004, 006, 008, 009, 010, 011, 013, 021, 022, 023, 024, 025, 035, 036, 038, 039, EXT-06); loại 25 test fail và 2 test quan sát (012, 026) — ý kiến không đưa vào, người dùng quyết định.
- Chờ người dùng duyệt danh sách trước khi ghi `hw06/ci/regression_FR09.txt`.

## AI-062

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 14:28 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 8 (Run), FR-09 — bước 7 (regression CI)

### Prompt

````text
Duyệt đề xuất regression FR-09. Ghi hw06/ci/regression_FR09.txt đúng nội dung đã đề xuất (không thêm 012, 026).
Sau đó chạy thử cục bộ: hw06/newman/run_newman.ps1 -ListFile (Get-ChildItem hw06/ci/regression_*.txt) -Label ci-local (tôi đã reset backend) và báo số request / assertion / fail; kỳ vọng 75 request, 0 fail.
Cập nhật CICD_Report.md §1.2 dòng FR-09 (file danh sách, 18 / 45 test, 42 request, nguồn run 20261208-141833_fr09; cột Run kiểm chứng để trống chờ run CI).
````

### Hành động công cụ

Trích khối đề xuất trong `ai_generated/FR09/08_run.md` ra `hw06/ci/regression_FR09.txt` (42 request); chạy thử `run_newman.ps1 -ListFile (Get-ChildItem hw06/ci/regression_*.txt) -Label ci-local`; cập nhật `CICD_Report.md` §1.2 dòng FR-09 và ghi lượt duyệt vào `08_run.md`. Không sửa workflow, không đọc `backend/`, không tự khởi động backend.

### Output (tóm tắt)

- File: `hw06/ci/regression_FR09.txt` (18 test, 42 request); `hw06/report/CICD_Report.md` §1.2 (FR-09: 18 / 45 test, 42 + 2 request `00 Setup`, nguồn run `20261208-141833_fr09`, cột Run kiểm chứng để trống).
- Chạy thử cục bộ `20261208-142827_ci-local` không hợp lệ: backend không phản hồi (`ECONNREFUSED 127.0.0.1:3000` từ `SETUP-01`). Chờ người dùng khởi động backend để chạy lại.

## AI-063

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 14:30 (UTC+07:00)

**Loại:** Chạy test — skill api-test-generator, giai đoạn 8 (Run), FR-09 — chạy thử bộ regression CI cục bộ

### Prompt

````text
Đã chạy, chạy thử
````

### Hành động công cụ

Kiểm backend (`GET /api/products` → 200); chạy `run_newman.ps1 -ListFile (Get-ChildItem hw06/ci/regression_*.txt) -Label ci-local`. Lần đầu bị dừng giữa chừng vì lệnh lọc output (`Select-Object -First 8`) cắt pipeline; chạy lại không lọc. Đọc bảng tổng của `cli.txt` và kiểm header `X-Student-Id` trong `results.json`. Ghi kết quả vào `08_run.md` và `CICD_Report.md` §1.2. Không đọc `backend/`, không sửa workflow.

### Output (tóm tắt)

- Report `hw06/newman/reports/20261208-143046_ci-local/`: 75 request (2 Setup + 32 FR-01 + 41 FR-09), 265 assertion, 0 fail; `X-Student-Id` có ở cả 75 request. Khớp kỳ vọng 75 request, 0 fail.
- Không dùng: `20261208-142827_ci-local` (backend không chạy), `20261208-143036_ci-local` (bị cắt giữa chừng).

## AI-064

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-08 14:40 (UTC+07:00)

**Loại:** Sửa file — kiểm chứng run GitHub #3 (FR-01 + FR-09) và ghi vào CICD_Report.

### Prompt

````text
CI run #3 đạt: https://github.com/vinny2707/eshop-sut-hw06/actions/runs/48011871711 (commit 833f9bb, Node v24.22.3): 75 request (2 Setup + 32 FR-01 + 41 FR-09, 1 PRE tự bỏ qua), 265 assertion, 0 fail.
Cập nhật CICD_Report.md §1.2:
- Dòng FR-09, cột "Run kiểm chứng": run #3 (link trên, commit 833f9bb): 75 request, 265 assertion, 0 fail (chạy chung FR-01 + FR-09).
- Dòng FR-01: thêm run #3 làm run kiểm chứng mới nhất (FR-01 vẫn pass khi thêm FR-09), giữ run #1, #2 trong ghi chú.
Không sửa §2 (2 run mẫu cuối cùng làm sau khi xong FR-17).
````

### Hành động công cụ

Sửa bảng §1.2 của `hw06/report/CICD_Report.md`: dòng FR-09 điền cột "Run kiểm chứng" bằng run #3; dòng FR-01 thay cột "Run kiểm chứng" bằng run #3, chuyển run #1 vào cột Ghi chú (run #2 đã ở đó). Số liệu run #3 lấy theo người dùng cung cấp. Không sửa §2, không sửa workflow.

### Output (tóm tắt)

- `CICD_Report.md` §1.2: FR-01 và FR-09 cùng trỏ run #3 (commit `833f9bb`, Node v24.22.3): 75 request, 265 assertion, 0 fail; FR-01 ghi chú giữ run #1 (Node 26) và run #2 (Node 24, action v7).

## AI-065

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-08 14:42 (UTC+07:00)

**Loại:** Sửa file — AI Audit Report, thêm mục audit cho phase FR-09 (sinh test, export, run, regression CI).

### Prompt

````text
điền audit log cho phase Fr09 này
````

### Hành động công cụ

Đọc định dạng `hw06/report/ai/AI_Audit_Report.md` (ART-001 → ART-010), các mục AI-042 → AI-064 của prompt log, thống kê và nhóm lỗi trong `audited/FR09_audited.md`, `07_export.md`, `08_run.md` của FR-09. Thêm 4 mục ART vào bảng mục 3 và cập nhật bảng tổng kết mục 4. Không đọc `backend/`.

### Output (tóm tắt)

- `AI_Audit_Report.md` mục 3: ART-011 (giai đoạn 1–6 FR-09, INCOMPLETE — 10/39 test phải sửa), ART-012 (export FR-09 2 lần, VALID), ART-013 (run FR-09 2 lần, INCOMPLETE — kết luận GAP-04 của 015 / EXT-01 không có căn cứ khi B9-3; bỏ sót 027), ART-014 (regression CI FR-09, VALID).
- Mục 4: 14 artifact — 6 VALID (42.9 %), 0 INVALID, 8 INCOMPLETE (57.1 %); test case FR-09: 39 (29 VALID 74 %, 10 INCOMPLETE 26 %), tổng FR-01 + FR-09: 89 (56 VALID, 33 INCOMPLETE).

## AI-066

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-08 14:47 (UTC+07:00)

**Loại:** Sửa file — AI Audit Report, chỉnh câu chữ ART-013.

### Prompt

````text
trong art 13 thì nên sửa thành SV phát hiện thêm 027 khi rà lại 017, sửa 010, 017, 027 trong file audited, …
````

### Hành động công cụ

Sửa cột "Bản SV sửa" của ART-013 trong `hw06/report/ai/AI_Audit_Report.md`. Không đổi verdict, không đổi bảng tổng kết.

### Output (tóm tắt)

- ART-013: "SV tự phát hiện 027 khi xét 017" → "SV phát hiện thêm 027 khi rà lại 017"; phần còn lại giữ nguyên.

## AI-067

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 17:14 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 1 (Phân tích), FR-17

### Prompt

````text
/api-test-generator POST /api/admin/coupons, DELETE /api/admin/coupons/:id, GET /api/coupons FR-17
````

### Hành động công cụ

Đọc `api_specification.md` mục 1.1, 1.2, 5.1, 5.2, 6, 6.4 và `README.md` mục 1, FR-09, FR-12, FR-17, mục 9 SEC-01→07; đọc GAP-02, GAP-03 ở báo cáo chính mục 2.3 và các ID GAP / DG / OPEN đã dùng ở FR-01, FR-09 để đánh số tiếp. Ghi `ai_generated/FR17/01_analysis.md`. Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR17/01_analysis.md` (chờ duyệt); 3 endpoint E1 `POST /api/admin/coupons`, E2 `DELETE /api/admin/coupons/:id`, E3 `GET /api/coupons`.
- GAP dùng lại: GAP-02 (E3 "Dành cho Admin" ngoài `/api/admin`), GAP-03 (không có Sửa). GAP mới: GAP-12 (không mô tả response / mã lỗi; thành công `[200, 201]`, `[200, 204]`, 200), GAP-13 (đường dẫn README `/api/coupons` vs spec `/api/admin/coupons`), GAP-14 (ràng buộc trường chỉ có ở README).
- Diễn giải DG-07 → DG-12 (bắt buộc, enum `type`, định dạng ngày, `max_uses_per_user` nguyên, field thừa, cấu trúc E3); điểm mở OPEN-08 → OPEN-12 (`percent` > 100, hoa thường của `code`, ngày quá khứ, xóa mềm / hẳn, SQLi không phá hủy trên DELETE).
- Chiến lược dữ liệu: không xóa mã mẫu FR-09; `code` sinh động; `id` lấy từ response E1 hoặc E3; kiểm tác dụng qua apply-coupon chỉ với mã `fixed` (tránh B9-1, B9-3). Phân bổ dự kiến E1 ≈ 20, E2 ≈ 8, E3 ≈ 7.

## AI-068

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 17:21 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 1 (Phân tích), FR-17

### Prompt

````text
Phản hồi gate 01_analysis FR-17: chưa duyệt, sửa 3 điểm:
1. Spec 6.4 ví dụ expired_at "2025-01-31" đã quá hạn. Ghi rõ trong chiến lược dữ liệu: body cơ sở của E1 dùng expired_at tương lai (2099-12-31); ngày quá khứ chỉ dùng trong test OPEN-10. Test nào tạo mã rồi kiểm qua apply-coupon phải dùng ngày tương lai, nếu không C2 làm fail giả.
2. Test sai quyền trên E2 (token user, không token, token sai): chỉ được nhắm vào coupon tự tạo trong PRE, không bao giờ dùng id của mã mẫu — BUG-FR01-07 (API admin nhận token user) có thể lặp lại ở /api/admin/coupons và xóa mã mẫu, làm hỏng FR-09 và CI. Nếu E2 sai quyền trả 2xx, kiểm thêm coupon đó còn hay đã bị xóa (qua E3 hoặc apply-coupon) để ghi mức ảnh hưởng. Tương tự, E1 sai quyền trả 2xx thì kiểm coupon có thật sự được tạo không.
3. Ghi chú miền giá trị: discount_value chọn cụ thể -1, 0 (không hợp lệ) và 1 (hợp lệ), bỏ "0,01 hoặc 1". E2 với :id không tồn tại: kỳ vọng 404 theo quy ước HTTP; nếu nhận 2xx thì ghi là lệch quy ước HTTP (README không yêu cầu), Nguồn yêu cầu không trích FR-17.
````

### Hành động công cụ

Sửa `ai_generated/FR17/01_analysis.md` (ghi chú miền giá trị, bảng mã phản hồi, chiến lược dữ liệu) bằng script; ghi phản hồi nguyên văn và thay đổi vào "Phản hồi người duyệt". Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR17/01_analysis.md` (vẫn chờ duyệt).
- Body cơ sở E1 `expired_at` = `2099-12-31`; ngày quá khứ chỉ ở OPEN-10; test kiểm qua apply-coupon bắt buộc ngày tương lai.
- Test sai quyền E2 chỉ nhắm coupon tự tạo trong PRE (không dùng `id` mã mẫu — rủi ro BUG-FR01-07); E1 / E2 sai quyền trả 2xx → kiểm sau mức ảnh hưởng.
- `discount_value` −1, 0, 1; `:id` không tồn tại 404 theo quy ước HTTP, không trích FR-17, 2xx → "lệch quy ước HTTP".

## AI-069

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 17:23 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 2 (Domain), FR-17

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt vào `ai_generated/FR17/01_analysis.md`; sinh bảng phân vùng và bảng test case Domain từ `01_analysis.md` đã duyệt, ghi `ai_generated/FR17/02_domain.md`. Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR17/02_domain.md` (chờ duyệt).
- 29 test (D-01 → D-29): E1 25, E2 3, E3 1; 3 test quan sát (D-08 `PERCENT`, D-14 percent 150 — OPEN-08, D-21 ngày quá khứ — OPEN-10).
- Body cơ sở E1 `expired_at` = `2099-12-31`, `code` sinh động; D-26 chỉ xóa coupon tự tạo trong PRE; D-27 kỳ vọng 404 theo quy ước HTTP.
- Vượt quota Domain (29 / 14), cân lại ở giai đoạn 6; biến thể `null` không tách test riêng.

## AI-070

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 17:30 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 2 (Domain), FR-17

### Prompt

````text
Chưa duyệt, sửa 1 điểm:
D-04 (code rỗng): nếu server nhận "" thì lần chạy đầu tạo coupon code "", các lần chạy sau (không reset backend, ví dụ CI) bị từ chối vì trùng mã chứ không vì rỗng → pass giả. Thêm tiền điều kiện: GET /api/coupons (token admin) → 200 và chưa có coupon nào có code = ""; nếu đã có → tiền điều kiện không đạt. Ghi lý do vào cột Tiền điều kiện.
````

### Hành động công cụ

Sửa dòng D-04 trong `ai_generated/FR17/02_domain.md` bằng script; ghi phản hồi nguyên văn và thay đổi vào "Phản hồi người duyệt". Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR17/02_domain.md` (vẫn chờ duyệt).
- D-04 thêm PRE `GET /api/coupons` (token admin) → 200 và chưa có coupon `code` = `""`; đã có → tiền điều kiện không đạt. Lý do (pass giả do trùng mã khi chạy lại không reset) ghi ở cột Tiền điều kiện.
- Số test không đổi (29).

## AI-071

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 17:32 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 3 (State / nghiệp vụ), FR-17

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt vào `ai_generated/FR17/02_domain.md`; sinh bảng test State / nghiệp vụ từ `01_analysis.md`, `02_domain.md` đã duyệt, ghi `ai_generated/FR17/03_state.md`. Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR17/03_state.md` (chờ duyệt).
- 10 test (ST-01 → ST-10), 3 quan sát (ST-03 OPEN-09, ST-08 và ST-09 OPEN-11): trùng `code` mã mẫu / mã vừa tạo (có kiểm mã gốc không bị ghi đè), mã mới có trong E3, áp dụng được, ngưỡng được lưu; mã đã xóa không áp được, xóa lần 2, xóa không ảnh hưởng mã khác.
- Kiểm tác dụng qua apply-coupon chỉ dùng mã `fixed`, ngày `2099-12-31`; không đụng `id` mã mẫu. ST-01 gửi `code` `SAVE10` với body trùng thuộc tính mã mẫu.
- Vượt quota State (10 / 6), cân lại ở giai đoạn 6.

## AI-072

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 20:36 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 3 (State / nghiệp vụ), FR-17

### Prompt

````text
Sửa:
1. ST-06: thêm [kiểm tra sau] trên cùng {{st06Code}}: POST /api/apply-coupon (userToken) body {"code": "{{st06Code}}", "total_amount": 60000, "user_id": {{userId}}} → 200, discount_amount = 10000, final_amount = 50000. Lý do: đối chứng dương, phân biệt "ngưỡng được lưu" với "mã vừa tạo không áp được vì lý do khác"; lần bị từ chối ở 49 999 không tính lượt dùng.
2. Bảng quota: đếm theo endpoint chính, mỗi test một lần: E1 5 (ST-01, 02, 03, 05, 06), E2 3 (ST-07, 09, 10), E3 2 (ST-04, 08).
Ghi thay đổi vào Phản hồi người duyệt. Số test giữ 10.
````

### Hành động công cụ

Sửa dòng ST-06 và bảng quota trong `ai_generated/FR17/03_state.md` bằng script; ghi phản hồi nguyên văn và thay đổi vào "Phản hồi người duyệt". Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR17/03_state.md` (vẫn chờ duyệt).
- ST-06 thêm [kiểm tra sau] apply-coupon `{{st06Code}}` tổng 60 000 → 200, giảm 10 000, còn 50 000 (đối chứng dương).
- Quota theo endpoint chính: E1 5, E2 3, E3 2. Số test giữ 10.

## AI-073

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 20:38 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 4 (Security), FR-17

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt vào `ai_generated/FR17/03_state.md`; đọc lại bảng SEC-01 → SEC-07, FR-12, FR-17 trong `README.md`; sinh bảng áp dụng SEC và bảng test Security, ghi `ai_generated/FR17/04_security.md`. Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR17/04_security.md` (chờ duyệt).
- 12 test (SE-01 → SE-12): thiếu token E1 / E2 / E3, token role user E1 / E2 / E3 (SEC-03, GAP-02), token rác E1, `alg: none` tự gán `role = admin` E1 / E2, SQLi `code` (E1) và `:id` không phá hủy chỉ chạm coupon tự tạo (E2, OPEN-12), field thừa `is_active: 0` (DG-11).
- Test sai quyền có bước kiểm sau (E1 qua E3, E2 qua apply-coupon) để ghi mức ảnh hưởng; E2 chỉ nhắm coupon tự tạo.
- SEC áp dụng: SEC-02, SEC-03, SEC-05; SEC-04 không kiểm qua API; vượt quota Security (12 / 10).

## AI-074

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 20:45 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 4 (Security), FR-17

### Prompt

````text
Sửa: 
1. SE-11: kỳ vọng status đổi thành [200, 204, 400, 404], không 5xx, body không có lỗi SQL. Lý do: backend có thể parseInt(":id") → "N OR id=M" thành N, xóa B (mục tiêu hợp lệ) và trả 2xx — đó là parse lỏng, không phải SQLi. Nếu 2xx: ghi chú quan sát (parse lỏng), không kết luận bug. Kết luận SEC-05 chỉ dựa vào [kiểm tra sau] coupon A còn áp được.
2. SE-12: thêm [kiểm tra sau] GET /api/coupons (token admin): phần tử code = {{se12Code}}, nếu có trường is_active thì ≠ 0; không có trường → ghi "không quan sát được" (giả định DG-12). Lý do: nếu apply-coupon không kiểm is_active thì chỉ kiểm qua apply-coupon sẽ pass giả.
Ghi thay đổi vào Phản hồi người duyệt. Số test giữ 12.
````

### Hành động công cụ

Sửa dòng SE-11, SE-12 trong `ai_generated/FR17/04_security.md` bằng script; ghi phản hồi nguyên văn và thay đổi vào "Phản hồi người duyệt". Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR17/04_security.md` (vẫn chờ duyệt).
- SE-11: status `[200, 204, 400, 404]`, 2xx → quan sát "parse lỏng"; kết luận SEC-05 chỉ dựa vào coupon A còn áp được.
- SE-12: thêm kiểm sau qua `GET /api/coupons` — `is_active` ≠ 0 nếu có trường, không có → "không quan sát được".
- Số test giữ 12.

## AI-075

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 20:49 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 5 (Schema), FR-17

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt vào `ai_generated/FR17/04_security.md`; đọc lại spec 5.2, 6.4; sinh bảng schema mong đợi, JSON Schema `COUPON` / `COUPON_LIST` và bảng test Schema, ghi `ai_generated/FR17/05_schema.md`. Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR17/05_schema.md` (chờ duyệt).
- 5 test (SC-01 → SC-05): E1 tạo thành công là JSON (không assert field — GAP-12), E3 khớp `COUPON_LIST` (giả định DG-12, chỉ `code` bắt buộc), giá trị khứ hồi E1 → E3, E2 xóa thành công (200 JSON / 204 rỗng), E1 lỗi 400 là JSON và không lộ stack trace / lỗi CSDL.
- Đúng quota Schema (5 / 5); đề xuất gộp ở giai đoạn 6: SC-01 ~ D-02, SC-03 ~ ST-04, SC-04 ~ D-26, SC-05 ~ D-22.

## AI-076

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 21:00 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 5 (Schema), FR-17

### Prompt

````text
Sửa: 
SC-02: mọi phần tử chỉ kiểm có `code` kiểu string; kiểm đủ schema COUPON (type enum, kiểu số) chỉ cho phần tử có code thuộc 4 mã mẫu SAVE10, BIGBUY, VIP100, EXPIRED. Lý do: test Domain/Security (D-08 PERCENT, type sai, max_uses_per_user 1.5, discount_value chuỗi…) có thể để lại coupon giá trị lạ trong CSDL nếu server nhận nhầm — dữ liệu này còn qua các lần chạy không reset backend, làm SC-02 fail vì dữ liệu rác chứ không vì schema E3; lỗi đó đã được test Domain bắt. Mã mẫu không test nào sửa nên là mẫu ổn định. Cập nhật mô tả COUPON_LIST ở mục 1 cho khớp.
Ghi thay đổi vào Phản hồi người duyệt. Số test giữ 5.
````

### Hành động công cụ

Sửa dòng SC-02 và mô tả / JSON Schema `COUPON_LIST` ở mục 1 của `ai_generated/FR17/05_schema.md` bằng script; ghi phản hồi nguyên văn và thay đổi vào "Phản hồi người duyệt". Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR17/05_schema.md` (vẫn chờ duyệt).
- SC-02: mọi phần tử chỉ kiểm `code` string; đủ `COUPON` chỉ cho 4 mã mẫu (tránh fail do dữ liệu rác từ test khác).
- `COUPON_LIST` ở mục 1 cập nhật cho khớp. Số test giữ 5.

## AI-077

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 21:04 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 6 (Tổng hợp), FR-17

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt vào `ai_generated/FR17/05_schema.md`; gộp bảng test của `02_domain.md` → `05_schema.md` (đã duyệt) bằng script, loại trùng, đánh ID chính thức, ghi `ai_generated/FR17/06_summary.md`. Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR17/06_summary.md` (chờ duyệt).
- 56 test tạm → 51 test chính thức TC-FR17-001 → 051: Domain 26, State 9, Security 12, Schema 4; theo endpoint E1 36, E2 10, E3 5; 6 test quan sát.
- Gộp 5: SC-01 → D-02 (thêm assertion `Content-Type`), D-22 → SC-05, D-26 → SC-04, D-29 → SC-02, ST-04 → SC-03.
- Vượt quota tổng (51 / 35), lý do ghi ở mục 3; ứng viên bỏ khi audit là các test quan sát.

## AI-078

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 21:26 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 6 (Tổng hợp), FR-17

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt vào mục "Phản hồi người duyệt" của `ai_generated/FR17/06_summary.md` và đổi trạng thái thành đã duyệt. Không sinh giai đoạn mới (giai đoạn 7 chỉ chạy khi có file audited và lệnh `export`). Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR17/06_summary.md` đã duyệt (2026-12-08 21:26); 51 test TC-FR17-001 → TC-FR17-051.
- Giai đoạn 1 → 6 của FR-17 hoàn tất; chờ người dùng audit vào `hw06/testcases/audited/FR17_audited.md` rồi gọi `/api-test-generator export FR-17`.

## AI-079

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 21:53 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 7 (Export), FR-17

### Prompt

````text
/api-test-generator export FR-17
````

### Hành động công cụ

Đọc `hw06/testcases/audited/FR17_audited.md` (51 test AI có nhãn, 6 test EXT); so bảng audited với `06_summary.md` (không có thay đổi nội dung ngoài nhãn); sinh `07_items.json` bằng script tạm (mã hóa tay từ bảng audited); kiểm cú pháp script và tên trùng (0 lỗi); gộp vào folder `FR-17 Coupon Management` chỉ bằng `merge_folder.js`; so collection với bản commit (chỉ folder FR-17 đổi). Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR17/07_export.md` (chờ duyệt), `hw06/testcases/ai_generated/FR17/07_items.json`; collection `hw06/postman/collections/23120409_HW06_API_Testing.postman_collection.json`, folder `FR-17 Coupon Management`.
- merge_folder.js: before 0 → after 105 (PRE 31, TC 74 = 57 request test + 17 `[kiểm tra sau]`); JSON hợp lệ.
- Export 57 / 57 test (46 VALID, 5 INCOMPLETE bản đã sửa, 6 EXT); 0 test bỏ qua; không data file.

## AI-080

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 22:05 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 7 (Export), FR-17

### Prompt

````text
Sửa:
1. TC-FR17-047 [kiểm tra sau] apply-coupon: đổi tên assertion thành "TC-FR17-047 mã vẫn áp được: apply-coupon status 200 (không 200 → field thừa is_active ghi đè trạng thái)" — bản hiện tại chép từ test E2 ("coupon bị xóa thật") sai nghĩa. Sửa ở 07_items.json, collection (chạy lại merge) và bảng ánh xạ.
2. Bảng ánh xạ 07_export.md: các ô có phần tên động bị cụt (008, 014, 021, 029, 033, 034 "status "/"mã đã xóa "; 048 "mã mẫu ;"; 049 "; ;"). Ghi mô tả đầy đủ, ví dụ "quan sát: status (ghi lúc chạy)", "mã mẫu có trong danh sách khớp schema COUPON", "type = fixed; discount_value = 10000; min_order_amount = 0; max_uses_per_user = 1 (field vắng → không quan sát được)".
Ghi thay đổi vào Phản hồi người duyệt.
````

### Hành động công cụ

Sửa script sinh (thêm tham số tên assertion cho bước kiểm sau apply-coupon), sinh lại `ai_generated/FR17/07_items.json`, chạy lại `merge_folder.js` cho folder `FR-17 Coupon Management`, so với lần export trước (chỉ 1 request đổi); sửa bảng ánh xạ và ghi phản hồi trong `ai_generated/FR17/07_export.md`. Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- `07_items.json` + collection: assertion của `TC-FR17-047 [kiểm tra sau] coupon còn, áp dụng được` đổi thành "mã vẫn áp được … field thừa is_active ghi đè trạng thái"; merge `before 105 -> after 105 (PRE: 31, TC: 74)`, JSON hợp lệ.
- `07_export.md` (vẫn chờ duyệt): ô ánh xạ 008, 014, 021, 029, 033, 034, 047, 048, 049 ghi đầy đủ; rà thêm, bổ sung assertion quan sát của 046, EXT-03.

## AI-081

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 22:07 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 7 (Export), FR-17

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt vào mục "Phản hồi người duyệt" của `ai_generated/FR17/07_export.md` và đổi trạng thái thành đã duyệt. Không chạy Newman (giai đoạn 8 chỉ chạy khi có lệnh `run`). Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR17/07_export.md` đã duyệt (2026-12-08 22:07); folder `FR-17 Coupon Management` 105 request (57 test).
- Chờ người dùng gọi `/api-test-generator run FR-17`.

## AI-082

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 22:10 (UTC+07:00); người dùng xác nhận đã khởi động lại backend lúc 22:11 ("Đã khởi động lại")

**Loại:** Chạy test — skill api-test-generator, giai đoạn 8 (Run), FR-17

### Prompt

````text
/api-test-generator run FR-17
````

### Hành động công cụ

Kiểm backend (`GET http://localhost:3000/api/products` → 200); hỏi và chờ người dùng xác nhận reset dữ liệu; chạy `hw06/newman/run_newman.ps1 -Folder "FR-17 Coupon Management" -Label fr17`; tóm tắt bằng `summarize_run.js`; đọc `results.json` (status, body response, header gửi đi) và `environment.json` (chỉ tên trường trong payload `userToken`) để phân loại fail. Không đọc `backend/`, không sửa file audited hay collection.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR17/08_run.md` (chờ duyệt); report `hw06/newman/reports/20261208-221109_fr17/` (`report.html`, `results.json`, `cli.txt`, `environment.json`); host `VINNY2707`.
- 95 request, 346 assertion (300 pass, 46 fail); theo test: 24 pass / 33 fail (30 nghi bug SUT, 2 nghi test sai — 039, 042, 1 fail do dữ liệu test khác — 048); EXT-05 pass nhưng không kết luận.
- Nhóm bug đề xuất: B17-1 E1 không kiểm ràng buộc trường (21 test); B17-2 trùng `code` trả 500 lộ lỗi SQLite; B17-3 API coupon nhận token role user (tạo / xóa thật, cùng gốc BUG-FR01-07); B17-4 E2 không kiểm `id` (lệch quy ước HTTP); 024 gộp BUG-FR01-08, EXT-06 (500 HTML) đề xuất gộp.
- Lỗi script export: 039, 042, EXT-05 đọc token qua `pm.collectionVariables` thay vì `pm.environment` → đề xuất sửa `07_items.json`, export lại.

## AI-083

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 22:24 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 7 (Export), FR-17

### Prompt

````text
Không duyệt 08_run lượt 1. Sửa rồi export lại:
1. 039, 042, EXT-05: script dựng token đọc pm.environment.get('userToken') / pm.environment.get('adminToken') (00 Setup lưu bằng pm.environment.set; đọc collectionVariables ra rỗng → EXT-05 gửi "Bearer ..B", 039/042 tiền điều kiện không đạt giả). Sửa thông báo lỗi PRE của 039/042: tách "không đọc được userToken" với "payload không có role".
2. 048: bỏ assertion "mọi phần tử có code kiểu string"; thay bằng "mọi phần tử là object" + giữ schema COUPON cho 4 mã mẫu + có SAVE10. Lý do: E1 nhận body thiếu code (B17-1) nên 003 tạo phần tử code = null trong cùng lần chạy → 048 fail theo B17-1, không phản ánh cấu trúc E3, và sẽ fail mọi lần chạy CI. Cập nhật mục JSON Schema / COUPON_LIST trong 07_export.md cho khớp.
Ghi vào Phản hồi người duyệt của 08_run và 07_export. Sau khi export lại, chờ tôi khởi động lại backend rồi chạy lượt 2 cả folder FR-17.
````

### Hành động công cụ

Sửa script sinh (đọc token từ environment, tách lý do không dựng được token, thêm cờ tiền điều kiện cho EXT-05, đổi `COUPON_LIST` của 048); kiểm script dựng token bằng dữ liệu giả; sinh lại `ai_generated/FR17/07_items.json`; chạy `merge_folder.js` cho folder `FR-17 Coupon Management`; so với lần export 1; cập nhật `07_export.md` và ghi phản hồi vào `07_export.md`, `08_run.md`. Không chạy Newman, không đọc `backend/`, không sửa file audited.

### Output (tóm tắt)

- Lần export 2: `before 105 -> after 105 (PRE: 31, TC: 74)`, JSON hợp lệ; 5 request đổi (039, 042, 048, EXT-05 và bước kiểm sau của EXT-05).
- `07_export.md`: cách dựng token, schema 048, bảng ánh xạ, phản hồi "Lần export 2"; ghi chú 048 và EXT-05 nay lệch so với `audited/FR17_audited.md` (người dùng quyết cập nhật).
- `08_run.md`: lượt 1 không duyệt; chờ người dùng khởi động lại backend để chạy lượt 2.

## AI-084

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 22:27 (UTC+07:00)

**Loại:** Chạy test — skill api-test-generator, giai đoạn 8 (Run), FR-17

### Prompt

````text
Đã khởi động lại
````

### Hành động công cụ

Kiểm backend (`GET http://localhost:3000/api/products` → 200); chạy `hw06/newman/run_newman.ps1 -Folder "FR-17 Coupon Management" -Label fr17` (lượt 2, sau lần export 2); tóm tắt bằng `summarize_run.js`; so kết quả theo request với lần chạy 1; đọc `results.json` (header gửi đi của 039, 042, EXT-05, body response) để xác nhận token xấu dựng đúng. Không đọc `backend/`, không sửa file audited hay collection.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR17/08_run.md` (lần chạy 2, chờ duyệt; lần chạy 1 chuyển xuống mục 4); report `hw06/newman/reports/20261208-222738_fr17/`; host `VINNY2707`.
- 97 request, 357 assertion (314 pass, 43 fail); theo test: 27 pass / 30 fail, cả 30 nghi bug SUT (B17-1: 21, B17-2: 2, B17-3: 3, B17-4: 2, BUG-FR01-08: 2); 0 nghi test sai.
- So với lần chạy 1: 039, 042 (403, token `alg: none` bị từ chối) và 048 chuyển Pass; EXT-05 gửi đúng token admin sửa chữ ký → 403. Các test khác không đổi.

## AI-085

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 22:30 (UTC+07:00)

**Loại:** Sửa file — skill api-test-generator, giai đoạn 8 (Run), FR-17

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi lượt duyệt lần chạy 2 vào `ai_generated/FR17/08_run.md`; theo bước 7 giai đoạn 8, đọc `results.json` của lần chạy 2 để chọn test mà mọi request pass (bỏ test quan sát), lấy nguyên văn tên request theo thứ tự collection, kiểm request được chọn không dùng biến do request bị loại tạo ra (0 phụ thuộc chéo); ghi đề xuất vào mục "Đề xuất regression CI". Chưa ghi `hw06/ci/regression_FR17.txt`. Không đọc `backend/`, không gọi API.

### Output (tóm tắt)

- File: `hw06/testcases/ai_generated/FR17/08_run.md` (lần chạy 2 đã duyệt 22:30; đề xuất regression chờ duyệt).
- Đề xuất `regression_FR17.txt`: 21 test, 52 request (45 thực chạy, 7 bước lấy id dự phòng tự bỏ qua; 164 assertion, 0 fail ở lần chạy 2); loại 30 test fail (B17-1 → B17-4, BUG-FR01-08) và 6 test quan sát (008, 014, 021, 029, 033, 034).

## AI-086

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`), skill api-test-generator

**Time:** 2026-12-08 22:32 (UTC+07:00)

**Loại:** Tạo file — skill api-test-generator, giai đoạn 8 (Run), FR-17

### Prompt

````text
Duyệt
````

### Hành động công cụ

Ghi `hw06/ci/regression_FR17.txt` đúng nguyên văn đề xuất đã duyệt; kiểm mọi tên request trong file có trong folder `FR-17 Coupon Management` của collection; ghi lượt duyệt vào `ai_generated/FR17/08_run.md`. Không sửa workflow, không chạy Newman, không đọc `backend/`.

### Output (tóm tắt)

- File: `hw06/ci/regression_FR17.txt` (21 test, 52 request; 8 dòng chú thích); 52/52 tên request khớp collection.
- `08_run.md`: đề xuất regression CI đã duyệt (2026-12-08 22:32). Chưa chạy thử cục bộ.

## AI-087

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-08 22:53 (UTC+07:00)

**Loại:** Chạy test — chạy thử cục bộ bộ regression CI (FR-01, FR-09, FR-17).

### Prompt

````text
đã khởi đông lại backend hãy chạy thử cục bộ
````

### Hành động công cụ

Kiểm backend (`GET /api/products` → 200); chạy `hw06/newman/run_newman.ps1 -ListFile <hw06/ci/regression_*.txt sắp theo tên> -Label ci-local`, đúng lệnh workflow CI dùng; đọc `results.json` và `cli.txt`. Không sửa file, không đọc `backend/`.

### Output (tóm tắt)

- Report: `hw06/newman/reports/20261208-225414_ci-local/` (host VINNY2707).
- 120 request (2 Setup + 32 FR-01 + 41 FR-09 + 45 FR-17; 7 bước lấy `id` dự phòng FR-17 tự bỏ qua), 429 assertion, 0 fail, exit 0.

## AI-088

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-08 23:00 (UTC+07:00)

**Loại:** Sửa file — AI Audit Report, thêm mục audit cho phase FR-17 (sinh test, export, run, regression CI).

### Prompt

````text
điền ai-audit cho fr17 đi bạn
````

### Hành động công cụ

Đọc `hw06/report/ai/AI_Audit_Report.md` (ART-001 → ART-014), các mục AI-067 → AI-087 của prompt log, thống kê, nhóm lỗi và EXT trong `audited/FR17_audited.md`, phản hồi người duyệt trong `07_export.md`, `08_run.md` của FR-17, bảng bug FR-17 trong `Bug_Report.md`. Thêm 4 mục ART vào bảng mục 3 và cập nhật bảng tổng kết mục 4. Không đọc `backend/`.

### Output (tóm tắt)

- `AI_Audit_Report.md` mục 3: ART-015 (giai đoạn 1–6 FR-17, INCOMPLETE — 5/51 test phải sửa, bỏ sót 6 EXT), ART-016 (export FR-17 2 lần, INCOMPLETE — script đọc token sai scope ở 039, 042, EXT-05), ART-017 (run FR-17 2 lần, VALID — AI tự chỉ ra lỗi export và 048 ở lần chạy 1), ART-018 (regression CI FR-17 + chạy thử cục bộ 120 request, 0 fail, VALID).
- Mục 4: 18 artifact — 8 VALID (44.4 %), 0 INVALID, 10 INCOMPLETE (55.6 %); test case FR-17: 51 (46 VALID 90 %, 5 INCOMPLETE 10 %); tổng 3 FR: 140 (102 VALID, 38 INCOMPLETE).

## AI-089

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-08 23:05 (UTC+07:00)

**Loại:** Sửa file — AI Audit Report, chỉnh ART-016 và ART-018.

### Prompt

````text
Sửa AI_Audit_Report ART-016, ART-018:
1. ART-016 lỗi (2): tên assertion kiểm sau của 047 sai nghĩa — chép từ test E2 ("không 200 → coupon bị xóa thật") trong khi 047 không xóa gì; không phải "không nói rõ fail nghĩa là gì".
2. ART-016 cột sửa: SV (AI-083) chỉ yêu cầu đọc pm.environment.get và tách thông báo "không đọc được userToken" / "payload không có role"; cờ ext05_pre_ok là AI tự thêm — ghi lại đúng ai làm gì.
3. ART-018: thay câu "Run GitHub Actions cho FR-17 do SV chạy sau khi commit" bằng kết quả: run #10 (https://github.com/vinny2707/eshop-sut-hw06/actions/runs/48099743635, commit 0a3ff36): 120 request, 429 assertion, 0 fail, khớp lần chạy cục bộ.
````

### Hành động công cụ

Đối chiếu phản hồi lượt 1 trong `ai_generated/FR17/07_export.md` (047 "chép từ test E2 … sai nghĩa") và phản hồi lượt 1 trong `08_run.md` (không yêu cầu cờ cho EXT-05); sửa 3 chỗ trong `hw06/report/ai/AI_Audit_Report.md`. Không đổi verdict, không đổi bảng tổng kết.

### Output (tóm tắt)

- ART-016 cột Lý do, lỗi (2): tên assertion 047 sai nghĩa, chép từ test E2 ("không 200 → coupon bị xóa thật").
- ART-016 cột Bản SV sửa: SV yêu cầu `pm.environment.get`, tách 2 thông báo (039, 042) và nới 048; AI tự thêm cờ `ext05_pre_ok`.
- ART-018 cột Bản SV sửa: run GitHub #10 (commit `0a3ff36`): 120 request, 429 assertion, 0 fail, khớp lần chạy cục bộ (số liệu do SV cung cấp).

## AI-090

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-09 02:12 (UTC+07:00)

**Loại:** Tạo file — chuyển `api_specification.md` sang OpenAPI 3.0 YAML (8 endpoint HW06).

### Prompt

````text
Chuyển api_specification.md sang OpenAPI 3.0 YAML, ghi vào hw06/openapi/eshop_hw06.openapi.yaml, chỉ gồm các endpoint bài HW06 dùng: POST /api/register, POST /api/login, POST /api/apply-coupon, POST /api/admin/coupons, DELETE /api/admin/coupons/{id}, GET /api/coupons, GET /api/admin/users, DELETE /api/admin/users/{id}.
Quy tắc:
1. Chỉ mô tả những gì api_specification.md ghi; không tự đặt schema body lỗi. Response lỗi chỉ ghi mã + description, không có schema.
2. Chỗ lấy từ README hoặc quy ước HTTP (mã lỗi, ràng buộc trường FR-01/FR-09/FR-17, enum type percent/fixed, minimum…) ghi nguồn trong description kèm ID GAP/DG ở báo cáo chính mục 2.3 (GAP-01 → GAP-14, DG-04 → DG-12). Không ghi ràng buộc nào không có nguồn.
3. securitySchemes bearerAuth (JWT); gắn security theo spec; apply-coupon theo GAP-09, GET /api/coupons theo GAP-02.
4. Mỗi response thành công có `example` lấy từ ví dụ trong spec (để Postman tạo mock server); không có ví dụ trong spec thì không bịa — ghi rõ "spec không có ví dụ".
5. servers: http://localhost:3000. info.version ghi theo commit SUT 85af3ba.
6. Không đọc backend/.
7. Lint bằng `npx @redocly/cli lint hw06/openapi/eshop_hw06.openapi.yaml` và báo kết quả; liệt kê mọi chỗ đã dùng README / quy ước HTTP thay vì spec.
````

### Hành động công cụ

Đọc `api_specification.md` (mục 1.1, 1.2, 5.1, 5.2, 6, 6.1, 6.4), `README.md` (FR-01, FR-02, FR-09, FR-12, FR-17, FR-19, SEC), báo cáo chính mục 2.3 (GAP-01 → GAP-14) và mục 0 của `audited/FR01_audited.md`, `FR09_audited.md`, `FR17_audited.md` (DG-01 → DG-12 — không nằm ở báo cáo §2.3). Ghi `hw06/openapi/eshop_hw06.openapi.yaml`; lint bằng `npx @redocly/cli lint` (Redocly CLI 2.88.0). Lần lint đầu lỗi cú pháp YAML (2 description chứa `: ` chưa đặt trong nháy), sửa rồi lint lại. Không đọc `backend/`.

### Output (tóm tắt)

- File: `hw06/openapi/eshop_hw06.openapi.yaml` — OpenAPI 3.0.3, 8 operation, `bearerAuth` (JWT), `servers` `http://localhost:3000`, `info.version` `85af3ba`.
- Response lỗi chỉ có mã và mô tả; `example` response thành công chỉ ở `POST /api/register` (spec 1.1), các response thành công khác ghi "spec không có ví dụ"; `example` request lấy từ spec cho register, login, apply-coupon, tạo coupon.
- Lint: hợp lệ, 0 lỗi, 2 cảnh báo (`info-license` — spec không có license; `no-server-example.com` — `localhost` theo yêu cầu).

## AI-091

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-09 02:19 (UTC+07:00)

**Loại:** Sửa file — OpenAPI `hw06/openapi/eshop_hw06.openapi.yaml` (5 điểm theo phản hồi).

### Prompt

````text
Sửa hw06/openapi/eshop_hw06.openapi.yaml:
1. DELETE /api/admin/users/{id}: id đổi sang integer, nguồn spec 1.1 (register trả "id": 1) — nhất quán với /api/admin/coupons/{id}.
2. POST /api/apply-coupon: thêm required: [code, total_amount] (README FR-09 C1; DG-06); không thêm user_id (GAP-04).
3. GET /api/admin/users 403: bỏ "(GAP-07)" — nguồn là README FR-12, SEC-03, mã theo quy ước HTTP.
4. POST /api/register name: thêm pattern '\S' và ghi DG-02 (chỉ khoảng trắng coi là thiếu) vào description.
5. 401 của POST /api/admin/coupons, DELETE /api/admin/coupons/{id}: tách "thiếu header → 401; token có mặt nhưng sai → 401 hoặc 403 (GAP-12)" như apply-coupon.
Lint lại bằng redocly và báo kết quả.
````

### Hành động công cụ

Sửa 5 chỗ trong `hw06/openapi/eshop_hw06.openapi.yaml` (Edit cho 1–4; script Node thay 2 cặp mô tả 401 / 403 giống nhau của 2 endpoint coupon admin); lint lại bằng `npx @redocly/cli lint`. Không đọc `backend/`.

### Output (tóm tắt)

- `DELETE /api/admin/users/{id}`: `id` kiểu `integer` (spec 1.1 `"id": 1`).
- `POST /api/apply-coupon`: `required: [code, total_amount]` (README FR-09 C1; DG-06), `user_id` không bắt buộc (GAP-04).
- `GET /api/admin/users` 403: nguồn README FR-12, SEC-03, quy ước HTTP; bỏ GAP-07.
- `POST /api/register` `name`: `pattern: '\S'`, mô tả thêm DG-02.
- `POST /api/admin/coupons`, `DELETE /api/admin/coupons/{id}`: 401 = thiếu header; token có mặt nhưng sai chấp nhận 401 hoặc 403 (GAP-12); 403 ghi thêm trường hợp token sai.
- Lint: hợp lệ, 0 lỗi, 2 cảnh báo (`info-license`, `no-server-example.com`) như lần trước.

## AI-092

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-09 02:21 (UTC+07:00)

**Loại:** Sửa file — AI Audit Report, thêm ART-019 (OpenAPI).

### Prompt

````text
Duyệt bản OpenAPI. Ghi ART-019 vào hw06/report/ai/AI_Audit_Report.md (AI-090, AI-091): artifact hw06/openapi/eshop_hw06.openapi.yaml (OpenAPI 3.0.3, 8 operation), nhãn INCOMPLETE — bản đầu phải sửa 4 điểm: id user kiểu string không nhất quán với id coupon dù spec 1.1 trả id số nguyên; apply-coupon thiếu required dù description ghi thiếu total_amount là không hợp lệ; 403 của GET /api/admin/users trích nhầm GAP-07; name thiếu ràng buộc DG-02. Thêm 1 điểm nên sửa: 401/403 của 2 endpoint coupon admin chưa tách thiếu header / token sai theo GAP-12. Phần đúng: không bịa schema body lỗi, example chỉ lấy từ spec, mọi ràng buộc có nguồn GAP/DG, lint 0 lỗi (2 cảnh báo info-license, no-server-example.com). Cập nhật bảng thống kê artifact (19 artifact).
````

### Hành động công cụ

Thêm ART-019 vào bảng mục 3 của `hw06/report/ai/AI_Audit_Report.md` theo nội dung SV nêu; cập nhật bảng thống kê artifact mục 4. Không sửa file OpenAPI.

### Output (tóm tắt)

- ART-019 (AI-090, AI-091): `hw06/openapi/eshop_hw06.openapi.yaml`, INCOMPLETE — 4 điểm phải sửa + 1 điểm nên sửa; phần đúng và kết quả lint ghi ở cột Lý do; cột Bản SV sửa ghi 5 chỗ sửa ở AI-091 và lượt duyệt.
- Mục 4: 19 artifact — 8 VALID (42.1 %), 0 INVALID, 11 INCOMPLETE (57.9 %); bảng test case không đổi.

## AI-093

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-09 03:21 (UTC+07:00)

**Loại:** Tạo file — Excel test case + test summary (script sinh từ bảng audited).

### Prompt

````text
Tạo file Excel test case + test summary cho HW06 (đề mục 14: "The Excel test cases and test summary").
Nguồn dữ liệu (chỉ đọc, không sửa): hw06/testcases/audited/FR01_audited.md, FR09_audited.md, FR17_audited.md (bảng mục 1 + bảng EXT mục 5), hw06/report/Bug_Report.md, báo cáo chính mục 8.
1. Viết script hw06/testcases/scripts/build_excel.py (Python + openpyxl) đọc các bảng Markdown và sinh hw06/testcases/23120409_HW06_TestCases.xlsx; chạy được lại khi audited thay đổi. Ghi lệnh chạy ở đầu script.
2. Sheet:
   - "Summary": thông tin chung (MSSV 23120409, SUT commit 85af3ba, ngày chạy, Newman report từng FR); bảng theo API: TC AI sinh, TC bổ sung (EXT), đã chạy, Pass (ghi riêng số test quan sát / không kết luận), Fail (ghi riêng tiền điều kiện không đạt), số bug mới; dòng Tổng; bảng nhãn audit VALID / INVALID / INCOMPLETE + tỉ lệ theo từng FR. Số liệu TÍNH từ bảng audited, rồi đối chiếu với báo cáo mục 8 (FR-01 50|6|56|24|32|8; FR-09 39|6|45|20|25|4; FR-17 51|6|57|27|30|3; Tổng 140|18|158|71|87|15) — lệch thì dừng và báo, không tự sửa số.
   - "FR-01", "FR-09", "FR-17": mỗi dòng một test (AI + EXT), đủ cột như bảng audited (ID, ID tạm, Nhóm kỹ thuật, Tiêu đề, Tiền điều kiện, Request, Kết quả mong đợi, Nguồn yêu cầu, Nguồn gốc, Nhãn audit, Lý do audit, Kết quả chạy, Bug ID). Đổi `<br>` thành xuống dòng trong ô, bỏ dấu backtick / ** Markdown, giữ nguyên nội dung.
   - "Bugs": 15 bug từ Bug_Report.md (ID, tên, endpoint, loại, severity, test phát hiện, AI bỏ sót?, GitHub issue link).
3. Định dạng: header in đậm, freeze dòng header, autofilter, wrap text, độ rộng cột hợp lý; tô màu cột Kết quả chạy (Pass xanh, Fail đỏ, quan sát / không kết luận vàng) và cột Nhãn audit.
4. Không đọc backend/. Không ghi mật khẩu.
5. Báo lại: số dòng từng sheet, kết quả đối chiếu với mục 8, và đường dẫn file.
````

### Hành động công cụ

Đọc cấu trúc bảng mục 1, 5 của 3 file audited (13 cột), bảng tổng hợp trong `Bug_Report.md`, bảng mục 8 của báo cáo chính. Viết `hw06/testcases/scripts/build_excel.py` (parser bảng Markdown có xử lý `\|`; phân loại kết quả theo tiền tố "Pass — test quan sát", "Pass — không kết luận", "Fail — tiền điều kiện không đạt", "Fail — không kết luận"; đối chiếu mục 8 trước khi ghi, lệch thì thoát mã 1 và không ghi file). Chạy script; mở lại file kiểm tra: không còn `` ` ``, `**`, `<br>`, không có mật khẩu; freeze / autofilter / màu; thử nhánh lệch bằng số giả (báo đúng "FR-09 pass: 20 vs 21"). Không đọc `backend/`, không sửa file nguồn.

### Output (tóm tắt)

- `hw06/testcases/23120409_HW06_TestCases.xlsx`: sheet Summary (thông tin chung, Newman report 3 FR, bảng kết quả theo API + Tổng, bảng nhãn audit + tỉ lệ), FR-01 56 dòng, FR-09 45 dòng, FR-17 57 dòng, Bugs 15 dòng (link issue #1 → #15).
- Đối chiếu mục 8: khớp (FR-01 50|6|56|24|32|8; FR-09 39|6|45|20|25|4; FR-17 51|6|57|27|30|3; Tổng 140|18|158|71|87|15); phần chi tiết cũng khớp (FR-01 2 không kết luận, 3 tiền điều kiện; FR-09 2 quan sát, 2 không kết luận, 4 tiền điều kiện; FR-17 6 quan sát).
- Màu cột Kết quả chạy: 61 xanh, 78 đỏ, 19 vàng (quan sát, không kết luận, tiền điều kiện không đạt).

## AI-094

**Công cụ:** Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`)

**Time:** 2026-12-09 03:31 (UTC+07:00)

**Loại:** Sửa file — AI Audit Report, thêm ART-020 (Excel test case + test summary).

### Prompt

````text
bản này ổn điền valide cho audit đi
````

### Hành động công cụ

Thêm ART-020 vào bảng mục 3 của `hw06/report/ai/AI_Audit_Report.md` (verdict VALID theo quyết định của SV); cập nhật bảng thống kê artifact mục 4. Số liệu trong ô ghi bằng dấu `/` để không làm vỡ bảng Markdown. Không sửa file Excel, script hay file nguồn.

### Output (tóm tắt)

- ART-020 (AI-093): `build_excel.py` + `23120409_HW06_TestCases.xlsx`, VALID — số liệu tính từ audited khớp báo cáo mục 8, script dừng khi lệch, giữ nguyên nội dung ô, không có mật khẩu.
- Mục 4: 20 artifact — 9 VALID (45.0 %), 0 INVALID, 11 INCOMPLETE (55.0 %); bảng test case không đổi.
