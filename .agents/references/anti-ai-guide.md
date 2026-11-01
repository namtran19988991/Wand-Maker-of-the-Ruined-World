# Cẩm Nang Triệt Tiêu Văn Phong AI & Kỹ Thuật Biên Tập Chuẩn Dịch Giả (Anti-AI Guide)

> [!TIP]
> **Kho dữ liệu mở rộng:** File này lưu trữ toàn bộ các mẫu câu cần tránh, bẫy dịch máy (translationese), kho từ láy và các kỹ thuật hành văn nâng cao. Bạn có thể liên tục cập nhật và bổ sung các trường hợp mới vào bảng dưới đây mà không lo làm tràn token nạp ban đầu của AI.

---

## 1. Bảng Bài Trừ Văn Dịch AI (Translationese & AI-isms Blacklist)

Tuyệt đối cấm sử dụng các cấu trúc rập khuôn bên cột trái, bắt buộc chuyển hóa sang lối hành văn tự nhiên bên cột phải:

| Cấu trúc sáo rỗng của AI (CẤM DÙNG) | Chuyển ngữ tự nhiên của người dịch (ƯU TIÊN) | Phân tích lỗi & Lý do cấm |
|---|---|---|
| Chắc chắn cậu ta sẽ trưng ra vẻ mặt cùng thái độ hậm hực khó chịu cho mà xem, thật phiền phức chết đi được | Chắc chắn cậu ta sẽ lại trưng ra vẻ mặt cùng thái độ hậm hực khó chịu đấy, thật là phiền phức | Cụm từ *"cho mà xem"*, *"chết đi được"* là các cụm từ nhấn mạnh sáo rỗng của dịch máy, làm giảm giá trị của văn bản. |
| Ngỡ rằng có con thú nhỏ nào bị mùi thơm dẫn dụ tới, Dale đưa mắt nhìn về hướng phát ra âm thanh, rồi bỗng chốc sững sờ. | Ngỡ rằng có con thú nhỏ nào bị mùi thơm dẫn dụ tới, Dale đưa mắt nhìn về hướng phát ra âm thanh rồi bỗng chốc sững sờ. | Sử dụng dấu phẩy ngắt câu vụn vặt không cần thiết, làm mất đi tính liền mạch và tự nhiên của văn bản. |
| Lạm dụng từ *"lũ"* khi chỉ nhóm (lũ đó, lũ người đó, lũ trẻ, lũ ma vật...) | Dùng từ ngữ tự nhiên: *bọn chúng, chúng, đám người đó, đám trẻ, bọn trẻ, đám ma vật...* | Dịch máy thường rập khuôn các từ chỉ số nhiều (`たち, ら`) thành *"lũ..."* tạo sắc thái hằn học gượng gạo. |
| Dịch `いざという時` thành từ Hán-Việt cổ / khô cứng: *phòng khi hữu sự, lúc hữu sự* | Dùng khẩu ngữ tự nhiên, hợp ngữ cảnh hiện đại: *khi có biến, phòng khi có biến, lỡ có biến* | Từ *"hữu sự"* quá cổ kính và trịnh trọng, gây lạc quẻ với giọng văn đời thường của giới trẻ / nhân vật Light Novel hiện đại. |
| Lạm dụng từ văn học cũ/sách vở khi dịch cấu trúc `〜ようとする / 〜しようとする`: *toan làm... (toan vặn, toan nói, toan bước...)* | Dùng ngôn ngữ tự nhiên đời thường: *thử làm, định làm, tính làm, chuẩn bị làm...* | Từ *"toan"* là từ văn học cũ, tạo cảm giác sến súa và thiếu tự nhiên; cần ưu tiên khẩu ngữ linh hoạt, gần gũi đời sống. |
| Thêm thắt các đuôi cảm thán tô vẽ quá đà: *...lắm chứ bộ, ...chứ bộ* | Giữ ngữ khí vừa đủ, tự nhiên: *...lắm đấy, ...thật đấy* | Cụm *"chứ bộ"* là cách nói làm điệu, bôi vẽ quá đà không cần thiết làm mất đi sự gãy gọn, tự nhiên của câu văn. |
| Thêm các từ ngữ thể hiện cảm xúc phóng đại thừa thãi, tô vẽ quá đà: *sướng rơn cả người, mũi phổng cả lên...* | Dùng từ ngữ đúng mực, gãy gọn, đủ ý: *vui sướng, hãnh diện...* | Câu văn bị tô vẽ quá đà, cường điệu hóa cảm xúc nhân vật không cần thiết, làm mất đi sự gãy gọn của văn phong tác giả. |
| Lạm dụng từ *"đúng chuẩn"* khi dịch miêu tả tính chất (`っぽい / らしい`): *đúng chuẩn thiếu nữ, đúng chuẩn quý tộc...* | Dùng cách diễn đạt tự nhiên, giàu sức gợi: *đậm nét thiếu nữ, đậm chất thiếu nữ, toát lên vẻ...* | Từ *"đúng chuẩn"* là sáo ngữ máy móc của AI, làm văn phong bị cứng nhắc như bảng tiêu chí kỹ thuật thay vì văn học nghệ thuật. |

