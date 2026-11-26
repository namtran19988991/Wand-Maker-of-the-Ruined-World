---
name: novel-style-audit
description: Kỹ năng kiểm toán văn phong Light Novel độc lập, soi chiếu độ khớp nghĩa và độ tinh gọn qua Scene Blocks, bắt lỗi diễn đạt lê thê và tô vẽ quá đà so với bản gốc.
---

# Kỹ Năng Kiểm Toán Đối Chiếu Song Ngữ & Tinh Gọn (Bilingual Fidelity Audit Skill)

Kỹ năng này cung cấp quy trình triển khai từng bước cho Subagent `novel-editor` thực thi việc đối chiếu song ngữ từ `.aligned.json`, bắt lỗi diễn đạt theo **Nguyên tắc Phép Trừ** và xuất báo cáo kiểm toán `.audit.json` đạt chuẩn Linter.

---

## 1. Tài Nguyên Kỹ Năng

- **`references/style-audit-rubric.md`**: Sổ tay tiêu chí bắt lỗi, bảng chỉ mục **5 Trụ cột** và quy chuẩn điền trường `reason`, `reference`.
- **`scripts/report-schema.json`**: JSON Schema chuẩn ràng buộc cấu trúc file `.agents/resources/[số].audit.json`.
- **`.agents/references/tooling-guide.md`**: Sổ tay tra cứu đầy đủ cờ mở rộng CLI, lưu ý Windows PowerShell và ma trận phân quyền thực thi (chỉ mở đọc khi cần tra cứu ngoài các lệnh chuẩn bên dưới).

---

## 2. Quy Trình Triển Khai 3 Bước

```mermaid
flowchart TD
    S1["Bước 1: Tiền Kiểm Song Ngữ & Nạp Ngữ Cảnh (*.aligned.json)"] --> S2["Bước 2: Phẫu Thuật Phép Trừ Trong <thought>"]
    S2 --> S3["Bước 3: Lưu *.audit.json, Chạy Linter --audit & Gửi Tín Hiệu"]
```

### Bước 1: Tiền Kiểm Song Ngữ & Nạp Ngữ Cảnh

1. **Nạp tài liệu quy chuẩn nội bộ kỹ năng (nếu chưa đọc trong phiên):**
   Dùng `read_file` đọc `references/style-audit-rubric.md` (5 Trụ cột & tiêu chí bắt lỗi) và `scripts/report-schema.json` (cấu trúc JSON đầu ra) trước khi bắt đầu soi chiếu.

2. **Khởi chạy Radar Tiền Kiểm Song Ngữ:**
   Chạy lệnh sau bằng `run_command`:
   ```bash
   python -B .agents/skills/novel-translator/scripts/linter.py --aligned .agents/resources/<file_vi>.aligned.json
   ```
   Radar sẽ chỉ điểm:
   - Quy chuẩn văn phong đặc thù của chương (`style_nuances`: niệm chú Mục 7, nói ngọng Mục 1, ALL CAPS Mục 2, kính ngữ Mục 9...).
   - Các Scene Block hoặc **từng đoạn cụ thể** (`Block X - Đoạn Y`) vượt trần dung lượng (`Length Ceiling > 0.88`), cùng cảnh báo lệch số đoạn nếu có.
   - Các Scene Block còn sót từ cấm (nếu có).

3. **Tra cứu bổ sung on-demand qua CLI (chỉ chạy khi gặp nghi vấn):**
   - **Quy chuẩn văn phong (`style-guide.md`):**
     ```bash
     python -B .agents/skills/novel-translator/scripts/style_extractor.py [danh sách số mục]
     ```
     *(Xem chỉ mục: `python -B .agents/skills/novel-translator/scripts/style_extractor.py --list`).*
   - **Thực thể, quan hệ xưng hô & thuật ngữ:**
     ```bash
     python -B .agents/skills/novel-translator/scripts/entity_recorder.py search "<từ khóa>"
     ```
   - **Tiền lệ chuyển ngữ từ các chương trước (chỉ chạy khi `entity_recorder.py search` không có kết quả và nghi ngờ tên riêng/thuật ngữ dịch lệch chương trước):**
     ```powershell
     Select-String -Path "[0-9]*.md" -Pattern "<cụm từ>" -Context 1,1
     ```
   *(Nếu cần tra cứu cờ mở rộng, lưu ý dấu nháy PowerShell hoặc kiểm tra quyền thực thi lệnh trước khi chạy lệnh mới, đọc `.agents/references/tooling-guide.md`; nếu script lỗi, báo lại cho Main Agent qua `send_message`, không tự mở đọc tài liệu cấm).*

4. **Đọc dữ liệu song ngữ:** Dùng `read_file` đọc `.agents/resources/<file_vi>.aligned.json` để đối chiếu toàn bộ 100% các block từ `block_id: 0` (tiêu đề chương) đến `block_id: N` (thân bài). Cần rà kỹ các Scene Block bị Radar đánh dấu nhưng bắt buộc kiểm tra đầy đủ tất cả các block còn lại và xuất **toàn bộ mọi vị trí phát hiện lỗi** (không giới hạn số lượng đề xuất).

5. **Xử lý khi phát hiện lệch đoạn (`Paragraph Mismatch`):**
   Nếu trong một `block_id` thấy số đoạn `jp_text` và `vi_text` không khớp nhau (hoặc nghi ngờ trôi ranh giới đoạn), chạy lệnh soi cửa sổ hẹp:
   ```bash
   python -B .agents/skills/novel-translator/scripts/aligner.py --peek <số_chương> --block <block_id> --radius 3
   ```
   - **Nếu là lỗi căn chỉnh (`aligner.py`):** Câu đối xứng nằm ngay ngoài ranh giới block trong cửa sổ `--peek` ➔ giữ nguyên văn bản (không xóa oan), ghi chú cảnh báo lệch block vào `summary`.
   - **Nếu là lỗi dịch thừa / dịch thiếu thật sự:** Vùng lân cận `_jp.txt` không có câu tương ứng (dịch bịa thêm) hoặc có câu JP bị bỏ sót trong `[số].md` ➔ tạo proposal cắt bỏ hoặc dịch bổ sung theo đúng hợp đồng Phép Trừ.

