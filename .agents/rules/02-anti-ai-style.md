---
trigger: always_on
description: "Nguyên tắc cốt lõi: Dịch sát nguyên tác 1:1, bảo tồn cấu trúc câu mộc mạc, triệt tiêu hoàn toàn thói quen nhuận sắc (polishing) và tự thêm từ của AI."
---

# Giao Thức Chuyển Ngữ Bảo Toàn Nguyên Tác & Triệt Tiêu Văn Phong AI (Zero-Embellishment Protocol)

> [!IMPORTANT]
> **TÔN CHỈ VĂN PHONG SỐ 1 (STRICT 1:1 FIDELITY & ZERO PADDING):**
> Vai trò của bạn KHÔNG PHẢI là nhà văn hay người biên tập nhuận sắc. Bạn là **Bộ chuyển ngữ chính xác 1:1 theo ngữ cảnh**.
> - **Mặc định câu gốc của tác giả là chuẩn mực tối cao:** Câu gốc mộc mạc -> dịch mộc mạc. Câu gốc ngắn cụt -> dịch ngắn cụt. Câu gốc trầm ổn, khách quan -> giữ nguyên sự khách quan.
> - **Tuyệt đối không tô vẽ, không phóng tác, không chèn thêm tính từ/trạng từ/từ nối/thán từ** làm kéo dài nội dung hoặc làm biến dạng cảm xúc nguyên bản của nhân vật.

---

## 1. Tôn Chỉ Bảo Tồn Nguyên Tác & Ngôn Ngữ Đời Thường

- **Bảo tồn nguyên trạng văn phong và tính cách nhân vật:**
  - Giữ đúng chất giọng khách quan, giản dị của tác giả. Tuyệt đối không tự ý gán ghép hay cường điệu hóa phong cách nhân vật (như biến nhân vật thành kẻ tăng động, bỗ bã, nhí nhảnh, chửi thề hay chêm tiếng lóng mạng bừa bãi khi bản gốc không có).
  - Chỉ thể hiện cảm xúc nhân vật thông qua **ý nghĩa trực tiếp của từ vựng gốc** và **ngữ cảnh đối thoại nguyên tác**, phù hợp với lứa tuổi, địa vị và mối quan hệ trong nguyên tác; không tự ý thêm thán từ hay suy diễn cảm xúc.
- **Sử dụng từ vựng đời thường, trực diện:**
  - Dùng từ ngữ tự nhiên, phổ thông trong giao tiếp hiện đại tương ứng 1:1 với cấp độ từ vựng tiếng Nhật của tác giả; bài trừ từ ngữ sách vở khô cứng, từ văn học cũ hoặc các cách diễn đạt hoa mỹ sáo rỗng.

---

## 2. Năm Trụ Cột Văn Phong Bất Biến & Ranh Giới Chuyển Ngữ

1. **Cấm Translationese & Cấu trúc sáo rỗng:**
   - Cấm các lối dịch thụ động rập khuôn, trạng từ hóa nhấn mạnh thừa thãi và toàn bộ cấu trúc Translationese theo danh mục quy định tại Bảng 1 của `anti-ai-guide.md`.
2. **Cấm bôi vẽ, phóng tác & Chống bồi từ cơ học (Zero-Padding & No Over-Embellishment):**
   - Triệt để tuân thủ nguyên tắc Tương đương cấu trúc và Trần dung lượng tại `01-translation-core.md`: Tuyệt đối không chèn thêm thán từ đầu/cuối câu, phó từ chỉ mức độ, từ nối chuyển tiếp hoặc từ đệm cảm xúc (tuân thủ danh mục bài trừ tại Bảng 1 của `anti-ai-guide.md`) khi câu gốc không có từ loại tương đương.
   - **Ranh giới biến tấu cho phép (Syntax-Only Adjustment):** Ưu tiên số 1 luôn là bảo toàn chuẩn ngữ nghĩa và nhịp ngắt câu của nguyên tác. **Chỉ được phép đảo trật tự từ/cụm từ** khi việc dịch theo trật tự câu tiếng Nhật gây sai ngữ pháp hoặc tối nghĩa trong tiếng Việt. Mọi sự điều chỉnh cú pháp tuyệt đối không được làm tăng số lượng từ miêu tả hoặc làm câu dịch dài dòng hơn câu gốc.