---

## 2. Kỹ Thuật Ngắt Nhịp Câu (Cadence & Pacing) Của Người Dịch

Một trong những dấu hiệu nhận biết AI rõ nhất là: **Các câu văn có độ dài đều chằn chặn, nối nhau bằng các liên từ bằng phẳng ("và", "nhưng", "bởi vì", "sau đó").**

Người dịch thực thụ luôn biết cách biến hóa nhịp điệu:
1. **Câu ngắn ngắt nhịp & Điều tiết dấu câu:**
   - **Tách câu ngắn tạo điểm nhấn (Tránh câu ghép lê thê):**
     * *Sai lầm của AI:* `"Dale cảm thấy rất mệt mỏi sau chuyến đi dài nhưng khi nhìn thấy nụ cười của Latina thì toàn bộ sự mệt mỏi trong anh liền tan biến."`
     * *Người dịch:* `"Chuyến đi dài vắt kiệt sức lực của Dale. Thế nhưng, chỉ cần nhìn thấy nụ cười rạng rỡ của Latina, bao mỏi mệt trong anh bỗng chốc liền tan biến."`
   - **Tránh ngắt nhịp vụn vặt & Tận dụng liên từ nối:**
     * Khi đã có từ nối phù hợp (như *"mà"*), việc ngắt thêm dấu phẩy là thừa thãi và làm khựng mạch đọc. Tương tự, chủ động dùng liên từ (như *"nên"*) sẽ giúp kết nối tự nhiên giữa các vế câu thay vì lạm dụng dấu phẩy vụn vặt.
     * *Ví dụ 1 (Dư thừa dấu phẩy trước từ nối):*
       - *Sai lầm của AI:* `"Tôi chẳng cần phải lén lút lẻn vào bãi phế liệu để lượm nhặt vật liệu nữa, mà có thể mua trực tuyến, thậm chí còn tậu hẳn một góc đồi để tự do đốn gỗ mang về."`
       - *Người dịch:* `"Tôi chẳng cần phải lén lút lẻn vào bãi phế liệu để lượm nhặt vật liệu nữa mà có thể mua trực tuyến, thậm chí còn tậu hẳn một góc đồi để tự do đốn gỗ mang về."`
       - *Phân tích:* Từ *"mà"* đã đóng vai trò liên từ nối giữa hai vế câu nên không cần dấu phẩy phía trước; chỉ đặt dấu phẩy trước *"thậm chí"* để tạo điểm ngắt nhịp điệu nhằm nhấn mạnh ý bổ sung.
     * *Ví dụ 2 (Dùng liên từ thay cho dấu phẩy ngắt vụn):*
       - *Sai lầm của AI:* `"Bực mình thật đấy, nhưng bản thân tôi cũng đang bán đồ ăn theo không phép, thành ra chẳng thể làm gắt được, nghĩ mà tức anh ách."`
       - *Người dịch:* `"Bực mình thật đấy, nhưng bản thân tôi cũng đang bán đồ ăn theo không phép nên thành ra chẳng thể làm gắt được, nghĩ mà tức anh ách."`
       - *Phân tích:* Chủ động dùng liên từ nối *"nên"* để liên kết vế nguyên nhân - kết quả (*"bán đồ không phép nên thành ra..."*), giúp loại bỏ dấu phẩy ngắt câu vụn vặt và câu văn đọc liền mạch, trôi chảy hơn.
