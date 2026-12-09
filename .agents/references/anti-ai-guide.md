# Cẩm Nang Tra Cứu Quy Tắc Biên Tập Chuẩn Dịch Giả (Anti-AI Quick Guide)

> [!TIP]
> **Cơ sở dữ liệu quy chuẩn từ vựng & bẫy dịch máy (Lexicon Database):**
> File này đóng vai trò là cơ sở dữ liệu gốc cung cấp quy tắc cho các công cụ tự động hóa (`trap_scanner.py`, `linter.py`). AI áp dụng trực tiếp các bẫy thực tế do script trích xuất vào `<thought>` và quét toàn bộ file sau khi ghi bằng `linter.py [số].md` / `linter.py --audit` (chỉ dùng `linter.py --text` để kiểm thử quy tắc hoặc mẫu đơn lẻ tại `translation-learner`, không gọi lẻ từng câu trước khi ghi file; chỉ mở đọc trực tiếp toàn bộ file này khi xảy ra trường hợp Fallback hoặc khi đúc rút tri thức tại kỹ năng `translation-learner`).

---

## 1. Bảng Bài Trừ Văn Dịch Máy (Translationese & AI-isms Blacklist - Bảng 1)

**Tuyệt đối** cấm cấu trúc rập khuôn ở các dòng cấm cứng. Dòng ghi **[Rà theo ngữ cảnh]** là cảnh báo để đối chiếu nguyên tác. Các cách dịch gợi ý phải phù hợp với nghĩa và giọng của câu.

