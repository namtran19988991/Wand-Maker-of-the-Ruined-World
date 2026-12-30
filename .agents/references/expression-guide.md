# Kỹ thuật diễn đạt tiếng Việt

Mục 1 hướng dẫn cú pháp và trật tự thông tin. Mục 2 hướng dẫn điểm nhìn và tầng từ vựng. Mục 3 hướng dẫn tự nhiên hóa cách dùng từ và khung câu. Mỗi mục dùng mã ổn định (`1.1`–`3.4`), mỗi gạch đầu dòng gom trọn **khi nào áp dụng → cách xử lý → tránh / ngoại lệ**, kèm ví dụ `JP → VI` sạch Linter.

> [!IMPORTANT]
> **Nguyên tắc cổng lọc — Dấu hiệu ≠ Lỗi:**
> 1. **Trung thành 100%** nội dung, quan hệ logic, sắc thái và khoảng dừng có chủ ý của nguyên tác (không thêm ý ngoài gốc).
> 2. **Chỉ can thiệp khi câu Việt thật sự vướng:** Các mẫu bên dưới là gợi ý kiểm tra, không phải lệnh bắt buộc đổi cấu trúc. Nếu câu tiếng Việt đọc xuôi đã tự nhiên, rõ nghĩa và đúng sắc thái thì **giữ nguyên**, không sửa máy móc chỉ để khớp quy tắc hay né từ trung tính (`được`, `bị`, `thì`, `việc`, `vì`).
> 3. **Ưu tiên khung câu Việt trực diện, dễ hiểu** khi bám cấu trúc Nhật gây gượng, nặng đầu, mờ chủ thể hoặc lệch sắc thái.

## 1. Cú pháp, trật tự thông tin và nhịp câu

Các lưu ý cú pháp nền (chỉ sửa khi câu Việt gượng hoặc sai mạch): tránh bị động gượng (`...bởi...` khi câu chủ động gọn hơn), nhưng **giữ bình thường `được`/`bị`** đúng sắc thái bị động tự nhiên (*"được tạo ra"*, *"được đẩy lên"*, *"bị kích thích"*); tránh lặp `"thì"` theo chủ đề `は`, cặp liên từ sai logic (`"Tuy... nên..."`) và tiền tố `"vị"` vô lối trước chức danh.

> **Ví dụ giữ nhịp gốc — Ngắt phẩy sau cụm tân ngữ và nối hành động ngắn bằng "rồi":**
> - JP: `木和田は眉根を寄せて一度納刀し、両手を竜の魔女へ向けた。`
> - VI: “Kiwada nhíu chặt mày, tra kiếm vào bao một nhịp rồi hướng cả hai tay về phía Long Phù Thủy.”

### 1.1. Tách/Gộp Câu Dài và Chọn Dấu Ngắt Theo Mạch Tiếng Việt
- **Câu ghép dài dồn liên từ:** Khi câu nối 3–4 vế `て`/`ず` dồn ứ `rồi`, `và`, `còn`, `mà` hoặc chồng chéo nhiều cặp liên từ (`nhưng..., còn nếu... thì...`) → tách câu tại ranh giới chuyển ý rõ và rút bớt liên từ thừa bằng dấu phẩy. *Tránh:* nhồi cả chuỗi hành động vào 1 câu ngạt thở, lặp `は → thì`, hoặc ngắt dấu chấm làm vế phụ bị cụt nghĩa. *Ngoại lệ:* giữ nguyên `Nếu... thì...`, `càng... thì... càng...` và liên từ trong lời thoại khi đọc tự nhiên.
- **Dấu phẩy ngắt nhịp ở câu dài:** Khi câu dài vượt một nhịp thở và bản gốc có dấu phẩy (`、`) sau cụm tình thái/dẫn nhập mở đầu hoặc giữa các vế → giữ hoặc đặt dấu phẩy đúng chỗ để thoáng hơi và bảo toàn đà nhấn. *Ngoại lệ:* không chèn phẩy máy móc ở câu ngắn đọc liền đã thoáng.
- **Gộp câu giải thích ngắn & chuỗi lộ trình cụt (`体言止め`):** Khi các câu trần thuật – giải thích ngắn đứng liền kề cùng một mạch nhân–quả, hoặc chuỗi câu danh từ cụt liệt kê lộ trình thuần thông tin → gộp lại bằng dấu phẩy/từ nối trình tự (lược đối tượng lặp đã rõ ở câu liền trước) để văn viết mượt, không vụn như ghi chú. *Ngoại lệ:* không gộp cưỡng ép làm mất nhịp dừng có chủ ý của nguyên tác (câu `Vì...` nhấn mạnh, nhịp hài, hồi hộp, phán xét dứt khoát, ngập ngừng).
- **Ví dụ JP–VI:**
  - JP: `社会人になってから色々な職を転々としたが、人と顔を合わせたり喋ったりする事に耐えられず、ストレスで体調を崩し、俺は奥多摩の借家に引きこもりネットオークションで生計を立てるようになった。`
  - VI: *“Sau khi bước chân vào xã hội, tôi đã nhảy đủ thứ việc, nhưng cuối cùng vẫn không chịu được chuyện phải gặp mặt hay trò chuyện với người khác. Stress khiến sức khỏe tôi suy sụp, và rồi tôi lui về ở ẩn trong một căn nhà thuê ở Okutama, bắt đầu kiếm sống bằng trò đấu giá trên mạng.”*

