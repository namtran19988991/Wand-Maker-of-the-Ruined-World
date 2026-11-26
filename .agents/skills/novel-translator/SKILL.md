---
name: novel-translator
description: Quy trình dịch thuật và biên tập tiểu thuyết chuyên nghiệp (5-Pass Pipeline), bảo đảm giọng văn tự nhiên như người dịch, triệt tiêu văn phong AI, khớp bản gốc tối đa và tự động cập nhật danh xưng mới.
---

# Quy Trình Dịch Thuật Tiểu Thuyết Chuyên Nghiệp (Novel Translator Workflow)

Quy trình dịch thuật và biên tập chuẩn gồm **5 Pha khép kín**, bảo đảm tính trung thực tuyệt đối với nguyên tác, giọng văn tự nhiên thuần Việt, triệt tiêu văn phong AI và tự động hóa tối đa việc quản trị dữ liệu.

Mỗi khi người dùng gửi một chương truyện yêu cầu dịch hoặc đưa link/tên chương, Main Agent bắt buộc tuân thủ nghiêm ngặt 5 pha dưới đây:

---

## PHA 1: Tra Cứu Ngữ Cảnh, Tạo Bản Nghĩa Đen `.literal.md` & Copy Cơ Học Sang `[số].md`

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
     Script sẽ tự động quét cơ học 100% câu chữ tiếng Nhật trong chương, so khớp với cơ sở dữ liệu và trả về ngay **Bảng ngữ cảnh tinh gọn cho chương**:
     - Mục 1: Danh sách nhân vật xuất hiện trong chương kèm vai trò.
     - Mục 2: Ma trận xưng hô tương tác chuẩn xác giữa các nhân vật.
     - Mục 3: Thuật ngữ liên quan trực tiếp đến chương.
     - Mục 4: Bẫy dịch máy & Nâng cấp từ vựng thực tế trong chương kèm lý do & sắc thái cốt lõi (dùng để nạp vào Preflight Gate).
     - Mục 5: Quy chuẩn văn phong đặc thù & Bảng chỉ mục cẩm nang (tự động nhận diện cảnh báo văn phong thực tế và cung cấp Bảng chỉ mục 10 quy chuẩn của `style-guide.md` kèm hướng dẫn tra cứu qua `style_extractor.py`).

2. **Khóa chính sách phong cách & Cẩm nang biên tập:**
   - Cẩm nang phong cách đặc thù đã được tích hợp tự động vào Mục 5 của `context_matcher.py` kèm Bảng chỉ mục 10 quy chuẩn. Khi cần tra cứu chi tiết bất kỳ mục nào (như Mục 8 Diction Policy, Mục 10 Tên nhân vật, Mục 9 Kính ngữ, Mục 3 Lời dẫn chuyện), AI chạy ngay lệnh CLI:
     `python -B .agents/skills/novel-translator/scripts/style_extractor.py [số mục]` (ví dụ: `style_extractor.py 8 10`) thay vì mở đọc toàn bộ file `style-guide.md` 150 dòng.
   - Danh sách bẫy từ cấm thực tế trong chương đã được `context_matcher.py` trích xuất tự động tại Mục 4 (từ cơ sở dữ liệu `.agents/references/anti-ai-guide.md`). Khi kiểm định bản dịch hoặc preflight, bắt buộc tuân thủ nguyên tắc **Literal-First, Ghi File Trước — Kiểm Định Sau**: xuất bản nghĩa đen 1:1 ra `.literal.md`, copy sang `[số].md`, chạy `aligner.py` & `linter.py --aligned` trước khi lập `.preflight.json`, rồi chỉ dùng `edit_file` sửa các điểm cần sửa trên `[số].md` và chạy `linter.py` một lần; tuyệt đối không gọi `linter.py -t` lẻ tẻ lặp đi lặp lại.
   - **Cơ chế Fallback đọc tài liệu liên quan:** Chỉ mở đọc trực tiếp các tài liệu tham chiếu (`style-guide.md`, `anti-ai-guide.md`, `relationships.md`, `characters.md`, `glossary.md`) khi **không thể thực thi qua script** (script lỗi/crash) hoặc khi phát hiện nghi vấn script bị sót thông tin/thực thể trong bối cảnh chương. Khi có phát sinh đọc tài liệu, bắt buộc phải báo cáo lý do ở Báo cáo hoàn tất (Pha 5).
   - **Cơ chế tìm kiếm nội dung liên quan từ các chương trước (Cross-Chapter Search):** Khi cần tra cứu tiền lệ, cách chuyển ngữ một cụm từ đặc thù hoặc kiểm tra xưng hô ở các chương trước, AI **được phép sử dụng lệnh tìm kiếm CLI** (ví dụ: `python -B .agents/skills/novel-translator/scripts/entity_recorder.py search "<từ khóa>"` hoặc lệnh shell tìm kiếm có giới hạn ngữ cảnh như `Select-String -Path "[0-9]*.md" -Pattern "<từ khóa>" -Context 1,1`). Tuyệt đối **không mở đọc toàn bộ file chương** (tránh tràn context window và lãng phí token).
   - Nếu trong chương xuất hiện thực thể mới chưa có trong từ điển: Tạm ghi nhận để cập nhật tự động ở Pha 5 bằng `entity_recorder.py`.

