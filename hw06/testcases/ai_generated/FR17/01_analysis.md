# FR17 — POST /api/admin/coupons, DELETE /api/admin/coupons/:id, GET /api/coupons — Giai đoạn 1: Phân tích

| Mục | Giá trị |
| --- | --- |
| Endpoint | (E1) `POST /api/admin/coupons` — thêm mã; (E2) `DELETE /api/admin/coupons/:id` — xóa mã; (E3) `GET /api/coupons` — xem danh sách mã |
| FR | FR-17 |
| Nguồn đọc | `api_specification.md` mục 5.2 (E3), mục 6 (câu chung "yêu cầu `Authorization: Bearer <token>` và quyền Admin"), mục 6.4 (E1, E2), mục 5.1 (apply-coupon — kiểm tác dụng của mã vừa tạo / xóa), mục 1.1, 1.2 (tạo user thường để thử sai quyền); `README.md` mục 1 (tài khoản mặc định), FR-09 (bảng mã mẫu, C1, C2), FR-12, FR-17, mục 9 SEC-01→07; báo cáo chính mục 2.3 (GAP-02, GAP-03 đã có) |
| Cơ sở | — (giai đoạn đầu) |
| Trạng thái | Đã duyệt (2026-12-08 17:23) |

## 1. Tham số

| Tham số | Endpoint | Vị trí | Kiểu | Bắt buộc | Ràng buộc | Nguồn |
| --- | --- | --- | --- | --- | --- | --- |
| `Authorization` | E1, E2, E3 | header | string `Bearer <JWT>` | Có | JWT hợp lệ **và** `role = 'admin'` trong token | spec mục 6 (E1, E2), spec 5.2 (E3, "Dành cho Admin"); README FR-12, FR-17, SEC-02, SEC-03; GAP-02 |
| `Content-Type` | E1 | header | string | Có (body JSON) | `application/json` | spec 6.4 (Body JSON) |
| `code` | E1 | body | string | Có | **Duy nhất**; README không quy định độ dài, ký tự cho phép, phân biệt hoa thường (OPEN-09) | README FR-17; spec 6.4 |
| `type` | E1 | body | string (enum) | Có | Một trong `percent`, `fixed` (DG-08) | README FR-17; spec 6.4 |
| `discount_value` | E1 | body | number | Có | **Dương** (> 0). README không đặt trần cho `percent` (OPEN-08) | README FR-17; spec 6.4 |
| `min_order_amount` | E1 | body | number | Có | **>= 0** | README FR-17; spec 6.4 |
| `expired_at` | E1 | body | string ngày | Có | Ví dụ spec dạng `YYYY-MM-DD`; README chỉ ghi bắt buộc, không nêu định dạng hay cấm ngày quá khứ (DG-09, OPEN-10) | README FR-17; spec 6.4 |
| `max_uses_per_user` | E1 | body | integer | Có | **>= 1**; README không nói phải là số nguyên (DG-10) | README FR-17; spec 6.4 |
| Field thừa (`is_active`, `id`, `used_count`…) | E1 | body | — | Không | Không có trong spec 6.4; không được ghi đè trạng thái do server quản lý (DG-11) | spec 6.4; SEC-06 (cùng nguyên tắc, không trực tiếp) |
| `:id` | E2 | path | integer | Có | `id` của coupon đang tồn tại. Spec không nói cách lấy `id` (response E1 / E3 không được mô tả → GAP-12) | spec 6.4 |

Ghi chú về miền giá trị (dùng cho giai đoạn 2):
- Biên số: `discount_value` −1, 0 (không hợp lệ — README "dương") và 1 (hợp lệ); `min_order_amount` −1 / 0 / 1 (biên `>= 0`); `max_uses_per_user` 0 / 1 / 2 (biên `>= 1`).
- "Bắt buộc" (DG-07): thiếu field, `null`, chuỗi rỗng (với `code`, `type`, `expired_at`) đều là không hợp lệ; mỗi trường một test riêng.
- Sai kiểu: chuỗi số thay số (`"15"`), số thay chuỗi (`code` = 123), giá trị `type` ngoài tập (`amount`, `PERCENT`).
- `code` trùng: trùng mã mẫu (`SAVE10`) và trùng mã vừa tạo trong cùng lần chạy (giai đoạn 3). Mã khác hoa thường (`save10`) → OPEN-09.
- Dữ liệu hợp lệ cho test thành công: `code` sinh động duy nhất; `expired_at` = `2099-12-31` (ví dụ spec 6.4 `2025-01-31` đã quá hạn, xem chiến lược dữ liệu); `type` `fixed` cho test kiểm tác dụng qua apply-coupon (OPEN-04 của FR-09 về làm tròn; xem thêm ghi chú phụ thuộc FR-09 ở mục 5).

