# Tiêu Chí Đánh Giá & Gọt Giũa Văn Phong (Style Audit Rubric)

Tài liệu tham khảo nghiệp vụ dành cho Subagent `novel-editor`: cung cấp bảng phân loại **5 Trụ cột kiểm toán**, dấu hiệu bắt lỗi khi đối chiếu `aligned.json` và quy chuẩn điền các trường trong báo cáo audit.

---

## 1. Hệ Thống 5 Trụ Cột Đánh Giá & Dấu Hiệu Bắt Lỗi

Rà soát từng cặp `jp_text` và `vi_text` trong `.aligned.json`. Phủ 100% lỗi thật trên toàn bộ các block `0..N` (không giới hạn số đề xuất khi có bằng chứng cụ thể); chỉ tạo đề xuất khi chỉ ra được lỗi thuộc 1 trong 5 Trụ cột dưới đây (đồng thời là danh mục nhãn chuẩn cho trường `reference`):

### `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng`
- **Chốt chặn phân biệt (Đạt chuẩn sát gốc vs. Lỗi dịch / Nén gãy nghĩa):**
  - Giữ bản Việt đã đúng nghĩa, đúng ngữ pháp, sạch từ cấm và đọc tự nhiên trong cả đoạn (`Zero-Modification`). Xét các câu bên cạnh để nhận ra chỗ lặp chủ thể, mơ hồ hoặc ngắt đứt mạch dù từng câu đứng riêng đọc ổn.
  - **Không đánh lỗi và không nhuận sắc** đối với: câu đã đóng cặp dấu phẩy rõ ranh giới định ngữ theo `expression-guide.md` Mục 1.2 mà vẫn rõ nghĩa; phép hoán dụ chủ ngữ vật thể/bộ phận có sẵn trong `jp_text` và đọc tự nhiên trong tiếng Việt; bị động trạng thái bất lợi tự nhiên trong tiếng Việt (như *bị méo mó*, *bị thương*); cấu trúc chủ đề–thuyết tiếng Việt đã rõ nghĩa trong ngữ cảnh (không ép đổi sang bị động danh từ hóa kiểu tiếng Anh); cụm danh từ ngắn hoặc mệnh đề trạng ngữ mở đầu đã có chủ thể hiển minh ngay trong câu và không gây hiểu nhầm khi đọc xuôi.
