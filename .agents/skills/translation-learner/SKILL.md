---
name: translation-learner
description: Quy trình đối chiếu bản dịch người dùng đã hiệu đính, trích xuất điểm sáng văn phong và cập nhật chuẩn kiến trúc vào anti-ai-guide, human-samples và từ điển.
---

# Quy Trình Học Tập Từ Bản Hiệu Đính Của Dịch Giả (Post-Edit Learning Workflow)

Kích hoạt khi người dùng yêu cầu: *"so sánh bản tôi sửa", "học tập từ bản dịch này", "cô đọng lại những điểm tôi vừa biên tập để cập nhật cẩm nang"*, hoặc yêu cầu đúc rút kinh nghiệm sau khi người dùng chỉnh sửa một chương truyện.

---

## BƯỚC 1: Phân Tích Đối Chiếu 3 Lớp (Diff Analysis)

1. Đọc và so sánh 3 lớp văn bản:
   - `Bản gốc tiếng Nhật (JP)`
   - `Bản AI dịch ban đầu` (nếu có lưu hoặc đối chiếu trong lịch sử hội thoại)
   - `Bản người dùng đã trực tiếp hiệu đính/chỉnh sửa` (nội dung file `.md` hiện tại)
2. Bóc tách các kỹ thuật người dùng đã thực hiện:
   - Những từ ngữ sáo rỗng / dịch máy nào đã bị người dùng gạch bỏ?
   - Những cách diễn đạt nào được thay thế bằng khẩu ngữ đời thường hiện đại?
   - Cách người dùng ngắt nhịp câu ngắn, dùng liên từ nối và điều tiết nhạc tính như thế nào?

---

## BƯỚC 2: Phân Loại Tri Thức & Cập Nhật Chuẩn Kiến Trúc

AI bắt buộc tuân thủ nghiêm ngặt nguyên tắc phân vai kiến trúc, **tuyệt đối không làm phá vỡ cấu trúc tinh gọn** của các file tham chiếu:

### 1. Cập nhật vào `.agents/references/anti-ai-guide.md` (Sổ tay tra cứu nhanh)
- **Tiêu chí tiếp nhận:** Chỉ áp dụng cho các từ cấm đơn lẻ, cụm từ sáo rỗng (AI-isms), từ ngữ kiếm hiệp/cổ trang cần tránh, hoặc bẫy Translationese có tính quy luật.
- **Quy cách cập nhật:** Bổ sung đúng **1 dòng duy nhất** vào bảng tương ứng:
  - Bảng 1: *Bảng Bài Trừ Văn Dịch Máy (Translationese & AI-isms Blacklist)*
  - Bảng 2: *Bảng Chuyển Đổi Từ Kiếm Hiệp / Cổ Trang Sang Khẩu Ngữ Đời Thường*
- **Quy chuẩn định dạng bắt buộc cho Script Linter (Strict Linter Format):**
  - **Cột 1 (CẤM DÙNG):** Chỉ chứa các từ cấm thuần túy bằng tiếng Việt đặt trong dấu `*...*`, phân cách bằng dấu phẩy `,`. **TUYỆT ĐỐI KHÔNG chèn chữ Hán, chú thích tiếng Nhật hay mở ngoặc giải thích vào Cột 1** (vì Script Linter sẽ quét cơ học chuỗi này). Ví dụ chuẩn: `| *chí bảo, nhất phẩm* | ... |`
  - **Cột 2 (ƯU TIÊN):** Ghi từ ngữ thuần Việt, khẩu ngữ hiện đại gãy gọn thay thế.
  - **Cột 3 (LÝ DO CẤM - nếu có):** Toàn bộ phân tích lý do, ngữ cảnh sử dụng hoặc chữ Hán nguyên tác phải đưa vào cột này.
- ⛔ **ĐIỀU CẤM TUYỆT ĐỐI:** Không chèn các đoạn văn bản dài, không tự ý tạo thêm các mục phân tích tình huống lê thê làm phình to file và loãng sự chú ý của AI khi tra cứu.

### 2. Cập nhật vào `.agents/references/human-samples.md` (Thư viện mẫu Few-Shot)
- **Tiêu chí tiếp nhận:** Một câu văn trọn vẹn, một đoạn đối thoại hoặc độc thoại xuất sắc thể hiện rõ nhịp thở, nhạc tính và ngữ khí đời thường của dịch giả con người.
- **Quy cách cập nhật:** Bổ sung vào cuối file dưới dạng phân cảnh mẫu chuẩn format:
  ```markdown
  ## [Số thứ tự]. [Tên chủ đề / Phân cảnh mẫu] (Chương [số])

  *Mô tả ngắn bối cảnh phân cảnh.*

  - **Bản gốc (JP):**
    > [Trích đoạn tiếng Nhật]

  - **Bản dịch chuẩn người dịch (VI):**
    > [Trích đoạn tiếng Việt chuẩn của người dùng]

  - **Điểm sáng người dịch cần học tập:**
    - [Phân tích ngắn gọn 2-3 gạch đầu dòng về nghệ thuật chọn từ và ngắt câu]
  ```

### 3. Cập nhật vào hệ thống từ điển (Nếu có phát sinh)
- Nếu bản sửa làm rõ cặp xưng hô tương tác mới ➔ Bổ sung vào:
  👉 `.agents/references/relationships.md`
- Nếu có thuật ngữ ma pháp / địa danh / tổ chức / nhân vật mới ➔ Bổ sung vào đúng phân mục trong 11 mục chuẩn tại:
  👉 `.agents/references/glossary.md` (chèn vào đúng bảng của 1 trong 11 phân mục chuẩn hóa, không nối bừa vào cuối file) hoặc `characters.md`

---

## BƯỚC 3: Báo Cáo Kết Quả Đúc Rút

Sau khi cập nhật, AI báo cáo ngắn gọn, rõ ràng cho người dùng:
1. **Tóm tắt điểm sáng cốt lõi:** Những quy tắc vàng và phong cách hành văn đã học được từ bản chỉnh sửa của người dùng.
2. **Báo cáo vị trí cập nhật cụ thể:**
   - Đã thêm từ nào vào bảng nào trong `.agents/references/anti-ai-guide.md` (dòng nào).
   - Đã lưu phân cảnh mẫu nào vào `.agents/references/human-samples.md` (mục mấy).
   - Các thuật ngữ / xưng hô mới đã ghi nhận vào từ điển (nếu có).

