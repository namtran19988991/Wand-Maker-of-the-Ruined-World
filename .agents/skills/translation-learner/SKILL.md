---
name: translation-learner
description: Quy trình đối chiếu bản dịch người dùng đã hiệu đính, trích xuất điểm sáng văn phong và cập nhật chuẩn kiến trúc vào anti-ai-guide, human-samples và từ điển.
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
   - Những cách diễn đạt nào được thay thế bằng khẩu ngữ đời thường hiện đại?
   - Cách người dùng ngắt nhịp câu ngắn, dùng liên từ nối và điều tiết nhạc tính như thế nào?

---

## BƯỚC 2: Phân Loại Tri Thức & Cập Nhật Chuẩn Kiến Trúc

AI bắt buộc tuân thủ nghiêm ngặt nguyên tắc phân vai kiến trúc, **tuyệt đối không làm phá vỡ cấu trúc tinh gọn** của các file tham chiếu:

### 1. Cập nhật vào `.agents/references/anti-ai-guide.md` (Sổ tay tra cứu nhanh)
- **Tiêu chí tiếp nhận:** Chỉ áp dụng cho các từ cấm đơn lẻ, cụm từ sáo rỗng (AI-isms), từ ngữ kiếm hiệp/cổ trang cần tránh, hoặc bẫy Translationese có tính quy luật.
- **Quy cách cập nhật:** Bổ sung đúng **1 dòng duy nhất** vào bảng tương ứng:
  - Bảng 1: *Bảng Bài Trừ Văn Dịch Máy (Translationese & AI-isms Blacklist)*
  - Bảng 2: *Bảng Chuyển Đổi Từ Kiếm Hiệp / Cổ Trang Sang Khẩu Ngữ Đời Thường*
- **Quy chuẩn định dạng bắt buộc cho Script Linter (Strict Linter Format):**
  - **Cột 1 (CẤM DÙNG):** Chỉ chứa các từ cấm thuần túy bằng tiếng Việt đặt trong dấu `*...*`, phân cách bằng dấu phẩy `,`. **TUYỆT ĐỐI KHÔNG chèn chữ Hán, chú thích tiếng Nhật hay mở ngoặc giải thích vào Cột 1** (vì Script Linter sẽ quét cơ học chuỗi này). Ví dụ chuẩn: `| *chí bảo, nhất phẩm* | ... |`
  - **Quy tắc trích xuất từ khóa gốc (Root Keyword Extraction Rule):**
    * Khi phát hiện lỗi thuộc về thói quen bôi chữ, cải lương, sến sẩm (ví dụ bôi chữ thành câu dài như *"sống giữa cõi đời đầy bon chen"*), AI **tuyệt đối không chỉ ghi mỗi cụm từ dài** đó vào Cột 1 (vì Linter chỉ bắt được khi câu trùng khớp 100% cụm dài).
    * **Bắt buộc bóc tách các từ khóa gốc ngắn gọn (Root Keywords)** đại diện cho lối diễn đạt đó và đặt vào trong `*...*`, phân cách bằng dấu phẩy `,`. Ví dụ chuẩn: `| *sống giữa cõi đời đầy bon chen, cõi đời, bon chen* | ... |`. Nhờ đó, bất kể câu gốc tiếng Nhật diễn đạt thế nào, nếu bản dịch tiếng Việt xuất hiện từ khóa gốc sến súa này thì Linter đều sẽ chặn đứng 100%.
  - **Cột 2 (ƯU TIÊN):** Ghi từ ngữ thuần Việt, khẩu ngữ hiện đại gãy gọn thay thế.
  - **Cột 3 (LÝ DO CẤM - nếu có):** Toàn bộ phân tích lý do, ngữ cảnh sử dụng hoặc chữ Hán nguyên tác phải đưa vào cột này.
- ⛔ **ĐIỀU CẤM TUYỆT ĐỐI:** Không chèn các đoạn văn bản dài, không tự ý tạo thêm các mục phân tích tình huống lê thê làm phình to file và loãng sự chú ý của AI khi tra cứu.
- 🛡️ **Chốt chặn kiểm thử cơ học bắt buộc (Post-Update Linter Verification):**
  Ngay sau khi ghi file `anti-ai-guide.md`, AI bắt buộc chạy lệnh:
  `python -B .agents/skills/novel-translator/scripts/linter.py --text "cụm từ cấm vừa thêm"`
  để xác nhận regex của linter đã nạp thành công và báo lỗi đúng từ cấm đó.

### 2. Cập nhật vào `.agents/references/human-samples.md` (Chính Sách Thư Viện Tinh Hoa)

> [!IMPORTANT]
> **Tôn chỉ "Thư Viện Tinh Hoa" (Curated Gold-Standard Benchmark):**
> - `human-samples.md` là thư viện Few-Shot tinh hoa, tuyệt đối **không phải bãi chứa không giới hạn** mọi phân đoạn dịch.
> - **Hạn ngạch dung lượng nội bộ nhóm:** Mỗi nhóm bối cảnh duy trì **tối đa 3 – 4 mẫu kinh điển nhất**. Khi nhóm đã đạt mốc này, mẫu mới xuất sắc sẽ được dùng để thay thế mẫu cũ ít điển hình hơn nhằm tránh trùng lặp phong cách.
> - **Chính sách mở rộng nhóm mới:** Khi phát sinh thể loại cảnh hoàn toàn mới chưa có tiền lệ, `translation-learner` **hoàn toàn tự do bổ sung Nhóm Bối Cảnh mới** (Nhóm 5, Nhóm 6...) vào Bảng Điều Hướng. Toàn bộ file được kiểm soát an toàn dưới **700 – 800 dòng** (ngưỡng đọc trọn vẹn trong 1 lần duy nhất của công cụ `read_file`), bảo đảm Subagent đọc mượt mà 100%, không bị ngắt trang và triệt tiêu hiện tượng loãng chú ý.

