---
name: novel-style-audit
description: Kỹ năng kiểm toán văn phong Light Novel độc lập, soi chiếu nhịp thở câu văn, phân tích song ngữ qua Scene Blocks và đề xuất các phương án nâng tầm bản dịch theo chuẩn dịch giả con người.
---

# Kỹ Năng Kiểm Toán Văn Phong Light Novel (Novel Style Audit Skill)

Kỹ năng này cung cấp quy trình và hướng dẫn chi tiết từng bước cho Subagent `novel-editor` thực thi việc soi chiếu, phân tích song ngữ và nâng tầm câu văn bản dịch sau khi đã vượt qua Linter cơ học.

---

## 1. Cấu Trúc Tài Nguyên Kỹ Năng

- **`scripts/report-schema.json`**: Schema JSON chuẩn ràng buộc cấu trúc dữ liệu lưu tại file `[số].audit.json`.
- **`references/style-audit-rubric.md`**: Sổ tay nghiệp vụ hướng dẫn nhận diện lỗi văn phong, tỷ lệ học tập `human-samples.md` bắt buộc và quy chuẩn điền trường tham chiếu.

---

## 2. Quy Trình Thực Thi 3 Bước

```mermaid
flowchart TD
    S1["Bước 1: Tiếp Nhận & Đọc Dữ Liệu Song Ngữ (*.aligned.json)"] --> S2["Bước 2: Soi Chiếu Tiêu Chí & Chọn Lọc 10 - 20 Đề Xuất (≥40% human-samples)"]
    S2 --> S3["Bước 3: Lưu File *.audit.json & Gửi Tín Hiệu Ngắn Qua send_message"]
```

### Bước 1: Tiếp Nhận & Đọc Dữ Liệu Song Ngữ Phân Đoạn
1. Main Agent đã phân đoạn song ngữ và tạo file: `.agents/resources/<file_vi>.aligned.json` (chứa toàn bộ 100% các Scene Blocks song ngữ của cả chương, không cắt xén). Ngoài ra, Main Agent còn cung cấp file nguyên tác tiếng Nhật đầy đủ `.agents/resources/<file_vi>_jp.txt` và file bản dịch tiếng Việt `<file_vi>.md`.
2. Subagent sử dụng công cụ `read_file` đọc toàn bộ file `.agents/resources/<file_vi>.aligned.json`. Nếu cần kiểm tra thêm ngữ cảnh rộng, có thể đọc thêm `.agents/resources/<file_vi>_jp.txt` hoặc `<file_vi>.md`.
3. Nắm bắt ngữ cảnh từng Scene Block: đối chiếu trực tiếp đoạn tiếng Nhật gốc (`jp_text`) với đoạn tiếng Việt tạm dịch (`vi_text`) kèm vị trí dòng chuẩn xác (`vi_start_line`, `vi_end_line`).

### Bước 2: Soi Chiếu Nghiệp Vụ & Chọn Lọc 10 - 20 Đề Xuất Đắt Giá
1. Sử dụng công cụ `read_file` tra cứu sổ tay nghiệp vụ tại `references/style-audit-rubric.md`.
2. Đối chiếu động với các tài liệu tham chiếu của dự án:
   - `.agents/references/human-samples.md` (tìm phân cảnh mẫu có cảm xúc hoặc bối cảnh tương đồng).
   - `.agents/references/anti-ai-guide.md` (áp dụng kỹ thuật ngắt nhịp định mệnh, kho từ láy thuần Việt).
   - `.agents/references/relationships.md` (kiểm tra sắc thái xưng hô và quan hệ nhân vật).
3. Tự mình rà soát toàn bộ các Scene Blocks trong chương để tìm ra các điểm nghẽn văn phong theo 4 hướng nâng tầm:
   - **Nhịp điệu câu văn:** Tách câu ghép lê thê bằng phẳng thành các câu ngắn, câu cụt dứt khoát tạo kịch tính (theo mỏ neo ngắt câu cụt của `human-samples.md`).
   - **Khẩu ngữ nhân vật chính (Kenji):** Đưa độc thoại nội tâm về đúng chất tếu táo, thực tế, hóm hỉnh (theo mỏ neo độc thoại nội tâm tếu táo của `human-samples.md`).
   - **Đối thoại tự nhiên:** Bổ sung thán từ, trợ từ cảm thán của giao tiếp đời thường hiện đại.
   - **Từ tượng hình & Từ láy thuần Việt:** Thay thế các tính từ chung chung bằng từ láy gợi thanh/gợi hình đắt giá.
4. **Quy mô đề xuất:** Chọn lọc từ **10 đến tối đa 20 đề xuất** nâng tầm đắt giá nhất.
5. **CHỈ THỊ CƯỠNG CHẾ TỶ LỆ HỌC TẬP:** **Bắt buộc có ít nhất 40% đến 50% số đề xuất** được lấy cảm hứng và tham chiếu trực tiếp từ các phân cảnh mẫu vàng trong `human-samples.md`.

### Bước 3: Đóng Gói Payload JSON, Lưu File Audit & Gửi Tín Hiệu Bàn Giao
1. Chuẩn hóa danh sách đề xuất thành khối JSON theo schema tại `scripts/report-schema.json`.
2. Thiết lập chính xác 2 trường quan trọng cho mỗi đề xuất:
   - `reason`: Nêu rõ khuyết điểm hoặc lý do cần sửa đổi.
   - `reference`: Điền tên đầu mục tham chiếu từ `human-samples.md` (ví dụ: `human-samples.md: Mẫu độc thoại nội tâm tếu táo`), `anti-ai-guide.md`, hoặc chỉ mục Trụ cột tương ứng theo hướng dẫn tại `references/style-audit-rubric.md`.
3. **Lưu file JSON thực thụ:** Gọi công cụ `write_file` lưu toàn bộ khối JSON đầy đủ này vào file `.agents/resources/<file_vi>.audit.json` (ví dụ: `.agents/resources/32.audit.json`) tại thư mục tài nguyên dự án.
4. **Gửi tín hiệu ngắn bàn giao qua `send_message` (Tiết kiệm Token):**
   - **TUYỆT ĐỐI KHÔNG** gửi lại toàn bộ mảng `proposals` qua `send_message`.
   - **CHỈ GỬI** một khối JSON tín hiệu trạng thái ngắn gọn:
     ```json
     {
       "agent": "novel-editor",
       "chapter": 32,
       "status": "COMPLETED",
       "audit_file": ".agents/resources/32.audit.json",
       "total_proposals": 16,
       "summary": "Nhận xét tổng quan về văn phong chương (ngắn gọn 2 câu)"
     }
     ```
