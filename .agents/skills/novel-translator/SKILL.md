---
name: novel-translator
description: Dịch chương tiếng Nhật của dự án sang tiếng Việt, từ xác định nguyên tác, tiền kiểm và chuyển ngữ đến đối chiếu song ngữ, bàn giao Studio và cập nhật danh xưng.
---

# Quy trình dịch chương

Áp dụng khi người dùng yêu cầu dịch một chương của dự án. Đọc [quy tắc dịch](../../rules/01-translation-core.md), [quy tắc văn phong](../../rules/02-anti-ai-style.md) và [sổ tay CLI](../../references/tooling-guide.md). Các lệnh chạy từ thư mục gốc workspace với Python 3.9 trở lên. Sổ tay CLI hướng dẫn chọn Python khi lệnh `python` mặc định không chạy.

## Pha 1. Xác định nguồn và tiền kiểm

1. Xác định số chương và dùng `.agents/resources/[số]_jp.txt` làm nguồn cho các bước sau. Nếu không có nguồn cục bộ, lưu nguyên văn toàn bộ nguyên tác người dùng dán hoặc lấy từ link được chỉ định, gồm tiêu đề và ngắt đoạn. Nếu chỉ có tên/số chương mà không tìm được nguồn khớp, hoặc link không cho lấy đủ chương, yêu cầu nguyên tác. Nếu người dùng chỉ rõ bản mới thay thế bản cũ, lưu bản mới và lập lại tiền kiểm, căn chỉnh, audit. Khi hai bản khác nhau và chưa rõ bản nào cần dùng, giữ cả hai nguồn gốc và hỏi người dùng chọn. Nếu đã có `[số].md`, tiếp tục từ bản đó khi người dùng yêu cầu rà hoặc tiếp tục. Chỉ thay thế toàn chương khi yêu cầu là dịch lại.
2. Chạy `context_matcher.py .agents/resources/[số]_jp.txt` và tự đọc nguyên tác. Matcher gợi ý nhân vật, xưng hô, thuật ngữ, toàn bộ nhóm bẫy khớp chuỗi (mỗi bẫy hiện tối đa 3 dòng JP đầu) và quy chuẩn văn phong. Chạy thêm `trap_scanner.py .agents/resources/[số]_jp.txt` khi cần xem đầy đủ mọi dòng JP khớp của các bẫy trước khi lập tiền kiểm. Xác định người nói, người nghe và nghĩa thực tế trong đoạn trước khi áp dụng. Dùng `entity_recorder.py search` hoặc tra tiền lệ trong phạm vi hẹp khi kết quả thiếu (chẳng hạn nhân vật chỉ được gọi bằng chức danh chung), trùng hoặc xung đột. Khi cách dùng trong `glossary.md` xung đột với tiền lệ ở các chương gần nhất, **ưu tiên dùng từ theo tiền lệ của các chương gần nhất** (không tự ý sửa đè mục cũ trong `glossary.md`) và ghi chú lại để báo ở Pha 5. Chỉ mở phần liên quan của tài liệu tham chiếu khi CLI lỗi hoặc chưa đủ thông tin. Ghi rõ tệp và lý do tra trực tiếp khi bàn giao.
3. Nạp hướng dẫn diễn đạt sau khi đọc nguyên tác để học và áp dụng xuyên suốt từ tiền kiểm, dịch toàn chương (Pha 2) đến rà bản Việt (Pha 3):
   ```powershell
   python -B .agents/skills/novel-translator/scripts/style_extractor.py --phase preflight
   ```
   Đọc toàn bộ nguyên tắc chung, toàn bộ các kỹ thuật diễn đạt (hiện gồm Mục 1–3, như `1.1`–`3.1`) và mẫu đại diện được in ra. Đối chiếu với nguyên tác để nhận diện các đoạn cần giữ nhịp, đổi cách đặt vế hoặc giữ giọng trung tính; tự chọn mã mẫu tương ứng và dùng `sample_extractor.py -s 1.2 17A.2 --syntax` (hoặc `style_extractor.py --technique 1.2 2.1`) để xem ví dụ JP–VI từ `human-samples.md` cho cả bước khóa câu lẫn quá trình dịch sau đó. Tra các mục 1–10 của cẩm nang theo đặc điểm chương. Nếu CLI lỗi, đọc phần liên quan trong [hướng dẫn diễn đạt](../../references/expression-guide.md) và mẫu được dẫn, rồi ghi lại lý do tra trực tiếp khi bàn giao.
