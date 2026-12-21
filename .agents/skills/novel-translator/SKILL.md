---
name: novel-translator
description: Dịch chương tiếng Nhật của dự án sang tiếng Việt, từ xác định nguyên tác, tiền kiểm và chuyển ngữ đến đối chiếu song ngữ, bàn giao Studio và cập nhật danh xưng.
---

# Quy trình dịch chương

Áp dụng khi người dùng yêu cầu dịch một chương của dự án. Đọc [quy tắc dịch](../../rules/01-translation-core.md), [quy tắc văn phong](../../rules/02-anti-ai-style.md) và [sổ tay CLI](../../references/tooling-guide.md) (cách chọn Python trên Windows, danh mục cờ CLI đầy đủ). Các lệnh chạy từ gốc workspace với Python 3.9 trở lên.

## Phân tầng mô hình & điều phối Subagent

| Vai trò | Phạm vi | Cấu hình `Model` khi gọi `invoke_subagent` |
|---|---|---|
| **Main Agent (Điều phối)** | Pha 1.1–1.2, 4.1 (xác minh cơ học), 4.2–4.4, 5 & trao đổi với người dùng | Dùng model hiện tại của phiên chat *(khuyến nghị model nhẹ/nhanh, không cần bật Orchestrator)* |
| **Subagent Dịch ([novel-writer](../../agents/novel-writer.md))** | Pha 1.3–3 (ngữ cảnh sạch, gồm đọc sâu JP, tra bổ sung & tự chốt căn chỉnh song ngữ) & sửa `[số].md` khi Pha 4.1 báo lỗi cơ học | **`Gemini Neon (XHigh)`** *(fallback sang `pro` nếu phiên/môi trường không dùng dòng Gemini hoặc tên model không khả dụng)* |
| **Subagent Audit ([novel-editor](../../agents/novel-editor.md))** | Pha 4.2 (giữ nguyên tường lửa Black-Box) | **`Gemini Neon (XHigh)`** *(fallback sang `pro` nếu phiên/môi trường không dùng dòng Gemini hoặc tên model không khả dụng)* |

- Mặc định truyền `Gemini Neon (XHigh)` cho cả hai subagent khi đang chạy trên hệ sinh thái Gemini; tự động fallback sang `pro` nếu model phiên hiện tại không thuộc dòng Gemini hoặc `invoke_subagent` không hỗ trợ lựa chọn đó.
- **Fallback:** Nếu môi trường không hỗ trợ subagent hoặc người dùng yêu cầu dịch trực tiếp không qua subagent, Main Agent tự thực hiện trọn vẹn Pha 1.3 → Pha 3.

## Pha 1. Xác định nguồn và tiền kiểm

1. **Xác định nguồn chương:**
   - Dùng `.agents/resources/[số]_jp.txt` làm nguồn chuẩn.
   - Nếu chưa có nguồn cục bộ: lưu nguyên văn toàn bộ nguyên tác người dùng dán hoặc lấy từ link được chỉ định (gồm tiêu đề và ngắt đoạn); nếu thiếu nguyên tác hoặc link không lấy đủ chương thì yêu cầu người dùng cung cấp.
   - Nếu người dùng chỉ rõ bản mới thay thế bản cũ: lưu bản mới và lập lại tiền kiểm, căn chỉnh, audit. Nếu có hai bản khác nhau chưa rõ chọn bản nào: giữ cả hai và hỏi người dùng.
   - Nếu đã có `[số].md`: tiếp tục từ bản đó khi được yêu cầu rà hoặc tiếp tục; chỉ thay thế toàn chương khi được yêu cầu dịch lại.
