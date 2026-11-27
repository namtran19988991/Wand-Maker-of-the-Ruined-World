---
name: novel-translator
description: Quy trình dịch thuật và biên tập tiểu thuyết chuyên nghiệp (5-Pass Pipeline), bảo đảm giọng văn tự nhiên như người dịch, triệt tiêu văn phong AI, khớp bản gốc tối đa và tự động cập nhật danh xưng mới.
---

# Quy Trình Dịch Thuật Tiểu Thuyết Chuyên Nghiệp (Novel Translator Workflow)

Quy trình dịch thuật và biên tập chuẩn gồm **5 Pha khép kín**, bảo đảm tính trung thực tuyệt đối với nguyên tác, giọng văn tự nhiên thuần Việt, triệt tiêu văn phong AI và tự động hóa tối đa việc quản trị dữ liệu.

Mỗi khi người dùng gửi một chương truyện yêu cầu dịch hoặc đưa link/tên chương, Main Agent bắt buộc tuân thủ nghiêm ngặt 5 pha dưới đây:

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
   - Cẩm nang phong cách đặc thù đã được tích hợp tự động vào Mục 5 của `context_matcher.py` kèm Bảng chỉ mục quy chuẩn. Khi cần tra cứu chi tiết bất kỳ mục nào, AI chạy ngay lệnh CLI `python -B .agents/skills/novel-translator/scripts/style_extractor.py [danh sách số mục]` thay vì mở đọc toàn bộ file `style-guide.md`.
   - Danh sách bẫy từ cấm thực tế trong chương đã được `context_matcher.py` trích xuất tự động tại Mục 4 (từ cơ sở dữ liệu `.agents/references/anti-ai-guide.md`). Khi kiểm định bản dịch hoặc preflight, bắt buộc tuân thủ nguyên tắc **Ghi File Trước — Kiểm Định Sau**: viết hoàn chỉnh ra file (`.preflight.json`, `[số].md`, `.audit.json`) rồi chạy `linter.py` trên file đó để quét toàn bộ một lần; tuyệt đối không gọi `linter.py -t` lẻ tẻ lặp đi lặp lại trước khi ghi file.
   - **Cơ chế Fallback đọc tài liệu liên quan:** Chỉ mở đọc trực tiếp các tài liệu tham chiếu (`style-guide.md`, `anti-ai-guide.md`, `relationships.md`, `characters.md`, `glossary.md`) khi **không thể thực thi qua script** (script lỗi/crash) hoặc khi phát hiện nghi vấn script bị sót thông tin/thực thể trong bối cảnh chương. Khi có phát sinh đọc tài liệu, bắt buộc phải báo cáo lý do ở Báo cáo hoàn tất (Pha 5).
   - **Cơ chế tìm kiếm nội dung liên quan từ các chương trước (Cross-Chapter Search):** Khi cần tra cứu tiền lệ, cách chuyển ngữ một cụm từ đặc thù hoặc kiểm tra xưng hô ở các chương trước, AI sử dụng lệnh tìm kiếm CLI giới hạn ngữ cảnh (`entity_recorder.py search` hoặc tìm kiếm chuỗi có giới hạn dòng ngữ cảnh theo hướng dẫn tại `tooling-guide.md`). Tuyệt đối **không mở đọc toàn bộ file chương**.
   - Nếu trong chương xuất hiện thực thể mới chưa có trong từ điển: Tạm ghi nhận để cập nhật tự động ở Pha 5 bằng `entity_recorder.py`.

