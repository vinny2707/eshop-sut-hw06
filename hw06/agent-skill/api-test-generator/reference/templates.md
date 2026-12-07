# Mẫu file cho api-test-generator

Thay `FR0x`, endpoint và nội dung thật. Giữ nguyên tên cột.

## Đầu mỗi file

```markdown
# FR0x — <METHOD> <path> — Giai đoạn N: <tên>

| Mục | Giá trị |
| --- | --- |
| Endpoint | `<METHOD> <path>` |
| FR | FR-0x |
| Nguồn đọc | `api_specification.md` mục x.y; `README.md` FR-0x, SEC-01→07 |
| Cơ sở | `01_analysis.md` (đã duyệt) — với giai đoạn 2–6 |
| Trạng thái | Chờ duyệt / Đã duyệt |
```

## 01_analysis.md

```markdown
## 1. Tham số

| Tham số | Vị trí | Kiểu | Bắt buộc | Ràng buộc | Nguồn |
| --- | --- | --- | --- | --- | --- |

## 2. Mã phản hồi

| Tình huống | Status | Body | Nguồn |
| --- | --- | --- | --- |

## 3. FR / SEC liên quan

| Mã | Nội dung tóm tắt | Áp dụng cho endpoint |
| --- | --- | --- |

## 4. GAP spec ↔ README

| ID | Spec nói | README nói | Kỳ vọng chọn theo | Ghi chú |
| --- | --- | --- | --- | --- |
```

## Bảng test case (02–05)

```markdown
| ID | Nhóm kỹ thuật | Tiêu đề | Tiền điều kiện | Request (method, endpoint, header, body) | Kết quả mong đợi (status, body/schema) | Nguồn yêu cầu | Nguồn gốc | Nhãn audit | Lý do audit | Kết quả chạy | Bug ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D-01 | Domain | ... | ... | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{...}` | 200, `{"message": ..., "id": <int>}` | FR-01; spec 1.1 | AI | | | | |
```

- Nhóm kỹ thuật: `Domain` / `State` / `Security` / `Schema`.
- ID tạm: `D-NN`, `ST-NN`, `SE-NN`, `SC-NN` (Security dùng `SE-NN`, không dùng `SEC-NN`).
- Nguồn gốc luôn là `AI`; 4 cột cuối để trống.
- Tiền điều kiện: ghi email + vai trò (admin `admin@eshop.com`, user `test@eshop.com`), không ghi mật khẩu; header token viết `Authorization: Bearer {{adminToken}}` / `{{userToken}}`.
- Trong ô bảng, xuống dòng bằng `<br>`, ký tự `|` trong body viết `\|`.

02_domain.md có thêm bảng phân vùng trước bảng test:

```markdown
| Tham số | Lớp | Loại (hợp lệ / không hợp lệ / biên) | Giá trị đại diện | Test ID |
| --- | --- | --- | --- | --- |
```

04_security.md có thêm bảng áp dụng SEC trước bảng test:

```markdown
| SEC | Áp dụng? | Lý do |
| --- | --- | --- |
```

05_schema.md có thêm schema mong đợi:

```markdown
| Response | Field | Kiểu | Bắt buộc | Nguồn |
| --- | --- | --- | --- | --- |
```

## 06_summary.md

```markdown
## 1. Bảng test case chính thức

| ID | ID tạm | Nhóm kỹ thuật | Tiêu đề | Tiền điều kiện | Request (method, endpoint, header, body) | Kết quả mong đợi (status, body/schema) | Nguồn yêu cầu | Nguồn gốc | Nhãn audit | Lý do audit | Kết quả chạy | Bug ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

## 2. Test bị gộp / loại trùng

| ID tạm bị loại | Gộp vào | Lý do |
| --- | --- | --- |

## 3. Kiểm quota

Quota tính cho cả FR (một lần chạy), không nhân theo endpoint.

| Nhóm | Quota | Thực tế | Chênh | Lý do nếu thiếu / chuyển sang nhóm |
| --- | --- | --- | --- | --- |
| Domain | 14 | | | |
| State / nghiệp vụ | 6 | | | |
| Security | 10 | | | |
| Schema | 5 | | | |
| **Tổng** | **35** | | | |

Phân bổ theo endpoint (chỉ khi FR có nhiều endpoint):

