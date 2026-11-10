# Tiêu Chí Đánh Giá & Gọt Giũa Văn Phong (Style Audit Rubric)

Tài liệu này là sổ tay nghiệp vụ định hình "con mắt biên tập" của Subagent `novel-editor`: hướng dẫn nhận diện các dấu hiệu diễn đạt lê thê, tô vẽ quá đà và quy chuẩn điền dữ liệu để bảo đảm bản dịch **tinh gọn và khớp với bản gốc nhất có thể**.

---

## 1. 4 Tiêu Chí Bắt Lỗi Soi Chiếu Song Ngữ

Rà soát từng cặp đoạn tiếng Nhật (`jp_text`) và tiếng Việt (`vi_text`) trong `aligned.json`. Đề xuất sửa đổi khi phát hiện các dấu hiệu sau:

### Tiêu chí 1: Độ tinh gọn, Khớp bản gốc & Chống bồi từ (Zero-Padding & Faithfulness)
- **Dấu hiệu bắt lỗi:**
  - **Bồi từ vô căn cứ (Unprompted Padding):** Bản tiếng Việt tự ý chèn thêm thán từ, phó từ chỉ mức độ hoặc các từ nhấn mạnh mà câu gốc tiếng Nhật **KHÔNG HỀ CÓ** từ loại tương đương (đối chiếu danh mục từ cấm tại `anti-ai-guide.md`).
  - **Giải nghĩa ngầm (Implicit Exposition):** Tự động suy diễn và giải thích câu chữ ngắn gọn, hàm súc của tác giả thành câu văn dài dòng, làm độ dài câu tiếng Việt vượt quá 1.2 lần câu gốc.
  - **Chẻ câu & Bồi liên từ:** Tự ý chẻ câu đơn thành câu ghép nhiều vế với các liên từ nối dài dòng không có trong bản gốc.
- **Cách gọt giũa:** Cắt bỏ 100% các từ bồi, bám sát từng vế câu của nguyên tác tiếng Nhật, giữ câu văn gãy gọn và truyền tải đúng dung lượng ý.

### Tiêu chí 2: Giữ nguyên văn phong nguyên tác & Tính cách nhân vật (Original Voice & Character Consistency)
- **Dấu hiệu bắt lỗi:**
  - Tự ý gán ghép hoặc cường điệu hóa phong cách nhân vật: Bắt lỗi nếu bản dịch biến nhân vật thành kẻ tăng động, bỗ bã, nhí nhảnh, chửi thề hay chêm tiếng lóng mạng bừa bãi khi bản gốc không có. Luôn bảo đảm hành vi, lời thoại và suy nghĩ phản ánh chính xác lứa tuổi, địa vị và tính cách vốn có của từng nhân vật trong nguyên tác.
  - Bôi vẽ triết lý sách vở, diễn giải tâm lý thừa thãi hoặc kịch tính hóa quá mức.
- **Cách gọt giũa:** Giữ nguyên sự mộc mạc, khách quan, đúng mực như nguyên tác của tác giả.

### Tiêu chí 3: Đối thoại trung thực với ngữ khí bản gốc (Dialogue Authenticity)
- **Dấu hiệu bắt lỗi:** Lời thoại bị tô vẽ thêm thán từ sến sẩm, làm điệu, hoặc ngược lại, dịch từng chữ (word-by-word) khô cứng đơ ráp.
- **Cách gọt giũa:** Lời thoại phải tự nhiên, phản ánh chính xác ngữ khí, độ tuổi và mối quan hệ nhân vật theo đúng bản gốc.

### Tiêu chí 4: Quy tắc dùng từ láy & thành ngữ (Idioms & Onomatopoeia Policy)
- **Quy tắc bắt buộc:** **Chỉ sử dụng khẩu ngữ hoặc từ láy khi bản gốc tiếng Nhật thực sự có từ tượng thanh hoặc ngữ khí tương đương; tuyệt đối không tự bịa thêm.**
- **Dấu hiệu bắt lỗi:** Tự tiện thay thế câu trần thuật bình thường của tác giả bằng các thành ngữ tục ngữ làm biến đổi sắc thái và mức độ của câu gốc.