2. **Thể hiện cảm xúc & Khoảng lặng nội tâm:**
   - Dùng câu cảm thán ngắn để khắc họa phản ứng tự nhiên của con người thay vì bôi vẽ từ ngữ:
     * *Sai lầm của AI:* `"Chết tiệt thật đấy"` ❌ → *Người dịch:* `"Chết tiệt..."` ✅
     * *Sai lầm của AI:* `"Đẹp quá cơ đấy nhỉ"` ❌ → *Người dịch:* `"Đẹp thật đấy nhỉ"` ✅
     * *Khoảng lặng tự nhiên:* `(Thôi xong...)`, `(Đáng yêu quá mức cho phép rồi đấy!)`, `(Trời đất ơi, ai mà nỡ từ chối cơ chứ?)`.
3. **Lược bỏ đại từ nhân xưng thừa:**
   - Tiếng Việt không cần lặp lại danh xưng ở mọi vế câu như tiếng Anh hay tiếng Nhật.
   - *Sai lầm của AI:* `"Latina nhìn chiếc bánh. Sau đó Latina đưa tay ra. Latina mỉm cười."`
   - *Người dịch:* `"Latina dán mắt vào chiếc bánh, rụt rè đưa bàn tay nhỏ nhắn ra rồi nở một nụ cười rạng rỡ."`
4. **Cấu trúc câu liền mạch, tránh đảo vế gượng gạo:**
   - Tiếng Việt sử dụng cấu trúc câu liền mạch xuôi nghĩa, tránh ngắt vụn hoặc chèn vế phụ làm gãy mạch câu:
   - *Sai lầm của AI:* `"Chuyện Latina là em gái của người đứng đầu đất nước Vassilio, Vị Vua Hoàng Kim, thì những thành viên của quán Vũ Khúc Cẩm Miêu cũng đã đều được biết rồi."`
   - *Người dịch:* `"Những thành viên của quán Vũ Khúc Cẩm Miêu đều đã biết chuyện Latina là em gái của Vị Vua Hoàng Kim, người đứng đầu đất nước Vassilio."`
---

## 3. Kho Từ Láy & Tính Từ Gợi Cảm Tiếng Việt

Tiếng Việt giàu tính nhạc và cảm xúc nhờ hệ thống từ láy tượng hình, tượng thanh. Hãy chủ động sử dụng để thổi hồn vào trang sách:

- **Biểu cảm khuôn mặt & ánh mắt:** *ngơ ngác, bẽn lẽn, bần bật, rơm rớm, phụng phịu, rạng rỡ, thẫn thờ.*
- **Cử chỉ & hành động:** *thoăn thoắt, lóng ngóng, lí nhí, rụt rè, run rẩy, chập chững, hối hả, vội vã.*
- **Âm thanh đời thường:** *khúc khích, thì thào, rục rịch, ríu rít, lách cách.*

---

## 4. Tuyệt Đối Bài Trừ Phong Cách Tiên Hiệp / Kiếm Hiệp Trung Quốc

Vì đây là tiểu thuyết Light Novel phong cách Fantasy Châu Âu/Nhật Bản hiện đại, tuyệt đối **không sử dụng** các từ ngữ mang phong vị truyện mạng Trung Quốc:

| Từ ngữ kiếm hiệp / tiên hiệp (CẤM) | Từ ngữ Light Novel chuẩn (ƯU TIÊN) |
|---|---|
| *gia hỏa, tiểu tử* | *kẻ đó, tên đó, thằng nhóc, cậu nhóc* |
| *đạo hữu, chưởng môn, đệ tử* | *bạn đồng hành, hội trưởng, học trò* |
| *yêu thú* | *ma thú, quái vật, dã thú, quái thú* |
| *phụ thân* | *cha* |
| *mẫu hậu* | *mẹ* |
| *nói đoạn* | *vừa nói, ... vừa... / nói rồi / vừa dứt lời* |
| *phò tá* | *hỗ trợ, trợ giúp, giúp đỡ* |
| *thanh mai trúc mã* | *bạn thuở nhỏ, bạn từ bé* |


---

## 5. Ranh Giới Vàng: Dịch Tự Nhiên Tuyệt Đối Không Bôi Vẽ Phóng Tác

> [!CAUTION]
> **CHÚ Ý MỨC CAO NHẤT (TOP PRIORITY):**
> **Không cần tô vẽ thêm nội dung. Câu văn cần gãy gọn đủ ý. Tuyệt đối không chứa các từ ngữ thể hiện cảm xúc thừa thãi như *"sướng rơn cả người"*, *"mũi phổng cả lên"*...**
> Sai lầm lớn nhất của AI khi cố "hành văn như con người" là **tự ý thêm thắt các tính từ, trạng từ hoa mỹ, đao to búa lớn hoặc dùng từ ngữ sến súa làm sai lệch cảm xúc nguyên tác**.

