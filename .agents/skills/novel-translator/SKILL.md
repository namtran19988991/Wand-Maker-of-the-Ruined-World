---
name: novel-translator
description: Dịch chương tiếng Nhật của dự án sang tiếng Việt, từ xác định nguyên tác, tiền kiểm và chuyển ngữ đến đối chiếu song ngữ, bàn giao Studio và cập nhật danh xưng.
---

# Quy trình dịch chương

Áp dụng khi người dùng yêu cầu dịch một chương của dự án. Đọc [quy tắc dịch](../../rules/01-translation-core.md), [quy tắc văn phong](../../rules/02-anti-ai-style.md) và [sổ tay CLI](../../references/tooling-guide.md) (cách chọn Python trên Windows, danh mục cờ CLI đầy đủ). Các lệnh chạy từ gốc workspace với Python 3.9 trở lên.

## Pha 1. Xác định nguồn và tiền kiểm

1. **Xác định nguồn chương:**
   - Dùng `.agents/resources/[số]_jp.txt` làm nguồn chuẩn.
   - Nếu chưa có nguồn cục bộ: lưu nguyên văn toàn bộ nguyên tác người dùng dán hoặc lấy từ link được chỉ định (gồm tiêu đề và ngắt đoạn); nếu thiếu nguyên tác hoặc link không lấy đủ chương thì yêu cầu người dùng cung cấp.
   - Nếu người dùng chỉ rõ bản mới thay thế bản cũ: lưu bản mới và lập lại tiền kiểm, căn chỉnh, audit. Nếu có hai bản khác nhau chưa rõ chọn bản nào: giữ cả hai và hỏi người dùng.
   - Nếu đã có `[số].md`: tiếp tục từ bản đó khi được yêu cầu rà hoặc tiếp tục; chỉ thay thế toàn chương khi được yêu cầu dịch lại.
2. **Nạp ngữ cảnh, bẫy từ cấm và tiền lệ:**
   - Chạy song song: `context_matcher.py .agents/resources/[số]_jp.txt`, `trap_scanner.py .agents/resources/[số]_jp.txt`, và `precedent_search.py --check-conflicts .agents/resources/[số]_jp.txt` (thêm `--tail 6` khi đầu chương nối tiếp trực tiếp cảnh cuối chương trước; các cờ mở rộng xem tại `tooling-guide.md`) kết hợp tự đọc nguyên tác để xác định người nói, người nghe và nghĩa trong đoạn.
   - Khi cần tra **thuật ngữ, khái niệm thế giới quan, tên riêng/biệt danh hoặc cụm đặc thù cần nhất quán xuyên chương** nhưng chưa có hoặc chỉ khớp một phần trong `glossary.md`/`characters.md`: dùng `precedent_search.py --before [số] '<từ JP/VI>'` và `entity_recorder.py search` — **không mở đọc toàn bộ file `.md` chương cũ**. **Không** dùng tiền lệ để khóa cứng từ vựng đời thường; với từ thông thường (không gian sinh hoạt, đồ vật, hành động...), luôn ưu tiên dịch tự nhiên theo ngữ cảnh câu hiện tại.
   - **Phạm vi kiểm tra xung đột:** `--check-conflicts` chỉ rà tự động `glossary.md` và `characters.md` trong 5 chương gần nhất có `_jp.txt`; với `relationships.md`, luôn đối chiếu thêm cột *Ghi chú & Thái độ* để phân biệt xung đột thật với thay đổi xưng hô theo giai đoạn hoặc cảm xúc của cảnh.
   - Mặc định tin tưởng kết quả `context_matcher.py` đối với các mục không bị cảnh báo. Khi tài liệu tham chiếu (`glossary.md`, `relationships.md`, `characters.md`) xung đột với tiền lệ ở các chương gần nhất trong cùng bối cảnh/giai đoạn: **ưu tiên dùng từ/danh xưng theo tiền lệ của các chương gần nhất** (không tự sửa đè mục cũ) và ghi chú báo ở Pha 5.
   - Chỉ mở phần liên quan của tài liệu tham chiếu khi CLI lỗi hoặc thiếu thông tin; ghi rõ tệp và lý do tra trực tiếp khi bàn giao.
