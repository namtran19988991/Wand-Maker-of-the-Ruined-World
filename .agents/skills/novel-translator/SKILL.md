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
     Script sẽ tự động quét cơ học 100% câu chữ tiếng Nhật trong chương, so khớp với cơ sở dữ liệu và trả về ngay **Bảng ngữ cảnh tinh gọn cho chương**:
     - Mục 1: Danh sách nhân vật xuất hiện trong chương kèm vai trò.
     - Mục 2: Ma trận xưng hô tương tác chuẩn xác giữa các nhân vật.
     - Mục 3: Thuật ngữ liên quan trực tiếp đến chương.
     - Mục 4: Bẫy dịch máy & Nâng cấp từ vựng thực tế trong chương kèm lý do & sắc thái cốt lõi (dùng để nạp vào Preflight Gate).
     - Mục 5: Lưu ý quy chuẩn văn phong đặc thù của chương (tự động phát hiện niệm chú ma pháp Mục 7, nói ngọng Mục 1, dấu 『』 Mục 5, ALL CAPS Mục 2). Main Agent đọc và áp dụng trực tiếp từ bảng kết quả này vào `<thought>`, không cần mở đọc thủ công file `style-guide.md` 150 dòng.

2. **Khóa chính sách phong cách & Cẩm nang biên tập:**
   - Cẩm nang phong cách đặc thù đã được tích hợp tự động vào Mục 5 của `context_matcher.py`.
   - Danh sách bẫy từ cấm thực tế trong chương đã được `context_matcher.py` trích xuất tự động tại Mục 4 (từ cơ sở dữ liệu `.agents/references/anti-ai-guide.md`). Khi cần kiểm tra nhanh một từ/cụm từ bất kỳ, dùng lệnh CLI `python -B .agents/skills/novel-translator/scripts/linter.py -t "<cụm từ>"` (tuyệt đối không mở đọc trực tiếp file `anti-ai-guide.md`).
   - **Cơ chế Fallback đọc tài liệu liên quan:** Chỉ mở đọc trực tiếp các tài liệu tham chiếu (`style-guide.md`, `anti-ai-guide.md`, `relationships.md`, `characters.md`, `glossary.md`) khi **không thể thực thi qua script** (script lỗi/crash) hoặc khi phát hiện nghi vấn script bị sót thông tin/thực thể trong bối cảnh chương. Khi có phát sinh đọc tài liệu, bắt buộc phải báo cáo lý do ở Báo cáo hoàn tất (Pha 5).
   - Nếu trong chương xuất hiện thực thể mới chưa có trong từ điển: Tạm ghi nhận để cập nhật tự động ở Pha 5 bằng `entity_recorder.py`.

3. **Kích hoạt Giao thức Suy nghĩ sâu & Khóa mục tiêu khớp gốc (Deep Thinking Protocol in `<thought>`):**
   - **Quy tắc bất biến (Default 1:1 Fidelity):** Luôn lấy việc bảo toàn chuẩn ngữ nghĩa và nhịp điệu câu của bản gốc làm ưu tiên số 1; chỉ biến tấu khi câu dịch sát nghĩa gây đơ cứng/translationese trong tiếng Việt; tuyệt đối không dùng `human-samples.md` để tô vẽ, phóng tác làm xa rời nguyên tác.
   - **Thực thi Giai đoạn 1 & 2 của Giao thức Suy nghĩ sâu trong `<thought>`:**
     * **Quét động Bảng Điều Hướng & Trích xuất bài mẫu qua Script:** 
        1. Gọi lệnh `python -B .agents/skills/novel-translator/scripts/sample_extractor.py -l` (hoặc `--list`) để nhận diện các nhóm bối cảnh trong chương.
        2. Gọi lệnh `python -B .agents/skills/novel-translator/scripts/sample_extractor.py [danh sách số nhóm]` (hoặc dùng cờ `-s` để nạp đích danh mục bài mẫu, ví dụ: `-s 1 12`) để trích xuất trực tiếp bài mẫu tương ứng vào context.
        3. **Khóa mục đích tham khảo `human-samples.md` (Syntax & Diction Anchoring):**
           - *Kỹ thuật được học:* Thoát bẫy dịch từng chữ đơ cứng, chọn từ ngữ đời thường mộc mạc và đảo trật tự vế câu cho thuận tiếng Việt.
           - *Chốt chặn Zero-Modification:* Nếu câu gốc dịch sát nghĩa 1:1 đã đúng ngữ pháp, tự nhiên và dễ hiểu -> **BẮT BUỘC GIỮ NGUYÊN 1:1, CẤM BIẾN TẤU**.
           - *Chốt chặn cách ly biểu cảm:* Tuyệt đối không sao chép các từ lóng cá biệt hay biểu cảm bột phát từ bài mẫu áp vào các câu trần thuật hoặc nhân vật khác khi nguyên tác không có yếu tố tương đương.
     * **Lập ma trận bẫy dịch máy & Chốt chặn từ cấm:** Dựa vào Mục 4 của `context_matcher.py`, liệt kê các từ/cụm từ tiếng Nhật trong chương có nguy cơ dính Translationese (Bảng 1), Kiếm hiệp/Cổ trang (Bảng 2) và Nâng cấp từ vựng (Bảng 3); khóa trước phương án dịch mộc mạc đời thường.

