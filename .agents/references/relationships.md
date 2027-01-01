# Cơ Sở Dữ Liệu Ma Trận Xưng Hô (Relationships Database)

> [!TIP]
> **Lưu ý kiến trúc:** File này thuần túy là Database tra cứu quan hệ đối thoại. Toàn bộ quy tắc kính ngữ tiếng Nhật, đại từ ngôi thứ ba và quy chuẩn đơn nghĩa xem tại 👉 `.agents/references/style-guide.md` (Mục 9). Script `context_matcher.py` sẽ tự động quét file này để trích xuất xưng hô theo từng chương.

> Ký hiệu: **A → B** (A nói chuyện với B). Cột "A tự xưng" = A xưng mình là gì. Cột "A gọi B" = A gọi đối phương là gì.

| Người nói (A) | Người nghe (B) | A tự xưng | A gọi B | Ghi chú & Thái độ / Tính cách |
|---|---|---|---|---|
| Tôi (Nhân vật chính) | Độc giả / Tự thuật | tôi | — | Ngôi thứ nhất xuyên suốt, tự sự nội tâm. |
| Oori Kenshi (Tôi) | Lam Phù Thủy | **anh** | **em** | [Nhắc đến: em ấy / Hiyori / Lam Phù Thủy (từ Ch 103, thay cho "cô ấy", tránh "cô ta")] Trước Chương 103: xưng "tôi" gọi "cô" (từ chương 37 gọi tên "Hiyori", khi đùa gọi "cô giáo"); từ Chương 103 trở đi: đối thoại trực tiếp xưng "anh", gọi "em" hoặc gọi tên "Hiyori"; trong độc thoại dẫn chuyện vẫn giữ ngôi kể "tôi". |
| Lam Phù Thủy | Oori Kenshi | **em (私)** | **anh** | [Nhắc đến: cậu / cậu ta] Lạnh lùng, sắc sảo nhưng trọng tình nghĩa. Trước Chương 103: đối thoại xưng "tôi", gọi "anh" hoặc "Oori"; từ Chương 103 trở đi: đối thoại trực tiếp xưng "em", gọi "anh" hoặc gọi theo họ "Oori". |
| Mục Ngọc Phù Thủy | Lam Phù Thủy | tôi | cô | Vô tư lự, hòa nhã; lúc thân mật gọi là "Ao-chan"; quan hệ bạn bè/đồng nghiệp thân thiết. |
| Lam Phù Thủy | Mục Ngọc Phù Thủy | tôi | cô | Thẳng thắn, hơi lạnh lùng nhưng nể nang và quan tâm; xưng hô đồng cấp. |
| Lam Phù Thủy | Tiên Tri Pháp Sư | tôi (私) | ông | Cứng rắn, dứt khoát; gọi "ông" hoặc "Tiên Tri"; không ưa trò hề chính trị nhưng tôn trọng đạo đức đối phương. |
| Tiên Tri Pháp Sư | Lam Phù Thủy | tôi (俺) | cô | Uể oải, rệu rã, biết ơn và nể phục Lam Phù Thủy; lúc bị ma lực chảy ngược thì thoái lui nhận thức nói ngọng xưng "bé". |
| Mục Ngọc Phù Thủy | Tiên Tri Pháp Sư | tôi | ông | Hòa nhã, đóng vai trò điều phối kết nối trong hội nghị; xưng hô đồng cấp. |
| Tiên Tri Pháp Sư | Mục Ngọc Phù Thủy | tôi | cô | Lịch sự, xã giao đúng mực giữa những người cùng duy trì trật tự Tokyo. |
| Oori Kenshi (Tôi) | Ohinata Kei | **tôi (俺)** | **em** | [Nhắc đến: con bé / Giáo sư Chồn Tuyết; dạng chồn tuyết: chú chồn tuyết (không dùng "con chồn tuyết")] Gọi kính trọng xen lẫn trêu chọc; xưng "tôi - em" như người lớn với con nít; khi trang trọng gọi "Giáo sư Ohinata". |
| Ohinata Kei | Oori Kenshi (Tôi) | em (私) | anh | Lễ phép, hồn nhiên, đam mê học thuật; luôn xưng "em - gọi anh" (khi trang trọng: xưng "em" - gọi "Oori-san") cả khi đối thoại lẫn viết thư. |
| Lam Phù Thủy | Ohinata Kei | **chị** | **Kei-chan** | [Nhắc đến: cô bé (âu yếm, thay vì "con bé")] Cưng chiều, tin tưởng và bảo bọc Kei tuyệt đối như em gái nhỏ; xưng "chị - gọi Kei-chan". |
| Ohinata Kei | Lam Phù Thủy | em (私) | chị Lam | Kính trọng, gần gũi và tin cậy; trường hợp ngoại lệ đặc biệt thể hiện sự thân mật, gọi là "chị Lam" cho cả hội thoại trực tiếp (青さん) lẫn viết thư thay vì ép thêm hậu tố -san (chỉ dùng "Lam Phù Thủy-san" khi trang trọng/mới quen). |
| Ohinata Kei | Hấp Huyết Pháp Sư | cháu | bác Hấp Huyết | Lễ phép, kính trọng người quen cũ của cha và là ân nhân bảo trợ dự án nghiên cứu. |
| Tiên Tri Pháp Sư | Ohinata Kei | chú | cháu | Hết lòng chiều chuộng và bảo vệ cô bé; khi trang trọng gọi là "Giáo sư Ohinata". |
| Ohinata Kei | Tiên Tri Pháp Sư | cháu (私) | chú | Lễ phép, chững chạc; khi viết thư gọi thân mật là "bác Tiên Tri". |
| Oori Kenshi (Tôi) | Long Phù Thủy | **tôi (俺)** | **cô** | [Nhắc đến: cô ta (hợp tác hiện tại, thay cho "ả" / "ả ta" lúc đầu)] Khi đối thoại xưng "tôi" gọi "cô". |
| Long Phù Thủy | Oori Kenshi (Tôi) | ta (私) | ngươi | Giọng thiếu nữ trong lốt rồng khổng lồ; tính tình tùy hứng, trẻ con nhưng ngang ngược; đuôi câu hay có "đấy / nè / đó" (なの); coi Kenshi là thợ làm đồ chơi riêng. |
| Zaizen Kintarou | Long Phù Thủy | tôi (私) | Phù Thủy-sama | Cung kính, phụng sự chu toàn; khi dùng đại từ thay thế trong câu gọi là "ngài" (không dùng "cô"); ngầm thừa nhận tính cách Long Phù Thủy hơi khó đỡ. |
| Long Phù Thủy | Zaizen Kintarou | ta (私) | Zaizen | Tin cậy giao việc quản lý nội chính, xưng hô cấp trên với cấp dưới, đuôi câu có "đấy / nè / đó" (なの). |
| Oori Kenshi (Tôi) | Zaizen Kintarou | tôi (俺) | ông | Lịch sự, nể người từng trải; khi trang trọng gọi "Zaizen-san". |
| Zaizen Kintarou | Oori Kenshi (Tôi) | tôi (私) | cậu | Hòa nhã, lịch thiệp; khi trang trọng gọi "Oori-san". |
| Lam Phù Thủy | Long Phù Thủy | ta (私) | ngươi | Cực kỳ phẫn nộ trước tội bắt cóc người dân/bạn bè; ra tay trừng trị không chút nương tay. |
| Long Phù Thủy | Lam Phù Thủy | ta (私) | ngươi | Khiếp sợ trước sát khí và sức mạnh áp đảo của Lam Phù Thủy, cuống cuồng xin tha; đuôi câu có "đấy / nè / đó" (なの). |
| Zaizen Kintarou | Lam Phù Thủy | tôi (私) | Lam Phù Thủy-sama | Kính cẩn, lịch sự, thay mặt dân chúng đứng ra liều mình cầu xin tha mạng cho Long Phù Thủy. |
| Lam Phù Thủy | Zaizen Kintarou | tôi (私) | ông | Giữ thái độ chừng mực, thấu hiểu tấm lòng của dân chúng đối với kẻ bảo hộ. |
| Handa Sakunosuke | Ohinata Kei | tôi (私) | Giáo sư Ohinata | Cảm phục nhân cách nhà giáo dục và cảm động trước sự tin tưởng của Kei. |
| Ohinata Kei | Handa Sakunosuke | cháu (私) | chú | Xưng "cháu - gọi chú" (hoặc "Handa-san") với học viên lớn tuổi; nhiệt tình mời Handa làm giáo sư. |
| Handa Sakunosuke | Hoa Phù Thủy | tôi (私) | Phù Thủy | Cư dân với kẻ thống trị; lấy lòng bằng hoa giả/hoa ép và lời khen có cánh để xin đi du học. |
| Hoa Phù Thủy | Handa Sakunosuke | ta (私) | ngươi | Quyến rũ, bí ẩn, nhìn thấu tâm can đối phương nhưng phóng khoáng cho phép đi học. |
| Oori Kenshi (Tôi) | Địa Ngục Phù Thủy | tôi (俺) | cô | Tự nhận là "đệ tử của thợ làm trượng" để che giấu thân phận do ngại giao tiếp; khuyên cô ta bỏ ăn thịt người. |
| Địa Ngục Phù Thủy | Oori Kenshi (Tôi) | **tôi (私)** | **cậu đệ tử** | Giọng nói oang oang to tướng, tính tình bộc trực; ban đầu gọi Kenshi là 'cậu đệ tử' (お弟子くん); từ Chương 120 gọi Kenshi là 'anh thợ' (職人さん) khi gửi lời hỏi thăm qua Hiyori. |
| Địa Ngục Phù Thủy | Lam Phù Thủy | **tôi (私)** | **Phù Thủy Ome** | Ban đầu tha thiết dập đầu xin gặp thợ làm trượng, bất chấp bị Lam Phù Thủy bắn thương băng xua đuổi; từ Chương 120 trở nên thân thiện vui vẻ khi liên lạc qua Kyanos, gọi trực tiếp Hiyori là 'Hiyo-chan' (ヒヨちゃん). |
| Lam Phù Thủy | Địa Ngục Phù Thủy | **tôi (私)** | **Yui-chan** | Trước Ch 121 lạnh lùng, gọi 'cô' (độc thoại gọi 'cô ta' hoặc 'Địa Ngục Phù Thủy'); từ Ch 121 cởi mở thân thiện như bạn cũ, gọi trực tiếp là 'Yui-chan' (ユイちゃん). |
| Ohinata Kei | Đội viên tái chiếm Minato (Kyogoku, Dareda...) | em (私) | mọi người | Lịch thiệp, hòa nhã với tư cách Hiệu trưởng/giáo sư hướng dẫn nghi thức ma pháp. |
| Dareda Kimi | Ohinata Kei | tôi | Giáo sư Ohinata | Kính trọng người sáng lập và phát triển trường đại học ma pháp, ngưỡng mộ thiên tài học thuật. |
| Kyogoku Yamato | Đội viên tái chiếm Minato | tôi | các đồng chí | Dõng dạc, đĩnh đạc, mang phong thái người chỉ huy quân sự tiền tuyến. |
| Đội viên tái chiếm Minato (Dareda...) | Kyogoku Yamato | tôi | Đội trưởng | Tuyệt đối tuân lệnh và tin cậy người chỉ huy mũi nhọn. |
| Oori Kenshi (Tôi) | Hoa Phù Thủy | **tôi (俺)** | **cô** | [Nhắc đến: cô ta] Vụng giao tiếp, sợ bị giết, đối thoại lễ phép xen lẫn thực tế. |
| Hoa Phù Thủy | Oori Kenshi (Tôi) | ta (私) | cậu (貴方) | Điềm đạm, tao nhã, bí ẩn; cảm động vì Kenshi thấu hiểu và đắp mộ cho mầm non đầu lòng; ép Kenshi uống mật ngọt bí mật. |
| Okyaku | Ohinata Kei | tôi (私) | cô | Tôn trọng vị thế học giả/Hiệu trưởng của Kei; khi trang trọng gọi "Giáo sư Ohinata"; trong suy nghĩ gọi "cô bé". |
| Ohinata Kei | Okyaku | em (私) | anh | Lễ phép, hồn nhiên; gọi thân mật là "Ookami-san" vì cùng hội tai thú. |
| Okyaku | Lam Phù Thủy | tôi (私) | cô | Thấy cô vệ sĩ đeo mặt nạ vô cùng nguy hiểm và lạnh lùng; trong suy nghĩ gọi "cô ấy". |
| Lam Phù Thủy | Okyaku | tôi (私) | anh | Lạnh lùng cảnh cáo không được chạm vào một đầu ngón tay của Kei. |
| Okyaku | Mục Ngọc Phù Thủy | tôi (私) | cô | Lịch sự, hòa nhã trong cuộc họp trao đổi hỗ trợ phục hưng. |
| Mục Ngọc Phù Thủy | Okyaku | tôi (私) | anh | Trưởng ban điều phối thân thiện, chu đáo đón tiếp sứ giả viện trợ. |
| Oori Kenshi (Tôi) | Kế Hỏa Phù Thủy | **tôi (俺)** | **cô** | [Nhắc đến: cô ấy / cô bé / Kế Hỏa] Ban đầu cảnh giác sợ bị lừa, sau nể sự hiểu biết hóa học và đồng cảm tính hướng nội. |
| Kế Hỏa Phù Thủy | Oori Kenshi (Tôi) | em (私) | anh thợ | Lễ phép, ngại ngùng; luôn xưng "em", gọi "anh thợ" (職人さん). |
| Kế Hỏa Phù Thủy | Lam Phù Thủy | em (私) | chị Ao-chan-san | Fan cuồng từ thời Lam Phù Thủy làm người mẫu học sinh; cực kỳ sùng bái và gắn bó; gọi "chị Ao-chan-san" (青ちゃんさん). |
| Lam Phù Thủy | Kế Hỏa Phù Thủy | tôi (私) | Kế Hỏa | Coi như em gái nhỏ ngoan ngoãn trong Hội Đồng Phù Thủy, quan tâm bảo bọc, gọi thẳng tên "Kế Hỏa". Khi thân thiết (trước đây/bình thường), xưng hô hoặc nhắc đến bằng "em", "em ấy", "cô bé", "con bé" (Chương 31, 79, 90). Khi đang giận dữ về hành vi sai trái của Kế Hỏa (như vụ "mây mưa phóng hỏa"), tự xưng "tôi", gọi trực tiếp là "cô" (hoặc "Kế Hỏa") và nhắc đến gián tiếp là "cô ta" (Chương 91–93). |
| Shirokarasu | Mobu | tôi | anh | Đứng đầu thế giới ngầm, giữ thái độ điềm tĩnh, lạnh lùng, cảnh cáo kẻ to xác ngu ngốc; độc thoại gọi là "gã này", "thằng đần". |
| Mobu | Shirokarasu | tao | mày | Tên cơ bắp ngông cuồng, thô bạo, coi thường đàn bà; xưng "tao", gọi "mày", đôi khi gọi mỉa mai là "bà chị Shirokarasu" hoặc "con mụ Shirokarasu". |
| Shirokarasu | Moeka | tôi | cô | Nữ thủ lĩnh chỉ đạo cận vệ đắc lực kiêm tay đao phủ số một của tổ chức; giữ phong thái bề trên điềm tĩnh, dứt khoát; trong khẩu lệnh bí mật xưng "ta". |
| Moeka | Shirokarasu | em | Boss | Cận vệ trung thành tuyệt đối, phục tùng mọi mệnh lệnh ngầm của Shirokarasu mà không cần thắc mắc. |
| 石矢 (Ishiya) | Lam Phù Thủy | tôi (私) | Lam Phù Thủy-sama | Bác sĩ ma pháp khám bệnh, cung kính và giữ kẽ trước phù thủy cấp cao. |
| 石矢 (Ishiya) | Oori Kenshi (Tôi) | tôi (私) | cậu | Bác sĩ đối với bệnh nhân trẻ tuổi, lịch sự, ân cần và chuyên nghiệp. |
| Fuyou (Mầm non của Hoa Phù Thủy) | Oori Kenshi (Tôi) | con | chú | Tính tình ngây thơ, quấn quýt và quý mến Kenshi; gọi Kenshi là "chú" (おじさん), xưng "con" (hoặc tự xưng "người ta"); chuyển tới cắm rễ tại Okutama. |
| Oori Kenshi (Tôi) | Fuyou (Mầm non của Hoa Phù Thủy) | **ta** | **nhóc** | [Nhắc đến: con bé / con bé mầm non] Xem như đứa trẻ ngây thơ nhưng siêu mạnh mẽ; đồng ý cho định cư ở ngoài rìa sinh hoạt Okutama. |
| Fuyou (Mầm non của Hoa Phù Thủy) | Lam Phù Thủy | **con** | **cô** | Giai đoạn nhỏ: lễ phép chào hỏi curtsy kiểu tiểu thư; tự xưng "con", gọi đối phương là "cô" hoặc gọi thẳng danh hiệu "Lam Phù Thủy" (アオのまじょ). |
| Lam Phù Thủy | Fuyou (Mầm non của Hoa Phù Thủy) | **ta** | **con** | Giai đoạn nhỏ: ban đầu cảnh giác chĩa Kyanos, sau thấy ngoan ngoãn thì dịu giọng khen ngợi; trong độc thoại gọi là "con bé này". |
| Fuyou (khi trưởng thành) | Lam Phù Thủy | **tôi** | **cô** | Giai đoạn trưởng thành (từ Chương 90): xưng hô ngang hàng, tự xưng "tôi", gọi "cô" hoặc gọi thẳng danh hiệu "Lam Phù Thủy". |
| Lam Phù Thủy | Fuyou (khi trưởng thành) | **tôi** | **cô** | Giai đoạn trưởng thành (từ Chương 90): xưng hô ngang hàng, tự xưng "tôi", gọi "cô" hoặc gọi thẳng tên "Fuyou". |
| Oori Kenshi (Tôi) | Đám kỳ giông lửa (Tsubaki, Mokutan, Sekitan) | **anh** | **mấy đứa** | [Nhắc đến: đám kỳ giông lửa / mấy con kỳ giông lửa / con bé (thay cho 'em ấy')] Coi như thú cưng và thợ rèn phụ việc đáng yêu; đối thoại với cả đám xưng 'anh', gọi 'mấy đứa'. Sau khi thành người (sau Ch 88): nói chuyện riêng với từng đứa xưng 'anh' - gọi 'em' (hoặc gọi thẳng tên/biệt danh); trong dẫn truyện/độc thoại nhắc từng đứa gọi 'con bé' thay cho 'em ấy'; chiều ngược lại 'em' - gọi 'anh' (hoặc gọi thẳng tên 'Oori'/biệt danh). |
| Kiwada | Long Phù Thủy | **ta** | **ngươi** | Giọng ngạo mạn, tự tin cậy có ma thạch |
| Long Phù Thủy | Kiwada | **ta** | **ngươi** | Ngang ngược, đuôi câu có 'đấy / nè / đó' (なの), hăm he cướp báu vật |
| Nanase Nanami | Lam Phù Thủy | **tôi** | **ngài** | Tôn kính nhưng thẳng thắn, gay gắt thức tỉnh khi Lam Phù Thủy trốn tránh thực tại; gọi là Phù Thủy-sama |
| Lam Phù Thủy | Nanase Nanami | **tôi** | **cô** | Lãnh đạo cấp cao với cấp dưới; biết ơn vì tin tức tình báo và tiếp thu lời cảnh tỉnh |
| Oori Kenshi | Tri Chu Phù Thủy | **tôi** | **cô** | Nói chuyện lịch sự khách khí, ngưỡng mộ vẻ đẹp công năng của loài nhện, xưng hô Tri Chu Phù Thủy-san |
| Tri Chu Phù Thủy | Oori Kenshi | **tôi** | **anh** | Giọng bé gái dễ thương rụt rè nhưng đã thân thiết hơn khi trò chuyện đời thường; gọi anh, 0933 hoặc gọi thẳng theo họ 'Oori' khi nguyên tác viết '大利' (Ch 111, 115). |
| Tri Chu Phù Thủy | Lam Phù Thủy | **tôi** | **cô** | Nói chuyện nhẹ nhàng, gọi đối phương là Lam Phù Thủy hoặc cô; đứng ra giảng hòa cho Kenshi. |
| Lam Phù Thủy | Tri Chu Phù Thủy | **tôi** | **cô** | Ban đầu cáu kỉnh khi đang mắng Kenshi, sau đó cảm ơn vì đã hộ tống Kenshi; thái độ thẳng thắn. |
| Oori Kenshi (Tôi) | Tiên Tri Pháp Sư | **tôi** | **ông** | [Nhắc đến: ông ấy / ông ta / ông chú Tiên Tri] Trong lời dẫn truyện hoặc độc thoại luôn dùng nhóm đại từ trên khi nhắc đến Tiên Tri Pháp Sư. |
| Ebina Akinori | Lam Phù Thủy | **tôi** | **Lam Phù Thủy-sama** | Tiếp đón trang trọng với tư cách chủ tiệm; trong suy nghĩ nội tâm gọi cô ấy hoặc Lam Phù Thủy. |
| Lam Phù Thủy | Ebina Akinori | **tôi** | **anh** | Điềm tĩnh, ngắn gọn; tới mua Gremlin giúp 0933 và thanh toán bằng vụn ma thạch. |
| Ebina Akinori | Ebina Shiori (Nhân Ngư Phù Thủy) | **em** | **chị** | Quan hệ chị em ruột; trong tự sự gọi là chị hoặc chị ấy. |
| Ebina Akinori | Vợ của Ebina | **anh** | **em** | Vợ chồng thân mật, bình dân. |
| Vợ của Ebina | Ebina Akinori | **em** | **anh** | Vợ chồng thân mật, bộc trực. |
| Conrad Williams | Lam Phù Thủy | **tôi** | **cô** | Thái độ lịch thiệp, ngoại giao, thoáng say đắm vẻ đẹp của Lam Phù Thủy khi mới gặp. |
| Lam Phù Thủy | Conrad Williams | **tôi** | **anh** | Xã giao lịch sự theo nghi thức ngoại giao nhưng cảnh giác cao độ vì ngoại hình Elf giống Pháp sư vùng Iruma. |
| Conrad Williams | Glenn Grayling | **tôi** | **cậu** | Bạn bè, chiến hữu thân thiết; Conrad tính tình điềm tĩnh, xoa dịu tính nóng nảy của Glenn. |
| Glenn Grayling | Conrad Williams | **tôi** | **cậu** | Bạn bè, chiến hữu vào sinh ra tử; Glenn thẳng thắn, ngang hàng, xưng hô thân mật suồng sã (dùng お前 / gọi thẳng tên Conrad). |
| Mục Ngọc Phù Thủy | Conrad Williams | **tôi** | **anh** | Đại diện phía Nhật Bản đối thoại ngoại giao lịch sự, hòa nhã. |
| Conrad Williams | Mục Ngọc Phù Thủy | **tôi** | **cô** | Sứ giả Mỹ giao tiếp nhã nhặn, lịch thiệp và tôn trọng. |
| Fuyou (Mầm non của Hoa Phù Thủy) | Tri Chu Phù Thủy | **em** | **Nhện-san** | Thân thiện, vui mừng nhờ diệt sâu bọ hộ rễ và lá cây; gọi thân mật là Nhện-san. |
| Tri Chu Phù Thủy | Fuyou (Mầm non của Hoa Phù Thủy) | **chị** | **em** | Dịu dàng, giọng bé gái dễ thương, vui mừng vì con gái của Hoa Phù Thủy không hề sợ mình; gọi thân mật là Fuyou-chan. |
| Oori Kenshi (Tôi) | Nhân Ngư Phù Thủy | **tôi** | **cô** | Kenshi làm phẫu thuật cấp cứu và cho tá túc 6 ngày dù căng thẳng; đối thoại lịch sự khách khí, trong độc thoại dẫn truyện gọi là cô ấy. |
| Thánh nữ Rushe | Lam Phù Thủy | **tôi** | **Lam Phù Thủy** | Lịch sự, dễ gần, hay pha chút tinh nghịch; những câu nói mang màu sắc tôn giáo khiến Lam Phù Thủy không mấy hợp. |
| Thánh nữ Rushe | Glenn Grayling | **tôi** | **Glenn** | Đồng đội trong đội thảo phạt Ma Vương, lịch sự và thân thiện. |
| Tổng thống Hợp chủng quốc Hoa Kỳ | Long Phù Thủy | **tôi** | **Rồng-kun** | Gọi Long Phù Thủy là Rồng-kun với phong thái chính khách Mỹ, đồng ý giao quyền sở hữu mỏ vàng đổi lấy việc chở mình thả vũ khí hạt nhân. |
| Long Phù Thủy | Tổng thống Hợp chủng quốc Hoa Kỳ | **ta** | **ngươi** | Ngang ngược đòi quyền sở hữu mỏ vàng sau khi bay siêu tốc, không hiểu tiếng Anh, đuôi câu mang sắc thái đấy/nhé (なの). |
| Tiên Tri Pháp Sư | Izumi | **tôi** | **cô** | Thường gọi trực tiếp là Izumi-kun; xưng hô cấp trên - cấp dưới lịch sự nhưng rất tin cậy và thân thiết. |
| Izumi | Tiên Tri Pháp Sư | **tôi** | **ngài** | Thường gọi trực tiếp là Tiên Tri-sama kèm kính ngữ lễ phép (vâng, ạ); thầm yêu mến và luôn hết lòng chăm lo cho ông. |
| Tiên Tri Pháp Sư | Long Phù Thủy | **tôi** | **cô** | Thái độ mệt mỏi, thẳng thắn trách mắng khi cô gây rắc rối (có thể gọi là 'Con thằn lằn ngốc này'); trong dẫn truyện gọi là 'cô ta' hoặc 'Long Phù Thủy'. |
| Long Phù Thủy | Tiên Tri Pháp Sư | **ta** | **ông** | Thường gọi trực tiếp là 'Tiên Tri'; giữ giọng tùy hứng, trẻ con với đuôi câu 'đấy / nè / đó' (なの). |
| Long Phù Thủy | Jemmy | **ta** | **ngươi** | Gọi trực tiếp là 'Jemmy' và khi nói với người khác gọi là 'con nhóc này'; rất cưng chiều vì thích mái tóc và Gremlin lấp lánh của bé. |
| Pháp sư vùng Iruma | Cương Thi Phù Thủy | **ta** | **cô** | Tự xưng 'ta' (僕), gọi 'cô' (君) hoặc gọi thẳng bằng danh hiệu 'Cương Thi Phù Thủy' (Chương 84, 85). |
| Cương Thi Phù Thủy | Pháp sư vùng Iruma | **tôi** | **anh** | Gọi thẳng bằng tên 'Iruma' (chương 85); khi gọi trực tiếp (あなた) dùng 'anh'; tôn sùng tài năng và tham vọng của hắn. |
| Pháp sư vùng Iruma | Tri Chu Phù Thủy | **ta** | **cô** | Gọi thẳng bằng danh hiệu Tri Chu Phù Thủy hoặc cô; điều khiển cô ta bằng ma pháp khiển rối (Chương 86). |
| Tri Chu Phù Thủy | Pháp sư vùng Iruma | **tôi** | **anh** | Gọi thẳng bằng tên Iruma trong hội thoại; bị ma pháp khiển rối chi phối nên nói năng nhẹ nhàng, thân cận (Chương 86). |
| Pháp sư vùng Iruma | Fuyou (Mầm non của Hoa Phù Thủy) | **ta** | **nhóc** | Nói giọng bề trên dỗ dành và ra lệnh sau khi hạ ma pháp khiển rối; gọi chung tộc Hoa là các cô (Chương 86). |
| Fuyou (Mầm non của Hoa Phù Thủy) | Pháp sư vùng Iruma | **mình** | **cậu** | Nhìn nhận đối phương như một cậu bé (男の子), sau khi trúng ma pháp khiển rối nói chuyện thân thiện ngang hàng (Chương 86). |
| Pháp sư vùng Iruma | Oori Kenshi (Tôi) | **tôi** | **cậu** | Giả làm bạn thân (親友) để trấn an và sai khiến sau khi hạ ma pháp khiển rối; gọi thẳng theo họ Oori (Chương 86). |
| Oori Kenshi (Tôi) | Pháp sư vùng Iruma | **tôi** | **cậu** | Bị ma pháp khiển rối chi phối và tin đối phương là bạn thân (Chương 86). |
| Pháp sư vùng Iruma | Lam Phù Thủy | **ta** | **cô** | Gọi thẳng bằng danh hiệu Lam Phù Thủy với giọng điềm đạm, thân thiện giả tạo nhưng giễu cợt (Chương 87). |
| Giáo sư Inui | Giáo sư Tsukumozawa | **tôi** | **cô** | Giáo sư lớn tuổi nói chuyện với nữ đồng nghiệp trẻ; thường gọi trực tiếp là Giáo sư Tsukumozawa (Chương 87). |
| Giáo sư Tsukumozawa | Giáo sư Inui | **tôi** | **giáo sư** | Nữ giáo sư trẻ lễ phép, hơi ngại ngùng khi ngồi giữa hai vị giáo sư lớn tuổi có uy tín (Chương 87). |
| Giáo sư Sendo | Giáo sư Tsukumozawa | **tôi** | **cô** | Lịch sự với nữ đồng nghiệp trẻ, gọi trực tiếp là Giáo sư Tsukumozawa (Chương 87). |
| Giáo sư Inui | Lam Phù Thủy | **tôi** | **ngài** | Kính trọng, gọi bằng Lam Phù Thủy-sama (Chương 87). |
| Giáo sư Tsukumozawa | Giáo sư Sendo | **tôi** | **giáo sư** | Nữ giáo sư trẻ lễ phép, hơi ngại ngùng khi ngồi giữa hai vị giáo sư lớn tuổi có uy tín (Chương 87). |
| Truyền Hỏa Phù Thủy đời thứ tư | Lam Phù Thủy | **tôi** | **Lam Phù Thủy-sama** | Kính cẩn, dùng kính ngữ trang trọng; đại từ thay thế trong câu gọi là 'ngài'. |
| Lam Phù Thủy | Truyền Hỏa Phù Thủy đời thứ tư | **tôi** | **cô** | Thái độ trực diện của bậc tiền bối khi đến đòi giải phong ấn Kế Hỏa. |
| Tetsui Yuuma | Lam Phù Thủy | **tôi** | **Lam Phù Thủy-sama** | Kính cẩn, dùng kính ngữ trang trọng; đại từ thay thế trong câu gọi là 'ngài' (Chương 92). |
| Lam Phù Thủy | Tetsui Yuuma | **tôi** | **ông** | Lịch sự, thẳng thắn với chủ sở hữu cao tuổi của Shinagawa Material (Chương 92). |
| Tetsui Yuuma | Oori Kenshi (Tôi) | **tôi** | **anh** | Lịch sự, nhã nhặn; lúc nghi ngờ là 0933 thì gọi là 'ngài', khi nghe tự nhận là người quen thì gọi là 'anh' (Chương 92). |
| Oori Kenshi (Tôi) | Tetsui Yuuma | **tôi** | **Tetsui-san** | [Nhắc đến: Tetsui-san / ông cụ] Lễ phép nhưng lúng túng do ngại giao tiếp (Chương 92). |
| Sekitan | Oori Kenshi (Tôi) | **em** | **anh** | Sau khi thành người (sau Ch 88): xưng 'em', gọi 'anh' hoặc gọi thẳng tên 'Oori' không hậu tố/biệt danh; ngây thơ, thân thiết, cách nói hồn nhiên kiểu trẻ nhỏ (Ch 92, 114). |
| Himori Maya | Yamagami Shouma | **em** | **anh** | Bạn thuở nhỏ, học dưới một khóa; gọi trực tiếp là 'Shouma-kun', thân mật và luôn động viên. |
| Yamagami Shouma | Himori Maya | **anh** | **em** | Bạn thuở nhỏ, coi như em gái; gọi trực tiếp 'Maya' không kính ngữ, dẫn chuyện gọi 'Maya' hoặc 'cô ấy'. |
| Giáo sư Dodo | Yamagami Shouma | **tôi** | **cậu** | Giáo sư hướng dẫn (gọi 'お前'); hay bắt bẻ và trêu chọc nhưng kỳ vọng vào Shouma. |
| Yamagami Shouma | Giáo sư Dodo | **em** | **Giáo sư** | Sinh viên với giáo sư hướng dẫn; kính trọng nhưng hay than phiền vì bị soi mói. |
| Lam Phù Thủy | Yamagami Shouma | **tôi** | **cậu** | Điềm tĩnh, đánh giá cao bài thuyết trình và lịch sự xin bản sao luận văn cùng dữ liệu thí nghiệm. |
| Yamagami Shouma | Lam Phù Thủy | **tôi** | **ngài** | Kính sợ trước huyền thoại sống, lúng túng lễ phép; dẫn chuyện gọi 'Lam Phù Thủy' hoặc 'cô ấy'. |
| Mokutan | Oori Kenshi (Tôi) | **em** | **anh** | Sau khi thành người (sau Ch 88): xưng 'em', gọi 'anh' hoặc gọi thẳng tên 'Oori' không hậu tố/biệt danh; thân thiết, hồn nhiên kiểu trẻ nhỏ; tự nhận tên 'Mokutan Đáng Yêu Quá' và gọi Hiyori là 'Lam Phù Thủy' (Ch 98, 114). |
| Oori Kenshi (Tôi) | Mamono-kun | **tôi** | **anh** | [Nhắc đến: Mamono-kun / anh ấy] Ban đầu gặp ở sông Tama (Ch 99), gọi thẳng theo Soul Name là Mamono-kun; từ Ch 123 chính thức công nhận là người bạn nam đầu tiên trong đời. |
| Mamono-kun | Oori Kenshi (Tôi) | **tôi** | **cậu** | Thái độ lịch sự, nói năng điềm đạm, thường gọi thẳng là Oori-san; từ Ch 123 khẳng định đã coi Oori là bạn. |
| Mamono-kun | Tri Chu Phù Thủy | **tôi** | **cô** | Quen biết từ trước, gọi tôn trọng là Tri Chu Phù Thủy-sama; mong muốn cô cân nhắc lại cuộc điều tra ma vật tại Okutama (Chương 99). |
| Tri Chu Phù Thủy | Mamono-kun | **tôi** | **anh** | Quen biết từ trước; lịch sự từ chối đề nghị điều tra sinh thái ở Okutama, gọi trực tiếp bằng tên kèm kính ngữ Mamono-kun-san và đứng ra đỡ lời giúp Kenshi (Chương 100). |
| Oori Kenshi (Tôi) | Fuyou (khi trưởng thành) | **tôi** | **nhóc** | [Nhắc đến: con bé (đồng nhất từ Ch 90, tránh "em ấy" / "cô ấy")] Giai đoạn trưởng thành (từ Chương 90): đối thoại tự xưng tôi, gọi nhóc hoặc gọi thẳng tên Fuyou. |
| Fuyou (khi trưởng thành) | Oori Kenshi (Tôi) | **con** | **chú** | Giai đoạn trưởng thành (từ Chương 90): vẫn giữ thái độ thân thiết, quấn quýt như trước; đối thoại tự xưng con và gọi Kenshi là chú. |
| Tiến sĩ Ashizawa | Miyabe Kuniaki | **tôi** | **Miyabe-kun** | Cấp trên trực tiếp tại Viện nghiên cứu Oshima; gọi bằng họ kèm hậu tố -kun (Chương 104). |
| Miyabe Kuniaki | Tiến sĩ Ashizawa | **tôi** | **Tiến sĩ Ashizawa** | Cấp dưới lễ phép, dùng kính ngữ (Chương 104). |
| Miyabe Kuniaki | Mamono-kun | **em** | **anh** | Em trai ruột của Miyabe Masakuni; gọi trực tiếp trong hội thoại là Nii-san (theo nguyên tác 兄さん), khi thay đại từ hoặc trong dẫn truyện dùng anh / anh trai (Chương 104). |
| Mamono-kun | Miyabe Kuniaki | **anh** | **em** | Anh trai ruột của Kuniaki; gọi tên Kuniaki hoặc em, ở nhà tháo mặt nạ để làm anh bình thường (Chương 104). |
| Mamono-kun | Lam Phù Thủy | **tôi** | **ngài** | Kính trọng tuyệt đối, gọi trực tiếp là Lam Phù Thủy-sama; quỳ dập đầu cầu xin cứu Gazer-kun (Chương 106). |
| Lam Phù Thủy | Mamono-kun | **tôi** | **anh** | Lạnh lùng, khó chịu vì anh nuôi giấu ma vật hạng Giáp 1; chấp nhận phương án của Oori nhưng cảnh cáo anh nhớ lời hứa (Chương 106). |
| Huyễn Ảnh Pháp Sư | Tế Thạch Phù Thủy | **tôi** | **Sazarei-shi** | Bạn chung hội doujinshi cách biệt tuổi tác; đối thoại ngang hàng thân mật, thường gọi bằng bút danh Sazarei-shi (khi đùa gọi bà già); trong dẫn truyện gọi cô ấy hoặc Sazarei-shi. |
| Tế Thạch Phù Thủy | Huyễn Ảnh Pháp Sư | **tôi** | **Maboro-shi** | Giọng nói đều đều, bản tính NEET vẽ doujinshi; đối thoại ngang hàng, gọi bằng bút danh Maboro-shi (khi tức giận vì bị gọi bà già thì đòi gọi chị gái và gọi đối phương là nhóc con). |
| Mamono-kun | Ohinata Kei | **tôi** | **Kei-san** | Lịch sự, trân trọng; Ch 110 mới gặp gọi Giáo sư Ohinata, từ Ch 123 chuyển sang gọi thân mật bằng tên là Kei-san và nhận hai người hiện là bạn bè. |
| Ohinata Kei | Mamono-kun | **tôi** | **Mamono-kun-san** | Lần đầu gặp trực tiếp tại xưởng của Kenshi; lịch sự, khiêm tốn, xưng tôi và gọi Mamono-kun-san (Chương 110) |
| Mokutan | Gazer-kun | **mình** | **cậu** | Lần đầu gặp mặt tại nhà Kenshi; Mokutan trò chuyện thân thiện ngang hàng kiểu trẻ nhỏ, Gazer-kun chỉ đáp bằng tiếng kêu (Chương 110) |
| Mamono-kun | Mokutan | **tôi** | **Mokutan-san** | Lịch sự, vui vẻ chiều theo chơi đấu kiếm giả cùng Mokutan trong buổi thí nghiệm tại Okutama (Chương 111). |
| Mokutan | Mamono-kun | **em** | **Mamono-kun** | Hồn nhiên kiểu trẻ nhỏ, gọi thẳng tên và chơi đấu kiếm giả với Mamono-kun (Chương 111). |
| Kobayashi Kento | Kousagi Miminaga | **em** | **chị** | Gọi chị (お姉さん) lễ phép, cảm kích và rung động sau khi được cứu trên đảo Sado (Chương 113). |
| Kousagi Miminaga | Kobayashi Kento | **chị** | **nhóc** | Gọi là nhóc khi nguyên tác dùng 少年 và gọi em khi nguyên tác dùng 君; thái độ chín chắn, điềm tĩnh, ân cần che chở (Chương 113). |
| Nhân Ngư Phù Thủy | Oori Kenshi (Tôi) | **tôi** | **anh** | Sau 80 năm đã nói được từng cụm từ ngắn ngắt quãng; rất biết ơn Kenshi và thường gọi anh là bác sĩ (せんせい - người từng phẫu thuật cấp cứu cứu mạng cô) (Chương 114) |
| Oori Kenshi (Tôi) | Mokutan | **anh** | **em** | [Nhắc đến: con bé / Mokutan (thay cho 'em ấy')] Sau khi thành người (sau Ch 88): đối thoại trực tiếp xưng 'anh', gọi 'em' (hoặc gọi thẳng tên/biệt danh); trong dẫn truyện/độc thoại gọi 'con bé' hoặc 'Mokutan', không dùng 'em ấy' (Ch 98, 114, 115). |
| Oori Kenshi (Tôi) | Sekitan | **anh** | **em** | [Nhắc đến: con bé / Sekitan (thay cho 'em ấy')] Sau khi thành người (sau Ch 88): đối thoại trực tiếp xưng 'anh', gọi 'em' (hoặc gọi thẳng tên/biệt danh); trong dẫn truyện/độc thoại gọi 'con bé' hoặc 'Sekitan', không dùng 'em ấy' (Ch 92, 114, 115). |
| Oori Kenshi (Tôi) | Tsubaki | **anh** | **em** | [Nhắc đến: con bé / Tsubaki (thay cho 'em ấy')] Sau khi thành người (sau Ch 88): đối thoại trực tiếp xưng 'anh', gọi 'em' (hoặc gọi thẳng tên/biệt danh); trong dẫn truyện/độc thoại gọi 'con bé' hoặc 'Tsubaki', không dùng 'em ấy' (Ch 114, 115). |
| Tsubaki | Oori Kenshi (Tôi) | **em** | **anh** | Sau khi thành người (sau Ch 88): xưng 'em', gọi 'anh' hoặc gọi thẳng tên 'Oori'/biệt danh (Ch 114). |
| Acchan | Odecchi | **mình** | **cậu** | Nhóm ba kẻ trộm biến hình chồn tuyết; giọng cậu bé lém lỉnh, gọi trực tiếp biệt danh 'Odecchi'. |
| Odecchi | Acchan | **mình** | **cậu** | Nhóm ba kẻ trộm biến hình chồn tuyết; giọng cậu bé nhút nhát, lắp bắp. |
| Bokkun | Acchan | **mình** | **cậu** | Nhóm ba kẻ trộm biến hình chồn tuyết; giọng cậu bé điềm tĩnh, gọi trực tiếp biệt danh 'Acchan' và gọi chung cả nhóm là 'tụi mình'. |
| Acchan | Bokkun | **mình** | **cậu** | Nhóm ba kẻ trộm biến hình chồn tuyết; gọi trực tiếp biệt danh 'Bokkun'. |
| Oori Kenshi (Tôi) | Băng Siêu Trộm Chồn Tuyết (Bokkun, Acchan, Odecchi) | **tôi** | **mấy đứa** | [Nhắc đến: ba con chồn tuyết / mấy đứa nhóc / chúng] Coi như đám nhóc láu cá nhưng đáng yêu vì là fan ruột trượng 0933; gọi trực tiếp biệt danh khi nói riêng (Ch 117). |
| Băng Siêu Trộm Chồn Tuyết (Bokkun, Acchan, Odecchi) | Oori Kenshi (Tôi) | **cháu** | **chú** | Gọi 'chú' hoặc 'ông chú' (オジサン), xưng 'cháu' (số nhiều 'bọn cháu'); sợ tài cù léc của Kenshi và là fan cuồng trượng 0933 nhưng chưa biết Kenshi là 0933 (Ch 117). |
| Lam Phù Thủy | Băng Siêu Trộm Chồn Tuyết (Bokkun, Acchan, Odecchi) | **tôi** | **mấy đứa** | Giọng nghiêm khắc, dứt khoát; gọi 'mấy đứa nhỏ' khi tập hợp và ra giao kèo ký tặng đổi lấy lời thề bỏ chuyện xấu (Ch 117). |
| Băng Siêu Trộm Chồn Tuyết (Bokkun, Acchan, Odecchi) | Lam Phù Thủy | **em** | **Lam Phù Thủy** | Hâm mộ cuồng nhiệt như gặp thần tượng, gọi danh hiệu 'Lam Phù Thủy', xưng 'em' (số nhiều 'bọn em') (Ch 117). |
| Bokkun | Odecchi | **mình** | **cậu** | Nhóm ba kẻ trộm biến hình chồn tuyết; gọi trực tiếp biệt danh 'Odecchi' (Ch 117). |
| Odecchi | Bokkun | **mình** | **cậu** | Nhóm ba kẻ trộm biến hình chồn tuyết; gọi trực tiếp biệt danh 'Bokkun' (Ch 117). |
| Bokuta | Shirokarasu đời thứ ba (Nishiura Kisuke) | **em** | **ông chủ** | Trẻ mồ côi được Watarikarasu nuôi dạy; gọi là ông chủ (オヤジさん), xưng em (số nhiều bọn em), lễ phép nhưng hay khéo miệng bào chữa (Ch 118). |
| Odemaru | Shirokarasu đời thứ ba (Nishiura Kisuke) | **em** | **ông chủ** | Trẻ mồ côi bị nhiễm khẩu khí ngô nghê từ gã đàn em cứu mình; gọi là ông chủ (オヤジさん), khi nói với ông chủ xưng em (chỉ dùng tui khi nói ngang hàng với bạn bè) và hay thêm đuôi đó (Ch 117–118). |
| Atsushi | Shirokarasu đời thứ ba (Nishiura Kisuke) | **em** | **ông chủ** | Trẻ mồ côi láu cá, giọng điệu giang hồ đường phố (アッシ, っス); gọi là ông chủ (オヤジさん), xưng em (số nhiều bọn em) (Ch 117–118). |
| Shirokarasu đời thứ ba (Nishiura Kisuke) | Băng Siêu Trộm Chồn Tuyết (Bokuta, Odemaru, Atsushi) | **—** | **mấy đứa** | [Nhắc đến: ba chú chồn tuyết / ba đứa / chúng] Trong thoại quát mắng hay gọi là đồ ngu/đồ ngốc/đồ đần và ẩn đại từ tự xưng theo nguyên tác; bên ngoài nghiêm khắc nhưng rất bảo bọc và lo cho tương lai ba đứa (Ch 118). |
| Shirokarasu đời thứ ba (Nishiura Kisuke) | Gã đội trưởng đàn em (舎弟頭) | **tao** | **mày** | Lạnh lùng, áp đảo tuyệt đối; sẵn sàng đánh thẳng mặt khi đàn em vượt quyền góp ý chuyện nuôi dạy đám trẻ (Ch 118). |
| Gã đội trưởng đàn em (舎弟頭) | Shirokarasu đời thứ ba (Nishiura Kisuke) | **em** | **ông chủ** | Đàn em cấp cao trong Watarikarasu; xưng em, gọi ông chủ; lúc đầu cười cợt trêu chọc nhưng lập tức cúi đầu phục tùng khi bị đánh cảnh cáo (Ch 118). |
| Oori Kenshi (Tôi) | Yamagami Shouma | **tôi** | **Yamagami** | [Nhắc đến: Yamagami / cậu ta] Trao đổi thư từ thường xuyên về linh kiện chính xác, Gremlin Ma Vương và thiết kế máy tính ma lực; tuyệt đối tránh gặp mặt hay nghe giọng vì sợ vận xui giống Giáo sư Handa (Ch 120). |
| Conrad Williams | Địa Ngục Phù Thủy | **tôi** | **Địa Ngục Phù Thủy** | Đồng đội lâu năm lịch thiệp; khi cần đại từ gọi 'cô', lúc đùa kiểu hàng hải/quân đội gọi 'thuyền trưởng' (キャプテン) hoặc 'thưa sếp' (マム). |
| Địa Ngục Phù Thủy | Conrad Williams | **tôi** | **Conrad** | Thân mật thoải mái kiểu đồng đội lâu năm; khi cần đại từ gọi 'anh'. |
| Kanzaki Houseki | Tri Chu Phù Thủy | **tôi** | **ngài** | [Nhắc đến: CEO / Tri Chu Phù Thủy / cô] Gọi trực tiếp là Tri Chu Phù Thủy-sama với kính ngữ lễ phép; mang ơn sâu nặng và hết mực nể trọng. |
| Tri Chu Phù Thủy | Kanzaki Houseki | **tôi** | **anh** | [Nhắc đến: Kanzaki-san] Gọi trực tiếp là Kanzaki-san bằng giọng dịu nhẹ, ngập ngừng và gần gũi với cấp dưới. |
| Jemmy | Lam Phù Thủy | **tôi** | **Lam Phù Thủy-sama** | Kính trọng, lịch thiệp như phụ tá kế nhiệm vị trí của Zaizen bên cạnh Long Phù Thủy (Ch 127). |
| Lam Phù Thủy | Jemmy | **tôi** | **Jemmy** | [Nhắc đến: Jemmy / con bé có mái tóc nhiều màu (Ch 116)] Quen biết từ lúc Jemmy còn nhỏ (80 năm trước), đối thoại thân mật, gọi thẳng tên. |
| Jemmy | Long Phù Thủy | **tôi** | **Drago** | Gọi thân mật bằng biệt danh Drago, dùng giọng lịch sự nhẹ nhàng để nhắc nhở và kìm hãm tính tham lam của Long Phù Thủy (Ch 127); thường lược đại từ ngôi hai trong câu. |
| Hatobato | Lam Phù Thủy | **ta** | **cô** | Thái độ tao nhã, lịch thiệp, ngữ khí hơi cổ điển (tránh cổ trang Trung Quốc); nhắc đến là người nóng tính (御仁); xưng ta gọi cô khi đối thoại trực tiếp (từ Ch 130); từng gọi là Hiyori-san (ヒヨリ氏) nhưng từ Ch 131 đổi sang gọi là Lam Phù Thủy-san (青の魔女氏) theo yêu cầu của Hiyori. |
| Lam Phù Thủy | Hatobato | **tôi** | **ông** | Cảnh giác cao độ khi nhận ra đối phương nói ngôn ngữ lạ tự truyền nghĩa vào đầu; lên giọng chất vấn danh tính (gốc JP dùng 貴様, đã chốt gọi ông). |
| Oori Kenshi (Tôi) | Hatobato | **tôi** | **ông** | [Nhắc đến: Hatobato-san / ông ấy / quý ông lớn tuổi] Ngoại lệ riêng của nhân vật: gọi trực tiếp và dẫn chuyện là Hatobato-san dù bản gốc JP dùng ハトバト氏 (không áp dụng cho nhân vật khác); tôn trọng tài nghệ chế tác bậc thầy của đối phương (từ Ch 130). |
| Hatobato | Oori Kenshi (Tôi) | **ta** | **cậu** | Thái độ tao nhã, lịch thiệp, tôn trọng tài nghệ thợ thủ công (gốc JP dùng 吾輩 / 貴兄 / 大利氏); ngoại lệ riêng: gọi theo họ là Oori-san (thay cho cậu Oori dù gốc dùng 大利氏), gọi chung Oori và Hiyori là hai người (貴兄ら) (Ch 130). |
| Tế Thạch Phù Thủy | Hatobato | **tôi** | **Shin-shi** | Giọng phẳng, thẳng thắn; lúc đầu gọi ông (アンタ), sau đặt biệt danh Shin-shi khi đối phương không xưng tên và giảng bài BL ngay trước cửa (Ch 135). |
| Hatobato | Tế Thạch Phù Thủy | **ta** | **Sazarei-shi** | Thái độ lịch thiệp, cổ điển kiểu quý ông (吾輩 / である); lúc mới gặp gọi 'cô gái trẻ' (お嬢さん), khi trao đổi tên gọi 'Tế Thạch Phù Thủy' rồi 'Sazarei-shi' (Ch 135). |
| Kinrenka | Lam Phù Thủy | **tôi** | **cô** | Xưng hô ngang hàng người siêu việt, lịch thiệp, thường gọi là Lam Phù Thủy (Ch 138). |
| Lam Phù Thủy | Kinrenka | **tôi** | **cô** | Xưng hô ngang hàng, thẳng thắn, thường gọi thẳng tên Kinrenka; thỏa thuận đấu thay lấy gỗ làm trượng (Ch 138). |
| Kinrenka | Oori Kenshi (Tôi) | **tôi** | **Oori** | Lần đầu gặp ở Vũ Hán, gọi thẳng tên Oori; sau khi biết chứng sợ giao tiếp của anh đã đeo mặt nạ gỗ để nói chuyện (Ch 138). |
| Oori Kenshi (Tôi) | Kinrenka | **tôi** | **cô** | [Nhắc đến: Kinrenka / cô ấy] Đối thoại lịch sự pha lúng túng, giữ cảnh giác nhẹ với hệ giá trị của tộc Hoa Phù Thủy (Ch 138). |
| Lam Phù Thủy | Tsubaki | **chị** | **em** | Gọi thẳng tên 'Tsubaki' hoặc 'em' (cho お前); sau khi hóa người thống nhất xưng 'chị' - gọi 'em' với cả ba chị em kỳ giông lửa (Ch 139). |
| Tsubaki | Lam Phù Thủy | **em** | **Lam Phù Thủy** | Gọi thẳng 'Lam Phù Thủy', tự xưng 'em'; coi là đồng loại trong đàn, ghen tị vì được Oori xoa đầu (Ch 139). |
| Lam Phù Thủy | Mokutan | **chị** | **em** | Gọi thẳng tên 'Mokutan' hoặc 'em'; sau khi hóa người thống nhất xưng 'chị' - gọi 'em' với cả ba chị em kỳ giông lửa. |
| Mokutan | Lam Phù Thủy | **em** | **Lam Phù Thủy** | Gọi thẳng 'Lam Phù Thủy', tự xưng 'em' (Ch 98). |
| Lam Phù Thủy | Sekitan | **chị** | **em** | Gọi thẳng tên 'Sekitan' hoặc 'em'; sau khi hóa người thống nhất xưng 'chị' - gọi 'em' với cả ba chị em kỳ giông lửa. |
| Sekitan | Lam Phù Thủy | **em** | **Lam Phù Thủy** | Gọi thẳng 'Lam Phù Thủy', tự xưng 'em'. |
