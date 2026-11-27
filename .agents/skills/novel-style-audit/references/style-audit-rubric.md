# Tiêu Chí Đánh Giá & Gọt Giũa Văn Phong (Style Audit Rubric)

Tài liệu tham khảo nghiệp vụ dành cho Subagent `novel-editor`: cung cấp bảng phân loại **5 Trụ cột kiểm toán**, dấu hiệu bắt lỗi khi đối chiếu `aligned.json` và quy chuẩn điền các trường trong báo cáo audit.

---

## 1. Hệ Thống 5 Trụ Cột Đánh Giá & Dấu Hiệu Bắt Lỗi

Rà soát từng cặp `jp_text` và `vi_text` trong `.aligned.json`. Chỉ tạo đề xuất sửa đổi khi chỉ ra được lỗi thuộc 1 trong 5 Trụ cột dưới đây (đồng thời là danh mục nhãn chuẩn cho trường `reference`):

### `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng`
- **Chốt chặn phân biệt (Sát gốc 1:1 vs. Lỗi dịch / Nén gãy nghĩa):**
  - Nếu câu `vi_text` bám sát mặt chữ/trật tự `jp_text`, **đã đúng ngữ pháp tiếng Việt, đọc tự nhiên khi đứng riêng, hợp ngữ cảnh với chủ thể câu và sạch từ cấm** ➔ đó là **dịch sát gốc đạt chuẩn (`Zero-Modification`)**, **TUYỆT ĐỐI GIỮ NGUYÊN**, không được gán nhãn "word-by-word đơ cứng" để viết lại hay làm mượt thêm. Ngược lại, **tuyệt đối không dùng `Zero-Modification` để bỏ qua câu tuy ngắn gọn, sạch từ cấm nhưng ghép từ gượng gạo hoặc tối nghĩa**.
- **Dấu hiệu bắt lỗi (chỉ bắt khi có bằng chứng cơ học sau):**
  - **Sai nghĩa / Dịch đen thành ngữ, từ ghép Hán-Nhật & từ đa nghĩa lạc ngữ cảnh:** Dịch từng chữ khiến nghĩa tiếng Việt bị sai, vô nghĩa hoặc ngô nghê (ví dụ dịch đen thành ngữ, dịch nhầm `一度` thành `"một lần"` thay vì `"một khi"`, dịch thô từ ghép kiểu `"ma pháp chết ngay"`, `"hình minh họa đều có thể viết"`, hoặc lấy nghĩa đen hẹp/chỉ thái độ người của từ đa nghĩa hay từ ẩn dụ trong ngoặc `「」` áp gượng cho vật/cơ chế như `もったいぶって` ➔ `"làm bộ"` cho ma pháp thay vì `"từ tốn"`).
  - **Nén chữ quá đà / Tự chế từ ghép gãy nghĩa & Thiếu từ nối ngữ pháp:** Gộp hai thành phần nghĩa khác nhau thành một từ ghép lạ tai/vô nghĩa trong tiếng Việt, cắt mất sắc thái từ thực hoặc bỏ sót từ chức năng nối vế (`là`, `rằng`, `để`, `khi`, `nếu`) khiến câu tối nghĩa (ví dụ: `喜び勇んですぐアメリカに送る愚を犯さず済んだ` bị nén thành `"tránh được sai lầm vội mừng gửi ngay sang Mỹ"` — gộp `喜び勇んで + すぐ` thành từ vô nghĩa `"vội mừng"`, mất sắc thái `ngớ ngẩn/dại` của `愚` và thiếu từ nối `"là"`; chuẩn phải là `"tránh được sai lầm ngớ ngẩn là vội vàng gửi nó sang Mỹ"` hoặc `"tránh được chuyện dại dột là vội vàng gửi ngay sang Mỹ"`).
  - **Gọt quá đà / Thiếu thành phần ngữ pháp gốc gây tối nghĩa:** Lược bỏ mất từ nối điều kiện/giả định/khả năng hoặc từ quan hệ sở hữu có mặt chữ ở câu gốc (như bỏ `"Nếu"` của `～れば`) hoặc nén động từ quá cụt khiến câu bị đơn giản hóa quá mức và tối nghĩa.
  - **Sai hoặc lủng củng ngữ pháp tiếng Việt:** Bị động hóa vô lý (`được/bị`), bám bổ ngữ nhánh trái dài làm nhầm quan hệ bổ nghĩa, danh từ hóa nặng nề kiểu hành chính (`sự/việc + tính/động từ` như `"sự nhẹ chi phí"`, chuỗi chồng lớp `"lý do của độ khó trong việc..."`), lặp topic `は -> thì`, hoặc giữ nguyên cặp liên từ tiếng Nhật gây sai logic tiếng Việt (`Tuy... nên...` từ `...から...けど`).
  - **Dính cấu trúc Translationese (Bảng 1 `anti-ai-guide.md`):** Lặp đại từ sở hữu thừa (`cha mẹ tôi, em gái tôi...`), thêm tiền tố `vị` trước chức danh, dùng `chúng mình` sai ngôi hoặc trạng từ hóa nhấn mạnh thừa thãi.
