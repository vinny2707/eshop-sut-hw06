---
name: api-test-generator
description: Generate API test cases for ONE EShop feature (FR) from api_specification.md and README.md (FR-xx, SEC-01→07) in 6 stages (analysis, domain, state, security, schema, summary), then, after the user's audit, export them to the Postman collection (stage 7) and run them with Newman (stage 8). A human approval gate follows every stage. Use when the user runs /api-test-generator, e.g. "/api-test-generator POST /api/register FR-01", "/api-test-generator export FR-01", "/api-test-generator run FR-01".
---

# api-test-generator

Sinh test case cho **một FR** của EShop backend mỗi lần chạy (một hoặc nhiều endpoint của FR đó). Giai đoạn 1–6 sinh bảng test case; giai đoạn 7–8 export sang Postman và chạy bằng Newman, chỉ được gọi riêng sau khi người dùng đã audit. Sau **mỗi** giai đoạn phải dừng và chờ người dùng duyệt.

## 0. Cách gọi, đầu vào và quy tắc cứng

| Lệnh | Giai đoạn |
| --- | --- |
| `/api-test-generator <METHOD> <path>[, <METHOD> <path>...] <FR-xx>` | 1 → 6 (lần lượt, có duyệt) |
| `/api-test-generator export <FR-xx>` | 7 — Export |
| `/api-test-generator run <FR-xx>` | 8 — Run |

- Ví dụ: `POST /api/register FR-01`; FR-17: `POST /api/admin/coupons, DELETE /api/admin/coupons/:id, GET /api/coupons FR-17`. Nếu thiếu method, path hoặc FR thì hỏi lại, không đoán.
- FR có nhiều endpoint: mọi giai đoạn phủ tất cả endpoint đó và ghi rõ endpoint trên từng test case.
- **Chỉ đọc** `api_specification.md` và `README.md` ở gốc repo. **Không đọc** `backend/` hay bất kỳ mã nguồn nào: test được sinh từ đặc tả, không từ code (áp dụng cho cả giai đoạn 7–8).
- **README là oracle.** Khi spec lệch README: ghi thành GAP; kết quả mong đợi lấy theo README. Nếu README không nói rõ thì theo spec và ghi chú "theo spec, README không quy định".
- Mỗi test case phải có **Nguồn yêu cầu** trỏ tới yêu cầu có thật (`FR-xx`, `FR-09 C3`, `SEC-0x`, `spec mục x.y`). Không bịa yêu cầu, không bịa mã lỗi mà tài liệu không nêu; khi tài liệu không nêu mã cụ thể, ghi kỳ vọng theo quy ước HTTP chung và đánh dấu "(quy ước HTTP, tài liệu không nêu)".
- **Tài khoản mẫu** cho Tiền điều kiện: dùng tài khoản trong `README.md` — admin `admin@eshop.com`, user `test@eshop.com`. Trong bảng chỉ ghi email và vai trò, **không ghi mật khẩu**; mật khẩu nằm trong biến environment `{{adminPassword}}`, `{{userPassword}}`, token trong `{{adminToken}}`, `{{userToken}}`.
- Giai đoạn 1–6: không sinh Postman collection, không gọi API thật, không chạy server.
- Không bao giờ tự khởi động backend.
- Thư mục output: `hw06/testcases/ai_generated/FR0x/` (ví dụ `FR01`). Tạo nếu chưa có.

## 1. Các giai đoạn

| # | Giai đoạn | Nội dung | File output |
| --- | --- | --- | --- |
| 1 | Phân tích | Tham số, kiểu, ràng buộc, mã phản hồi, FR/SEC liên quan, GAP spec↔README | `01_analysis.md` |
| 2 | Domain | Phân vùng tương đương + giá trị biên cho từng tham số | `02_domain.md` |
| 3 | State / nghiệp vụ | Test phụ thuộc trạng thái dữ liệu (trùng email, coupon hết lượt, coupon đã xóa…) | `03_state.md` |
| 4 | Security | Các SEC-01→07 áp dụng được (thiếu token, sai role, IDOR, SQL injection…), ghi rõ mã SEC | `04_security.md` |
| 5 | Schema | Cấu trúc response thành công và lỗi so với spec | `05_schema.md` |
| 6 | Tổng hợp | Loại trùng, đánh ID chính thức, kiểm quota | `06_summary.md` |
| 7 | Export (gọi riêng, sau audit) | Test đã audit → folder FR trong Postman collection | `07_export.md` |
| 8 | Run (gọi riêng, sau khi 7 được duyệt) | Chạy folder FR bằng Newman, đọc kết quả | `08_run.md` |

