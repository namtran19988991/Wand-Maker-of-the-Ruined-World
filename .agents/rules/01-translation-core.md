---
trigger: always_on
description: "Quy tắc dịch thuật cốt lõi: 100% nội dung, ngôi kể, quy chuẩn dấu câu, kiểm định QA, định dạng file đầu ra và báo cáo kết quả."
---

# Quy Tắc Dịch Thuật Cốt Lõi (Core Translation Rules)

File này quy định các tiêu chuẩn bắt buộc cho mọi tác vụ dịch thuật trong toàn bộ dự án.

---

## 1. Nguyên Tắc Trung Thành & Đầy Đủ

- **Ngôn ngữ đích**: Tiếng Việt (`vi`).
- **Dịch đủ 100%**: Dịch trọn vẹn toàn bộ nội dung, tuyệt đối **không tóm tắt, không lược bỏ, không tự ý phóng tác** thêm thắt tình tiết.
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
- **Quy chuẩn lưu file chương truyện:**
  - Mỗi chương được lưu thành một file `.md` riêng biệt theo số thứ tự chương: `1.md`, `85.md`, `120.md`... tại thư mục gốc workspace.
  - Tiêu đề đầu file bắt buộc theo định dạng:
    ```markdown
    # Chương [số]: [Tên chương]
    ```
  - Tên chương không viết hoa tất cả các từ mà chỉ viết hoa đầu câu, tên riêng, biệt danh hoặc danh từ riêng.
- **Quy chuẩn phản hồi trong khung chat & Chốt chặn kiểm định 2 tầng:**
  - **Ở giai đoạn kiểm toán văn phong (Tầng 2):** Khi Subagent hoàn tất kiểm toán, AI **bắt buộc kích hoạt skill `artifact-reporting` để xuất Native Artifact Báo Cáo `<artifactDir>/audit_report_chapter_[số].md`** kèm hệ thống checkbox `- [ ]` và metadata `ArtifactMetadata`. Trong khung Chat, AI **tuyệt đối không in lại toàn bộ danh sách đề xuất (No Double-Summary)** mà chỉ gửi link mở Native Artifact kèm thông báo ngắn (3-4 dòng), đồng thời **dừng lượt ngay lập tức** để chờ người dùng duyệt. Tuyệt đối không tự ý áp dụng đề xuất khi người dùng chưa đồng ý.
  - **Sau khi người dùng đã duyệt và chương hoàn tất:**
    - **Tuyệt đối không** paste lại toàn bộ nội dung chương dài vào khung chat mà ghi trực tiếp vào file `.md`.
    - Phản hồi ngắn gọn bằng đúng cú pháp:
      > `"Tôi xác nhận đã tuân thủ đúng theo rules và skills để hoàn tất dịch thuật cho chương # Chương [số]: [Tên chương]"`
    - Kèm báo cáo kết quả chạy Linter Script (0 lỗi) và tóm tắt các công việc đã thực hiện theo các đầu mục từ checklist.
