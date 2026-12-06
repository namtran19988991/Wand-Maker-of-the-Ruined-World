# Tiêu Chí Đánh Giá & Gọt Giũa Văn Phong (Style Audit Rubric)

Tài liệu tham khảo nghiệp vụ dành cho Subagent `novel-editor`: cung cấp bảng phân loại **5 Trụ cột kiểm toán**, dấu hiệu bắt lỗi khi đối chiếu `aligned.json` và quy chuẩn điền các trường trong báo cáo audit.

---

## 1. Hệ Thống 5 Trụ Cột Đánh Giá & Dấu Hiệu Bắt Lỗi

Rà soát từng cặp `jp_text` và `vi_text` trong `.aligned.json`. Chỉ tạo đề xuất sửa đổi khi chỉ ra được lỗi thuộc 1 trong 5 Trụ cột dưới đây (đồng thời là danh mục nhãn chuẩn cho trường `reference`):

### `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng`
- **Chốt chặn phân biệt (Sát gốc 1:1 vs. Lỗi dịch / Nén gãy nghĩa):**
  - Giữ bản Việt đã đúng nghĩa, đúng ngữ pháp, sạch từ cấm và đọc tự nhiên trong cả đoạn (`Zero-Modification`). Xét các câu bên cạnh để nhận ra chỗ lặp chủ thể, mơ hồ hoặc ngắt đứt mạch dù từng câu đứng riêng đọc ổn.
- **Dấu hiệu bắt lỗi (chỉ bắt khi có bằng chứng cơ học sau):**
  - **Sai nghĩa / Dịch đen thành ngữ, từ ghép Hán-Nhật & từ đa nghĩa lạc ngữ cảnh:** Dịch từng chữ khiến nghĩa tiếng Việt bị sai, vô nghĩa hoặc ngô nghê (ví dụ dịch đen thành ngữ, dịch nhầm `一度` thành `"một lần"` thay vì `"một khi"`, dịch thô từ ghép kiểu `"ma pháp chết ngay"`, `"hình minh họa đều có thể viết"`, hoặc lấy nghĩa đen hẹp/chỉ thái độ, cảm xúc của người áp gượng cho vật, cơ chế hay sự kiện/đối tượng của hành động cụ thể làm lệch trường nghĩa khi đọc cả câu — như `もったいぶって` ➔ `"làm bộ"` cho ma pháp thay vì `"từ tốn"`, hoặc dùng từ chỉ cảm xúc của người cho một sự kiện bị phòng thủ/đối phó).
  - **Nén chữ quá đà / Tự chế từ ghép gãy nghĩa & Thiếu từ nối ngữ pháp:** Gộp hai thành phần nghĩa khác nhau thành một từ ghép lạ tai/vô nghĩa trong tiếng Việt, cắt mất sắc thái từ thực hoặc bỏ sót từ chức năng nối vế (`là`, `rằng`, `để`, `khi`, `nếu`) khiến câu tối nghĩa (ví dụ: `喜び勇んですぐアメリカに送る愚を犯さず済んだ` bị nén thành `"tránh được sai lầm vội mừng gửi ngay sang Mỹ"` — gộp `喜び勇んで + すぐ` thành từ vô nghĩa `"vội mừng"`, mất sắc thái `ngớ ngẩn/dại` của `愚` và thiếu từ nối `"là"`; chuẩn phải là `"tránh được sai lầm ngớ ngẩn là vội vàng gửi nó sang Mỹ"` hoặc `"tránh được chuyện dại dột là vội vàng gửi ngay sang Mỹ"`).
  - **Gọt quá đà / Thiếu thành phần ngữ pháp gốc gây tối nghĩa:** Lược bỏ mất từ nối điều kiện/giả định/khả năng hoặc từ quan hệ sở hữu có mặt chữ ở câu gốc (như bỏ `"Nếu"` của `～れば`) hoặc nén động từ quá cụt khiến câu bị đơn giản hóa quá mức và tối nghĩa.
  - **Sai hoặc lủng củng ngữ pháp tiếng Việt:** Bị động hóa vô lý (`được/bị`), bám bổ ngữ nhánh trái dài làm nhầm quan hệ bổ nghĩa, danh từ hóa nặng nề kiểu hành chính (`sự/việc + tính/động từ` như `"sự nhẹ chi phí"`, chuỗi chồng lớp `"lý do của độ khó trong việc..."`), lặp topic `は -> thì`, hoặc giữ nguyên cặp liên từ tiếng Nhật gây sai logic tiếng Việt (`Tuy... nên...` từ `...から...けど`).
  - **Dính cấu trúc Translationese (Bảng 1 `anti-ai-guide.md`):** Lặp đại từ sở hữu thừa (`cha mẹ tôi, em gái tôi...`), thêm tiền tố `vị` trước chức danh, dùng `chúng mình` sai ngôi hoặc trạng từ hóa nhấn mạnh thừa thãi.
