# Tiêu Chí Đánh Giá & Gọt Giũa Văn Phong (Style Audit Rubric)

Tài liệu này là sổ tay nghiệp vụ định hình "con mắt biên tập" của Subagent `novel-editor`: hướng dẫn nhận diện các dấu hiệu diễn đạt lê thê, tô vẽ quá đà và quy chuẩn điền dữ liệu để bảo đảm bản dịch **tinh gọn và khớp với bản gốc nhất có thể** theo nguyên tắc "Phép Trừ" (Subtractive Auditing).

---

## 1. 5 Tiêu Chí Bắt Lỗi Soi Chiếu Song Ngữ

Rà soát từng cặp đoạn tiếng Nhật (`jp_text`) và tiếng Việt (`vi_text`) trong `aligned.json`. Đề xuất sửa đổi KHI VÀ CHỈ KHI phát hiện các dấu hiệu vi phạm sau:

### Tiêu chí 1: Độ tinh gọn, Khớp bản gốc & Chống bồi từ (Zero-Padding & Faithfulness)
- **Dấu hiệu bắt lỗi:**
  - **Bồi từ vô căn cứ (Unprompted Padding):** Bản tiếng Việt tự ý chèn thêm thán từ, phó từ chỉ mức độ hoặc các từ nhấn mạnh mà câu gốc tiếng Nhật **KHÔNG HỀ CÓ** từ loại tương đương (đối chiếu danh mục từ cấm tại `anti-ai-guide.md`).
  - **Giải nghĩa ngầm (Implicit Exposition):** Tự động suy diễn và giải thích câu chữ ngắn gọn, hàm súc của tác giả thành câu văn dài dòng, làm độ dài câu tiếng Việt vượt quá 1.2 lần câu gốc (`Length Ceiling > 0.88`).
  - **Chẻ câu & Bồi liên từ:** Tự ý chẻ câu đơn thành câu ghép nhiều vế với các liên từ nối dài dòng không có trong bản gốc.
- **Cách gọt giũa (Phép Trừ):** Cắt bỏ 100% các từ bồi, bám sát từng vế câu của nguyên tác tiếng Nhật, giữ câu văn gãy gọn và truyền tải đúng dung lượng ý.

### Tiêu chí 2: Giữ nguyên văn phong nguyên tác & Tính cách nhân vật (Original Voice & Character Consistency)
- **Dấu hiệu bắt lỗi:**
  - Tự ý gán ghép hoặc cường điệu hóa phong cách nhân vật: Biến nhân vật thành kẻ tăng động, bỗ bã, nhí nhảnh, chửi thề hay chêm tiếng lóng mạng bừa bãi khi bản gốc không có.
  - Bôi vẽ triết lý sách vở, diễn giải tâm lý thừa thãi hoặc kịch tính hóa quá mức.
- **Cách gọt giũa:** Giữ nguyên sự mộc mạc, khách quan, đúng mực như nguyên tác của tác giả.

### Tiêu chí 3: Đối thoại trung thực với ngữ khí bản gốc (Dialogue Authenticity)
- **Dấu hiệu bắt lỗi:** Lời thoại bị tô vẽ thêm thán từ sến sẩm, làm điệu, hoặc ngược lại, dịch từng chữ (word-by-word) khô cứng đơ ráp.
- **Cách gọt giũa:** Lời thoại phải tự nhiên, phản ánh chính xác ngữ khí, độ tuổi và mối quan hệ nhân vật theo đúng bản gốc.

### Tiêu chí 4: Quy tắc dùng từ láy & thành ngữ (Idioms & Onomatopoeia Policy)
- **Quy tắc bắt buộc:** **Chỉ sử dụng khẩu ngữ hoặc từ láy khi bản gốc tiếng Nhật thực sự có từ tượng thanh hoặc ngữ khí tương đương; tuyệt đối không tự bịa thêm.**
- **Dấu hiệu bắt lỗi:** Tự tiện thay thế câu trần thuật bình thường của tác giả bằng các thành ngữ tục ngữ làm biến đổi sắc thái và mức độ của câu gốc.

### Tiêu chí 5: Cấm nâng cấp động từ & tính từ (Plain Verb & Adjective Principle)
- **Quy tắc bắt buộc:** Tác giả dùng từ ngữ đời thường, mộc mạc -> AI phải dùng từ ngữ đời thường mộc mạc tương ứng.
- **Dấu hiệu bắt lỗi:** Tự ý biến đổi động từ/tính từ mộc mạc thành từ Hán-Việt bóng bẩy, kiếm hiệp hoặc phóng đại mức độ (tuân thủ nghiêm ngặt danh mục đối chiếu tại Bảng 3 của `anti-ai-guide.md`).
- **Cách gọt giũa:** Hạ cấp từ vựng về lại động từ/tính từ tiếng Việt cơ bản nhất tương ứng 1:1 với nguyên tác.

---

## 2. Bảng Chỉ Mục 5 Trụ Cột (Dùng Cho Trường `reference`)