3. **Xuất Bản Dịch Nghĩa Đen Tuyệt Đối (`.agents/resources/[số].literal.md`) & Copy Cơ Học Sang `[số].md`:**
   - Gọi `sample_extractor.py -l` và ưu tiên `sample_extractor.py [nhóm] --syntax` (hoặc `-s ... --syntax`) để chỉ nạp phần phân tích kỹ thuật gọt câu, tiết kiệm token và tránh nhiễm mẫu (chỉ áp dụng khi câu 1:1 thực sự bị lỗi; cấm tô vẽ hay sao chép từ lóng/biểu cảm cá biệt).
   - Dùng `write_file` xuất toàn bộ chương theo chuẩn **Nghĩa đen 1:1 tuyệt đối** vào `.agents/resources/[số].literal.md`:
     * Dịch sát từng từ, giữ nguyên 100% số đoạn, số câu, số lượng mệnh đề và trật tự câu gốc (không đảo câu, không thêm từ nối, không tô vẽ, không dùng từ láy nếu gốc không có `オノマトペ`).
     * Chỉ áp dụng đúng **tên riêng, thuật ngữ và bảng xưng hô chuẩn** từ `context_matcher.py`, quy chuẩn dấu câu (`""`, `()`, `...`, bỏ `『』` không định danh, chuyển cảnh `* * *`) và tiêu đề chuẩn `# Chương [số]: [Tên chương]`.
   - Copy cơ học bản nghĩa đen sang `[số].md` (0 token):
     ```powershell
     Copy-Item .agents/resources/[số].literal.md [số].md -Force
     ```

---

## PHA 2: Căn Chỉnh Song Ngữ Literal, Đối Chiếu Thinking & Xác Thực Cổng Tiền Kiểm (`.preflight.json`)

1. **Tạo file song ngữ `JP – Literal` và quét Radar cơ học:**
   Chạy `aligner.py` và `linter.py --aligned` ngay trên bản copy literal vừa tạo:
   ```powershell
   python -B .agents/skills/novel-translator/scripts/aligner.py .agents/resources/[số]_jp.txt [số].md .agents/resources/[số].literal.aligned.json
   python -B .agents/skills/novel-translator/scripts/linter.py --aligned .agents/resources/[số].literal.aligned.json
   ```
   - `aligner.py` ghép từng cặp `jp_text – vi_text` (literal) cạnh nhau theo từng Scene Block vào **1 file duy nhất** (`.literal.aligned.json`) và cảnh báo ngay nếu bị lệch số đoạn.
   - `linter.py --aligned` chỉ điểm toàn bộ từ cấm, lỗi định dạng và các đoạn vượt trần dung lượng ngay trên bản literal.

