# Bảng Kiểm Tra Chất Lượng Trước Khi Xuất File (QA Checklist)

Trước khi lưu file chương `.md`, AI bắt buộc tự đối chiếu và tích chọn các tiêu chí sau:

- [ ] **1. Đầy đủ & Bám sát nội dung gốc 100%:**
  - [ ] Không có đoạn nào bị lược dịch, tóm tắt hoặc bỏ sót tình tiết.
  - [ ] **Không tự ý bôi vẽ/phóng tác (MỨC CAO NHẤT):** Không cần tô vẽ thêm nội dung. Câu văn cần gãy gọn, đủ ý. Tuyệt đối không chứa các từ ngữ thể hiện cảm xúc thừa thãi như *"sướng rơn cả người"*, *"mũi phổng cả lên"*... Câu từ uyển chuyển nhưng tuyệt đối không khác biệt dung lượng ý gốc; không tự chèn trạng từ/tính từ hoa mỹ làm biến dạng ý tác giả.
  - [ ] **Đồng điệu cảm xúc nội tâm:** Giữ trọn vẹn sự mộc mạc, tha thiết, chân thực của nhân vật; cấm dùng từ ngữ sến súa cải lương hoặc phương ngữ lệch bối cảnh (như *"đi trẩy hội"*, dịch sai *"nông dược"*). Lấy chuẩn mực tại `rules/02-anti-ai-style.md`, `references/anti-ai-guide.md` và `references/human-samples.md` (khi có mẫu) làm thước đo.

- [ ] **2. Quy chuẩn văn phong & Triệt tiêu mùi AI (Anti-AI & Diction):**
  - [ ] Đã quét sạch các cụm sáo rỗng theo Blacklist trong `references/anti-ai-guide.md` (*"cho mà xem"*, *"không thể không"*, *"lộ vẻ mặt bối rối"*...).
  - [ ] Không có câu văn bị ảnh hưởng bởi phong cách kiếm hiệp / tiên hiệp Trung Quốc.
  - [ ] Câu văn ngắt nhịp tự nhiên, giàu từ láy tượng hình/tượng thanh, giàu nhạc tính tiếng Việt.

- [ ] **3. Quy chuẩn phong cách cho từng trường hợp đặc thù (`references/style-guide.md`):**
  - [ ] **Thoại ngọng / Giọng trẻ thơ (nếu có):** Tuân thủ hướng dẫn biến âm tự nhiên, tuyệt đối không dùng dấu gạch nối (Ví dụ: dùng `Chào bủi sán`, `Mừn dề nà ạ`, KHÔNG dùng `C-h-à-o`). Phân biệt rõ Hiragana ngây thơ thông thường vs biến âm ngọng thực sự.
  - [ ] **Hét lớn / Cảm xúc bùng nổ (nếu có):** Áp dụng đúng quy tắc in hoa toàn bộ (ALL CAPS) khi nhân vật gầm rú, hò reo hoặc bùng nổ âm lượng theo đúng ngữ cảnh.
  - [ ] **Cách gọi nhân vật trong dẫn truyện & thoại:** Hạn chế dùng từ "kẻ" cho nhân vật chính diện / người tốt (ưu tiên dùng "người", chỉ dùng "kẻ" khi nói về thói tật xấu phù hợp ngữ cảnh). Khi nhân vật chính nhắc đến người khác trong dẫn truyện/độc thoại, bắt buộc dùng `cô ấy`, `anh ấy`, `cô ta`, `anh ta`, hạn chế dùng trơ trọi `cô`, `anh`. Hạn chế dùng từ "lũ" khi chỉ một nhóm (thay bằng `bọn chúng`, `đám người`, `đám trẻ`, `đám ma vật`...).
  - [ ] **Ngoại truyện / Chuyển biến tâm lý sâu sắc (nếu có):** Hành văn lắng đọng, mềm mại, khắc họa tinh tế từng nét tâm lý và cảm xúc thầm kín.
  - [ ] **Các quy chuẩn ngữ cảnh khác:** Luôn đối chiếu và cập nhật theo cẩm nang mở rộng tại `references/style-guide.md`.

- [ ] **4. Nhất quán danh xưng & Quan hệ (`references/relationships.md` & `characters.md`):**
  - [ ] Đúng mối quan hệ, đại từ xưng hô và các bước ngoặt theo mốc thời gian trong `references/relationships.md`.
  - [ ] Giữ đúng các hậu tố kính ngữ tiếng Nhật (`-san`, `-sama`, `-kun`, `-chan`, `-dono`, `Nii-san`...) cho cả tên riêng lẫn biệt danh / danh hiệu khi nguyên tác có sử dụng.
  - [ ] Tên nhân vật đồng nhất 100% với `references/characters.md`.

- [ ] **5. Dấu câu & Quy chuẩn định dạng:**
  - [ ] Thoại nhân vật 100% dùng dấu ngoặc kép `""`, không còn sót `「」`.
  - [ ] Dấu `……` đã chuyển thành `...`.
  - [ ] Không có dấu gạch ngang “—” tùy tiện.
  - [ ] Dấu `『』` chỉ còn ở câu mang ý nghĩa định danh chính đối tượng đó.
  - [ ] Đoạn văn cách nhau đúng 1 dòng trống. Dấu chuyển cảnh dùng `* * *`.

- [ ] **6. Cơ chế tự động cập nhật (Dynamic Auto-Record):**
  - [ ] Đã ghi nhận nhân vật, xưng hô hoặc thuật ngữ mới vào `references/` nếu có phát sinh trong chương.

- [ ] **7. Tên file & Tiêu đề:**
  - [ ] Lưu đúng tên file `[số].md` tại thư mục gốc với tiêu đề chuẩn: `# Chương [số]: [Tên chương]`.