Mỗi đề xuất bắt buộc phân loại chính xác theo 1 trong 5 chỉ mục chuẩn sau:
- **`Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng`**: Khắc phục dịch thô, đơ cứng, thụ động, cấu trúc ngoại lai rập khuôn (Bảng 1 của `anti-ai-guide.md`).
- **`Trụ cột 2: Cấm bôi vẽ & Diễn đạt lê thê`**: Bắt lỗi các câu dài dòng, chèn thêm từ hoa mỹ hoặc biến tấu xa rời bản gốc; trả về câu mộc mạc gãy gọn khớp gốc.
- **`Trụ cột 3: Bài trừ Tiên hiệp / Kiếm hiệp / Cổ trang`**: Xóa bỏ từ ngữ mang phong vị phim chưởng, tu tiên, cổ phong Trung Quốc (Bảng 2 của `anti-ai-guide.md`).
- **`Trụ cột 4: Giữ nguyên văn phong nguyên tác & Điều tiết từ láy/thành ngữ`**: Bắt lỗi tự bịa thành ngữ/từ láy khi bản gốc không có từ tượng thanh tương đương.
- **`Trụ cột 5: Cấm nâng cấp động từ & tính từ`**: Bắt lỗi tự ý nâng cấp động từ/tính từ đơn giản thành từ Hán-Việt bóng bẩy, kiếm hiệp (Bảng 3 của `anti-ai-guide.md`).

---

## 3. Quy Chuẩn Soạn Thảo Đề Xuất Sửa Đổi (`proposed_text` Standards)

Khi viết câu văn đề xuất sửa đổi trong trường `proposed_text`, Subagent bắt buộc tuân thủ nguyên tắc:

1. **Nguyên tắc "Phép Trừ" (Subtractive Rule):**
   - Mọi đề xuất `proposed_text` bắt buộc phải là kết quả của **phép cắt gọt từ thừa** hoặc **hạ cấp từ vựng Hán-Việt/màu mè về từ đời thường sát gốc**.
   - Câu `proposed_text` **phải có độ dài ngắn hơn hoặc bằng** câu `vi_text` ban đầu (trừ trường hợp sửa lỗi dịch thiếu ý của Main Agent).
   - Nghiêm cấm thay thế một từ màu mè của Main Agent bằng một từ "khẩu ngữ/sắc sảo/từ láy" khác cũng không có trong nguyên tác.
2. **Chốt chặn "Cấm sửa câu đã sát gốc" (No False-Positive Edits):**
   - Nếu câu `vi_text` của Main Agent đã dịch đúng nghĩa 1:1 với `jp_text`, đúng ngữ pháp tiếng Việt và không chứa từ cấm -> **TUYỆT ĐỐI GIỮ NGUYÊN (KHÔNG TẠO PROPOSAL)**, dù câu đó nghe mộc mạc hay ngắn gọn.
3. **Tự kiểm duyệt từ cấm tuyệt đối (Zero-Tolerance for AI-isms) theo nguyên tắc Ghi File Trước — Kiểm Định Sau:**
   - Bản thân câu đề xuất `proposed_text` **tuyệt đối KHÔNG ĐƯỢC CHỨA BẤT KỲ TỪ CẤM NÀO trong `anti-ai-guide.md`** (Bảng 1, Bảng 2 và Bảng 3).
   - Subagent tự rà soát trong `<thought>`, **ghi toàn bộ đề xuất ra file `.audit.json` trước**, sau đó mới chạy **1 lệnh duy nhất** `linter.py --audit .agents/resources/[số].audit.json` để kiểm tra toàn bộ đề xuất cùng lúc (tuyệt đối không gọi `linter.py -t` lẻ tẻ cho từng câu trước khi ghi file). Nếu có lỗi mới sửa trực tiếp trong `.audit.json` và chạy lại lệnh `--audit` cho đến khi đạt 0 lỗi.
4. **Bảo tồn đúng mức độ và sắc thái nguyên tác:**
   - Không tự ý bịa thêm thành ngữ, tiếng lóng hay từ láy khi bản gốc không có từ tượng thanh tương đương.

---

## 4. Quy Chuẩn Điền Trường `reason` & `reference` Trong JSON

- **`reason` (Lý do cải thiện cụ thể):**
  - Trình bày trực tiếp, gãy gọn nguyên nhân tại sao đoạn dịch hiện tại cần sửa (ví dụ: *"Bản dịch diễn đạt quá dài dòng so với câu gốc JP", "Tự ý chèn từ biến tấu/tô vẽ không có trong bản gốc", "Nâng cấp từ vựng sang từ Hán-Việt", "Vi phạm từ cấm trong anti-ai-guide.md"*).
- **`reference` (Đầu mục tham chiếu):**
  - Điền đúng 1 trong 5 tên Trụ Cột ở Mục 2 trên, hoặc chỉ mục bảng từ cấm (ví dụ: `anti-ai-guide.md: Bảng bài trừ văn dịch máy`, `anti-ai-guide.md: Bảng chuẩn hóa chống nâng cấp động từ & tính từ`).