2. **Đọc 1 File Song Ngữ & Khóa Cổng Tiền Kiểm Tư Duy (`.agents/resources/[số].preflight.json`):**
   - Trong `<thought>`, Main Agent **chỉ đọc duy nhất `.agents/resources/[số].literal.aligned.json`** để đối chiếu trực diện từng Scene Block (`jp_text` ngay trên `vi_text`), tránh hoàn toàn rủi ro lệch dòng giữa 2 file rời.
   - Lập `.agents/resources/[số].preflight.json` tuân thủ schema `.agents/skills/novel-translator/scripts/preflight-schema.json` làm **cổng neo chuẩn tư duy** theo 3 cấp độ dung lượng chương:
     * **Chương ngắn (< 2.500 ký tự JP):** Tối thiểu 1–3 bẫy từ cấm thực tế, 2 `syntactic_rhythm_locks` và 2 `key_sentences_drill`.
     * **Chương tiêu chuẩn (2.500 – 5.000 ký tự JP):** Tối thiểu 3–5 bẫy từ cấm thực tế, 4 `syntactic_rhythm_locks` và 3 `key_sentences_drill`.
     * **Chương dài (> 5.000 ký tự JP):** Tối thiểu 5–7 bẫy từ cấm thực tế, 6 `syntactic_rhythm_locks` và 3 `key_sentences_drill`.
     * Trong `syntactic_rhythm_locks`: bắt buộc có ít nhất 1 `clause_parity_lock`; các `special_structure_exception` (theo Mục 11) chỉ khai báo khi chương thực tế có ngoại lệ.
     * Danh sách bẫy phải khớp các bẫy thực tế từ `context_matcher.py` (Mục 4).
     * Mỗi `key_sentences_drill` lấy `[Bản Nghĩa Đen]` trong `.literal.aligned.json` làm mỏ neo đối chiếu qua 5 Câu Hỏi Kiểm Toán để chốt `locked_vietnamese` (nếu bản literal đã đúng ngữ pháp và rõ nghĩa thì bắt buộc giữ nguyên làm `locked_vietnamese`; bổ sung `reference` khi tham khảo `style-guide.md` / `human-samples.md`).
   - **Chốt chặn tiền kiểm cơ học (Prerequisite Gate):**
     ```bash
     python -B .agents/skills/novel-translator/scripts/preflight_validator.py .agents/resources/[số].preflight.json
     ```
     Chỉ khi validator trả về `[SUCCESS] 0 lỗi!` thì Main Agent mới được phép bước vào Pha 3.

---

## PHA 3: Chỉnh Sửa Có Chủ Đích Bằng `edit_file` & Cắt Gọt Phép Trừ (Targeted Edit Pass)

> [!IMPORTANT]
> **PHA CỦA CHỈNH SỬA CÓ CHỦ ĐÍCH (TARGETED `edit_file` ONLY — KHÔNG VIẾT LẠI TOÀN FILE):**
> Tuyệt đối không dùng `write_file` viết lại toàn bộ `[số].md`. Các câu trong `.literal.md` đã đúng ngữ pháp, đủ nội dung và ngắn gọn bắt buộc phải được **giữ nguyên cơ học 100%**.

