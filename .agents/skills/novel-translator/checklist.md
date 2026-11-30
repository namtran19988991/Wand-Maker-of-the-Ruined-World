# Bảng Kiểm Tra Chất Lượng Trước Khi Xuất File (QA Checklist)

Trước khi hoàn tất quy trình và xuất báo cáo bàn giao (Pha 5), AI bắt buộc tự đối chiếu và báo cáo kết quả theo 7 tiêu chí sau:

- [ ] **1. Độ trung thực 100%, Tự nhiên & Đủ sắc thái (Zero-Omission):** Dịch trọn vẹn toàn bộ nội dung, đúng ngôi kể, bảo toàn đầy đủ quan hệ ngữ pháp, thành phần câu bắt buộc (tân ngữ, chủ ngữ vế phụ, chỉ dấu trạng thái) và đúng ranh giới ngắt câu; câu tiếng Việt đọc tách biệt tự nhiên, đúng kết hợp từ và đơn vị nghĩa cụm từ, không bôi vẽ/phóng tác và không nén chữ quá đà thành cụm từ ghép vô nghĩa hoặc tối nghĩa.
- [ ] **2. Tiền kiểm và kiểm định hai tầng.** Đã tra mẫu cú pháp và dùng bản thô để đối chiếu. Đã đọc cả đoạn tiếng Việt, đồng bộ câu khóa với bản xuất và chạy `linter.py [số].md` đạt 0 lỗi. Đã đối chiếu các cảnh báo dung lượng của `linter.py --aligned` với nguyên tác và giữ bản đúng nghĩa, tự nhiên sau khi rà. `novel-editor` đã đối chiếu song ngữ từ `aligned.json`. Từ láy và từ tượng thanh dùng đúng sắc thái nguyên tác.
- [ ] **3. Phong cách đặc thù & Tầng từ vựng:** Tuân thủ đúng quy chuẩn biến âm ngọng, ALL CAPS, đại từ chỉ người thứ ba trong dẫn truyện và xử lý ngoặc định danh theo Mục 5 của `context_matcher.py` & `.agents/references/style-guide.md`. Khớp đúng tầng từ vựng theo ngữ cảnh của nguyên tác (không nâng cấp bóng bẩy và cũng không hạ cấp suồng sã quá đà ở các đoạn giải thích/trần thuật trung tính); không tự ý cường điệu hóa nhân vật.
- [ ] **4. Nhất quán danh xưng:** Đúng xưng hô theo quan hệ nhân vật, giữ đúng hậu tố kính ngữ tiếng Nhật và đồng nhất tên nhân vật theo kết quả trích xuất của `context_matcher.py` & `.agents/references/style-guide.md`.
- [ ] **5. Dấu câu & Định dạng:** Thoại trong `""`, nội tâm trong `()`, ba chấm `...`, không có gạch ngang dài `—` tùy tiện, tuyệt đối không còn sót ký tự `『』`, các đoạn văn cách nhau 1 dòng trống, chuyển cảnh dùng `* * *`.
- [ ] **6. Tự động cập nhật:** Đã ghi nhận đầy đủ nhân vật, xưng hô hoặc thuật ngữ mới phát sinh vào `.agents/references/` (nếu có). Lưu ý bắt buộc: Tuyệt đối không dùng dấu gạch chéo `/` ở cột đại từ đối thoại trong `relationships.md`.
- [ ] **7. Tên file & Tiêu đề:** Lưu đúng tên file `[số].md` tại thư mục gốc workspace với tiêu đề chuẩn `# Chương [số]: [Tên chương]`.

