# Bảng Kiểm Tra Chất Lượng Trước Khi Xuất File (QA Checklist)

Trước khi lưu file chương `.md`, AI bắt buộc tự đối chiếu và báo cáo kết quả theo 7 tiêu chí sau:

- [ ] **1. Độ trung thực 100%:** Dịch trọn vẹn toàn bộ nội dung, đúng ngôi kể, không tóm tắt, không tự ý bôi vẽ/phóng tác thêm thắt tình tiết.
- [ ] **2. Triệt tiêu mùi AI & Vượt qua Kiểm định 2 tầng:** Đã chạy script `linter.py` đạt `✅ [SUCCESS] 0 lỗi` (Tầng 1 cơ học); đã triệu hồi Subagent `novel-editor` audit văn phong và trình bày đề xuất nâng tầm văn phong cho người dùng duyệt (Tầng 2 nghệ thuật); câu văn gãy gọn đời thường, giàu nhạc tính theo `human-samples.md`.
- [ ] **3. Phong cách đặc thù:** Tuân thủ đúng quy chuẩn biến âm ngọng, ALL CAPS, đại từ chỉ người thứ ba trong dẫn truyện và xử lý ngoặc định danh theo `.agents/references/style-guide.md`.
- [ ] **4. Nhất quán danh xưng:** Đúng xưng hô theo quan hệ nhân vật, giữ đúng hậu tố kính ngữ tiếng Nhật và đồng nhất tên nhân vật theo `.agents/references/relationships.md` & `characters.md`.
- [ ] **5. Dấu câu & Định dạng:** Thoại trong `""`, nội tâm trong `()`, ba chấm `...`, không có gạch ngang dài `—` tùy tiện, tuyệt đối không còn sót ký tự `『』`, các đoạn văn cách nhau 1 dòng trống, chuyển cảnh dùng `* * *`.
- [ ] **6. Tự động cập nhật:** Đã ghi nhận đầy đủ nhân vật, xưng hô hoặc thuật ngữ mới phát sinh vào `.agents/references/` (nếu có). Lưu ý bắt buộc: Tuyệt đối không dùng dấu gạch chéo `/` ở cột đại từ đối thoại trong `relationships.md`.
- [ ] **7. Tên file & Tiêu đề:** Lưu đúng tên file `[số].md` tại thư mục gốc workspace với tiêu đề chuẩn `# Chương [số]: [Tên chương]`.
