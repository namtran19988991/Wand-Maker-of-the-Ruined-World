#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pre-flight Context Matcher - Novel Translator
Tự động quét toàn bộ văn bản nguyên tác tiếng Nhật của chương,
so khớp với cơ sở dữ liệu characters.md, relationships.md, glossary.md và anti-ai-guide.md
để trích xuất bảng ngữ cảnh tinh gọn và bẫy từ cấm thực tế xuất hiện trong chương kèm lý do.
"""

import sys
import os

# Ngăn chặn tạo bytecode cache
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

import re
from pathlib import Path

# Nạp module trap_scanner cùng thư mục
try:
    from trap_scanner import find_phrase_positions, matching_source_lines, scan_chapter_traps, snippet_around_phrase
except ImportError:
    script_dir = Path(__file__).resolve().parent
    sys.path.insert(0, str(script_dir))
    from trap_scanner import find_phrase_positions, matching_source_lines, scan_chapter_traps, snippet_around_phrase


# Các từ chung chung, danh từ chung tránh bắt nhầm khi cắt ngắn
GENERIC_STOPWORDS = {
    "魔女", "魔法使い", "魔術師", "魔法", "魔力", "魔物", "魔獣", "世界",
    "教授", "助教", "先生", "学長", "組長", "隊長", "人間", "少女", "少年",
    "majo", "no", "san", "sama", "kun", "chan", "kokabu"
}

PREFIX_CLEAN = r'^(?:故・|元・|大・|小・|第[0-9一二三四五六七八九十]+)'
SUFFIX_CLEAN = r'(?:助教|教授|先生|組長|隊長|三曹|二曹|一曹|曹長|士長|閣下)$'
HONORIFIC_SUFFIXES = ("ちゃん", "くん", "さん", "様", "さま", "先生", "教授", "どの", "殿", "先輩")
TITLE_LIKE_KANJI = ("魔女", "魔法", "教授", "助教", "先生", "三曹", "大統領")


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
    return "<br>".join(
        f"Dòng {line_no} `{phrase}` — {snippet_around_phrase(line, phrase, use_trap_filter=use_trap_filter).replace('|', '&#124;')}"
        for line_no, phrase, line in matches
    )


def generate_hierarchical_variants(raw_entry: str) -> list:
    """
    Tự động sinh các biến thể tìm kiếm theo nguyên tắc Longest-to-Shortest Window
    dựa trên các phân cách tự nhiên (dấu ngoặc, slash, dấu phẩy, dấu chấm giữa, trợ từ の, khoảng trắng)
    mà không cần hardcode từ khóa theo bất kỳ bộ truyện hay thể loại nào.
    """
    tokens = [p.strip() for p in re.split(r'[/()（）【】\[\]「」『』,，、;；・]', raw_entry) if p.strip()]
    variants = []
    seen = set()

    def add(v):
        v = v.strip()
        if len(v) >= 2 and v.lower() not in seen and v.lower() not in GENERIC_STOPWORDS:
            seen.add(v.lower())
            variants.append(v)

    # Tầng 1: Full token & bỏ khoảng trắng
    for tok in tokens:
        add(tok)
        add(tok.replace(" ", "").replace("　", ""))

    # Tầng 2: Tách theo ranh giới tự nhiên (khoảng trắng, trợ từ 'の')
    for tok in tokens:
        for sub in tok.split():
            add(sub)
        if "の" in tok:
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
        nuances.append({
            "title": "🏷️ QUY CHUẨN XỬ LÝ NGOẶC VUÔNG KÉP 『』 (Mục 5 style-guide.md)",
            "rules": [
                "Chỉ đổi thành dấu nháy kép/đơn khi mang ý nghĩa ĐỊNH DANH / DANH HIỆU chính thức (Ví dụ: được gọi là \"Phù Thủy Ome\").",
                "BẮT BUỘC BỎ HẲN dấu ngoặc kép khi đối tượng chỉ là bổ ngữ trần thuật thông thường (Ví dụ: Tôi và Phù Thủy Ome cùng bước vào...)."
            ]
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
    has_honorifics = bool(find_phrase_positions(jp_text, "様")) or bool(
        re.search(r'[\u4e00-\u9faf\u3040-\u30ff]+(?:さん|ちゃん|くん|先生|どの)', jp_text)
    )
    if has_honorifics:
        nuances.append({
            "title": "⚡ QUY CHUẨN KÍNH NGỮ & HẬU TỐ TIẾNG NHẬT (Mục 9.2 style-guide.md)",
            "rules": [
                "BẮT BUỘC giữ nguyên các hậu tố danh xưng tiếng Nhật: `-sama`, `-san`, `-kun`, `-chan`, `-sensei`, `-dono`...",
                "Hậu tố được áp dụng cho cả tên riêng lẫn biệt danh / danh hiệu (Ví dụ: `魔女様` ➔ `Phù Thủy-sama`, `青の魔女さん` ➔ `Lam Phù Thủy-san`, `Oori-san`).",
                "TUYỆT ĐỐI CẤM dịch `様` thành 'đại nhân' (phong cách phim cổ trang / kiếm hiệp Trung Quốc)."
            ]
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


def matching_character_patterns(lines: list[str], patterns: list[tuple[str, re.Pattern]], limit: int = 3):
    matches = []
    for line_no, line in enumerate(lines, start=1):
        hit = next((phrase for phrase, pat in patterns if pat.search(line)), None)
        if hit is not None:
            matches.append((line_no, hit, line.strip()))
            if len(matches) == limit:
                break
    return matches


def match_context(jp_text: str, workspace_root: Path):
    ref_dir = workspace_root / ".agents" / "references"
    chars_file = ref_dir / "characters.md"
    rels_file = ref_dir / "relationships.md"
    gloss_file = ref_dir / "glossary.md"
    guide_file = ref_dir / "anti-ai-guide.md"

    # 1. Quét nhân vật (Characters)
    char_rows = parse_markdown_table(chars_file)
    found_chars = []
    found_char_names = set()
    partial_char_names = set()
    jp_lines = jp_text.splitlines()

    for item in char_rows:
        cols = item["cols"]
        if len(cols) < 2:
            continue

        names = declared_names(cols[0])
        exact_variants = sorted(
            {variant for name in names for variant in (name, "".join(name.split()))},
            key=lambda name: (-len(name), name),
        )
        matches = matching_source_lines(jp_lines, exact_variants, limit=3)
        needs_review = not matches
        if needs_review:
            fragments = [
                name for name in generate_hierarchical_variants(cols[0])
                if name not in exact_variants
            ]
            matches = matching_source_lines(jp_lines, fragments, limit=3)
        if not matches:
            short_patterns = character_short_fallback_patterns(cols[0])
            if short_patterns:
                matches = matching_character_patterns(jp_lines, short_patterns, limit=3)
        if not matches:
            continue

        found_chars.append({
            "jp_raw": cols[0],
            "vi_name": cols[1],
            "role": cols[2] if len(cols) > 2 else "",
            "needs_review": needs_review,
            "source": source_cell(matches),
        })
        if not needs_review:
            found_char_names.update(name.casefold() for name in names + declared_names(cols[1]))
        else:
            partial_char_names.update(name.casefold() for name in names + declared_names(cols[1]))

    # Tự động nạp MC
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
            found_char_names.update(
                name.casefold() for name in declared_names(cols[0]) + declared_names(cols[1])
            )
            found_char_names.update(("俺", "私", "tôi"))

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
            found_rels.append({
                "speaker_a": cols[0],
                "speaker_b": cols[1],
                "pronoun_a": cols[2],
                "pronoun_b": cols[3],
                "note": cols[4] if len(cols) > 4 else "",
                "needs_review": False,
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

    # 3. Quét thuật ngữ (Glossary)
    gloss_rows = parse_markdown_table(gloss_file)
    found_terms = []

    for item in gloss_rows:
        cols = item["cols"]
        if len(cols) < 2:
            continue
        jp_term_raw = cols[0]
        # Sinh danh sách biến thể thuật ngữ theo nguyên tắc Longest-to-Shortest Window
        terms = generate_hierarchical_variants(jp_term_raw)
        for t in terms:
            if len(t) >= 2 and t in jp_text:
                found_terms.append({
                    "category": item["category"],
                    "jp": cols[0],
                    "vi": cols[1],
                    "type": cols[2] if len(cols) > 2 else "",
                    "desc": cols[3] if len(cols) > 3 else ""
                })
                break

    # 4. Quét bẫy từ cấm thực tế có trong chương (Anti-AI Traps)
    found_traps = scan_chapter_traps(jp_text, guide_file)
    for trap in found_traps:
        matches = matching_source_lines(jp_lines, trap["matched_variants"], use_trap_filter=True)
        # Ưu tiên vị trí của cụm ghi ở đầu hàng khi rút gọn các biến thể.
        matches.sort(key=lambda match: match[1] != trap["primary_jp"])
        trap["source"] = source_cell(matches[:3], use_trap_filter=True)

    nuances = detect_style_nuances(jp_text)
    return found_chars, found_rels, found_terms, found_traps, nuances


def clean_term(text: str) -> str:
    return text.strip().strip('"\'*`.,…')


def is_character_relevant(speaker_name: str, found_set: set) -> bool:
    return any(name.casefold() in found_set for name in declared_names(speaker_name))


def jp_preflight_summary(jp_text: str, trap_count: int) -> str:
    """Tính dung lượng nguồn, ngưỡng tiền kiểm và số đoạn thân bài khớp với validator và aligner."""
    try:
        from aligner import clean_paragraphs
    except ImportError:
        script_dir = Path(__file__).resolve().parent
        if str(script_dir) not in sys.path:
            sys.path.insert(0, str(script_dir))
        from aligner import clean_paragraphs

    char_count = len(jp_text)
    if char_count < 2500:
        level, trap_cap, syntax_target, drill_target = "Ngắn (<2.5k)", 3, 2, 2
    elif char_count <= 5000:
        level, trap_cap, syntax_target, drill_target = "Tiêu chuẩn (2.5k-5k)", 5, 4, 3
    else:
        level, trap_cap, syntax_target, drill_target = "Dài (>5k)", 7, 6, 3

    min_traps = min(trap_count, trap_cap)
    body_paras = len(clean_paragraphs(jp_text, is_jp=True))
    return (
        f"> **Thông số nguồn JP:** `{char_count:,}` ký tự ({level}) | "
        f"**Ngưỡng tiền kiểm:** `{min_traps}` bẫy (scanner có `{trap_count}`), "
        f"`{syntax_target}` khóa nhịp, `{drill_target}` câu đối chiếu | "
        f"**Thân bài:** `{body_paras}` đoạn"
    )


def format_markdown_report(chapter_name: str, chars, rels, terms, traps, nuances, jp_summary: str = "") -> str:
    out = []
    out.append(f"# BẢNG NGỮ CẢNH TRÍCH XUẤT TỰ ĐỘNG CHO CHƯƠNG: {chapter_name}")
    out.append("> *Kết quả so khớp chuỗi để tra cứu. Kiểm tra danh xưng, người nói và nghĩa của cụm trong câu JP.*")
    if jp_summary:
        out.append(jp_summary)
    out.append("")

    # 1. Nhân vật
    out.append("## 1. Đối Chiếu Nhân Vật")
    if chars:
        out.append("| Tên gốc (JP) | Tên chuẩn (VI) | Kiểu khớp | Dòng nguồn | Vai trò / Đặc điểm |")
        out.append("|---|---|---|---|---|")
        for c in sorted(chars, key=lambda char: char["needs_review"]):
            status = "Khớp một phần, cần rà" if c["needs_review"] else "Tên hoặc bí danh đã ghi"
            out.append(f"| {c['jp_raw']} | {bold_cell(c['vi_name'])} | {status} | {c['source']} | {c['role']} |")
    else:
        out.append("*Không tìm thấy tên hoặc cụm khớp trong danh mục nhân vật.*")
    out.append("")

    # 2. Xưng hô
    confirmed_rels = [r for r in rels if not r.get("needs_review")]
    partial_rels = [r for r in rels if r.get("needs_review")]
    out.append(f"## 2. Ma Trận Xưng Hô Tương Tác ({len(confirmed_rels)} cặp quan hệ)")
    out.append("> Tra cặp theo nhân vật chính và tên hoặc bí danh đã ghi. Với tên chỉ khớp một phần, xác nhận ở dòng nguồn trước khi dùng bảng 2.1 bên dưới.")
    if confirmed_rels:
        out.append("| Người nói (A) | Người nghe (B) | A tự xưng | A gọi B | Ghi chú & Thái độ |")
        out.append("|---|---|---|---|---|")
        for r in confirmed_rels:
            out.append(f"| {r['speaker_a']} | {r['speaker_b']} | {bold_cell(r['pronoun_a'])} | {bold_cell(r['pronoun_b'])} | {r['note']} |")
    else:
        out.append("*Không có tương tác đối thoại đặc thù giữa các nhân vật khớp chính xác.*")
    if partial_rels:
        out.append("")
        out.append(f"### 2.1. Quan Hệ Gợi Ý Từ Nhân Vật Khớp Một Phần ({len(partial_rels)} cặp — cần rà)")
        out.append("| Người nói (A) | Người nghe (B) | A tự xưng | A gọi B | Ghi chú & Thái độ |")
        out.append("|---|---|---|---|---|")
        for r in partial_rels:
            out.append(f"| {r['speaker_a']} | {r['speaker_b']} | {bold_cell(r['pronoun_a'])} | {bold_cell(r['pronoun_b'])} | {r['note']} |")
    out.append("")

    # 3. Thuật ngữ
    out.append(f"## 3. Thuật Ngữ & Khái Niệm Xuất Hiện Trong Chương ({len(terms)} thuật ngữ)")
    if terms:
        out.append("| Phân loại | Tên gốc (JP) | Dịch chuẩn (VI) | Ghi chú / Đặc tính |")
        out.append("|---|---|---|---|")
        for t in terms:
            cat_label = t['category'] if t['category'] else t['type']
            out.append(f"| {cat_label} | {t['jp']} | {bold_cell(t['vi'])} | {t['desc']} |")
    else:
        out.append("*Không phát hiện thuật ngữ đặc thù.*")
    out.append("")

    # 4. Bẫy từ cấm thực tế phát hiện trong chương (kèm cột Lý do & Sắc thái)
    out.append(f"## 4. Bẫy Dịch Máy & Nâng Cấp Từ Vựng Phát Hiện Trong Chương ({len(traps)} bẫy)")
    out.append("> Chọn số bẫy theo ngưỡng tiền kiểm. Khi điền `preflight.json`, dùng đúng cụm khớp ghi cạnh `Dòng <số>` (hoặc biến thể có mặt nguyên văn trên dòng đó) cho `jp_phrase` và số dòng cho `jp_start_line`. Chạy `trap_scanner.py` để xem toàn bộ các dòng JP khớp đầy đủ.")
    if traps:
        out.append("| Từ gốc (JP) | Lượt khớp | Dòng nguồn | Lối dịch cần rà | Gợi ý tiếng Việt | Lý do & Sắc thái cốt lõi | Nguồn tham chiếu |")
        out.append("|---|---|---|---|---|---|---|")
        for t in traps:
            note_display = t['note'] if t['note'] else "Bảo toàn câu chữ mộc mạc theo cẩm nang."
            variants = t.get("matched_variants") or [t["primary_jp"]]
            jp_col = " / ".join(f"`{v}`" for v in variants) if len(variants) > 1 else f"`{t['primary_jp']}`"
            out.append(f"| {jp_col} | {t['occurrences']} | {t['source']} | {t['ai_risk']} | **{t['mandatory_vi']}** | {note_display} | {t['section']} |")
    else:
        out.append("*Không có kết quả scanner. Có thể để danh sách bẫy trong tiền kiểm rỗng.*")
    out.append("")

        # 5. Lưu ý văn phong đặc thù phát hiện trong chương (Style Nuance Alerts & Taxonomy)
    out.append("## 5. Quy Chuẩn Văn Phong Đặc Thù & Bảng Chỉ Mục Cẩm Nang (Style Nuances & Taxonomy)")
    out.append("")
    out.append(
        "> Khi đọc nguyên tác, đối chiếu các dấu hiệu trong chương với bảng chỉ mục 5.3. "
        "Tra và áp dụng theo ngữ cảnh mọi mục có dấu hiệu tương ứng, kể cả khi mục đó vắng trong 5.1."
    )
    out.append("")
    if nuances:
        out.append(f"### 5.1. Các Cảnh Báo Văn Phong Tự Động Nhận Diện Trong Chương ({len(nuances)} cảnh báo)")
        for idx, nu in enumerate(nuances, start=1):
            out.append(f"#### 5.1.{idx}. {nu['title']}")
            for r in nu['rules']:
                out.append(f"- {r}")
            out.append("")
    else:
        out.append("*Chưa có cảnh báo văn phong nào khớp mẫu quét tự động.*")
        out.append("")

    out.append("### 5.2. Hướng dẫn diễn đạt trước khi khóa câu")
    out.append("Chạy `python -B .agents/skills/novel-translator/scripts/style_extractor.py --phase preflight` sau khi đọc nguyên tác.")
    out.append("Lệnh trả cách xử lý cú pháp, nhịp và sắc thái tường thuật kèm ví dụ JP–VI. Tra thêm bằng `--technique <mã>` khi cần.")
    out.append("")
    out.append("### 5.3. Tra các quy chuẩn khác trong `style-guide.md`")
    out.append("| Mục | Tên quy chuẩn | Tóm lược cốt lõi |")
    out.append("|---|---|---|")
    style_index_rows = [
        ("Mục 1", "Giọng Nói Ngọng & Biến Âm", "Cấm dấu gạch nối chia cắt từ; dùng biến âm ngọt ngào tự nhiên khi bản gốc thực sự ngọng."),
        ("Mục 2", "Quy Tắc Viết Hoa Toàn Bộ (ALL CAPS)", "Chỉ dùng chữ in hoa toàn bộ khi hét toáng, gầm rú (雄叫び) hoặc phấn khích tột độ bùng nổ âm lượng."),
        ("Mục 3", "Quy tắc khi nhắc đến nhân vật trong lời dẫn truyện", "Hạn chế dùng 'kẻ' cho người tốt; ngôi 3 dùng đầy đủ 'cô ấy, anh ấy, cô ta, anh ta'; bài trừ lạm dụng từ 'lũ'."),
        ("Mục 4", "Miêu Tả Cảm Xúc & Ngoại Truyện", "Bám sát sự mộc mạc nguyên tác; tuyệt đối không tự thêm tính từ hoa mỹ, đao to búa lớn hay trạng từ tâm lý."),
        ("Mục 5", "Quy Chuẩn Định Danh, Ngoặc 『』, 「」 & Thoại Nhiều Đoạn", "Đổi 『』 thành ngoặc kép khi định danh chính thức (bỏ khi là bổ ngữ thường); thoại nhiều đoạn chỉ mở \" ở đoạn đầu và đóng \" ở đoạn cuối."),
        ("Mục 6", "Từ Tượng Thanh & Phiên Âm Biểu Cảm", "Chỉ dùng khi bản gốc thực sự có từ tượng thanh; giữ phiên âm biểu cảm quen thuộc (Chậc, Ara, Kukuh...)."),
        ("Mục 7", "Quy Chuẩn Niệm Chú Ma Pháp", "Nghĩa tiếng Việt đặt ở BÊN NGOÀI; ma pháp ngữ cổ / Katakana / ký tự niệm chú đặt BÊN TRONG ngoặc đơn (...)."),
        ("Mục 8", "Chính Sách Chuyển Ngữ Thuật Ngữ (Diction Policy)", "Chọn từ đúng tầng sắc thái; chỉ dùng Hán-Việt thông dụng cho thuật ngữ Fantasy; bỏ ruby/furigana lặp trong văn xuôi; tránh Hán-Việt cổ/tối nghĩa."),
        ("Mục 9", "Quy Chuẩn Xưng Hô & Kính Ngữ Tiếng Nhật", "Giữ nguyên hậu tố -sama, -san, -kun, -chan, -sensei cho cả tên và danh hiệu; cấm dịch '様' thành 'đại nhân'."),
        ("Mục 10", "Quy Chuẩn Tên Nhân Vật (Naming Policy)", "Giữ nguyên và nhất quán tên nhân vật; tra cứu chương trước nếu là nhân vật mới; ưu tiên Katakana Romaji."),
    ]
    for m, name, desc in style_index_rows:
        out.append(f"| **{m}** | {name} | {desc} |")
    out.append("")
    out.append("> 💡 **CƠ CHẾ TRA CỨU NHANH BẰNG SCRIPT (Style Extractor API):**")
    out.append("> Chạy lệnh sau với số các mục cần tra.")
    out.append("> ```bash")
    out.append("> python -B .agents/skills/novel-translator/scripts/style_extractor.py [danh sách số mục 1-10]")
    out.append("> ```")
    out.append("> *(Ví dụ: `python -B .agents/skills/novel-translator/scripts/style_extractor.py 8 10` để trích xuất 100% chi tiết Mục 8 và Mục 10)*")
    out.append("")

    return "\n".join(out)


def main():
    if len(sys.argv) < 2:
        print("Sử dụng: python context_matcher.py <duong_dan_file_jp.txt>")
        sys.exit(1)

    jp_path = Path(sys.argv[1]).resolve()
    if not jp_path.exists():
        print(f"[ERROR] Không tìm thấy file nguyên tác: {jp_path}")
        sys.exit(1)

    current = jp_path.parent
    workspace = current
    while workspace.parent != workspace:
        if (workspace / ".agents").exists():
            break
        workspace = workspace.parent

    jp_text = jp_path.read_text(encoding="utf-8-sig")
    chars, rels, terms, traps, nuances = match_context(jp_text, workspace)
    jp_summary = jp_preflight_summary(jp_text, len(traps))
    report = format_markdown_report(jp_path.name, chars, rels, terms, traps, nuances, jp_summary)

    print(report)


if __name__ == "__main__":
    main()