- **Tiêu chí tiếp nhận:** Một câu văn trọn vẹn, một đoạn đối thoại hoặc độc thoại xuất sắc thể hiện rõ nhịp thở, nhạc tính và ngữ khí mộc mạc của dịch giả con người.
- **Quy trình thẩm định & nâng cấp 2 bước:**
  1. **Bước A — Thẩm định & Định vị nhóm bối cảnh:**
     - Xác định phân cảnh mới thuộc Nhóm Bối Cảnh nào trong **Bảng Điều Hướng Phân Nhóm Bối Cảnh** ở đầu file `human-samples.md`.
     - **Cơ chế thay thế / tinh lọc tự động:**
       * *Trường hợp nhóm đó chưa đủ 3-4 mẫu:* Bổ sung mẫu mới vào cuối file, đánh số thứ tự tiếp theo và cập nhật số mục vào bảng điều hướng.
       * *Trường hợp nhóm đó đã đủ 3-4 mẫu:* Đối chiếu điểm sáng của mẫu mới với các mẫu hiện có. Nếu mẫu mới có tính điển hình, cảm xúc hoặc kỹ thuật thoát nghĩa vượt trội hơn, **tiến hành thay thế vị trí mẫu cũ yếu nhất/ít điển hình nhất** trong nhóm đó (hoặc tích hợp thêm điểm sáng mới vào phần phân tích của mẫu hiện có), **tuyệt đối không nối thêm làm phình to file**.
       * *Trường hợp phát sinh thể loại phân cảnh hoàn toàn mới (ví dụ: Đàm phán ngoại giao, Nghi thức ma pháp cổ):* Tạo một dòng Nhóm mới trong Bảng Điều Hướng ở đầu file và bổ sung mẫu đầu tiên của nhóm đó.
     - **Quy chuẩn định dạng Bảng Điều Hướng cho Script (`sample_extractor.py`):**
       Khi thêm hoặc sửa mục trong Bảng Điều Hướng, bắt buộc tuân thủ đúng định dạng: `Mục [số] (Tên chủ đề ngắn gọn)` (ví dụ: `Mục 1 (Khẩu Ngữ Đời Thường, Tránh Kịch Tính Hóa)`). Không thay đổi cấu trúc các cột bảng markdown để script trích xuất hoạt động trơn tru.
  2. **Bước B — Chuẩn hóa định dạng mẫu:**
     ```markdown
     ## [Số thứ tự]. [Tên chủ đề / Phân cảnh mẫu] (Chương [số])

     *Mô tả ngắn bối cảnh phân cảnh.*

     - **Bản gốc (JP):**
       > [Trích đoạn tiếng Nhật]

     - **Bản dịch chuẩn người dịch (VI):**
       > [Trích đoạn tiếng Việt chuẩn của người dùng]

     - **Điểm sáng người dịch cần học tập:**
       - [Phân tích ngắn gọn 2-3 gạch đầu dòng về nghệ thuật chọn từ và ngắt câu]
     ```
- 🛡️ **Chốt chặn kiểm thử script bắt buộc (Post-Update Sample Extractor Verification):**
  Ngay sau khi cập nhật `human-samples.md`, AI bắt buộc chạy lệnh:
  `python -B .agents/skills/novel-translator/scripts/sample_extractor.py --list`
  để xác nhận script phân tích cú pháp thành công 100%, không bị lỗi định dạng.

### 3. Cập nhật vào hệ thống từ điển (Nếu có phát sinh)
- Nếu bản sửa làm rõ cặp xưng hô tương tác mới ➔ Bổ sung vào:
  👉 `.agents/references/relationships.md`
- Nếu có thuật ngữ ma pháp / địa danh / tổ chức / nhân vật mới ➔ Bổ sung vào đúng phân mục trong 11 mục chuẩn tại:
  👉 `.agents/references/glossary.md` (chèn vào đúng bảng của 1 trong 11 phân mục chuẩn hóa, không nối bừa vào cuối file) hoặc `characters.md`

---

## BƯỚC 3: Báo Cáo Kết Quả Đúc Rút

Sau khi cập nhật, AI báo cáo ngắn gọn, rõ ràng cho người dùng:
1. **Tóm tắt điểm sáng cốt lõi:** Những quy tắc vàng và phong cách hành văn đã học được từ bản chỉnh sửa của người dùng.
2. **Báo cáo vị trí cập nhật cụ thể:**
   - Đã thêm từ nào vào bảng nào trong `.agents/references/anti-ai-guide.md` (dòng nào).
   - Đã lưu phân cảnh mẫu nào vào `.agents/references/human-samples.md` (mục mấy).
   - Các thuật ngữ / xưng hô mới đã ghi nhận vào từ điển (nếu có).

