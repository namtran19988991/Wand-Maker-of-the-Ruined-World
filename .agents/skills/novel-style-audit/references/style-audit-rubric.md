# Tiêu Chí Đánh Giá & Gọt Giũa Văn Phong (Style Audit Rubric)

Tài liệu tham khảo nghiệp vụ dành cho Subagent `novel-editor`: cung cấp bảng phân loại **5 Trụ cột kiểm toán**, dấu hiệu bắt lỗi khi đối chiếu `aligned.json` và quy chuẩn điền các trường trong báo cáo audit.

---

## 1. Hệ Thống 5 Trụ Cột Đánh Giá & Dấu Hiệu Bắt Lỗi

Rà soát từng cặp `jp_text` và `vi_text` trong `.aligned.json`. Phủ 100% lỗi thật trên toàn bộ các block `0..N` (không giới hạn số đề xuất khi có bằng chứng cụ thể); chỉ tạo đề xuất khi chỉ ra được lỗi thuộc 1 trong 5 Trụ cột dưới đây (đồng thời là danh mục nhãn chuẩn cho trường `reference`):

### `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng`
- **Quy tắc 2 vế (Cổng lọc vs Sửa lỗi triệt để):**
  - *Vế 1 — Không đụng câu đạt chuẩn (Dấu hiệu ≠ Lỗi):* Giữ nguyên bản Việt đã đúng nghĩa, đúng ngữ pháp, sạch từ cấm và đọc tự nhiên trong cả đoạn; cấm nhuận sắc theo gu cá nhân và không tạo đề xuất chỉ vì câu khớp dấu hiệu bề mặt (như `Nếu... thì...`, câu `Vì...` ngắt nhịp có chủ ý, `được`/`việc`, `Bằng cách...` hay `...thật đấy` tự nhiên trong thoại). Không ép chuyển bị động sang chủ động khi câu bị động giúp giữ đúng **chủ đề trọng tâm ở đầu câu**; không ép đảo chủ ngữ dài hay kéo chủ thể lên đầu chuỗi hành động liệt kê cùng chủ thể khi nhịp câu tạo đà dẫn tới vế chốt tự nhiên; không sửa máy móc các cách nói đã quen thuộc, dễ hiểu với độc giả Light Novel (như *"cơ thể tự khắc hành động"*, *"ai ngờ... ngoài dự tính"*) khi đọc xuôi và rõ nghĩa. (Vẫn xét các câu bên cạnh để nhận ra chỗ lặp chủ thể, mơ hồ, bất nhất đại từ hoặc đứt mạch dù từng câu đứng riêng đọc ổn.)
  - *Vế 2 — Đề xuất khung trọn vẹn khi có lỗi thật:* Khi câu mắc lỗi nghĩa hoặc cú pháp dưới đây, ưu tiên đề xuất lại khung câu tiếng Việt trọn vẹn, tự nhiên thay vì vá cục bộ 1–2 chữ trên khung câu dịch máy.
