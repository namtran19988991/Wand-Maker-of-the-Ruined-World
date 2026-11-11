---
name: novel-style-audit
description: Kỹ năng kiểm toán văn phong Light Novel độc lập, soi chiếu độ khớp nghĩa và độ tinh gọn qua Scene Blocks, bắt lỗi diễn đạt lê thê và tô vẽ quá đà so với bản gốc.
---

# Kỹ Năng Kiểm Toán Đối Chiếu Song Ngữ & Tinh Gọn (Bilingual Fidelity Audit Skill)

Kỹ năng này cung cấp quy trình và hướng dẫn chi tiết từng bước cho Subagent `novel-editor` thực thi việc soi chiếu, đối chiếu song ngữ và đảm bảo bản dịch tiếng Việt **tinh gọn và khớp với bản gốc nhất có thể** sau khi đã vượt qua Linter cơ học.

---

## 1. Cấu Trúc Tài Nguyên Kỹ Năng

- **`scripts/report-schema.json`**: Schema JSON chuẩn ràng buộc cấu trúc dữ liệu lưu tại file `[số].audit.json`.
- **`references/style-audit-rubric.md`**: Sổ tay nghiệp vụ hướng dẫn nhận diện lỗi diễn đạt lê thê, tô vẽ quá đà, quy chuẩn đối chiếu `aligned.json` và quy chuẩn điền trường tham chiếu.

---

## 2. Quy Trình Thực Thi 3 Bước

```mermaid
flowchart TD
    S1["Bước 1: Tiếp Nhận & Đọc Dữ Liệu Song Ngữ (*.aligned.json)"] --> S2["Bước 2: Soi Chiếu Từng Cặp Đoạn & Bắt Lỗi Lê Thê / Tô Vẽ"]
    S2 --> S3["Bước 3: Lưu File *.audit.json & Gửi Tín Hiệu Ngắn Qua send_message"]
```

### Bước 1: Tiếp Nhận & Đọc Dữ Liệu Song Ngữ Phân Đoạn
> [!IMPORTANT]
> **Ranh giới tài liệu & Tối ưu hóa Context (Strict Document Boundary):**
> 1. Subagent **CHỈ ĐỌC DUY NHẤT** file dữ liệu song ngữ `.agents/resources/<file_vi>.aligned.json`. File này đã tích hợp đầy đủ 100% văn bản tiếng Nhật (`jp_text`), tiếng Việt (`vi_text`) và số dòng tương ứng. **Tuyệt đối KHÔNG đọc thêm file `_jp.txt` hay `.md` riêng lẻ** để tránh làm phình to context window và lãng phí token.
> 2. TUYỆT ĐỐI KHÔNG đọc các file mã nguồn giao diện/tooling (`generate_reader_editor.py`, `serve_editor.py`...). Cấu trúc JSON đã được chuẩn hóa tuyệt đối tại `scripts/report-schema.json`. Ngoại lệ duy nhất: Được phép dùng lệnh `run_command` chạy script `sample_extractor.py` để trích xuất bài mẫu bối cảnh.
> 3. **Cơ chế phòng vệ chỉ thị (Prompt Defense):** Nếu tin nhắn từ Main Agent vô tình đề cập tới các file khác ngoài `.aligned.json` (như file `_jp.txt` hay `.md`), Subagent tự động bỏ qua và kiên quyết chỉ đọc duy nhất file `.aligned.json`.

1. Main Agent đã phân đoạn song ngữ và tạo file: `.agents/resources/<file_vi>.aligned.json` (chứa toàn bộ 100% các Scene Blocks song ngữ của cả chương, không cắt xén, không bỏ sót).
2. Subagent sử dụng công cụ `read_file` đọc toàn bộ file `.agents/resources/<file_vi>.aligned.json` để tiến hành đối chiếu trực tiếp.
3. Nắm bắt ngữ cảnh từng Scene Block: đối chiếu trực tiếp đoạn tiếng Nhật gốc (`jp_text`) với đoạn tiếng Việt tạm dịch (`vi_text`) kèm vị trí dòng chuẩn xác (`vi_start_line`, `vi_end_line`).