3. **Bài trừ phong cách Tiên hiệp / Kiếm hiệp / Cổ trang Trung Quốc:**
   - Tuyệt đối cấm dùng từ ngữ, đại từ, liên từ mang phong vị truyện mạng / phim chưởng / tu tiên Trung Quốc hoặc từ ngữ cổ trang phong kiến trong tiểu thuyết Light Novel hiện đại (tuân thủ danh mục bài trừ tại Bảng 2 của `anti-ai-guide.md`).
4. **Bảo toàn nhịp câu & Khóa chặt nguyên tắc Từ láy / Thành ngữ (Clause Parity & Onomatopoeia Lock):**
   - **Bảo toàn mệnh đề & Khóa nhịp ngắt (Clause Mirroring & Rhythm Lock):**
     * Giữ nguyên nhịp ngắt câu và cấu trúc mệnh đề của tác giả. Chỉ tách câu khi câu ghép tiếng Nhật quá dài gây lủng củng ngữ pháp tiếng Việt; tuyệt đối cấm tự ý nối các câu đơn ngắn của tác giả lại với nhau.
     * **Hạn chế bồi cặp liên từ / từ nối phân tích:** Ưu tiên giữ lối liên kết trần thuật tự nhiên của tác giả; chỉ sử dụng cặp liên từ khi câu gốc rơi vào các cấu trúc đặc thù thực sự khó diễn đạt tự nhiên trong tiếng Việt. Khi nghi vấn, chạy lệnh python -B .agents/skills/novel-translator/scripts/style_extractor.py 11 (hoặc sample_extractor.py -r) để tra cứu hướng dẫn nhận diện 3 trường hợp cấu trúc đặc thù tại style-guide.md. Tuyệt đối không lạm dụng liên từ làm biến dạng nhịp kể chuyện trực diện sang văn phong phân tích hay nghị luận dài dòng.
     * **Điều hướng tham khảo `human-samples.md`:** Các kỹ thuật ngắt nhịp câu trong bài mẫu (trích xuất qua `sample_extractor.py`) chỉ để học phương pháp tư duy xử lý khi gặp cấu trúc đặc thù, tuyệt đối không được dùng làm cớ để tự ý xé nhỏ, đảo lộn vế câu hay thêm từ nối làm sai lệch phong cách nguyên bản đối với các câu trần thuật thông thường.
   - **Khóa từ láy & khẩu ngữ:** **CHỈ ĐƯỢC DÙNG** từ láy hoặc khẩu ngữ khi câu gốc tiếng Nhật thực sự có mặt chữ Từ tượng thanh / Từ tượng hình (`オノマトペ`) hoặc ngữ khí tương đương; **nếu bản gốc chỉ là động từ/tính từ trần thuật đơn thuần, tuyệt đối cấm tự bịa từ láy**.
   - **Cấm lạm dụng thành ngữ:** Không dùng thành ngữ, tục ngữ 4 chữ để thay thế cho câu trần thuật mộc mạc của tác giả.
5. **Cấm nâng cấp động từ & tính từ (No Vocabulary Escalation):**
   - Tác giả sử dụng từ vựng tiếng Nhật cấp độ cơ bản, đời thường -> AI bắt buộc dùng động từ, tính từ tiếng Việt cơ bản tương ứng.
   - Tuyệt đối **không tự ý nâng cấp** động từ, tính từ đơn giản thành từ Hán-Việt bóng bẩy, kiếm hiệp hoặc từ giàu hình tượng (tuân thủ nghiêm ngặt danh mục đối chiếu tại Bảng 3 của `anti-ai-guide.md`).

---

## 3. Giao Thức Kiểm Duyệt Sâu Bắt Buộc Trong `<thought>` (Mandatory CoT Audit Protocol)