- **Dấu hiệu bắt lỗi (chỉ bắt khi có bằng chứng rõ ràng):**
  - **Sai nghĩa, lệch trường nghĩa & kết hợp từ:** Dịch đen thành ngữ/từ ghép Hán-Nhật hoặc lấy nghĩa đen hẹp của từ đa nghĩa/từ vay mượn làm lệch bản chất thực thể, chủ thể hay kết hợp danh–động–tính trong cả câu (như `"tính chất tiếng xôn xao"`, `"chỉnh lại thế trận"` cho tư thế cơ thể; đối chiếu `expression-guide.md` Mục `3.1`); hoặc nén chữ quá đà, tự chế từ ghép gãy nghĩa (`"vội mừng"` cho `喜び勇んで + すぐ`), bỏ sót sắc thái từ thực.
  - **Lỗi cú pháp, chủ thể, quy chiếu & câu cụt:** Dịch bị động gượng kiểu dịch máy (`...bởi...`) khi câu chủ động gọn hơn — ngược lại, bắt lỗi tự né `được/bị` làm sai nghĩa hoặc lệch sắc thái (không bắt lỗi cách nói bị động tự nhiên như *"được tạo ra"*, *"bị kích thích"*, *"thường được gọi là"*, câu bị động cần giữ chủ đề trọng tâm ở đầu câu, và không ép đổi bị động sang chủ động ở câu bị động gián tiếp tiếng Nhật khi `bị...` mang sắc thái hài hước/thân mật đã tự nhiên trong tiếng Việt); câu ghép quá dài dồn ứ, chồng chéo liên từ hoặc câu dài chạy liền quá một nhịp thở làm mất dấu phẩy ngắt nhịp sẵn có của bản gốc (`expression-guide.md` Mục `1.1`, không ép lược `thì` trong thoại, không gộp câu ngắt nhịp có chủ ý và không chèn phẩy máy móc ở câu ngắn đọc liền đã thoáng); chuỗi định ngữ lồng ngược chiều thời gian/nhân–quả gây rối mạch đọc; treo chủ thể (khác chủ ngữ giữa vế mở đầu và vế chính — không bắt nhầm chuỗi hành động liệt kê cùng một chủ thể rồi chốt chủ thể ở vế kết luận), đảo lệch nhân–quả, hoặc ở câu dài giữ chủ ngữ nặng đầu ôm định ngữ nhiều tầng trước vị ngữ định nghĩa ngắn (`expression-guide.md` Mục `1.2`, không ép đảo câu ngắn hoặc câu tạo đà cảm xúc đã thuận); bám tỉnh lược Nhật làm câu trần thuật/giải thích cụt lơ lửng (`expression-guide.md` Mục `1.3`, phân biệt với câu phán xét/cảm xúc ngắn có chủ ý); lời thoại dịch sát cụm cố định hoặc lồng ngoặc trích dẫn cứng nhắc trong lời kể miệng làm mất khẩu khí nói tiếng Việt; sai logic cặp liên từ/mốc thời điểm (`"Tuy... nên..."`, `"Trong lúc..., ... sau..."`); hoặc bất nhất đại từ trong mạch truyện.
  - **Translationese, vỏ danh từ nặng & bám đuôi câu hỏi/cảm xúc:** Động từ rỗng/vỏ danh từ hành chính rỗng và diễn đạt vòng vo, bọc vỏ hậu vị kiểu Nhật (`expression-guide.md` Mục `3.2` — không bắt nhầm cụm danh từ 1 lớp gọn tự nhiên, khớp nối tách tầng hợp lệ như `được`, `một`, `từ việc...` trong câu giải thích đa tầng hay sắc thái lịch sự/suy đoán có chủ ý; ngược lại bắt lỗi nén khô khiến 3–4 tầng động–phân từ dính chùm khó đọc); lặp `は -> thì`, lặp đại từ sở hữu thừa, kẹp loại từ `'vị'` vô lối, dùng `chúng mình` sai ngôi; hoặc bám tuyến tính câu hỏi lửng rồi đắp đuôi câu hỏi/cảm xúc/mức độ máy móc (`"Bảo là..."`, `"...đấy chứ?"`, đuôi cảm thán `"...ghê"`, hoặc lạm dụng hậu tố đẩy cuối vế như `"...thật"`, `"...thật nhỉ"`, `"...thật đấy"`, `"...quá mức"` rập khuôn thay vì đặt phó từ mức độ tương xứng gốc ngay trước từ lõi hoặc viết câu trực diện) thay vì đổi khung trực diện (`expression-guide.md` Mục `3.3`).
- **Cách sửa cú pháp:** Chỉ ra chỗ câu Việt gượng, mơ hồ hoặc sai điểm ngắt. Tách, đảo, gộp, đổi dấu ngắt hoặc đổi lại khung câu Việt gọn gàng theo `expression-guide.md` Mục 1 và Mục 3 mà không thêm ý mới. Kiểm lại từng ý, chủ thể, quan hệ giữa các vế và điểm nhấn. Dùng `style_extractor.py --technique <mã>` khi cần tra chi tiết và ví dụ.