2. **Đóng gói ngữ cảnh, bẫy từ cấm, rà xung đột & bàn giao sang `novel-writer`:**
   - Đọc lướt vài dòng đầu `.agents/resources/[số]_jp.txt` để kiểm tra xem đầu chương có nối tiếp trực tiếp cảnh cuối chương liền trước không, sau đó chạy **1 lệnh hợp nhất**:
     ```bash
     python -B .agents/skills/novel-translator/scripts/context_matcher.py .agents/resources/[số]_jp.txt --pack -o .agents/resources/[số].context.md
     ```
     *(Thêm `--tail 6` khi đầu chương nối tiếp trực tiếp cảnh cuối chương trước; lệnh `--pack` tự động ghi trọn Mục 1–4 ngữ cảnh/văn phong, Mục 5 bẫy từ cấm chế độ gọn từ `trap_scanner.py`, Mục 6 rà xung đột tiền lệ 5 chương gần nhất từ `precedent_search.py`, và Mục 7 đoạn nối mạch nếu có `--tail`, đồng thời in tóm tắt điều phối gọn ra `stdout`.)*
   - Kiểm tra `stdout` của lệnh trên: nếu thiếu nguyên tác hoặc phát hiện xung đột tiền lệ ở `glossary.md`/`characters.md` cần người dùng chốt, giải quyết trước khi gọi `novel-writer`.
   - **Điểm bàn giao sang `novel-writer` (khi dùng subagent):** Gọi `invoke_subagent` với `TypeName: "novel-writer"`, `Role: "Dịch Giả Chương [số]"` và `Model` theo bảng phân tầng ở đầu file. Gửi `Prompt` gọn gồm: đường dẫn `.agents/resources/[số]_jp.txt`, `.agents/resources/[số].context.md`, đầu ra cần tạo (`.agents/resources/[số].preflight.json`, `[số].md`, `.agents/resources/[số].aligned.json`), quyết định xử lý xung đột và chỉ thị riêng của người dùng (nếu có). Chờ `novel-writer` hoàn tất trọn gói Pha 1.3 → Pha 3 và trả JSON trạng thái (nếu `novel-writer` trả `"status": "BLOCKED"` do phát hiện xung đột lớn cần người dùng chốt, trao đổi với người dùng rồi gửi tiếp qua `send_message`) trước khi sang Pha 4.1.
3. **Phân tích sâu nguyên tác, nạp kỹ thuật diễn đạt & tra cứu bổ sung *(do `novel-writer` thực hiện; Main Agent chỉ thực hiện khi chạy nhánh Fallback)*:**
   - Đọc toàn văn `[số]_jp.txt` kết hợp `.context.md` để xác định người nói, người nghe và nghĩa trong từng đoạn; làm rõ các mục *Khớp một phần* ở Mục 1 và đối chiếu cột *Ghi chú & Thái độ* của `relationships.md` ở Mục 2 để phân biệt xung đột thật với thay đổi xưng hô theo giai đoạn hoặc cảm xúc của cảnh.
   - Đọc trực tiếp toàn bộ [hướng dẫn diễn đạt](../../references/expression-guide.md) để áp dụng xuyên suốt Pha 1 → Pha 3 *(không cần gọi thêm `style_extractor.py --phase preflight --compact` sau khi đã đọc trực tiếp tệp)*.
   - **Tra cứu bổ sung phục vụ chất lượng bản dịch (chủ động chạy khi cần):**
     - *Quy chuẩn `style-guide.md` (`1–10`):* dùng `style_extractor.py` và chỉ truyền các số mục còn thiếu ngoài Mục 4.1 mà chương có dấu hiệu liên quan; nếu cần từ `4` mục trở lên, chia làm 2 lệnh song song (tối đa `2–3` mục/lệnh) để tránh bị cắt stdout.
     - *Tiền lệ tên riêng, danh hiệu, thuật ngữ thế giới quan, hậu tố tiêu đề hoặc xưng hô cần nhất quán:* dùng `precedent_search.py --before [số] '<từ 1>' '<từ 2>' ...` (ưu tiên gộp từ khóa cho gọn, được phép tra thêm khi phát hiện cụm cần kiểm chứng — **không mở đọc toàn bộ file `.md` chương cũ** và **không gọi thừa `entity_recorder.py search` ở Pha 1**). **Tuyệt đối không** tra hay dùng tiền lệ để khóa cứng từ vựng đời thường (không gian sinh hoạt, đồ vật, hành động...); luôn dịch tự nhiên theo ngữ cảnh câu hiện tại.
     - *Đào sâu ngữ cảnh/bẫy khi `.context.md` chế độ gọn chưa đủ chi tiết:* được phép gọi `context_matcher.py` với `--all-relationships` / `--verbose --section ...`, `trap_scanner.py` với `--phrase` / `--verbose` / `--full`, hoặc `precedent_search.py --tail N [--bilingual]`.
   - Mặc định tin tưởng kết quả `context_matcher.py` đối với các mục không bị cảnh báo. Khi tài liệu tham chiếu (`glossary.md`, `relationships.md`, `characters.md`) xung đột với tiền lệ ở các chương gần nhất trong cùng bối cảnh/giai đoạn: **ưu tiên dùng từ/danh xưng theo tiền lệ của các chương gần nhất** (không tự sửa đè mục cũ) và ghi vào `precedent_conflicts` để báo ở Pha 5.
   - Chỉ mở phần liên quan của tài liệu tham chiếu khi CLI lỗi hoặc thiếu thông tin; ghi rõ tệp và lý do vào `direct_reference_reads` khi bàn giao.
