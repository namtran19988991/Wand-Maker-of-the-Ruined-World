---
name: novel-translator
description: Quy trình dịch thuật và biên tập tiểu thuyết chuyên nghiệp (5-Pass Pipeline), bảo đảm giọng văn tự nhiên như người dịch, triệt tiêu văn phong AI, khớp bản gốc tối đa và tự động cập nhật danh xưng mới.
---

# Quy Trình Dịch Thuật Tiểu Thuyết Chuyên Nghiệp (Novel Translator Workflow)

Mỗi khi người dùng gửi một chương truyện yêu cầu dịch hoặc dùng lệnh dịch thuật, hãy tuân thủ nghiêm ngặt **Quy trình 5 Pha (5-Pass Pipeline)** sau đây:

---

## PHA 1: Tra Cứu, Khóa Ngữ Cảnh & Kích Hoạt Tư Duy (Context, Style & Pre-flight Priming)

1. **Xác định nguồn nguyên tác & Trích xuất ngữ cảnh tự động (Pre-flight Context Matcher):**
   - Xác định số thứ tự chương đang dịch.
   - **Chuẩn bị nguồn nguyên tác (Single Source of Truth):**
     * Nếu file `.agents/resources/[số]_jp.txt` đã có sẵn: Sử dụng trực tiếp làm nguồn dữ liệu.
     * Nếu người dùng dán nguyên tác vào khung Chat: Main Agent dùng công cụ `write_file` **lưu ngay 100% nguyên tác vào file `.agents/resources/[số]_jp.txt`** trước khi tiến hành các bước tiếp theo (tuyệt đối không cắt bớt hay tóm tắt).
   - **Trích xuất ngữ cảnh độc quyền qua Script API (Deterministic Context Matching):**
     Main Agent dùng công cụ `run_command` thực thi script quét đối chiếu chương:
     ```bash
     python -B .agents/skills/novel-translator/scripts/context_matcher.py .agents/resources/[số]_jp.txt
     ```
     Script sẽ tự động quét cơ học 100% câu chữ tiếng Nhật trong chương, so khớp với cơ sở dữ liệu và trả về ngay **Bảng ngữ cảnh tinh gọn cho chương** (gồm chính xác các nhân vật, quan hệ xưng hô và thuật ngữ xuất hiện trong chương). Bảng kết quả này là nguồn dữ liệu chuẩn hóa và đầy đủ 100% để Main Agent sử dụng trực tiếp trong suốt quá trình dịch.
2. **Khóa chính sách phong cách & Cẩm nang biên tập:**
   - Tra cứu chính sách thuật ngữ Hán-Việt, quy tắc xưng hô và biểu cảm tại:
     👉 .agents/references/style-guide.md (Mục 8, 9, 10)
   - Tra cứu cẩm nang bài trừ từ cấm tại:
     👉 .agents/references/anti-ai-guide.md
   - Nếu trong chương xuất hiện thực thể mới chưa có trong từ điển: Tạm ghi nhận để cập nhật ở Pha 5.
3. **Kích hoạt Giao thức Suy nghĩ sâu & Khóa mục tiêu khớp gốc (Deep Thinking Protocol in `<thought>`):**
   - **Quy tắc bất biến (Default 1:1 Fidelity):** Luôn lấy việc bảo toàn chuẩn ngữ nghĩa và nhịp điệu câu của bản gốc làm ưu tiên số 1; chỉ biến tấu khi câu dịch sát nghĩa gây đơ cứng/translationese trong tiếng Việt; tuyệt đối không dùng `human-samples.md` để tô vẽ, phóng tác làm xa rời nguyên tác.
   - **Thực thi Giai đoạn 1 & 2 của Giao thức Suy nghĩ sâu trong `<thought>`:**
     * **Quét động Bảng Điều Hướng & Trích xuất bài mẫu qua Script:** 
       1. Gọi lệnh `python -B .agents/skills/novel-translator/scripts/sample_extractor.py --list` để nhận diện các nhóm bối cảnh trong chương.
       2. Gọi lệnh `python -B .agents/skills/novel-translator/scripts/sample_extractor.py [danh sách số nhóm có trong chương]` để trích xuất trực tiếp 100% nội dung các Mục mẫu tương ứng vào context.
       3. Đưa các cặp câu mẫu chuẩn (JP vs VI) và nguyên lý gọt câu vào `<thought>` để neo giữ kỹ thuật xử lý (chỉ áp dụng khi câu gốc dịch sát bị đơ cứng/dịch máy; nếu câu gốc dịch mộc mạc đã tự nhiên thì bắt buộc giữ nguyên 1:1, cấm biến tấu).
     * **Lập ma trận bẫy dịch máy & Chốt chặn từ cấm:** Rà soát cụ thể các từ/cụm từ tiếng Nhật trong chương có nguy cơ cao bị dịch máy thành Translationese (Bảng 1 `anti-ai-guide.md`), nguy cơ kiếm hiệp/cổ trang (Bảng 2) và 4 điểm mù AI (Mục 5); khóa trước phương án dịch mộc mạc đời thường.