4. Ghi `.agents/resources/[số].preflight.json` theo [schema tiền kiểm](scripts/preflight-schema.json). Với từng câu chọn mẫu, ghi số dòng bắt đầu của câu JP vào `jp_start_line`. Hai danh sách khóa nhịp và câu đối chiếu có thể dùng chung một câu JP nếu `locked_vietnamese` giống nhau. Trong mỗi danh sách, chọn mỗi câu tại một vị trí nguồn riêng.

   | Dung lượng nguồn JP | Số bẫy cần ghi, tối đa theo scanner | Mục tiêu khóa nhịp | Mục tiêu câu đối chiếu |
   |---|---:|---:|---:|
   | Dưới 2.500 ký tự | 3 | 2 | 2 |
   | Từ 2.500 đến 5.000 ký tự | 5 | 4 | 3 |
   | Trên 5.000 ký tự | 7 | 6 | 3 |

   - Khi scanner trả ít bẫy hơn mốc, dùng số bẫy thực tế, kể cả `[]`. Mỗi `jp_phrase` khớp đúng một cụm từ scanner báo. Ghi `jp_start_line` của lần xuất hiện được chọn và chốt cách dịch theo nghĩa ở dòng đó, nhất là với mục **[Rà theo ngữ cảnh]**.
   - Khi nguồn quá ngắn, chọn số câu thực sự có. Dùng `clause_parity_lock` khi giữ nhịp JP đã cho câu Việt rõ, tự nhiên. Dùng `special_structure_exception` khi cần điều chỉnh cú pháp và ghi rõ chỗ vướng. Khi gộp câu, ghi đủ câu JP và dùng số dòng của câu đầu. Với câu khóa hoặc câu đối chiếu áp dụng hướng dẫn, ghi mã mục trong `reference` (ví dụ `expression-guide.md Mục 2.1`). Thêm mã `human-samples.md Mục 21.1` khi đã dùng mẫu đó.
   - Dùng năm câu hỏi trong quy tắc văn phong để kiểm các câu khó. Ghi những điểm đã kiểm vào `semantic_completeness_check` và bản chốt vào `locked_vietnamese`. Trong `length_ceiling_target` có thể ghi “tham chiếu ở hậu kiểm” nếu chưa tính tỷ lệ.
5. Chạy `preflight_validator.py` trên file đã ghi. Dùng `--legacy` khi chỉ kiểm lại hồ sơ cũ chưa ghi dòng JP. Xử lý lỗi cơ học và đối chiếu các cảnh báo ngữ cảnh trước khi dịch bản đầy đủ. Nếu công cụ chưa chạy được sau khi thử Python khả dụng, ghi rõ bước chưa xác minh. Có thể bàn giao phần đã dịch và tự đối chiếu với trạng thái bản nháp nếu vẫn có đủ nguyên tác.

## Pha 2. Dịch tuần tự

- Giữ ngôi kể, ranh giới đoạn và lượt thoại. Đối chiếu từng đơn vị nghĩa, chủ thể, thời điểm, quan hệ giữa các vế và sắc thái. Áp dụng các nguyên tắc và kỹ thuật đã học từ `expression-guide.md` cho toàn bộ các đoạn đang dịch (kể cả những câu không khóa ở Pha 1): giữ nhịp gốc khi câu Việt đã thuận trong cả đoạn; khi cần, tách, đảo hoặc gộp câu trong cùng đoạn và cùng lượt lời theo hướng dẫn về cú pháp và nhịp. Xác định câu nào là lời kể lại, suy đoán, giải thích cơ chế hoặc lời thoại để giữ nguồn thông tin và mức độ biểu cảm của câu JP; nếu gặp cấu trúc mới chưa tra ví dụ ở Pha 1, gọi bổ sung `sample_extractor.py -s <mã> --syntax`.
- Dùng câu `locked_vietnamese` ở đúng vị trí đã ghi. Nếu khi đọc cả đoạn thấy cần sửa, đồng bộ cả hai danh sách tiền kiểm nơi câu xuất hiện và giữ đúng vị trí JP. Với câu mới cần tách hoặc gộp, cập nhật phạm vi JP và lý do cho phù hợp.

## Pha 3. Rà bản Việt và kiểm định cơ học

