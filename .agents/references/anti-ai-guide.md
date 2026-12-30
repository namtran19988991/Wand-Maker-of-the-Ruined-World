# Cẩm Nang Tra Cứu Quy Tắc Biên Tập Chuẩn Dịch Giả (Anti-AI Quick Guide)

> [!TIP]
> **Cơ sở dữ liệu quy chuẩn từ vựng & bẫy dịch máy (Lexicon Database):**
> Nguồn quy tắc cho `trap_scanner.py` và `linter.py`. Chỉ mở đọc trực tiếp khi CLI lỗi (Fallback) hoặc khi bảo trì/cập nhật tại kỹ năng `guide-maintainer`.
>
> **Quy ước nhãn Cột 4:**
> - `[Rà theo ngữ cảnh]`: Cảnh báo mềm ở `linter.py`, cần đối chiếu nguyên tác JP để quyết định giữ hay sửa.
> - `[Linter-only]`: Tầng lưới an toàn hậu kiểm (`linter.py` vẫn kiểm tra đầy đủ ở Pha 3, nhưng `trap_scanner.py` mặc định ẩn khỏi báo cáo Pha 1 để giảm nhiễu; gồm bẫy cổ trang/AI đời cũ, bẫy 1-lần, và nhóm bẫy đầu ra tiếng Việt tần suất cao đã gom gọn trong khối nhắc nhanh cuối `trap_scanner.py`).

---

## 1. Bảng Bài Trừ Văn Dịch Máy (Translationese & AI-isms Blacklist - Bảng 1)

**Tuyệt đối** cấm cấu trúc rập khuôn ở các dòng cấm cứng. Dòng ghi **[Rà theo ngữ cảnh]** là cảnh báo để đối chiếu nguyên tác. Các cách dịch gợi ý phải phù hợp với nghĩa và giọng của câu. *(Phân biệt: bảng này bài trừ thành ngữ Hán-Việt 4 chữ và thành ngữ khoa trương sáo rỗng; không đánh đồng với phép ví von/quán ngữ thuần Việt đời thường chuyển đổi tương đương từ quán ngữ cố định có sẵn trong gốc theo `expression-guide.md` Mục `3.4`.)*

