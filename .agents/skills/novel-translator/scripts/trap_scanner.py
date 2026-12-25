#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Trap Scanner Module - Novel Translator
Tự động quét văn bản nguyên tác tiếng Nhật của chương,
đối chiếu với anti-ai-guide.md để trích xuất các từ bẫy thực tế có trong chương.
Cả 3 bảng (Bảng 1, Bảng 2, Bảng 3) đều được chuẩn hóa 4 cột thống nhất:
[0]: Từ gốc JP | [1]: AI Risk (Cấm) | [2]: Dịch mộc mạc (Bắt buộc) | [3]: Lý do & Sắc thái
"""

from __future__ import annotations

import argparse
import sys
import os
import re
from pathlib import Path

# Ngăn chặn tạo bytecode cache (.pyc và __pycache__)
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

NON_HONORIFIC_SAMA_WORDS = (
    "様子", "模様", "様々", "同様", "仕様", "多様", "異様", "一様", "有様",
    "左様", "様相", "様式", "様態", "様変わり", "態様", "文様", "様付け",
    "生き様", "死に様", "見様", "貴様", "先祖様",
    "お陰様", "お疲れ様", "ご苦労様", "ご馳走様",
    "婆様", "爺様", "お婆様", "お爺様", "神様", "王様", "皆様",
)

NON_TRAP_RASHII_WORDS = (
    "素晴らしい", "すばらしい", "珍しい", "めずらしい", "可愛らしい", "かわいらしい",
    "愛らしい", "馬鹿らしい", "ばからしい", "アホらしい", "あほらしい",
    "わざとらしい", "いやらしい", "嫌らしい", "みすぼらしい", "誇らしい",
    "しおらしい", "新らしい", "あたらしい",
)

NON_TRAP_RASHII_PREFIXES = (
    "大好き", "好き", "嫌い", "本当", "大丈夫", "無理", "何か", "なにか",
)

SENTENCE_END_CHARS = ("。", "！", "!", "？", "?", "」", "』", "…", "〜", "～", "\n", "\r")


def clean_text(text: str) -> str:
    """Xóa bỏ các ký tự định dạng markdown như backticks, in nghiêng, in đậm."""
    return re.sub(r'[*`_]', '', text).strip()


def load_traps_knowledge_base(guide_path: Path):
    """Nạp cơ sở dữ liệu các bẫy từ vựng tiếng Nhật từ anti-ai-guide.md."""
    if not guide_path.exists():
        return []

    content = guide_path.read_text(encoding="utf-8")
    lines = content.splitlines()
    traps = []

    current_section = None
    for line in lines:
        line_str = line.strip()
        if line_str.startswith("## 1.") or "Bảng Bài Trừ Văn Dịch Máy" in line_str:
            current_section = "Table 1 (Translationese)"
            continue
        elif line_str.startswith("## 2.") or "Bảng Chuyển Đổi Từ Kiếm Hiệp" in line_str or "Bảng Bài Trừ Phong Cách Tiên Hiệp" in line_str:
            current_section = "Table 2 (Kiếm hiệp / Cổ trang)"
            continue
        elif line_str.startswith("## 3.") or line_str.startswith("## 6.") or "Bảng Chuẩn Hóa Chống Nâng Cấp" in line_str:
            current_section = "Table 3 (Chống nâng cấp từ vựng)"
            continue
        elif line_str.startswith("## "):
            current_section = None
            continue

        if not current_section:
            continue

        if not line_str.startswith("|") or line_str.startswith("|---"):
            continue

        cols = [c.strip() for c in line_str.split("|")[1:-1]]
        if len(cols) < 3:
            continue

        # Bỏ qua dòng tiêu đề
        if any(h in cols[0] for h in ["Từ gốc", "Khái niệm", "Lối diễn đạt", "Từ ngữ cấm", "Nguyên tắc"]):
            continue

        # Cột 0: Chứa từ khóa / cấu trúc tiếng Nhật
        raw_col0 = cols[0]
        jp_candidates = []

        # 1. Tìm trong backticks của cột 0
        bt_matches = re.findall(r'`([^`]+)`', raw_col0)
        for m in bt_matches:
            clean_m = re.sub(r'[/()]', '', m).strip()
            clean_m = clean_m.replace("〜", "").replace("...", "").strip()
            # Tách tiếp nếu có dấu phẩy hoặc khoảng trắng
            sub_parts = re.split(r'[,、\s]+', clean_m)
            for sp in sub_parts:
                if any(0x3040 <= ord(c) <= 0x30ff or 0x4e00 <= ord(c) <= 0x9fff for c in sp):
                    is_valid_len = len(sp) >= 2 or (len(sp) == 1 and 0x4e00 <= ord(sp) <= 0x9fff)
                    if is_valid_len:
                        base = sp.replace("する", "").strip()
                        if len(base) >= 1:
                            jp_candidates.append(base)
                        jp_candidates.append(sp)

        # 2. Tìm tất cả cụm Kanji/Kana trong cột 0 nếu chưa có candidate
        if not jp_candidates:
            cjk_matches = re.findall(r'[\u3040-\u30ff\u4e00-\u9fff]+', raw_col0)
            for m in cjk_matches:
                is_valid_len = len(m) >= 2 or (len(m) == 1 and 0x4e00 <= ord(m) <= 0x9fff)
                if is_valid_len:
                    base = m.replace("する", "").strip()
                    if len(base) >= 1:
                        jp_candidates.append(base)
                    jp_candidates.append(m)

        ai_risk = clean_text(cols[1])
        mandatory_vi = clean_text(cols[2])
        note = clean_text(cols[3]) if len(cols) > 3 else ""

        if jp_candidates:
            unique_jp = list(dict.fromkeys(jp_candidates))
            traps.append({
                "raw_jp": clean_text(raw_col0),
                "jp_phrases": unique_jp,
                "primary_jp": unique_jp[0],
                "ai_risk": ai_risk,
                "mandatory_vi": mandatory_vi,
                "note": note,
                "section": current_section,
                "linter_only": "[Linter-only]" in note,
            })

    return traps


def find_phrase_positions(text: str, phrase: str) -> list[int]:
    """Tìm các vị trí khớp hợp lệ của cụm bẫy, lọc bỏ khớp chuỗi con sai ngữ nghĩa."""
    if not phrase or not text:
        return []
    positions = []
    start = 0
    step = len(phrase)
    while True:
        idx = text.find(phrase, start)
        if idx == -1:
            break
        valid = True
        if phrase == "様":
            prev_ch = text[idx - 1] if idx > 0 else ""
            if not prev_ch or not re.match(r"[\u4e00-\u9fff\u3040-\u30ffA-Za-z]", prev_ch):
                valid = False
            else:
                for w in NON_HONORIFIC_SAMA_WORDS:
                    w_pos = -1
                    while True:
                        w_pos = w.find("様", w_pos + 1)
                        if w_pos == -1:
                            break
                        cand_start = idx - w_pos
                        if cand_start >= 0 and text[cand_start : cand_start + len(w)] == w:
                            valid = False
                            break
                    if not valid:
                        break
        elif phrase == "だし":
            after_1 = text[idx + 2 : idx + 3]
            if after_1 and after_1 not in SENTENCE_END_CHARS:
                valid = False
            else:
                prev_1 = text[idx - 1] if idx >= 1 else ""
                prev_2 = text[idx - 2 : idx] if idx >= 2 else ""
                if prev_1 == "た":
                    before_ta = text[idx - 2] if idx >= 2 else ""
                    if idx == 1 or before_ta in "。、！？!?「『（( \t\n\r\u3000":
                        valid = False
                elif prev_2 in (
                    "漏れ", "飛び", "駆け", "走り", "取り", "切り", "生み", "踏み",
                    "逃げ", "思い", "引き", "呼び", "噴き", "溢れ", "流れ",
                ):
                    valid = False
        elif phrase == "もん":
            after_1 = text[idx + 2 : idx + 3]
            prev_1 = text[idx - 1] if idx >= 1 else ""
            prev_2 = text[idx - 2 : idx] if idx >= 2 else ""
            prev_3 = text[idx - 3 : idx] if idx >= 3 else ""
            prev_4 = text[idx - 4 : idx] if idx >= 4 else ""
            if after_1 and after_1 not in SENTENCE_END_CHARS:
                valid = False
            elif prev_1 in ("そ", "こ", "あ", "ど", "な") and (prev_2 in ("そん", "こん", "あん", "どん") or prev_4 == "みたい"):
                valid = False
            elif prev_3 in ("みたい", "食いも"[0:2], "飲みも"[0:2], "生きも"[0:2], "化けも"[0:2]):
                valid = False
            elif prev_2 in ("食い", "飲み", "生き", "化け", "いい", "よい"):
                valid = False
        elif phrase == "けど":
            after_1 = text[idx + 2 : idx + 3]
            if after_1 and after_1 not in SENTENCE_END_CHARS:
                valid = False
        elif phrase == "らしい":
            prev_2 = text[idx - 2 : idx] if idx >= 2 else ""
            prev_1 = text[idx - 1] if idx >= 1 else ""
            for w in NON_TRAP_RASHII_WORDS:
                w_pos = w.find("らしい")
                if w_pos != -1:
                    cand_start = idx - w_pos
                    if cand_start >= 0 and text[cand_start : cand_start + len(w)] == w:
                        valid = False
                        break
            if valid and (
                prev_2 in ("いる", "いた", "てる", "てた", "ある", "った", "ない", "れる", "れた", "せる", "せた", "する", "した", "くる", "きた", "なる", "だっ")
                or prev_1 in ("る", "た", "い")
                or any(text[max(0, idx - len(p)) : idx] == p for p in NON_TRAP_RASHII_PREFIXES)
            ):
                valid = False
        elif phrase == "すぐ":
            if idx >= 1 and text[idx - 1] == "く":
                valid = False
        elif phrase == "天下":
            if text[idx + 2 : idx + 3] == "り":
                valid = False
        elif phrase == "そうだ":
            prev_1 = text[idx - 1] if idx >= 1 else ""
            prev_2 = text[idx - 2 : idx] if idx >= 2 else ""
            prev_3 = text[idx - 3 : idx] if idx >= 3 else ""
            if (
                prev_1 in ("", "\n", "\r", "　", " ", "。", "、", "！", "？", "!", "?", "「", "『", "（", "(", "…", "が", "は", "も")
                or prev_2 in ("ああ", "まあ", "いや", "でも")
                or prev_3 == "そりゃ"
            ):
                valid = False
        elif phrase == "と言って":
            after = text[idx + 4 : idx + 8]
            if after.startswith(("いる", "いた", "る", "た", "も", "は", "いい", "よい", "過言", "差し支え")):
                valid = False
        elif phrase == "特に":
            clause_tail = re.split(r"[。、！？!?「」\n\r]", text[idx + 2 : idx + 22], maxsplit=1)[0]
            if any(neg in clause_tail for neg in ("なく", "ない", "なかっ", "ず", "ません", "ねぇ", "ねえ")):
                valid = False
        elif phrase == "という":
            after_1 = text[idx + 3 : idx + 4]
            prev_5 = text[max(0, idx - 5) : idx]
            if (after_1 and after_1 not in ("。", "が", "、", "\n", "\r")) or prev_5.endswith(("どちらか", "なん")):
                valid = False
        elif phrase == "たら":
            after = text[idx + 2 : idx + 5]
            if after.startswith(("しい", "しく", "しか", "ふく")):
                valid = False
            elif idx >= 1 and text[idx - 1] == "で" and after.startswith("め"):
                valid = False
            elif idx >= 4 and text[idx - 4 : idx + 2] == "もしかしたら":
                valid = False
            elif idx >= 2 and text[idx - 2 : idx + 2] == "ほったら":
                valid = False
            elif idx >= 1 and text[idx - 1 : idx + 3] == "あたらし":
                valid = False
            elif idx >= 1 and text[idx - 1 : idx + 2] == "はたら":
                valid = False
        elif phrase == "やつ":
            prev_ch = text[idx - 1] if idx >= 1 else ""
            after_ch = text[idx + 2] if idx + 2 < len(text) else ""
            if prev_ch == "お" or after_ch in ("れ", "し", "す", "さ", "て"):
                valid = False
        elif phrase == "ねぇ":
            prev_ch = text[idx - 1] if idx >= 1 else ""
            if prev_ch in "んけゃてでかくられえめべせげぜね":
                valid = False
        elif phrase == "それに":
            after_ch = text[idx + 3] if idx + 3 < len(text) else ""
            if after_ch in "対およしつ限匹見比伴合関至従反基加付も応":
                valid = False
        elif phrase == "また":
            after_1 = text[idx + 2 : idx + 3]
            prev_ch = text[idx - 1] if idx >= 1 else ""
            # Liên từ 'また' (vả lại/hơn nữa) đứng đầu câu/vế và theo sau bởi dấu phẩy; tránh phó từ 'lại' (また歩かせて, これまた, またもや)
            if after_1 not in ("、", ",") or prev_ch not in ("", "\n", "\r", "　", " ", "。", "！", "？", "!", "?", "「", "『", "（", "、"):
                valid = False
        elif phrase == "父":
            prev_ch = text[idx - 1] if idx >= 1 else ""
            after_ch = text[idx + 1] if idx + 1 < len(text) else ""
            if prev_ch in ("祖", "叔", "伯", "神", "親", "義", "養", "継", "実", "厳", "慈", "亡", "先", "教") or after_ch in ("兄", "母", "子", "方"):
                valid = False
        elif phrase == "母":
            prev_ch = text[idx - 1] if idx >= 1 else ""
            after_ch = text[idx + 1] if idx + 1 < len(text) else ""
            if prev_ch in ("祖", "叔", "伯", "義", "養", "継", "実", "酵", "字", "分", "音") or after_ch in ("校", "体", "国", "語", "子", "親", "性"):
                valid = False
        elif phrase == "死ぬ":
            after = text[idx + 2 : idx + 4]
            if after.startswith(("ほど", "気", "まで")):
                valid = False
        elif phrase == "不安":
            after_ch = text[idx + 2] if idx + 2 < len(text) else ""
            if after_ch == "定":
                valid = False
        elif phrase == "胸":
            after_ch = text[idx + 1] if idx + 1 < len(text) else ""
            if after_ch in ("元", "部", "囲", "板", "ポ"):
                valid = False
        elif phrase == "やだ":
            prev_ch = text[idx - 1] if idx >= 1 else ""
            # Tránh khớp chuỗi con trong tính từ/danh từ + だ như あやふやだ, 部屋だ, 親だ (giữ やだ đầu câu/thoại và いやだ)
            if (idx >= 3 and text[idx - 3 : idx] == "あやふ") or (
                prev_ch and prev_ch != "い" and re.match(r"[\u3040-\u309f\u4e00-\u9fff]", prev_ch)
            ):
                valid = False

        if valid:
            positions.append(idx)
        start = idx + max(1, step)
    return positions


def snippet_around_phrase(line: str, phrase: str, radius: int = 14, use_trap_filter: bool = False) -> str:
    """Trích đoạn ngắn quanh cụm khớp để giữ ngữ cảnh tại chỗ mà không lặp cả đoạn JP dài."""
    if use_trap_filter:
        pos_list = find_phrase_positions(line, phrase)
        idx = pos_list[0] if pos_list else -1
    else:
        idx = line.find(phrase)
    if idx == -1:
        return line if len(line) <= radius * 2 + len(phrase) else line[: radius * 2] + "..."
    start = max(0, idx - radius)
    end = min(len(line), idx + len(phrase) + radius)
    prefix = "..." if start > 0 else ""
    suffix = "..." if end < len(line) else ""
    return f"{prefix}{line[start:end]}{suffix}"


def matching_source_lines(lines, phrases, limit=None, use_trap_filter: bool = False):
    """Trả vị trí và câu JP của các dòng khớp, theo thứ tự xuất hiện."""
    check_phrases = sorted(phrases, key=len, reverse=True) if use_trap_filter else phrases
    matches = []
    for line_no, line in enumerate(lines, start=1):
        if use_trap_filter:
            phrase = next((p for p in check_phrases if find_phrase_positions(line, p)), None)
        else:
            phrase = next((p for p in check_phrases if p in line), None)
        if phrase is not None:
            matches.append((line_no, phrase, line.strip()))
            if len(matches) == limit:
                break
    return matches


def scan_chapter_traps(jp_text: str, guide_path: Path, *, include_passive: bool = False):
    """
    Quét văn bản tiếng Nhật của chương và phát hiện các bẫy từ vựng.
    Mặc định chỉ quét tầng bẫy sống (bỏ qua các dòng gắn nhãn [Linter-only] hậu kiểm);
    truyền include_passive=True để quét đủ cả hai tầng.
    Ưu tiên số 1: Table 3 (Chống nâng cấp từ vựng).
    Ưu tiên số 2: Tần suất xuất hiện (occurrences).
    """
    traps_db = load_traps_knowledge_base(guide_path)
    detected = []
    seen_keys = set()

    for item in traps_db:
        if not include_passive and item.get("linter_only"):
            continue
        valid_positions_by_jp = {}
        for jp in item["jp_phrases"]:
            is_valid_len = len(jp) >= 2 or (len(jp) == 1 and 0x4e00 <= ord(jp) <= 0x9fff)
            if is_valid_len:
                pos_list = find_phrase_positions(jp_text, jp)
                if pos_list:
                    valid_positions_by_jp[jp] = pos_list

        if valid_positions_by_jp:
            covered = set()
            occurrences = 0
            matched_in_text = []
            for jp in sorted(valid_positions_by_jp.keys(), key=len, reverse=True):
                pos_list = valid_positions_by_jp[jp]
                uncovered_count = 0
                for pos in pos_list:
                    span = range(pos, pos + len(jp))
                    if not any(i in covered for i in span):
                        uncovered_count += 1
                        covered.update(span)
                if uncovered_count > 0:
                    occurrences += uncovered_count
                    matched_in_text.append(jp)
                elif jp not in matched_in_text:
                    matched_in_text.append(jp)

            primary = next(jp for jp in item["jp_phrases"] if jp in valid_positions_by_jp)
            dedup_key = (item["section"], item["ai_risk"])
            if dedup_key in seen_keys:
                continue
            seen_keys.add(dedup_key)

            detected.append({
                "primary_jp": primary,
                "matched_variants": matched_in_text,
                "occurrences": occurrences,
                "ai_risk": item["ai_risk"],
                "mandatory_vi": item["mandatory_vi"],
                "note": item["note"],
                "section": item["section"],
                "linter_only": item.get("linter_only", False),
            })

    # Sắp xếp ưu tiên: Table 3 lên trước, sau đó theo số lần xuất hiện giảm dần
    detected.sort(key=lambda x: (1 if ("Table 3" in x["section"] or "Table 6" in x["section"]) else 0, x["occurrences"]), reverse=True)
    return detected


def collect_variant_occurrences(
    lines: list[str],
    variants: list[str],
    use_trap_filter: bool = True,
) -> list[dict]:
    """
    Gom các dòng khớp theo từng biến thể thực sự khớp độc lập (ưu tiên biến thể dài phủ trước
    để tránh biến thể ngắn như 'ない' đếm trùng bên trong 'できない').
    """
    ordered_by_len = sorted(variants, key=len, reverse=True)
    by_variant: dict[str, list[tuple[int, str, int]]] = {v: [] for v in variants}

    for line_no, line in enumerate(lines, start=1):
        covered: set[int] = set()
        for v in ordered_by_len:
            if use_trap_filter:
                pos_list = find_phrase_positions(line, v)
            else:
                pos_list = []
                start = 0
                while True:
                    idx = line.find(v, start)
                    if idx == -1:
                        break
                    pos_list.append(idx)
                    start = idx + max(1, len(v))

            uncovered = [p for p in pos_list if not any(i in covered for i in range(p, p + len(v)))]
            if uncovered:
                for p in uncovered:
                    covered.update(range(p, p + len(v)))
                by_variant[v].append((line_no, line.strip(), len(uncovered)))

    entries = [{"variant": v, "hits": by_variant[v]} for v in variants if by_variant[v]]
    if entries:
        return entries

    # Dự phòng an toàn nếu không gom được theo biến thể
    fallback: dict[str, list[tuple[int, str, int]]] = {}
    for line_no, phrase, line in matching_source_lines(lines, variants, use_trap_filter=use_trap_filter):
        fallback.setdefault(phrase, []).append((line_no, line, 1))
    return [{"variant": phrase, "hits": hits} for phrase, hits in fallback.items()]


def format_other_lines(extra_hits: list[tuple[int, str, int]], max_listed: int = 8) -> str:
    """Định dạng danh sách gọn các số dòng còn lại của cùng một biến thể."""
    if not extra_hits:
        return ""
    items = [f"{ln} (x{cnt})" if cnt > 1 else f"{ln}" for ln, _, cnt in extra_hits]
    if len(extra_hits) <= max_listed:
        return f" (+{len(extra_hits)} dòng: {', '.join(items)})"
    return f" (+{len(extra_hits)} dòng: {', '.join(items[:max_listed])}, ...)"


def find_workspace_from(path_hint: Path | None = None) -> Path:
    start = path_hint.resolve().parent if path_hint else Path(__file__).resolve().parent
    workspace = start
    while workspace.parent != workspace:
        if (workspace / ".agents").exists():
            return workspace
        workspace = workspace.parent
    return Path.cwd()


def search_traps_in_guide(guide_path: Path, queries: list[str]) -> int:
    """Tra cứu trực tiếp các quy tắc bẫy trong anti-ai-guide.md theo từ khóa JP hoặc tiếng Việt."""
    traps_db = load_traps_knowledge_base(guide_path)
    terms = [q.strip() for q in queries if q.strip()]
    if not terms:
        print("❌ [ERROR] Cần nhập ít nhất một từ khóa JP hoặc tiếng Việt để tra cứu.")
        return 1

    matched = []
    for item in traps_db:
        haystack = " ".join([
            item.get("raw_jp", ""),
            " ".join(item["jp_phrases"]),
            item["ai_risk"],
            item["mandatory_vi"],
            item["note"],
        ]).lower()
        if any(t.lower() in haystack for t in terms):
            matched.append(item)

    print(f"🔎 Kết quả tra cứu trong {guide_path.name} cho {terms}: {len(matched)} quy tắc khớp")
    if not matched:
        print("Không tìm thấy quy tắc bẫy nào khớp từ khóa đã nhập.")
        return 0

    for item in matched:
        raw_jp = item.get("raw_jp") or item["primary_jp"]
        print(f"• {raw_jp} | {item['section']}")
        print(f"  ❌ Cấm / Cần rà: {item['ai_risk']}")
        print(f"  ✅ Gợi ý chuẩn : {item['mandatory_vi']}")
        if item["note"]:
            print(f"  💡 Lý do       : {item['note']}")
    return 0


ALWAYS_ON_VI_WATCHLIST = (
    ("hễ", "`hễ` (→ nếu, khi, đến lúc)"),
    ("tỉnh bơ", "`tỉnh bơ` (→ thản nhiên, bình thản)"),
    ("gớm nhỉ", "`gớm nhỉ` (→ lì lợm thật, cứng đầu quá...)"),
    ("ghê nhỉ", "`...ghê nhỉ/lắm/cơ/ta` (→ rất..., ...quá nhỉ)"),
    ("chẳng", "`chẳng`"),
    ("lắm", "`lắm`"),
    ("cứ ai, cứ", "`cứ`"),
    ("vốn đã, vốn", "`vốn / vốn đã`"),
    ("không nhúc nhích nổi", "`... nổi`"),
    ("nhận trọn", "`... trọn`"),
    ("biến mất sạch", "`... sạch`"),
    ("đồng ý ngay", "`... ngay`"),
    ("ghê thật, ghê quá, ghê vậy", "`...ghê thật/quá/vậy` (đuôi cảm thán)"),
)


def format_always_on_watchlist(results: list[dict], guide_path: Path | None) -> list[str]:
    """Sinh khối nhắc gọn 2-3 dòng cho các bẫy đầu ra tiếng Việt dễ đụng dù chưa khớp chuỗi JP."""
    if guide_path is None or not guide_path.exists():
        return []
    traps_db = load_traps_knowledge_base(guide_path)
    matched_risks = {r.get("ai_risk", "").lower() for r in results}

    hard_missing: list[str] = []
    ctx_missing: list[str] = []
    for needle, label in ALWAYS_ON_VI_WATCHLIST:
        needle_l = needle.lower()
        # Chỉ nhắc nếu quy tắc thực sự còn tồn tại trong anti-ai-guide.md (SSOT)
        db_item = next((t for t in traps_db if t.get("ai_risk", "").lower().strip() == needle_l), None)
        if db_item is None:
            db_item = next((t for t in traps_db if needle_l in t.get("ai_risk", "").lower()), None)
        if db_item is None:
            continue
        # Bỏ qua nếu chính quy tắc này đã được báo trong danh sách bẫy khớp chương ở trên
        if db_item.get("ai_risk", "").lower() in matched_risks:
            continue
        if "[Rà theo ngữ cảnh]" in db_item.get("note", ""):
            ctx_missing.append(label)
        else:
            hard_missing.append(label)

    if not hard_missing and not ctx_missing:
        return []
    lines = ["", "> **Nhắc nhanh bẫy đầu ra tiếng Việt luôn bật (dù chưa khớp chuỗi JP ở trên):**"]
    if hard_missing:
        lines.append(f"> - **Cấm cứng:** {', '.join(hard_missing)}")
    if ctx_missing:
        lines.append(f"> - **Rà theo ngữ cảnh:** {', '.join(ctx_missing)} *(chỉ giữ khi có bằng chứng sắc thái tương ứng trong JP)*")
    return lines


def format_traps_report(
    results: list[dict],
    lines: list[str],
    jp_name: str = "",
    char_count: int = 0,
    *,
    verbose: bool = False,
    full: bool = False,
    summary_mode: bool = False,
    detailed_mode: bool = False,
    limit: int = 0,
    markdown_section: bool = False,
    guide_path: Path | None = None,
) -> str:
    """Định dạng báo cáo bẫy từ cấm (dùng chung cho CLI độc lập và chế độ --pack của context_matcher.py)."""
    variant_mode = not summary_mode and not detailed_mode
    out: list[str] = []

    if not markdown_section:
        out.append(f"Phát hiện {len(results)} bẫy từ cấm (tầng Active) trong {jp_name} ({char_count:,} ký tự):")
        if variant_mode and not verbose:
            out.append("> Chế độ gọn (ẩn bẫy `[Linter-only]` hậu kiểm; dùng `--include-passive` xem đủ 2 tầng, `--phrase <cụm...>` xem mọi dòng, `--search <từ>` tra quy tắc).")
        elif summary_mode:
            out.append("> Chế độ tóm tắt (1 dòng/bẫy): dùng `--phrase <cụm...>` xem mọi dòng, `--search <từ>` tra quy tắc, hoặc `--all` in toàn chương.")
    elif not results:
        out.append("*Không phát hiện bẫy từ cấm tầng Active khớp mẫu JP trong chương này.*")

    for r in results:
        variants_note = f" | biến thể: {', '.join(r['matched_variants'])}" if len(r["matched_variants"]) > 1 else ""
        is_context_trap = "[Rà theo ngữ cảnh]" in r["note"]
        ctx_tag = " [Rà theo ngữ cảnh]" if is_context_trap and not verbose else ""
        if variant_mode and not verbose:
            out.append(f"• [{r['primary_jp']}{variants_note}] ({r['occurrences']} lần, {r['section']}){ctx_tag}")
            out.append(f"  ❌ {r['ai_risk']} ➔ ✅ {r['mandatory_vi']}")
            if is_context_trap and r["note"]:
                note_short = r["note"] if len(r["note"]) <= 150 else r["note"][:147].rstrip() + "..."
                out.append(f"  💡 {note_short}")
        else:
            out.append(f"• [{r['primary_jp']}{variants_note}] ({r['occurrences']} lần) | {r['section']}")
            out.append(f"  ❌ AI Risk: {r['ai_risk']}")
            out.append(f"  Gợi ý tiếng Việt (chọn theo câu JP): {r['mandatory_vi']}")
            out.append(f"  💡 Lý do: {r['note']}")

        if variant_mode:
            if not verbose and is_context_trap and r["occurrences"] >= 15:
                out.append(
                    f"  ↳ Tần suất cao ({r['occurrences']} lần trên toàn chương — "
                    f"áp dụng tiêu chí trên xuyên suốt chương; dùng --phrase {r['primary_jp']} nếu cần xem từng dòng)."
                )
            else:
                variant_entries = collect_variant_occurrences(lines, r["matched_variants"], use_trap_filter=True)
                for entry in variant_entries:
                    v = entry["variant"]
                    hits = entry["hits"]
                    first_line_no, first_line_text, first_cnt = hits[0]
                    display_line = first_line_text if full else snippet_around_phrase(first_line_text, v, use_trap_filter=True)
                    hit_note = f" (x{first_cnt})" if first_cnt > 1 else ""
                    more_note = format_other_lines(hits[1:], max_listed=5 if not verbose else 8)
                    prefix_arrow = "  ↳ " if not verbose else "  "
                    out.append(f"{prefix_arrow}Dòng {first_line_no} [{v}]{hit_note}: {display_line}{more_note}")
        else:
            matched_lines = matching_source_lines(lines, r["matched_variants"], use_trap_filter=True)
            if summary_mode:
                matched_lines = matched_lines[:1]
            elif limit > 0:
                matched_lines = matched_lines[:limit]
            for line_no, phrase, line in matched_lines:
                display_line = line if full else snippet_around_phrase(line, phrase, use_trap_filter=True)
                line_hits = sum(len(find_phrase_positions(line, v)) for v in r["matched_variants"])
                hit_note = f" (x{line_hits})" if line_hits > 1 else ""
                out.append(f"  Dòng {line_no} [{phrase}]{hit_note}: {display_line}")

    if not summary_mode and not detailed_mode and guide_path is not None:
        out.extend(format_always_on_watchlist(results, guide_path))

    return "\n".join(out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Quét bẫy từ vựng theo chương (mặc định 1 dòng đầu cho mỗi biến thể khớp + danh sách số dòng còn lại), lọc theo cụm (--phrase), hoặc tra quy tắc (--search)."
    )
    parser.add_argument("jp_file", nargs="?", help="Đường dẫn tới file nguyên tác *_jp.txt (không bắt buộc khi dùng --search)")
    parser.add_argument(
        "-p", "--phrase",
        nargs="+",
        help="Lọc và hiện mọi dòng khớp cho các cụm JP chỉ định (ví dụ: --phrase という たら)"
    )
    parser.add_argument(
        "-s", "--search",
        nargs="+",
        help="Tra cứu quy tắc bẫy trong anti-ai-guide.md theo từ khóa JP hoặc tiếng Việt (không cần quét lại cả chương)"
    )
    parser.add_argument(
        "--full",
        action="store_true",
        help="In nguyên văn cả dòng JP thay vì trích đoạn ngắn quanh cụm khớp"
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="In toàn bộ mọi dòng JP khớp của tất cả bẫy trong chương (bỏ giới hạn tóm tắt mặc định)"
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Giới hạn số dòng JP in ra cho mỗi bẫy (0 = tất cả khi có --phrase/--all)"
    )
    parser.add_argument(
        "--summary",
        action="store_true",
        help="Chỉ in danh sách bẫy tóm tắt kèm dòng khớp đầu tiên (1 dòng/bẫy)"
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="In đầy đủ dòng giải thích 💡 Lý do cho toàn bộ mọi bẫy"
    )
    parser.add_argument(
        "--include-passive",
        action="store_true",
        help="Quét cả các bẫy tầng hậu kiểm [Linter-only] thay vì chỉ quét tầng bẫy sống (Active)"
    )
    args = parser.parse_args()

    if args.search:
        workspace = find_workspace_from(Path(args.jp_file) if args.jp_file else None)
        guide = workspace / ".agents" / "references" / "anti-ai-guide.md"
        sys.exit(search_traps_in_guide(guide, args.search))

    if not args.jp_file:
        parser.error("Cần truyền đường dẫn file *_jp.txt (hoặc dùng --search <từ khóa>).")

    jp_file = Path(args.jp_file).resolve()
    if not jp_file.exists():
        print(f"[ERROR] Không tìm thấy file nguyên tác: {jp_file}")
        sys.exit(1)

    workspace = find_workspace_from(jp_file)
    guide = workspace / ".agents" / "references" / "anti-ai-guide.md"
    text = jp_file.read_text(encoding="utf-8-sig")
    results = scan_chapter_traps(text, guide, include_passive=args.include_passive)
    if args.phrase:
        filters = [p.strip() for p in args.phrase if p.strip()]
        results = [
            r for r in results
            if any(
                f in r["primary_jp"] or any(f in v for v in r["matched_variants"])
                for f in filters
            )
        ]

    lines = text.splitlines()
    detailed_mode = bool(args.phrase or args.all or args.limit > 0)
    summary_mode = bool(args.summary)
    print(
        format_traps_report(
            results,
            lines,
            jp_name=jp_file.name,
            char_count=len(text),
            verbose=args.verbose,
            full=args.full,
            summary_mode=summary_mode,
            detailed_mode=detailed_mode,
            limit=args.limit,
            guide_path=guide if not args.phrase else None,
        )
    )