3. **Kích hoạt Giao thức Suy nghĩ sâu & Khóa mục tiêu khớp gốc (Deep Thinking Protocol in `<thought>`):**
   - **Quy tắc bất biến (Default 1:1 Fidelity):** Luôn lấy việc bảo toàn chuẩn ngữ nghĩa và nhịp điệu câu của bản gốc làm ưu tiên số 1; chỉ biến tấu khi câu dịch sát nghĩa gây đơ cứng/translationese trong tiếng Việt; tuyệt đối không dùng `human-samples.md` để tô vẽ, phóng tác làm xa rời nguyên tác.
   - **Thực thi Giai đoạn 1 & 2 của Giao thức Suy nghĩ sâu trong `<thought>`:**
     * **Quét động Bảng Điều Hướng & Trích xuất bài mẫu qua Script:** 
        1. Gọi lệnh `python -B .agents/skills/novel-translator/scripts/sample_extractor.py -l` (hoặc `--list`) để nhận diện các nhóm bối cảnh trong chương.
        2. Ưu tiên gọi lệnh kèm cờ `--syntax` để trích xuất kỹ thuật gọt câu (tiết kiệm ~45% token mẫu và chống nhiễm từ lóng/văn mẫu): `python -B .agents/skills/novel-translator/scripts/sample_extractor.py [danh sách số nhóm liên quan] --syntax` (hoặc dùng `-r` / `-s 1 12 --syntax` cho mục cụ thể; chỉ bỏ `--syntax` khi thật sự cần xem đầy đủ 1–2 đoạn truyện mẫu).
        3. **Khóa mục đích tham khảo `human-samples.md` (Syntax & Diction Anchoring):**
           - *Kỹ thuật được học:* Thoát bẫy dịch từng chữ đơ cứng, chọn từ ngữ đời thường mộc mạc và đảo trật tự vế câu cho thuận tiếng Việt.
           - *Chốt chặn Zero-Modification:* Nếu câu gốc dịch sát nghĩa 1:1 đã đúng ngữ pháp, hợp ngữ cảnh với chủ thể, đọc lên trôi chảy có nhịp điệu tự nhiên và đúng hơi nhân vật -> **BẮT BUỘC GIỮ NGUYÊN 1:1, CẤM BIẾN TẤU**; nếu bản thô đúng ngữ pháp nhưng bị cộc hoặc khô cứng -> chỉ được làm mềm nhịp bằng tiểu từ tình thái hoặc một liên từ nối đơn nhẹ đúng giới hạn, không thêm ý mới.
           - *Chốt chặn cách ly biểu cảm:* Tuyệt đối không sao chép các từ lóng cá biệt hay biểu cảm bột phát từ bài mẫu áp vào các câu trần thuật hoặc nhân vật khác khi nguyên tác không có yếu tố tương đương.
     * **Lập ma trận bẫy dịch máy & Chốt chặn từ cấm:** Dựa vào Mục 4 của `context_matcher.py`, liệt kê các từ/cụm từ tiếng Nhật trong chương có nguy cơ dính Translationese (Bảng 1), Kiếm hiệp/Cổ trang (Bảng 2) và Nâng cấp từ vựng (Bảng 3); khóa trước phương án dịch mộc mạc đời thường.

4. **Tạo Cổng Tiền Kiểm Tư Duy Bắt Buộc (`.agents/resources/[số].preflight.json`) & Chạy Script Thẩm Định (Prerequisite Gate):**
   - Để ngăn ngừa tuyệt đối việc bỏ sót hoặc làm lướt Giao thức Suy nghĩ sâu, Main Agent **bắt buộc phải xuất ra file `.agents/resources/[số].preflight.json`** tuân thủ schema `.agents/skills/novel-translator/scripts/preflight-schema.json`.
   - File này ghi nhận cụ thể theo 3 cấp độ dung lượng chương:
     * **Chương ngắn (< 2.500 ký tự JP):** Tối thiểu 1–3 bẫy từ cấm thực tế, tối thiểu 2 câu khóa nhịp cú pháp (syntactic_rhythm_locks) và 2 câu phẫu thuật 5-Question Drill.
     * **Chương tiêu chuẩn (2.500 – 5.000 ký tự JP):** Tối thiểu 3–5 bẫy từ cấm thực tế, tối thiểu 4 câu khóa nhịp cú pháp (syntactic_rhythm_locks) và 3 câu phẫu thuật 5-Question Drill.
     * **Chương dài (> 5.000 ký tự JP):** Tối thiểu 5–7 bẫy từ cấm thực tế, tối thiểu 6 câu khóa nhịp cú pháp (syntactic_rhythm_locks) và 3 câu phẫu thuật 5-Question Drill.
     * **Quy chuẩn danh mục Khóa Nhịp Cú Pháp (syntactic_rhythm_locks theo ngưỡng 2 - 4 - 6):** Bắt buộc có ít nhất 1 câu clause_parity_lock (khóa nguyên số lượng mệnh đề 1:1, áp dụng phân loại nhịp dấu phẩy 2 trường hợp, cấm tự chèn cặp liên từ nghị luận hoặc lặp liên từ đơn nối câu). Các câu thuộc 3 ngoại lệ (special_structure_exception theo Mục 11) chỉ khai báo khi chương thực tế có xuất hiện; nếu không có ngoại lệ nào, toàn bộ 2 - 4 - 6 câu đều là clause_parity_lock.
     * Danh sách bẫy bắt buộc phải khớp với các bẫy thực tế do `context_matcher.py` quét ra (Mục 4), cấm bịa từ ngoài bối cảnh; mỗi bẫy ghi rõ phương án dịch mộc mạc đã khóa (`mandatory_plain_vietnamese`).
     * **Tiêu chí chọn câu phẫu thuật (`key_sentences_drill`):** Ưu tiên chọn các câu chứa cụm quán dụng ngữ, từ ghép Hán-Nhật, hoặc cụm định ngữ dễ bị nén mất từ nối ngữ pháp. Mỗi câu phẫu thuật ghi rõ phân tích 5 câu hỏi, xác nhận đủ sắc thái gốc & tự nhiên tiếng Việt (`semantic_completeness_check`), và câu dịch chốt (`locked_vietnamese`). **Quy tắc bắt buộc cho `locked_vietnamese`:** Phải được dẫn xuất trực tiếp từ `[Bản Thô 1:1]`, chỉ giữ nguyên làm `locked_vietnamese` khi bản dịch thô vừa đúng nghĩa ngữ cảnh vừa đọc tự nhiên bằng tiếng Việt; nếu ghép chữ tối nghĩa hoặc dính dịch máy thì hiệu chỉnh theo ranh giới biến tấu hợp lệ mà không tô vẽ thêm ý mới.
     * **Quy chuẩn trường `reference`:** Trong cả `syntactic_rhythm_locks` và `key_sentences_drill`, nếu câu văn có tham khảo quy chuẩn từ `style-guide.md` hoặc bài mẫu từ `human-samples.md` (đặc biệt bắt buộc với `special_structure_exception`), phải bổ sung trường `"reference"` ghi rõ số mục và chỉ mục đối chiếu tương tự `audit.json`.
     * Cam kết tuân thủ khoảng neo dung lượng và nguyên tắc không nâng cấp động từ/tính từ.
   - **Chốt chặn tiền kiểm cơ học (Prerequisite Gate):** Gọi lệnh kiểm định:
     ```bash
     python -B .agents/skills/novel-translator/scripts/preflight_validator.py .agents/resources/[số].preflight.json
     ```
     Chỉ khi validator trả về `[SUCCESS] Báo cáo tiền kiểm hợp lệ!`, Main Agent mới được phép bước vào Pha 2.

