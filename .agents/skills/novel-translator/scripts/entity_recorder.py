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


def add_character(workspace: Path, jp: str, vi: str, role: str) -> bool:
    chars_file = workspace / ".agents" / "references" / "characters.md"
    if not chars_file.exists():
        print(f"❌ [ERROR] Không tìm thấy: {chars_file}")
        return False

    content = chars_file.read_text(encoding="utf-8")
    lines = content.splitlines()

    # Kiểm tra trùng lặp
    for line in lines:
        if line.startswith("|") and not line.startswith("|---") and not "Tên gốc" in line:
            cols = [c.strip() for c in line.split("|")[1:-1]]
            if cols and (jp.strip() in cols[0] or vi.strip().lower() == cols[1].strip().lower()):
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


def add_relationship(workspace: Path, speaker_a: str, speaker_b: str, pronoun_a: str, pronoun_b: str, note: str) -> bool:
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

    # Kiểm tra trùng lặp
    for line in lines:
        if line.startswith("|") and not line.startswith("|---") and not "Người nói" in line:
            cols = [c.strip() for c in line.split("|")[1:-1]]
            if len(cols) >= 2 and speaker_a.strip().lower() == cols[0].lower() and speaker_b.strip().lower() == cols[1].lower():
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

    new_row = f"| {speaker_a.strip()} | {speaker_b.strip()} | **{pronoun_a.strip()}** | **{pronoun_b.strip()}** | {note.strip()} |"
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

    # Kiểm tra trùng lặp trên toàn bộ file
    for line in lines:
        if line.startswith("|") and not line.startswith("|---") and not "Tên gốc" in line:
            cols = [c.strip() for c in line.split("|")[1:-1]]
            if cols and (jp.strip() in cols[0] or vi.strip().lower() == cols[1].strip().lower().replace("*", "")):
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


def search_entities(workspace: Path, query: str) -> bool:
    """
    Tra cứu nhanh một từ khóa (tiếng Nhật hoặc tiếng Việt) trên cả 3 cơ sở dữ liệu:
    characters.md, relationships.md và glossary.md mà không cần AI mở đọc file thủ công.
    """
    query_str = query.strip()
    if not query_str:
        print("❌ [ERROR] Vui lòng nhập từ khóa cần tra cứu.")
        return False

    q_lower = query_str.lower()
    ref_dir = workspace / ".agents" / "references"
    total_found = 0
    linked_aliases = set()

    print("=" * 80)
    print(f"🔍 KẾT QUẢ TRA CỨU CƠ SỞ DỮ LIỆU THỰC THỂ: '{query_str}'")
    print("=" * 80)

    # 1. Tìm trong characters.md
    chars_file = ref_dir / "characters.md"
    if chars_file.exists():
        char_matches = []
        for line in chars_file.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith("|") and not line.strip().startswith("|---") and not "Tên gốc" in line:
                cols = [c.strip() for c in line.split("|")[1:-1]]
                if any(q_lower in c.lower() for c in cols):
                    jp = cols[0] if len(cols) > 0 else ""
                    vi = cols[1] if len(cols) > 1 else ""
                    role = cols[2] if len(cols) > 2 else ""
                    char_matches.append(f"  • {jp:<20} ➔ {vi:<30} | {role}")
                    linked_aliases.update(_extract_character_aliases(cols))

        if char_matches:
            print(f"\n👤 [NHÂN VẬT - characters.md] ({len(char_matches)} kết quả):")
            for m in char_matches:
                print(m)
            total_found += len(char_matches)

    # 2. Tìm trong relationships.md (trực tiếp hoặc qua liên kết tên chuẩn từ characters.md)
    rels_file = ref_dir / "relationships.md"
    if rels_file.exists():
        rel_matches = []
        used_linked = set()
        for line in rels_file.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith("|") and not line.strip().startswith("|---") and not "Người nói" in line:
                cols = [c.strip() for c in line.split("|")[1:-1]]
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
                    rel_matches.append(f"  • {spk_a} ➔ {spk_b}: xưng {p_a}, gọi {p_b} | {note}")

        if rel_matches:
            link_note = f" (kèm liên kết tên chuẩn từ characters.md: {', '.join(sorted(used_linked))})" if used_linked else ""
            print(f"\n🤝 [XƯNG HÔ - relationships.md] ({len(rel_matches)} kết quả){link_note}:")
            for m in rel_matches:
                print(m)
            total_found += len(rel_matches)

    # 3. Tìm trong glossary.md
    gloss_file = ref_dir / "glossary.md"
    if gloss_file.exists():
        gloss_matches = []
        cur_cat = "Chung"
        for line in gloss_file.read_text(encoding="utf-8").splitlines():
            l_strip = line.strip()
            if l_strip.startswith("## "):
                cur_cat = l_strip.replace("## ", "").strip()
                continue
            if l_strip.startswith("|") and not l_strip.startswith("|---") and not "Tên gốc" in line:
                cols = [c.strip() for c in line.split("|")[1:-1]]
                if any(q_lower in c.lower() for c in cols):
                    jp = cols[0] if len(cols) > 0 else ""
                    vi = cols[1] if len(cols) > 1 else ""
                    desc = cols[3] if len(cols) > 3 else (cols[2] if len(cols) > 2 else "")
                    gloss_matches.append(f"  • [{cur_cat}] {jp} ➔ {vi} | {desc}")

        if gloss_matches:
            print(f"\n📖 [THUẬT NGỮ - glossary.md] ({len(gloss_matches)} kết quả):")
            for m in gloss_matches:
                print(m)
            total_found += len(gloss_matches)

    print("\n" + "=" * 80)
    if total_found == 0:
        print(f"❌ Không tìm thấy thực thể nào khớp với từ khóa '{query_str}'.")
        print("💡 Gợi ý: Kiểm tra lại chính tả hoặc thêm thực thể mới qua: python entity_recorder.py <character|relationship|glossary>")
        print("=" * 80)
        return False
    else:
        print(f"✅ Đã tìm thấy tổng cộng {total_found} thực thể phù hợp.")
        print("=" * 80)
        return True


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

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(1)

    workspace = find_workspace_root()

    if args.command == "character":
        success = add_character(workspace, args.jp, args.vi, args.role)
    elif args.command == "relationship":
        success = add_relationship(workspace, args.a, args.b, args.self_a, args.call_b, args.note)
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
        results = [search_entities(workspace, q) for q in args.queries]
        success = any(results)
    else:
        success = False

    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()

