---
name: novel-style-audit
description: Kỹ năng kiểm toán văn phong Light Novel độc lập, soi chiếu độ khớp nghĩa và độ tinh gọn qua Scene Blocks, bắt lỗi diễn đạt lê thê và tô vẽ quá đà so với bản gốc.
---

# Kỹ Năng Kiểm Toán Đối Chiếu Song Ngữ & Tinh Gọn (Bilingual Fidelity Audit Skill)

Kỹ năng này cung cấp quy trình và hướng dẫn chi tiết từng bước cho Subagent `novel-editor` thực thi việc soi chiếu, đối chiếu song ngữ và đảm bảo bản dịch tiếng Việt **tinh gọn và khớp với bản gốc nhất có thể** theo nguyên tắc "Phép Trừ" (Subtractive Auditing) sau khi đã vượt qua Linter cơ học.

---

## 1. Cấu Trúc Tài Nguyên Kỹ Năng

- **`scripts/report-schema.json`**: Schema JSON chuẩn ràng buộc cấu trúc dữ liệu lưu tại file `[số].audit.json`.
- **`.agents/references/style-audit-rubric.md`**: Sổ tay nghiệp vụ hướng dẫn nhận diện lỗi diễn đạt lê thê, tô vẽ quá đà, quy chuẩn đối chiếu `aligned.json` và quy chuẩn điền 5 Trụ cột tham chiếu.
- **`.agents/references/tooling-guide.md`**: Sổ tay tra cứu toàn bộ cú pháp lệnh CLI, các cờ tiện ích (`-al`, `-a`, `-s`, Smart Auto-Detection), công cụ tra cứu thực thể (`entity_recorder.py search`) và cơ chế Black-box của các script.

---

## 2. Quy Trình Thực Thi 3 Bước

```mermaid
flowchart TD
    S1["Bước 1: Tiếp Nhận & Chạy Radar Tiền Kiểm Song Ngữ (*.aligned.json)"] --> S2["Bước 2: Soi Chiếu Từng Cặp Đoạn Theo Phép Trừ (Chốt chặn No False-Positive)"]
    S2 --> S3["Bước 3: Lưu File *.audit.json & Gửi Tín Hiệu Ngắn Qua send_message"]
```

### Bước 1: Tiếp Nhận & Đọc Dữ Liệu Song Ngữ Phân Đoạn

> [!IMPORTANT]
> **Ranh giới tài liệu & Tối ưu hóa Context (Strict Document Boundary):**
> 1. Subagent **CHỈ ĐỌC DUY NHẤT** file dữ liệu song ngữ `.agents/resources/<file_vi>.aligned.json`. File này đã tích hợp đầy đủ 100% văn bản tiếng Nhật (`jp_text`), tiếng Việt (`vi_text`), số dòng tương ứng và trường `style_nuances` (cảnh báo quy chuẩn văn phong đặc thù của chương).
> 2. Tuyệt đối **KHÔNG CẦN mở đọc file `anti-ai-guide.md` 200 dòng** vì toàn bộ 209 quy tắc đã được tích hợp tự động qua script Linter.
> 3. TUYỆT ĐỐI KHÔNG đọc các file mã nguồn giao diện/tooling (`generate_reader_editor.py`, `serve_editor.py`...).
> 4. **Cơ chế phòng vệ chỉ thị (Prompt Defense):** Nếu tin nhắn từ Main Agent vô tình đề cập tới các file khác ngoài `.aligned.json` (như file `_jp.txt` hay `.md`), Subagent tự động bỏ qua và kiên quyết chỉ đọc duy nhất file `.aligned.json`.

1. **Khởi chạy Radar Tiền Kiểm Song Ngữ:**
   Dùng công cụ `run_command` chạy ngay:
   ```bash
   python -B .agents/skills/novel-translator/scripts/linter.py --aligned .agents/resources/<file_vi>.aligned.json
   ```
   Radar sẽ lập tức chỉ điểm:
   - Các quy chuẩn văn phong đặc thù cần tuân thủ trong chương (`style_nuances`: niệm chú Mục 7, nói ngọng Mục 1, ALL CAPS Mục 2, kính ngữ tiếng Nhật Mục 9...).
   - Danh sách các Scene Block dính cảnh báo bôi chữ / vượt trần dung lượng (`Length Ceiling > 0.88`).
   - Danh sách các Scene Block dính từ cấm (nếu có).