- **Cách sửa cú pháp.** Chỉ ra chỗ câu Việt gượng, mơ hồ hoặc sai điểm ngắt. Chọn cách sửa vừa đủ theo `expression-guide.md` Mục 1, gồm tách, đảo, gộp, đổi dấu ngắt hoặc diễn đạt lại. Kiểm lại từng ý, chủ thể, quan hệ giữa các vế và điểm nhấn. Dùng `style_extractor.py --technique <mã>` khi cần tra kỹ thuật và ví dụ.

### `Trụ cột 2: Cấm bôi vẽ & Diễn đạt lê thê`
- **Dấu hiệu bắt lỗi:**
  - **Bồi từ vô căn cứ (Unprompted Padding):** Tự ý chèn thán từ, phó từ mức độ, tính từ trang trí hoặc từ nhấn mạnh không có mặt chữ tương đương trong `jp_text`.
  - **Lặp lại đối tượng ngữ cảnh không cần thiết:** Giữ nguyên các cụm quy chiếu mơ hồ chỉ định lại chủ đề vừa nhắc ở câu liền trước khi lược bỏ đi câu tiếng Việt vẫn rõ nghĩa, tự nhiên hơn.
  - **Giải nghĩa ngầm (Implicit Exposition).** Chỉ ra phần giải thích hoặc suy diễn thêm so với nguyên tác. Tỷ lệ dung lượng là dấu hiệu để tìm đoạn cần đọc lại. Xác định lỗi bằng đối chiếu nghĩa.
  - **Đổi nhịp làm lệch giọng hoặc lệch quan hệ giữa các vế.** Chẳng hạn gắn thêm từ nối khiến hai hành động liên tiếp thành quan hệ nhân quả, hoặc gộp câu làm mất khoảng dừng có chủ ý.
- **Cách gọt.** Bỏ từ bồi và phần giải nghĩa thừa. Khôi phục quan hệ giữa các vế và nhịp cần thiết để giữ giọng gốc.

### `Trụ cột 3: Bài trừ Tiên hiệp / Kiếm hiệp / Cổ trang`
- **Dấu hiệu bắt lỗi:**
  - Dùng từ ngữ, đại từ, liên từ mang phong vị truyện mạng, tu tiên, kiếm hiệp hoặc cổ trang phong kiến Trung Quốc trong bối cảnh Light Novel hiện đại (đối chiếu Bảng 2 của `anti-ai-guide.md`).
- **Cách gọt (Phép Trừ):** Thay bằng từ vựng hiện đại, đời thường đúng sắc thái gốc.

### `Trụ cột 4: Giữ nguyên văn phong nguyên tác & Điều tiết từ láy/thành ngữ`
- **Dấu hiệu bắt lỗi:**
  - **Biến dạng tính cách & ngữ khí thoại:** Gán ghép tính cách tăng động, bỗ bã, nhí nhảnh, chửi thề, tiếng lóng mạng hoặc làm sến lời thoại lệch với lứa tuổi và quan hệ nhân vật trong `jp_text`.
  - **Hạ cấp suồng sã quá đà ở ngữ cảnh trung tính:** Tự ý đẩy các câu trần thuật, giải thích cơ chế hoặc mô tả khách quan vốn dùng từ trung tính trong `jp_text` sang tiếng lóng hay khẩu ngữ bỗ bã quá mức chỉ để tránh cảm giác dịch cứng *(chốt chặn: không sửa nếu `jp_text` thực sự dùng khẩu ngữ bông đùa/suồng sã)*.
