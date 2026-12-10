# Bảng Kiểm Tra Chất Lượng (QA Checklist)

Trước khi bàn giao ngắn gọn ở Pha 5 của [SKILL.md](SKILL.md), tự đối chiếu các tiêu chí nghiệp vụ (tập trung những phần `linter.py` không tự đo được):

- [ ] **1. Độ trung thực 100%, Tự nhiên & Đủ sắc thái:** Dịch trọn vẹn, đúng ngôi kể, đủ thành phần ngữ pháp (chủ thể, tân ngữ, từ nối), đúng kết hợp từ và ranh giới ngắt câu; không bôi vẽ/giải nghĩa ngầm và không nén chữ thành cụm ghép tối nghĩa.
- [ ] **2. Tiền kiểm & Kiểm định hai tầng:** Đã đọc `expression-guide.md`, đạt `preflight_validator.py`, `linter.py [số].md` (`0 errors`), căn chỉnh `aligner.py` khớp đoạn, và đã rà các cảnh báo `linter.py --aligned` (dung lượng, từ ngữ cảnh, cặp ngoặc thoại) với nguyên tác. Báo rõ nếu chưa có audit độc lập của `novel-editor`.
- [ ] **3. Phong cách đặc thù & Tầng từ vựng:** Đúng tầng từ vựng theo ngữ cảnh (không nâng cấp bóng bẩy, không hạ cấp suồng sã ở trần thuật trung tính); tuân thủ biến âm ngọng, ALL CAPS, đại từ ngôi 3 trong dẫn truyện, ngoặc `『』`/thoại nhiều đoạn, từ láy/tượng thanh, ruby và định dạng câu niệm chú theo cảnh báo Mục 4.1 `context_matcher.py` & `style-guide.md`.
- [ ] **4. Nhất quán danh xưng & Xưng hô:** Đúng quan hệ đối thoại (kèm cột *Ghi chú & Thái độ* trong `relationships.md`), giữ đúng hậu tố kính ngữ JP và nhất quán tên nhân vật/thuật ngữ.
- [ ] **5. Cấu trúc & Dấu câu:** Thoại trong `""`, nội tâm trong `()` (trừ ma pháp ngữ trong câu chú), ba chấm `...`, sạch ký tự cấm, cách đoạn 1 dòng trống, chỉ dùng `* * *` khi nguyên tác có ký hiệu phân cách hiển minh.
- [ ] **6. Thực thể, Xung đột tiền lệ & Đầu ra:** Đã ghi nhận thực thể mới, biến thể (`alias`) và toàn bộ câu niệm chú mới (Mục 3 `glossary.md`) qua `entity_recorder.py` (không dùng `/` ở cột đại từ đối thoại); ưu tiên tiền lệ chương gần nhất khi xung đột và báo rõ khi bàn giao; lưu đúng `[số].md` với `# Chương [số]: [Tên chương]`.
