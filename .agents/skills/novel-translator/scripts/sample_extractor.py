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
    sys.stdout.reconfigure(encoding="utf-8")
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


def extract_special_guide(content):
    """
    Trích xuất phần nguyên tắc nhịp ngắt đặc thù.
    Ưu tiên đọc Mục 11 từ style-guide.md.
    """
    style_guide_path = PROJECT_ROOT / ".agents" / "references" / "style-guide.md"
    if style_guide_path.exists():
        try:
            with open(style_guide_path, "r", encoding="utf-8") as f:
                sg_text = f.read()
            m = re.search(r"(##\s*11\.\s*Nguyên Tắc Nhận Diện Cấu Trúc Đặc Thù.*?\n)(.*?)(?=(?:\n##\s*\d+\.|\Z))", sg_text, re.DOTALL)
            if m:
                title = m.group(1).strip().lstrip("#").strip()
                body = m.group(2).strip()
                body = re.sub(r"(\n---)+\Z", "", body).strip()
                return title, body
        except Exception:
            pass

    # Fallback nếu đọc trực tiếp trong human-samples.md
    m = re.search(r"(##\s*NGUYÊN TẮC NHẬN DIỆN CẤU TRÚC ĐẶC THÙ.*?\n)(.*?)(?=\n##\s*\d+\.|\Z)", content, re.DOTALL)
    if m:
        title = m.group(1).strip().lstrip("#").strip()
        body = m.group(2).strip()
        body = re.sub(r"(\n---)+\Z", "", body).strip()
        return title, body
    return None, None


def print_special_guide(title, body):
    if not body:
        return
    print("=" * 95)
    print(f"📖 {title.upper()}")
    print("=" * 95)
    print(body)
    print("\n" + "=" * 95)


def print_taxonomy(groups, sections=None, special_title=None):
    print("=" * 95)
    print("📋 BẢNG ĐIỀU HƯỚNG PHÂN NHÓM BỐI CẢNH (SCENE TAXONOMY & INDEX)")
    print("=" * 95)
    for g_num, g in sorted(groups.items()):
        print(f"\n🏷️  {g['name'].upper()}")
        print(f"   Trọng tâm : {g['desc']}")
        sec_details = []
        for s in g["sections"]:
            if sections and s in sections:
                # Lấy tên ngắn gọn từ title: "## 4. Dẫn Nhập & Khắc Họa Lối Sống..." -> "Dẫn Nhập & Khắc Họa Lối Sống..."
                clean_title = re.sub(r"^##\s*\d+\.\s*", "", sections[s]["title"]).split("(")[0].strip()
                sec_details.append(f"Mục {s} ({clean_title})")
            else:
                sec_details.append(f"Mục {s}")
        print(f"   Các mẫu   : {' | '.join(sec_details)}")

    if special_title:
        print(f"\n🧭 HƯỚNG DẪN ĐẶC THÙ: {special_title}")
        print("   (Xem chi tiết bằng lệnh: python -B sample_extractor.py --rhythm hoặc -r)")

    print("\n" + "=" * 95)
    print("💡 CÁCH SỬ DỤNG DÀNH CHO MAIN AGENT & SUBAGENT:")
    print("  1. Tra cứu nhóm (Main):   python -B sample_extractor.py --list / 1 2")
    print("  2. Xem quy tắc nhịp:      python -B sample_extractor.py --rhythm (hoặc -r)")
    print("  3. Lấy mẫu theo mục:      python -B sample_extractor.py -s 4 7 [--syntax]")
    print("  4. Bộ chuẩn Audit (Sub):  python -B sample_extractor.py --audit")
    print("=" * 95)


AUDIT_STRUCTURE_SECTIONS = [3, 8, 15, 17, 19]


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


def print_audit_pack(sections, special_title, special_body, target_secs=None):
    """Xuất bộ chuẩn cú pháp & chống bôi liên từ dành riêng cho Subagent novel-editor."""
    chosen = target_secs if target_secs else AUDIT_STRUCTURE_SECTIONS
    print("=" * 95)
    print("🛡️ BỘ CHUẨN CÚ PHÁP & CHỐNG BÔI LIÊN TỪ CHO AUDIT (ZERO-BLEED MODE)")
    print("👉 CHỈ dùng để phân biệt câu 1:1 đạt chuẩn vs. lỗi cú pháp Trụ cột 1 / bồi liên từ.")
    print("👉 TUYỆT ĐỐI KHÔNG sao chép từ lóng, thành ngữ hay khẩu ngữ cá biệt sang proposed_text.")
    print("=" * 95)

    if not target_secs and special_body:
        print()
        print_special_guide(special_title, special_body)

    for s_num in chosen:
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
    special_title, special_body = extract_special_guide(content)

    args = sys.argv[1:]
    syntax_only = "--syntax" in args

    # Cờ xem nguyên tắc nhận diện nhịp ngắt đặc thù: --rhythm / -r
    if "--rhythm" in args or "-r" in args:
        print_special_guide(special_title, special_body)
        return

    # Cờ xuất bộ chuẩn cú pháp dành cho Subagent novel-editor: --audit
    if "--audit" in args:
        print_audit_pack(sections, special_title, special_body)
        return

    if not args or "--list" in args or "-l" in args:
        print_taxonomy(groups, sections, special_title)
        return

    # Kiểm tra cờ --sections / -s
    if "--sections" in args or "-s" in args:
        sec_args = []
        for arg in args:
            if arg in ("--sections", "-s", "--syntax"):
                continue
            for part in arg.replace(",", " ").split():
                if part.isdigit():
                    sec_args.append(int(part))
        print_sections(sec_args, sections, groups, syntax_only=syntax_only)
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
