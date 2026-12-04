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
    S1["Bước 1: Tiền Kiểm Song Ngữ & Nạp Ngữ Cảnh (*.aligned.json)"] --> S2["Bước 2: Đối Chiếu Việt và Nhật"]
    S2 --> S3["Bước 3: Lưu *.audit.json, Chạy Linter --audit & Gửi Tín Hiệu"]
```

### Bước 1: Tiền Kiểm Song Ngữ & Nạp Ngữ Cảnh

1. **Nạp tài liệu quy chuẩn nội bộ kỹ năng (nếu chưa đọc trong phiên):**
   Đọc `references/style-audit-rubric.md` (5 Trụ cột & tiêu chí bắt lỗi), `scripts/report-schema.json` (cấu trúc JSON đầu ra) và `.agents/references/expression-guide.md` (toàn bộ nguyên tắc, các kỹ thuật diễn đạt về cú pháp, nhịp, giọng tường thuật kèm mẫu đại diện) trước khi bắt đầu soi chiếu.

2. **Khởi chạy Radar Tiền Kiểm Song Ngữ:**
   Chạy lệnh từ gốc workspace:
   ```bash
   python -B .agents/skills/novel-translator/scripts/linter.py --aligned .agents/resources/<file_vi>.aligned.json
   ```
   Radar sẽ chỉ điểm:
   - Quy chuẩn văn phong đặc thù của chương (`style_nuances`).
   - Các Scene Block hoặc **từng đoạn cụ thể** kích hoạt cảnh báo Trần trên (`> 0.88`, nghi bôi chữ) hoặc Sàn dưới (`< 0.42`, nghi gọt quá đà), cùng cảnh báo lệch số đoạn nếu có.
   - Các Scene Block còn sót từ cấm (nếu có).

3. **Tra cứu bổ sung on-demand qua CLI (chỉ chạy khi gặp nghi vấn về văn phong):**
   - **Quy chuẩn văn phong (`style-guide.md`):**
     ```bash
     python -B .agents/skills/novel-translator/scripts/style_extractor.py [danh sách số mục]
     ```
     *(Xem chỉ mục: `python -B .agents/skills/novel-translator/scripts/style_extractor.py --list`).*
   - **Phạm vi tên riêng & thuật ngữ:** BTV mặc định giữ nguyên tên nhân vật và thuật ngữ mà Main Agent đã sử dụng nhất quán; không chạy tra cứu cơ sở dữ liệu thực thể (`entity_recorder.py`) hay tiền lệ chương trước (`Select-String`) để dồn toàn bộ tập trung vào đối chiếu nghĩa, cú pháp, nhịp câu và chống tô vẽ trên cặp JP–VI.
   *(Nếu cần tra cứu cờ mở rộng, lưu ý dấu nháy PowerShell hoặc kiểm tra quyền thực thi lệnh trước khi chạy lệnh mới, đọc `.agents/references/tooling-guide.md`; nếu script lỗi, báo lại cho Main Agent qua công cụ trao đổi của môi trường, không tự mở đọc tài liệu cấm).*

4. **Đọc dữ liệu song ngữ:** Đọc `.agents/resources/<file_vi>.aligned.json` để đối chiếu toàn bộ 100% các block hiện có, gồm Block #0 khi có tiêu đề đối chiếu. Cần rà kỹ các Scene Block bị Radar đánh dấu nhưng bắt buộc kiểm tra đầy đủ tất cả các block còn lại và xuất **toàn bộ mọi vị trí phát hiện lỗi** (không giới hạn số lượng đề xuất).

5. **Xử lý khi phát hiện lệch đoạn (`Paragraph Mismatch`):**
   Nếu trong một `block_id` thấy số đoạn `jp_text` và `vi_text` không khớp nhau (hoặc nghi ngờ trôi ranh giới đoạn), chạy lệnh soi cửa sổ hẹp:
   ```bash
   python -B .agents/skills/novel-translator/scripts/aligner.py --peek <số_chương> --block <block_id> --radius 3
   ```
   - **Nếu là lỗi căn chỉnh (`aligner.py`):** Câu đối xứng nằm ngay ngoài ranh giới block trong cửa sổ `--peek` ➔ giữ nguyên văn bản (không xóa oan), ghi chú cảnh báo lệch block vào `summary`.
   - **Nếu là lỗi dịch thừa / dịch thiếu thật sự:** Vùng lân cận `_jp.txt` không có câu tương ứng (dịch bịa thêm) hoặc có câu JP bị bỏ sót trong `[số].md` ➔ tạo proposal cắt bỏ hoặc dịch bổ sung theo đúng hợp đồng Phép Trừ.

---

### Bước 2: Đọc Hiểu Đơn Ngữ & Phẫu Thuật Song Ngữ (2-Track Audit Drill)

1. **Tra kỹ thuật và mẫu đối chiếu khi có chỗ nghi vấn.**
   - *Lỗi cú pháp/sắc thái theo `expression-guide.md` (`Mục 1.1–3.1`):* **bắt buộc** gọi `sample_extractor.py -s <mã mẫu tương ứng> --syntax` hoặc `style_extractor.py --technique <mã>` để đối chiếu ví dụ JP–VI trước khi chốt `proposed_text`.
   - *Lỗi Trụ cột 1, 2, 4 ngoài `expression-guide.md` nhưng có mẫu chuẩn* (thoát word-by-word `3.1`, chống bôi vẽ `8`, tinh giản hành chính/danh từ hóa `9.2`, khóa nhịp chống bồi liên từ `15A`, tách vế nhượng bộ `17A.1`, lược đuôi đệm & quy chiếu thừa trong thoại `20`): có thể chạy `sample_extractor.py --list` để tra mục lục tiểu mục khi cần tìm mã mẫu khớp, rồi gọi `sample_extractor.py -s <mã tiểu mục> --syntax` để đối chiếu trước khi chốt `proposed_text` (hoặc `sample_extractor.py --audit` khi cần rà nhiều kỹ thuật cùng lúc).
   - *Các lỗi sai nghĩa thuần túy, từ cấm cơ học (Trụ cột 3, 5) hoặc dấu câu/kính ngữ (`style-guide.md`):* không cần tra `human-samples.md`. Kiểm tra bằng chứng về nhịp và giọng ngay trong JP trước khi sửa.
   - *Chốt chặn cách ly biểu cảm:* Chỉ học nguyên lý nhận diện lỗi và cách gọt/đặt vế từ ví dụ mẫu; tuyệt đối không sao chép từ lóng hay khẩu khí đặc thù của bài mẫu sang bối cảnh khác.

2. **Thực hiện quy trình đối chiếu cho từng đoạn nghi vấn:**
   - **Bước 2.0 — Đọc hiểu đơn ngữ tiếng Việt (`[Đọc xuôi VI]`):** Trước khi so từng chữ với bản Nhật, đọc riêng `vi_text` như một độc giả Việt bình thường để phát hiện mọi cụm từ ghép gượng/vô nghĩa, sai kết hợp từ, thiếu từ chức năng nối vế hoặc đứt mạch ngữ pháp (kể cả khi câu ngắn và sạch từ cấm của `linter.py`).
   - **Bước 2.1 — Soi gốc JP (`[Gốc JP]`)** xác định từng ý, chủ thể, quan hệ giữa các vế, điểm nhấn và sắc thái. Đối chiếu đủ các câu gốc liên quan nếu đề xuất gộp hoặc tách câu.
   - **Bước 2.2 — Chỉ điểm lỗi của `vi_text` (`[Lỗi của vi_text]`)** theo 5 Trụ cột tại `references/style-audit-rubric.md`. Xét cả câu và các câu liền kề trong đoạn. Giữ bản Việt đã đúng nghĩa và tự nhiên trong mạch. Nếu câu đứng riêng đã ổn nhưng làm đoạn lặp hoặc ngắt mạch, chỉ ra chỗ vướng trước khi đề xuất sửa.
   - **Bước 2.3 — Chốt `proposed_text` (`[Chốt proposed_text]`)** theo rubric. Với lỗi cú pháp thuộc Trụ cột 1, có thể tách, đảo, gộp, đổi dấu ngắt hoặc diễn đạt lại. Nêu chỗ vướng cụ thể và kiểm lại nghĩa, giọng và quan hệ giữa các vế.

3. **Rà soát nhanh trước khi xuất JSON:**
   - Kiểm độ dài theo rubric. Đề xuất Trụ cột 2–5 phải ngắn hơn hoặc bằng `current_text`. Đề xuất Trụ cột 1 có thể dài hơn để sửa nghĩa hoặc cú pháp. Rà lại theo nguyên tác khi linter cảnh báo dung lượng rồi giữ cách diễn đạt đủ nghĩa, tự nhiên.
   - Đã loại sạch từ bồi, từ láy tu từ/tượng thanh tự bịa (vẫn giữ nguyên từ láy từ vựng phổ thông mang đúng nghĩa gốc) và từ ngữ nâng cấp/kiếm hiệp/AI-isms.
   - Giữ nguyên tên nhân vật và thuật ngữ bản dịch đang dùng nhất quán; chỉ sửa xưng hô, hậu tố kính ngữ hoặc dấu câu đặc thù khi thấy lệch rõ rệt ngay trên ngữ cảnh JP–VI và `style_nuances` (như nhầm vai nói làm ngược đại từ, dịch `様` thành 'đại nhân'); riêng đề xuất cho tiêu đề (`block_id: 0`) bắt buộc giữ tiền tố `# Chương [số]: ` và quy chuẩn viết hoa chuẩn.
   - Điền `reason` và `reference` theo rubric. Dẫn mã kỹ thuật trong `expression-guide.md` khi áp dụng hướng dẫn về cú pháp, nhịp hoặc sắc thái; với mọi đề xuất đã đối chiếu mẫu ở Bước 2.1 (thuộc `Mục 1.1–3.1` hoặc các mẫu chuẩn Trụ cột 1, 2, 4), ghi kèm mã `human-samples.md Mục <mã>` vào `reference`.

