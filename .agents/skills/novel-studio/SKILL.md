---
name: novel-studio
description: Khởi tạo Studio Đọc & Biên Tập Trực Quan (Interactive Light Novel Reader & Studio) và Micro Server cục bộ cố định ở cổng 3006, hỗ trợ đọc toàn bộ chương, chuyển đổi chương động, chỉnh sửa trực tiếp tại chỗ (inline editing), mở Drawer gợi ý biên tập tinh gọn sát gốc từ BTV và tự động lưu 100% vào file [số].md.
---

# Kỹ Năng Studio Đọc & Biên Tập Trực Quan (Novel Studio Skill)

Kỹ năng này chuyên trách tầng hiển thị (Presentation & Tooling Layer) cho dự án dịch tiểu thuyết: biến file bản dịch Markdown `[số].md` và file thẩm định `.agents/resources/[số].audit.json` thành một ứng dụng Web Studio đọc và chỉnh sửa tương tác trực tiếp chạy trên cổng cục bộ `http://localhost:3006`.

---

## 1. Kiến Trúc Hoạt Động (Architecture)

Quy trình sử dụng bộ đôi công cụ:
1. **`generate_reader_editor.py`**:
   - Đọc file `[số].md` và `.agents/resources/[số].audit.json`.
   - Phân tích thành các khối đoạn văn (Paragraph Blocks) với typography chuẩn Web Novel (chỉnh được font Serif/Sans, cỡ chữ, độ rộng trang).
   - Tự động ánh xạ từng đề xuất của Subagent vào đúng đoạn văn bản tương ứng (`💡 Đề xuất #X`).
   - Hỗ trợ gõ phím trực tiếp vào đoạn văn để sửa tại chỗ (Direct Inline Editing), hiển thị viền xanh `border-emerald` và nút `↺ Hoàn tác`.
   - Tích hợp **Drawer trượt cố định từ cạnh phải màn hình** hiển thị chi tiết gợi ý của Subagent (So sánh trước/sau, lý do, tham chiếu) kèm nút `⚡ Áp Dụng Ngay`, `✍️ Áp Dụng & Sửa Thêm` và hoàn tác độc lập.
   - Hỗ trợ đổi chương động trực tiếp trên Header: quét thời gian thực toàn bộ danh sách chương trong dự án mỗi khi mở menu.
2. **`serve_editor.py`**:
   - Micro HTTP Server cục bộ (chỉ dùng thư viện chuẩn Python, không cần cài đặt thêm).
   - Cố định cổng mạng ở `http://localhost:3006`.
   - **Cơ chế tự động dọn sạch tiến trình cũ:** Tự động quét và đóng toàn bộ các tiến trình cũ đang chiếm cổng 3006 trước khi bind cổng mới, ngăn chặn 100% tình trạng tranh chấp cổng hoặc cache ngầm.
   - Hỗ trợ cờ `--stop` để dừng toàn bộ server bất kỳ lúc nào: `python -B .agents/skills/novel-studio/scripts/serve_editor.py --stop`.
   - Tự động nhận diện thư mục gốc dự án động (dynamic root detection), không đặt cứng đường dẫn, bảo đảm di chuyển giữa các dự án hoạt động ngay.
   - Endpoint `GET /api/chapters`: Quét động và nạp lại toàn bộ danh sách chương truyện có trong dự án theo thời gian thực (tự động kiểm tra file `.audit.json` trong `.agents/resources/`).
   - Endpoint `GET /api/content?chapter=[số]`: Nạp nội dung, phân đoạn và gợi ý của bất kỳ chương nào được chọn.
   - Endpoint `POST /api/save`: Ghi đè trực tiếp vào file `[số].md` tương ứng trên ổ đĩa và tự động kích hoạt `linter.py [số].md` kiểm tra đạt 0 lỗi.
   - Endpoint `POST /api/shutdown`: Đóng server an toàn khi hoàn tất.
3. **`stop_editor.py`**:
   - Kịch bản độc lập một chạm để dừng và giải phóng hoàn toàn cổng 3006:
     ```bash
     python -B .agents/skills/novel-studio/scripts/stop_editor.py
     ```

---

## 2. Quy Trình Vận Hành Của Main Agent (Workflow)

Sau khi Subagent `novel-editor` hoàn tất kiểm toán và tạo file `.agents/resources/[số].audit.json`:

1. **Bước 1 — Sinh file giao diện HTML:**
   ```bash
   python -B .agents/skills/novel-studio/scripts/generate_reader_editor.py [số] [số].md .agents/resources/[số].audit.json "<artifactDir>/reader_chapter_[số].html" 3006
   ```
2. **Bước 2 — Khởi chạy Micro Local Server trên cổng 3006 (Chạy ngầm):**
   - Main Agent dùng `run_command` với tham số `IsDaemon: true`:
   ```bash
   python -B .agents/skills/novel-studio/scripts/serve_editor.py [số] --port 3006 --html-path "<artifactDir>/reader_chapter_[số].html"
   ```
3. **Bước 3 — Xuất báo cáo hoàn tất tổng hợp:**
   - Đưa link `http://localhost:3006` vào báo cáo hoàn tất chương để người dùng trực tiếp trải nghiệm và hiệu đính theo ý muốn.