1. **Giữ nguyên lượng thông tin và cấu trúc ý gốc:**
   - Câu từ trong tiếng Việt có thể linh hoạt, nhưng **không được khác biệt lớn so với bản gốc**.
   - Khi câu gốc mang giọng điệu mộc mạc, bình dị: Dịch đúng vẻ đẹp mộc mạc, bình dị đó.
2. **Cấm dùng từ ngữ phương ngữ địa phương lệch bối cảnh:**
   - Tuyệt đối không dùng các từ ngữ cổ truyền mang đậm bản sắc làng quê Việt Nam (như *"đi trẩy hội"*) trong truyện Fantasy phương Tây/Nhật Bản:
     - `一緒にお祭りも行ったね` → *"hai cha con mình cũng từng cùng nhau đi dự lễ hội rồi nhỉ"* (KHÔNG DÙNG: *"cha con mình cũng từng cùng nhau đi trẩy hội rồi"*).
     - `病や薬の研究` → *"nghiên cứu cả bệnh tật và thuốc thang"* (KHÔNG DÙNG: *"bệnh tật cùng các loại nông dược"*).
3. **Đồng điệu cảm xúc nhân vật (Emotional Alignment):**
   - Giữ nguyên vẹn cảm xúc ban đầu của nhân vật:
     - Tâm sự người cha sắp mất gửi con: Dịu dàng, mộc mạc, tha thiết, xót xa, không cường điệu.
     - Độc thoại của Dale: Đời thường, hóm hỉnh, cuồng con gái.
     - Câu khẳng định: `だから、大丈夫。` → *"Bởi vậy, sẽ không sao đâu."* (KHÔNG tự bịa thành: *"Vì thế, con đừng sợ hãi điều gì cả"*).
4. **Vừa đủ ý, không tô vẽ rườm rà (Concise & Natural Diction):**
   - Tuyệt đối tránh thói quen chèn các từ nhấn mạnh, lặp từ hoặc kéo dài câu gây rườm rà, nặng nề văn bản:
     - `ここは俺が一肌脱ぎますか` → *"Thôi thì để tôi giúp một tay vậy."* (CẤM tô vẽ lòng vòng thành: *"Thôi thì phen này đành để tôi ra tay giúp một phen vậy"*).
     - `山奥で一人暮らし` → *"sống một mình trên núi"* (CẤM bôi vẽ sến súa, bi lụy thành: *"sống thui thủi một mình giữa chốn núi rừng"*).
     - `ヒーロー扱いは気持ち良かったし、善行はスカッとしたし、チヤホヤされれば鼻が高くなる。` → *"Được coi như anh hùng thì vui sướng, làm việc thiện thì thấy lòng thanh thản, còn được người ta tung hô thì hãnh diện."* (CẤM tô vẽ cảm xúc thừa thãi: *"Được coi như anh hùng thì sướng rơn cả người... tung hô tâng bốc thì mũi phổng cả lên"*).
   - Câu văn cần diễn đạt trọn vẹn, gãy gọn, đúng bản chất ý gốc mà không cần phải nhồi nhét thêm từ ngữ màu mè.


---

## 6. Bộ Mẫu Đối Chiếu Thực Tế (Contrastive Few-Shot Samples)

> [!CAUTION]
> **CHÚ Ý MỨC CAO NHẤT (TOP PRIORITY):**
> **Phương pháp học tương phản:** Mỗi ví dụ dưới đây đều đối chiếu trực tiếp giữa lỗi sai điển hình của AI và cách biên tập tinh tế của dịch giả con người, giúp AI nhận thức rõ các "điểm mù" của mình trong quá trình chuyển ngữ.

### Ví dụ 1: Lỗi bôi vẽ & Phóng tác sến sẩm (Over-embellishment)
- **Bản gốc (JP):**
  > 君が生まれた時、空には大きな虹がかかっていたんだ。ここの神殿は、病気や薬の研究もしていてね……
- **Bản AI làm chưa tốt:**
  > *Khi con cất tiếng khóc chào đời, trên nền trời cao đã vắt ngang một dải cầu vồng rực rỡ. Đền thờ của ngài cũng là nơi nghiên cứu về bệnh tật cùng các loại nông dược...*
