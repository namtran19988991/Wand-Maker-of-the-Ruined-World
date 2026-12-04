---
trigger: always_on
description: "Quy tắc dịch thuật cốt lõi: 100% nội dung, khớp gốc tối đa, ngôi kể, quy chuẩn dấu câu, kiểm định QA, định dạng file đầu ra và báo cáo kết quả."
---

# Quy Tắc Dịch Thuật Cốt Lõi (Core Translation Rules)

File này quy định các tiêu chuẩn bắt buộc cho mọi tác vụ dịch thuật trong toàn bộ dự án.

---

## 1. Nguyên Tắc Trung Thành & Khớp Bản Gốc Nhất Có Thể

- **Ngôn ngữ đích**: Tiếng Việt (`vi`).
- **Dịch đủ 100% & Khớp gốc tối đa**: Dịch trọn vẹn toàn bộ nội dung, cố gắng giữ nguyên ý tứ, ngữ khí và câu chữ của bản gốc nhất có thể. Tuyệt đối **không tóm tắt, không lược bỏ, không tự ý phóng tác** thêm thắt tình tiết hay dùng từ ngữ biến tấu làm cách diễn đạt trở nên quá khác so với bản gốc.
- **Ràng buộc tương đương cấu trúc & Khoảng neo dung lượng (Structural Parity & Reference Band):**
  - **Tương đương thành phần ngữ pháp (Zero-Padding).** Dùng dấu ngắt hoặc từ nối theo quan hệ đã có trong nguyên tác, kể cả khi tiếng Nhật thể hiện quan hệ đó bằng cấu trúc hoặc dấu câu. Dùng từ chức năng cần cho tiếng Việt và từ láy phổ thông mang đúng nghĩa gốc. Tránh chèn thán từ, phóng đại mức độ hoặc thêm lời giải thích.
  - **Tương đương cú pháp và nhịp câu.** Giữ cấu trúc và nhịp gốc khi bản Việt đã đúng nghĩa, rõ và tự nhiên trong cả đoạn. Khi bám cú pháp Nhật làm câu gượng, mơ hồ hoặc ngắt nhịp sai chỗ, cho phép tách, đảo, gộp câu, đổi dấu ngắt hoặc diễn đạt lại theo ngữ pháp tiếng Việt. Giữ đủ ý, đúng quan hệ giữa các vế và giọng của nguyên tác. Áp dụng hướng dẫn diễn đạt được nạp ở Pha 1 của skill dịch.
  - **Không giải nghĩa ngầm (No Implicit Exposition):** Nếu tác giả dùng câu văn ngắn gọn, hàm súc hoặc có ý ngầm, hãy dịch trung thực đúng dung lượng câu chữ đó; tuyệt đối không tự ý diễn giải dài dòng thành câu văn hiển ngôn.
  - **Bảo toàn ngữ nghĩa và quan hệ ngữ pháp:** Chuyển đầy đủ ý nghĩa của các dấu hiệu ngữ pháp trong câu gốc. Dùng từ chức năng hoặc cấu trúc tương đương của tiếng Việt để câu rõ nghĩa và đủ thành phần.
  - **Khoảng neo dung lượng hai đầu (Upper & Lower Reference Band):** Tỷ lệ **số từ tiếng Việt trên số ký tự tiếng Nhật** trong `linter.py --aligned` là **công cụ hậu kiểm đối chiếu**, tuyệt đối không dùng để ép cắt chữ trong lúc đang chuyển ngữ:
    - **Khoảng chuẩn tự nhiên:** Khoảng `0.50 – 0.85`.
    - **Trần trên (`> 0.88`)** là mốc rà soát từ bồi và phần giải nghĩa ngầm. Sau khi đối chiếu, giữ cách diễn đạt đủ nghĩa và tự nhiên, kể cả khi vượt mốc vì thuật ngữ hoặc thành phần ngữ pháp cần thiết.
    - **Sàn dưới (`< 0.42` cho câu trần thuật đa thành phần):** Cờ cảnh báo rà soát lỗi tóm gọn thái quá, lược sót sắc thái từ gốc hoặc thiếu từ nối ngữ pháp.