3. **Nạp kỹ thuật diễn đạt & quy chuẩn đặc thù:**
   - Đọc trực tiếp toàn bộ [hướng dẫn diễn đạt](../../references/expression-guide.md) sau khi đọc nguyên tác để áp dụng xuyên suốt Pha 1 → Pha 3 (có thể chạy kèm `style_extractor.py --phase preflight --compact` để rà nhanh danh mục dấu hiệu cả 3 nhóm khi lập `active_guidelines`).
   - Khi tra `style-guide.md` (`1–10`), dùng `style_extractor.py` và chỉ truyền các số mục còn thiếu ngoài Mục 4.1 mà chương có dấu hiệu liên quan (chỉ đọc trực tiếp `style-guide.md` khi CLI lỗi, và ghi rõ lý do khi bàn giao).
4. **Lập hồ sơ tiền kiểm 2 tầng `.agents/resources/[số].preflight.json`:**
   - Lập theo [schema tiền kiểm](scripts/preflight-schema.json) (`chapter`, `active_guidelines`, `locked_sentences`), tách riêng 2 tầng:
     - **Tầng 1 — `active_guidelines` (Nhận diện hướng dẫn động cấp chương):** Tự rà toàn bộ nguyên tác qua đủ 3 nhóm (`1.x` cú pháp/nhịp, `2.x` sắc thái trần thuật, `3.x` dùng từ/tầng sắc thái) của `expression-guide.md`, ghi nhận mọi mã mục `X.Y` thực sự có dấu hiệu và rủi ro trong chương. Số lượng linh hoạt theo nội dung chương; **cấm liệt kê mục không liên quan**. Mỗi mục chỉ ghi gọn `code`, `sample_lines` (`1–3` số dòng tiêu biểu trong `[số]_jp.txt`, không chép câu JP) và `guardrail` (1 dòng nêu lưu ý cho chương kèm ranh giới/ngoại lệ tránh áp dụng máy móc).
     - **Tầng 2 — `locked_sentences` (Giải phẫu & khóa mẫu câu phức tạp):** Chọn tại các vị trí nguồn khác nhau, ghi `jp_start_line`:

       | Dung lượng nguồn JP | Mục tiêu câu khóa tối thiểu (`locked_sentences`) |
       |---|---:|
       | Dưới 2.500 ký tự | 2 |
       | Từ 2.500 đến 5.000 ký tự | 4 |
       | Trên 5.000 ký tự | 5 |

     - Khi nguồn quá ngắn, chọn số câu thực sự có. Ưu tiên chọn các câu dài, cấu trúc phức tạp hoặc chồng nhiều rủi ro thuộc nhiều nhóm khác nhau trong `active_guidelines` (*lưu ý:* độ dài và độ phức tạp chỉ là tiêu chí ưu tiên chọn câu khóa ở preflight, không phải điều kiện giới hạn phạm vi áp dụng hướng dẫn). Luôn thẩm định theo cổng *Zero-Modification*: chỉ dùng `special_structure_exception` khi bản giữ nhịp thực sự gượng, mờ chủ thể hoặc sai quan hệ bổ nghĩa (bắt buộc ghi `reference` dẫn chiếu `expression-guide.md`, dạng `expression-guide.md Mục X.Y` hoặc `Mục X`); nếu giữ nhịp JP đã rõ và tự nhiên thì dùng `clause_parity_lock`. Khi gộp câu, ghi đủ câu JP và dùng số dòng của câu đầu.
     - Đối chiếu **5 Trụ cột và Mỏ neo 3 mức** trong `02-anti-ai-style.md` trước khi chốt `locked_vietnamese` và ghi ngắn gọn điểm cần lưu ý vào `note` (1 dòng).
5. **Kiểm định tiền kiểm:** Chạy `preflight_validator.py` trên file đã ghi; xử lý lỗi cơ học và đối chiếu các cảnh báo ngữ cảnh trước khi sang Pha 2. Nếu công cụ chưa chạy được sau khi thử Python khả dụng, ghi rõ bước chưa xác minh. Có thể bàn giao phần đã dịch và tự đối chiếu với trạng thái bản nháp nếu vẫn có đủ nguyên tác.

## Pha 2. Dịch tuần tự

