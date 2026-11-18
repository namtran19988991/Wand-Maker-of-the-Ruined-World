# Sổ Tay Tra Cứu Công Cụ Tập Trung (Tooling & CLI Reference Guide)

> [!IMPORTANT]
> **NGUYÊN TẮC THỰC THI HỘP ĐEN (BLACK-BOX TOOL EXECUTION):**
> - Toàn bộ các script trong `.agents/skills/*/scripts/` là các công cụ hoàn chỉnh, đã được kiểm thử và bảo đảm tính toàn vẹn 100%.
> - Main Agent và Subagent **TUYỆT ĐỐI KHÔNG ĐƯỢC ĐỌC MÃ NGUỒN** các file script Python này (tránh lãng phí token và phân tán ngữ cảnh).
> - Chỉ thực thi lệnh theo đúng cú pháp CLI được quy định dưới đây và xử lý dựa trên kết quả trả về của script.

---

## 1. Danh Mục Toàn Bộ 10 Script & Cú Pháp Lệnh CLI

### 1.1. Bộ Công Cụ Dịch Thuật & Kiểm Định (`novel-translator`)

| Script | Lệnh CLI & Cờ tiện ích | Mục đích & Chức năng | Cơ chế hoạt động Black-box |
|---|---|---|---|
| **`context_matcher.py`** | `python -B .agents/skills/novel-translator/scripts/context_matcher.py .agents/resources/[số]_jp.txt` | Quét cơ học nguyên tác JP, trích xuất 5 mục ngữ cảnh: Nhân vật, Xưng hô, Thuật ngữ, Bẫy thực tế có lý do và Cảnh báo văn phong Mục 5 kèm Chỉ mục Style Guide. | Quét chuỗi chính xác 100%, không cần đọc thủ công các file từ điển 1.200 dòng. |
| **`style_extractor.py`** | • Xem danh mục: `.../style_extractor.py -l` (hoặc `--list`)<br>• **Trích xuất mục:** `.../style_extractor.py 8 10` (hoặc `-s 8 10`) | Nạp trực tiếp 100% chi tiết các mục quy chuẩn văn phong từ `style-guide.md` (như Mục 8 Diction, Mục 10 Tên nhân vật, Mục 9 Kính ngữ...). | Trích xuất theo số mục chính xác, loại bỏ nhu cầu mở đọc file `style-guide.md` 150 dòng. |
| **`sample_extractor.py`** | • Xem danh mục: `.../sample_extractor.py -l` (hoặc `--list`)<br>• Theo nhóm: `.../sample_extractor.py 1 4`<br>• **Theo mục đích danh:** `.../sample_extractor.py -s 1 12` (hoặc `--sections`) | Nạp trực tiếp 100% bài mẫu gọt câu của dịch giả vào `<thought>`, thay thế đọc file `human-samples.md` 250+ dòng. | Phân tích taxonomy bảng điều hướng tự động, nạp đúng dung lượng cần thiết. |
| **`preflight_validator.py`** | `python -B .agents/skills/novel-translator/scripts/preflight_validator.py .agents/resources/[số].preflight.json` | Xác thực Cổng Tiền Kiểm Tư Duy trước Pha 2 (ngắn <2.5k: 1–3 bẫy; tiêu chuẩn 2.5k–5k: 3–5 bẫy; dài >5k: 5–7 bẫy; 3 câu phẫu thuật). | Bắt buộc đạt `0 errors` mới được phép bắt đầu dịch thô. |
| **`trap_scanner.py`** | `python -B .agents/skills/novel-translator/scripts/trap_scanner.py .agents/resources/[số]_jp.txt` | Quét độc lập các bẫy từ cấm thực tế có trong văn bản JP (module lõi của Mục 4 `context_matcher`). | So khớp từ gốc JP với 209 quy tắc trong `anti-ai-guide.md`. |
| **`linter.py`** | • Kiểm định file md: `python -B .../linter.py [số].md`<br>• **Kiểm tra nhanh chuỗi câu:** `python -B .../linter.py -t "câu/từ"` (hoặc `--text`)<br>• **Kiểm định file preflight:** `python -B .../linter.py -p <file.preflight.json>` (hoặc `--preflight`)<br>• **Kiểm tra file danh sách câu:** `python -B .../linter.py -f <file.txt>` (hoặc `--file`)<br>• Radar song ngữ: `python -B .../linter.py -al <file.aligned.json>` (hoặc `--aligned`)<br>• Hậu kiểm file audit: `python -B .../linter.py -a <file.audit.json>` (hoặc `--audit`)<br>• **Smart Auto-Detection:** Truyền thẳng file `.json`, script tự nhận diện `aligned`, `preflight` hay `audit`. | Kiểm định cơ học 209 quy tắc động từ `anti-ai-guide.md`, kiểm tra format tiêu đề, dấu câu, trần dung lượng và in QA Checklist 7 tiêu chí. | Tự động phân loại định dạng file đầu vào, nạp regex động không cần bảo trì thủ công. |
| **`aligner.py`** | `python -B .agents/skills/novel-translator/scripts/aligner.py .agents/resources/[số]_jp.txt [số].md .agents/resources/[số].aligned.json` | Chia Scene Blocks song ngữ (100% nội dung) và tự động nhúng `style_nuances` vào đầu file JSON cho Subagent. | **Cơ chế ngắt block:** Dựa trên dòng trống (`\n\n`) giữa các đoạn văn, gom 3–5 đoạn thành 1 Scene Block. (Bản dịch bắt buộc cách nhau 1 dòng trống chuẩn). |
| **`entity_recorder.py`** | • **Tra cứu nhanh:** `python -B .../entity_recorder.py search "<từ khóa>"`<br>• Nhân vật: `python -B .../entity_recorder.py character "<jp>" "<vi>" "<mô tả>"`<br>• Xưng hô: `python -B .../entity_recorder.py relationship "<A>" "<B>" "<xưng>" "<gọi>" "<ghi chú>"`<br>• Thuật ngữ: `python -B .../entity_recorder.py glossary <1-11> "<jp>" "<vi>" "<mô tả>"` | Tra cứu hoặc tự động ghi nhận thực thể mới vào đúng bảng trong `characters.md`, `relationships.md`, `glossary.md`. Tính năng `search` được cấp quyền cho cả Main Agent và Subagent khi audit. | Tự động kiểm tra trùng lặp và **khóa cứng cấm dấu gạch chéo `/`** trong cột xưng hô đối thoại. |