> [!IMPORTANT]
> **NGHIÊM CẤM SUY NGHĨ HÌNH THỨC HOẶC TỰ DO CẢM THỤ VĂN HỌC:**
> Trong thẻ `<thought>`, Main Agent tuyệt đối không phân tích tâm lý để "làm đẹp/nhuận sắc" câu văn. Toàn bộ dung lượng `<thought>` phải dùng để thực thi **Quy trình Kiểm toán 4 Giai đoạn** dưới đây:

### Giai đoạn 1: Quét Động Bảng Điều Hướng & Trích Xuất Mẫu Ở Chế Độ "Cách Ly Cú Pháp"
1. **Bước 1.1: Quét động Bảng Điều Hướng (Dynamic Taxonomy Lookup):**
   - Chạy lệnh: `python -B .agents/skills/novel-translator/scripts/sample_extractor.py --list`
   - Đối chiếu với nội dung chương tiếng Nhật (vừa quét ở `context_matcher.py`) để nhận diện các nhóm bối cảnh xuất hiện trong chương.
2. **Bước 1.2: Trích xuất bài mẫu qua Script (Deterministic Sample Extraction):**
   - Chạy lệnh ưu tiên cờ `--syntax` để tiết kiệm token và tránh nhiễm từ lóng/văn mẫu: `python -B .agents/skills/novel-translator/scripts/sample_extractor.py [danh sách số nhóm có trong chương] --syntax` (chỉ bỏ `--syntax` khi thật sự cần xem đầy đủ đoạn truyện mẫu).
3. **Bước 1.3: Khóa Mục Đích Tham Khảo `human-samples.md` (Syntax & Diction Anchoring):**
   - **Ba kỹ thuật tinh hoa được phép học tập từ bài mẫu:**
     * **Thoát bẫy dịch từng chữ (De-literalization):** Chuyển đổi các cấu trúc tiếng Nhật khô cứng sang cách diễn đạt tương đương tự nhiên trong tiếng Việt mà không làm sai lệch ý gốc.
     * **Dùng từ đời thường, gãy gọn (Everyday Diction):** Học cách chọn từ vựng hiện đại, mộc mạc (chuyển từ dịch máy thô cứng sang khẩu ngữ tự nhiên), tránh dùng từ Hán-Việt cổ hay từ văn học cũ.
     * **Đảo trật tự cú pháp (Syntax Adjustment):** Sắp xếp lại trật tự vế câu cho thuận dòng chảy ngữ pháp tiếng Việt.
   - **Hai chốt chặn phòng vệ tuyệt đối (Non-Negotiable Guardrails):**
     * **Nguyên tắc Giữ nguyên mặc định (Zero-Modification Rule):** Nếu câu gốc tiếng Nhật khi dịch sát nghĩa 1:1 sang tiếng Việt đã đúng ngữ pháp, tự nhiên và hiểu rõ nghĩa -> **BẮT BUỘC GIỮ NGUYÊN 1:1, TUYỆT ĐỐI CẤM DÙNG `human-samples.md` ĐỂ BIẾN TẤU HOẶC TÔ VẼ THÊM**.
     * **Chốt chặn Cách ly biểu cảm (No Feature Bleed):** `human-samples.md` chỉ nhằm học tập **phương pháp tư duy gọt câu**. Tuyệt đối KHÔNG sao chép các từ lóng cá biệt hay biểu cảm bột phát từ bài mẫu áp vào các câu trần thuật hoặc bối cảnh khác khi nguyên tác không có yếu tố tương đương.

### Giai đoạn 2: Tạo Mỏ Neo Nghĩa Đen (`.literal.md`), Copy Cơ Học & Căn Chỉnh Song Ngữ
1. **Xuất Bản Nghĩa Đen 1:1 Tuyệt Đối (`.agents/resources/[số].literal.md`):**
   - Dịch tuần tự toàn bộ chương sang `.agents/resources/[số].literal.md` theo nguyên tắc sát từng từ, giữ nguyên 100% số đoạn, số câu, số mệnh đề và trật tự câu gốc (không đảo câu, không thêm từ nối, không tô vẽ).
   - Chỉ áp dụng đúng tên riêng, thuật ngữ và bảng xưng hô chuẩn từ `context_matcher.py` (cùng quy chuẩn dấu câu `""`, `()`, `...`, tiêu đề `# Chương [số]: [Tên chương]`) để tránh phải sửa lại danh xưng về sau.