## 2. Mã phản hồi

| Tình huống | Endpoint | Status | Body | Nguồn |
| --- | --- | --- | --- | --- |
| Tạo mã thành công | E1 | Tập `[200, 201]` (quy ước HTTP, tài liệu không nêu) | Spec không mô tả response → không assert schema; chỉ kiểm JSON và **có thể** lấy `id` nếu có | spec 6.4; GAP-12 |
| Xóa mã thành công | E2 | Tập `[200, 204]` (quy ước HTTP, tài liệu không nêu) | Spec không mô tả response | spec 6.4; GAP-12 |
| Xem danh sách thành công | E3 | 200 (quy ước HTTP, tài liệu không nêu) | Spec không mô tả cấu trúc; giả định danh sách coupon (DG-12) | spec 5.2; GAP-12 |
| Thiếu token / token không hợp lệ | E1, E2, E3 | Thiếu header: 401; token có nhưng sai: `[401, 403]` (quy ước HTTP, tài liệu không nêu) | spec không quy định body lỗi | spec mục 6, 5.2; README FR-12, SEC-02 |
| Token hợp lệ nhưng `role` không phải admin | E1, E2, E3 | 403 (quy ước HTTP, tài liệu không nêu) | spec không quy định body lỗi | README FR-12, SEC-03; spec mục 6, 5.2; GAP-02 |
| Thiếu field / sai kiểu / vi phạm ràng buộc FR-17 | E1 | 400 (quy ước HTTP, tài liệu không nêu) | spec không quy định body lỗi | README FR-17; GAP-12 |
| `code` trùng | E1 | Tập `[400, 409]` (quy ước HTTP, tài liệu không nêu) | spec không quy định body lỗi | README FR-17 ("duy nhất"); GAP-12 |
| `:id` không tồn tại | E2 | 404 (quy ước HTTP, tài liệu không nêu) | spec không quy định body lỗi | Quy ước HTTP (README không yêu cầu); spec 6.4; GAP-12. **Không** trích FR-17. Nếu nhận 2xx → ghi "lệch quy ước HTTP", không ghi vi phạm FR-17 |
| `:id` sai định dạng (`abc`) | E2 | Tập `[400, 404]` (quy ước HTTP, tài liệu không nêu) | spec không quy định body lỗi | spec 6.4; GAP-12 |
| Body không phải JSON hợp lệ | E1 | 400 (quy ước HTTP, tài liệu không nêu) | spec không quy định body lỗi | spec 6.4 (Body JSON) |
| Mọi lỗi đầu vào | E1, E2, E3 | Không được là 5xx | — | quy ước HTTP, tài liệu không nêu |

## 3. FR / SEC liên quan

| Mã | Nội dung tóm tắt | Áp dụng cho endpoint |
| --- | --- | --- |
| FR-17 | Admin Thêm / Xem / Xóa mã; trường bắt buộc `code` (duy nhất), `type` (percent/fixed), `discount_value` (dương), `expired_at`, `min_order_amount` (>= 0), `max_uses_per_user` (>= 1) | **Có** — yêu cầu chính cho E1, E2, E3. Không có chức năng Sửa (GAP-03) |
| FR-12 | Phân hệ admin chỉ cho `role = 'admin'`; mọi `/api/admin/*` và API ảnh hưởng dữ liệu `POST/PUT/DELETE … /api/coupons` cần token hợp lệ **và** `role = 'admin'` | **Có** — E1, E2 thuộc `/api/admin/*`. E3 là `GET` ngoài `/api/admin`, FR-12 không bao phủ theo đường dẫn → theo spec 5.2 "Dành cho Admin" và FR-17 (GAP-02). README ghi đường dẫn `/api/coupons` cho thao tác ghi, spec dùng `/api/admin/coupons` → test theo spec (GAP-13) |
| FR-09 | Mã dùng ở apply-coupon theo C1–C5; bảng 4 mã mẫu `SAVE10`, `BIGBUY`, `VIP100`, `EXPIRED` | **Gián tiếp** — kiểm tác dụng của E1 / E2 (mã vừa tạo áp được; mã đã xóa không áp được — C1, OPEN-07 của FR-09); trùng `code` với mã mẫu. **Không** xóa mã mẫu (xem chiến lược dữ liệu) |
| FR-01, FR-02 | Đăng ký; đăng nhập trả JWT | **Gián tiếp** — tạo token user thường (`test@eshop.com` hoặc user mới) để thử sai quyền |
| SEC-01 | Mật khẩu không lưu plaintext | **Không** — không xử lý mật khẩu |
| SEC-02 | API có tính bảo mật phải yêu cầu JWT hợp lệ | **Có** — E1, E2, E3 |
| SEC-03 | API Admin kiểm tra `role = 'admin'` trong token | **Có** — E1, E2, E3 (E3 theo GAP-02) |
| SEC-04 | Escape dữ liệu khi hiển thị trên UI | **Gián tiếp** — `code` được hiển thị lại ở Web Admin; ở mức API chỉ kiểm được dữ liệu lưu nguyên văn và response là JSON, không kiểm được việc escape trên UI |
| SEC-05 | Parameterized query | **Có** — `code` (E1), `:id` (E2). Lưu ý: payload SQL trên E2 dùng token admin có thể xóa hàng loạt (ví dụ `0 OR 1=1`) → chỉ dùng payload không phá hủy (OPEN-12) |
| SEC-06 | API cập nhật hồ sơ không cho đổi `role` từ client | **Không trực tiếp** — cùng nguyên tắc cho field thừa ở E1 (DG-11) |
| SEC-07 | OTP đặt lại mật khẩu | **Không** |

