---
name: novel-translator
description: Quy trình dịch thuật và biên tập tiểu thuyết chuyên nghiệp (5-Pass Pipeline), bảo đảm giọng văn tự nhiên như người dịch, triệt tiêu văn phong AI, nhất quán thuật ngữ và tự động cập nhật danh xưng mới.
---

# Quy Trình Dịch Thuật Tiểu Thuyết Chuyên Nghiệp (Novel Translator Workflow)

Mỗi khi người dùng gửi một chương truyện yêu cầu dịch hoặc dùng lệnh dịch thuật, hãy tuân thủ nghiêm ngặt **Quy trình 5 Pha (5-Pass Pipeline)** sau đây:

---

## PHA 1: Tra Cứu, Khóa Ngữ Cảnh & Kích Hoạt Tư Duy (Context, Style & Pre-flight Priming)

1. **Xác định mốc thời gian, bối cảnh & xưng hô nhân vật:**
   - Xác định số thứ tự chương đang dịch.
   - Điều hướng tra cứu mốc tuổi tác, bước ngoặt quan hệ và cặp xưng hô tương ứng tại:
     👉 `.agents/references/relationships.md`
2. **Khóa thuật ngữ, danh xưng & chính sách chuyển ngữ (Diction Policy):**
   - Tra cứu danh xưng nhân vật tại:
     👉 `.agents/references/characters.md`
   - Tra cứu thuật ngữ, ma pháp, địa danh và chính sách chuyển ngữ (ưu tiên Hán-Việt thông dụng gợi hình, tránh Hán-Việt cổ, quy tắc chuyển dịch tương đương) tại:
     👉 `.agents/references/glossary.md`
   - Nếu trong chương xuất hiện thực thể mới chưa có trong từ điển: Tạm ghi nhận để cập nhật ở Pha 5.
3. **Định hình sắc thái & quy chuẩn phong cách đặc thù:**
   - Tra cứu các quy chuẩn biểu cảm, xử lý thoại ngọng/biến âm, ALL CAPS, đại từ dẫn chuyện và quy chuẩn định danh tại:
     👉 `.agents/references/style-guide.md`
4. **Kích hoạt tư duy tiền dịch thuật (Pre-flight Priming):**
   - Đọc và tra cứu cẩm nang chống dịch máy và văn mẫu người dịch:
     👉 `.agents/references/anti-ai-guide.md`
     👉 `.agents/references/human-samples.md`
   - **BẮT BUỘC thực hiện trong phần tư duy (`<thought>`):**
     - Liệt kê cụ thể 3-5 bẫy dịch máy / điểm nóng tiềm ẩn trong chương hiện tại (đối chiếu Bảng 1 & 2 của `anti-ai-guide.md`).
     - Chọn ít nhất 1-2 đoạn mẫu tương đồng trong `human-samples.md` làm "mỏ neo nhịp điệu" (Anchor).
     - Xác định trước chiến lược chuyển ngữ tự nhiên, đời thường và gãy gọn cho các điểm nóng này.

---

## PHA 2: Chuyển Ngữ Chính Xác & Đủ Ý (Accurate Translation)

- Chuyển ngữ đầy đủ 100% nội dung, giữ nguyên cấu trúc đoạn văn (cách nhau 1 dòng trống), đúng ngôi kể và tình tiết.
- Tuân thủ nghiêm ngặt quy chuẩn dấu câu và ký tự quy định tại `.agents/rules/01-translation-core.md`:
  - Thoại trực tiếp trong ngoặc kép `""`.
  - Suy nghĩ / nội tâm trong ngoặc đơn `()`.
  - Dấu `『』`: Tuyệt đối không để sót ký tự `『』` tiếng Nhật; chuyển đổi hoặc lược bỏ theo hướng dẫn tại `.agents/references/style-guide.md`.

---

## PHA 3: Biên Tập Gọt Giũa Giọng Văn Người Dịch (Polishing Pass - Anti-AI)

