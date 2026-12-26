# Cẩm Nang Văn Phong Chi Tiết (Style Guide & Nuances)

Tài liệu quy chuẩn các sắc thái và định dạng đặc thù riêng của bộ truyện (mã Mục `1–10` ổn định để tra qua `style_extractor.py`).

---

## 1. Giọng Nói Ngọng & Biến Âm (Speech Nuances & Baby Talk)

- **Toàn Hiragana ≠ nói ngọng:** Nguyên tác viết toàn bộ thoại bằng Hiragana để thể hiện giọng ngây thơ/thoái lui nhận thức (như Tiên Tri Pháp Sư, trẻ em) thì dịch bằng tiếng Việt chuẩn, hồn nhiên (*"không sao ạ"*, *"cháu làm được"*), **không tự biến âm thành ngọng**.
- **Khi bản gốc thực sự ngọng/líu lưỡi:**
  - ❌ **Cấm** dùng gạch nối chia cắt từ (`cẩ-n thậ-n`, `khô-ng sa-o`, `chà-o`).
  - ✅ **Dùng** biến âm phụ âm/vần nhẹ nhàng: `"H-hông... sao?"`, `"Chào bủi sán!"`, `"Mừn dề nà ạ!"`, `"Nủ ngon ạ!"`.

---

## 2. Quy Tắc Viết Hoa Toàn Bộ (ALL CAPS)

Áp dụng khi nhân vật hét toáng, gầm rú (`雄叫び`) hoặc phấn khích tột độ bùng nổ âm lượng:
- Dùng chữ in hoa toàn bộ: `"BẮN ĐI, A-A-A!!"`, `"TRÁNH XA RA MAU!"`, `"Đ... ĐỈNH QUÁÁÁ!"`.
- Không lạm dụng cho câu nói lớn tiếng thông thường.

---

## 3. Xưng Gọi Nhân Vật Trong Lời Dẫn Truyện

- **Hạn chế dùng `"kẻ"` cho nhân vật chính diện / người tốt:** Dùng `"người"` cho người tốt (*"người mà ai cũng biết"*); chỉ dùng `"kẻ"` khi chỉ tính xấu, phản diện hoặc tự trào (*"một kẻ thất bại"*, *"kẻ lười biếng"*).
- **Đại từ ngôi thứ ba khi nhân vật chính (ngôi 1 `"tôi"`) dẫn chuyện / độc thoại:** Dùng đầy đủ **`cô ấy`**, **`em ấy`**, **`anh ấy`**, **`cô ta`**, **`anh ta`** (hoặc tên nhân vật); tránh dùng trơ trọi `cô`, `anh` gây cụt hoặc nhầm sang đối thoại trực tiếp.

---

## 4. Ngoại Truyện & Góc Nhìn Nhân Vật (Side Stories)

- Giữ đúng ngôi kể và điểm nhìn (`01-translation-core.md`) cùng giọng tường thuật trung tính (`expression-guide.md` Mục `2.1`).

---

## 5. Quy Chuẩn Ngoặc `『』`, `「」` & Hội Thoại Nhiều Đoạn

1. **Đổi `『』` thành `""` hoặc `''`:**
   - Định danh / giới thiệu chính thức danh hiệu, tên tác phẩm, tiêu đề, biển hiệu trong dẫn truyện → `""` (*`được gọi là "Phù Thủy Ome"`*).
   - Lồng bên trong lời thoại (`「...『...』...」`) → nháy đơn `'...'` (*`"người ta gọi tôi là 'Phù Thủy Ome'"`*, *`"Nếu hỏi thẳng 'Đây có phải là tỏ tình không?' thì..."`*).
