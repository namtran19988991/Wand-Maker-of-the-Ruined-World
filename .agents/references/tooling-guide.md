# Sổ tay công cụ dịch và biên tập

Chạy lệnh từ gốc workspace. Dùng Python 3.9 trở lên và thư viện chuẩn. Lưu văn bản bằng UTF-8, ưu tiên không BOM. Các ví dụ dùng `python -B`. Kiểm tra bằng `python --version`, hoặc `py -3 --version` trên Windows. Nếu lệnh trỏ tới Windows Store hoặc không chạy, dùng một Python đã cài và xác nhận phiên bản. Trong PowerShell, gọi đường dẫn đầy đủ bằng `& 'C:/…/python.exe' -B ...`. Cần quyền ghi vào `.agents/resources/` và gốc workspace để hoàn tất dịch. Nếu quyền hoặc runtime thiếu, dùng cơ chế cấp quyền của môi trường hoặc báo đúng bước chưa chạy được.

## Dịch và tra cứu

Thay `[số]` bằng số chương. Đường dẫn gốc của các công cụ dưới đây là `.agents/skills/novel-translator/scripts/`.

| Công cụ | Đối số thường dùng | Ai dùng |
|---|---|---|
| `context_matcher.py` | `.agents/resources/[số]_jp.txt` (tùy chọn `--section 1..4` xem lẻ, `--all-relationships` hiện đủ mọi cặp quan hệ, hoặc `-o .agents/resources/[số].context.md` để người dùng tự xuất file đọc khi cần). Hiện nhân vật, xưng hô (gồm Mục 2.1), thuật ngữ và quy chuẩn văn phong (Mục 4) — không in bảng bẫy. | Người dịch |
| `style_extractor.py` | `--technique 1.2 2.1`, `--list`, `6 8` (tra mục cần thiết), `--phase preflight` (kiểm tra liên kết mẫu khi bảo trì) | Người dịch và BTV |
| `sample_extractor.py` | `--list` (mục lục tiểu mục), `-s 1.2 4.1 18.1 20.1 --syntax`, `-r`, `--audit` | Người dịch (dùng `--list`, `-s ... --syntax`) và BTV (dùng `--list`, `-s ... --syntax`, `-r`, `--audit`) |
| `trap_scanner.py` | `.agents/resources/[số]_jp.txt` chạy mặc định ở Pha 1 (hiện ngưỡng bẫy tiền kiểm và 1 dòng JP đầu cho từng biến thể khớp + danh sách số dòng còn lại); `--phrase <cụm...>` xem mọi dòng khớp; `--search <từ JP/VI>` tra thẳng quy tắc trong `anti-ai-guide.md` (thêm `--summary` 1 dòng/bẫy, `--full` xem cả dòng, `--all` quét hết). | Người dịch |
| `preflight_validator.py` | `.agents/resources/[số].preflight.json` (Schema v2: bẫy + `locked_sentences`). | Người dịch |
| `aligner.py` | `.agents/resources/[số]_jp.txt [số].md [đường dẫn xuất JSON]`. Thêm `--check` để đối chiếu file đã có với hai đầu vào. | Người dịch |
| `aligner.py --peek` | `[số] --block <id> --radius 3` hoặc `[số] --line <dòng VI>`. Bán kính tối đa 5. | Người dịch và BTV khi nghi lệch đoạn. CLI chỉ trả cửa sổ hẹp của nguồn JP và VI. |
| `linter.py` | `[số].md`, `--preflight <file.json>`, `--aligned <file.json>`, `--audit <file.json>`, `--file <file.txt>`, `--text '<cụm>'` | BTV dùng `--aligned` và `--audit` |

Người dịch và BTV đọc trực tiếp toàn bộ `.agents/references/expression-guide.md` (đã tích hợp các mẫu đại diện) trước khi chọn câu khóa hoặc bắt đầu kiểm toán. Ở Pha 1, chạy song song `context_matcher.py .agents/resources/[số]_jp.txt` (dùng `--section <số>` khi chỉ tra nhanh 1 mục; cờ `-o` dùng khi người dùng muốn xuất ra tệp `.context.md` để tự đọc) cùng `trap_scanner.py .agents/resources/[số]_jp.txt` để lấy đủ ngữ cảnh chương và danh sách bẫy. Tiếp theo, xem mục lục tiểu mục của `human-samples.md` qua `sample_extractor.py --list`, đối chiếu với các câu khó trong chương để chọn các mã tiểu mục thực sự khớp với chương (tránh gọi trùng các mã đã gắn nhãn `[đã có ở expression-guide]`) và chạy `sample_extractor.py -s <các mã> --syntax` (hay `style_extractor.py --technique <mã>`) để học chi tiết các mẫu JP–VI phù hợp trước khi khóa câu tiền kiểm và khi gặp cấu trúc mới lúc dịch. Lệnh `--list` và các số mục 1–10 của `style_extractor.py` dùng để tra `style-guide.md` — chỉ truyền đúng các mục cần thiết chưa có ở Mục 4.1 để đọc gọn ngay trên stdout.

**Tra cứu dẫn chiếu cũ.** Mục 11 và 12 từng nằm trong `style-guide.md` và dùng cùng số trong bản đầu của `expression-guide.md`. Hiện Mục 11 tương ứng Mục 1 (cú pháp và nhịp câu), còn Mục 12 tương ứng Mục 2 (sắc thái trần thuật). Số sau dấu chấm giữ nguyên. Ví dụ `11.2` thành `1.2`, `12.1` thành `2.1`. CLI vẫn nhận `style_extractor.py 11 12` để mở đầy đủ hai mục và `--technique 11.2 12.1` để tra kỹ thuật theo mã cũ. Dùng số mục mới và tên file khi ghi dẫn chiếu mới. Mã mẫu trong `human-samples.md` dùng hệ đánh số riêng.

