# Cơ Sở Dữ Liệu Nhân Vật (Characters Database)

> [!TIP]
> **Lưu ý kiến trúc:** File này thuần túy là Database tra cứu danh xưng. Toàn bộ quy tắc đặt tên và phiên âm xem tại 👉 `.agents/references/style-guide.md` (Mục 10). Script `context_matcher.py` sẽ tự động quét file này để trích xuất nhân vật theo từng chương.

| Tên gốc (JP / Romaji) | Tên dịch chuẩn | Vai trò / Đặc điểm nhận dạng |
|---|---|---|
| 大利 賢師 (Oori Kenshi) / 0933 / 大利 / 俺 / オーリ | Oori Kenshi / Tôi (Nhân vật chính) / Oori | Thợ thủ công sống ẩn dật tại Okutama, chuyên chế tác trượng phép và phụ kiện từ ma thạch. |
| 青梅の魔女 / 青の魔女 / 青山ヒヨリ / ヒヨリ / ヒヨちゃん / 蓝仙 / 藍仙 | Phù Thủy Ome / Lam Phù Thủy / Aoyama Hiyori / Hiyo-chan / Lam Tiên | Cựu người mẫu học sinh, người cai quản Ome; dùng ma thạch lam thi triển ma pháp băng; đối tác của Kenshi. |
| 目玉の魔女 (Medama no Majo) | Mục Ngọc Phù Thủy | Phù thủy vô tư lự, người điều phối Hội Đồng Phù Thủy Tokyo; sử dụng các sử ma hình con mắt. |
| 入間の魔法使い (Iruma no Mahoutsukai) | Pháp sư vùng Iruma | Pháp sư phản diện tại Saitama, từng mưu đồ đảo chính và đã bị Lam Phù Thủy tiêu diệt. |
| 吸血の魔法使い (Kyuuketsu no Mahoutsukai) / 高峯 | Hấp Huyết Pháp Sư / Hấp Huyết / Takamine | Cố pháp sư Tokyo giỏi chính trị, người lập quy hoạch quản lý Tokyo và tổ chức nghiên cứu ma pháp ngữ; đã hy sinh. |
| 継火の魔女 (Tsugibi no Majo) / 継火 / 卑猥の魔女 | Kế Hỏa Phù Thủy / Kế Hỏa / Phù Thủy Đồi Bại | Phù thủy cai quản quận Shinagawa, biến dị thành tiểu tiên lửa nhỏ cỡ lòng bàn tay; sáng tạo câu chú then chốt Jin Ga; tính cách hiểu chuyện, am hiểu sâu sắc hóa học. |
| 八王子の魔女 (Hachioji no Majo) | Phù thủy xứ Hachioji | Cố phù thủy cai quản Hachioji, sở hữu xích phong ấn trói buộc; qua đời vì bệnh nấm trong đại dịch. |
| 世田谷の魔女 (Setagaya no Majo) | Phù thủy xứ Setagaya | Phù thủy cai quản quận Setagaya, đào tẩu khi quái thú tấn công. |
| 未来視の魔法使い / 未来視 (Miraishi no Mahoutsukai) | Tiên Tri Pháp Sư / Tiên Tri | Pháp sư cai quản quận Bunkyo, nhìn thấy tương lai; phụ trách chống nạn đói; khi dùng phép dễ bị thoái lui tính trẻ con. |
| 花の魔女 (Hana no Majo) | Hoa Phù Thủy | Phù thủy cai quản quận Arakawa và Taito, người sở hữu ma pháp phì nhiêu gốc. |
| 江戸川の魔女 (Edogawa no Majo) | Phù thủy xứ Edogawa | Cố phù thủy từng cai quản Edogawa, bị tên pháp sư vùng Iruma sát hại để đoạt ma thạch. |
| 大日向 慧 (Ohinata Kei) / 大日向教授 / オコジョ教授 / オコジョ先生 / 大日向学長 / オコジョちゃん / 大日向センセー / 慧さん / 慧ちゃん | Ohinata Kei / Giáo sư Ohinata / Giáo sư Chồn Tuyết / Chồn Tuyết-sensei / Hiệu trưởng Ohinata / Chồn Tuyết-chan / Ohinata-sensei / Kei-san / Kei-chan | Thần đồng ngôn ngữ học 12 tuổi; bị biến thành chồn tuyết (sau hồi phục dạng bé gái tai thú); Hiệu trưởng Đại Học Ma Pháp Tokyo. |
| 大日向 聡一 (Ohinata Souichi) | Ohinata Souichi | Cha quá cố của Kei, cựu giáo sư ngôn ngữ học, người sáng lập tổ nghiên cứu ma pháp ngữ. |
| 吉田助教 (故・吉田助教) | Cố Trợ lý Giáo sư Yoshida | Thành viên quá cố của nhóm nghiên cứu ma pháp ngữ, tác giả 'Giả thuyết Yoshida'. |
| アレイスター・クロウリー (Aleister Crowley) | Aleister Crowley | Ma thuật sư lịch sử thế kỷ 20, nguồn cảm hứng đặt tên cho trượng Aleister. |
| 人魚の魔女 (Ningyo no Majo) / 人魚さん | Nhân Ngư Phù Thủy / Nhân Ngư-san | Phù thủy Tokyo bị suy giảm trí tuệ do hợp nhất với lươn điện, phụ trách khôi phục thủy sản Vịnh Tokyo. |
| 竜の魔女 (Ryuu no Majo) / ドラゴ | Long Phù Thủy / Drago | Phù thủy dạng rồng đỏ khổng lồ 7m có túi bụng kangaroo; tính tùy hứng, mê báu vật; phụ trách không vận các Ma Thuật Sư; đã bắt cóc Kenshi về tổ. |
| ゾンビの魔女 (Zombie no Majo) | Cương Thi Phù Thủy | Phù thủy sở hữu ma pháp nô dịch tử giả (điều khiển cơ thể người chết não). |
| 財前 金太郎 (Zaizen Kintarou) / 財前 | Zaizen Kintarou | Người đàn ông hơi béo mặc âu phục phụ trách hành chính/nội chính tại địa bàn của Long Phù Thủy; cựu tù nhân từng bị bắt cóc vì tên nghe may mắn. |
| 半田 作之助 (Handa Sakunosuke) / 半田教授 | Handa Sakunosuke / Giáo sư Handa | Cựu thợ sửa ống nước ở Saitama, sinh viên khoa Ngôn ngữ học; người nảy ra ý tưởng van Tesla và trở thành Giáo sư khoa Công nghệ Gremlin của Đại Học Ma Pháp Tokyo. |
| 地獄の魔女 (Jigoku no Majo) / ユイ / ユイちゃん / 角の人 | Địa Ngục Phù Thủy / Yui / Yui-chan / Người Có Sừng | Phù thủy cai quản quận Adachi; thân hình hộ pháp cao trên 1m9, có hai sừng, mặc áo tokkoufuku kiểu nữ quái xế; bị ma lực bạo phát suốt hai năm rưỡi và được giải thoát nhờ trượng phép do Kenshi chế tác; bị đồn là phù thủy ăn thịt người. |
| 鴉の魔法使い (Karasu no Mahoutsukai) | Quạ Pháp Sư | Cố pháp sư Tokyo, hy sinh trong cuộc đảo chính do tên pháp sư vùng Iruma phát động. |
| 流星の魔法使い (Ryuusei no Mahoutsukai) | Lưu Tinh Pháp Sư | Cố pháp sư Tokyo, hy sinh trong cuộc đảo chính do tên pháp sư vùng Iruma phát động. |
| 荒川の魔法使い (Arakawa no Mahoutsukai) / 魔剣の魔法使い | Pháp sư vùng Arakawa / Ma Kiếm Pháp Sư | Cựu pháp sư từng cai quản quận Arakawa, sau khi tham gia dẹp loạn cuộc đảo chính Iruma đã trở về quê nhà, nhường địa bàn cho Hoa Phù Thủy. |
| 煙草の魔女 (Tabako no Majo) | Yên Thảo Phù Thủy | Phù thủy cai quản thành phố Hamura, người từng đòi quyền sở hữu xác Đại Quái Thú ngã xuống trên địa bàn của mình. |
| 板橋の魔女 (Itabashi no Majo) | Phù thủy xứ Itabashi | Cố phù thủy cơ động tác chiến của Hội Đồng Phù Thủy Tokyo; qua đời vì bệnh nấm trong đại dịch. |
| 小金井の魔女 (Koganei no Majo) | Phù thủy xứ Koganei | Cố phù thủy qua đời thời kỳ đầu thảm họa Gremlin; chủ nhân nguyên bản của ma pháp nguyền chết. |
| 垂田 紀見 (Dareda Kimi) / 垂田 | Dareda Kimi / Dareda | Cựu vận động viên điền kinh cấp hai bị chấn thương chân do tai nạn giao thông; thành viên Đội Cảnh bị Quận Minato (xạ thủ dùng nỏ); người đam mê nghiên cứu ma vật, trượng phép; đóng vai trò bình chứa ma lực và cầm trượng tiêu điểm kích hoạt ma pháp nguyền chết tiêu diệt thủ lĩnh ma vật, góp công tái chiếm Tháp Tokyo. |
| 京極 大和 (Kyogoku Yamato) | Kyogoku Yamato | Người đàn ông vạm vỡ, thủ khoa Khoa Chiến đấu Đại Học Ma Pháp Tokyo; chỉ huy hiện trường chiến dịch tái chiếm quận Minato; sử dụng Huyết Trượng Vampir. |
| 小林 (Kobayashi) | Kobayashi | Thành viên Đội Nghi thức Ma pháp trong chiến dịch tái chiếm quận Minato, ban đầu được giao giữ trượng tiêu điểm. |
| 墨田の魔女 (Sumida no Majo) | Phù thủy xứ Sumida | Cố phù thủy cai quản quận Sumida, qua đời vì bệnh nấm trong đại dịch. |
| 佐々木三曹 (Sasaki Sansou) | Trung sĩ Sasaki | Quân nhân thuộc Đội Cảnh bị quận Bunkyo, tiếp nhận thuốc đặc trị đưa vào phòng hồi sức tích cực. |
| 変異学科の教授 | Cố Giáo sư Khoa Biến dị | Giáo sư Đại Học Ma Pháp Tokyo, qua đời vì bệnh nấm trong đại dịch. |
| 魔法言語学科の助教授 | Cố Phó giáo sư Khoa Ngôn ngữ Ma pháp | Phó giáo sư Đại Học Ma Pháp Tokyo, qua đời vì bệnh nấm trong đại dịch. |
| 大狼オキャク (Oorou Okyaku) | Okyaku / Đại Lang Okyaku | Pháp sư thuộc Hiệp hội Thợ săn Tohoku, thợ săn Matagi sử dụng mật ngữ núi rừng; đặc phái viên được phái tới Tokyo hỗ trợ phục hưng sau đại dịch nấm. |
| 大熊イタズ (Ooguma Itazu) | Itazu / Đại Hùng Itazu | Người đứng đầu Hiệp hội Thợ săn Tohoku, ông nội của Okyaku; một thợ săn già cứng cỏi và bảo thủ. |
| 博田先生 (Hakuta-sensei) | Thầy Hakuta | Giáo viên hướng dẫn ma pháp phì nhiêu do Hội Đồng Phù Thủy Tokyo cử đến hỗ trợ Tohoku, người có uy tín lớn giúp cứu cả cộng đồng Tohoku thoát nạn đói. |
| 火継の魔女 (Hitsugi no Majo) / 日森 | Truyền Hỏa Phù Thủy / Himori | Em gái của Kế Hỏa Phù Thủy; người thừa kế vị trí của chị làm người bảo hộ quận Shinagawa; sở hữu lượng ma lực đỉnh cao của nhân loại và sử dụng Hỏa Thủ Nãi Trượng để bảo hộ địa bàn. |
| 白鴉 (Shirokarasu) | Shirokarasu | Nữ thủ lĩnh của đường dây buôn bán chợ đen Watarikarasu tại quận Suginami; cựu tiếp viên phục vụ đêm tại Shinjuku; mưu mô, sắc sảo nhưng rất biết lượng sức mình trước các thực thể siêu việt; người bảo trợ trại trẻ mồ côi. |
| さざれ石の魔女 (Sazareishi no Majo) / サザレイ氏 / さざれ石 | Tế Thạch Phù Thủy / Sazarei-shi / Tế Thạch | Phù thủy cai quản quận Suginami; bản tính NEET chính hiệu từ trước thảm họa, suốt ngày cắm chốt trong quán net truyện tranh; dùng ma pháp tạo ra các Golem người đá để thay mình tiêu diệt ma vật; cực ghét bị ai lên lớp dạy đời. |
| 蜘蛛の魔女 (Kumo no Majo) / 蜘蛛さん / 御簾御前 (Misu Gozen) | Tri Chu Phù Thủy / Nhện-san / Quý bà sau bức màn | Phù thủy sở hữu ma pháp tạo vải tơ nhện quý hiếm, từng được dùng làm vật phẩm giao dịch vô giá tại thế giới ngầm. |
| 茂布 (Mobu) | Mobu | Tên côn đồ cơ bắp cao gần 2m ngu ngốc mặc âu phục chật ních; liều lĩnh lẻn vào nhà Truyền Hỏa Phù Thủy trộm trượng Witch of Flame của Kế Hỏa Phù Thủy rồi đem bán cho Shirokarasu; đã bị Moeka hạ sát trong phòng két sắt. |
| モエカ (Moeka) | Moeka | Nữ cận vệ mặt búp bê đáng yêu của Shirokarasu; xuất thân từ vùng đất đẫm máu Saitama, tay đao búa thiện chiến hàng đầu của Watarikarasu. |
| モクタン、セキタン、ツバキ (Mokutan, Sekitan, Tsubaki) | Mokutan, Sekitan, Tsubaki | Ba chú kỳ giông lửa do Kế Hỏa và Lam Phù Thủy sinh ra; được Kenshi cấy Gremlin thuần dưỡng và đặt tên theo món khoái khẩu (Than củi, Than đá, Dầu hoa trà); nuôi trong lò phản xạ làm thợ rèn. |
| 村雲 雁弥 (Murakumo Kariya) / 狩人ムラクモ | Murakumo Kariya / Thợ săn Murakumo | Pháp sư giấu nghề, cựu nhân viên quán ăn mê hái rau rừng; nhân viên trực đài quan sát núi Nishi-Azuma; sở hữu ma pháp xạ kích cung tên vàng vô hình cực mạnh (tầm xa 20km); thầm yêu Usagi Itsuwara và đã bắn hạ Daidarabotchi để cứu Okyaku rồi quyết định mang bí mật xuống mồ. |
| 兎イツワラ (Usagi Itsuwara) | Usagi Itsuwara | Nữ phù thủy duy nhất và là người duy nhất không cùng huyết thống trong Hiệp hội Thợ săn Tohoku; tai thỏ, tóc hồng, tính tình hoạt bát, đáng yêu; sở hữu ma pháp cường hóa và ban phước; vị hôn thê của Okyaku. |
| 氈鹿アオケラ (Kamoshika Aokera) | Kamoshika Aokera / Aokera | Pháp sư thuộc Hiệp hội Thợ săn Tohoku, sở hữu ma pháp bão tố/lốc xoáy khổng lồ thổi bạt độc khí của Daidarabotchi. |
| 石矢 (Ishiya) | Ishiya | Bác sĩ ma pháp tại bệnh viện lớn ở quận Chiyoda; người sử dụng kỹ thuật Niệm Chú Đường Vòng từ thấu thị ma pháp của Mục Ngọc Phù Thủy để chẩn đoán bệnh cho Kenshi. |
| フヨウ / 花の魔女の子株 (Fuyou / Hana no Majo no Kokabu) | Fuyou / Mầm non của Hoa Phù Thủy | Con gái thứ hai của Hoa Phù Thủy; tên đặt theo hoa phù dung (芙蓉); mang hình hài bé gái với nửa thân trên là người, nửa thân dưới là lá và cánh hoa; tóc xanh dài cài hoa đỏ; được mẹ gửi đến Okutama để cắm rễ và sống cùng Kenshi. |
| 清水 (Shimizu) | Shimizu | Nhân viên thuộc tổ truyền tin của Tiên Tri Pháp Sư tại Tòa thị chính quận Bunkyo. |
| 木和田 | **Kiwada** | Nữ phù thủy nửa người nửa ngựa của Băng Arataki, khoảng 40 tuổi, cầm ma thạch dùng đao và không hành ma pháp |
| 七瀬 七海 (Nanase Nanami) / 七瀬助教授 | **Nanase Nanami / Phó giáo sư Nanase** | Phó giáo sư Khoa Ngôn ngữ Ma pháp, Đại Học Ma Pháp Tokyo; dùng ma pháp giả chết ẩn nấp thu thập tin tức khi trường bị tấn công và thẳng thắn thức tỉnh Lam Phù Thủy. |
| 荒瀧虎太郎 (Arataki Kotarou) | **Arataki Kotarou** | Thủ lĩnh đời thứ hai và Cố vấn của Băng Arataki, anh trai của Kojirou; người vạch mưu lược thâu tóm Hiệp ước Hồ Biwa và tấn công Tokyo; bị Murakumo Kariya bẻ cổ tiêu diệt trên đường trốn chạy về phía bắc. |
| 荒瀧虎次郎 (Arataki Kojirou) | **Arataki Kojirou** | Thủ lĩnh đời thứ ba của Băng Arataki, em trai của Kotarou và là nhân tình của Kiwada Youko; pháp sư thức tỉnh ma pháp khế ước và thể chất cường tráng; tử trận tại Đại Học Ma Pháp Tokyo dưới tay Lam Phù Thủy. |
| 海老名昭典 (Ebina Akinori) | **Ebina Akinori** | Chủ tiệm bán buôn Gremlin 'Đá ma pháp Ebina' tại chợ đầu mối trung ương quận Minato; em trai ruột của Ebina Shiori (Nhân Ngư Phù Thủy). |
| 海老名汐梨 (Ebina Shiori) | **Ebina Shiori** | Tên thật của Nhân Ngư Phù Thủy, chị gái ruột của Ebina Akinori; nguyên nhân viên thủy cung, dung hợp với lươn điện trong thảm họa Gremlin. |
| ワルディフリード・クヴァント (Waldifried Quant) / クヴァント教授 / クヴァント | **Waldifried Quant (Giáo sư Quant)** | Giáo sư kế nhiệm Giáo sư Handa tại Khoa Công nghệ Gremlin của Đại Học Ma Pháp Tokyo; am hiểu hình học và nghề mộc mỹ nghệ, người đề xuất ý tưởng Xích Gremlin. |
| 山上翔 (Yamagami Shou) | **Yamagami Shou** | Thành viên Đội cảnh vệ quận Kita; người giữ kỷ lục ma lực ban đầu thấp nhất nhân loại (0.2K), sau khi hợp tác với Khoa Biến dị đã rèn luyện ma lực vượt mốc 25K và nhận được Trượng Hiền Giả cùng trượng phép 0933 có Vòng nén ma pháp kiểu Quant. |
| 鶴弥修一 (Tsuruya Shuuichi) | **Tsuruya Shuuichi** | Bạn thuở nhỏ và bạn thân chí cốt của Yamagami Shou; át chủ bài của Đội cảnh vệ quận Kita, có thể bắn liên tiếp 24 phát Bắn đi (A-a-a). |
| 北の魔女 (Kita no Majo) | **Phù Thủy Phương Bắc** | Phù thủy 12 tuổi nhỏ tuổi nhất Hội đồng Phù thủy Tokyo, cai quản quận Kita; từng bị Pháp sư vùng Iruma điều khiển bằng ma pháp khiển rối thời kỳ đầu thảm họa, sở trường điều khiển quỹ đạo quả cầu sáng trắng của câu chú Bắn nát đi (Dau-a-a). |
| コンラッド・ウィリアムズ (Conrad Williams) / コンラッド | **Conrad Williams** | Tổng đội trưởng Đơn vị đối phó Ma Vương thuộc Bộ Quốc phòng Mỹ; pháp sư chủng tộc Elf tóc vàng mắt xanh, dẫn đầu phái đoàn ngoại giao Tàu Đen. |
| グレン・グレイリング (Glenn Grayling) | **Glenn Grayling** | Đội trưởng Đội trinh sát thuộc Đơn vị đối phó Ma Vương thuộc Bộ Quốc phòng Mỹ; pháp sư (mutant) có ngoại hình chuột khổng lồ đi bằng hai chân và có túi bụng. |
| 安西 (Anzai) | **Anzai** | Một lính danh dự thuộc đoàn đón tiếp phái đoàn Mỹ của Nhật Bản, được Mục Ngọc Phù Thủy nhờ đi mượn tế cụ dải Mobius. |
| 聖女ルーシェ (Seijo Rushe / Saint Rushe) | **Thánh nữ Rushe** | Phù thủy được mời từ Thành quốc Vatican (cách gọi bản địa là Thánh nữ); mặc áo choàng vàng, đeo chuỗi tràng hạt thánh giá, tóc và mắt xanh; bậc thầy ma pháp trị liệu và người bất tử sở hữu thể chất tự tái tạo bậc cao; giữ vai trò hồi phục trong đội bốn người đối đầu Ma Vương, mang gậy hành hương cải tạo thành trượng phép. |
| アメリカ合衆国大統領 | **Tổng thống Hợp chủng quốc Hoa Kỳ** | Tổng thống đương nhiệm của Mỹ (người đàn ông trung niên rắn rỏi); cựu Bộ trưởng Phát triển Đô thị và Nhà ở thức tỉnh thành pháp sư; cưỡi Long Phù Thủy thả hơn 1.000 vũ khí hạt nhân quét sạch quân đoàn Ma Vương. |
| 火の鳥の魔女 (Hi no Tori no Majo) | **Hỏa Điểu Phù Thủy** | Cố phù thủy từng ở Kanagawa, đã qua đời từ lâu; được Lam Phù Thủy nhắc đến khi suy đoán xuất thân của kỳ giông lửa. |
| 和泉 (Izumi) | **Izumi** | Nữ thư ký trung thành của Tiên Tri Pháp Sư tại Tòa thị chính quận Bunkyo, kém ông 15 tuổi; luôn hỗ trợ ông trong công việc và quyết định theo ông về quê sống sau khi ông nghỉ hưu. |
| ジェミー (Jemmy) | **Jemmy** | Bé gái người Mỹ khoảng ba tuổi có mái tóc dài màu cầu vồng và viên Gremlin lớn lấp lánh như đá opal trước ngực; con của người siêu việt, có lượng ma lực lớn; bị Long Phù Thủy bắt cóc mang về Nhật và bổ nhiệm làm 'quan phụ trách tóc đẹp'. |
| 三鷹の魔女 (Mitaka no Majo) | **Phù thủy xứ Mitaka** | Phù thủy cai quản thành phố Mitaka thuộc Hội đồng Phù thủy; một mình đánh bại Phù thủy xứ Setagaya trong vụ nổi dậy của zombie. |
| 仙堂教授 (Sendo-kyouju) | **Giáo sư Sendo** | Giáo sư Khoa Ma vật, Đại Học Ma Pháp Tokyo; giáo sư lớn tuổi có uy tín, đeo kính, tổng hợp tình hình trên bản đồ tại sở chỉ huy. |
| 乾教授 (Inui-kyouju) | **Giáo sư Inui** | Giáo sư Khoa Biến dị, Đại Học Ma Pháp Tokyo; giáo sư lớn tuổi có uy tín, phụ trách giải phẫu bệnh lý đám zombie. |
| 九十九沢教授 (Tsukumozawa-kyouju) | **Giáo sư Tsukumozawa** | Nữ giáo sư trẻ mới vào trường phụ trách bộ môn giáo dục đại cương (chuyên ngành lịch sử và thiên văn), Đại Học Ma Pháp Tokyo; người nhận ra cơn hoảng loạn zombie là đòn nghi binh. |
| 四代目火継の魔女 / 当代の火継の魔女 / 当代火継の魔女 | **Truyền Hỏa Phù Thủy đời thứ tư** | Hậu duệ nhà Truyền Hỏa khoảng ngoài 20 tuổi, tóc đen mắt đen có nét giống Kế Hỏa Phù Thủy; người kế thừa Hỏa Thủ Nãi Trượng quản lý quận Shinagawa sau 80 năm. |
| 鉄井 悠真 (Tetsui Yuuma) / 鉄井さん | **Tetsui Yuuma / Tetsui-san** | Chủ sở hữu đời thứ tư của Shinagawa Material; ông cụ ngoài 90 tuổi từng được Kế Hỏa Phù Thủy tuyển dụng lúc còn trẻ và chịu ơn sâu sắc các khoản tiền hỗ trợ từ 0933. |
| 山上翔真 (やまがみ しょうま) / 山上氏 | **Yamagami Shouma** | Chắt của Yamagami Shou; sinh viên lưu ban Khoa Công nghệ Gremlin, Đại Học Ma Pháp Tokyo; ma lực chỉ 0.8K nhưng phát triển thành công máy tính ma lực từ Gremlin tổ hợp hình học. |
| 日森麻椰 (ひもり まや) | **Himori Maya** | Em gái Truyền Hỏa Phù Thủy đời thứ tư, bạn thuở nhỏ của Yamagami Shouma; thủ khoa đầu vào dưới Shouma một khóa, sinh viên Khoa Biến dị. |
| 百々教授 (どどきょうじゅ) | **Giáo sư Dodo** | Giáo sư Khoa Công nghệ Gremlin, Đại Học Ma Pháp Tokyo; người hướng dẫn nghiêm khắc hay soi mói nhưng đặc biệt kỳ vọng vào Yamagami Shouma. |
| 磯部 (いそべ) | **Isobe** | Sinh viên năm nhất Khoa Ma vật xuất thân từ trường trung học liên cấp tư thục danh tiếng; thuyết trình cùng buổi với Shouma nhưng bị hội đồng giáo sư chỉ trích nặng nề. |
| 夜の魔女 (Yoru no Majo) | **Dạ Phù Thủy** | Phù thủy sở hữu ma pháp chứa một loại âm không thể xướng niệm, được thử nghiệm thành công qua Bảy tế cụ nghi thức ma pháp nhạc khí tại Đại Học Ma Pháp. |
| 瓦礫の魔女 / 聖域の魔女 | **Phù Thủy Đống Đổ Nát / Phù Thủy Thánh Địa** | Danh hiệu xuất hiện ở tiêu đề Chương 86 và lời gào bằng ma pháp ngữ của Iruma trước Oktameteorite; đánh dấu cần người dùng duyệt. |
| 調布の魔女 (Choufu no Majo) | **Phù thủy xứ Chofu** | Phù thủy cai quản thành phố Chofu, từng bị Shishidou của Băng Arataki đánh bại và áp giải trong cuộc tập kích Tokyo. |
| マモノくん (Mamono-kun) / マモノくんさん / 宮部 正邦 (Miyabe Masakuni) | **Mamono-kun / Mamono-kun-san / Miyabe Masakuni** | Phó Chủ tịch Hiệp hội Ma vật học Nhật Bản; mặc đồ bơi và đội mặt nạ trùm đầu hình kappa, dùng Soul Name là Mamono-kun (Chương 99). |
| 宮部 邦秋 (Miyabe Kuniaki) | **Miyabe Kuniaki** | Em trai của Miyabe Masakuni (Mamono-kun); nghiên cứu viên tập đoàn Kranom tại đảo Oshima phụ trách nghiên cứu Tứ Đầu Long Tiamat (Chương 104). |
| 葦沢博士 (Ashizawa-hakase) | **Tiến sĩ Ashizawa** | Cấp trên trực tiếp của Miyabe Kuniaki tại Viện nghiên cứu Oshima; sử dụng thần chú đường vòng ma pháp hóa rồng để thoát thân về Tokyo (Chương 104). |
| 幻の魔法使い / 弦嶋ギュゲス / マボロ氏 | **Huyễn Ảnh Pháp Sư / Tsurushima Gyges / Maboro-shi** | Pháp sư Hội Đồng Phù Thủy Tokyo có năng lực tàng hình và tạo ảo ảnh; lỡ hỗ trợ Tiamat do tin báo sai của Tiến sĩ Ashizawa (Chương 106). |
| 月居二曹 | **Trung sĩ nhì Tsukii** | Nhân viên liên lạc trong đội tác chiến ma thuật sư tại Shinagawa, dùng mắt sử ma chuyển lệnh cho Huyễn Ảnh Pháp Sư (Chương 106). |
| サターイシュ教授 | **Giáo sư Sataish** | Học giả Ấn Độ quá cố (70 năm trước), tác giả Thuyết Chân Địa Hạch Sataish về kết nối lõi hành tinh và địa mạch (Chương 110) |
| 小林剣斗 | **Kobayashi Kento** | Con trai 12 tuổi của võ sư trưởng đời thứ ba phái Kobayashi Ittou-ryuu; sống sót cùng Kousagi Miminaga trong thảm họa diệt đội khai phá lần hai trên đảo Sado (Chương 113). |
| 小林一心斎 | **Kobayashi Isshinsai** | Võ sư trưởng đời thứ ba phái Kobayashi Ittou-ryuu (40 tuổi), người giữ thanh ma kiếm đương đại; tử trận trên đảo Sado khi che chở con trai (Chương 113). |
| 小林寛太 | **Kobayashi Kanta** | Người sáng lập phái Kobayashi Ittou-ryuu, cựu đội trưởng tự vệ Yaizu mang thể chất khiếm khuyết định hình ma lực; anh rể và cộng sự của Ma Kiếm Pháp Sư (Chương 113). |
| 子兎ミミナガ | **Kousagi Miminaga** | Ma nhân tai thỏ mang dáng vẻ phụ nữ trẻ (thực tế hơn 80 tuổi), con gái Đại Lang Okyaku và Usagi Itsuwara, học trò Thợ săn Murakumo (Chương 113). |
| ウォルト・マイヤーズ | **Walt Myers** | Nhà ngôn ngữ học ma pháp, sử gia và nhà thơ tiêu biểu của thế kỷ 21; tác giả tập thơ ma pháp ngữ đầu tay 'Shooting Star Stair', có đóng góp lớn đưa ma pháp ngữ thành ngôn ngữ chung toàn thế giới. |
| アッちゃん / アッシ / 淳史 (あつし) | **Acchan / Atsushi** | Một trong ba kẻ trộm biến hình thành chồn tuyết lẻn vào phòng kho hội trường đấu giá; giọng cậu bé lém lỉnh, tự xưng 'mình' và tự hào chạy rất nhanh. |
| オデっち / オデ / 尾出丸 (おでまる) | **Odecchi / Odemaru** | Một trong ba kẻ trộm biến hình thành chồn tuyết lẻn vào phòng kho hội trường đấu giá; giọng cậu bé nhút nhát, hay lắp bắp. |
| ボッくん / ボク / 墨太 (ぼくた) | **Bokkun / Bokuta** | Một trong ba kẻ trộm biến hình thành chồn tuyết lẻn vào phòng kho hội trường đấu giá; giọng cậu bé điềm tĩnh, phụ trách chọn lọc bảo vật vừa kích cỡ cơ thể để lấy trộm. |
| 三代目白鴉 / 西牧鬼助 (にしうら きすけ) | **Shirokarasu đời thứ ba / Nishiura Kisuke** | Thủ lĩnh đời thứ ba của tổ chức ngầm Watarikarasu, điều hành chợ đen Tokyo; luôn mặc vest trắng hàng hiệu; xuất thân từ trại trẻ mồ côi của Watarikarasu sau khi cha mẹ mất vì bệnh mất bóng ở Tsushima; tàn nhẫn với người lớn nhưng rất bảo bọc trẻ mồ côi (Ch 118). |
| 傀儡の魔法使い | **Pháp sư khiển rối** | Pháp sư thế hệ mới kế nhiệm vị trí của Pháp sư vùng Iruma, vừa bị Địa Ngục Phù Thủy phát hiện; mục tiêu đối phó của nhóm Hiyori, Địa Ngục Phù Thủy và Conrad (Ch 120). |
| マーキン | **Makin** | Đại vương đảo Eromanga (87 tuổi, nam, tộc tai dài thuần chủng), người dùng ma pháp khiển rối đương đại; bị Lam Phù Thủy phong ấn trong băng ở Chương 122. |
| 長女 / ニャンちゃん | **Con gái cả của Makin / Nyan-chan** | Con gái lớn nhất của Makin trên đảo Eromanga (chưa rõ tên); từng bị giáng xuống suất thú cưng nhưng kế vị vương quyền và trực tiếp thương lượng với nhóm Conrad sau khi Makin bị phong ấn (Chương 122). |
| 未来視の長男 / 未来視二世 (Miraishi Nisei) | **Con trai cả của Tiên Tri Pháp Sư / Tiên Tri Đệ Nhị** | Con trai cả của Tiên Tri Pháp Sư, phát ra được âm không thể phát âm và sở hữu năng lực tiên tri; từng giữ chức Thủ tướng Nhật Bản nhưng từ chức sau một nhiệm kỳ do liên tục đổi chính sách, khiến Đảng Phù Thủy rơi xuống phe đối lập; hiện là Thống đốc Hokkaido (Chương 126). |
| 具志堅議員 (Gushiken Giin) | **Nghị sĩ Gushiken** | Nghị sĩ thuộc Đảng Phù Thủy, con gái nuôi của Yên Thảo Phù Thủy; từng đề xuất dự án sản xuất sáo phép phục vụ chính sách chấn hưng văn hóa. |
| 神崎 鵬関 (Kanzaki Houseki) / 神崎 | **Kanzaki Houseki / Kanzaki** | Thợ làm sáo phép hàng đầu đương thời, phụ trách xưởng làm sáo phép trực thuộc Tập đoàn Arachne; có vợ và con gái học lớp 8 yêu thích nhện và sinh vật học. |
| ハトバト / シン氏 / 人形師 | **Hatobato / Shin-shi / Nghệ nhân búp bê** | Thợ làm búp bê (人形職人) bí ẩn xuất hiện dưới dạng quý ông lớn tuổi tại hiệu thuốc ở Busan, nói thứ ngôn ngữ xa lạ tự truyền nghĩa như ma pháp dịch thuật và đang tìm người mài giũa trượng phép |
| 淫魔 / 中国の女仙 | **Succubus** | Nữ tiên Trung Quốc, phù thủy biến dị đời thứ hai ở vị trí Succubus; sáng tác truyện tranh 18+ cặp Succubus × Dũng giả do tương tư bẩm sinh với dũng giả Tarukwea (Ch 135). |
| 豪腕の魔法使い | **Thiết Thủ Pháp Sư** | Người siêu việt được nhắc thoáng qua là vừa gặp Thánh nữ đã òa khóc nức nở do ảnh hưởng từ vị trí (Ch 135). |
| 白霊仙 | **Bạch Linh Tiên** | Người siêu việt Trung Quốc mang cơ thể hồn ma, chết nổ khi làm bạo phát ma pháp Màn Đêm và tạo thành Bình nguyên Vĩnh Dạ (Ch 136). |
| キンレンカ | **Kinrenka** | Thành viên gia tộc Hoa Phù Thủy bám rễ tại lưu vực Trường Giang (Trung Quốc), con gái của Hoa Phù Thủy, em gái của Fuyou và là người bảo hộ lâu năm của đại đô thị Vũ Hán. |
| 張 璃茉 / 璃茉 | **Trương Ly Mạt / Ly Mạt** | Họa sĩ tranh tinh thể tiêu biểu thế kỷ 21 của Trung Quốc (2001 - 2099), tác giả bức Thao Thiết Địa Ngục Đồ và Lam Tiên; tác phẩm từ năm 2028 mang sức hút kỳ lạ giống ma thạch. |