2. **Bỏ hẳn `『』`** khi đối tượng chỉ là bổ ngữ trần thuật thông thường (*✅ `Tôi và Phù Thủy Ome cùng bước vào nhà.`*).
3. **Ngoặc `「...」` nhấn mạnh / ẩn dụ trong dẫn truyện:** Dịch đúng nét nghĩa theo chủ thể ngữ cảnh rồi giữ `""` (`魔法が「もったいぶって」発動する` → *ma pháp kích hoạt một cách `"từ tốn"`*, không dịch đen `"làm bộ"`).
4. **Hội thoại kéo dài nhiều đoạn (`「...` / `...」`):** Mở `"` ở đầu đoạn thoại đầu tiên và **chỉ đóng `"` ở cuối đoạn kết thúc lượt thoại** (khớp 1:1 với `「`/`」`), cách đoạn bằng 1 dòng trống, không đóng/mở lặp giữa chừng:
   ```text
   "Cũng không hẳn thế đâu. Dù sao thì việc thành lập gia đình hay sinh con sau thảm họa Gremlin đúng là hiếm thật.

   Dạ Phù Thủy có hai cô con gái, chồng cô ấy cũng vẫn khỏe mạnh."
   ```

---

## 6. Từ Tượng Thanh, Phiên Âm Biểu Cảm & Dấu Kéo Dài Âm (Onomatopoeia & Expression)

1. **Từ láy tiếng Việt tự nhiên (không kiểm soát theo hình thái):**
   - Được phép dùng bình thường mọi từ láy tiếng Việt khớp nghĩa và cường độ nguyên tác (kể cả khi câu JP không có `オノマトペ`, vd `run rẩy`, `vội vã`, `bồn chồn`, `dài đằng đẵng` cho `長い長い`, `quạt phẩy phẩy`); chỉ tránh tự thêm từ láy làm phóng đại vượt mức gốc.
2. **Phiên âm tự nhiên cho tiếng thở, tiếng cười & biểu cảm** (thay vì dịch cứng *"Hộc, hộc"*, *"Hà hà"*, *"cười thầm"*):
   - `はぁっ、はぁっ` / `はぁ、はぁ` → `Hah, hah...` | `はぁ…` / `ハァ` → `Haa...` *(hoặc `Haizz...` khi ngao ngán)*
   - `はは` / `あはは` → `Haha` / `Ahaha` | `くくッ` → `Kukuh...` | `ふふん` → `Fufun...` | `おや / あら` → `Ara`
   - **Ngoại lệ tiếng Việt:** `チッ` → `Chậc` *(không dịch "chậc một tiếng")*.
3. **Dấu ba chấm, dấu sóng (`〜`/`～`), `――` đầu thoại & kéo dài nguyên âm:**
   - **Ba chấm (`…`):** `……` → `...`; từ 3 ký tự `…` trở lên (`…………`) → tối đa 6 dấu `......` và bỏ `。` ngay sau (`…………。` → `......`).
   - **Dấu sóng (`〜`/`～`):** Ngữ khí/phụ đề (`あ～`, `Drago～!`, `～...～`) → `~` ASCII (`"À~"`, `"Drago~!"`, `~...~`); khoảng số (`１～３mm`) → `1 - 3 mm` / `từ 1 đến 3mm` (hoặc `xấp xỉ 3 mm` nếu mang ý xấp xỉ); mặc định mọi trường hợp khác → `~` ASCII.
   - **Gạch ngang đầu thoại (`――`/`――――`):** Đổi thành `...` (tối đa `......`, vd `"......Tóm lại là như vậy đấy..."`).
   - **Kéo dài nguyên âm:** Kéo dài chữ cái tương ứng (`うおおおおおおお` → `Uooooooo`, `ĐỈNH QUÁÁÁ`). Riêng `ー` trong ngoặc ma pháp ngữ tuân theo Mục 7.

---

## 7. Quy Chuẩn Trình Bày Câu Niệm Chú Ma Pháp (Chant Nuances & Spell Formatting)