| Từ gốc / Cấu trúc (JP) | Lối dịch AI sáo rỗng / Cấm dùng (❌) | Chuyển ngữ mộc mạc chuẩn (BẮT BUỘC ✅) | Lý do & Sắc thái cốt lõi |
|---|---|---|---|
| `...てみせる` / `...てたまらない` / `...なれるよ` | *cho xem, cho mà xem, chết đi được* | *rất..., thật [tính từ], ...đấy, ...vậy, ...thật là phiền phức* | Đuôi câu "...cho xem / ...cho mà xem" và cụm nhấn mạnh "chết đi được" là lối dịch phóng đại sáo rỗng của AI, cấm tuyệt đối cả trong lời thoại trực tiếp (vd: "Ngại chết đi được" ➔ "Rất ngại" / "Ngại thật"). |
| `たち` / `ら` | Lạm dụng từ *"lũ"*: *lũ người đó, lũ trẻ, lũ ma vật...* | Dùng từ tự nhiên: *đám người đó, bọn trẻ, đám ma vật...* | [Linter-only] Dịch máy rập khuôn `たち, ら` thành *"lũ"* gây sắc thái hằn học gượng gạo. |
| `いざという時` | *hữu sự, phòng khi hữu sự, lúc hữu sự* | *khi có biến, phòng khi có biến* | [Linter-only] Từ *"hữu sự"* quá cổ kính, gây lạc quẻ với bối cảnh đời thường hiện đại. |
| `〜しようとする` | *toan làm (toan nói, toan bước)* | *định làm, tính làm, thử làm, chuẩn bị làm* | [Linter-only] Từ *"toan"* tạo cảm giác sến súa, sách vở; cần ưu tiên khẩu ngữ linh hoạt. |
| `...だし` / `...もん` | Thêm đuôi làm điệu: *chứ bộ, lắm chứ bộ* | Ngữ khí vừa đủ: *rất..., ...đấy, ...thật, ...mà* | Cụm *"chứ bộ"* là cách nói làm điệu không cần thiết, làm mất vẻ tự nhiên. |
| `喜ぶ` / `浮かれる` | *sướng rơn, mũi phổng* | *vui sướng, hãnh diện, mừng rỡ* | [Linter-only] Cường điệu hóa cảm xúc nhân vật quá đà, làm sai lệch phong cách tác giả. |
| `っぽい` / `らしい` | *đúng chuẩn* | *đậm nét thiếu nữ, toát lên vẻ...* | [Linter-only] Sáo ngữ máy móc, khiến văn phong bị cứng nhắc như tiêu chuẩn kỹ thuật. |
| `〜できない` / `見えない` / `分からない` / `ない` | *chẳng, chẳng thể, chẳng mấy, chẳng còn, chẳng đáng, chẳng thể nào, hoàn toàn chẳng thể nào* | *không, không thể, không mấy, không còn, không đáng, hoàn toàn không thể* | [Rà theo ngữ cảnh] [Linter-only] Hạn chế lạm dụng từ "chẳng" trong trần thuật khách quan hoặc lời kể trung tính (ưu tiên dùng "không" cho văn phong đơn giản, mộc mạc đời thường); chỉ giữ "chẳng" khi ngữ cảnh lời thoại hoặc tự sự khẩu ngữ thật sự tự nhiên (vd: nhấn mạnh cảm xúc tương ứng câu JP). |
| `それに` / `しかも` / `また` | *vả lại* | *hơn nữa, ngoài ra, và, đồng thời* | [Linter-only] "Vả lại" là cấu trúc văn học cũ, ít dùng trong cách nói hiện đại; thay bằng liên từ hiện đại, tự nhiên. |
| `会う` / `お目にかかる` | *diện kiến* | *gặp ai đó, gặp* | [Rà theo ngữ cảnh] [Linter-only] Từ *"diện kiến"* mang sắc thái trang trọng/phong kiến, tránh dùng khi dịch `会う` trong giao tiếp đời thường hiện đại; được phép dùng trong câu niệm chú cổ (vd: `audience` / `拝謁`) hoặc ngữ cảnh nghi thức tương đương. |
| `ひれ伏す` / `倒れ込む` | *phủ phục* | *bò rạp ra đất, quỳ rạp xuống đất, quỳ rạp* | [Linter-only] Giúp câu văn sống động, gần gũi và đúng sắc thái hành động hơn. |
| `世界` | *cõi đời, cõi trần, chốn nhân gian* | *trên thế giới, trần thế* | [Linter-only] Bản gốc `世界` chỉ là "thế giới"; tự ý thêm "cõi đời, cõi trần" làm văn bị cải lương, sến súa. |
| `落ちる` / `低下する` / `減る` | *sụt giảm thê thảm* | *giảm, giảm xuống, hạ xuống, giảm bớt (chỉ dùng 'giảm mạnh' nếu gốc có từ chỉ mức độ)* | [Linter-only] AI có tật xấu thích phóng đại cảm xúc, làm mất đi tính chân thực của lời kể. |
| `どれほど` / `だとしても` | Dùng từ văn học cũ: *thật... biết bao, dẫu, âu cũng là* | *vô cùng..., dù, dù sao cũng là* | [Linter-only] Tránh các liên từ, thán từ mang giọng văn thơ cũ kỹ, sến súa làm mất chất khẩu ngữ hiện đại. |
| `ピンチ` | *nguy cấp* | *tình huống nguy hiểm, lúc nguy nan, theo phản xạ* | [Linter-only] AI hay tự vẽ thêm cụm từ tăng kịch tính sáo rỗng làm sai lệch sự mộc mạc của nguyên tác. |
| `空前` | *vô tiền khoáng hậu* | *chưa từng có* | [Linter-only] Tránh dùng thành ngữ Hán-Việt khoa trương, làm mất không khí Light Novel hiện đại. |
| `なぜ` / `あまりに` / `少しも` | *cớ sao, quá đỗi, mảy may* | *tại sao, quá / vô cùng, chút* | [Linter-only] Cắt bỏ các từ làm điệu sáo rỗng khiến câu văn bị lê thê, mất vẻ tự nhiên. |
| `横取り` | *nẫng tay trên* | *cướp đi* | [Linter-only] AI hay tự phóng tác thêm chuỗi động từ ghép làm dài dòng và lệch cảm xúc nguyên tác. |
| `雲泥の差` / `大違い` | *một trời một vực* | *khác nhau giữa một bên là... còn bên kia...* | [Linter-only] AI hay dùng thành ngữ sáo rỗng; cần diễn đạt giản dị, trung thực với dung lượng câu chữ. |
| `玄関先` | *huyền quan* | *ở cửa, trước cửa, lối ra vào* | Tránh dùng từ Hán-Việt cổ kính gây lạc quẻ với bối cảnh nhà ở hiện đại. |
| `こわぁ` / `こわっ` | *rợn cả tóc gáy, rợn tóc gáy, rợn cả người* | *sợ thế..., đáng sợ quá, đáng sợ thật* | AI hay cường điệu hóa cảm xúc sợ hãi đời thường; ưu tiên thán từ/cách nói tinh gọn (phân biệt với tính từ "rợn người" dịch cho `不気味な` / `生々しい` vẫn dùng bình thường). |
| `ツバを飛ばし` | *phì phì* | *vừa phun nước bọt vừa diễn thuyết* | [Rà theo ngữ cảnh] [Linter-only] Cấm dùng "phì phì" để tô vẽ cảnh phun nước bọt khi nói/diễn thuyết; chỉ giữ nếu câu gốc JP thực sự mô tả tiếng thở/khịt mũi tự nhiên phù hợp ngữ cảnh. |
| `すっかり` / `残らず` | *sạch sành sanh* | *lột sạch rồi, hết sạch* | [Linter-only] Cắt bỏ từ láy bôi vẽ làm câu văn lê thê; ưu tiên dứt khoát. |
| `これほど` | *đến nhường này, khôn tả* | *đến thế, rất khó tả* | [Linter-only] Tránh các từ ngữ cải lương, ủy mị xa rời văn phong Light Novel đời thường hiện đại. |
| `不安` | *khôn nguôi* | *bất an, không dứt* | [Linter-only] Tránh các từ ngữ cải lương, ủy mị khi diễn tả sự bất an đời thường. |
| `胸の内` / `胸の中` / `故郷` | *cõi lòng, nơi chốn thân thương* | *trong lòng, trái tim, chốn quen thuộc* | [Linter-only] Tránh từ ngữ cải lương, sến súa khi chỉ tâm trạng hoặc quê nhà. |
| `外す` / `飲み込む` / `倒れる` | *cái rụp, nuốt ực, quỳ rạp bốn chân* | *nhanh chóng gỡ tung..., nuốt xuống, quỳ rạp ra đất* | [Linter-only] AI có tật xấu vẽ thêm từ láy và tượng thanh làm câu văn lê thê, cường điệu hóa hành động. |
| `...だよね` / `かもしれない` | *mà lị, chứ lị, khéo lại* | *...mà, ...nhất, có khi...* | [Linter-only] AI hay thêm từ làm điệu sến sẩm và cấu trúc suy đoán dài dòng làm mất vẻ tự nhiên. |
| `手本` / `衣装` | *thị phạm, xiêm y* | *xem thử, làm mẫu, quần áo* | [Linter-only] Tránh dùng từ ngữ sách vở hay từ cổ phong kiến làm mất vẻ tự nhiên của Light Novel. |
| `厄介` | *truân chuyên* | *oái oăm, rắc rối, éo le* | [Linter-only] "Truân chuyên" là từ văn học cũ chỉ số phận bi kịch, dùng cho tính chất/sở thích là sến súa và sai ngữ cảnh. |
| `二人` / `彼女` | *hai nàng, nàng ấy, nàng ta* | *hai cô, cô ấy, cô ta, người đó* | [Linter-only] Tránh dùng đại từ mang phong vị cổ trang, tiểu thuyết cũ; ưu tiên dùng "hai cô", "cô ấy" cho tự nhiên, gần gũi. |
| `焼き尽くす` / `どうにもならない` | *ngã rạp như ngả rạ, lực bất tòng tâm* | *thiêu rụi liên tiếp, muốn làm cũng không được* | [Linter-only] AI có tật tự ý chèn thêm thành ngữ khoa trương làm sai lệch sự mộc mạc của nguyên tác. |
| `大赤字` / `苦労した` | *sặc gạch, trầy vi tróc vẩy* | *lỗ nặng, rất vất vả* | [Linter-only] Tránh dùng từ lóng sến súa hoặc thành ngữ bôi vẽ làm câu văn bị cường điệu hóa quá mức. |
| `裏で` | *bức màn nhung* | *trong bóng tối, đứng sau* | [Linter-only] Bỏ cách ví von cải lương rập khuôn khi chỉ việc đứng sau hậu trường. |
| `体面` | *bôi tro trát trấu* | *còn gì là thể diện, mất mặt* | [Linter-only] Bỏ thành ngữ hoa mỹ rập khuôn làm sai lệch sắc thái mộc mạc của nhân vật. |
| `複雑な心境` / `複雑な気持ち` | *ngổn ngang trăm mối* | *trở nên thật khó tả, tâm trạng phức tạp* | [Linter-only] Bỏ thành ngữ cải lương rập khuôn khi diễn tả cảm xúc phức tạp. |
| `忙しい` | *tối mắt tối mũi* | *bận, bận rộn* | [Linter-only] AI thích dùng thành ngữ cũ hoặc từ phóng đại; người dịch dùng cách diễn đạt đời thường gãy gọn, đúng mực. |
| `かっこいい` | *bá cháy* | *ngầu thật* | [Linter-only] AI thích dùng từ lóng phóng đại; người dịch dùng cách diễn đạt đời thường gãy gọn, đúng mực. |
| `感動` | *ấm lòng ghê* | *có chút rung động, cảm động* | [Linter-only] AI thích dùng từ cảm thán phóng đại; người dịch dùng cách diễn đạt đời thường gãy gọn, đúng mực. |
| `クラス` | *thuộc phân lớp...* | *dài khoảng..., tầm...* | Dịch máy rập khuôn từ "class" làm câu văn bị cứng nhắc như hồ sơ kỹ thuật. |
| `かかるはずだった...` | *vốn ngỡ phải mất, rốt cuộc chỉ vỏn vẹn* | *tưởng sẽ mất, vậy mà chỉ mất* | [Linter-only] Tránh lối hành văn bôi chữ dài dòng; người dịch ngắt câu dứt khoát, mộc mạc. |
| `心構え` | *sự chuẩn bị tâm lý* | *quyết tâm* | Tránh lối dịch từ điển khô cứng, danh từ hóa rườm rà. |
| `私たち` | *bọn mình, chúng mình* | *chúng tôi, bọn tôi* | [Rà theo ngữ cảnh] Tránh dùng khi kể việc riêng không bao gồm người nghe để tránh hiểu nhầm. |
| `連名で` / `代筆した` | *liên danh, chấp bút* | *chữ ký của toàn bộ..., thay mặt soạn...* | Tránh dùng từ Hán-Việt sách vở, hành chính cũ cho hành động đời thường. |
| `医師` / `院長` | *vị bác sĩ, vị viện trưởng* | *bác sĩ, viện trưởng* | Thói quen thêm tiền tố "vị" trịnh trọng hóa danh xưng nghề nghiệp vô lối, gây cảm giác xa cách, cứng đờ. |
| `至れり尽くせり` | *tận chân răng* | *chăm sóc tận tình, phục vụ chu đáo* | [Linter-only] Thành ngữ tự chế bôi vẽ phóng đại của AI; dùng từ ngữ đúng mực cho `至れり尽くせり`. |
| `すごい` / `大変` | *dã man, tự hào ghê gớm* | *rất, vô cùng, quá (hoặc lược bỏ phó từ phóng đại)* | [Linter-only] Tật xấu tự bồi thêm các phó từ phóng đại khi câu gốc không có từ chỉ mức độ tương đương. |
| `〜ねぇ` / `しぶとい` | *gớm nhỉ* | *lì lợm thật, cứng đầu quá, cứng đầu thế, cứng đầu quá đấy, mạnh miệng nhỉ* | [Linter-only] Cấm cấu trúc nhấn mạnh đệm đuôi 'gớm nhỉ' gây cảm giác đay nghiến, kịch tính hóa giả tạo; tùy ngữ cảnh dùng cách diễn đạt đời thường gãy gọn. |
| `やばい` / `まずい` | *toang rồi, quả này toang, toang thật rồi, toang hẳn* | *nguy rồi, không xong rồi* | Lạm dụng từ lóng mạng sáo rỗng của AI; dùng từ đời thường tự nhiên, đúng mực. |
| `爆速で` | *tốc độ bàn thờ* | *trong chớp mắt, phóng như bay, cực nhanh* | Tiếng lóng mạng bỗ bã, không phù hợp văn phong Light Novel (dịch cho `爆速で`). |
| `あいたかったんだから` | *muốn chết luôn* | *nhớ lắm, rất nhớ, muốn gặp lắm* | [Linter-only] Khẩu ngữ phóng đại thái quá khi dịch thoại trẻ con nhõng nhẽo. |
| `血の気が引く` / `血の気が引いた` | *mặt cắt không còn một giọt máu, mặt mày cắt không còn giọt máu* | *máu trong người lạnh ngắt, mặt tái mét, tái mặt* | [Linter-only] Tránh dùng thành ngữ phóng tác hoa mỹ khi mô tả phản ứng giật mình, sợ hãi. |
| `確かな血の繋がりが見えた` | *không thể lẫn vào đâu được* | *rõ ràng là..., đích thực là...* | [Linter-only] AI bôi chữ sáo rỗng đao to búa lớn khi dịch `確かな血の繋がりが見えた`. |
| `脅威だ` | *khôn lường* | *mối đe dọa lớn, rất nguy hiểm, khó lường* | [Linter-only] Tính từ sáo rỗng đao to búa lớn của AI khi gốc `脅威だ` chỉ là "là mối đe dọa". |
| `極度の` / `非常に` | *tột độ, cực độ* | *rất, cực kỳ (hoặc lược bỏ phó từ phóng đại)* | Dùng từ miêu tả mức độ phổ thông trong tiếng Việt hiện đại. |
| `脂汗を流し` | *túa ra ròng ròng* | *toát mồ hôi, chảy mồ hôi hột* | [Linter-only] Tránh bôi vẽ phóng đại hành vi khi gốc chỉ là toát mồ hôi hột. |
| `最悪` | *khôn cùng* | *vô cùng tồi tệ, rất tệ, tồi tệ* | [Linter-only] AI lạm dụng từ "khôn cùng" làm câu văn bị sến sẩm, cải lương hóa. |
| `誰も知らない` | *chẳng ai hay* | *không ai biết* | [Linter-only] Từ ngữ văn học cũ, sến súa, làm điệu; cần dùng khẩu ngữ đời thường gãy gọn. |
| `やだ` | *hổng chịu* | *không chịu đâu, không chịu, không được* | Nhí nhảnh hóa, làm điệu giả trân khi dịch ngữ khí thoái lui trẻ con (`やだ`). |
| `非道な` / `残酷な` | *táng tận lương tâm* | *quá tàn nhẫn* | [Linter-only] Nói trực diện mức độ tàn nhẫn, tránh thành ngữ hoa mỹ. |
| `苦難` | *khổ ải, nỗi khổ ải* | *những khó khăn, gian nan* | [Linter-only] Tránh từ tôn giáo sến súa cho sự vất vả đời thường. |
| `功績` | *công trạng lớn lao, công trạng* | *thành tích, kết quả, đóng góp* | Tránh từ xưng tụng phong kiến. |
| `副官` | *viên phó* | *phụ tá* | Tránh lối dùng từ gượng gạo mang sắc thái quân sự cũ; dùng "phụ tá" tự nhiên và phù hợp với chức năng hành chính hiện đại. |
| `急かす` | *giục giã* | *thúc giục* | [Linter-only] "Giục giã" mang âm điệu thúc hối cũ kỹ; "thúc giục" tự nhiên và đời thường hơn. |
| `一網打尽` | *tóm gọn trong một mẻ lưới* | *quét sạch, bắt gọn một mẻ, tóm gọn* | [Linter-only] Ngữ cảnh trấn áp/truy quét tội phạm, dùng từ trực diện gãy gọn. |
| `盾に` | *làm bia đỡ đạn* | *làm lá chắn, che chắn* | Gốc chỉ là lá chắn (`盾`), không phóng tác thành bia đỡ đạn. |
| `こんがらがって` | *rối như tơ vò* | *rối tung, rối bời* | [Linter-only] Cảm xúc rối bời mộc mạc, tránh lạm dụng thành ngữ 4 chữ sáo rỗng. |
| `ブチ込まれた` | *tống thẳng vào* | *ném thẳng vào tay họ, đưa thẳng vào* | [Linter-only] Diễn đạt sinh động, đúng khẩu ngữ đời thường thay cho từ thô cứng. |
| `困った / 窮地に陥る` | *lâm vào thế bí* | *gặp khó khăn, rơi vào thế khó* | [Linter-only] Tránh ẩn dụ sáo rỗng, dùng trực tiếp nghĩa đen rõ ràng. |
| `胸が熱くなる` | *phấn chấn trong lòng* | *thấy phấn khích rồi, thấy hào hứng* | [Linter-only] Bỏ cụm "trong lòng" dư thừa ở câu cảm thán ngắn. |
| `...ことが可能になる` / `...することができる` | *thực hiện việc* | *có thể [động từ trực tiếp]* | Dịch máy rập khuôn động từ rỗng hành chính ("thực hiện việc kiểm soát..."); thay bằng động từ thực ("có thể mô phỏng việc kiểm soát..."). |
| `相手にしない` | *không coi là đối tượng* | *không có hứng thú với, không thèm chấp* | [Linter-only] Dịch từng chữ cụm `相手にしない` rất đơ cứng; dùng khẩu ngữ đời thường tương ứng. |
| `健やか` / `元気で健やか` | *vui khỏe, mạnh giỏi* | *khỏe mạnh, bình an* | Cụm "vui khỏe, mạnh giỏi" mang âm hưởng khẩu hiệu trẻ em, không hợp lời chúc tự nhiên. |
| `...けど` / `...よ` / `...ね` | *đấy nhé* | *...đấy, ...nhỉ, ...thật* | [Linter-only] Đuôi đệm nâng tầm cảm xúc không cần thiết của AI; giữ ngữ khí vừa đủ hoặc lược bỏ. |
| `快諾する` / `すぐ〜する` / `〜てすぐ分かる` | *đồng ý ngay, thực hiện ngay, thấy rõ ngay, hiểu ra ngay, nhìn thấy ngay, nhận ra ngay, biến mất ngay* | *vui vẻ nhận lời, lập tức thực hiện, nhận thấy ngay lập tức, nhận thấy dễ dàng, lập tức hiểu ra, lập tức biến mất* | [Rà theo ngữ cảnh] [Linter-only] Đối chiếu thời điểm tức thì trong JP; giữ nếu tự nhiên, nếu gượng cân nhắc "lập tức ...", "ngay lập tức" hoặc "dễ dàng" (tùy gốc JP). |
| `綺麗さっぱり` / `消え去る` / `〜切る` | *biến mất sạch, mất sạch, tan biến sạch* | *hoàn toàn biến mất, mất hoàn toàn, tan biến hoàn toàn* | [Rà theo ngữ cảnh] [Linter-only] Hạn chế "... sạch" trong trần thuật khách quan; ưu tiên "hoàn toàn ..." (chỉ giữ khi dọn/rửa vật lý, thoại tự nhiên hoặc cụm thông dụng như "xóa sạch", "quên sạch", "hết sạch"). |
| `文字通り` | *đúng nghĩa đen* | *(lược bỏ hoặc diễn đạt tự nhiên theo ngữ cảnh)* | [Rà theo ngữ cảnh] Cụm "đúng nghĩa đen" thường không cần thiết, làm câu văn bị nặng nề kiểu dịch máy; có thể lược bỏ hoặc diễn đạt lại nếu ngữ cảnh đã rõ. |
| `〜できない` / `〜が及ばない` / `〜られない` | *không nhúc nhích nổi, không hiểu nổi, không chịu nổi, không làm nổi, không giữ nổi* | *không thể nhúc nhích, không thể hiểu được, không thể chịu được, không thể làm được, không thể giữ được* | [Rà theo ngữ cảnh] [Linter-only] Cấu trúc "... nổi" dễ nặng cảm thán trong trần thuật trung tính; ưu tiên "không thể ..." hoặc diễn đạt thoát ý đúng tầng từ vựng (xem `expression-guide.md` Mục 2.2). |
| `〜だったというが` / `〜という` | *lắm* | *là những sự kiện..., được cho là..., có vẻ... (lược bỏ từ cảm thán)* | [Rà theo ngữ cảnh] [Linter-only] Tránh tự đệm "lắm" ở trần thuật khách quan/thoại trung tính; giữ bình thường trong lời thoại trực tiếp nhận xét/cảm thán gọn (*"bận lắm à?"*, *"phiền lắm"*, *"tiện lợi lắm"*) hoặc phủ định nhẹ (*"không ... lắm"*) khi khớp sắc thái gốc JP (xem `expression-guide.md` Mục 2.1, 3.3). Khi cần tránh "lắm" ở câu dài hơn, ưu tiên diễn đạt trực diện ("rất...", "thật..."), không thay máy móc sang đuôi "...thật đấy". |
| `網羅する` / `〜を網羅し` / `〜切る` / `丸ごと` / `丸投げ` / `かまされ` | *nhận trọn, hứng trọn, nuốt trọn, dành trọn, ôm trọn, nắm trọn, hiểu trọn, mất trọn, hút trọn* | *hứng chịu, nuốt hết, dành cả..., ôm hết, nắm vững, hiểu rõ, mất cả..., cướp đi (tùy ngữ cảnh)* | [Rà theo ngữ cảnh] [Linter-only] Cấu trúc "... trọn" khá thô; dịch thoát ý tự nhiên đúng tầng từ vựng theo ngữ cảnh (phân biệt với "trọn vẹn"; xem `expression-guide.md` Mục 2.2). |
| `ゴタゴタ` | *bộn bề* | *hàng loạt vấn đề, những rắc rối* | Tránh dùng từ mang sắc thái cảm xúc/tâm trạng trong đoạn tường thuật công việc hành chính, tái thiết. |
| `元々` / `そもそも` / `〜した` (định ngữ) | *vốn đã, vốn* | *, nơi đã..., người đã..., thứ đã... (ngắt nhịp và dùng từ quy chiếu)* | [Rà theo ngữ cảnh] [Linter-only] Chỉ giữ khi JP có nghĩa "vốn dĩ" (`元々`, `そもそも`, `本来`...); nếu chêm nối định ngữ trần thuật, bỏ và ngắt nhịp theo `expression-guide.md` Mục 2.1. |
| `〜以外が〜とすると` / `〜するたびに` | *cứ ai, cứ* | *bất kỳ ai, bất kì ai, nếu, mỗi khi (hoặc lược bỏ)* | [Rà theo ngữ cảnh] [Linter-only] Hạn chế trong trần thuật khách quan hoặc mô tả điều kiện; ưu tiên "bất kỳ ai", "nếu", "mỗi khi" hoặc lược bỏ theo `expression-guide.md` Mục 2.1 (giữ bình thường trong thoại, từ ghép như "bất cứ"/"căn cứ", và cụm đề nghị/trấn an như "cứ giao", "cứ yên tâm", "cứ từ từ", "cứ coi như"). |
| `〜という` / `〜そうだ` | *nghe kể rằng* | *nghe nói* | [Linter-only] Cụm "nghe kể rằng" mang sắc thái sách vở/kể chuyện cũ; dùng "nghe nói" tự nhiên, gọn gàng hơn cho câu tường thuật gián tiếp. |
| `平気で` / `涼しい顔で` / `平然と` / `しれっと` / `しれーっと` | *tỉnh bơ* | *thản nhiên, bình thản, sẵn sàng (làm mà không ngần ngại)* | Tránh dùng khẩu ngữ bỗ bã "tỉnh bơ" để dịch `平気で` / `涼しい顔で` / `平然と` / `しれっと`; tùy ngữ cảnh chọn "thản nhiên", "bình thản" hoặc đặt "sẵn sàng" trước động từ khi mang nghĩa không ngần ngại làm việc sai/nguy hiểm (vd: `平気で信号無視する` → "vẫn sẵn sàng vượt đèn đỏ"). |
| `」とか言われ` / `」と言われ` / `」って感じ` / `」みたいな` | `... kiểu "<câu thoại / trích dẫn được nhắc đến>"` | *nếu có người nói với tôi rằng "...", như "...", được "..." (diễn đạt tự nhiên theo ngữ cảnh)* | [Rà theo ngữ cảnh] Tránh lối dẫn lời thoại/trích dẫn máy móc `... kiểu "..."`; chỉ áp dụng khi có câu thoại/trích dẫn đặt trong ngoặc ngay sau "kiểu", bỏ "kiểu" và chuyển sang câu chủ động hoặc dùng "như" / "với hàm ý". |
| `〜と` / `〜たら` / `になると` / `すると` | *hễ* | *nếu, khi, đến lúc* | [Linter-only] Hạn chế "hễ" mang sắc thái cũ/sách vở; chọn liên từ điều kiện hiện đại phù hợp quan hệ trong câu (vd: `雨が降ったら` → "nếu trời mưa", `時間になったら` → "đến giờ thì..."). |
| `怪しい` / `不審` | *khả nghi* | *đáng ngờ* | "Đáng ngờ" thuần Việt, tự nhiên hơn "khả nghi" (vốn nặng tính hành chính/dịch cứng). |
| `〜ね` / `〜ねぇ` / `〜じゃん` / `すごい` | *ghê nhỉ, ghê lắm, ghê cơ, ghê ta* | *rất [tính từ], ...quá nhỉ, ...thật, ...đấy* | [Linter-only] Không dùng cấu trúc cảm thán đệm đuôi "...ghê" trong lời thoại/độc thoại; đặt sắc thái trực tiếp ở trọng tâm câu theo `expression-guide.md` Mục 3.3 (vẫn dùng bình thường tính từ nghĩa thực như "ghê rợn", "ghê tởm", "ghê gớm", "hơi ghê"). |
| `〜ね` / `〜な` / `すごい` (cảm thán đuôi) | *ghê thật, ghê quá, ghê vậy* | *rất [tính từ], ...quá, ...vậy* | [Rà theo ngữ cảnh] [Linter-only] Không dùng khi "ghê" là đuôi cảm thán gắn sau tính từ/động từ khác (vd: "lớn ghê thật", "vui ghê quá") theo `expression-guide.md` Mục 3.3; chỉ giữ khi "ghê" là tính từ nghĩa thực (vd: "nhưng ghê quá", "ma nhân đúng là ghê thật"). |
| `ミスマッチ` / `チグハグ` | *lệch pha* | *sự khác biệt, khác biệt, không ăn khớp, khập khiễng* | "Lệch pha" là thuật ngữ vật lý/điện học hoặc cách nói không phổ thông trong văn xuôi; dùng từ phổ thông rõ nghĩa hơn theo ngữ cảnh như "sự khác biệt", "không ăn khớp" hoặc "khập khiễng". |
| `心の揺れ` / `心が揺れる` / `心` | *lòng* | *tâm trí* | [Rà theo ngữ cảnh] [Linter-only] Khi dùng "lòng" độc lập làm chủ thể suy nghĩ/nội tâm (vd: "Lòng Địa Ngục Phù Thủy thoáng dao động" → "Tâm trí Địa Ngục Phù Thủy thoáng dao động"), ưu tiên đổi sang "tâm trí"; giữ nguyên trong các từ ghép cảm xúc/cụm tự nhiên (vd: "đau lòng", "vừa lòng", "hài lòng", "trong lòng", "tấm lòng", "lòng tin", "lòng đất"). |
| `浮つく` / `浮つき` | *lâng lâng* | *bồn chồn* | [Rà theo ngữ cảnh] Khi thể hiện cảm xúc/tâm trạng phấn khích, không yên (như `浮つく` / `浮つき`), đổi sang "bồn chồn"; chỉ giữ nếu nguyên tác thực sự mô tả cảm giác bay bổng, êm dịu cơ thể. |
| `心底` | *tận đáy lòng* | *rất, thực sự, vô cùng, hết sức* | [Rà theo ngữ cảnh] [Linter-only] Trong tiếng Việt, "tận đáy lòng" chỉ tự nhiên với nhóm động từ tình cảm chân thành (cảm ơn, biết ơn, mỉm cười, cầu cứu từ tận đáy lòng); khi dịch `心底` đi với cảm xúc đột ngột/phản xạ (`心底驚いた`, `心底呆れた`...) nên dùng "vô cùng", "thực sự" hoặc "hết sức". |
| `そんなに〜のか` / `〜ほどか` / `そんな〜の` | *thế cơ à, vậy cơ à, đến mức đó cơ à, đến mức này cơ à* | *dám ... à, ...vậy à, ...thế à* | [Linter-only] Tránh kéo đuôi cảm thán rập khuôn "...đến thế cơ à / ...thế cơ à" kiểu dịch máy; ưu tiên diễn đạt trực tiếp ("dám bày bán hàng cấm công khai à?") hoặc gọn ("...vậy à", "...thế à") theo `expression-guide.md` Mục 3.3 (không cấm "cơ à" đứng lẻ ở câu thoại ngạc nhiên tự nhiên như "Cả Lam Phù Thủy nữa cơ à?"). |
| `礼儀正し` / `礼儀正しく` | *lễ phép* | *lịch sự, lịch thiệp, nhã nhặn* | [Rà theo ngữ cảnh] Trong tiếng Việt, "lễ phép" mang sắc thái tôn ti (bề dưới với bề trên), còn `礼儀正しく` trung tính về vai vế; chỉ giữ "lễ phép" khi trẻ nhỏ, học sinh hoặc cấp dưới đối với bề trên, còn người lớn tuổi hoặc ngang hàng dùng "lịch sự", "lịch thiệp" hoặc "nhã nhặn". |
| `はともかく` / `は別として` | *thì đã đành* | *chưa nói đến..., khoan nói đến..., tạm gác... sang một bên* | [Rà theo ngữ cảnh] Trong tiếng Việt, "thì đã đành" mang sắc thái nhượng bộ miễn cưỡng hoặc châm chước chuyện bất lợi; với cấu trúc gác ý trung tính (`はともかく`, `は別として`), ưu tiên "chưa nói đến...", "khoan nói đến..." hoặc "tạm gác... sang một bên", chỉ giữ "đã đành" khi ngữ cảnh thực sự mang sắc thái miễn cưỡng hay tăng tiến phù hợp. |
| `動力` / `魔法動力` / `動力源` | *động lực* | *năng lượng, nguồn năng lượng, động cơ* | [Rà theo ngữ cảnh] Trong tiếng Việt, "động lực" thường chỉ tinh thần/ý chí (`やる気`); khi dịch `動力` trong bối cảnh máy móc, cơ khí hoặc ma pháp, dùng "năng lượng", "nguồn năng lượng" hoặc "động cơ" (chỉ giữ "động lực" cho ý chí/tinh thần hoặc trong cụm từ khác như "huy động lực lượng", "tác động lực"). |
| `〜ぐらい` / `〜サイズ` / `〜ほど` | *to cỡ, nhỏ cỡ, lớn cỡ, cao cỡ, dài cỡ, rộng cỡ, nặng cỡ, trông cỡ, cỡ một, cỡ chiếc, cỡ cái, cỡ con* | *to bằng, to ngang, nhỏ bằng, dài bằng, trông như, như...* | [Rà theo ngữ cảnh] [Linter-only] Không dùng cấu trúc `... cỡ ...` để so sánh đối chiếu (vd: *"to cỡ chiếc ô tô"*, *"trông cỡ một cây gậy phép"*); thay bằng `như`, `bằng`, `ngang`... (giữ nguyên các từ ghép/cụm định lượng hợp lệ như `cỡ lớn`, `cỡ nhỏ`, `kích cỡ`, `tầm cỡ`, `cỡ nào`). |
| `〜程度` / `〜ぐらい` / `〜ごとき` | *cỡ như* | *dù là..., ngay cả..., người như...* | [Rà theo ngữ cảnh] [Linter-only] Tránh dùng "cỡ như" làm từ nối/khung dẫn đối tượng (vd: *"cỡ như Tế Thạch Phù Thủy"* → *"dù là Tế Thạch Phù Thủy"* / *"ngay cả Tế Thạch Phù Thủy"*); giữ nguyên khi đi sau từ ghép hợp lệ như `kích cỡ như...`, `người tầm cỡ như...`. |
| `魔改造` | *độ chế* | *cải tiến, nâng cấp, cải tạo* | Khẩu ngữ suồng sã, không phù hợp văn viết Light Novel chuẩn; dùng "cải tiến", "nâng cấp" hoặc "cải tạo" tùy mức độ. |
| `透けて見える` / `丸見え` / `はっきり` | *mồn một* | *thấy rõ, rõ ràng, rõ rệt, hiện rõ, lộ rõ, rất rõ* | [Linter-only] Tránh từ láy bôi vẽ "mồn một" (lộ rõ mồn một, rõ mồn một...); tùy ngữ cảnh diễn đạt gọn và tự nhiên hơn bằng "thấy rõ", "rõ ràng", "rõ rệt", "hiện rõ", "lộ rõ" hoặc "rất rõ". |