- **Bản dịch chuẩn người dịch (VI):**
  > *Khi con chào đời, trên bầu trời đã xuất hiện một dải cầu vồng thật lớn. Nơi đền thờ của Ngài còn nghiên cứu cả bệnh tật và thuốc thang nữa...*
- **Điểm sáng người dịch cần học tập:**
  - AI tự ý chèn các từ hoa mỹ cải lương (*"cất tiếng khóc"*, *"trên nền trời cao"*, *"vắt ngang"*, *"rực rỡ"*) làm sai lệch cảm xúc mộc mạc, tha thiết của người cha sắp mất.
  - Dùng sai từ ngữ phương ngữ: `病気や薬の研究` bị AI dịch thành *"các loại nông dược"* ❌; người dịch chọn từ ngữ đời thường, gần gũi: *"thuốc thang"* ✅.

---

### Ví dụ 2: Lỗi làm điệu cảm xúc & Tự suy diễn (Emotional Over-dramatization)
- **Bản gốc (JP):**
  > 『黄の神(アスファル)』は学問と支配者の神。ここの神殿は、勉強するためにたくさんのひとが集まっているんだよ。君も、頭が良いから、そこで学ぶのも良いかもしれないね。
- **Bản AI làm chưa tốt:**
  > *『Hoàng Thần Asfar』 là vị thần của học vấn và những bậc thống trị. Tại đền thờ của ngài, có rất nhiều người tụ hội về để học tập. Con gái của cha thông minh lắm, nên nếu sau này được học tập ở đó thì tốt biết bao.*
- **Bản dịch chuẩn người dịch (VI):**
  > *『Hoàng Thần Asfar』 là vị thần của học vấn và những người trị vì. Nơi đền thờ của Ngài có rất nhiều người tề tựu về để học tập. Con vốn rất thông minh, nên sau này đến đó học hỏi cũng là một ý hay đấy.*
- **Điểm sáng người dịch cần học tập:**
  - AI tự bịa thêm các cấu trúc sến sẩm không có trong nguyên tác: `君も、頭が良いから` bị suy diễn thành *"Con gái của cha thông minh lắm"*, *"thì tốt biết bao"* ❌.
  - Người dịch bám sát 100% dung lượng ý, tự nhiên và đĩnh đạc: *"Con vốn rất thông minh, nên sau này đến đó học hỏi cũng là một ý hay đấy"* ✅.

---

### Ví dụ 3: Lỗi dịch sát nghĩa đen & Khô cứng ngôn từ (Idioms & Diction)
- **Bản gốc (JP):**
  > 「本格リアル派」と銘打った商品は馬鹿ウケした。俺の懐は潤い、工作器具を買い揃え、素材代を十二分に賄い貯蓄すらできるようになった。
- **Bản AI làm chưa tốt:**
  > *Các sản phẩm được dán nhãn "trường phái thực tế đích thực" rất được đón nhận điên cuồng. Túi tiền của tôi được làm ẩm ướt, tôi sắm sửa đầy đủ các công cụ làm việc, chi trả thoải mái tiền nguyên liệu và thậm chí là tiết kiệm tiền.*
- **Bản dịch chuẩn người dịch (VI):**
  > *Những sản phẩm được gán mác "trường phái siêu thực" của tôi bán đắt như tôm tươi. Túi tiền của tôi rủng rỉnh hẳn lên, đủ để sắm sửa thêm dụng cụ, thoải mái chi trả tiền vật liệu và thậm chí còn có của ăn của để.*
- **Điểm sáng người dịch cần học tập:**
  - `馬鹿ウケした`: AI dịch thô cứng sát nghĩa đen (*"đón nhận điên cuồng"* ❌) → Người dịch dùng thành ngữ thuần Việt cực đắt: *"bán đắt như tôm tươi"* ✅.
  - `懐は潤い`: Bẫy dịch máy từ tượng hình (*"túi được làm ẩm"* ❌) → Người dịch dùng từ láy gợi cảm: *"rủng rỉnh hẳn lên"* ✅.
  - `貯蓄すらできる`: AI dịch khô khan (*"tiết kiệm tiền"* ❌) → Người dịch dùng cách nói dân gian gợi cảm giác sung túc: *"có của ăn của để"* ✅.

---