4. **Lập hồ sơ tiền kiểm 2 tầng `.agents/resources/[số].preflight.json`:**
   - Lập theo [schema tiền kiểm](scripts/preflight-schema.json) (`chapter`, `chapter_profile`, `locked_sentences`), tách riêng 2 tầng:
     - **Tầng 1 — `chapter_profile` (Hồ sơ điểm nhìn, đại từ & rủi ro đặc thù của chương):**
       - `pov_and_tone` (1 dòng): Xác định rõ ngôi kể, điểm nhìn và các chế độ văn bản chính trong chương (vd: tự sự ngôi 1 pha hài hước + đoạn tường thuật gián tiếp trung tính, hoặc ngoại truyện ngôi 3 khách quan).
       - `entity_pronouns` (mảng string, có thể `[]`): Chỉ chốt đại từ dẫn truyện/xưng hô cho nhân vật, sinh vật hoặc nhóm **mới xuất hiện hoặc dễ nhầm đại từ** trong chương (1–2 dòng trọng tâm; không cần liệt kê lại nhân vật cố định đã rõ trong `relationships.md`).
       - `chapter_risks` (`1–5` mục): Chỉ ghi nhận các rủi ro dễ trượt **đặc thù của riêng chương này** (không liệt kê lại quy tắc chung mang tính thủ tục). Mỗi mục gồm `focus` (mô tả gọn rủi ro, có thể kèm mã `expression-guide.md` nếu khớp), `sample_lines` (`1–3` số dòng thực trong `[số]_jp.txt`, không chép câu JP) và `guardrail` (1 dòng lưu ý thực thi kèm ranh giới tránh áp dụng máy móc).
     - **Tầng 2 — `locked_sentences` (Giải phẫu & khóa mẫu câu phức tạp):** Chọn tại các vị trí nguồn khác nhau, ghi `jp_start_line`:

       | Dung lượng nguồn JP | Mục tiêu câu khóa tối thiểu (`locked_sentences`) |
       |---|---:|
       | Dưới 2.500 ký tự | 2 |
       | Từ 2.500 đến 5.000 ký tự | 3 |
       | Trên 5.000 ký tự | 3 |

     - Khi nguồn quá ngắn, chọn số câu thực sự có. Ưu tiên chọn **đa dạng loại rủi ro** thay vì chỉ dồn vào các câu dài nhất — gồm cả câu dễ sai nghĩa/kết hợp từ, chơi chữ/quán ngữ, câu niệm chú hoặc cụm bổ nghĩa chồng chéo (*lưu ý:* câu khóa chỉ là **mẫu neo chiến lược** ở preflight, không giới hạn phạm vi áp dụng hướng dẫn và không được miễn trừ rà lại ở Pha 3). Mỗi mục ghi `jp_start_line`, `jp_sentence`, `locked_vietnamese`, `note` (1 dòng nêu điểm xử lý chính), và `reference` tùy chọn (dạng `expression-guide.md Mục X.Y` hoặc `Mục X` khi vận dụng kỹ thuật diễn đạt). Khi gộp câu, ghi đủ câu JP và dùng số dòng của câu đầu.
     - Trước khi chốt `locked_vietnamese`, đối chiếu **Thứ bậc ưu tiên, 5 Trụ cột và Mỏ neo 3 mức** (`02-anti-ai-style.md`) và **đọc xuôi đơn ngữ lại câu Việt** để bảo đảm rõ chủ thể, quan hệ bổ nghĩa và trường nghĩa.
5. **Kiểm định tiền kiểm:** Chỉ cần chạy `preflight_validator.py` trên file đã ghi (validator đã tự gọi bộ quét từ cấm trên `locked_vietnamese`, không cần chạy kèm `linter.py --preflight`); xử lý lỗi cơ học và đối chiếu các cảnh báo ngữ cảnh trước khi sang Pha 2. Nếu công cụ chưa chạy được sau khi thử Python khả dụng, ghi rõ bước chưa xác minh. Có thể bàn giao phần đã dịch và tự đối chiếu với trạng thái bản nháp nếu vẫn có đủ nguyên tác.