---

## PHA 2: Chuyển Ngữ Tinh Gọn Sát Gốc 1:1 (Direct Drafting)

1. **Nguyên tắc chuyển ngữ:**
   - Dịch tuần tự từng đoạn, bảo toàn 100% cấu trúc đoạn văn của nguyên tác.
   - Bám sát nhân vật, danh xưng, đại từ đã được khóa ở Pha 1.
   - **Triệt tiêu thói quen tự ý thêm thắt:** Dịch thẳng, mộc mạc theo nghĩa đen trước. Tuyệt đối không thêm trạng từ nhấn mạnh, tính từ tu từ hay từ nối chuyển tiếp nếu tiếng Nhật không có từ loại tương đương.
   - **Thực thi Phễu chuyển ngữ 2 bước trong `<thought>`:**
     Đối với các câu thoại quan trọng, độc thoại và miêu tả chính, viết rõ 3 dòng mỏ neo:
     * `[Gốc JP]`: *(câu tiếng Nhật)*
     * `[Bản Thô 1:1]`: *(dịch thô sát nghĩa từng từ, không thêm thắt)*
     * `[Định vị ngữ cảnh & Kiểm toán & Chốt]`: Quét nhanh 3 tín hiệu khách quan ngay trên câu gốc (mục đích phát ngôn của đoạn/câu, bằng chứng mặt chữ nguyên tác, chủ thể & quan hệ giao tiếp) để định vị đúng tầng từ vựng tương ứng 1:1 — không cố định cứng vài loại ngữ cảnh và tuyệt đối không mượn cớ ngữ cảnh để thêm từ tô vẽ. Sau đó áp dụng 5 câu hỏi kiểm toán để chốt câu cuối cùng: cân bằng 2 chiều (chống nâng cấp bóng bẩy và chống hạ cấp suồng sã quá đà ở ngữ cảnh trung tính/kỹ thuật), chỉ chốt luôn `[Bản Thô 1:1]` khi câu đã **đủ sắc thái gốc, đọc trôi chảy có nhịp điệu tự nhiên đúng hơi nhân vật, hợp ngữ cảnh với chủ thể và sạch vết dịch máy**. Nếu cụm từ bị ghép gượng, khô cộc do thiếu tiểu từ tình thái/từ nối nhẹ hoặc gặp từ đa nghĩa/quán dụng ngữ bị tối nghĩa theo nghĩa đen ➔ chuyển đúng nghĩa cụm từ tương đương hoặc làm mềm nhịp theo đúng giới hạn cho phép mà không thêm ý mới ngoài gốc.
   - **Áp dụng chính xác các câu đã khóa:** Bắt buộc áp dụng nguyên văn các câu `locked_vietnamese` từ `.agents/resources/[số].preflight.json` vào các vị trí tương ứng trong bản dịch.