- Giữ ngôi kể, ranh giới đoạn và lượt thoại. Đối chiếu từng đơn vị nghĩa, chủ thể, thời điểm, quan hệ giữa các vế và sắc thái. Sau khi nắm trọn ý câu JP, chủ động chọn khung câu và từ ngữ đơn giản, tự nhiên nhất theo cách người Việt diễn đạt trong đúng vai nói và ngữ cảnh đó (không dừng ở lối ánh xạ từng từ chỉ vì câu chưa sai ngữ pháp), đồng thời kiểm lại để chắc chắn không rơi sót thông tin hay làm phẳng sắc thái gốc.
- Tuân thủ xuyên suốt **5 Trụ cột và Mỏ neo 3 mức** trong `02-anti-ai-style.md` cho **mọi câu đang dịch** (không chỉ các câu đã khóa ở Pha 1): giữ biên độ đủ nghĩa–tự nhiên, tránh cả bồi từ/nâng cấp lẫn gọt quá đà hoặc hạ cấp khẩu ngữ ở trần thuật/giải thích.
- Áp dụng trực tiếp các câu `locked_vietnamese` tại đúng vị trí đã khóa, đồng thời vận dụng toàn bộ `active_guidelines` và các nguyên tắc trong `expression-guide.md` trên **mọi đoạn đang dịch** — kể cả câu ngắn/trung bình ngoài `sample_lines` và đặc biệt tại các điểm chuyển chế độ (giữa thoại/tự sự hài hước và tường thuật gián tiếp/giải thích khách quan). Luôn thẩm định ngữ cảnh thực tế trước khi can thiệp (nhóm `1.x` chỉ chỉnh khi có vướng; nhóm `2.x/3.x` kiểm tra ngoại lệ; chỉ học kỹ thuật cú pháp/gọt câu, không sao chép từ lóng hay khẩu khí sang bối cảnh không tương đương).
- Xác định rõ câu nào là lời kể lại, suy đoán, giải thích cơ chế hoặc lời thoại để giữ nguồn thông tin và mức độ biểu cảm của câu JP.

## Pha 3. Rà bản Việt và kiểm định cơ học

- Đọc xuôi đơn ngữ từng đoạn tiếng Việt (**kể cả các câu đã khóa trong `preflight.json`**, không bỏ qua vì đã đạt validator cơ học) để tìm kết hợp từ gượng, chủ thể mơ hồ, định ngữ dài chưa đóng dấu phẩy (Mục `1.2`), xung đột thời điểm/liên từ, bị động thừa, thiếu từ chức năng/từ quy chiếu, từ đúng nghĩa từ điển/chuyên ngành nhưng hiếm gặp, khô cứng trong lời kể đời thường (Mục `3.6`), từ đời thường bị kéo theo quán tính tiền lệ chương trước hoặc những câu còn nặng dấu ánh xạ từng mảnh từ loại Nhật dù tiếng Việt có cách nói gọn và tự nhiên hơn. Đối chiếu lại nguyên tác theo **5 Trụ cột và Mỏ neo 3 mức** (`02-anti-ai-style.md`) để trả đủ nghĩa, bỏ phần thêm và giữ tầng từ vựng, nhịp, mức độ biểu cảm. Nếu khi đọc xuôi cả đoạn thấy câu đã khóa ở Pha 1 còn vướng hoặc chưa đạt guardrail, **chủ động tinh chỉnh trực tiếp trong `[số].md`** (không bắt buộc sửa ngược lại `preflight.json`; nếu chỉnh đáng kể thì ghi chú ngắn khi bàn giao).
- Xuất `[số].md` ở gốc workspace với tiêu đề `# Chương [số]: [Tên chương]`, cách đoạn một dòng trống và chuẩn dấu câu theo rules.
- Chạy `linter.py [số].md` trên file đã ghi (sau mỗi lần sửa, chạy lại trên toàn file). Đối chiếu lại bản Việt (kể cả câu ngắn/trung bình) theo bảng nhắc `active_guidelines` mà `linter.py` tự in kèm. Rà cảnh báo theo tiếng Nhật và giữ cách diễn đạt đã đúng nghĩa, đúng giọng; nếu nghi **dương tính giả** từ `linter.py`, xác minh theo quy trình tại `tooling-guide.md`, không sửa câu chữ chỉ để dọn sạch warning.
- Dùng [checklist](checklist.md) để kiểm phần nghiệp vụ mà Linter không tự đo được.

