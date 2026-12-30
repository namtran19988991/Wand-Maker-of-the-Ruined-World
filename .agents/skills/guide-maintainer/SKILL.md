---
name: guide-maintainer
description: Bảo trì, mở rộng và tái cấu trúc hệ thống hướng dẫn dịch thuật (rules, agents, skills, references, schemas, scripts) đảm bảo cô đọng, phân tách trách nhiệm (SSOT), tương thích parser và đúc rút quy tắc từ bản dịch hiệu đính hoặc phản hồi dương tính giả.
---

# Bảo Trì & Mở Rộng Hệ Thống Hướng Dẫn (Guide Maintainer)

Kích hoạt khi người dùng yêu cầu thêm, sửa, hợp nhất hoặc tái cấu trúc quy tắc (`rules`), `agents`, `skills`, tài liệu tham chiếu (`references`), `schemas` hoặc `scripts`, hoặc khi đúc rút quy tắc mới từ bản chương người dùng đã sửa / cảnh báo dương tính giả của script.

---

## 1. Bản Đồ Phân Định Trách Nhiệm (SSOT) & Tường Lửa Black-Box

Mỗi nguyên tắc chỉ có **một vị trí định nghĩa chính thức**; các tệp khác chỉ tham chiếu khi cần:

| Tệp / Nhóm tệp | Trách nhiệm duy nhất (SSOT) |
|---|---|
| `rules/01-translation-core.md` | Trung thành 100%, ngôi kể, phân đoạn/`* * *`, dấu câu cơ bản, khoảng neo dung lượng, ưu tiên xung đột tiền lệ và bàn giao trung thực *(nạp `always_on`)*. |
| `rules/02-anti-ai-style.md` | Định vị tầng từ vựng 2 chiều, Tiêu chuẩn cắt từ thừa, Mỏ neo 3 mức và **5 Trụ cột Văn phong** *(nạp `always_on`; không chứa quy trình CLI)*. |
| `skills/novel-translator/` | Quy trình dịch 5 Pha (`SKILL.md`), tiền kiểm 2 tầng (`chapter_profile` + `locked_sentences`), Bộ lọc 4 điểm soi Pha 3 và nghiệp vụ Pha 5. |
| `agents/novel-editor.md` | Sứ mệnh ngắn, **tường lửa Black-Box + phân quyền CLI** và hợp đồng JSON đầu ra của BTV. |
| `skills/novel-style-audit/` | Quy trình kiểm toán 3 bước (`SKILL.md`); tiêu chí 5 Trụ cột, Độ dài 2 Nhánh và chuẩn đề xuất (`references/style-audit-rubric.md`). |
| `skills/novel-studio/SKILL.md` | Quy trình và lệnh dựng/chạy/dừng Studio (`generate_reader_editor.py`, `serve_editor.py`, `stop_editor.py`). |
| `skills/guide-verifier/SKILL.md` | Quy trình kiểm chứng A/B cô lập cho thay đổi lớn (bộ test lai 3 nhóm, kiểm thử phân tầng vòng 2–3 và lưu nhánh `verify-<hash6>-log`). |
| `references/tooling-guide.md` | Sổ tay CLI duy nhất (cờ lệnh, Python/PowerShell, phân quyền chạy script, xử lý cảnh báo & dương tính giả). |
| `references/anti-ai-guide.md` | Database 3 bảng 4 cột cho `trap_scanner.py` & `linter.py`. |
| `references/expression-guide.md` | Kỹ thuật cú pháp, nhịp câu, sắc thái trần thuật, tầng từ vựng + ví dụ `JP → VI` sạch Linter. |
| `references/style-guide.md` | Quy chuẩn đặc thù riêng của bộ truyện (Mục `1–10`). |
| `characters.md` / `relationships.md` / `glossary.md` | Database thực thể thuần túy — **chỉ cập nhật qua `entity_recorder.py`**, tuyệt đối không sửa tay; nhân vật cụ thể lưu ở `characters.md`, Mục 1 `glossary.md` chỉ lưu danh xưng chung. |