4. **Tạo Cổng Tiền Kiểm Tư Duy Bắt Buộc (`.agents/resources/[số].preflight.json`) & Chạy Script Thẩm Định (Prerequisite Gate):**
   - Để ngăn ngừa tuyệt đối việc bỏ sót hoặc làm lướt Giao thức Suy nghĩ sâu, Main Agent **bắt buộc phải xuất ra file `.agents/resources/[số].preflight.json`** tuân thủ schema `.agents/skills/novel-translator/scripts/preflight-schema.json`.
   - File này ghi nhận cụ thể theo 3 cấp độ dung lượng chương:
     * **Chương ngắn (< 2.500 ký tự JP):** Tối thiểu 1–3 bẫy từ cấm thực tế và 2 câu phẫu thuật 5-Question Drill.
     * **Chương tiêu chuẩn (2.500 – 5.000 ký tự JP):** Tối thiểu 3–5 bẫy từ cấm thực tế và 3 câu phẫu thuật 5-Question Drill.
     * **Chương dài (> 5.000 ký tự JP):** Tối thiểu 5–7 bẫy từ cấm thực tế và 3 câu phẫu thuật 5-Question Drill.
     * Danh sách bẫy bắt buộc phải khớp với các bẫy thực tế do `context_matcher.py` quét ra (Mục 4), cấm bịa từ ngoài bối cảnh; mỗi bẫy ghi rõ phương án dịch mộc mạc đã khóa (`mandatory_plain_vietnamese`).
     * Mỗi câu phẫu thuật ghi rõ phân tích 5 câu hỏi và câu dịch chốt (`locked_vietnamese`). **Quy tắc bắt buộc cho `locked_vietnamese`:** Phải được dẫn xuất trực tiếp từ `[Bản Thô 1:1]`. Nếu bản dịch thô sát nghĩa 1:1 đã đúng ngữ pháp tiếng Việt thì bắt buộc giữ nguyên làm `locked_vietnamese`; tuyệt đối không đưa câu văn đã qua "nhuận sắc/tô vẽ" vào `preflight.json`.
     * Cam kết tuân thủ trần dung lượng và nguyên tắc không nâng cấp động từ/tính từ.
   - **Chốt chặn tiền kiểm cơ học (Prerequisite Gate):** Gọi lệnh kiểm định:
     ```bash
     python -B .agents/skills/novel-translator/scripts/preflight_validator.py .agents/resources/[số].preflight.json
     ```
     Bắt buộc phải đạt `✅ [SUCCESS] 0 lỗi!` mới được phép bắt đầu Pha 2. Nếu thiếu file này hoặc file chưa đạt chuẩn, `linter.py` ở Pha 4 sẽ tự động khóa cứng (Hard Block) và từ chối nghiệm thu.

---

## PHA 2: Chuyển Ngữ Chính Xác & Đủ Ý (Accurate Translation với 2-Step Funnel)

- **Vận hành tư duy trong `<thought>` (Giai đoạn 3 của Giao thức):** Khi chuyển ngữ các câu thoại, câu độc thoại then chốt hoặc đoạn văn phức tạp, Main Agent **bắt buộc neo giữ bằng cấu trúc 3 dòng**:
  - `[Gốc JP]`: *(Trích câu gốc tiếng Nhật)*
  - `[Bản Thô 1:1]`: *(Dịch sát nghĩa đen từng từ với động từ/tính từ tiếng Việt cơ bản nhất, tuyệt đối chưa thêm bất kỳ từ trang trí hay liên từ nào)*
  - `[Kiểm toán 5 Câu Hỏi & Chốt]`:
    1. *Zero-Modification Check:* Bản Thô 1:1 có đúng ngữ pháp tiếng Việt không? Nếu đã đúng -> **CHỐT LUÔN BẢN THÔ 1:1 LÀM KẾT QUẢ CUỐI CÙNG, DỪNG LẠI NGAY, CẤM SỬA ĐỔI.**
    2. *Zero-Padding & Length Ceiling:* Có bị lén chèn thêm thán từ, phó từ mức độ, từ nối chuyển tiếp hay giải nghĩa ngầm không? Độ dài có vượt quá 1.2 lần câu gốc (`ratio > 0.88`) không? Nếu có -> Xóa ngay từ thừa.
    3. *Chống nâng cấp từ vựng & Triệt tiêu sến súa:* Động từ và tính từ có giữ đúng cấp độ đời thường như Bản Thô 1:1 không, hay vừa bị nâng cấp thành từ Hán-Việt bóng bẩy / văn học cũ / sến súa (tuân thủ Bảng 1, 2, 6)?
    4. *Khóa Từ láy & Thành ngữ:* Trong câu gốc JP có từ tượng thanh (`オノマトペ`) không? Không có -> Xóa sạch từ láy và thành ngữ.
    5. *Kiểm tra lạm dụng human-samples:* Có đang tự ý phóng tác thêm thắt không?