---

### Bước 2: Phẫu Thuật Song Ngữ Theo Phép Trừ (3-Step Subtractive Drill)

1. **Nạp bộ chuẩn cú pháp Audit (CHỈ chạy khi gặp câu nghi vấn):**
   - **Điều kiện gọi:** Chỉ chạy khi gặp câu nghi ngờ vi phạm **Trụ cột 1** (*lủng củng ngữ pháp tiếng Việt, bổ ngữ nhánh trái dài, chuỗi `て`, word-by-word sai nghĩa*) hoặc nghi ngờ **bồi cặp liên từ làm lệch nhịp 1:1** (Trụ cột 2). Nếu chương không có các câu nghi vấn này ➔ **bỏ qua bước này**.
   - **Lệnh gọi (chế độ Zero-Bleed):**
     ```bash
     python -B .agents/skills/novel-translator/scripts/sample_extractor.py --audit
     ```
     *(Hoặc chỉ xem nguyên tắc nhịp `-r` / một mục cụ thể `-s <số mục> --syntax`; tuyệt đối không nạp theo nhóm bối cảnh `1..4` và không chép từ lóng/thành ngữ từ ví dụ sang `proposed_text`).*

2. **Thực hiện 3 bước đối chiếu trong `<thought>` cho từng đoạn nghi vấn:**
   - **Bước 2.1 — Soi gốc JP (`[Gốc JP]`):** Đếm số mệnh đề, xác định cấp độ từ vựng và sắc thái gốc.
   - **Bước 2.2 — Chỉ điểm lỗi của `vi_text` (`[Lỗi của vi_text]`):** Đối chiếu theo **5 Trụ cột** và chốt chặn phân biệt *sát gốc 1:1 vs. word-by-word lỗi* tại `references/style-audit-rubric.md` để chỉ rõ từ thừa, giải nghĩa ngầm, từ nâng cấp Hán-Việt, từ láy/thành ngữ tự bịa hoặc lỗi cú pháp/sai nghĩa. Nếu không chỉ ra được lỗi cụ thể ➔ bỏ qua (`No False-Positive Edits`).
   - **Bước 2.3 — Chốt `proposed_text` bằng Phép Trừ (`[Chốt proposed_text]`):** Cắt bỏ toàn bộ phần thừa / hạ cấp từ vựng về mức phổ thông tương ứng 1:1 với `jp_text`.

3. **Rà soát nhanh trong `<thought>` trước khi xuất JSON:**
   - `proposed_text` ngắn hơn hoặc bằng `current_text` theo Phép Trừ (ngoại lệ nếu sửa lỗi dịch thiếu ý, sai nghĩa, hoặc khôi phục thành phần ngữ pháp/sắc thái gốc bị gọt quá đà gây tối nghĩa) và giữ đúng nghĩa gốc *(tỷ lệ `Length Ceiling <= 0.88` là `số từ VI / số ký tự JP`, sẽ được `linter.py --audit` tự động đối chiếu ở Bước 3)*.
   - Đã loại sạch từ bồi, từ láy tự bịa (khi không có `オノマトペ`) và từ ngữ nâng cấp/kiếm hiệp/AI-isms.
   - Khớp đúng `style_nuances` (danh xưng, kính ngữ, quy chuẩn định danh); riêng đề xuất cho tiêu đề (`block_id: 0`) bắt buộc giữ tiền tố `# Chương [số]: ` và quy chuẩn viết hoa chuẩn.
   - Điền `reason` và `reference` đúng quy chuẩn tại `references/style-audit-rubric.md`. Riêng đối với **Trụ cột 1** (hoặc khóa nhịp 1:1) có đối chiếu `sample_extractor.py`, bắt buộc ghi rõ **Số Mục kèm Chỉ mục ví dụ đối chiếu cụ thể** (`human-samples.md Mục X.Y / 15B.x / 17A.x (Ví dụ: "..." - <tên kỹ thuật>)`) nhận được từ script, kết hợp với đầu mục `style-guide.md Mục 11` (`11.1`/`11.2`/`11.3` hoặc `Khóa nhịp 1:1`) hoặc `anti-ai-guide.md: Bảng 1` vào trường `reference`.

---

### Bước 3: Đóng Gói, Kiểm Định & Bàn Giao

1. **Đóng gói JSON:** Tạo cấu trúc đề xuất theo `scripts/report-schema.json`.
2. **Ghi file trước:** Dùng `write_file` lưu toàn bộ JSON vào `.agents/resources/<file_vi>.audit.json`.
3. **Kiểm định 1 lần bằng Linter:**
   ```bash
   python -B .agents/skills/novel-translator/scripts/linter.py --audit .agents/resources/<file_vi>.audit.json
   ```
   Nếu có `Proposal #X` vi phạm từ cấm hoặc cấu trúc, dùng `write_file` sửa lại trực tiếp trong `.audit.json` và chạy lại lệnh `--audit` cho tới khi đạt `✅ [SUCCESS] 0 lỗi!`.
4. **Bàn giao:** Gửi tín hiệu hoàn tất ngắn gọn qua `send_message` theo đúng hợp đồng đầu ra tại `novel-editor.md`.