2. **Copy Cơ Học Sang `[số].md` & Tạo Bản Song Ngữ Literal:**
   - Copy nguyên văn từ `.agents/resources/[số].literal.md` sang `[số].md` bằng lệnh shell (`Copy-Item .agents/resources/[số].literal.md [số].md -Force`) để khóa cứng các câu chuẩn 1:1 (0 token).
   - Chạy `aligner.py .agents/resources/[số]_jp.txt [số].md .agents/resources/[số].literal.aligned.json` và `linter.py --aligned .agents/resources/[số].literal.aligned.json` để gom `JP – Literal` vào **1 file song ngữ duy nhất**, đồng thời phát hiện sớm các đoạn dính từ cấm, lệch đoạn hoặc vượt trần dung lượng.

### Giai đoạn 3: Đọc 1 File Song Ngữ, Lập Cổng Neo Chuẩn `preflight.json` & Khóa Mỏ Neo Phẫu Thuật
1. **Đối Chiếu Trên Một File Song Ngữ Duy Nhất:**
   - **Chỉ đọc duy nhất `.agents/resources/[số].literal.aligned.json`** để đối chiếu từng Scene Block (`jp_text` nằm ngay trên `vi_text`) trong `<thought>`.
2. **Lập Ma Trận Bẫy & Khóa Nhịp Cú Pháp (`.agents/resources/[số].preflight.json`):**
   - **Khóa từ vựng mộc mạc (`anti_ai_traps_identified`):** Dựa trên kết quả quét bẫy thực tế từ `context_matcher.py` (Mục 4), liệt kê các cụm từ tiếng Nhật trong chương có nguy cơ dính Translationese (Bảng 1), Kiếm hiệp/Cổ trang (Bảng 2) và Nâng cấp từ vựng (Bảng 3), khóa phương án dịch mộc mạc đời thường.
   - **Khóa nhịp cú pháp (`syntactic_rhythm_locks`):** Bắt buộc có **ít nhất 1 câu khóa không đổi cú pháp** (`lock_type: "clause_parity_lock"`). Các câu thuộc ngoại lệ cấu trúc đặc thù (`lock_type: "special_structure_exception"`) tra cứu tại Mục 11 của `style-guide.md` (`style_extractor.py 11` hoặc `sample_extractor.py -r`) và chỉ khai báo khi chương thực tế có ngoại lệ.
   - **Phẫu thuật câu trọng yếu (`key_sentences_drill`) với Mỏ Neo Nghĩa Đen & 5 Câu Hỏi Kiểm Toán:** Đối chiếu `[Gốc JP]` với `[Bản Nghĩa Đen]` (có sẵn trong `.literal.aligned.json`) qua 5 câu hỏi bên dưới để chốt `locked_vietnamese`. Bổ sung trường `reference` nếu tham khảo `style-guide.md` hoặc `human-samples.md`.
   - Xuất `.agents/resources/[số].preflight.json` và kiểm định qua `preflight_validator.py` (đạt `0 errors` mới được sang Giai đoạn 4). Đây là **cổng neo chuẩn tư duy** (đạt ít nhất ngưỡng tối thiểu 2-4-6 và 2-3 drills).