### 1.2. Sắp Xếp Trật Tự Thông Tin, Chủ Thể và Chiều Nhân–Quả
- **Chủ thể, quy chiếu & chiều nhân–quả:** Khi vế mở đầu khuyết chủ ngữ nối sang chủ ngữ khác, câu có từ hai đối tượng trở lên, chuỗi định ngữ lồng ngược chiều thời gian hoặc vế nhượng bộ/tiền đề (`〜のにな`, `〜以上`) → giữ đúng chiều thời gian–logic và nêu rõ chủ thể ở vế mở đầu lẫn mệnh đề quan hệ. *Tránh:* treo chủ thể làm đổi người thực hiện hành động, để `mình`/`hắn`/`nó` trỏ nhầm hoặc đảo chiều nhượng bộ.
- **Cảnh hành động hai chủ thể & định ngữ hành động dài:** Khi gặp mẫu `〜するAを見たBは...` hoặc câu mở đầu bằng cụm định ngữ hành động dài gắn trước chủ ngữ (`〜するAは...`) → đưa chủ thể hành động lên trước và tách nhịp/tách câu theo trình tự thời gian (*"[A làm X]. [B nhìn A] rồi [làm Y]."*). *Tránh:* nhồi cả hành động hoàn chỉnh của A vào làm định ngữ dài cho B hoặc treo cụm phân từ dài ở đầu câu gây nặng đầu, ngược mạch cảnh. *Ngoại lệ:* giữ nguyên 1 câu khi định ngữ ngắn gọn đã thuận nhịp.
- **Câu giải thích / định nghĩa nặng đầu:** Khi câu giải thích dài có động từ nhận định treo cuối câu hoặc cấu trúc `[Cụm định ngữ dài nhiều tầng] + は/が/こそが + [Khái niệm ngắn/đã nhắc] + だ` → đưa nhận định chính lên sớm và đảo theo mạch **Cũ → Mới / Nặng cuối câu** (`[Khái niệm ngắn/cũ] (chính) là [Cụm định ngữ dài]`). *Tránh:* giữ chủ ngữ 20+ từ trước vị ngữ định nghĩa ngắn. *Ngoại lệ:* không đảo câu tự sự ngắn, câu bị động đang giữ đúng chủ đề đầu câu hoặc chủ ngữ dài tạo đà cảm xúc.
- **Cụm chọn lọc trong tập hợp (`Aの中からBなX`):** Khi `X` là danh từ chung chung (`子`, `もの`, `個体`...) và tên loại `A` gọn → gom `[X + A] + [điều kiện B]` thay vì tách rời rồi đẩy `trong số A` ra cuối câu. *Ngoại lệ:* giữ `trong số A...` khi `A` là cụm định ngữ dài hoặc câu cần nhấn mạnh phạm vi tuyển chọn.
- **Chuỗi liệt kê song hành tạo đà (`〜たり、〜たり、`):** Khi nhiều cụm hành động cùng một chủ thể đã rõ nối tiếp nhau dẫn tới vế tổng kết/cảm thán cuối câu → liệt kê thẳng các hành động rồi đặt chủ thể cùng nhận định ở vế chốt (`[Hành động 1], [hành động 2], lại còn [hành động 3], [chủ thể] đúng là...`). *Tránh:* ép kéo chủ thể lên đầu hoặc bọc khung liệt kê cứng (`[Chủ thể] hết A, B...`) làm mất đà. *Ngoại lệ:* đưa chủ thể/nhận định lên sớm nếu câu chuyển chủ ngữ giữa chừng, dễ nhầm đối tượng hoặc là câu giải thích dài.
- **Ví dụ JP–VI:**
  - JP: `謎の液体の疑問を棚上げした俺は、入れ違いに棚上げしておいたはずの火蜥蜴問題が勝手に棚から下りてきて身構えた。`
  - VI: *“Khi tôi vừa đặt thắc mắc về thứ chất lỏng bí ẩn lên kệ, vấn đề kỳ giông lửa mà tôi tưởng đã gác lại liền tự động tụt xuống, khiến tôi lập tức đề phòng.”*
  - JP: `人間が動いてる方が怖いと感じる俺の方が少数派だというのは流石に分かるぞ。`
  - VI: *“Ngay cả tôi cũng hiểu mình thuộc số ít khi thấy con người biết cử động còn đáng sợ hơn.”*

