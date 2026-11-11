# Cẩm Nang Tra Cứu Quy Tắc Biên Tập Chuẩn Dịch Giả (Anti-AI Quick Guide)

> [!TIP]
> **Sổ tay tra cứu nhanh:** File này là công cụ tra cứu tức thì tại Pha 3 để quét sạch từ cấm, bẫy Translationese và điều tiết nhịp điệu câu văn. Mục đích tham khảo là **cố gắng tinh gọn bản dịch sao cho khớp với bản gốc nhất** khi cách diễn đạt trong bản gốc không phù hợp hoặc tiếng Việt có cách diễn đạt đơn giản, tối ưu hơn; **tuyệt đối không** dùng để tô vẽ làm câu văn trở nên quá khác so với bản gốc. Đối chiếu mẫu tham khảo thêm tại `.agents/references/human-samples.md`.

---

## 1. Bảng Bài Trừ Văn Dịch Máy (Translationese & AI-isms Blacklist)

**Tuyệt đối** cấm sử dụng các cấu trúc rập khuôn bên cột trái, bắt buộc chuyển hóa sang lối hành văn tự nhiên bên cột phải:

| Cấu trúc sáo rỗng của AI (CẤM DÙNG) | Chuyển ngữ tự nhiên của người dịch (ƯU TIÊN) | Phân tích lỗi & Lý do cấm |
|---|---|---|
| *cho mà xem, chết đi được* | *...đấy, ...thật là phiền phức* | Cụm từ nhấn mạnh sáo rỗng của dịch máy, làm giảm giá trị văn bản. |
| Ngắt dấu phẩy vụn vặt trước liên từ (*"A, mà B"*, *"A, nên B"*) | Bỏ dấu phẩy thừa: *"A mà B"*, *"A nên B"* | Dấu phẩy vụn vặt làm khựng mạch đọc; liên từ đã đủ kết nối hai vế. |
| Lạm dụng từ *"lũ"* khi chỉ nhóm (*lũ người đó, lũ trẻ, lũ ma vật...*) | Dùng từ tự nhiên: *đám người đó, bọn trẻ, đám ma vật...* | Dịch máy rập khuôn `たち, ら` thành *"lũ"* gây sắc thái hằn học gượng gạo. |
| Dịch `いざという時` thành từ Hán-Việt cổ: *hữu sự, phòng khi hữu sự, lúc hữu sự* | Khẩu ngữ đời thường hiện đại: *khi có biến, phòng khi có biến* | Từ *"hữu sự"* quá cổ kính, gây lạc quẻ với bối cảnh đời thường hiện đại. |
| Dùng từ văn học cũ cho `〜しようとする`: *toan làm (toan nói, toan bước)* | Ngôn ngữ đời thường: *định làm, tính làm, thử làm, chuẩn bị làm* | Từ *"toan"* tạo cảm giác sến súa, sách vở; cần ưu tiên khẩu ngữ linh hoạt. |
| Thêm thắt đuôi cảm thán tô vẽ quá đà: *chứ bộ, lắm chứ bộ* | Ngữ khí vừa đủ: *...lắm đấy, ...thật đấy* | Cụm *"chứ bộ"* là cách nói làm điệu không cần thiết, làm mất vẻ tự nhiên. |
| Thêm từ cảm xúc phóng đại: *sướng rơn, sướng rơn cả người, mũi phổng, mũi phổng cả lên* | Đúng mực, gãy gọn: *vui sướng, hãnh diện* | Cường điệu hóa cảm xúc nhân vật quá đà, làm sai lệch phong cách tác giả. |
| Lạm dụng từ *"đúng chuẩn"* khi dịch `っぽい / らしい`: *đúng chuẩn, đúng chuẩn thiếu nữ* | Tự nhiên, giàu sức gợi: *đậm nét thiếu nữ, toát lên vẻ...* | Sáo ngữ máy móc, khiến văn phong bị cứng nhắc như tiêu chuẩn kỹ thuật. |
| Lạm dụng cụm cảm thán lê thê: *chẳng thể nào, hoàn toàn chẳng thể nào* | Phủ định dứt khoát: *không thể, hoàn toàn không thể* | AI hay lạm dụng "chẳng thể nào" làm câu văn bị sến, lê thê và ủy mị. |
| Dùng từ cổ trang / phong kiến trong đối thoại: *diện kiến, diện kiến ai đó* | Từ đời thường: *gặp ai đó, gặp* | Từ *"diện kiến"* chỉ dùng cho vua chúa, kệch cỡm trong Light Novel hiện đại. |
| Dùng từ Hán-Việt nặng nề: *phủ phục, phủ phục xuống đất* | Từ thuần Việt hình tượng: *bò rạp ra đất, quỳ rạp xuống đất, quỳ rạp* | Giúp câu văn sống động, gần gũi và đúng sắc thái hành động hơn. |
| Thêm thắt từ ngữ cải lương: *trên cõi đời này, cõi đời, cõi trần, chốn nhân gian* | Chuẩn xác, mộc mạc: *trên thế giới, trần thế* | Bản gốc `世界` chỉ là "thế giới"; tự ý thêm "cõi đời, cõi trần, chốn nhân gian" làm văn bị cải lương, sến súa. |
| Cường điệu hóa trạng thái: *thê thảm, sụt giảm thê thảm* | Chừng mực, khách quan: *thấp hơn hẳn, giảm sút đáng kể, nặng nề* | AI có tật xấu thích phóng đại cảm xúc, làm mất đi tính chân thực của lời kể. |
| Kết thúc câu lải nhải: *Bảo sao mà chẳng muốn chặn cuộc gọi* | Khẩu ngữ đanh thép: *Chặn là phải.* | Người thật ngắt câu dứt khoát; AI thường bôi chữ thành câu trần thuật lê thê. |
| Lặp từ sở hữu thừa: *Cha mẹ tôi, em gái tôi và bạn tôi* | Tinh gọn: *Cha mẹ, em gái và bạn tôi* | Tiếng Việt không lặp lại đại từ sở hữu ở mọi vế câu như tiếng Anh hay tiếng Nhật. |
| Dùng từ văn học cũ / sến súa: *thật... biết bao, dẫu, âu cũng là* | Ngôn ngữ đời thường, gãy gọn: *vô cùng..., dù, chẳng qua cũng là* | Tránh các liên từ, thán từ mang giọng văn thơ cũ kỹ, sến súa làm mất chất khẩu ngữ hiện đại. |
| Phóng đại kịch tính / bôi vẽ tình tiết: *nguy cấp, trong cơn nguy cấp, nỗi khổ ải, khổ ải, công trạng lớn lao, công trạng* | Đúng mực, gãy gọn: *theo phản xạ, những khó khăn, việc...* | AI hay tự vẽ thêm các cụm từ tăng kịch tính sáo rỗng làm sai lệch sự mộc mạc của nguyên tác. |
| Dùng thành ngữ đao to búa lớn cho `空前`: *vô tiền khoáng hậu* | Cụm từ thuần Việt chuẩn xác, tự nhiên: *chưa từng có* | Tránh dùng thành ngữ Hán-Việt khoa trương, làm mất không khí Light Novel hiện đại. |
| Thán từ / phó từ làm điệu sến súa: *cớ sao, quá đỗi, mảy may* | Ngôn ngữ đời thường, gãy gọn: *tại sao, quá / vô cùng, chút* | Cắt bỏ các từ làm điệu sáo rỗng khiến câu văn bị lê thê, mất vẻ tự nhiên. |
| Bôi vẽ động từ phức tạp cho `横取り`: *nẫng tay trên, hút trọn, hút trọn vào bên trong* | Động từ mộc mạc đúng dung lượng gốc: *cướp đi* | AI hay tự phóng tác thêm chuỗi động từ ghép làm dài dòng và lệch cảm xúc nguyên tác. |
| Lạm dụng thành ngữ phóng đại: *một trời một vực, khác nhau một trời một vực* | So sánh khách quan, gãy gọn: *khác nhau giữa một bên là... còn bên kia...* | AI hay dùng thành ngữ sáo rỗng; cần diễn đạt giản dị, trung thực với dung lượng câu chữ. |
| Dùng từ Hán-Việt cổ cho `玄関先`: *huyền quan* | Từ thuần Việt đời thường: *ở cửa, trước cửa, lối ra vào* | Tránh dùng từ Hán-Việt cổ kính gây lạc quẻ với bối cảnh nhà ở hiện đại. |
| Phóng đại thán từ cho `こわぁ`: *rợn cả tóc gáy, rợn tóc gáy* | Khẩu ngữ ngắn gọn, tự nhiên: *sợ thế...* | AI hay cường điệu hóa cảm xúc nhân vật; người thật dùng thán từ tinh gọn. |
| Bôi vẽ từ tượng thanh: *phì phì, bắn nước bọt phì phì* | Diễn đạt chuẩn xác, đúng mực: *vừa phun nước bọt vừa diễn thuyết* | AI lạm dụng từ tượng thanh tô vẽ; dùng cách diễn đạt gãy gọn, tự nhiên. |
| Lạm dụng từ láy kéo dài câu: *sạch sành sanh, lột sạch sành sanh* | Ngắn gọn, dứt khoát: *lột sạch rồi* | Cắt bỏ từ láy bôi vẽ làm câu văn lê thê; ưu tiên dứt khoát. |
| Dùng từ văn học cũ / sến sẩm: *đến nhường này, khôn tả, cõi lòng, khôn nguôi, nơi chốn thân thương* | Khẩu ngữ đời thường, gãy gọn: *đến thế, bất an, trái tim, không dứt, chốn quen thuộc* | Tránh các từ ngữ cải lương, ủy mị xa rời văn phong Light Novel đời thường hiện đại. |
| Bôi vẽ chuỗi từ láy / tượng thanh: *cái rụp, nuốt ực, nuốt ực xuống, quỳ rạp bốn chân* | Tinh gọn, chuẩn xác: *nhanh chóng gỡ tung..., nuốt xuống, quỳ rạp ra đất* | AI có tật xấu vẽ thêm từ láy và tượng thanh làm câu văn lê thê, cường điệu hóa hành động. |
| Thêm thắt đuôi làm điệu / phỏng đoán lê thê: *mà lị, chứ lị, khéo lại* | Khẩu ngữ đời thường, gãy gọn: *...mà, ...nhất, có khi...* | AI hay thêm từ làm điệu sến sẩm và cấu trúc suy đoán dài dòng làm mất vẻ tự nhiên. |
| Dùng từ Hán-Việt sách vở / biểu diễn: *thị phạm, xiêm y* | Khẩu ngữ đời thường, tự nhiên: *xem thử, làm mẫu, quần áo* | Tránh dùng từ ngữ sách vở hay từ cổ phong kiến làm mất vẻ tự nhiên của Light Novel. |
| Dùng từ văn học cũ / sến sẩm cho tính chất: *truân chuyên* | Khẩu ngữ đời thường: *oái oăm, rắc rối, éo le* | "Truân chuyên" là từ văn học cũ chỉ số phận bi kịch, dùng cho tính chất/sở thích là sến súa và sai ngữ cảnh. |
| Đại từ điệu đà / văn học cũ: *hai nàng, nàng ấy, nàng ta* | Khẩu ngữ đời thường: *hai cô, cô ấy, cô ta, người đó* | Tránh dùng đại từ mang phong vị cổ trang, tiểu thuyết cũ; ưu tiên dùng "hai cô", "cô ấy" cho tự nhiên, gần gũi. |
| Tự chèn thành ngữ đao to búa lớn: *ngã rạp như ngả rạ, lực bất tòng tâm* | Diễn đạt mộc mạc đúng dung lượng gốc: *thiêu rụi liên tiếp, muốn làm cũng chẳng được* | AI có tật tự ý chèn thêm thành ngữ khoa trương làm sai lệch sự mộc mạc của nguyên tác. |
| Chèn từ lóng sến súa / thành ngữ bôi vẽ: *sặc gạch, lỗ sặc gạch, trầy vi tróc vẩy* | Khẩu ngữ đời thường, chuẩn mực: *lỗ nặng, rất vất vả* | Tránh dùng từ lóng sến súa hoặc thành ngữ bôi vẽ làm câu văn bị cường điệu hóa quá mức. |
| Sáo ngữ cải lương / thành ngữ phóng đại: *bức màn nhung, đằng sau bức màn nhung, bôi tro trát trấu, ngổn ngang trăm mối* | Khẩu ngữ gãy gọn, đúng dung lượng gốc: *trong bóng tối, còn gì là thể diện, trở nên thật khó tả* | Bỏ các thành ngữ cải lương, hoa mỹ rập khuôn làm sai lệch cảm xúc mộc mạc của nhân vật. |
| Cường điệu hóa sự bận rộn / phóng đại cảm xúc: *tối mắt tối mũi, bận tối mắt tối mũi, bá cháy, ngầu bá cháy, ấm lòng ghê* | Khẩu ngữ đời thường, gãy gọn: *rất bận, ngầu thật, có chút rung động* | AI thích dùng thành ngữ cũ hoặc từ phóng đại; người dịch dùng cách diễn đạt đời thường gãy gọn, đúng mực, không chèn tiếng lóng bừa bãi. |
| Dịch máy "class" thành thuật ngữ kỹ thuật: *thuộc phân lớp...* | Khẩu ngữ ước lượng tự nhiên: *dài cỡ..., tầm...* | Dịch máy rập khuôn từ "class" làm câu văn bị cứng nhắc như hồ sơ kỹ thuật. |
| Văn phong kể chuyện lê thê / sến súa: *vốn ngỡ phải mất trọn..., rốt cuộc chỉ vỏn vẹn...* | Ngắn gọn, gãy gọn: *vốn tưởng sẽ mất cả..., vậy mà chỉ mất đúng...* | Tránh lối hành văn bôi chữ dài dòng; người dịch ngắt câu dứt khoát, mộc mạc. |
| Dịch máy "sự chuẩn bị tâm lý" cho 心構え | Khẩu ngữ đanh thép, giàu cảm xúc: *quyết tâm* | Tránh lối dịch từ điển khô cứng, danh từ hóa rườm rà. |
| Dùng nhầm 'bọn mình / chúng mình' khi kể về việc riêng với người thứ ba | Dùng chuẩn xác đại từ loại trừ: *chúng tôi, bọn tôi* | Tránh gây hiểu lầm bao hàm cả người đang lắng nghe đối thoại. |
| *liên danh, chữ ký liên danh, chấp bút thay, chấp bút* | *chữ ký của toàn bộ..., thay mặt soạn...* | Tránh dùng từ Hán-Việt sách vở, hành chính cũ cho hành động đời thường (`連名で, 代筆した`). |
| *vị bác sĩ, vị viện trưởng* | *bác sĩ, viện trưởng* | Thói quen thêm tiền tố "vị" trịnh trọng hóa danh xưng nghề nghiệp vô lối, gây cảm giác xa cách, cứng đờ. |
| *tận chân răng, tới tận chân răng, phục vụ tới tận chân răng* | *chăm sóc tận tình, phục vụ chu đáo* | Thành ngữ tự chế bôi vẽ phóng đại của AI; dùng từ ngữ đúng mực cho `至れり尽くせり`. |
| *dã man, ghê gớm, khỏe dã man, tiện lợi dã man, tự hào ghê gớm* | *rất, vô cùng, quá (hoặc lược bỏ phó từ phóng đại)* | Tật xấu tự bồi thêm các phó từ phóng đại (*dã man, ghê gớm...*) khi câu gốc không có từ chỉ mức độ tương đương. |
| *toang rồi, quả này toang, toang thật rồi, toang hẳn* | *nguy rồi, không xong rồi* | Lạm dụng từ lóng mạng sáo rỗng của AI; dùng từ đời thường tự nhiên, đúng mực. |
| *tốc độ bàn thờ* | *trong chớp mắt, phóng như bay, cực nhanh* | Tiếng lóng mạng bỗ bã, không phù hợp văn phong Light Novel (dịch cho `爆速で`). |
| *muốn chết luôn, nhớ muốn chết luôn* | *nhớ lắm, rất nhớ, muốn gặp lắm* | Khẩu ngữ phóng đại thái quá khi dịch thoại trẻ con nhõng nhẽo (`あいたかったんだから`). |
| *mặt cắt không còn một giọt máu* | *máu trong người lạnh ngắt, tái mét mặt* | AI lạm dụng thành ngữ sáo rỗng cho `血の気が引いた`; người thật dịch chân thực, đúng cảm giác giật mình. |
| *mối dây huyết thống không thể lẫn vào đâu được* | *mối liên hệ huyết thống, rõ ràng là máu mủ* | AI bôi chữ sáo rỗng đao to búa lớn khi dịch `確かな血の繋がりが見えた`. |