### `Trụ cột 2: Cấm bôi vẽ & Diễn đạt lê thê`
- **Dấu hiệu bắt lỗi:**
  - **Bồi từ vô căn cứ (Unprompted Padding):** Tự ý chèn thán từ, phó từ mức độ, tính từ trang trí hoặc từ nhấn mạnh không có mặt chữ tương đương trong `jp_text`.
  - **Lặp lại đối tượng ngữ cảnh không cần thiết:** Giữ nguyên các cụm quy chiếu mơ hồ chỉ định lại chủ đề vừa nhắc ở câu liền trước khi lược bỏ đi câu tiếng Việt vẫn rõ nghĩa, tự nhiên hơn.
  - **Giải nghĩa ngầm (Implicit Exposition):** Chỉ ra phần giải thích hoặc suy diễn thêm nội dung ngoài nguyên tác (không bắt nhầm việc hiển minh hóa tối thiểu chủ ngữ, động từ nhận thức của vế nội tâm hay cặp tương quan ngữ pháp để câu Việt đủ mạch theo `expression-guide.md` Mục `1.2`–`1.3`). Tỷ lệ dung lượng là dấu hiệu để tìm đoạn cần đọc lại. Xác định lỗi bằng đối chiếu nghĩa.
  - **Đổi nhịp làm lệch giọng hoặc lệch quan hệ giữa các vế:** Chẳng hạn gắn thêm từ nối khiến hai hành động liên tiếp thành quan hệ nhân quả, hoặc gộp câu làm mất **khoảng dừng có chủ ý** (nhịp hài, hồi hộp, phán xét dứt khoát); không bắt lỗi việc gộp hai câu giải thích ngắn rời rạc cùng mạch nhân–quả thành một câu tròn ý.
- **Cách gọt:** Bỏ từ bồi và phần giải nghĩa thừa. Khôi phục quan hệ giữa các vế và nhịp cần thiết để giữ giọng gốc.

### `Trụ cột 3: Bài trừ Tiên hiệp / Kiếm hiệp / Cổ trang`
- **Dấu hiệu bắt lỗi:**
  - Dùng từ ngữ, đại từ, liên từ mang phong vị truyện mạng, tu tiên, kiếm hiệp hoặc cổ trang phong kiến Trung Quốc trong bối cảnh Light Novel hiện đại (kết hợp rà cảnh báo từ Radar `linter.py --aligned`).
- **Cách gọt (Phép Trừ):** Thay bằng từ vựng hiện đại, đời thường đúng sắc thái gốc.

### `Trụ cột 4: Giữ nguyên văn phong nguyên tác & Thành ngữ`
- **Dấu hiệu bắt lỗi:**
  - **Biến dạng tính cách & ngữ khí thoại:** Gán ghép tính cách tăng động, bỗ bã, nhí nhảnh, chửi thề, tiếng lóng mạng hoặc làm sến lời thoại lệch với lứa tuổi và quan hệ nhân vật trong `jp_text`.
  - **Lệch tầng từ vựng (Lan truyền khẩu ngữ/từ lóng mạng, từ thô sát nghĩa đen, từ ngoại lai thừa & Thuật ngữ chuyên ngành khô cứng):** (a) Tự ý đẩy các câu trần thuật, giải thích cơ chế, mô tả khách quan hoặc tự sự ngôi thứ nhất trung tính sang tiếng lóng mạng, khẩu ngữ bỗ bã, từ thô sát nghĩa đen, khẩu ngữ đệm/lướt, bổ ngữ mức độ/kết quả khẩu ngữ gắt, tiểu từ đệm cuối vế thừa hoặc khung tả biểu cảm thô chỉ để tránh cảm giác sách vở/dịch cứng — kể cả trong lời thoại nếu từ lóng mạng/thô ráp làm mất độ sạch văn bản (*chốt chặn: không sửa nếu chính vị trí đó trong `jp_text` thực sự dùng khẩu ngữ bông đùa/suồng sã tự nhiên và hợp cá tính nhân vật*); (b) dùng từ đúng nghĩa từ điển chuyên ngành (pháp y, y khoa, kỹ thuật, game...) nhưng hiếm gặp, khô cứng trong giao tiếp tiếng Việt cho lời kể đời thường, hội thoại hoặc phép ví von khi nét nghĩa chuyên môn hẹp không có vai trò sự kiện (*chốt chặn: bắt buộc giữ thuật ngữ chính xác khi chi tiết chuyên môn có vai trò sự kiện/cơ chế; đối chiếu `expression-guide.md` Mục `2.2`*); hoặc (c) giữ nguyên từ ngoại lai không cốt lõi lạc tông (khi tiếng Việt có từ phổ thông tương đương) hay chèn chú thích ngoặc đơn giải nghĩa thừa cho từ đã quen thuộc.
  - **Khẩu ngữ hóa / Chủ quan hóa lời dẫn truyện & Đuôi đệm thừa trong tự sự ngôi thứ nhất:** Ở đoạn dẫn truyện ngôi thứ ba khách quan (không đứng dưới góc nhìn của nhân vật nào), tự ý dùng lối mở đầu hoặc đuôi khẩu ngữ mang giọng người nói bộc lộ cảm xúc/thái độ chủ quan thay vì giọng tường thuật trung tính; hoặc trong tự sự ngôi thứ nhất có cảm xúc lại ánh xạ cơ học tiểu từ cuối câu JP thành đuôi đệm thừa (`...mất`, `...đến lạ`, `...cơ chứ`, `...đấy`, `...đâu`, `...thôi`, `...kia ơi`) thay vì thể hiện sắc thái ở từ lõi và nhịp câu (đối chiếu `expression-guide.md` Mục `2.1`).
  - **Thành ngữ 4 chữ khoa trương:** Thay câu trần thuật bình thường bằng thành ngữ 4 chữ khoa trương sáo rỗng *(ngoại lệ giữ nguyên: quán ngữ, cách diễn đạt hiện đại sắc gọn hoặc phép ví von thuần Việt đời thường chuyển đổi tương đương từ ý/quán ngữ cố định có sẵn trong `jp_text` theo `expression-guide.md` Mục `3.4`, miễn không lệch tầng sắc thái hay thêm ý ngoài gốc; không bắt lỗi các từ láy tiếng Việt tự nhiên khớp nghĩa và cường độ gốc — chỉ bắt ở Trụ cột 2/5 nếu từ đó thực sự phóng đại cường độ vượt quá nguyên tác hoặc sai nghĩa ở Trụ cột 1)*.