---

## PHA 3: Rà Soát Độ Đúng & Cắt Từ Bồi (Accuracy & De-padding Check)

> [!IMPORTANT]
> **NGUYÊN TẮC CÂN BẰNG HAI CHIỀU (CHỐNG TÔ VẼ ĐỒNG THỜI CHỐNG GỌT QUÁ ĐÀ & KHÔ CỨNG):**
> Pha này KHÔNG PHẢI là pha "nhuận sắc" hay "ép nén ngắn nhất có thể". Đây là pha **kiểm tra song song hai đầu**: vừa cắt bỏ từ bồi vô căn cứ không có đối ứng trong bản gốc, vừa bảo vệ **Sàn bảo toàn thông tin, Độ mượt nhịp điệu & Hơi nhân vật** (tuyệt đối không nén chữ quá tay làm gãy nghĩa hay cắt trụi tiểu từ/từ nối khiến câu bị khô cộc).

- **Tuân thủ nguyên tắc:** Áp dụng triệt để Giao thức Bảo toàn nguyên tác và Ranh giới Biến tấu Hợp lệ tại `.agents/rules/02-anti-ai-style.md`.
- **Phẫu thuật cắt từ thừa & Cân bằng tầng từ vựng:**
  - Chỉ cắt bỏ các thán từ phóng đại, phó từ tăng mức độ, cặp liên từ nghị luận hoặc giải thích ngầm (tuân thủ Bảng 1 của `anti-ai-guide.md`) khi không có đối ứng ngữ nghĩa hay sắc thái ngữ khí trong gốc và việc bỏ đi không làm mất thông tin, không gãy ngữ pháp và không làm câu bị khô cộc. Tuyệt đối không lược bỏ các từ chức năng thể hiện quan hệ cú pháp hoặc tiểu từ tình thái nhẹ phản ánh sắc thái đuôi câu/nhân vật nguyên tác.
  - Cân bằng 2 chiều về từ vựng: hạ cấp toàn bộ các động từ/tính từ Hán-Việt bóng bẩy về lại từ phổ thông tương ứng với nguyên tác (tuân thủ Bảng 3 của `anti-ai-guide.md`), đồng thời chỉnh lại những chỗ tự ý hạ cấp thành tiếng lóng hay khẩu ngữ suồng sã quá đà trong các đoạn có sắc thái trung tính/kỹ thuật (tra cứu chi tiết qua `style_extractor.py 8`).
- **Bảo toàn cấu trúc mệnh đề & Phân loại nhịp dấu phẩy 2 trường hợp (Clause Mirroring Check):**
  - Giữ nguyên nhịp ngắt câu và số lượng mệnh đề của tác giả. Chỉ tách câu khi câu ghép tiếng Nhật quá dài gây sai ngữ pháp tiếng Việt; **tuyệt đối không tự ý nối các câu đơn ngắn của tác giả**.
  - **Áp dụng phân loại dấu phẩy 2 trường hợp:** Giữ nguyên dấu phẩy ở các câu liệt kê song song, miêu tả nối tiếp hoặc hành động gấp gáp; chỉ cho phép dùng tối đa một liên từ nối đơn nhẹ thay cho dấu phẩy ở vế trình tự, điều kiện ngắn hoặc đối thoại tự nhiên khi giữ dấu phẩy làm câu bị cộc/rời rạc. Cấm bồi cặp liên từ nghị luận hoặc lặp liên từ đơn trong cùng một câu (ngoại lệ cú pháp đặc thù tra cứu nhanh qua `python -B .agents/skills/novel-translator/scripts/sample_extractor.py -r`).
  - Không lạm dụng kỹ thuật ngắt nhịp của `human-samples.md` để phá vỡ cấu trúc câu và sự liền mạch của nguyên tác.
