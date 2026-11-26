# Sổ Tay Tra Cứu Công Cụ Tập Trung (Tooling & CLI Reference Guide)

> [!IMPORTANT]
> **NGUYÊN TẮC THỰC THI HỘP ĐEN (BLACK-BOX TOOL EXECUTION):**
> - Toàn bộ các script trong `.agents/skills/*/scripts/` là các công cụ hoàn chỉnh, đã được kiểm thử và bảo đảm tính toàn vẹn 100%.
> - Main Agent và Subagent **TUYỆT ĐỐI KHÔNG ĐƯỢC ĐỌC MÃ NGUỒN** các file script Python này (tránh lãng phí token và phân tán ngữ cảnh).
> - Chỉ thực thi lệnh theo đúng cú pháp CLI và **phân quyền vai trò** dưới đây.

---

## 1. Ma Trận Phân Quyền Thực Thi (Role-Based CLI Permissions)

| Vai trò | Lệnh được phép thực thi | Lệnh bị cấm tuyệt đối |
|---|---|---|
| **Main Agent** | Toàn bộ 11 script bên dưới và `Select-String -Context 1,1` theo đúng pha quy trình. | Không được mở đọc mã nguồn `.py` hoặc đọc toàn bộ file chương cũ. |
| **Subagent `novel-editor`** | • `linter.py --aligned` (`-al`) & `--audit` (`-a`)<br>• `aligner.py --peek` (cửa sổ hẹp khi lệch đoạn)<br>• `style_extractor.py`<br>• `sample_extractor.py --audit` / `-r` / `-s ... --syntax`<br>• `entity_recorder.py search`<br>• `Select-String -Path "[0-9]*.md" -Context 1,1` | • Mọi script đọc `_jp.txt` hoặc `[số].md` (`context_matcher.py`, `trap_scanner.py`, `aligner.py <jp> <vi>`, `linter.py [số].md`, `preflight_validator.py`)<br>• `sample_extractor.py` theo nhóm bối cảnh `1..4` (tránh nhiễm mẫu)<br>• Các lệnh ghi database (`entity_recorder.py character/relationship/glossary`)<br>• Toàn bộ 3 script `novel-studio`<br>• `linter.py -t` (vi phạm Write-First, Lint-Once) |

---

## 2. Danh Mục Toàn Bộ 11 Script & Cú Pháp Lệnh CLI

### 2.1. Bộ Công Cụ Dịch Thuật & Kiểm Định (`novel-translator`)