- **Cách gọt & Trả đúng tầng sắc thái:** Xóa thành ngữ khoa trương hoặc tiếng lóng tự bịa; trả thoại, văn giải thích và lời dẫn về đúng tầng văn bản chuẩn mực (văn viết gọn sạch cho trần thuật – giải thích; khẩu khí tự nhiên cho thoại). Với lời kể gián tiếp và câu giải thích khách quan, kiểm tra nguồn thông tin và mức độ biểu cảm theo `expression-guide.md` Mục 2.

### `Trụ cột 5: Cấm nâng cấp động từ & tính từ`
- **Dấu hiệu bắt lỗi:**
  - Tự ý biến động từ/tính từ đời thường trong `jp_text` thành từ Hán-Việt bóng bẩy, cổ trang, sến sẩm, hành chính nặng nề hoặc từ phóng đại/lệch mức độ so với nguyên tác (kết hợp rà cảnh báo từ Radar `linter.py --aligned`).
  - *Chốt chặn Hán-Việt thông dụng:* **Không** bắt lỗi và không hạ tông cơ học các từ Hán-Việt hiện đại thông dụng, sắc gọn và hợp ngữ cảnh (như *hội quân, bạo phát, khét tiếng, tiên phong, thanh toán, phát triển, nuôi dưỡng*) chỉ vì bản gốc dùng từ phổ thông.
- **Cách gọt (Phép Trừ):** Chỉ hạ cấp những từ thực sự bóng bẩy/sến sẩm/phóng đại về động từ, tính từ tiếng Việt chuẩn mực tương xứng với nguyên tác.

---

## 2. Tiêu Chuẩn Nội Dung Đề Xuất (`proposed_text`)

