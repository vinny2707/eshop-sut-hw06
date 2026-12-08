# FR01 — POST /api/register — Giai đoạn 2: Domain

| Mục | Giá trị |
| --- | --- |
| Endpoint | `POST /api/register` |
| FR | FR-01 |
| Nguồn đọc | `api_specification.md` mục 1.1; `README.md` FR-01 |
| Cơ sở | `01_analysis.md` (đã duyệt 2026-12-07 23:58) — tham số, GAP-01, GAP-05 → GAP-08, DG-01, DG-02 |
| Trạng thái | Đã duyệt (2026-12-08 00:06) |

Quy ước chung cho bảng test:
- **Body cơ sở hợp lệ:** `{"name": "Nguyen Van A", "email": "<duy nhất>", "password": "Password123!", "confirm_password": "Password123!"}` (theo ví dụ spec 1.1 + `confirm_password` theo GAP-01). Mỗi test chỉ thay **một** field so với body cơ sở.
- **Email duy nhất:** mỗi test dùng email riêng dạng `d<NN>.{{$timestamp}}@domain.com` để không đụng ràng buộc "duy nhất" (phần trùng email thuộc giai đoạn 3).
- **Header:** `Content-Type: application/json`; không cần token (API công khai, spec 1.1).
- **Tiền điều kiện chung:** không cần tài khoản; email trong body chưa tồn tại.
- **Kỳ vọng lỗi:** status 400 (quy ước HTTP, tài liệu không nêu) và response là JSON; không được 2xx hay 5xx; spec không quy định body lỗi (GAP-05).
- **Kỳ vọng thành công:** 200 và body `{"message": "User registered successfully", "id": <integer>}` (spec 1.1, GAP-08).

## 1. Bảng phân vùng

| Tham số | Lớp | Loại (hợp lệ / không hợp lệ / biên) | Giá trị đại diện | Test ID |
| --- | --- | --- | --- | --- |
| `name` | N1 — chuỗi không rỗng | Hợp lệ | `"Nguyen Van A"` | D-01 |
| `name` | N2 — thiếu field | Không hợp lệ | (không gửi `name`) | D-02 |
| `name` | N3 — chuỗi rỗng | Không hợp lệ | `""` | D-03 |
| `name` | N4 — chỉ khoảng trắng (DG-02) | Không hợp lệ | `"   "` | D-04 |
| `name` | N5 — sai kiểu (số) | Không hợp lệ | `12345` | D-05 |
| `email` | E1 — đúng định dạng `user@domain.com` | Hợp lệ | `d01.{{$timestamp}}@domain.com` | D-01 |
| `email` | E2 — thiếu field | Không hợp lệ | (không gửi `email`) | D-06 |
| `email` | E3 — thiếu `@` | Không hợp lệ | `d07.{{$timestamp}}domain.com` | D-07 |
| `email` | E4 — thiếu phần tên trước `@` | Không hợp lệ | `@d08{{$timestamp}}.com` | D-08 |
| `email` | E5 — thiếu domain sau `@` | Không hợp lệ | `d09.{{$timestamp}}@` | D-09 |
| `email` | E6 — chứa khoảng trắng | Không hợp lệ | `d10 {{$timestamp}}@domain.com` | D-10 |
| `password` | P1 — đủ 5 điều kiện | Hợp lệ | `Password123!` | D-01 |
| `password` | P2 — thiếu field | Không hợp lệ | (không gửi `password`) | D-11 |
| `password` | P3 — độ dài 7 (min − 1), đủ 4 loại ký tự | Biên, không hợp lệ | `Abc12!x` | D-12 |
| `password` | P4 — độ dài 8 (min), đủ 4 loại ký tự | Biên, hợp lệ | `Abcd12!x` | D-13 |
| `password` | P5 — độ dài 9 (min + 1), đủ 4 loại ký tự | Biên, hợp lệ | `Abcd123!x` | D-14 |
| `password` | P6 — thiếu chữ hoa | Không hợp lệ | `abcd123!` | D-15 |
| `password` | P7 — thiếu chữ thường | Không hợp lệ | `ABCD123!` | D-16 |
| `password` | P8 — thiếu chữ số | Không hợp lệ | `Abcdefg!` | D-17 |
| `password` | P9 — thiếu ký tự đặc biệt | Không hợp lệ | `Abcd1234` | D-18 |
| `password` | P10 — chỉ có ký tự đặc biệt ngoài tập (DG-01) | Không hợp lệ | `Abcd123#` | D-19 |
| `password` | P11.1 — có ký tự đặc biệt `@` thuộc tập | Hợp lệ | `Abcd123@` | D-20 |
| `password` | P11.2 — có ký tự đặc biệt `$` thuộc tập | Hợp lệ | `Abcd123$` | D-21 |
| `password` | P11.3 — có ký tự đặc biệt `!` thuộc tập | Hợp lệ | `Abcd123!` | D-22 |
| `password` | P11.4 — có ký tự đặc biệt `%` thuộc tập | Hợp lệ | `Abcd123%` | D-23 |
| `password` | P11.5 — có ký tự đặc biệt `*` thuộc tập | Hợp lệ | `Abcd123*` | D-24 |
| `password` | P11.6 — có ký tự đặc biệt `?` thuộc tập | Hợp lệ | `Abcd123?` | D-25 |
| `password` | P11.7 — có ký tự đặc biệt `&` thuộc tập | Hợp lệ | `Abcd123&` | D-26 |
| `confirm_password` | C1 — trùng `password` | Hợp lệ | `Password123!` | D-01 |
| `confirm_password` | C2 — thiếu field (GAP-01) | Không hợp lệ | (không gửi `confirm_password`) | D-27 |
| `confirm_password` | C3 — khác `password` | Không hợp lệ | `Password123?` | D-28 |
| `confirm_password` | C4 — chỉ khác hoa thường | Biên, không hợp lệ | `password123!` | D-29 |
| Body / `Content-Type` | B1 — JSON hợp lệ | Hợp lệ | body cơ sở | D-01 |
| Body / `Content-Type` | B2 — JSON sai cú pháp | Không hợp lệ | `{"name": "Nguyen Van A", "email": ` | D-30 |