## Pha 4. Căn chỉnh và kiểm toán độc lập

1. Chạy `aligner.py .agents/resources/[số]_jp.txt [số].md` rồi `linter.py --aligned .agents/resources/[số].aligned.json`. Kiểm tra lệch đoạn và các cảnh báo (gồm tỷ lệ `> 0.88` và `< 0.42` ở các đoạn đủ dài). Khi bản Việt thay đổi, tạo lại file căn chỉnh rồi chạy lại các kiểm tra liên quan. Dùng `aligner.py --check .agents/resources/[số]_jp.txt [số].md` trước khi bàn giao hoặc dùng lại file căn chỉnh.
2. Nếu môi trường hỗ trợ kiểm toán độc lập, kiểm tra agent đang chạy cho chương trước khi mở một lượt mới. Giao vai trò [novel-editor](../../agents/novel-editor.md), skill [novel-style-audit](../novel-style-audit/SKILL.md), đầu vào `[số].aligned.json` và đầu ra `[số].audit.json` trong `.agents/resources/`. BTV chỉ nhận dữ liệu chương từ file căn chỉnh và dùng `--peek` khi cần xác minh lệch đoạn.
3. Khi nhận audit, chạy lại `aligner.py --check` và `linter.py --audit`. Audit mới phải ghi `aligned_sha256` của đúng file đầu vào. Dùng lại audit khi mã băm khớp và nội dung căn chỉnh vẫn khớp hai file hiện tại. Giữ nguyên bản dịch đã giao kiểm toán; người dùng quyết định có áp dụng đề xuất hay không.
4. Nếu BTV không khả dụng, bàn giao bản dịch đã tự đối chiếu và ghi rõ chưa có kiểm toán độc lập. Nếu audit sẵn sàng, dùng [novel-studio](../novel-studio/SKILL.md) để mở bản hiện tại. Nếu Studio không chạy được, bàn giao liên kết đến Markdown và audit hợp lệ (nếu có).

## Pha 5. Ghi nhận thực thể và bàn giao

1. **Cập nhật thực thể (qua `entity_recorder.py`, cú pháp tại `tooling-guide.md`):**
   - Luôn chạy `entity_recorder.py search` trước khi ghi nhân vật, quan hệ hoặc thuật ngữ mới; đánh dấu mục còn nghi vấn để người dùng duyệt.
   - **Câu niệm chú:** Mọi câu niệm chú mới xuất hiện trong chương bắt buộc lưu vào Mục 3 của `glossary.md` (tra trước bằng cả từ khóa tiếng Việt lẫn ký tự/từ phiên âm chia lẻ trên các chương trước để đồng nhất và tránh ghi trùng).
   - **Biến thể / biệt danh mới:** Khi nhân vật hoặc thuật ngữ đã có xuất hiện dưới cách gọi, biệt danh hoặc biến thể JP mới, dùng `entity_recorder.py alias` để nối thêm vào mục tương ứng (không sửa đè mục cũ nếu có xung đột).
2. **Báo cáo bàn giao ngắn gọn:**
   - Dẫn liên kết `[số].md` và nêu trạng thái thực tế của: kiểm định cơ học, cảnh báo đã rà, audit độc lập, Studio (chỉ đưa URL khi đã xác nhận dịch vụ chạy đúng workspace và chương) và mục cập nhật thực thể.
   - **Nếu có xung đột tiền lệ:** Bắt buộc nêu rõ: tên tệp tham chiếu bị xung đột, cụm gốc JP, bản ghi hiện tại trong tệp tham chiếu, bản đang dùng theo các chương gần nhất (nêu số chương), xác nhận đang áp dụng theo tiền lệ chương gần nhất và đề xuất cập nhật để người dùng quyết định.
   - **Nếu nghi dương tính giả từ `linter.py`:** Thêm ghi chú ngắn ở cuối báo cáo (cụm bị khớp, vị trí dòng/block, từ ghép hợp lệ đã giữ nguyên) để người dùng kiểm tra và điều chỉnh script.
   - Nêu rõ kiểm tra nào còn thiếu hoặc tệp tham chiếu nào phải mở trực tiếp (kèm lý do); giữ danh sách đề xuất chi tiết trong audit hoặc Studio.