| Script | Quyền | Lệnh CLI & Cờ tiện ích | Mục đích & Chức năng | Cơ chế hoạt động Black-box |
|---|---|---|---|---|
| **`context_matcher.py`** | Main Agent | `python -B .agents/skills/novel-translator/scripts/context_matcher.py .agents/resources/[số]_jp.txt` | Quét cơ học nguyên tác JP, trích xuất 5 mục ngữ cảnh: Nhân vật, Xưng hô, Thuật ngữ, Bẫy thực tế có lý do và Cảnh báo văn phong Mục 5 kèm Chỉ mục Style Guide. | Quét chuỗi chính xác 100%, không cần đọc thủ công các file từ điển lớn. |
| **`style_extractor.py`** | Dùng chung | • Xem danh mục: `.../style_extractor.py -l` (hoặc `--list`)<br>• **Trích xuất mục:** `.../style_extractor.py 8 10` (hoặc `-s 8 10`) | Nạp trực tiếp 100% chi tiết các mục quy chuẩn văn phong từ `style-guide.md` (Mục 8 Diction, Mục 10 Tên nhân vật, Mục 9 Kính ngữ...). | Trích xuất theo số mục chính xác, loại bỏ nhu cầu mở đọc file `style-guide.md`. |
| **`sample_extractor.py`** | • Nhóm `1..5`: Main Agent<br>• `--audit` / `-r` / `--syntax`: Dùng chung | • Xem danh mục: `.../sample_extractor.py -l` (hoặc `--list`)<br>• **Theo nhóm (khuyến nghị `--syntax` tiết kiệm token):** `.../sample_extractor.py 1 5 --syntax`<br>• **Đích danh mục:** `.../sample_extractor.py -s 1 12 [--syntax]`<br>• **Ngoại lệ nhịp:** `.../sample_extractor.py -r`<br>• **Bộ chuẩn Audit:** `.../sample_extractor.py --audit` | Nạp trực tiếp bài mẫu gọt câu hoặc bộ chuẩn cú pháp Zero-Bleed (`--audit`, `--syntax`) vào `<thought>`, thay thế đọc file `human-samples.md`. | Phân tích taxonomy tự động; `--audit` chỉ trích xuất Mục 11 và phần kỹ thuật cú pháp/chống bôi liên từ (`3, 8, 15, 17, 19`). |
| **`preflight_validator.py`** | Main Agent | `python -B .agents/skills/novel-translator/scripts/preflight_validator.py .agents/resources/[số].preflight.json` | Xác thực Cổng Tiền Kiểm Tư Duy ở cuối Pha 2 trước khi sang Pha 3 Targeted Edit (ngắn <2.5k: 1–3 bẫy; tiêu chuẩn 2.5k–5k: 3–5 bẫy; dài >5k: 5–7 bẫy; 3 câu phẫu thuật). | Bắt buộc đạt `0 errors` mới được phép dùng `edit_file` sửa lên `[số].md`. |
| **`trap_scanner.py`** | Main Agent | `python -B .agents/skills/novel-translator/scripts/trap_scanner.py .agents/resources/[số]_jp.txt` | Quét độc lập các bẫy từ cấm thực tế có trong văn bản JP (module lõi của Mục 4 `context_matcher`). | So khớp từ gốc JP với các quy tắc động trong `anti-ai-guide.md`. |
| **`linter.py`** | Theo cờ *(xem Mục 1)* | • **Main Agent:** `[số].md`, `-p <preflight.json>`, `-f <file.txt>`, `-t "câu/từ"`<br>• **Dùng chung:** `-al <aligned.json>` (`--aligned`), `-a <audit.json>` (`--audit`)<br>• **Smart Auto-Detection:** Truyền thẳng file `.json`, script tự nhận diện `aligned`, `preflight` hay `audit`. | Kiểm định cơ học toàn bộ quy tắc động từ `anti-ai-guide.md`, kiểm tra format tiêu đề, dấu câu, trần dung lượng và in QA Checklist 7 tiêu chí. | Tự động phân loại định dạng file đầu vào, nạp regex động không cần bảo trì thủ công. |
| **`aligner.py`** | Tạo file: Main Agent<br>`--peek`: Dùng chung | • **Tạo song ngữ Literal (Pha 2):** `python -B .../aligner.py .agents/resources/[số]_jp.txt [số].md .agents/resources/[số].literal.aligned.json`<br>• **Tạo song ngữ Audit (Pha 4):** `python -B .../aligner.py .agents/resources/[số]_jp.txt [số].md .agents/resources/[số].aligned.json`<br>• **Soi cửa sổ hẹp:** `python -B .../aligner.py --peek [số] --block <id> [--radius 3]` *(hoặc `--line <dòng_vi>`)* | Chia Scene Blocks song ngữ (`Block #0` là tiêu đề chương, `Block #1..N` là thân bài), nhúng `style_nuances` và cảnh báo block lệch đoạn; `--peek` trích xuất tối đa `±5` đoạn quanh vùng lệch để Subagent đối chiếu. | **Cơ chế tách tiêu đề & ngắt block:** Đưa tiêu đề đầu chương vào `Block #0` riêng biệt trước khi gom nhóm `\n\n` (3–5 đoạn/block), giữ nguyên chỉ số dòng gốc. |
| **`entity_recorder.py`** | `search`: Dùng chung<br>Ghi: Main Agent | • **Tra cứu nhanh:** `.../entity_recorder.py search "<từ khóa>"`<br>• Nhân vật: `.../entity_recorder.py character "<jp>" "<vi>" "<mô tả>"`<br>• Xưng hô: `.../entity_recorder.py relationship "<A>" "<B>" "<xưng>" "<gọi>" "<ghi chú>"`<br>• Thuật ngữ: `.../entity_recorder.py glossary <1-11> "<jp>" "<vi>" "<mô tả>"` | Tra cứu hoặc tự động ghi nhận thực thể mới vào đúng bảng trong `characters.md`, `relationships.md`, `glossary.md`. | Tự động kiểm tra trùng lặp và **khóa cứng cấm dấu gạch chéo `/`** trong cột xưng hô đối thoại. |

