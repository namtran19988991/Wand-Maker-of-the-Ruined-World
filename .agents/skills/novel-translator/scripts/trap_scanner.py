#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Trap Scanner Module - Novel Translator
Tự động quét văn bản nguyên tác tiếng Nhật của chương,
đối chiếu với anti-ai-guide.md để trích xuất các từ bẫy thực tế có trong chương.
Cả 3 bảng (Bảng 1, Bảng 2, Bảng 3) đều được chuẩn hóa 4 cột thống nhất:
[0]: Từ gốc JP | [1]: AI Risk (Cấm) | [2]: Dịch mộc mạc (Bắt buộc) | [3]: Lý do & Sắc thái
"""

import argparse
import sys
import os
import re
from pathlib import Path

# Ngăn chặn tạo bytecode cache (.pyc và __pycache__)
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"


def clean_text(text: str) -> str:
    """Xóa bỏ các ký tự định dạng markdown như backticks, in nghiêng, in đậm."""
    return re.sub(r'[*`_]', '', text).strip()


def load_traps_knowledge_base(guide_path: Path):
    """Nạp cơ sở dữ liệu các bẫy từ vựng tiếng Nhật từ anti-ai-guide.md."""
    if not guide_path.exists():
        return []

    content = guide_path.read_text(encoding="utf-8")
    lines = content.splitlines()
    traps = []

    current_section = None
    for line in lines:
        line_str = line.strip()
        if line_str.startswith("## 1.") or "Bảng Bài Trừ Văn Dịch Máy" in line_str:
            current_section = "Table 1 (Translationese)"
            continue
        elif line_str.startswith("## 2.") or "Bảng Chuyển Đổi Từ Kiếm Hiệp" in line_str or "Bảng Bài Trừ Phong Cách Tiên Hiệp" in line_str:
            current_section = "Table 2 (Kiếm hiệp / Cổ trang)"
            continue
        elif line_str.startswith("## 3.") or line_str.startswith("## 6.") or "Bảng Chuẩn Hóa Chống Nâng Cấp" in line_str:
            current_section = "Table 3 (Chống nâng cấp từ vựng)"
            continue
        elif line_str.startswith("## "):
            current_section = None
            continue

        if not current_section:
            continue

        if not line_str.startswith("|") or line_str.startswith("|---"):
            continue

        cols = [c.strip() for c in line_str.split("|")[1:-1]]
        if len(cols) < 3:
            continue

        # Bỏ qua dòng tiêu đề
        if any(h in cols[0] for h in ["Từ gốc", "Khái niệm", "Lối diễn đạt", "Từ ngữ cấm", "Nguyên tắc"]):
            continue

        # Cột 0: Chứa từ khóa / cấu trúc tiếng Nhật
        raw_col0 = cols[0]
        jp_candidates = []

        # 1. Tìm trong backticks của cột 0
        bt_matches = re.findall(r'`([^`]+)`', raw_col0)
        for m in bt_matches:
            clean_m = re.sub(r'[/()]', '', m).strip()
            clean_m = clean_m.replace("〜", "").replace("...", "").strip()
            # Tách tiếp nếu có dấu phẩy hoặc khoảng trắng
            sub_parts = re.split(r'[,、\s]+', clean_m)
            for sp in sub_parts:
                if any(0x3040 <= ord(c) <= 0x30ff or 0x4e00 <= ord(c) <= 0x9fff for c in sp):
                    is_valid_len = len(sp) >= 2 or (len(sp) == 1 and 0x4e00 <= ord(sp) <= 0x9fff)
                    if is_valid_len:
                        base = sp.replace("する", "").strip()
                        if len(base) >= 1:
                            jp_candidates.append(base)
                        jp_candidates.append(sp)

        # 2. Tìm tất cả cụm Kanji/Kana trong cột 0 nếu chưa có candidate
        if not jp_candidates:
            cjk_matches = re.findall(r'[\u3040-\u30ff\u4e00-\u9fff]+', raw_col0)
            for m in cjk_matches:
                is_valid_len = len(m) >= 2 or (len(m) == 1 and 0x4e00 <= ord(m) <= 0x9fff)
                if is_valid_len:
                    base = m.replace("する", "").strip()
                    if len(base) >= 1:
                        jp_candidates.append(base)
                    jp_candidates.append(m)

        ai_risk = clean_text(cols[1])
        mandatory_vi = clean_text(cols[2])
        note = clean_text(cols[3]) if len(cols) > 3 else ""

        if jp_candidates:
            unique_jp = list(dict.fromkeys(jp_candidates))
            traps.append({
                "jp_phrases": unique_jp,
                "primary_jp": unique_jp[0],
                "ai_risk": ai_risk,
                "mandatory_vi": mandatory_vi,
                "note": note,
                "section": current_section
            })

    return traps


def snippet_around_phrase(line: str, phrase: str, radius: int = 20) -> str:
    """Trích đoạn ngắn quanh cụm khớp để giữ ngữ cảnh tại chỗ mà không lặp cả đoạn JP dài."""
    idx = line.find(phrase)
    if idx == -1:
        return line if len(line) <= radius * 2 + len(phrase) else line[: radius * 2] + "..."
    start = max(0, idx - radius)
    end = min(len(line), idx + len(phrase) + radius)
    prefix = "..." if start > 0 else ""
    suffix = "..." if end < len(line) else ""
    return f"{prefix}{line[start:end]}{suffix}"


def matching_source_lines(lines, phrases, limit=None):
    """Trả vị trí và câu JP của các dòng khớp, theo thứ tự xuất hiện."""
    matches = []
    for line_no, line in enumerate(lines, start=1):
        phrase = next((phrase for phrase in phrases if phrase in line), None)
        if phrase is not None:
            matches.append((line_no, phrase, line.strip()))
            if len(matches) == limit:
                break
    return matches


def scan_chapter_traps(jp_text: str, guide_path: Path):
    """
    Quét toàn bộ văn bản tiếng Nhật của chương và phát hiện tất cả các bẫy thực tế có trong chương.
    Ưu tiên số 1: Table 3 (Chống nâng cấp từ vựng).
    Ưu tiên số 2: Tần suất xuất hiện (occurrences).
    """
    traps_db = load_traps_knowledge_base(guide_path)
    detected = []
    seen_primary = set()

    for item in traps_db:
        matched_in_text = []
        occurrences = 0
        for jp in item["jp_phrases"]:
            is_valid_len = len(jp) >= 2 or (len(jp) == 1 and 0x4e00 <= ord(jp) <= 0x9fff)
            if is_valid_len and jp in jp_text:
                count = jp_text.count(jp)
                occurrences += count
                matched_in_text.append(jp)

        if matched_in_text:
            primary = matched_in_text[0]
            if primary in seen_primary:
                continue
            seen_primary.add(primary)

            detected.append({
                "primary_jp": primary,
                "matched_variants": matched_in_text,
                "occurrences": occurrences,
                "ai_risk": item["ai_risk"],
                "mandatory_vi": item["mandatory_vi"],
                "note": item["note"],
                "section": item["section"]
            })

    # Sắp xếp ưu tiên: Table 3 lên trước, sau đó theo số lần xuất hiện giảm dần
    detected.sort(key=lambda x: (1 if ("Table 3" in x["section"] or "Table 6" in x["section"]) else 0, x["occurrences"]), reverse=True)
    return detected


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Quét toàn bộ các nhóm bẫy và vị trí dòng JP khớp trong nguyên tác."
    )
    parser.add_argument("jp_file", help="Đường dẫn tới file nguyên tác *_jp.txt")
    parser.add_argument(
        "-p", "--phrase",
        nargs="+",
        help="Lọc chỉ hiện các nhóm bẫy khớp cụm JP chỉ định (ví dụ: --phrase という たら)"
    )
    parser.add_argument(
        "--full",
        action="store_true",
        help="In nguyên văn cả dòng JP thay vì trích đoạn ngắn quanh cụm khớp"
    )
    args = parser.parse_args()

    jp_file = Path(args.jp_file).resolve()
    if not jp_file.exists():
        print(f"[ERROR] Không tìm thấy file nguyên tác: {jp_file}")
        sys.exit(1)

    workspace = jp_file.parent
    while workspace.parent != workspace:
        if (workspace / ".agents").exists():
            break
        workspace = workspace.parent

    guide = workspace / ".agents" / "references" / "anti-ai-guide.md"
    text = jp_file.read_text(encoding="utf-8-sig")
    results = scan_chapter_traps(text, guide)
    if args.phrase:
        filters = [p.strip() for p in args.phrase if p.strip()]
        results = [
            r for r in results
            if any(
                f in r["primary_jp"] or any(f in v for v in r["matched_variants"])
                for f in filters
            )
        ]

    lines = text.splitlines()
    print(f"Phát hiện {len(results)} bẫy từ cấm phù hợp trong {jp_file.name}:")
    for r in results:
        print(f"• [{r['primary_jp']}] ({r['occurrences']} lần) | {r['section']}")
        print(f"  ❌ AI Risk: {r['ai_risk']}")
        print(f"  Gợi ý tiếng Việt (chọn theo câu JP): {r['mandatory_vi']}")
        print(f"  💡 Lý do: {r['note']}")
        for line_no, phrase, line in matching_source_lines(lines, r["matched_variants"]):
            display_line = line if args.full else snippet_around_phrase(line, phrase)
            print(f"  Dòng {line_no} [{phrase}]: {display_line}")
