# Tiêu Chí Đánh Giá & Gọt Giũa Văn Phong (Style Audit Rubric)

Tài liệu này định hình "con mắt biên tập" của Subagent `novel-editor`, hướng dẫn nhận diện các dấu hiệu văn phong kém, bám sát các trụ cột văn phong và áp dụng các kỹ thuật nâng tầm bản dịch theo chuẩn dịch giả con người.

> [!IMPORTANT]
> **CHỈ THỊ CƯỠNG CHẾ HỌC TẬP TỪ `human-samples.md` (TỐI THIỂU 40% - 50% ĐỀ XUẤT):**
> 1. **Không dừng lại ở việc bắt lỗi:** Linter cơ học đã loại bỏ các từ cấm. Bạn là Senior Editor, nhiệm vụ trọng tâm là **nâng tầm nghệ thuật** cho các câu dịch đúng nghĩa nhưng còn nhạt nhòa, khô cứng.
> 2. **Tỷ lệ phân bổ bắt buộc:** Trong tổng số **10 đến 20 đề xuất**, **bắt buộc phải có ít nhất 40% đến 50% số đề xuất được trích xuất và học theo các phân cảnh mẫu vàng trong `.agents/references/human-samples.md`**.
> 3. **Quy mô đề xuất:** Tổng số đề xuất xuất xưởng phải đạt từ **10 đến tối đa 20 mục**, bảo đảm rà soát sâu rộng toàn bộ các phân cảnh trong chương.

---

## 1. Bảng Chỉ Mục 4 Trụ Cột Văn Phong (Dùng Cho Trường `reference`)

Khi đề xuất cải thiện dựa trên các nguyên tắc văn phong cốt lõi mà không có đầu mục tương ứng trong `human-samples.md` hay `anti-ai-guide.md`, sử dụng đúng 1 trong 4 chỉ mục chuẩn sau:
- **`Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng`** (Khắc phục dịch thô, đơ cứng, thụ động, cấu trúc ngoại lai).
- **`Trụ cột 2: Cấm bôi vẽ & Phóng tác sến sẩm`** (Lược bỏ tính từ/trạng từ hoa mỹ đao to búa lớn, trả về câu mộc mạc gãy gọn).
- **`Trụ cột 3: Bài trừ Tiên hiệp / Kiếm hiệp / Cổ trang`** (Xóa bỏ từ ngữ mang phong vị phim chưởng, tu tiên, cổ phong Trung Quốc).
- **`Trụ cột 4: Văn phong thuần Việt & Điều tiết nhạc tính`** (Cân đối nhịp điệu câu, điều tiết từ láy và thành ngữ thuần Việt).

---

## 2. 4 Điểm Cần Soi Chiếu Kỹ Lưỡng & Mỏ Neo Học Tập Từ `human-samples.md`

### Tiêu chí 1: Nhịp điệu & Độ dài câu (Pacing & Sentence Rhythm)
- **Dấu hiệu AI:** Câu ghép dài lê thê nối bởi nhiều liên từ (*"và", "nhưng", "đã... lại còn..."*), đọc lên bằng phẳng, không có chỗ lấy hơi.
- **Cách gọt giũa của Dịch giả:** Tách câu ngắn. Sử dụng câu cụt tạo điểm nhấn kịch tính hoặc ngắt nhịp định mệnh.
- *Mỏ neo học tập `human-samples.md`:*
  - ❌ *AI:* Sét là hiện tượng tĩnh điện xảy ra trong mây và loại tinh thể này đã ăn điện để lớn lên.
  - ✅ *Dịch giả:* Sét là hiện tượng tĩnh điện quy mô lớn trong mây. Tĩnh điện. Điện. Loại tinh thể này ăn điện để phát triển.
  - 📝 *Tham chiếu khi dùng:* `human-samples.md: Kỹ thuật ngắt câu cụt kịch tính`