- **Dấu hiệu bắt lỗi (chỉ bắt khi có bằng chứng cơ học sau):**
  - **Sai nghĩa / Dịch đen thành ngữ, từ ghép Hán-Nhật & từ đa nghĩa lạc ngữ cảnh:** Dịch từng chữ khiến nghĩa tiếng Việt bị sai, vô nghĩa hoặc ngô nghê (ví dụ dịch đen thành ngữ, dịch nhầm `一度` thành `"một lần"` thay vì `"một khi"`, dịch thô từ ghép kiểu `"ma pháp chết ngay"`, `"hình minh họa đều có thể viết"`, hoặc lấy nghĩa đen hẹp/chỉ thái độ, cảm xúc của người áp gượng cho vật, cơ chế hay sự kiện/đối tượng của hành động cụ thể làm lệch trường nghĩa khi đọc cả câu — như `もったいぶって` ➔ `"làm bộ"` cho ma pháp thay vì `"từ tốn"`, hoặc dùng từ chỉ cảm xúc của người cho một sự kiện bị phòng thủ/đối phó).
  - **Nén chữ quá đà / Tự chế từ ghép gãy nghĩa & Thiếu từ nối ngữ pháp:** Gộp hai thành phần nghĩa khác nhau thành một từ ghép lạ tai/vô nghĩa trong tiếng Việt, cắt mất sắc thái từ thực hoặc bỏ sót từ chức năng nối vế (`là`, `rằng`, `để`, `khi`, `nếu`) khiến câu tối nghĩa (ví dụ: `喜び勇んですぐアメリカに送る愚を犯さず済んだ` bị nén thành `"tránh được sai lầm vội mừng gửi ngay sang Mỹ"` — gộp `喜び勇んで + すぐ` thành từ vô nghĩa `"vội mừng"`, mất sắc thái `ngớ ngẩn/dại` của `愚` và thiếu từ nối `"là"`; chuẩn phải là `"tránh được sai lầm ngớ ngẩn là vội vàng gửi nó sang Mỹ"` hoặc `"tránh được chuyện dại dột là vội vàng gửi ngay sang Mỹ"`).
  - **Gọt quá đà / Thiếu thành phần ngữ pháp hoặc điểm tựa ngữ cảnh gây cụt, tối nghĩa:** Lược bỏ mất từ nối điều kiện/giả định/khả năng hoặc từ quan hệ sở hữu có mặt chữ ở câu gốc (như bỏ `"Nếu"` của `～れば`), nén động từ quá cụt, hoặc bám sát phép tỉnh lược tiếng Nhật khiến quán ngữ hay mệnh đề cụt bị lơ lửng, thiếu khung quy chiếu tối thiểu với ngữ cảnh liền kề trong tiếng Việt.
  - **Sai hoặc lủng củng ngữ pháp tiếng Việt:** Bị động hóa vô lý (`được/bị`), bám bổ ngữ nhánh trái dài làm nhầm quan hệ bổ nghĩa, danh từ hóa nặng nề kiểu hành chính (`sự/việc + tính/động từ` như `"sự nhẹ chi phí"`, chuỗi chồng lớp `"lý do của độ khó trong việc..."` — không bắt nhầm cụm danh từ ngắn gọn, tự nhiên sát gốc, đồng thời bắt lỗi tự tách cụm danh từ gọn thành mệnh đề dài dòng không cần thiết), lặp topic `は -> thì`, hoặc giữ nguyên cặp liên từ tiếng Nhật gây sai logic tiếng Việt (`Tuy... nên...` từ `...から...けど`).
  - **Dính cấu trúc Translationese (kết hợp rà cảnh báo Radar `linter.py --aligned`):** Lặp đại từ sở hữu thừa (`cha mẹ tôi, em gái tôi...`), thêm tiền tố `vị` trước chức danh, dùng `chúng mình` sai ngôi hoặc trạng từ hóa nhấn mạnh thừa thãi.
  - **Bám đuôi tiểu từ cuối câu hỏi / câu cảm xúc tiếng Nhật:** Dịch tuyến tính theo khung câu Nhật rồi đắp đuôi tiểu từ cuối câu cho câu hỏi nhắc lời, câu hỏi gợi đồng thuận, câu hỏi tu từ bác bỏ hoặc câu bộc lộ cảm xúc khiến câu tiếng Việt lệch sắc thái, dài đuôi hoặc mất lực; ưu tiên đổi lại khung câu hỏi/cảm xúc trực diện theo `expression-guide.md` Mục 3.8 (giữ nguyên khi thuộc ngoại lệ ngữ dụng).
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
  - Dùng từ ngữ, đại từ, liên từ mang phong vị truyện mạng, tu tiên, kiếm hiệp hoặc cổ trang phong kiến Trung Quốc trong bối cảnh Light Novel hiện đại (kết hợp rà cảnh báo từ Radar `linter.py --aligned`).
- **Cách gọt (Phép Trừ):** Thay bằng từ vựng hiện đại, đời thường đúng sắc thái gốc.

