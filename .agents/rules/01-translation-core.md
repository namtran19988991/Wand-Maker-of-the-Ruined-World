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
  - **Tương đương thành phần ngữ pháp & Sắc thái ngữ khí (Zero-Padding):** Tuyệt đối không tự ý thêm thán từ phóng đại, phó từ tăng mức độ cảm xúc, cặp liên từ nghị luận hoặc lời giải thích ngầm khi không có yếu tố tương đương trong nguyên tác. Tuy nhiên, **không bị tính là từ bồi** đối với: (1) các từ chức năng ngữ pháp bắt buộc của tiếng Việt để giữ rõ quan hệ cú pháp; (2) **tiểu từ tình thái / trợ từ ngữ khí nhẹ** phản ánh trực tiếp sắc thái ẩn trong đuôi câu, trợ từ hoặc giọng điệu nhân vật của nguyên tác; (3) **từ láy từ vựng phổ thông** và **quán dụng ngữ thuần Việt đời thường** mang đúng nghĩa từ điển của từ hoặc cụm từ gốc.
  - **Bảo tồn cấu trúc mệnh đề & phân loại nhịp dấu phẩy (Clause & Pause Mirroring):** Câu gốc có bao nhiêu mệnh đề thì câu dịch giữ nguyên bấy nhiêu mệnh đề, áp dụng phân loại 2 trường hợp khi gặp dấu phẩy ngắt vế: (1) **Bắt buộc giữ dấu phẩy** ở các câu liệt kê song song, miêu tả nối tiếp hoặc hành động gấp gáp; (2) **Được phép dùng tối đa một liên từ nối đơn nhẹ** thay cho dấu phẩy ở vế trình tự, điều kiện ngắn hoặc đối thoại tự nhiên khi việc giữ dấu phẩy khiến câu tiếng Việt bị cộc hay rời rạc — tuyệt đối cấm bồi cặp liên từ nghị luận hoặc lặp liên từ đơn trong cùng một câu.
  - **Không giải nghĩa ngầm (No Implicit Exposition):** Nếu tác giả dùng câu văn ngắn gọn, hàm súc hoặc có ý ngầm, hãy dịch trung thực đúng dung lượng câu chữ đó; tuyệt đối không tự ý diễn giải dài dòng thành câu văn hiển ngôn.
  - **Bảo toàn đầy đủ ngữ nghĩa & thành phần gốc (Zero-Omission — Cấm gọt quá đà):** Tuyệt đối không lược bỏ các từ chức năng, dấu hiệu ngữ pháp có mặt chữ trong nguyên tác hoặc các từ nối bắt buộc của tiếng Việt khiến câu bị nén cụt, ghép từ vô nghĩa hoặc tối nghĩa.
  - **Khoảng neo dung lượng hai đầu (Upper & Lower Reference Band):** Tỷ lệ **số từ tiếng Việt trên số ký tự tiếng Nhật** trong `linter.py --aligned` là **công cụ hậu kiểm đối chiếu**, tuyệt đối không dùng để ép cắt chữ trong lúc đang chuyển ngữ:
    - **Khoảng chuẩn tự nhiên:** Khoảng `0.50 – 0.85`.
    - **Trần trên (`> 0.88`):** Cờ cảnh báo rà soát lỗi bôi chữ / giải nghĩa ngầm (vẫn giữ nguyên nếu câu gốc giàu chữ Hán, thuật ngữ và không chứa từ đệm).
    - **Sàn dưới (`< 0.42` cho câu trần thuật đa thành phần):** Cờ cảnh báo rà soát lỗi tóm gọn thái quá, lược sót sắc thái từ gốc hoặc thiếu từ nối ngữ pháp.
- **Giữ nguyên ngôi kể**: Giữ chính xác ngôi kể (ngôi thứ nhất, ngôi thứ ba, điểm nhìn trần thuật) như bản gốc.
- **Giữ nguyên cấu trúc văn bản**:
  - Giữ nguyên sự phân chia đoạn văn. Các đoạn văn bản cách nhau **một dòng trống**.
  - Các đoạn chuyển cảnh, đổi bối cảnh hoặc dấu ngắt mang ý nghĩa phân cách trong nguyên tác được quy chuẩn hóa bằng: `* * *`
- **Không chèn giải thích/bình luận**: Tuyệt đối không tự ý thêm các lời bình, chú thích của AI hay lời giải thích vào trong mạch truyện.

---

## 2. Quy Chuẩn Dấu Câu & Ký Tự

- **Hội thoại trực tiếp**: Bắt buộc đặt trong dấu ngoặc kép chuẩn `""`. **Tuyệt đối không dùng** dấu ngoặc vuông/ngoặc kép kiểu Nhật (`「」`).
- **Dấu ba chấm**: Chuyển đổi toàn bộ `……` kiểu Nhật thành `...` chuẩn tiếng Việt.
- **Dấu gạch ngang**: **Tuyệt đối không** sử dụng dấu gạch ngang dài (“—”) bừa bãi trong kết quả đầu ra. Hãy ngắt câu tự nhiên hoặc dùng dấu phẩy/chấm lửng phù hợp ngữ pháp tiếng Việt.
- **Suy nghĩ hoặc độc thoại nội tâm**: Bắt buộc đặt trong dấu ngoặc đơn `()` (không lồng dấu ngoặc kép bên trong).
- **Dấu `『』` định danh & Từ tượng thanh**: Tuân thủ nghiêm ngặt cẩm nang tại `.agents/references/style-guide.md`.