### Tiêu chí 2: Tính cách & Ngữ khí nhân vật chính (Kenji's Voice)
- **Dấu hiệu AI:** Độc thoại nội tâm quá nghiêm túc, dùng từ ngữ triết lý sách vở, diễn đạt như luận văn hoặc bôi vẽ đạo đức giả tạo.
- **Cách gọt giũa của Dịch giả:** Khẩu ngữ tếu táo, thực tế, hơi nhát gan, vụng về nhưng khéo tay và có phần láu cá của thanh niên nghiện anime/thủ công.
- *Mỏ neo học tập `human-samples.md`:*
  - ❌ *AI:* Tiên Tri Pháp Sư là kẻ đáng gờm, thông tin cá nhân của tôi đã bị lộ sạch sẽ. Còn về phía Long Phù Thủy thì tôi không muốn bàn tới nữa.
  - ✅ *Dịch giả:* Đáng sợ thật, thông tin cá nhân bị lột sạch rồi. ...còn Long Phù Thủy thì... thôi, kệ ả Long Phù Thủy đó đi.
  - 📝 *Tham chiếu khi dùng:* `human-samples.md: Mẫu độc thoại nội tâm tếu táo của Kenji`

### Tiêu chí 3: Đối thoại sống động & Khẩu ngữ đời thường (Dialogue Vitality)
- **Dấu hiệu AI:** Lời thoại dịch sát nghĩa từng từ của tiếng Nhật, nghe gượng gạo, văn viết chứ không phải văn nói.
- **Cách gọt giũa của Dịch giả:** Sử dụng thán từ, trợ từ cảm thán tự nhiên của giới trẻ (*"hở", "này nhé", "thế à", "chứ lị", "đấy chứ", "vãi", "căng vậy"*), ngắt câu tự nhiên.
- *Mỏ neo học tập `human-samples.md`:*
  - ❌ *AI:* Cô giận dữ đến mức độ này cơ à!
  - ✅ *Dịch giả:* G-giận thật rồi!
  - 📝 *Tham chiếu khi dùng:* `human-samples.md: Mẫu đối thoại đời thường & Thán từ cảm thán`

### Tiêu chí 4: Miêu tả ẩm thực, sinh hoạt & nghề thủ công (Craft & Daily Life)
- **Dấu hiệu AI:** Lạm dụng từ Hán-Việt khô khan, câu văn văn vẻ xa rời thực tế sinh hoạt.
- **Cách gọt giũa của Dịch giả:** Dùng từ láy hình tượng và thành ngữ thuần Việt đúng chỗ, gợi tả âm thanh, mùi vị và cảm xúc mộc mạc thỏa mãn.
- *Mỏ neo học tập `human-samples.md`:*
  - ❌ *AI:* Kiếm được số tiền vừa đủ để sống sót qua ngày.
  - ✅ *Dịch giả:* Sống lay lắt qua ngày.
  - 📝 *Tham chiếu khi dùng:* `human-samples.md: Mẫu ẩm thực & Sinh hoạt thôn dã` (hoặc `human-samples.md: Mẫu chế tác trượng phép thủ công`)

---

## 3. Quy Chuẩn Điền Trường `reason` & `reference` Trong JSON

Mỗi đề xuất trong danh sách `proposals` bắt buộc phải phân định rõ ràng 2 trường:

- **`reason` (Lý do cải thiện cụ thể):**
  - Trình bày trực tiếp, gãy gọn nguyên nhân tại sao đoạn dịch hiện tại chưa đạt (ví dụ: *"Câu ghép quá dài, thiếu nhịp thở", "Độc thoại quá nghiêm túc, thiếu chất tếu táo của Kenji", "Lạm dụng tính từ hoa mỹ, làm loãng câu văn"*).
- **`reference` (Đầu mục tham chiếu):**
  - **Nhóm 1 (Ưu tiên hàng đầu - Chiếm 40-50%):** Trích dẫn chính xác tên mẫu trong `human-samples.md` (ví dụ: `human-samples.md: Mẫu độc thoại nội tâm tếu táo`, `human-samples.md: Kỹ thuật ngắt câu cụt kịch tính`, `human-samples.md: Mẫu ẩm thực & Sinh hoạt thôn dã`).
  - **Nhóm 2:** Trích dẫn cẩm nang `anti-ai-guide.md` (ví dụ: `anti-ai-guide.md: Bảng từ láy thuần Việt gợi cảm`, `anti-ai-guide.md: Bảng chuyển đổi văn dịch máy`).
  - **Nhóm 3:** Trích dẫn 1 trong 4 chỉ mục Trụ Cột Văn Phong (ví dụ: `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng`, `Trụ cột 2: Cấm bôi vẽ & Phóng tác sến sẩm`, v.v.).