> [!IMPORTANT]
> Đây là bước then chốt để tạo nên sự khác biệt giữa AI dịch và Dịch giả con người.

- **Tuân thủ nguyên tắc:** Nắm vững 4 trụ cột bài trừ dịch máy tại `.agents/rules/02-anti-ai-style.md`.
- **Gọt giũa theo mỏ neo nhịp điệu:** Bám sát tinh thần của các đoạn mẫu đã neo ở Pha 1: câu văn đời thường, gãy gọn, giàu nhạc tính, triệt tiêu mọi từ ngữ đao to búa lớn hoặc cảm xúc bôi vẽ sến súa.
- **Tối ưu hóa cấu trúc:** Ngắt các câu ghép lê thê, biến đổi các liên từ cứng nhắc thành nhịp thở tự nhiên của tiếng Việt.

---

## PHA 4: Kiểm Định 2 Tầng (Linter Cơ Học & Subagent Style Auditor)

> [!IMPORTANT]
> Bản dịch bắt buộc phải vượt qua cả 2 tầng kiểm định: **Tầng 1 (Sạch từ cấm cơ học)** và **Tầng 2 (Nâng tầm văn phong bằng Subagent Editor)** trước khi hoàn tất.

### Bước 4.1: Kiểm Định Tầng 1 - Negative Linter Script Cơ Học
1. **Ghi file thô:** Dùng công cụ `write_file` lưu bản dịch vào file `[số].md`.
2. **Chạy Linter Script:**
   - Gọi công cụ `run_command` chạy:
     ```bash
     python .agents/skills/novel-translator/scripts/linter.py [số].md
     ```
   - Nếu phát hiện lỗi (`FAILED`), AI **bắt buộc** dùng `edit_file` sửa hết toàn bộ các dòng vi phạm rồi chạy lại script cho tới khi đạt `✅ [SUCCESS] 0 lỗi`.

### Bước 4.2: Kiểm Định Tầng 2 - Subagent `novel-editor` (Style Auditor)

1. **Chuẩn bị dữ liệu đầy đủ 100% & Triệu hồi Subagent:**
   - Main Agent dùng `write_file` lưu toàn bộ 100% nguyên tác JP do người dùng gửi vào file `[số]_jp.txt` (tuyệt đối không tóm tắt, không cắt bớt).
   - Dùng công cụ `run_command` chạy script căn chỉnh Scene Blocks song ngữ:
     ```bash
     python .agents/skills/novel-translator/scripts/aligner.py [số]_jp.txt [số].md [số].aligned.json
     ```
     Script sẽ tự động phân chia toàn bộ chương thành các Scene Blocks song ngữ chi tiết (100% nội dung).
   - Gọi `invoke_subagent` (TypeName: `novel-editor`, Role: `Senior Light Novel Editor` theo quy chuẩn tại `.agents/agents/novel-editor.md`) cung cấp đường dẫn các file: `[số].aligned.json`, `[số]_jp.txt`, và `[số].md`.
   - Subagent `novel-editor` (sử dụng skill `skills/novel-style-audit`) sẽ tự mình đối chiếu toàn bộ văn bản với `human-samples.md`, `anti-ai-guide.md`, trích xuất **từ 10 đến 20 phân đoạn đắt giá nhất** (đảm bảo ít nhất 40-50% học tập từ `human-samples.md`), lưu file JSON thực thụ `[số].audit.json` và gửi tín hiệu hoàn tất ngắn gọn qua `send_message`.

