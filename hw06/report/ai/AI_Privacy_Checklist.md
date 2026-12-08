# HW06 — Bảng kiểm Quyền riêng tư và Sử dụng AI Có trách nhiệm

Khoa Công nghệ Thông tin (FIT) — Trường Đại học Khoa học Tự nhiên (HCMUS)

> Theo AI-05, chính sách AI 2026 v1.0. Đánh dấu khi đã tự xác nhận theo thực tế; mục không áp dụng ghi ở bảng "Bằng chứng kiểm tra".

## 1. Trước khi dùng AI

- [x] Đã xác nhận Cấp độ AI cho bài tập này.
- [x] Dùng tài khoản Claude Pro tự chọn (không phải tài khoản cá nhân).
- [x] Đã đọc Thoả thuận AI của môn học.
- [x] Hiểu rõ artifact nào KHÔNG được sinh bằng AI (header `X-Student-Id` trên console, Newman run output, sơ đồ test generator).

**Cấp độ AI 1–5 / nguồn:** Cấp 4 (tách biệt với Bloom-AI G9.2, G9.3, G9.4, G9.5 của đề).

## 2. Trong khi dùng AI

- [x] Không nhập dữ liệu cá nhân của bạn, khách hàng, bệnh nhân.
- [x] Không paste nguyên si tài liệu có bản quyền lên AI.
- [x] Không paste code công ty / code open-source giới hạn license.
- [x] Đã ghi mọi prompt + phản hồi AI vào [prompt_log.md](prompt_log.md) có timestamp.

**Ghi chú dữ liệu và quyền sử dụng:** dữ liệu test là dữ liệu tổng hợp (email sinh theo thời điểm, coupon tự tạo, tài khoản seed của SUT); SUT `ttbhanh/eshop-sut` do môn học cung cấp, chạy trên localhost. Mật khẩu chỉ nằm trong biến environment kiểu secret, không ghi vào prompt hay báo cáo. Không đưa dữ liệu cá nhân thật cho AI; IP trong ảnh mock server đã được che.

## 3. Trước khi nộp bài

- [x] Mọi artifact AI sinh đã được gắn tag trong [AI Audit Report](AI_Audit_Report.md).
- [x] Mọi trích dẫn AI đã được xác minh (nguồn thực sự tồn tại).
- [x] Mọi code AI sinh đã được thực thi và test.
- [x] AI Critique 200–300 chữ đã có trong báo cáo.
- [x] Đoạn Mandatory Disclosure ở cuối báo cáo.
- [x] Đính kèm [AI Use Disclosure Form](AI_Disclosure_Form.md).
- [x] Sẵn sàng cho vấn đáp ngẫu nhiên 5–7 phút tuần kế nộp bài.

**Bằng chứng kiểm tra:**

| Hạng mục | File / mục / ghi chú |
| --- | --- |
| Tag artifact và verdict | [AI_Audit_Report.md](AI_Audit_Report.md) mục 3: ART-001 → ART-020 có verdict và lý do; mục 4: 9 VALID, 0 INVALID, 11 INCOMPLETE; nhãn từng test trong `testcases/audited/FR0x_audited.md` |
| Xác minh trích dẫn | Trích dẫn [1] (Claude Opus 5.5) trong [AI_Disclosure_Form.md](AI_Disclosure_Form.md) mục 6; tài liệu tham khảo báo cáo chính mục 12.3 là đề HW06 và repo SUT `ttbhanh/eshop-sut`, đều mở được |
| Thực thi và test code AI sinh | Collection chạy bằng Newman (`newman/reports/`: FR-01 `20261208-093537_fr01`, FR-09 `20261208-141833_fr09`, FR-17 `20261208-222738_fr17`); workflow CI chạy trên GitHub Actions (run #10 pass, #12 fail, #13 pass — [CICD_Report.md](../CICD_Report.md)); OpenAPI lint Redocly 0 lỗi; `build_excel.py` chạy và đối chiếu báo cáo mục 8 |
| AI Critique và Mandatory Disclosure | Critique 272 từ: [AI_Critique_Report.md](AI_Critique_Report.md), chép vào báo cáo chính mục 12.1; Mandatory Disclosure: báo cáo chính mục 13 (cuối báo cáo) và [AI_Audit_Report.md](AI_Audit_Report.md) mục 6 |
| Mục chưa đạt / không áp dụng | Không có |

## 4. Cam đoan cuối cùng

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
