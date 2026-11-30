#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Style Extractor Script - Novel Translator
Công cụ tra cứu và trích xuất chi tiết các mục quy chuẩn văn phong từ style-guide.md.
Hỗ trợ:
- Xem bảng chỉ mục quy chuẩn văn phong (--list / -l)
- Trích xuất chi tiết theo số hiệu Mục (ví dụ: python style_extractor.py 8 10 hoặc -s 8 10)
"""

import sys
import os
import re
import argparse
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
STYLE_GUIDE_PATH = PROJECT_ROOT / ".agents" / "references" / "style-guide.md"

STYLE_SUMMARIES = {
    1: "Cấm dấu gạch nối chia cắt từ; dùng biến âm ngọt ngào tự nhiên khi bản gốc thực sự ngọng.",
    2: "Chỉ dùng chữ in hoa toàn bộ khi hét toáng, gầm rú (雄叫び) hoặc phấn khích tột độ bùng nổ âm lượng.",
    3: "Hạn chế dùng 'kẻ' cho người tốt; ngôi 3 dùng đầy đủ 'cô ấy, anh ấy, cô ta, anh ta'; bài trừ lạm dụng từ 'lũ'.",
    4: "Bám sát sự mộc mạc nguyên tác; tuyệt đối không tự thêm tính từ hoa mỹ, đao to búa lớn hay trạng từ tâm lý.",
    5: "Đổi 『』 thành ngoặc kép khi định danh chính thức; BẮT BUỘC BỎ HẲN khi là bổ ngữ trần thuật thông thường.",
    6: "Giữ từ láy từ điển thông dụng đúng nghĩa gốc; cấm từ láy tu từ/tượng thanh tự bịa; giữ phiên âm biểu cảm quen thuộc (Chậc, Ara, Kukuh...).",
    7: "Nghĩa tiếng Việt đặt ở BÊN NGOÀI; ma pháp ngữ cổ / Katakana / ký tự niệm chú đặt BÊN TRONG ngoặc đơn (...).",
    8: "Chỉ dùng Hán-Việt cho thuật ngữ Fantasy cố định; văn trần thuật dùng thuần Việt 100%; tránh Hán-Việt cổ/tối nghĩa.",
    9: "Giữ nguyên hậu tố -sama, -san, -kun, -chan, -sensei cho cả tên và danh hiệu; cấm dịch '様' thành 'đại nhân'.",
    10: "Giữ nguyên và nhất quán tên nhân vật; tra cứu chương trước nếu là nhân vật mới; ưu tiên Katakana Romaji.",
    11: "Giữ nhịp gốc khi bản Việt đã thuận. Tách, đảo, gộp, đổi dấu ngắt hoặc diễn đạt lại khi bám cú pháp Nhật làm câu gượng hay mơ hồ.",
    12: "Giữ giọng trần thuật khách quan cho câu tường thuật gián tiếp; không tự ý chêm từ cảm thán 'lắm' khi gốc không có sắc thái cảm thán."
}


def load_style_guide():
    if not STYLE_GUIDE_PATH.exists():
        print(f"❌ [ERROR] Không tìm thấy file: {STYLE_GUIDE_PATH}", file=sys.stderr)
        sys.exit(1)
    return STYLE_GUIDE_PATH.read_text(encoding="utf-8")


def parse_style_sections(content: str):
    """
    Trích xuất từng mục `## <số>. <Tiêu đề>...` trong style-guide.md.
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
            "title": f"## {sec_num}. {sec_title}",
            "body": sec_body,
            "summary": STYLE_SUMMARIES.get(sec_num, "")
        }
    return sections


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
    print("=" * 95)


def extract_sections(sections: dict, target_nums: list):
    found = []
    not_found = []
    for num in target_nums:
        if num in sections:
            found.append(sections[num])
        else:
            not_found.append(num)

    if not_found:
        print(f"⚠️  [CẢNH BÁO] Không tìm thấy Mục: {not_found}. Các mục hợp lệ từ 1 đến {len(sections)}.", file=sys.stderr)

    if not found:
        print("❌ Không có mục nào được trích xuất.", file=sys.stderr)
        return

    print("=" * 95)
    print(f"📖 TRÍCH XUẤT NỘI DUNG QUY CHUẨN VĂN PHONG ({len(found)} MỤC)")
    print("=" * 95)

    for sec in found:
        print(f"\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        print(f"📌 {sec['title']}")
        if sec.get("summary"):
            print(f"💡 Tóm lược: {sec['summary']}")
        print(f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n")
        print(sec["body"])
        print("\n" + "-" * 80)


def main():
    parser = argparse.ArgumentParser(
        description="Công cụ trích xuất quy chuẩn văn phong từ style-guide.md"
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
        help="Xem toàn bộ bảng chỉ mục 10 quy chuẩn văn phong"
    )

    args = parser.parse_args()
    content = load_style_guide()
    sections = parse_style_sections(content)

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
    extract_sections(sections, target_nums)


if __name__ == "__main__":
    main()