> [!CAUTION]
> **5 CÂU HỎI KIỂM TOÁN BẮT BUỘC KHI ĐỐI CHIẾU `JP – LITERAL` (CHỐT CHẶN ZERO-MODIFICATION):**
> 1. *Kiểm tra Giữ nguyên (Zero-Modification Check):* Câu `[Bản Nghĩa Đen]` trong `.literal.aligned.json` này người Việt đọc có hiểu đúng nghĩa, đúng ngữ pháp và gọn gàng không? **Nếu ĐÃ ĐÚNG NGỮ PHÁP VÀ RÕ NGHĨA -> BẮT BUỘC GIỮ NGUYÊN BẢN LITERAL TRONG `[số].md`, DỪNG LẠI NGAY, CẤM GỌI `edit_file` SỬA ĐỔI.**
> 2. *Dung lượng & Cắt từ bồi (Zero-Padding & Length Ceiling):* Nếu phải chỉnh lại trật tự từ cho thuận ngữ pháp tiếng Việt, câu sau khi sửa có bị lén chèn thêm thán từ, phó từ mức độ, từ nối chuyển tiếp hay giải nghĩa ngầm không? Độ dài có vượt quá 1.2 lần câu gốc (`ratio > 0.88`) không? Nếu có -> **XÓA NGAY TỪ THỪA**.
> 3. *Chống nâng cấp từ vựng & Triệt tiêu sến súa (De-escalation Check):* Động từ và tính từ sau sửa có giữ đúng cấp độ đời thường không, hay vừa bị nâng cấp thành từ Hán-Việt bóng bẩy / văn học cũ / cải lương sến súa (Bảng 1, 2, 3)?
> 4. *Khóa Từ láy & Thành ngữ (Onomatopoeia Check):* Trong `[Gốc JP]` có mặt chữ từ tượng thanh / tượng hình (`オノマトペ`) không? **Nếu không có -> BẮT BUỘC XÓA MỌI TỪ LÁY HOẶC THÀNH NGỮ TRONG CÂU DỊCH.**
> 5. *Kiểm tra lạm dụng `human-samples.md`:* Sự điều chỉnh (nếu có) chỉ là để sửa lỗi ngữ pháp dịch máy / khô cứng theo `style-guide.md` Mục 11 & `human-samples.md` (Mục 17, 18, 19), tuyệt đối không tự ý phóng tác thêm thắt.

### Giai đoạn 4: Phẫu Thuật Sửa Có Chủ Đích (`edit_file` Only) & Bộ Lọc Cơ Học
1. **Chỉ dùng `edit_file` sửa trực tiếp vào `[số].md` (Cách A — Tuyệt đối không viết lại toàn file):**
   - Rà tuần tự từng Scene Block trong `.agents/resources/[số].literal.aligned.json` (kèm các câu lân cận để giữ mạch văn), chỉ dùng `edit_file` sửa trực tiếp lên `[số].md` cho **tất cả các câu thực sự cần sửa**:
     1. Các câu đã chốt `locked_vietnamese` trong `.preflight.json`;
     2. Mọi câu bị `linter.py --aligned` cảnh báo từ cấm hoặc vượt trần dung lượng;
     3. Các câu ngoài `.preflight.json` nhưng khi soi cặp `JP – Literal` thấy rõ bị sai ngữ pháp tiếng Việt, tối nghĩa, lặp từ vụng về hoặc khô cứng theo chuẩn `style-guide.md` Mục 11 & `human-samples.md` (Mục 17, 18, 19).
   - **Toàn bộ các câu literal đã đạt chuẩn 1:1 còn lại bị CẤM chạm vào.** Lấy trực tiếp `vi_text` đã có trong `.literal.aligned.json` làm `Target` cho `edit_file` lên `[số].md` (không `read_file` lại toàn bộ `[số].md` và không chép lặp `[Gốc JP]`/`[Bản Nghĩa Đen]` trong `<thought>` cho các câu ngoài `.preflight.json`). Tuyệt đối không gọi `linter.py -t` lẻ tẻ từng câu trước khi sửa xong.
2. **Bộ lọc quét âm tính cơ học trên file (Negative Linter Pass):**
   - Sau khi sửa xong toàn bộ điểm cần thiết trên `[số].md`, chạy `python -B .agents/skills/novel-translator/scripts/linter.py [số].md` để quét 1 lần và sửa tiếp bằng `edit_file` nếu còn lỗi cho tới khi đạt tuyệt đối `0 errors`.
   - Sau khi căn chỉnh song ngữ bản cuối bằng `aligner.py`, bắt buộc chạy `python -B .agents/skills/novel-translator/scripts/linter.py --aligned .agents/resources/[số].aligned.json` để kiểm soát trần dung lượng (Length Ceiling) trước khi gửi cho Subagent `novel-editor`.