2. **Xuất Native Artifact Báo Cáo Kèm Checkbox & Chốt Chặn Phê Duyệt:**
   - Kích hoạt kỹ năng `artifact-reporting`:
     * Main Agent dùng `read_file` đọc file dữ liệu `[số].audit.json`.
     * Dùng công cụ `write_file` tạo file **Native Artifact** chính thức của Antigravity IDE tại đường dẫn:
       `<artifactDir>/audit_report_chapter_[số].md`
       với tham số bắt buộc:
       ```json
       "ArtifactMetadata": {
         "UserFacing": true,
         "RequestFeedback": true,
         "Summary": "Báo cáo đề xuất nâng tầm văn phong Chương [số] từ Biên tập viên"
       }
       ```
     * Trong Native Artifact, mỗi đề xuất được trình bày rõ ràng kèm ô checkbox `- [ ]` để người dùng dễ dàng theo dõi và đối chiếu trên Document Viewer của IDE.
   - **Quy tắc No Double-Summary (Chống Tràn Khung Chat):**
     * **TUYỆT ĐỐI KHÔNG** paste lại toàn bộ danh sách 10-20 đề xuất dài dòng vào khung Chat.
     * Main Agent chỉ xuất thông báo súc tích ngắn gọn (tối đa 4-5 dòng) trong Chat:
       ```markdown
       Tôi đã tiếp nhận kết quả kiểm toán từ Biên tập viên (gồm [X] đề xuất nâng tầm văn phong).
       👉 Báo cáo chi tiết kèm checkbox đã được tạo tại Native Artifact: [audit_report_chapter_[số].md](file:///<artifactDir>/audit_report_chapter_[số].md)

       > **Nhận xét tổng quan:** <summary ngắn từ subagent>

       Bạn có thể mở Document Viewer xem chi tiết và phản hồi trực tiếp tại đây:
       - `"Áp dụng tất cả"`
       - `"Áp dụng #1, #3, #7"`
       - `"Giữ nguyên"`
       ```
   - **CHỐT CHẶN CƯỠNG CHẾ (HARD STOP):**
     > [!CAUTION]
     > Main Agent **BẮT BUỘC DỪNG LƯỢT (KẾT THÚC TURN) NGAY LẬP TỨC**. Tuyệt đối **CẤM** tự ý gọi `edit_file` cập nhật `[số].md` khi chưa có phản hồi phê duyệt của Người Dùng!

3. **Thực thi chỉnh sửa theo ý kiến người dùng (Ở Lượt Chat Tiếp Theo):**
   - Chỉ khi người dùng phản hồi xác nhận lựa chọn ở lượt tiếp theo (hoặc xác nhận đã tích chọn trên file `[số].report.md`), Main Agent mới dùng `edit_file` cập nhật các câu đã duyệt vào file `[số].md`.
   - Chạy lại `python .agents/skills/novel-translator/scripts/linter.py [số].md` để bảo đảm sau khi biên tập văn bản vẫn đạt 0 lỗi.
4. **Đối chiếu QA Checklist:** Đọc `.agents/skills/novel-translator/checklist.md` và rà soát lần cuối qua 7 tiêu chí trước khi hoàn tất Pha 5.

---

## PHA 5: Báo Cáo Hoàn Tất & Tự Động Cập Nhật (Export & Dynamic Auto-Record)

1. **Báo cáo kết quả:**
   - Phản hồi khung chat gồm câu xác nhận chuẩn quy định tại `.agents/rules/01-translation-core.md` (Mục 3), đính kèm bằng chứng output từ Linter (0 lỗi) và tóm tắt công việc đã thực hiện.
2. **Tự động cập nhật dữ liệu mới (Dynamic Auto-Record):**
   - Nếu chương có nhân vật mới phát sinh → Bổ sung vào:
     👉 `.agents/references/characters.md`
   - Nếu có xưng hô tương tác mới → Bổ sung vào:
     👉 `.agents/references/relationships.md`
     *(LƯU Ý BẮT BUỘC: Tuyệt đối không dùng dấu gạch chéo `/` ở cột đại từ đối thoại. Chỉ chọn 1 cách xưng hô cố định duy nhất; các biến thể độc thoại/dẫn chuyện đưa vào cột Ghi chú).*
   - Nếu có thuật ngữ ma pháp/địa danh/tổ chức mới → Bổ sung vào:
     👉 `.agents/references/glossary.md`
