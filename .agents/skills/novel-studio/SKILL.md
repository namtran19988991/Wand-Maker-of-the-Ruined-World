---
name: novel-studio
description: Mở Studio cục bộ để đọc bản dịch, xem đề xuất BTV, chuyển chương và lưu hiệu đính vào Markdown. Cổng mặc định là 3006.
---

# Mở Studio đọc và biên tập

Dùng khi có file chương `[số].md` và audit hợp lệ khớp bản dịch. Studio hiển thị đề xuất cho người dùng tự quyết định và chạy linter khi họ lưu. Các lệnh chạy từ gốc workspace với Python như trong [sổ tay CLI](../../references/tooling-guide.md).

1. Chọn đường dẫn HTML trong thư mục làm việc có quyền ghi. **Ưu tiên lưu vào thư mục Artifacts của phiên chat Antigravity** (`<artifactDir>/reader_chapter_[số].html`, ví dụ `<appDataDir>\brain\<conversation-id>\reader_chapter_[số].html`) để tránh làm bẩn thư mục tài nguyên và repository dự án. Nếu không có thư mục artifact thì dùng `.agents/resources/reader_chapter_[số].html`.
2. Kiểm tra `http://127.0.0.1:3006/api/status`. Nếu là `novel-studio` của workspace này, dùng lại và xác minh chương đã nạp qua `http://127.0.0.1:3006/api/content?chapter=[số]` (không cần mở đọc mã nguồn `serve_editor.py`), rồi mở chương với `/?chapter=[số]` hoặc bộ chọn chương. Nếu cổng rảnh, chạy lệnh dưới. Nếu cổng bận do dịch vụ khác, chọn cổng loopback còn trống và dùng cùng cổng trong cả hai lệnh.
3. Sinh HTML và khởi chạy server ở chế độ nền hoặc trong phiên lệnh có thể theo dõi. Dùng cơ chế của môi trường. Ví dụ trên Windows, nếu dùng `Start-Process` thì khởi chạy ẩn. Chỉ báo URL sau khi `/api/status` và `/api/content?chapter=[số]` xác nhận đúng dịch vụ, workspace và chương.

```powershell
python -B .agents/skills/novel-studio/scripts/generate_reader_editor.py [số] [số].md .agents/resources/[số].audit.json <đường_dẫn_html> 3006
python -B .agents/skills/novel-studio/scripts/serve_editor.py [số] --port 3006 --html-path <đường_dẫn_html>
```

Lúc cần dừng, dùng:
```powershell
python -B .agents/skills/novel-studio/scripts/serve_editor.py --stop --port 3006
# Hoặc dùng kịch bản dừng nhanh:
python -B .agents/skills/novel-studio/scripts/stop_editor.py 3006
# Nếu cổng bị tiến trình khác chiếm hoặc muốn cưỡng chế giải phóng:
python -B .agents/skills/novel-studio/scripts/serve_editor.py --stop --port 3006 --force
```
Lệnh sẽ gửi yêu cầu tắt an toàn qua `/api/shutdown` hoặc tự động giải phóng cổng 3006 nếu bị tiến trình cũ/bên ngoài chiếm giữ. Khi không chạy hoặc không truy cập được server, bàn giao Markdown và audit. Nếu HTML đã sinh, có thể gửi thêm file đó để đọc. Chức năng lưu trực tiếp cần server hoạt động.