---

## PHA 2: Chuyển Ngữ Chính Xác & Đủ Ý (Accurate Translation với 5-Question Drill)

- **Vận hành tư duy trong `<thought>` (Giai đoạn 3 của Giao thức):** Khi chuyển ngữ các câu thoại, câu độc thoại then chốt hoặc đoạn văn phức tạp, Main Agent tự chất vấn và giải quyết 5 câu hỏi:
  1. *Dung lượng & Khống chế trần từ (Zero-Padding & Length Ceiling):* Câu gốc có bao nhiêu ý? Có bị tự ý chèn thêm thán từ, phó từ mức độ, hay tự giải nghĩa ngầm không có trong gốc không? Độ dài có vượt quá 1.2 lần câu gốc không?
  2. *Chốt chặn Zero-Modification:* Dịch mộc mạc sát nghĩa có tự nhiên không? Nếu đã tự nhiên, cấm biến tấu.
  3. *Văn phong mộc mạc & Ngữ khí đời thường:* Đúng chất đời thường hiện đại chưa? Có dính từ ngữ kiếm hiệp/sách vở không? Có phản ánh đúng tính cách, lứa tuổi và ngữ khí nhân vật theo nguyên tác không?
  4. *Nguyên tắc từ láy & Thành ngữ:* Bản gốc có từ tượng thanh/ngữ khí không? Không có thì cấm tự bịa thêm.
  5. *Mục đích tham khảo human-samples:* Biến tấu này có thực sự cần thiết để giải cứu câu đơ cứng không, hay đang tự ý vẽ thêm? Tuyệt đối không sao chép tiếng lóng quá đà vào lời kể thông thường.
- Chuyển ngữ đầy đủ 100% nội dung, giữ nguyên cấu trúc đoạn văn (cách nhau 1 dòng trống), đúng ngôi kể và tình tiết.
- Tuân thủ nghiêm ngặt quy chuẩn dấu câu và ký tự quy định tại `.agents/rules/01-translation-core.md` (thoại `""`, nội tâm `()`, ba chấm `...`, không có `—` tùy tiện hay ký tự `『』`).

---

## PHA 3: Biên Tập Gọt Giũa Tinh Gọn & Tự Thẩm Định Âm Tính (Polishing & Pre-write Pass)

> [!IMPORTANT]
> Bước then chốt để loại bỏ mùi dịch máy, bảo đảm câu văn thuần Việt tự nhiên mà vẫn giữ trọn vẹn sự mộc mạc của nguyên tác.