---

## 2. Bảng Chuyển Đổi Từ Kiếm Hiệp / Cổ Trang Sang Khẩu Ngữ Đời Thường

Vì đây là tiểu thuyết Light Novel bối cảnh Nhật Bản hiện đại / hậu tận thế, **tuyệt đối không sử dụng** từ ngữ mang phong vị truyện mạng Trung Quốc hay từ cổ trang:

| Từ ngữ kiếm hiệp / Cổ trang (CẤM DÙNG) | Khẩu ngữ Light Novel hiện đại (ƯU TIÊN) |
|---|---|
| *gia hỏa, tiểu tử* | *tên đó, kẻ đó, thằng nhóc, cậu nhóc* |
| *đạo hữu, chưởng môn, đệ tử* | *bạn đồng hành, hội trưởng, học trò* |
| *yêu thú* | *ma vật, quái vật, dã thú* |
| *phụ thân, mẫu hậu* | *cha, mẹ* |
| *nói đoạn* | *vừa nói... vừa... / nói rồi / vừa dứt lời* |
| *phò tá* | *hỗ trợ, giúp đỡ, trợ giúp* |
| *thanh mai trúc mã* | *bạn thuở nhỏ, bạn từ bé* |
| *đạo nghĩa giang hồ* | *đạo nghĩa* (nguyên tác `仁義`, không tự bịa thêm "giang hồ") |
| *thâm sơn cùng cốc* | *giữa núi non hẻo lánh, giữa núi rừng* |
| *tả hữu* | *trái phải, hai bên* |
| *thâm sâu, kháng hàn, dôi dư* | *sâu sắc, kháng lạnh, dư ra* |
| *thư phòng, thuở ấu thơ* | *phòng làm việc, lúc còn nhỏ* |
| *giảo hoạt, trăng tà* | *gian sảo, trăng lặn* |
| *hễ* | *cứ* |
| *khả nghi* | *đáng ngờ* |
| *sào huyệt, thánh vực* | *căn cứ, thánh địa* |
| *nhất đẳng, thuộc hàng nhất đẳng* | *rất lớn, xuất sắc, thuộc hàng đầu* |
| *thôn dã* | *thôn quê, đồng quê* |
| *vảy ngược, nghịch lân, chạm vào vảy ngược* | *chọc giận, đụng tới giới hạn* |
| *nằm gai nếm mật* | *thắt lưng buộc bụng, chịu đựng* |
| *gió tanh mưa máu* | *địa ngục trần gian, khét tiếng hỗn loạn* |
| *táng tận lương tâm* | *quá tàn nhẫn* |
| *ta - các ngươi, cõi đời, thế gian* | *anh đây - mấy đứa/mấy nhóc, thế giới* |
| *toàn cõi, vang danh thiên hạ, xưng ngài* | *khắp, làm rạng danh tên tuổi, gọi ông / bác / tên* |
| *chuyện trăm năm, hẹn ước chuyện trăm năm, vũ đài* | *hẹn ước kết hôn, hứa cưới, võ đài / sàn đấu* |
| *chí bảo* | *bảo vật, đồ quý* |
| *nhất phẩm* | *tác phẩm ra trò, đồ thượng hạng, tác phẩm xuất sắc* |
| *đại quốc* | *cường quốc, nước lớn* |
| *ngàn thu, ngủ luôn ngàn thu* | *ngủ mãi luôn, chết đi* |
| *đại bản doanh, thôn tính* | *căn cứ, trụ sở, sáp nhập, chiếm đóng* |