---

### 2.2. Bộ Công Cụ Studio Đọc & Biên Tập (`novel-studio`) — Chỉ Main Agent

| Script | Quyền | Lệnh CLI | Mục đích & Chức năng |
|---|---|---|---|
| **`generate_reader_editor.py`** | Main Agent | `python -B .agents/skills/novel-studio/scripts/generate_reader_editor.py [số] [số].md .agents/resources/[số].audit.json "<artifactDir>/reader_chapter_[số].html" 3006` | Sinh file HTML Studio đọc truyện và biên tập trực quan kèm Drawer chứa đề xuất của BTV. |
| **`serve_editor.py`** | Main Agent | `python -B .agents/skills/novel-studio/scripts/serve_editor.py [số] --port 3006 --html-path "<path_to_html>"` *(chạy `IsDaemon: true`)* | Khởi chạy Micro Local Server xử lý lưu file trực tiếp từ trình duyệt và chạy Linter tự động khi bấm lưu. |
| **`stop_editor.py`** | Main Agent | `python -B .agents/skills/novel-studio/scripts/stop_editor.py [port]` *(mặc định port 3006)* | Quét và dừng toàn bộ tiến trình chiếm cổng 3006 khi kết thúc quy trình hoặc cần khởi động lại. |

---

## 3. Các Tiện Ích & Quy Tắc Thực Thi Cần Ghi Nhớ

### ⚡ Quy Tắc Kiểm Tra Linter: Literal-First, Ghi File Trước — Kiểm Định Sau
Trong quy trình dịch (Pha 1–3), Main Agent xuất bản nghĩa đen 1:1 ra `.agents/resources/[số].literal.md`, copy cơ học sang `[số].md`, rồi chạy `aligner.py` tạo `.literal.aligned.json` và `linter.py --aligned` để đối chiếu 1 file song ngữ duy nhất trước khi lập `.preflight.json`. Ở Pha 3, chỉ dùng `edit_file` sửa các điểm cần sửa trên `[số].md` rồi mới chạy `linter.py [số].md` một lần; ở Audit, Subagent ghi hoàn chỉnh `.audit.json` trước rồi chạy `linter.py --audit` một lần:
👉 **TUYỆT ĐỐI KHÔNG dùng PowerShell `Select-String` để dò từ cấm, không mở đọc `anti-ai-guide.md`, và NGHIÊM CẤM gọi `linter.py -t` lặp đi lặp lại để test từng câu/đoạn nháp trước khi ghi file.**

Chỉ **Main Agent** được phép dùng `-t` khi thật sự cần tra cứu đơn lẻ một từ nghi vấn cá biệt ngoài luồng kiểm định file *(Subagent `novel-editor` bị cấm dùng `-t`)*:
```bash
python -B .agents/skills/novel-translator/scripts/linter.py -t "cụm từ hoặc câu văn cần test"
```
*Script nạp toàn bộ quy tắc động từ `anti-ai-guide.md` và trả về kết quả `✅ [CLEAN]` hoặc `❌ Phát hiện vi phạm` kèm gợi ý sửa.*
💡 **Lưu ý trên Windows PowerShell:** Khi kiểm tra câu hoặc truyền tham số có ký tự đặc biệt (`$`) hoặc dấu ngoặc kép lồng nhau, luôn bọc chuỗi cẩn thận trong `'...'` hoặc `"..."` để tránh lỗi shell.