| Từ gốc / Cấu trúc (JP) | Lối dịch AI sáo rỗng / Cấm dùng (❌) | Chuyển ngữ mộc mạc chuẩn (BẮT BUỘC ✅) | Lý do & Sắc thái cốt lõi |
|---|---|---|---|
| `...てみせる` / `...てたまらない` / `...なれるよ` | *cho xem, cho mà xem, chết đi được* | *...đấy, ...thật đấy, ...vậy, ...thật là phiền phức* | Đuôi câu "...cho xem / ...cho mà xem" và cụm nhấn mạnh "chết đi được" là lối dịch phóng đại sáo rỗng của AI, cấm tuyệt đối cả trong lời thoại trực tiếp (vd: "Ngại chết đi được" ➔ "Ngại thật đấy"). |
| `たち` / `ら` | Lạm dụng từ *"lũ"*: *lũ người đó, lũ trẻ, lũ ma vật...* | Dùng từ tự nhiên: *đám người đó, bọn trẻ, đám ma vật...* | Dịch máy rập khuôn `たち, ら` thành *"lũ"* gây sắc thái hằn học gượng gạo. |
| `いざという時` | *hữu sự, phòng khi hữu sự, lúc hữu sự* | *khi có biến, phòng khi có biến* | Từ *"hữu sự"* quá cổ kính, gây lạc quẻ với bối cảnh đời thường hiện đại. |
| `〜しようとする` | *toan làm (toan nói, toan bước)* | *định làm, tính làm, thử làm, chuẩn bị làm* | Từ *"toan"* tạo cảm giác sến súa, sách vở; cần ưu tiên khẩu ngữ linh hoạt. |
| `...だし` / `...もん` | Thêm đuôi làm điệu: *chứ bộ, lắm chứ bộ* | Ngữ khí vừa đủ: *...lắm đấy, ...thật đấy* | Cụm *"chứ bộ"* là cách nói làm điệu không cần thiết, làm mất vẻ tự nhiên. |
| `喜ぶ` / `浮かれる` | *sướng rơn, sướng rơn cả người, mũi phổng, mũi phổng cả lên* | *vui sướng, hãnh diện, mừng rỡ* | Cường điệu hóa cảm xúc nhân vật quá đà, làm sai lệch phong cách tác giả. |
| `っぽい` / `らしい` | Lạm dụng từ *"đúng chuẩn"*: *đúng chuẩn, đúng chuẩn thiếu nữ* | *đậm nét thiếu nữ, toát lên vẻ...* | Sáo ngữ máy móc, khiến văn phong bị cứng nhắc như tiêu chuẩn kỹ thuật. |
| `〜できない` / `見えない` / `分からない` / `ない` | *chẳng, chẳng thể, chẳng mấy, chẳng còn, chẳng đáng, chẳng thể nào, hoàn toàn chẳng thể nào* | *không, không thể, không mấy, không còn, không đáng, hoàn toàn không thể* | [Rà theo ngữ cảnh] Hạn chế lạm dụng từ "chẳng" trong trần thuật khách quan hoặc lời kể trung tính (ưu tiên dùng "không" cho văn phong đơn giản, mộc mạc đời thường); chỉ giữ "chẳng" khi ngữ cảnh lời thoại hoặc tự sự khẩu ngữ thật sự tự nhiên (vd: nhấn mạnh cảm xúc tương ứng câu JP). |
| `それに` / `しかも` / `また` | *vả lại* | *hơn nữa, ngoài ra, và, đồng thời* | "Vả lại" là cấu trúc văn học cũ, ít dùng trong cách nói hiện đại; thay bằng liên từ hiện đại, tự nhiên. |
| `会う` / `お目にかかる` | Dùng từ phong kiến: *diện kiến, diện kiến ai đó* | Từ đời thường: *gặp ai đó, gặp* | [Rà theo ngữ cảnh] Từ *"diện kiến"* mang sắc thái trang trọng/phong kiến, tránh dùng khi dịch `会う` trong giao tiếp đời thường hiện đại; được phép dùng trong câu niệm chú cổ (vd: `audience` / `拝謁`) hoặc ngữ cảnh nghi thức tương đương. |
| `ひれ伏す` / `倒れ込む` | Dùng từ Hán-Việt nặng nề: *phủ phục, phủ phục xuống đất* | *bò rạp ra đất, quỳ rạp xuống đất, quỳ rạp* | Giúp câu văn sống động, gần gũi và đúng sắc thái hành động hơn. |
| `世界` | *trên cõi đời này, cõi đời, cõi trần, chốn nhân gian* | *trên thế giới, trần thế* | Bản gốc `世界` chỉ là "thế giới"; tự ý thêm "cõi đời, cõi trần" làm văn bị cải lương, sến súa. |
| `落ちる` / `低下する` / `減る` | *sụt giảm thê thảm* | *giảm, giảm xuống, hạ xuống, giảm bớt (chỉ dùng 'giảm mạnh' nếu gốc có từ chỉ mức độ)* | AI có tật xấu thích phóng đại cảm xúc, làm mất đi tính chân thực của lời kể. |
| `わけだ` / `のも無理はない` | *Bảo sao mà chẳng muốn chặn cuộc gọi* | *Chặn là phải, hèn chi...* | Người thật ngắt câu dứt khoát; AI thường bôi chữ thành câu trần thuật lê thê. |
| `私の...` / `私の...` | Lặp từ sở hữu thừa: *Cha mẹ tôi, em gái tôi và bạn tôi* | *Cha mẹ, em gái và bạn tôi* | Tiếng Việt không lặp lại đại từ sở hữu ở mọi vế câu như tiếng Anh hay tiếng Nhật. |
| `どれほど` / `だとしても` | Dùng từ văn học cũ: *thật... biết bao, dẫu, âu cũng là* | *vô cùng..., dù, dù sao cũng là* | Tránh các liên từ, thán từ mang giọng văn thơ cũ kỹ, sến súa làm mất chất khẩu ngữ hiện đại. |
| `ピンチ` / `苦難` / `功績` | Phóng đại kịch tính: *nguy cấp, trong cơn nguy cấp, nỗi khổ ải, khổ ải, công trạng lớn lao, công trạng* | *theo phản xạ, những khó khăn, việc...* | AI hay tự vẽ thêm các cụm từ tăng kịch tính sáo rỗng làm sai lệch sự mộc mạc của nguyên tác. |
| `空前` | *vô tiền khoáng hậu* | *chưa từng có* | Tránh dùng thành ngữ Hán-Việt khoa trương, làm mất không khí Light Novel hiện đại. |
| `なぜ` / `あまりに` / `少しも` | *cớ sao, quá đỗi, mảy may* | *tại sao, quá / vô cùng, chút* | Cắt bỏ các từ làm điệu sáo rỗng khiến câu văn bị lê thê, mất vẻ tự nhiên. |
| `横取り` | *nẫng tay trên* | *cướp đi* | AI hay tự phóng tác thêm chuỗi động từ ghép làm dài dòng và lệch cảm xúc nguyên tác. |
| `雲泥の差` / `大違い` | *một trời một vực, khác nhau một trời một vực* | *khác nhau giữa một bên là... còn bên kia...* | AI hay dùng thành ngữ sáo rỗng; cần diễn đạt giản dị, trung thực với dung lượng câu chữ. |
| `玄関先` | *huyền quan* | *ở cửa, trước cửa, lối ra vào* | Tránh dùng từ Hán-Việt cổ kính gây lạc quẻ với bối cảnh nhà ở hiện đại. |
| `こわぁ` | *rợn cả tóc gáy, rợn tóc gáy* | *sợ thế...* | AI hay cường điệu hóa cảm xúc nhân vật; người thật dùng thán từ tinh gọn. |
| `ツバを飛ばし` | *phì phì, bắn nước bọt phì phì* | *vừa phun nước bọt vừa diễn thuyết* | AI lạm dụng từ tượng thanh tô vẽ; dùng cách diễn đạt gãy gọn, tự nhiên. |
| `すっかり` / `残らず` | *sạch sành sanh, lột sạch sành sanh* | *lột sạch rồi, hết sạch* | Cắt bỏ từ láy bôi vẽ làm câu văn lê thê; ưu tiên dứt khoát. |
| `これほど` | *đến nhường này, khôn tả* | *đến thế, rất khó tả* | Tránh các từ ngữ cải lương, ủy mị xa rời văn phong Light Novel đời thường hiện đại. |
| `不安` | *khôn nguôi* | *bất an, không dứt* | Tránh các từ ngữ cải lương, ủy mị khi diễn tả sự bất an đời thường. |
| `胸の内` / `胸の中` / `故郷` | *cõi lòng, nơi chốn thân thương* | *trong lòng, trái tim, chốn quen thuộc* | Tránh từ ngữ cải lương, sến súa khi chỉ tâm trạng hoặc quê nhà. |
| `外す` / `飲み込む` / `倒れる` | *cái rụp, nuốt ực, nuốt ực xuống, quỳ rạp bốn chân* | *nhanh chóng gỡ tung..., nuốt xuống, quỳ rạp ra đất* | AI có tật xấu vẽ thêm từ láy và tượng thanh làm câu văn lê thê, cường điệu hóa hành động. |
| `...だよね` / `かもしれない` | *mà lị, chứ lị, khéo lại* | *...mà, ...nhất, có khi...* | AI hay thêm từ làm điệu sến sẩm và cấu trúc suy đoán dài dòng làm mất vẻ tự nhiên. |
| `手本` / `衣装` | *thị phạm, xiêm y* | *xem thử, làm mẫu, quần áo* | Tránh dùng từ ngữ sách vở hay từ cổ phong kiến làm mất vẻ tự nhiên của Light Novel. |
| `厄介` | *truân chuyên* | *oái oăm, rắc rối, éo le* | "Truân chuyên" là từ văn học cũ chỉ số phận bi kịch, dùng cho tính chất/sở thích là sến súa và sai ngữ cảnh. |
| `二人` / `彼女` | *hai nàng, nàng ấy, nàng ta* | *hai cô, cô ấy, cô ta, người đó* | Tránh dùng đại từ mang phong vị cổ trang, tiểu thuyết cũ; ưu tiên dùng "hai cô", "cô ấy" cho tự nhiên, gần gũi. |
| `焼き尽くす` / `どうにもならない` | *ngã rạp như ngả rạ, lực bất tòng tâm* | *thiêu rụi liên tiếp, muốn làm cũng không được* | AI có tật tự ý chèn thêm thành ngữ khoa trương làm sai lệch sự mộc mạc của nguyên tác. |
| `大赤字` / `苦労した` | *sặc gạch, lỗ sặc gạch, trầy vi tróc vẩy* | *lỗ nặng, rất vất vả* | Tránh dùng từ lóng sến súa hoặc thành ngữ bôi vẽ làm câu văn bị cường điệu hóa quá mức. |
| `裏で` | *bức màn nhung, đằng sau bức màn nhung* | *trong bóng tối, đứng sau* | Bỏ cách ví von cải lương rập khuôn khi chỉ việc đứng sau hậu trường. |
| `体面` | *bôi tro trát trấu* | *còn gì là thể diện, mất mặt* | Bỏ thành ngữ hoa mỹ rập khuôn làm sai lệch sắc thái mộc mạc của nhân vật. |
| `複雑な心境` / `複雑な気持ち` | *ngổn ngang trăm mối* | *trở nên thật khó tả, tâm trạng phức tạp* | Bỏ thành ngữ cải lương rập khuôn khi diễn tả cảm xúc phức tạp. |
| `忙しい` | *tối mắt tối mũi, bận tối mắt tối mũi* | *bận, bận rộn* | AI thích dùng thành ngữ cũ hoặc từ phóng đại; người dịch dùng cách diễn đạt đời thường gãy gọn, đúng mực. |
| `かっこいい` | *bá cháy, ngầu bá cháy* | *ngầu thật* | AI thích dùng từ lóng phóng đại; người dịch dùng cách diễn đạt đời thường gãy gọn, đúng mực. |
| `感動` | *ấm lòng ghê* | *có chút rung động, cảm động* | AI thích dùng từ cảm thán phóng đại; người dịch dùng cách diễn đạt đời thường gãy gọn, đúng mực. |
| `クラス` | *thuộc phân lớp...* | *dài cỡ..., tầm...* | Dịch máy rập khuôn từ "class" làm câu văn bị cứng nhắc như hồ sơ kỹ thuật. |
| `かかるはずだった...` | *vốn ngỡ phải mất..., rốt cuộc chỉ vỏn vẹn...* | *tưởng rằng sẽ mất cả..., vậy mà chỉ mất đúng...* | Tránh lối hành văn bôi chữ dài dòng; người dịch ngắt câu dứt khoát, mộc mạc. |
| `心構え` | *sự chuẩn bị tâm lý* | *quyết tâm* | Tránh lối dịch từ điển khô cứng, danh từ hóa rườm rà. |
| `私たち` | *bọn mình / chúng mình (khi kể việc riêng)* | *chúng tôi, bọn tôi* | Tránh gây hiểu lầm bao hàm cả người đang lắng nghe đối thoại. |
| `連名で` / `代筆した` | *liên danh, chữ ký liên danh, chấp bút thay, chấp bút* | *chữ ký của toàn bộ..., thay mặt soạn...* | Tránh dùng từ Hán-Việt sách vở, hành chính cũ cho hành động đời thường. |
| `医師` / `院長` | *vị bác sĩ, vị viện trưởng* | *bác sĩ, viện trưởng* | Thói quen thêm tiền tố "vị" trịnh trọng hóa danh xưng nghề nghiệp vô lối, gây cảm giác xa cách, cứng đờ. |
| `至れり尽くせり` | *tận chân răng, tới tận chân răng, phục vụ tới tận chân răng* | *chăm sóc tận tình, phục vụ chu đáo* | Thành ngữ tự chế bôi vẽ phóng đại của AI; dùng từ ngữ đúng mực cho `至れり尽くせり`. |
| `すごい` / `大変` | *dã man, khỏe dã man, tiện lợi dã man, tự hào ghê gớm* | *rất, vô cùng, quá (hoặc lược bỏ phó từ phóng đại)* | Tật xấu tự bồi thêm các phó từ phóng đại khi câu gốc không có từ chỉ mức độ tương đương. |
| `〜ねぇ` / `しぶとい` | *gớm nhỉ, dai dẳng gớm nhỉ, mạnh miệng gớm nhỉ* | *lì lợm thật, cứng đầu quá, cứng đầu thế, cứng đầu quá đấy, mạnh miệng nhỉ* | Cấm cấu trúc nhấn mạnh đệm đuôi 'gớm nhỉ' gây cảm giác đay nghiến, kịch tính hóa giả tạo; tùy ngữ cảnh dùng cách diễn đạt đời thường gãy gọn (lì lợm thật, cứng đầu quá/thế/quá đấy). |
| `やばい` / `まずい` | *toang rồi, quả này toang, toang thật rồi, toang hẳn* | *nguy rồi, không xong rồi* | Lạm dụng từ lóng mạng sáo rỗng của AI; dùng từ đời thường tự nhiên, đúng mực. |
| `爆速で` | *tốc độ bàn thờ* | *trong chớp mắt, phóng như bay, cực nhanh* | Tiếng lóng mạng bỗ bã, không phù hợp văn phong Light Novel (dịch cho `爆速で`). |
| `あいたかったんだから` | *muốn chết luôn, nhớ muốn chết luôn* | *nhớ lắm, rất nhớ, muốn gặp lắm* | Khẩu ngữ phóng đại thái quá khi dịch thoại trẻ con nhõng nhẽo. |
| `血の気が引いた` | *mặt cắt không còn một giọt máu* | *máu trong người lạnh ngắt, tái mét mặt* | AI lạm dụng thành ngữ sáo rỗng; người thật dịch chân thực, đúng cảm giác giật mình. |
| `確かな血の繋がりが見えた` | *mối dây huyết thống không thể lẫn vào đâu được* | *mối liên hệ huyết thống, rõ ràng là máu mủ* | AI bôi chữ sáo rỗng đao to búa lớn khi dịch `確かな血の繋がりが見えた`. |
| `何事もなく` | *êm thấm, trong êm thấm* | *không để lại bất kỳ hậu quả nào, yên ổn, bình thường* | Tự chèn trạng từ cảm xúc tô vẽ khi gốc `何事もなく` chỉ là không xảy ra chuyện gì. |
| `脅威だ` | *khôn lường, mối đe dọa khôn lường* | *mối đe dọa lớn, rất nguy hiểm, khó lường* | Tính từ sáo rỗng đao to búa lớn của AI khi gốc `脅威だ` chỉ là "là mối đe dọa". |
| `極度の` / `非常に` | *tột độ, quẫn bách tột độ, cực độ* | *rất, đau đớn, quẫn bách (hoặc lược bỏ phó từ phóng đại)* | Tật xấu bồi từ "tột độ, cực độ" làm câu văn bị cường điệu hóa cảm xúc. |
| `脂汗を流し` | *ròng ròng, túa ra ròng ròng* | *chảy ròng ròng, toát mồ hôi, chảy mồ hôi hột* | Bôi vẽ từ láy/tính từ phóng đại hành vi nhân vật khi gốc `脂汗を流し` chỉ là toát mồ hôi hột. |
| `最悪` | *khôn cùng, tồi tệ khôn cùng* | *vô cùng tồi tệ, rất tệ, tồi tệ* | AI lạm dụng từ "khôn cùng" làm câu văn bị sến sẩm, cải lương hóa. |
| `ボロボロ泣いて` | *khóc như mưa* | *khóc nức nở, bật khóc, rơm rớm nước mắt* | Thành ngữ sáo rỗng phóng đại cảm xúc khi gốc `ボロボロ泣いて` chỉ là khóc nức nở / rơi nước mắt. |
| `誰も知らない` | *chẳng ai hay* | *không ai biết* | Từ ngữ văn học cũ, sến súa, làm điệu; cần dùng khẩu ngữ đời thường gãy gọn. |
| `音信不通` | *bặt vô âm tín, không tăm hơi và bặt vô âm tín, không tăm hơi* | *cắt đứt liên lạc, biến mất, không liên lạc được* | Bôi thành ngữ 4 chữ sáo rỗng khi gốc `音信不通` chỉ là cắt đứt liên lạc / mất liên lạc. |
| `特に` | *hơn bao giờ hết* | *đặc biệt, rất, vô cùng* | AI có thói quen tự thêm "hơn bao giờ hết" làm phóng đại mức độ khi gốc `特に` chỉ là "đặc biệt". |
| `やだ` | *hổng chịu, hổng chịu đâu* | *không chịu đâu, không chịu, không được* | Nhí nhảnh hóa, làm điệu giả trân khi dịch ngữ khí thoái lui trẻ con (`やだ`). |
| `負傷` | *tỷ lệ thương vong* | *tỷ lệ bị thương* | Dịch sai thuật ngữ cơ bản: `負傷` là bị thương, không bao gồm tử vong (`死亡`). |
| `揺れる` | *chao đảo, tầm nhìn chao đảo* | *rung lắc, chao đảo nhẹ, lắc lư* | Nâng cấp từ ngữ quá đà khi gốc chỉ là rung lắc, hoa mắt (`揺れる`). |
| `十全には視ていられない` | *nhìn thấu tỏ tường* | *nhìn bao quát, nắm bắt toàn bộ* | Bôi chữ sến súa cho `十全には視ていられない` (không thể nhìn bao quát). |
| `飽和` | *chạm ngưỡng quá tải* | *quá tải, chạm giới hạn* | Bồi từ sáo rỗng "chạm ngưỡng" khi gốc `飽和` chỉ là quá tải / bão hòa. |
| `恩恵` | *đặc ân, đặc ân từ kiệt tác* | *lợi ích, ưu thế, tác dụng* | Tránh dùng từ tôn giáo / thần thoại cho `恩恵` (lợi ích mang lại từ trang bị). |
| `修得する` / `学ぶ` | *lĩnh hội, lĩnh hội ma pháp* | *học được, nắm được, sử dụng được* | Học kỹ năng/ma pháp đời thường, không phải lĩnh hội đạo pháp tu tiên. |
| `特注品` | *kiệt tác đặt làm riêng* | *đồ đặt làm riêng, hàng đặt riêng* | Hàng custom-made công nghiệp/thủ công, không phải bảo vật truyền thuyết. |
| `天下一` | *số một thiên hạ, vô địch thiên hạ* | *số một thế giới, giỏi nhất thế giới, đỉnh nhất* | Tiếng Nhật hiện đại chỉ mức độ giỏi nhất thế giới, cấm dịch thành "thiên hạ". |
| `統治` | *ách thống trị* | *sự cai trị, quyền cai quản, cách quản lý* | Dùng từ khách quan trung tính, tránh từ cải lương mang âm hưởng phong kiến cũ. |
| `明け渡す` | *trao dâng, sẵn lòng dâng, dâng lên cho, dâng cho, đem dâng, dâng tặng, dâng nạp, dâng nộp, kính dâng, hiến dâng, xin dâng* | *trao lại, giao lại, nhường lại* | Trao giao quyền hành chính hoặc vật phẩm, không dùng lối cổ trang thần dân dâng phẩm vật cho vua. Phân biệt với nghĩa tự nhiên được phép như "nước đang dâng lên cao". |
| `非道な` / `残酷な` | *táng tận lương tâm* | *quá tàn nhẫn* | Nói trực diện mức độ tàn nhẫn, tránh thành ngữ hoa mỹ. |
| `苦難` | *khổ ải, nỗi khổ ải* | *những khó khăn, gian nan* | Tránh từ tôn giáo sến súa cho sự vất vả đời thường. |
| `功績` | *công trạng lớn lao, công trạng* | *thành tích, kết quả, đóng góp* | Tránh từ xưng tụng phong kiến. |
| `副官` | *viên phó* | *phụ tá* | Tránh lối dùng từ gượng gạo mang sắc thái quân sự cũ; dùng "phụ tá" tự nhiên và phù hợp với chức năng hành chính hiện đại. |
| `急かす` | *giục giã* | *thúc giục* | "Giục giã" mang âm điệu thúc hối cũ kỹ; "thúc giục" tự nhiên và đời thường hơn. |
| `胸がチクチク痛む` | *day dứt trong nỗi đau nhói lồng ngực* | *trong lòng nhói lên đau đớn, thấy nhói lòng* | Cảm xúc nhói lòng mộc mạc, cấm bôi vẽ dài dòng sến súa. |
| `血の気が引く` | *mặt mày cắt không còn giọt máu* | *tái mặt, mặt cắt không còn hạt máu, mặt tái mét* | Phản ứng sợ hãi tái mét, tránh dùng thành ngữ phóng tác hoa mỹ lê thê. |
| `一網打尽` | *tóm gọn trong một mẻ lưới* | *quét sạch, bắt gọn một mẻ, tóm gọn* | Ngữ cảnh trấn áp/truy quét tội phạm, dùng từ trực diện gãy gọn. |
| `盾に` | *làm bia đỡ đạn* | *làm lá chắn, che chắn* | Gốc chỉ là lá chắn (`盾`), không phóng tác thành bia đỡ đạn. |
| `こんがらがって` | *rối như tơ vò* | *rối tung, rối bời* | Cảm xúc rối bời mộc mạc, tránh lạm dụng thành ngữ 4 chữ sáo rỗng. |
| `ブチ込まれた` | *tống thẳng vào* | *ném thẳng vào tay họ, đưa thẳng vào* | Diễn đạt sinh động, đúng khẩu ngữ đời thường thay cho từ thô cứng. |
| `困った / 窮地に陥る` | *lâm vào thế bí* | *gặp khó khăn, rơi vào thế khó* | Tránh ẩn dụ sáo rỗng, dùng trực tiếp nghĩa đen rõ ràng. |
| `胸が熱くなる` | *phấn chấn trong lòng* | *thấy phấn khích rồi, thấy hào hứng* | Bỏ cụm "trong lòng" dư thừa ở câu cảm thán ngắn. |
| `...ことが可能になる` / `...することができる` | *thực hiện việc* | *có thể [động từ trực tiếp]* | Dịch máy rập khuôn cấu trúc danh từ hóa ("thực hiện việc kiểm soát..."); dùng thẳng động từ ("có thể mô phỏng..."). |
| `相手にしない` | *không coi là đối tượng* | *không có hứng thú với, không thèm chấp* | Dịch từng chữ cụm `相手にしない` rất đơ cứng; dùng khẩu ngữ đời thường tương ứng. |
| `健やか` / `元気で健やか` | *vui khỏe, mạnh giỏi* | *khỏe mạnh, bình an* | Cụm "vui khỏe, mạnh giỏi" mang âm hưởng khẩu hiệu trẻ em, không hợp lời chúc tự nhiên. |
| `...けど` / `...よ` / `...ね` | *lắm đấy nhé, đấy nhé* | *...đấy, ...nhỉ, ...thật* | Cụm *"lắm đấy nhé / đấy nhé"* là đuôi đệm nâng tầm cảm xúc không cần thiết của AI; giữ ngữ khí vừa đủ hoặc lược bỏ. |
| `快諾する` / `すぐ〜する` / `〜てすぐ分かる` | *đồng ý ngay, thực hiện ngay, thấy rõ ngay, hiểu ra ngay, nhìn thấy ngay, nhận ra ngay, biến mất ngay* | *vui vẻ nhận lời, lập tức thực hiện, có thể nhận thấy ngay lập tức, nhận thấy ngay lập tức, nhận thấy dễ dàng, lập tức hiểu ra, lập tức nhìn thấy, lập tức nhận ra, nhận ra dễ dàng, lập tức đồng ý, đồng ý dễ dàng, giải thích dễ dàng, lập tức biến mất* | [Rà theo ngữ cảnh] Cấu trúc `... ngay` sau động từ/tính từ (như "biến mất ngay", "thấy rõ ngay", "tôi hiểu ra ngay", "nhìn thấy ngay", "nhận ra ngay", "đồng ý ngay", "thực hiện ngay") cần đối chiếu thời điểm và giọng của câu JP. Giữ cách nói tự nhiên nếu nguyên tác có nghĩa tức thì. Khi câu Việt gượng hoặc có từ bồi, cân nhắc "lập tức ..." (như "lập tức biến mất"), "có thể ... ngay lập tức", hoặc dùng "dễ dàng" (cách diễn đạt khác, sử dụng tùy trường hợp nếu bản gốc có từ tương đương hoặc cách dùng này tự nhiên hơn). Lưu ý phân biệt với cách dùng "ngay" tự nhiên trong tiếng Việt (như "biết ngay mà", "chạy ngay đi", "ngay lập tức", "ngay cả", "ngay khi", "ngay từ", "ngay tại"...). |
| `綺麗さっぱり` / `消え去る` / `〜切る` | *biến mất sạch, mất sạch, tan biến sạch* | *hoàn toàn biến mất, mất hoàn toàn, tan biến hoàn toàn* | [Rà theo ngữ cảnh] Hạn chế dùng cấu trúc `... sạch` sau động từ (như "biến mất sạch", "mất sạch", "tan biến sạch") trong trần thuật khách quan vì dễ tạo cảm giác văn nói hoặc cường điệu hóa. Đối chiếu với nguyên tác: ưu tiên thay bằng "hoàn toàn ..." (ví dụ "hoàn toàn biến mất") hoặc "... hoàn toàn", chỉ giữ khi ngữ cảnh thực sự mang nghĩa dọn/rửa vật lý hoặc hội thoại phù hợp (cho phép các từ thông dụng như "xóa sạch", "quên sạch", "hết sạch"). |
| `文字通り` | *đúng nghĩa đen* | *(lược bỏ hoặc diễn đạt tự nhiên theo ngữ cảnh)* | [Rà theo ngữ cảnh] Cụm "đúng nghĩa đen" thường không cần thiết, làm câu văn bị nặng nề kiểu dịch máy; có thể lược bỏ hoặc diễn đạt lại nếu ngữ cảnh đã rõ (ví dụ "phun lửa đúng nghĩa đen về phía kẻ xâm nhập" → "phun lửa về phía kẻ xâm nhập"). |
| `〜できない` / `〜が及ばない` / `〜られない` | *không nhúc nhích nổi, không hiểu nổi, không chịu nổi, không làm nổi, không giữ nổi* | *không thể nhúc nhích, không thể hiểu được, không thể chịu được, không thể làm được, không thể giữ được* | [Rà theo ngữ cảnh] Cấu trúc `... nổi` (như "không nhúc nhích nổi", "không hiểu nổi", "không làm nổi") mang tính cảm thán và thể hiện cảm xúc bức xúc/gắng gượng. Hạn chế dùng trong trần thuật khách quan khi nguyên tác trung tính; ưu tiên thay bằng "không thể ..." (như "không thể nhúc nhích") hoặc "... không được" tùy ngữ cảnh. |
| `〜だったというが` / `〜という` | *lắm* | *là những sự kiện..., được cho là..., có vẻ... (lược bỏ từ cảm thán)* | [Rà theo ngữ cảnh] Tránh tự đệm "lắm" vào câu trần thuật khách quan hoặc lời thoại trung tính; chỉ giữ khi nguyên tác thực sự có từ chỉ mức độ/cảm thán tương ứng (`とても`, `すごく`, `かなり`, `よっぽど`, `よく`, `あんまり`/`あまり`...). Nếu dư thừa, lược bỏ hoặc chuyển sang cách diễn đạt trung tính. |
| `網羅する` / `〜を網羅し` / `〜切る` / `丸ごと` / `かまされ` | *nhận trọn, hứng trọn, nuốt trọn, dành trọn, ôm trọn, nắm trọn, hiểu trọn, mất trọn, hút trọn* | *hứng chịu, nuốt hết, dành cả..., ôm hết, nắm vững, hiểu rõ, mất cả..., cướp đi (tùy ngữ cảnh)* | [Rà theo ngữ cảnh] Cấu trúc `... trọn` sau động từ (như "nhận trọn", "nuốt trọn", "dành trọn", "ôm trọn", "nắm trọn"...) khá thô và dễ tạo cảm giác cường điệu; tùy ngữ cảnh nên dịch thoát ý tự nhiên theo `expression-guide.md` Mục 3.4. Phân biệt với từ ghép tự nhiên như "trọn vẹn". |
| `ゴタゴタ` | *những bộn bề, bộn bề* | *hàng loạt vấn đề, những rắc rối* | Tránh dùng từ mang sắc thái cảm xúc/tâm trạng ("những bộn bề") trong đoạn tường thuật công việc hành chính, tái thiết; giữ giọng khách quan với "hàng loạt vấn đề". |
| `〜した（名詞）` / `〜ていた（名詞）` | *vốn đã, vốn* | *, nơi đã..., người đã..., thứ đã... (ngắt nhịp và dùng từ quy chiếu)* | [Rà theo ngữ cảnh] Hạn chế chêm "vốn" làm từ nối định ngữ hoặc lạm dụng "vốn dĩ" trong trần thuật/lời thoại; chỉ giữ khi nguyên tác thực sự có căn cứ nghĩa tương đương (`元々`, `そもそも`, `本来`, `元来`, `元が`). Khi bỏ, ngắt nhịp bằng dấu phẩy hoặc dùng từ quy chiếu phù hợp. |
| `〜以外が〜とすると` | *cứ ai, cứ* | *bất kỳ ai, bất kì ai, nếu, mỗi khi (hoặc lược bỏ)* | [Rà theo ngữ cảnh] Hạn chế dùng từ nhấn mạnh khẩu ngữ "cứ" (nhất là trong câu trần thuật, mô tả cơ chế/điều kiện — ưu tiên "bất kỳ ai...", "nếu...", "mỗi khi..." hoặc lược bỏ). Có thể sử dụng trong lời thoại hoặc tự sự khẩu ngữ khi thật sự tự nhiên nhưng không khuyến khích lạm dụng. |
| `〜という` / `〜そうだ` | *nghe kể rằng* | *nghe nói* | Cụm "nghe kể rằng" mang sắc thái sách vở/kể chuyện cũ; dùng "nghe nói" tự nhiên, gọn gàng hơn cho câu tường thuật gián tiếp. |
| `平気で` / `涼しい顔で` | *tỉnh bơ* | *thản nhiên, bình thản, sẵn sàng (làm mà không ngần ngại)* | Tránh dùng khẩu ngữ bỗ bã "tỉnh bơ" để dịch `平気で` / `涼しい顔で`; tùy ngữ cảnh chọn "thản nhiên", "bình thản" hoặc đặt "sẵn sàng" trước động từ khi mang nghĩa không ngần ngại làm việc sai/nguy hiểm (vd: `平気で信号無視する` → "vẫn sẵn sàng vượt đèn đỏ"). |
| `」とか言われ` / `」と言われ` / `」って感じ` / `」みたいな` | `... kiểu "<câu thoại / trích dẫn được nhắc đến>"` | *nếu có người nói với tôi rằng "...", như "...", được "..." (diễn đạt tự nhiên theo ngữ cảnh)* | [Rà theo ngữ cảnh] Tránh lối dẫn lời thoại/trích dẫn máy móc `... kiểu "..."`; chỉ áp dụng khi có câu thoại/trích dẫn đặt trong ngoặc ngay sau "kiểu", bỏ "kiểu" và diễn đạt tự nhiên theo `expression-guide.md` Mục 3.5. |