- **Tuân thủ nguyên tắc:** Nắm vững 4 trụ cột bài trừ dịch máy tại `.agents/rules/02-anti-ai-style.md`.
- **Rà soát Zero-Padding & Khống chế trần dung lượng:** Cắt bỏ 100% các thán từ đầu/cuối câu, phó từ mức độ tự ý chèn thêm; triệt tiêu các câu văn giải nghĩa ngầm làm dài dòng so với bản gốc.
- **Giữ câu văn gãy gọn, tinh giản:** Triệt tiêu mọi từ ngữ đao to búa lớn hoặc cảm xúc bôi vẽ sến súa.
- **Quy tắc dùng từ láy & khẩu ngữ:** Chỉ sử dụng khẩu ngữ hoặc từ láy khi bản gốc tiếng Nhật thực sự có từ tượng thanh hoặc ngữ khí tương đương; tuyệt đối không tự bịa thêm.
- **Tối ưu hóa cấu trúc:** Ngắt các câu ghép lê thê, biến đổi các liên từ cứng nhắc thành nhịp thở tự nhiên của tiếng Việt mà không làm đứt gãy ý nghĩa của câu gốc.
- **Giai đoạn 4: Tự thẩm định âm tính trước khi ghi file (Pre-write Sanity Pass):** Rà soát nhanh trong `<thought>` danh sách từ cấm và ký tự cấm theo `anti-ai-guide.md` và `01-translation-core.md`, bảo đảm sạch 100% trước khi lưu file thô.

---

## PHA 4: Kiểm Định 2 Tầng (Linter Cơ Học & Subagent Style Auditor)

> [!IMPORTANT]
> Bản dịch bắt buộc phải vượt qua cả 2 tầng kiểm định: **Tầng 1 (Sạch từ cấm cơ học)** và **Tầng 2 (Đối chiếu song ngữ, bắt lỗi lê thê / tô vẽ bằng Subagent Editor)** trước khi hoàn tất.

### Bước 4.1: Kiểm Định Tầng 1 - Negative Linter Script Cơ Học
1. **Ghi file thô:** Dùng công cụ `write_file` lưu bản dịch vào file `[số].md`.
2. **Chạy Linter Script:**
   - Gọi công cụ `run_command` chạy:
     ```bash
     python -B .agents/skills/novel-translator/scripts/linter.py [số].md
     ```
   - Nếu phát hiện lỗi (`FAILED`), AI **bắt buộc** dùng `edit_file` sửa hết toàn bộ các dòng vi phạm rồi chạy lại script cho tới khi đạt `✅ [SUCCESS] 0 lỗi`.

### Bước 4.2: Kiểm Định Tầng 2 - Subagent `novel-editor` (Bilingual Fidelity & Style Auditor)