### 1.3. Câu Ngắn Cụt Có Chủ Ý và Bù Khung Quy Chiếu Tối Thiểu
- **Câu phán xét/cảm xúc ngắn dứt khoát:** Khi bản gốc cố tình chốt ngắn (`～アホの極みである`, `～決まっている`) → giữ câu gọn, dứt khoát. *Tránh:* bôi thành câu sách vở dài dòng hoặc gọt mất tiểu từ cảm xúc tự nhiên của lời thoại.
- **Câu tỉnh lược chủ thể/khung quy chiếu:** Khi câu trần thuật, giải thích hoặc thoại bị tỉnh lược kiểu Nhật khiến câu Việt cụt lơ lửng (*"Tự hòa lẫn vào nhau, điều đó nghĩa là..."*) → chủ động bù tối thiểu chủ ngữ, khung quy chiếu (`Việc chúng...`, `Anh ấy...`) hoặc động từ nhận thức đã hiển minh trong ngữ cảnh. *Tránh:* suy diễn thêm thông tin mới ngoài gốc.
- **Ví dụ JP–VI:**
  - JP: `白鴉からしてみれば至極当然、アホの極みである。…つついたら消し飛ぶに決まっている。`
  - VI: *“Với Shirokarasu, chuyện đó là lẽ đương nhiên. Ngu hết chỗ nói. ...Chọc vào thì chỉ có nước tan xác.”*
  - JP: `「馬鹿な。魔力で道を作っている……！？」`
  - VI: *“"Không thể nào. Cô ấy đang dùng ma lực tạo ra một con đường...!?"”*

---

## 2. Điểm nhìn, giọng trần thuật và tầng từ vựng

> [!IMPORTANT]
> **Nguyên tắc cốt lõi:** Phân biệt rõ lời kể khách quan/gián tiếp với thoại hay độc thoại bộc lộ cảm xúc; khớp đúng tầng từ vựng của nguyên tác tại từng vế.