- **Phân tách nghĩa & ma pháp ngữ cổ:** Phần nghĩa tiếng Việt đặt **bên ngoài** ngoặc đơn; phần ma pháp ngữ cổ (Katakana/Romaji/`×`/`×o×`) đặt **bên trong** `(...)`.
- **Dấu `ー` trong ma pháp ngữ:** Đổi thành gạch nối `-`, kể cả ở đầu mảnh nối âm (`覚えたーッノ` → `đã nhớ lấy (-tno)`; `ケーヤァブ・ト` → `Keyaabu-to`; `ダゥア゛ー` → `Dau-a-a`).
- **Dấu chấm giữa `・`:** Trong cùng ngoặc `(...)` đổi thành khoảng trắng ` ` (`ジン・ガ` → `(Jin Ga)`, `ドゥ・ヴァアラー` → `(Du Vaara)`); **ngoài** ngoặc để ngăn vế nghĩa thì giữ nguyên `・`.
- **Ví dụ chuẩn:**
  - `Đi săn (×××) hay bị săn (Pora ××××).`
  - `"Hỡi người (Zey), hãy chìm sâu vào dòng sông băng (Torika Toruka). Hãy an giấc nơi tầng đất đóng băng vĩnh cửu (E Nasheka Vaara)!"`
  - `"Ánh trăng (××)・làn gió mát (×× Fifi)・tất cả hãy hóa thành băng tuyết (Ii Vaara)."`

---

## 8. Chính Sách Chuyển Ngữ Thuật Ngữ, Ruby & Viết Hoa

### 1. Hán-Việt thông dụng cho thuật ngữ Fantasy cố định
- Dùng Hán-Việt quen thuộc cho kỹ năng, ma pháp, chủng tộc, danh hiệu: **`Hỏa Long`** (thay *Rồng Lửa*), **`Thủy Ma Pháp`**, **`Lôi Tinh Linh`**, **`Thiên Thạch`**. *(Tầng từ vựng trong trần thuật/thoại tuân theo `02-anti-ai-style.md` và `expression-guide.md` Mục `2.2`.)*

### 2. Chuyển đổi Hán-Việt tối nghĩa
- Nếu dịch âm Hán-Việt trực tiếp quá cổ/tối nghĩa, đổi sang Hán-Việt đồng nghĩa thông dụng hoặc thuần Việt thoát nghĩa:
  - `鎧竜` → ❌ `Khải Long` → ✅ **`Thiết Long`** (hoặc *Thiết Giáp Long*); `神官` → **`Giáo sĩ`** / **`Tu sĩ`**.

### 3. Định danh Fantasy toàn cầu
- Giữ chuẩn thuật ngữ Fantasy phổ quát (`Mana`, `Elf`, `Dwarf`...); địa danh/tổ chức mới ưu tiên phiên âm Katakana dạng Romaji chuẩn.

### 4. Định vị tầng từ vựng theo ngữ cảnh
- Áp dụng trực tiếp quy tắc định vị 2 chiều tại `expression-guide.md` Mục `2.2`.

### 5. Xử lý Furigana / Ruby ghép liền & dấu nhấn Bouten
- **Trong văn xuôi/thoại:** Bỏ phần chú âm lặp dính liền sau Kanji/từ ngoại lai và dịch nhất quán theo tên chính (`銃杖ガン・ワンド` → `súng trượng`, `賢者の杖ワイズ・ワンド` → `Trượng Hiền Giả`, `ルシファーLucifer` → `Lucifer`). Với sinh vật/khái niệm mới có **Kanji rõ nghĩa kèm ruby Katakana ít phổ thông**, ưu tiên tên Hán-Việt dễ hiểu theo Kanji (`紅眼獣カーバンクル` → `Hồng Nhãn Thú`) thay vì giữ ngoại lai; không chèn chú thích ngoặc đơn thừa cho từ đã quen (`CEO`, `ozoni`).
- **Ngoại lệ chơi chữ:** Khi ruby mang nghĩa khác hẳn Kanji để tạo ẩn ý tác động đến mạch hiểu, chọn nghĩa phù hợp ngữ cảnh nhất.
- **Bouten ghép liền (`、、`, `、、、、`):** Bỏ toàn bộ dấu `、` dính liền sau từ nhấn mạnh (`これ、、`, `譲られた、、、、品`) và thể hiện nhấn mạnh tự nhiên bằng tiếng Việt.
- **Phân biệt Mục 7 & `glossary.md`:** Không áp dụng quy tắc bỏ ruby cho câu niệm chú ma pháp (Mục 7). Trong `glossary.md`, cột JP có thể ghi kèm ruby trong ngoặc đơn, cột VI ghi tên gọn.