---

## 3. 4 Kỹ Thuật Ngắt Nhịp & Cấu Trúc Câu Thuần Việt

1. **Tách câu ngắn tạo điểm nhấn (Tránh câu ghép lê thê):**
   - ❌ *Sai (AI nối câu dài dòng):* `"Kenshi cảm thấy rất kiệt sức sau khi chế tác liên tục nhiều ngày nhưng khi nhìn thấy ma thạch phát sáng ổn định thì toàn bộ sự mệt mỏi trong anh liền tan biến."`
   - ✅ *Đúng (Người dịch ngắt nhịp):* `"Mấy ngày ròng rã chế tác vắt kiệt sức lực của Kenshi. Thế nhưng, chỉ cần nhìn thấy viên ma thạch phát sáng ổn định, bao mỏi mệt trong anh bỗng chốc liền tan biến."`
2. **Dùng liên từ nối thay cho dấu phẩy ngắt vụn:**
   - ❌ *Sai (Phẩy vụn):* `"Bực mình thật đấy, nhưng tôi cũng bán đồ ăn theo không phép, thành ra chẳng thể làm gắt được, nghĩ mà tức anh ách."`
   - ✅ *Đúng (Dùng liên từ "nên"):* `"Bực mình thật đấy, nhưng bản thân tôi cũng đang bán đồ ăn theo không phép nên thành ra chẳng thể làm gắt được, nghĩ mà tức anh ách."`