- Đọc xuôi từng đoạn tiếng Việt để tìm kết hợp từ gượng, chủ thể mơ hồ, sai ngắt câu hoặc thiếu từ chức năng. Đối chiếu lại nguyên tác để trả đủ nghĩa, bỏ phần thêm và giữ tầng từ vựng, nhịp, mức độ biểu cảm. Rà lại chỗ ngắt hoặc đặt vế dễ làm đổi nghĩa, cùng các từ chỉ mức độ và từ đệm trong lời kể gián tiếp hoặc giải thích khách quan. Tra đúng kỹ thuật và ví dụ khi cần.
- Xuất `[số].md` ở gốc workspace với tiêu đề `# Chương [số]: [Tên chương]`, cách đoạn một dòng trống và chuẩn dấu câu theo rules. Chạy `linter.py [số].md` trên file đã ghi. Sau mỗi lần sửa, chạy lại trên toàn file. Rà cảnh báo theo tiếng Nhật và giữ cách diễn đạt đã đúng nghĩa, đúng giọng.
- Sau lần sửa cuối, xác nhận các câu khóa khớp bản Việt ở đúng vị trí. Chạy lại validator nếu đã sửa tiền kiểm. Dùng [checklist](checklist.md) để kiểm phần nghiệp vụ, gồm cả những mục linter không đo được.

## Pha 4. Căn chỉnh và kiểm toán độc lập

1. Chạy `aligner.py .agents/resources/[số]_jp.txt [số].md` rồi `linter.py --aligned .agents/resources/[số].aligned.json`. Kiểm tra lệch đoạn và các cảnh báo, gồm tỷ lệ trên `0.88` và dưới `0.42` ở các đoạn đủ dài. Khi bản Việt thay đổi, tạo lại file căn chỉnh rồi chạy lại các kiểm tra liên quan. Dùng `aligner.py --check .agents/resources/[số]_jp.txt [số].md` trước khi bàn giao hoặc dùng lại file căn chỉnh.
2. Nếu môi trường hỗ trợ kiểm toán độc lập, kiểm tra agent đang chạy cho chương trước khi mở một lượt mới. Dùng công cụ phân công và chờ kết quả của môi trường. Giao vai trò [novel-editor](../../agents/novel-editor.md), skill [novel-style-audit](../novel-style-audit/SKILL.md), đường dẫn đầu vào `[số].aligned.json` và đầu ra `[số].audit.json` trong `.agents/resources/`. BTV chỉ nhận dữ liệu chương từ file căn chỉnh và được dùng cửa sổ hẹp `--peek` khi cần xác minh lệch đoạn.
3. Khi nhận audit, chạy lại `aligner.py --check` và `linter.py --audit`. Audit mới phải ghi `aligned_sha256` của đúng file đầu vào. Dùng lại audit khi mã băm khớp và nội dung căn chỉnh vẫn khớp hai file hiện tại. Giữ nguyên bản dịch đã giao kiểm toán. Người dùng quyết định có áp dụng đề xuất hay không.
4. Nếu BTV không khả dụng, bàn giao bản dịch đã tự đối chiếu và ghi rõ chưa có kiểm toán độc lập. Nếu audit sẵn sàng, dùng [novel-studio](../novel-studio/SKILL.md) để mở bản hiện tại. Nếu Studio không chạy được, bàn giao liên kết đến Markdown và audit hợp lệ, nếu có.

## Pha 5. Ghi nhận thực thể và bàn giao

- Tra `entity_recorder.py search` trước khi ghi nhân vật, quan hệ hoặc thuật ngữ mới. Dùng cú pháp có tên cờ trong [sổ tay CLI](../../references/tooling-guide.md). Ghi cách dùng đã xác định được từ nguyên tác và đánh dấu trường hợp còn nghi vấn để người dùng duyệt. Lưu câu thần chú và lời niệm tại Mục 3 của glossary.
- Bàn giao `[số].md` và báo ngắn trạng thái thực tế của kiểm định cơ học, cảnh báo đã rà, audit độc lập, Studio và mục cập nhật thực thể. Nếu có xung đột giữa `glossary.md` và tiền lệ ở các chương gần nhất, bắt buộc thông báo rõ: từ gốc JP, bản ghi hiện tại trong `glossary.md`, bản đang dùng theo các chương gần nhất (nêu rõ số chương), xác nhận bản dịch hiện đang áp dụng từ chương gần nhất và đề xuất cập nhật lại `glossary.md` để người dùng quyết định có cần cập nhật hay không. Nêu kiểm tra nào còn thiếu hoặc tệp tham chiếu nào cần mở trực tiếp và vì sao. Chỉ đưa URL Studio khi đã xác nhận dịch vụ chạy và trỏ đúng workspace, chương. Giữ đề xuất chi tiết trong audit hoặc Studio.