---

## 3. Quy Chuẩn Kiểm Định, Lưu Trữ & Báo Cáo Đầu Ra

- **Kiểm định chất lượng 2 tầng bắt buộc:**
  - **Tầng 1 (Cơ học & Trần dung lượng):** Bản dịch bắt buộc phải được quét bằng Linter Script (`python -B .agents/skills/novel-translator/scripts/linter.py [số].md`) và đạt tuyệt đối `0 errors` trước khi được phép bàn giao. Sau khi phân chia Scene Blocks, bắt buộc chạy thêm lệnh kiểm tra song ngữ: `python -B .agents/skills/novel-translator/scripts/linter.py --aligned .agents/resources/[số].aligned.json` để rà soát cảnh báo bôi chữ / vượt trần dung lượng (Length Ceiling) và bảo đảm toàn bộ các khối Scene Blocks sạch 100% từ cấm trước khi chuyển cho Subagent.
  - **Tầng 2 (Nghiệp vụ):** Bắt buộc phải có kết quả đối chiếu song ngữ độc lập từ Subagent `novel-editor` (bắt lỗi diễn đạt lê thê, tô vẽ quá đà, nâng cấp từ vựng hoặc vi phạm từ cấm so với bản gốc).
  - **Quy chuẩn giao tiếp Main Agent ➔ Subagent:** Khi triệu hồi hoặc gửi tin nhắn cho Subagent `novel-editor`, Main Agent **bắt buộc chỉ bàn giao duy nhất file `.agents/resources/[số].aligned.json`** làm nguồn dữ liệu. Tuyệt đối **không nhắc đến, không yêu cầu kiểm tra hoặc cung cấp đường dẫn** của các file `_jp.txt` hay `.md` để bảo đảm Subagent không bị xung đột chỉ thị và không kích hoạt hành vi đọc file trái phép.
  - **Nguyên tắc phân quyền quyết định audit:** Main Agent tuyệt đối **không tự ý trực tiếp sửa đổi** file `[số].md` theo kết quả audit. Việc quyết định áp dụng hay bỏ qua từng đề xuất thuộc toàn quyền của Người Dùng (thao tác trực tiếp trên Web Studio).
  - Đối chiếu toàn diện với bảng kiểm định tại 👉 `.agents/skills/novel-translator/checklist.md`.

- **Quy chuẩn lưu trữ file & Nguồn dữ liệu đầu vào:**
  - **Nguồn nguyên tác đầu vào (Khuyến nghị chuẩn):** Khuyến khích người dùng tạo sẵn file `.agents/resources/[số]_jp.txt` chứa toàn bộ nguyên tác tiếng Nhật. Phương thức này giúp bảo toàn 100% câu chữ bản gốc, tránh tràn context window chat và tối ưu tốc độ xử lý. Nếu người dùng dán vào chat, AI sẽ tự động lưu vào file này.
  - **Thư mục gốc workspace:** Chỉ lưu duy nhất file chương truyện dịch chuẩn theo định dạng số thứ tự: `1.md`, `85.md`, `120.md`...
  - **Thư mục tài nguyên phụ trợ (`.agents/resources/`):** Toàn bộ file trung gian phục vụ dịch và kiểm toán (`[số]_jp.txt`, `[số].preflight.json`, `[số].aligned.json`, `[số].audit.json`) bắt buộc lưu tại đây để giữ thư mục gốc luôn ngăn nắp.
  - Tiêu đề đầu file bắt buộc: `# Chương [số]: [Tên chương]` (chỉ viết hoa đầu câu, tên riêng hoặc danh từ riêng).

