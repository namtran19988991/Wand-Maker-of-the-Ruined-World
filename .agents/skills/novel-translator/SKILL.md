---
name: novel-translator
description: Dịch chương tiếng Nhật của dự án sang tiếng Việt, từ xác định nguyên tác, tiền kiểm và chuyển ngữ đến đối chiếu song ngữ, bàn giao Studio và cập nhật danh xưng.
---

# Quy trình dịch chương

Áp dụng khi người dùng yêu cầu dịch một chương của dự án. Đọc [quy tắc dịch](../../rules/01-translation-core.md), [quy tắc văn phong](../../rules/02-anti-ai-style.md) và [sổ tay CLI](../../references/tooling-guide.md). Các lệnh chạy từ thư mục gốc workspace với Python 3.9 trở lên. Sổ tay CLI hướng dẫn chọn Python khi lệnh `python` mặc định không chạy.

## Pha 1. Xác định nguồn và tiền kiểm

1. Xác định số chương và dùng `.agents/resources/[số]_jp.txt` làm nguồn cho các bước sau. Nếu không có nguồn cục bộ, lưu nguyên văn toàn bộ nguyên tác người dùng dán hoặc lấy từ link được chỉ định, gồm tiêu đề và ngắt đoạn. Nếu chỉ có tên/số chương mà không tìm được nguồn khớp, hoặc link không cho lấy đủ chương, yêu cầu nguyên tác. Nếu người dùng chỉ rõ bản mới thay thế bản cũ, lưu bản mới và lập lại tiền kiểm, căn chỉnh, audit. Khi hai bản khác nhau và chưa rõ bản nào cần dùng, giữ cả hai nguồn gốc và hỏi người dùng chọn. Nếu đã có `[số].md`, tiếp tục từ bản đó khi người dùng yêu cầu rà hoặc tiếp tục. Chỉ thay thế toàn chương khi yêu cầu là dịch lại.
2. Chạy song song `context_matcher.py .agents/resources/[số]_jp.txt` (nhân vật, xưng hô, thuật ngữ và quy chuẩn văn phong Mục 4; mặc định xuất gọn, thêm `--verbose` hoặc `--all-relationships` khi cần xem đủ mô tả dài/nhân vật phụ) và `trap_scanner.py .agents/resources/[số]_jp.txt` (cảnh báo nhanh bẫy từ cấm ở chế độ gọn; thêm `--verbose`, `--phrase <cụm...>` hoặc `--search <từ JP/VI>` khi cần xem lý do đầy đủ hoặc tra quy tắc) cùng với tự đọc nguyên tác. Xác định người nói, người nghe và nghĩa thực tế trong đoạn trước khi áp dụng. Dùng `entity_recorder.py search` hoặc tra tiền lệ trong phạm vi hẹp khi kết quả thiếu (chẳng hạn nhân vật chỉ được gọi bằng chức danh chung), trùng hoặc xung đột. Khi cách dùng trong `glossary.md`, `relationships.md` hoặc `characters.md` xung đột với tiền lệ ở các chương gần nhất, **ưu tiên dùng từ/danh xưng theo tiền lệ của các chương gần nhất** (không tự ý sửa đè mục cũ trong các tệp tham chiếu này) và ghi chú lại để báo ở Pha 5. Chỉ mở phần liên quan của tài liệu tham chiếu khi CLI lỗi hoặc chưa đủ thông tin. Ghi rõ tệp và lý do tra trực tiếp khi bàn giao.
3. Đọc trực tiếp toàn bộ [hướng dẫn diễn đạt](../../references/expression-guide.md) sau khi đọc nguyên tác để học và áp dụng xuyên suốt từ tiền kiểm, dịch toàn chương (Pha 2) đến rà bản Việt (Pha 3), gồm toàn bộ nguyên tắc chung, các kỹ thuật diễn đạt (Mục `1.1`–`1.11`, `2.1`–`2.6`, `3.1`–`3.3`) và các ví dụ `JP → VI` tích hợp trực tiếp trong từng mục. Khi tra `style-guide.md` (`1–10`), chỉ truyền đúng các mục còn thiếu ngoài Mục 4.1 mà chương có dấu hiệu liên quan (ví dụ `style_extractor.py 6 8`). Nếu CLI tra cứu `style-guide.md` lỗi, đọc phần liên quan trong `style-guide.md`, rồi ghi lại lý do tra trực tiếp khi bàn giao.
4. Ghi `.agents/resources/[số].preflight.json` theo [schema tiền kiểm](scripts/preflight-schema.json) (Schema v2: `chapter`, `locked_sentences`). Với từng câu khóa trong `locked_sentences`, ghi số dòng bắt đầu của câu JP vào `jp_start_line` và chọn tại các vị trí nguồn khác nhau.

   | Dung lượng nguồn JP | Mục tiêu câu khóa (`locked_sentences`) |
   |---|---:|
   | Dưới 2.500 ký tự | 2 |
   | Từ 2.500 đến 5.000 ký tự | 4 |
   | Trên 5.000 ký tự | 5 |

   - Khi nguồn quá ngắn, chọn số câu thực sự có. Dùng `clause_parity_lock` khi giữ nhịp JP đã cho câu Việt rõ, tự nhiên; dùng `special_structure_exception` khi cần điều chỉnh cú pháp (bắt buộc ghi `reference` dẫn chiếu `expression-guide.md`, ví dụ `expression-guide.md Mục 1.2`). Khi gộp câu, ghi đủ câu JP và dùng số dòng của câu đầu.
   - Đối chiếu 5 câu hỏi trong quy tắc văn phong trước khi chốt `locked_vietnamese` và ghi ngắn gọn điểm cần lưu ý (lý do giữ/đổi nhịp, từ mộc mạc, sắc thái) vào trường `note` (1 dòng).