1. **Chuẩn bị dữ liệu Scene Blocks & Triệu hồi Subagent:**
   - Dùng công cụ `run_command` chạy script căn chỉnh Scene Blocks song ngữ (sử dụng file `[số]_jp.txt` đã chuẩn bị từ Pha 1):
     ```bash
     python -B .agents/skills/novel-translator/scripts/aligner.py .agents/resources/[số]_jp.txt [số].md .agents/resources/[số].aligned.json
     ```
     Script sẽ tự động phân chia toàn bộ chương thành các Scene Blocks song ngữ chi tiết (100% nội dung).
   - Gọi `invoke_subagent` (TypeName: `novel-editor`, Role: `Senior Light Novel Editor` theo quy chuẩn tại `.agents/agents/novel-editor.md`) với Prompt chuẩn hóa bắt buộc:
     ```text
     Bạn là Senior Light Novel Editor (Bilingual Fidelity & Style Auditor).
     Hãy sử dụng kỹ năng `novel-style-audit` để thực hiện kiểm toán đối chiếu song ngữ độc lập cho Chương [số].

      Đường dẫn các file & công cụ:
      - File aligned Scene Blocks (Nguồn dữ liệu song ngữ duy nhất): .agents/resources/[số].aligned.json
      - Cẩm nang kiểm tra từ cấm & văn phong AI: .agents/references/anti-ai-guide.md
      - Script trích xuất bài mẫu người dịch (run_command): python -B .agents/skills/novel-translator/scripts/sample_extractor.py [danh sách nhóm]

      Yêu cầu:
      1. Đọc DUY NHẤT file .agents/resources/[số].aligned.json để đối chiếu song ngữ từng cặp đoạn jp_text và vi_text (file này đã tích hợp đầy đủ 100% nguyên tác và bản dịch kèm số dòng tương ứng).
      2. Kích hoạt tư duy phản biện sâu trong <thought> theo Giao thức 3 bước:
         - Phân luồng bối cảnh động: Chạy script sample_extractor.py để nạp trực tiếp bài mẫu người dịch theo nhóm bối cảnh có trong chương thay vì đọc thủ công file human-samples.md.
         - Phẫu thuật song ngữ 3 câu hỏi (so sánh dung lượng ý gốc vs bản dịch hiện tại vs cách diễn đạt thuần Việt tự nhiên).
         - Tự kiểm duyệt câu đề xuất: Bắt buộc sạch 100% từ cấm trong anti-ai-guide.md (Bảng 1, Bảng 2, Mục 5) và không tô vẽ thêm.
      3. Bắt lỗi nếu bản tiếng Việt diễn đạt quá dài dòng so với bản gốc, sử dụng quá nhiều từ biến tấu, tô vẽ quá đà so với bản gốc hoặc vi phạm từ cấm trong anti-ai-guide.md.
      4. Đề xuất phương án sửa đổi tinh gọn, sát gốc nhất cho từng lỗi phát hiện.
      5. Lưu toàn bộ kết quả vào file .agents/resources/[số].audit.json chuẩn 100% theo schema `skills/novel-style-audit/scripts/report-schema.json` và chạy script `python -B .agents/skills/novel-translator/scripts/linter.py --audit .agents/resources/[số].audit.json` để kiểm định bảo đảm đạt 0 lỗi từ cấm.
      6. Gửi tín hiệu hoàn tất ngắn gọn qua `send_message` cho tôi. Tuyệt đối không in toàn bộ danh sách proposals dài dòng vào tin nhắn.
     ```
     > [!IMPORTANT]
     > **Quy chuẩn cách ly dữ liệu khi gọi Subagent:** Main Agent tuyệt đối KHÔNG đưa thêm đường dẫn hay nhắc đến các file `[số]_jp.txt` và `[số].md` trong Prompt hoặc tin nhắn gửi cho Subagent để tránh gây nhiễu chú ý (attention bias) và xung đột thẩm quyền đọc file của Subagent.
   - **Cơ chế chờ đợi tự động (Reactive Wakeup):** Sau khi phát lệnh `invoke_subagent`, Main Agent **kết thúc lượt gọi tool** để chờ Subagent xử lý trong background. Hệ thống sẽ tự động đánh thức Main Agent khi nhận được tin nhắn hoàn tất từ Subagent; tuyệt đối không tạo vòng lặp kiểm tra trạng thái.
   - Subagent `novel-editor` (sử dụng skill `skills/novel-style-audit`) sẽ đối chiếu từng cặp đoạn tiếng Nhật (`jp_text`) và tiếng Việt (`vi_text`) trong file `.agents/resources/[số].aligned.json`. Subagent sẽ **bắt lỗi nếu bản tiếng Việt diễn đạt quá dài dòng so với bản gốc, sử dụng quá nhiều từ biến tấu, tô vẽ quá đà so với bản gốc hoặc dùng từ cấm trong `anti-ai-guide.md`**, từ đó đề xuất phương án sửa đổi tinh gọn, sát gốc nhất. Subagent lưu file JSON `.agents/resources/[số].audit.json` và gửi tín hiệu hoàn tất ngắn gọn qua `send_message`.

