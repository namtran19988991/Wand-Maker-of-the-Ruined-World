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
     - Mục 5: Quy chuẩn văn phong đặc thù & Bảng chỉ mục cẩm nang (tự động nhận diện cảnh báo văn phong thực tế và cung cấp Bảng chỉ mục 10 quy chuẩn của `style-guide.md` kèm hướng dẫn tra cứu qua `style_extractor.py`).

2. **Khóa chính sách phong cách & Cẩm nang biên tập:**
   - Cẩm nang phong cách đặc thù đã được tích hợp tự động vào Mục 5 của `context_matcher.py` kèm Bảng chỉ mục 10 quy chuẩn. Khi cần tra cứu chi tiết bất kỳ mục nào (như Mục 8 Diction Policy, Mục 10 Tên nhân vật, Mục 9 Kính ngữ, Mục 3 Lời dẫn chuyện), AI chạy ngay lệnh CLI:
     `python -B .agents/skills/novel-translator/scripts/style_extractor.py [số mục]` (ví dụ: `style_extractor.py 8 10`) thay vì mở đọc toàn bộ file `style-guide.md` 150 dòng.
   - Tra cứu cẩm nang bài trừ từ cấm tại:
     👉 .agents/references/anti-ai-guide.md
   - **Cơ chế Fallback đọc tài liệu liên quan:** Chỉ mở đọc trực tiếp các tài liệu tham chiếu (`style-guide.md`, `relationships.md`, `characters.md`, `glossary.md`) khi **không thể thực thi qua script** (script lỗi/crash) hoặc khi phát hiện nghi vấn script bị sót thông tin/thực thể trong bối cảnh chương. Khi có phát sinh đọc tài liệu, bắt buộc phải báo cáo lý do ở Báo cáo hoàn tất (Pha 5).
   - **Cơ chế tìm kiếm nội dung liên quan từ các chương trước (Cross-Chapter Search):** Khi cần tra cứu tiền lệ, cách chuyển ngữ một cụm từ đặc thù hoặc kiểm tra xưng hô ở các chương trước, AI **được phép sử dụng lệnh tìm kiếm CLI** (ví dụ: `python -B .agents/skills/novel-translator/scripts/entity_recorder.py search "<từ khóa>"` hoặc lệnh shell tìm kiếm có giới hạn ngữ cảnh như `Select-String -Path "[0-9]*.md" -Pattern "<từ khóa>" -Context 1,1`). Tuyệt đối **không mở đọc toàn bộ file chương** (tránh tràn context window và lãng phí token).
   - Nếu trong chương xuất hiện thực thể mới chưa có trong từ điển: Tạm ghi nhận để cập nhật tự động ở Pha 5 bằng `entity_recorder.py`.

3. **Kích hoạt Giao thức Suy nghĩ sâu & Khóa mục tiêu khớp gốc (Deep Thinking Protocol in `<thought>`):**
   - **Quy tắc bất biến (Default 1:1 Fidelity):** Luôn lấy việc bảo toàn chuẩn ngữ nghĩa và nhịp điệu câu của bản gốc làm ưu tiên số 1; chỉ biến tấu khi câu dịch sát nghĩa gây đơ cứng/translationese trong tiếng Việt; tuyệt đối không dùng `human-samples.md` để tô vẽ, phóng tác làm xa rời nguyên tác.
   - **Thực thi Giai đoạn 1 & 2 của Giao thức Suy nghĩ sâu trong `<thought>`:**
     * **Quét động Bảng Điều Hướng & Trích xuất bài mẫu qua Script:**
        1. Gọi lệnh `python -B .agents/skills/novel-translator/scripts/sample_extractor.py -l` (hoặc `--list`) để nhận diện các nhóm bối cảnh trong chương.
        2. Gọi lệnh `python -B .agents/skills/novel-translator/scripts/sample_extractor.py [danh sách số nhóm]` (hoặc dùng cờ `-s` để nạp đích danh mục bài mẫu, ví dụ: `-s 1 12`) để trích xuất trực tiếp bài mẫu tương ứng vào context.

       3. Đưa các cặp câu mẫu chuẩn (JP vs VI) và nguyên lý gọt câu vào `<thought>` để neo giữ kỹ thuật xử lý (chỉ áp dụng khi câu gốc dịch sát bị đơ cứng/dịch máy; nếu câu gốc dịch mộc mạc đã tự nhiên thì bắt buộc giữ nguyên 1:1, cấm biến tấu).
     * **Lập ma trận bẫy dịch máy & Chốt chặn từ cấm:** Rà soát cụ thể các từ/cụm từ tiếng Nhật trong chương có nguy cơ cao bị dịch máy thành Translationese (Bảng 1 `anti-ai-guide.md`), nguy cơ kiếm hiệp/cổ trang (Bảng 2), nâng cấp từ vựng (Bảng 6) và 4 điểm mù AI (Mục 5); khóa trước phương án dịch mộc mạc đời thường.