- **Cách gọt (Syntax-Only Adjustment & Phép Trừ):** Chỉ đảo lại trật tự vế cho đúng ngữ pháp tiếng Việt, bỏ cấu trúc dịch máy hoặc sửa đúng từ nối/thành ngữ sai nghĩa; **cấm chèn thêm từ đệm, tính từ hoặc giải nghĩa ngầm** làm tăng dung lượng câu (không xâm phạm Trụ cột 2). Khi cần đối chiếu ranh giới giữa câu 1:1 đạt chuẩn và câu lủng củng được phép tách/đảo, tra cứu bộ chuẩn cú pháp bằng `sample_extractor.py --audit`.

### `Trụ cột 2: Cấm bôi vẽ & Diễn đạt lê thê`
- **Dấu hiệu bắt lỗi:**
  - **Bồi từ vô căn cứ (Unprompted Padding):** Tự ý chèn thán từ phóng đại, phó từ tăng mức độ cảm xúc, tính từ trang trí hoặc từ nhấn mạnh không có cơ sở trong `jp_text` *(không bắt lỗi các từ chức năng ngữ pháp bắt buộc và tiểu từ tình thái nhẹ phản ánh trực tiếp sắc thái đuôi câu, trợ từ hoặc giọng điệu nhân vật trong bản gốc)*.
  - **Giải nghĩa ngầm (Implicit Exposition):** Suy diễn câu ngắn gọn, hàm súc của tác giả thành câu giải thích dài dòng, làm câu vượt trần dung lượng (`Length Ceiling > 0.88`, tức tỷ lệ `số từ VI / số ký tự JP`).
  - **Chẻ câu & Bồi liên từ (áp dụng phân loại dấu phẩy 2 trường hợp):** Tự ý tách/nối mệnh đề kèm cặp liên từ phân tích/nghị luận dài dòng, lặp liên từ nối đơn trong cùng một câu, bôi vẽ triết lý/kịch tính hóa không có trong nguyên tác, hoặc phá nhịp dấu phẩy ở các câu liệt kê song song, miêu tả nối tiếp và hành động gấp gáp. *(Chốt chặn chống cắt khô: Không bắt lỗi khi câu dùng tối đa một liên từ nối đơn nhẹ thay cho dấu phẩy ở vế trình tự, điều kiện ngắn hoặc đối thoại tự nhiên để câu không bị cộc, miễn nằm trong khoảng dung lượng tự nhiên `<= 0.85`).*
- **Cách gọt (Phép Trừ):** Cắt bỏ 100% từ bồi vô căn cứ, cặp liên từ nghị luận, liên từ lặp thừa và phần giải nghĩa ngầm, giữ đúng số mệnh đề và độ tự nhiên của câu mà không cắt cụt làm khô lời văn.

### `Trụ cột 3: Bài trừ Tiên hiệp / Kiếm hiệp / Cổ trang`
- **Dấu hiệu bắt lỗi:**
  - Dùng từ ngữ, đại từ, liên từ mang phong vị truyện mạng, tu tiên, kiếm hiệp hoặc cổ trang phong kiến Trung Quốc trong bối cảnh Light Novel hiện đại (đối chiếu Bảng 2 của `anti-ai-guide.md`).
- **Cách gọt (Phép Trừ):** Thay bằng từ vựng hiện đại, đời thường đúng sắc thái gốc.