---

### 1.2. Bộ Công Cụ Studio Đọc & Biên Tập (`novel-studio`)

| Script | Lệnh CLI | Mục đích & Chức năng |
|---|---|---|
| **`generate_reader_editor.py`** | `python -B .agents/skills/novel-studio/scripts/generate_reader_editor.py [số] [số].md .agents/resources/[số].audit.json "<artifactDir>/reader_chapter_[số].html" 3006` | Sinh file HTML Studio đọc truyện và biên tập trực quan kèm Drawer chứa đề xuất của BTV. |
| **`serve_editor.py`** | `python -B .agents/skills/novel-studio/scripts/serve_editor.py [số] --port 3006 --html-path "<path_to_html>"` *(chạy `IsDaemon: true`)* | Khởi chạy Micro Local Server xử lý lưu file trực tiếp từ trình duyệt và chạy Linter tự động khi bấm lưu. |
| **`stop_editor.py`** | `python -B .agents/skills/novel-studio/scripts/stop_editor.py [port]` *(mặc định port 3006)* | Quét và dừng toàn bộ tiến trình chiếm cổng 3006 khi kết thúc quy trình hoặc cần khởi động lại. |

---

## 2. Các Tiện Ích Cực Nhanh Cần Ghi Nhớ Khi Làm Việc

### ⚡ Quy Tắc Kiểm Tra Linter: Ghi File Trước — Kiểm Định Sau (Write-First, Lint-Once)
Khi dịch thuật hoặc kiểm toán (Pha 1, Pha 3 và Audit), AI phải tự rà soát trong `<thought>` dựa trên bảng bẫy của `context_matcher.py` rồi **ghi hoàn chỉnh ra file đích trước** (`.preflight.json`, `[số].md`, `.audit.json`), sau đó mới chạy `linter.py` trên file đó để quét toàn bộ chỉ trong **1 lệnh duy nhất** (`[số].md`, `--preflight`, `--aligned`, `--audit`):
👉 **TUYỆT ĐỐI KHÔNG dùng PowerShell `Select-String`, không mở đọc `anti-ai-guide.md`, và NGHIÊM CẤM gọi `linter.py -t` lặp đi lặp lại để test từng câu/đoạn nháp trước khi ghi file.**
Chỉ dùng `-t` khi thật sự cần tra cứu đơn lẻ một từ nghi vấn cá biệt ngoài luồng kiểm định file:
```bash
python -B .agents/skills/novel-translator/scripts/linter.py -t "cụm từ hoặc câu văn cần test"
```
*Script sẽ nạp toàn bộ quy tắc động từ `anti-ai-guide.md` và trả về kết quả `✅ [CLEAN]` hoặc `❌ Phát hiện vi phạm` kèm gợi ý sửa trong 0.1 giây.*
💡 **Lưu ý trên Windows PowerShell:** Khi kiểm tra câu có chứa ký tự đặc biệt (`$`) hoặc dấu ngoặc kép lồng nhau, luôn bọc câu trong cặp dấu nháy đơn `'...'` hoặc nháy kép `"..."` để tránh bị hiểu nhầm thành biến shell: `python -B .../linter.py -t 'câu văn cần test'`.