Ghi file hoàn chỉnh trước và quét toàn file. Khi sửa, chạy lại trên bản đã sửa. `[FAILED]` chỉ lỗi cần xử lý. Với `[PASSED WITH WARNINGS]` hoặc lỗi cơ học bằng 0 kèm cảnh báo, đối chiếu với nguyên tác. Các dòng **[Rà theo ngữ cảnh]** và mốc dung lượng chỉ để rà lại. `linter.py --preflight` quét câu Việt. Cổng tiền kiểm dùng `preflight_validator.py` để kiểm thêm nguồn JP, bẫy và cấu trúc. Bản quét Markdown kiểm dòng trống và các mẫu cơ học. Lệnh `--aligned` chỉ điểm đoạn cần rà. Khi số đoạn JP–VI lệch ở bất kỳ block nào, báo cáo nêu vị trí lệch trước và tạm dừng rà tỷ lệ, ngoặc thoại theo cặp. Các kiểm tra trên bản Việt vẫn chạy. Dùng `aligner.py --peek` để soi chỗ lệch, rồi chạy lại sau khi căn chỉnh. Người dịch tự đối chiếu nội tâm, ranh giới đoạn và độ đủ nghĩa theo checklist. Cờ `--text` (`-t`) chỉ dùng để kiểm thử đơn lẻ ngoài quy trình dịch/audit (như xác minh quy tắc hoặc mẫu mới trong `translation-learner`); tuyệt đối không gọi lẻ tẻ từng câu nháp trước khi ghi `[số].md`, `.preflight.json` hay `.audit.json`.

## Thực thể và tiền lệ

```powershell
python -B .agents/skills/novel-translator/scripts/entity_recorder.py search '<từ khóa JP hoặc VI>' ['<từ khóa 2>' ...]
python -B .agents/skills/novel-translator/scripts/entity_recorder.py character --jp '<tên JP>' --vi '<tên VI>' --role '<vai trò>'
python -B .agents/skills/novel-translator/scripts/entity_recorder.py relationship --a '<A>' --b '<B>' --self-a '<A tự xưng>' --call-b '<A gọi B>' --note '<khi nào gọi bằng tên, biến thể>'
python -B .agents/skills/novel-translator/scripts/entity_recorder.py glossary --list
python -B .agents/skills/novel-translator/scripts/entity_recorder.py glossary --cat 3 --jp '<câu chú JP>' --vi '<dịch VI>' --type '<loại>' --desc '<ngữ cảnh>'
python -B .agents/skills/novel-translator/scripts/entity_recorder.py alias --target <character|glossary> --match '<tên hoặc từ đã có>' --add-jp '<cách gọi JP mới>' [--add-vi '<cách gọi VI mới>']
```

Các lệnh trên do người dịch thực hiện. `entity_recorder.py search` tự liên kết tên chuẩn từ `characters.md` sang `relationships.md` khi tra bằng tên JP. Điền số mục theo `--list`. Câu thần chú và lời niệm luôn thuộc Mục 3. Hai cột đại từ ghi cách xưng hô mặc định. Ghi cách gọi bằng tên, họ hoặc biến thể trong nội tâm ở cột ghi chú. Khi nhân vật hoặc thuật ngữ đã có xuất hiện dưới một cách gọi khác chưa được ghi nhận (như gọi tắt, mã hiệu hoặc biến thể từ JP mới), dùng `entity_recorder.py alias` để nối thêm cách gọi mới vào đúng dòng đã tồn tại nhằm giúp `context_matcher.py` nhận diện ở các chương sau (chỉ nối thêm biến thể mới; không dùng để sửa đè cách dịch cũ khi có xung đột).

Nếu người dịch cần tìm tiền lệ, dùng `Select-String -LiteralPath <các file chương trước> -SimpleMatch -Pattern '<cụm>' -Context 1,1` hoặc `rg -F -C 1` trên danh sách file chương trước có liên quan. Quy tắc xử lý xung đột tiền lệ và bổ sung biến thể thực hiện theo [SKILL.md](../skills/novel-translator/SKILL.md). Khi CLI gặp lỗi hoặc thiếu dữ liệu, người dịch có thể đọc phần tham chiếu liên quan và báo lý do. BTV mặc định giữ nguyên tên riêng/thuật ngữ của người dịch (không tra cứu thực thể hay tiền lệ chương trước), và báo vướng mắc cho người dịch nếu cần truy cập ngoài dữ liệu và công cụ audit được phép.

## Studio

Các lệnh chi tiết nằm trong [novel-studio](../skills/novel-studio/SKILL.md). Các lệnh cơ bản:
- **Tạo giao diện HTML và chạy server (mặc định cổng 3006):**
  ```powershell
  python -B .agents/skills/novel-studio/scripts/generate_reader_editor.py [số] [số].md .agents/resources/[số].audit.json <đường_dẫn_html> 3006
  python -B .agents/skills/novel-studio/scripts/serve_editor.py [số] --port 3006 --html-path <đường_dẫn_html>
  ```
- **Dừng server và giải phóng cổng 3006:**
  ```powershell
  python -B .agents/skills/novel-studio/scripts/serve_editor.py --stop --port 3006
  # Hoặc dùng script dừng nhanh:
  python -B .agents/skills/novel-studio/scripts/stop_editor.py 3006
  ```
Nếu không xác nhận được dịch vụ cục bộ, bàn giao file chương và audit hợp lệ qua liên kết file.
