# Bảng Kiểm Tra Chất Lượng Trước Khi Xuất File (QA Checklist)

Trước khi hoàn tất quy trình và xuất báo cáo bàn giao (Pha 5), AI bắt buộc tự đối chiếu và báo cáo kết quả theo 7 tiêu chí sau:

- [ ] **1. Độ trung thực 100% & Khớp gốc tối đa:** Dịch trọn vẹn toàn bộ nội dung, đúng ngôi kể, cố gắng giữ nguyên câu chữ và ý tứ của bản gốc nhất có thể; không tóm tắt, không lược bỏ, không tự ý bôi vẽ/phóng tác hay dùng từ ngữ biến tấu làm cách diễn đạt trở nên quá khác so với bản gốc.
- [ ] **2. Triệt tiêu mùi AI & Vượt qua Kiểm định 2 tầng:** Đã xuất bản dịch nghĩa đen `.agents/resources/[số].literal.md`, copy cơ học sang `[số].md`, căn chỉnh `.literal.aligned.json` để đối chiếu song ngữ 1:1 và chạy `linter.py --aligned`; thực thi Giao thức Suy nghĩ sâu 4 giai đoạn (xác thực `.preflight.json` + chỉ dùng `edit_file` sửa có chủ đích các câu cần sửa theo Cách A, giữ nguyên 100% các câu đạt chuẩn 1:1); chạy `linter.py [số].md` đạt `✅ [SUCCESS] 0 lỗi` và `linter.py --aligned` trên `.aligned.json` (Tầng 1 cơ học); đã triệu hồi Subagent `novel-editor` đối chiếu song ngữ độc lập theo Phép Trừ từ `aligned.json` (Tầng 2 đối chiếu song ngữ); câu văn gãy gọn mộc mạc, chỉ dùng từ láy khi bản gốc có từ tượng thanh tương đương.
- [ ] **3. Phong cách đặc thù:** Tuân thủ đúng quy chuẩn biến âm ngọng, ALL CAPS, đại từ chỉ người thứ ba trong dẫn truyện và xử lý ngoặc định danh theo Mục 5 của `context_matcher.py` & `.agents/references/style-guide.md`. Giữ nguyên văn phong nguyên tác, không tự ý cường điệu hóa nhân vật.
- [ ] **4. Nhất quán danh xưng:** Đúng xưng hô theo quan hệ nhân vật, giữ đúng hậu tố kính ngữ tiếng Nhật và đồng nhất tên nhân vật theo kết quả trích xuất của `context_matcher.py` & `.agents/references/style-guide.md`.
- [ ] **5. Dấu câu & Định dạng:** Thoại trong `""`, nội tâm trong `()`, ba chấm `...`, không có gạch ngang dài `—` tùy tiện, tuyệt đối không còn sót ký tự `『』`, các đoạn văn cách nhau 1 dòng trống, chuyển cảnh dùng `* * *`.
- [ ] **6. Tự động cập nhật:** Đã ghi nhận đầy đủ nhân vật, xưng hô hoặc thuật ngữ mới phát sinh vào `.agents/references/` (nếu có). Lưu ý bắt buộc: Tuyệt đối không dùng dấu gạch chéo `/` ở cột đại từ đối thoại trong `relationships.md`.
- [ ] **7. Tên file & Tiêu đề:** Lưu đúng tên file `[số].md` tại thư mục gốc workspace với tiêu đề chuẩn `# Chương [số]: [Tên chương]`.

