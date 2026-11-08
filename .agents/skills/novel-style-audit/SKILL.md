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
1. Main Agent đã phân đoạn song ngữ và tạo file: `.agents/resources/<file_vi>.aligned.json` (chứa toàn bộ 100% các Scene Blocks song ngữ của cả chương, không cắt xén). Ngoài ra, Main Agent còn cung cấp file nguyên tác tiếng Nhật đầy đủ `.agents/resources/<file_vi>_jp.txt` và file bản dịch tiếng Việt `<file_vi>.md`.
2. Subagent sử dụng công cụ `read_file` đọc toàn bộ file `.agents/resources/<file_vi>.aligned.json`. Nếu cần kiểm tra thêm ngữ cảnh rộng, có thể đọc thêm `.agents/resources/<file_vi>_jp.txt` hoặc `<file_vi>.md`.
3. Nắm bắt ngữ cảnh từng Scene Block: đối chiếu trực tiếp đoạn tiếng Nhật gốc (`jp_text`) với đoạn tiếng Việt tạm dịch (`vi_text`) kèm vị trí dòng chuẩn xác (`vi_start_line`, `vi_end_line`).

### Bước 2: Soi Chiếu Nghiệp Vụ & Đề Xuất Sửa Đổi Tinh Gọn Sát Gốc
1. Sử dụng công cụ `read_file` tra cứu sổ tay nghiệp vụ tại `references/style-audit-rubric.md`.
2. Rà soát từng cặp đoạn song ngữ trong `aligned.json`. **Đề xuất sửa đổi khi và chỉ khi phát hiện:**
   - **Diễn đạt quá dài dòng, lê thê** so với câu gốc tiếng Nhật.
   - **Sử dụng quá nhiều từ biến tấu, tô vẽ quá đà**, chèn thêm nội dung hoặc làm sai lệch cảm xúc so với bản gốc.
   - **Sử dụng từ cấm** có trong `anti-ai-guide.md` hoặc cấu trúc Translationese đơ cứng.
3. **Quy tắc bất biến:**
   - **Tuyệt đối không cố gắng thay đổi cách diễn đạt của bản gốc:** Giữ nguyên văn phong mộc mạc của tác giả, không biến tấu nhân vật thành tếu táo/cà khịa quá đà khi bản gốc không có.
   - **Chỉ sử dụng khẩu ngữ hoặc từ láy khi bản gốc tiếng Nhật thực sự có từ tượng thanh hoặc ngữ khí tương đương; tuyệt đối không tự bịa thêm.**
   - **Mục đích tham khảo tài liệu:** Không ép số lượng đề xuất ảo hay nhồi nhét thành ngữ. Việc tham khảo `human-samples.md` và `anti-ai-guide.md` chỉ nhằm mục đích tinh gọn câu chữ khi cần thiết, tuyệt đối không dùng để tô vẽ thêm.

### Bước 3: Đóng Gói Payload JSON, Lưu File Audit & Gửi Tín Hiệu Bàn Giao
1. Chuẩn hóa danh sách đề xuất thành khối JSON theo schema tại `scripts/report-schema.json`.
2. Thiết lập chính xác 2 trường quan trọng cho mỗi đề xuất:
   - `reason`: Nêu rõ khuyết điểm hoặc lý do cần sửa đổi (diễn đạt dài dòng, tô vẽ biến tấu quá đà, dùng từ cấm).
   - `reference`: Điền chỉ mục Trụ cột tương ứng theo hướng dẫn tại `references/style-audit-rubric.md`.
3. **Lưu file JSON thực thụ:** Gọi công cụ `write_file` lưu toàn bộ khối JSON đầy đủ này vào file `.agents/resources/<file_vi>.audit.json` (ví dụ: `.agents/resources/34.audit.json`) tại thư mục tài nguyên dự án.
4. **Gửi tín hiệu ngắn bàn giao qua `send_message` (Tiết kiệm Token):**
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
