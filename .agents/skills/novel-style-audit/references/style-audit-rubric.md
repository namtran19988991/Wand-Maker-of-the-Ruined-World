# Tiêu Chí Đánh Giá & Gọt Giũa Văn Phong (Style Audit Rubric)

Tài liệu này định hình "con mắt biên tập" của Subagent `novel-editor`, hướng dẫn nhận diện các dấu hiệu văn phong kém, bám sát các trụ cột văn phong và cách nâng tầm bản dịch.

> [!NOTE]
> **Nguyên tắc đối chiếu động toàn thư viện:**
> Các ví dụ bên dưới chỉ đóng vai trò minh họa kỹ thuật. Khi thực thi kiểm toán, Subagent **BẮT BUỘC phải đọc và đối chiếu với TOÀN BỘ thư viện `.agents/references/human-samples.md`** để tìm kiếm phân cảnh mẫu có bối cảnh hoặc cảm xúc tương đồng nhất (kể cả các mục mới được bổ sung sau này qua quá trình học tập).

---

## 1. Bảng Chỉ Mục 4 Trụ Cột Văn Phong (Dùng Cho Trường `reference`)

Khi đề xuất cải thiện dựa trên các nguyên tắc văn phong cốt lõi mà không có đầu mục tương ứng trong `human-samples.md` hay `anti-ai-guide.md`, sử dụng đúng 1 trong 4 chỉ mục chuẩn sau:
- **`Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng`** (Khắc phục dịch thô, đơ cứng, thụ động, cấu trúc ngoại lai).
- **`Trụ cột 2: Cấm bôi vẽ & Phóng tác sến sẩm`** (Lược bỏ tính từ/trạng từ hoa mỹ đao to búa lớn, trả về câu mộc mạc gãy gọn).
- **`Trụ cột 3: Bài trừ Tiên hiệp / Kiếm hiệp / Cổ trang`** (Xóa bỏ từ ngữ mang phong vị phim chưởng, tu tiên, cổ phong Trung Quốc).
- **`Trụ cột 4: Văn phong thuần Việt & Điều tiết nhạc tính`** (Cân đối nhịp điệu câu, điều tiết từ láy và thành ngữ thuần Việt).

---

## 2. 4 Điểm Cần Soi Chiếu Kỹ Lưỡng

### Tiêu chí 1: Nhịp điệu & Độ dài câu (Pacing & Sentence Rhythm)
- **Dấu hiệu AI:** Câu ghép dài lê thê nối bởi nhiều liên từ (*"và", "nhưng", "đã... lại còn..."*), đọc lên bằng phẳng, không có chỗ lấy hơi.
- **Cách gọt giũa của Dịch giả:** Tách câu ngắn. Sử dụng câu cụt tạo điểm nhấn kịch tính hoặc ngắt nhịp định mệnh.
- *Ví dụ minh họa ngắt câu cụt kịch tính (tham khảo human-samples):*
  - ❌ *AI:* Sét là hiện tượng tĩnh điện xảy ra trong mây và loại tinh thể này đã ăn điện để lớn lên.
  - ✅ *Dịch giả:* Sét là hiện tượng tĩnh điện quy mô lớn trong mây. Tĩnh điện. Điện. Loại tinh thể này ăn điện để phát triển.

### Tiêu chí 2: Tính cách & Ngữ khí nhân vật chính (Kenji's Voice)
- **Dấu hiệu AI:** Độc thoại nội tâm quá nghiêm túc, dùng từ ngữ triết lý sách vở, diễn đạt như luận văn.
- **Cách gọt giũa của Dịch giả:** Khẩu ngữ tếu táo, thực tế, hơi nhát gan, vụng về nhưng khéo tay và có phần láu cá của thanh niên nghiện anime/thủ công.
- *Ví dụ minh họa khẩu ngữ nội tâm tếu táo (tham khảo human-samples):*
  - ❌ *AI:* Tiên Tri Pháp Sư là kẻ đáng gờm, thông tin cá nhân của tôi đã bị lộ sạch sẽ. Còn về phía Long Phù Thủy thì tôi không muốn bàn tới nữa.
  - ✅ *Dịch giả:* Đáng sợ thật, thông tin cá nhân bị lột sạch rồi. ...còn Long Phù Thủy thì... thôi, kệ ả Long Phù Thủy đó đi.