| Endpoint | Domain | State | Security | Schema | Tổng | Lý do phân bổ |
| --- | --- | --- | --- | --- | --- | --- |
```

## 07_export.md

```markdown
| Mục | Giá trị |
| --- | --- |
| Đầu vào | `hw06/testcases/audited/FR0x_audited.md` |
| Collection | `hw06/postman/collections/23120409_HW06_API_Testing.postman_collection.json`, folder `<FR folder>` |
| Items | `hw06/testcases/ai_generated/FR0x/07_items.json` |
| merge_folder.js | <tóm tắt script in ra: request trước → sau, số PRE, JSON valid> |
| Data file | `hw06/postman/data/fr0x.csv` hoặc "không dùng" |
| JSON hợp lệ | Có (đã parse lại sau khi ghi) |

## 1. Ánh xạ test → request

| ID test | Tên request | Request chuẩn bị (PRE) | Assertion chính | Data file (cột) |
| --- | --- | --- | --- | --- |

## 2. Test bị bỏ qua

| ID test | Nhãn audit | Lý do bỏ qua |
| --- | --- | --- |

## 3. Thống kê

| Tổng trong audited | Export | Bỏ qua | Request PRE | Request dùng data file |
| --- | --- | --- | --- | --- |
```

## 08_run.md

```markdown
| Mục | Giá trị |
| --- | --- |
| Backend | `{{baseUrl}}` phản hồi lúc <YYYY-MM-DD HH:MM> |
| Lệnh | `hw06/newman/run_newman.ps1 -Folder "<FR folder>" -Label fr0x [-Data ...]` |
| Reset dữ liệu | có / không (lý do) |
| Report | `hw06/newman/reports/<thời điểm>_fr0x/report.html`, `results.json`, `cli.txt` |
| Host | <hostname ở dòng `Host:` đầu cli.txt> |
| Tóm tắt | output `scripts/summarize_run.js --results ... --prefix TC-FR0x` |

## 1. Kết quả theo test

| ID test | Request | Pass/Fail | Status thực tế | Assertion fail | Ghi chú |
| --- | --- | --- | --- | --- | --- |

## 2. Test fail — phân loại sơ bộ (đề xuất, người dùng quyết định)

| ID test | Kỳ vọng | Thực tế | Phân loại (nghi bug SUT / nghi test sai) | Lý do (README / spec) |
| --- | --- | --- | --- | --- |

## 3. Tổng kết