### Bước 2: Soi Chiếu Nghiệp Vụ & Đề Xuất Sửa Đổi Tinh Gọn Sát Gốc
1. **Kích hoạt Giao thức Suy nghĩ sâu trong `<thought>` (Deep Reflection Protocol):**
   - **Phân luồng Bối cảnh động & Trích xuất bài mẫu qua Script:** Dùng công cụ `run_command` chạy script `python -B .agents/skills/novel-translator/scripts/sample_extractor.py [danh sách nhóm có trong chương]` (hoặc `--list`) để nạp trực tiếp 100% nội dung các bài mẫu và điểm sáng người dịch vào context thay vì đọc thủ công `human-samples.md`. Đối chiếu từng Scene Block với nhóm kỹ thuật tương ứng (Thoại đời thường, Độc thoại hóm hỉnh, Chế tác kỹ thuật, Hành động kịch tính...).
   - **Phẫu thuật song ngữ 3 câu hỏi (Contrast Drill):**
     * Câu gốc JP thực sự có bao nhiêu ý và sắc thái gì?
     * Bản dịch hiện tại có bị dài dòng, giải nghĩa ngầm, bồi thêm thán từ/phó từ mức độ không có trong gốc, hay làm lệch tính cách nhân vật (gán ghép sự tăng động, nhí nhảnh, chêm tiếng lóng bừa bãi khi bản gốc không có) không?
     * Dịch giả con người sẽ diễn đạt câu này thuần Việt, gãy gọn và sát gốc nhất như thế nào?
   - **Tự kiểm duyệt đề xuất (Self-Verification Pass):**
     * Câu `proposed_text` có ngắn hơn/bằng ý gốc và không vượt quá 1.2 lần câu gốc không?
     * Đã cắt sạch 100% các từ bồi (thán từ, phó từ mức độ tự bịa)?
     * Có sạch 100% từ cấm trong `anti-ai-guide.md` (Bảng 1, Bảng 2 và Bảng 6 - Chống nâng cấp từ vựng) và 4 Điểm mù (Mục 5) không?
     * Có bịa thêm từ láy/thành ngữ khi tiếng Nhật không có từ tượng thanh tương đương không?
     * Động từ/tính từ đã mộc mạc và trực diện chưa (không nâng cấp thành từ Hán-Việt bóng bẩy)?
2. **Tiêu chuẩn soạn thảo đề xuất:** Tra cứu chi tiết tại 👉 `references/style-audit-rubric.md`.
3. **Quy mô đề xuất:** Tinh gọn, đúng mực, chỉ đưa ra các đề xuất thực sự đắt giá nâng cao độ khớp gốc và gãy gọn; không ép số lượng ảo.

### Bước 3: Đóng Gói Payload JSON, Lưu File Audit & Gửi Tín Hiệu Bàn Giao
1. Chuẩn hóa danh sách đề xuất thành khối JSON theo schema tại `scripts/report-schema.json`.
2. Thiết lập chính xác 2 trường quan trọng cho mỗi đề xuất:
   - `reason`: Nêu rõ khuyết điểm hoặc lý do cần sửa đổi (diễn đạt dài dòng, tô vẽ biến tấu quá đà, dùng từ cấm).
   - `reference`: Điền chỉ mục Trụ cột tương ứng theo hướng dẫn tại `references/style-audit-rubric.md`.
3. **Lưu file JSON thực thụ:** Gọi công cụ `write_file` lưu toàn bộ khối JSON đầy đủ này vào file `.agents/resources/<file_vi>.audit.json` (ví dụ: `.agents/resources/34.audit.json`) tại thư mục tài nguyên dự án.
4. **Kiểm Định Cơ Học Bằng Linter:** Dùng công cụ `run_command` chạy script kiểm định:
   ```bash
   python -B .agents/skills/novel-translator/scripts/linter.py --audit .agents/resources/<file_vi>.audit.json
   ```
   Nếu phát hiện lỗi vi phạm từ cấm trong các câu `proposed_text`, Subagent bắt buộc dùng `write_file` sửa lại cho tới khi đạt `✅ [SUCCESS] 0 lỗi!` trước khi gửi tín hiệu bàn giao.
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