## 4. GAP spec ↔ README

| ID | Spec nói | README nói | Kỳ vọng chọn theo | Ghi chú |
| --- | --- | --- | --- | --- |
| GAP-02 | Mục 5.2: `GET /api/coupons` "Dành cho Admin", header Bearer; nằm ở mục 5, ngoài nhóm `/api/admin` (mục 6) | FR-17: Admin có thể **Xem** mã; FR-12 chỉ bao `/api/admin/*` và thao tác ghi | **Spec 5.2 + FR-17**: không token → 401; token user → 403; token admin → 200 | Đã có trong báo cáo chính mục 2.3 |
| GAP-03 | Mục 6.4 chỉ có Thêm, Xóa (và 5.2 Xem) | FR-17 tiêu đề "CRUD" nhưng chỉ liệt kê Thêm / Xem / Xóa | Không test Sửa | Đã có trong báo cáo chính mục 2.3 |
| GAP-12 | Mục 6.4, 5.2 không mô tả response (status, body, có trả `id` hay không) và mã lỗi của cả 3 endpoint | FR-17 nêu ràng buộc trường nhưng không nêu mã HTTP hay body | **README** cho việc *phải từ chối*; mã theo quy ước HTTP: E1 thành công `[200, 201]`, E2 `[200, 204]`, E3 200; lỗi đầu vào 400, trùng `[400, 409]`, `:id` không tồn tại 404 | Test lỗi chỉ kiểm status và response là JSON ("spec không quy định body lỗi"). Không assert schema response thành công của E1, E2; E3 chỉ kiểm theo DG-12. `id` để xóa: lấy từ response E1 nếu có, nếu không thì tìm theo `code` trong E3 |
| GAP-13 | Mục 6.4: thao tác ghi ở `/api/admin/coupons` | FR-12 ghi `POST/PUT/DELETE /api/coupons` | **Spec** cho đường dẫn; quy tắc quyền theo FR-12 (cả hai đường dẫn đều cần token admin) | Không test `POST /api/coupons` (endpoint không có trong spec) |
| GAP-14 | Mục 6.4 chỉ có body ví dụ, không nêu ràng buộc | FR-17 nêu trường bắt buộc, `code` duy nhất, `discount_value` dương, `min_order_amount` >= 0, `max_uses_per_user` >= 1 | **README** | Mỗi ràng buộc là một lớp không hợp lệ ở giai đoạn 2 |

## 5. Diễn giải và điểm mở

