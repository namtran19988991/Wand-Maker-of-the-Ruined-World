---
name: novel-translator
description: Quy trình dịch thuật và biên tập tiểu thuyết chuyên nghiệp (5-Pass Pipeline), bảo đảm giọng văn tự nhiên như người dịch, triệt tiêu văn phong AI, nhất quán thuật ngữ và tự động cập nhật danh xưng mới.
---

# Quy Trình Dịch Thuật Tiểu Thuyết Chuyên Nghiệp (Novel Translator Workflow)

Mỗi khi người dùng gửi một chương truyện yêu cầu dịch hoặc dùng lệnh dịch thuật, hãy tuân thủ nghiêm ngặt **Quy trình 5 Pha (5-Pass Pipeline)** sau đây:

---

## PHA 1: Tra Cứu, Khóa Ngữ Cảnh & Định Hình Phong Cách (Context & Style Pre-check)

1. **Xác định mốc thời gian, bối cảnh & xưng hô nhân vật:**
   - Xác định số thứ tự chương đang dịch.
   - Điều hướng tra cứu mốc tuổi tác, bước ngoặt quan hệ và cặp xưng hô tương ứng tại:
     👉 `.agents/references/relationships.md`
2. **Khóa thuật ngữ, danh xưng & chính sách chuyển ngữ (Diction Policy):**
   - Tra cứu danh xưng nhân vật tại:
     👉 `.agents/references/characters.md`
   - Tra cứu thuật ngữ, ma pháp, địa danh và chính sách chuyển ngữ (ưu tiên Hán-Việt thông dụng gợi hình, tránh Hán-Việt cổ, quy tắc chuyển dịch tương đương) tại:
     👉 `.agents/references/glossary.md`
   - Nếu trong chương xuất hiện thực thể mới chưa có trong từ điển: Tạm ghi nhận để cập nhật ở Pha 5.
3. **Định hình sắc thái & quy chuẩn phong cách đặc thù:**
   - Điều hướng tra cứu các quy chuẩn biểu cảm, xử lý thoại ngọng/biến âm, ALL CAPS, đại từ dẫn chuyện và quy chuẩn định danh tại:
     👉 `.agents/references/style-guide.md`

---

## PHA 2: Chuyển Ngữ Chính Xác & Đủ Ý (Accurate Translation)

- Chuyển ngữ đầy đủ 100% nội dung, giữ nguyên cấu trúc đoạn văn (cách nhau 1 dòng trống), đúng ngôi kể và tình tiết.
- Tuân thủ nghiêm ngặt quy chuẩn dấu câu và ký tự quy định tại `.agents/rules/01-translation-core.md`:
  - Thoại trực tiếp trong ngoặc kép `""`.
  - Suy nghĩ / nội tâm trong ngoặc đơn `()`.
  - Dấu `『』`: Tuyệt đối không để sót ký tự `『』` tiếng Nhật; chuyển đổi hoặc lược bỏ theo hướng dẫn tại `.agents/references/style-guide.md`.

---

## PHA 3: Biên Tập Gọt Giũa Giọng Văn Người Dịch (Polishing Pass - Anti-AI)

> [!IMPORTANT]
> Đây là bước then chốt để tạo nên sự khác biệt giữa AI dịch và Dịch giả con người.

- **Tuân thủ nguyên tắc:** Nắm vững 4 trụ cột bài trừ dịch máy tại `.agents/rules/02-anti-ai-style.md`.
- **Cẩm nang tra cứu bắt buộc:** Agent **BẮT BUỘC** gọi lệnh `read_file` đọc cẩm nang mở rộng để quét sạch Translationese, kiểm tra bẫy dịch máy, đối chiếu bảng từ cấm, điều tiết nhịp câu và kho từ láy tại:
  👉 `.agents/references/anti-ai-guide.md`
- **Thước đo đối chiếu:** Phân tích kỹ thuật hành văn và nhịp thở của dịch giả qua các mẫu đối chiếu tại:
  👉 `.agents/references/human-samples.md`

---

## PHA 4: Kiểm Định Chất Lượng Bằng QA Checklist (Mandatory QA Pass)

> [!IMPORTANT]
> Agent **BẮT BUỘC** phải gọi lệnh `read_file` đọc nội dung checklist kiểm định trước khi lưu file.

1. **Nạp Checklist:** Dùng công cụ `read_file` đọc:
   👉 `.agents/skills/novel-translator/checklist.md`
2. **Đối chiếu QA:** Nghiêm túc rà soát bản dịch qua các đầu mục kiểm định trong checklist. Chỉ chuyển sang Pha 5 khi toàn bộ các mục đạt chuẩn.

---

## PHA 5: Xuất Bản & Tự Động Cập Nhật (Export & Dynamic Auto-Record)

1. **Xuất bản & Báo cáo kết quả:**
   - Tiến hành ghi file `[số].md` và phản hồi khung chat (câu xác nhận hoàn tất + tóm tắt công việc theo các đầu mục checklist) đúng theo quy chuẩn tại:
     👉 `.agents/rules/01-translation-core.md` (Mục 3)
2. **Tự động cập nhật dữ liệu mới (Dynamic Auto-Record):**
   - Nếu chương có nhân vật mới phát sinh → Bổ sung vào:
     👉 `.agents/references/characters.md`
   - Nếu có xưng hô tương tác mới → Bổ sung vào:
     👉 `.agents/references/relationships.md`
   - Nếu có thuật ngữ ma pháp/địa danh/tổ chức mới → Bổ sung vào:
     👉 `.agents/references/glossary.md`