Giai đoạn 2–5 lấy `01_analysis.md` **đã duyệt** làm cơ sở (tham số, ràng buộc, GAP). Không thêm hay bớt giai đoạn.

Mẫu bảng và khung từng file: [reference/templates.md](reference/templates.md).

### Giai đoạn 1 — Phân tích
1. Đọc mục spec của endpoint, mục FR tương ứng và bảng SEC-01→07 trong README.
2. Ghi `01_analysis.md`: bảng tham số (vị trí body/path/header, kiểu, bắt buộc, ràng buộc, nguồn), bảng mã phản hồi (thành công/lỗi, nguồn), FR/SEC liên quan, bảng GAP (`GAP-NN`, nội dung spec, nội dung README, kết quả mong đợi chọn theo, lý do).

### Giai đoạn 2 — Domain (ID tạm `D-NN`)
- Với **từng** tham số trong `01_analysis.md`: liệt kê lớp hợp lệ / không hợp lệ (EP) và giá trị biên (BVA: min-1, min, min+1, max-1, max, max+1 khi có biên).
- Bảng phân vùng trước, rồi bảng test case. Mỗi lớp không hợp lệ một test riêng (không gộp nhiều lỗi vào một request).

### Giai đoạn 3 — State / nghiệp vụ (ID tạm `ST-NN`)
- Test mà kết quả phụ thuộc dữ liệu đã có: tạo trùng, dùng hết lượt, tài nguyên đã xóa, chuỗi thao tác trước–sau.
- Ghi rõ chuỗi bước trong Tiền điều kiện.

### Giai đoạn 4 — Security (ID tạm `SE-NN`)
- ID tạm là `SE-NN` (không dùng `SEC-NN` để khỏi trùng mã yêu cầu SEC-01→07).
- Chỉ lấy SEC áp dụng được cho endpoint; bảng "SEC → áp dụng / không áp dụng + lý do" trước bảng test case.
- Các hướng: thiếu/sai/hết hạn token, sai role (SEC-03), IDOR, leo thang quyền qua field thừa (SEC-06), SQL injection (SEC-05), mật khẩu plaintext (SEC-01), XSS lưu trữ (SEC-04, chỉ khi dữ liệu được hiển thị lại).

### Giai đoạn 5 — Schema (ID tạm `SC-NN`)
- Mô tả schema mong đợi (field, kiểu, bắt buộc) cho response thành công và lỗi, theo spec; field không có trong spec thì ghi rõ.
- Test kiểm tra đúng tập field, kiểu, không lộ field nhạy cảm, `Content-Type: application/json`.
- **Body lỗi:** spec không mô tả body khi lỗi → test lỗi chỉ kiểm tra status và response là JSON; ghi chú "spec không quy định body lỗi". Không tự đặt schema lỗi.
- **Field spec không nêu** (ví dụ `user` khi login): không đưa vào `required`, không dùng `additionalProperties: false` cho object chứa field đó. `additionalProperties: false` chỉ dùng khi spec liệt kê đủ field của object.

### Giai đoạn 6 — Tổng hợp
- Gộp test 02–05, loại trùng (ghi ID tạm bị gộp vào đâu), đánh ID chính thức `TC-FR0x-NNN` theo thứ tự nhóm, giữ cột "ID tạm".
- Bảng kiểm quota (mục 3), gồm phân bổ theo endpoint nếu FR có nhiều endpoint.

