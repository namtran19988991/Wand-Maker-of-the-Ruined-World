# Báo Cáo Triển Khai Nâng Cấp Công Cụ & Tinh Gọn Tài Liệu (ĐÃ HOÀN TẤT)

> **Dự án:** *Wand-Maker-of-the-Ruined-World*  
> **Trạng thái:** ✅ **ĐÃ TRIỂN KHAI VÀ NGHIỆM THU HOÀN TẤT 100%**  
> **Mục tiêu:** Cung cấp tài liệu bàn giao chuẩn hóa cho Agent tiếp theo thực hiện dịch kiểm tra, nắm rõ toàn bộ các công cụ đã được văn bản hóa và tuân thủ nguyên tắc thực thi Hộp Đen (Black-Box).

---

## 1. Phân Tích Nguyên Nhân Gốc Rễ Tại Chương 48

Trong quá trình dịch Chương 48, AI đã thực hiện hai hành vi phụ gây lãng phí token và phân tán ngữ cảnh:
1. **Đọc mã nguồn `aligner.py` và `linter.py`:** Xuất phát từ việc cần kiểm tra cơ chế phân đoạn (ngắt block theo dòng trống `\n\n`) và quy chuẩn regex kiểm tra niệm chú Katakana.
2. **Chạy lệnh tìm kiếm PowerShell (`Select-String`):** Để tra cứu xem từ *"bất giác"* có bị cấm trong `anti-ai-guide.md` hay không.

### Nguyên nhân cốt lõi:
- **Hệ thống công cụ script vốn đã hoàn thiện 100%:** Toàn bộ nhu cầu kiểm tra chuỗi câu trực tiếp, phát hiện bẫy từ cấm, trích xuất bài mẫu đã được lập trình sẵn bằng code tối ưu.
- **Điểm mù tài liệu:** Các cờ tiện ích (`flags`) và cơ chế hộp đen trước đó chưa được ghi chép trong `SKILL.md` và `rules`, dẫn đến việc AI không biết đến sự tồn tại của chúng nếu không đọc mã nguồn.

---

## 2. Bảng Tổng Hợp Tính Năng Đã Văn Bản Hóa & Trạng Thái

| Script | Tính năng trong code | Cú pháp CLI tiện ích | Tác dụng & Lợi ích thực tế | Trạng thái triển khai |
|---|---|---|---|:---:|
| **`linter.py`** | **Kiểm tra trực tiếp chuỗi câu** | `python -B .../linter.py -t "câu văn"` | Quét nhanh 1 từ hoặc 1 câu qua 209 quy tắc trong 0.1s; báo lỗi/sạch ngay lập tức mà không cần grep `anti-ai-guide.md`. | ✅ **Đã tích hợp vào Pha 3** |
| **`linter.py`** | **Smart Auto-Detection** | `python -B .../linter.py <file.json>` | Truyền thẳng file `.json`, script tự nhận diện chữ `aligned` ➔ chạy radar; chứa `audit` ➔ chạy hậu kiểm. Không cần gõ cờ thủ công. | ✅ **Đã văn bản hóa** |
| **`linter.py`** | **Hệ thống cờ viết tắt** | `-t`, `-al`, `-a` | Rút ngắn cú pháp dòng lệnh, thao tác cực nhanh. | ✅ **Đã văn bản hóa** |
| **`sample_extractor.py`** | **Trích xuất theo Mục đích danh** | `python -B .../sample_extractor.py -s <số_mục...>` | Lấy chính xác 1 hoặc 2 mục bài mẫu cụ thể (ví dụ `-s 1 12`) thay vì nạp cả nhóm bối cảnh, giúp tiết kiệm tối đa context window. | ✅ **Đã tích hợp vào Pha 1** |
| **`sample_extractor.py`** | **Cờ xem danh mục viết tắt** | `python -B .../sample_extractor.py -l` | Viết tắt nhanh cho `--list`. | ✅ **Đã tích hợp vào Pha 1** |
| **`trap_scanner.py`** | **Quét độc lập bẫy từ cấm** | `python -B .../trap_scanner.py <file_jp.txt>` | In danh sách bẫy từ cấm trực tiếp từ nguyên tác (module lõi của Mục 4 `context_matcher.py`). | ✅ **Đã đưa vào Tooling Guide** |
| **`aligner.py`** | **Cơ chế ngắt block Black-box** | `python -B .../aligner.py ...` | Văn bản hóa cơ chế: ngắt đoạn dựa trên **dòng trống (`\n\n`)**, gom 3–5 đoạn thành 1 block. Bản dịch bắt buộc cách nhau 1 dòng trống chuẩn. | ✅ **Đã tích hợp vào Pha 4** |
| **`stop_editor.py`** | **Dọn dẹp cổng mạng 3006** | `python -B .../stop_editor.py [port]` | Dừng dứt điểm mọi tiến trình máy chủ web đang chiếm dụng cổng 3006 khi kết thúc hoặc cần khởi động lại. | ✅ **Đã tích hợp vào Pha 5** |

---

## 3. Chi Tiết Các Tệp Đã Được Cập Nhật & Tinh Gọn

Hệ thống đã được thiết kế lại theo nguyên tắc **"Một nguồn sự thật duy nhất" (Single Source of Truth)**, triệt tiêu hoàn toàn sự trùng lặp chỉ dẫn:

### 3.1. Tạo mới Sổ tay tra cứu công cụ tập trung ([`tooling-guide.md`](file:///c:/Users/ADMIN/Desktop/dich/Wand-Maker-of-the-Ruined-World/.agents/references/tooling-guide.md))
- Nằm tại `.agents/references/tooling-guide.md` đóng vai trò là **Từ điển CLI toàn diện** chứa đầy đủ 10 script, toàn bộ cú pháp cờ lệnh và giải thích nguyên lý Black-Box.
- Là tài liệu tra cứu thụ động (passive reference) dành riêng cho Main Agent khi cần tra cứu các cờ mở rộng.

### 3.2. Cập nhật Quy tắc cốt lõi ([`01-translation-core.md`](file:///c:/Users/ADMIN/Desktop/dich/Wand-Maker-of-the-Ruined-World/.agents/rules/01-translation-core.md))
- **NƠI DUY NHẤT** thiết lập chế tài Hộp Đen:
  * Tuyệt đối cấm Main Agent và Subagent đọc mã nguồn các file `.py`.
  * Tuyệt đối cấm dùng các lệnh shell tìm kiếm thủ công (PowerShell `Select-String`, grep) để tra cứu từ cấm.
  * Chỉ đích danh: Mọi tra cứu công cụ tập trung tại 👉 `.agents/references/tooling-guide.md`.

### 3.3. Cập nhật Kỹ năng dịch thuật ([`novel-translator/SKILL.md`](file:///c:/Users/ADMIN/Desktop/dich/Wand-Maker-of-the-Ruined-World/.agents/skills/novel-translator/SKILL.md))
- Giữ vai trò là **Quy trình hành động tuần tự (Workflow)** thuần túy, sạch sẽ:
  * **Pha 1:** Bổ sung cờ `-l` và cờ `-s` của `sample_extractor.py`.
  * **Pha 3:** Bổ sung công cụ kiểm tra nhanh từ cấm: `python -B .../linter.py -t "câu/từ cần test"`.
  * **Pha 4:** Văn bản hóa cơ chế dòng trống của `aligner.py` và cơ chế Smart Auto-Detection của `linter.py`.
  * **Pha 5:** Bổ sung lệnh dọn dẹp cổng: `python -B .../stop_editor.py 3006`.
  * **Đã xóa bỏ** các câu nhắc lặp lại về `tooling-guide.md` ở từng pha để quy trình liền mạch, không loãng ngữ cảnh.

### 3.4. Tinh gọn Subagent BTV ([`.agents/agents/novel-editor.md`](file:///c:/Users/ADMIN/Desktop/dich/Wand-Maker-of-the-Ruined-World/.agents/agents/novel-editor.md) & [`novel-style-audit`](file:///c:/Users/ADMIN/Desktop/dich/Wand-Maker-of-the-Ruined-World/.agents/skills/novel-style-audit/SKILL.md))
- **Đã gỡ bỏ liên kết `tooling-guide.md` khỏi Subagent**, giúp Subagent không bị phân tâm bởi 7 script không liên quan của Main Agent.
- Subagent chỉ tập trung nắm vững đúng **3 công cụ chuyên biệt của BTV**:
  1. `python -B linter.py --aligned .agents/resources/[số].aligned.json` (Radar tiền kiểm chỉ điểm block bôi chữ >0.88 và in style nuances).
  2. `python -B sample_extractor.py [danh sách nhóm]` (Nạp bài mẫu gọt câu).
  3. `python -B linter.py --audit .agents/resources/[số].audit.json` (Hậu kiểm đề xuất 0 lỗi từ cấm).

---

## 4. Checklist Nghiệm Thu Thực Tế (Verification Checklist)

- [x] Quy tắc cấm đọc mã nguồn script hỗ trợ (Black-Box Rule) đã được ghi rõ trong `01-translation-core.md`.
- [x] Tính năng `python linter.py -t "..."` đã được tích hợp làm công cụ kiểm tra nhanh chính thức trong `novel-translator/SKILL.md` (Pha 3).
- [x] Cờ `-s`, `-l` của `sample_extractor.py` và cơ chế Smart Auto-Detection của `linter.py` đã được văn bản hóa đầy đủ.
- [x] Tạo mới file tra cứu tập trung `tooling-guide.md` đạt chuẩn 10 script.
- [x] Đã xóa bỏ các câu nhắc trùng lặp, bảo đảm cấu trúc "Một nguồn sự thật duy nhất".
- [x] Subagent được cách ly hoàn toàn, chỉ nhận đúng 3 công cụ phục vụ audit.
- [x] Toàn bộ script đã được chạy thử nghiệm thực tế và đạt `0 errors`.

---

## 5. Hướng Dẫn Nhanh Cho Agent Thực Hiện Dịch / Kiểm Tra

Khi Agent tiếp nhận nhiệm vụ dịch hoặc kiểm tra chương tiếp theo:
1. **Tuân thủ nguyên tắc Black-Box:** Tuyệt đối không dùng `read_file` trên bất kỳ file script `.py` nào trong `.agents/skills/*/scripts/`.
2. **Kiểm tra nhanh từ cấm:** Khi phân vân một từ/câu có bị cấm hay không, chạy ngay:
   ```bash
   python -B .agents/skills/novel-translator/scripts/linter.py -t "từ hoặc câu cần test"
   ```
3. **Tra cứu danh mục lệnh:** Nếu cần xem lại danh sách lệnh hoặc cờ viết tắt, mở xem duy nhất:
   👉 `.agents/references/tooling-guide.md`.
4. **Phân đoạn bản dịch:** Luôn phân cách các đoạn văn bằng **1 dòng trống** chuẩn để `aligner.py` ngắt Scene Blocks chính xác.