---

## 2. Bảng Bài Trừ Phong Cách Tiên Hiệp, Kiếm Hiệp & Cổ Trang (Anti-Xianxia & Anti-Wuxia Blacklist - Bảng 2)

Vì đây là tiểu thuyết Light Novel bối cảnh Nhật Bản hiện đại / hậu tận thế, **tuyệt đối không sử dụng** từ ngữ mang phong vị truyện mạng Trung Quốc hay từ cổ trang:

| Từ gốc / Cấu trúc (JP) | Từ ngữ kiếm hiệp / Cổ trang (CẤM ❌) | Khẩu ngữ đời thường hiện đại (BẮT BUỘC ✅) | Lý do & Sắc thái cốt lõi |
|---|---|---|---|
| `あいつ` / `やつ` / `小僧` / `坊主` | *gia hỏa, tiểu tử* | *tên đó, kẻ đó, thằng nhóc, cậu nhóc* | Đây là Light Novel hiện đại, cấm dùng đại từ xưng hô trong phim chưởng Trung Quốc. |
| `仲間` / `ギルドマスター` / `弟子` | *đạo hữu, chưởng môn, đệ tử* | *bạn đồng hành, hội trưởng, học trò* | Bối cảnh ma pháp/thám hiểm hiện đại, không dùng chức vị môn phái tu chân. |
| `魔物` / `魔獣` | *yêu thú* | *ma vật, quái vật, dã thú* | Quy chuẩn dự án là ma vật/quái vật, cấm dùng "yêu thú" phong cách truyện tiên hiệp. |
| `父` / `母` | *phụ thân, mẫu hậu* | *cha, mẹ* | Gia đình thời hiện đại gọi cha mẹ mộc mạc, cấm dùng cách gọi quý tộc phong kiến Trung Hoa. |
| `〜と言って` / `言い終えると` | *nói đoạn* | *vừa nói... vừa... / nói rồi / vừa dứt lời* | "Nói đoạn" là văn phong kể chuyện tuồng tích / diễn nghĩa cổ xưa, rất lạc quẻ. |
| `補佐` / `手伝う` | *phò tá* | *hỗ trợ, giúp đỡ, trợ giúp* | Hỗ trợ công việc đời thường, không phải cận thần phò tá quân vương. |
| `幼馴染` (Osananajimi) | *thanh mai trúc mã* | *bạn thuở nhỏ, bạn từ bé* | Thuật ngữ quen thuộc của anime/manga, người Việt đời thường chỉ nói "bạn thuở nhỏ". |
| `仁義` | *đạo nghĩa giang hồ* | *đạo nghĩa* | Nguyên tác chỉ có chữ "đạo nghĩa" (nguyên tắc đạo đức), cấm tự thêm chữ "giang hồ" kiếm hiệp. |
| `山奥` / `人里離れた` | *thâm sơn cùng cốc* | *giữa núi non hẻo lánh, giữa núi rừng* | Diễn đạt trung thực địa hình rừng núi, tránh thành ngữ sáo rỗng. |
| `左右` | *tả hữu* | *trái phải, hai bên* | Dùng từ thuần Việt chỉ phương hướng tự nhiên. |
| `深い` / `耐寒` / `余り` | *thâm sâu, kháng hàn, dôi dư* | *sâu sắc, kháng lạnh, dư ra* | Dùng từ thuần Việt đời thường thay vì từ Hán-Việt nặng nề. |
| `書斎` / `幼い頃` | *thư phòng, thuở ấu thơ* | *phòng làm việc, lúc còn nhỏ* | Bối cảnh hiện đại dùng phòng làm việc, lúc nhỏ. |
| `狡猾` / `沈む月` | *giảo hoạt, trăng tà* | *gian xảo, trăng lặn* | Tránh từ văn học cổ trang cho hiện tượng tự nhiên và tính cách. |
| `〜と` / `〜たら` | *hễ* | *nếu, khi, đến lúc* | Chọn theo quan hệ trong câu. Ví dụ `雨が降ったら` → “nếu trời mưa”, `時間になったら` → “đến giờ thì…”. Không khuyến khích dùng “cứ”. |
| `怪しい` / `不審` | *khả nghi* | *đáng ngờ* | "Đáng ngờ" thuần Việt, tự nhiên hơn "khả nghi". |
| `アジト` / `拠点` / `聖域` | *sào huyệt, thánh vực* | *căn cứ, thánh địa* | Căn cứ quân sự/ma pháp, không phải sào huyệt yêu ma. |
| `一流` / `トップクラス` | *nhất đẳng, thuộc hàng nhất đẳng* | *rất lớn, xuất sắc, thuộc hàng đầu* | Tránh dùng từ phân hạng phong kiến Trung Hoa. |
| `田舎` / `農村` | *thôn dã* | *thôn quê, đồng quê* | Dùng từ thuần Việt mộc mạc chỉ nông thôn. |
| `逆鱗` (Gekirin) | *vảy ngược, nghịch lân, chạm vào vảy ngược* | *chọc giận, đụng tới giới hạn* | Nói thẳng cảm xúc tức giận, không dùng thành ngữ rồng Trung Hoa. |
| `苦労を重ねる` | *nằm gai nếm mật* | *thắt lưng buộc bụng, chịu đựng gian khổ* | Tránh điển tích Chiến Quốc Trung Hoa cho sự vất vả đời thường. |
| `修羅場` / `混乱` | *gió tanh mưa máu* | *cảnh hỗn loạn, vụ hỗn loạn, hỗn loạn* | Cấm từ phóng đại chiến trường kiếm hiệp. |
| `非道な` / `残酷な` | *táng tận lương tâm* | *quá tàn nhẫn* | Nói trực diện mức độ tàn nhẫn, tránh thành ngữ hoa mỹ. |
| `俺とあいつら` / `世界` | *ta - các ngươi, cõi đời, thế gian* | *anh đây - mấy đứa/mấy nhóc, thế giới* | Xưng hô giới trẻ hiện đại, cấm khẩu khí cao ngạo tu tiên. |
| `国全体` / `世界全体` | *toàn cõi* | *khắp cả nước, khắp thế giới* | Cấm từ ngữ xưng tụng thiên hạ phong kiến. |
| `名声` | *vang danh thiên hạ* | *làm rạng danh tên tuổi, nổi tiếng* | Cấm từ ngữ xưng tụng thiên hạ phong kiến. |
| `殿` | *xưng ngài* | *gọi ông / bác / tên* | Cấm lối xưng tụng phong kiến. |
| `結婚の約束` / `舞台` | *chuyện trăm năm, hẹn ước chuyện trăm năm, vũ đài* | *hẹn ước kết hôn, hứa cưới, võ đài / sàn đấu* | Hẹn ước hôn nhân hiện đại, tránh từ cải lương sến súa. |
| `至宝` / `宝物` | *chí bảo* | *bảo vật, đồ quý* | Đồ quý giá đời thường, không phải chí bảo tu chân. |
| `逸品` / `見事な` | *nhất phẩm* | *tác phẩm ra trò, đồ thượng hạng, tác phẩm xuất sắc* | Tránh từ phẩm cấp đan dược tu tiên. |
| `大国` / `強国` | *đại quốc* | *cường quốc, nước lớn* | Dùng từ địa chính trị hiện đại (cường quốc). |
| `永眠` / `死ぬ` | *ngàn thu, ngủ luôn ngàn thu* | *ngủ mãi luôn, chết đi* | Tránh cách nói hoa mỹ văn bia tang lễ. |
| `本拠地` / `併合` | *đại bản doanh, thôn tính* | *căn cứ, trụ sở, sáp nhập, chiếm đóng* | Từ ngữ tổ chức hiện đại. |
| `修得` / `学ぶ` | *lĩnh hội, lĩnh hội ma pháp* | *học được, nắm được, sử dụng được* | Học kỹ năng/phép thuật đời thường, không phải lĩnh hội đạo pháp tu tiên. |
| `統治` | *ách thống trị* | *sự cai trị, quyền cai quản* | Từ ngữ hành chính khách quan, không dùng từ cải lương phong kiến. |
| `明け渡す` | *trao dâng, sẵn lòng dâng, dâng lên cho, dâng cho, đem dâng, dâng tặng, dâng nạp, dâng nộp, kính dâng, hiến dâng, xin dâng* | *trao lại, giao lại, nhường lại* | Bàn giao quyền hạn hoặc vật phẩm, không dùng lối thần tử dâng nạp cho vua chúa. Phân biệt với nghĩa tự nhiên được phép như "nước đang dâng lên cao". |
| `天下` / `天下一` | *thiên hạ, số một thiên hạ* | *thế giới, số một thế giới, hàng đầu* | Tiếng Nhật hiện đại chỉ mức độ giỏi nhất thế giới, cấm dịch thành "thiên hạ". |
| `特注品` | *kiệt tác đặt làm riêng* | *món đồ đặt làm riêng* | Hàng custom-made công nghiệp/thủ công, không phải bảo vật truyền thuyết. |
| `異変` / `異常` | *dị tượng* | *biến dị kỳ lạ, hiện tượng khác thường, sự bất thường* | Hiện tượng bất thường, tránh từ ngữ huyền huyễn. |
| `様` / `魔女様` | *đại nhân, Phù Thủy đại nhân* | *-sama, Phù Thủy-sama* | Tuân thủ Mục 9 style-guide.md: Giữ nguyên hậu tố kính ngữ tiếng Nhật -sama, cấm dịch thành "đại nhân" phong cách phim cổ trang Trung Quốc. |
| `護衛` | *hộ vệ* | *bảo vệ, đi theo bảo vệ* | Trong hội thoại đời thường hiện đại, dùng "bảo vệ" mộc mạc thay vì từ Hán-Việt "hộ vệ" mang sắc thái cổ trang. |
| `要人` | *nhân vật yếu nhân* | *nhân vật quan trọng* | Dùng từ phổ thông "nhân vật quan trọng" thay cho cách dịch Hán-Việt lặp chữ "nhân vật yếu nhân". |
| `幼体` | *ấu thể* | *con non* | Dùng từ thuần Việt "con non" thay vì từ Hán-Việt không thông dụng "ấu thể". |
| `大富豪` | *đại phú hào* | *tỷ phú* | Dùng từ phổ thông hiện đại "tỷ phú" thay cho từ Hán-Việt mang sắc thái cũ "đại phú hào". |
| `開祖` / `始祖` | *vị tổ khai lập, vị thủy tổ* | *người sáng lập* | Dùng từ phổ thông hiện đại "người sáng lập" thay cho cách dịch Hán-Việt mang sắc thái cổ trang "vị tổ khai lập", "vị thủy tổ". |