1. **Quy tắc Độ dài & Đủ Nghĩa:**
   - **Lỗi Trụ cột 2, 3, 5** (bôi chữ, giải nghĩa ngầm, cổ trang, nâng cấp từ): Chỉ cắt gọn từ thừa hoặc hạ cấp từ vựng; độ dài `proposed_text` bắt buộc ngắn hơn hoặc bằng `vi_text`.
   - **Lỗi Trụ cột 1** (sửa nghĩa, trường nghĩa, cú pháp, khung quy chiếu): `proposed_text` có thể dài hơn `vi_text` khi cần tái cấu trúc hoặc khôi phục đủ nghĩa và sắc thái gốc.
   - **Lỗi Trụ cột 4** (tầng từ vựng, giọng trần thuật/thoại, thành ngữ khoa trương): Ưu tiên cắt gọn; được phép chênh nhẹ (`<= 15` ký tự hoặc `<= 15%` so với `current_text`, không vượt trần `0.88` và không thêm ý mới hay từ bồi) khi đổi thuật ngữ chuyên ngành khô cứng sang từ phổ thông, nâng từ bình dân thô/lóng mạng trong đoạn trần thuật – giải thích lên từ văn viết chuẩn mực, hoặc chỉnh khẩu khí thoại tự nhiên.
   - Dùng các mốc `> 0.88` và `< 0.42` của tỷ lệ từ Việt trên ký tự Nhật để rà phần thừa hoặc thiếu ý. Sau khi đối chiếu, giữ đề xuất sửa cú pháp có đủ nghĩa và đúng giọng, kể cả khi vượt mốc vì cần nhắc lại chủ thể hoặc dùng từ chức năng.
2. **Không thay thế bằng từ bồi mới hoặc từ thô/cứng hơn:** Nghiêm cấm thay một từ tô vẽ này bằng một từ khẩu ngữ, từ tăng cường hoặc tính từ khác cũng không có trong `jp_text`. `proposed_text` phải đọc tự nhiên tương đương hoặc mượt hơn `current_text` trong tiếng Việt; không hạ cấp cơ học sang cách nói thô/sượng chỉ để bám mặt chữ gốc và không đưa từ cấm hay sắc thái hằn học vào bản đề xuất.
3. **Bảo toàn ngữ cảnh chương:** Tuân thủ đúng ngôi kể và giữ nguyên tên nhân vật, thuật ngữ bản dịch đang dùng nhất quán; chỉ sửa xưng hô hoặc hậu tố kính ngữ khi thấy sai lệch rõ rệt ngay trên ngữ cảnh cặp JP–VI và `style_nuances` (như nhầm vai nói, dịch sai hậu tố kính ngữ).
4. **Quy chuẩn riêng cho tiêu đề (`block_id: 0`):** Khi đề xuất sửa tiêu đề chương, bắt buộc giữ nguyên tiền tố `# Chương [số]: ` và chỉ viết hoa chữ cái đầu tên chương cùng danh từ riêng.
5. **Khớp nguyên văn & Xóa đoạn thừa:** `current_text` phải sao chép nguyên văn chuỗi có thực trong một đoạn của `vi_text` (không cắt nối vượt ranh giới đoạn). Chỉ dùng `proposed_text: ""` khi đề xuất xóa hoàn toàn phần/đoạn dịch bịa không có trong `jp_text`.

---

## 3. Quy Chuẩn Điền Trường `severity`, `reason` & `reference`

- **`severity` (Bắt buộc cho mọi đề xuất mới — 3 mức chuẩn):**
  - **`high` (Lỗi nặng — Nghĩa, Quy chiếu & Lỗi cứng):** Dịch sai nghĩa, sót/thêm ý làm lệch nội dung, đảo quan hệ bổ nghĩa, mờ hoặc nhầm chủ thể quy chiếu (ai thực hiện hành động), sai hẳn trường nghĩa/từ ghép tự chế vô nghĩa, lỗi cổ trang/từ cấm cứng còn sót (Trụ cột 3) hoặc sai quy chuẩn niệm chú/thoại gây hiểu nhầm.
  - **`medium` (Lỗi vừa — Cú pháp, Kết hợp từ & Tầng sắc thái):** Đại ý vẫn hiểu được nhưng có lỗi kết hợp danh–động–tính, cú pháp dịch máy gượng (nặng đầu, vỏ danh từ hành chính, lặp `は -> thì`, treo vế), bôi vẽ/giải nghĩa ngầm (Trụ cột 2), lệch tầng từ vựng/khẩu khí thoại rõ rệt (Trụ cột 4) hoặc nâng cấp Hán-Việt sến/phóng đại (Trụ cột 5).
  - **`low` (Tinh chỉnh nhẹ — Tối ưu diễn đạt):** Câu đã đúng nghĩa và đọc xuôi, đề xuất chỉ gọt thêm 1–2 từ thừa nhẹ, chọn từ khớp sắc thái hơn hoặc chỉnh dấu ngắt/nhịp câu ở mức hoàn thiện. *(Chốt chặn: không dùng nhãn `low` để lách quy tắc "Không nhuận sắc theo gu cá nhân" — chỉ tạo đề xuất `low` khi vẫn chỉ ra được điểm vướng cụ thể theo 5 Trụ cột.)*
