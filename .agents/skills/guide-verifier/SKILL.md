---
name: guide-verifier
description: Kiểm chứng hiệu quả các đợt chỉnh sửa lớn về quy tắc dịch thuật, văn phong, expression-guide, rubric và quy trình dịch/audit bằng thực nghiệm A/B cô lập, kiểm thử phân tầng vòng 2–3 và lưu vết nhánh verify.
---

# Kiểm Chứng Thay Đổi Hướng Dẫn Dịch Thuật (Guide Verifier)

Kích hoạt sau khi thực hiện các **thay đổi lớn** ảnh hưởng đến văn phong, cú pháp, biểu đạt cảm xúc hoặc quy trình dịch/kiểm toán (`01`/`02` Core Rules, `expression-guide.md`, `style-audit-rubric.md`, `novel-translator`, `novel-style-audit`, `style-guide.md`).

> **Không dùng cho sửa nhỏ:** Với thay đổi cục bộ (thêm 1–2 từ cấm vào `anti-ai-guide.md`, vá 1 dòng regex, thêm thuật ngữ) chỉ cần kiểm định bằng `linter.py --self-check` và `linter.py --text` theo `guide-maintainer/SKILL.md`.

---

## 1. Vòng 1 — Kiểm Chứng Đầy Đủ (Full Benchmark 4 Bước)

### Bước 1: Dựng bộ dữ liệu test lai 3 nhóm (`.agents/resources/90001_jp.txt`)
Gộp **~60–85 đoạn JP** thành 1 chương giả lập dùng dải số cách biệt `90001` (nếu cần nhiều bộ song song dùng `90002`, `90003`...; tương thích 100% với mọi script/schema thuần số mà không bao giờ trùng chương thật; có tiêu đề giả, ngăn cảnh bằng `***`, không dùng khoảng trắng trong tên file), lưu bảng ánh xạ `manifest` (nhóm, số chương nguồn, bản `AI cũ`, `Bản chốt`) vào thư mục scratch:

| Nhóm | Tính chất | Quy mô & Nguồn chọn | Mục tiêu |
|---|---|---|---|
| **Nhóm B (Lõi chống hồi quy)** | **Cố định** *(chỉ đổi khi gu dịch đổi lớn)* | ~20–25 đoạn vốn được người dùng **giữ nguyên** (gồm đoạn giải thích câu ngắn logic, nhịp hồi hộp, thoại chuẩn). | Bảo đảm quy tắc mới không gây hồi quy hoặc "nới quá tay" (bôi chữ, sến sẩm, gộp mất nhịp dừng). |
| **Nhóm A (Mục tiêu đợt sửa)** | **Động theo đợt** | ~25–35 đoạn liên hoàn từ các chương vừa đúc rút quy tắc, chứa dày lỗi thuộc đợt chỉnh sửa hiện tại. | Đo trực tiếp mức độ khắc phục lỗi mới sửa. |
| **Nhóm C (Tập mù ngoài mẫu)** | **Động, luân phiên** | ~15–20 đoạn từ 1 chương **ngoài phạm vi đúc rút đợt này** (chương chưa xem hoặc chương mới gần nhất). | Kiểm tra khả năng tổng quát hóa, chống "học tủ" theo Nhóm A. |

- **Chống rò rỉ dữ liệu (Bắt buộc):** Loại trừ 100% các câu đã trích làm ví dụ trong `expression-guide.md` khỏi bộ test.

### Bước 2: Chạy thực nghiệm cô lập (Pha 1 → Pha 4.2)
Khởi chạy một subagent `self` mới hoàn toàn (không có lịch sử hội thoại sửa rule) thực thi trọn `novel-translator/SKILL.md` trên `.agents/resources/90001_jp.txt` với 3 ràng buộc bắt buộc:
1. Chạy đủ **Pha 1 → Pha 2 → Pha 3 → Pha 4.1 & 4.2** (chạy đủ script tiền kiểm, `preflight_validator.py`, `linter.py`, `aligner.py`, `linter.py --aligned`, gọi `novel-editor` xuất `90001.audit.json`, kiểm `aligner.py --check` và `linter.py --audit`).
2. **Khóa rò rỉ đáp án:** Tuyệt đối cấm đọc các file `[số].md`, `.aligned.json`, `.audit.json` của các chương có mặt trong bộ test và báo cáo xu hướng (`editing-style-trends.md`); mọi lệnh `precedent_search.py` bắt buộc kèm cờ `--before <số chương nhỏ nhất trong bộ test>`.
3. **Cô lập dữ liệu dự án:** Dừng ngay sau Pha 4.2 — **không** chạy Pha 5 (`entity_recorder.py`) và **không** mở Studio (`serve_editor.py`).

### Bước 3: Chấm điểm A/B theo 4 chỉ số (không dùng "% đồng nhất mặt chữ")
Đối chiếu song song **`AI cũ` | `AI mới (90001.md)` | `Bản chốt`** và soi transcript + output script theo 4 chỉ số:

| # | Chỉ số | Cách đo | Ngưỡng đạt |
|---|---|---|---|
| **1** | **Giảm công sửa (Nhóm A & C)** | Tỷ lệ đoạn từng phải sửa ở `AI cũ` mà `AI mới` **dùng được ngay hoặc chỉ chỉnh rất nhẹ** *(bỏ qua đổi xưng hô theo ngữ cảnh riêng)*. | **≥ 55–65%** |
| **2** | **Chống hồi quy (Nhóm B)** | Tỷ lệ đoạn vốn giữ nguyên ở `AI cũ` mà `AI mới` **vẫn gọn, đúng nhịp, không bôi vẽ/sến/lệch tông**. | **≥ 90%** |
| **3** | **Độ sạch & Phân tầng Audit BTV (`90001.audit.json`)** | Phân loại đề xuất của `novel-editor` theo `severity` (`high` / `medium` / `low`) và đối chiếu tỷ lệ lỗi nặng thật sự vs. **bắt bẻ máy móc** (hạ tông Hán-Việt thông dụng, ép đảo câu đã thuận). | Bắt bẻ máy móc **≤ 10%**; theo dõi riêng xu hướng lỗi `high` |
| **4** | **Log & độ ổn định Script** | Kiểm tra thứ tự gọi lệnh, xác minh 0 rò rỉ trong transcript, kiểm `preflight.json`, và xem `linter.py --aligned` / `--audit` có bùng cảnh báo giả mới không. | **0 lỗi cứng**, không vỡ ngưỡng Linter |

### Bước 4: Khoanh vùng nguyên nhân nếu chưa đạt
- Văn bản còn thô/lệch cảm xúc/thoại cứng → điều chỉnh tại `expression-guide.md`.
- Nhóm B bị bôi dài, Hán-Việt sến hoặc mất nhịp → siết ranh giới tại `02-anti-ai-style.md`.
- BTV vẫn bắt bẻ máy móc hoặc bỏ sót lỗi trọng tâm → tinh chỉnh `style-audit-rubric.md` / `novel-editor.md` *(giữ nguyên tường lửa Black-Box)*.
- Script báo cảnh báo giả nhiều hơn → rà `anti-ai-guide.md` (`[Rà theo ngữ cảnh]`) hoặc regex trong `linter.py`.

---

## 2. Vòng 2 / Vòng 3 — Kiểm Thử Phân Tầng & Điểm Dừng

Khi kết quả Vòng 1 làm phát sinh chỉnh sửa bổ sung, chạy kiểm chứng lại theo mức độ tác động (tránh chạy lại full 85 đoạn một cách lãng phí):

1. **Nhánh 2A — Sửa tinh chỉnh cục bộ** *(chỉnh 1 mục trong `expression-guide.md` hoặc 1 sắc thái từ vựng/cảm xúc, không đụng Core Rules, Rubric hay Linter)*:
   - Chạy **Test mù vi mô (Micro-Test, 10–15 câu)**: chọn **6–10 câu bị lệch ở Vòng 1** thuộc đúng vấn đề vừa sửa + **4–6 câu đối chứng cùng loại nhưng đã đạt ở Vòng 1**.
   - Trộn lẫn ẩn nhãn thành danh sách trung tính `1..N`, kèm 1 dòng ngữ cảnh ngắn + xưng hô cho từng câu; giao một subagent `self` mới dịch trực tiếp theo bộ rules/skill/`expression-guide.md` hiện hành (**không** chạy script, **không** chạy audit, **cấm** đọc bản dịch cũ/chương gốc).
   - *Ngưỡng đạt:* Cải thiện rõ **≥ 75%** nhóm câu lệch **và** **0 hồi quy nặng** ở nhóm câu đối chứng (không bị làm khô/nhạt cảm xúc).
2. **Nhánh 2B — Sửa ảnh hưởng diện rộng** *(sửa Core Rules `01`/`02`, `style-audit-rubric.md`, `anti-ai-guide.md` hoặc `linter.py`)*:
   - Chạy lại phần cảnh bị tác động + **Nhóm B** kèm `linter.py` và `novel-editor` audit để xác minh không phát sinh xung đột chéo giữa người dịch, Linter và BTV.
3. **Điểm dừng chống *overfitting*:**
   - Giới hạn tối đa **2 vòng tinh chỉnh nhỏ** sau Vòng 1. Nếu sau Vòng 2/3 chỉ còn 1–2 chỗ lệch gu chọn từ lẻ tẻ (không thành quy luật), **dừng sửa rule** và chuyển sang kiểm chứng thực tế trên 2–3 chương dịch mới tiếp theo.

---

## 3. Lưu Trữ Kết Quả & Dọn Dẹp (Nhánh `verify-<hash6>-log`)

- **Nếu người dùng muốn lưu vết kiểm chứng trên nhánh riêng (khuyến nghị cho thay đổi lớn):**
  1. Commit riêng các tệp hướng dẫn/script đã chốt lên nhánh `main` theo `guide-maintainer/SKILL.md` Mục 5; lấy **6 ký tự đầu mã commit** (`<hash6>`).
  2. Tách nhánh mới `verify-<hash6>-log` từ chính commit đó.
  3. Lập tệp nhật ký `.agents/resources/90001.verify-log.md` ghi gọn: cấu trúc bộ test 3 nhóm, bảng 4 chỉ số Vòng 1, danh sách lệnh script đã chạy và kết quả Micro-Test Vòng 2/3 (nếu có).
  4. Commit vào nhánh `verify-<hash6>-log` toàn bộ các tệp kiểm thử (`90001.md`, `.agents/resources/90001_jp.txt`, `90001.preflight.json`, `90001.aligned.json`, `90001.audit.json`, `90001.verify-log.md`) cùng báo cáo xu hướng `.agents/references/editing-style-trends.md` (nếu có).
  5. Chuyển về lại nhánh `main` và xác minh `git status -s` sạch hoàn toàn.
- **Nếu người dùng không cần lưu vết:** Xóa sạch toàn bộ file tạm `90001.md` và `.agents/resources/90001*` sau khi nghiệm thu.