### ⚡ Tra Cứu Nhanh Thực Thể Database (Fast Entity Search)
Khi cần tra cứu nhanh nhân vật, quan hệ xưng hô hoặc thuật ngữ trong toàn bộ 3 database (`characters.md`, `relationships.md`, `glossary.md`) mà không muốn mở đọc file:
```bash
python -B .agents/skills/novel-translator/scripts/entity_recorder.py search "từ khóa JP hoặc VI"
```
*Script sẽ quét cơ học cả 3 file và trả về bảng kết quả chi tiết trong 0.05 giây.*

### ⚡ Trích Xuất Đích Danh Mục Bài Mẫu Nhỏ Gọn
Khi chỉ cần xem 1 hoặc 2 bài mẫu cụ thể thay vì nạp cả nhóm bối cảnh:
```bash
python -B .agents/skills/novel-translator/scripts/sample_extractor.py -s 1 12
```

### ⚡ Tra Cứu Chi Tiết Quy Chuẩn Văn Phong (Style Extractor)
Khi cần tra cứu chi tiết các quy chuẩn văn phong từ `style-guide.md` (như Mục 8 Diction Policy, Mục 10 Tên nhân vật, Mục 9 Kính ngữ, Mục 3 Lời dẫn truyện...):
```bash
python -B .agents/skills/novel-translator/scripts/style_extractor.py 8 10
```
*Xem toàn bộ bảng chỉ mục 10 quy chuẩn: `python -B .../style_extractor.py --list`.*

### ⚡ Smart Auto-Detection Của Linter
Không cần nhớ cờ `-al`, `-a` hay `-p`, chỉ cần truyền thẳng đường dẫn file `.json`:
```bash
python -B .agents/skills/novel-translator/scripts/linter.py .agents/resources/47.aligned.json
python -B .agents/skills/novel-translator/scripts/linter.py .agents/resources/47.audit.json
python -B .agents/skills/novel-translator/scripts/linter.py .agents/resources/47.preflight.json
```
*Linter tự động nhận diện từ khóa trong tên file và chạy đúng chế độ kiểm định.*

### ⚡ Kiểm Tra Danh Sách Câu Văn Từ File (Batch Sentence Linting)
Khi cần kiểm tra đồng thời nhiều câu/cụm từ tiếng Việt mà không muốn dính lỗi escape ngoặc kép `\"` trên Windows PowerShell:
```bash
python -B .agents/skills/novel-translator/scripts/linter.py -f danh_sach_cau.txt
```
*Script sẽ duyệt qua từng dòng trong file và báo cáo chi tiết dòng nào sạch, dòng nào vi phạm kèm từ cấm và gợi ý sửa.*

### ⚡ Tra Cứu Tiền Lệ Từ Các Chương Trước (Cross-Chapter Search)
Khi cần tra cứu tiền lệ, cách chuyển ngữ một cụm từ đặc thù hoặc kiểm tra xưng hô ở các chương trước mà **tuyệt đối không đọc toàn bộ file chương**:
```powershell
Select-String -Path "[0-9]*.md" -Pattern "cụm từ cần tra" -Context 1,1
```
*Lệnh chỉ trích xuất các dòng khớp kèm 1 dòng ngữ cảnh trước sau, tránh hoàn toàn nguy cơ tràn context.*

### ⚡ Cơ Chế Fallback Đọc Tài Liệu & Nghĩa Vụ Báo Cáo
- AI chỉ được phép mở đọc trực tiếp các tài liệu tham chiếu trong `.agents/references/` khi script bị lỗi/crash hoặc khi phát hiện nghi vấn script bị sót thông tin/thực thể trong bối cảnh chương.
- Khi có phát sinh đọc tài liệu thủ công, AI **bắt buộc phải báo cáo lý do ở mục 5 của phản hồi Chat** để người dùng nắm được dữ liệu cải tiến script trong tương lai.