### Giai đoạn 7 — Export (`/api-test-generator export FR-0x`)
**Điều kiện:** `hw06/testcases/audited/FR0x_audited.md` phải tồn tại. Nếu chưa có thì **dừng và báo**; không dùng `06_summary.md` thay thế.

1. Đọc `audited/FR0x_audited.md`. Lấy test có Nhãn audit = `VALID` hoặc `INCOMPLETE` (INCOMPLETE = đúng hướng, người dùng đã bổ sung dữ liệu / tiền điều kiện / assertion và chấp nhận dùng — theo định nghĩa ở report §4.3; export **bản đã bổ sung** trong file audited) và mọi test `TC-FR0x-EXT-NN`. Bỏ qua test `INVALID` và test chưa có nhãn; liệt kê từng test bị bỏ qua kèm lý do trong `07_export.md`.
2. Ghi vào collection chung `hw06/postman/collections/23120409_HW06_API_Testing.postman_collection.json`:
   - **chỉ thay nội dung folder của FR**: `FR-01 Register`, `FR-09 Apply Coupon`, `FR-17 Coupon Management`;
   - **giữ nguyên** `00 Setup`, script cấp collection (`X-Student-Id`), biến collection và các folder FR khác.
   - Sinh mảng request v2.1 vào `hw06/testcases/ai_generated/FR0x/07_items.json` (theo mục "Request Postman (giai đoạn 7)" trong [reference/templates.md](reference/templates.md)), rồi gộp **chỉ bằng** lệnh:

     ```
     node .claude/skills/api-test-generator/scripts/merge_folder.js --collection hw06/postman/collections/23120409_HW06_API_Testing.postman_collection.json --folder "<FR folder>" --items hw06/testcases/ai_generated/FR0x/07_items.json
     ```

   - **Cấm** sửa collection theo cách khác (viết tay, Edit, script khác). Script báo lỗi (folder không có, tên request sai tiền tố hoặc trùng) thì sửa `07_items.json` rồi chạy lại.
3. Mỗi test là một request tên `TC-FR0x-NNN <tiêu đề ngắn>`; dùng `{{baseUrl}}`, `{{adminToken}}`, `{{userToken}}`; mỗi assertion một `pm.test` có tiền tố ID test: status, `Content-Type` chứa `application/json`, body/schema đúng cột Kết quả mong đợi (schema dùng `pm.response.to.have.jsonSchema(schema)`, lấy từ bảng schema của `05_schema.md`), không lộ field nhạy cảm khi test liên quan SEC-01. Áp dụng quy tắc **Body lỗi** và **Field spec không nêu** của giai đoạn 5.
4. Tiền điều kiện cần dữ liệu riêng (tạo coupon, dùng hết lượt…) được dựng bằng request chuẩn bị đặt **ngay trước** test, tên `PRE TC-FR0x-NNN ...`. Mỗi test tự đủ dữ liệu, không phụ thuộc thứ tự ngầm giữa các test; dữ liệu cần duy nhất (email, code coupon) sinh động bằng biến (ví dụ `{{$timestamp}}`) và lưu vào biến collection/local.
5. Domain có nhiều giá trị cùng một khuôn request: được phép tách sang data file `hw06/postman/data/fr0x.csv` cho data-driven run; ghi rõ request nào dùng data file và cột nào.
6. Kiểm tra collection là JSON hợp lệ sau khi ghi: `merge_folder.js` tự parse lại; chép tóm tắt script in ra (số request trước/sau, số PRE) vào `07_export.md`.
7. Ghi `07_export.md`: bảng ID test → tên request → assertion chính → data file (nếu có); danh sách test bị bỏ qua và lý do; test lỗi nào chỉ kiểm status + JSON vì "spec không quy định body lỗi".

### Giai đoạn 8 — Run (`/api-test-generator run FR-0x`)
**Điều kiện:** `07_export.md` của FR đã được duyệt (mục "Phản hồi người duyệt" có lượt duyệt). Nếu chưa thì dừng và báo.