### 2.1. Điểm Nhìn, Giọng Tường Thuật và Sắc Thái Tự Sự Ngôi Thứ Nhất
- **Lời kể khách quan / gián tiếp:** Khi gặp dẫn truyện ngôi 3 trung tính, giải thích khách quan hoặc tường thuật gián tiếp (`〜だったというが`, `〜らしい`, `〜そうだ`) → giữ từ ngữ và cấu trúc trần thuật trung tính. *Tránh:* đẩy sang giọng khẩu ngữ/cảm thán bằng cách chêm `lắm`, `...mất rồi`, `...đấy`, `vốn`, `cứ`.
- **Tự sự ngôi thứ nhất mang sắc thái hài hước/cảm xúc:** Khi câu tự sự có tiểu từ cuối câu JP (`だもんな`, `じゃん`, `ぜ`, `てしまう`, `ぞ`, `し`, `ヤツだ`) → thể hiện sắc thái chủ yếu qua **động từ, tính từ lõi và nhịp ngắt tự nhiên**, ưu tiên kết câu gọn bằng chính từ lõi. *Tránh:* ánh xạ cơ học 1–1 tiểu từ JP thành đuôi đệm thừa (`...mất`, `...đến lạ`, `...cơ chứ`, `...hẳn ra rồi`, `...thôi`, `...kia ơi`, hoặc chêm `...đấy`/`...đâu` vô nghĩa ở câu trần thuật phẳng). *Ngoại lệ:* vẫn giữ tiểu từ cuối câu tiếng Việt (`rồi`, `cơ mà`, `còn gì`, `à?`, `nhỉ?`, `quá!`, `mà`; riêng `đâu`/`đấy` chỉ giữ khi đúng chức năng phủ định nhẹ hoặc nhấn giọng tự nhiên kiểu Việt như *"Không phải đâu"*, *"Cũng thú vị đấy"*) để câu tự sự ấm áp/hài hước không bị phẳng khô.
- **Ví dụ JP–VI:**
  - JP: `地球規模なだけで、原理としては小学生の理科の実験でやった電磁石と大差ない。`
  - VI: *“Chỉ khác về quy mô, chứ về nguyên lý thì không khác mấy so với cục nam châm điện từng làm trong giờ thí nghiệm khoa học hồi tiểu học.”*
  - JP: `工房の内装さえノータッチでいてくれるなら、ウチにヒヨリの物が増えようが蜘蛛さんの物が増えようが気にしないぞ。モクタンも玄関の靴箱の下の隙間を勝手に宝物入れにしてガラクタ詰め込んでるし。`
  - VI: *“Miễn là đừng đụng vào nội thất xưởng chế tác, thì đồ của Hiyori hay đồ của Nhện-san có tăng thêm trong nhà tôi cũng không bận tâm. Mokutan cũng tự tiện biến khe hở dưới tủ giày ở cửa ra vào thành hộc kho báu rồi nhét đầy đồ linh tinh vào đấy.”*

### 2.2. Định Vị Tầng Từ Vựng Hai Chiều Theo Ngữ Cảnh
- **Chống kéo thô xuống khẩu ngữ mạng / từ cường điệu:** Khi dịch lời dẫn truyện, giải thích, mô tả trạng thái–biến đổi (`〜くなる`, `露骨に`, `ペラペラ`) hay cảm xúc đời thường → giữ tầng văn viết hiện đại sạch, chuẩn mực (*"cực kỳ..."*, *"lợi hại"*, *"rất phiền"*, *"quên mất"*, *"biến mất"*, *"nuôi dưỡng"*, *"đẫm máu"*, *"hơn"*, *"chắc"*, *"có lẽ"*, *"không"*, *"tự hào"*, *"đáng sợ quá!"*). *Tránh:* tiếng lóng mạng, từ thô sát nghĩa đen, từ hơi cũ hoặc cường điệu trạng thái bình thường (`đỉnh`, `gay to`, `quên khuấy`, `mất dạng/mất tăm`, `vỗ béo`, `moi ra`, `tanh mùi máu`, `dã man`, `vãi chưởng`, `kể tuốt`, `phết`, `... hẳn lên`, `im bặt`, `khó chịu ra mặt`, `hẳn/hẳn là`, lạm dụng `chẳng`/`lắm`). *Ngoại lệ:* khi gốc có từ chỉ mức độ rõ rệt như `露骨に`, được dùng cụm văn viết tương ứng (*"bộc lộ rõ sự..."*).
- **Chống đánh đồng từ Hán-Việt thông dụng & từ chuyên ngành khô cứng:** Giữ tự nhiên các từ Hán-Việt hiện đại thông dụng (`phát triển`, `thanh toán`, `nuôi dưỡng`, `khét tiếng`, `tiên phong`, `hội quân`, `bạo phát`), không hạ tông xuống từ nhạt/thô. Ngược lại, trong phép ví von đời thường, tránh bám từ điển dịch ra thuật ngữ chuyên ngành hiếm gặp (`鈍器` → *"hung khí"*, không dùng *"vật tày"*); chỉ giữ thuật ngữ chuyên môn khi chi tiết đó có vai trò cơ chế/sự kiện thực sự.
- **Phân biệt `việc` và `chuyện`:** Trong văn trần thuật/giải thích khách quan → dùng **`việc`** (hoặc gọi thẳng tên hoạt động/hiện tượng) cho hành vi, hoạt động, sự việc. *Tránh:* dùng khẩu ngữ `chuyện + [hoạt động]` (*chuyện bói toán*, *chuyện nghiên cứu*). *Ngoại lệ:* dùng **`chuyện`** cho câu chuyện, lời đồn, từ ghép cố định (`trò chuyện`, `bắt chuyện`) hoặc trong lời thoại/tự sự khẩu ngữ đời thường.
- **Từ ngoại lai không cốt lõi:** Việt hóa tự nhiên các từ ngoại lai lạc tông (`otaku`, `income gain`) và bỏ chú giải ngoặc đơn thừa cho từ đã quen.
- **Ví dụ JP–VI:**
  - JP: `ゲイザーくんはマモノくんが傍にいないと露骨に不機嫌になり、行動が荒っぽくなる。`
  - VI: *“Chỉ cần Mamono-kun không ở bên cạnh, Gazer-kun sẽ bộc lộ rõ sự khó chịu và hành động thô bạo hơn.”*
  - JP: `子供の喧嘩に鈍器を持った大人が殴り込んだが如き三つ巴はティアマト排除で終わっている。`
  - VI: *“Cuộc hỗn chiến tay ba, không khác nào cảnh người lớn cầm hung khí xông vào trận đánh nhau của bọn trẻ, đã kết thúc sau khi Tiamat bị tiêu diệt.”*

