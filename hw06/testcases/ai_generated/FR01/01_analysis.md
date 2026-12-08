# FR01 — POST /api/register — Giai đoạn 1: Phân tích

| Mục | Giá trị |
| --- | --- |
| Endpoint | `POST /api/register` |
| FR | FR-01 |
| Nguồn đọc | `api_specification.md` mục 1.1 (và mục 1.2 cho kiểm tra sau đăng ký); `README.md` mục 1 (tài khoản mặc định), FR-01, FR-02, FR-04, FR-19, mục 9 SEC-01→07 |
| Cơ sở | — (giai đoạn đầu) |
| Trạng thái | Đã duyệt (2026-12-07 23:58) |

## 1. Tham số

| Tham số | Vị trí | Kiểu | Bắt buộc | Ràng buộc | Nguồn |
| --- | --- | --- | --- | --- | --- |
| `Content-Type` | header | string | Có (body JSON) | `application/json` | spec 1.1 (Body JSON) |
| `name` | body | string | Có | Không rỗng. README không quy định độ dài, ký tự cho phép | README FR-01 ("phải cung cấp Họ Tên"); spec 1.1 |
| `email` | body | string | Có | Định dạng hợp lệ `user@domain.com`; **duy nhất** trong hệ thống. README không quy định độ dài tối đa | README FR-01; spec 1.1 |
| `password` | body | string | Có | ≥ 8 ký tự; ≥ 1 chữ hoa; ≥ 1 chữ thường; ≥ 1 chữ số; ≥ 1 ký tự đặc biệt thuộc tập `@ $ ! % * ? &`. README không quy định độ dài tối đa | README FR-01 |
| `confirm_password` (xác nhận mật khẩu) | body | string | Có (theo README) | Phải trùng `password`; không khớp → từ chối | README FR-01; **không có trong spec 1.1** → GAP-01 |

Ghi chú về miền giá trị (dùng cho giai đoạn 2):
- `password`: biên độ dài là 7 / 8 / 9 ký tự; mỗi điều kiện thành phần (hoa, thường, số, đặc biệt) là một lớp không hợp lệ riêng khi thiếu.
- **Diễn giải (DG-01):** tập ký tự đặc biệt `@ $ ! % * ? &` trong README được coi là **danh sách đóng**: mật khẩu chỉ có ký tự đặc biệt ngoài tập này (ví dụ `#`, `-`) **không** thỏa điều kiện "ký tự đặc biệt" → bị từ chối.
- `email`: README chỉ nêu mẫu `user@domain.com`, không định nghĩa đầy đủ cú pháp; các lớp không hợp lệ hiển nhiên (thiếu `@`, thiếu phần tên, thiếu domain, có khoảng trắng) được coi là sai định dạng.
- `name`: chỉ có ràng buộc "phải cung cấp"; lớp không hợp lệ là thiếu field và chuỗi rỗng.
- **Diễn giải (DG-02):** `name` chỉ gồm khoảng trắng được coi là **thiếu** Họ Tên (vi phạm "phải cung cấp") → bị từ chối.
- Kiểu dữ liệu sai (số, `null`, mảng thay cho chuỗi) và thiếu field: README không nêu riêng, kỳ vọng từ chối vì vi phạm "phải cung cấp" (quy ước HTTP, tài liệu không nêu mã cụ thể).

## 2. Mã phản hồi

| Tình huống | Status | Body | Nguồn |
| --- | --- | --- | --- |
| Đăng ký thành công | 200 OK | `{"message": "User registered successfully", "id": <integer>}` | spec 1.1 |
| Thiếu field bắt buộc (`name`, `email`, `password`, xác nhận mật khẩu) | 400 (quy ước HTTP, tài liệu không nêu) | spec không quy định body lỗi | README FR-01; GAP-05 |
| Email sai định dạng | 400 (quy ước HTTP, tài liệu không nêu) | spec không quy định body lỗi | README FR-01; GAP-05 |
| Mật khẩu không đủ mạnh | 400 (quy ước HTTP, tài liệu không nêu) | spec không quy định body lỗi | README FR-01; GAP-05 |
| Xác nhận mật khẩu không khớp | 400 (quy ước HTTP, tài liệu không nêu) | spec không quy định body lỗi | README FR-01; GAP-01, GAP-05 |
| Email đã tồn tại | 409 Conflict hoặc 400 (quy ước HTTP, tài liệu không nêu) — chấp nhận mã 4xx, **không** chấp nhận 2xx hay 5xx | spec không quy định body lỗi | README FR-01 ("duy nhất"); GAP-05 |
| Body không phải JSON hợp lệ | 400 (quy ước HTTP, tài liệu không nêu) | spec không quy định body lỗi | spec 1.1 (Body JSON) |
| Mọi lỗi đầu vào | Không được là 5xx (lỗi đầu vào phải được xử lý như lỗi client) | — | quy ước HTTP, tài liệu không nêu |

