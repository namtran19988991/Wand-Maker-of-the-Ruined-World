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
LEGACY_EXPRESSION_SECTIONS = {"11": 1, "12": 2}

STYLE_SUMMARIES = {
    1: "Cấm dấu gạch nối chia cắt từ; dùng biến âm ngọt ngào tự nhiên khi bản gốc thực sự ngọng.",
    2: "Chỉ dùng chữ in hoa toàn bộ khi hét toáng, gầm rú (雄叫び) hoặc phấn khích tột độ bùng nổ âm lượng.",
    3: "Hạn chế dùng 'kẻ' cho người tốt; ngôi 3 dùng đầy đủ 'cô ấy, anh ấy, cô ta, anh ta'; bài trừ lạm dụng từ 'lũ'.",
    4: "Bám sát sự mộc mạc nguyên tác; tuyệt đối không tự thêm tính từ hoa mỹ, đao to búa lớn hay trạng từ tâm lý.",
    5: "Đổi 『』 thành ngoặc kép khi định danh chính thức (bỏ hẳn nếu là bổ ngữ thường); thoại kéo dài nhiều đoạn chỉ mở \" ở đoạn đầu và đóng \" ở đoạn kết thúc.",
    6: "Giữ từ láy từ điển đúng nghĩa gốc; cấm từ láy tu từ tự bịa; giữ phiên âm biểu cảm (Chậc, Ara, Kukuh...); đổi `〜`/`～` thành `~` ASCII (À~) và kéo dài chữ cái cho tiếng hô ngân dài (Uooooooo).",
    7: "Nghĩa tiếng Việt đặt BÊN NGOÀI; ma pháp ngữ cổ đặt BÊN TRONG `(...)`, đổi `ー` thành `-` và `・` trong ngoặc thành khoảng trắng ` `.",
    8: "Chọn từ đúng tầng sắc thái; chỉ dùng Hán-Việt thông dụng cho thuật ngữ Fantasy; bỏ ruby/furigana lặp trong văn xuôi; tránh Hán-Việt cổ/tối nghĩa.",
    9: "Giữ nguyên hậu tố -sama, -san, -kun, -chan, -sensei cho cả tên và danh hiệu; cấm dịch '様' thành 'đại nhân'.",
    10: "Giữ nguyên và nhất quán tên nhân vật; tra cứu chương trước nếu là nhân vật mới; ưu tiên Katakana Romaji.",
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
SAMPLE_LINKS = re.compile(r"^(?:- )?\*\*Mẫu (đối chiếu|nạp theo pha):\*\*\s+(.+)$", re.MULTILINE)


def linked_ids(body, kind):
    return [
        code.upper()
        for label, value in SAMPLE_LINKS.findall(body)
        if label == kind
        for code in re.findall(r"\x60([^\x60]+)\x60", value)
    ]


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


def resolve_technique_code(code):
    section, dot, subcode = code.partition(".")
    return f"{LEGACY_EXPRESSION_SECTIONS.get(section, section)}{dot}{subcode}"


def _compact_technique_body(body: str) -> str:
    """Rút gọn phần phân tích dài của kỹ thuật, giữ tiêu đề, dấu hiệu, cách xử lý và mã mẫu."""
    out = []
    for line in body.splitlines():
        s = line.strip()
        if s.startswith("### ") or any(
            k in s for k in ("Dấu hiệu nhận diện", "Cách xử lý", "Kỹ thuật xử lý", "Mẫu đối chiếu")
        ):
            out.append(line)
    return "\n".join(out)


def print_expression_pack(sections, phase, selected, *, compact: bool = False):
    from sample_extractor import index_sample_examples, load_human_samples, parse_sections

    examples = index_sample_examples(parse_sections(load_human_samples()), syntax_only=True)
    items = expression_items(sections)
    mappings = {}
    for code, body in items.items():
        ids = linked_ids(body, "đối chiếu")
        phase_ids = linked_ids(body, "nạp theo pha")
        if not ids:
            sys.exit(f"{EXPRESSION_GUIDE_PATH.name} Mục {code} thiếu mã mẫu đối chiếu.")
        if "." not in code and not phase_ids:
            sys.exit(f"Mục {code} thiếu mã mẫu nạp theo pha.")
        if not set(phase_ids).issubset(ids):
            sys.exit(f"Mẫu nạp theo pha phải có trong dòng mẫu đối chiếu của Mục {code}.")
        for sample in ids:
            if sample not in examples:
                sys.exit(f"{EXPRESSION_GUIDE_PATH.name} Mục {code} dẫn tới mẫu chưa có: {sample}.")
        mappings[code] = ids

    if phase:
        label = "Chuẩn bị & Dịch chương" if phase == "preflight" else "Audit"
        print(f"# Hướng dẫn diễn đạt — {label}")
    print(f"Nguồn hướng dẫn: {EXPRESSION_GUIDE_PATH.name}. Nguồn mẫu: human-samples.md.")
    if phase:
        if phase == "preflight":
            print("Học và áp dụng xuyên suốt quá trình tiền kiểm, dịch toàn chương (Pha 2) và rà bản Việt (Pha 3), kể cả với các câu không khóa. Tự chọn mã mẫu phù hợp để xem ví dụ JP-VI bằng sample_extractor.py -s <mã> --syntax.")
        else:
            print("Đối chiếu từng đề xuất với JP và cả đoạn VI. Tự chọn mã mẫu phù hợp để xem ví dụ JP-VI bằng sample_extractor.py -s <mã> --syntax khi cách ngắt hoặc mức độ biểu cảm còn nghi vấn.")
        for num in sections:
            sec_key = str(num)
            print(f"\n{items[sec_key]}")
            if not compact:
                for sample in linked_ids(items[sec_key], "nạp theo pha"):
                    print(f"\n📌 human-samples.md Mục {sample}\n{examples[sample]}")
            for code, body in items.items():
                if code.startswith(f"{sec_key}."):
                    print(f"\n{_compact_technique_body(body) if compact else body}")
        print("\n## Tra ví dụ chi tiết từ human-samples.md")
        print("- Dùng `python -B .agents/skills/novel-translator/scripts/sample_extractor.py -s <mã_mẫu> --syntax` để xem ví dụ JP-VI cho các kỹ thuật khớp với chương.")
        print("- Hoặc dùng `python -B .agents/skills/novel-translator/scripts/style_extractor.py --technique <mã>` để xem gộp kỹ thuật và toàn bộ mẫu đối chiếu.")
        return

    for code in dict.fromkeys(map(resolve_technique_code, selected)):
        if code not in items:
            sys.exit(f"Không tìm thấy mã kỹ thuật {code} trong {EXPRESSION_GUIDE_PATH.name}.")
        print(f"\n{_compact_technique_body(items[code]) if compact else items[code]}")
        if not compact:
            for sample in mappings[code]:
                print(f"\n📌 human-samples.md Mục {sample}\n{examples[sample]}")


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
    print("  5. Tra kỹ thuật và mẫu:     python -B style_extractor.py --technique 1.2 2.1")
    print("=" * 95)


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

    print(f"# Trích xuất quy chuẩn văn phong ({len(found)} mục)")

    for sec in found:
        print(f"\n📌 {sec['title']} ({sec['source']})")
        if sec.get("summary"):
            print(f"💡 Tóm lược: {sec['summary']}")
        if compact:
            body_lines = [l for l in sec["body"].splitlines() if l.strip()]
            print("\n".join(body_lines))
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
        legacy_sections = {
            num: LEGACY_EXPRESSION_SECTIONS[str(num)]
            for num in target_nums if str(num) in LEGACY_EXPRESSION_SECTIONS
        }
        if legacy_sections:
            expression_sections = load_expression_sections()
            sections.update({old: expression_sections[new] for old, new in legacy_sections.items()})
        extract_sections(sections, target_nums, compact=args.compact)

    if args.out:
        if args.phase or args.technique:
            import sample_extractor  # noqa: F401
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