5. Chạy `preflight_validator.py` trên file đã ghi. Xử lý lỗi cơ học và đối chiếu các cảnh báo ngữ cảnh trước khi dịch bản đầy đủ. Nếu công cụ chưa chạy được sau khi thử Python khả dụng, ghi rõ bước chưa xác minh. Có thể bàn giao phần đã dịch và tự đối chiếu với trạng thái bản nháp nếu vẫn có đủ nguyên tác.

## Pha 2. Dịch tuần tự

- Giữ ngôi kể, ranh giới đoạn và lượt thoại. Đối chiếu từng đơn vị nghĩa, chủ thể, thời điểm, quan hệ giữa các vế và sắc thái. Áp dụng các nguyên tắc và kỹ thuật đã học từ `expression-guide.md` cho toàn bộ các đoạn đang dịch (kể cả những câu không khóa ở Pha 1): giữ nhịp gốc khi câu Việt đã thuận trong cả đoạn; khi cần, tách, đảo hoặc gộp câu trong cùng đoạn và cùng lượt lời theo hướng dẫn về cú pháp và nhịp. Xác định câu nào là lời kể lại, suy đoán, giải thích cơ chế hoặc lời thoại để giữ nguồn thông tin và mức độ biểu cảm của câu JP.
- Áp dụng trực tiếp các câu `locked_vietnamese` tại đúng vị trí đã khóa khi dịch bản đầy đủ.

## Pha 3. Rà bản Việt và kiểm định cơ học

- Đọc xuôi từng đoạn tiếng Việt để tìm kết hợp từ gượng, chủ thể mơ hồ, sai ngắt câu hoặc thiếu từ chức năng. Đối chiếu lại nguyên tác để trả đủ nghĩa, bỏ phần thêm và giữ tầng từ vựng, nhịp, mức độ biểu cảm. Rà lại chỗ ngắt hoặc đặt vế dễ làm đổi nghĩa, cùng các từ chỉ mức độ và từ đệm trong lời kể gián tiếp hoặc giải thích khách quan. Nếu khi đọc xuôi cả đoạn thấy câu đã khóa ở Pha 1 cần chỉnh lại cho mượt mạch, **được phép tinh chỉnh trực tiếp trong `[số].md`** (không bắt buộc sửa ngược lại `preflight.json` và chạy lại validator; nếu có chỉnh đáng kể thì ghi chú ngắn khi bàn giao).
- Xuất `[số].md` ở gốc workspace với tiêu đề `# Chương [số]: [Tên chương]`, cách đoạn một dòng trống và chuẩn dấu câu theo rules. Chạy `linter.py [số].md` trên file đã ghi. Sau mỗi lần sửa, chạy lại trên toàn file. Rà cảnh báo theo tiếng Nhật và giữ cách diễn đạt đã đúng nghĩa, đúng giọng.
- Dùng [checklist](checklist.md) để kiểm phần nghiệp vụ, gồm cả những mục linter không đo được.

## Pha 4. Căn chỉnh và kiểm toán độc lập