---

### Bước 3: Đóng Gói, Kiểm Định & Bàn Giao

1. **Đóng gói JSON:** Dùng [schema audit](scripts/report-schema.json). Ghi `aligned_sha256` từ đúng file căn chỉnh lúc bắt đầu đối chiếu, ví dụ `(Get-FileHash -Algorithm SHA256 -LiteralPath .agents/resources/[số].aligned.json).Hash.ToLowerInvariant()` trong PowerShell. Khi không có đề xuất, ghi `"proposals": []` và tóm tắt mục đã rà. Nếu file căn chỉnh đổi trong lúc làm, đọc và audit lại bản hiện tại.
2. **Ghi file trước:** Lưu toàn bộ JSON vào `.agents/resources/<file_vi>.audit.json`.
3. **Kiểm định 1 lần bằng Linter:**
   ```bash
   python -B .agents/skills/novel-translator/scripts/linter.py --audit .agents/resources/<file_vi>.audit.json
   ```
   Nếu linter báo `[FAILED]`, sửa lỗi trong `.audit.json` và chạy lại. Với `[PASSED WITH WARNINGS]`, đối chiếu các cảnh báo theo rubric rồi giữ đề xuất đã đạt. Có thể bàn giao sau khi hết lỗi và đã rà các cảnh báo.
4. **Bàn giao:** Gửi tín hiệu hoàn tất ngắn gọn qua công cụ trao đổi của môi trường theo đúng hợp đồng đầu ra tại `novel-editor.md`.