### `Trụ cột 4: Giữ nguyên văn phong nguyên tác & Điều tiết từ láy/thành ngữ`
- **Dấu hiệu bắt lỗi:**
  - **Biến dạng tính cách & ngữ khí thoại:** Gán ghép tính cách tăng động, bỗ bã, nhí nhảnh, chửi thề, tiếng lóng mạng hoặc làm sến lời thoại lệch với lứa tuổi và quan hệ nhân vật trong `jp_text`.
  - **Hạ cấp suồng sã quá đà ở ngữ cảnh trung tính:** Tự ý đẩy các câu trần thuật, giải thích cơ chế hoặc mô tả khách quan vốn dùng từ trung tính trong `jp_text` sang tiếng lóng hay khẩu ngữ bỗ bã quá mức chỉ để tránh cảm giác dịch cứng *(chốt chặn: không sửa nếu `jp_text` thực sự dùng khẩu ngữ bông đùa/suồng sã)*.
  - **Tự bịa từ láy tu từ / thành ngữ hoa mỹ:** Dùng từ láy tu từ hoặc tượng thanh tự bịa khi `jp_text` không hề có từ tượng thanh/tượng hình (`オノマトペ`) hay sắc thái tương đương; thay câu trần thuật mộc mạc bằng thành ngữ hoa mỹ, cổ trang hoặc sáo rỗng *(không bắt lỗi từ láy từ vựng phổ thông và quán dụng ngữ thuần Việt đời thường khớp trực tiếp đơn vị nghĩa và sắc thái của cụm từ gốc)*.
- **Cách gọt (Phép Trừ & Trả đúng tầng sắc thái):** Xóa từ láy, thành ngữ hoặc tiếng lóng tự bịa; trả thoại, văn giải thích và lời dẫn về đúng tầng từ vựng trung tính/khách quan hoặc khẩu khí chuẩn mực của tác giả.

### `Trụ cột 5: Cấm nâng cấp động từ & tính từ`
- **Dấu hiệu bắt lỗi:**
  - Tự ý biến động từ/tính từ mộc mạc đời thường trong `jp_text` thành từ Hán-Việt bóng bẩy, từ văn học cũ hoặc từ phóng đại mức độ (đối chiếu Bảng 3 của `anti-ai-guide.md`).
- **Cách gọt (Phép Trừ):** Hạ cấp về động từ/tính từ tiếng Việt phổ thông tương ứng 1:1 với nguyên tác.

---

## 2. Tiêu Chuẩn Nội Dung Đề Xuất (`proposed_text`)

1. **Quy tắc Độ dài 2 Nhánh & Đủ Nghĩa:**
   - **Lỗi Trụ cột 2–5** (bôi chữ, giải nghĩa ngầm, cổ trang, từ láy tu từ, nâng cấp từ): Chỉ cắt gọn từ thừa hoặc hạ cấp từ vựng; độ dài `proposed_text` bắt buộc ngắn hơn hoặc bằng `vi_text`.
   - **Lỗi Trụ cột 1** (sai nghĩa, nén chữ gãy nghĩa, thiếu từ nối ngữ pháp, sai kết hợp từ): `proposed_text` **được phép dài hơn `vi_text`** để khôi phục trọn nghĩa, sắc thái gốc và độ tự nhiên tiếng Việt (miễn giữ `ratio <= 0.88` và không chêm từ bồi).
2. **Không thay thế bằng từ bồi mới:** Nghiêm cấm thay một từ tô vẽ này bằng một từ khẩu ngữ, từ láy hoặc tính từ khác cũng không có trong `jp_text`.
3. **Bảo toàn ngữ cảnh chương:** Tuân thủ đúng ngôi kể, tên nhân vật, thuật ngữ và quy chuẩn kính ngữ/xưng hô (`style_nuances`).
4. **Quy chuẩn riêng cho tiêu đề (`block_id: 0`):** Khi đề xuất sửa tiêu đề chương, bắt buộc giữ nguyên tiền tố `# Chương [số]: ` và chỉ viết hoa chữ cái đầu tên chương cùng danh từ riêng.

---

## 3. Quy Chuẩn Điền Trường `reason` & `reference`