- **Khẩu ngữ hóa / Chủ quan hóa lời dẫn truyện không gắn góc nhìn nhân vật:** Ở đoạn dẫn truyện ngôi thứ ba khách quan (không đứng dưới góc nhìn của nhân vật nào), tự ý dùng lối mở đầu hoặc đuôi khẩu ngữ mang giọng người nói bộc lộ cảm xúc/thái độ chủ quan thay vì giọng tường thuật trung tính (đối chiếu `expression-guide.md` Mục 2.6).
  - **Tự bịa từ láy / thành ngữ:** Dùng từ láy khi `jp_text` không hề có từ tượng thanh / tượng hình (`オノマトペ`) hay ngữ khí tương đương; thay câu trần thuật bình thường bằng thành ngữ 4 chữ.
- **Cách gọt (Phép Trừ & Trả đúng tầng sắc thái):** Xóa từ láy, thành ngữ hoặc tiếng lóng tự bịa; trả thoại, văn giải thích và lời dẫn về đúng tầng từ vựng trung tính/khách quan hoặc khẩu khí chuẩn mực của tác giả. Với lời kể gián tiếp và câu giải thích khách quan, kiểm tra nguồn thông tin và mức độ biểu cảm theo `expression-guide.md` Mục 2.

### `Trụ cột 5: Cấm nâng cấp động từ & tính từ`
- **Dấu hiệu bắt lỗi:**
  - Tự ý biến động từ/tính từ mộc mạc đời thường trong `jp_text` thành từ Hán-Việt bóng bẩy, từ văn học cũ hoặc từ phóng đại mức độ (đối chiếu Bảng 3 của `anti-ai-guide.md`).
- **Cách gọt (Phép Trừ):** Hạ cấp về động từ/tính từ tiếng Việt phổ thông tương ứng 1:1 với nguyên tác.

---

## 2. Tiêu Chuẩn Nội Dung Đề Xuất (`proposed_text`)

1. **Quy tắc Độ dài 2 Nhánh & Đủ Nghĩa:**
   - **Lỗi Trụ cột 2–5** (bôi chữ, giải nghĩa ngầm, cổ trang, từ láy tu từ, nâng cấp từ): Chỉ cắt gọn từ thừa hoặc hạ cấp từ vựng; độ dài `proposed_text` bắt buộc ngắn hơn hoặc bằng `vi_text`.
   - Với lỗi Trụ cột 1, `proposed_text` có thể dài hơn `vi_text` khi cần sửa cú pháp hoặc khôi phục nghĩa và sắc thái gốc.
   - Dùng các mốc `> 0.88` và `< 0.42` của tỷ lệ từ Việt trên ký tự Nhật để rà phần thừa hoặc thiếu ý. Sau khi đối chiếu, giữ đề xuất sửa cú pháp có đủ nghĩa và đúng giọng, kể cả khi vượt mốc vì cần nhắc lại chủ thể hoặc dùng từ chức năng.
2. **Không thay thế bằng từ bồi mới:** Nghiêm cấm thay một từ tô vẽ này bằng một từ khẩu ngữ, từ láy hoặc tính từ khác cũng không có trong `jp_text`.
3. **Bảo toàn ngữ cảnh chương:** Tuân thủ đúng ngôi kể và giữ nguyên tên nhân vật, thuật ngữ bản dịch đang dùng nhất quán; chỉ sửa xưng hô hoặc hậu tố kính ngữ khi thấy sai lệch rõ rệt ngay trên ngữ cảnh cặp JP–VI và `style_nuances` (như nhầm vai nói, dịch sai hậu tố kính ngữ).
4. **Quy chuẩn riêng cho tiêu đề (`block_id: 0`):** Khi đề xuất sửa tiêu đề chương, bắt buộc giữ nguyên tiền tố `# Chương [số]: ` và chỉ viết hoa chữ cái đầu tên chương cùng danh từ riêng.

---

## 3. Quy Chuẩn Điền Trường `reason` & `reference`

