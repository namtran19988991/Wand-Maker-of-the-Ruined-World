#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Entity Recorder Script - Novel Translator
Tự động ghi nhận thực thể mới vào cơ sở dữ liệu (characters.md, relationships.md, glossary.md)
ở Pha 5 mà không cần AI phải đọc hay chỉnh sửa thủ công các file markdown hàng trăm dòng.
"""

import sys
import os
import re
import argparse
from pathlib import Path

# Ngăn chặn tạo bytecode cache
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

# Đảm bảo in UTF-8 trên Windows console
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass


def find_workspace_root() -> Path:
    current = Path.cwd()
    workspace = current
    while workspace.parent != workspace:
        if (workspace / ".agents").exists():
            return workspace
        workspace = workspace.parent
    return current


GLOSSARY_CATEGORIES = {
    1: "## 1. Phù Thủy, Pháp Sư & Chức Vị",
    2: "## 2. Hệ Thống & Khái Niệm Ma Pháp",
    3: "## 3. Câu Thần Chú & Lời Niệm (Spells & Chants)",
    4: "## 4. Trượng Phép, Khí Cụ & Vũ Khí",
    5: "## 5. Ma Thạch, Gremlin & Khoáng Vật",
    6: "## 6. Chủng Tộc, Ma Vật & Ma Thú",
    7: "## 7. Các Thế Lực, Tổ Chức & Chiến Dịch",
    8: "## 8. Địa Danh & Công Trình Kiến Trúc",
    9: "## 9. Khoa Học, Kỹ Thuật & Đời Sống",
    10: "## 10. Văn Hóa, Điển Tích & Tiếng Lóng Nhật",
    11: "## 11. Thuật Ngữ & Khái Niệm Khác (Miscellaneous)"
}


def _declared_jp_variants(col_jp: str, *, split_parens: bool = True) -> set[str]:
    """Tách các biến thể khai báo chuẩn hóa trong cột JP để tránh khớp chuỗi con nhầm vào câu chú dài."""
    variants = set()
    norm = lambda s: re.sub(r'\s+', '', s.strip()).lower()
    raw_norm = norm(col_jp)
    if raw_norm:
        variants.add(raw_norm)
    parts = re.split(r'[/,，、;；]' if not split_parens else r'[/()（）【】\[\]「」『』,，、;；]', col_jp)
    for part in parts:
        cleaned = norm(part.strip(" *"))
        if cleaned:
            variants.add(cleaned)
        if not split_parens:
            no_paren = norm(re.sub(r'[（(][^()（）]*[）)]', '', part))
            if no_paren:
                variants.add(no_paren)
    return variants


def add_character(workspace: Path, jp: str, vi: str, role: str) -> bool:
    chars_file = workspace / ".agents" / "references" / "characters.md"
    if not chars_file.exists():
        print(f"❌ [ERROR] Không tìm thấy: {chars_file}")
        return False

    content = chars_file.read_text(encoding="utf-8")
    lines = content.splitlines()

    # Kiểm tra trùng lặp theo biến thể khai báo chuẩn hóa (không dùng substring bừa bãi)
    jp_variants = _declared_jp_variants(jp, split_parens=True)
    vi_norm = vi.strip().lower()
    for line in lines:
        if line.startswith("|") and not line.startswith("|---") and not "Tên gốc" in line:
            cols = [c.strip() for c in line.split("|")[1:-1]]
            if len(cols) >= 2:
                existing_jp = _declared_jp_variants(cols[0], split_parens=True)
                existing_vi = _declared_jp_variants(cols[1].replace("*", ""), split_parens=True)
                if (jp_variants & existing_jp) or vi_norm in existing_vi or vi_norm == cols[1].strip().lower():
                    print(f"⚠️ [WARN] Nhân vật '{jp} / {vi}' đã tồn tại trong bảng!")
                    print(f"   👉 Đã có: {line.strip()}")
                    return True

    # Tìm vị trí kết thúc bảng nhân vật (dòng '|' cuối cùng)
    last_table_idx = -1
    for i, line in enumerate(lines):
        if line.strip().startswith("|"):
            last_table_idx = i

    if last_table_idx == -1:
        print("❌ [ERROR] Không tìm thấy bảng nhân vật trong characters.md")
        return False

    new_row = f"| {jp.strip()} | **{vi.strip()}** | {role.strip()} |"
    lines.insert(last_table_idx + 1, new_row)

    chars_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"✅ [SUCCESS] Đã thêm nhân vật mới vào characters.md:")
    print(f"   👉 {new_row}")
    return True


def add_relationship(
    workspace: Path,
    speaker_a: str,
    speaker_b: str,
    pronoun_a: str,
    pronoun_b: str,
    note: str,
    update: bool = False,
) -> bool:
    rels_file = workspace / ".agents" / "references" / "relationships.md"
    if not rels_file.exists():
        print(f"❌ [ERROR] Không tìm thấy: {rels_file}")
        return False

    # Kiểm tra quy tắc cấm dấu gạch chéo '/' theo style-guide Mục 9
    if "/" in pronoun_a or "/" in pronoun_b:
        print("❌ [ERROR] Vi phạm Quy tắc Mục 9 style-guide.md: Tuyệt đối không dùng dấu gạch chéo '/' ở cột đại từ đối thoại!")
        print("   Mỗi nhân vật chỉ dùng DUY NHẤT một đại từ đối thoại cố định. Biến thể độc thoại đưa vào cột Ghi chú.")
        return False

    content = rels_file.read_text(encoding="utf-8")
    lines = content.splitlines()
    new_row = f"| {speaker_a.strip()} | {speaker_b.strip()} | **{pronoun_a.strip()}** | **{pronoun_b.strip()}** | {note.strip()} |"

    # Kiểm tra trùng lặp
    for idx, line in enumerate(lines):
        if line.startswith("|") and not line.startswith("|---") and not "Người nói" in line:
            cols = [c.strip() for c in line.split("|")[1:-1]]
            if len(cols) >= 2 and speaker_a.strip().lower() == cols[0].lower() and speaker_b.strip().lower() == cols[1].lower():
                if update:
                    lines[idx] = new_row
                    rels_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
                    print("✅ [SUCCESS] Đã cập nhật quan hệ xưng hô trong relationships.md:")
                    print(f"   👉 {new_row}")
                    return True
                print(f"⚠️ [WARN] Quan hệ giữa '{speaker_a}' và '{speaker_b}' đã tồn tại trong bảng!")
                print(f"   👉 Đã có: {line.strip()}")
                return True

    # Tìm vị trí kết thúc bảng quan hệ
    last_table_idx = -1
    for i, line in enumerate(lines):
        if line.strip().startswith("|"):
            last_table_idx = i

    if last_table_idx == -1:
        print("❌ [ERROR] Không tìm thấy bảng quan hệ trong relationships.md")
        return False

    lines.insert(last_table_idx + 1, new_row)

    rels_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"✅ [SUCCESS] Đã thêm quan hệ xưng hô mới vào relationships.md:")
    print(f"   👉 {new_row}")
    return True


def add_glossary(workspace: Path, category_arg: str, jp: str, vi: str, type_or_rank: str, desc: str) -> bool:
    gloss_file = workspace / ".agents" / "references" / "glossary.md"
    if not gloss_file.exists():
        print(f"❌ [ERROR] Không tìm thấy: {gloss_file}")
        return False

    # Xác định category header
    target_header = None
    try:
        cat_num = int(category_arg)
        if cat_num in GLOSSARY_CATEGORIES:
            target_header = GLOSSARY_CATEGORIES[cat_num]
    except ValueError:
        pass

    if not target_header:
        # Tìm theo từ khóa
        arg_lower = category_arg.lower()
        for num, header in GLOSSARY_CATEGORIES.items():
            if arg_lower in header.lower():
                target_header = header
                break

    if not target_header:
        print(f"❌ [ERROR] Không nhận diện được phân mục glossary: '{category_arg}'")
        print("   Vui lòng chọn số từ 1 đến 11:")
        for num, h in GLOSSARY_CATEGORIES.items():
            print(f"   [{num}]: {h}")
        return False

    content = gloss_file.read_text(encoding="utf-8")
    lines = content.splitlines()

    # Kiểm tra trùng lặp theo từng biến thể khai báo độc lập (không khớp chuỗi con vào giữa câu thần chú dài)
    jp_norm = re.sub(r'\s+', '', jp.strip()).lower()
    vi_norm = vi.strip().lower()
    for line in lines:
        if line.startswith("|") and not line.startswith("|---") and not "Tên gốc" in line:
            cols = [c.strip() for c in line.split("|")[1:-1]]
            if len(cols) >= 2:
                existing_jp = _declared_jp_variants(cols[0], split_parens=False)
                existing_vi = cols[1].strip().lower().replace("*", "")
                if jp_norm in existing_jp or vi_norm == existing_vi:
                    print(f"⚠️ [WARN] Thuật ngữ '{jp} / {vi}' đã tồn tại trong glossary!")
                    print(f"   👉 Đã có: {line.strip()}")
                    return True

    # Tìm vị trí của target_header và bảng tương ứng
    header_idx = -1
    for i, line in enumerate(lines):
        if line.strip().startswith(target_header) or (target_header in line.strip()):
            header_idx = i
            break

    if header_idx == -1:
        print(f"❌ [ERROR] Không tìm thấy tiêu đề phân mục: {target_header}")
        return False

    # Tìm dòng cuối cùng của bảng thuộc phân mục này (dòng '|' trước khi gặp '## ' tiếp theo)
    insert_idx = -1
    for i in range(header_idx + 1, len(lines)):
        line_str = lines[i].strip()
        if line_str.startswith("## "):
            break
        if line_str.startswith("|"):
            insert_idx = i

    if insert_idx == -1:
        # Nếu chưa có bảng dưới header
        insert_idx = header_idx + 1

    new_row = f"| {jp.strip()} | **{vi.strip()}** | {type_or_rank.strip()} | {desc.strip()} |"
    lines.insert(insert_idx + 1, new_row)

    gloss_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"✅ [SUCCESS] Đã thêm thuật ngữ mới vào {target_header}:")
    print(f"   👉 {new_row}")
    return True


def _locate_single_row(workspace: Path, target: str, match_query: str):
    """Định vị chính xác 1 dòng trong characters.md hoặc glossary.md theo tên gốc JP hoặc tên chuẩn VI."""
    ref_dir = workspace / ".agents" / "references"
    if target == "character":
        target_file = ref_dir / "characters.md"
        header_skip = "Tên gốc"
        split_parens = True
    elif target == "glossary":
        target_file = ref_dir / "glossary.md"
        header_skip = "Tên gốc"
        split_parens = False
    else:
        print(f"❌ [ERROR] Target không hợp lệ: {target}")
        return None

    if not target_file.exists():
        print(f"❌ [ERROR] Không tìm thấy: {target_file}")
        return None

    lines = target_file.read_text(encoding="utf-8").splitlines()
    q_norm = re.sub(r'\s+', '', match_query.strip()).lower()
    q_lower = match_query.strip().lower()

    exact_hits = []
    partial_hits = []
    for idx, line in enumerate(lines):
        s = line.strip()
        if not s.startswith("|") or s.startswith("|---") or header_skip in s:
            continue
        cols = [c.strip() for c in s.split("|")[1:-1]]
        if len(cols) < 2:
            continue
        jp_vars = _declared_jp_variants(cols[0], split_parens=split_parens)
        vi_clean = cols[1].replace("*", "").strip()
        vi_vars = _declared_jp_variants(vi_clean, split_parens=True)
        if q_norm in jp_vars or q_norm in vi_vars or q_lower == vi_clean.lower():
            exact_hits.append((idx, cols))
        elif q_lower in cols[0].lower() or q_lower in vi_clean.lower():
            partial_hits.append((idx, cols))

    candidates = exact_hits if exact_hits else partial_hits
    if not candidates:
        print(f"❌ [ERROR] Không tìm thấy mục '{match_query}' trong {target_file.name}.")
        return None
    if len(candidates) > 1:
        print(f"❌ [ERROR] Có {len(candidates)} mục khớp '{match_query}' trong {target_file.name}; hãy chỉ định từ khóa chính xác hơn:")
        for _, cols in candidates[:5]:
            print(f"   • {cols[0]} ➔ {cols[1]}")
        return None

    row_idx, cols = candidates[0]
    return target_file, lines, row_idx, cols, split_parens


def add_alias(
    workspace: Path,
    target: str,
    match_query: str,
    add_jp: str = "",
    add_vi: str = "",
) -> bool:
    """Bổ sung cách gọi / bí danh mới (JP hoặc VI) vào dòng nhân vật hoặc thuật ngữ đã có."""
    if not add_jp.strip() and not add_vi.strip():
        print("❌ [ERROR] Cần truyền ít nhất --add-jp hoặc --add-vi.")
        return False

    located = _locate_single_row(workspace, target, match_query)
    if not located:
        return False
    target_file, lines, row_idx, cols, split_parens = located
    changed = False

    if add_jp.strip():
        new_jp = add_jp.strip()
        new_jp_norm = re.sub(r'\s+', '', new_jp).lower()
        existing_jp_vars = _declared_jp_variants(cols[0], split_parens=split_parens)
        if new_jp_norm in existing_jp_vars:
            print(f"⚠️ [WARN] Cách gọi JP '{new_jp}' đã có sẵn trong: {cols[0]}")
        else:
            cols[0] = f"{cols[0]} / {new_jp}"
            changed = True

    if add_vi.strip():
        new_vi = add_vi.strip()
        raw_vi = cols[1].strip()
        is_bold = len(raw_vi) >= 4 and raw_vi.startswith("**") and raw_vi.endswith("**")
        inner_vi = raw_vi[2:-2].strip() if is_bold else raw_vi
        existing_vi_vars = _declared_jp_variants(inner_vi, split_parens=True)
        if re.sub(r'\s+', '', new_vi).lower() in existing_vi_vars:
            print(f"⚠️ [WARN] Cách gọi VI '{new_vi}' đã có sẵn trong: {inner_vi}")
        else:
            updated_vi = f"{inner_vi} / {new_vi}"
            cols[1] = f"**{updated_vi}**" if is_bold else updated_vi
            changed = True

    if not changed:
        return True

    lines[row_idx] = "| " + " | ".join(cols) + " |"
    target_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"✅ [SUCCESS] Đã bổ sung cách gọi mới vào {target_file.name}:")
    print(f"   👉 {lines[row_idx]}")
    return True


def approve_entity(
    workspace: Path,
    target: str,
    match_query: str,
    new_vi: str = "",
    new_note: str = "",
) -> bool:
    """Chốt tên dịch VI và gỡ nhãn 'chờ duyệt' cho một mục nhân vật hoặc thuật ngữ đã có."""
    located = _locate_single_row(workspace, target, match_query)
    if not located:
        return False
    target_file, lines, row_idx, cols, _ = located
    note_idx = 2 if target == "character" else 3
    if len(cols) <= note_idx:
        print(f"❌ [ERROR] Dòng mục tiêu thiếu cột ghi chú (cần ít nhất {note_idx + 1} cột): {cols}")
        return False

    orig_cols = list(cols)

    if new_vi.strip():
        raw_vi = cols[1].strip()
        is_bold = len(raw_vi) >= 4 and raw_vi.startswith("**") and raw_vi.endswith("**")
        clean_vi = new_vi.strip().strip("*")
        cols[1] = f"**{clean_vi}**" if is_bold else clean_vi

    if new_note.strip():
        cols[note_idx] = new_note.strip()
    else:
        cleaned = re.sub(r'\s*[;,]\s*chờ duyệt[^)]*', '', cols[note_idx], flags=re.IGNORECASE)
        cleaned = re.sub(r'\s*\(\s*chờ duyệt[^)]*\)', '', cleaned, flags=re.IGNORECASE)
        cleaned = re.sub(r'\s*chờ duyệt[^;.)]*[;.]?', '', cleaned, flags=re.IGNORECASE)
        cleaned = re.sub(r'\(\s*\)', '', cleaned)
        cleaned = re.sub(r'\s{2,}', ' ', cleaned).strip()
        cols[note_idx] = cleaned

    if cols == orig_cols:
        print(f"⚠️ [WARN] Mục '{match_query}' trong {target_file.name} không có thay đổi nào (không chứa 'chờ duyệt').")
        return True

    lines[row_idx] = "| " + " | ".join(cols) + " |"
    target_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"✅ [SUCCESS] Đã duyệt và cập nhật mục trong {target_file.name}:")
    print(f"   👉 {lines[row_idx]}")
    return True


def _extract_character_aliases(cols: list[str]) -> set[str]:
    """Tách các tên/bí danh chuẩn từ một dòng trong characters.md để liên kết sang relationships.md."""
    aliases = set()
    generic_skip = {"tôi", "nhân vật chính", "俺", "私", "nhân vật"}
    for col in cols[:2]:
        for part in re.split(r'[/()（）【】\[\]「」『』,，、;；]', col):
            cleaned = part.strip(" *").lower()
            if len(cleaned) >= 2 and cleaned not in generic_skip:
                aliases.add(cleaned)
    return aliases


def _search_single_query_in_loaded(
    query_str: str,
    char_rows: list[list[str]],
    rel_rows: list[list[str]],
    gloss_rows: list[tuple[str, list[str]]],
) -> tuple[list[str], list[str], list[str], set[str]]:
    q_lower = query_str.lower()
    linked_aliases: set[str] = set()
    char_matches: list[str] = []
    for cols in char_rows:
        if any(q_lower in c.lower() for c in cols):
            jp = cols[0] if len(cols) > 0 else ""
            vi = cols[1] if len(cols) > 1 else ""
            role = cols[2] if len(cols) > 2 else ""
            role_short = role if len(role) <= 90 else role[:87].rstrip() + "..."
            char_matches.append(f"  • [characters] {jp} ➔ {vi} | {role_short}")
            linked_aliases.update(_extract_character_aliases(cols))

    rel_matches: list[str] = []
    used_linked: set[str] = set()
    for cols in rel_rows:
        direct_hit = any(q_lower in c.lower() for c in cols)
        speaker_pair = " ".join(cols[:2]).lower()
        alias_hits = [al for al in linked_aliases if al in speaker_pair]
        if direct_hit or alias_hits:
            if not direct_hit:
                used_linked.update(alias_hits)
            spk_a = cols[0] if len(cols) > 0 else ""
            spk_b = cols[1] if len(cols) > 1 else ""
            p_a = cols[2] if len(cols) > 2 else ""
            p_b = cols[3] if len(cols) > 3 else ""
            note = cols[4] if len(cols) > 4 else ""
            note_short = note if len(note) <= 100 else note[:97].rstrip() + "..."
            rel_matches.append(f"  • [relationships] {spk_a} ➔ {spk_b}: xưng {p_a}, gọi {p_b} | {note_short}")

    gloss_matches: list[str] = []
    for cur_cat, cols in gloss_rows:
        if any(q_lower in c.lower() for c in cols):
            jp = cols[0] if len(cols) > 0 else ""
            vi = cols[1] if len(cols) > 1 else ""
            desc = cols[3] if len(cols) > 3 else (cols[2] if len(cols) > 2 else "")
            desc_short = desc if len(desc) <= 95 else desc[:92].rstrip() + "..."
            gloss_matches.append(f"  • [glossary:{cur_cat}] {jp} ➔ {vi} | {desc_short}")

    return char_matches, rel_matches, gloss_matches, used_linked


def _load_entity_tables(workspace: Path):
    ref_dir = workspace / ".agents" / "references"
    char_rows: list[list[str]] = []
    chars_file = ref_dir / "characters.md"
    if chars_file.exists():
        for line in chars_file.read_text(encoding="utf-8").splitlines():
            s = line.strip()
            if s.startswith("|") and not s.startswith("|---") and "Tên gốc" not in line:
                char_rows.append([c.strip() for c in line.split("|")[1:-1]])

    rel_rows: list[list[str]] = []
    rels_file = ref_dir / "relationships.md"
    if rels_file.exists():
        for line in rels_file.read_text(encoding="utf-8").splitlines():
            s = line.strip()
            if s.startswith("|") and not s.startswith("|---") and "Người nói" not in line:
                rel_rows.append([c.strip() for c in line.split("|")[1:-1]])

    gloss_rows: list[tuple[str, list[str]]] = []
    gloss_file = ref_dir / "glossary.md"
    if gloss_file.exists():
        cur_cat = "Chung"
        for line in gloss_file.read_text(encoding="utf-8").splitlines():
            s = line.strip()
            if s.startswith("## "):
                cur_cat = s.replace("## ", "").strip()
                continue
            if s.startswith("|") and not s.startswith("|---") and "Tên gốc" not in line:
                gloss_rows.append((cur_cat, [c.strip() for c in line.split("|")[1:-1]]))

    return char_rows, rel_rows, gloss_rows


def search_entities_batch(workspace: Path, queries: list[str]) -> bool:
    """Tra cứu gọn nhiều từ khóa trên cả 3 bảng, gom các từ khóa chưa có vào 1 dòng duy nhất."""
    clean_queries = [q.strip() for q in queries if q.strip()]
    if not clean_queries:
        print("❌ [ERROR] Vui lòng nhập từ khóa cần tra cứu.")
        return False

    char_rows, rel_rows, gloss_rows = _load_entity_tables(workspace)
    found_any = False
    not_found: list[str] = []

    for q in clean_queries:
        c_hits, r_hits, g_hits, used_linked = _search_single_query_in_loaded(q, char_rows, rel_rows, gloss_rows)
        total = len(c_hits) + len(r_hits) + len(g_hits)
        if total == 0:
            not_found.append(q)
            continue
        found_any = True
        link_note = f" (liên kết: {', '.join(sorted(used_linked))})" if used_linked else ""
        print(f"🔎 '{q}' ({total} kết quả){link_note}:")
        for m in c_hits + r_hits + g_hits:
            print(m)

    if not_found:
        print(f"❌ Chưa có trong database ({len(not_found)}): {', '.join(not_found)}")
    if not found_any:
        print("💡 Thêm thực thể mới: `entity_recorder.py <character|relationship|glossary|alias> ...`")
    return found_any


def search_entities(workspace: Path, query: str) -> bool:
    """Tra cứu nhanh một từ khóa (tiếng Nhật hoặc tiếng Việt) trên cả 3 cơ sở dữ liệu."""
    return search_entities_batch(workspace, [query])


def list_glossary_categories() -> bool:
    print("=" * 80)
    print("📚 DANH SÁCH 11 PHÂN MỤC TRONG GLOSSARY.MD")
    print("=" * 80)
    for cat_num, cat_title in GLOSSARY_CATEGORIES.items():
        clean_title = cat_title.lstrip("#").strip()
        print(f"  [{cat_num:2d}] {clean_title}")
    print("=" * 80)
    print("💡 Cú pháp thêm thuật ngữ:")
    print("   python entity_recorder.py glossary --cat <1-11> --jp \"<từ gốc>\" --vi \"<dịch chuẩn>\" --type \"<loại>\" --desc \"<mô tả>\"")
    print("=" * 80)
    return True


def main():
    parser = argparse.ArgumentParser(description="Entity Recorder - Novel Translator Auto-Record Helper")
    subparsers = parser.add_subparsers(dest="command", help="Loại thực thể cần thêm")

    # 1. Character parser
    char_parser = subparsers.add_parser("character", help="Thêm nhân vật mới vào characters.md")
    char_parser.add_argument("--jp", required=True, help="Tên gốc tiếng Nhật")
    char_parser.add_argument("--vi", required=True, help="Tên chuẩn tiếng Việt")
    char_parser.add_argument("--role", default="", help="Vai trò, bối cảnh")

    # 2. Relationship parser
    rel_parser = subparsers.add_parser("relationship", help="Thêm quan hệ xưng hô mới vào relationships.md")
    rel_parser.add_argument("--a", required=True, help="Người nói (A)")
    rel_parser.add_argument("--b", required=True, help="Người nghe (B)")
    rel_parser.add_argument("--self-a", required=True, help="A tự xưng (duy nhất 1 đại từ, cấm dùng '/')")
    rel_parser.add_argument("--call-b", required=True, help="A gọi B (duy nhất 1 đại từ, cấm dùng '/')")
    rel_parser.add_argument("--note", default="", help="Ghi chú, thái độ, biến thể dẫn chuyện")
    rel_parser.add_argument("--update", action="store_true", help="Cập nhật lại đại từ/ghi chú nếu cặp quan hệ đã tồn tại")

    # 3. Glossary parser
    gloss_parser = subparsers.add_parser("glossary", help="Thêm thuật ngữ mới vào glossary.md")
    gloss_parser.add_argument("-l", "--list", action="store_true", help="Xem danh sách 11 phân mục của glossary.md")
    gloss_parser.add_argument("--cat", help="Số mục (1..11) hoặc tên phân mục")
    gloss_parser.add_argument("--jp", help="Tên gốc tiếng Nhật")
    gloss_parser.add_argument("--vi", help="Dịch chuẩn tiếng Việt")
    gloss_parser.add_argument("--type", default="", help="Phân loại / Cấp bậc")
    gloss_parser.add_argument("--desc", default="", help="Ý nghĩa, bối cảnh & quy chuẩn dịch")

    # 4. Search parser
    search_parser = subparsers.add_parser("search", help="Tra cứu nhanh thực thể trong database (characters, relationships, glossary)")
    search_parser.add_argument("queries", nargs="+", help="Một hoặc nhiều từ khóa tiếng Nhật hoặc tiếng Việt cần tra cứu")

    # 5. Alias parser
    alias_parser = subparsers.add_parser("alias", help="Bổ sung cách gọi / bí danh mới cho nhân vật hoặc thuật ngữ đã tồn tại")
    alias_parser.add_argument("--target", required=True, choices=("character", "glossary"), help="Bảng cần bổ sung: character hoặc glossary")
    alias_parser.add_argument("--match", required=True, help="Tên gốc JP hoặc tên chuẩn VI hiện có để định vị đúng 1 dòng")
    alias_parser.add_argument("--add-jp", default="", help="Cách gọi tiếng Nhật mới cần nối thêm")
    alias_parser.add_argument("--add-vi", default="", help="Cách gọi tiếng Việt mới cần nối thêm (nếu có)")

    # 6. Approve parser
    approve_parser = subparsers.add_parser("approve", help="Chốt tên dịch và gỡ nhãn 'chờ duyệt' cho nhân vật hoặc thuật ngữ")
    approve_parser.add_argument("--target", required=True, choices=("character", "glossary"), help="Bảng cần duyệt: character hoặc glossary")
    approve_parser.add_argument("--match", required=True, help="Tên gốc JP hoặc tên chuẩn VI hiện có để định vị đúng 1 dòng")
    approve_parser.add_argument("--vi", default="", help="Tên chuẩn tiếng Việt cần chốt (tùy chọn nếu giữ nguyên)")
    approve_parser.add_argument("--note", default="", help="Mô tả/ghi chú mới thay thế toàn bộ cột ghi chú (tùy chọn)")

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(1)

    workspace = find_workspace_root()

    if args.command == "character":
        success = add_character(workspace, args.jp, args.vi, args.role)
    elif args.command == "relationship":
        success = add_relationship(workspace, args.a, args.b, args.self_a, args.call_b, args.note, update=args.update)
    elif args.command == "glossary":
        if args.list:
            success = list_glossary_categories()
        else:
            if not args.cat or not args.jp or not args.vi:
                print("❌ [ERROR] Khi thêm thuật ngữ mới, các tham số --cat, --jp, và --vi là bắt buộc.")
                print("💡 Dùng 'python entity_recorder.py glossary -l' để xem danh sách phân mục.")
                sys.exit(1)
            success = add_glossary(workspace, args.cat, args.jp, args.vi, args.type, args.desc)
    elif args.command == "search":
        success = search_entities_batch(workspace, args.queries)
    elif args.command == "alias":
        success = add_alias(workspace, args.target, args.match, args.add_jp, args.add_vi)
    elif args.command == "approve":
        success = approve_entity(workspace, args.target, args.match, args.vi, args.note)
    else:
        success = False

    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()