| Request | Assertion | Pass | Fail | Test (TC) pass | Test (TC) fail |
| --- | --- | --- | --- | --- | --- |
```

## Request Postman (giai đoạn 7)

`07_items.json` là **mảng** các item Postman Collection v2.1, lưu cạnh `07_export.md` (ví dụ `ai_generated/FR01/07_items.json`), rồi gộp vào collection bằng `scripts/merge_folder.js`. Không sửa collection theo cách khác.

### Request test

```json
{
  "name": "TC-FR01-001 Đăng ký hợp lệ",
  "event": [
    {
      "listen": "test",
      "script": {
        "type": "text/javascript",
        "exec": [
          "const schema = {",
          "  type: 'object',",
          "  required: ['message', 'id'],",
          "  properties: { message: { type: 'string' }, id: { type: 'integer' } },",
          "  additionalProperties: false",
          "};",
          "pm.test('TC-FR01-001 status 200', () => pm.response.to.have.status(200));",
          "pm.test('TC-FR01-001 Content-Type JSON', () => pm.expect(pm.response.headers.get('Content-Type')).to.include('application/json'));",
          "pm.test('TC-FR01-001 schema', () => pm.response.to.have.jsonSchema(schema));"
        ]
      }
    }
  ],
  "request": {
    "method": "POST",
    "header": [
      { "key": "Content-Type", "value": "application/json" }
    ],
    "body": {
      "mode": "raw",
      "raw": "{\n  \"name\": \"Nguyen Van A\",\n  \"email\": \"tc001_{{$timestamp}}@domain.com\",\n  \"password\": \"Password123!\"\n}"
    },
    "url": {
      "raw": "{{baseUrl}}/api/register",
      "host": ["{{baseUrl}}"],
      "path": ["api", "register"]
    }
  }
}
```

- Tên: `TC-FR0x-NNN <tiêu đề ngắn>`. Header `Authorization` chỉ thêm khi test cần token (`{{adminToken}}` / `{{userToken}}`); test "thiếu token" thì bỏ header này.
- Header `X-Student-Id` **không** khai báo trong request: script cấp collection tự gắn.
- Ví dụ trên chỉ minh họa khuôn; status và schema thật lấy từ cột Kết quả mong đợi của file audited.
- Ví dụ dùng FR-01 vì spec 1.1 mô tả đủ response thành công (`message`, `id`). Endpoint mà spec **không** mô tả response (ví dụ `POST /api/admin/coupons`, `DELETE /api/admin/coupons/:id`, mục 6.4) thì **không** có assertion schema; chỉ kiểm status và response là JSON.

### Request chuẩn bị `PRE TC-FR0x-NNN`

```json
{
  "name": "PRE TC-FR09-020 Tạo coupon max_uses_per_user = 1",
  "event": [
    {
      "listen": "test",
      "script": {
        "type": "text/javascript",
        "exec": [
          "pm.test('PRE TC-FR09-020 status 200', () => pm.response.to.have.status(200));",
          "pm.collectionVariables.set('tc020_code', JSON.parse(pm.request.body.raw).code);",
          "pm.collectionVariables.set('tc020_couponId', pm.response.json().id);"
        ]
      }
    }
  ],
  "request": {
    "method": "POST",
    "header": [
      { "key": "Content-Type", "value": "application/json" },
      { "key": "Authorization", "value": "Bearer {{adminToken}}" }
    ],
    "body": {
      "mode": "raw",
      "raw": "{\n  \"code\": \"PRE020{{$timestamp}}\",\n  \"type\": \"fixed\",\n  \"discount_value\": 50000,\n  \"min_order_amount\": 0,\n  \"expired_at\": \"2099-12-31\",\n  \"max_uses_per_user\": 1\n}"
    },
    "url": {
      "raw": "{{baseUrl}}/api/admin/coupons",
      "host": ["{{baseUrl}}"],
      "path": ["api", "admin", "coupons"]
    }
  }
}
```

- Đặt **ngay trước** test dùng nó. Biến lưu bằng `pm.collectionVariables.set` với tiền tố ID test (`tc020_...`) để không đè nhau; dữ liệu cần duy nhất dùng `{{$timestamp}}`.
- Lưu ý: `{{$timestamp}}` đã được thay khi request gửi đi, nên đọc giá trị thực từ `pm.request.body.raw` (như trên) hoặc từ response.
- Spec không nêu response của `POST /api/admin/coupons` có trả `id` hay không. Nếu `pm.response.json().id` không có, lấy `id` bằng một request `PRE` thứ hai: `GET /api/coupons` (token admin) rồi tìm theo `code` đã lưu. Ghi rõ cách lấy `id` trong `07_export.md`.

### Đoạn test — mỗi assertion một `pm.test`, có tiền tố ID

```javascript
// Status
pm.test('TC-FR01-005 status 400', () => pm.response.to.have.status(400));
// Content-Type
pm.test('TC-FR01-005 Content-Type JSON', () =>
    pm.expect(pm.response.headers.get('Content-Type')).to.include('application/json'));
// Schema (response thành công, theo bảng schema của 05_schema.md)
pm.test('TC-FR01-001 schema', () => pm.response.to.have.jsonSchema(schema));
// Không lộ field nhạy cảm (test liên quan SEC-01)
pm.test('TC-FR01-030 không trả password', () =>
    pm.expect(JSON.stringify(pm.response.json())).to.not.include('"password"'));
```

- Body lỗi mà spec không mô tả: chỉ kiểm tra status và response là JSON (`pm.response.json()` không lỗi); ghi chú "spec không quy định body lỗi" trong `07_export.md`. Không tự đặt schema lỗi.

### `jsonSchema` từ bảng schema của `05_schema.md`

```javascript
// Ví dụ: spec 1.1 — {"message": "User registered successfully", "id": 1}
const schema = {
    type: 'object',
    required: ['message', 'id'],          // chỉ field spec nêu
    properties: {
        message: { type: 'string' },
        id: { type: 'integer' }
    },
    additionalProperties: false           // chỉ khi spec liệt kê đủ field của object
};
```

- Field mà spec không nêu (ví dụ `user` khi login): không đưa vào `required`, và object chứa nó **không** dùng `additionalProperties: false`.

## Cuối mỗi file

```markdown
## Ghi chú cho giai đoạn trước
(Chỉ khi phát hiện file đã duyệt cần sửa; không sửa file đó.)

## Phản hồi người duyệt

### Lượt 1 — <YYYY-MM-DD HH:MM>
> <phản hồi nguyên văn>

Thay đổi đã áp dụng:
- ...
```