- **`reason`:** Nêu ngắn gọn, trực diện từ/cụm từ thừa hoặc lỗi cụ thể trong `vi_text` so với `jp_text` và hướng cắt/hạ cấp (ví dụ: *"Cụm '...' là giải nghĩa ngầm không có trong '...'; rút gọn thành '...'"*, *"Hạ cấp động từ Hán-Việt '...' về từ đời thường '...'"*).
- **`reference`:**
  - **Mặc định (Trụ cột 2, 3, 4, 5 hoặc từ cấm):** Điền chính xác **1 trong 5 nhãn Trụ cột** ở Mục 1 hoặc chỉ rõ bảng quy tắc tại `anti-ai-guide.md` (ví dụ: `Trụ cột 2: Cấm bôi vẽ & Diễn đạt lê thê`, `anti-ai-guide.md: Bảng 3 - Chống nâng cấp động từ & tính từ`).
  - **Khi sửa `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng` (hoặc khóa nhịp 1:1 có đối chiếu `sample_extractor.py`):**
    - Bắt buộc ghi rõ **Số Mục kèm Chỉ mục ví dụ đối chiếu cụ thể** (`Mục X.Y` / `15A` / `15B.x` / `17A.x` và trích dẫn ngắn ví dụ đối chiếu/kỹ thuật tương ứng) nhận được từ script `sample_extractor.py` (`--audit`, `-r`, `-s ... --syntax`), kết hợp với đầu mục `style-guide.md Mục 11` (`11.1 Chuỗi thể て quá dài`, `11.2 Mệnh đề bổ ngữ đứng trước quá dài`, `11.3 Độc thoại cụt`, hoặc `Khóa nhịp 1:1 mặc định`) hoặc `anti-ai-guide.md: Bảng 1` nếu có:
    - *Ví dụ áp dụng Mục 11.2 + chỉ mục ví dụ đối chiếu trong `human-samples.md`:*
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | style-guide.md Mục 11.2 (Mệnh đề bổ ngữ đứng trước quá dài) | human-samples.md Mục 15B.2 & Mục 1.2 (Ví dụ: "二年半かけて解凍しなきゃならん大氷河を..." - Đảo mệnh đề bổ ngữ đứng trước)`
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | style-guide.md Mục 11.2 (Mệnh đề bổ ngữ đứng trước quá dài) | human-samples.md Mục 17A.2 (Ví dụ: "魔法医学科との取り合いの末に獲得した死刑囚を..." - Đưa định ngữ thời gian dài lên đầu)`
    - *Ví dụ áp dụng Mục 11.1 hoặc 11.3 + chỉ mục ví dụ đối chiếu:*
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | style-guide.md Mục 11.1 (Chuỗi thể て quá dài) | human-samples.md Mục 15B.1 & Mục 4.1 (Ví dụ: "社会人になってから...耐えられず..." - Tách chuỗi thể て)`
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | style-guide.md Mục 11.3 (Độc thoại cụt) | human-samples.md Mục 15B.3 & Mục 12.1 (Ví dụ: "白鴉からしてみれば至極当然、アホの極みである" - Ngắt câu cụt đanh thép)`
    - *Ví dụ tham khảo các chỉ mục ví dụ đối chiếu khác trong `human-samples.md` (thoát word-by-word, tách vế nhượng bộ, tinh giản cấu trúc hành chính...):*
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | human-samples.md Mục 3.1 (Ví dụ: "単純に強いが、強いばかりではない" - Thoát bẫy dịch word-by-word máy móc)`
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | human-samples.md Mục 17A.1 (Ví dụ: "成果に繋がっていないだけで..." - Tách vế nhượng bộ ～だけで)`
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | anti-ai-guide.md: Bảng 1 (Tránh danh từ hóa "sự + động từ") | human-samples.md Mục 9.2 (Ví dụ: "khả năng bảo trì" - Tinh giản cấu trúc hành chính khô cứng)`
    - *Ví dụ khóa nhịp chống bồi liên từ (Trụ cột 2):*
      `Trụ cột 2: Cấm bôi vẽ & Diễn đạt lê thê | style-guide.md Mục 11 (Khóa nhịp 1:1 mặc định) | human-samples.md Mục 15A (Ví dụ: "空中戦では竜の魔女に一日の長があった..." - Cấm bồi cặp liên từ)`