| ID | Loại | Nội dung | Cách xử lý trong test |
| --- | --- | --- | --- |
| DG-07 | Diễn giải | "Bắt buộc" (FR-17) = field có mặt, khác `null`; với `code`, `type`, `expired_at` còn phải khác chuỗi rỗng | Mỗi trường thiếu / `null` / rỗng → 400; Nguồn "README FR-17 (diễn giải DG-07)" |
| DG-08 | Diễn giải | `type` chỉ nhận đúng `percent` hoặc `fixed` (chữ thường như README và spec) | Giá trị khác (`amount`) → 400. Chữ hoa (`PERCENT`) → test quan sát, không kỳ vọng cứng (README viết thường nhưng không nói phân biệt hoa thường) |
| DG-09 | Diễn giải | `expired_at` phải là ngày hợp lệ; định dạng theo ví dụ spec `YYYY-MM-DD` | Chuỗi không phải ngày (`abc`, `2025-13-45`) → 400. Định dạng ngày khác nhưng hợp lệ (`31/01/2025`, ISO có giờ) → không kỳ vọng cứng |
| DG-10 | Diễn giải | `max_uses_per_user` là số lần nên phải là số nguyên | `1.5` → 400 (diễn giải); nếu fail thì ghi rõ dựa trên DG-10 |
| DG-11 | Diễn giải | Field thừa trong body E1 (`is_active: 0`, `id`, `used_count`) bị bỏ qua hoặc bị từ chối, không ghi đè trạng thái server quản lý | Gửi `is_active: 0` → nếu tạo thành công thì mã vẫn áp được qua apply-coupon (kiểm sau); 400 cũng chấp nhận |
| DG-12 | Diễn giải | Response E3 là danh sách coupon (mảng, hoặc object chứa mảng), mỗi phần tử có ít nhất `code` | Assertion về nội dung E3 ghi "(giả định DG-12)"; nếu giả định sai thì xét lại trước khi ghi bug |
| OPEN-08 | Điểm mở | `percent` với `discount_value` > 100: README chỉ nói "dương", không đặt trần | Test quan sát (tạo được hay bị từ chối); không kết luận bug |
| OPEN-09 | Điểm mở | Tính duy nhất của `code` có phân biệt hoa thường không (`save10` so với mã mẫu `SAVE10`) | Test quan sát. Ở FR-09 (`20261208-141833_fr09`) apply-coupon so mã phân biệt hoa thường — chỉ ghi để tham khảo, không dùng làm oracle |
| OPEN-10 | Điểm mở | Tạo mã với `expired_at` trong quá khứ: README không cấm (chỉ C2 của FR-09 chặn khi áp dụng) | Không kỳ vọng cứng; FR-09 đã dùng cách này để dựng coupon hết hạn (TC-FR09-021) |
| OPEN-11 | Điểm mở | DELETE là xóa mềm (`is_active = 0`) hay xóa hẳn; sau khi xóa, E3 còn liệt kê mã không; xóa lần 2 trả gì | Kỳ vọng chắc chắn: mã đã xóa **không áp được** (FR-09 C1). Xóa lần 2 → `[404]` nếu xóa hẳn, có thể khác nếu xóa mềm → test quan sát; E3 sau khi xóa → quan sát |
| OPEN-12 | Điểm mở | SQLi trên `:id` của E2 với token admin có thể xóa toàn bộ coupon (kể cả mã mẫu FR-09) nếu có lỗ hổng | Chỉ dùng payload không phá hủy, oracle phân biệt được (ví dụ `id` của mã vừa tạo nối thêm điều kiện luôn sai); không dùng tautology trên DELETE |

Chiến lược dữ liệu (ghi lại cho giai đoạn 3, 7):
- **Body cơ sở của E1** dùng `expired_at` **tương lai** `2099-12-31` (ví dụ spec 6.4 `2025-01-31` đã quá hạn). Ngày quá khứ chỉ dùng trong test OPEN-10. Mọi test tạo mã rồi kiểm qua apply-coupon **phải** dùng ngày tương lai; nếu không, C2 của FR-09 từ chối và test fail giả.
- **Không xóa mã mẫu** (`SAVE10`, `BIGBUY`, `VIP100`, `EXPIRED`): bộ regression FR-09 trong CI dùng các mã này, và dữ liệu không reset nếu không khởi động lại backend. Mọi test xóa dùng coupon tự tạo.
- **Test sai quyền trên E2** (token user, không token, token rác / sai chữ ký / `alg: none`) chỉ nhắm vào coupon **tự tạo trong PRE** của chính test, **không bao giờ** dùng `id` của mã mẫu: BUG-FR01-07 (API admin nhận token role user) có thể lặp lại ở `/api/admin/coupons` và xóa mã mẫu thật, làm hỏng FR-09 và CI. Nếu E2 sai quyền trả 2xx → bước kiểm sau: coupon đó còn hay đã bị xóa (qua E3 bằng token admin, hoặc apply-coupon với mã `fixed`), để ghi mức ảnh hưởng (chỉ trả 2xx hay xóa thật).
- **Test sai quyền trên E1**: nếu trả 2xx → bước kiểm sau: coupon với `code` đã gửi có thật sự được tạo không (qua E3 bằng token admin), để ghi mức ảnh hưởng.
- `code` sinh động một lần trong PRE (ví dụ `F17` + `Date.now()`), lưu biến; không sinh lại ở bước sau.
- `id` để xóa: lấy từ response E1 nếu có, nếu không thì tìm theo `code` trong E3 (GAP-12). Mọi bước dựng dữ liệu có cờ tiền điều kiện.
- Kiểm tác dụng qua apply-coupon (FR-09): dùng coupon `fixed`, `min_order_amount` 0 và user mẫu `{{userToken}}`. Lưu ý từ lần chạy FR-09: apply-coupon có bug công thức `percent` (B9-1) và không kiểm JWT (B9-3) → test FR-17 kiểm tác dụng chỉ dựa vào status / giá trị của mã `fixed`, không dựa vào việc thiếu token bị từ chối.
- Token user thường: `{{userToken}}` (`test@eshop.com`, vai trò user) từ `00 Setup`; token rác / sửa chữ ký / `alg: none` dựng như FR-09.