- Chuyển ngữ đầy đủ 100% nội dung, giữ nguyên cấu trúc đoạn văn (cách nhau 1 dòng trống), đúng ngôi kể và tình tiết.
- Tuân thủ nghiêm ngặt quy chuẩn dấu câu và ký tự quy định tại `.agents/rules/01-translation-core.md` (thoại `""`, nội tâm `()`, ba chấm `...`, không có `—` tùy tiện hay ký tự `『』`).

---

## PHA 3: Thanh Lọc Từ Thừa & Tự Thẩm Định Âm Tính (Zero-Padding Strip & Pre-write Pass)

> [!IMPORTANT]
> **NGHIÊM CẤM NHUẬN SẮC (NO POLISHING):** Pha này KHÔNG PHẢI để làm đẹp hay làm mượt câu văn. Mục đích duy nhất của Pha 3 là **đối chiếu lại với bản gốc để cắt bỏ mọi từ ngữ do AI vô tình thêm thắt** trong lúc dịch ở Pha 2.

- **Tuân thủ nguyên tắc:** Áp dụng triệt để Giao thức Bảo toàn nguyên tác tại `.agents/rules/02-anti-ai-style.md`.
- **Phẫu thuật cắt bỏ từ bồi (Zero-Padding Strip):**
  - Quét và xóa 100% các thán từ đầu/cuối câu, các phó từ chỉ mức độ, các liên từ/trạng từ chuyển tiếp hoặc từ đệm cảm xúc (tuân thủ danh mục bài trừ tại Bảng 1 của `anti-ai-guide.md`) nếu câu tiếng Nhật tương ứng không có mặt chữ tương đương.
  - Hạ cấp toàn bộ các động từ/tính từ Hán-Việt bóng bẩy về lại từ đời thường cơ bản nhất tương ứng 1:1 với từ gốc tiếng Nhật (tuân thủ Bảng 3 của `anti-ai-guide.md`).
- **Bảo toàn cấu trúc mệnh đề (Clause Mirroring Check):**
  - Giữ nguyên nhịp ngắt câu của tác giả. Chỉ tách câu khi câu ghép tiếng Nhật quá dài gây sai ngữ pháp tiếng Việt; **tuyệt đối không tự ý thêm từ nối để gộp các câu đơn ngắn của tác giả**.
- **Kiểm soát từ láy & khẩu ngữ:** Rà soát toàn bộ các từ láy xuất hiện trong bản nháp. Nếu câu gốc tiếng Nhật tại vị trí đó không có từ tượng thanh/tượng hình (`オノマトペ`) -> **BẮT BUỘC XÓA TỪ LÁY, đổi về từ đơn**.
- **Kiểm tra nhanh từ cấm trực tiếp (Fast Negative Check):**
  Khi phân vân một từ ngữ hoặc cách diễn đạt có bị cấm hay không, TUYỆT ĐỐI KHÔNG dùng PowerShell grep hay mở đọc file cẩm nang. Hãy chạy ngay lệnh kiểm tra nhanh 0.1s:
  ```bash
  python -B .agents/skills/novel-translator/scripts/linter.py -t "cụm từ hoặc câu văn cần test"
  ```
- **Giai đoạn 4: Tự thẩm định âm tính trước khi ghi file (Pre-write Sanity Pass):** Rà soát nhanh trong `<thought>` đảm bảo không sót ký tự tiếng Nhật, đúng quy chuẩn dấu câu (`""`, `()`, `...`, `* * *`) tại `01-translation-core.md` trước khi gọi `write_file`.

---

## PHA 4: Kiểm Định 2 Tầng (Linter Cơ Học & Subagent Novel-Editor)

