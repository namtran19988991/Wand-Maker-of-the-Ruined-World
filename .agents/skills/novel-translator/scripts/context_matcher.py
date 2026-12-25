#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pre-flight Context Matcher - Novel Translator
Tự động quét toàn bộ văn bản nguyên tác tiếng Nhật của chương,
so khớp với cơ sở dữ liệu characters.md, relationships.md, glossary.md và style-guide.md
để trích xuất bảng ngữ cảnh tinh gọn và quy chuẩn văn phong đặc thù của chương.
"""

from __future__ import annotations

import sys
import os

# Ngăn chặn tạo bytecode cache
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

import re
from pathlib import Path

# Đảm bảo in UTF-8 trên Windows console
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

# Nạp module trap_scanner cùng thư mục
try:
    from trap_scanner import (
        find_phrase_positions,
        format_traps_report,
        matching_source_lines,
        scan_chapter_traps,
        snippet_around_phrase,
    )
except ImportError:
    script_dir = Path(__file__).resolve().parent
    sys.path.insert(0, str(script_dir))
    from trap_scanner import (
        find_phrase_positions,
        format_traps_report,
        matching_source_lines,
        scan_chapter_traps,
        snippet_around_phrase,
    )


# Các từ chung chung, danh từ chung tránh bắt nhầm khi cắt ngắn
GENERIC_STOPWORDS = {
    "魔女", "魔法使い", "魔術師", "魔法", "魔力", "魔物", "魔獣", "世界",
    "教授", "助教", "先生", "学長", "組長", "隊長", "人間", "少女", "少年",
    "当代", "先代", "初代", "次世代", "二代目", "三代目", "四代目", "五代目",
    "majo", "no", "san", "sama", "kun", "chan", "kokabu"
}

PREFIX_CLEAN = r'^(?:故・|元・|大・|小・|第[0-9一二三四五六七八九十]+)'
SUFFIX_CLEAN = r'(?:助教|教授|先生|組長|隊長|三曹|二曹|一曹|曹長|士長|閣下)$'
HONORIFIC_SUFFIXES = ("ちゃん", "くん", "さん", "様", "さま", "先生", "教授", "どの", "殿", "先輩")
TITLE_LIKE_KANJI = ("魔女", "魔法", "教授", "助教", "先生", "三曹", "大統領")

AMBIGUOUS_TERM_PATTERNS = {
    # Tránh bắt nhầm động từ/từ ghép (を〜渡り, に〜渡り, 渡り合う, 渡り鳥, 澄み渡り, 響き渡り, 渡りに船)
    "渡り": re.compile(
        r"(?<![をにみきびぎしちいりも])渡り(?!合|鳥|に船|歩|廊下|付け|初め)"
        r"(?=[」』のがを先へはで、。も]|さえ)"
    ),
}


def term_matches_text(term: str, text: str) -> bool:
    pattern = AMBIGUOUS_TERM_PATTERNS.get(term)
    if pattern is not None:
        return bool(pattern.search(text))
    return term in text


def declared_names(name_cell: str) -> list[str]:
    return [
        name for entry in re.split(r'[/()（）【】\[\]「」『』,，、;；]', name_cell)
        if (name := entry.strip(" *"))
    ]


def bold_cell(value: str) -> str:
    text = value.strip()
    if len(text) >= 4 and text.startswith("**") and text.endswith("**"):
        return text
    return f"**{text}**"


def source_cell(matches, use_trap_filter: bool = False) -> str:
    radius = 12 if use_trap_filter else 16
    return "<br>".join(
        f"Dòng {line_no} `{phrase}` — {snippet_around_phrase(line, phrase, radius=radius, use_trap_filter=use_trap_filter).replace('|', '&#124;')}"
        for line_no, phrase, line in matches
    )


def shorten_cell(text: str, max_len: int = 120) -> str:
    text = text.strip()
    if len(text) <= max_len:
        return text
    return text[: max_len - 3].rstrip() + "..."


def has_meaningful_chars(token: str, min_count: int = 2) -> bool:
    """Chỉ giữ token có ít nhất min_count ký tự thực (chữ cái, số, Kana, Kanji), loại ký hiệu như ××××."""
    return len(re.findall(r'[A-Za-z0-9\u3040-\u30ff\u4e00-\u9fff]', token)) >= min_count


def strip_descriptive_parens(raw_entry: str) -> str:
    """Loại bỏ chú giải mô tả trong ngoặc đơn (vd: '(電波/電気を喰う結晶)') khi quét glossary."""
    def repl(match):
        inner = match.group(1)
        if any(p in inner for p in ("の", "を", "が", "に", "で", "と", "は")) or len(re.findall(r'[\u3040-\u30ff\u4e00-\u9fff]', inner)) >= 8:
            return " "
        return match.group(0)
    return re.sub(r'[（(]([^()（）]+)[）)]', repl, raw_entry)


def generate_hierarchical_variants(raw_entry: str, *, split_no: bool = True, is_chant: bool = False) -> list:
    """
    Tự động sinh các biến thể tìm kiếm theo nguyên tắc Longest-to-Shortest Window
    dựa trên các phân cách tự nhiên mà không tách vụn câu thần chú hoặc cụm mô tả giải thích.
    """
    variants = []
    seen = set()

    def add(v):
        v = v.strip()
        if len(v) >= 2 and has_meaningful_chars(v, 2) and v.lower() not in seen and v.lower() not in GENERIC_STOPWORDS:
            seen.add(v.lower())
            variants.append(v)

    if is_chant:
        for seg in re.split(r'[/]', raw_entry):
            seg = seg.strip()
            if not seg:
                continue
            add(seg)
            m = re.match(r'^([^「『]+)[「『](.+)[」』]$', seg)
            if m:
                prefix, inner = m.group(1).strip(), m.group(2).strip()
                if has_meaningful_chars(prefix, 3):
                    add(prefix)
                if has_meaningful_chars(inner, 5):
                    add(inner)
        variants.sort(key=lambda s: len(s), reverse=True)
        return variants

    source_text = raw_entry if split_no else strip_descriptive_parens(raw_entry)
    if not split_no:
        # Bảo toàn cụm ghép có ngoặc nằm giữa chuỗi (vd: '幽霊（不可視）グレムリン' -> '幽霊グレムリン' / '幽霊不可視グレムリン'),
        # không tách mảnh đứng sau ngoặc thành từ đơn độc lập ('グレムリン') gây khớp nhầm vào các biến thể khác.
        tokens = []
        for seg in re.split(r'[/,，、;；・]', source_text):
            seg = seg.strip()
            if not seg:
                continue
            if re.search(r'\S[（(][^()（）]+[）)]\S', seg):
                tokens.append(re.sub(r'[（(][^()（）]+[）)]', '', seg).strip())
                tokens.append(re.sub(r'[（()）]', '', seg).strip())
            else:
                for p in re.split(r'[()（）【】\[\]「」『』]', seg):
                    if p.strip():
                        tokens.append(p.strip())
    else:
        tokens = [p.strip() for p in re.split(r'[/()（）【】\[\]「」『』,，、;；・]', source_text) if p.strip()]

    # Tầng 1: Full token & bỏ khoảng trắng
    for tok in tokens:
        add(tok)
        add(tok.replace(" ", "").replace("　", ""))

    # Tầng 2: Tách theo ranh giới tự nhiên (khoảng trắng, và trợ từ 'の' nếu được bật)
    for tok in tokens:
        for sub in tok.split():
            add(sub)
        if split_no and "の" in tok:
            for sub in tok.split("の"):
                add(sub)

    # Tầng 3: Tách tiền tố / hậu tố chức vị tự nhiên
    for tok in list(variants):
        stripped_prefix = re.sub(PREFIX_CLEAN, '', tok).strip()
        if stripped_prefix != tok:
            add(stripped_prefix)
        stripped_suffix = re.sub(SUFFIX_CLEAN, '', tok).strip()
        if stripped_suffix != tok:
            add(stripped_suffix)

    # Sắp xếp từ dài nhất đến ngắn nhất (Longest-to-Shortest Window)
    variants.sort(key=lambda s: len(s), reverse=True)
    return variants


def parse_markdown_table(file_path: Path):
    """Đọc và trích xuất các dòng trong bảng markdown."""
    if not file_path.exists():
        return []
    content = file_path.read_text(encoding="utf-8")
    lines = content.splitlines()
    rows = []
    current_category = ""

    for line in lines:
        line_str = line.strip()
        if line_str.startswith("## ") and not "Hướng Dẫn" in line_str and not "Quy Tắc" in line_str:
            current_category = line_str.replace("## ", "").strip()
            continue
        if not line_str.startswith("|") or line_str.startswith("|---") or "Tên gốc" in line_str or "Người nói" in line_str:
            continue
        cols = [c.strip() for c in line_str.split("|")[1:-1]]
        if cols:
            rows.append({
                "category": current_category,
                "cols": cols
            })
    return rows




COMMON_NON_HONORIFIC_SAN = (
    "皆さん", "お兄さん", "お姉さん", "兄さん", "姉さん", "奥さん", "旦那さん",
    "お母さん", "お父さん", "母さん", "父さん", "おばあさん", "おじいさん",
    "婆さん", "爺さん", "伯父さん", "叔父さん", "伯母さん", "叔母さん",
    "おじさん", "おばさん", "おっさん", "オバさん", "あちらさん",
    "店員さん", "大家さん", "患者さん", "お客さん", "坊ちゃん",
)

NON_HONORIFIC_HIRA_ENDINGS = (
    "たくさん", "みなさん", "おっさん", "おじさん", "おばさん", "あちらさん",
    "いくん", "つくん", "とくん", "てくん", "でくん", "くくん", "すくん",
    "ぬくん", "ぶくん", "むくん", "るくん", "うくん",
)

COMMON_KATA_COMPOUND_TAILS = (
    "グレムリン", "コミュニティ", "アタッチメント", "キャンパス", "セキュリティ",
    "カスタマイズ", "プランクトン", "スタビライザー", "スターターキット",
    "ツートップ", "スクロール", "コントロール", "エネルギー", "ステーション",
    "エレベーター", "ウィリアムズ", "ダイダラボッチ",
)


def _has_honorifics(jp_text: str) -> bool:
    """Kiểm tra hậu tố kính ngữ thật, tránh dương tính giả như 'よほどの' hay 'ちゃんと'."""
    if find_phrase_positions(jp_text, "様"):
        return True

    kanji_kata_hon = re.compile(
        r'(?<![\u4e00-\u9faf\u30a1-\u30f6ー])([\u4e00-\u9faf\u30a1-\u30f6ー]{1,8})'
        r'(?:さん|ちゃん(?!と)|くん(?![だでのなじゃっ])|先生|'
        r'(?<![沈宮神御])殿(?=[、。！？!?\s」』）はがをにでとも])|'
        r'どの(?=[、。！？!?\s」』）はがをにでとも]))'
    )
    for m in kanji_kata_hon.finditer(jp_text):
        word = m.group(0)
        if word in COMMON_NON_HONORIFIC_SAN or any(word.endswith(c) for c in COMMON_NON_HONORIFIC_SAN):
            continue
        return True

    kanji_hira_hon = re.compile(
        r'[\u4e00-\u9faf][\u3040-\u309f]{1,5}(?:さん|ちゃん(?!と)|くん(?![だでのなじゃっ]))'
    )
    for m in kanji_hira_hon.finditer(jp_text):
        word = m.group(0)
        if any(word.endswith(e) for e in NON_HONORIFIC_HIRA_ENDINGS):
            continue
        if any(word.endswith(c) for c in COMMON_NON_HONORIFIC_SAN):
            continue
        return True

    return False


def _detect_ruby_and_bouten(jp_text: str) -> tuple[bool, bool]:
    """Phát hiện furigana/ruby ghép liền và dấu chấm nhấn mạnh bouten (、、)."""
    has_bouten = bool(re.search(r'、、+', jp_text))
    has_inline_ruby = bool(
        re.search(
            r'[\u4e00-\u9faf]{1,4}[\u30a1-\u30f6ー]+・[\u30a1-\u30f6ー]+|'
            r'(?:[\u4e00-\u9faf]{1,3}[\u30a1-\u30f6ー]{2,}){3,}',
            jp_text,
        )
        or re.search(r'[\u4e00-\u9faf\u30a1-\u30f6ー]{2,}[A-Za-z][a-z]{2,}', jp_text)
        or re.search(r'杖ワンド|変異者ミュータント', jp_text)
    )
    if not has_inline_ruby:
        for m in re.finditer(r'[\u4e00-\u9faf]{4,}[\u30a1-\u30f6ー]{6,}', jp_text):
            word = m.group(0)
            ctx = jp_text[max(0, m.start() - 8) : min(len(jp_text), m.end() + 8)]
            if "×" in ctx or "゛" in word:
                continue
            if any(tail in word for tail in COMMON_KATA_COMPOUND_TAILS):
                continue
            has_inline_ruby = True
            break

    return has_inline_ruby, has_bouten


def detect_style_nuances(jp_text: str):
    """
    Tự động quét các hiện tượng văn phong đặc thù của chương và trích xuất quy chuẩn tương ứng
    từ style-guide.md (giúp AI không cần mở đọc thủ công file style-guide.md 150 dòng).
    """
    nuances = []

    # 1. Phát hiện câu niệm chú ma pháp (Mục 7)
    chant_patterns = [
        r'[✕✖×]{2,}(?!ちゃん|さん|くん)',
        r'[✕✖×][\u30a0-\u30ffA-Za-z0-9][✕✖×]',
        r'[アイウエオァィゥェォ]゛',
        r'(?:火よ|凍れ|凍る投げ槍|撃て|沸き立て|君よ)[\u30a0-\u30ff・゛×]+',
        r'[A-Za-z]{2,}[\u30a0-\u30ff]{2,}\s+[A-Za-z]{2,}',
        r'ヴァア?ラー|ジン・?ガ|ガルー?ガ|デーニッ|レトェ|Vaara|Jin Ga|Retoe|Torika|Garuga',
    ]
    has_chant = any(re.search(p, jp_text) for p in chant_patterns)
    if has_chant:
        nuances.append({
            "title": "⚡ QUY CHUẨN NIỆM CHÚ MA PHÁP (Mục 7 style-guide.md)",
            "rules": [
                "Nghĩa tiếng Việt đặt ở BÊN NGOÀI dấu ngoặc đơn.",
                "Phần ma pháp ngữ cổ đại / Katakana / ký tự niệm chú bắt buộc đặt BÊN TRONG ngoặc đơn `(...)`.",
                "Dấu kéo dài `ー` trong Katakana ma pháp ngữ (kể cả đứng đầu mảnh như `ーッノ`) chuyển thành gạch nối `-` (ví dụ `(-tno)`, `Keyaabu-to`).",
                "Dấu chấm giữa `・` trong ngoặc ma pháp ngữ `(...)` đổi thành khoảng trắng ` ` (ví dụ `ェトロヴ・カ` -> `(Etorovu Ka)`).",
                "Ví dụ chuẩn: \"Hỡi ngọn lửa (Jin Ga).\", \"Đóng băng đi (Vaara)!\", \"Vũ khí (Garuga), quyết tâm (xox)\"."
            ]
        })

    # 2. Phát hiện nói ngọng / thoái lui nhận thức (Mục 1)
    baby_talk_patterns = [r'でちゅ', r'〜ぁ', r'きょわい', r'しゅごい', r'未来視.*(?:俺|幼児|退行|赤ちゃん|子供)']
    has_baby_talk = any(re.search(p, jp_text) for p in baby_talk_patterns) or ("未来視" in jp_text and "あいたかった" in jp_text)
    if has_baby_talk:
        nuances.append({
            "title": "👶 QUY CHUẨN NÓI NGỌNG & BIẾN ÂM (Mục 1 style-guide.md)",
            "rules": [
                "TUYỆT ĐỐI CẤM dùng dấu gạch nối chia cắt từ (như `cẩ-n thậ-n`, `chà-o`, `mừ-ng`).",
                "Dùng biến âm phụ âm/vần ngọt ngào và tự nhiên: \"H-hông... sao?\", \"Mừn dề nà ạ!\", \"Nủ ngon ạ!\"."
            ]
        })

    # 3. Phát hiện dấu ngoặc vuông kép 『』 (Mục 5)
    if "『" in jp_text or "』" in jp_text:
        rules = [
            "Chỉ đổi thành dấu nháy kép/đơn khi mang ý nghĩa ĐỊNH DANH / DANH HIỆU chính thức (Ví dụ: được gọi là \"Phù Thủy Ome\").",
            "BẮT BUỘC BỎ HẲN dấu ngoặc kép khi đối tượng chỉ là bổ ngữ trần thuật thông thường (Ví dụ: Tôi và Phù Thủy Ome cùng bước vào...)."
        ]
        if re.search(r'「[^」]*『[^』]*』', jp_text):
            rules.insert(1, "Nếu `『...』` lồng bên trong lời thoại `「...」` (`「...『...』...」`), đổi thành nháy đơn `'...'` bên trong ngoặc kép (`\"...'...'...\"`).")
        nuances.append({
            "title": "🏷️ QUY CHUẨN XỬ LÝ NGOẶC VUÔNG KÉP 『』 (Mục 5 style-guide.md)",
            "rules": rules
        })

    # 3b. Phát hiện hội thoại kéo dài qua nhiều đoạn văn (Mục 5.4)
    has_multiparagraph_dialogue = any(
        line.strip().startswith("「") and line.strip().count("「") > line.strip().count("」")
        for line in jp_text.splitlines()
        if line.strip()
    )
    if has_multiparagraph_dialogue:
        nuances.append({
            "title": "💬 QUY CHUẨN HỘI THOẠI KÉO DÀI NHIỀU ĐOẠN (Mục 5 style-guide.md)",
            "rules": [
                "Mở dấu `\"` từ đầu đoạn thoại đầu tiên và chỉ đóng `\"` ở cuối đoạn khi câu hội thoại thực sự kết thúc (tương ứng 1:1 với `「` và `」` trong nguyên tác).",
                "Giữ nguyên ngắt đoạn bằng 1 dòng trống ở giữa; KHÔNG đóng `\"` sớm ở cuối đoạn trước hoặc mở `\"` lại ở đầu các đoạn nối tiếp."
            ]
        })

    # 4. Phát hiện tiếng thét / Gầm rú (ALL CAPS Policy - Mục 2)
    shout_patterns = [r'雄叫び', r'絶叫', r'叫んだ', r'[！!]{2,}']
    if any(re.search(p, jp_text) for p in shout_patterns):
        nuances.append({
            "title": "📢 QUY TẮC VIẾT HOA TOÀN BỘ ALL CAPS (Mục 2 style-guide.md)",
            "rules": [
                "Chỉ dùng chữ in hoa toàn bộ khi nhân vật gầm rú, thét niệm chú hoặc phấn khích tột độ bùng nổ âm lượng.",
                "Ví dụ chuẩn: \"BẮN ĐI, A-A-A!!\", \"TRÁNH XA RA MAU!\", \"Đ... ĐỈNH QUÁÁÁ!\"."
            ]
        })

    # 5. Phát hiện kính ngữ & hậu tố danh xưng tiếng Nhật (Mục 9.2 style-guide.md)
    if _has_honorifics(jp_text):
        nuances.append({
            "title": "⚡ QUY CHUẨN KÍNH NGỮ & HẬU TỐ TIẾNG NHẬT (Mục 9.2 style-guide.md)",
            "rules": [
                "BẮT BUỘC giữ nguyên các hậu tố danh xưng tiếng Nhật: `-sama`, `-san`, `-kun`, `-chan`, `-sensei`, `-dono`...",
                "Cách gọi thân tộc tiếng Nhật (`Nii-san`, `Nii-chan`, `Onii-san`/`Onii-chan`, `Nee-san`/`Nee-chan`, `Onee-san`/`Onee-chan`, `Jii-chan`, `Baa-chan`): giữ nguyên khớp mặt chữ gốc khi gọi trực tiếp trong thoại; không áp dụng khi nhắc gián tiếp, gọi người lạ lịch sự hoặc trong dẫn truyện.",
                "Hậu tố được áp dụng cho cả tên riêng lẫn biệt danh / danh hiệu (Ví dụ: `魔女様` ➔ `Phù Thủy-sama`, `青の魔女さん` ➔ `Lam Phù Thủy-san`, `Oori-san`).",
                "TUYỆT ĐỐI CẤM dịch `様` thành 'đại nhân' (phong cách phim cổ trang / kiếm hiệp Trung Quốc).",
                "Ngoại lệ thân mật đã chốt trong relationships.md được ưu tiên hơn quy tắc giữ hậu tố (Ví dụ: Ohinata Kei gọi Lam Phù Thủy là 'chị Lam' cho cả 青さん trong hội thoại trực tiếp lẫn viết thư để thể hiện sự thân mật; không sửa ngược thành 'Lam-san' hay 'Lam Phù Thủy-san')."
            ]
        })

    # 6. Phát hiện ba chấm kéo dài nhiều nhịp, chuỗi ―― đầu thoại & ký tự ngân dài (Mục 6 style-guide.md)
    has_long_ellipsis = bool(re.search(r'…{3,}', jp_text))
    has_dash_dialogue = bool(re.search(r'「[―—]{2,}', jp_text))
    numeric_range_pat = r'[0-9０-９]\s*[〜～]\s*[0-9０-９]'
    has_numeric_range = bool(re.search(numeric_range_pat, jp_text))
    text_no_numeric_tilde = re.sub(numeric_range_pat, '', jp_text)
    has_non_numeric_tilde = bool(re.search(r'[〜～]', text_no_numeric_tilde))
    has_vowel_stretch = bool(
        re.search(r'([あいうえおアイウエオ])\1{3,}', jp_text)
        or re.search(
            r'(?:^|[「『、。！？!?\s　])(?:うおお+|ウオオ+|あああ+|アアア+|おおお+|オオオ+|えええ+|エエエ+)'
            r'(?=[、。！？!?\s　」』っッ〜～])',
            jp_text,
        )
    )
    if has_long_ellipsis or has_dash_dialogue or has_numeric_range or has_non_numeric_tilde or has_vowel_stretch:
        rules = []
        if has_long_ellipsis:
            rules.append("Chuỗi ba chấm dài từ 3 ký tự `…` trở lên (như `…………`): dùng tối đa 6 dấu chấm `......` và bỏ dấu `。` đi kèm ngay sau nếu có.")
        if has_dash_dialogue:
            rules.append("Chuỗi `――` / `――――` đầu thoại: chuyển thành ba chấm `...` tùy độ dài `――` (thông thường `――` → `...`, tối đa 6 dấu `......`).")
        if has_numeric_range:
            rules.append("Khoảng số dùng `～` (`１～３mm`): đổi thành `1 - 3 mm` hoặc `từ 1 đến 3mm` (trường hợp mang ý xấp xỉ thì dịch `xấp xỉ 3 mm`).")
        if has_non_numeric_tilde:
            rules.append("Dấu `〜`/`～` ở ngữ khí (`À~`), phụ đề (`~...~`) hoặc trường hợp chưa rõ: đổi sang dấu `~` ASCII.")
        if has_vowel_stretch:
            rules.append("Từ/tiếng hô kéo dài nguyên âm (`うおおおおおおお`): kéo dài chữ cái tương ứng (`Uooooooo`).")
        nuances.append({
            "title": "🎵 QUY CHUẨN BA CHẤM DÀI & KÉO DÀI ÂM (Mục 6 style-guide.md)",
            "rules": rules
        })

    # 6b. Phát hiện tiếng thở, tiếng cười, từ tượng thanh & biểu cảm (Mục 6.2 style-guide.md)
    vocal_expr_pattern = re.compile(
        r'(?:^|[「『、。！？!?\s　…])'
        r'(?:はぁ+っ?|ハァ+ッ?|ぜぇ+っ?|ゼェ+ッ?'
        r'|くくっ?|ククッ?|ふふっ?|フフッ?|ふふん|フフン|うふふ|ウフフ'
        r'|あはは|アハハ|ははは|ハハハ|ははっ|ハハッ|へへっ?|ヘヘッ?|うへへ|ウヘヘ|にひひ|ニヒヒ|ぷっ|プッ'
        r'|チッ|ちっ|あら|おや)'
        r'(?=[、。！？!?\s　…っッ」』〜～])'
    )
    if vocal_expr_pattern.search(jp_text):
        nuances.append({
            "title": "🗣️ QUY CHUẨN PHIÊN ÂM TƯỢNG THANH, TIẾNG THỞ & BIỂU CẢM (Mục 6.2 style-guide.md)",
            "rules": [
                "Ưu tiên chuyển tiếng thở, tiếng cười, từ tượng thanh hoặc biểu cảm sang dạng phiên âm tự nhiên thay vì dịch cứng sang tiếng Việt thô/nặng (như 'Hộc, hộc', 'Hà hà') hoặc câu giải thích khô khan.",
                "Ví dụ chuẩn: `はぁっ、はぁっ` / `はぁ、はぁ` → `Hah, hah...`; `はぁ…` / `ハァ` → `Haa...`; `はは` / `あはは` → `Haha` / `Ahaha`; `くくッ` → `Kukuh...`; `ふふん` → `Fufun...`; `おや / あら` → `Ara`.",
                "Ngoại lệ dịch thẳng sang tiếng Việt tự nhiên: `チッ` → `Chậc` (không dịch 'chậc một tiếng')."
            ]
        })

    # 7. Phát hiện furigana / ruby ghép liền & dấu nhấn bouten (Mục 8.5 style-guide.md)
    has_inline_ruby, has_bouten = _detect_ruby_and_bouten(jp_text)
    if has_inline_ruby or has_bouten:
        if has_inline_ruby and has_bouten:
            title = "🔤 QUY CHUẨN FURIGANA / RUBY GHÉP LIỀN & BOUTEN (Mục 8.5 style-guide.md)"
        elif has_inline_ruby:
            title = "🔤 QUY CHUẨN FURIGANA / RUBY GHÉP LIỀN (Mục 8.5 style-guide.md)"
        else:
            title = "🔤 QUY CHUẨN DẤU NHẤN BOUTEN GHÉP LIỀN (Mục 8.5 style-guide.md)"

        rules = []
        if has_inline_ruby:
            rules.extend([
                "Lược bỏ phần chú âm lặp lại dính liền sau Kanji/từ ngoại lai trong văn xuôi (ví dụ `銃杖ガン・ワンド` → `súng trượng`, `死体愛好ネクロフィリア` → `ái tử thi`, `ルシファーLucifer` → `Lucifer`, `謀たばかり事` → `chuyện mưu tính`).",
                "Phân biệt với câu niệm chú ma pháp đặt trong ngoặc đơn (vẫn giữ định dạng Mục 7 `Nghĩa (Ma pháp ngữ)`)."
            ])
        if has_bouten:
            rules.append(
                "Dấu chấm nhấn mạnh bouten ghép liền (`、、`, `、、、、` như `これ、、`, `それ、、`, `譲られた、、、、品`): bỏ toàn bộ dấu `、` tiếng Nhật và diễn đạt sắc thái nhấn mạnh tự nhiên trong tiếng Việt."
            )
        nuances.append({
            "title": title,
            "rules": rules,
        })

    return nuances

def character_short_fallback_patterns(name_cell: str) -> list[tuple[str, re.Pattern]]:
    """
    Sinh các mẫu tìm kiếm dự phòng chỉ dùng cho nhân vật khi khớp chuẩn và biến thể dài thất bại:
    - Tên riêng 1 chữ Kanji (tách bởi khoảng trắng) đi kèm hậu tố kính ngữ (vd: 慧ちゃん).
    - Họ/tên tách từ chuỗi Kanji viết liền 3–5 chữ đi ngay trước Romaji 2 từ (vd: 海老名昭典 (Ebina Akinori)).
    Luôn yêu cầu ranh giới trái không phải chữ Kanji để tránh khớp cắt ngang giữa từ khác.
    """
    cands = []
    seen = set()

    def add(phrase: str):
        if not phrase or phrase in seen or phrase.lower() in GENERIC_STOPWORDS:
            return
        seen.add(phrase)
        cands.append((phrase, re.compile(r'(?<![\u4e00-\u9fff])' + re.escape(phrase))))

    for entry in declared_names(name_cell):
        parts = entry.split()
        if len(parts) >= 2:
            for part in parts:
                if len(part) == 1 and '\u4e00' <= part <= '\u9fff':
                    for suf in HONORIFIC_SUFFIXES:
                        add(part + suf)

    for seg in re.split(r'[/、,，;；]', name_cell):
        seg = seg.strip(" *")
        m = re.fullmatch(r'([\u4e00-\u9fff]{3,5})\s*[（(]([A-Za-z\-]+\s+[A-Za-z\-]+)[）)]', seg)
        if not m:
            continue
        k = m.group(1)
        if any(x in k for x in TITLE_LIKE_KANJI):
            continue
        if len(k) == 3:
            add(k[:2])
            add(k[1:])
            for suf in HONORIFIC_SUFFIXES:
                add(k[2:] + suf)
                add(k[:1] + suf)
        elif len(k) == 4:
            add(k[:2])
            add(k[2:])
        elif len(k) == 5:
            add(k[:3])
            add(k[2:])
            add(k[:2])
            add(k[3:])

    cands.sort(key=lambda item: len(item[0]), reverse=True)
    return cands


def matching_character_patterns(
    lines: list[str],
    patterns: list[tuple[str, re.Pattern]],
    limit: int = 3,
    blocked_terms: list[str] | None = None,
):
    matches = []
    for line_no, line in enumerate(lines, start=1):
        blocked_spans = []
        if blocked_terms:
            for term in blocked_terms:
                start = 0
                while True:
                    pos = line.find(term, start)
                    if pos == -1:
                        break
                    blocked_spans.append((pos, pos + len(term)))
                    start = pos + len(term)
        hit = None
        for phrase, pat in patterns:
            for m in pat.finditer(line):
                m_start, m_end = m.span()
                if any(b_start <= m_start and m_end <= b_end and (b_end - b_start) > (m_end - m_start) for b_start, b_end in blocked_spans):
                    continue
                hit = phrase
                break
            if hit is not None:
                break
        if hit is not None:
            matches.append((line_no, hit, line.strip()))
            if len(matches) == limit:
                break
    return matches


def _shared_family_tokens(char_rows) -> set[str]:
    """Xác định các phần họ (token đầu trong 'Họ Tên') xuất hiện ở từ 2 nhân vật trở lên."""
    token_owners: dict[str, int] = {}
    for item in char_rows:
        cols = item.get("cols", [])
        if not cols:
            continue
        row_tokens = set()
        for entry in declared_names(cols[0]):
            parts = entry.split()
            if len(parts) >= 2 and re.fullmatch(r'[\u4e00-\u9fff]{1,4}', parts[0]):
                row_tokens.add(parts[0])
        for tok in row_tokens:
            token_owners[tok] = token_owners.get(tok, 0) + 1
    return {tok for tok, cnt in token_owners.items() if cnt >= 2}


def _short_no_prefix_tokens(name_cell: str) -> set[str]:
    """Thu thập cụm ngắn <=2 Kanji tách từ trước 'の' (vd: '吸血' từ '吸血の魔法使い')."""
    short_tokens = set()
    for entry in declared_names(name_cell):
        if "の" in entry:
            head = entry.split("の", 1)[0].strip()
            if re.fullmatch(r'[\u4e00-\u9fff]{1,2}', head):
                short_tokens.add(head)
    return short_tokens


def _matching_character_fragments(lines: list[str], name_cell: str, exact_variants: list[str], limit: int = 3):
    short_no_heads = _short_no_prefix_tokens(name_cell)
    fragments = [
        name for name in generate_hierarchical_variants(name_cell)
        if name not in exact_variants
    ]
    if not fragments:
        return []
    patterns = []
    for frag in fragments:
        if frag in short_no_heads:
            # Tránh khớp từ ghép khác như 吸血鬼 khi lấy '吸血' từ '吸血の魔法使い'
            pat = re.compile(re.escape(frag) + r'(?![\u4e00-\u9fff])')
        else:
            pat = re.compile(re.escape(frag))
        patterns.append((frag, pat))
    return matching_character_patterns(lines, patterns, limit=limit)


def match_context(jp_text: str, workspace_root: Path):
    ref_dir = workspace_root / ".agents" / "references"
    chars_file = ref_dir / "characters.md"
    rels_file = ref_dir / "relationships.md"
    gloss_file = ref_dir / "glossary.md"

    jp_lines = jp_text.splitlines()

    # Quét thuật ngữ (Glossary) trước để lấy danh sách thuật ngữ thực tế dùng chặn fallback nhân vật trùng tên tổ chức (vd: 荒瀧組)
    gloss_rows = parse_markdown_table(gloss_file)
    found_terms = []
    matched_glossary_phrases = []

    for item in gloss_rows:
        cols = item["cols"]
        if len(cols) < 2:
            continue
        jp_term_raw = cols[0]
        is_chant = "3." in item["category"] or "Thần Chú" in item["category"]
        terms = generate_hierarchical_variants(jp_term_raw, split_no=False, is_chant=is_chant)
        for t in terms:
            if len(t) >= 2 and term_matches_text(t, jp_text):
                found_terms.append({
                    "category": item["category"],
                    "jp": cols[0],
                    "vi": cols[1],
                    "type": cols[2] if len(cols) > 2 else "",
                    "desc": cols[3] if len(cols) > 3 else ""
                })
                matched_glossary_phrases.append(t)
                break

    # 1. Quét nhân vật (Characters)
    char_rows = parse_markdown_table(chars_file)
    shared_families = _shared_family_tokens(char_rows)
    raw_found_chars = []

    for item in char_rows:
        cols = item["cols"]
        if len(cols) < 2:
            continue

        names = declared_names(cols[0])
        exact_variants = sorted(
            {variant for name in names for variant in (name, "".join(name.split())) if has_meaningful_chars(variant, 2)},
            key=lambda name: (-len(name), name),
        )
        matches = matching_source_lines(jp_lines, exact_variants, limit=1)
        needs_review = not matches
        if needs_review:
            matches = _matching_character_fragments(jp_lines, cols[0], exact_variants, limit=2)
        if not matches:
            short_patterns = character_short_fallback_patterns(cols[0])
            if short_patterns:
                matches = matching_character_patterns(
                    jp_lines,
                    short_patterns,
                    limit=2,
                    blocked_terms=matched_glossary_phrases,
                )
        if not matches:
            continue

        matched_hits = {hit for _, hit, _ in matches}
        raw_found_chars.append({
            "jp_raw": cols[0],
            "vi_name": cols[1],
            "role": cols[2] if len(cols) > 2 else "",
            "needs_review": needs_review,
            "source": source_cell(matches) if needs_review else "",
            "names": names,
            "exact_variants": exact_variants,
            "matched_hits": matched_hits,
            "family_tokens": {
                entry.split()[0]
                for entry in names
                if len(entry.split()) >= 2 and entry.split()[0] in shared_families
            },
        })

    # Nếu một họ dùng chung (vd: 大日向) có nhân vật đã khớp bằng chứng mạnh hơn ngoài họ chung, loại nhân vật chỉ bám mỗi họ chung
    stronger_families = set()
    for c in raw_found_chars:
        if not c["needs_review"] or not c["matched_hits"].issubset(shared_families):
            stronger_families.update(c["family_tokens"])

    non_empty_paras = [line.strip() for line in jp_lines if line.strip()]
    dialogue_paras = {idx for idx, para in enumerate(non_empty_paras) if "「" in para or "」" in para}

    found_chars = []
    found_char_names = set()
    active_char_names = set()
    partial_char_names = set()
    for c in raw_found_chars:
        if c["needs_review"] and c["matched_hits"] and c["matched_hits"].issubset(shared_families):
            if c["family_tokens"] & stronger_families:
                continue
        found_chars.append({
            "jp_raw": c["jp_raw"],
            "vi_name": c["vi_name"],
            "role": c["role"],
            "needs_review": c["needs_review"],
            "source": c["source"],
        })
        if not c["needs_review"]:
            char_keys = [name.casefold() for name in c["names"] + declared_names(c["vi_name"])]
            found_char_names.update(char_keys)
            is_mc = "nhân vật chính" in f"{c['jp_raw']} {c['vi_name']} {c['role']}".lower()
            if is_mc:
                is_active = True
            else:
                hit_paras = [
                    idx for idx, para in enumerate(non_empty_paras)
                    if any(v in para for v in c["exact_variants"])
                ]
                in_dialogue = any(
                    h in dialogue_paras and (
                        len(hit_paras) > 1 or any(
                            re.search(re.escape(v) + r"(?!の)", non_empty_paras[h])
                            for v in c["exact_variants"]
                            if v in non_empty_paras[h]
                        )
                    )
                    for h in hit_paras
                )
                near_dialogue = any(any(abs(h - d) == 1 for d in dialogue_paras) for h in hit_paras)
                frequent_near = sum(1 for h in hit_paras if any(abs(h - d) <= 2 for d in dialogue_paras)) >= 3
                is_active = in_dialogue or near_dialogue or frequent_near
            if is_active:
                active_char_names.update(char_keys)
        else:
            partial_char_names.update(name.casefold() for name in c["names"] + declared_names(c["vi_name"]))

    # Tự động nạp MC: chỉ đánh dấu active khi chương thực sự có ngôi thứ nhất hoặc nhắc trực tiếp MC
    if char_rows:
        mc_item = None
        for item in char_rows:
            raw_text = " ".join(item.get("cols", [])).lower()
            if "nhân vật chính" in raw_text:
                mc_item = item
                break
        if not mc_item:
            mc_item = char_rows[0]

        cols = mc_item.get("cols", [])
        if len(cols) >= 2:
            mc_jp_names = [n for n in declared_names(cols[0]) if has_meaningful_chars(n, 2)]
            # Kiểm tra MC có hiện diện thực tế: có tên MC hoặc đại từ '俺' ngoài ngoặc thoại (tự sự ngôi 1)
            narration_text = "\n".join(p for p in non_empty_paras if not (p.startswith("「") and p.endswith("」")))
            mc_present = any(n in jp_text for n in mc_jp_names) or ("俺" in narration_text)
            mc_keys = [name.casefold() for name in declared_names(cols[0]) + declared_names(cols[1])]
            if mc_present:
                found_char_names.update(mc_keys)
                found_char_names.update(("俺", "私", "tôi"))
                active_char_names.update(mc_keys)
                active_char_names.update(("俺", "私", "tôi"))
            else:
                # Ngoại truyện ngôi 3 không có MC: chỉ giữ khóa để ẩn gọn vào hidden_rels nếu cần --all-relationships
                found_char_names.update(mc_keys)

    # 2. Quét ma trận xưng hô (Relationships)
    rel_rows = parse_markdown_table(rels_file)
    found_rels = []
    all_char_names = found_char_names | partial_char_names

    for item in rel_rows:
        cols = item["cols"]
        if len(cols) < 4:
            continue
        speaker_a = cols[0]
        speaker_b = cols[1]

        is_narration = "tự thuật" in speaker_b.lower() or "độc giả" in speaker_b.lower()
        a_match = is_character_relevant(speaker_a, found_char_names)
        b_match = is_narration or is_character_relevant(speaker_b, found_char_names)

        if a_match and b_match:
            a_active = is_character_relevant(speaker_a, active_char_names)
            b_active = is_narration or is_character_relevant(speaker_b, active_char_names)
            found_rels.append({
                "speaker_a": cols[0],
                "speaker_b": cols[1],
                "pronoun_a": cols[2],
                "pronoun_b": cols[3],
                "note": cols[4] if len(cols) > 4 else "",
                "needs_review": False,
                "mentioned_only": not (a_active and b_active),
                "inactive_speakers": [
                    name for name, active in ((cols[0], a_active), (cols[1], b_active)) if not active
                ],
            })
        elif partial_char_names:
            a_any = is_character_relevant(speaker_a, all_char_names)
            b_any = is_narration or is_character_relevant(speaker_b, all_char_names)
            if a_any and b_any:
                found_rels.append({
                    "speaker_a": cols[0],
                    "speaker_b": cols[1],
                    "pronoun_a": cols[2],
                    "pronoun_b": cols[3],
                    "note": cols[4] if len(cols) > 4 else "",
                    "needs_review": True,
                })

    # 3. Loại trùng lặp nhân vật đã xuất hiện ở Mục 1 khỏi Mục 3 (nhóm 1. Phù Thủy, Pháp Sư & Chức Vị)
    char_exact_keys = {
        key.casefold()
        for c in found_chars if not c["needs_review"]
        for key in declared_names(c["jp_raw"]) + declared_names(c["vi_name"])
    }
    if char_exact_keys:
        filtered_terms = []
        for t in found_terms:
            if t["category"].startswith("1."):
                term_keys = {k.casefold() for k in declared_names(t["jp"]) + declared_names(t["vi"])}
                if term_keys & char_exact_keys:
                    continue
            filtered_terms.append(t)
        found_terms = filtered_terms

    # 4. Quy chuẩn văn phong đặc thù
    nuances = detect_style_nuances(jp_text)
    return found_chars, found_rels, found_terms, nuances


def clean_term(text: str) -> str:
    return text.strip().strip('"\'*`.,…')


def is_character_relevant(speaker_name: str, found_set: set) -> bool:
    return any(name.casefold() in found_set for name in declared_names(speaker_name))


def jp_scene_outline(jp_text: str) -> str:
    """Sinh chỉ mục ranh giới cảnh và gợi ý chia chặng Pha 2 (kèm số dòng JP) cho chương dài."""
    try:
        from aligner import clean_paragraphs
    except ImportError:
        script_dir = Path(__file__).resolve().parent
        if str(script_dir) not in sys.path:
            sys.path.insert(0, str(script_dir))
        from aligner import clean_paragraphs

    paras = clean_paragraphs(jp_text, is_jp=True)
    if not paras:
        return ""

    # Gom cảnh dựa trên khoảng cách dòng trống lớn (>= 3 dòng trống = khoảng cách start_line >= 4)
    scenes: list[list[dict]] = [[paras[0]]]
    for prev, cur in zip(paras, paras[1:]):
        if cur["start_line"] - prev["end_line"] >= 4:
            scenes.append([cur])
        else:
            scenes[-1].append(cur)

    # Nếu chương ngắn (<= 5000 ký tự) chỉ cần dòng chỉ mục cảnh gọn khi có >= 2 cảnh
    char_count = len(jp_text)
    if char_count <= 5000:
        if len(scenes) <= 1:
            return ""
        parts = [f"L{sc[0]['start_line']}–L{sc[-1]['end_line']} ({len(sc)}đ)" for sc in scenes[:8]]
        more = f" (+{len(scenes) - 8} cảnh)" if len(scenes) > 8 else ""
        return f"> **Chỉ mục cảnh JP:** {' | '.join(parts)}{more}"

    # Chương dài (> 5000 ký tự): gợi ý 2 chặng (5k-8k) hoặc 3 chặng (>8k) cắt tại ranh giới cảnh gần nhất
    target_chunks = 3 if char_count > 8000 else 2
    total_paras = len(paras)
    target_size = total_paras / target_chunks

    chunks: list[list[dict]] = []
    cur_chunk: list[dict] = []
    for idx, sc in enumerate(scenes):
        if (
            cur_chunk
            and len(chunks) < target_chunks - 1
            and len(cur_chunk) + len(sc) > target_size * 1.15
            and len(cur_chunk) >= target_size * 0.55
        ):
            chunks.append(cur_chunk)
            cur_chunk = list(sc)
        else:
            cur_chunk.extend(sc)
    if cur_chunk:
        chunks.append(cur_chunk)

    # Nếu không đủ cảnh để chia (chương dùng 1 dòng trống đều), chia đều theo số đoạn
    if len(chunks) < target_chunks and total_paras >= target_chunks * 20:
        chunks = []
        step = total_paras // target_chunks
        for k in range(target_chunks):
            lo = k * step
            hi = total_paras if k == target_chunks - 1 else (k + 1) * step
            chunks.append(paras[lo:hi])

    chunk_labels = []
    for ci, ch in enumerate(chunks, start=1):
        chunk_labels.append(f"Chặng {ci}: L{ch[0]['start_line']}–L{ch[-1]['end_line']} ({len(ch)}đ)")
    return "> **Gợi ý chia chặng Pha 2:** " + " | ".join(chunk_labels)


def _compact_nuance_line(nu: dict) -> str:
    """Nén 1 mục style nuance thành 1 dòng súc tích nhưng giữ đủ mọi chốt chặn cốt lõi (không cắt cụt giữa câu)."""
    title = nu.get("title", "")
    rules = nu.get("rules", [])
    joined_raw = " ".join(rules)

    if "NÓI NGỌNG" in title:
        summary = "Toàn Hiragana giữ chữ chuẩn hồn nhiên; chỉ biến âm nhẹ (\"H-hông... sao?\") khi gốc ngọng thật, cấm gạch nối (cẩ-n thậ-n)."
    elif "ALL CAPS" in title:
        summary = "Chỉ in hoa toàn bộ khi hét toáng, gầm rú hoặc phấn khích bùng nổ âm lượng (\"BẮN ĐI, A-A-A!!\", \"ĐỈNH QUÁÁÁ!\")."
    elif "NGOẶC VUÔNG KÉP" in title:
        has_nested = "lồng bên trong" in joined_raw
        nested_part = "; lồng trong thoại (`「...『...』...」`) → `'...'`" if has_nested else ""
        summary = f"Định danh/danh hiệu chính thức → `\"\"`{nested_part}; bổ ngữ trần thuật thường → bỏ hẳn ngoặc."
    elif "NHIỀU ĐOẠN" in title:
        summary = "Mở `\"` đầu đoạn 1 và chỉ đóng `\"` cuối đoạn kết thúc lượt thoại (khớp 1:1 với `「`/`」`); giữ dòng trống, không đóng/mở lặp giữa chừng."
    elif "KÍNH NGỮ" in title:
        summary = "Giữ hậu tố (`-sama/-san/-kun/-chan/-sensei/-dono` cho tên & danh hiệu) và thân tộc gọi trực tiếp (`Nii-san/Onii-chan/Onee-san/Jii-chan/Baa-chan`); không giữ khi nhắc gián tiếp/dẫn truyện; cấm 'đại nhân'; ưu tiên ngoại lệ `relationships.md` (vd `chị Lam`)."
    elif "BA CHẤM DÀI" in title:
        parts = []
        if "3 ký tự" in joined_raw:
            parts.append("`…`≥3 → tối đa `......` (bỏ `。`)")
        if "đầu thoại" in joined_raw:
            parts.append("`――` đầu thoại → `...`/`......`")
        if "Khoảng số" in joined_raw:
            parts.append("số`～`số → `1 - 3 mm` / `xấp xỉ`")
        if "ngữ khí" in joined_raw:
            parts.append("`〜`/`～` → `~` ASCII")
        if "nguyên âm" in joined_raw:
            parts.append("kéo dài nguyên âm → lặp chữ cái (`Uooooooo`)")
        summary = "; ".join(parts) + "." if parts else shorten_cell(joined_raw, 220)
    elif "PHIÊN ÂM TƯỢNG THANH" in title:
        summary = "Phiên âm tự nhiên thay dịch cứng: `はぁ`→`Hah`/`Haa`, `はは`→`Haha`, `くくッ`→`Kukuh...`, `ふふん`→`Fufun...`, `あら/おや`→`Ara`; ngoại lệ `チッ`→`Chậc`."
    elif "NIỆM CHÚ" in title:
        summary = "Nghĩa Việt đặt ngoài, ma pháp ngữ/`×` đặt trong `(...)`; đổi `ー`→`-` và `・` trong ngoặc thành khoảng trắng (giữ `・` ngoài ngoặc)."
    elif "FURIGANA" in title or "BOUTEN" in title:
        parts = []
        if "Lược bỏ phần chú âm" in joined_raw:
            parts.append("Bỏ ruby lặp sau Kanji/ngoại lai, ưu tiên Hán-Việt dễ hiểu theo Kanji (không áp dụng cho Mục 7 niệm chú)")
        if "bouten" in joined_raw.lower():
            parts.append("bỏ dấu nhấn bouten `、、` ghép liền và nhấn tự nhiên bằng tiếng Việt")
        summary = "; ".join(parts) + "." if parts else shorten_cell(joined_raw, 220)
    else:
        core_parts = [
            re.sub(r'\s*\((?:Ví dụ|ví dụ)[^)]*\)', '', r.strip()).rstrip(".")
            for r in rules
            if not r.strip().startswith("Ví dụ chuẩn:")
        ]
        summary = "; ".join(core_parts)
    return f"- **{title}:** {summary}"


def jp_preflight_summary(jp_text: str, trap_count: int | None = None) -> str:
    """Tính dung lượng nguồn, mục tiêu câu khóa, số đoạn thân bài và gợi ý chia chặng."""
    try:
        from aligner import clean_paragraphs
    except ImportError:
        script_dir = Path(__file__).resolve().parent
        if str(script_dir) not in sys.path:
            sys.path.insert(0, str(script_dir))
        from aligner import clean_paragraphs

    char_count = len(jp_text)
    if char_count < 2500:
        level, lock_target = "Ngắn (<2.5k)", 2
    elif char_count <= 5000:
        level, lock_target = "Tiêu chuẩn (2.5k-5k)", 3
    else:
        level, lock_target = "Dài (>5k)", 3

    body_paras = len(clean_paragraphs(jp_text, is_jp=True))
    trap_info = (
        f"`{trap_count}` bẫy (xem Mục 5)"
        if trap_count is not None
        else "chạy `trap_scanner.py`"
    )
    summary_line = (
        f"> **Thông số nguồn JP:** `{char_count:,}` ký tự ({level}) | "
        f"**Mục tiêu câu khóa:** `{lock_target}` câu khóa | "
        f"**Thân bài:** `{body_paras}` đoạn | "
        f"**Bẫy từ cấm:** {trap_info}"
    )
    outline = jp_scene_outline(jp_text)
    return f"{summary_line}\n{outline}" if outline else summary_line


def format_markdown_report(
    chapter_name: str,
    chars,
    rels,
    terms,
    nuances,
    jp_summary: str = "",
    sections: set[int] | None = None,
    compact: bool = False,
    all_relationships: bool = False,
    verbose: bool = False,
    traps_section: tuple[int, str] | None = None,
    conflicts_section: str | None = None,
    tail_section: tuple[int, str] | None = None,
) -> str:
    if sections:
        wanted = set(sections)
    else:
        wanted = {1, 2, 3, 4}
        if traps_section is not None:
            wanted.add(5)
        if conflicts_section is not None:
            wanted.add(6)
        if tail_section is not None:
            wanted.add(7)
    out = []
    out.append(f"# BẢNG NGỮ CẢNH CHƯƠNG: {chapter_name}")
    if jp_summary:
        out.append(jp_summary)
    out.append("")

    # 1. Nhân vật
    if 1 in wanted:
        out.append("## 1. Đối Chiếu Nhân Vật")
        if chars:
            out.append("| Tên gốc (JP) | Tên chuẩn (VI) | Kiểu khớp | Vai trò / Đặc điểm |")
            out.append("|---|---|---|---|")
            for c in sorted(chars, key=lambda char: char["needs_review"]):
                status = f"Khớp một phần, cần rà: {c['source']}" if c["needs_review"] else ("Tên hoặc bí danh đã ghi" if verbose else "Chính xác")
                role = c['role'] if verbose else shorten_cell(c['role'], 45)
                out.append(f"| {c['jp_raw']} | {bold_cell(c['vi_name'])} | {status} | {role} |")
        else:
            out.append("*Không tìm thấy tên hoặc cụm khớp trong danh mục nhân vật.*")
        out.append("")

    # 2. Xưng hô
    if 2 in wanted:
        confirmed_rels = [r for r in rels if not r.get("needs_review")]
        partial_rels = [r for r in rels if r.get("needs_review")]
        if all_relationships:
            visible_rels = confirmed_rels
            hidden_rels = []
        else:
            visible_rels = [r for r in confirmed_rels if not r.get("mentioned_only")]
            hidden_rels = [r for r in confirmed_rels if r.get("mentioned_only")]
        out.append(f"## 2. Ma Trận Xưng Hô ({len(visible_rels)} cặp)")
        if verbose:
            out.append("> Tra cặp theo nhân vật chính và tên hoặc bí danh đã ghi. Với tên chỉ khớp một phần, xác nhận ở dòng nguồn trước khi dùng bảng 2.1 bên dưới.")
        if visible_rels:
            out.append("| Người nói (A) | Người nghe (B) | A tự xưng | A gọi B | Ghi chú & Thái độ |")
            out.append("|---|---|---|---|---|")
            for r in visible_rels:
                note = r['note'] if verbose else shorten_cell(r['note'], 85 if compact else 100)
                out.append(f"| {r['speaker_a']} | {r['speaker_b']} | {bold_cell(r['pronoun_a'])} | {bold_cell(r['pronoun_b'])} | {note} |")
        else:
            out.append("*Không có tương tác đối thoại đặc thù giữa các nhân vật khớp chính xác.*")
        if hidden_rels:
            transient_names = list(dict.fromkeys(
                name for r in hidden_rels for name in r.get("inactive_speakers", [])
            ))
            names_note = ", ".join(transient_names) if transient_names else "nhân vật phụ"
            out.append(
                f"> *Đã ẩn {len(hidden_rels)} cặp quan hệ của nhân vật chỉ nhắc thoáng qua trong dẫn chuyện ({names_note}). "
                f"Dùng `--all-relationships` để xem đủ toàn bộ {len(confirmed_rels)} cặp.*"
            )
        if partial_rels:
            out.append("")
            out.append(f"### 2.1. Quan Hệ Gợi Ý Từ Nhân Vật Khớp Một Phần ({len(partial_rels)} cặp — cần rà)")
            out.append("| Người nói (A) | Người nghe (B) | A tự xưng | A gọi B | Ghi chú & Thái độ |")
            out.append("|---|---|---|---|---|")
            for r in partial_rels:
                note = shorten_cell(r['note'], 110) if compact else r['note']
                out.append(f"| {r['speaker_a']} | {r['speaker_b']} | {bold_cell(r['pronoun_a'])} | {bold_cell(r['pronoun_b'])} | {note} |")
        out.append("")

    # 3. Thuật ngữ
    if 3 in wanted:
        out.append(f"## 3. Thuật Ngữ & Khái Niệm Xuất Hiện Trong Chương ({len(terms)} thuật ngữ)")
        if terms:
            out.append("| Phân loại | Tên gốc (JP) | Dịch chuẩn (VI) | Ghi chú / Đặc tính |")
            out.append("|---|---|---|---|")
            for t in terms:
                cat_label = t['category'] if t['category'] else t['type']
                if verbose:
                    desc = t['desc']
                else:
                    raw_desc = t['desc']
                    pending_note = ""
                    m_pending = re.search(r'\([^)]*chờ duyệt[^)]*\)', raw_desc, re.IGNORECASE)
                    if m_pending:
                        pending_note = m_pending.group(0)
                    short_limit = 40 if compact else 42
                    desc = shorten_cell(raw_desc, short_limit)
                    if pending_note and pending_note not in desc:
                        desc = f"{shorten_cell(raw_desc, max(20, short_limit - len(pending_note) - 1))} {pending_note}"
                cat_short = cat_label if verbose else re.sub(r'^(\d+)\.\s*([^,&(]+).*$', r'\1. \2', cat_label).strip()
                out.append(f"| {cat_short} | {t['jp']} | {bold_cell(t['vi'])} | {desc} |")
        else:
            out.append("*Không phát hiện thuật ngữ đặc thù.*")
        out.append("")

    # 4. Lưu ý văn phong đặc thù phát hiện trong chương (Style Nuance Alerts & Taxonomy)
    if 4 in wanted:
        out.append("## 4. Quy Chuẩn Văn Phong Đặc Thù & Chỉ Mục `style-guide.md`")
        if verbose:
            out.append(
                "> Khi đọc nguyên tác, đối chiếu các dấu hiệu trong chương với danh mục tại 4.2. "
                "Tra và áp dụng theo ngữ cảnh mọi mục có dấu hiệu tương ứng, kể cả khi mục đó vắng trong 4.1."
            )
            out.append("")
        if nuances:
            out.append(f"### 4.1. Cảnh Báo Tự Động ({len(nuances)} mục)")
            if verbose:
                for idx, nu in enumerate(nuances, start=1):
                    out.append(f"#### 4.1.{idx}. {nu['title']}")
                    for r in nu['rules']:
                        out.append(f"- {r}")
                    out.append("")
            else:
                for nu in nuances:
                    out.append(_compact_nuance_line(nu))
                out.append("- **📌 Quy chuẩn nền mọi chương (Mục 3 & 8.6):** Khi MC ngôi 1 dẫn chuyện dùng đủ `cô ấy/anh ấy/em ấy` (tránh `cô/anh` trơ trọi) và tránh gọi người tốt là `kẻ`; viết thường thuật ngữ chung giữa câu (chỉ hoa tên riêng, tổ chức, danh hiệu cá nhân, từ ngoại lai Fantasy).")
                out.append("")
        else:
            out.append("- **📌 Quy chuẩn nền mọi chương (Mục 3 & 8.6):** Khi MC ngôi 1 dẫn chuyện dùng đủ `cô ấy/anh ấy/em ấy` (tránh `cô/anh` trơ trọi) và tránh gọi người tốt là `kẻ`; viết thường thuật ngữ chung giữa câu (chỉ hoa tên riêng, tổ chức, danh hiệu cá nhân, từ ngoại lai Fantasy).")
            out.append("")

        if not compact:
            out.append("### 4.2. Chỉ tra thêm `style_extractor.py <mục> --compact` khi gặp dấu hiệu ngoài 4.1")
            out.append("`1` thoại toàn Hiragana/ngọng | `5` ngoặc `「」` ẩn dụ hoặc cần mẫu thoại nhiều đoạn | `7` câu niệm chú cần ví dụ chi tiết | `8` thuật ngữ Fantasy Hán-Việt tối nghĩa (`鎧竜`→`Thiết Long`) hoặc ruby chơi chữ *(các mục 4.1 đã đủ chốt chặn lõi; cần ví dụ dài dùng `--verbose --section 4`)*.")
        out.append("")

    # 5. Cảnh báo bẫy từ cấm (Trap Scanner — chế độ gọn)
    if 5 in wanted and traps_section is not None:
        trap_count, traps_body = traps_section
        out.append(f"## 5. Cảnh Báo Bẫy Từ Cấm (Trap Scanner — {trap_count} bẫy)")
        out.append("> *Chế độ gọn (dùng `trap_scanner.py --phrase <cụm...>` xem đủ mọi dòng, `--verbose` xem đủ lý do, `--search <từ>` tra quy tắc khi cần).*")
        out.append("")
        out.append(traps_body)
        out.append("")

    # 6. Rà xung đột tiền lệ (5 chương gần nhất)
    if 6 in wanted and conflicts_section is not None:
        out.append("## 6. Rà Xung Đột Tiền Lệ (5 chương gần nhất)")
        out.append("")
        out.append(conflicts_section)
        out.append("")

    # 7. Đoạn cuối chương liền trước (Nối mạch)
    if 7 in wanted and tail_section is not None:
        tail_ch, tail_body = tail_section
        out.append(f"## 7. Đoạn Cuối Chương Liền Trước — Nối Mạch (Ch {tail_ch})")
        out.append("")
        out.append(tail_body)
        out.append("")

    return "\n".join(out)


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Trích xuất ngữ cảnh chương từ database nhân vật, xưng hô, thuật ngữ, quy chuẩn văn phong và tùy chọn gói Pha 1 (bẫy từ cấm, rà xung đột tiền lệ, nối mạch).")
    parser.add_argument("jp_file", help="Đường dẫn tới file nguyên tác *_jp.txt")
    parser.add_argument("--section", nargs="+", type=int, choices=[1, 2, 3, 4, 5, 6, 7], help="Chỉ xuất các mục chỉ định (1..7)")
    parser.add_argument("--compact", action="store_true", help="Rút gọn thêm cột ghi chú xưng hô và bỏ chỉ mục phụ")
    parser.add_argument("--verbose", action="store_true", help="Hiển thị đầy đủ toàn bộ mô tả dài của nhân vật, thuật ngữ và lý do bẫy")
    parser.add_argument("--all-relationships", action="store_true", help="Hiển thị toàn bộ các cặp quan hệ kể cả nhân vật chỉ nhắc thoáng qua")
    parser.add_argument("--pack", action="store_true", help="Gói đầy đủ Pha 1: tự động bật --include-traps và --check-conflicts")
    parser.add_argument("--include-traps", action="store_true", help="Nhúng Mục 5 (Cảnh báo bẫy từ cấm chế độ gọn từ trap_scanner.py)")
    parser.add_argument("--check-conflicts", action="store_true", help="Nhúng Mục 6 (Rà xung đột tiền lệ 5 chương gần nhất từ precedent_search.py)")
    parser.add_argument("--tail", type=int, default=0, help="Nhúng Mục 7 (N đoạn bản VI cuối chương liền trước để nối mạch trực tiếp)")
    parser.add_argument("-o", "--out", help="Ghi toàn bộ kết quả ra tệp Markdown để đọc bằng công cụ đọc file")
    args = parser.parse_args()

    jp_path = Path(args.jp_file).resolve()
    if not jp_path.exists():
        print(f"[ERROR] Không tìm thấy file nguyên tác: {jp_path}")
        sys.exit(1)

    current = jp_path.parent
    workspace = current
    while workspace.parent != workspace:
        if (workspace / ".agents").exists():
            break
        workspace = workspace.parent

    requested_sections = set(args.section) if args.section else None
    include_traps = bool(args.pack or args.include_traps or (requested_sections and 5 in requested_sections))
    include_conflicts = bool(args.pack or args.check_conflicts or (requested_sections and 6 in requested_sections))
    tail_count = max(0, int(args.tail or 0))

    jp_text = jp_path.read_text(encoding="utf-8-sig")
    chars, rels, terms, nuances = match_context(jp_text, workspace)

    traps_section = None
    trap_count: int | None = None
    if include_traps:
        guide_path = workspace / ".agents" / "references" / "anti-ai-guide.md"
        trap_results = scan_chapter_traps(jp_text, guide_path)
        trap_count = len(trap_results)
        traps_body = format_traps_report(
            trap_results,
            jp_text.splitlines(),
            jp_name=jp_path.name,
            char_count=len(jp_text),
            verbose=args.verbose,
            markdown_section=True,
            guide_path=guide_path,
        )
        traps_section = (trap_count, traps_body)

    conflicts_section = None
    conflict_report = None
    tail_section = None
    tail_data = None
    if include_conflicts or tail_count > 0:
        # Import lười để tránh circular import (precedent_search.py import từ context_matcher.py)
        script_dir = str(Path(__file__).resolve().parent)
        if script_dir not in sys.path:
            sys.path.insert(0, script_dir)
        import precedent_search

        m_ch = re.search(r"(\d+)_jp\.txt$", jp_path.name)
        inferred_before = int(m_ch.group(1)) if m_ch else None
        chapters = precedent_search.discover_chapters(
            workspace,
            before=inferred_before,
            recent=5,
        )
        cache: dict[int, dict] = {}
        if include_conflicts:
            if chapters:
                conflict_report = precedent_search.check_conflicts(
                    jp_path,
                    chapters,
                    cache,
                    workspace,
                    precomputed_context=(chars, terms),
                    jp_text=jp_text,
                )
                conflicts_section = precedent_search.format_conflict_report(conflict_report, verbose=args.verbose)
            else:
                conflicts_section = "*Chưa có chương trước để rà xung đột tiền lệ.*"
        if tail_count > 0:
            if chapters:
                tail_data = precedent_search.extract_tail(chapters[0], tail_count, cache, bilingual=False)
                tail_section = (tail_data["chapter"], precedent_search.format_tail_result(tail_data, bilingual=False))
            else:
                tail_section = (0, "*Chưa có chương trước để trích đoạn nối mạch.*")

    jp_summary = jp_preflight_summary(jp_text, trap_count=trap_count)
    report = format_markdown_report(
        jp_path.name,
        chars,
        rels,
        terms,
        nuances,
        jp_summary,
        sections=requested_sections,
        compact=args.compact,
        all_relationships=args.all_relationships,
        verbose=args.verbose,
        traps_section=traps_section,
        conflicts_section=conflicts_section,
        tail_section=tail_section,
    )

    if args.out:
        out_path = Path(args.out).resolve()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(report + "\n", encoding="utf-8")
        size_bytes = len((report + "\n").encode("utf-8"))
        traps_note = f", {trap_count} bẫy" if trap_count is not None else ""
        print(
            f"✅ Đã xuất bảng ngữ cảnh {jp_path.name} ({size_bytes:,} bytes | "
            f"{len(chars)} nhân vật, {len(rels)} xưng hô, {len(terms)} thuật ngữ{traps_note}) tới: {out_path}"
        )
        partial_chars = [c["vi_name"].replace("**", "").strip() for c in chars if c.get("needs_review")]
        if partial_chars:
            print(f"• Nhân vật khớp một phần (cần rà trong Mục 1): {', '.join(partial_chars)}")
        if conflict_report is not None:
            chs = conflict_report["checked_chapters"]
            ch_label = f"Ch {min(chs)}–{max(chs)}" if chs else "0 chương"
            conflicts = [x for x in conflict_report["items"] if x["status"] in ("conflict", "mixed")]
            pending = [x for x in conflict_report["items"] if x["status"] == "pending_review"]
            if not conflicts:
                print(f"• Rà xung đột tiền lệ ({ch_label}, {conflict_report['checked_entries']} mục): ✅ 0 xung đột.")
            else:
                print(f"• Rà xung đột tiền lệ ({ch_label}, {conflict_report['checked_entries']} mục): ⚠️ PHÁT HIỆN {len(conflicts)} XUNG ĐỘT/KHÔNG ĐỒNG NHẤT (xem Mục 6):")
                for item in conflicts:
                    tag = "⚠️ XUNG ĐỘT" if item["status"] == "conflict" else "🔎 KHÔNG ĐỒNG NHẤT"
                    print(f"  - {tag} [{item['source_file']}] {item['jp_raw']} ➔ '{item['vi_raw']}' (khớp {item['matched_hits']}/{item['total_hits']})")
            if pending:
                pending_names = ", ".join(f"{x['jp_raw']} ➔ '{x['vi_raw']}'" for x in pending)
                print(f"• Mục 'chờ duyệt' xuất hiện ở chương gần nhất ({len(pending)}): {pending_names}")
        if tail_data is not None and tail_data.get("pairs"):
            print(f"• Nối mạch: Đã nhúng {len(tail_data['pairs'])} đoạn cuối Ch {tail_data['chapter']} (Mục 7).")
    else:
        print(report)


if __name__ == "__main__":
    main()
