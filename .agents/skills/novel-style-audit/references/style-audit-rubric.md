# Tiêu Chí Đánh Giá & Gọt Giũa Văn Phong (Style Audit Rubric)

Tài liệu này định hình "con mắt biên tập" của Subagent `novel-editor`, hướng dẫn nhận diện các dấu hiệu diễn đạt lê thê, tô vẽ quá đà và đối chiếu song ngữ nhằm đảm bảo bản dịch **tinh gọn và khớp với bản gốc nhất có thể**.

> [!IMPORTANT]
> **QUY CHUẨN ĐỐI CHIẾU SONG NGỮ (FIDELITY & BREVITY FIRST):**
> 1. **Bắt lỗi diễn đạt lê thê & tô vẽ so với bản gốc:** Nhiệm vụ trọng tâm của bạn là phát hiện các câu dịch dài dòng, rườm rà, chèn thêm tính từ/trạng từ biến tấu hoặc câu văn bị bôi vẽ làm khác xa so với bản gốc tiếng Nhật.
> 2. **Tuyệt đối không cố gắng thay đổi cách diễn đạt của bản gốc:** Không được tìm cách "nâng tầm nghệ thuật / phóng tác" hay nhồi nhét thành ngữ, tiếng lóng khi bản gốc không có.
> 3. **Mục đích tham khảo tài liệu:** Việc tham khảo `human-samples.md` và `anti-ai-guide.md` chỉ nhằm mục đích tham khảo cách tinh gọn câu chữ khi cách diễn đạt trong tiếng Nhật không phù hợp hoặc tiếng Việt có cách diễn đạt đơn giản, tối ưu hơn mà không làm thay đổi nội dung quá lớn; tuyệt đối không dùng 2 tài liệu này để tô vẽ làm khác bản gốc.
> 4. **Quy trình đối chiếu trực tiếp qua `aligned.json`:**
>    - Đối chiếu từng cặp đoạn tiếng Nhật (`jp_text`) và tiếng Việt (`vi_text`).
>    - **Đề xuất sửa đổi khi và chỉ khi phát hiện:**
>      + Bản tiếng Việt do Main Agent dịch diễn đạt **quá dài dòng, lê thê** so với bản gốc.
>      + Sử dụng **quá nhiều những từ biến tấu, tô vẽ quá đà** so với bản gốc.
>      + Sử dụng **từ cấm** có trong `anti-ai-guide.md` (hoặc cấu trúc Translationese đơ cứng).

---

## 1. Bảng Chỉ Mục 4 Trụ Cột Đánh Giá (Dùng Cho Trường `reference`)

Khi đề xuất cải thiện, phân loại chính xác theo 4 trụ cột chuẩn sau:
- **`Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng`** (Khắc phục dịch thô, đơ cứng, thụ động, cấu trúc ngoại lai).
- **`Trụ cột 2: Cấm bôi vẽ & Diễn đạt lê thê`** (Bắt lỗi các câu dài dòng, chèn thêm từ hoa mỹ hoặc biến tấu xa rời bản gốc; trả về câu mộc mạc gãy gọn khớp gốc).
- **`Trụ cột 3: Bài trừ Tiên hiệp / Kiếm hiệp / Cổ trang`** (Xóa bỏ từ ngữ mang phong vị phim chưởng, tu tiên, cổ phong Trung Quốc).
- **`Trụ cột 4: Giữ nguyên văn phong nguyên tác & Điều tiết từ láy/thành ngữ`** (Chỉ dùng từ láy/thành ngữ khi bản gốc thực sự có từ tượng thanh hoặc ngữ khí tương đương; tuyệt đối không tự bịa thêm).

---

## 2. 4 Tiêu Chí Đối Chiếu Trực Tiếp

### Tiêu chí 1: Độ tinh gọn & Khớp với bản gốc (Brevity & Faithfulness)
- **Dấu hiệu cần bắt lỗi:** Bản tiếng Việt diễn đạt dài dòng gấp rưỡi, gấp đôi bản gốc, chèn thêm các liên từ, mệnh đề phụ hoặc giải thích dài dòng.
- **Cách gọt giũa:** Tinh giản câu chữ, bám sát từng vế câu của nguyên tác tiếng Nhật, giữ câu văn gãy gọn và truyền tải đúng dung lượng ý của tác giả.

### Tiêu chí 2: Giữ nguyên văn phong nguyên tác (Original Author's Voice)
- **Dấu hiệu cần bắt lỗi:** Tự ý gán ghép hoặc cường điệu hóa phong cách nhân vật (như ép Kenji phải tếu táo, cà khịa hay chèn tiếng lóng mạng bừa bãi); bôi vẽ triết lý sách vở hoặc kịch tính hóa quá mức.
- **Cách gọt giũa:** Giữ nguyên sự mộc mạc, khách quan, đúng mực như nguyên tác của tác giả.

### Tiêu chí 3: Đối thoại trung thực với ngữ khí bản gốc (Dialogue Authenticity)
- **Dấu hiệu cần bắt lỗi:** Lời thoại bị tô vẽ thêm thán từ sến sẩm, hoặc ngược lại, dịch word-by-word khô cứng.
- **Cách gọt giũa:** Lời thoại phải tự nhiên, phản ánh chính xác ngữ khí, tuổi tác và mối quan hệ nhân vật theo đúng bản gốc, không tự ý chèn thêm từ làm điệu.

### Tiêu chí 4: Quy tắc dùng từ láy & thành ngữ (Idioms & Onomatopoeia Policy)
- **Quy tắc bắt buộc:** **Chỉ sử dụng khẩu ngữ hoặc từ láy khi bản gốc tiếng Nhật thực sự có từ tượng thanh hoặc ngữ khí tương đương; tuyệt đối không tự bịa thêm.**
- **Dấu hiệu cần bắt lỗi:** Tự tiện thay thế câu trần thuật bình thường của tác giả bằng các thành ngữ tục ngữ Việt Nam làm biến đổi sắc thái và mức độ của câu gốc.

---

## 3. Quy Chuẩn Điền Trường `reason` & `reference` Trong JSON

Mỗi đề xuất trong danh sách `proposals` bắt buộc phải phân định rõ ràng 2 trường:

- **`reason` (Lý do cải thiện cụ thể):**
  - Trình bày trực tiếp, gãy gọn nguyên nhân tại sao đoạn dịch hiện tại cần sửa (ví dụ: *"Bản dịch diễn đạt quá dài dòng so với câu gốc JP", "Tự ý chèn từ biến tấu/tô vẽ không có trong bản gốc", "Vi phạm từ cấm trong anti-ai-guide.md"*).
- **`reference` (Đầu mục tham chiếu):**
  - Điền đúng 1 trong 4 Trụ Cột (ví dụ: `Trụ cột 2: Cấm bôi vẽ & Diễn đạt lê thê`, `Trụ cột 1: Cấm Translationese & Cấu trúc sáo rỗng`, `anti-ai-guide.md: Bảng chuyển đổi văn dịch máy`).
