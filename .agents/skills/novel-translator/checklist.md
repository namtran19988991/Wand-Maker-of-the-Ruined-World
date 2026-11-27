# Bảng Kiểm Tra Chất Lượng Trước Khi Xuất File (QA Checklist)

Trước khi hoàn tất quy trình và xuất báo cáo bàn giao (Pha 5), AI bắt buộc tự đối chiếu và báo cáo kết quả theo 7 tiêu chí sau:

- [ ] **1. Độ trung thực 100%, Tự nhiên & Đủ sắc thái (Zero-Omission):** Dịch trọn vẹn toàn bộ nội dung, đúng ngôi kể, bảo toàn đầy đủ quan hệ ngữ pháp và ý tứ bản gốc nhất có thể; câu tiếng Việt đọc tự nhiên, dễ hiểu, không bôi vẽ/phóng tác và cũng không nén chữ quá đà thành cụm từ ghép vô nghĩa hoặc tối nghĩa.
- [ ] **2. Triệt tiêu mùi AI & Vượt qua Kiểm định 2 tầng:** Đã thực thi Giao thức Suy nghĩ sâu 4 giai đoạn trong `<thought>` (quét động Bảng Điều Hướng `human-samples.md` và ưu tiên `sample_extractor.py --syntax`, neo giữ kỹ thuật đa phân cảnh, vận hành Phễu 2 bước với mỏ neo `[Bản Thô 1:1]`, kiểm tra đọc hiểu đơn ngữ tiếng Việt và cân bằng Mỏ neo 3 mức); chạy script `linter.py [số].md` đạt `✅ [SUCCESS] 0 lỗi` và rà soát khoảng neo dung lượng song ngữ hai đầu `linter.py --aligned` (`0.42 <= tỷ lệ <= 0.88` cho câu trần thuật nhiều thành phần, không nén chữ gượng ép); đã triệu hồi Subagent `novel-editor` đối chiếu song ngữ độc lập từ `aligned.json` (Tầng 2); chỉ dùng từ láy từ vựng phổ thông đúng nghĩa gốc hoặc từ tượng thanh tương ứng bản gốc.
- [ ] **3. Phong cách đặc thù:** Tuân thủ đúng quy chuẩn biến âm ngọng, ALL CAPS, đại từ chỉ người thứ ba trong dẫn truyện và xử lý ngoặc định danh theo Mục 5 của `context_matcher.py` & `.agents/references/style-guide.md`. Giữ nguyên văn phong nguyên tác, không tự ý cường điệu hóa nhân vật.
- [ ] **4. Nhất quán danh xưng:** Đúng xưng hô theo quan hệ nhân vật, giữ đúng hậu tố kính ngữ tiếng Nhật và đồng nhất tên nhân vật theo kết quả trích xuất của `context_matcher.py` & `.agents/references/style-guide.md`.
- [ ] **5. Dấu câu & Định dạng:** Thoại trong `""`, nội tâm trong `()`, ba chấm `...`, không có gạch ngang dài `—` tùy tiện, tuyệt đối không còn sót ký tự `『』`, các đoạn văn cách nhau 1 dòng trống, chuyển cảnh dùng `* * *`.
- [ ] **6. Tự động cập nhật:** Đã ghi nhận đầy đủ nhân vật, xưng hô hoặc thuật ngữ mới phát sinh vào `.agents/references/` (nếu có). Lưu ý bắt buộc: Tuyệt đối không dùng dấu gạch chéo `/` ở cột đại từ đối thoại trong `relationships.md`.
- [ ] **7. Tên file & Tiêu đề:** Lưu đúng tên file `[số].md` tại thư mục gốc workspace với tiêu đề chuẩn `# Chương [số]: [Tên chương]`.