3. **Lược bỏ đại từ nhân xưng lặp thừa:**
   - ❌ *Sai (Lặp tên liên tục):* `"Kenshi nhìn khối ma thạch. Sau đó Kenshi cầm búa lên. Kenshi bắt đầu đục."`
   - ✅ *Đúng (Liền mạch):* `"Kenshi dán mắt vào khối ma thạch, cẩn trọng cầm chiếc búa lên rồi bắt đầu đục từng nhát chuẩn xác."`
4. **Tôn trọng nhịp ngắt câu cụt kịch tính:**
   - ❌ *Sai (AI tự ý nối câu):* `"Sét là hiện tượng tĩnh điện xảy ra trong mây và loại tinh thể này đã ăn điện để lớn lên."`
   - ✅ *Đúng (Ngắt câu cụt định mệnh):* `"Sét là hiện tượng tĩnh điện quy mô lớn trong mây. Tĩnh điện. Điện. Loại tinh thể này ăn điện để phát triển."`

---

## 4. Nguyên Tắc Sử Dụng Từ Láy & Thành Ngữ (Tra Cứu Nhanh)

> [!IMPORTANT]
> **NGUYÊN TẮC BẤT BIẾN:**
> **Chỉ sử dụng khẩu ngữ hoặc từ láy khi bản gốc tiếng Nhật thực sự có từ tượng thanh hoặc ngữ khí tương đương; tuyệt đối không tự bịa thêm.**
> - Tuyệt đối không tự ý thay thế câu trần thuật mộc mạc, bình thường của tác giả bằng các thành ngữ tục ngữ làm phóng đại cảm xúc hay sai lệch mức độ câu gốc.
> - Việc tham khảo kho từ dưới đây chỉ nhằm mục đích chuyển dịch khi bản gốc có từ láy / từ tượng thanh (`オノマトペ`) hoặc từ ngữ gợi hình tương ứng.