### Ví dụ 4: Lỗi dịch thô thán từ & Độc thoại nội tâm (Humor & Light Novel Tone)
- **Bản gốc (JP):**
  > 我ながら無邪気なもので、俺は歌声のようにオクタメテオライトの固有振動数と合致する音を出し、オクタメテオライトに触って「おー、ビリビリしてるビリビリしてる。おもしれー！」とはしゃいでいたのだが。……ええっ！？ マジじゃん！？ 魔法が出ましたけど！？ す、すげぇーッ！
- **Bản AI làm chưa tốt:**
  > *Tôi tự thấy mình thật ngây thơ, tôi phát ra âm thanh giống như tiếng hát trùng với tần số riêng của Oktameteorite, chạm vào nó và vui vẻ reo lên: "Ồ, nó đang run rẩy đang run rẩy này. Thú vị quá!". ……Hả!? Thật là như vậy sao!? Nhưng phép thuật đã phát ra rồi!? Th... thật tuyệt vời!*
- **Bản dịch chuẩn người dịch (VI):**
  > *Tôi, với sự ngây thơ của mình, đã thử phát ra âm thanh trùng với tần số đó như đang hát, rồi chạm vào viên Oktameteorite và reo lên: "Ồ, nó đang run lên này. Thú vị quá!". ……Hả?! Thiệt luôn?! Ra chiêu được luôn nè?! Đ... Đỉnh quááá!*
- **Điểm sáng người dịch cần học tập:**
  - Bắt trọn khẩu ngữ hóm hỉnh của giới trẻ: `マジじゃん！？` → `"Thiệt luôn?!"`, `魔法が出ましたけど！？` → `"Ra chiêu được luôn nè?!"`, `すげぇーッ！` → `"Đ... Đỉnh quááá!"`.

---

### Ví dụ 5: Lỗi phá vỡ nhịp ngắt câu cụt kịch tính (Cadence & Minimalist Ending)
- **Bản gốc (JP):**
  > 雷とは、雲の中で起きる大規模な静電気だ。静電気。電気。この水晶は、電気を喰って育つ。……もうおしまいだ。俺がのんびりと引きこもり生活を満喫している間に、人類文明は崩壊していた。
- **Bản AI làm chưa tốt:**
  > *Sét là hiện tượng tĩnh điện quy mô lớn xảy ra trong mây, và tĩnh điện cũng chính là điện. Loại tinh thể này đã ăn điện để lớn lên. ……Mọi chuyện đã kết thúc mất rồi. Trong khi tôi đang ung dung tận hưởng cuộc sống khép kín của mình thì văn minh nhân loại đã bị sụp đổ.*
- **Bản dịch chuẩn người dịch (VI):**
  > *Sét là hiện tượng tĩnh điện quy mô lớn xảy ra trong các đám mây.*  
  > *Tĩnh điện.*  
  > *Điện.*  
  > *Loại tinh thể này ăn điện để phát triển.*  
  > *……Thế là hết.*  
  > *Trong lúc tôi còn đang ung dung ở ẩn, nền văn minh nhân loại đã sụp đổ tan tành.*
- **Điểm sáng người dịch cần học tập:**
  - AI thường mắc tật "nối câu" bằng các liên từ bằng phẳng (*"và", "cũng chính là"*, *"trong khi... thì..."*), làm phá nát hoàn toàn nhịp thở ngột ngạt và sự sững sờ của nhân vật.
  - Người dịch tôn trọng tuyệt đối kỹ thuật ngắt câu cụt: `Tĩnh điện.` / `Điện.` / `Thế là hết.`, tạo hiệu ứng thị giác và nhịp ngắt kịch tính trước khi buông câu kết đắt giá: `"nền văn minh nhân loại đã sụp đổ tan tành"`.

---

### Ví dụ 6: Lỗi dùng từ Hán-Việt kiếm hiệp & Nhấn mạnh quá đà (Over-dramatic Xianxia Diction)
- **Bản gốc (JP):**
  > そうして問題を抱えつつも充実した山奥生活を送っていた俺だが、ある日、裏庭で隕石を拾った。小さなクレーターの中に落ちていた隕石はまだ少し熱を帯びていて、それが昨晩の流星群のものだろうという事を推測させた。
- **Bản AI làm chưa tốt:**
  > *Cứ thế, dù ôm đồm không ít nỗi niềm nhưng cuộc sống ẩn cư nơi thâm sơn cùng cốc của tôi vẫn trôi qua vô cùng êm ấm. Thế rồi vào một ngày nọ, tôi nhặt được một khối thiên thạch ở sau vườn. Khối thiên thạch nằm trong một hố va chạm nhỏ, hơi nóng vẫn còn vương lại khiến tôi đoán rằng nó rơi xuống từ trận mưa sao băng đêm qua.*