- Trong **`reason`**, nêu chỗ vướng cụ thể và cách sửa. Ví dụ *“Đưa nhận định ‘chưa rõ’ lên đầu để người đọc nhận ra ngay toàn bộ phần sau là điều chưa được xác định.”*
- **`reference`:**
  - **Mặc định (Trụ cột 2, 3, 4, 5 hoặc từ cấm):** Điền chính xác **1 trong 5 nhãn Trụ cột** ở Mục 1 hoặc chỉ rõ bảng quy tắc tại `anti-ai-guide.md` (ví dụ: `Trụ cột 2: Cấm bôi vẽ & Diễn đạt lê thê`, `anti-ai-guide.md: Bảng 3 - Chống nâng cấp động từ & tính từ`).
  - **Khi sửa sắc thái tường thuật theo Trụ cột 2 hoặc 4.** Sau nhãn trụ cột, dẫn mục đã dùng, chẳng hạn `expression-guide.md Mục 2.1 | human-samples.md Mục 21.1`. Ghi rõ sắc thái JP trong `reason`.
  - **Khi sửa `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng` (hoặc khóa nhịp 1:1 có đối chiếu `sample_extractor.py`):**
    - Ghi nhãn `Trụ cột 1`, rồi dẫn `expression-guide.md Mục 1` khi sửa cú pháp, hoặc `anti-ai-guide.md: Bảng 1` khi áp dụng một quy tắc từ bảng này. Ghi mục con hoặc chỉ mục ví dụ nếu đã dùng. Khi áp dụng tiêu chí chung, dùng Mục 1 và ghi lý do cụ thể trong `reason`.
    - *Ví dụ áp dụng Mục 1.2 + chỉ mục ví dụ đối chiếu trong `human-samples.md`:*
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | expression-guide.md Mục 1.2 (Mệnh đề bổ ngữ đứng trước quá dài) | human-samples.md Mục 15B.2 & Mục 1.2 (Ví dụ: "二年半かけて解凍しなきゃならん大氷河を..." - Đảo mệnh đề bổ ngữ đứng trước)`
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | expression-guide.md Mục 1.2 (Mệnh đề bổ ngữ đứng trước quá dài) | human-samples.md Mục 17A.2 (Ví dụ: "魔法医学科との取り合いの末に獲得した死刑囚を..." - Đưa định ngữ thời gian dài lên đầu)`
    - *Ví dụ áp dụng Mục 1.1 hoặc 1.3 + chỉ mục ví dụ đối chiếu:*
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | expression-guide.md Mục 1.1 (Chuỗi thể て quá dài) | human-samples.md Mục 15B.1 & Mục 4.1 (Ví dụ: "社会人になってから...耐えられず..." - Tách chuỗi thể て)`
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | expression-guide.md Mục 1.3 (Độc thoại cụt) | human-samples.md Mục 15B.3 & Mục 12.1 (Ví dụ: "白鴉からしてみれば至極当然、アホの極みである" - Ngắt câu cụt đanh thép)`
    - *Ví dụ tham khảo các chỉ mục ví dụ đối chiếu khác trong `human-samples.md` (thoát word-by-word, tách vế nhượng bộ, tinh giản cấu trúc hành chính...):*
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | human-samples.md Mục 3.1 (Ví dụ: "単純に強いが、強いばかりではない" - Thoát bẫy dịch word-by-word máy móc)`
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | human-samples.md Mục 17A.1 (Ví dụ: "成果に繋がっていないだけで..." - Tách vế nhượng bộ ～だけで)`
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | anti-ai-guide.md: Bảng 1 (Tránh danh từ hóa "sự + động từ") | human-samples.md Mục 9.2 (Ví dụ: "khả năng bảo trì" - Tinh giản cấu trúc hành chính khô cứng)`
    - *Ví dụ khóa nhịp chống bồi liên từ (Trụ cột 2):*
      `Trụ cột 2: Cấm bôi vẽ & Diễn đạt lê thê | expression-guide.md Mục 1 (Khóa nhịp 1:1 mặc định) | human-samples.md Mục 15A (Ví dụ: "空中戦では竜の魔女に一日の長があった..." - Cấm bồi cặp liên từ)`
