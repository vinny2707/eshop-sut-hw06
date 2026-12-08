# HW06 — AI Critique

| Nội dung | Giá trị |
| --- | --- |
| MSSV | 23120409 |
| Họ và tên | Nguyễn Khắc Vượng |
| AI tool / model đã đánh giá | Claude Code (desktop app, tab Code) — model Claude Opus 5.5 (`claude-opus-5-5`) |
| Artifact ID / Log ID liên quan | ART-006, ART-010, ART-015, ART-016; AI-014 → AI-027, AI-079 → AI-081 |
| Số từ của đoạn cuối | 272 |

Đây là AI Critique theo mục 10 của đề HW06 (200–300 từ), trả lời: AI sai, thiên lệch hoặc thiếu ở đâu? Vì sao AI không phát hiện? Nguyên tắc rút ra khi làm việc với AI. Đoạn hoàn chỉnh được chép vào báo cáo chính mục 12.1.

## Đoạn phản biện cuối cùng — 200–300 từ

AI sai nhiều nhất ở chỗ không hiểu môi trường chạy thật. Ở FR-01, 23/50 test do AI sinh phải sửa: AI dùng `{{$timestamp}}` mà không biết giá trị bị tính lại ở mỗi request, gom bảy ký tự đặc biệt vào một request mà Newman không chạy được như vậy, và viết test dựa vào chính hành vi đang nghi là bug (GAP-01). AI cũng có xu hướng mở rộng phạm vi sang FR-19, SEC-01 khi không được yêu cầu. Ở FR-17, script export do AI viết sinh sai ba test (039, 042, EXT-05). Quan trọng hơn, AI không sinh test nào phát hiện lỗi body không phải JSON làm server trả trang HTML lộ stack trace (BUG-FR01-08); tôi chỉ tìm ra lỗi này nhờ test bổ sung. AI bỏ sót vì nó suy luận từ đặc tả, mà đặc tả không mô tả body lỗi; nó mặc định SUT xử lý đầu vào đúng và không tự chạy thử để kiểm chứng giả định của mình. Nó cũng không nghi ngờ output của chính script nó viết. Nguyên tắc tôi rút ra: phải dẫn AI theo từng bước của kỹ thuật kiểm thử, có điểm dừng duyệt sau mỗi bước; lấy README làm oracle và ghi rõ chỗ đặc tả mơ hồ thay vì để AI tự đoán; chỉ tin kết quả đã chạy thật. Khi tôi đưa các lỗi đã gặp vào quy tắc của skill, tỉ lệ test VALID tăng từ 54 % (FR-01) lên 74 % (FR-09) và 90 % (FR-17). AI không tự giỏi lên; nó tốt hơn vì người dùng ràng buộc nó chặt hơn.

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