### 2.3. Thể Hiện Cảm Xúc, Phản Ứng và Khẩu Khí Nhân Vật
- **Trực diện hóa cảm xúc & để hành động tự gợi:** Khi câu miêu tả tâm trạng, phản ứng cơ thể/biểu cảm (`〜そうに`, `顔`, `反発する`, `理解を超える`) → bỏ vỏ kể tên cảm xúc vòng vo (`sinh tâm lý phản kháng`, `tỏ vẻ nhột`, `nhíu mày đầy vẻ nghi hoặc`, `vượt ngoài khả năng hiểu`, `ngượng nghịu nhưng vui trong lòng`), chuyển sang động từ/tính từ trực diện hoặc hành động gọn (*chống đối*, *vặn vẹo thân mình vì nhột*, *nhíu mày đầy nghi hoặc*, *vượt ngoài sức tưởng tượng của tôi*).
- **Đúng "chất" cảm xúc & tiết chế phụ gia phóng đại:** Xác định đúng bản chất cảm xúc (phân biệt hứng thú/hợp gu vô tư với rung động lãng mạn sến). Với câu phóng đại nhẹ hoặc cảm thán có nhiều lớp tiểu từ Nhật (`〜殺しそう`, `〜なぁ！`, `もうね`...) → tiết chế độ cường điệu ngôn từ tiếng Việt xuống **1 điểm nhấn gọn ở từ lõi** để khớp đúng sắc thái gốc chứ không bị lố hơn nguyên tác. *Tránh:* xếp chồng 2–3 lớp phó từ/đuôi tăng lực trong cùng một vế (`thật sự + cực kỳ + đấy`, `...không chịu được + luôn`, `...quá + đi!`, `...luôn + à`).
- **Điều tiết cường độ 3 nấc & thoát khẩu khí thoại:** Giữ giọng điềm đạm, hài "tỉnh bơ" cho tự sự đời thường của Oori (tránh lạm dụng `~`/`!`); giữ khẩu khí gọn sắc cho lời thoại và tháo ngoặc trích dẫn lồng cứng nhắc trong lời kể miệng (*thất hứa*, *có biểu cảm mất hết hình tượng*, *cũng có lý* thay cho *phá vỡ cùng một lời hứa*, *Chỉ có chuyện '...' với chuyện '...' thôi*). *Ngoại lệ:* bung hết lực khi nguyên tác cố tình tấu hài mạnh hoặc gầm hét (ALL CAPS, tiếng cười lớn).
- **Ví dụ JP–VI:**
  - JP: `ヒヨリと出会ってからというもの、事件ばかり起きている気がする。人里離れた山奥でこんなに大人しく慎ましく暮らしてるのにな。`
  - VI: *“Kể từ khi gặp Hiyori, tôi có cảm giác sự cố xảy ra liên tục. Rõ ràng tôi sống hiền lành, giản dị giữa núi rừng hẻo lánh thế này cơ mà.”*
  - JP: `「ボケが！　同じ約束を何度破れば気が済む！？　何度目だ？　ええ？　オークションだけの話じゃねぇぞ、増強剤チョロまかしもだ！」`
  - VI: *“"Đồ đần! Còn định thất hứa bao nhiêu lần mới vừa lòng hả!? Lần thứ mấy rồi? Hả? Không chỉ có chuyện đấu giá đâu, cả chuyện trộm thuốc tăng cường nữa đấy!"”*

