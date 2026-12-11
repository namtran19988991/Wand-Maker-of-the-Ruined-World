# Bảng Kiểm Tra Chất Lượng (QA Checklist)

## Rà chất lượng bản dịch

Dùng ở Pha 3 để rà bản Việt và dùng lại khi đối chiếu cảnh báo ngữ cảnh, dung lượng hoặc cặp ngoặc thoại ở Pha 4.

- [ ] **Đủ nghĩa và tự nhiên.** Đối chiếu nguyên tác để giữ đủ ý, đúng ngôi kể, chủ thể, quan hệ giữa các vế và sắc thái. Rà kết hợp từ, nhịp câu và tầng từ vựng theo ngữ cảnh.
- [ ] **Danh xưng và xưng hô.** Kiểm tra tên, thuật ngữ, hậu tố kính ngữ JP và cách xưng hô theo quan hệ, giai đoạn và thái độ của nhân vật.
- [ ] **Đoạn, thoại và quy chuẩn đặc thù.** So ranh giới đoạn, dấu chuyển cảnh, lượt thoại và nội tâm với nguyên tác. Rà các trường hợp đặc thù được nêu trong Mục 4.1 của `context_matcher.py` và các mục `style-guide.md` liên quan.

## Báo cáo bàn giao

Dùng ở Pha 5 sau bước cập nhật thực thể. Mở đầu bằng liên kết `[số].md` và trạng thái thực tế của kiểm định tiền kiểm, kiểm định bản Việt, căn chỉnh, cảnh báo đã rà, audit độc lập và Studio. Ghi rõ bước còn thiếu và lý do, tệp tham chiếu phải mở trực tiếp và lý do, hoặc thay đổi đáng kể ở câu đã khóa. Chỉ đưa URL Studio khi đã xác nhận đúng workspace và chương. Để các đề xuất chi tiết trong audit hoặc Studio.

1. **Kỹ thuật diễn đạt áp dụng ngoài tiền kiểm.** Ghi mã và tên tiểu mục thật trong [hướng dẫn diễn đạt](../../references/expression-guide.md), một vị trí tiêu biểu (số dòng JP, số dòng VI hoặc mã block) và cách kỹ thuật đó được dùng trong bản bàn giao. Đối chiếu `locked_sentences[].reference` trong `.preflight.json` để bỏ qua các mã mục đã dẫn ở tiền kiểm. Nếu không có mục bổ sung, ghi “Không có mục bổ sung”. Nếu thiếu hồ sơ tiền kiểm, ghi rõ chưa xác minh được các mã đã dẫn.
2. **Thực thể đã cập nhật và xung đột tiền lệ.** Liệt kê mục thực sự đã lưu trong `glossary.md`, `relationships.md` và `characters.md`, gồm biến thể, xưng hô hoặc câu niệm chú mới nếu có. Ghi riêng mục chờ duyệt và nêu rõ khi không có cập nhật hoặc không phát hiện xung đột trong phạm vi đã rà. Với mỗi xung đột, ghi tệp tham chiếu, cụm gốc JP, bản ghi hiện tại, cách dùng trong chương trước kèm số chương, cách dùng đã chọn theo tiền lệ gần nhất và đề xuất cập nhật để người dùng quyết định.
3. **Dương tính giả và sự cố script.** Với mỗi cảnh báo nghi dương tính giả, ghi tên script, dòng hoặc block, cụm bị khớp và căn cứ giữ cách dịch sau khi đối chiếu nguyên tác. Với sự cố script, ghi lệnh hoặc bước gặp lỗi, triệu chứng và kiểm định nào còn thiếu nếu sự cố chưa được khắc phục. Cảnh báo `[Rà theo ngữ cảnh]` hoạt động đúng được tính vào trạng thái cảnh báo đã rà. Nếu các script đã chạy bình thường và không phát hiện điểm nghi bắt nhầm, ghi “Không phát hiện dương tính giả hoặc sự cố”.
