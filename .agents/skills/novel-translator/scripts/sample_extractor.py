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


def extract_jp_vi_pairs(block_text: str) -> list[tuple[str, str]]:
    """Trích các cặp (JP gốc, VI chuẩn) từ các dòng blockquote trong một khối mẫu."""
    jp_lines: list[str] = []
    vi_lines: list[str] = []
    mode: str | None = None
    for line in block_text.splitlines():
        stripped = line.strip()
        if re.match(r"^-\s+\*\*Bản gốc \(JP\)", stripped, re.IGNORECASE):
            mode = "jp"
            continue
        if re.match(r"^-\s+\*\*Bản dịch chuẩn người dịch \(VI\)", stripped, re.IGNORECASE):
            mode = "vi"
            continue
        if stripped.startswith("- **") or stripped.startswith("### "):
            mode = None
            continue
        if mode and stripped.startswith(">"):
            quote = stripped.lstrip(">").strip()
            if quote:
                if mode == "jp":
                    jp_lines.append(quote)
                else:
                    vi_lines.append(quote)
    return list(zip(jp_lines, vi_lines))


def _match_jp_phrase(phrase: str, jp_sentence: str) -> bool:
    clean = re.sub(r"[\[\]\s\u3000]+", "", phrase).strip()
    parts = [p.strip() for p in re.split(r"\.{2,}|…", clean) if p.strip()]
    if not parts:
        return False
    pattern = ".*?".join(re.escape(p) for p in parts)
    if re.search(pattern, jp_sentence):
        return True
    longest = max(parts, key=len)
    return len(longest) >= 4 and longest in jp_sentence


def match_pairs_for_point(
    point_body: str,
    pairs: list[tuple[str, str]],
    block_point_count: int,
    point_idx: int,
) -> list[tuple[str, str]]:
    """Ghép đúng cặp (JP, VI) tương ứng cho một tiểu mục dựa trên cụm JP trong backticks."""
    if not pairs:
        return []
    raw_bt = re.findall(r"`([^`]+)`", point_body)
    jp_phrases = []
    for bt in raw_bt:
        for sub in bt.split("/"):
            sub_clean = re.sub(r"[\[\]\s\u3000…\.]+", "", sub).strip()
            if len(sub_clean) >= 2 and re.search(r"[\u3040-\u30ff\u4e00-\u9fff]", sub_clean):
                jp_phrases.append(sub.strip())

    matched_indices: list[int] = []
    for phrase in jp_phrases:
        for idx, (jp, _) in enumerate(pairs):
            if _match_jp_phrase(phrase, jp) and idx not in matched_indices:
                matched_indices.append(idx)

    if matched_indices:
        return [pairs[i] for i in sorted(matched_indices)]
    if len(pairs) == 1:
        return pairs
    if len(pairs) == block_point_count and 0 <= point_idx < len(pairs):
        return [pairs[point_idx]]
    return []


def format_unified_point(raw_body: str, matched_pairs: list[tuple[str, str]]) -> str:
    """Chuẩn hóa hiển thị tiểu mục theo khung đồng nhất: Kỹ thuật / JP gốc / VI chuẩn / Phân tích."""
    lines = raw_body.splitlines()
    first = lines[0].strip()
    m = re.match(
        rf"^(?:[-*+]|\d+\.)\s+\*\*\[{SAMPLE_ID}\]\s*(?P<title>.+?)\*\*(?P<tail>.*)$",
        first,
        re.IGNORECASE,
    )
    if not m:
        return raw_body

    title = m.group("title").strip().rstrip(":：").strip()
    tail = m.group("tail").strip().lstrip(":：").strip()

    sub_lines: list[str] = []
    for line in lines[1:]:
        stripped = line.strip()
        if not stripped:
            continue
        if matched_pairs and re.match(r"^[-*+]?\s*\*Nguyên tác cú pháp JP:\*", stripped, re.IGNORECASE):
            continue
        sub_lines.append(stripped)

    out = [f"  • Kỹ thuật  : {title}"]
    for jp, vi in matched_pairs:
        out.append(f"  • JP gốc    : {jp}")
        out.append(f"  • VI chuẩn  : {vi}")

    if tail and not sub_lines:
        out.append(f"  • Phân tích : {tail}")
    elif tail and sub_lines:
        out.append(f"  • Phân tích : {tail}")
        for sl in sub_lines:
            out.append(f"    {sl}")
    elif sub_lines:
        if len(sub_lines) == 1:
            out.append(f"  • Phân tích : {sub_lines[0].lstrip('-* ').strip()}")
        else:
            out.append("  • Phân tích :")
            for sl in sub_lines:
                out.append(f"    {sl}")

    return "\n".join(out)


def index_sample_examples(sections, syntax_only=False):
    """Lập chỉ mục các phân mục như 17A và điểm phân tích như 17A.2 (chuẩn hóa khung JP/VI/Phân tích)."""
    examples = {}
    for section in sections.values():
        lines = section["body"].splitlines()
        # Tách các khối (theo ### nếu có, hoặc toàn bộ mục lớn) để trích cặp JP-VI chính xác theo phân mục
        block_ranges: list[tuple[int, int]] = []
        sub_starts = [i for i, l in enumerate(lines) if l.strip().startswith("### ") and not l.strip().startswith("### Bài học")]
        if sub_starts:
            for idx, s in enumerate(sub_starts):
                e = sub_starts[idx + 1] if idx + 1 < len(sub_starts) else len(lines)
                block_ranges.append((s, e))
        else:
            block_ranges.append((0, len(lines)))

        # Đếm số tiểu mục trong mỗi khối và trích cặp JP-VI của khối
        line_to_block: dict[int, tuple[list[tuple[str, str]], int, int]] = {}
        for b_start, b_end in block_ranges:
            b_text = "\n".join(lines[b_start:b_end])
            pairs = extract_jp_vi_pairs(b_text)
            point_lines = []
            for i in range(b_start, b_end):
                anc = SAMPLE_ANCHOR.match(lines[i])
                if anc and anc["indent"] is not None:
                    point_lines.append(i)
            for p_idx, p_line in enumerate(point_lines):
                line_to_block[p_line] = (pairs, len(point_lines), p_idx)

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
            if indent is not None:
                pairs, pt_count, pt_idx = line_to_block.get(start, ([], 0, 0))
                matched_pairs = match_pairs_for_point(body, pairs, pt_count, pt_idx)
                body = format_unified_point(body, matched_pairs)
            elif syntax_only:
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