- Trong **`reason`**, nêu chỗ vướng cụ thể và cách sửa. Ví dụ *“Đưa nhận định ‘chưa rõ’ lên đầu để người đọc nhận ra ngay toàn bộ phần sau là điều chưa được xác định.”*
- **Quy ước phân loại Trụ cột:**
  - Sửa nghĩa, trường nghĩa/kết hợp từ, cú pháp, câu cụt thiếu quy chiếu hoặc lỗi dịch máy ➔ **Trụ cột 1**.
  - Bồi từ thừa, giải nghĩa ngầm, lặp đối tượng ngữ cảnh hoặc đổi nhịp gây dài dòng/lệch quan hệ vế ➔ **Trụ cột 2**.
  - Từ ngữ/đại từ/thành ngữ tiên hiệp, kiếm hiệp, cổ trang ➔ **Trụ cột 3**.
  - Giọng văn, tầng sắc thái (thuật ngữ khô cứng / khẩu ngữ bỗ bã), thành ngữ khoa trương ➔ **Trụ cột 4**.
  - Nâng cấp động từ/tính từ mộc mạc sang Hán-Việt bóng bẩy/phóng đại ➔ **Trụ cột 5**.
- **`reference`:**
  - **Mặc định (Trụ cột 2, 3, 4, 5 hoặc lỗi từ/cấu trúc từ Radar):** Điền chính xác **1 trong 5 nhãn Trụ cột** ở Mục 1 (ví dụ: `Trụ cột 2: Cấm bôi vẽ & Diễn đạt lê thê`, `Trụ cột 5: Cấm nâng cấp động từ & tính từ`).
  - **Khi sửa sắc thái tường thuật, tầng từ vựng hoặc biểu đạt cảm xúc theo Trụ cột 2 hoặc 4:** Sau nhãn trụ cột, dẫn mục đã dùng, chẳng hạn `expression-guide.md Mục 2.1`, `Mục 2.2` hoặc `Mục 2.3`. Ghi rõ sắc thái JP trong `reason`.
  - **Khi sửa `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng`:**
    - Ghi nhãn `Trụ cột 1`, rồi dẫn `expression-guide.md Mục 1` (hoặc các mã con `1.1–1.3`, `3.1–3.4` tương ứng) khi sửa cú pháp/diễn đạt. Khi áp dụng tiêu chí chung, dùng Mục 1 và ghi lý do cụ thể trong `reason`.
    - *Ví dụ áp dụng `expression-guide.md`:*
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | expression-guide.md Mục 1.1 (Tách/gộp câu dài và chọn dấu ngắt theo mạch tiếng Việt)`
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | expression-guide.md Mục 1.2 (Sắp xếp trật tự thông tin, chủ thể và chiều nhân–quả)`
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | expression-guide.md Mục 1.3 (Câu ngắn cụt có chủ ý và bù khung quy chiếu tối thiểu)`
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng | expression-guide.md Mục 3.2 (Quy gọn diễn đạt vòng vo và danh từ hóa đúng mực)`
      `Trụ cột 4: Giữ nguyên văn phong nguyên tác & Thành ngữ | expression-guide.md Mục 2.2 (Định vị tầng từ vựng hai chiều theo ngữ cảnh)`
      `Trụ cột 4: Giữ nguyên văn phong nguyên tác & Thành ngữ | expression-guide.md Mục 2.3 (Thể hiện cảm xúc, phản ứng và khẩu khí nhân vật)`
      `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng (Không thêm tiền tố 'vị' trước chức danh)`
    - *Ví dụ đổi nhịp vô ích gây lệch quan hệ vế (Trụ cột 2):*
      `Trụ cột 2: Cấm bôi vẽ & Diễn đạt lê thê | expression-guide.md Mục 1 (Giữ nhịp gốc khi bản Việt đã thuận)`