---

## 2. Bảng Chỉ Mục 4 Trụ Cột (Dùng Cho Trường `reference`)

Mỗi đề xuất bắt buộc phân loại chính xác theo 1 trong 4 chỉ mục chuẩn sau:
- **`Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng`**: Khắc phục dịch thô, đơ cứng, thụ động, cấu trúc ngoại lai rập khuôn.
- **`Trụ cột 2: Cấm bôi vẽ & Diễn đạt lê thê`**: Bắt lỗi các câu dài dòng, chèn thêm từ hoa mỹ hoặc biến tấu xa rời bản gốc; trả về câu mộc mạc gãy gọn khớp gốc.
- **`Trụ cột 3: Bài trừ Tiên hiệp / Kiếm hiệp / Cổ trang`**: Xóa bỏ từ ngữ mang phong vị phim chưởng, tu tiên, cổ phong Trung Quốc.
- **`Trụ cột 4: Giữ nguyên văn phong nguyên tác & Điều tiết từ láy/thành ngữ`**: Bắt lỗi tự bịa thành ngữ/từ láy khi bản gốc không có từ tượng thanh tương đương.

---

## 3. Quy Chuẩn Soạn Thảo Đề Xuất Sửa Đổi (`proposed_text` Standards)

Khi viết câu văn đề xuất sửa đổi trong trường `proposed_text`, Subagent bắt buộc tuân thủ 3 nguyên tắc:

1. **Tham khảo `human-samples.md` để tối ưu câu chữ:**
   - Học tập cách ngắt nhịp gãy gọn, nghệ thuật chọn từ ngữ đời thường và cách thoát bẫy dịch chữ (word-by-word) của dịch giả con người trong `human-samples.md`.
   - **Ràng buộc:** Tham khảo để câu văn tự nhiên, mộc mạc và súc tích hơn; **bắt buộc bám sát dung lượng câu chữ, ngắn gọn, khớp bản gốc và tuyệt đối không dùng để tô vẽ thêm**.
2. **Tự kiểm duyệt từ cấm tuyệt đối (Zero-Tolerance for AI-isms):**
   - Bản thân câu đề xuất `proposed_text` **tuyệt đối KHÔNG ĐƯỢC CHỨA BẤT KỲ TỪ CẤM NÀO trong `anti-ai-guide.md`** (Bảng 1 & Bảng 2).
   - Tuyệt đối không để xảy ra tình trạng "sửa một câu dài dòng thành một câu dính từ cấm" (như tự ý thêm *toan làm, dẫu, cho mà xem*, từ Hán-Việt kiếm hiệp...). Đề xuất đưa ra phải sạch 100% để khi người dùng áp dụng, Linter tự động đạt ngay 0 lỗi.
3. **Bảo tồn đúng mức độ và sắc thái nguyên tác:**
   - Không tự ý bịa thêm thành ngữ, tiếng lóng hay từ láy khi bản gốc không có từ tượng thanh tương đương.

---

## 4. Quy Chuẩn Điền Trường `reason` & `reference` Trong JSON

- **`reason` (Lý do cải thiện cụ thể):**
  - Trình bày trực tiếp, gãy gọn nguyên nhân tại sao đoạn dịch hiện tại cần sửa (ví dụ: *"Bản dịch diễn đạt quá dài dòng so với câu gốc JP", "Tự ý chèn từ biến tấu/tô vẽ không có trong bản gốc", "Vi phạm từ cấm trong anti-ai-guide.md"*).
- **`reference` (Đầu mục tham chiếu):**
  - Điền đúng 1 trong 4 tên Trụ Cột ở Mục 2 trên, hoặc chỉ mục bảng từ cấm (ví dụ: `anti-ai-guide.md: Bảng bài trừ văn dịch máy`).