## Pha 2. Dịch tuần tự

- Giữ ngôi kể, ranh giới đoạn và lượt thoại. Đối chiếu từng đơn vị nghĩa, chủ thể, thời điểm, quan hệ giữa các vế và sắc thái. Áp dụng **Thứ bậc ưu tiên 3 tầng** (`02-anti-ai-style.md`): bảo toàn 100% nội dung và sắc thái gốc, chủ động chọn khung câu và từ ngữ tiếng Việt đơn giản, tự nhiên nhất theo đúng vai nói và ngữ cảnh (chỉ giữ nguyên cấu trúc gốc khi câu Việt đã đạt đồng thời cả hai tiêu chuẩn trên).
- Tuân thủ xuyên suốt **5 Trụ cột và Mỏ neo 3 mức** (`02-anti-ai-style.md`) cho **mọi câu đang dịch**, giữ đúng điểm cân bằng đủ nghĩa–tự nhiên.
- Áp dụng trực tiếp các câu `locked_vietnamese` tại đúng vị trí đã khóa, đồng thời vận dụng `chapter_profile` và toàn bộ nguyên tắc trong `expression-guide.md` trên **mọi đoạn đang dịch** — kể cả câu ngắn/trung bình ngoài `sample_lines` và đặc biệt tại các điểm chuyển chế độ (thoại/tự sự hài hước ↔ tường thuật gián tiếp/giải thích khách quan). Chỉ học kỹ thuật diễn đạt từ ví dụ, tuyệt đối không sao chép từ lóng hay khẩu khí sang bối cảnh không tương đương.
- Xác định rõ câu nào là lời kể lại, suy đoán, giải thích cơ chế hoặc lời thoại để giữ đúng nguồn thông tin và mức độ biểu cảm của câu JP.

## Pha 3. Rà bản Việt và kiểm định cơ học

1. **Xuất bản dịch & dọn lỗi cứng lần đầu:** Xuất toàn bộ chương sang `[số].md` ở gốc workspace với tiêu đề `# Chương [số]: [Tên chương]`, cách đoạn một dòng trống và chuẩn dấu câu theo rules, rồi chạy `linter.py [số].md` để dọn sạch **lỗi cứng (`[FAILED]`)** trước *(chưa kết luận vội hay bỏ qua các cảnh báo ngữ cảnh ở bước này)*.
2. **Đọc xuôi đơn ngữ tách biệt trên `[số].md` (Bộ lọc 4 điểm soi):** Chia `[số].md` thành từng cụm `30–40` đoạn để đọc lại như một độc giả Việt (tránh đọc lướt hoặc bị neo vào báo cáo Linter; **bắt buộc rà lại cả các câu đã khóa trong `preflight.json`**) kết hợp bảng nhắc `chapter_profile` theo 4 điểm sau:
   - *(a) Kết hợp từ & đủ thành phần (`expression-guide.md` Mục `1.3`, `3.1`):* kiểm tra chủ ngữ có thực hiện được vị ngữ không, ngoại động từ có thiếu tân ngữ hoặc động từ chuyển động không, tránh dịch bám mảnh từ ghép hay chơi chữ Nhật.
   - *(b) Trật tự thông tin & khung câu (`Mục 1.2`, `3.2`):* kiểm tra không để chủ ngữ nặng đầu, lệch chiều nhân–quả hoặc nén khô dính chùm định ngữ.
   - *(c) Lặp từ cục bộ, tầng từ vựng & khẩu khí tự sự ngôi 1 (`Mục 2.1`, `2.2`, Trụ cột 2, 4, 5):* quét cặp trùng chức năng hoặc lặp chữ sát nhau trong cùng câu (`chỉ... mỗi...`, `vẫn đã`, `Chỉ một... duy nhất`...), thuật ngữ chuyên ngành khô cứng, từ láy/cụm 4 chữ tự bịa, từ nâng cấp hoa mỹ và từ đời thường bị kéo theo quán tính tiền lệ chương trước; đồng thời ưu tiên phát hiện và gọt các **đuôi đệm thừa sinh ra từ tiểu từ JP** (`...mất`, `...đến lạ`, `...cơ chứ`, `...đấy`, `...đâu`, `...thôi`, `...kia ơi`) cùng từ cảm xúc bị cường điệu/bỗ bã trong lời kể ngôi thứ nhất mà không làm khô mất sắc thái hài hước/ấm áp của nguyên tác.
   - *(d) Cảnh báo `[Rà theo ngữ cảnh]` theo nguyên tắc "có bằng chứng JP mới giữ":* đối chiếu trực tiếp câu JP với từng vị trí cảnh báo (`cứ`, `lắm`, `vốn`, `nổi`, `sạch`...); chỉ giữ khi JP thực sự có tín hiệu sắc thái tương ứng, không giữ theo cảm tính "nghe cũng xuôi" (nếu nghi dương tính giả từ regex thì xác minh theo `tooling-guide.md`).
   Đối chiếu nguyên tác theo **5 Trụ cột và Mỏ neo 3 mức** (`02-anti-ai-style.md`) rồi tinh chỉnh trực tiếp trong `[số].md` — khi sửa từ nối hoặc khung câu, kiểm nhanh lại quan hệ logic gốc JP (như liệt kê `し` vs đồng thời `ながら`, phạm vi `も`) để không làm lệch câu đã dịch đúng ở bản nháp đầu *(nếu chỉnh đáng kể câu đã khóa thì ghi chú ngắn khi bàn giao; không bắt buộc sửa ngược `preflight.json`)*.
