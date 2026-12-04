#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
sample_extractor.py
Công cụ trích xuất ví dụ mẫu văn phong và nguyên lý gọt câu từ human-samples.md.
Hỗ trợ:
- Xem danh mục Bảng Điều Hướng Phân Nhóm Bối Cảnh (--list / -l)
- Trích xuất chi tiết các bài mẫu theo Nhóm Bối Cảnh (ví dụ: sample_extractor.py 1 2)
- Trích xuất chi tiết theo số hiệu Mục (ví dụ: sample_extractor.py -s 4 5)
"""

import sys
import re
from pathlib import Path

# Đảm bảo in UTF-8 trên Windows console
if sys.platform == "win32":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent.parent.parent
HUMAN_SAMPLES_PATH = PROJECT_ROOT / ".agents" / "references" / "human-samples.md"


def load_human_samples():
    if not HUMAN_SAMPLES_PATH.exists():
        print(f"❌ Không tìm thấy file: {HUMAN_SAMPLES_PATH}", file=sys.stderr)
        sys.exit(1)
    return HUMAN_SAMPLES_PATH.read_text(encoding="utf-8")


def parse_taxonomy(content):
    """
    Trích xuất bảng Taxonomy từ human-samples.md.
    Trả về dict: { group_num: { 'name': ..., 'desc': ..., 'sections': [int, ...] } }
    """
    groups = {}
    row_pattern = re.compile(
        r"\|\s*\*\*Nhóm\s*(\d+)[:\s]*(.*?)\*\*\s*\|\s*(.*?)\s*\|\s*([^|\n]+)\|",
        re.IGNORECASE,
    )
    for m in row_pattern.finditer(content):
        g_num = int(m.group(1))
        g_title = m.group(2).strip()
        g_desc = m.group(3).strip()
        sec_str = m.group(4)
        secs = [int(s) for s in re.findall(r"\b(\d+)\b", sec_str)]
        groups[g_num] = {
            "num": g_num,
            "name": f"Nhóm {g_num}: {g_title}",
            "desc": g_desc,
            "sections": secs,
        }
    return groups


def parse_sections(content):
    """
    Trích xuất từng mục `## <số>. <Tiêu đề>...` trong file.
    Trả về dict: { sec_num: { 'title': ..., 'content': ... } }
    """
    sections = {}
    pattern = re.compile(
        r"(^|\n)##\s*(\d+)\.\s*([^\n]+)\n(.*?)(?=(\n##\s*\d+\.|\Z))",
        re.DOTALL,
    )
    for m in pattern.finditer(content):
        sec_num = int(m.group(2))
        sec_title = m.group(3).strip()
        sec_body = m.group(4).strip()
        # Loại bỏ các dấu phân cách --- ở cuối nếu có
        sec_body = re.sub(r"(\n---)+\Z", "", sec_body).strip()
        sections[sec_num] = {
            "num": sec_num,
            "title": f"## {sec_num}. {sec_title}",
            "body": sec_body,
        }
    return sections


SAMPLE_ID = r"\d+[A-Z]?(?:\.\d+)?"
SAMPLE_ANCHOR = re.compile(
    rf"^(?:###\s+[^\n]*?\[(?P<heading>{SAMPLE_ID})\]|"
    rf"(?P<indent>[ \t]*)(?:[-*+]|\d+\.)\s+\*\*\[(?P<point>{SAMPLE_ID})\])",
    re.IGNORECASE,
)
LIST_ITEM = re.compile(r"^([ \t]*)(?:[-*+]|\d+\.)\s+")


def index_sample_examples(sections, syntax_only=False):
    """Lập chỉ mục các phân mục như 17A và điểm phân tích như 17A.2."""
    examples = {}
    for section in sections.values():
        lines = section["body"].splitlines()
        for start, line in enumerate(lines):
            anchor = SAMPLE_ANCHOR.match(line)
            if not anchor:
                continue
            code = (anchor["heading"] or anchor["point"]).upper()
            indent = anchor["indent"]
            end = start + 1
            while end < len(lines):
                following = lines[end]
                if following.startswith("### ") or following.strip() == "---":
                    break
                sibling = LIST_ITEM.match(following)
                if indent is not None and sibling and len(sibling[1]) <= len(indent):
                    break
                end += 1
            if code in examples:
                sys.exit(f"Mã mẫu bị trùng trong human-samples.md: {code}")
            body = "\n".join(lines[start:end]).strip()
            if syntax_only and indent is None:
                body = extract_syntax_insights(section["num"], body)
            examples[code] = body
    return examples


def print_special_guide(title, body):
    if not body:
        return
    print("=" * 95)
    print(f"📖 {title.upper()}")
    print("=" * 95)
    print(body)
    print("\n" + "=" * 95)


def shorten_label(text: str, limit: int = 105) -> str:
    text = re.sub(r"\s+", " ", text).strip().rstrip(":：")
    if len(text) <= limit:
        return text
    return text[: limit - 1].rstrip() + "…"


def collect_expression_covered_codes(expression_sections) -> set[str]:
    """Xác định các mã tiểu mục đã có ví dụ minh họa trực tiếp trong expression-guide.md."""
    covered: set[str] = set()
    jp_span = re.compile(r"[ぁ-んァ-ン一-龯々〜～]{10,}")
    technique_heading = re.compile(r"^###\s+(\d+\.\d+)\.\s+[^\n]+$", re.MULTILINE)
    sample_links = re.compile(r"^(?:- )?\*\*Mẫu (đối chiếu|nạp theo pha):\*\*\s+(.+)$", re.MULTILINE)

    for section in expression_sections.values():
        body = section["body"]
        for label, value in sample_links.findall(body):
            if label == "nạp theo pha":
                covered.update(c.upper() for c in re.findall(r"`([^`]+)`", value))

        parts = technique_heading.split(body)
        for code, tech_body in zip(parts[1::2], parts[3::2] if False else parts[2::2]):
            # Có ví dụ JP đủ dài hoặc ví dụ đối chiếu cụ thể trong thân tiểu mục
            has_jp_example = bool(jp_span.search(tech_body))
            if has_jp_example:
                for label, value in sample_links.findall(tech_body):
                    if label == "đối chiếu":
                        covered.update(c.upper() for c in re.findall(r"`([^`]+)`", value))
    return covered


def print_sample_index(sections, expression_sections, special_title=None):
    """In mục lục 2 tầng gọn nhẹ toàn bộ mục và tiểu mục trong human-samples.md."""
    covered_codes = collect_expression_covered_codes(expression_sections)
    sub_pattern = re.compile(
        r"^(?:[ \t]*)(?:[-*+]|\d+\.)\s+\*\*\[(?P<code>\d+[A-Z]?\.\d+)\]\s*(?P<title>[^*\n]+?)\*\*",
        re.IGNORECASE,
    )

    print("=" * 95)
    print("📋 MỤC LỤC TIỂU MỤC MẪU JP–VI (human-samples.md)")
    print("=" * 95)

    for s_num in sorted(sections):
        sec = sections[s_num]
        clean_title = re.sub(r"^##\s*\d+\.\s*", "", sec["title"]).strip()
        clean_title = re.sub(r"\s*\([^)]*Chương[^)]*\)\s*$", "", clean_title, flags=re.IGNORECASE).strip()
        print(f"\n📌 Mục {s_num}: {clean_title}")
        for line in sec["body"].splitlines():
            m = sub_pattern.match(line)
            if not m:
                continue
            code = m.group("code").upper()
            title = shorten_label(m.group("title"))
            tag = " [đã có ở expression-guide]" if code in covered_codes else ""
            print(f"  - [{code}] {title}{tag}")

    if special_title:
        print(f"\n🧭 HƯỚNG DẪN ĐẶC THÙ: {special_title} (xem bằng: -r)")

    print("\n" + "=" * 95)
    print("💡 CÁCH SỬ DỤNG:")
    print("  1. Tra tiểu mục khớp chương: python -B .agents/skills/novel-translator/scripts/sample_extractor.py -s 1.2 4.1 18.1 --syntax")
    print("  2. Xem quy tắc nhịp:         python -B .agents/skills/novel-translator/scripts/sample_extractor.py -r")
    print("  3. Bộ chuẩn Audit (BTV):     python -B .agents/skills/novel-translator/scripts/sample_extractor.py --audit")
    print("=" * 95)


AUDIT_SAMPLE_SECTIONS = [3, 8, 15, 17, 19, 21]


def extract_syntax_insights(sec_num: int, sec_body: str) -> str:
    """Trích xuất phần phân tích kỹ thuật cú pháp (lọc bỏ đoạn văn truyện dễ gây nhiễm mẫu)."""
    if sec_num == 15:
        return sec_body

    lines = sec_body.splitlines()
    blocks = []
    current_heading = ""
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if stripped.startswith("### Bài học rút ra"):
            captured = [line]
            i += 1
            while i < len(lines):
                nxt = lines[i].strip()
                if nxt.startswith("### ") or nxt == "---":
                    break
                captured.append(lines[i])
                i += 1
            blocks.append("\n".join(x for x in captured if x is not None).strip())
            continue
        if stripped.startswith("### "):
            current_heading = stripped
        elif stripped.startswith("- **Điểm sáng"):
            captured = [current_heading] if current_heading else []
            captured.append(line)
            i += 1
            while i < len(lines):
                nxt = lines[i].strip()
                if nxt.startswith("### ") or nxt == "---":
                    break
                captured.append(lines[i])
                i += 1
            blocks.append("\n".join(x for x in captured if x is not None).strip())
            continue
        i += 1

    return "\n\n".join(blocks).strip() if blocks else sec_body


def print_audit_pack(sections, expression_sections):
    """Xuất hướng dẫn diễn đạt và các mẫu đối chiếu cho BTV."""
    print("=" * 95)
    print("🛡️ HƯỚNG DẪN CÚ PHÁP, NHỊP CÂU VÀ SẮC THÁI CHO AUDIT")
    print("👉 Đối chiếu cách đặt vế, ngắt câu và mức độ biểu cảm với đoạn JP đang rà.")
    print("👉 TUYỆT ĐỐI KHÔNG sao chép từ lóng, thành ngữ hay khẩu ngữ cá biệt sang proposed_text.")
    print("=" * 95)

    for guide_section in expression_sections.values():
        print_special_guide(guide_section["title"].lstrip("# "), guide_section["body"])

    for s_num in AUDIT_SAMPLE_SECTIONS:
        if s_num not in sections:
            continue
        sec = sections[s_num]
        insight = extract_syntax_insights(s_num, sec["body"])
        print(f"\n{'━'*80}")
        print(f"📌 KỸ THUẬT MỤC {s_num}: {sec['title']}")
        print(f"{'━'*80}\n")
        print(insight)
        print()


def print_sections(sec_nums, sections, groups=None, syntax_only=False):
    if not sec_nums:
        print("⚠️ Không tìm thấy bài mẫu nào tương ứng.")
        return

    print("=" * 80)
    mode_note = " (CHỈ PHẦN KỸ THUẬT CÚ PHÁP)" if syntax_only else ""
    print(f"📖 TRÍCH XUẤT CÁC BÀI MẪU CHUẨN NGƯỜI DỊCH ({len(sec_nums)} MỤC){mode_note}")
    print("=" * 80)

    for i, s_num in enumerate(sec_nums, start=1):
        if s_num not in sections:
            print(f"\n⚠️ Mục {s_num}: Không tìm thấy nội dung trong human-samples.md.")
            continue

        sec = sections[s_num]
        body = extract_syntax_insights(s_num, sec["body"]) if syntax_only else sec["body"]
        print(f"\n{'━'*80}")
        print(f"📌 BÀI MẪU {i}: {sec['title']}")
        print(f"{'━'*80}\n")
        print(body)
        print()


def main():
    content = load_human_samples()
    groups = parse_taxonomy(content)
    sections = parse_sections(content)
    args = sys.argv[1:]
    syntax_only = "--syntax" in args

    if not args or any(flag in args for flag in ("--rhythm", "-r", "--audit", "--list", "-l")):
        from style_extractor import load_expression_sections

        expression_sections = load_expression_sections()
        rhythm = expression_sections[1]
        rhythm_title = rhythm["title"].lstrip("# ")
        if "--rhythm" in args or "-r" in args:
            print_special_guide(rhythm_title, rhythm["body"])
        elif "--audit" in args:
            print_audit_pack(sections, expression_sections)
        else:
            print_sample_index(sections, expression_sections, rhythm_title)
        return

    if "--sections" in args or "-s" in args:
        ids = [
            part.upper()
            for arg in args if arg not in ("--sections", "-s", "--syntax")
            for part in arg.replace(",", " ").split()
        ]
        if not ids:
            sys.exit("Cần chỉ định mục hoặc mã ví dụ, chẳng hạn -s 17 21.1 --syntax.")
        if all(code.isdigit() for code in ids):
            print_sections([int(code) for code in ids], sections, groups, syntax_only=syntax_only)
            return

        examples = index_sample_examples(sections, syntax_only=syntax_only)
        for code in ids:
            if code.isdigit() and int(code) in sections:
                print_sections([int(code)], sections, groups, syntax_only=syntax_only)
            elif code in examples:
                print(f"\n📌 human-samples.md Mục {code}\n{examples[code]}")
            else:
                sys.exit(f"Không tìm thấy mã mẫu {code} trong human-samples.md.")
        return

    # Mặc định: nhận các số nhóm (ví dụ: 1 2 hoặc 1,2 hoặc Nhóm 2)
    selected_groups = []
    for arg in args:
        if arg == "--syntax":
            continue
        # Xử lý chuỗi có thể là "1", "1,2", "Nhóm 2"
        nums = re.findall(r"\d+", arg)
        for n in nums:
            selected_groups.append(int(n))

    # Lọc bỏ trùng lặp mà vẫn giữ thứ tự
    selected_groups = list(dict.fromkeys(selected_groups))

    if not selected_groups:
        print("❌ Tham số không hợp lệ. Hãy chỉ định số nhóm (ví dụ: 1 2) hoặc dùng --list.", file=sys.stderr)
        sys.exit(1)

    target_sections = []
    for g_num in selected_groups:
        if g_num in groups:
            target_sections.extend(groups[g_num]["sections"])
        else:
            print(f"⚠️ Nhóm {g_num} không có trong Bảng Điều Hướng (hiện có: {list(groups.keys())})", file=sys.stderr)

    target_sections = list(dict.fromkeys(target_sections))
    print_sections(target_sections, sections, groups, syntax_only=syntax_only)


if __name__ == "__main__":
    main()