## 3. FR / SEC liên quan

| Mã | Nội dung tóm tắt | Áp dụng cho endpoint |
| --- | --- | --- |
| FR-01 | Bắt buộc Họ Tên, Email, Mật khẩu; email đúng định dạng và duy nhất; mật khẩu mạnh; có xác nhận mật khẩu; thành công thì chuyển tới trang Đăng nhập | **Có** — yêu cầu chính. Riêng "chuyển tới trang Đăng nhập" là hành vi UI, không kiểm được ở mức API |
| FR-02 | Đăng nhập bằng email + mật khẩu, thành công trả JWT; đăng nhập sai nhiều lần thì khóa tài khoản | **Gián tiếp** — dùng để kiểm tra sau đăng ký (tài khoản vừa tạo đăng nhập được; đăng ký bị từ chối thì không đăng nhập được). Cần tránh đăng nhập sai lặp lại trên cùng tài khoản |
| FR-04 | Người dùng không tự thay đổi thuộc tính `role` | **Gián tiếp** — cùng nguyên tắc với SEC-06; README không nói riêng cho đăng ký |
| FR-19 | Admin xem danh sách người dùng, **không lộ mật khẩu** | **Gián tiếp** — tài khoản vừa đăng ký xuất hiện trong danh sách; nguyên tắc không lộ mật khẩu áp dụng cho mọi response |
| SEC-01 | Mật khẩu không lưu plaintext | **Có** — endpoint ghi mật khẩu. Qua API chỉ quan sát gián tiếp (response không trả mật khẩu; dữ liệu người dùng trả về ở API khác không chứa mật khẩu gốc) |
| SEC-02 | API có tính bảo mật phải yêu cầu JWT | **Không** — đăng ký là API công khai, không yêu cầu token (spec 1.1 không có header Authorization) |
| SEC-03 | API Admin kiểm tra `role = 'admin'` | **Không** trực tiếp — không phải API admin; liên quan ở chỗ tài khoản mới **không** được mang role admin |
| SEC-04 | Dữ liệu người dùng nhập phải được escape khi hiển thị trên UI | **Một phần** — `name` / `email` được lưu và hiển thị lại (hồ sơ, danh sách admin); ở mức API chỉ ghi nhận payload được lưu, phần escape thuộc UI |
| SEC-05 | Parameterized query, không nối chuỗi | **Có** — `name`, `email`, `password` đi vào CSDL |
| SEC-06 | API cập nhật hồ sơ không cho đổi `role` từ client | **Không trực tiếp** — SEC-06 nói về API cập nhật hồ sơ; gửi `role` khi đăng ký là cùng loại rủi ro (mass assignment) nhưng README không có câu cho đăng ký → GAP-07 |
| SEC-07 | OTP đặt lại mật khẩu | **Không** |

## 4. GAP spec ↔ README