- **Nguyên tắc sử dụng công cụ Hộp Đen (Black-Box Tool Execution):**
  - Toàn bộ các script trong `.agents/skills/*/scripts/` là các công cụ hoàn chỉnh, độc lập. Main Agent và Subagent **tuyệt đối không được đọc mã nguồn** các file `.py` này (tránh lãng phí token và phân tán sự chú ý).
  - Tuyệt đối không dùng các lệnh shell tìm kiếm thủ công (như PowerShell `Select-String`, grep) để tra cứu từ cấm.
  - **Quy tắc Ghi File Trước — Kiểm Định Sau (Write-First, Lint-Once):** Main Agent và Subagent ghi hoàn chỉnh nội dung ra file đích (`.preflight.json`, `[số].md`, `.audit.json`) trước, rồi chạy `linter.py` trên file đó để quét toàn bộ một lần; **không gọi `linter.py -t` lặp đi lặp lại cho từng câu/đoạn nháp trước khi ghi file**. Chỉ dùng `-t` khi thật sự cần tra cứu đơn lẻ một cụm từ cá biệt ngoài luồng kiểm định file.
  - **Cơ chế Fallback đọc tài liệu liên quan:** Main Agent và Subagent chỉ được phép mở đọc trực tiếp các tài liệu tham chiếu trong `.agents/references/` khi **không thể thực thi qua script** (script bị lỗi, crash) hoặc khi phát hiện nghi vấn script bị sót thông tin/thực thể trong bối cảnh chương.
  - **Quy định báo cáo phát sinh đọc tài liệu:** Khi có phát sinh việc đọc tài liệu thủ công, trong báo cáo kết quả dịch ở khung Chat, AI **bắt buộc phải báo cáo thêm một mục riêng: "Lý do phải đọc tài liệu thay vì qua script"** (chỉ rõ file nào đã đọc, lý do cụ thể script không đáp ứng được hoặc thông tin bị sót) để người dùng có cơ sở cải tiến script trong tương lai.
  - Mọi cú pháp script, cờ tiện ích và hướng dẫn tra cứu tập trung duy nhất tại 👉 `.agents/references/tooling-guide.md`.

- **Quy chuẩn tra cứu dữ liệu & Quản trị ngữ cảnh (Database & Context Management):**
  - **Cổng truy vấn ngữ cảnh độc quyền (Context Matcher Script API):** Toàn bộ việc trích xuất nhân vật, quan hệ xưng hô, thuật ngữ, bẫy từ cấm thực tế và lưu ý văn phong đặc thù liên quan trực tiếp đến chương bắt buộc thực hiện duy nhất thông qua script:
    `python -B .agents/skills/novel-translator/scripts/context_matcher.py .agents/resources/[số]_jp.txt`
  - **Tính đầy đủ & Sẵn sàng 100% của ngữ cảnh:** Bảng kết quả trả về từ script là nguồn dữ liệu chuẩn hóa, đầy đủ 100% cho chương hiện tại. AI sử dụng trực tiếp bảng ngữ cảnh này trong `<thought>` làm kim chỉ nam xuyên suốt quá trình dịch.
  - **Phân định vai trò dữ liệu lưu trữ (Backend Databases):** Các file trong `.agents/references/` đóng vai trò là cơ sở dữ liệu backend cho script tra cứu ở Pha 1, và chỉ ghi nhận bổ sung thực thể mới ở Pha 5 thông qua `entity_recorder.py`.
  - **Cơ chế tìm kiếm nội dung liên quan từ các chương trước (Cross-Chapter Search):** Khi cần tra cứu tiền lệ, cách chuyển ngữ một cụm từ đặc thù hoặc kiểm tra xưng hô ở các chương trước, AI sử dụng lệnh tìm kiếm CLI giới hạn ngữ cảnh thông qua `entity_recorder.py search` hoặc lệnh tìm kiếm theo từ khóa trong phạm vi hẹp theo hướng dẫn tại `tooling-guide.md`. Tuyệt đối **không mở đọc toàn bộ file chương**.
  - **Cẩm nang phong cách tập trung tại `style-guide.md` & Trích xuất qua `style_extractor.py`:** Văn phong đặc thù của chương được `context_matcher.py` (Mục 5) tự động trích xuất kèm bảng chỉ mục. Khi cần tra cứu chi tiết các mục trong `.agents/references/style-guide.md`, AI chạy lệnh `python -B .agents/skills/novel-translator/scripts/style_extractor.py [số mục]`, tuyệt đối không mở đọc trực tiếp toàn bộ file trừ trường hợp Fallback khi script lỗi.

- **Quy chuẩn phản hồi trong khung Chat (Gọn gàng & Trực quan):**
  - **Tuyệt đối không** dán lại toàn bộ nội dung chương dài hay danh sách đề xuất chi tiết vào khung Chat (No Double-Summary). Mọi nội dung đọc và chỉnh sửa đều thực hiện qua Web Studio.
  - Cấu trúc phản hồi bắt buộc gồm 4 phần (và mục 5 nếu có phát sinh Fallback):
    1. Cú pháp xác nhận chuẩn:
       > `"Tôi xác nhận đã tuân thủ đúng theo rules và skills để hoàn tất dịch thuật cho chương # Chương [số]: [Tên chương]"`
    2. Tóm tắt kết quả Linter cơ học (đạt 0 lỗi) và checklist kiểm định.
    3. Tóm tắt kết quả kiểm toán từ Subagent BTV (tổng số đề xuất tinh gọn sát gốc, nhận xét tổng quan).
    4. Đường link mở Studio Đọc & Biên Tập trực quan:
       > 👉 **Mở trình đọc & sửa trực tiếp:** [http://localhost:3006](http://localhost:3006)  
       > *(Hoặc mở file HTML Artifact: `reader_chapter_[số].html`)*
    5. **Báo cáo lý do đọc tài liệu thủ công (NẾU CÓ PHÁT SINH):** Nêu rõ tên file đã đọc và lý do script không đáp ứng được (theo cơ chế Fallback).