> [!IMPORTANT]
> Bản dịch bắt buộc phải vượt qua cả 2 tầng kiểm định: **Tầng 1 (Sạch từ cấm cơ học & kiểm soát trần dung lượng song ngữ)** và **Tầng 2 (Đối chiếu song ngữ, bắt lỗi lê thê / tô vẽ bằng Subagent Editor)** trước khi hoàn tất.

### Bước 4.1: Kiểm Định Tầng 1 - Negative Linter Script Cơ Học & Chốt Chặn Tiền Kiểm

1. **Ghi file thô:** Dùng công cụ `write_file` lưu bản dịch vào file `[số].md`.
2. **Chạy Linter Script (Tự động xác thực Preflight Gate & quét từ cấm):**
   - Gọi công cụ `run_command` chạy:
     ```bash
     python -B .agents/skills/novel-translator/scripts/linter.py [số].md
     ```
   - Script tự động kích hoạt **Hard Gate**: Kiểm tra file `.agents/resources/[số].preflight.json` đã tồn tại và vượt qua kiểm định chưa. Nếu chưa, linter sẽ lập tức báo lỗi `[BLOCKED]` và từ chối nghiệm thu.
   - Quét sạch 100% từ cấm theo Bảng 1, 2 và 6 của `anti-ai-guide.md`.
   - Nếu phát hiện lỗi (`FAILED`), AI **bắt buộc** dùng `edit_file` sửa hết toàn bộ các dòng vi phạm rồi chạy lại script cho tới khi đạt `✅ [SUCCESS] 0 lỗi`.

### Bước 4.2: Kiểm Định Song Ngữ (`--aligned`) & Subagent `novel-editor` (Bilingual Fidelity Auditor)

1. **Chuẩn bị dữ liệu Scene Blocks, Quét trần dung lượng & Triệu hồi Subagent:**
   - Dùng công cụ `run_command` chạy script căn chỉnh Scene Blocks song ngữ (sử dụng file `[số]_jp.txt` đã chuẩn bị từ Pha 1):
     ```bash
     python -B .agents/skills/novel-translator/scripts/aligner.py .agents/resources/[số]_jp.txt [số].md .agents/resources/[số].aligned.json
     ```
     Script sẽ tự động phân chia toàn bộ chương thành các Scene Blocks song ngữ chi tiết (100% nội dung).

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

     Hãy vận hành đúng theo kỹ năng `novel-style-audit`, tuân thủ nguyên tắc Phép Trừ (Subtractive Rule) và chốt chặn "No False-Positive Edits", bảo đảm toàn bộ câu đề xuất đạt 0 lỗi Linter và gửi tín hiệu ngắn hoàn tất qua send_message.
     ```

     > [!IMPORTANT]
     > **Quy chuẩn cách ly dữ liệu khi gọi Subagent:** Main Agent tuyệt đối KHÔNG đưa thêm đường dẫn hay nhắc đến các file `[số]_jp.txt` và `[số].md` trong Prompt hoặc tin nhắn gửi cho Subagent để tránh gây nhiễu chú ý (attention bias) và xung đột thẩm quyền đọc file của Subagent.

   - **Cơ chế chờ đợi tự động (Reactive Wakeup):** Sau khi phát lệnh `invoke_subagent`, Main Agent **kết thúc lượt gọi tool** để chờ Subagent xử lý trong background. Hệ thống sẽ tự động đánh thức Main Agent khi nhận được tin nhắn hoàn tất từ Subagent; tuyệt đối không tạo vòng lặp kiểm tra trạng thái.

2. **Main Agent Khởi Động Studio Đọc & Biên Tập Trực Quan (Kỹ năng `novel-studio`):**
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
   - **Thêm nhân vật mới:**
     ```bash
     python -B .agents/skills/novel-translator/scripts/entity_recorder.py character "<tên JP>" "<tên VI>" "<vai trò/đặc điểm>"
     ```
   - **Thêm quan hệ xưng hô mới (tự động khóa cấm dùng dấu gạch chéo `/`):**
     ```bash
     python -B .agents/skills/novel-translator/scripts/entity_recorder.py relationship "<A>" "<B>" "<A xưng>" "<A gọi B>" "<ghi chú>"
     ```
   - **Thêm thuật ngữ mới vào đúng 1 trong 11 phân mục của glossary:**
     ```bash
     python -B .agents/skills/novel-translator/scripts/entity_recorder.py glossary <số phân mục 1-11> "<thuật ngữ JP>" "<thuật ngữ VI>" "<mô tả>"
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
     5. *(Nếu có)* **Báo cáo Fallback:** Nêu rõ lý do mở đọc tài liệu trực tiếp nếu có phát sinh script lỗi trong quá trình thực thi.