- **Biểu cảm & Ánh mắt:** *ngơ ngác, bẽn lẽn, bần bật, rơm rớm, phụng phịu, rạng rỡ, thẫn thờ.*
- **Cử chỉ & Hành động:** *thoăn thoắt, lóng ngóng, lí nhí, rụt rè, run rẩy, chập chững, hối hả, vội vã.*
- **Âm thanh đời thường:** *khúc khích, thì thào, rục rịch, ríu rít, lách cách, rung tê tê.*

---

## 5. 4 "Điểm Mù" Kinh Điển Của AI & Cách Khắc Phục

| Bẫy AI thường mắc | Câu sai điển hình của AI ❌ | Cách sửa chuẩn người dịch ✅ | Điểm cốt lõi cần nhớ |
|---|---|---|---|
| **1. Bôi vẽ cảm xúc thừa thãi** | *Được coi như anh hùng thì sướng rơn cả người... tung hô thì mũi phổng cả lên.* | *Được coi như anh hùng thì vui sướng... tung hô thì hãnh diện.* | Không chèn từ ngữ cảm xúc phóng đại; giữ sự gãy gọn mộc mạc của nguyên tác. |
| **2. Làm điệu cổ trang / sến sẩm** | *Bản cô nương đây chưa từng có diễm phúc nhận cái danh xưng cao quý ngút trời ấy...* | *Tôi chẳng có ý định nhận cái danh xưng to tát ấy đâu...* | Dùng ngôn từ đời thường của giới trẻ hiện đại; cấm khẩu khí phim chưởng. |
| **3. Cường điệu hoa mỹ & dài dòng** | *Nó kém hiệu quả đến cùng cực nên tôi thậm chí còn chưa từng mảy may nghĩ tới.* | *Nó kém hiệu quả đến nực cười nên tôi còn chẳng buồn nghĩ tới.* | Dùng khẩu ngữ dứt khoát, sắc sảo; tránh các từ văn vẻ lê thê ("mảy may", "cùng cực"). |
| **4. Kết câu lải nhải** | *Làm bất cứ việc gì mà có nhiều người chung tay thì tốc độ cũng khác hẳn làm một mình.* | *Làm gì cũng nhanh hơn hẳn một mình làm.* | Độc thoại nội tâm của nhân vật phải ngắn gọn, đanh thép, đúng chất khẩu ngữ. |