- **Nguyên tắc sửa trực tiếp lên `[số].md` (Cách A):**
  1. Đọc rà từng Scene Block trong `.agents/resources/[số].literal.aligned.json` trong `<thought>`, vận dụng Phễu 5 Câu Hỏi Kiểm Toán tại `.agents/rules/02-anti-ai-style.md`.
  2. Chỉ dùng `edit_file` sửa trực tiếp vào `[số].md` (lấy trực tiếp `vi_text` từ `.literal.aligned.json` làm `Target`, tuyệt đối không `read_file` lại toàn bộ `[số].md`) cho **tất cả các câu thực sự cần sửa**, gồm 3 nhóm:
     - **Nhóm 1 (Đã khóa trong preflight):** Áp dụng nguyên văn các câu `locked_vietnamese` từ `.agents/resources/[số].preflight.json` (nếu có thay đổi so với bản literal).
     - **Nhóm 2 (Vi phạm cơ học):** Sửa triệt để mọi câu bị `linter.py --aligned` cảnh báo từ cấm, lỗi dấu câu hoặc vượt trần dung lượng (`Length Ceiling > 0.88`).
     - **Nhóm 3 (Lỗi word-by-word ngoài preflight):** Sửa các câu ngoài `.preflight.json` nếu đối chiếu cặp `JP – Literal` thấy rõ đang sai ngữ pháp tiếng Việt, tối nghĩa, lặp từ vụng về hoặc khô cứng theo chuẩn `style-guide.md` Mục 11 & `human-samples.md` (Mục 17, 18, 19) — luôn bảo toàn 100% ý gốc, không tô vẽ.
  3. **Kiểm soát Phép Trừ & Mạch đoạn:**
     - Xóa 100% thán từ/phó từ/liên từ bồi thừa, hạ cấp từ Hán-Việt bóng bẩy về đời thường, xóa từ láy tự bịa khi JP không có `オノマトペ`.
     - Kiểm tra lại cụm 3–5 đoạn quanh mỗi vị trí vừa `edit_file` để bảo đảm liền mạch tự nhiên; mọi câu literal đã đạt chuẩn 1:1 còn lại **tuyệt đối không đụng vào**.
     - Không gọi `linter.py -t` lặp đi lặp lại trước khi hoàn tất sửa; sửa xong toàn bộ mới chạy `linter.py [số].md` ở Pha 4.

---

## PHA 4: Kiểm Định Cơ Học Hai Bước & Đối Chiếu Song Ngữ Độc Lập (QA & Bilingual Audit)

1. **Kiểm tra tự động cơ học bằng Linter trên toàn file (Negative Linter Pass):**
   - Sau khi đã ghi file `[số].md`, Main Agent chạy **1 lệnh duy nhất** để quét toàn bộ file:
     ```bash
     python -B .agents/skills/novel-translator/scripts/linter.py [số].md
     ```
   - **Chế tài xử lý vi phạm:** Nếu Linter báo lỗi (`❌ [FAILED] Phát hiện vi phạm`), Main Agent dùng công cụ `edit_file` sửa triệt để các vị trí vi phạm trong `[số].md` và chạy lại Linter cho đến khi đạt `✅ [SUCCESS] 0 lỗi!`.

2. **Căn chỉnh song ngữ Scene Blocks & Khởi chạy Subagent BTV:**
   - **Phân chia khối dữ liệu song ngữ tự động:** Chạy script căn chỉnh:
     ```bash
     python -B .agents/skills/novel-translator/scripts/aligner.py .agents/resources/[số]_jp.txt [số].md
     ```
     Script sẽ tạo file `.agents/resources/[số].aligned.json` chứa từng cặp Scene Block song ngữ (`jp_text`, `vi_text`).

   - **Chạy kiểm định song ngữ và trần dung lượng (Bắt buộc trước khi gọi Subagent):**
     ```bash
     python -B .agents/skills/novel-translator/scripts/linter.py --aligned .agents/resources/[số].aligned.json
     ```
     Nếu phát hiện từ cấm sót lại hoặc các block vượt trần dung lượng (`Length Ceiling > 0.88`) do bôi chữ, Main Agent dùng `edit_file` cắt gọt lại trong `[số].md`, sau đó chạy lại `aligner.py` và `linter.py --aligned` cho tới khi sạch lỗi.

   - Gọi `invoke_subagent` (TypeName: `novel-editor`, Role: `Senior Light Novel Editor` theo quy chuẩn tại `.agents/agents/novel-editor.md`) với Prompt chuẩn hóa bắt buộc:
     ```text
     Thực hiện kiểm toán đối chiếu song ngữ độc lập cho Chương [số].

     - Dữ liệu song ngữ đầu vào (nguồn duy nhất): .agents/resources/[số].aligned.json
     - File ghi nhận kết quả kiểm toán: .agents/resources/[số].audit.json

     Hãy vận hành đúng theo kỹ năng `novel-style-audit`, tuân thủ nguyên tắc Phép Trừ (Subtractive Rule) và chốt chặn "No False-Positive Edits", ghi toàn bộ đề xuất ra file .audit.json trước rồi mới chạy 1 lệnh `linter.py --audit` để kiểm tra đạt 0 lỗi Linter và gửi tín hiệu ngắn hoàn tất qua send_message.
     ```

     > [!IMPORTANT]
     > **Quy chuẩn cách ly dữ liệu khi gọi Subagent:** Main Agent tuyệt đối KHÔNG đưa thêm đường dẫn hay nhắc đến các file `[số]_jp.txt` và `[số].md` trong Prompt hoặc tin nhắn gửi cho Subagent để tránh gây nhiễu chú ý (attention bias) và xung đột thẩm quyền đọc file của Subagent.

   - **Cơ chế chờ đợi tự động (Reactive Wakeup):** Sau khi phát lệnh `invoke_subagent`, Main Agent **kết thúc lượt gọi tool** để chờ Subagent xử lý trong background. Hệ thống sẽ tự động đánh thức Main Agent khi nhận được tin nhắn hoàn tất từ Subagent; tuyệt đối không tạo vòng lặp kiểm tra trạng thái.

