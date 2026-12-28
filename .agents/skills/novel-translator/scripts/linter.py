#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Negative Linter Pass - Novel Translator Guardrail
Tự động trích xuất 100% từ cấm & giải pháp thay thế từ anti-ai-guide.md.
Hỗ trợ kiểm tra:
1. File chương dịch Markdown: python linter.py <file.md>
2. File đề xuất của Biên tập viên (Audit JSON): python linter.py --audit <file.audit.json>
3. Câu văn trực tiếp: python linter.py --text "câu văn cần kiểm tra"
"""

from __future__ import annotations

import sys
import os
# Ngan chan tao bytecode cache (.pyc va __pycache__)
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
import io
import hashlib
import contextlib
import json
import re
from pathlib import Path

# Ngăn chặn tạo bytecode cache (.pyc và __pycache__)
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

# Đảm bảo in UTF-8 trên Windows console
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

# Ký tự dấu câu cấm tuyệt đối theo rule 01 & style-guide
BANNED_PUNCTUATION = [
    ("「", "Dấu ngoặc kép mở tiếng Nhật (phải đổi thành \"\")", "\""),
    ("」", "Dấu ngoặc kép đóng tiếng Nhật (phải đổi thành \"\")", "\""),
    ("『", "Dấu ngoặc kép đôi tiếng Nhật 『 (phải bỏ hoặc đổi thành \"\" theo style-guide)", "\" hoặc bỏ"),
    ("』", "Dấu ngoặc kép đôi tiếng Nhật 』 (phải bỏ hoặc đổi thành \"\" theo style-guide)", "\" hoặc bỏ"),
    ("…", "Dấu ba chấm tiếng Nhật … (đổi …… thành ...; chuỗi từ 3 ký tự … trở lên dùng tối đa 6 dấu ...... và bỏ 。 đi kèm)", "..."),
    ("—", "Dấu gạch ngang dài em-dash — (cấm dùng bừa bãi theo rule 01)", "ngắt câu tự nhiên hoặc dùng dấu phẩy/chấm lửng"),
    ("―", "Dấu gạch ngang dài horizontal bar ― (cấm dùng bừa bãi)", "ngắt câu tự nhiên, dùng dấu phẩy/chấm lửng, hoặc chuyển ―― đầu thoại thành ... (tối đa ......)"),
    ("–", "Dấu gạch ngang en-dash – (cấm dùng bừa bãi)", "ngắt câu tự nhiên hoặc dùng dấu phẩy/chấm lửng"),
    ("〜", "Dấu sóng wave dash tiếng Nhật 〜 (cấm để sót)", "đổi thành ~ ASCII (À~, ~...~) hoặc khoảng số (1 - 3 mm / từ 1 đến 3mm / xấp xỉ 3 mm)"),
    ("～", "Dấu sóng fullwidth tilde tiếng Nhật ～ (cấm để sót)", "đổi thành ~ ASCII (À~, ~...~) hoặc khoảng số (1 - 3 mm / từ 1 đến 3mm / xấp xỉ 3 mm)"),
    ("\u3000", "Khoảng trắng thụt đầu dòng kiểu Nhật toàn giác (cấm để sót)", "xóa khoảng trắng thụt dòng")
]

# Các pattern regex đặc thù (như "toan + động từ", "lũ + danh từ")
SPECIAL_PATTERNS = [
    (r'\btoan\s+(?:nói|làm|bước|đi|đứng|chạy|vươn|nôn|hỏi|nhìn|quay|ngồi|rời)\b',
     "toan + động từ",
     "Thay bằng khẩu ngữ đời thường: 'định...', 'chuẩn bị...', 'tính...'"),
    (r'\blũ\s+(?:người|trẻ|ma vật|quái vật|quái thú|thú|súc sinh|bạn|đó|chúng)\b',
     "lũ + danh từ chỉ nhóm",
     "Thay bằng từ tự nhiên: 'đám...', 'bọn...', 'những...'"),
    (r'\bthật\s+.*?\s+biết\s+bao\b',
     "thật... biết bao",
     "Thay bằng lối diễn đạt gãy gọn: 'vô cùng...', 'rất...'"),
    (r'\bkhác\s+nhau\s+một\s+trời\s+một\s+vực\b',
     "khác nhau một trời một vực",
     "Thay bằng lối so sánh khách quan: 'khác nhau giữa một bên là... còn bên kia...'")
]


def clean_phrase(text: str) -> str:
    """Làm sạch cụm từ trích xuất từ bảng markdown, tự động loại bỏ chú thích ngoặc đơn."""
    text = text.strip()
    text = re.sub(r'\(.*?\)', '', text)
    text = text.strip('"\'*`.,…: ')
    text = re.sub(r'^\.{2,}', '', text)
    text = re.sub(r'\.{2,}$', '', text)
    return text.strip()


def load_rules_from_guide(guide_path: Path, context_rules: dict | None = None):
    """
    Trích xuất toàn bộ từ cấm và gợi ý thay thế trực tiếp từ Mục 1 và Mục 2 của anti-ai-guide.md.
    """
    rules = {}
    if not guide_path.exists():
        print(f"[WARN] Không tìm thấy cẩm nang: {guide_path}")
        return rules

    try:
        content = guide_path.read_text(encoding="utf-8")
        lines = content.splitlines()
        current_section = ""

        for line in lines:
            line_str = line.strip()
            if line_str.startswith("## "):
                current_section = line_str
                continue

            # Trích xuất từ Mục 1, Mục 2 và Mục 3 (Bảng chuẩn hóa chống nâng cấp động từ & tính từ)
            is_sec1_or_2 = ("1. Bảng Bài Trừ" in current_section or "2. Bảng Chuyển Đổi" in current_section or "2. Bảng Bài Trừ" in current_section)
            is_sec3 = ("3. Bảng Chuẩn Hóa" in current_section or "6. Bảng Chuẩn Hóa" in current_section or "Bảng Chuẩn Hóa" in current_section)
            if not (is_sec1_or_2 or is_sec3):
                continue

            if not line_str.startswith('|') or line_str.startswith('|---'):
                continue
            # Bỏ qua dòng tiêu đề
            if any(h in line_str for h in ['Từ gốc', 'Khái niệm', 'Lối dịch AI', 'Từ ngữ kiếm hiệp', 'AI thường tự nâng cấp']):
                continue

            cols = [c.strip() for c in line_str.split('|')[1:-1]]
            if len(cols) >= 3:
                col_banned = cols[1]
                col_suggest = cols[2]
            else:
                continue

            clean_sugg = re.sub(r'^[A-Za-zÀ-ỹ\s,./-]+:\s*', '', col_suggest)
            clean_sugg = clean_sugg.strip('*').strip()

            matches = re.findall(r'\*([^*]+)\*', col_banned)
            if not matches:
                candidate = clean_phrase(col_banned)
                if candidate and len(candidate) <= 35:
                    matches = [candidate]

            target = rules
            rule_value = clean_sugg
            if len(cols) >= 4 and "[Rà theo ngữ cảnh]" in cols[3]:
                if context_rules is None:
                    continue
                target = context_rules
                context_note = re.sub(r'^(?:\[(?:Rà theo ngữ cảnh|Linter-only)\]\s*)+', '', cols[3]).strip()
                if context_note:
                    rule_value = context_note

            for m in matches:
                if "<" in m and ">" in m:
                    continue
                parts = re.split(r'[,/]', m)
                for p in parts:
                    clean_p = clean_phrase(p)
                    p_lower = clean_p.lower()
                    if not p_lower or len(p_lower) < 2:
                        continue
                    if p_lower in ["a", "b", "a,"] or any(token in p_lower for token in ["a mà", "tùy ngữ cảnh", "ngắt dấu phẩy"]):
                        continue
                    if p_lower in ["lũ", "toan"]:
                        continue

                    target[p_lower] = rule_value
    except Exception as e:
        print(f"[WARN] Lỗi khi đọc anti-ai-guide.md: {e}")

    return rules


def _is_inside_ascii_quotes(text: str, pos: int, initial_open: bool = False) -> bool:
    """Xác định vị trí pos có nằm bên trong cặp ngoặc kép hội thoại ASCII ("...") hay không."""
    in_quote = initial_open
    for ch in text[:pos]:
        if ch == '"':
            in_quote = not in_quote
    return in_quote


def check_text_violations(
    text: str,
    guide_rules: dict,
    warnings: list | None = None,
    context_rules: dict | None = None,
    *,
    in_dialogue: bool = False,
):
    """
    Hàm lõi kiểm tra một đoạn văn bản xem có vi phạm dấu câu, regex đặc thù hay từ cấm không.
    Trả về danh sách tuple: (reason, suggestion)
    """
    violations = []
    text_clean = text.strip()
    if not text_clean:
        return violations

    # a) Kiểm tra ký tự / dấu câu cấm
    for char, reason, fix in BANNED_PUNCTUATION:
        if char in text_clean:
            violations.append((f"Ký tự cấm '{char}' ({reason})", fix))

    # b) Kiểm tra các pattern regex đặc thù (toan làm, lũ người...)
    for pattern, label, fix in SPECIAL_PATTERNS:
        match = re.search(pattern, text_clean, re.IGNORECASE)
        if match:
            violations.append((f"Cấu trúc cấm: '{match.group(0)}' ({label})", fix))

    # c) Kiểm tra từ cấm lấy động trực tiếp từ anti-ai-guide.md
    text_lower = text_clean.lower()
    for banned_word, suggest_fix in guide_rules.items():
        if "..." in banned_word or "…" in banned_word:
            escaped_parts = [re.escape(part.strip()) for part in re.split(r'\.{2,}|…', banned_word) if part.strip()]
            word_pattern = r'(?<!\w)' + r'\s+.*?\s+'.join(escaped_parts) + r'(?!\w)'
        else:
            word_pattern = r'(?<!\w)' + re.escape(banned_word) + r'(?!\w)'

        if re.search(word_pattern, text_lower):
            violations.append((
                f"Từ cấm trong anti-ai-guide.md: '{banned_word}'",
                f"Thay bằng: {suggest_fix}"
            ))

    if warnings is not None and context_rules:
        covered_context_spans = set()
        cu_pre_exempt = {
            "căn", "chứng", "chiếm", "luận", "bằng", "dẫn", "y",
            "bất", "sở", "cát", "hùng", "trấn", "đồn",
        }
        cu_post_exempt = {"liệu", "điểm", "địa"}
        cu_cond_pre = {"nếu", "khi", "mỗi", "hễ", "càng"}
        cu_imp_pre_exempt = {"xin", "hãy"}
        cu_imp_post_re = re.compile(
            r'^\s+(?:giao|yên\s+tâm|bình\s+tĩnh|thoải\s+mái|tự\s+nhiên|từ\s+từ|việc|coi\s+như|để\s+(?:tôi|anh|em))\b'
        )
        von_pre_exempt = {
            "nguồn", "góp", "động", "tư", "bỏ", "rót", "rút", "hoàn", "lỗ",
            "hòa", "huề", "gỡ", "vòng", "tiền", "số", "khoản", "khối",
            "tăng", "giảm", "cấp", "vay",
        }
        von_post_exempt = {
            "từ", "sống", "liếng", "kiến", "kinh", "hiểu", "đầu", "lưu",
            "điều", "chủ", "nhân", "tài", "huy", "vay", "góp", "gốc",
            "lời", "lãi", "quỹ",
        }
        long_pre_exempt = {
            "trong", "thật", "sẵn", "hài", "vào", "dưới", "khó", "tỏ", "mãn", "ấm",
            "đáy", "bận", "nhẹ", "nóng", "mềm", "vừa", "hết", "đau", "vui", "yên",
            "an", "bằng", "tấm", "nhủ", "mủi", "nản", "thành", "nặng", "mát", "mở",
            "phải", "đẹp", "vững", "yếu", "cạn", "sâu", "rộng", "hẹp", "lạnh", "bão",
            "xuống", "tận", "đem", "dốc", "trải", "giữ", "bỏ", "dặn", "tự", "ngoài",
            "theo", "được", "mất", "phật", "trái", "thuận", "nghịch", "động", "xót",
            "tủi", "thương", "chạnh", "nhói", "se", "thắt", "rối", "lo", "vỡ", "tan",
            "nát", "rửa", "cõi", "hiểu", "dùng", "từ", "có",
        }
        long_post_exempt = {
            "tự", "đất", "biết", "bàn", "sông", "biển", "hồ", "chảo", "đường", "vòng",
            "thán", "kính", "tin", "tốt", "tham", "người", "dạ", "nhân", "thương",
            "trung", "trắc", "khoan", "bao", "can", "dũng", "gan", "hiếu", "thành",
            "thù", "ghen", "đố", "tị", "ngờ", "nghi", "đau", "buồn", "vui", "trắng",
            "đỏ", "son", "bạc", "ác", "lành", "ngay", "thẳng", "sâu", "rộng", "hẹp",
            "nhỏ", "lớn", "mương", "kênh", "suối", "rãnh", "ống", "nồi", "chén", "bát",
            "thuyền", "tàu", "xe", "tay", "chân", "ngực", "mề", "heo", "lợn",
        }
        for banned_word, context_note in sorted(context_rules.items(), key=lambda kv: len(kv[0]), reverse=True):
            if "..." in banned_word or "…" in banned_word:
                escaped_parts = [re.escape(part.strip()) for part in re.split(r'\.{2,}|…', banned_word) if part.strip()]
                word_pattern = r'(?<!\w)' + r'\s+.*?\s+'.join(escaped_parts) + r'(?!\w)'
            else:
                word_pattern = r'(?<!\w)' + re.escape(banned_word) + r'(?!\w)'

            matches = list(re.finditer(word_pattern, text_lower))
            has_uncovered = False
            for m in matches:
                if banned_word == "cứ":
                    if _is_inside_ascii_quotes(text_lower, m.start(), initial_open=in_dialogue):
                        continue
                    prev_adj = re.search(r'(\w+)\s+$', text_lower[:m.start()])
                    next_adj = re.match(r'^\s+(\w+)', text_lower[m.end():])
                    if (prev_adj and prev_adj.group(1) in cu_pre_exempt) or (next_adj and next_adj.group(1) in cu_post_exempt):
                        continue
                    if not (prev_adj and prev_adj.group(1) in cu_cond_pre):
                        if (prev_adj and prev_adj.group(1) in cu_imp_pre_exempt) or cu_imp_post_re.match(text_lower[m.end():]):
                            continue
                elif banned_word == "chẳng":
                    if re.match(r'^\s+hạn(?!(?:\s+chế|\s+định|\s+hẹp)\b)\b', text_lower[m.end():]):
                        continue
                elif banned_word == "lắm":
                    if _is_inside_ascii_quotes(text_lower, m.start(), initial_open=in_dialogue):
                        continue
                    if re.search(r'(?<!\w)giỏi\s+$', text_lower[:m.start()]):
                        continue
                elif banned_word == "vốn":
                    prev_adj = re.search(r'(\w+)\s+$', text_lower[:m.start()])
                    next_adj = re.match(r'^\s+(\w+)', text_lower[m.end():])
                    if (prev_adj and prev_adj.group(1) in von_pre_exempt) or (next_adj and next_adj.group(1) in von_post_exempt):
                        continue
                elif banned_word == "lòng":
                    prev_adj = re.search(r'(\w+)\s+$', text_lower[:m.start()])
                    next_adj = re.match(r'^\s+(\w+)', text_lower[m.end():])
                    if (prev_adj and prev_adj.group(1) in long_pre_exempt) or (next_adj and next_adj.group(1) in long_post_exempt):
                        continue
                span = range(m.start(), m.end())
                if not any(i in covered_context_spans for i in span):
                    has_uncovered = True
                covered_context_spans.update(span)
            if has_uncovered:
                warnings.append((
                    f"Cụm cần rà theo ngữ cảnh: '{banned_word}'",
                    context_note,
                ))

    # d) Kiểm tra cấu trúc AI "... ngay" tổng quát (loại trừ các cách dùng "ngay" tự nhiên)
    ngay_pattern = re.compile(
        r'(?<!\w)([a-zàáảãạăằắẳẵặâầấẩẫậđèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵ]+'
        r'(?:\s+[a-zàáảãạăằắẳẵặâầấẩẫậđèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵ]+)?\s+ngay)'
        r'(?=\s*(?:[.,!?;:"”\'\)]|$|\s+(?:là|rằng|được|có|thì|nhưng|và|rồi|nên|vì|để|mọi|tất|những|các|một|cái|điều|chuyện|vấn\s+đề|sự|việc|nó|họ|anh|cô|em|ông|bà|tôi|ta|hắn|gã)))',
        re.IGNORECASE
    )
    ngay_pre_exempt = {"thẳng", "ngay", "ở", "từ", "tại", "đến", "tới", "về", "bên", "trước", "sau", "trong", "ngoài", "trên", "dưới", "giữa"}
    if warnings is not None:
        for match in ngay_pattern.finditer(text_clean):
            phrase = match.group(1)
            if phrase.lower().split()[-2] in ngay_pre_exempt:
                continue
            if any(phrase.lower().endswith(term) for term in (context_rules or {})):
                continue
            warnings.append((
                f"Cụm cần rà theo ngữ cảnh: '{phrase}'",
                "Kiểm tra nguyên tác có chỉ thời điểm tức thì hay không. Hạn chế '... ngay' nếu gượng, cân nhắc 'lập tức ...' (vd: 'lập tức biến mất') — tra quy tắc: trap_scanner.py --search 'ngay'.",
            ))

    # d2) Kiểm tra cấu trúc AI "... sạch" tổng quát (loại trừ từ ghép/phó từ đứng trước tự nhiên)
    sach_pattern = re.compile(
        r'(?<!\w)([a-zàáảãạăằắẳẵặâầấẩẫậđèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵ]+'
        r'(?:\s+[a-zàáảãạăằắẳẵặâầấẩẫậđèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵ]+)?\s+sạch)'
        r'(?=\s|[.,!?;:"”\'\)]|$)',
        re.IGNORECASE
    )
    sach_pre_exempt = {
        "trong", "tinh", "rất", "khá", "hơi", "quá", "thật", "cực", "siêu",
        "càng", "vẫn", "còn", "giữ", "làm", "nên", "mà", "thì", "và", "nhưng",
        "không", "chưa", "phải", "chẳng", "để", "cho", "sạch",
        "nước", "đồ", "ăn", "mặc", "nhà", "cửa", "phòng", "tay", "mặt", "người",
        "căn", "bàn", "ghế", "sàn", "đường", "áo", "quần", "xe", "nền", "chỗ", "nơi", "góc",
        "xóa", "xoá", "quên", "hết",
    }
    if warnings is not None:
        for match in sach_pattern.finditer(text_clean):
            phrase = match.group(1)
            if phrase.lower().split()[-2] in sach_pre_exempt:
                continue
            if any(phrase.lower().endswith(term) for term in (context_rules or {})):
                continue
            warnings.append((
                f"Cụm cần rà theo ngữ cảnh: '{phrase}'",
                "Hạn chế cấu trúc '... sạch' (như 'biến mất sạch'); đối chiếu nguyên tác và cân nhắc thay bằng 'hoàn toàn ...' (vd: 'hoàn toàn biến mất') — tra quy tắc: trap_scanner.py --search 'sạch'.",
            ))

    # d3) Kiểm tra cấu trúc AI "... nổi" tổng quát (loại trừ từ ghép "nổi tiếng", "nổi bật", "nổi dậy", "trôi nổi", "thả nổi", "nổi trên"...)
    noi_pattern = re.compile(
        r'(?<!\w)([a-zàáảãạăằắẳẵặâầấẩẫậđèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵ]+'
        r'(?:\s+[a-zàáảãạăằắẳẵặâầấẩẫậđèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵ]+)?\s+nổi)'
        r'(?!\s+(?:tiếng|danh|bật|trội|cộm|rõ|lên|dậy|khởi|giận|cáu|điên|khùng|nóng|đóa|đoá|xung|sùng|loạn|sóng|bão|gió|giông|cơn|da|gà|gai|gân|mẩn|mụn|ban|phồng|bọt|váng|vân|hứng|tham|lửa|cục|khối|mặt|trôi|bồng|bềnh|lềnh|phềnh|trên|dưới|giữa|đình|dục|ý|lòng|ghen|thú|tâm|bất|trống|chiêng|nhạc)\b)'
        r'(?=\s|[.,!?;:"”\'\)]|$)',
        re.IGNORECASE
    )
    noi_pre_exempt = {
        "nổi", "trôi", "thả", "nhô", "lơ", "lững", "bồng", "bềnh", "phồng", "sôi", "cộm", "rõ", "lên", "bật",
        "vọt", "trồi", "chìm", "bơi", "đá", "tảng", "hòn", "bọt", "mụn", "ban",
        "mẩn", "da", "gân", "bệnh", "tiếng", "danh", "tên", "cơn", "gió", "sóng",
        "bão", "lửa", "mây", "khói", "bụi", "màu", "đường", "chữ", "hình", "ảnh",
        "khối", "vật", "hạt", "lớp", "mảng", "mặt", "tầng", "vùng", "nước", "trên",
        "dưới", "giữa", "ngoài", "trong", "cũng", "sẽ", "đang", "đã", "rất", "khá",
        "thật", "quá", "nếu", "vì", "khi", "mà", "thì", "là", "và", "nhưng", "hay",
        "hoặc", "còn", "chỉ", "vẫn", "bị", "được", "cho", "làm", "không", "chẳng", "chưa",
    }
    if warnings is not None:
        for match in noi_pattern.finditer(text_clean):
            phrase = match.group(1)
            p_low = phrase.lower()
            if p_low.split()[-2] in noi_pre_exempt:
                continue
            span = set(range(match.start(1), match.end(1)))
            if span & covered_context_spans:
                continue
            if any(p_low.endswith(term) or term.endswith(p_low) for term in (context_rules or {})):
                continue
            warnings.append((
                f"Cụm cần rà theo ngữ cảnh: '{phrase}'",
                "Cấu trúc '... nổi' mang tính cảm thán/cảm xúc; đối chiếu nguyên tác và cân nhắc thay bằng 'không thể ...' (vd: 'không thể nhúc nhích') — tra quy tắc: trap_scanner.py --search 'nổi'.",
            ))

    # d4) Kiểm tra cấu trúc AI "... trọn" tổng quát (loại trừ từ ghép tự nhiên như "trọn vẹn", "trọn đời"...)
    tron_pattern = re.compile(
        r'(?<!\w)([a-zàáảãạăằắẳẵặâầấẩẫậđèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵ]+'
        r'(?:\s+[a-zàáảãạăằắẳẵặâầấẩẫậđèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵ]+)?\s+trọn)'
        r'(?!\s+(?:vẹn|đời|kiếp|gói|bộ|tình|nghĩa|niềm)\b)'
        r'(?=\s|[.,!?;:"”\'\)]|$)',
        re.IGNORECASE
    )
    tron_pre_exempt = {
        "rất", "khá", "quá", "thật", "hoàn", "toàn", "vẹn", "trọn",
        "và", "nhưng", "mà", "thì", "là", "còn", "vẫn", "được", "bị",
        "không", "chẳng", "chưa", "phải", "từ", "đến", "tới", "trong", "ngoài",
    }
    if warnings is not None:
        for match in tron_pattern.finditer(text_clean):
            phrase = match.group(1)
            p_low = phrase.lower()
            if p_low.split()[-2] in tron_pre_exempt:
                continue
            span = set(range(match.start(1), match.end(1)))
            if span & covered_context_spans:
                continue
            if any(p_low.endswith(term) or term.endswith(p_low) for term in (context_rules or {})):
                continue
            warnings.append((
                f"Cụm cần rà theo ngữ cảnh: '{phrase}'",
                "Cấu trúc '... trọn' khá thô; đối chiếu nguyên tác và dịch thoát ý tự nhiên đúng tầng từ vựng theo ngữ cảnh (vd: 'hứng chịu', 'nuốt hết', 'dành cả...') — tra quy tắc: trap_scanner.py --search 'trọn'.",
            ))

    # d5) Kiểm tra lối dẫn lời thoại/trích dẫn máy móc "... kiểu \"...\""
    kieu_quote_pattern = re.compile(
        r'(?<!\w)((?:[a-zàáảãạăằắẳẵặâầấẩẫậđèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵ]+\s+)?'
        r'kiểu(?:\s+như)?(?:\s*[,:]\s+|\s+)["\'“])(?=\w)',
        re.IGNORECASE
    )
    if warnings is not None:
        for match in kieu_quote_pattern.finditer(text_clean):
            phrase = match.group(1)
            span = set(range(match.start(1), match.end(1)))
            if span & covered_context_spans:
                continue
            warnings.append((
                f"Cụm cần rà theo ngữ cảnh: '{phrase}'",
                "Tránh lối dẫn lời thoại/trích dẫn máy móc '... kiểu \"...\"'; bỏ từ 'kiểu' và diễn đạt lại tự nhiên theo ngữ cảnh — tra quy tắc: trap_scanner.py --search 'kiểu'.",
            ))

    # d6) Kiểm tra dấu chấm phẩy ';' (không dùng để ngắt câu/vế nội dung trừ khi bản gốc JP có ';')
    if warnings is not None and ";" in re.sub(r"\(Note:[^)]*\)", "", text_clean, flags=re.IGNORECASE):
        warnings.append((
            "Cụm cần rà theo ngữ cảnh: ';'",
            "Không dùng dấu chấm phẩy ';' để ngắt câu/vế nội dung (01-translation-core.md Mục 2); đổi sang ',' hoặc '.', chỉ giữ khi bản gốc JP thực sự dùng ';'.",
        ))

    # e) Kiểm tra định dạng đầu câu thoại không chuẩn (- "...)
    if text_clean.startswith("- \"") or text_clean.startswith("— \""):
        violations.append((
            "Thoại trực tiếp có gạch đầu dòng thừa thãi",
            "Bỏ dấu gạch đầu dòng, chỉ giữ ngoặc kép `\"...\"`"
        ))

    return violations


def _load_preflight_reminders(preflight_file: Path) -> tuple[dict | None, list[dict]]:
    """Đọc chapter_profile (hoặc active_guidelines legacy) từ .preflight.json để nhắc rà ở Pha 3."""
    try:
        data = json.loads(preflight_file.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return None, []
    if not isinstance(data, dict):
        return None, []
    profile = data.get("chapter_profile")
    if isinstance(profile, dict):
        return profile, []
    guidelines = data.get("active_guidelines")
    if not isinstance(guidelines, list):
        return None, []
    return None, [g for g in guidelines if isinstance(g, dict) and str(g.get("code", "")).strip()]


def print_qa_summary_checklist(
    file_path: Path,
    preflight_ok: bool | None,
    title_ok: bool,
    chapter_profile: dict | None = None,
    active_guidelines: list[dict] | None = None,
    with_profile: bool = False,
):
    pf_status = "không xác định" if preflight_ok is None else ("đạt" if preflight_ok else "cần sửa")
    t_status = "đạt" if title_ok and re.fullmatch(r"\d+\.md", file_path.name) else "cần rà"
    print("-" * 80)
    if not with_profile:
        prof_note = ""
        if chapter_profile:
            risks = chapter_profile.get("chapter_risks") or []
            prof_note = f" | Hồ sơ chapter_profile: {len(risks)} rủi ro (thêm `--with-profile` nếu cần in lại)"
        elif active_guidelines:
            prof_note = f" | active_guidelines: {len(active_guidelines)} mục (thêm `--with-profile` nếu cần in lại)"
        print(f"📋 Tổng kết: Tiền kiểm {pf_status} | Tên file & tiêu đề {t_status} ({file_path.name}){prof_note}")
        print("-" * 80)
        return

    print("📋 BẢNG TỔNG KẾT KIỂM ĐỊNH FILE CHƯƠNG")
    print(f"  Tiền kiểm: {pf_status} theo validator | Tên file và tiêu đề: {t_status} ({file_path.name}).")
    if chapter_profile:
        print("  📌 Rà mục tiêu theo chapter_profile của chương (áp dụng cả câu ngắn, không máy móc):")
        pov = str(chapter_profile.get("pov_and_tone", "")).strip()
        if pov:
            print(f"    • Điểm nhìn & giọng: {pov}")
        pronouns = chapter_profile.get("entity_pronouns")
        if isinstance(pronouns, list):
            clean_pronouns = [str(p).strip() for p in pronouns if str(p).strip()]
            if clean_pronouns:
                print(f"    • Đại từ thực thể mới: {'; '.join(clean_pronouns)}")
        risks = chapter_profile.get("chapter_risks")
        if isinstance(risks, list) and risks:
            print(f"    • Rủi ro đặc thù ({len(risks)} mục):")
            for item in risks:
                if not isinstance(item, dict):
                    continue
                focus = str(item.get("focus", "")).strip()
                lines_raw = item.get("sample_lines")
                lines_str = ",".join(str(x) for x in lines_raw) if isinstance(lines_raw, list) else "?"
                guardrail = str(item.get("guardrail", "")).strip()
                print(f"      - {focus} [L{lines_str}]: {guardrail}")
    elif active_guidelines:
        print(f"  📌 Rà mục tiêu theo active_guidelines legacy ({len(active_guidelines)} mục — áp dụng cả câu ngắn, không máy móc):")
        for item in active_guidelines:
            code = str(item.get("code", "")).strip()
            lines_raw = item.get("sample_lines")
            lines_str = ",".join(str(x) for x in lines_raw) if isinstance(lines_raw, list) else "?"
            guardrail = str(item.get("guardrail", "")).strip()
            print(f"    • Mục {code} [L{lines_str}]: {guardrail}")
    print("-" * 80)


def lint_file(file_path: Path, workspace_root: Path, with_profile: bool = False):
    """Kiểm định toàn bộ một file chương dịch .md."""
    if not file_path.exists():
        print(f"[ERROR] File không tồn tại: {file_path}")
        return False

    guide_path = workspace_root / ".agents" / "references" / "anti-ai-guide.md"
    context_rules = {}
    guide_rules = load_rules_from_guide(guide_path, context_rules)
    if not guide_rules:
        print("❌ [FAILED] Không nạp được danh sách từ cấm.")
        return False

    lines = file_path.read_text(encoding="utf-8-sig").splitlines()
    errors = []
    warnings = []
    preflight_ok = None
    chapter_profile: dict | None = None
    active_guidelines: list[dict] = []

    # 0. Chốt chặn cơ học: Kiểm tra Cổng Tiền Kiểm Tư Duy (.preflight.json)
    chapter_match = re.search(r"(\d+)", file_path.stem)
    if chapter_match:
        ch_num = int(chapter_match.group(1))
        preflight_file = workspace_root / ".agents" / "resources" / f"{ch_num}.preflight.json"
        preflight_ok = False
        if not preflight_file.exists():
            errors.append((
                1, lines[0] if lines else "",
                f"CHỐT CHẶN CƠ HỌC BỊ KHÓA: Thiếu file tiền kiểm tư duy '{ch_num}.preflight.json'",
                f"Main Agent bắt buộc phải tạo file .agents/resources/{ch_num}.preflight.json và chạy preflight_validator.py trước khi sang Pha 2 (Dịch tuần tự)!"
            ))
        else:
            chapter_profile, active_guidelines = _load_preflight_reminders(preflight_file)
            try:
                from preflight_validator import validate_preflight
                # Tạm ngắt stdout khi validate ngầm để tránh in đúp báo cáo
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    preflight_ok = validate_preflight(preflight_file, workspace_root)
                if not preflight_ok:
                    errors.append((
                        1, lines[0] if lines else "",
                        f"CHỐT CHẶN CƠ HỌC BỊ KHÓA: File tiền kiểm '{ch_num}.preflight.json' chưa đạt chuẩn",
                        "Vui lòng chạy lại preflight_validator.py và sửa hết lỗi trong file preflight trước khi linter file md!"
                    ))
            except (ImportError, OSError, ValueError) as error:
                preflight_ok = False
                errors.append((1, "", f"Không kiểm tra được tiền kiểm: {error}", "Chạy lại validator để xem chi tiết."))

    # 1. Kiểm tra tiêu đề chương đầu file
    first_line = lines[0].strip() if lines else ""
    header = re.fullmatch(r"#\s*Chương\s+(\d+):\s*(\S.*)", first_line)
    title_ok = bool(header and (not file_path.stem.isdecimal() or int(header[1]) == int(file_path.stem)))
    if not title_ok:
        errors.append((1, first_line, "Thiếu tiêu đề hoặc số chương sai",
                       "Dùng # Chương [số]: [Tên chương] và ghi cùng số với tên file."))
    if not any(line.strip() for line in lines[1:]):
        errors.append((2, "", "Thiếu nội dung chương", "Điền thân bài trước khi kiểm định."))

    # 2. Duyệt từng dòng trong file
    last_content_line = 0
    in_dialogue_para = False
    for idx, line in enumerate(lines, start=1):
        line_clean = line.strip()
        if not line_clean:
            continue
        if last_content_line and idx - last_content_line > 2:
            errors.append((
                last_content_line + 1, "", "Thừa dòng trống giữa hai đoạn",
                "Giữ đúng một dòng trống giữa hai đoạn."
            ))
        last_content_line = idx

        context_warnings = []
        for reason, fix in check_text_violations(
            line_clean, guide_rules, context_warnings, context_rules, in_dialogue=in_dialogue_para
        ):
            errors.append((idx, line_clean, reason, fix))
        for reason, note in context_warnings:
            warnings.append((idx, reason, note))
        if line_clean.count('"') % 2 == 1:
            in_dialogue_para = not in_dialogue_para

    # In kết quả kiểm định
    print("=" * 80)
    print(f"BÁO CÁO KIỂM ĐỊNH LINTER TỰ ĐỘNG: {file_path.name}")
    print(f"Nguồn quy tắc: anti-ai-guide.md ({len(guide_rules)} quy tắc động được nạp)")
    print("=" * 80)

    for line_no, reason, note in warnings:
        print(f"⚠️ [WARNING] Dòng {line_no}: {reason} ➔ {note}")
    if not errors:
        status = "PASSED WITH WARNINGS" if warnings else "SUCCESS"
        print(f"✅ [{status}] 0 lỗi cơ học trong {file_path.name}.")
        print_qa_summary_checklist(
            file_path, preflight_ok, title_ok,
            chapter_profile=chapter_profile, active_guidelines=active_guidelines,
            with_profile=with_profile,
        )
        print("=" * 80)
        return True
    else:
        print(f"❌ [FAILED] Phát hiện {len(errors)} vi phạm quy chuẩn! AI bắt buộc phải sửa trước khi xuất file:\n")
        for line_no, text, reason, suggestion in errors:
            snippet = text if len(text) <= 65 else text[:62] + "..."
            print(f"  • Dòng {line_no:4d}: {reason}")
            print(f"    Trích đoạn : \"{snippet}\"")
            print(f"    💡 Gợi ý sửa: {suggestion}\n")
        print_qa_summary_checklist(
            file_path, preflight_ok, title_ok,
            chapter_profile=chapter_profile, active_guidelines=active_guidelines,
            with_profile=with_profile,
        )
        print("=" * 80)
        return False


LENGTH_CEILING_THRESHOLD = 0.88
LENGTH_CEILING_MIN_JP_CHARS = 20
LENGTH_FLOOR_THRESHOLD = 0.42
LENGTH_FLOOR_MIN_JP_CHARS = 35


def compute_length_ceiling(jp_text: str, vi_text: str, is_title: bool = False):
    """Tính số ký tự JP (không khoảng trắng), số từ VI và tỷ lệ Length Ceiling."""
    jp_clean = re.sub(r"^\d+[\s\u3000]+", "", jp_text.strip()) if is_title else jp_text.strip()
    vi_clean = re.sub(r"^#\s*Chương\s+\d+:\s*", "", vi_text.strip()) if is_title else vi_text.strip()
    jp_chars = len(re.sub(r'\s+', '', jp_clean))
    vi_words = len(vi_clean.split())
    ratio = (vi_words / jp_chars) if jp_chars > 0 else 0.0
    return jp_chars, vi_words, ratio


def _find_aligned_for_audit(audit_path: Path, workspace_root: Path, data: dict) -> Path | None:
    """Tìm file .aligned.json cùng chương để kiểm tra Length Ceiling cho đề xuất audit."""
    chapter = str(data.get("chapter", "")).strip()
    candidates = []
    if chapter:
        candidates.append(audit_path.parent / f"{chapter}.aligned.json")
        candidates.append(workspace_root / ".agents" / "resources" / f"{chapter}.aligned.json")
    stem = audit_path.name.replace(".audit.example.json", "").replace(".audit.json", "")
    if stem:
        candidates.append(audit_path.parent / f"{stem}.aligned.json")
        candidates.append(workspace_root / ".agents" / "resources" / f"{stem}.aligned.json")
    for cand in candidates:
        if cand.exists():
            return cand
    return None


def _match_jp_for_proposal(curr: str, prop: str, scenes: list[dict]):
    """Tìm đoạn JP tương ứng với current_text trong scenes để đo Length Ceiling."""
    curr_s = curr.strip()
    if not curr_s:
        return None
    for scene in scenes:
        b_id = scene.get("block_id", 0)
        jp_text = scene.get("jp_text", "").strip()
        vi_text = scene.get("vi_text", "").strip()
        jp_paras = [p.strip() for p in jp_text.split("\n\n") if p.strip()]
        vi_paras = [p.strip() for p in vi_text.split("\n\n") if p.strip()]
        if len(jp_paras) == len(vi_paras):
            for p_idx, (jp_p, vi_p) in enumerate(zip(jp_paras, vi_paras), start=1):
                if curr_s == vi_p or curr_s in vi_p:
                    edited_vi = prop.strip() if curr_s == vi_p else vi_p.replace(curr_s, prop.strip(), 1)
                    return b_id, p_idx, jp_p, edited_vi
        if curr_s in vi_text:
            edited_vi = vi_text.replace(curr_s, prop.strip(), 1)
            return b_id, None, jp_text, edited_vi
    return None


def lint_audit_file(audit_path: Path, workspace_root: Path):
    """
    Kiểm định tự động file audit JSON của Biên tập viên:
    1. Quét từ cấm trên proposed_text.
    2. Cảnh báo Phép Trừ (proposed_text > current_text) và Length Ceiling (> 0.88) khi đối chiếu được .aligned.json.
    """
    if not audit_path.exists():
        print(f"[ERROR] File audit không tồn tại: {audit_path}")
        return False

    guide_path = workspace_root / ".agents" / "references" / "anti-ai-guide.md"
    context_rules = {}
    guide_rules = load_rules_from_guide(guide_path, context_rules)
    if not guide_rules:
        print("❌ [FAILED] Không nạp được danh sách từ cấm.")
        return False

    try:
        data = json.loads(audit_path.read_text(encoding="utf-8-sig"))
    except Exception as e:
        print(f"[ERROR] Không thể đọc JSON từ {audit_path}: {e}")
        return False

    if not isinstance(data, dict):
        print("❌ [FAILED] Audit phải là một đối tượng JSON.")
        return False
    chapter = data.get("chapter")
    proposals = data.get("proposals")
    legacy = (
        "agent" not in data and isinstance(chapter, str) and chapter.isdecimal()
        and type(data.get("total_proposals")) is int
        and isinstance(proposals, list) and data["total_proposals"] == len(proposals)
    )
    valid_agent = data.get("agent") == "novel-editor" and type(chapter) is int and chapter > 0
    filename_chapter = re.match(r"^(\d+)\.audit(?:\.|$)", audit_path.name)
    if (
        not (valid_agent or legacy) or not isinstance(proposals, list)
        or not isinstance(data.get("summary"), str) or not data["summary"].strip()
        or (filename_chapter and int(filename_chapter[1]) != int(chapter))
    ):
        print("❌ [FAILED] Audit cần agent, chapter, summary và danh sách proposals (có thể rỗng).")
        return False

    valid_severities = ("high", "medium", "low")
    severity_counts = {lvl: 0 for lvl in valid_severities}
    has_severity_count = 0
    ids = set()
    line_key, current_key = ("line", "original_text") if legacy else ("line_approx", "current_text")
    for index, proposal in enumerate(proposals, start=1):
        if (
            not isinstance(proposal, dict)
            or type(proposal.get("id")) is not int or proposal["id"] < 1 or proposal["id"] in ids
            or type(proposal.get(line_key)) is not int or proposal[line_key] < 1
            or any(not isinstance(proposal.get(field), str) or not proposal[field].strip()
                   for field in (current_key, "reason", "reference"))
            or not isinstance(proposal.get("proposed_text"), str)
        ):
            print(f"❌ [FAILED] Đề xuất #{index} thiếu hoặc sai trường theo schema audit.")
            return False
        if "severity" in proposal:
            sev = proposal["severity"]
            if not isinstance(sev, str) or sev not in valid_severities:
                print(
                    f"❌ [FAILED] Đề xuất #{proposal['id']} có giá trị severity không hợp lệ: {sev!r} "
                    f"(chỉ nhận: {', '.join(valid_severities)})."
                )
                return False
            severity_counts[sev] += 1
            has_severity_count += 1
        ids.add(proposal["id"])
    if proposals and 0 < has_severity_count < len(proposals):
        print(
            f"❌ [FAILED] Trường 'severity' điền không đồng nhất giữa các đề xuất "
            f"({has_severity_count}/{len(proposals)} đề xuất có severity). Cần điền đủ cho mọi đề xuất."
        )
        return False
    errors = []
    warnings = []

    aligned_scenes = []
    aligned_path = _find_aligned_for_audit(audit_path, workspace_root, data)
    digest = data.get("aligned_sha256")
    if "aligned_sha256" in data and (
        not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest) or not aligned_path
    ):
        print("❌ [FAILED] Không xác minh được aligned_sha256 của audit.")
        return False
    if aligned_path:
        try:
            aligned_bytes = aligned_path.read_bytes()
            if digest is not None and hashlib.sha256(aligned_bytes).hexdigest() != digest:
                print("❌ [FAILED] Audit thuộc file căn chỉnh khác. Cần audit lại.")
                return False
            al_data = json.loads(aligned_bytes)
            aligned_scenes = al_data if isinstance(al_data, list) else al_data.get("scenes", [])
            if not isinstance(aligned_scenes, list) or not all(isinstance(item, dict) for item in aligned_scenes):
                raise ValueError("Scene Blocks sai định dạng.")
            if digest is not None and not aligned_scenes:
                raise ValueError("Thiếu Scene Blocks.")
        except (OSError, ValueError, AttributeError) as error:
            aligned_scenes = []
            if digest is not None:
                print(f"❌ [FAILED] Không đọc được file căn chỉnh của audit: {error}")
                return False

    for prop in proposals:
        prop_id = prop.get("id", "?")
        line_approx = prop[line_key]
        current_text = prop.get("current_text", "") or prop.get("original_text", "")
        proposed_text = prop.get("proposed_text", "")
        if not proposed_text:
            continue

        # 1. Quét từ cấm trong proposed_text
        for sub_line in proposed_text.splitlines():
            context_warnings = []
            for reason, fix in check_text_violations(sub_line, guide_rules, context_warnings, context_rules):
                errors.append((prop_id, line_approx, sub_line, reason, fix))
            for reason, note in context_warnings:
                warnings.append((prop_id, line_approx, reason, note))

        # 2. Kiểm tra Độ dài & Đủ Nghĩa (Phép Trừ cho Trụ cột 2, 3, 5; chênh nhẹ cho Trụ cột 4; miễn cho Trụ cột 1)
        curr_s = current_text.strip()
        prop_s = proposed_text.strip()
        ref_lower = str(prop.get("reference", "")).lower()
        is_pillar_1_fix = any(k in ref_lower for k in ("trụ cột 1", "sai nghĩa", "gọt quá đà", "nén chữ"))
        is_pillar_4_fix = "trụ cột 4" in ref_lower
        if curr_s and len(prop_s) > len(curr_s) and not is_pillar_1_fix:
            delta = len(prop_s) - len(curr_s)
            pct = delta / len(curr_s)
            if is_pillar_4_fix:
                if delta > 15 and pct > 0.15:
                    warnings.append((
                        prop_id, line_approx,
                        f"Độ dài proposed_text ({len(prop_s)} ký tự, +{delta} / +{pct:.0%}) vượt biên chênh nhẹ của Trụ cột 4 (<= 15 ký tự hoặc <= 15%)",
                        "Trụ cột 4 ưu tiên gọn; chỉ cho phép chênh nhẹ khi đổi thuật ngữ chuyên ngành khô cứng hoặc chỉnh khẩu khí thoại mà không thêm từ bồi."
                    ))
            else:
                warnings.append((
                    prop_id, line_approx,
                    f"Độ dài proposed_text ({len(prop_s)} ký tự) > current_text ({len(curr_s)} ký tự)",
                    "Đề xuất Trụ cột 2, 3, 5 phải ngắn hơn hoặc bằng bản Việt hiện tại. Trụ cột 1 được dài hơn khi sửa nghĩa/cú pháp; Trụ cột 4 được chênh nhẹ (<= 15 ký tự hoặc <= 15%)."
                ))

        # 3. Kiểm tra Length Ceiling trên đoạn sau khi áp dụng proposed_text
        if aligned_scenes and curr_s:
            matched = _match_jp_for_proposal(curr_s, prop_s, aligned_scenes)
            if matched:
                b_id, p_idx, jp_seg, edited_vi = matched
                jp_chars, _, ratio = compute_length_ceiling(jp_seg, edited_vi, is_title=(b_id == 0))
                if jp_chars >= LENGTH_CEILING_MIN_JP_CHARS and ratio > LENGTH_CEILING_THRESHOLD:
                    loc = f"Block {b_id}" + (f" - Đoạn {p_idx}" if p_idx else "")
                    warnings.append((
                        prop_id, line_approx,
                        f"Length Ceiling sau đề xuất tại {loc} = {ratio:.2f} (vượt {LENGTH_CEILING_THRESHOLD:.2f})",
                        "Đối chiếu với bản Nhật để rà từ thừa hoặc phần giải nghĩa thêm. Giữ cách diễn đạt đã đủ nghĩa và tự nhiên."
                    ))

    print("=" * 80)
    print(f"BÁO CÁO KIỂM ĐỊNH AUDIT LINTER TỰ ĐỘNG: {audit_path.name}")
    al_note = f" | Đối chiếu trần dung lượng: {aligned_path.name}" if aligned_scenes else ""
    print(f"Tổng số đề xuất kiểm tra: {len(proposals)} | Nguồn quy tắc: anti-ai-guide.md ({len(guide_rules)} quy tắc){al_note}")
    if proposals:
        if has_severity_count == len(proposals):
            print(
                f"Phân tầng độ nặng: high={severity_counts['high']} | "
                f"medium={severity_counts['medium']} | low={severity_counts['low']}"
            )
        else:
            print("Phân tầng độ nặng: chưa gắn (tương thích định dạng cũ)")
    print("=" * 80)

    if errors:
        print(f"❌ [FAILED] Phát hiện {len(errors)} vi phạm từ cấm trong các đề xuất của BTV:\n")
        for p_id, line_no, text, reason, suggestion in errors:
            snippet = text if len(text) <= 65 else text[:62] + "..."
            print(f"  • Proposal #{p_id} (Dòng ~{line_no}): {reason}")
            print(f"    Đề xuất     : \"{snippet}\"")
            print(f"    💡 Gợi ý sửa : {suggestion}\n")

    if warnings:
        print(f"⚠️ [WARNING] Phát hiện {len(warnings)} cảnh báo về ngữ cảnh, độ dài hoặc tỷ lệ:\n")
        for p_id, line_no, reason, suggestion in warnings:
            print(f"  • Proposal #{p_id} (Dòng ~{line_no}): {reason}")
            print(f"    💡 Lưu ý    : {suggestion}\n")

    if not errors and not warnings:
        print(f"✅ [SUCCESS] 0 lỗi! Toàn bộ đề xuất trong {audit_path.name} hoàn toàn sạch 100% từ cấm và đạt chuẩn dung lượng!")
        print("=" * 80)
        return True
    elif not errors:
        print(f"✅ [PASSED WITH WARNINGS] Sạch 100% từ cấm. Vui lòng rà soát các cảnh báo ở trên.")
        print("=" * 80)
        return True
    else:
        print("=" * 80)
        return False


def lint_text_string(text: str, workspace_root: Path):
    """Kiểm tra nhanh một chuỗi văn bản đơn lẻ."""
    guide_path = workspace_root / ".agents" / "references" / "anti-ai-guide.md"
    context_rules = {}
    guide_rules = load_rules_from_guide(guide_path, context_rules)
    if not guide_rules:
        print("❌ [FAILED] Không nạp được danh sách từ cấm.")
        return False

    warnings = []
    violations = check_text_violations(text, guide_rules, warnings, context_rules)
    print("=" * 80)
    print(f"KIỂM TRA VĂN BẢN TRỰC TIẾP")
    print(f"Đoạn kiểm tra: \"{text}\"")
    print("=" * 80)
    for reason, note in warnings:
        print(f"⚠️ [WARNING] {reason} ➔ {note}")
    if not violations:
        status = "PASSED WITH WARNINGS" if warnings else "CLEAN"
        print(f"✅ [{status}] 0 lỗi cơ học.")
        return True
    else:
        print(f"❌ Phát hiện {len(violations)} vi phạm:")
        for reason, fix in violations:
            print(f"  • {reason} ➔ Gợi ý: {fix}")
        return False


def aligned_paragraph_lines(scene, count):
    start, end = scene["vi_start_line"], scene["vi_end_line"]
    if "vi_paragraph_start_lines" in scene:
        lines = scene["vi_paragraph_start_lines"]
        if (
            isinstance(lines, list) and len(lines) == count
            and all(type(line) is int and start <= line <= end for line in lines)
            and lines and lines[0] == start and sorted(set(lines)) == lines
        ):
            return lines
        raise ValueError("Sai vị trí dòng bắt đầu các đoạn Việt.")
    if count == 1:
        return [start]
    # Bản căn chỉnh cũ chỉ lưu phạm vi cả block. Độ dài tối thiểu xác định chính xác từng dòng.
    if end - start == 2 * (count - 1):
        return list(range(start, end + 1, 2))
    return [start] + [None] * (count - 1)


CONTEXT_JP_SIGNAL_RULES = {
    "vốn": (
        ("元々", "そもそも", "本来", "元来", "元が", "もとから", "もともと"),
        "JP chưa thấy từ gốc '元々/そもそも/本来' — rà kỹ nguy cơ chêm thừa",
    ),
    "vốn đã": (
        ("元々", "そもそも", "本来", "元来", "元が", "もとから", "もともと"),
        "JP chưa thấy từ gốc '元々/そもそも/本来' — rà kỹ nguy cơ chêm thừa",
    ),
    "lắm": (
        ("とても", "すごく", "すごい", "凄", "かなり", "よっぽど", "よほど", "よく", "大変", "非常に", "本当に", "めっちゃ", "めちゃくちゃ", "すぎ", "過ぎ", "だなあ", "だなぁ", "なあ", "なぁ", "ばかり", "あんまり", "あまり"),
        "JP chưa thấy từ chỉ mức độ/cảm thán rõ — rà kỹ nguy cơ tự đệm",
    ),
    "cứ ai": (
        ("誰でも", "いつも", "決まって"),
        "JP chưa thấy sắc thái nhấn mạnh lặp lại — rà xem có nên đổi sang 'bất kỳ ai'",
    ),
}
NGAY_JP_SIGNALS = ("すぐ", "直ちに", "即座", "即", "早速", "瞬時", "たちまち", "一瞬", "途端")
SACH_JP_SIGNALS = ("綺麗さっぱり", "さっぱり", "すっぱり", "完全", "全て", "丸ごと", "消え去", "切り", "切っ", "尽く")
NOI_JP_SIGNALS = ("できない", "られない", "及ばない", "無理", "耐えられ")


def _context_group_key(matched_term: str) -> str:
    if matched_term in ("vốn", "vốn đã"):
        return "'vốn' / 'vốn đã'"
    if matched_term in ("cứ", "cứ ai"):
        return "'cứ' / 'cứ ai'"
    if matched_term == "chẳng" or matched_term.startswith("chẳng "):
        return "'chẳng'"
    if matched_term.endswith(" ngay"):
        return "Cấu trúc '... ngay'"
    if matched_term.endswith(" sạch"):
        return "Cấu trúc '... sạch'"
    if matched_term.endswith(" nổi"):
        return "Cấu trúc '... nổi'"
    if matched_term.endswith(" trọn"):
        return "Cấu trúc '... trọn'"
    if matched_term == ";":
        return "Dấu chấm phẩy ';'"
    return f"'{matched_term}'"


def _context_jp_hint(matched_term: str, jp_p: str, vi_p: str) -> str:
    mode_tag = "Thoại" if (jp_p.startswith("「") or vi_p.startswith('"')) else "Trần thuật"
    if not jp_p:
        return f"[{mode_tag}]"
    if matched_term in CONTEXT_JP_SIGNAL_RULES:
        signals, miss_note = CONTEXT_JP_SIGNAL_RULES[matched_term]
        hits = [sig for sig in signals if sig in jp_p]
        if hits:
            return f"[{mode_tag} | JP có: {', '.join(hits[:3])}]"
        return f"[{mode_tag} | {miss_note}]"
    if matched_term.endswith(" ngay"):
        hits = [sig for sig in NGAY_JP_SIGNALS if sig in jp_p]
        if hits:
            return f"[{mode_tag} | JP có: {', '.join(hits[:3])} — rà độ tự nhiên]"
        return f"[{mode_tag} | JP chưa thấy 'すぐ/直ちに/即座' — rà kỹ nguy cơ tự thêm 'ngay']"
    if matched_term.endswith(" sạch"):
        hits = [sig for sig in SACH_JP_SIGNALS if sig in jp_p]
        if hits:
            return f"[{mode_tag} | JP có: {', '.join(hits[:3])} — cân nhắc thay 'hoàn toàn ...']"
        return f"[{mode_tag} | rà cấu trúc '... sạch' — cân nhắc thay 'hoàn toàn ...']"
    if matched_term.endswith(" nổi"):
        hits = [sig for sig in NOI_JP_SIGNALS if sig in jp_p]
        if hits:
            return f"[{mode_tag} | JP có: {', '.join(hits[:3])} — cân nhắc thay 'không thể ...']"
        return f"[{mode_tag} | rà cấu trúc '... nổi' — cân nhắc thay 'không thể ...']"
    if matched_term.endswith(" trọn"):
        return f"[{mode_tag} | rà cấu trúc '... trọn' — dịch thoát ý tự nhiên đúng tầng từ vựng theo ngữ cảnh]"
    if matched_term == ";":
        return f"[{mode_tag} | JP không có ';' — đổi sang ',' hoặc '.']"
    return f"[{mode_tag}]"


def lint_aligned_file(aligned_path: Path, workspace_root: Path, show_nuances: bool = True):
    """
    Kiểm định tự động toàn diện file aligned Scene Blocks song ngữ:
    1. Quét sạch từ cấm trong toàn bộ các câu vi_text.
    2. Rà ngoặc thoại và tỷ lệ dung lượng khi số đoạn JP–VI khớp ở từng block.
    """
    if not aligned_path.exists():
        print(f"[ERROR] File aligned không tồn tại: {aligned_path}")
        return False

    guide_path = workspace_root / ".agents" / "references" / "anti-ai-guide.md"
    context_rules = {}
    guide_rules = load_rules_from_guide(guide_path, context_rules)
    if not guide_rules:
        print("❌ [FAILED] Không nạp được danh sách từ cấm.")
        return False

    try:
        data = json.loads(aligned_path.read_text(encoding="utf-8-sig"))
    except Exception as e:
        print(f"[ERROR] Không thể đọc JSON từ {aligned_path}: {e}")
        return False

    scenes = data.get("scenes") if isinstance(data, dict) else data
    if not isinstance(scenes, list) or not scenes:
        print("❌ [FAILED] File căn chỉnh phải có danh sách Scene Block.")
        return False
    nuances = data.get("style_nuances", []) if isinstance(data, dict) else []
    if not isinstance(nuances, list) or any(not isinstance(item, dict) for item in nuances):
        print("❌ [FAILED] 'style_nuances' phải là danh sách đối tượng.")
        return False

    previous_id = -1
    previous_line = 0
    for index, scene in enumerate(scenes, start=1):
        if (
            not isinstance(scene, dict)
            or any(type(scene.get(field)) is not int for field in ("block_id", "vi_start_line", "vi_end_line"))
            or any(not isinstance(scene.get(field), str) or not scene[field].strip() for field in ("jp_text", "vi_text"))
            or scene["block_id"] <= previous_id or scene["vi_start_line"] <= previous_line
            or scene["vi_end_line"] < scene["vi_start_line"]
        ):
            print(f"❌ [FAILED] Scene Block #{index} thiếu nội dung hoặc sai chỉ mục.")
            return False
        previous_id = scene["block_id"]
        previous_line = scene["vi_end_line"]
    if previous_id < 1:
        print("❌ [FAILED] File căn chỉnh chỉ có tiêu đề, thiếu thân bài.")
        return False

    errors = []
    priority_warnings = []
    context_groups = {}
    paragraph_pairs = [
        ([p.strip() for p in scene["jp_text"].split("\n\n") if p.strip()],
         [p.strip() for p in scene["vi_text"].split("\n\n") if p.strip()])
        for scene in scenes
    ]
    mismatched_blocks = [
        (scene["block_id"], len(jp), len(vi))
        for scene, (jp, vi) in zip(scenes, paragraph_pairs)
        if scene["block_id"] != 0 and len(jp) != len(vi)
    ]
    if mismatched_blocks:
        jp_total = sum(len(jp) for scene, (jp, _) in zip(scenes, paragraph_pairs) if scene["block_id"] != 0)
        vi_total = sum(len(vi) for scene, (_, vi) in zip(scenes, paragraph_pairs) if scene["block_id"] != 0)
        locations = ", ".join(f"Block {b_id} (JP {jp}, VI {vi})" for b_id, jp, vi in mismatched_blocks)
        first_block = mismatched_blocks[0][0]
        priority_warnings.append((
            "Căn chỉnh", "", "",
            f"Lệch số đoạn theo block. Toàn chương: JP {jp_total}, VI {vi_total}. {locations}.",
            f"Tạm dừng rà tỷ lệ và ngoặc thoại theo cặp. "
            f"Dùng `aligner.py --peek <số_chương> --block {first_block}` để soi vị trí lệch đầu tiên."
        ))

    in_dialogue_para = False
    for scene, (jp_paras, vi_paras) in zip(scenes, paragraph_pairs):
        b_id = scene["block_id"]
        vi_text = scene["vi_text"].strip()
        jp_text = scene["jp_text"].strip()
        try:
            vi_lines = aligned_paragraph_lines(scene, len(vi_paras))
        except ValueError as error:
            print(f"❌ [FAILED] Block {b_id}: {error}")
            return False

        paired = b_id == 0 or not mismatched_blocks
        for index, (vi_p, vi_line) in enumerate(zip(vi_paras, vi_lines)):
            label = f"Block {b_id:2d} - Đoạn {index + 1}"
            if vi_line is not None:
                label += f" (bắt đầu dòng VI {vi_line})"
            jp_p = jp_paras[index] if paired and index < len(jp_paras) else ""
            context_warnings = []
            for reason, fix in check_text_violations(
                vi_p,
                guide_rules,
                context_warnings,
                context_rules,
                in_dialogue=(in_dialogue_para if b_id != 0 else False),
            ):
                errors.append((label, vi_p, reason, fix))
            if b_id != 0 and vi_p.count('"') % 2 == 1:
                in_dialogue_para = not in_dialogue_para
            for reason, note in context_warnings:
                m_term = re.search(r"'([^']+)'$", reason)
                matched_term = m_term.group(1) if m_term else reason
                if matched_term == ";" and (";" in jp_p or "；" in jp_p):
                    continue
                g_key = _context_group_key(matched_term)
                hint = _context_jp_hint(matched_term, jp_p, vi_p)
                group = context_groups.setdefault(g_key, {"criterion": note, "items": []})
                group["items"].append((label, matched_term, hint, jp_p, vi_p))
            if (
                b_id != 0 and jp_p.startswith("「") and jp_p.endswith("」")
                and jp_p.count("「") == jp_p.count("」") == 1
                and not (vi_p.startswith('"') and vi_p.endswith('"'))
            ):
                priority_warnings.append((
                    label, jp_p, vi_p, "Lượt thoại JP cần rà ngoặc kép ở đoạn Việt",
                    'Nếu đoạn Việt là lượt thoại tương ứng, đặt cả lượt trong dấu ngoặc kép "".'
                ))

        if b_id == 0 or mismatched_blocks:
            continue

        jp_chars, _, ratio = compute_length_ceiling(jp_text, vi_text)
        if jp_chars >= LENGTH_CEILING_MIN_JP_CHARS and round(ratio, 2) > LENGTH_CEILING_THRESHOLD:
            priority_warnings.append((
                f"Block {b_id:2d}", jp_text, vi_text,
                f"Tỷ lệ từ VI / ký tự JP = {ratio:.2f} (vượt trần tham chiếu {LENGTH_CEILING_THRESHOLD:.2f})",
                "Đối chiếu với bản Nhật để rà từ bồi hoặc phần giải nghĩa thêm. Giữ cách diễn đạt đã đủ nghĩa và tự nhiên."
            ))
        elif jp_chars >= LENGTH_FLOOR_MIN_JP_CHARS and round(ratio, 2) < LENGTH_FLOOR_THRESHOLD:
            priority_warnings.append((
                f"Block {b_id:2d}", jp_text, vi_text,
                f"Tỷ lệ từ VI / ký tự JP = {ratio:.2f} (dưới sàn tham chiếu {LENGTH_FLOOR_THRESHOLD:.2f})",
                "Cờ rà soát gọt quá đà: kiểm tra xem có bị nén cụt, lược sót sắc thái từ gốc hoặc thiếu từ nối ngữ pháp gây tối nghĩa không (giữ nguyên nếu câu đã đủ nghĩa và tự nhiên)."
            ))

        # Đo chi tiết từng cặp đoạn khi trong block khớp 1:1 số đoạn (tránh lọt lưới do trung bình cộng cả block)
        if len(vi_paras) > 1:
            for p_idx, (jp_p, vi_p) in enumerate(zip(jp_paras, vi_paras), start=1):
                p_jp_chars, _, p_ratio = compute_length_ceiling(jp_p, vi_p)
                if p_jp_chars >= LENGTH_CEILING_MIN_JP_CHARS and round(p_ratio, 2) > LENGTH_CEILING_THRESHOLD:
                    priority_warnings.append((
                        f"Block {b_id:2d} - Đoạn {p_idx}", jp_p, vi_p,
                        f"Tỷ lệ đoạn VI / ký tự JP = {p_ratio:.2f} (vượt trần tham chiếu {LENGTH_CEILING_THRESHOLD:.2f})",
                        "Đoạn này dài hơn trần tham chiếu so với câu JP tương ứng; rà soát từ bồi hoặc giải nghĩa ngầm."
                    ))
                elif p_jp_chars >= LENGTH_FLOOR_MIN_JP_CHARS and round(p_ratio, 2) < LENGTH_FLOOR_THRESHOLD:
                    priority_warnings.append((
                        f"Block {b_id:2d} - Đoạn {p_idx}", jp_p, vi_p,
                        f"Tỷ lệ đoạn VI / ký tự JP = {p_ratio:.2f} (dưới sàn tham chiếu {LENGTH_FLOOR_THRESHOLD:.2f})",
                        "Đoạn này rất ngắn so với câu JP tương ứng; rà soát nguy cơ gọt quá đà, nén chữ gãy nghĩa hoặc thiếu từ nối ngữ pháp."
                    ))

    print("=" * 80)
    print(f"BÁO CÁO KIỂM ĐỊNH SONG NGỮ ALIGNED LINTER (Radar Chỉ Điểm): {aligned_path.name}")
    print(f"Tổng số Scene Blocks: {len(scenes)} | Nguồn quy tắc: anti-ai-guide.md ({len(guide_rules)} quy tắc động)")
    print("=" * 80)

    if nuances:
        if not show_nuances or ".literal." in aligned_path.name.lower():
            reason_tag = "--no-nuances" if not show_nuances else "đã nạp ở Pha 1"
            titles = ", ".join(n_item.get("title", "") for n_item in nuances if n_item.get("title"))
            print(f"⚡ Quy chuẩn văn phong đặc thù ({len(nuances)} mục, rút gọn — {reason_tag}): {titles}")
            print("-" * 80)
        else:
            print("⚡ LƯU Ý QUY CHUẨN VĂN PHONG ĐẶC THÙ CỦA CHƯƠNG (Subagent & Main Agent bắt buộc tuân thủ):")
            for n_item in nuances:
                print(f"  • {n_item.get('title', '')}:")
                for r_line in n_item.get('rules', []):
                    print(f"    - {r_line}")
            print("-" * 80)

    if errors:
        print(f"❌ [FAILED] Phát hiện {len(errors)} vi phạm từ cấm / dấu câu bắt buộc phải sửa:\n")
        for s_label, text, reason, suggestion in errors:
            snippet = text if len(text) <= 65 else text[:62] + "..."
            print(f"  • {s_label}: {reason}")
            print(f"    Trích đoạn : \"{snippet}\"")
            print(f"    💡 Gợi ý sửa: {suggestion}\n")

    if priority_warnings:
        print(f"⚠️ [WARNING - ƯU TIÊN] Phát hiện {len(priority_warnings)} cảnh báo cấu trúc, ngoặc thoại hoặc dung lượng:\n")
        for s_label, jp, vi, reason, suggestion in priority_warnings:
            if " - Đoạn " not in s_label:
                jp = jp if len(jp) <= 50 else jp[:47] + "..."
                vi = vi if len(vi) <= 65 else vi[:62] + "..."
            print(f"  • {s_label}: {reason}")
            if jp:
                print(f"    Gốc JP     : \"{jp}\"")
            if vi:
                print(f"    Dịch VI    : \"{vi}\"")
            print(f"    💡 Lưu ý   : {suggestion}\n")

    if context_groups:
        total_ctx = sum(len(g["items"]) for g in context_groups.values())
        print(f"🔎 [RÀ NGỮ CẢNH] Phát hiện {total_ctx} vị trí cần rà ({len(context_groups)} nhóm — bao gồm cả lời thoại & trần thuật):\n")
        for g_key, g_data in context_groups.items():
            items = g_data["items"]
            print(f"  ▸ Nhóm {g_key} ({len(items)} vị trí)")
            print(f"    💡 Tiêu chí: {g_data['criterion']}")
            for label, matched_term, hint, jp_p, vi_p in items:
                term_note = f" | khớp '{matched_term}'" if g_key in ("Cấu trúc '... ngay'", "Cấu trúc '... sạch'", "Cấu trúc '... nổi'", "Cấu trúc '... trọn'") else ""
                print(f"    - {label}{term_note} {hint}")
                if jp_p:
                    print(f"      Gốc JP  : \"{jp_p}\"")
                if vi_p:
                    print(f"      Dịch VI : \"{vi_p}\"")
            print()

    has_any_warning = bool(priority_warnings or context_groups)
    if not errors and not has_any_warning:
        print("✅ [SUCCESS] 0 lỗi cơ học, 0 cảnh báo song ngữ.")
        print("=" * 80)
        return True
    elif not errors:
        print("✅ [PASSED WITH WARNINGS] 0 lỗi cơ học. Rà các cảnh báo ở trên.")
        print("=" * 80)
        return True
    else:
        print("=" * 80)
        return False


def lint_preflight_file(preflight_path: Path, workspace_root: Path):
    """
    Kiểm định tự động tất cả các câu tiếng Việt đã khóa trong file preflight JSON
    (`locked_vietnamese` trong `locked_sentences`).
    """
    if not preflight_path.exists():
        print(f"❌ [ERROR] File preflight không tồn tại: {preflight_path}")
        return False

    guide_path = workspace_root / ".agents" / "references" / "anti-ai-guide.md"
    context_rules = {}
    guide_rules = load_rules_from_guide(guide_path, context_rules)
    if not guide_rules:
        print("❌ [FAILED] Không nạp được danh sách từ cấm.")
        return False

    try:
        data = json.loads(preflight_path.read_text(encoding="utf-8-sig"))
    except Exception as e:
        print(f"❌ [ERROR] Không thể đọc JSON từ {preflight_path}: {e}")
        return False

    if not isinstance(data, dict):
        print("❌ [FAILED] Tiền kiểm phải là một đối tượng JSON.")
        return False

    chapter = data.get("chapter", "?")
    errors = []
    total_checked = 0
    for label, key, field in (
        ("Câu khóa", "locked_sentences", "locked_vietnamese"),
    ):
        entries = data.get(key)
        if not isinstance(entries, list) or not all(isinstance(entry, dict) for entry in entries):
            errors.append(f"{label}: cần danh sách đối tượng.")
            continue
        for idx, entry in enumerate(entries, start=1):
            text = str(entry.get(field, "")).strip()
            if not text:
                continue
            total_checked += 1
            context_warnings = []
            for reason, fix in check_text_violations(text, guide_rules, context_warnings, context_rules):
                errors.append(f"{label} #{idx} ({field}): {reason} ➔ {fix}")
            for reason, note in context_warnings:
                print(f"⚠️ [WARNING] {label} #{idx} ({field}): {reason} ➔ {note}")

    print("=" * 80)
    print(f"BÁO CÁO KIỂM ĐỊNH LINTER TIỀN KIỂM (PRE-FLIGHT): {preflight_path.name}")
    print(f"Chương: {chapter} | Tổng số câu/cụm từ tiếng Việt đã quét: {total_checked}")
    print("=" * 80)

    if errors:
        print(f"❌ [FAILED] Phát hiện {len(errors)} vi phạm từ cấm trong các câu khóa:\n")
        for err in errors:
            print(f"  • {err}")
        print("\n💡 Hãy sửa các câu khóa trong preflight.json trước khi bước vào Pha 2!")
        print("=" * 80)
        return False
    else:
        print("✅ [SUCCESS] 0 lỗi! Toàn bộ các câu khóa và phương án dịch trong preflight hoàn toàn sạch từ cấm!")
        print("=" * 80)
        return True


def lint_file_lines(file_path: Path, workspace_root: Path):
    """
    Kiểm tra nhanh danh sách các câu văn trong một file text (mỗi dòng một câu).
    Giúp kiểm tra hàng loạt câu mà không lo lỗi escape ký tự shell trên PowerShell.
    """
    if not file_path.exists():
        print(f"❌ [ERROR] File không tồn tại: {file_path}")
        return False

    guide_path = workspace_root / ".agents" / "references" / "anti-ai-guide.md"
    context_rules = {}
    guide_rules = load_rules_from_guide(guide_path, context_rules)
    if not guide_rules:
        print("❌ [FAILED] Không nạp được danh sách từ cấm.")
        return False

    lines = [line.strip() for line in file_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    errors = []

    print("=" * 80)
    print(f"BÁO CÁO KIỂM ĐỊNH DANH SÁCH CÂU VĂN: {file_path.name}")
    print(f"Tổng số dòng/câu kiểm tra: {len(lines)}")
    print("=" * 80)

    for idx, line in enumerate(lines, start=1):
        context_warnings = []
        for reason, fix in check_text_violations(line, guide_rules, context_warnings, context_rules):
            errors.append(f'Dòng {idx} ("{line}"): {reason} ➔ {fix}')
        for reason, note in context_warnings:
            print(f"⚠️ [WARNING] Dòng {idx}: {reason} ➔ {note}")

    if errors:
        print(f"❌ [FAILED] Phát hiện {len(errors)} vi phạm:\n")
        for err in errors:
            print(f"  • {err}")
        print("=" * 80)
        return False
    else:
        print("✅ [SUCCESS] 0 lỗi! Toàn bộ các dòng trong file hoàn toàn sạch từ cấm!")
        print("=" * 80)
        return True


def lint_system_self_check(workspace_root: Path) -> bool:
    """Kiểm định tính nhất quán, hợp đồng parser và ranh giới Black-Box của toàn bộ hệ thống hướng dẫn."""
    script_dir = str(Path(__file__).resolve().parent)
    if script_dir not in sys.path:
        sys.path.insert(0, script_dir)
    import entity_recorder
    import style_extractor
    import trap_scanner

    agents_dir = workspace_root / ".agents"
    ref_dir = agents_dir / "references"
    errors = []

    # 1. Kiểm tra anti-ai-guide.md: nạp quy tắc, 0 trùng lặp từ cấm, 0 Cột 3 tự vi phạm
    guide_path = ref_dir / "anti-ai-guide.md"
    context_rules = {}
    guide_rules = load_rules_from_guide(guide_path, context_rules)
    traps = trap_scanner.load_traps_knowledge_base(guide_path)
    if not guide_rules or not traps:
        errors.append("Không nạp được quy tắc hoặc bẫy từ anti-ai-guide.md.")

    phrase_locs: dict[str, list[int]] = {}
    for ln, line in enumerate(guide_path.read_text(encoding="utf-8").splitlines(), start=1):
        s = line.strip()
        if not s.startswith("|") or s.startswith("|---") or any(h in s for h in ("Từ gốc", "Lối dịch AI")):
            continue
        cols = [c.strip() for c in s.split("|")[1:-1]]
        if len(cols) >= 3:
            for match in re.findall(r"\*([^*]+)\*", cols[1]):
                for part in re.split(r"[,/]", match):
                    cleaned = clean_phrase(part).lower()
                    if len(cleaned) >= 2:
                        phrase_locs.setdefault(cleaned, []).append(ln)
    for phrase, line_nos in sorted(phrase_locs.items()):
        if len(line_nos) > 1:
            errors.append(f"anti-ai-guide.md trùng từ cấm '{phrase}' tại các dòng: {line_nos}")

    for idx, trap in enumerate(traps, start=1):
        viols = check_text_violations(trap["mandatory_vi"], guide_rules, [], context_rules)
        if viols:
            errors.append(f"anti-ai-guide.md dòng bẫy #{idx} ({trap['raw_jp']}): Cột 3 tự vi phạm {[v[0] for v in viols]}")

    # 2. Kiểm tra expression-guide.md: mã X.Y và ví dụ VI sạch Linter
    eg_path = ref_dir / "expression-guide.md"
    eg_sections = style_extractor.load_expression_sections()
    eg_items = style_extractor.expression_items(eg_sections)
    tech_codes = [k for k in eg_items if "." in k]
    if not tech_codes or not {1, 2, 3}.issubset(eg_sections):
        errors.append("expression-guide.md thiếu nhóm 1..3 hoặc mã kỹ thuật X.Y.")
    for ln, line in enumerate(eg_path.read_text(encoding="utf-8").splitlines(), start=1):
        if "- VI:" in line or "> - VI:" in line:
            rec = line.split("*(Tránh:")[0]
            ctx_w = []
            viols = check_text_violations(rec, guide_rules, ctx_w, context_rules)
            if viols or ctx_w:
                errors.append(f"expression-guide.md dòng {ln} ví dụ VI dính Linter: hard={viols}, warn={ctx_w}")

    # 3. Kiểm tra style-guide.md: đủ 10 mục 1..10
    sg_path = ref_dir / "style-guide.md"
    sg_sections = style_extractor.parse_style_sections(sg_path.read_text(encoding="utf-8"), sg_path.name)
    if sorted(sg_sections.keys()) != list(range(1, 11)):
        errors.append(f"style-guide.md sai cấu trúc mục 1..10 (hiện có: {sorted(sg_sections.keys())})")

    # 4. Kiểm tra relationships.md, characters.md và glossary.md
    rels_path = ref_dir / "relationships.md"
    for ln, line in enumerate(rels_path.read_text(encoding="utf-8").splitlines(), start=1):
        if line.startswith("|") and not line.startswith("|---") and "Người nói" not in line:
            cols = [c.strip() for c in line.split("|")[1:-1]]
            if len(cols) >= 4:
                if "/" in cols[2] or "/" in cols[3]:
                    errors.append(f"relationships.md dòng {ln} chứa '/' ở cột đại từ: {cols[:4]}")
                hard_hits = [v[0] for v in check_text_violations(f"{cols[2]} {cols[3]}", guide_rules, [], context_rules) if "Từ cấm" in v[0]]
                if hard_hits:
                    errors.append(f"relationships.md dòng {ln} đại từ vi phạm Linter: {hard_hits}")

    char_vi = set()
    for line in (ref_dir / "characters.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("|") and not line.startswith("|---") and "Tên gốc" not in line:
            cols = [c.strip() for c in line.split("|")[1:-1]]
            if len(cols) >= 2:
                char_vi.add(cols[1].replace("*", "").strip().lower())

    gloss_text = (ref_dir / "glossary.md").read_text(encoding="utf-8")
    for cat_num, header in entity_recorder.GLOSSARY_CATEGORIES.items():
        if header not in gloss_text:
            errors.append(f"glossary.md thiếu phân mục {cat_num}: '{header}'")
    for ln, line in enumerate(gloss_text.splitlines(), start=1):
        if line.startswith("|") and not line.startswith("|---") and "Tên gốc" not in line:
            cols = [c.strip() for c in line.split("|")[1:-1]]
            if len(cols) >= 2 and cols[1].replace("*", "").strip().lower() in char_vi:
                errors.append(f"glossary.md dòng {ln} trùng tên nhân vật với characters.md: {cols[:2]}")

    # 5. Kiểm tra JSON schemas, Black-Box và tham chiếu cũ
    for rel_schema in (
        "skills/novel-translator/scripts/preflight-schema.json",
        "skills/novel-translator/resources/aligned-schema.json",
        "skills/novel-style-audit/scripts/report-schema.json",
    ):
        schema_path = agents_dir / rel_schema
        try:
            schema_obj = json.loads(schema_path.read_text(encoding="utf-8-sig"))
            if rel_schema.endswith("report-schema.json"):
                sev_enum = (
                    schema_obj.get("properties", {})
                    .get("proposals", {})
                    .get("items", {})
                    .get("properties", {})
                    .get("severity", {})
                    .get("enum")
                )
                if sev_enum != ["high", "medium", "low"]:
                    errors.append("report-schema.json thiếu hoặc sai enum severity ['high', 'medium', 'low'].")
        except (OSError, ValueError) as exc:
            errors.append(f"Schema JSON lỗi ({rel_schema}): {exc}")

    rubric_path = agents_dir / "skills" / "novel-style-audit" / "references" / "style-audit-rubric.md"
    rubric_text = rubric_path.read_text(encoding="utf-8")
    if "anti-ai-guide" in rubric_text or "style-guide" in rubric_text:
        errors.append("style-audit-rubric.md vi phạm Black-Box (nhắc tới anti-ai-guide hoặc style-guide).")

    stop_words = {"và", "của", "cho", "với", "trong", "khi", "các", "một", "theo", "hay", "hoặc", "từ", "để", "là", "về", "không"}

    def _title_tokens(text: str) -> set[str]:
        return {w for w in re.findall(r"[^\W\d_]+", text.lower()) if w not in stop_words}

    eg_title_tokens = {
        code: _title_tokens(re.sub(r"^###\s+\d+\.\d+\.\s*", "", eg_items[code].splitlines()[0]))
        for code in tech_codes
    }
    eg_ref_re = re.compile(r"`?expression-guide\.md`?\s+Mục\s+`?(\d+\.\d+)`?(?:\s*\(([^()]+)\))?")

    doc_paths = (
        list((agents_dir / "rules").rglob("*.md"))
        + list((agents_dir / "agents").rglob("*.md"))
        + list((agents_dir / "skills").rglob("*.md"))
        + list(ref_dir.glob("*.md"))
    )
    criteria_doc = workspace_root / "tieu-chi-ban-dich.md"
    if criteria_doc.exists():
        doc_paths.append(criteria_doc)

    for doc_path in doc_paths:
        txt = doc_path.read_text(encoding="utf-8")
        rel_doc = doc_path.relative_to(workspace_root)
        if "zero-modification" in txt.lower():
            errors.append(f"{rel_doc} còn chứa nhãn lỗi thời 'Zero-Modification'.")
        if "file:///c:/Users" in txt:
            errors.append(f"{rel_doc} chứa đường dẫn máy cục bộ cứng (file:///c:/Users).")
        if doc_path.name != "SKILL.md" or doc_path.parent.name != "guide-maintainer":
            if "translation-learner" in txt:
                errors.append(f"{rel_doc} còn tham chiếu cũ tới 'translation-learner'.")
        for m in eg_ref_re.finditer(txt):
            ref_code, ref_label = m.group(1), m.group(2)
            if ref_code not in tech_codes:
                errors.append(f"{rel_doc} dẫn chiếu mã kỹ thuật không tồn tại: expression-guide.md Mục {ref_code}.")
                continue
            if ref_label:
                label_tokens = _title_tokens(ref_label)
                self_overlap = len(label_tokens & eg_title_tokens[ref_code])
                best_other, best_overlap = max(
                    ((c, len(label_tokens & toks)) for c, toks in eg_title_tokens.items() if c != ref_code),
                    key=lambda kv: kv[1],
                    default=("", 0),
                )
                if best_other and best_overlap >= 3 and (self_overlap == 0 or best_overlap >= self_overlap + 2):
                    errors.append(
                        f"{rel_doc} dẫn chiếu lệch mã mục: 'expression-guide.md Mục {ref_code} ({ref_label})' "
                        f"khớp tiêu đề Mục {best_other} thay vì Mục {ref_code}."
                    )

    active_traps = sum(1 for t in traps if not t.get("linter_only"))
    passive_traps = len(traps) - active_traps
    print("=" * 80)
    print("KIỂM ĐỊNH TÍNH NHẤT QUÁN HỆ THỐNG HƯỚNG DẪN (--self-check)")
    print(f"anti-ai-guide: {len(guide_rules)} quy tắc cứng, {len(context_rules)} ngữ cảnh, {len(traps)} dòng "
          f"({active_traps} active, {passive_traps} linter-only) | "
          f"expression-guide: {len(tech_codes)} kỹ thuật | style-guide: {len(sg_sections)} mục")
    print("=" * 80)
    if errors:
        print(f"❌ [FAILED] Phát hiện {len(errors)} lỗi hệ thống:")
        for err in errors:
            print(f"  • {err}")
        print("=" * 80)
        return False
    print("✅ [SUCCESS] Toàn bộ hệ thống hướng dẫn, schema và ranh giới nhất quán.")
    print("=" * 80)
    return True


def find_workspace_root() -> Path:
    current = Path.cwd()
    workspace = current
    while workspace.parent != workspace:
        if (workspace / ".agents").exists():
            return workspace
        workspace = workspace.parent
    return current


if __name__ == "__main__":
    raw_args = list(sys.argv[1:])
    show_nuances = True
    with_profile = False
    clean_args = []
    for a in raw_args:
        if a.lower() == "--no-nuances":
            show_nuances = False
        elif a.lower() == "--with-profile":
            with_profile = True
        else:
            clean_args.append(a)

    if not clean_args:
        print("Sử dụng:")
        print("  1. Kiểm định file chương:     python linter.py <file.md> [--with-profile]")
        print("  2. Kiểm định file audit:       python linter.py --audit <file.audit.json>")
        print("  3. Kiểm định song ngữ:         python linter.py --aligned <file.aligned.json> [--no-nuances]")
        print("  4. Kiểm định file preflight:   python linter.py --preflight <file.preflight.json>")
        print("  5. Kiểm định file danh sách:   python linter.py --file <file.txt>")
        print("  6. Kiểm định chuỗi câu:        python linter.py --text \"câu văn cần test\"")
        print("  7. Kiểm định hệ thống guide:   python linter.py --self-check")
        sys.exit(1)

    workspace = find_workspace_root()

    arg1 = clean_args[0].lower()
    if arg1 in ("--audit", "-a"):
        if len(clean_args) < 2:
            print("❌ Lỗi: Thiếu đường dẫn file audit. Cú pháp: python linter.py --audit <file.audit.json>")
            sys.exit(1)
        audit_file = Path(clean_args[1]).resolve()
        success = lint_audit_file(audit_file, workspace)
        sys.exit(0 if success else 1)

    elif arg1 in ("--aligned", "-al"):
        if len(clean_args) < 2:
            print("❌ Lỗi: Thiếu đường dẫn file aligned. Cú pháp: python linter.py --aligned <file.aligned.json> [--no-nuances]")
            sys.exit(1)
        aligned_file = Path(clean_args[1]).resolve()
        success = lint_aligned_file(aligned_file, workspace, show_nuances=show_nuances)
        sys.exit(0 if success else 1)

    elif arg1 in ("--preflight", "-p"):
        if len(clean_args) < 2:
            print("❌ Lỗi: Thiếu đường dẫn file preflight. Cú pháp: python linter.py --preflight <file.preflight.json>")
            sys.exit(1)
        preflight_file = Path(clean_args[1]).resolve()
        success = lint_preflight_file(preflight_file, workspace)
        sys.exit(0 if success else 1)

    elif arg1 in ("--file", "-f"):
        if len(clean_args) < 2:
            print("❌ Lỗi: Thiếu đường dẫn file text. Cú pháp: python linter.py --file <file.txt>")
            sys.exit(1)
        test_file = Path(clean_args[1]).resolve()
        success = lint_file_lines(test_file, workspace)
        sys.exit(0 if success else 1)

    elif arg1 in ("--text", "-t"):
        if len(clean_args) < 2:
            print("❌ Lỗi: Thiếu văn bản cần kiểm tra. Cú pháp: python linter.py --text \"...\"")
            sys.exit(1)
        test_text = " ".join(clean_args[1:])
        success = lint_text_string(test_text, workspace)
        sys.exit(0 if success else 1)

    elif arg1 == "--self-check":
        success = lint_system_self_check(workspace)
        sys.exit(0 if success else 1)

    else:
        target_file = Path(clean_args[0]).resolve()
        # Tự động nhận diện nếu người dùng truyền file .json thay vì .md
        if target_file.suffix.lower() == ".json":
            if "aligned" in target_file.name.lower():
                success = lint_aligned_file(target_file, workspace, show_nuances=show_nuances)
            elif "preflight" in target_file.name.lower():
                success = lint_preflight_file(target_file, workspace)
            else:
                success = lint_audit_file(target_file, workspace)
        else:
            success = lint_file(target_file, workspace, with_profile=with_profile)
        sys.exit(0 if success else 1)