- **Bản dịch chuẩn người dịch (VI):**
  > *Cứ thế, dù ôm đồm không ít nỗi niềm nhưng cuộc sống ẩn cư giữa núi non hẻo lánh của tôi vẫn trôi qua vô cùng êm ấm. Thế rồi vào một ngày nọ, tôi nhặt được một mảnh thiên thạch ở sau vườn. Khối thiên thạch nằm gọn trong một hố va chạm nhỏ, hơi nóng vẫn còn vương lại, khiến tôi đoán rằng nó hẳn rơi xuống từ trận mưa sao băng đêm qua.*
- **Điểm sáng người dịch cần học tập:**
  - `山奥生活`: **Tuyệt đối cấm** dùng cụm từ *"nơi thâm sơn cùng cốc"* ❌. Đây là từ Hán-Việt cổ mang tính nhấn mạnh quá đà và sặc mùi truyện kiếm hiệp / tu tiên Trung Quốc. Bối cảnh truyện chỉ là chàng trai sống ẩn dật tại vùng núi Okutama (ngoại ô Tokyo) một cách bình dị, hiện đại. Dịch chuẩn xác: *"giữa núi non hẻo lánh"* (hoặc *"giữa núi rừng"*) vừa dung dị vừa đúng phong cách Light Novel ✅.

---

### Ví dụ 7: Lỗi dùng liên từ cổ trang truyện Trung Quốc (Chinese-style Transition)
- **Bản gốc (JP):**
  > 「まあ、その様子ならそうなんだろうさ。しょうもない男だ」
  > 言いながら、少女は俺が足元に捨てたヘンデンショーくんに目を留め、拾い上げて調べ出した。
- **Bản AI làm chưa tốt:**
  > *"Thôi, nhìn cái điệu bộ này thì đúng là vậy rồi. Đồ đàn ông vô tích sự."*
  > *Nói đoạn, ánh mắt cô gái dừng lại ở cậu bạn Hendensho đang nằm chỏng chơ dưới chân tôi, bèn cúi xuống nhặt lên ngắm nghía.*
- **Bản dịch chuẩn người dịch (VI):**
  > *"Thôi, nhìn cái điệu bộ này thì đúng là vậy rồi. Đồ đàn ông vô tích sự."*
  > *Vừa nói, ánh mắt cô gái vừa dừng lại ở cây trượng Hendensho đang nằm chỏng chơ dưới chân tôi, bèn cúi xuống nhặt lên ngắm nghía.*
- **Điểm sáng người dịch cần học tập:**
  - `言いながら`: AI tự tiện dùng liên từ *"Nói đoạn"* ❌. Đây là liên từ cổ trang, mang phong vị truyện chương hồi kiếm hiệp Trung Quốc, hoàn toàn không phù hợp và gây lạc quẻ trong văn phong Light Novel hiện đại.
  - Người dịch sử dụng cấu trúc tự nhiên, thuần Việt diễn đạt đúng hành động song song: *"Vừa nói, ánh mắt cô gái vừa dừng lại..."* ✅.

---

### Ví dụ 8: Lỗi lặp từ sở hữu thừa & Dùng từ Hán-Việt nhấn mạnh quá đà (Repetitive Pronouns & Over-dramatized Diction)
- **Bản gốc (JP):**
  > 私もしばらくは青梅を治めて、この辺りの人を魔物から守っていた。父と母と、妹と、幼馴染が補佐してくれてな。悪くない生活だったよ。モデル雑誌に載ってクラスメイトに持てはやされるより、無辜の人々を襲う魔物をぶっ倒して持てはやされる方が性に合っていた
- **Bản AI làm chưa tốt:**
  > *Tôi cũng từng cai quản Ome một thời gian, bảo vệ người dân quanh đây khỏi móng vuốt của đám ma vật. Cha mẹ tôi, em gái tôi và cả người bạn thanh mai trúc mã đã luôn ở bên cạnh phò tá tôi. Cuộc sống khi ấy cũng chẳng đến nỗi tệ...*
- **Bản dịch chuẩn người dịch (VI):**
  > *Tôi cũng từng cai quản Ome một thời gian, bảo vệ người dân quanh đây khỏi móng vuốt của đám ma vật. Cha mẹ, em gái và cả người bạn thuở nhỏ đã luôn ở bên cạnh hỗ trợ tôi. Cuộc sống khi ấy cũng chẳng đến nỗi tệ...*