> [!CAUTION]
> **Tường lửa Black-Box của `novel-editor`:** Không thêm vào `novel-editor.md`, `novel-style-audit/SKILL.md` hay `style-audit-rubric.md` bất kỳ chỉ dẫn nào buộc BTV mở đọc `anti-ai-guide.md`, `style-guide.md`, mã nguồn `.py`, `_jp.txt` hoặc `[số].md`, hay chạy script bị cấm.

---

## 2. Nguyên Tắc Mở Rộng & Phân Luồng Kiến Trúc

- **Tổng quát trước, liệt kê sau:** Ưu tiên diễn đạt thành nguyên tắc có điều kiện áp dụng/ngoại lệ rõ ràng; tránh biến tình huống đặc thù của 1 chương thành quy tắc cứng vĩnh viễn.
- **Phân luồng kiến thức mới đúng đích:**
  - *Từ/cụm cấm cứng hoặc bẫy từ JP có tính quy luật:* đưa vào **đúng 1 bảng** của `anti-ai-guide.md` (Bảng 1: dịch máy/AI-ism; Bảng 2: tiên hiệp/kiếm hiệp/cổ trang; Bảng 3: chống nâng cấp động–tính từ). Bóc từ khóa lõi ngắn gọn; gắn tiền tố **`[Rà theo ngữ cảnh]`** ở Cột 4 cho từ phổ thông, từ đa nghĩa hoặc khẩu ngữ hợp lệ trong thoại để tránh cấm oan.
  - *Kỹ thuật cú pháp, nhịp câu, giọng trần thuật, tầng từ vựng (Mục `2.2`):* cập nhật ví dụ hoặc bổ sung vào `expression-guide.md` (**không** mở tiểu mục `X.Y` mới cho lỗi từ đơn lẻ; tối đa 1–2 ví dụ `JP → VI` sạch Linter mỗi mục).
  - *Quy chuẩn đặc thù bộ truyện (Mục `1–10`):* cập nhật `style-guide.md`.
  - *Lỗi hệ thống lặp lại khi đối chiếu song ngữ:* thêm dấu hiệu nhận diện **khái quát** (hạn chế chèn từ/câu ví dụ cụ thể tạo thiên kiến) vào `style-audit-rubric.md` (`Trụ cột 1` hoặc `4`).
  - *Thực thể, xưng hô, biến thể (`alias`), câu niệm chú mới (Mục `3`):* chạy `entity_recorder.py search` trước rồi cập nhật qua `entity_recorder.py` (cú pháp tại `tooling-guide.md`).

---

## 3. Hợp Đồng Khớp Nối Tệp ↔ Script (Parser Contracts)

Trước khi sửa các tệp dưới đây, bắt buộc bảo toàn nguyên vẹn cấu trúc mà script đang parse:
- **`anti-ai-guide.md` (`linter.py`, `trap_scanner.py`):** Giữ nguyên tiêu đề `## 1. Bảng Bài Trừ...`, `## 2. Bảng Bài Trừ...`, `## 3. Bảng Chuẩn Hóa...` và đúng 4 cột (`Từ gốc JP | Cấm dùng ❌ | Chuẩn ✅ | Lý do`). Không để trống Cột JP, không trùng từ cấm giữa các dòng/bảng, và Cột 3 không được chứa từ cấm của Cột 2.
- **`style-guide.md` (`style_extractor.py`, `context_matcher.py`):** Giữ cố định đánh số Mục `1–10`. Khi đổi nội dung cốt lõi của một mục, đồng bộ `STYLE_SUMMARIES` trong `style_extractor.py` và danh mục Mục 4.2 trong `context_matcher.py`.
- **`expression-guide.md` (`style_extractor.py`, `linter.py`, `preflight_validator.py`):** Giữ nguyên mã tiêu đề `### X.Y.` (`1.1`–`3.4`), mỗi quy tắc con dùng gạch đầu dòng `- **[Tên tình huống]:**` (gom dấu hiệu → xử lý → tránh/ngoại lệ) và khối ví dụ `- **Ví dụ JP–VI:**` (`- JP:` / `- VI:` sạch Linter).
- **`glossary.md` (`entity_recorder.py`):** Giữ nguyên văn 11 tiêu đề `## 1.`–`## 11.`.
- **`style-audit-rubric.md` & `report-schema.json` (`linter.py --audit`):** Giữ nhãn `"Trụ cột 1"` (miễn cảnh báo độ dài khi sửa nghĩa/cú pháp) và `"Trụ cột 4"` (biên chênh nhẹ tầng từ vựng/khẩu khí).
- **JSON Schemas (`preflight-schema.json`, `aligned-schema.json`, `report-schema.json`):** Mọi thay đổi trường đều phải đồng bộ với `preflight_validator.py`, `aligner.py` và `linter.py`.