3. **Chốt Linter đơn ngữ:** Sau mọi chỉnh sửa ở Bước 2, chạy lại `linter.py [số].md` trên toàn file bảo đảm `0 errors` và rà lại các cảnh báo đối chiếu nguyên tác theo Bộ lọc 4 điểm soi.
4. **Tự chốt căn chỉnh song ngữ (`aligner.py` + `linter.py --aligned`):** Chạy `aligner.py .agents/resources/[số]_jp.txt [số].md` rồi `linter.py --aligned .agents/resources/[số].aligned.json`. Đây là chốt tự rà song ngữ cuối cùng do chính người dịch (`novel-writer` trên model mạnh, hoặc Main Agent khi fallback) thực hiện: kiểm tra lệch đoạn (`aligner.py --peek` nếu cần), cặp ngoặc thoại và toàn bộ cảnh báo tỷ lệ (`> 0.88`, `< 0.42` ở các đoạn đủ dài) cùng cụm ngữ cảnh; nếu có điểm cần sửa thì chỉnh dứt điểm trong `[số].md`, chạy lại `linter.py [số].md` (`0 errors`), tạo lại `.aligned.json` và xác minh sạch qua `linter.py --aligned` trước khi kết thúc Pha 3.

## Pha 4. Xác minh căn chỉnh và kiểm toán độc lập

1. Main Agent chạy chốt xác minh cơ học `aligner.py --check .agents/resources/[số]_jp.txt [số].md` (và chạy lại `linter.py --aligned .agents/resources/[số].aligned.json` nếu cần xác nhận trạng thái sạch trước khi bàn giao BTV). Chỉ nhắn lại qua `send_message` cho đúng `conversationId` của `novel-writer` vừa chạy nếu phát hiện lệch đoạn, lệch mã băm hoặc lỗi cơ học chưa được dọn sạch; khi `.aligned.json` đã khớp và sạch, chuyển thẳng sang Pha 4.2.
2. Nếu môi trường hỗ trợ kiểm toán độc lập, kiểm tra agent đang chạy cho chương trước khi mở một lượt mới. Gọi `novel-editor` với `Model` theo bảng phân tầng ở đầu file; giao vai trò [novel-editor](../../agents/novel-editor.md), skill [novel-style-audit](../novel-style-audit/SKILL.md), đầu vào `[số].aligned.json` và đầu ra `[số].audit.json` trong `.agents/resources/`. BTV chỉ nhận dữ liệu chương từ file căn chỉnh (không nhắc `_jp.txt`, `[số].md` hay `.context.md`) và dùng `--peek` khi cần xác minh lệch đoạn.
3. Khi nhận audit, chạy lại `aligner.py --check` và `linter.py --audit`. Audit mới phải ghi `aligned_sha256` của đúng file đầu vào. Dùng lại audit khi mã băm khớp và nội dung căn chỉnh vẫn khớp hai file hiện tại. Giữ nguyên bản dịch đã giao kiểm toán; người dùng quyết định có áp dụng đề xuất hay không.
4. Nếu BTV không khả dụng, bàn giao bản dịch đã tự đối chiếu và ghi rõ chưa có kiểm toán độc lập. Nếu audit sẵn sàng, dùng [novel-studio](../novel-studio/SKILL.md) để mở bản hiện tại. Nếu Studio không chạy được, bàn giao liên kết đến Markdown và audit hợp lệ (nếu có).

