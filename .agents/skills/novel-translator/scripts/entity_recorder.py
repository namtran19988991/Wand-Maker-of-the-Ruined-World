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
        if line_str.startswith("## ") and not "Hệ Thống" in line_str:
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
    gloss_parser.add_argument("--cat", required=True, help="Số mục (1..11) hoặc tên phân mục")
    gloss_parser.add_argument("--jp", required=True, help="Tên gốc tiếng Nhật")
    gloss_parser.add_argument("--vi", required=True, help="Dịch chuẩn tiếng Việt")
    gloss_parser.add_argument("--type", default="", help="Phân loại / Cấp bậc")
    gloss_parser.add_argument("--desc", default="", help="Ý nghĩa, bối cảnh & quy chuẩn dịch")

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
        success = add_glossary(workspace, args.cat, args.jp, args.vi, args.type, args.desc)
    else:
        success = False

    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()