---

## 4. Quy Trình 3 Bước Thực Thi & Kiểm Chứng

1. **Thẩm định đề xuất & Chọn tệp SSOT:**
   - Xác định loại đầu vào: *(a)* đề xuất sửa/mở rộng quy tắc, tài liệu hoặc script; *(b)* điều tra dương tính giả / xung đột; hoặc *(c) nhánh tùy chọn học từ bản hiệu đính chương* (đối chiếu `JP` – `AI nháp` nếu có – `bản sửa` để tách sở thích 1 cảnh khỏi kỹ thuật tái sử dụng được).
   - **Kiểm chứng tính chính xác trước khi sửa** (không mặc định mọi đề xuất đều đúng hoàn toàn): đối chiếu tính đúng ngữ nghĩa/ngữ pháp, xung đột với `01`/`02`/từ điển/tường lửa Black-Box, nguy cơ *overfitting* 1 cảnh hoặc dương tính giả trên các chương đã dịch (quét thử bằng `Select-String` / `linter.py --text` nếu thêm từ cấm/regex) và đúng tệp SSOT.
   - **Rẽ nhánh:** Nếu đề xuất đạt chuẩn (hoặc chỉ cần điều chỉnh kỹ thuật nhỏ như chọn bảng, bóc từ khóa, gắn `[Rà theo ngữ cảnh]`) ➔ sang Bước 2. Nếu phát hiện sai lệch, xung đột, bắt nhầm diện rộng hoặc có hướng tổng quát tốt hơn ➔ **dừng lại báo bằng chứng và phương án đề xuất** để người dùng chốt trước khi sửa.
   - Xác định **đúng 1 tệp SSOT** đích và các tệp/script liên kết chịu tác động.
2. **Chỉnh sửa đồng bộ:**
   - Sửa tệp đích đúng cấu trúc hợp đồng Mục 3; cập nhật tham chiếu chéo hoặc script liên quan nếu cần, tránh tạo lặp hoặc mâu thuẫn mới.
3. **Kiểm chứng bắt buộc & Báo cáo:**
   - Chạy kiểm định toàn hệ thống:
     ```bash
     python -B .agents/skills/novel-translator/scripts/linter.py --self-check
     ```
   - Chạy thêm kiểm định chuyên biệt theo phạm vi đã sửa:
     - Sửa `anti-ai-guide.md` / `linter.py`: `linter.py --text "<mẫu kiểm thử>"`, `linter.py [số].md`, `trap_scanner.py --search "<từ>"` (kiểm ưu tiên bảng), và `linter.py --aligned` / `--audit` trên 1 chương gần nhất.
     - Sửa `expression-guide.md` / `style-guide.md` / `style_extractor.py`: `style_extractor.py --list`, `style_extractor.py <mục>`, `--phase preflight --compact`, `--technique <X.Y>`.
     - Sửa `characters` / `glossary` / `context_matcher.py` / `preflight_validator.py`: chạy trên `_jp.txt` / `.preflight.json` gần nhất.
   - Với **thay đổi lớn** ảnh hưởng văn phong, cú pháp, biểu đạt cảm xúc hoặc quy trình dịch/kiểm toán (`01`/`02` Core Rules, `expression-guide.md`, `style-audit-rubric.md`, `novel-translator`, `novel-style-audit`), kích hoạt thêm kỹ năng [guide-verifier](../guide-verifier/SKILL.md) để kiểm chứng A/B và chống hồi quy trước khi chốt.
   - Báo cáo ngắn gọn các tệp đã cập nhật, lý do phân luồng và kết quả kiểm chứng thực tế.

