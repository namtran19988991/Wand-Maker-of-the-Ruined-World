---
trigger: always_on
description: "Quy tắc dịch thuật cốt lõi: 100% nội dung, ngôi kể, quy chuẩn dấu câu và định dạng file đầu ra."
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

## 2. Quy Tắc Văn Phong (Style)
- Câu văn phải **mạch lạc, liền mạch, dễ đọc** phù hợp với văn phong tiếng Việt.
- **Diễn đạt cấu trúc câu tự nhiên, mượt mà và thuần phong cách Light Novel từ Nhật Bản**:
  - Câu văn phải diễn đạt trọn vẹn ý nghĩa, mạch lạc, uyển chuyển theo lối hành văn tiếng Việt hiện đại, phù hợp với bối cảnh Fantasy, không được quá tối giản hay cộc lốc.
  - Ưu tiên sự mượt mà, tự nhiên trong diễn đạt, thể hiện được cảm xúc của nhân vật (cả nội tâm và lời thoại), đồng thời đảm bảo trung thành với nội dung nguyên tác muốn truyền tải.
- **Bám sát dung lượng thông tin gốc (Fidelity - Không thêm thắt)**:
  - Câu từ có thể diễn đạt uyển chuyển cho tự nhiên, nhưng **tuyệt đối không được khác biệt lớn so với bản gốc**.
  - **Cấm bôi vẽ / phóng tác (No Over-Embellishment - MỨC CAO NHẤT):** 
    - **Không cần tô vẽ thêm nội dung. Câu văn cần gãy gọn, đủ ý. Tuyệt đối không chứa các từ ngữ thể hiện cảm xúc thừa thãi như *"sướng rơn cả người"*, *"mũi phổng cả lên"*...**
    - Câu văn phải ngắn gọn, đủ ý. Không thêm những từ ngữ phóng đại, kéo dài, cường điệu hóa cảm xúc hay hành động nhân vật, giữ cho câu văn gần gũi với giọng văn của tác giả.
    - Sử dụng những từ ngữ thông dụng trong cuộc sống đời thường, không dùng những từ ngữ phức tạp, quá trang trọng, khó hiểu hoặc không phù hợp với ngữ cảnh.
    - Tuyệt đối không tự ý thêm các trạng từ, tính từ hoa mỹ, sến sẩm, hoặc những từ làm kéo dài nội dung không cần thiết mà nguyên tác không có (Chi tiết các mẫu đối chiếu thực tế xem tại `references/anti-ai-guide.md`).
- **Bảo tồn trọn vẹn ngữ khí & cảm xúc nội tâm (Emotional Tone Matching)**:
  - Phải đặt mình vào đúng tâm trạng và quan hệ của nhân vật để chọn giọng điệu cho phù hợp.

---

## 3. Quy Chuẩn Dấu Câu & Ký Tự

- **Hội thoại trực tiếp**: Bắt buộc đặt trong dấu ngoặc kép chuẩn `""` (Ví dụ: `"Chào buổi sáng!"`). **Tuyệt đối không dùng** dấu ngoặc vuông/ngoặc kép kiểu Nhật (`「」`).
- **Dấu ba chấm**: Chuyển đổi toàn bộ `……` kiểu Nhật thành `...` chuẩn tiếng Việt.
- **Dấu gạch ngang**: **Tuyệt đối không** sử dụng dấu gạch ngang dài (“—”) bừa bãi trong kết quả đầu ra. Hãy ngắt câu tự nhiên hoặc dùng dấu phẩy/chấm lửng phù hợp ngữ pháp tiếng Việt.
- **Suy nghĩ hoặc độc thoại nội tâm**: Đặt trong dấu ngoặc đơn `()` (Ví dụ: `(Không ổn rồi...)`), không lồng dấu ngoặc kép bên trong.
- **Dấu `『』` định danh & Từ tượng thanh**: Tuân thủ nghiêm ngặt cẩm nang tại `references/style-guide.md`.

---

## 4. Định Dạng File Đầu Ra (Output Format)

- Mỗi chương truyện được lưu thành một file `.md` riêng biệt theo số thứ tự chương:
  - Ví dụ: Chương 1 → `1.md`, Chương 85 → `85.md`, Chương 120 → `120.md`.
- Tiêu đề đầu chương bắt buộc theo định dạng:
  ```markdown
  # Chương [số]: [Tên chương]
  ```
- Kết quả trả về trong khung chat chỉ cần tóm tắt kết quả dịch và xác nhận kiểm tra, **không cần paste lại toàn bộ nội dung chương dài vào khung chat** mà ghi trực tiếp vào file `.md`.

---

## 5. Cơ Chế Tự Động Cập Nhật Xưng Hô & Thuật Ngữ (Dynamic Auto-Record)

> [!IMPORTANT]
> Đây là cơ chế cốt lõi giúp hệ thống có thể tái sử dụng trên bất kỳ dự án tiểu thuyết nào.

Trong quá trình dịch mỗi chương:
1. **Khi xuất hiện nhân vật mới**:
   - Tự động bổ sung tên gốc (Katakana/Kanji/Romaji) và tên dịch chuẩn vào `references/characters.md`.
2. **Khi xuất hiện mối quan hệ / cuộc đối thoại giữa 2 nhân vật mới**:
   - Xác định quan hệ (tuổi tác, địa vị, thái độ, thân sơ) và tự động ghi nhận cặp xưng hô vào `references/relationships.md`.
3. **Khi xuất hiện thuật ngữ / ma pháp / địa danh / chức vị mới**:
   - Tự động bổ sung vào `references/glossary.md` theo nguyên tắc lựa chọn từ ngữ ở Mục 6.

---

## 6. Chính Sách Thuật Ngữ & Diction (Terminology Policy)

- **Định hướng lựa chọn từ ngữ:** Ưu tiên sử dụng các từ Hán-Việt thông dụng, giàu tính gợi hình cho ma pháp, kỹ năng, chủng tộc; tuyệt đối tránh các từ Hán-Việt cổ, tối nghĩa hoặc ít dùng.
- **Quy tắc chuyển dịch tương đương & Tra cứu:** Toàn bộ nguyên tắc lựa chọn từ Hán-Việt/thuần Việt, phương pháp xử lý tương đương (ví dụ `鎧竜` → Thiết Long) và từ điển đối chiếu được quy định chi tiết tại:
  👉 `references/glossary.md`

---

## 7. Bắt Buộc Rà Soát QA Checklist Trước Khi Xuất File

> [!IMPORTANT]
> Trước khi ghi file `.md` chương truyện, AI bắt buộc phải đối chiếu bản dịch với bảng kiểm soát chất lượng tại:
> `.agents/skills/novel-translator/checklist.md`
>
> Chỉ xuất file khi toàn bộ 7 tiêu chí QA (độ trung thực, diệt mùi AI, phong cách đặc thù theo style-guide, danh xưng, dấu câu & định dạng, cập nhật từ điển và format file) đã được rà soát và đáp ứng đầy đủ.