1. Kiểm tra backend đang chạy: gọi `GET {{baseUrl}}/api/products` (`baseUrl` lấy từ environment). Nếu không phản hồi thì **dừng** và nhắc người dùng chạy `node server.js` trong thư mục `backend/` ở terminal riêng. Không tự khởi động server.
2. **Reset dữ liệu:** nhắc người dùng rằng dữ liệu seed chỉ được nạp lại khi khởi động lại backend; các test phụ thuộc lượt dùng coupon (FR-09 C5) và mã duy nhất (FR-17) sẽ cho kết quả khác ở lần chạy sau. Hỏi: **"Đã khởi động lại backend để reset dữ liệu chưa?"** rồi dừng lượt, chờ xác nhận. Skill **không** tự khởi động lại backend. Ghi vào `08_run.md` dòng "Reset dữ liệu: có / không (lý do)".
3. Chạy `hw06/newman/run_newman.ps1 -Folder "<tên folder FR>" -Label fr0x` (thêm `-Data hw06/postman/data/fr0x.csv` nếu giai đoạn 7 có data file). Output gồm `report.html`, `results.json`, `cli.txt`, `environment.json`.
4. Đọc kết quả bằng:

   ```
   node .claude/skills/api-test-generator/scripts/summarize_run.js --results <outDir>/results.json --prefix TC-FR0x
   ```

   Chép bảng Markdown script in ra vào `08_run.md`. `cli.txt` chỉ dùng để lấy hostname (dòng `Host:` đầu file). Request `00 Setup` / `PRE` không tính là TC; nếu chúng fail thì ghi cảnh báo vì TC phụ thuộc có thể không tin cậy.
5. Ghi `08_run.md`: dòng reset dữ liệu, đường dẫn report (`report.html`, `results.json`, `cli.txt`), hostname, bảng kết quả theo test; với test Fail, phân loại sơ bộ **"nghi bug SUT"** hoặc **"nghi test sai"** kèm lý do dựa trên README/spec.
6. **Không** tự sửa file audited, **không** tự tạo bug hay GitHub Issue; chỉ đề xuất. Người dùng quyết định cập nhật cột Kết quả chạy / Bug ID.
7. **Đề xuất bộ regression cho CI** — chỉ sau khi người dùng đã **duyệt** `08_run.md`, trong lượt duyệt đó:
   - Từ `results.json` của lần chạy đã duyệt, lấy các test mà **mọi** request của test (PRE, request chính, `[kiểm tra sau]`) đều pass; kèm theo nguyên văn tên các request đó. Không ghi `00 Setup` (`run_newman.ps1` tự thêm).
   - Kiểm tra request được chọn không dùng biến do request bị loại tạo ra.
   - Ghi đề xuất vào mục `## Đề xuất regression CI` của `08_run.md` (nội dung file dự kiến, test được đưa vào, test bị loại kèm lý do; test "pass nhưng không kết luận" thì nêu ý kiến đưa vào hay không để người dùng quyết). Hỏi: **"Duyệt / Sửa danh sách regression?"** rồi dừng lượt.
   - Chỉ khi người dùng duyệt mới ghi `hw06/ci/regression_FR0x.txt` (mỗi dòng một tên request, dòng `#` là chú thích) và ghi lượt duyệt vào `08_run.md`. Không sửa workflow `.github/workflows/api-tests.yml`: workflow tự đọc mọi `hw06/ci/regression_*.txt`.
   - Không đổi request, assertion hay cấu trúc collection để test lọt vào bộ regression.

## 2. Điểm dừng duyệt — sau MỖI giai đoạn (1–8)

1. Ghi file của giai đoạn.
2. Ghi log vào prompt log (mục 4).
3. Hiển thị tóm tắt ngắn (số test, các điểm đáng chú ý, GAP mới, test bị bỏ qua hoặc fail nếu có) và hỏi đúng câu: **"Duyệt / Sửa / Bỏ test nào?"**. Dừng lượt ở đây.
4. Khi người dùng phản hồi:
   - **Sửa / Bỏ:** áp dụng vào file (và collection, với giai đoạn 7) của giai đoạn hiện tại, hiển thị lại tóm tắt, hỏi lại. Chưa đi tiếp.
   - **Duyệt:** ghi phản hồi vào file, rồi mới sang giai đoạn tiếp theo. Sau giai đoạn 6 thì dừng hẳn, chờ người dùng audit và gọi `export`; sau giai đoạn 7 thì chờ người dùng gọi `run`; sau khi duyệt giai đoạn 8 thì làm bước 7 của giai đoạn 8 (đề xuất regression CI).