4. **Tạo Cổng Tiền Kiểm Tư Duy Bắt Buộc (`.agents/resources/[số].preflight.json`) & Chạy Script Thẩm Định (Prerequisite Gate):**
   - Để ngăn ngừa tuyệt đối việc bỏ sót hoặc làm lướt Giao thức Suy nghĩ sâu, Main Agent **bắt buộc phải xuất ra file `.agents/resources/[số].preflight.json`** tuân thủ schema `.agents/skills/novel-translator/scripts/preflight-schema.json`.
   - File này ghi nhận cụ thể theo 3 cấp độ dung lượng chương:
     * **Chương ngắn (< 2.500 ký tự JP):** Tối thiểu 1–3 bẫy từ cấm thực tế và 2 câu phẫu thuật 5-Question Drill.
     * **Chương tiêu chuẩn (2.500 – 5.000 ký tự JP):** Tối thiểu 3–5 bẫy từ cấm thực tế và 3 câu phẫu thuật 5-Question Drill.
     * **Chương dài (> 5.000 ký tự JP):** Tối thiểu 5–7 bẫy từ cấm thực tế và 3 câu phẫu thuật 5-Question Drill.
     * Danh sách bẫy bắt buộc phải khớp với các bẫy thực tế do `context_matcher.py` quét ra (Mục 4), cấm bịa từ ngoài bối cảnh; mỗi bẫy ghi rõ phương án dịch mộc mạc đã khóa (`mandatory_plain_vietnamese`).
     * Mỗi câu phẫu thuật ghi rõ phân tích 5 câu hỏi và câu dịch chốt (`locked_vietnamese`).
     * Cam kết tuân thủ trần dung lượng và nguyên tắc không nâng cấp động từ/tính từ.
   - **Chốt chặn tiền kiểm cơ học (Prerequisite Gate):** Gọi lệnh kiểm định:

     ```bash
     python -B .agents/skills/novel-translator/scripts/preflight_validator.py .agents/resources/[số].preflight.json

     ```
     Bắt buộc phải đạt `✅ [SUCCESS] 0 lỗi!` mới được phép bắt đầu Pha 2. Nếu thiếu file này hoặc file chưa đạt chuẩn, `linter.py` ở Pha 4 sẽ tự động khóa cứng (Hard Block) và từ chối nghiệm thu.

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
- **Kiểm tra nhanh từ cấm/câu văn trực tiếp (Fast Negative Check):**

  Khi phân vân một từ ngữ hoặc cách diễn đạt có bị cấm hay không (ví dụ: *"bất giác"*, *"sướng rơn"*, *"cho mà xem"*...), TUYỆT ĐỐI KHÔNG dùng PowerShell grep hay mở đọc file cẩm nang. Hãy chạy ngay lệnh kiểm tra nhanh 0.1s:

  ```bash
  python -B .agents/skills/novel-translator/scripts/linter.py -t "cụm từ hoặc câu văn cần test"

  ```
  Script sẽ quét qua toàn bộ 211 quy tắc và trả về kết quả `[CLEAN]` hoặc `[FAILED]` kèm phương án sửa mộc mạc ngay lập tức.

- **Giai đoạn 4: Tự thẩm định âm tính trước khi ghi file (Pre-write Sanity Pass):** Rà soát nhanh trong `<thought>` danh sách từ cấm và ký tự cấm theo `anti-ai-guide.md` và `01-translation-core.md`, bảo đảm sạch 100% trước khi lưu file thô.

---

## PHA 4: Kiểm Định 2 Tầng (Linter Cơ Học & Subagent Style Auditor)