### Tiêu chí 3: Đối thoại sống động & Khẩu ngữ đời thường (Dialogue Vitality)
- **Dấu hiệu AI:** Lời thoại dịch sát nghĩa từng từ của tiếng Nhật, nghe gượng gạo, văn viết chứ không phải văn nói.
- **Cách gọt giũa của Dịch giả:** Sử dụng thán từ, trợ từ cảm thán tự nhiên (*"hở", "này nhé", "thế à", "chứ lị", "đấy chứ"*), ngắt câu tự nhiên.
- *Ví dụ minh họa đối thoại sinh động (tham khảo human-samples):*
  - ❌ *AI:* Cô giận dữ đến mức độ này cơ à!
  - ✅ *Dịch giả:* G-giận thật rồi!

### Tiêu chí 4: Từ tượng hình & Từ láy thuần Việt (Vivid Diction)
- **Dấu hiệu AI:** Lạm dụng từ Hán-Việt khô khan hoặc tính từ chung chung (*"rất đẹp", "rất nguy hiểm", "vô cùng nhanh"*).
- **Cách gọt giũa của Dịch giả:** Dùng từ láy hình tượng và thành ngữ thuần Việt đúng chỗ, gợi tả âm thanh, cử chỉ sống động.
- *Ví dụ minh họa từ láy & thành ngữ đắt giá (tham khảo human-samples):*
  - ❌ *AI:* Kiếm được số tiền vừa đủ để sống sót qua ngày.
  - ✅ *Dịch giả:* Sống lay lắt qua ngày.

---

## 3. Quy Chuẩn Điền Trường `reason` & `reference` Trong JSON

Mỗi đề xuất trong danh sách `proposals` bắt buộc phải phân định rõ ràng 2 trường:

- **`reason` (Lý do cải thiện cụ thể):**
  - Trình bày trực tiếp, gãy gọn nguyên nhân tại sao đoạn dịch hiện tại chưa đạt (ví dụ: *"Câu ghép quá dài, thiếu nhịp thở", "Độc thoại quá nghiêm túc, thiếu chất tếu táo của Kenji", "Lạm dụng tính từ hoa mỹ, làm loãng câu văn"*).
- **`reference` (Đầu mục tham chiếu):**
  - Ghi chính xác tên đầu mục có trong `human-samples.md` hoặc `anti-ai-guide.md` (ví dụ: *"Mẫu Độc thoại nội tâm tếu táo"*, *"Kỹ thuật ngắt câu cụt tạo điểm nhấn định mệnh"*, *"Bảng từ láy thuần Việt gợi hình"*).
  - Nếu đề xuất cải thiện dựa trên các nguyên tắc chung của **4 Trụ Cột Văn Phong Bắt Buộc Phải Audit** (như lược bỏ tô vẽ, câu văn gãy gọn tự nhiên, xóa translationese...) mà không có đầu mục cụ thể tương ứng trực tiếp trong 2 tài liệu trên, **bắt buộc ghi rõ chỉ mục cụ thể của Trụ cột tương ứng**:
    * `"Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng"`
    * `"Trụ cột 2: Cấm bôi vẽ & Phóng tác sến sẩm"`
    * `"Trụ cột 3: Bài trừ Tiên hiệp / Kiếm hiệp / Cổ trang"`
    * `"Trụ cột 4: Văn phong thuần Việt & Điều tiết nhạc tính"`
    *(Tuyệt đối không ghi chung chung "văn phong tiêu chuẩn").*

