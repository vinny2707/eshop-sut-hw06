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
| **ART-003** — AI-010, Claude Code (Claude Opus 5.5), 2026-12-07 23:04: yêu cầu viết Agent Skill “api-test-generator” cho HW06 (6 giai đoạn, điểm dừng duyệt, quota, ghi log; nguyên văn trong prompt log AI-010) | `.claude/skills/api-test-generator/SKILL.md`, `reference/templates.md`; bản sao `hw06/agent-skill/api-test-generator/`; `hw06/agent-skill/README.md` mục 5; `hw06/testcases/README.md` | INCOMPLETE | Đúng luồng 6 giai đoạn, có điểm dừng và quota, nhưng có 4 lỗi: (1) ID tạm SEC-NN trùng mã yêu cầu SEC-01→07, phá tính truy vết giữa test và test basis (ISTQB FL: traceability); (2) quota "mỗi endpoint" mơ hồ với FR-17 có 3 endpoint (35 hay 105?); (3) tiền điều kiện không có tài khoản seed, dù README dòng 23–24 có sẵn; (4) agent-skill/README.md mục 1 ghi đầu ra có collection, mâu thuẫn với skill | SV rà soát, quyết định 4 chỗ sửa và thêm giai đoạn 7–8 (Export, Run) tách khỏi luồng sinh test để chỉ chạy test đã audit → ART-004 (AI-011) |
| **ART-004** — AI-011, Claude Code (Claude Opus 5.5), 2026-12-07 23:11: yêu cầu cập nhật skill “api-test-generator” (4 chỗ sửa, thêm giai đoạn 7 Export và 8 Run; nguyên văn trong prompt log AI-011) | `.claude/skills/api-test-generator/SKILL.md`, `reference/templates.md` và bản sao `hw06/agent-skill/api-test-generator/` (đã so sánh giống hệt); `hw06/agent-skill/README.md` mục 1, 5; `hw06/testcases/README.md` | INCOMPLETE | Sửa đủ 4 lỗi trên, nhưng giai đoạn 7 chỉ ghi "sửa bằng script" mà không có script cố định (mỗi lần AI tự viết, có thể làm hỏng 00 Setup / pre-request X-Student-Id); giai đoạn 8 đọc cli.txt vốn là bảng hiển thị, dễ đọc sai; không có quy tắc cho body lỗi mà spec không mô tả (nguy cơ AI bịa oracle); không nhắc reset dữ liệu seed, nên kết quả FR-09 C5 khác nhau giữa các lần chạy | SV yêu cầu bổ sung: merge_folder.js, JSON reporter + summarize_run.js, mẫu request/schema, quy tắc body lỗi, xác nhận reset dữ liệu → ART-005 (AI-012) |
| **ART-005** — AI-012, Claude Code (Claude Opus 5.5), 2026-12-07 23:26: yêu cầu bổ sung công cụ cho skill “api-test-generator” (script gộp folder, mẫu request/schema, JSON reporter + script tóm tắt, reset dữ liệu; nguyên văn trong prompt log AI-012) | `scripts/merge_folder.js`, `scripts/summarize_run.js`, `SKILL.md` (giai đoạn 5, 7, 8), `reference/templates.md`, bản sao `hw06/agent-skill/api-test-generator/` (giống hệt); `hw06/newman/run_newman.ps1`; `hw06/agent-skill/README.md`, `hw06/testcases/README.md`. Đã chạy thử 2 script (gồm nhánh lỗi) | INCOMPLETE | Script chạy đúng (đã thử trên bản sao collection, kể cả các nhánh lỗi), nhưng khi kiểm tra phát hiện 2 lỗi: (1) summarize_run.js in lỗi kết nối thành [object Object]; (2) mẫu request trong templates.md dùng FR-17 và assert schema {message, id} với additionalProperties: false, trong khi spec 6.4 không mô tả response. Mẫu vi phạm chính quy tắc "chỉ assert field spec nêu" của skill, và nếu AI chép theo sẽ tạo oracle không có căn cứ | Sửa summarize_run.js để hiện ECONNREFUSED 127.0.0.1:3000; đổi mẫu sang FR-01 (spec 1.1 có mô tả response); thêm ghi chú endpoint không có response trong spec thì không assert schema; thêm cách lấy id coupon qua PRE GET /api/coupons |
| **ART-006** — AI-014 → AI-027, Claude Code (Claude Opus 5.5), skill api-test-generator, 2026-12-07 23:51 → 2026-12-08 08:33: `/api-test-generator POST /api/register FR-01` | `testcases/ai_generated/FR01/01_analysis.md` → `06_summary.md`; 50 test TC-FR01-001 → 050 | INCOMPLETE | 23/50 test phải sửa (27 VALID, 0 INVALID). Ba nhóm lỗi lặp lại: (1) không hiểu môi trường chạy — `$timestamp` tính lại mỗi request, data-driven trong một request, giá trị cố định gây pass giả khi chạy lại; (2) test phụ thuộc chính bug đang nghi (GAP-01), và tái phạm ở SE-09 sau khi đã sửa ST-06; (3) mở rộng phạm vi yêu cầu (FR-19, SEC-01) sang login/register. Ngoài ra: payload SQL phá hủy, oracle SQLi không phân biệt được; ở giai đoạn 1, GAP ID trùng báo cáo chính và tên field `confirmPassword` lệch quy ước | SV sửa qua các lượt phản hồi ở gate (AI-015 → AI-026); gán nhãn trong `audited/FR01_audited.md`; thêm test EXT |
| **ART-007** — AI-028, Claude Code (Claude Opus 5.5), 2026-12-08 08:56: yêu cầu sửa SKILL.md giai đoạn 7 bước 1 — export lấy test VALID/INCOMPLETE và mọi TC-FR0x-EXT-NN, bỏ qua INVALID và test chưa có nhãn (nguyên văn trong prompt log AI-028) | `.claude/skills/api-test-generator/SKILL.md` và bản sao `hw06/agent-skill/api-test-generator/SKILL.md` (giai đoạn 7 bước 1); `hw06/agent-skill/README.md`, `hw06/testcases/README.md` (dòng giai đoạn 7) | **VALID** | Nội dung sửa khớp đúng yêu cầu và định nghĩa nhãn ở báo cáo §4.3 (INCOMPLETE = đã sửa và được chấp nhận → export bản đã bổ sung); hai thư mục skill giống hệt (kiểm bằng `diff -r`); hai README mô tả giai đoạn 7 nhất quán với SKILL.md. Lần export sau (ART-008) áp dụng đúng quy tắc: 50 test (27 VALID + 23 INCOMPLETE) và 6 EXT được export, bỏ qua 0 | Không sửa. SV tự quyết định quy tắc chọn test theo nhãn (bản trước chỉ lấy VALID, sẽ bỏ sót 23 test INCOMPLETE đã sửa) |
| **ART-008** — AI-029 → AI-032, Claude Code (Claude Opus 5.5), skill api-test-generator, 2026-12-08 09:08 → 09:28: `/api-test-generator export FR-01` (2 lần: trước và sau khi SV thêm EXT) | `testcases/ai_generated/FR01/07_items.json`, `07_export.md`; folder `FR-01 Register` trong `postman/collections/23120409_HW06_API_Testing.postman_collection.json` (73 request: 12 PRE, 61 request test cho 50 test AI + 6 EXT) | **VALID** | Collection chỉ được gộp bằng `merge_folder.js`; so với bản commit trước xác nhận `00 Setup`, script `X-Student-Id`, biến collection và folder FR-09/FR-17 không đổi. Request lấy bản đã sửa trong file audited (email lưu biến ở test nhiều bước, ST-04 đổi chữ hoa ở pre-request, payload SQL không phá hủy). Tiền điều kiện không đạt sinh một assertion fail có tên rõ thay vì skip (`summarize_run.js` tính skip là pass) → không có pass giả. Kiểm chứng bằng Newman run (ART-009): 0 test bị phân loại "nghi test sai"; 032, 033, 044 báo đúng "tiền điều kiện không đạt" | Không sửa; cả 2 lần export được duyệt ở lượt đầu. Test EXT-01 → EXT-06 do SV thiết kế trong `audited/FR01_audited.md` mục 5, AI chỉ chuyển sang request |
| **ART-009** — AI-033 → AI-036, Claude Code (Claude Opus 5.5), skill api-test-generator, 2026-12-08 09:31 → 10:19: `/api-test-generator run FR-01` | Newman report `newman/reports/20261208-093537_fr01/` (`report.html`, `results.json`, `cli.txt`, host VINNY2707); `testcases/ai_generated/FR01/08_run.md`: 75 request, 280 assertion (243 pass, 37 fail), theo test 24/56 Pass, 32 Fail; đề xuất 5 nhóm bug B1–B5 | INCOMPLETE | Chạy và tổng hợp đúng quy trình (kiểm backend, hỏi reset dữ liệu trước khi chạy, đọc kết quả bằng `summarize_run.js`), số liệu khớp `results.json`. Nhưng phần diễn giải có 3 lỗi: (1) EXT-01 ghi Pass như bằng chứng FR-01 đúng, trong khi mật khẩu lưu plaintext (B3) nên không qua bcrypt — oracle 72 byte không kiểm được gì; (2) TC-FR01-031 (OPEN-01, email khác hoa thường) ghi Pass dù SUT không kiểm email trùng (B2) nên kết quả không phân biệt được; (3) bỏ sót TC-FR01-029 trả 400 kèm trang lỗi HTML lộ stack trace, chỉ gắn B5 với EXT-05 (500). Ngoài ra B1 gộp mọi lỗi validate thành một nhóm, quá thô để báo bug | SV sửa ở AI-035: EXT-01 và 031 ghi "Pass nhưng không kết luận" kèm điều kiện chạy lại; gộp TC-029 vào B5 và mô tả lại B5 là lỗi đầu vào trả trang HTML lộ stack trace. Khi lập Bug Report, SV tách B1 thành BUG-FR01-01 → 04 theo từng field (name, email, password, confirm_password), B2–B5 thành BUG-FR01-05 → 08, tạo GitHub Issue #1 → #8 |
| **ART-010** — AI-038 → AI-039, Claude Code (Claude Opus 5.5), 2026-12-08 11:44: yêu cầu dựng CI/CD GitHub Actions, tích hợp FR-01 bằng regression subset (nguyên văn trong prompt log AI-038) | `.github/workflows/api-tests.yml`; `hw06/ci/regression_FR01.txt` (23 test, 32 request); `hw06/newman/run_newman.ps1` (tham số `-ListFile`, hostname đa nền tảng); SKILL.md giai đoạn 8 bước 7 (hai bản giống hệt), `hw06/agent-skill/README.md`; `CICD_Report.md` mục 1, báo cáo chính mục 9 | INCOMPLETE | Pipeline, danh sách regression và kết quả đúng: local (AI-039) và [run GitHub #1](https://github.com/vinny2707/eshop-sut-hw06/actions/runs/47990377409) (commit `3bd71d0`) đều 34 request, 134 assertion, 0 fail; thứ tự PRE → test đúng, đã kiểm cả khi truyền `--folder` ngược thứ tự. Nhưng workflow để `node-version: lts/*` nên CI chạy Node 26, khác local (Node 24), và mâu thuẫn với câu "cùng phiên bản đang dùng ở máy local" trong CICD_Report; ngoài ra dùng `actions/checkout`, `setup-node`, `upload-artifact` v4 đã deprecated (Node 20) | SV yêu cầu chốt Node 24 và nâng phiên bản action lên v7 (AI-040). SV quyết định loại TC-FR01-031, giữ TC-FR01-EXT-01 trong regression |
| **ART-011** — AI-042 → AI-054, Claude Code (Claude Opus 5.5), skill api-test-generator, 2026-12-08 12:50 → 13:39: `/api-test-generator POST /api/apply-coupon FR-09` | `testcases/ai_generated/FR09/01_analysis.md` → `06_summary.md`; 39 test TC-FR09-001 → 039 | INCOMPLETE | 10/39 test phải sửa (29 VALID, 0 INVALID; 7 sửa ở gate / audit, 3 — 010, 017, 027 — chỉ lộ ra khi chạy Newman). Ba nhóm lỗi: (1) oracle không tách được điều kiện đang kiểm — điều kiện khác (C3, OPEN-05) từ chối trước nên test pass mà không chứng minh gì (013, 023, 024, D-17), hoặc dữ liệu đặt đúng biên của điều kiện khác (`VIP100` 300 000 = ngưỡng) nên tiền điều kiện / kết quả hỏng theo lỗi đó (017, 027); (2) đặt mã HTTP cứng khi tài liệu không nêu (010, 029 → 031: chỉ 400 / 401); (3) coi lệch định dạng là lỗ hổng (032: thiếu tiền tố `Bearer`). Ở mức artifact: analysis phải sửa 5 điểm (DG-04 thiếu bằng chứng ngược, C2 không dùng mã mẫu `EXPIRED`, rủi ro múi giờ của ngày động, C1 chấp nhận mọi 4xx, đánh số OPEN); summary thiếu 033, 034 trong danh sách phụ thuộc DG-04 và nguyên tắc gộp mâu thuẫn với 039. AI bỏ sót 6 hướng test (EXT-01 → 06), gồm `user_id` không tồn tại dù chính giai đoạn 2 ghi "để sang giai đoạn 4" | SV sửa qua các lượt phản hồi ở gate (AI-043 → AI-053); đề xuất thêm ST-11 (TC-FR09-027: lượt đếm theo từng mã); gán nhãn trong `audited/FR09_audited.md`, sửa 013 khi audit và 010, 017, 027 sau lần chạy `20261208-140339_fr09`; thêm 6 test EXT |
| **ART-012** — AI-055, AI-056, AI-059, Claude Code (Claude Opus 5.5), skill api-test-generator, 2026-12-08 13:46 → 14:15: `/api-test-generator export FR-09` (2 lần: trước và sau khi SV sửa 010, 017, 027) | `testcases/ai_generated/FR09/07_items.json`, `07_export.md`; folder `FR-09 Apply Coupon` trong collection (130 request: 85 PRE, 45 request test cho 39 test AI + 6 EXT) | **VALID** | Collection chỉ gộp bằng `merge_folder.js`; so với bản commit, `00 Setup`, script `X-Student-Id`, biến collection, folder FR-01 / FR-17 không đổi; lần export 2 chỉ đổi đúng 5 request của 010, 017, 027. Request lấy bản đã sửa trong file audited (user mới qua PRE, coupon tự tạo qua FR-17, ngày động UTC ± 2 ngày, cờ tiền điều kiện fail có tên thay vì skip, 034 kế thừa cờ của 033). Kiểm tra tĩnh 0 lỗi (cú pháp script, tên trùng, biến dùng trước khi đặt). Kiểm chứng bằng Newman (ART-013): mọi fail đều do SUT, oracle bản audit hoặc tiền điều kiện, không fail nào do lỗi export; header `Bearer ` rỗng gửi đúng nguyên văn; TC-FR09-030 đổi ký tự cuối chữ ký theo bit cao (tránh chỉ đổi bit đệm base64url) | Không sửa nội dung export; cả 2 lần được duyệt (13:57, 14:21). Test EXT do SV thiết kế trong `audited/FR09_audited.md` mục 5, AI chỉ chuyển sang request |
| **ART-013** — AI-057, AI-058, AI-060, AI-061, Claude Code (Claude Opus 5.5), skill api-test-generator, 2026-12-08 13:59 → 14:21: `/api-test-generator run FR-09` (2 lần chạy) | Newman report `newman/reports/20261208-140339_fr09/` (lần 1) và `20261208-141833_fr09/` (lần 2, host VINNY2707); `testcases/ai_generated/FR09/08_run.md`: lần 2 có 131 request, 379 assertion (330 pass, 49 fail), theo test 20/45 Pass, 25 Fail; đề xuất 4 nhóm bug B9-1 → B9-4 và gộp 016 vào BUG-FR01-08 | INCOMPLETE | Chạy đúng quy trình (kiểm backend, hỏi reset dữ liệu, `summarize_run.js`), số liệu khớp `results.json`; nhận đúng 4 nhóm bug từ body response (công thức percent cho `final_amount` = tổng × 10, C3 dùng `>`, không kiểm JWT, không kiểm kiểu `total_amount`), chỉ ra 010 là test sai và 017 bị B9-2 chặn tiền điều kiện. Nhưng có 2 lỗi diễn giải: (1) ghi 015 / EXT-01 "chứng minh user lấy từ token (GAP-04)" trong khi chính lần chạy đó cho thấy 028, 032 nhận 200 không cần token (B9-3) → endpoint không đọc token, kết luận danh tính không có căn cứ; (2) chỉ phát hiện 017 dùng `VIP100` đúng ngưỡng, bỏ sót 027 có request chính cùng giá trị 300 000 (khi đó dừng ở tiền điều kiện nên chưa lộ) | SV sửa ở AI-058: phần danh tính của 015, EXT-01 ghi "không kết luận được do B9-3", phân loại fail giữ B9-1. SV phát hiện thêm 027 khi rà lại 017, sửa 010, 017, 027 trong file audited, export lại và chạy lại; lần chạy 2 chỉ đổi đúng 3 test, lần 1 giữ ở mục 4 của `08_run.md` để truy vết |
| **ART-014** — AI-061 → AI-064, Claude Code (Claude Opus 5.5), skill api-test-generator (giai đoạn 8 bước 7), 2026-12-08 14:21 → 14:40: đề xuất, ghi và kiểm chứng regression CI FR-09 | Đề xuất trong `08_run.md` mục "Đề xuất regression CI"; `hw06/ci/regression_FR09.txt` (18 test, 42 request); chạy thử cục bộ `newman/reports/20261208-143046_ci-local/`; `CICD_Report.md` §1.2 dòng FR-01, FR-09 | **VALID** | Chỉ chọn test mà mọi request đều pass và có kỳ vọng cứng (loại 012, 026 là test quan sát, nêu ý kiến để SV quyết); kiểm 42 request không dùng biến do request bị loại tạo ra; file ghi nguyên văn khối đã duyệt, không sửa workflow, không đổi request để test lọt vào bộ regression. Kiểm chứng: local 75 request (2 Setup + 32 FR-01 + 41 FR-09, 1 PRE dự phòng tự bỏ qua), 265 assertion, 0 fail, `X-Student-Id` ở cả 75 request; [run GitHub #3](https://github.com/vinny2707/eshop-sut-hw06/actions/runs/48011871711) (commit `833f9bb`, Node v24.22.3) cùng số liệu. Hai lần chạy thử đầu không dùng được (backend chưa chạy; lệnh lọc output của AI cắt pipeline Newman) và được ghi rõ, không báo kết quả giả | Không sửa danh sách; SV duyệt đúng đề xuất (không thêm 012, 026). Số liệu run #3 do SV cung cấp từ GitHub Actions |

## 4. Tổng kết độ chính xác AI

| Chỉ số | Số lượng | Tỷ lệ |
| --- | --- | --- |
| Tổng artifact AI sinh đã audit | 14 (ART-001 → ART-014) | 100 % |
| VALID | 6 (ART-001, 002, 007, 008, 012, 014) | 42.9 % |
| INVALID | 0 | 0 % |
| INCOMPLETE | 8 (ART-003 → 006, 009, 010, 011, 013) | 57.1 % |

| Test case AI sinh | FR-01 | FR-09 | FR-17 | Tổng |
| --- | --- | --- | --- | --- |
| Tổng | 50 | 39 | | 89 |
| VALID | 27 (54 %) | 29 (74 %) | | 56 |
| INVALID | 0 | 0 | | 0 |
| INCOMPLETE | 23 (46 %) | 10 (26 %) | | 33 |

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