## Pha 5. Ghi nhận thực thể và bàn giao

1. **Cập nhật thực thể (qua `entity_recorder.py`, cú pháp tại `tooling-guide.md`):**
   - Dựa trực tiếp trên dữ liệu có cấu trúc trong `new_entities_candidates` do `novel-writer` trả về (không cần mở đọc lại toàn bộ chương); chỉ tra `entity_recorder.py search` một lần cho thực thể chưa kiểm để tránh trùng (không gọi `--help` khi cú pháp đã có trong `tooling-guide.md`), sau đó ghi trực tiếp và đánh dấu mục còn nghi vấn để người dùng duyệt.
   - **Phạm vi ghi thuật ngữ mới:** Chỉ tạo mục mới trong `glossary.md` cho thuật ngữ gốc hoặc câu niệm chú thực sự mới; không lập mục riêng cho cụm mô tả thông thường ghép từ thuật ngữ đã có (như `大型幽霊グレムリン` khi `幽霊グレムリン` đã tồn tại).
   - **Câu niệm chú:** Mọi câu niệm chú mới xuất hiện trong chương bắt buộc lưu vào Mục 3 của `glossary.md` (tra trước bằng cả từ khóa tiếng Việt lẫn ký tự/từ phiên âm chia lẻ trên các chương trước để đồng nhất và tránh ghi trùng).
   - **Biến thể / biệt danh mới:** Khi nhân vật hoặc thuật ngữ đã có xuất hiện dưới cách gọi, biệt danh hoặc biến thể JP mới, dùng `entity_recorder.py alias` để nối thêm vào mục tương ứng (không sửa đè mục cũ nếu có xung đột).
2. **Báo cáo bàn giao ngắn gọn:**
   - Dẫn liên kết `[số].md`, file audit (nếu có) và URL Studio (chỉ đưa URL khi đã xác nhận dịch vụ chạy đúng workspace và chương).
   - **Model subagent đã dùng:** Đọc bước `PLANNER_RESPONSE` đầu tiên trong `transcript.jsonl` (`logAbsoluteUri` do `invoke_subagent` trả về) của từng subagent để lấy trường `"model"` thực tế, sau đó báo theo dạng `<cấu hình gọi> → <Tên Model (Mức suy nghĩ)>` (vd: `Gemini Neon (XHigh) → Gemini Neon (XHigh)` hoặc `pro → Gemini Hydrogen (Medium)`). Nếu không đọc được log thì ghi rõ giá trị `Model` đã gọi và nêu lý do chưa xác minh được model thực tế.
   - Liệt kê ngắn gọn các mục thực thể / biến thể / câu niệm chú đã cập nhật (nếu có).
   - **Chỉ nêu ngoại lệ khi phát sinh** *(tổng hợp từ cả kiểm định của Main Agent lẫn các trường `precedent_conflicts`, `locked_adjustments`, `false_positives`, `direct_reference_reads` trong JSON của `novel-writer`; không in lại danh sách kết quả kiểm định khi mọi bước đều chạy bình thường và đạt chuẩn)*:
     - **Xung đột tiền lệ:** Bắt buộc nêu rõ: tên tệp tham chiếu bị xung đột, cụm gốc JP, bản ghi hiện tại trong tệp tham chiếu, bản đang dùng theo các chương gần nhất (nêu số chương), xác nhận đang áp dụng theo tiền lệ chương gần nhất và đề xuất cập nhật để người dùng quyết định.
     - **Nghi dương tính giả từ `linter.py`:** Thêm ghi chú ngắn ở cuối báo cáo (cụm bị khớp, vị trí dòng/block, từ ghép hợp lệ đã giữ nguyên; Main Agent có thể kiểm nhanh đoạn regex trong `linter.py` nếu cần) để người dùng kiểm tra và điều chỉnh script.
     - **Bước bị thiếu / lỗi, chỉnh đáng kể câu khóa hoặc đọc trực tiếp tham chiếu:** Nêu rõ kiểm tra nào chưa chạy được, thiếu audit độc lập, câu khóa đã chỉnh đáng kể (`locked_adjustments`), hoặc tệp tham chiếu nào phải mở trực tiếp (kèm lý do).
   - Giữ nguyên văn chương và danh sách đề xuất chi tiết trong audit hoặc Studio.