2. **Main Agent Khởi Động Studio Đọc & Biên Tập Trực Quan (Kỹ năng `novel-studio`):**
   > [!CAUTION]
   > **NGHIÊM CẤM TỰ Ý CHỈNH SỬA THEO KẾT QUẢ AUDIT:**
   > Sau khi nhận được tín hiệu và kết quả kiểm toán từ Subagent `novel-editor`, Main Agent **TUYỆT ĐỐI KHÔNG ĐƯỢC TRỰC TIẾP CHỈNH SỬA** file `[số].md` theo danh sách `proposals` trong audit.
   > Quyền quyết định áp dụng, chỉnh sửa hay bỏ qua bất kỳ đề xuất nào **hoàn toàn thuộc về Người Dùng**.
   > Main Agent **CHỈ ĐƯỢC PHÉP** khởi động Studio Đọc & Biên Tập Trực Quan để nạp dữ liệu audit lên Drawer giao diện cho Người Dùng trực tiếp xem xét và quyết định.

   - Kích hoạt kỹ năng `novel-studio` để khởi tạo không gian biên tập cho người dùng:
     * Chạy script sinh giao diện:
       ```bash
       python -B .agents/skills/novel-studio/scripts/generate_reader_editor.py [số] [số].md .agents/resources/[số].audit.json "<artifactDir>/reader_chapter_[số].html" 3006
       ```
     * Khởi chạy Micro Local Server xử lý lưu file trực tiếp và chạy Linter tự động (`IsDaemon: true`):
       ```bash
       python -B .agents/skills/novel-studio/scripts/serve_editor.py [số] --port 3006 --html-path "<artifactDir>/reader_chapter_[số].html"
       ```
   - **Đối chiếu QA Checklist:** Đọc `.agents/skills/novel-translator/checklist.md` và rà soát lần cuối qua 7 tiêu chí trước khi hoàn tất Pha 5.

---

## PHA 5: Báo Cáo Hoàn Tất Trọn Gói & Tự Động Cập Nhật (Export & Dynamic Auto-Record)

1. **Tự động cập nhật dữ liệu mới (Dynamic Auto-Record):**
   - Nếu chương có nhân vật mới phát sinh → Bổ sung vào:
     👉 `.agents/references/characters.md`
   - Nếu có xưng hô tương tác mới → Bổ sung vào:
     👉 `.agents/references/relationships.md`
     *(LƯU Ý BẮT BUỘC: Tuyệt đối không dùng dấu gạch chéo `/` ở cột đại từ đối thoại. Chỉ chọn 1 cách xưng hô cố định duy nhất; các biến thể độc thoại/dẫn chuyện đưa vào cột Ghi chú).*
   - Nếu có thuật ngữ ma pháp/địa danh/tổ chức mới → Bổ sung vào đúng bảng của 1 trong 11 phân mục chuẩn hóa tại:
     👉 `.agents/references/glossary.md` (Mục 1: Chức vị, 2: Hệ thống ma pháp, 3: Câu thần chú & lời niệm, 4: Trượng phép & vũ khí, 5: Ma thạch & khoáng vật, 6: Ma vật & ma thú, 7: Thế lực & tổ chức, 8: Địa danh & kiến trúc, 9: Khoa học kỹ thuật & đời sống, 10: Văn hóa & tiếng lóng, 11: Khác; tuyệt đối không nối bừa vào cuối file).

2. **Báo cáo hoàn tất trọn gói trong cùng một lượt phản hồi:**
   - **Quy tắc No Double-Summary:** Tuyệt đối không in lại toàn bộ danh sách chi tiết các đề xuất dài dòng vào Chat.
   - Main Agent phản hồi trọn gói trong Chat theo cấu trúc chuẩn:
     1. **Câu xác nhận chuẩn:**
        > `"Tôi xác nhận đã tuân thủ đúng theo rules và skills để hoàn tất dịch thuật cho chương # Chương [số]: [Tên chương]"`
     2. **Báo cáo kết quả Linter:** Đính kèm bằng chứng output `✅ [SUCCESS] 0 lỗi!` từ `linter.py` và tóm tắt công việc đã thực hiện theo 7 tiêu chí từ `checklist.md`.
     3. **Báo cáo tóm tắt kiểm toán BTV:** Số lượng đề xuất tinh gọn sát gốc kèm nhận xét tổng quan ngắn từ BTV.
     4. **Link mở Studio Đọc & Biên Tập:**
        > 👉 **Mở trình đọc & sửa trực tiếp:** [http://localhost:3006](http://localhost:3006)  
        > *(Hoặc mở file HTML Artifact: `reader_chapter_[số].html`)*  
        > 💡 *Bạn có thể click trực tiếp vào văn bản để chỉnh sửa tại chỗ, mở danh sách chương ở header để đổi chương, mở bảng gợi ý của BTV ở cạnh phải và bấm `💾 Lưu Vào File [số].md` bất kỳ lúc nào.*