| ID | Spec nói | README nói | Kỳ vọng chọn theo | Ghi chú |
| --- | --- | --- | --- | --- |
| GAP-01 | Body chỉ có `name`, `email`, `password` (spec 1.1) | "Phải có trường **Xác nhận mật khẩu** — hệ thống từ chối nếu hai trường không khớp" (FR-01) | **README**: API phải nhận trường xác nhận mật khẩu và từ chối khi không khớp hoặc thiếu | Cả hai tài liệu **không nêu tên field**; người duyệt chốt tên `confirm_password` (khớp báo cáo chính mục 2.3 GAP-01) |
| GAP-05 | Chỉ mô tả response thành công (200), không mô tả mã lỗi hay body lỗi (spec 1.1) | Yêu cầu từ chối khi email sai định dạng, trùng email, mật khẩu yếu, xác nhận không khớp, nhưng không nêu mã HTTP (FR-01) | **README** cho việc *phải từ chối*; mã cụ thể theo quy ước HTTP (400; email trùng 409 hoặc 400) | Test lỗi chỉ kiểm tra status 4xx đúng quy ước và response là JSON; "spec không quy định body lỗi" |
| GAP-06 | Không nêu ràng buộc nào cho `name`, `email`, `password` (spec 1.1 chỉ có ví dụ) | Định nghĩa định dạng email, tính duy nhất, độ mạnh mật khẩu (FR-01) | **README** | Ví dụ trong spec (`test@domain.com`, `Password123!`) thỏa README |
| GAP-07 | Body không có `role` (spec 1.1) | Không nói gì về `role` khi đăng ký; FR-04 / SEC-06 chỉ cấm đổi `role` qua cập nhật hồ sơ | **Theo spec, README không quy định**: field ngoài spec như `role` phải bị bỏ qua, tài khoản tạo ra có role mặc định là user | Dùng cho giai đoạn 4 (leo thang quyền); khi chạy kiểm tra role qua login (spec 1.2, FR-02) |
| GAP-08 | Thành công trả **200 OK** (spec 1.1) | Không nêu mã HTTP; chỉ nói "chuyển tới trang Đăng nhập" (hành vi UI) | **Theo spec, README không quy định**: 200 | Không dùng 201 dù quy ước REST thường dùng 201 cho tạo mới |

## 5. Diễn giải và điểm mở

| ID | Loại | Nội dung | Cách xử lý trong test |
| --- | --- | --- | --- |
| DG-01 | Diễn giải | Tập ký tự đặc biệt `@ $ ! % * ? &` là danh sách đóng; `#` và các ký tự khác không được tính | Test mật khẩu chỉ có ký tự đặc biệt ngoài tập → kỳ vọng bị từ chối; Nguồn yêu cầu ghi "README FR-01 (diễn giải DG-01)" |
| DG-02 | Diễn giải | `name` chỉ gồm khoảng trắng coi là thiếu Họ Tên | Test `name` = khoảng trắng → kỳ vọng bị từ chối; Nguồn yêu cầu ghi "README FR-01 (diễn giải DG-02)" |
| OPEN-01 | Điểm mở | Email trùng nhưng khác hoa thường (ví dụ `Test@Eshop.com` so với `test@eshop.com`) có coi là trùng không: **README không quy định** | Không đặt kỳ vọng pass/fail cứng; nếu có test thì ghi rõ là test quan sát (ghi nhận hành vi), Nguồn yêu cầu "README FR-01 — không quy định (OPEN-01)" |

## Ghi chú cho giai đoạn trước

(Không có — giai đoạn đầu.)

## Phản hồi người duyệt

### Lượt 1 — 2026-12-07 23:56

> Sửa:
> 1. Giữ GAP-01; đánh số lại GAP-02→05 thành GAP-05→08 vì report §2.3 đã dùng GAP-02/03/04 cho FR-09/FR-17.
> 2. Tên field xác nhận mật khẩu dùng `confirm_password` (khớp report GAP-01), không dùng `confirmPassword`.
> 3. Ghi rõ "diễn giải" cho: tập ký tự đặc biệt coi là danh sách đóng (`#` không hợp lệ); `name` chỉ khoảng trắng coi là thiếu.
> 4. Thêm điểm mở: email trùng khác hoa thường — README không quy định.

Thay đổi đã áp dụng:
- Đánh số lại GAP: GAP-02 → GAP-05, GAP-03 → GAP-06, GAP-04 → GAP-07, GAP-05 → GAP-08 (bảng mã phản hồi, bảng FR/SEC, bảng GAP); GAP-01 giữ nguyên.
- Tên field xác nhận mật khẩu: `confirm_password` (bảng tham số, GAP-01).
- Thêm diễn giải DG-01 (ký tự đặc biệt là danh sách đóng) và DG-02 (`name` chỉ khoảng trắng coi là thiếu) ở ghi chú miền giá trị và mục 5.
- Thêm mục 5 "Diễn giải và điểm mở" với OPEN-01 (email trùng khác hoa thường, README không quy định).

### Lượt 2 — 2026-12-07 23:58

> Duyệt

Thay đổi đã áp dụng: không có. Giai đoạn 1 đã duyệt; file không sửa thêm.
