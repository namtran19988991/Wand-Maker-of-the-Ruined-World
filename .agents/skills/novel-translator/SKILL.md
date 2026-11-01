---
name: novel-translator
description: Quy trình dịch thuật và biên tập tiểu thuyết chuyên nghiệp (Two-pass pipeline), bảo đảm giọng văn tự nhiên như người dịch, triệt tiêu văn phong AI, nhất quán thuật ngữ và tự động cập nhật danh xưng mới.
---

# Quy Trình Dịch Thuật Tiểu Thuyết Chuyên Nghiệp (Novel Translator Workflow)

Mỗi khi người dùng gửi một chương truyện yêu cầu dịch hoặc dùng lệnh dịch thuật, hãy tuân thủ nghiêm ngặt **Quy trình 5 Pha (5-Pass Pipeline)** sau đây:

---

## PHA 1: Tra Cứu, Khóa Ngữ Cảnh & Định Hình Phong Cách (Context & Style Pre-check)
1. **Xác định mốc thời gian & bối cảnh:**
   - Xác định số thứ tự chương đang dịch.
   - Tra cứu mốc tuổi tác, bước ngoặt xưng hô và quan hệ nhân vật tại `references/relationships.md`.
2. **Khóa thuật ngữ & Danh xưng:**
   - Tra cứu nhanh `references/characters.md`, `references/relationships.md`, `references/glossary.md`.
   - Nếu trong chương xuất hiện nhân vật, xưng hô hoặc thuật ngữ mới chưa có trong từ điển:
     - Tạm thời ghi nhận lại để chuẩn bị cập nhật ở Pha 5.
3. **Định hình sắc thái & Phong cách đặc thù:**
   - Đọc `references/style-guide.md` để nắm trước các quy chuẩn biểu cảm, giọng điệu và xử lý tình huống đặc thù áp dụng cho chương truyện.

---

## PHA 2: Chuyển Ngữ Chính Xác & Đủ Ý (Accurate Translation)
- Chuyển ngữ đầy đủ 100% nội dung, giữ nguyên cấu trúc đoạn văn (cách nhau 1 dòng trống).
- Giữ đúng ngôi kể, ngữ nghĩa và tình tiết, không thêm bớt tóm tắt.
- Áp dụng đúng quy chuẩn dấu câu từ `rules/01-translation-core.md`:
  - Thoại trong ngoặc kép `""`.
  - Ngoặc `『』` chỉ giữ khi câu mang ý nghĩa định danh chính đối tượng đó.
  - Nội tâm trong ngoặc đơn `()`.

---

## PHA 3: Biên Tập Gọt Giũa Giọng Văn Người Dịch (Polishing Pass - Anti-AI)
> [!IMPORTANT]
> Đây là bước then chốt để tạo nên sự khác biệt giữa AI dịch và Dịch giả con người.
> Agent **BẮT BUỘC** gọi lệnh `read_file` đọc `.agents/references/anti-ai-guide.md` để đối chiếu các bẫy dịch máy và bảng từ cấm.

1. **Quét sạch Translationese:** Đối chiếu với Blacklist trong cẩm nang, xóa bỏ các cấu trúc sáo rỗng (*"cho mà xem"*, *"chết đi được"*, lạm dụng dấu phẩy vụn vặt...).
2. **Thổi hồn bằng từ láy:** Thay thế các tính từ/động từ nhạt nhẽo bằng từ láy giàu sức gợi cảm từ kho từ vựng tiếng Việt.
3. **Biến hóa nhịp điệu:** Cắt ngắn câu ghép dài dòng; tạo nhịp điệu tự nhiên, lôi cuốn theo chuẩn Light Novel.
4. **Kiểm tra ranh giới bôi vẽ:** Đảm bảo câu văn mượt mà nhưng bám sát 100% dung lượng ý và cảm xúc mộc mạc nguyên tác.

---

## PHA 4: Kiểm Định Chất Lượng Bằng QA Checklist (Mandatory QA Pass)
> [!IMPORTANT]
> Agent **BẮT BUỘC** phải gọi lệnh `read_file` đọc nội dung `.agents/skills/novel-translator/checklist.md` để tự rà soát, đối chiếu và chỉnh sửa lại theo toàn bộ 7 tiêu chí kiểm định trước khi tiến hành lưu file.

1. **Nạp Checklist:** Dùng công cụ `read_file` đọc `.agents/skills/novel-translator/checklist.md`.
2. **Đối chiếu QA:** Nghiêm túc rà soát bản dịch qua đủ 7 tiêu chí trong checklist: (1) Độ trung thực 100%, (2) Triệt tiêu mùi AI, (3) Phong cách đặc thù theo `references/style-guide.md`, (4) Nhất quán danh xưng, (5) Dấu câu & định dạng, (6) Tự động cập nhật, (7) Định dạng file xuất bản. Chỉ chuyển sang Pha 5 khi 100% tiêu chí đạt chuẩn.

---

## PHA 5: Xuất Bản & Tự Động Cập Nhật (Export & Dynamic Auto-Record)
1. **Ghi file chương truyện:**
   - Sau khi đã vượt qua toàn bộ 7 tiêu chí QA, lưu nội dung hoàn chỉnh vào file `[số_chương].md` tại thư mục gốc workspace.
   - Đầu file có tiêu đề: `# Chương [số]: [Tên chương]`.
2. **Tự động cập nhật dữ liệu mới (Nếu có):**
   - Nếu chương này có nhân vật mới → Bổ sung vào `references/characters.md`.
   - Nếu có xưng hô tương tác mới → Bổ sung vào `references/relationships.md`.
   - Nếu có thuật ngữ ma pháp/địa danh mới → Bổ sung vào `references/glossary.md`.
3. **Báo cáo kết quả:**
   - Trả lời ngắn gọn bằng câu "Tôi xác nhận đã tuân thủ đúng theo rules và skills để hoàn tất dịch thuật cho chương # Chương [số]: [Tên chương]" để xác nhận chương đã dịch xong,
   - Tóm tắt việc xử lý bằng các nội dung như lưu vào file nào, xác nhận đã rà soát checklist và báo cáo những thuật ngữ/nhân vật mới vừa được tự động bổ sung vào từ điển (nếu có).

