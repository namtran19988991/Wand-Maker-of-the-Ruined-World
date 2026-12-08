---
name: translation-learner
description: Quy trình đối chiếu bản dịch người dùng đã hiệu đính, trích xuất điểm sáng văn phong và cập nhật chuẩn kiến trúc vào anti-ai-guide, expression-guide và từ điển.
---

# Quy Trình Học Tập Từ Bản Hiệu Đính Của Dịch Giả (Post-Edit Learning Workflow)

Kích hoạt khi người dùng yêu cầu: *"so sánh bản tôi sửa", "học tập từ bản dịch này", "cô đọng lại những điểm tôi vừa biên tập để cập nhật cẩm nang"*, hoặc yêu cầu đúc rút kinh nghiệm sau khi người dùng chỉnh sửa một chương truyện.

---

## BƯỚC 1: Phân Tích Đối Chiếu 3 Lớp (Diff Analysis)

1. Đọc và so sánh 3 lớp văn bản:
   - `Bản gốc tiếng Nhật (JP)`
   - `Bản AI dịch ban đầu` (nếu có lưu hoặc đối chiếu trong lịch sử hội thoại)
   - `Bản người dùng đã trực tiếp hiệu đính/chỉnh sửa` (nội dung file `.md` hiện tại)
2. Bóc tách các kỹ thuật người dùng đã thực hiện:
   - Những từ ngữ sáo rỗng / dịch máy nào đã bị người dùng gạch bỏ?
   - Những động từ / tính từ nào bị AI nâng cấp đã được người dùng trả về từ mộc mạc đời thường?
   - Những chỗ nào bị AI **hạ cấp suồng sã quá đà** (dùng tiếng lóng, khẩu ngữ bỗ bã trong đoạn trần thuật/giải thích trung tính) đã được người dùng đưa về từ phổ thông chuẩn mực đúng tầng sắc thái gốc?
   - Những chỗ nào bị AI nén chữ quá đà thành cụm gãy nghĩa, thiếu thành phần ngữ pháp tiếng Việt, sai kết hợp từ hoặc dịch bám nghĩa đen cụm từ chức năng đã được người dùng khôi phục đầy đủ và rõ nghĩa?
   - Những cách diễn đạt nào được thay thế bằng khẩu ngữ đời thường hiện đại đúng ngữ cảnh?
   - Cách người dùng ngắt nhịp câu ngắn, giữ dấu phẩy ngắt vế, chỉnh ranh giới dấu chấm hoặc điều tiết cú pháp ra sao?

---

## BƯỚC 2: Phân Loại Tri Thức & Cập Nhật Chuẩn Kiến Trúc

AI bắt buộc tuân thủ nghiêm ngặt nguyên tắc phân vai kiến trúc, **tuyệt đối không làm phá vỡ cấu trúc đồng nhất** của các file tham chiếu:

### 1. Cập nhật vào `.agents/references/anti-ai-guide.md` (Cơ Sở Dữ Liệu Tra Cứu Nhanh)

- **Tiêu chí tiếp nhận:** Áp dụng cho các từ cấm đơn lẻ, cụm từ sáo rỗng (AI-isms), từ ngữ kiếm hiệp/cổ trang cần tránh, bẫy Translationese có tính quy luật, hoặc động từ/tính từ bị AI tự ý nâng cấp.
- **Phân loại bảng tiếp nhận (1 trong 3 bảng chuẩn):**
  - **Bảng 1:** *Bảng Bài Trừ Văn Dịch Máy (Translationese & AI-isms Blacklist)*: Các lối dịch thụ động, phẩy vụn, thán từ làm điệu, liên từ cứng nhắc.
  - **Bảng 2:** *Bảng Chuyển Đổi Từ Kiếm Hiệp / Cổ Trang Sang Khẩu Ngữ Đời Thường*: Từ ngữ phim chưởng, tu tiên, từ cổ phong kiến.
  - **Bảng 3:** *Bảng Chuẩn Hóa Chống Nâng Cấp Động Từ & Tính Từ (Plain Verb & Adjective Normalization Table)*: Động từ/tính từ mộc mạc bị biến thành từ Hán-Việt bóng bẩy.
