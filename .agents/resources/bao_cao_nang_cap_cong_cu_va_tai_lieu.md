# Báo Cáo Rà Soát Tính Năng Script & Đề Xuất Cập Nhật Tài Liệu (Rules & Skills)

> **Dự án:** *Wand-Maker-of-the-Ruined-World*  
> **Mục tiêu:** Tổng hợp toàn bộ các tính năng đã được lập trình sẵn trong các script hỗ trợ nhưng chưa được văn bản hóa trong `SKILL.md` và `rules`, đồng thời cung cấp bản thiết kế chuẩn để Agent kế tiếp cập nhật tài liệu mà không cần phải viết thêm bất kỳ script mới nào.

---

## 1. Phân Tích Nguyên Nhân Gốc Rễ (Root Cause Analysis)

Trong quá trình dịch Chương 48, AI đã thực hiện hai hành vi phụ:
1. **Đọc mã nguồn `aligner.py` và `linter.py`:** Xuất phát từ việc cần kiểm tra cơ chế phân đoạn (ngắt block theo dòng trống `\n\n`) và quy chuẩn regex kiểm tra niệm chú Katakana.
2. **Chạy lệnh tìm kiếm PowerShell (`Select-String`):** Để tra cứu xem từ "bất giác" có bị cấm trong `anti-ai-guide.md` hay không.

### Kết luận phân tích:
- **Hệ thống công cụ của bạn đã hoàn thiện 100%:** Toàn bộ nhu cầu kiểm tra chuỗi câu trực tiếp, phát hiện bẫy từ cấm, trích xuất bài mẫu đã được viết sẵn bằng code tối ưu.
- **Lý do AI hành động thủ công:** Trong file hướng dẫn `SKILL.md` và các file `rules`, các cờ lệnh (`flags`) và cơ chế tiện ích này **chưa được ghi chép lại**, dẫn đến việc AI không biết đến sự tồn tại của chúng nếu không đọc mã nguồn.

---

## 2. Bảng Tổng Hợp Tính Năng Đã Triển Khai (Nhưng Chưa Có Tài Liệu)

| Script | Tính năng trong code | Cú pháp CLI | Tác dụng & Lợi ích | Trạng thái tài liệu |
|---|---|---|---|---|
| **`linter.py`** | **Kiểm tra trực tiếp chuỗi câu** | `python linter.py -t "câu văn"` hoặc `--text "..."` | Quét nhanh 1 từ hoặc 1 câu qua 209 quy tắc; báo lỗi/sạch ngay lập tức mà không cần grep `anti-ai-guide.md`. | ❌ Chưa có trong SKILL/Rule |
| **`linter.py`** | **Tự động nhận diện định dạng file (Smart Auto-Detection)** | `python linter.py <file.json>` | Nếu file chứa chữ `aligned` ➔ tự chạy `--aligned`. Nếu chứa chữ `audit` ➔ tự chạy `--audit`. Không cần gõ cờ thủ công. | ❌ Chưa có trong SKILL/Rule |
| **`linter.py`** | **Hệ thống cờ viết tắt** | `-t`, `-al`, `-a` | Rút ngắn cú pháp dòng lệnh, gõ nhanh và tiện lợi. | ❌ Chưa có trong SKILL/Rule |
| **`sample_extractor.py`** | **Trích xuất theo Mục đích danh** | `python sample_extractor.py -s <số_mục...>` | Lấy chính xác 1 hoặc 2 mục bài mẫu cụ thể (ví dụ `-s 1 12`) thay vì nạp cả nhóm bối cảnh, giúp tiết kiệm tối đa context window. | ❌ Chưa có trong SKILL/Rule |
| **`trap_scanner.py`** | **Quét độc lập bẫy từ cấm** | `python trap_scanner.py <file_jp.txt>` | In danh sách bẫy từ cấm trực tiếp từ nguyên tác (module lõi của Mục 4 `context_matcher.py`). | ❌ Chưa có trong SKILL/Rule |
| **`stop_editor.py`** | **Dọn dẹp cổng mạng 3006** | `python stop_editor.py [port]` | Dừng dứt điểm mọi tiến trình máy chủ web đang chiếm dụng cổng 3006 khi kết thúc hoặc cần khởi động lại. | ⚠️ Đã có trong `novel-studio`, chưa có trong `novel-translator` |