---

## 2. Bảng Bài Trừ Phong Cách Tiên Hiệp, Kiếm Hiệp & Cổ Trang (Anti-Xianxia & Anti-Wuxia Blacklist - Bảng 2)

Vì đây là tiểu thuyết Light Novel bối cảnh Nhật Bản hiện đại / hậu tận thế, **tuyệt đối không sử dụng** từ ngữ mang phong vị truyện mạng Trung Quốc hay từ cổ trang:

| Từ gốc / Cấu trúc (JP) | Từ ngữ kiếm hiệp / Cổ trang (CẤM ❌) | Khẩu ngữ đời thường hiện đại (BẮT BUỘC ✅) | Lý do & Sắc thái cốt lõi |
|---|---|---|---|
| `あいつ` / `やつ` / `小僧` / `坊主` | *gia hỏa, tiểu tử* | *tên đó, kẻ đó, thằng nhóc, cậu nhóc* | [Linter-only] Đây là Light Novel hiện đại, cấm dùng đại từ xưng hô trong phim chưởng Trung Quốc. |
| `仲間` / `ギルドマスター` | *đạo hữu, chưởng môn* | *bạn đồng hành, hội trưởng* | [Linter-only] Bối cảnh ma pháp/thám hiểm hiện đại, không dùng xưng hô hay chức vị môn phái tu tiên. |
| `弟子` | *đệ tử* | *học trò* | [Rà theo ngữ cảnh] Tránh sắc thái môn phái tu tiên trong bối cảnh hiện đại; giữ ngoại lệ `cậu đệ tử` (`お弟子くん`) của Địa Ngục Phù Thủy theo `relationships.md`. |
| `魔物` / `魔獣` | *yêu thú* | *ma vật, quái vật, dã thú* | [Linter-only] Quy chuẩn dự án là ma vật/quái vật (đã khóa trong `glossary.md`), cấm dùng "yêu thú" phong cách truyện tiên hiệp. |
| `父` / `母` | *phụ thân, mẫu hậu* | *cha, mẹ* | [Linter-only] Gia đình thời hiện đại gọi cha mẹ mộc mạc, cấm dùng cách gọi quý tộc phong kiến Trung Hoa. |
| `〜と言って` / `言い終えると` | *nói đoạn* | *vừa nói... vừa... / nói rồi / vừa dứt lời* | [Linter-only] "Nói đoạn" là văn phong kể chuyện tuồng tích / diễn nghĩa cổ xưa, rất lạc quẻ. |
| `補佐` / `手伝う` | *phò tá* | *hỗ trợ, giúp đỡ, trợ giúp* | [Linter-only] Hỗ trợ công việc đời thường, không phải cận thần phò tá quân vương. |
| `幼馴染` (Osananajimi) | *thanh mai trúc mã* | *bạn thuở nhỏ, bạn từ bé* | Thuật ngữ quen thuộc của anime/manga, người Việt đời thường chỉ nói "bạn thuở nhỏ". |
| `仁義` | *đạo nghĩa giang hồ* | *đạo nghĩa* | [Linter-only] Nguyên tác chỉ có chữ "đạo nghĩa" (nguyên tắc đạo đức), cấm tự thêm chữ "giang hồ" kiếm hiệp. |
| `山奥` / `人里離れた` | *thâm sơn cùng cốc* | *giữa núi non hẻo lánh, giữa núi rừng* | [Linter-only] Diễn đạt trung thực địa hình rừng núi, tránh thành ngữ sáo rỗng. |
| `左右` | *tả hữu* | *trái phải, hai bên* | [Linter-only] Dùng từ thuần Việt chỉ phương hướng tự nhiên. |
| `深い` / `耐寒` / `余り` | *thâm sâu, kháng hàn, dôi dư* | *sâu sắc, kháng lạnh, dư ra* | [Linter-only] Dùng từ thuần Việt đời thường thay vì từ Hán-Việt nặng nề. |
| `書斎` / `幼い頃` | *thư phòng, thuở ấu thơ* | *phòng làm việc, lúc còn nhỏ* | [Linter-only] Bối cảnh hiện đại dùng phòng làm việc, lúc nhỏ. |
| `狡猾` / `沈む月` | *giảo hoạt, trăng tà* | *gian xảo, trăng lặn* | [Linter-only] Tránh từ văn học cổ trang cho hiện tượng tự nhiên và tính cách. |
| `アジト` / `拠点` / `聖域` | *sào huyệt, thánh vực* | *căn cứ, thánh địa* | [Linter-only] Căn cứ quân sự/ma pháp, không phải sào huyệt yêu ma. |
| `一流` / `トップクラス` | *nhất đẳng* | *rất lớn, xuất sắc, thuộc hàng đầu* | [Linter-only] Tránh dùng từ phân hạng phong kiến Trung Hoa. |
| `田舎` / `農村` | *thôn dã* | *thôn quê, đồng quê* | [Linter-only] Dùng từ thuần Việt mộc mạc chỉ nông thôn. |
| `逆鱗` (Gekirin) | *vảy ngược, nghịch lân* | *chọc giận, đụng tới giới hạn* | [Linter-only] Nói thẳng cảm xúc tức giận, không dùng thành ngữ rồng Trung Hoa. |
| `苦労を重ねる` | *nằm gai nếm mật* | *thắt lưng buộc bụng, chịu đựng gian khổ* | [Linter-only] Tránh điển tích Chiến Quốc Trung Hoa cho sự vất vả đời thường. |
| `修羅場` / `混乱` | *gió tanh mưa máu* | *cảnh hỗn loạn, vụ hỗn loạn, hỗn loạn* | [Linter-only] Cấm từ phóng đại chiến trường kiếm hiệp. |
| `俺とあいつら` / `世界` | *ta - các ngươi, thế gian* | *anh đây - mấy đứa/mấy nhóc, thế giới* | [Linter-only] Xưng hô giới trẻ hiện đại, cấm khẩu khí cao ngạo tu tiên. |
| `国全体` / `世界全体` | *toàn cõi* | *khắp cả nước, khắp thế giới* | [Linter-only] Cấm từ ngữ xưng tụng thiên hạ phong kiến. |
| `名声` | *vang danh thiên hạ* | *làm rạng danh tên tuổi, nổi tiếng* | [Linter-only] Cấm từ ngữ xưng tụng thiên hạ phong kiến. |
| `結婚の約束` / `舞台` | *chuyện trăm năm, vũ đài* | *hẹn ước kết hôn, hứa cưới, võ đài / sàn đấu* | [Linter-only] Hẹn ước hôn nhân hiện đại, tránh từ cải lương sến súa. |
| `至宝` / `宝物` | *chí bảo* | *bảo vật, đồ quý* | [Linter-only] Đồ quý giá đời thường, không phải chí bảo tu chân. |
| `逸品` / `見事な` | *nhất phẩm* | *tác phẩm ra trò, đồ thượng hạng, tác phẩm xuất sắc* | [Linter-only] Tránh từ phẩm cấp đan dược tu tiên. |
| `大国` / `強国` | *đại quốc* | *cường quốc, nước lớn* | Dùng từ địa chính trị hiện đại (cường quốc). |
| `永眠` / `死ぬ` | *ngàn thu* | *ngủ mãi luôn, chết đi* | [Linter-only] Tránh cách nói hoa mỹ văn bia tang lễ. |
| `本拠地` / `併合` | *đại bản doanh, thôn tính* | *căn cứ, trụ sở, sáp nhập, chiếm đóng* | Từ ngữ tổ chức hiện đại. |
| `統治` | *ách thống trị* | *sự cai trị, quyền cai quản, cách quản lý* | Từ ngữ hành chính khách quan, không dùng từ cải lương phong kiến. |
| `明け渡す` | *trao dâng, sẵn lòng dâng, dâng lên cho, dâng cho, đem dâng, dâng tặng, dâng nạp, dâng nộp, kính dâng, hiến dâng, xin dâng* | *trao lại, giao lại, nhường lại* | [Linter-only] Bàn giao quyền hạn hoặc vật phẩm, không dùng lối thần tử dâng nạp cho vua chúa. Phân biệt với nghĩa tự nhiên được phép như "nước đang dâng lên cao". |
| `天下` / `天下一` | *thiên hạ* | *thế giới, số một thế giới, giỏi nhất thế giới, hàng đầu* | Tiếng Nhật hiện đại chỉ mức độ giỏi nhất thế giới, cấm dịch thành "thiên hạ". |
| `異変` / `異常` | *dị tượng* | *biến dị kỳ lạ, hiện tượng khác thường, sự bất thường* | Hiện tượng bất thường, tránh từ ngữ huyền huyễn. |
| `様` / `魔女様` | *đại nhân* | *-sama, Phù Thủy-sama* | [Linter-only] Tuân thủ Mục 9 style-guide.md: Giữ nguyên hậu tố kính ngữ tiếng Nhật -sama, cấm dịch thành "đại nhân" phong cách phim cổ trang Trung Quốc. |
| `護衛` | *hộ vệ* | *bảo vệ, đi theo bảo vệ* | Trong hội thoại đời thường hiện đại, dùng "bảo vệ" mộc mạc thay vì từ Hán-Việt "hộ vệ" mang sắc thái cổ trang. |
| `要人` | *nhân vật yếu nhân* | *nhân vật quan trọng* | Dùng từ phổ thông "nhân vật quan trọng" thay cho cách dịch Hán-Việt lặp chữ "nhân vật yếu nhân". |
| `幼体` | *ấu thể* | *con non* | Dùng từ thuần Việt "con non" thay vì từ Hán-Việt không thông dụng "ấu thể". |
| `大富豪` | *đại phú hào* | *tỷ phú* | Dùng từ phổ thông hiện đại "tỷ phú" thay cho từ Hán-Việt mang sắc thái cũ "đại phú hào". |
| `開祖` / `始祖` | *vị tổ khai lập, vị thủy tổ* | *người sáng lập* | Dùng từ phổ thông hiện đại "người sáng lập" thay cho cách dịch Hán-Việt mang sắc thái cổ trang "vị tổ khai lập", "vị thủy tổ". |
| `太古` | *thời thái cổ* | *thời tiền sử* | Dùng từ phổ thông hiện đại "thời tiền sử" thay cho từ Hán-Việt mang sắc thái cũ/cổ trang "thời thái cổ". |