Phân bổ dự kiến theo endpoint (~35 test, chốt ở giai đoạn 6): E1 ≈ 20 (nhiều tham số, ràng buộc FR-17), E2 ≈ 8 (quyền, `id` không tồn tại / sai định dạng, xóa xong không áp được), E3 ≈ 7 (quyền, nội dung danh sách sau tạo / xóa).

## Ghi chú cho giai đoạn trước

(Không có — giai đoạn đầu.)

## Phản hồi người duyệt

### Lượt 1 — 2026-12-08 17:21

> Phản hồi gate 01_analysis FR-17: chưa duyệt, sửa 3 điểm:
> 1. Spec 6.4 ví dụ expired_at "2025-01-31" đã quá hạn. Ghi rõ trong chiến lược dữ liệu: body cơ sở của E1 dùng expired_at tương lai (2099-12-31); ngày quá khứ chỉ dùng trong test OPEN-10. Test nào tạo mã rồi kiểm qua apply-coupon phải dùng ngày tương lai, nếu không C2 làm fail giả.
> 2. Test sai quyền trên E2 (token user, không token, token sai): chỉ được nhắm vào coupon tự tạo trong PRE, không bao giờ dùng id của mã mẫu — BUG-FR01-07 (API admin nhận token user) có thể lặp lại ở /api/admin/coupons và xóa mã mẫu, làm hỏng FR-09 và CI. Nếu E2 sai quyền trả 2xx, kiểm thêm coupon đó còn hay đã bị xóa (qua E3 hoặc apply-coupon) để ghi mức ảnh hưởng. Tương tự, E1 sai quyền trả 2xx thì kiểm coupon có thật sự được tạo không.
> 3. Ghi chú miền giá trị: discount_value chọn cụ thể -1, 0 (không hợp lệ) và 1 (hợp lệ), bỏ "0,01 hoặc 1". E2 với :id không tồn tại: kỳ vọng 404 theo quy ước HTTP; nếu nhận 2xx thì ghi là lệch quy ước HTTP (README không yêu cầu), Nguồn yêu cầu không trích FR-17.

Thay đổi đã áp dụng:
- Chiến lược dữ liệu: thêm dòng body cơ sở E1 dùng `expired_at` = `2099-12-31` (ví dụ spec `2025-01-31` đã quá hạn); ngày quá khứ chỉ ở test OPEN-10; test kiểm qua apply-coupon bắt buộc ngày tương lai. Ghi chú miền giá trị (dữ liệu hợp lệ) cũng ghi `2099-12-31`.
- Chiến lược dữ liệu: test sai quyền trên E2 chỉ nhắm coupon tự tạo trong PRE, không dùng `id` mã mẫu (rủi ro BUG-FR01-07 lặp lại); E2 / E1 sai quyền trả 2xx → bước kiểm sau xác định coupon đã bị xóa / đã được tạo thật hay không.
- Ghi chú miền giá trị: `discount_value` −1, 0 (không hợp lệ), 1 (hợp lệ). Bảng mã phản hồi, dòng `:id` không tồn tại: 404 theo quy ước HTTP, Nguồn không trích FR-17; 2xx → "lệch quy ước HTTP".

### Lượt 2 — 2026-12-08 17:23

> Duyệt

Thay đổi đã áp dụng: không có. Giai đoạn 1 đã duyệt; file không sửa thêm.