- **Quy chuẩn cấu trúc 4 CỘT BẮT BUỘC (Strict 4-Column Schema):**
  Cả 3 bảng bắt buộc tuân thủ cấu trúc 4 cột đồng nhất để script `trap_scanner.py` và `linter.py` parse chính xác:
  ```markdown
  | Từ gốc / Cấu trúc (JP) | Lối dịch AI / Cấm dùng (❌) | Chuyển ngữ mộc mạc chuẩn (BẮT BUỘC ✅) | Lý do & Sắc thái cốt lõi |
  ```
  - **Cột 1 (Từ gốc / Cấu trúc JP):** Bắt buộc phải có từ hoặc ngữ pháp tiếng Nhật nguyên tác (ví dụ: `修得する`, `あいつ`, `魔物`, `落ちる`). Đây là nguồn để script `trap_scanner.py` quét tự động bẫy thực tế từ file tiếng Nhật!
  - **Cột 2 (CẤM DÙNG ❌):** Chứa các từ cấm thuần túy bằng tiếng Việt đặt trong dấu `*...*`, phân cách bằng dấu phẩy `,`.
    * **Quy tắc trích xuất từ khóa gốc & chống bắt nhầm:** Nếu là lỗi bôi chữ/cải lương, bắt buộc bóc tách từ khóa gốc ngắn gọn: `| *từ cấm 1, từ cấm 2* |`. Tuy nhiên, **tuyệt đối không** đưa các từ láy từ vựng phổ thông, từ đơn đa nghĩa thông dụng hoặc các từ khẩu ngữ thông thường (có thể hợp lệ trong thoại nói đùa) vào dạng từ cấm đơn lẻ đứng một mình trong `anti-ai-guide.md` chỉ vì AI dùng sai ở ngữ cảnh trần thuật trung tính — những trường hợp lệch tầng từ vựng phụ thuộc ngữ cảnh phải phân luồng sang Mục 8.4 của `style-guide.md` và `Trụ cột 4` của `style-audit-rubric.md`. Nếu cần máy chỉ điểm mẫu phụ thuộc ngữ cảnh, ghi **[Rà theo ngữ cảnh]** ở cột 4 để linter phát cảnh báo. Dùng lỗi cứng cho trường hợp luôn phải sửa.
  - **Cột 3 (BẮT BUỘC ✅):** Ghi từ ngữ thuần Việt, khẩu ngữ hiện đại gãy gọn thay thế (in đậm hoặc in nghiêng rõ ràng).
  - **Cột 4 (Lý do & Sắc thái cốt lõi):** Giải thích ngắn gọn tại sao cấm và sắc thái cần truyền tải, làm nguồn tri thức để Main Agent lập phương án dịch trong Cổng Tiền Kiểm (Preflight Gate).
- ⛔ **ĐIỀU CẤM TUYỆT ĐỐI:** Không thêm/bớt cột của bảng, không để trống cột JP, không chèn các đoạn phân tích tình huống lê thê làm phình to bảng tra cứu nhanh.
- 🛡️ **Chốt chặn kiểm thử cơ học bắt buộc (Post-Update Verification):**
  Ngay sau khi ghi file `anti-ai-guide.md`, AI bắt buộc chạy 2 lệnh:
  1. `python -B .agents/skills/novel-translator/scripts/linter.py --text "từ cấm vừa thêm"` ➔ Xác nhận Linter đã nạp quy tắc mới và bắt lỗi chính xác.
  2. `python -B .agents/skills/novel-translator/scripts/linter.py [số].md` ➔ Xác nhận không gây lỗi hồi quy trên bản dịch chương vừa hiệu đính.

---

### 2. Cập nhật vào `.agents/references/expression-guide.md` (Kỹ Thuật Diễn Đạt & Ví Dụ JP–VI)

> [!IMPORTANT]
> **Nguyên tắc tinh gọn:** `expression-guide.md` chỉ lưu các kỹ thuật cú pháp, nhịp câu, sắc thái trần thuật và cách dùng từ có tính tái sử dụng cao (kèm đúng 1–2 ví dụ `JP → VI` ngắn sạch Linter cho mỗi mục), không biến thành kho chứa câu dịch đặc thù của từng cảnh cũ.

- **Khi bổ sung hoặc cập nhật ví dụ cho kỹ thuật đã có:** Giữ nguyên mã tiêu đề cấp ba (`### X.Y. ...`), chỉ thêm hoặc thay thế cặp ví dụ trong mục `- **Ví dụ JP–VI:**` bằng câu sạch 100% từ cấm Linter, không chứa thành ngữ thay thế câu trần thuật mộc mạc hoặc từ láy tu từ tự bịa.
- **Khi phát sinh kỹ thuật mới có tính tổng quát cao:** Thêm tiểu mục mới vào cuối nhóm tương ứng (Mục `1` Cú pháp & nhịp câu, Mục `2` Sắc thái trần thuật, Mục `3` Dùng từ & diễn đạt tự nhiên) với đủ 4 phần:
  ```markdown
  ### [X.Y]. [Tên kỹ thuật ngắn]
  - **Dấu hiệu nhận diện trong câu JP:** [Mô tả cấu trúc JP]
  - **Vấn đề nếu dịch bám máy:** [Lỗi thường gặp]
  - **Cách xử lý:** [Quy tắc gọn, trực tiếp]
  - **Ví dụ JP–VI:**
    - JP: `[Câu tiếng Nhật gốc]`
    - VI: *“[Câu tiếng Việt chuẩn sạch Linter]”*
  ```