---

## 3. Tự nhiên hóa cách dùng từ và khung câu tiếng Việt

> [!IMPORTANT]
> **Nguyên tắc cốt lõi:** Đặt từ và khung câu vào ngữ cảnh tiếng Việt hoàn chỉnh để kiểm tra trường nghĩa, chủ thể và kết hợp từ — giữ đủ 100% nghĩa gốc mà không dịch đen từng mảnh từ loại.

### 3.1. Kiểm Tra Trường Nghĩa, Chủ Thể và Kết Hợp Từ Trong Cả Câu
- **Từ đa nghĩa, từ Hán-Nhật "giả quen" & từ vay mượn:** Khi gặp từ đa nghĩa, từ Hán-Nhật dễ trượt nghĩa hoặc từ vay mượn (`パニック`, `トラブル`) → kiểm tra theo đúng bối cảnh, vai vế, độ tuổi, chủ thể (người/vật/sự kiện) và sắc thái (`được` vs `bị`). *Tránh:* *"phòng thủ trước cơn hoảng loạn zombie"*, *"bị đẩy lên"* (cho hiện tượng địa chất trung tính), *"vấn đề cá nhân"* (cho lỗi sinh học cá thể), *"lão hóa"* (cho trẻ nhỏ), *"lễ phép"* (cho người lớn tuổi/ngang hàng).
- **Kết hợp chủ–vị, danh–động–tính & chiều cụm danh từ ghép:** Đặt từ vào cả câu Việt để kiểm tra sự tương thích và chiều bổ nghĩa; không tự ghép từ lạ khi dịch sát hoặc né lặp. *Tránh:* *"điểm số khắt khe"*, *"thể chất cao"*, đảo quan hệ bổ nghĩa (*"dấu ấn khống chế ma pháp"* thay cho *"dấu ấn khống chế bằng ma pháp"*), từ tự chế (*"độc dị"*, *"truyền nối"*).
- **Cụm cố định & chơi chữ Hán-Nhật:** Chuyển thoát sang cách diễn đạt tự nhiên tương đương thay vì dịch bám từng mảnh (*"kể bằng miệng"*, *"không phải dừng lại"* cho `止めずに済んでいた`).
- **Ví dụ JP–VI:**
  - JP: `東京魔法大学は、ゾンビパニックに対し堅牢な守りを敷いていた。`
  - VI: *“Đại Học Ma Pháp Tokyo đã thiết lập một tuyến phòng thủ kiên cố trước cuộc khủng hoảng zombie.”*
  - JP: `玉座の間にいた王の子供たちは眩暈から覚め、生まれた時からずっと自分に宿っていた魔法の支配印が消えた事に困惑する。`
  - VI: *“Những đứa con của nhà vua trong đại sảnh ngai vàng tỉnh lại sau cơn choáng váng, bối rối nhận ra dấu ấn khống chế bằng ma pháp luôn hiện diện trong người mình từ lúc mới sinh đã biến mất.”*