- **Giữ nguyên ngôi kể**: Giữ chính xác ngôi kể (ngôi thứ nhất, ngôi thứ ba, điểm nhìn trần thuật) như bản gốc.
- **Giữ nguyên cấu trúc văn bản**:
  - Giữ nguyên sự phân chia đoạn văn. Các đoạn văn bản cách nhau **một dòng trống**.
  - Chỉ chuẩn hóa bằng `* * *` khi nguyên tác có **dấu ký hiệu phân cách hiển minh** (như `***`, `―――`, `◇`, `◆`, `＊　＊　＊`...). Khi nguyên tác chỉ dùng nhiều dòng trống liên tiếp (ví dụ 2–3 dòng trống trong web novel) để ngắt nhịp hoặc chuyển cảnh mà không có ký hiệu, giữ phân đoạn bằng **một dòng trống** thông thường và **không** tự chèn `* * *` để tránh lệch số đoạn khi căn chỉnh bằng `aligner.py`.
- **Không chèn giải thích/bình luận**: Tuyệt đối không tự ý thêm các lời bình, chú thích của AI hay lời giải thích vào trong mạch truyện.

---

## 2. Quy Chuẩn Dấu Câu & Ký Tự

- **Hội thoại & Nội tâm:** Hội thoại trực tiếp đặt trong dấu ngoặc kép chuẩn `""` (**tuyệt đối không** dùng `「」`). Suy nghĩ hoặc độc thoại nội tâm đặt trong dấu ngoặc đơn `()` (không lồng dấu ngoặc kép bên trong).
- **Dấu ba chấm:** Dùng `...` chuẩn tiếng Việt; tuyệt đối không để sót ký tự `…` tiếng Nhật.
- **Ký tự cấm:** Tuyệt đối không để sót các ký tự `—`, `―`, `–`, `「`, `」`, `『`, `』`, `〜`, `～` và khoảng trắng toàn giác `　` trong file chương.
- **Trường hợp đặc thù:** Các quy chuẩn chi tiết cho thoại kéo dài nhiều đoạn, ngoặc `『』` / ngoặc lồng `「...『...』...」`, chuỗi `…` dài, `――` đầu thoại, dấu `〜`/`～` (ngữ khí, khoảng số, phụ đề), từ tượng thanh và furigana/ruby ghép liền thực hiện theo `.agents/references/style-guide.md` và cảnh báo tự động tại Mục 5.1 của `context_matcher.py`.

---

## 3. Kiểm định, lưu trữ và bàn giao

- Quy trình dịch và kiểm định thực hiện theo [novel-translator](../skills/novel-translator/SKILL.md) và [sổ tay CLI](../references/tooling-guide.md). Bản chương lưu ở gốc workspace dưới tên `[số].md` với tiêu đề `# Chương [số]: [Tên chương]`.
- Ghi file hoàn chỉnh trước khi chạy kiểm định, xử lý hết lỗi cơ học và tự đối chiếu các cảnh báo ngữ cảnh/dung lượng với nguyên tác theo [checklist](../skills/novel-translator/checklist.md).
- Khi `glossary.md`, `relationships.md` hoặc `characters.md` xung đột với tiền lệ ở các chương gần nhất, **ưu tiên dùng từ/danh xưng theo tiền lệ của các chương gần nhất** (không tự ý sửa đè mục cũ) và báo rõ xung đột khi bàn giao để người dùng quyết định.
- Bàn giao trung thực trạng thái kiểm định thực tế (và lý do nếu có bước chưa chạy hoặc phải mở trực tiếp tệp tham chiếu). Giữ nguyên văn chương và danh sách đề xuất chi tiết trong các file tương ứng.
