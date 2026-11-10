#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pre-flight Context Matcher - Novel Translator
Tự động quét toàn bộ văn bản nguyên tác tiếng Nhật của chương,
so khớp với cơ sở dữ liệu characters.md, relationships.md, glossary.md
và trích xuất bảng ngữ cảnh tinh gọn (chỉ chứa các thực thể thực sự xuất hiện trong chương).
"""

import sys
import os

# Ngăn chặn tạo bytecode cache
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

import re
from pathlib import Path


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


def match_context(jp_text: str, workspace_root: Path):
    ref_dir = workspace_root / ".agents" / "references"
    chars_file = ref_dir / "characters.md"
    rels_file = ref_dir / "relationships.md"
    gloss_file = ref_dir / "glossary.md"

    # 1. Quét nhân vật (Characters)
    char_rows = parse_markdown_table(chars_file)
    found_chars = []
    found_char_names = set()

    for item in char_rows:
        cols = item["cols"]
        if len(cols) < 2:
            continue
        jp_names_raw = cols[0]
        # Tách các biến thể tên tiếng Nhật (qua dấu /, ngoặc đơn)
        jp_names = [clean_name(p) for p in re.split(r'[/()]', jp_names_raw) if clean_name(p)]
        for name in jp_names:
            # Bỏ qua từ quá ngắn hoặc quá phổ thông như '俺'
            if len(name) >= 2 and name in jp_text:
                found_chars.append({
                    "jp_raw": cols[0],
                    "vi_name": cols[1],
                    "role": cols[2] if len(cols) > 2 else ""
                })
                # Lưu các tên nhận diện để lọc relationship (tách cả tiếng Nhật và tiếng Việt)
                for n in jp_names:
                    found_char_names.add(n.lower())
                # Tách các biến thể tên tiếng Việt qua dấu /, ()
                vi_variants = [p.strip().lower() for p in re.split(r'[/()]', cols[1]) if p.strip()]
                for v in vi_variants:
                    found_char_names.add(v)
                break

    # Tự động nạp nhân vật chính (MC) từ characters.md (dòng đầu tiên hoặc có chứa 'nhân vật chính')
    if char_rows:
        # MC luôn là dòng đầu tiên trong characters.md hoặc dòng có ghi 'nhân vật chính'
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
            jp_names_raw = cols[0]
            jp_names = [clean_name(p) for p in re.split(r'[/()]', jp_names_raw) if clean_name(p)]
            for n in jp_names:
                found_char_names.add(n.lower())
            vi_variants = [p.strip().lower() for p in re.split(r'[/()]', cols[1]) if p.strip()]
            for v in vi_variants:
                found_char_names.add(v)
            found_char_names.add("俺")
            found_char_names.add("私")
            found_char_names.add("tôi")

    # 2. Quét ma trận xưng hô (Relationships)
    rel_rows = parse_markdown_table(rels_file)
    found_rels = []

    for item in rel_rows:
        cols = item["cols"]
        if len(cols) < 4:
            continue
        speaker_a = cols[0]
        speaker_b = cols[1]

        # Kiểm tra xem cả A và B có liên quan đến các nhân vật xuất hiện không
        a_match = is_character_relevant(speaker_a, found_char_names)
        b_match = is_character_relevant(speaker_b, found_char_names)

        # Nếu một trong hai bên là Độc giả / Tự thuật (dành cho MC)
        if "tự thuật" in speaker_b.lower() or "độc giả" in speaker_b.lower():
            b_match = True

        if a_match and b_match:
            found_rels.append({
                "speaker_a": cols[0],
                "speaker_b": cols[1],
                "pronoun_a": cols[2],
                "pronoun_b": cols[3],
                "note": cols[4] if len(cols) > 4 else ""
            })

    # 3. Quét thuật ngữ (Glossary)
    gloss_rows = parse_markdown_table(gloss_file)
    found_terms = []

    for item in gloss_rows:
        cols = item["cols"]
        if len(cols) < 2:
            continue
        jp_term_raw = cols[0]
        # Tách các biến thể thuật ngữ tiếng Nhật
        terms = [clean_term(p) for p in re.split(r'[/()]', jp_term_raw) if clean_term(p)]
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

    return found_chars, found_rels, found_terms


def clean_name(text: str) -> str:
    text = text.strip()
    return re.sub(r'^[A-Za-z\s]+$', '', text) if not any(ord(c) > 127 for c in text) else text


def clean_term(text: str) -> str:
    return text.strip().strip('"\'*`.,…')


def is_character_relevant(speaker_name: str, found_set: set) -> bool:
    s_lower = speaker_name.lower()
    for token in found_set:
        if token in s_lower:
            return True
    return False


def format_markdown_report(chapter_name: str, chars, rels, terms) -> str:
    out = []
    out.append(f"# BẢNG NGỮ CẢNH TRÍCH XUẤT TỰ ĐỘNG CHO CHƯƠNG: {chapter_name}")
    out.append("> *Dữ liệu được lọc tự động qua so khớp cơ học chính xác 100% với nguyên tác tiếng Nhật.*")
    out.append("")

    # 1. Nhân vật
    out.append(f"## 1. Nhân Vật Xuất Hiện Trong Chương ({len(chars)} nhân vật)")
    if chars:
        out.append("| Tên gốc (JP) | Tên chuẩn (VI) | Vai trò / Đặc điểm |")
        out.append("|---|---|---|")
        for c in chars:
            out.append(f"| {c['jp_raw']} | **{c['vi_name']}** | {c['role']} |")
    else:
        out.append("*Không phát hiện nhân vật cụ thể nào trong từ điển (chương độc thoại cá nhân).*")
    out.append("")

    # 2. Xưng hô
    out.append(f"## 2. Ma Trận Xưng Hô Tương Tác ({len(rels)} cặp quan hệ)")
    if rels:
        out.append("| Người nói (A) | Người nghe (B) | A tự xưng | A gọi B | Ghi chú & Thái độ |")
        out.append("|---|---|---|---|---|")
        for r in rels:
            out.append(f"| {r['speaker_a']} | {r['speaker_b']} | **{r['pronoun_a']}** | **{r['pronoun_b']}** | {r['note']} |")
    else:
        out.append("*Không có tương tác đối thoại đặc thù giữa các nhân vật.*")
    out.append("")

    # 3. Thuật ngữ
    out.append(f"## 3. Thuật Ngữ & Khái Niệm Xuất Hiện Trong Chương ({len(terms)} thuật ngữ)")
    if terms:
        out.append("| Phân loại | Tên gốc (JP) | Dịch chuẩn (VI) | Ghi chú / Đặc tính |")
        out.append("|---|---|---|---|")
        for t in terms:
            cat_label = t['category'] if t['category'] else t['type']
            out.append(f"| {cat_label} | {t['jp']} | **{t['vi']}** | {t['desc']} |")
    else:
        out.append("*Không phát hiện thuật ngữ đặc thù.*")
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

    # Tìm workspace root
    current = jp_path.parent
    workspace = current
    while workspace.parent != workspace:
        if (workspace / ".agents").exists():
            break
        workspace = workspace.parent

    jp_text = jp_path.read_text(encoding="utf-8")
    chars, rels, terms = match_context(jp_text, workspace)
    report = format_markdown_report(jp_path.name, chars, rels, terms)

    print(report)


if __name__ == "__main__":
    main()