### 3.2. Quy Gọn Diễn Đạt Vòng Vo và Danh Từ Hóa Đúng Mực
- **Động từ rỗng hành chính & trùng chức năng:** Khi văn giải thích có `〜が可能になる` hoặc cụm lặp nghĩa (`無差別に...`) → bỏ vỏ hành chính rỗng và phần trùng nghĩa (*"thực hiện việc kiểm soát..."*, *"bị suy giảm một cách không phân biệt"*). *Ngoại lệ:* giữ nguyên cụm danh từ 1 lớp gọn (*"việc sử dụng..."*, *"sự tồn tại của..."*) và khớp nối tách tầng tự nhiên (*"được [động từ] dựa trên..."*, *"một [danh từ] hình thành từ việc..."*) khi câu có 3–4 tầng bổ nghĩa; không né phòng thủ `được`, `một`, `việc` làm câu bị nén khô, dính chùm động–phân từ.
- **Lặp rào đón kiểu Nhật (`AといえばA`, `Aと言われればA`):** Chuyển sang khung thừa nhận trực diện (*"cũng được coi là..."*, *"xét ra thì cũng..."*). *Tránh:* bám nguyên mẫu *"nói là A thì cũng đúng là A"*. *Ngoại lệ:* giữ lặp khi lời thoại cố tình ngập ngừng hoặc tấu hài.
- **Bọc vỏ hậu vị & phủ định vòng (`〜のは事実だ`, `〜て良かった`, `〜でいっぱい`):** Chuyển sang khung khẳng định/cảm thán trực diện (*"thực sự rất..."*, *"May mà..."*, *"vô cùng + tính từ"*, *"vô cùng chặt chẽ"*). *Tránh:* *"chuyện X là thật"*, *"làm X là tốt rồi"*, *"tràn ngập lo âu"*, phủ định vòng không cần thiết. *Ngoại lệ:* không xóa sắc thái lịch sự/rào đón có chủ ý, tính châm biếm hay mức độ chắc chắn của nguồn tin (*"có vẻ"*, *"tôi không có ấn tượng..."*).
- **Ví dụ JP–VI:**
  - JP: `資料によると、この金属で文字を書く事によって疑似的な魔力コントロールが可能になるのだそうだ。`
  - VI: *“Theo tài liệu, nhờ viết chữ bằng kim loại này, người ta có thể mô phỏng việc kiểm soát ma lực.”*
  - JP: `この力場内では、魔法の威力が無差別に減衰される。`
  - VI: *“Bên trong trường lực này, mọi loại ma pháp đều bị giảm uy lực.”*

