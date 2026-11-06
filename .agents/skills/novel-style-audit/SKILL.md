---
name: novel-style-audit
description: Kỹ năng kiểm toán văn phong Light Novel độc lập, soi chiếu nhịp thở câu văn, phân tích song ngữ qua Scene Blocks và đề xuất các phương án nâng tầm bản dịch theo chuẩn dịch giả con người.
---

# Kỹ Năng Kiểm Toán Văn Phong Light Novel (Novel Style Audit Skill)

Kỹ năng này cung cấp quy trình và hướng dẫn chi tiết từng bước cho Subagent `novel-editor` thực thi việc soi chiếu, phân tích song ngữ và nâng tầm câu văn bản dịch sau khi đã vượt qua Linter cơ học.

---

## 1. Cấu Trúc Tài Nguyên Kỹ Năng

- **`scripts/report-schema.json`**: Schema JSON chuẩn ràng buộc cấu trúc dữ liệu báo cáo gửi qua `send_message`.
- **`references/style-audit-rubric.md`**: Sổ tay nghiệp vụ hướng dẫn nhận diện lỗi văn phong, kỹ thuật nâng tầm kèm ví dụ đối chiếu và quy chuẩn điền trường tham chiếu.

---

## 2. Quy Trình Thực Thi 3 Bước

```mermaid
flowchart TD
    S1["Bước 1: Tiếp Nhận & Đọc Dữ Liệu Song Ngữ (*.aligned.json)"] --> S2["Bước 2: Soi Chiếu Tiêu Chí & Chọn Lọc Top 3 - 7 Điểm Đắt Giá"]
    S2 --> S3["Bước 3: Đóng Gói Payload JSON & Gửi Về Cho Main Agent"]
```

### Bước 1: Tiếp Nhận & Đọc Dữ Liệu Song Ngữ Phân Đoạn
1. Main Agent đã phân đoạn song ngữ và tạo file: `<file_vi>.aligned.json` (chứa toàn bộ 100% các Scene Blocks song ngữ của cả chương, không cắt xén). Ngoài ra, Main Agent còn cung cấp file nguyên tác tiếng Nhật đầy đủ `<file_vi>_jp.txt` và file bản dịch tiếng Việt `<file_vi>.md`.
2. Subagent sử dụng công cụ `read_file` đọc toàn bộ file `<file_vi>.aligned.json`. Nếu cần kiểm tra thêm ngữ cảnh rộng, có thể đọc thêm `<file_vi>_jp.txt` hoặc `<file_vi>.md`.
3. Nắm bắt ngữ cảnh từng Scene Block: đối chiếu trực tiếp đoạn tiếng Nhật gốc (`jp_text`) với đoạn tiếng Việt tạm dịch (`vi_text`) kèm vị trí dòng chuẩn xác (`vi_start_line`, `vi_end_line`).

### Bước 2: Soi Chiếu Nghiệp Vụ & Chọn Lọc Top 3 - 7 Đề Xuất Đắt Giá
1. Sử dụng công cụ `read_file` tra cứu sổ tay nghiệp vụ tại `references/style-audit-rubric.md`.
2. Đối chiếu động với các tài liệu tham chiếu của dự án:
   - `.agents/references/human-samples.md` (tìm phân cảnh mẫu có cảm xúc hoặc bối cảnh tương đồng).
   - `.agents/references/anti-ai-guide.md` (áp dụng kỹ thuật ngắt nhịp định mệnh, kho từ láy thuần Việt).
   - `.agents/references/relationships.md` (kiểm tra sắc thái xưng hô và quan hệ nhân vật).
3. Tự mình rà soát toàn bộ các Scene Blocks trong chương để tìm ra các điểm nghẽn văn phong theo 4 hướng nâng tầm:
   - **Nhịp điệu câu văn:** Tách câu ghép lê thê bằng phẳng thành các câu ngắn, câu cụt dứt khoát tạo kịch tính.
   - **Khẩu ngữ nhân vật chính (Kenji):** Đưa độc thoại nội tâm về đúng chất tếu táo, thực tế, hóm hỉnh.
   - **Đối thoại tự nhiên:** Bổ sung thán từ, trợ từ cảm thán của giao tiếp đời thường hiện đại.
   - **Từ tượng hình & Từ láy thuần Việt:** Thay thế các tính từ chung chung bằng từ láy gợi thanh/gợi hình đắt giá.
4. **Nguyên tắc chọn lọc:** Chỉ chọn ra từ 3 đến tối đa 7 câu đinh có tác dụng nâng tầm rõ rệt nhất. Bỏ qua các câu đã đạt chất lượng khá.

### Bước 3: Đóng Gói Payload JSON, Lưu File Audit & Gửi Về Main Agent
1. Chuẩn hóa danh sách đề xuất thành khối JSON theo schema tại `scripts/report-schema.json`.
2. Thiết lập chính xác 2 trường quan trọng cho mỗi đề xuất:
   - `reason`: Nêu rõ khuyết điểm hoặc lý do cần sửa đổi.
   - `reference`: Điền tên đầu mục tham chiếu từ `human-samples.md` / `anti-ai-guide.md`, hoặc chỉ mục Trụ cột tương ứng theo hướng dẫn tại `references/style-audit-rubric.md`.
3. **Lưu file JSON thực thụ:** Gọi công cụ `write_file` lưu toàn bộ khối JSON này vào file `<file_vi>.audit.json` (ví dụ: `31.audit.json`) tại thư mục gốc workspace.
4. **Gửi bàn giao:** Gọi công cụ `send_message` gửi duy nhất khối JSON nguyên khối về cho Main Agent (không gửi thêm bất kỳ văn bản chào hỏi hay Markdown phụ nào).