- **Điểm sáng người dịch cần học tập:**
  - **Lặp từ thừa thãi:** Cụm *"Cha mẹ tôi, em gái tôi..."* lặp lại từ *"tôi"* liên tục khiến câu văn lê thê, đậm mùi dịch máy. Người dịch tinh gọn gàng, tự nhiên: *"Cha mẹ, em gái và cả người bạn thuở nhỏ đã luôn ở bên cạnh hỗ trợ tôi"*.
  - `幼馴染`: Không dùng từ sặc mùi kiếm hiệp/ngôn tình Trung Quốc là *"thanh mai trúc mã"* ❌; ưu tiên từ ngữ Light Novel đời thường: *"bạn thuở nhỏ"* ✅.
  - `補佐`: Không dùng từ nhấn mạnh quá đà mang âm hưởng cung đình/vua tôi là *"phò tá"* ❌; trong bối cảnh đời thường gia đình và bạn bè san sẻ giúp đỡ nhau, bắt buộc dùng từ tự nhiên: *"hỗ trợ / trợ giúp / giúp đỡ"* ✅.

---

### Ví dụ 9: Lỗi dùng từ Hán-Việt cổ cứng nhắc thay vì khẩu ngữ tự nhiên (Idiomatic Diction vs Archaic Chinese-Vietnamese)
- **Bản gốc (JP):**
  > いざという時の逃走ルートを考えて目線で裏口を探していると、窓際の棚にオルゴールが置いてあるのを見つけた。
- **Bản AI làm chưa tốt:**
  > *Trong lúc đảo mắt tìm cửa sau để phòng sẵn đường thoát thân phòng khi hữu sự, tôi chợt thấy một chiếc hộp âm nhạc đặt trên kệ cạnh cửa sổ...*
- **Bản dịch chuẩn người dịch (VI):**
  > *Trong lúc đảo mắt tìm cửa sau để phòng sẵn đường thoát thân khi có biến, tôi chợt thấy một chiếc hộp âm nhạc đặt trên kệ cạnh cửa sổ...*
- **Điểm sáng người dịch cần học tập:**
  - `いざという時`: Dịch máy thường chuyển thành các từ ngữ cứng nhắc, mang màu sắc văn kiện hoặc Hán-Việt cổ như *"phòng khi hữu sự"*, *"lúc nguy cấp"* ❌.
  - Người dịch nắm bắt tâm lý nhân vật trẻ tuổi (đặc biệt là otaku/thanh niên hiện đại), chọn cách diễn đạt thuần Việt đậm chất đời thường: **"khi có biến"** (hoặc *"lỡ có biến"*) ✅, vừa tự nhiên, giàu sức sống vừa đúng chất hóm hỉnh của Light Novel.

---

### Ví dụ 10: Lỗi tô vẽ quá đà & Chèn từ ngữ cảm xúc thừa thãi (Over-embellished Emotional Phrases)
- **Bản gốc (JP):**
  > ヒーロー扱いは気持ち良かったし、善行はスカッとしたし、チヤホヤされれば鼻が高くなる。
- **Bản AI làm chưa tốt:**
  > *Được coi như anh hùng thì sướng rơn cả người, làm việc thiện thì thấy lòng thanh thản, còn được người ta tung hô tâng bốc thì mũi phổng cả lên.*
- **Bản dịch chuẩn người dịch (VI):**
  > *Được coi như anh hùng thì vui sướng, làm việc thiện thì thấy lòng thanh thản, còn được người ta tung hô thì hãnh diện.*
- **Điểm sáng người dịch cần học tập:**
  - AI mắc tật tô vẽ quá đà, tự ý chèn các từ ngữ cảm xúc phóng đại thừa thãi (*"sướng rơn cả người"*, *"mũi phổng cả lên"*, lặp từ thừa *"tung hô tâng bốc"*) làm câu văn bị sến sẩm, cường điệu hóa cảm xúc nhân vật không cần thiết.
  - **Bài học cốt lõi:** Không cần tô vẽ thêm nội dung. Câu văn cần gãy gọn đủ ý. Người dịch giữ câu văn tự nhiên, đúng mực và gần gũi với phong cách tác giả: `気持ち良かった` → *"vui sướng"*, `鼻が高くなる` → *"hãnh diện"*.