---

## 3. Bản Đề Xuất Cập Nhật Tài Liệu Cho Agent Kế Tiếp

Để chuẩn hóa quy trình và ngăn chặn triệt để hành vi đọc mã nguồn script của AI, đề xuất Agent kế tiếp thực hiện cập nhật vào các file sau:

### 3.1. Cập nhật `.agents/rules/01-translation-core.md` (Mục 3)
Bổ sung nguyên tắc **"Black-Box Tool Execution"** vào quy chuẩn kiểm định:
```markdown
- **Nguyên tắc sử dụng công cụ Black-Box:**
  - Toàn bộ các script trong `.agents/skills/*/scripts/` là các công cụ hoàn chỉnh, độc lập.
  - Main Agent và Subagent tuyệt đối **không được đọc mã nguồn** các file `.py` này.
  - Chỉ thực thi lệnh theo đúng cú pháp CLI được quy định trong `SKILL.md` và xử lý dựa trên kết quả trả về của script.
```

### 3.2. Cập nhật `.agents/skills/novel-translator/SKILL.md`
Bổ sung các cú pháp tiện ích vào các Pha tương ứng:

1. **Tại Pha 1 (Mục 3 - Trích xuất bài mẫu):**
   ```markdown
   - Ngoài việc lấy theo nhóm (`sample_extractor.py 1 4`), có thể dùng cờ `-s` để nạp đích danh các mục bài mẫu trọng tâm nhằm tiết kiệm context:
     python -B .agents/skills/novel-translator/scripts/sample_extractor.py -s 1 12
   ```

2. **Tại Pha 3 (Biên tập & Kiểm tra nhanh câu từ):**
   ```markdown
   - **Kiểm tra nhanh từ cấm/câu văn trực tiếp (Fast Negative Check):**
     Khi phân vân một từ ngữ hoặc câu văn có vi phạm từ cấm AI/kiếm hiệp hay không, tuyệt đối không dùng grep hay đọc file guide, hãy chạy ngay:
     python -B .agents/skills/novel-translator/scripts/linter.py -t "câu văn hoặc cụm từ cần kiểm tra"
   ```

3. **Tại Pha 4 (Kiểm định Linter):**
   ```markdown
   - **Hệ thống cờ lệnh & Smart Auto-Detection của Linter:**
     * File markdown: `python linter.py [số].md`
     * File song ngữ: `python linter.py -al .agents/resources/[số].aligned.json` (hoặc truyền thẳng file .json)
     * File audit: `python linter.py -a .agents/resources/[số].audit.json` (hoặc truyền thẳng file .json)
     * Kiểm tra chuỗi: `python linter.py -t "nội dung"`
   ```

---

## 4. Checklist Nghiệm Thu Cho Agent Sau (Verification Checklist)

Khi Agent sau tiếp nhận và hoàn tất chỉnh sửa, cần kiểm tra lại các tiêu chí sau:
- [ ] Quy tắc cấm đọc mã nguồn script hỗ trợ (Black-Box Rule) đã được ghi rõ trong `01-translation-core.md`.
- [ ] Tính năng `python linter.py -t "..."` đã được tích hợp làm công cụ kiểm tra nhanh chính thức trong `novel-translator/SKILL.md`.
- [ ] Cờ `-s` của `sample_extractor.py` và cơ chế Smart Auto-Detection của `linter.py` đã được văn bản hóa đầy đủ.
- [ ] Không có mâu thuẫn hay xung đột chỉ thị giữa các file rule và skill.