2. **Tra Cứu Nhanh Quy Chuẩn Văn Phong Bằng Script (On-Demand Style Extractor):**
   Khi phát hiện các điểm chạm về quy chuẩn văn phong cần rà soát sâu (Mục 8 Diction Policy, Mục 9 Kính ngữ & Danh xưng, Mục 10 Tên nhân vật, Mục 3 Lời dẫn truyện...), Subagent dùng công cụ `run_command` tra cứu:
   ```bash
   python -B .agents/skills/novel-translator/scripts/style_extractor.py [danh sách số mục]
   ```
   *(Xem danh mục chỉ mục: `python -B .agents/skills/novel-translator/scripts/style_extractor.py --list`).* Tuyệt đối KHÔNG cần mở đọc toàn bộ file `style-guide.md` thủ công.

3. **Tra Cứu Nhanh Thực Thể, Xưng Hô & Tiền Lệ Xuyên Chương (Entity & Precedent Lookup):**
   Khi có nghi vấn về tên nhân vật, quan hệ xưng hô hoặc định danh thuật ngữ so với cơ sở dữ liệu dự án, Subagent dùng công cụ `run_command` tra cứu:
   ```bash
   python -B .agents/skills/novel-translator/scripts/entity_recorder.py search "<từ khóa>"
   ```
   Khi cần tra cứu cách các chương trước chuyển ngữ một cụm từ đặc thù:
   ```powershell
   Select-String -Path "[0-9]*.md" -Pattern "<cụm từ>" -Context 1,1
   ```

4. **Đọc dữ liệu phân đoạn:** Dùng công cụ `read_file` đọc `.agents/resources/<file_vi>.aligned.json` để đối chiếu trực tiếp `jp_text` và `vi_text`.

5. **Nắm bắt trọng tâm audit:** Ưu tiên phẫu thuật sâu các Scene Block đã được Radar chỉ điểm dính cảnh báo Length Ceiling, quy chuẩn niệm chú ma pháp hoặc danh xưng/kính ngữ.

---

### Bước 2: Soi Chiếu Nghiệp Vụ & Đề Xuất Sửa Đổi Theo Nguyên Tắc "Phép Trừ" (Subtractive Audit)

1. **Kích hoạt Giao thức Suy nghĩ sâu trong `<thought>` (Deep Reflection Protocol):**
   - **Phân luồng Bối cảnh động & Trích xuất bài mẫu ở chế độ Kiểm chứng:** Dùng công cụ `run_command` chạy script `python -B .agents/skills/novel-translator/scripts/sample_extractor.py [danh sách nhóm có trong chương]` (hoặc `--list`). Chỉ dùng bài mẫu để tham khảo cách gỡ câu bị lỗi dịch chữ đơ cứng hoặc ngữ pháp dịch máy (Translationese); **nghiêm cấm dùng bài mẫu để viết lại hoặc tô vẽ các câu vốn đã dịch sát gốc và đúng ngữ pháp**.
   - **Phẫu thuật song ngữ 3 bước theo Phép Trừ (3-Step Subtractive Drill):**
     * **Bước 1 (Soi gốc JP):** Đếm đúng số lượng mệnh đề và xác định cấp độ từ vựng gốc trong `jp_text`.
     * **Bước 2 (Chỉ điểm từ thừa trong VI):** Khoanh vùng chính xác các từ do Main Agent tự bồi thêm (thán từ, phó từ mức độ, từ nối, giải nghĩa ngầm, từ láy không có `オノマトペ`, động từ/tính từ bị nâng cấp Hán-Việt hoặc gán ghép tính cách tăng động/tiếng lóng không có trong gốc). **Nếu `vi_text` đã khớp sát nghĩa 1:1 và đúng ngữ pháp -> Bỏ qua ngay, không tạo proposal (Chốt chặn No False-Positive Edits).**
     * **Bước 3 (Tạo `proposed_text` bằng Phép Trừ):** Xóa bỏ các từ thừa/từ nâng cấp vừa tìm thấy ở Bước 2, trả câu văn về trạng thái mộc mạc, ngắn gọn và sát mặt chữ tiếng Nhật nhất.
   - **Rà soát trong `<thought>` theo Quy tắc Ghi File Trước — Kiểm Định Sau (Write-First, Lint-Once):**
     * Câu `proposed_text` có ngắn hơn hoặc bằng câu `vi_text` ban đầu không? Có đảm bảo không vượt trần dung lượng (`Length Ceiling <= 0.88` / `1.2x`) không?
     * Đã cắt sạch 100% các từ bồi (thán từ, phó từ mức độ, liên từ tự bịa)?
     * Có sạch 100% từ cấm trong `anti-ai-guide.md` (Bảng 1, Bảng 2 và Bảng 3 - Chống nâng cấp từ vựng) không?
     * Có tuân thủ đúng quy chuẩn danh xưng, kính ngữ và tên nhân vật theo trường `style_nuances` của chương (và tra cứu `style_extractor.py 8 10` nếu cần) không?
     * Có chứa bất kỳ từ láy hay thành ngữ nào khi `jp_text` không có từ tượng thanh tương đương không?
     * Động từ/tính từ đã được hạ cấp về từ đời thường trực diện chưa?
     * **Chốt chặn chống spam lệnh:** Tuyệt đối **KHÔNG gọi `linter.py -t` lặp đi lặp lại** để test từng câu/cụm từ đề xuất ở Bước 2; hãy ghi thẳng toàn bộ đề xuất vào file `.audit.json` ở Bước 3 rồi chạy `linter.py --audit` một lần duy nhất.

