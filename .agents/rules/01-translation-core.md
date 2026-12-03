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

- **Hội thoại trực tiếp**: Bắt buộc đặt trong dấu ngoặc kép chuẩn `""`. **Tuyệt đối không dùng** dấu ngoặc vuông/ngoặc kép kiểu Nhật (`「」`). Nếu một lượt thoại kéo dài qua nhiều đoạn văn (đoạn đầu mở `「` nhưng chưa đóng `」`, đoạn sau nối tiếp và đóng `」`), chỉ mở `"` từ đầu đoạn thoại đầu tiên và đóng `"` ở cuối đoạn khi lời thoại kết thúc (không đóng/mở lại ở các đoạn trung gian; chi tiết xem `style-guide.md` Mục 5).
- **Dấu ba chấm**: Chuyển `……` tiêu chuẩn (2 ký tự `…`) thành `...` chuẩn tiếng Việt. Khi nguyên tác dùng chuỗi kéo dài nhiều hơn (từ 3 ký tự `…` trở lên, như `…………` hay `………………`), thống nhất dùng tối đa **6 dấu chấm** `......` và bỏ dấu chấm câu Nhật `。` đi kèm ngay sau nếu có (`…………。` → `......`, giữ khoảng trắng ngăn câu nếu phía sau bắt đầu câu mới, còn nối trực tiếp thì không thêm khoảng trắng). Tuyệt đối không để sót ký tự `…` tiếng Nhật nào.
- **Dấu gạch ngang**. Dùng dấu phẩy, dấu chấm hoặc chấm lửng để thể hiện nhịp và chỗ ngắt của nguyên tác. Các ký tự “—”, “―”, “–” trong file chương là lỗi định dạng.
- **Ký tự kéo dài ngữ khí & nguyên âm (`〜` / `～` / lặp ký tự)**: Chuyển dấu sóng kéo dài ngữ khí (`〜`, `～`) ở thán từ, tiếng gọi hoặc cuối câu (như `あ～`, `へぇ～`, `Drago～!`) thành dấu `~` ASCII (`"À~"`, `"Ồ~"`, `"Drago~!"`), tuyệt đối không để sót `〜` / `～` toàn giác tiếng Nhật. Với từ hoặc tiếng hô kéo dài nguyên âm (như `うおおおおおおお`), thống nhất kéo dài ký tự chữ cái tương ứng (`Uooooooo`; chi tiết xem `style-guide.md` Mục 6 & Mục 7).
- **Suy nghĩ hoặc độc thoại nội tâm**: Bắt buộc đặt trong dấu ngoặc đơn `()` (không lồng dấu ngoặc kép bên trong).
- **Dấu `『』` định danh, thoại nhiều đoạn & Từ tượng thanh**: Tuân thủ nghiêm ngặt cẩm nang tại `.agents/references/style-guide.md`.
- **Furigana / Ruby ghép liền trong nguồn web novel:** Lược bỏ phần chú âm lặp lại dính liền sau Kanji/từ ngoại lai trong văn xuôi và chỉ dịch tên/nghĩa chính nhất quán (phân biệt với câu niệm chú ma pháp đặt trong ngoặc đơn; chi tiết xem `style-guide.md` Mục 8.5).

---

## 3. Kiểm định, lưu trữ và bàn giao

- Quy trình thực hiện theo [novel-translator](../skills/novel-translator/SKILL.md). Bản chương lưu ở gốc workspace dưới tên `[số].md` với tiêu đề `# Chương [số]: [Tên chương]`. Nguyên tác và các file tiền kiểm, căn chỉnh, audit lưu tại `.agents/resources/`.
- Ghi file trước khi chạy kiểm định. Sửa lỗi cơ học và kiểm tra lại toàn file. Đối chiếu cảnh báo ngữ cảnh hoặc dung lượng với nguyên tác. Kết quả linter chỉ xác nhận các kiểm tra cơ học của lệnh đã chạy. Dùng [checklist](../skills/novel-translator/checklist.md) để xác nhận những mục cần đọc và đối chiếu.
- BTV độc lập nhận file căn chỉnh hiện tại và ghi audit riêng. Chỉ dùng cửa sổ hẹp `aligner.py --peek` khi nghi lệch đoạn. Quyền áp dụng đề xuất thuộc về người dùng. Nếu chưa thực hiện được kiểm toán độc lập hoặc chưa mở được Studio, báo rõ trạng thái thực tế khi bàn giao.
- Dùng các công cụ trong [sổ tay CLI](../references/tooling-guide.md) để tra cứu theo phạm vi cần thiết. Bảng kết quả của matcher hỗ trợ tra cứu. Đối chiếu nguyên tác và tiền lệ khi có trùng, thiếu hoặc xung đột. Nếu `glossary.md`, `relationships.md` hoặc `characters.md` xung đột với tiền lệ ở các chương gần nhất, ưu tiên dùng từ/danh xưng theo tiền lệ của các chương gần nhất (không tự ý sửa đè mục cũ trong các tệp tham chiếu đó), rồi thông báo rõ xung đột khi bàn giao kèm đề xuất cập nhật tệp liên quan để người dùng quyết định. Khi phát hiện nhân vật hoặc thuật ngữ đã có được gọi bằng một tên khác hay biến thể JP mới trong nguyên tác, bổ sung cách gọi mới vào tệp tham chiếu tương ứng qua công cụ ghi nhận thực thể để tránh bỏ sót ở các chương sau (chỉ nối thêm cách gọi mới, không tự sửa đè nghĩa cũ nếu có xung đột). Trong công việc dịch và audit, chỉ đọc trực tiếp phần tham chiếu liên quan khi lệnh tra cứu gặp lỗi hoặc thiếu dữ liệu. Có thể đọc hướng dẫn diễn đạt (`expression-guide.md`), sổ tay công cụ, schema và rubric để thực hiện quy trình. Công việc bảo trì quy trình được kiểm tra mã và tài liệu liên quan.
- Bàn giao bằng liên kết đến bản dịch và đến audit hoặc Studio khi khả dụng. Báo kết quả kiểm định, các mục còn thiếu và lý do nếu phải tra tài liệu trực tiếp. Giữ nguyên văn chương và danh sách đề xuất đầy đủ trong các file tương ứng.