3. **Main Agent Khởi Động Studio Đọc & Biên Tập Trực Quan (Kỹ năng `novel-studio`):**
   > [!CAUTION]
   > **NGHIÊM CẤM TỰ Ý CHỈNH SỬA THEO KẾT QUẢ AUDIT:**
   > Sau khi nhận được tín hiệu và kết quả kiểm toán từ Subagent `novel-editor`, Main Agent **TUYỆT ĐỐI KHÔNG ĐƯỢC TRỰC TIẾP CHỈNH SỬA** file `[số].md` theo danh sách `proposals` trong audit. Quyền quyết định áp dụng, chỉnh sửa hay bỏ qua bất kỳ đề xuất nào **hoàn toàn thuộc về Người Dùng**.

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

1. **Tự động cập nhật dữ liệu mới qua Script CLI (Dynamic Auto-Record):**
   Tuyệt đối **không mở file markdown 600 dòng để đọc và chèn thủ công**. Main Agent bắt buộc sử dụng script `entity_recorder.py` để ghi nhận thực thể mới tự động và an toàn:
   - **Tra cứu nhanh thực thể (trên cả 3 database characters, relationships, glossary):**
     ```bash
     python -B .agents/skills/novel-translator/scripts/entity_recorder.py search "<từ khóa JP hoặc VI>"
     ```
   - **Thêm nhân vật mới:**
     ```bash
     python -B .agents/skills/novel-translator/scripts/entity_recorder.py character "<tên JP>" "<tên VI>" "<vai trò/đặc điểm>"
     ```
   - **Thêm quan hệ xưng hô mới (tự động khóa cấm dùng dấu gạch chéo `/`):**
     ```bash
     python -B .agents/skills/novel-translator/scripts/entity_recorder.py relationship "<A>" "<B>" "<A xưng>" "<A gọi B>" "<ghi chú>"
     ```
   - **Xem danh sách 11 phân mục của glossary:**
     ```bash
     python -B .agents/skills/novel-translator/scripts/entity_recorder.py glossary -l
     ```
   - **Thêm thuật ngữ hoặc câu thần chú mới vào đúng 1 trong 11 phân mục của glossary:**
     *(LƯU Ý: Mọi câu niệm chú, thần chú ma pháp cổ đại BẮT BUỘC lưu vào Mục 3: `## 3. Câu Thần Chú & Lời Niệm (Spells & Chants)`)*
     ```bash
     python -B .agents/skills/novel-translator/scripts/entity_recorder.py glossary --cat <1-11> --jp "<thuật ngữ/câu chú JP>" --vi "<dịch chuẩn VI>" --type "<phân loại>" --desc "<mô tả/ngữ cảnh>"
     ```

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
     5. **Báo cáo lý do đọc tài liệu thủ công (NẾU CÓ PHÁT SINH):** Nêu rõ tên file đã đọc và lý do script không đáp ứng được (theo cơ chế Fallback để người dùng nắm bắt và cải tiến script trong tương lai).

        > 🧹 *Khi cần dừng máy chủ Studio hoặc giải phóng cổng mạng 3006: `python -B .agents/skills/novel-studio/scripts/stop_editor.py 3006`.*