### 6. Quy chuẩn viết hoa & viết thường thuật ngữ giữa câu
- **Viết thường giữa câu:** Thuật ngữ thường và khái niệm chung không viết hoa chữ đầu khi không đứng đầu câu, kể cả khi `glossary.md` viết hoa đầu dòng (`vòng nén ma pháp kiểu Quant`, `cơ chế vô niệm`, `người siêu việt`, `thợ rèn trượng phép`, `vị trí trống`).
- **Giữ viết hoa:** Đầu câu/sau dấu ngắt câu; tên riêng nhân vật, địa danh, tổ chức, tạo tác riêng và danh hiệu cá nhân (`Oori Kenshi`, `Vương quốc Rus`, `Tập đoàn Vũ Tiên`, `Kim Khoa Ngọc Trượng`, `Lam Phù Thủy`); từ mượn Fantasy quốc tế/tên ngoại lai (`Gremlin`, `Slime`, `Elf`, `Quant`, `Tiamat`). *(ALL CAPS theo Mục 2.)*

---

## 9. Quy Chuẩn Xưng Hô & Kính Ngữ Tiếng Nhật (Pronouns & Honorifics Policy)

1. **Kính ngữ, hậu tố & cách gọi thân tộc (Mục 9.2):**
   - Giữ nguyên hậu tố danh xưng (`-sensei`, `-sama`, `-san`, `-kun`, `-chan`, `-dono`) cho cả tên riêng lẫn **biệt danh/danh hiệu** khi bản gốc có dùng (`Oori-san`, `Kei-chan`, `Lam Phù Thủy-san`, `Phù Thủy-sama`; cấm dịch `様` thành `đại nhân` và không dịch `殿` thành `ngài` trong giao tiếp đời thường).
   - Giữ nguyên cách gọi thân tộc Nhật khớp mặt chữ khi **gọi trực tiếp trong thoại**: `Nii-san` (`兄さん`), `Nii-chan` (`兄ちゃん`), `Onii-san`/`Onii-chan`, `Nee-san`/`Nee-chan`, `Onee-san`/`Onee-chan`, `Jii-chan` (`爺ちゃん`/`お爺ちゃん`), `Baa-chan` (`婆ちゃん`/`お婆ちゃん`). **Không giữ** khi nhắc gián tiếp người thân người khác (*anh trai cậu*), gọi người lạ lịch sự (*cậu/anh*) hoặc trong dẫn truyện/hồi tưởng (*anh trai*).
   - **Ngoại lệ theo `relationships.md`:** Cách gọi thân mật đã chốt được ưu tiên hơn hậu tố (vd: Ohinata Kei gọi Lam Phù Thủy là `chị Lam` cho cả `青さん` trong thoại và thư; `お弟子くん` → `cậu đệ tử`).
2. **Gọi tên trực tiếp:** Ưu tiên gọi thẳng tên thay vì chèn đại từ nhân xưng thừa (`"Taro, mau nấp ra sau tôi!"` thay vì `"Anh Taro, mau nấp..."`). *(Quy tắc đơn nghĩa cấm `/` khi ghi bảng `relationships.md` xem `tooling-guide.md`.)*

---

## 10. Quy Chuẩn Tên Nhân Vật (Character Naming Policy)

- Giữ nhất quán tên nhân vật theo `characters.md` / `precedent_search.py`; nhân vật mới chưa có tiền lệ ưu tiên phiên âm Katakana dạng Romaji chuẩn.