---

## 5. Quy Chuẩn Commit Chỉnh Sửa Hướng Dẫn (Khi Người Dùng Yêu Cầu)

Chỉ tạo commit khi người dùng yêu cầu rõ ràng; mặc định không tự commit sau khi chỉnh sửa tệp. Mục tiêu là lưu lịch sử rõ ràng để theo dõi tiến hóa phong cách dịch, đối chiếu nguyên nhân thay đổi và dễ dàng rà soát hoặc gỡ bỏ quy tắc lỗi thời khi cần.

1. **Cô lập phạm vi commit (Atomic Staging):**
   - Chỉ `git add` đúng các tệp thuộc đợt chỉnh sửa quy tắc/hướng dẫn tương ứng (`rules`, `references`, `skills`, `agents`, `schemas`, `scripts` liên quan).
   - Tuyệt đối không gộp chung bản dịch chương (`[số].md`), tệp tài nguyên chương (`.agents/resources/[số]*`) hoặc cập nhật thực thể phát sinh lúc dịch (`characters.md`, `glossary.md`, `relationships.md`) vào commit hướng dẫn.
   - Nếu cùng phiên có nhiều đợt chỉnh sửa độc lập (ví dụ: chỉnh quy tắc văn phong riêng và chỉnh quy trình skill riêng), tách thành commit riêng để có thể kiểm tra (`git show`) hoặc hoàn tác (`git revert`) độc lập.
2. **Cấu trúc commit message tiếng Việt (4 phần chuẩn, thêm phần baseline khi cần đánh giá):**
   - **Tiêu đề (1 dòng):** Tiếng Việt ngắn gọn, nêu rõ quy tắc hoặc định hướng vừa điều chỉnh (tránh tiêu đề chung chung như `update guide`); gắn tiền tố `[Cần đánh giá]` nếu thay đổi cần theo dõi thực tế qua các chương tới.
   - **`Mục đích:`** Ghi rõ nguồn gốc đúc rút (chương nào, lỗi lặp lại hay quy tắc cũ lỗi thời nào), vấn đề cần khắc phục và định hướng phong cách dịch mong muốn.
   - **`Số liệu baseline & tiêu chí đánh giá:` *(chỉ áp dụng cho thay đổi lớn hoặc commit gắn `[Cần đánh giá]`)*:** Ghi gọn số liệu định lượng trước thay đổi (vd: tỷ lệ sửa lớn ngoài Audit, tần suất thêm/bỏ từ), vài tọa độ chương/đoạn tiêu biểu và ngưỡng đạt/cảnh báo hồi quy để đối chiếu lại sau này mà không phải chạy lại thống kê cũ.
   - **`Chi tiết thay đổi:`** Liệt kê theo từng đường dẫn tệp kèm vị trí cụ thể (`Mục X.Y`, `Trụ cột X`, `Bảng X`), nêu rõ phần thêm/sửa/gỡ và ranh giới ngoại lệ.
   - **`Kiểm chứng:`** Liệt kê các lệnh kiểm định đã chạy (`linter.py --self-check`, `style_extractor.py`, `linter.py --text`...) và kết quả thực tế.
   - Trên Windows PowerShell, ưu tiên ghi message UTF-8 không BOM ra tệp tạm rồi chạy `git commit -F <file>` để tránh lỗi mã hóa dấu tiếng Việt.
3. **Xác minh sau commit:** Chạy `git show --stat HEAD` và `git status -s` để xác nhận commit chỉ chứa đúng tệp mục tiêu, nội dung tiếng Việt không lỗi dấu, rồi báo mã commit ngắn cho người dùng.