### `Trụ cột 4: Giữ nguyên văn phong nguyên tác & Điều tiết từ láy/thành ngữ`
- **Dấu hiệu bắt lỗi:**
  - **Biến dạng tính cách & ngữ khí thoại:** Gán ghép tính cách tăng động, bỗ bã, nhí nhảnh, chửi thề, tiếng lóng mạng hoặc làm sến lời thoại lệch với lứa tuổi và quan hệ nhân vật trong `jp_text`.
  - **Hạ cấp suồng sã quá đà ở ngữ cảnh trung tính & Lan truyền khẩu ngữ:** Tự ý đẩy các câu trần thuật, giải thích cơ chế, mô tả khách quan hoặc các từ/phó từ trung tính trong tự sự ngôi thứ nhất sang tiếng lóng hay khẩu ngữ bỗ bã quá mức chỉ để tránh cảm giác dịch cứng (đối chiếu `expression-guide.md` Mục 3.6; *chốt chặn: không sửa nếu chính vị trí đó trong `jp_text` thực sự dùng khẩu ngữ bông đùa/suồng sã*).
  - **Khẩu ngữ hóa / Chủ quan hóa lời dẫn truyện ngôi thứ ba:** Ở lời dẫn truyện ngôi thứ ba (toàn tri hoặc bám góc nhìn, không phải thoại/độc thoại) viết ở thể trung tính, tự ý dùng lối mở đầu hoặc đuôi khẩu ngữ mang giọng người nói bộc lộ cảm xúc/thái độ chủ quan thay vì giọng tường thuật trung tính (đối chiếu `expression-guide.md` Mục 2.6).
  - **Tự bịa từ láy / thành ngữ:** Dùng từ láy khi `jp_text` không hề có từ tượng thanh / tượng hình (`オノマトペ`) hay ngữ khí tương đương; thay câu trần thuật bình thường bằng thành ngữ 4 chữ *(ngoại lệ giữ nguyên: quán ngữ hoặc phép ví von thuần Việt đời thường chuyển đổi tương đương từ quán ngữ/ví von cố định có sẵn trong `jp_text` theo `expression-guide.md` Mục 3.9, miễn không lệch tầng sắc thái hay thêm ý ngoài gốc)*.
- **Cách gọt (Phép Trừ & Trả đúng tầng sắc thái):** Xóa từ láy, thành ngữ hoặc tiếng lóng tự bịa; trả thoại, văn giải thích và lời dẫn về đúng tầng từ vựng trung tính/khách quan hoặc khẩu khí chuẩn mực của tác giả. Với lời kể gián tiếp và câu giải thích khách quan, kiểm tra nguồn thông tin và mức độ biểu cảm theo `expression-guide.md` Mục 2.

### `Trụ cột 5: Cấm nâng cấp động từ & tính từ`
- **Dấu hiệu bắt lỗi:**
  - Tự ý biến động từ/tính từ mộc mạc đời thường trong `jp_text` thành từ Hán-Việt bóng bẩy, từ văn học cũ hoặc từ phóng đại mức độ (kết hợp rà cảnh báo từ Radar `linter.py --aligned`).
- **Cách gọt (Phép Trừ):** Hạ cấp về động từ/tính từ tiếng Việt phổ thông tương xứng với nguyên tác.

---

## 2. Tiêu Chuẩn Nội Dung Đề Xuất (`proposed_text`)

1. **Quy tắc Độ dài 2 Nhánh & Đủ Nghĩa:**
   - **Lỗi Trụ cột 2–5** (bôi chữ, giải nghĩa ngầm, cổ trang, từ láy tu từ, nâng cấp từ): Chỉ cắt gọn từ thừa hoặc hạ cấp từ vựng; độ dài `proposed_text` bắt buộc ngắn hơn hoặc bằng `vi_text`.
   - Với lỗi Trụ cột 1, `proposed_text` có thể dài hơn `vi_text` khi cần sửa cú pháp hoặc khôi phục nghĩa và sắc thái gốc.
   - Dùng các mốc `> 0.88` và `< 0.42` của tỷ lệ từ Việt trên ký tự Nhật để rà phần thừa hoặc thiếu ý. Sau khi đối chiếu, giữ đề xuất sửa cú pháp có đủ nghĩa và đúng giọng, kể cả khi vượt mốc vì cần nhắc lại chủ thể hoặc dùng từ chức năng.