Không lập lớp độ dài tối đa cho `name`, `email`, `password` vì README không quy định (01_analysis mục 1); không lập lớp email trùng (giai đoạn 3) và lớp email khác hoa thường (OPEN-01, giai đoạn 3).

## 2. Bảng test case

| ID | Nhóm kỹ thuật | Tiêu đề | Tiền điều kiện | Request (method, endpoint, header, body) | Kết quả mong đợi (status, body/schema) | Nguồn yêu cầu | Nguồn gốc | Nhãn audit | Lý do audit | Kết quả chạy | Bug ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D-01 | Domain | Đăng ký hợp lệ với body cơ sở | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d01.{{$timestamp}}@domain.com", "password": "Password123!", "confirm_password": "Password123!"}` | 200, `{"message": "User registered successfully", "id": <integer>}` | FR-01; spec 1.1; GAP-01; GAP-08 | AI | | | | |
| D-02 | Domain | Thiếu field `name` | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"email": "d02.{{$timestamp}}@domain.com", "password": "Password123!", "confirm_password": "Password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 ("phải cung cấp Họ Tên"); GAP-05 | AI | | | | |
| D-03 | Domain | `name` rỗng | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "", "email": "d03.{{$timestamp}}@domain.com", "password": "Password123!", "confirm_password": "Password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01; GAP-05 | AI | | | | |
| D-04 | Domain | `name` chỉ gồm khoảng trắng | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "   ", "email": "d04.{{$timestamp}}@domain.com", "password": "Password123!", "confirm_password": "Password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 (diễn giải DG-02); GAP-05 | AI | | | | |
| D-05 | Domain | `name` sai kiểu (số) | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": 12345, "email": "d05.{{$timestamp}}@domain.com", "password": "Password123!", "confirm_password": "Password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); không được 5xx; response JSON | FR-01; spec 1.1 (`name` là chuỗi trong ví dụ); GAP-05 | AI | | | | |
| D-06 | Domain | Thiếu field `email` | — | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "password": "Password123!", "confirm_password": "Password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 ("phải cung cấp Email"); GAP-05 | AI | | | | |
| D-07 | Domain | Email thiếu ký tự `@` | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d07.{{$timestamp}}domain.com", "password": "Password123!", "confirm_password": "Password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 (định dạng `user@domain.com`); GAP-06 | AI | | | | |
| D-08 | Domain | Email thiếu phần tên trước `@` | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "@d08{{$timestamp}}.com", "password": "Password123!", "confirm_password": "Password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 (định dạng `user@domain.com`); GAP-06 | AI | | | | |
| D-09 | Domain | Email thiếu domain sau `@` | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d09.{{$timestamp}}@", "password": "Password123!", "confirm_password": "Password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 (định dạng `user@domain.com`); GAP-06 | AI | | | | |
| D-10 | Domain | Email chứa khoảng trắng | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d10 {{$timestamp}}@domain.com", "password": "Password123!", "confirm_password": "Password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 (định dạng `user@domain.com`); GAP-06 | AI | | | | |
| D-11 | Domain | Thiếu field `password` | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d11.{{$timestamp}}@domain.com", "confirm_password": "Password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 ("phải cung cấp Mật khẩu"); GAP-05 | AI | | | | |
| D-12 | Domain | Mật khẩu 7 ký tự (min − 1), đủ 4 loại ký tự | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d12.{{$timestamp}}@domain.com", "password": "Abc12!x", "confirm_password": "Abc12!x"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 (tối thiểu 8 ký tự); GAP-06 | AI | | | | |
| D-13 | Domain | Mật khẩu đúng 8 ký tự (min), đủ 4 loại ký tự | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d13.{{$timestamp}}@domain.com", "password": "Abcd12!x", "confirm_password": "Abcd12!x"}` | 200, `{"message": "User registered successfully", "id": <integer>}` | FR-01 (tối thiểu 8 ký tự); spec 1.1; GAP-08 | AI | | | | |
| D-14 | Domain | Mật khẩu 9 ký tự (min + 1), đủ 4 loại ký tự | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d14.{{$timestamp}}@domain.com", "password": "Abcd123!x", "confirm_password": "Abcd123!x"}` | 200, `{"message": "User registered successfully", "id": <integer>}` | FR-01; spec 1.1; GAP-08 | AI | | | | |
| D-15 | Domain | Mật khẩu thiếu chữ hoa | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d15.{{$timestamp}}@domain.com", "password": "abcd123!", "confirm_password": "abcd123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 (ít nhất 1 chữ hoa); GAP-06 | AI | | | | |
| D-16 | Domain | Mật khẩu thiếu chữ thường | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d16.{{$timestamp}}@domain.com", "password": "ABCD123!", "confirm_password": "ABCD123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 (ít nhất 1 chữ thường); GAP-06 | AI | | | | |
| D-17 | Domain | Mật khẩu thiếu chữ số | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d17.{{$timestamp}}@domain.com", "password": "Abcdefg!", "confirm_password": "Abcdefg!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 (ít nhất 1 chữ số); GAP-06 | AI | | | | |
| D-18 | Domain | Mật khẩu thiếu ký tự đặc biệt | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d18.{{$timestamp}}@domain.com", "password": "Abcd1234", "confirm_password": "Abcd1234"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 (ít nhất 1 ký tự đặc biệt); GAP-06 | AI | | | | |
| D-19 | Domain | Mật khẩu chỉ có ký tự đặc biệt ngoài tập (`#`) | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d19.{{$timestamp}}@domain.com", "password": "Abcd123#", "confirm_password": "Abcd123#"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 (diễn giải DG-01); GAP-06 | AI | | | | |
| D-20 | Domain | Mật khẩu có ký tự đặc biệt `@` (thuộc tập cho phép) | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d20.{{$timestamp}}@domain.com", "password": "Abcd123@", "confirm_password": "Abcd123@"}` | 200, `{"message": "User registered successfully", "id": <integer>}` | FR-01 (tập ký tự đặc biệt `@ $ ! % * ? &`); spec 1.1; GAP-08 | AI | | | | |
| D-21 | Domain | Mật khẩu có ký tự đặc biệt `$` (thuộc tập cho phép) | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d21.{{$timestamp}}@domain.com", "password": "Abcd123$", "confirm_password": "Abcd123$"}` | 200, `{"message": "User registered successfully", "id": <integer>}` | FR-01 (tập ký tự đặc biệt `@ $ ! % * ? &`); spec 1.1; GAP-08 | AI | | | | |
| D-22 | Domain | Mật khẩu có ký tự đặc biệt `!` (thuộc tập cho phép) | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d22.{{$timestamp}}@domain.com", "password": "Abcd123!", "confirm_password": "Abcd123!"}` | 200, `{"message": "User registered successfully", "id": <integer>}` | FR-01 (tập ký tự đặc biệt `@ $ ! % * ? &`); spec 1.1; GAP-08 | AI | | | | |
| D-23 | Domain | Mật khẩu có ký tự đặc biệt `%` (thuộc tập cho phép) | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d23.{{$timestamp}}@domain.com", "password": "Abcd123%", "confirm_password": "Abcd123%"}` | 200, `{"message": "User registered successfully", "id": <integer>}` | FR-01 (tập ký tự đặc biệt `@ $ ! % * ? &`); spec 1.1; GAP-08 | AI | | | | |
| D-24 | Domain | Mật khẩu có ký tự đặc biệt `*` (thuộc tập cho phép) | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d24.{{$timestamp}}@domain.com", "password": "Abcd123*", "confirm_password": "Abcd123*"}` | 200, `{"message": "User registered successfully", "id": <integer>}` | FR-01 (tập ký tự đặc biệt `@ $ ! % * ? &`); spec 1.1; GAP-08 | AI | | | | |
| D-25 | Domain | Mật khẩu có ký tự đặc biệt `?` (thuộc tập cho phép) | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d25.{{$timestamp}}@domain.com", "password": "Abcd123?", "confirm_password": "Abcd123?"}` | 200, `{"message": "User registered successfully", "id": <integer>}` | FR-01 (tập ký tự đặc biệt `@ $ ! % * ? &`); spec 1.1; GAP-08 | AI | | | | |
| D-26 | Domain | Mật khẩu có ký tự đặc biệt `&` (thuộc tập cho phép) | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d26.{{$timestamp}}@domain.com", "password": "Abcd123&", "confirm_password": "Abcd123&"}` | 200, `{"message": "User registered successfully", "id": <integer>}` | FR-01 (tập ký tự đặc biệt `@ $ ! % * ? &`); spec 1.1; GAP-08 | AI | | | | |
| D-27 | Domain | Thiếu field `confirm_password` | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d27.{{$timestamp}}@domain.com", "password": "Password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 ("phải có trường Xác nhận mật khẩu"); GAP-01; GAP-05 | AI | | | | |
| D-28 | Domain | `confirm_password` khác `password` | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d28.{{$timestamp}}@domain.com", "password": "Password123!", "confirm_password": "Password123?"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 ("từ chối nếu hai trường không khớp"); GAP-01; GAP-05 | AI | | | | |
| D-29 | Domain | `confirm_password` chỉ khác hoa thường | Email chưa tồn tại | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A", "email": "d29.{{$timestamp}}@domain.com", "password": "Password123!", "confirm_password": "password123!"}` | 400 (quy ước HTTP, tài liệu không nêu); response JSON; spec không quy định body lỗi | FR-01 ("hai trường không khớp"); GAP-01; GAP-05 | AI | | | | |
| D-30 | Domain | Body JSON sai cú pháp | — | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body (raw): `{"name": "Nguyen Van A", "email": ` | 400 (quy ước HTTP, tài liệu không nêu); không được 5xx | spec 1.1 (Body JSON); GAP-05 | AI | | | | |