### ⚡ Tra Cứu Nhanh Thực Thể Database (Fast Entity Search — Dùng chung)
Khi cần tra cứu nhanh nhân vật, quan hệ xưng hô hoặc thuật ngữ trong toàn bộ 3 database (`characters.md`, `relationships.md`, `glossary.md`) mà không mở đọc file gốc:
```bash
python -B .agents/skills/novel-translator/scripts/entity_recorder.py search "từ khóa JP hoặc VI"
```

### ⚡ Trích Xuất Đích Danh Mục Bài Mẫu Nhỏ Gọn (Dùng chung)
Khi chỉ cần xem 1 hoặc 2 bài mẫu cụ thể thay vì nạp cả nhóm bối cảnh:
```bash
python -B .agents/skills/novel-translator/scripts/sample_extractor.py -s 1 12
```

### ⚡ Tra Cứu Chi Tiết Quy Chuẩn Văn Phong (Style Extractor — Dùng chung)
Khi cần tra cứu chi tiết các quy chuẩn văn phong từ `style-guide.md` (Mục 8 Diction Policy, Mục 10 Tên nhân vật, Mục 9 Kính ngữ, Mục 3 Lời dẫn truyện...):
```bash
python -B .agents/skills/novel-translator/scripts/style_extractor.py 8 10
```
*Xem toàn bộ bảng chỉ mục quy chuẩn: `python -B .agents/skills/novel-translator/scripts/style_extractor.py --list`.*

### ⚡ Smart Auto-Detection Của Linter
Có thể truyền thẳng đường dẫn file `.json` mà không cần nhớ cờ `-al`, `-a` hay `-p` *(Subagent `novel-editor` chỉ dùng với `aligned.json` và `audit.json`)*:
```bash
python -B .agents/skills/novel-translator/scripts/linter.py .agents/resources/47.aligned.json
python -B .agents/skills/novel-translator/scripts/linter.py .agents/resources/47.audit.json
python -B .agents/skills/novel-translator/scripts/linter.py .agents/resources/47.preflight.json
```

### ⚡ Kiểm Tra Danh Sách Câu Văn Từ File (Batch Sentence Linting — Main Agent)
Khi Main Agent cần kiểm tra đồng thời nhiều câu/cụm từ tiếng Việt mà không muốn dính lỗi escape ngoặc kép `\"` trên Windows PowerShell:
```bash
python -B .agents/skills/novel-translator/scripts/linter.py -f danh_sach_cau.txt
```

### ⚡ Tra Cứu Tiền Lệ Từ Các Chương Trước (Cross-Chapter Search — Dùng chung)
Khi cần tra cứu tiền lệ, cách chuyển ngữ một cụm từ đặc thù hoặc kiểm tra xưng hô ở các chương trước mà **tuyệt đối không đọc toàn bộ file chương**:
```powershell
Select-String -Path "[0-9]*.md" -Pattern "cụm từ cần tra" -Context 1,1
```
*Lệnh chỉ trích xuất các dòng khớp kèm 1 dòng ngữ cảnh trước sau, tránh hoàn toàn nguy cơ tràn context.*

### ⚡ Cơ Chế Fallback Đọc Tài Liệu & Nghĩa Vụ Báo Cáo
- **Main Agent:** Chỉ được mở đọc trực tiếp tài liệu tham chiếu trong `.agents/references/` khi script lỗi/crash hoặc nghi sót thông tin/thực thể trong bối cảnh chương; khi phát sinh đọc thủ công **bắt buộc báo cáo lý do ở mục 5 của phản hồi Chat**.
- **Subagent `novel-editor`:** Nếu script lỗi hoặc thiếu thông tin, **tuyệt đối không tự mở đọc `_jp.txt`, `[số].md` hay `anti-ai-guide.md`**; hãy ghi nhận vướng mắc và báo cáo lại cho Main Agent qua `send_message`.