2. **Không tạo lỗi mới trong `proposed_text`:** Nghiêm cấm thay một từ tô vẽ này bằng từ bồi, từ đệm, từ khẩu ngữ hay từ láy mới không có trong `jp_text` (như tự thêm phó từ hoặc trợ động từ thừa); đồng thời đọc xuôi lại `proposed_text` để đảm bảo không làm cứng nhịp tiếng Việt hoặc làm mất quan hệ/sắc thái gốc của `jp_text`.
3. **Bảo toàn ngữ cảnh chương:** Tuân thủ đúng ngôi kể và giữ nguyên tên nhân vật, thuật ngữ bản dịch đang dùng nhất quán; chỉ sửa xưng hô hoặc hậu tố kính ngữ khi thấy sai lệch rõ rệt ngay trên ngữ cảnh cặp JP–VI và `style_nuances` (như nhầm vai nói, dịch sai hậu tố kính ngữ).
4. **Quy chuẩn riêng cho tiêu đề (`block_id: 0`):** Khi đề xuất sửa tiêu đề chương, bắt buộc giữ nguyên tiền tố `# Chương [số]: ` và chỉ viết hoa chữ cái đầu tên chương cùng danh từ riêng.
5. **Khớp nguyên văn & Xóa đoạn thừa:** `current_text` phải sao chép nguyên văn chuỗi có thực trong một đoạn của `vi_text` (không cắt nối vượt ranh giới đoạn). Chỉ dùng `proposed_text: ""` khi đề xuất xóa hoàn toàn phần/đoạn dịch bịa không có trong `jp_text`.

---

## 3. Quy Chuẩn Điền Trường `reason` & `reference`

- Trong **`reason`**, nêu chỗ vướng cụ thể và cách sửa. Ví dụ *“Đưa nhận định ‘chưa rõ’ lên đầu để người đọc nhận ra ngay toàn bộ phần sau là điều chưa được xác định.”*
- **`reference`:**
  - **Mặc định (Trụ cột 2, 3, 4, 5 hoặc lỗi từ/cấu trúc từ Radar):** Điền chính xác **1 trong 5 nhãn Trụ cột** ở Mục 1 (ví dụ: `Trụ cột 2: Cấm bôi vẽ & Diễn đạt lê thê`, `Trụ cột 5: Cấm nâng cấp động từ & tính từ`).
  - **Khi sửa sắc thái tường thuật theo Trụ cột 2 hoặc 4.** Sau nhãn trụ cột, dẫn mục đã dùng, chẳng hạn `expression-guide.md Mục 2.1`. Ghi rõ sắc thái JP trong `reason`.
  - **Khi sửa `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng` (hoặc chỉnh nhịp câu):**
    - Ghi nhãn `Trụ cột 1`, rồi dẫn `expression-guide.md Mục 1` (hoặc các mục con tương ứng trong Mục 1 và Mục 3) khi sửa cú pháp/diễn đạt. Khi áp dụng tiêu chí chung, dùng Mục 1 và ghi lý do cụ thể trong `reason`. Nếu câu đồng thời dính lỗi cú pháp (`Trụ cột 1`) và lỗi sắc thái/bồi từ (`Trụ cột 2` hoặc `Trụ cột 4`), ghi đủ cả hai căn cứ trong `reference` (ví dụ `Trụ cột 1: ... | Trụ cột 4: ... (expression-guide.md Mục 2.6)`) thay vì gom chung vào `Trụ cột 1 | Mục 1`; không gán nhãn `Trụ cột 1` cho lỗi thuần túy thuộc Trụ cột 2–5 chỉ để nới trần độ dài.
    - *Ví dụ áp dụng `expression-guide.md`:*
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | expression-guide.md Mục 1.2 (Mệnh đề bổ ngữ đứng trước quá dài)`
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | expression-guide.md Mục 1.1 (Chuỗi thể て quá dài)`
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | expression-guide.md Mục 1.3 (Độc thoại cụt)`
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | expression-guide.md Mục 1.8 (Tách vế nhượng bộ kẹp giữa)`
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | expression-guide.md Mục 3.3 (Tránh động từ rỗng + danh từ hóa hành chính trong văn kỹ thuật)`
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng (Không thêm tiền tố 'vị' trước chức danh)`
    - *Ví dụ giữ nhịp gốc khi bản Việt đã thuận (Trụ cột 2):*
      `Trụ cột 2: Cấm bôi vẽ & Diễn đạt lê thê | expression-guide.md Mục 1 (Giữ nhịp gốc khi bản Việt đã thuận)`
