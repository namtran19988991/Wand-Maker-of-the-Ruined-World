# Tiêu Chí Đánh Giá & Gọt Giũa Văn Phong (Style Audit Rubric)

Tài liệu tham khảo nghiệp vụ dành cho Subagent `novel-editor`: cung cấp bảng phân loại **5 Trụ cột kiểm toán**, dấu hiệu bắt lỗi khi đối chiếu `aligned.json` và quy chuẩn điền các trường trong báo cáo audit.

---

## 1. Hệ Thống 5 Trụ Cột Đánh Giá & Dấu Hiệu Bắt Lỗi

Rà soát từng cặp `jp_text` và `vi_text` trong `.aligned.json`. Chỉ tạo đề xuất sửa đổi khi chỉ ra được lỗi thuộc 1 trong 5 Trụ cột dưới đây (đồng thời là danh mục nhãn chuẩn cho trường `reference`):

### `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng`
- **Chốt chặn phân biệt (Sát gốc 1:1 vs. Word-by-word lỗi):**
  - Nếu câu `vi_text` bám sát mặt chữ/trật tự `jp_text` nhưng **đã đúng ngữ pháp tiếng Việt, rõ nghĩa và sạch từ cấm** ➔ đó là **dịch sát gốc đạt chuẩn (`Zero-Modification`)**, **TUYỆT ĐỐI GIỮ NGUYÊN**, không được gán nhãn "word-by-word đơ cứng" để viết lại hay làm mượt thêm.
- **Dấu hiệu bắt lỗi (chỉ bắt khi có bằng chứng cơ học sau):**
  - **Sai nghĩa / Dịch đen thành ngữ:** Dịch từng chữ khiến nghĩa tiếng Việt bị sai, vô nghĩa hoặc sến (ví dụ dịch đen thành ngữ/cụm cố định tiếng Nhật).
  - **Sai hoặc lủng củng ngữ pháp tiếng Việt:** Bị động hóa vô lý (`được/bị`), bám bổ ngữ nhánh trái dài làm nhầm quan hệ bổ nghĩa, hoặc giữ nguyên cặp liên từ tiếng Nhật gây sai logic tiếng Việt (`Tuy... nên...` từ `...から...けど`).
  - **Dính cấu trúc Translationese (Bảng 1 `anti-ai-guide.md`):** Lặp đại từ sở hữu thừa (`cha mẹ tôi, em gái tôi...`), thêm tiền tố `vị` trước chức danh, dùng `chúng mình` sai ngôi hoặc trạng từ hóa nhấn mạnh thừa thãi.
- **Cách gọt (Syntax-Only Adjustment & Phép Trừ):** Chỉ đảo lại trật tự vế cho đúng ngữ pháp tiếng Việt, bỏ cấu trúc dịch máy hoặc sửa đúng từ nối/thành ngữ sai nghĩa; **cấm chèn thêm từ đệm, tính từ hoặc giải nghĩa ngầm** làm tăng dung lượng câu (không xâm phạm Trụ cột 2). Khi cần đối chiếu ranh giới giữa câu 1:1 đạt chuẩn và câu lủng củng được phép tách/đảo, tra cứu bộ chuẩn cú pháp bằng `sample_extractor.py --audit`.

### `Trụ cột 2: Cấm bôi vẽ & Diễn đạt lê thê`
- **Dấu hiệu bắt lỗi:**
  - **Bồi từ vô căn cứ (Unprompted Padding):** Tự ý chèn thán từ, phó từ mức độ, tính từ trang trí hoặc từ nhấn mạnh không có mặt chữ tương đương trong `jp_text`.
  - **Giải nghĩa ngầm (Implicit Exposition):** Suy diễn câu ngắn gọn, hàm súc của tác giả thành câu giải thích dài dòng, làm câu vượt trần dung lượng (`Length Ceiling > 0.88` / `1.2x`).
  - **Chẻ câu & Bồi liên từ:** Tự ý tách/nối mệnh đề kèm cặp liên từ phân tích dài dòng hoặc bôi vẽ triết lý/kịch tính hóa không có trong nguyên tác.
- **Cách gọt (Phép Trừ):** Cắt bỏ 100% từ bồi và phần giải nghĩa thừa, giữ đúng số mệnh đề và dung lượng ý gọn ghẽ của tác giả.

### `Trụ cột 3: Bài trừ Tiên hiệp / Kiếm hiệp / Cổ trang`
- **Dấu hiệu bắt lỗi:**
  - Dùng từ ngữ, đại từ, liên từ mang phong vị truyện mạng, tu tiên, kiếm hiệp hoặc cổ trang phong kiến Trung Quốc trong bối cảnh Light Novel hiện đại (đối chiếu Bảng 2 của `anti-ai-guide.md`).
- **Cách gọt (Phép Trừ):** Thay bằng từ vựng hiện đại, đời thường đúng sắc thái gốc.

