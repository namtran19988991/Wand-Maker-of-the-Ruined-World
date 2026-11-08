---
trigger: always_on
description: "Quy tắc dịch thuật cốt lõi: 100% nội dung, khớp gốc tối đa, ngôi kể, quy chuẩn dấu câu, kiểm định QA, định dạng file đầu ra và báo cáo kết quả."
---

# Quy Tắc Dịch Thuật Cốt Lõi (Core Translation Rules)

File này quy định các tiêu chuẩn bắt buộc cho mọi tác vụ dịch thuật trong toàn bộ dự án.

---

## 1. Nguyên Tắc Trung Thành & Khớp Bản Gốc Nhất Có Thể

- **Ngôn ngữ đích**: Tiếng Việt (`vi`).
- **Dịch đủ 100% & Khớp gốc tối đa**: Dịch trọn vẹn toàn bộ nội dung, cố gắng giữ nguyên ý tứ, ngữ khí và câu chữ của bản gốc nhất có thể. Tuyệt đối **không tóm tắt, không lược bỏ, không tự ý phóng tác** thêm thắt tình tiết hay dùng từ ngữ biến tấu làm cách diễn đạt trở nên quá khác so với bản gốc.
- **Giữ nguyên ngôi kể**: Giữ chính xác ngôi kể (ngôi thứ nhất, ngôi thứ ba, điểm nhìn trần thuật) như bản gốc.
- **Giữ nguyên cấu trúc văn bản**:
  - Giữ nguyên sự phân chia đoạn văn. Các đoạn văn bản cách nhau **một dòng trống**.
  - Các đoạn chuyển cảnh, đổi bối cảnh hoặc dấu ngắt mang ý nghĩa phân cách trong nguyên tác được quy chuẩn hóa bằng: `* * *`
- **Không chèn giải thích/bình luận**: Tuyệt đối không tự ý thêm các lời bình, chú thích của AI hay lời giải thích vào trong mạch truyện.

---

## 2. Quy Chuẩn Dấu Câu & Ký Tự

- **Hội thoại trực tiếp**: Bắt buộc đặt trong dấu ngoặc kép chuẩn `""` (Ví dụ: `"Chào buổi sáng!"`). **Tuyệt đối không dùng** dấu ngoặc vuông/ngoặc kép kiểu Nhật (`「」`).
- **Dấu ba chấm**: Chuyển đổi toàn bộ `……` kiểu Nhật thành `...` chuẩn tiếng Việt.
- **Dấu gạch ngang**: **Tuyệt đối không** sử dụng dấu gạch ngang dài (“—”) bừa bãi trong kết quả đầu ra. Hãy ngắt câu tự nhiên hoặc dùng dấu phẩy/chấm lửng phù hợp ngữ pháp tiếng Việt.
- **Suy nghĩ hoặc độc thoại nội tâm**: Đặt trong dấu ngoặc đơn `()` (Ví dụ: `(Không ổn rồi...)`), không lồng dấu ngoặc kép bên trong.
- **Dấu `『』` định danh & Từ tượng thanh**: Tuân thủ nghiêm ngặt cẩm nang tại `.agents/references/style-guide.md`.

---

## 3. Quy Chuẩn Kiểm Định (QA), Chạy Linter Cơ Học & Báo Cáo Kết Quả

- **Kiểm định cưỡng chế bằng Linter Script trước khi xuất xưởng:**
  - Sau khi ghi file `.md`, AI bắt buộc dùng `run_command` chạy script kiểm định tự động:
    ```bash
    python .agents/skills/novel-translator/scripts/linter.py [số].md
    ```
  - Nếu script báo có vi phạm (> 0 errors), AI **tuyệt đối không được phép báo hoàn thành** mà phải dùng `edit_file` sửa hết toàn bộ các dòng vi phạm cho đến khi kết quả đạt `0 errors`.
- **Rà soát bắt buộc qua QA Checklist:**
  - Đối chiếu toàn diện bản dịch với bảng kiểm định tại:
    👉 `.agents/skills/novel-translator/checklist.md`
  - Đảm bảo toàn bộ 7 tiêu chí trong checklist đã được đáp ứng trọn vẹn.
- **Quy chuẩn lưu file chương truyện & tài nguyên phụ trợ:**
  - **Thư mục gốc workspace:** Chỉ lưu các file chương truyện dịch chuẩn theo định dạng số thứ tự: `1.md`, `85.md`, `120.md`...
  - **Thư mục tài nguyên phụ trợ (`.agents/resources/`):** Toàn bộ các file phụ trợ phục vụ quá trình dịch và kiểm toán bao gồm nguyên tác tiếng Nhật (`[số]_jp.txt`), phân đoạn song ngữ (`[số].aligned.json`) và file đề xuất kiểm toán (`[số].audit.json`) **bắt buộc** được lưu tập trung tại `.agents/resources/` nhằm giữ cho thư mục gốc luôn ngăn nắp, tinh gọn.
  - Tiêu đề đầu file bắt buộc theo định dạng:
    ```markdown
    # Chương [số]: [Tên chương]
    ```
  - Tên chương không viết hoa tất cả các từ mà chỉ viết hoa đầu câu, tên riêng, biệt danh hoặc danh từ riêng.
- **Quy chuẩn phản hồi trong khung chat & Luồng bàn giao hoàn tất chương:**
  - **Luồng vận hành chuẩn:**
    1. Main Agent dịch hoàn tất nội dung, tự chạy Linter Script cơ học (`linter.py`) đạt `0 errors`.
    2. Chuyển qua Subagent `novel-editor` đối chiếu song ngữ độc lập từ `aligned.json` (bắt lỗi diễn đạt lê thê so với bản gốc, tô vẽ quá đà, dùng từ biến tấu làm khác bản gốc hoặc vi phạm từ cấm trong `anti-ai-guide.md`, đề xuất sửa lại cho tinh gọn sát gốc); Subagent xuất file `.agents/resources/[số].audit.json`.
    3. Main Agent đọc `.agents/resources/[số].audit.json`, kích hoạt skill `novel-studio` chạy ngầm Micro Server cố định trên cổng 3006 và sinh HTML Studio (`generate_reader_editor.py` & `serve_editor.py`).
    4. Main Agent xuất báo cáo hoàn tất tổng hợp ngay trong cùng lượt phản hồi cho người dùng.
  - **Nội dung phản hồi trong khung Chat:**
    - **Tuyệt đối không** paste lại toàn bộ nội dung chương dài vào khung chat mà ghi trực tiếp vào file `[số].md`.
    - **No Double-Summary:** Không in lại toàn bộ danh sách chi tiết các đề xuất dài dòng vào Chat.
    - Mở đầu bằng đúng cú pháp xác nhận tuân thủ:
      > `"Tôi xác nhận đã tuân thủ đúng theo rules và skills để hoàn tất dịch thuật cho chương # Chương [số]: [Tên chương]"`
    - Báo cáo kết quả chạy Linter Script (0 lỗi) và tóm tắt các công việc đã thực hiện theo các đầu mục từ checklist.
    - Báo cáo tóm tắt kết quả kiểm toán từ Subagent (Tổng số gợi ý tinh gọn sát gốc, nhận xét tổng quan của BTV).
    - Cung cấp đường link mở Studio Đọc & Biên Tập:
      > 👉 **Mở trình đọc & sửa trực tiếp:** [http://localhost:3006](http://localhost:3006)  
      > *(Hoặc mở file HTML Artifact: `reader_chapter_[số].html`)*