### 3.3. Tái Cấu Trúc Câu Hỏi và Câu Bộc Lộ Cảm Xúc Trực Diện
- **Câu hỏi nhắc lời, tu từ & câu hỏi lửng hỏi nguyên nhân:** Khi gặp `〜と言ったな？`, `〜だろ？`, `〜場合か？` hoặc câu hỏi lửng rõ ràng hỏi nguyên nhân (`〜なのは？`, `〜理由でも？`) → dùng khung hỏi trực diện theo mục đích phát ngôn (`Đã nói là... nhỉ?`, `...đúng không?`, `Đây có phải lúc... đâu?`, `"Tại sao..."`, `"Có lý do gì..."`). *Tránh:* mở đầu khuyết chủ ngữ bằng `"Bảo là..."` hoặc bám lửng *"Còn chuyện X thì sao?"*.
- **Câu hỏi phản pháo lửng nối tiếp lượt thoại trước (`〜のに？`):** Giữ nguyên dạng lửng trực diện (*"Trong khi ... thế này à?"*) cùng thể bị động/trọng tâm gốc khi vế bị lược đã hiển minh ở câu trước. *Tránh:* tự điền lặp lại vế vừa nói làm câu dài vòng.
- **Đuôi câu hỏi xác nhận/phủ định & cảm thán (`〜じゃないか？`, `〜のか`):** Với câu hỏi cảm thán/xác nhận → ưu tiên kết bằng `"...à?"` (*"hóa ra là như vậy à?"*) thay cho `"...sao?"` (chỉ giữ `"sao?"` khi hỏi nguyên nhân/ngạc nhiên thực sự như `"làm sao?"`, `"thật sao?"`). Với tự vấn phủ định → linh hoạt dùng `có phải ... không?`, `không phải ... à?`, `chẳng phải ... à` hoặc `phải chăng...` thay vì lặp rập khuôn `chẳng phải ... sao?`. *Tránh:* đắp đuôi kép `"...đấy chứ?"`/`"...đâu chứ?"` sai ngữ cảnh hoặc kéo đuôi rập khuôn `"...đến thế cơ à"`, `"...thế cơ à"`, `"...vậy cơ à"` (đổi sang trực diện *"dám bày bán hàng cấm công khai à?"* hoặc gọn *"...vậy à"*, *"...thế à"*).
- **Câu cảm thán & đánh giá mức độ (`〜すぎる`, `〜ですね`, `〜なの`):** Đặt mức độ ngay trước từ lõi bằng phó từ trực diện tương xứng cường độ gốc (`rất...`, `thật...`, `đúng là...` cho mức vừa; `cực kỳ...`, `vô cùng...` chỉ khi gốc mạnh như `〜すぎる`, `めちゃくちゃ`, `〜でいっぱい`) hoặc viết lại khung câu trực diện (*"rất độc đáo nhỉ"*, *"rất thú vị đấy"*, *"cực kỳ bất tiện"*, *"thiết kế rất đẹp"*). *Tránh:* đẩy lực đánh giá ra hậu tố rập khuôn cuối câu/vế (`... thật`, `... thật nhỉ`, `... thật đấy`, `... quá mức`, `... hết chỗ nói`, `... đấy` rập khuôn) và đuôi `"...ghê"`. *Ngoại lệ:* giữ từ nghĩa thực (`"ghê rợn"`, `"sự thật"`, `"quả thật"`), `"quá mức"` đúng nghĩa (*"đừng lo lắng quá mức"*); dùng bình thường `... thật` / `... thật đấy` ở câu cảm thán ngắn 1–2 nhịp trong lời thoại trực tiếp (*"Suýt soát thật đấy"*) khi đặt phó từ phía trước làm câu bị vòng hoặc cứng; dùng tự nhiên `lắm` trong lời thoại trực tiếp nhận xét gọn (*"bận lắm à?"*, *"phiền lắm"*, *"tiện lợi lắm"*) hoặc phủ định nhẹ (*"không ... lắm"*); không gọt khô tiểu từ hội thoại tự nhiên hay phóng đại vượt gốc.
- **Ví dụ JP–VI:**
  - JP: `ゆっくり関係を進めようと言ったな？　アレは嘘だ`
  - VI: *“Đã nói là sẽ từ từ phát triển mối quan hệ nhỉ? Nói dối đấy.”*
  - JP: `映画とかアニメでたまにあるだろ？　ああいうの見ているとイライラするんだよな。そんな事やってる場合か？`
  - VI: *“Trong phim ảnh hay anime thỉnh thoảng vẫn có đúng không? Xem mấy cảnh như thế tôi thấy rất bực mình. Đây có phải lúc làm chuyện đó đâu?”*

### 3.4. Chuyển Đổi Tương Đương Quán Ngữ và Phép Ví Von Cố Định
- **Quán ngữ & phép ví von đời thường cố định:** Khi bản gốc dùng quán ngữ/ví von cố định (`気絶するように眠る`, `ひとっ風呂浴びる`, `焼け石に水`, `面白いぐらい`) → chuyển sang cách nói thuần Việt tương đương về nghĩa và mức độ, kèm khung quy chiếu tối thiểu nếu gốc tỉnh lược chủ–vị. *Tránh:* dịch sát từng mảnh (*"ngủ như ngất đi"*, *"đến mức thú vị"*), đặt quán ngữ lơ lửng thiếu điểm tựa, hoặc tự bịa thành ngữ 4 chữ vào câu trần thuật mộc mạc.
- **Ví dụ JP–VI:**
  - JP: `日が昇る頃、俺は気絶するように眠るヒヨリを起こさないようにベッドを離れ、ひとっ風呂浴びた。`
  - VI: *“Khi mặt trời bắt đầu mọc, tôi rời khỏi giường để không đánh thức Hiyori đang ngủ say như chết, rồi đi tắm qua một chút.”*
  - JP: `「あ゛ぁん、焼け石に水ぅ！？　黙って凍結魔法かけてろ仕事だろ！」`
  - VI: *"Hảa, làm vậy chỉ như muối bỏ bể!? Cứ im lặng rồi niệm ma pháp đóng băng đi, đó là việc của cậu mà!"*