### `Trụ cột 4: Giữ nguyên văn phong nguyên tác & Điều tiết từ láy/thành ngữ`
- **Dấu hiệu bắt lỗi:**
  - **Biến dạng tính cách & ngữ khí thoại:** Gán ghép tính cách tăng động, bỗ bã, nhí nhảnh, chửi thề, tiếng lóng mạng hoặc làm sến lời thoại lệch với lứa tuổi và quan hệ nhân vật trong `jp_text`.
  - **Tự bịa từ láy / thành ngữ:** Dùng từ láy khi `jp_text` không hề có từ tượng thanh / tượng hình (`オノマトペ`) hay ngữ khí tương đương; thay câu trần thuật bình thường bằng thành ngữ 4 chữ.
- **Cách gọt (Phép Trừ):** Xóa từ láy, thành ngữ hoặc tiếng lóng tự bịa; trả thoại và lời dẫn về đúng chất giọng khách quan, chừng mực của tác giả.

### `Trụ cột 5: Cấm nâng cấp động từ & tính từ`
- **Dấu hiệu bắt lỗi:**
  - Tự ý biến động từ/tính từ mộc mạc đời thường trong `jp_text` thành từ Hán-Việt bóng bẩy, từ văn học cũ hoặc từ phóng đại mức độ (đối chiếu Bảng 3 của `anti-ai-guide.md`).
- **Cách gọt (Phép Trừ):** Hạ cấp về động từ/tính từ tiếng Việt phổ thông tương ứng 1:1 với nguyên tác.

---

## 2. Tiêu Chuẩn Nội Dung Đề Xuất (`proposed_text`)

1. **Thuần Phép Trừ:** Chỉ cắt gọn từ thừa, sửa lỗi cú pháp dịch máy hoặc hạ cấp từ vựng; độ dài phải ngắn hơn hoặc bằng `vi_text` (trừ trường hợp sửa lỗi dịch thiếu ý hoặc sai nghĩa nghiêm trọng).
2. **Không thay thế bằng từ bồi mới:** Nghiêm cấm thay một từ tô vẽ này bằng một từ khẩu ngữ, từ láy hoặc tính từ khác cũng không có trong `jp_text`.
3. **Bảo toàn ngữ cảnh chương:** Tuân thủ đúng ngôi kể, tên nhân vật, thuật ngữ và quy chuẩn kính ngữ/xưng hô (`style_nuances`).
4. **Quy chuẩn riêng cho tiêu đề (`block_id: 0`):** Khi đề xuất sửa tiêu đề chương, bắt buộc giữ nguyên tiền tố `# Chương [số]: ` và chỉ viết hoa chữ cái đầu tên chương cùng danh từ riêng.

---

## 3. Quy Chuẩn Điền Trường `reason` & `reference`

- **`reason`:** Nêu ngắn gọn, trực diện từ/cụm từ thừa hoặc lỗi cụ thể trong `vi_text` so với `jp_text` và hướng cắt/hạ cấp (ví dụ: *"Cụm '...' là giải nghĩa ngầm không có trong '...'; rút gọn thành '...'"*, *"Hạ cấp động từ Hán-Việt '...' về từ đời thường '...'"*).
- **`reference`:**
  - **Mặc định (Trụ cột 2, 3, 4, 5 hoặc từ cấm):** Điền chính xác **1 trong 5 nhãn Trụ cột** ở Mục 1 hoặc chỉ rõ bảng quy tắc tại `anti-ai-guide.md` (ví dụ: `Trụ cột 2: Cấm bôi vẽ & Diễn đạt lê thê`, `anti-ai-guide.md: Bảng 3 - Chống nâng cấp động từ & tính từ`).
  - **Khi sửa Trụ cột 1 hoặc khóa nhịp 1:1 theo tham khảo `sample_extractor.py`:** Ghi nối chi tiết đầu mục áp dụng từ `style-guide.md Mục 11` (chỉ rõ 1 trong 3 đầu mục: `11.1 Chuỗi thể て quá dài`, `11.2 Mệnh đề bổ ngữ đứng trước quá dài`, `11.3 Độc thoại cụt`, hoặc `Khóa nhịp 1:1 mặc định`) **kèm** mục ví dụ tham khảo từ `human-samples.md` nhận qua `sample_extractor.py` (nếu có):
    - *Ví dụ áp dụng Mục 11 + `human-samples.md`:*
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | style-guide.md Mục 11.2 (Mệnh đề bổ ngữ đứng trước quá dài) | human-samples.md Mục 15B / Mục 1`
    - *Ví dụ áp dụng Mục 11.1 hoặc 11.3:*
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | style-guide.md Mục 11.1 (Chuỗi thể て quá dài) | human-samples.md Mục 15B / Mục 4`
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | style-guide.md Mục 11.3 (Độc thoại cụt) | human-samples.md Mục 15B / Mục 12`
    - *Ví dụ tham khảo mẫu `human-samples.md` khác (không thuộc 3 đầu mục Mục 11):*
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | human-samples.md Mục 3 (Thoát bẫy word-by-word)`
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | human-samples.md Mục 17A (Tách vế nhượng bộ ～だけで)`
    - *Ví dụ khóa nhịp chống bồi liên từ (Trụ cột 2):*
      `Trụ cột 2: Cấm bôi vẽ & Diễn đạt lê thê | style-guide.md Mục 11 (Khóa nhịp 1:1 mặc định) | human-samples.md Mục 15A (Cấm bồi cặp liên từ)`