- **Kiểm soát từ láy & Rà soát 4 nhóm lỗi thực tế hay lọt từ bản thô (trước khi ghi file):**
  - Phân biệt rõ theo Mục 6 `style-guide.md`: giữ nguyên **từ láy từ vựng phổ thông** và **quán dụng ngữ thuần Việt đời thường** mang đúng nghĩa gốc; **xóa bỏ mọi từ láy tu từ, tượng thanh tự bịa hoặc thành ngữ hoa mỹ/cổ trang** khi bản gốc không có yếu tố tương đương.
  - Đọc rà lại toàn bộ bản dịch tách biệt hoàn toàn bằng tiếng Việt (tạm tách khỏi mặt chữ gốc) để quét dứt điểm 4 nhóm lỗi dễ lọt từ bản thô 1:1:
    1. *Dịch bám nghĩa đen cụm từ chức năng:* Kiểm tra các động từ ghép, quán dụng ngữ và từ chỉ điểm theo ngữ cảnh để bảo đảm dịch đúng đơn vị nghĩa, không giữ nghĩa đen vật lý làm lệch mạch ý.
    2. *Gãy kết hợp từ tiếng Việt (Collocation):* Phát hiện các cặp danh–động–tính từ ghép gượng, sai trường nghĩa kết hợp hoặc giữ nghĩa từ điển lạc nhịp với sự vật/hành động trong câu.
    3. *Nén cụt mất thành phần ngữ pháp & sai ranh giới ngắt câu:* Rà lại các tân ngữ bắt buộc sau ngoại động từ, chủ ngữ ở vế phụ khi đổi mạch ý, từ đánh dấu trạng thái/thời điểm giúp danh từ rõ nghĩa, và dấu chấm tách sai ranh giới khiến vế phụ thuộc bị treo đầu câu sau.
    4. *Độ mượt nhịp điệu & hơi nhân vật khi đọc xuôi:* Rà lại câu thoại và tự sự để bảo đảm không bị cắt trụi tiểu từ tình thái hay ép ngắt phẩy rời rạc khiến câu trở nên khô cộc kiểu văn báo cáo, đồng thời vẫn giữ gọn trong khoảng neo dung lượng.
- **Quy tắc Ghi File Trước — Kiểm Định Sau (Write-First, Lint-Once):**
  - Tự rà soát từ cấm trong `<thought>` dựa trên bảng bẫy của `context_matcher.py`, **tuyệt đối không gọi `linter.py -t` lẻ tẻ lặp đi lặp lại trước khi ghi file**.
- **Xuất file chương:** Dùng công cụ `write_file` lưu thẳng bản dịch hoàn thiện vào file `[số].md` tại thư mục gốc workspace trước khi chạy Linter.
  - Tiêu đề đầu file bắt buộc: `# Chương [số]: [Tên chương]` (chỉ viết hoa chữ cái đầu và danh từ riêng).
  - Giữa các đoạn văn cách nhau đúng 1 dòng trống.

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

   - **Chạy kiểm định song ngữ và khoảng neo dung lượng (Bắt buộc trước khi gọi Subagent):**
     ```bash
     python -B .agents/skills/novel-translator/scripts/linter.py --aligned .agents/resources/[số].aligned.json
     ```
     Nếu phát hiện từ cấm sót lại, hoặc có block/đoạn kích hoạt cảnh báo Trần trên (`> 0.88`) do bôi chữ hay Sàn dưới (`< 0.42`) do gọt quá đà, Main Agent đối chiếu và dùng `edit_file` chỉnh lại trong `[số].md` (không nén gượng ép nếu câu đã sát nghĩa), sau đó chạy lại `aligner.py` và `linter.py --aligned` cho tới khi sạch lỗi.

   - **Chống triệu hồi trùng lặp trước khi gọi Subagent:** Trong trường hợp có retry hoặc tiếp tục phiên, bắt buộc kiểm tra qua `manage_subagents` (Action: `list`) để chắc chắn chưa có `novel-editor` đang xử lý cho chương hiện tại rồi mới gọi `invoke_subagent`.
   - Gọi `invoke_subagent` (TypeName: `novel-editor`, Role: `Senior Light Novel Editor` theo quy chuẩn tại `.agents/agents/novel-editor.md`) với Prompt chuẩn hóa bắt buộc:
     ```text
     Thực hiện kiểm toán đối chiếu song ngữ độc lập cho Chương [số].

     - Dữ liệu song ngữ đầu vào (nguồn duy nhất): .agents/resources/[số].aligned.json
     - File ghi nhận kết quả kiểm toán: .agents/resources/[số].audit.json

     Hãy vận hành đúng theo kỹ năng `novel-style-audit`, thực hiện đọc hiểu đơn ngữ tiếng Việt song song đối chiếu song ngữ theo Quy tắc Độ dài 2 Nhánh và chốt chặn "No False-Positive Edits", ghi toàn bộ đề xuất ra file .audit.json trước rồi mới chạy 1 lệnh `linter.py --audit` để kiểm tra đạt 0 lỗi Linter và gửi tín hiệu ngắn hoàn tất qua send_message.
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