---

## 3. Bảng Chuẩn Hóa Chống Nâng Cấp Động Từ & Tính Từ (Plain Verb & Adjective Normalization Table - Bảng 3)

> [!CAUTION]
> **CẤM NÂNG CẤP TỪ VỰNG (NO VOCABULARY ESCALATION):**
> Tác giả Light Novel sử dụng từ vựng tiếng Nhật đời thường, mộc mạc và trực diện. AI tuyệt đối **không được tự ý "nâng cấp"** các động từ, tính từ đơn giản thành từ Hán-Việt bóng bẩy, kiếm hiệp hoặc phóng đại mức độ.

| Từ gốc / Cấu trúc (JP) | AI thường tự nâng cấp (CẤM ❌) | Dịch mộc mạc chuẩn (BẮT BUỘC ✅) | Lý do & Sắc thái cốt lõi |
|---|---|---|---|
| `修得する` / `学ぶ` | *lĩnh hội, lĩnh hội ma pháp* | **học được, nắm được, sử dụng được** | Học được kỹ năng/ma pháp đời thường, không phải lĩnh hội đạo pháp. |
| `特注品` | *kiệt tác đặt làm riêng* | **đồ đặt làm riêng, hàng đặt riêng** | Là hàng custom-made công nghiệp/thủ công, không phải bảo vật truyền thuyết. |
| `特注品` (ngữ cảnh đồ thủ công) | *kiệt tác* | **đồ đặt làm riêng, hàng đặt riêng** | [Rà theo ngữ cảnh] Cấm dùng "kiệt tác" khi gốc là `特注品` (hàng đặt làm riêng); giữ bình thường nếu gốc chỉ tác phẩm nghệ thuật/văn học kinh điển (`名作`, `傑作`, `超名作`). |
| `天下一` | *số một thiên hạ, vô địch thiên hạ* | **số một thế giới, giỏi nhất thế giới, đỉnh nhất** | Tiếng Nhật hiện đại chỉ mức độ giỏi nhất thế giới, cấm dịch thành "thiên hạ". |
| `恩恵` (từ trang bị) | *đặc ân, đặc ân từ kiệt tác* | **lợi ích, ưu thế, công dụng, tác dụng** | Trang bị mang lại lợi ích thực tế cho người dùng, không phải ban phát đặc ân tôn giáo. |
| `特に` | *hơn bao giờ hết* | **đặc biệt, rất, vô cùng** | Gốc chỉ là trạng từ chỉ mức độ "đặc biệt", không có so sánh tuyệt đối với quá khứ. |
| `統治` | *ách thống trị* | **sự cai trị, quyền cai quản, cách quản lý** | Dùng từ khách quan trung tính, tránh từ cải lương mang âm hưởng phong kiến cũ. |
| `明け渡す` | *trao dâng, sẵn lòng dâng, dâng lên cho, dâng cho, đem dâng, dâng tặng, dâng nạp, dâng nộp, kính dâng, hiến dâng, xin dâng* | **trao lại, giao lại, nhường lại** | Trao giao quyền hành chính hoặc vật phẩm, tránh nâng cấp cổ trang. Phân biệt với nghĩa tự nhiên được phép như "nước đang dâng lên cao". |
| `負傷率` | *tỷ lệ thương vong* | **tỷ lệ bị thương** | `負傷` là bị thương; `死傷` hay `死` mới là chết/thương vong. Cấm phóng đại chết chóc. |
| `揺れる` | *chao đảo, tầm nhìn chao đảo* | **rung lắc, đảo lộn, hoa mắt** | Gốc chỉ thị giác bị rung lắc cơ học do choáng váng. |
| `気の抜けた息` | *hơi thở dài thườn thượt* | **thở hắt ra một hơi yếu ớt, thở hắt ra** | Hơi thở yếu ớt khi kiệt sức ngất xỉu, không phải thở dài ngao ngán. |
| `ボロボロ泣いて` | *khóc như mưa* | **khóc nức nở, bật khóc, rơi nước mắt** | Khóc không kìm được nước mắt, tránh dùng thành ngữ phóng đại sáo rỗng. |
| `何事もなく` | *trong êm thấm* | **mà không để lại hậu quả nào, yên ổn, bình thường** | Diễn đạt trung thực việc không có chuyện gì xảy ra, tránh từ tô vẽ cảm xúc. |
| `音信不通` | *không tăm hơi và bặt vô âm tín* | **biến mất và cắt đứt liên lạc, mất liên lạc** | Nói thẳng sự việc mất liên lạc, cấm bôi thành ngữ 4 chữ kiếm hiệp/văn học. |
| `十全には視ていられない` | *nhìn thấu tỏ tường* | **nhìn bao quát, nắm bắt toàn bộ** | Khả năng bao quát vấn đề, tránh dùng từ ghép hoa mỹ cổ trang. |
| `飽和する` | *chạm ngưỡng quá tải* | **quá tải, chạm tới giới hạn** | Dùng từ ngữ đơn giản, gãy gọn, không bồi thêm từ đệm "chạm ngưỡng". |
| `降伏勧告に応じ` | *đáp ứng lời kêu gọi đầu hàng* | **chấp nhận đầu hàng, chịu đầu hàng** | Động từ phản ứng hành chính/quân sự gọn gàng, tránh từ ngữ hành chính rườm rà. |
| `ぽけーっと` | *ngơ ngơ ngác ngác* | **lơ đãng, ngây người, thẫn thờ** | Trạng thái mất tập trung mộc mạc, không dùng từ láy khẩu ngữ cường điệu. |
| `部下` | *thuộc cấp* | **thuộc hạ, tay chân, cấp dưới** | Dùng từ đời thường tương ứng ngữ cảnh tổ chức/băng nhóm, tránh từ Hán-Việt hành chính khô cứng. |
| `疑似的` | *giả lập* | **mô phỏng** | Trong ngữ cảnh nghiên cứu/ma pháp, dùng "mô phỏng" chuẩn xác và tự nhiên hơn "giả lập" (vốn thiên về phần mềm IT). |