- 🛡️ **Chốt chặn kiểm thử bắt buộc:**
  1. `python -B .agents/skills/novel-translator/scripts/style_extractor.py --technique <X.Y>` ➔ Xác nhận kỹ thuật mới trích xuất đúng định dạng.
  2. `python -B .agents/skills/novel-translator/scripts/linter.py --text "<câu VI ví dụ vừa thêm>"` ➔ Xác nhận ví dụ mới sạch 100% từ cấm Linter (`✅ [CLEAN]`).

---

### 3. Cập nhật vào hệ thống từ điển tự động qua Script CLI (`entity_recorder.py`)

> [!CAUTION]
> **TUYỆT ĐỐI KHÔNG mở file markdown 600 dòng để đọc và chèn thủ công.**
> Dễ gây lỗi vỡ bảng, trùng lặp thực thể hoặc vi phạm quy tắc cấm dấu gạch chéo `/` trong quan hệ xưng hô.

AI bắt buộc sử dụng script tự động [`entity_recorder.py`](file:///c:/Users/ADMIN/Desktop/dich/Wand-Maker-of-the-Ruined-World/.agents/skills/novel-translator/scripts/entity_recorder.py) để ghi nhận thực thể mới:

1. **Nếu phát sinh nhân vật mới:**
   ```bash
   python -B .agents/skills/novel-translator/scripts/entity_recorder.py character --jp "<tên JP>" --vi "<tên VI>" --role "<vai trò/đặc điểm>"
   ```
2. **Nếu phát sinh cặp quan hệ xưng hô mới:**
   ```bash
   python -B .agents/skills/novel-translator/scripts/entity_recorder.py relationship --a "<A>" --b "<B>" --self-a "<A xưng>" --call-b "<A gọi B>" --note "<ghi chú>"
   ```
   *(Script sẽ tự động chặn cứng nếu phát hiện dấu gạch chéo `/` ở cột đại từ đối thoại).*
3. **Nếu phát sinh thuật ngữ mới hoặc câu thần chú mới (thuộc 1 trong 11 phân mục của `glossary.md`):**
   - Tra cứu danh sách phân mục: `python -B .agents/skills/novel-translator/scripts/entity_recorder.py glossary -l`
   - Thêm vào phân mục tương ứng (Mọi câu niệm chú, thần chú ma pháp cổ đại BẮT BUỘC lưu vào Mục 3):
   ```bash
   python -B .agents/skills/novel-translator/scripts/entity_recorder.py glossary --cat <1-11> --jp "<thuật ngữ/câu chú JP>" --vi "<dịch chuẩn VI>" --type "<phân loại>" --desc "<mô tả>"
   ```

---

### 4. Cập nhật quy chuẩn nhận diện lỗi hoặc văn phong (Khi không phải từ cấm đơn lẻ)

- **Nếu là lỗi hệ thống lặp lại khi đối chiếu song ngữ** (nén chữ gãy nghĩa, thiếu thành phần ngữ pháp, dịch bám nghĩa đen cụm từ chức năng, sai kết hợp từ, hoặc hạ cấp suồng sã quá đà ở ngữ cảnh trung tính): bổ sung **dấu hiệu nhận diện khái quát** (hạn chế chèn ví dụ câu/từ cụ thể vào rubric để tránh tạo thiên kiến máy móc) vào `Trụ cột 1` hoặc `Trụ cột 4` của `.agents/skills/novel-style-audit/references/style-audit-rubric.md`.
- **Nếu là quy chuẩn văn phong hoặc bảng đối chiếu tầng từ vựng phụ thuộc ngữ cảnh** (không thể đưa vào blacklist cứng `anti-ai-guide.md`): cập nhật vào mục tương ứng (như Mục 8.4) trong `.agents/references/style-guide.md` và chạy `python -B .agents/skills/novel-translator/scripts/style_extractor.py --list` cùng `style_extractor.py 8` để xác nhận trích xuất bình thường.

---

## BƯỚC 3: Báo Cáo Kết Quả Đúc Rút

Sau khi cập nhật, AI báo cáo ngắn gọn, rõ ràng cho người dùng:
1. **Tóm tắt điểm sáng cốt lõi:** Những quy tắc vàng và phong cách hành văn đã học được từ bản chỉnh sửa của người dùng.
2. **Báo cáo vị trí cập nhật cụ thể:**
   - Đã thêm từ nào vào Bảng 1, Bảng 2 hay Bảng 3 trong `.agents/references/anti-ai-guide.md` (kèm từ JP và lý do).
   - Đã cập nhật kỹ thuật/ví dụ nào vào `.agents/references/expression-guide.md` (mục mấy).
   - Đã cập nhật dấu hiệu kiểm toán / văn phong nào vào `style-audit-rubric.md` hoặc `style-guide.md` (nếu có).
   - Các thuật ngữ / xưng hô mới đã ghi nhận qua `entity_recorder.py` (nếu có).