---

## 3. Bảng Chuẩn Hóa Chống Nâng Cấp Động Từ & Tính Từ (Plain Verb & Adjective Normalization Table - Bảng 3)

> [!CAUTION]
> **CẤM NÂNG CẤP TỪ VỰNG (NO VOCABULARY ESCALATION):**
> Tác giả Light Novel sử dụng từ vựng tiếng Nhật đời thường, mộc mạc và trực diện. AI tuyệt đối **không được tự ý "nâng cấp"** các động từ, tính từ đơn giản thành từ Hán-Việt bóng bẩy, kiếm hiệp hoặc phóng đại mức độ.

| Từ gốc / Cấu trúc (JP) | AI thường tự nâng cấp (CẤM ❌) | Dịch mộc mạc chuẩn (BẮT BUỘC ✅) | Lý do & Sắc thái cốt lõi |
|---|---|---|---|
| `修得する` / `学ぶ` | *lĩnh hội* | **học được, nắm được, sử dụng được** | Học được kỹ năng/ma pháp đời thường, không phải lĩnh hội đạo pháp. |
| `特注品` | *kiệt tác đặt làm riêng* | **đồ đặt làm riêng, hàng đặt riêng** | Là hàng custom-made công nghiệp/thủ công, không phải bảo vật truyền thuyết. |
| `特注品` (ngữ cảnh đồ thủ công) | *kiệt tác* | **đồ đặt làm riêng, hàng đặt riêng** | [Rà theo ngữ cảnh] Cấm dùng "kiệt tác" khi gốc là `特注品` (hàng đặt làm riêng); giữ bình thường nếu gốc chỉ tác phẩm nghệ thuật/văn học kinh điển (`名作`, `傑作`, `超名作`). |
| `恩恵` (từ trang bị) | *đặc ân* | **lợi ích, ưu thế, công dụng, tác dụng** | Trang bị mang lại lợi ích thực tế cho người dùng, không phải ban phát đặc ân tôn giáo. |
| `特に` | *hơn bao giờ hết* | **đặc biệt, rất, vô cùng** | [Linter-only] Gốc chỉ là trạng từ chỉ mức độ "đặc biệt", không có so sánh tuyệt đối với quá khứ. |
| `負傷` / `負傷率` | *tỷ lệ thương vong* | **tỷ lệ bị thương** | `負傷` là bị thương; `死傷` hay `死` mới là chết/thương vong. Cấm phóng đại chết chóc. |
| `揺れる` | *chao đảo* | **rung lắc, đảo lộn, hoa mắt** | Gốc chỉ thị giác bị rung lắc cơ học do choáng váng. |
| `気の抜けた息` | *hơi thở dài thườn thượt* | **thở hắt ra một hơi yếu ớt, thở hắt ra** | [Linter-only] Hơi thở yếu ớt khi kiệt sức ngất xỉu, không phải thở dài ngao ngán. |
| `ボロボロ泣いて` | *khóc như mưa* | **khóc nức nở, bật khóc, rơi nước mắt** | [Linter-only] Khóc không kìm được nước mắt, tránh dùng thành ngữ phóng đại sáo rỗng. |
| `何事もなく` | *êm thấm, trong êm thấm* | **mà không để lại hậu quả nào, yên ổn, bình thường** | Diễn đạt trung thực việc không có chuyện gì xảy ra, tránh từ tô vẽ cảm xúc. |
| `音信不通` | *bặt vô âm tín, không tăm hơi* | **biến mất và cắt đứt liên lạc, mất liên lạc** | [Linter-only] Nói thẳng sự việc mất liên lạc, cấm bôi thành ngữ 4 chữ kiếm hiệp/văn học. |
| `十全には視ていられない` | *nhìn thấu tỏ tường* | **nhìn bao quát, nắm bắt toàn bộ** | [Linter-only] Khả năng bao quát vấn đề, tránh dùng từ ghép hoa mỹ cổ trang. |
| `飽和` / `飽和する` | *chạm ngưỡng quá tải* | **quá tải, chạm tới giới hạn** | Dùng từ ngữ đơn giản, gãy gọn, không bồi thêm từ đệm "chạm ngưỡng". |
| `ぽけーっと` | *ngơ ngơ ngác ngác* | **lơ đãng, ngơ ngác, thẫn thờ** | [Linter-only] Trạng thái mất tập trung mộc mạc, không dùng từ láy khẩu ngữ cường điệu. |
| `部下` | *thuộc cấp* | **thuộc hạ, tay chân, cấp dưới** | Dùng từ đời thường tương ứng ngữ cảnh tổ chức/băng nhóm, tránh từ Hán-Việt hành chính khô cứng. |
| `疑似的` | *giả lập* | **mô phỏng** | [Rà theo ngữ cảnh] Trong ngữ cảnh nghiên cứu/ma pháp, dùng "mô phỏng" chuẩn xác và tự nhiên hơn "giả lập"; chỉ giữ "giả lập" khi câu gốc thực sự nói về phần mềm hoặc hệ thống IT. |
| `しょんぼり` / `しゅんとする` | *ỉu xìu* | **ủ rũ** | [Rà theo ngữ cảnh] Khi diễn tả tâm trạng buồn bã, chán nản, thất vọng của nhân vật thì dùng "ủ rũ" thay cho "ỉu xìu" (chỉ giữ "ỉu xìu" nếu thực sự tả đồ ăn bị ỉu, mất độ giòn). |
