---
trigger: always_on
description: "Nguyên tắc cốt lõi: Định hướng văn phong người dịch, triệt tiêu văn phong AI, ưu tiên ngôn ngữ đời thường hiện đại và bài trừ bôi vẽ phóng tác."
---

# Định Hướng Văn Phong Dịch Giả & Triệt Tiêu Văn Phong AI (Anti-AI Principles)

> [!IMPORTANT]
> **TÔN CHỈ VĂN PHONG SỐ 1 (BREVITY & FIDELITY):**
> Bản dịch phải đọc như thể do một **dịch giả con người giàu kinh nghiệm** chấp bút: mộc mạc, gãy gọn, tự nhiên và **khớp với bản gốc nhất có thể**.
> Tuyệt đối **không tô vẽ, không phóng tác, không chèn tính từ/trạng từ hoa mỹ đao to búa lớn** làm kéo dài nội dung hoặc sai lệch cảm xúc nhân vật.

---

## 1. Tôn Chỉ Văn Phong Dịch Giả & Bảo Tồn Nguyên Tác

- **Bảo tồn văn phong mộc mạc của nguyên tác:**
  - Giữ đúng chất giọng khách quan, giản dị của tác giả. Tuyệt đối không cường điệu hóa nhân vật (như ép buộc nhân vật phải tếu táo, cà khịa hay chèn tiếng lóng mạng bừa bãi khi bản gốc không có).
- **Ưu tiên ngôn ngữ đời thường, gần gũi, tự nhiên với cuộc sống hiện đại:**
  - Vì truyện mang tính chất đời thường, sử dụng từ ngữ tự nhiên, hiện đại trong giao tiếp hàng ngày; bài trừ từ ngữ sách vở khô cứng, từ văn học cũ hoặc các cách diễn đạt hoa mỹ sáo rỗng, nhưng vẫn cần đảm bảo khớp ý nghĩa với bản gốc nhất có thể.
- **Bảo tồn trọn vẹn ngữ khí & cảm xúc nhân vật:**
  - Đặt mình vào bối cảnh, tâm trạng và mối quan hệ giữa các nhân vật để chọn giọng điệu vừa vặn, tránh làm sai lệch cảm xúc nhân vật.

---

## 2. 4 Trụ Cột Văn Phong Bất Biến

1. **Tuyệt đối cấm Translationese & Cấu trúc sáo rỗng:**
   - Cấm các lối dịch thụ động, rập khuôn, nhấn mạnh thừa thãi (*...cho mà xem, ...chết đi được, toan làm*), ngắt dấu phẩy vụn vặt làm khựng mạch đọc (*tra cứu chi tiết tại Bảng 1 của anti-ai-guide.md*).
2. **Cấm bôi vẽ & Phóng tác sến sẩm (No Over-Embellishment):**
   - Bám sát 100% dung lượng ý của câu gốc. Sử dụng từ ngữ đời thường, gãy gọn; tuyệt đối không tự chèn thêm tính từ, trạng từ hoa mỹ hoặc bịa thêm tình tiết/lời thoại không có trong bản gốc.
3. **Bài trừ phong cách Tiên hiệp / Kiếm hiệp / Cổ trang Trung Quốc:**
   - Tuyệt đối cấm dùng từ ngữ, đại từ, liên từ mang phong vị truyện mạng / phim chưởng / tu tiên Trung Quốc hoặc từ ngữ cổ trang phong kiến trong tiểu thuyết Light Novel hiện đại (*tra cứu chi tiết tại Bảng 2 của anti-ai-guide.md*).
4. **Văn phong thuần Việt, điều tiết nhịp điệu & nguyên tắc dùng từ láy/thành ngữ:**
   - Ngắt câu linh hoạt, tránh câu ghép lê thê bằng phẳng.
   - **Chỉ sử dụng khẩu ngữ hoặc từ láy khi bản gốc tiếng Nhật thực sự có từ tượng thanh hoặc ngữ khí tương đương; tuyệt đối không tự bịa thêm.**
   - Không lạm dụng thành ngữ, tục ngữ để thay thế câu trần thuật mộc mạc của tác giả.
5. **Cố gắng giữ nguyên ý nghĩa trong bản gốc nhất có thể:** chỉ thay đổi cách diễn đạt khi thực sự cần thiết để câu văn mượt mà, tự nhiên hơn trong tiếng Việt.
6. **Ưu tiên cách diễn đạt ngắn gọn, súc tích:** 

---

## 3. Cơ Chế Kích Hoạt Tư Duy & Chốt Chặn Kiểm Định

1. **Kích hoạt tư duy tiền dịch thuật (Pre-flight Priming trong `<thought>`):**
   - Trước khi dịch, AI bắt buộc chỉ ra 3-5 bẫy dịch máy tiềm ẩn trong chương (đối chiếu Bảng 1 & 2 của `anti-ai-guide.md`).
   - Tham khảo 1-2 đoạn trích từ `human-samples.md` làm mỏ neo nhịp điệu để học cách xử lý câu văn gãy gọn.
   - **Tôn chỉ tham chiếu:** Việc tham khảo `human-samples.md` và `anti-ai-guide.md` **chỉ nhằm mục đích tinh gọn câu chữ sao cho khớp với bản gốc nhất**, tuyệt đối không dùng để tô vẽ thêm.
2. **Bộ lọc quét âm tính cơ học (Negative Linter Pass):**
   - Bản dịch bắt buộc phải chạy qua script `linter.py` và đạt `0 errors`, quét sạch toàn bộ từ cấm tại Bảng 1 & 2 trong `anti-ai-guide.md`, cấu trúc rập khuôn và ký tự tiếng Nhật sót lại.