> [!IMPORTANT]
> Bản dịch bắt buộc phải vượt qua cả 2 tầng kiểm định: **Tầng 1 (Sạch từ cấm cơ học)** và **Tầng 2 (Đối chiếu song ngữ, bắt lỗi lê thê / tô vẽ bằng Subagent Editor)** trước khi hoàn tất.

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

       - File aligned Scene Blocks (Nguồn dữ liệu song ngữ duy nhất): .agents/resources/[số].aligned.json (chứa dữ liệu song ngữ và trường style_nuances)

       - Script Radar tiền kiểm song ngữ (run_command): python -B .agents/skills/novel-translator/scripts/linter.py --aligned .agents/resources/[số].aligned.json

       - Script trích xuất bài mẫu người dịch (run_command): python -B .agents/skills/novel-translator/scripts/sample_extractor.py [danh sách nhóm]

       - Script kiểm định hậu kiểm file audit (run_command): python -B .agents/skills/novel-translator/scripts/linter.py --audit .agents/resources/[số].audit.json

       - Script tra cứu quy chuẩn văn phong (run_command): python -B .agents/skills/novel-translator/scripts/style_extractor.py [danh sách số mục]

       *(LƯU Ý: Tuyệt đối KHÔNG CẦN mở đọc file anti-ai-guide.md 200 dòng vì script Linter đã tích hợp sẵn toàn bộ 211 quy tắc).*

       Yêu cầu:

        1. Chạy ngay Radar tiền kiểm song ngữ `linter.py --aligned` để nhận diện các cảnh báo văn phong đặc thù (style_nuances: niệm chú Mục 7, nói ngọng Mục 1...), các block dính cảnh báo Length Ceiling bôi chữ, và vi phạm từ cấm.

        2. Đọc DUY NHẤT file .agents/resources/[số].aligned.json để đối chiếu song ngữ từng cặp đoạn jp_text và vi_text.

        3. Kích hoạt tư duy phản biện sâu trong <thought> theo Giao thức 3 bước:

           - Quét Radar & Phân luồng bối cảnh động: Chạy sample_extractor.py nạp bài mẫu theo nhóm bối cảnh; tra cứu quy chuẩn văn phong bằng style_extractor.py (Mục 8 Diction, Mục 9 Kính ngữ, Mục 10 Tên nhân vật...) khi cần đối chiếu; nắm vững quy chuẩn style_nuances để audit cú pháp niệm chú/nói ngọng/kính ngữ của Main Agent.

           - Phẫu thuật song ngữ 3 câu hỏi (so sánh dung lượng ý gốc vs bản dịch hiện tại vs cách diễn đạt thuần Việt tự nhiên).

           - Tự kiểm duyệt câu đề xuất: Tinh gọn, sát gốc và chạy linter.py --audit bảo đảm 100% đạt 0 lỗi trước khi bàn giao.

        4. Bắt lỗi nếu bản tiếng Việt diễn đạt quá dài dòng so với bản gốc, sử dụng quá nhiều từ biến tấu, tô vẽ quá đà, làm sai lệch cảm xúc hoặc vi phạm quy chuẩn văn phong đặc thù (style_nuances).

        5. Đề xuất phương án sửa đổi tinh gọn, sát gốc nhất cho từng lỗi phát hiện.

        6. Lưu toàn bộ kết quả vào file .agents/resources/[số].audit.json chuẩn 100% theo schema `skills/novel-style-audit/scripts/report-schema.json` và chạy script `python -B .agents/skills/novel-translator/scripts/linter.py --audit .agents/resources/[số].audit.json` để kiểm định bảo đảm đạt 0 lỗi từ cấm.

        7. Gửi tín hiệu hoàn tất ngắn gọn qua `send_message` cho tôi. Tuyệt đối không in toàn bộ danh sách proposals dài dòng vào tin nhắn.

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
   - **Thêm thuật ngữ mới vào đúng 1 trong 11 phân mục của glossary:**

     ```bash
     python -B .agents/skills/novel-translator/scripts/entity_recorder.py glossary <số phân mục 1-11> "<thuật ngữ JP>" "<thuật ngữ VI>" "<mô tả>"

     ```
     *(Script tự động định vị đúng vị trí bảng, kiểm tra trùng lặp và bảo toàn tính toàn vẹn của cơ sở dữ liệu).*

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