5. Cuối mỗi file có mục `## Phản hồi người duyệt`: phản hồi nguyên văn từng lượt và danh sách thay đổi đã áp dụng.
6. **File đã duyệt thì không sửa lại.** Nếu ở giai đoạn sau phát hiện file trước cần sửa, ghi trong mục `## Ghi chú cho giai đoạn trước` của file giai đoạn hiện tại.

Không bao giờ chạy nhiều giai đoạn trong một lượt.

## 3. Quota mỗi lần chạy (một FR; mục tiêu ~35, mức sàn mềm)

| Nhóm | Số TC |
| --- | --- |
| Domain | 14 |
| State / nghiệp vụ | 6 |
| Security | 10 |
| Schema | 5 |

- Quota tính cho **cả FR**, không nhân theo endpoint. FR có nhiều endpoint (FR-17) dùng chung ~35 test, chia hợp lý giữa các endpoint theo số tham số và rủi ro; ghi phân bổ trong bảng kiểm quota của `06_summary.md`.
- Nếu một nhóm không đủ trường hợp có ý nghĩa: ghi lý do trong file nhóm đó và chuyển phần thiếu sang nhóm khác. **Không sinh test chỉ để đủ số.**

## 4. Ghi log sau mỗi giai đoạn

Thêm một mục vào `hw06/report/ai/prompt_log.md`, đúng định dạng các mục đã có (`## AI-NNN`, Công cụ, Time, Loại, Prompt, Hành động công cụ, Output (tóm tắt)):
- `AI-NNN`: số tiếp theo sau mục cuối cùng trong file.
- **Công cụ:** `Claude Code (desktop app, tab Code) — model <tên model đang chạy> (<model id>)` + `, skill api-test-generator`.
- **Time:** thời điểm người dùng gửi tin nhắn khởi động giai đoạn (lệnh gọi skill hoặc câu duyệt), theo UTC+07:00. Lấy từ `timestamp` của tin nhắn user cuối trong transcript của **phiên hiện tại** (file `.jsonl` mới sửa gần nhất trong `~/.claude/projects/<project>/`, đổi UTC → UTC+07:00); nếu không đọc được thì dùng giờ hệ thống lúc ghi và ghi "(giờ ghi log)".
- **Prompt:** nguyên văn tin nhắn đó.
- **Loại:**
  - giai đoạn 1–6: `Tạo file — skill api-test-generator, giai đoạn N (<tên>), FR-0x`;
  - giai đoạn 7: `Tạo file — skill api-test-generator, giai đoạn 7 (Export), FR-0x`;
  - giai đoạn 8: `Chạy test — skill api-test-generator, giai đoạn 8 (Run), FR-0x`;
  - lượt chỉ sửa theo phản hồi: `Sửa file — skill api-test-generator, giai đoạn N (<tên>), FR-0x`.
- **Output (tóm tắt):** đường dẫn file (ví dụ `ai_generated/FR01/02_domain.md`; giai đoạn 7 thêm đường dẫn collection/data file; giai đoạn 8 thêm thư mục report), số test, GAP mới, số pass/fail, thay đổi theo phản hồi nếu có.

## 5. Việc của người dùng giữa giai đoạn 6 và 7 (không thuộc skill)

Người dùng tự copy `06_summary.md` sang `hw06/testcases/audited/FR0x_audited.md`, gán nhãn VALID / INVALID / INCOMPLETE kèm lý do, sửa test sai/thiếu và thêm test `TC-FR0x-EXT-NN` (Nguồn gốc `SV`). Excel `23120409_HW06_TestCases.xlsx` cũng do người dùng tổng hợp từ `audited/`. Skill không làm các bước này.