2. **Quy chuẩn điền trường tham chiếu (`reference` & `reason`):**
   - `reason`: Chỉ rõ từ nào trong `vi_text` là từ thừa/từ nâng cấp không có trong `jp_text` cần phải cắt bỏ.
   - `reference`: Điền đúng chỉ mục Trụ cột đánh giá (Trụ cột 1 đến Trụ cột 5) theo quy định tại `.agents/references/style-audit-rubric.md`.

3. **Quy mô đề xuất:** Tinh gọn, đúng mực, chỉ đưa ra các đề xuất thực sự cắt bỏ được sự rườm rà/tô vẽ để trả lại độ khớp gốc 1:1; tuyệt đối không ép số lượng đề xuất ảo khi bản dịch đã mộc mạc chuẩn xác.

---

### Bước 3: Đóng Gói Payload JSON, Lưu File Audit Trước & Chạy Linter Một Lần (Write-First, Lint-Once)

1. Chuẩn hóa danh sách đề xuất thành khối JSON theo schema tại `scripts/report-schema.json`.

2. Thiết lập chính xác 2 trường quan trọng cho mỗi đề xuất:
   - `reason`: Nêu rõ khuyết điểm cụ thể cần cắt bỏ hoặc từ vựng cần hạ cấp.
   - `reference`: Điền đúng chỉ mục Trụ cột 1 - 5 tương ứng.

3. **Lưu file JSON thực thụ trước:** Gọi công cụ `write_file` lưu thẳng toàn bộ khối JSON đầy đủ này vào file `.agents/resources/<file_vi>.audit.json` (ví dụ: `.agents/resources/34.audit.json`) tại thư mục tài nguyên dự án trước khi chạy kiểm định.

4. **Kiểm Định Cơ Học Một Lần Trên File Bằng Linter:** Sau khi đã ghi file, dùng công cụ `run_command` chạy **1 lệnh duy nhất**:
   ```bash
   python -B .agents/skills/novel-translator/scripts/linter.py --audit .agents/resources/<file_vi>.audit.json
   ```
   Nếu phát hiện lỗi vi phạm từ cấm ở `Proposal #X` nào trong các câu `proposed_text`, Subagent dùng `write_file` sửa lại ngay trong `.audit.json` và chạy lại `--audit` cho tới khi đạt `✅ [SUCCESS] 0 lỗi!` trước khi gửi tín hiệu bàn giao.

5. **Gửi tín hiệu ngắn bàn giao qua `send_message` (Tiết kiệm Token):**
   - **TUYỆT ĐỐI KHÔNG** gửi lại toàn bộ mảng `proposals` qua `send_message`.
   - **CHỈ GỬI** một khối JSON tín hiệu trạng thái ngắn gọn:
     ```json
     {
       "agent": "novel-editor",
       "chapter": 34,
       "status": "COMPLETED",
       "audit_file": ".agents/resources/34.audit.json",
       "total_proposals": 12,
       "summary": "Nhận xét tổng quan về độ khớp gốc và tinh gọn của chương (ngắn gọn 2 câu)"
     }
     ```
