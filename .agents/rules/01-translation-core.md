---
trigger: always_on
description: "Quy tắc dịch thuật cốt lõi: 100% nội dung, khớp gốc tối đa, ngôi kể, quy chuẩn dấu câu, kiểm định QA, định dạng file đầu ra và báo cáo kết quả."
---

# Quy Tắc Dịch Thuật Cốt Lõi (Core Translation Rules)

File này quy định các tiêu chuẩn bắt buộc cho mọi tác vụ dịch thuật trong toàn bộ dự án.

---

## 1. Nguyên Tắc Trung Thành & Khớp Bản Gốc Nhất Có Thể

- **Ngôn ngữ đích**: Tiếng Việt (`vi`).
- **Dịch đủ 100% & Khớp gốc tối đa**: Dịch trọn vẹn toàn bộ nội dung, giữ đúng ý tứ, ngữ khí và sắc thái nguyên tác; tuyệt đối **không tóm tắt, không lược bỏ, không tự ý phóng tác**.
- **Không giải nghĩa ngầm & Bảo toàn ngữ pháp**: Bảo toàn trung thực ý nghĩa, quan hệ logic và sắc thái nguyên tác (không thêm nguyên nhân, mục đích hay sắc thái ngoài chữ gốc), đồng thời diễn đạt bằng văn viết tiếng Việt tròn câu, mạch lạc, đúng tầng văn bản (trần thuật – giải thích liền mạch chuẩn mực; hội thoại và phản ứng nhanh gọn sắc) và giữ đủ thành phần ngữ pháp tiếng Việt. Khi nguyên tác tỉnh lược thành phần đã hiển minh trong câu hoặc ngữ cảnh liền kề mà thiếu nó câu Việt bị cụt lơ lửng, bù khung quy chiếu tối thiểu nhưng không suy diễn thêm thông tin mới. Quy chuẩn giọng văn, tầng từ vựng, nhịp câu và chống tô vẽ thực hiện theo [quy tắc văn phong](02-anti-ai-style.md).
- **Khoảng neo dung lượng hai đầu (Upper & Lower Reference Band)**: Tỷ lệ **số từ tiếng Việt trên số ký tự tiếng Nhật** trong `linter.py --aligned` là **công cụ hậu kiểm đối chiếu**, tuyệt đối không dùng để ép cắt chữ trong lúc đang chuyển ngữ:
  - **Khoảng chuẩn tự nhiên:** `0.50 – 0.85`.
  - **Trần trên (`> 0.88`):** Mốc rà soát từ bồi và giải nghĩa ngầm. Sau khi đối chiếu, giữ cách diễn đạt đủ nghĩa và tự nhiên, kể cả khi vượt mốc vì thuật ngữ, thành phần ngữ pháp cần thiết hoặc cần làm tròn khung câu giải thích tiếng Việt cho mạch lạc.
  - **Sàn dưới (`< 0.42` cho câu trần thuật đa thành phần):** Cờ rà soát lỗi tóm gọn thái quá, lược sót sắc thái gốc hoặc thiếu từ nối ngữ pháp.
- **Giữ nguyên ngôi kể**: Giữ chính xác ngôi kể (ngôi thứ nhất, ngôi thứ ba, điểm nhìn trần thuật) như bản gốc.
- **Giữ nguyên cấu trúc văn bản**:
  - Giữ nguyên sự phân chia đoạn văn. Các đoạn văn bản cách nhau **một dòng trống**.
  - Chỉ chuẩn hóa bằng `* * *` khi nguyên tác có **dấu ký hiệu phân cách hiển minh** (như `***`, `―――`, `◇`, `◆`, `＊　＊　＊`...). Khi nguyên tác chỉ dùng nhiều dòng trống liên tiếp (ví dụ 2–3 dòng trống trong web novel) để ngắt nhịp hoặc chuyển cảnh mà không có ký hiệu, giữ phân đoạn bằng **một dòng trống** thông thường và **không** tự chèn `* * *` để tránh lệch số đoạn khi căn chỉnh bằng `aligner.py`.
- **Không chèn giải thích/bình luận**: Tuyệt đối không tự ý thêm các lời bình, chú thích của AI hay lời giải thích vào trong mạch truyện.

---

## 2. Quy Chuẩn Dấu Câu & Ký Tự

- **Hội thoại & Nội tâm:** Hội thoại trực tiếp đặt trong dấu ngoặc kép chuẩn `""` (**tuyệt đối không** dùng `「」`). Suy nghĩ hoặc độc thoại nội tâm đặt trong dấu ngoặc đơn `()` (không lồng dấu ngoặc kép bên trong; ngoại lệ: phần ma pháp ngữ cổ trong câu niệm chú cũng đặt trong `()` theo `style-guide.md` Mục 7).
- **Dấu ba chấm:** Dùng `...` chuẩn tiếng Việt; tuyệt đối không để sót ký tự `…` tiếng Nhật.
- **Dấu chấm phẩy (`;`):** Không dùng dấu `;` để ngắt câu hay tách vế nội dung; ưu tiên dùng dấu phẩy `,` hoặc tách câu bằng dấu chấm `.` (chỉ giữ dấu `;` khi bản gốc JP thực sự có dấu `;`/`；`).
- **Ký tự cấm:** Tuyệt đối không để sót các ký tự `—`, `―`, `–`, `「`, `」`, `『`, `』`, `〜`, `～` và khoảng trắng toàn giác `　` trong file chương.
- **Trường hợp đặc thù:** Thoại nhiều đoạn, ngoặc `『』` / lồng, chuỗi `…` dài, `――` đầu thoại, dấu `〜`/`～`, từ tượng thanh và ruby ghép liền tra qua cảnh báo Mục 4.1 của `context_matcher.py` và `style_extractor.py` (chỉ đọc trực tiếp `style-guide.md` khi CLI lỗi).

---

## 3. Kiểm định, lưu trữ và bàn giao

- Quy trình dịch và kiểm định thực hiện theo [novel-translator](../skills/novel-translator/SKILL.md) và [sổ tay CLI](../references/tooling-guide.md). Bản chương lưu ở gốc workspace dưới tên `[số].md` với tiêu đề `# Chương [số]: [Tên chương]`.
- Ghi file hoàn chỉnh trước khi kiểm định bằng CLI theo [sổ tay CLI](../references/tooling-guide.md); xử lý hết lỗi cơ học và tự đối chiếu các cảnh báo ngữ cảnh/dung lượng theo Bộ lọc 4 điểm soi tại [novel-translator](../skills/novel-translator/SKILL.md).
- Khi `glossary.md`, `relationships.md` hoặc `characters.md` xung đột với tiền lệ ở các chương gần nhất trong cùng bối cảnh/giai đoạn, **ưu tiên theo tiền lệ của các chương gần nhất** (không tự ý sửa đè mục cũ) và báo rõ xung đột khi bàn giao để người dùng quyết định.
- Bàn giao ngắn gọn theo [novel-translator](../skills/novel-translator/SKILL.md) Pha 5 (chỉ nêu ngoại lệ nếu có bước kiểm định chưa chạy được, phải mở trực tiếp tệp tham chiếu, xung đột tiền lệ hoặc nghi dương tính giả). Giữ nguyên văn chương và danh sách đề xuất chi tiết trong các file tương ứng.