1. Chạy `aligner.py .agents/resources/[số]_jp.txt [số].md` rồi `linter.py --aligned .agents/resources/[số].aligned.json`. Kiểm tra lệch đoạn và các cảnh báo, gồm tỷ lệ trên `0.88` và dưới `0.42` ở các đoạn đủ dài. Khi bản Việt thay đổi, tạo lại file căn chỉnh rồi chạy lại các kiểm tra liên quan. Dùng `aligner.py --check .agents/resources/[số]_jp.txt [số].md` trước khi bàn giao hoặc dùng lại file căn chỉnh.
2. Nếu môi trường hỗ trợ kiểm toán độc lập, kiểm tra agent đang chạy cho chương trước khi mở một lượt mới. Dùng công cụ phân công và chờ kết quả của môi trường. Giao vai trò [novel-editor](../../agents/novel-editor.md), skill [novel-style-audit](../novel-style-audit/SKILL.md), đường dẫn đầu vào `[số].aligned.json` và đầu ra `[số].audit.json` trong `.agents/resources/`. BTV chỉ nhận dữ liệu chương từ file căn chỉnh và được dùng cửa sổ hẹp `--peek` khi cần xác minh lệch đoạn.
3. Khi nhận audit, chạy lại `aligner.py --check` và `linter.py --audit`. Audit mới phải ghi `aligned_sha256` của đúng file đầu vào. Dùng lại audit khi mã băm khớp và nội dung căn chỉnh vẫn khớp hai file hiện tại. Giữ nguyên bản dịch đã giao kiểm toán. Người dùng quyết định có áp dụng đề xuất hay không.
4. Nếu BTV không khả dụng, bàn giao bản dịch đã tự đối chiếu và ghi rõ chưa có kiểm toán độc lập. Nếu audit sẵn sàng, dùng [novel-studio](../novel-studio/SKILL.md) để mở bản hiện tại. Nếu Studio không chạy được, bàn giao liên kết đến Markdown và audit hợp lệ, nếu có.

## Pha 5. Ghi nhận thực thể và bàn giao

- Tra `entity_recorder.py search` trước khi ghi nhân vật, quan hệ hoặc thuật ngữ mới. Dùng cú pháp có tên cờ trong [sổ tay CLI](../../references/tooling-guide.md). Ghi cách dùng đã xác định được từ nguyên tác và đánh dấu trường hợp còn nghi vấn để người dùng duyệt. Trong quá trình dịch chương mới, **tất cả các câu niệm chú xuất hiện trong chương đều bắt buộc phải lưu vào Mục 3 của `glossary.md`** nếu chưa có (trước khi ghi, tra cứu bằng cả từ khóa tiếng Việt lẫn ký tự/từ phiên âm chia lẻ trên các chương trước để đồng nhất với tiền lệ và tránh ghi trùng). Khi phát hiện truyện nhắc đến nhân vật hoặc thuật ngữ đã có trong dữ liệu nhưng bằng một cách gọi, biệt danh hoặc biến thể từ JP mới (như gọi tắt bằng họ, mã hiệu hay cách viết khác), bổ sung cách gọi mới đó vào mục tương ứng qua `entity_recorder.py alias` để tránh bỏ sót ở các lượt dịch sau (chỉ nối thêm cách gọi mới; nếu phát sinh xung đột cách dịch với mục cũ thì giữ nguyên mục cũ và báo ở bước bàn giao).
- Bàn giao `[số].md` và báo ngắn trạng thái thực tế của kiểm định cơ học, cảnh báo đã rà, audit độc lập, Studio và mục cập nhật thực thể. Nếu có xung đột giữa `glossary.md`, `relationships.md` hoặc `characters.md` với tiền lệ ở các chương gần nhất, bắt buộc thông báo rõ: tên tệp tham chiếu bị xung đột, từ/cụm gốc JP, bản ghi hiện tại trong tệp tham chiếu, bản đang dùng theo các chương gần nhất (nêu rõ số chương), xác nhận bản dịch hiện đang áp dụng theo tiền lệ chương gần nhất và đề xuất cập nhật tệp liên quan để người dùng quyết định có cần cập nhật hay không. Nêu kiểm tra nào còn thiếu hoặc tệp tham chiếu nào cần mở trực tiếp và vì sao. Chỉ đưa URL Studio khi đã xác nhận dịch vụ chạy và trỏ đúng workspace, chương. Giữ đề xuất chi tiết trong audit hoặc Studio.
