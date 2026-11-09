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

## 3. Quy Chuẩn Kiểm Định, Lưu Trữ & Báo Cáo Đầu Ra

- **Kiểm định chất lượng 2 tầng bắt buộc:**
  - **Tầng 1 (Cơ học):** Bản dịch bắt buộc phải được quét bằng Linter Script (`linter.py`) và đạt tuyệt đối `0 errors` trước khi được phép bàn giao.
  - **Tầng 2 (Nghiệp vụ):** Bắt buộc phải có kết quả đối chiếu song ngữ độc lập từ Subagent `novel-editor` (bắt lỗi diễn đạt lê thê, tô vẽ quá đà hoặc vi phạm từ cấm so với bản gốc).
  - **Nguyên tắc phân quyền quyết định audit:** Main Agent tuyệt đối **không tự ý trực tiếp sửa đổi** file `[số].md` theo kết quả audit. Việc quyết định áp dụng hay bỏ qua từng đề xuất thuộc toàn quyền của Người Dùng (thao tác trực tiếp trên Web Studio).
  - Đối chiếu toàn diện với bảng kiểm định tại 👉 `.agents/skills/novel-translator/checklist.md`.
- **Quy chuẩn lưu trữ file:**
  - **Thư mục gốc workspace:** Chỉ lưu duy nhất file chương truyện dịch chuẩn theo định dạng số thứ tự: `1.md`, `85.md`, `120.md`...
  - **Thư mục tài nguyên phụ trợ (`.agents/resources/`):** Toàn bộ file trung gian phục vụ dịch và kiểm toán (`[số]_jp.txt`, `[số].aligned.json`, `[số].audit.json`) bắt buộc lưu tại đây để giữ thư mục gốc luôn ngăn nắp.
  - Tiêu đề đầu file bắt buộc: `# Chương [số]: [Tên chương]` (chỉ viết hoa đầu câu, tên riêng hoặc danh từ riêng).
- **Quy chuẩn phản hồi trong khung Chat (Gọn gàng & Trực quan):**
  - **Tuyệt đối không** dán lại toàn bộ nội dung chương dài hay danh sách đề xuất chi tiết vào khung Chat (No Double-Summary). Mọi nội dung đọc và chỉnh sửa đều thực hiện qua Web Studio.
  - Cấu trúc phản hồi bắt buộc gồm 4 phần:
    1. Cú pháp xác nhận chuẩn:
       > `"Tôi xác nhận đã tuân thủ đúng theo rules và skills để hoàn tất dịch thuật cho chương # Chương [số]: [Tên chương]"`
    2. Tóm tắt kết quả Linter cơ học (đạt 0 lỗi) và checklist kiểm định.
    3. Tóm tắt kết quả kiểm toán từ Subagent BTV (tổng số đề xuất tinh gọn sát gốc, nhận xét tổng quan).
    4. Đường link mở Studio Đọc & Biên Tập trực quan:
       > 👉 **Mở trình đọc & sửa trực tiếp:** [http://localhost:3006](http://localhost:3006)  
       > *(Hoặc mở file HTML Artifact: `reader_chapter_[số].html`)*
