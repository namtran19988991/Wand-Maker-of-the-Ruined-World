---
name: artifact-reporting
description: >-
  Cẩm nang và quy chuẩn xuất báo cáo đề xuất nâng tầm văn phong qua Native Artifact của Antigravity IDE (.md)
  kèm tham số ArtifactMetadata và checkbox tương tác, tận dụng Document Viewer chuyên dụng và loại bỏ hoàn toàn
  hiện tượng in bảng dài làm tràn khung chat (No Double-Summary).
---

# CẨM NĂNG XUẤT BÁO CÁO QUA NATIVE ARTIFACTS CỦA ANTIGRAVITY IDE

Kỹ năng này quy chuẩn hóa việc tạo và trình bày báo cáo kiểm toán văn phong thông qua **cơ chế Native Artifact chính thức của Antigravity IDE**, hiển thị trên Document Viewer chuyên biệt của giao diện, loại bỏ việc tạo file rác trong workspace và chống tràn khung Chat.

---

## 1. Bản Chất Kỹ Thuật Của Native Artifact

Một tài liệu chỉ được Antigravity IDE kích hoạt thành **Native Artifact** khi đáp ứng đủ 2 điều kiện:
1. **Đường dẫn (Path):** BẮT BUỘC lưu trong thư mục Artifact chuyên dụng của cuộc trò chuyện:
   `<appDataDir>/brain/<conversation-id>/audit_report_chapter_[số].md`
   *(Tuyệt đối không lưu các file báo cáo này vào thư mục gốc workspace dự án để tránh gây rác cây thư mục mã nguồn).*
2. **Khai báo `ArtifactMetadata` bắt buộc:** Khi gọi công cụ `write_file`, BẮT BUỘC phải đính kèm tham số `ArtifactMetadata`:
   ```json
   {
     "UserFacing": true,
     "RequestFeedback": true,
     "Summary": "Báo cáo đề xuất nâng tầm văn phong Chương [số] từ Biên tập viên"
   }
   ```
   - `UserFacing: true`: Cho phép IDE hiển thị tài liệu này trực tiếp lên tab xem trước (Document Viewer) cho Người Dùng.
   - `RequestFeedback: true`: IDE kích hoạt cơ chế nhận phản hồi và nút tương tác phê duyệt.

---

## 2. Quy Chuẩn Trình Bày Nội Dung Trong Native Artifact

Nội dung báo cáo Native Artifact được định dạng Markdown chuẩn, sử dụng hệ thống checkbox `- [ ]` để người dùng tiện theo dõi và đánh giá từng đề xuất:

```markdown
# Báo Cáo Đề Xuất Nâng Tầm Văn Phong - Chương [số]

> **Đánh giá tổng quan của Biên tập viên:**  
> <Nội dung summary từ [số].audit.json>

### 📊 Thống Kê Đề Xuất
- **Tổng số đề xuất:** [X] mục (từ 10 đến 20 mục).
- **Học tập từ human-samples.md:** [Y] mục (chiếm [Z]% ≥ 40-50%).
- **Quy định 4 Trụ Cột & Anti-AI Guide:** [W] mục.

---

## Danh Sách Chi Tiết Các Đề Xuất Nâng Tầm

- [ ] **#1 (Dòng ~...)**: [Tóm tắt lỗi hoặc điểm nghẽn]
  - **Hiện tại:** `...`
  - **Đề xuất nâng tầm:** `...`
  - **Lý do cải thiện:** ...
  - **Tham chiếu:** ...

- [ ] **#2 (Dòng ~...)**: ...
  - **Hiện tại:** `...`
  - **Đề xuất nâng tầm:** `...`
  - **Lý do cải thiện:** ...
  - **Tham chiếu:** ...

*(Liệt kê từ 10 đến 20 đề xuất)*

---

## Hướng Dẫn Phê Duyệt

Người dùng có thể phản hồi trực tiếp trong khung Chat:
- `"Áp dụng tất cả"` (Duyệt toàn bộ các đề xuất)
- `"Áp dụng #1, #3, #7"` (Chỉ duyệt các mục được chỉ định)
- `"Giữ nguyên"` (Bỏ qua toàn bộ đề xuất)
```

---

## 3. Quy Tắc Phản Hồi Trong Chat (Chống Tràn Chat - No Double-Summary)

Sau khi tạo Native Artifact thành công, Main Agent tuân thủ nghiêm ngặt:
- **TUYỆT ĐỐI CẤM** paste lại toàn bộ danh sách đề xuất vào khung Chat.
- **Khung Chat CHỈ xuất thông báo ngắn gọn 3-5 dòng:**
  1. Clickable Link mở Native Artifact:
     `👉 Đã lập Báo cáo đề xuất nâng tầm văn phong tại: [audit_report_chapter_[số].md](file:///<artifactDir>/audit_report_chapter_[số].md)`
  2. Tóm tắt ngắn gọn nhận xét của Biên tập viên (1-2 câu).
  3. Gợi ý cú pháp phản hồi duyệt (`"Áp dụng tất cả"`, `"Áp dụng #1, #3"`...).
  4. **CHỐT CHẶN CƯỠNG CHẾ (HARD STOP):** Kết thúc turn ngay lập tức, không gọi thêm bất kỳ công cụ nào để đợi phản hồi từ Người Dùng.
