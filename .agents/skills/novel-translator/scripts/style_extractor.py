#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Style Extractor Script - Novel Translator
Công cụ tra cứu và trích xuất chi tiết các mục quy chuẩn văn phong từ style-guide.md và expression-guide.md.
Hỗ trợ:
- Xem bảng chỉ mục quy chuẩn văn phong (--list / -l)
- Trích xuất chi tiết theo số hiệu Mục (ví dụ: python style_extractor.py 8 10 hoặc -s 8 10)
"""

import sys
import os
import io
import re
import argparse
import contextlib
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

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent.parent.parent
REFERENCES = PROJECT_ROOT / ".agents" / "references"
STYLE_GUIDE_PATH = REFERENCES / "style-guide.md"
EXPRESSION_GUIDE_PATH = REFERENCES / "expression-guide.md"

STYLE_SUMMARIES = {
    1: "Cấm dấu gạch nối chia cắt từ; dùng biến âm ngọt ngào tự nhiên khi bản gốc thực sự ngọng.",
    2: "Chỉ dùng chữ in hoa toàn bộ khi hét toáng, gầm rú (雄叫び) hoặc phấn khích tột độ bùng nổ âm lượng.",
    3: "Hạn chế dùng 'kẻ' cho người tốt; khi MC ngôi 1 dẫn chuyện dùng đầy đủ 'cô ấy, em ấy, anh ấy, cô ta, anh ta' (tránh 'cô/anh' trơ trọi).",
    4: "Giữ đúng ngôi kể (01-translation-core.md) và giọng tường thuật trung tính (expression-guide.md Mục 2.1).",
    5: "Đổi 『』 thành \"\" khi định danh chính thức, '...' khi lồng trong thoại, bỏ hẳn khi là bổ ngữ thường; thoại nhiều đoạn mở \" đoạn đầu và chỉ đóng \" đoạn kết.",
    6: "Dùng tự nhiên từ láy tiếng Việt khi khớp nghĩa và cường độ gốc (chỉ tránh phóng đại vượt gốc); phiên âm tự nhiên tiếng thở/cười/biểu cảm (Hah, Haa, Haha, Kukuh, Fufun, Ara; ngoại lệ チッ → Chậc); đổi `〜`/`～` thành `~` ASCII (À~) và kéo dài nguyên âm (Uooooooo).",
    7: "Nghĩa tiếng Việt đặt BÊN NGOÀI; ma pháp ngữ cổ đặt BÊN TRONG `(...)`, đổi `ー` thành `-` và `・` trong ngoặc thành khoảng trắng ` `.",
    8: "Dùng Hán-Việt thông dụng cho thuật ngữ Fantasy, đổi Hán-Việt tối nghĩa (鎧竜→Thiết Long); bỏ ruby lặp và bouten `、、`; viết thường thuật ngữ chung giữa câu (giữ hoa tên riêng/tổ chức/danh hiệu/từ ngoại lai Fantasy).",
    9: "Giữ nguyên hậu tố -sama, -san, -kun, -chan, -sensei, -dono cho tên/danh hiệu và cách gọi thân tộc Nhật (Nii-san, Onii-san/chan, Onee-san/chan...) khi gọi trực tiếp trong thoại; cấm 'đại nhân'; ưu tiên ngoại lệ relationships.md (vd 'chị Lam'); gọi tên trực tiếp không chèn đại từ thừa.",
    10: "Giữ nhất quán tên nhân vật theo characters.md / precedent_search.py; tên mới ưu tiên Katakana Romaji chuẩn.",
}


def read_guide(path):
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        sys.exit(f"Không đọc được {path}: {exc}")


def parse_style_sections(content: str, source: str):
    """
    Trích xuất từng mục `## <số>. <Tiêu đề>...` trong tài liệu tham chiếu.
    Trả về dict: { sec_num: { 'num': int, 'title': str, 'body': str } }
    """
    sections = {}
    pattern = re.compile(
        r"(?:^|\n)##\s*(\d+)\.\s*([^\n]+)\n(.*?)(?=(?:\n##\s*\d+\.|\Z))",
        re.DOTALL
    )
    for m in pattern.finditer(content):
        sec_num = int(m.group(1))
        sec_title = m.group(2).strip()
        sec_body = m.group(3).strip()
        sec_body = re.sub(r"(\n---)+\Z", "", sec_body).strip()
        sections[sec_num] = {
            "num": sec_num,
            "source": source,
            "title": f"## {sec_num}. {sec_title}",
            "body": sec_body,
            "summary": STYLE_SUMMARIES.get(sec_num, "") if source == STYLE_GUIDE_PATH.name else ""
        }
    return sections


def load_expression_sections():
    sections = parse_style_sections(read_guide(EXPRESSION_GUIDE_PATH), EXPRESSION_GUIDE_PATH.name)
    if not {1, 2}.issubset(sections):
        sys.exit(f"Thiếu Mục 1 hoặc Mục 2 trong {EXPRESSION_GUIDE_PATH.name}.")
    return sections


TECHNIQUE_HEADING = re.compile(r"^###\s+(\d+\.\d+)\. (.+)$", re.MULTILINE)


def expression_items(sections):
    """Lấy phần nguyên tắc của từng mục và nội dung từng kỹ thuật con."""
    items = {}
    for section in sections.values():
        parts = TECHNIQUE_HEADING.split(section["body"])
        items[str(section["num"])] = f"{section['title']}\n\n{parts[0].strip()}"
        for code, title, body in zip(parts[1::3], parts[2::3], parts[3::3]):
            if code in items:
                sys.exit(f"Mã kỹ thuật bị trùng trong {EXPRESSION_GUIDE_PATH.name}: {code}")
            items[code] = f"### {code}. {title}\n{body.strip()}"
    return items


def _compact_technique_body(body: str) -> str:
    """Rút gọn phần kỹ thuật, giữ tiêu đề và các gạch đầu dòng quy tắc (lược khối ví dụ JP–VI)."""
    out = []
    in_examples = False
    for line in body.splitlines():
        s = line.strip()
        if s.startswith("- **Ví dụ JP–VI:**"):
            in_examples = True
            continue
        if in_examples:
            if s.startswith("### "):
                in_examples = False
            else:
                continue
        if s.startswith("### ") or line.startswith("- **"):
            if "Lỗi bám máy" in s:
                continue
            out.append(line)
    return "\n".join(out)


def print_expression_pack(sections, phase, selected, *, compact: bool = False):
    items = expression_items(sections)

    if phase:
        label = "Chuẩn bị & Dịch chương" if phase == "preflight" else "Audit"
        print(f"# Hướng dẫn diễn đạt — {label}")
    print(f"Nguồn hướng dẫn: {EXPRESSION_GUIDE_PATH.name} (đã tích hợp ví dụ JP–VI).")
    if phase:
        if phase == "preflight":
            print("Học và áp dụng xuyên suốt quá trình tiền kiểm, dịch toàn chương (Pha 2) và rà bản Việt (Pha 3), kể cả với các câu không khóa.")
        else:
            print("Đối chiếu từng đề xuất với JP và cả đoạn VI khi cách ngắt hoặc mức độ biểu cảm còn nghi vấn.")
        for num in sections:
            sec_key = str(num)
            print(f"\n{items[sec_key]}")
            for code, body in items.items():
                if code.startswith(f"{sec_key}."):
                    print(f"\n{_compact_technique_body(body) if compact else body}")
        return

    for code in dict.fromkeys(selected):
        if code not in items:
            sys.exit(f"Không tìm thấy mã kỹ thuật {code} trong {EXPRESSION_GUIDE_PATH.name}.")
        print(f"\n{_compact_technique_body(items[code]) if compact else items[code]}")


def print_style_index(sections: dict):
    print("=" * 95)
    print("📋 BẢNG CHỈ MỤC QUY CHUẨN VĂN PHONG CHI TIẾT (STYLE GUIDE INDEX)")
    print("=" * 95)
    for num, sec in sorted(sections.items()):
        print(f"\n🏷️  {sec['title']}")
        if sec.get("summary"):
            print(f"   💡 Tóm lược : {sec['summary']}")
    print("\n" + "=" * 95)
    print("💡 CÁCH SỬ DỤNG DÀNH CHO MAIN AGENT & SUBAGENT:")
    print("  1. Xem danh mục chỉ mục:      python -B style_extractor.py --list")
    print("  2. Trích xuất chi tiết mục:   python -B style_extractor.py 8 10       (Trích xuất Mục 8 và Mục 10)")
    print("  3. Trích xuất với cờ -s:      python -B style_extractor.py -s 9        (Trích xuất Mục 9 Kính ngữ)")
    print("  4. Nạp hướng dẫn theo pha:  python -B style_extractor.py --phase preflight")
    print("  5. Tra kỹ thuật diễn đạt:   python -B style_extractor.py --technique 1.2 2.1")
    print("=" * 95)


def _compact_style_body(body: str) -> str:
    """Rút gọn nội dung một mục style-guide.md: giữ tiêu đề con và quy tắc lõi, lược khung ví dụ và ngoặc minh họa dài."""
    out: list[str] = []
    skip_example_block = False
    for line in body.splitlines():
        s = line.strip()
        if not s:
            skip_example_block = False
            continue
        if s.startswith(">"):
            continue
        if s.startswith("### "):
            skip_example_block = False
            out.append(line)
            continue
        if re.match(r"^(?:[-*+]\s*)?\*\*Ví dụ(?:\s+điển\s+hình)?\b", s, re.IGNORECASE):
            skip_example_block = True
            continue
        if skip_example_block:
            if not line.startswith(" ") and (re.match(r"^\d+\.\s", s) or s.startswith("- ")):
                skip_example_block = False
            else:
                continue
        if re.match(r"^[+-]\s*(?:Sai|Đúng|Cụm từ gốc|Dịch âm|Chuyển sang)\s*:", s):
            continue
        # Bỏ phần ngoặc minh họa ví dụ dài (>= 20 ký tự) trong chế độ gọn
        cleaned = re.sub(
            r"\s*\((?:[Vv]í dụ|[Vv]d|như|thay vì)[^)]{15,}\)",
            "",
            line,
        )
        out.append(cleaned)
    return "\n".join(out)


def extract_sections(sections: dict, target_nums: list, *, compact: bool = False):
    found = []
    not_found = []
    for num in target_nums:
        if num in sections:
            found.append(sections[num])
        else:
            not_found.append(num)

    if not_found:
        print(f"⚠️  [CẢNH BÁO] Không tìm thấy Mục: {not_found}. Xem các mục của style-guide.md bằng --list.", file=sys.stderr)

    if not found:
        print("❌ Không có mục nào được trích xuất.", file=sys.stderr)
        return

    mode_note = " — chế độ gọn (--compact)" if compact else ""
    print(f"# Trích xuất quy chuẩn văn phong ({len(found)} mục{mode_note})")

    for sec in found:
        print(f"\n📌 {sec['title']} ({sec['source']})")
        if sec.get("summary"):
            print(f"💡 Tóm lược: {sec['summary']}")
        if compact:
            print(_compact_style_body(sec["body"]))
        else:
            print(sec["body"])


def main():
    parser = argparse.ArgumentParser(
        description="Công cụ trích xuất quy chuẩn văn phong và mẫu diễn đạt"
    )
    parser.add_argument(
        "sections",
        nargs="*",
        type=int,
        help="Danh sách số thứ tự các mục cần trích xuất (ví dụ: 8 10)"
    )
    parser.add_argument(
        "-s", "--section",
        nargs="+",
        type=int,
        dest="flag_sections",
        help="Danh sách số thứ tự các mục cần trích xuất (ví dụ: -s 8 10)"
    )
    parser.add_argument(
        "-l", "--list",
        action="store_true",
        help="Xem bảng chỉ mục quy chuẩn văn phong"
    )
    parser.add_argument(
        "--compact",
        action="store_true",
        help="In gọn bỏ ví dụ mở rộng"
    )
    parser.add_argument(
        "-o", "--out",
        help="Ghi kết quả ra tệp Markdown để đọc trọn vẹn bằng công cụ đọc file"
    )

    expression_options = parser.add_mutually_exclusive_group()
    expression_options.add_argument("--phase", choices=("preflight", "audit"), help="Nạp nguyên tắc và mẫu theo pha")
    expression_options.add_argument("--technique", nargs="+", help="Tra mã kỹ thuật kèm mẫu, ví dụ 1.2 2.1")

    args = parser.parse_args()

    def run_output():
        if args.phase or args.technique:
            if args.sections or args.flag_sections or args.list:
                parser.error("--phase hoặc --technique dùng riêng với số mục và --list")
            print_expression_pack(load_expression_sections(), args.phase, args.technique, compact=args.compact)
            return

        sections = parse_style_sections(read_guide(STYLE_GUIDE_PATH), STYLE_GUIDE_PATH.name)

        if args.list or (not args.sections and not args.flag_sections):
            print_style_index(sections)
            return

        target_nums = []
        if args.sections:
            target_nums.extend(args.sections)
        if args.flag_sections:
            target_nums.extend(args.flag_sections)

        # Loại bỏ trùng lặp giữ nguyên thứ tự
        target_nums = list(dict.fromkeys(target_nums))
        extract_sections(sections, target_nums, compact=args.compact)

    if args.out:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            run_output()
        content = buf.getvalue()
        out_path = Path(args.out).resolve()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(content, encoding="utf-8")
        print(f"✅ Đã xuất hướng dẫn văn phong ({len(content.encode('utf-8')):,} bytes) tới: {out_path}")
    else:
        run_output()


if __name__ == "__main__":
    main()