## 3. Kiểm quota nhóm Domain

| Quota | Thực tế | Ghi chú |
| --- | --- | --- |
| 14 | 30 | Vượt quota vì FR-01 có 5 điều kiện mật khẩu tách riêng (mỗi lớp không hợp lệ một test), biên độ dài 7/8/9, 7 test riêng cho từng ký tự đặc biệt hợp lệ (D-20 → D-26, theo phản hồi lượt 1) và trường `confirm_password` mới theo GAP-01. Không có test sinh thêm chỉ để đủ số; giai đoạn 6 sẽ loại trùng nếu có. |

## Ghi chú cho giai đoạn trước

(Không có.)

## Phản hồi người duyệt

### Lượt 1 — 2026-12-08 00:03

> Sửa:
> 1. D-07→D-10: thêm {{$timestamp}} vào giá trị email sai (giữ đúng lớp lỗi), ví dụ `d07.{{$timestamp}}domain.com`, `@d08{{$timestamp}}.com`, `d09.{{$timestamp}}@`, `d10 {{$timestamp}}@domain.com` — tránh pass giả do trùng email khi chạy lại.
> 2. Tách D-20 thành 7 test riêng (mỗi ký tự @ $ ! % * ? & một test), đánh số lại các test sau cho liền mạch; cập nhật bảng phân vùng và kiểm quota.
> 3. Thống nhất cột Tiền điều kiện: các test có email trong body ghi "Email chưa tồn tại".

Thay đổi đã áp dụng:
- D-07 → D-10: email sai định dạng có thêm `{{$timestamp}}`, giữ nguyên lớp lỗi (thiếu `@`, thiếu phần tên, thiếu domain, có khoảng trắng); cập nhật cả bảng phân vùng.
- Tách D-20 (data-driven) thành D-20 → D-26, mỗi test một ký tự `@ $ ! % * ? &`; bảng phân vùng tách P11 thành P11.1 → P11.7.
- Đánh số lại: D-21 → D-27 (thiếu `confirm_password`), D-22 → D-28 (khác `password`), D-23 → D-29 (chỉ khác hoa thường), D-24 → D-30 (JSON sai cú pháp); tiền tố email đổi theo số mới.
- Tiền điều kiện D-07 → D-10 đổi từ "—" thành "Email chưa tồn tại"; D-01 rút gọn thành "Email chưa tồn tại". D-06 (không gửi email) và D-30 (JSON sai cú pháp) giữ "—".
- Kiểm quota: 24 → 30.

### Lượt 2 — 2026-12-08 00:06

> Duyệt

Thay đổi đã áp dụng: không có. Giai đoạn 2 đã duyệt; file không sửa thêm.
