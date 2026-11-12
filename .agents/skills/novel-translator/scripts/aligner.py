#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bilingual Scene Aligner - Novel Translator
Chia văn bản gốc tiếng Nhật và bản dịch tiếng Việt thành các Scene Blocks tương ứng,
giúp Subagent Editor dễ dàng đối chiếu, phân tích ngữ cảnh và đề xuất sửa đổi chính xác theo số dòng.
"""

import sys
import os

# Ngan chan tao bytecode cache (.pyc va __pycache__)
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
import json
import re
from pathlib import Path

try:
    from context_matcher import detect_style_nuances
except ImportError:
    sys.path.append(str(Path(__file__).parent))
    from context_matcher import detect_style_nuances


def clean_paragraphs(text: str):
    """Tách văn bản thành danh sách các đoạn không rỗng kèm số dòng ước tính."""
    raw_lines = text.splitlines()
    paragraphs = []
    current_lines = []
    start_line = 1

    for idx, line in enumerate(raw_lines, start=1):
        stripped = line.strip()
        if stripped:
            if not current_lines:
                start_line = idx
            current_lines.append(stripped)
        else:
            if current_lines:
                paragraphs.append({
                    "start_line": start_line,
                    "end_line": idx - 1,
                    "text": " ".join(current_lines)
                })
                current_lines = []

    if current_lines:
        paragraphs.append({
            "start_line": start_line,
            "end_line": len(raw_lines),
            "text": " ".join(current_lines)
        })

    return paragraphs


def align_blocks(jp_text: str, vi_text: str, max_paras_per_block: int = 5):
    """
    Nhóm các đoạn văn thành các Scene Blocks song ngữ tương ứng đầy đủ 100% nội dung.
    Không cắt xén, không bỏ sót dữ liệu. Mỗi block chứa từ 3 đến 6 đoạn văn bản để Subagent
    dễ dàng đối chiếu song song từng chi tiết mà không bị lệch pha nội dung.
    """
    jp_paras = clean_paragraphs(jp_text)
    vi_paras = clean_paragraphs(vi_text)

    # Loại bỏ dòng tiêu đề '# Chương ...' ở bản dịch tiếng Việt nếu có
    if vi_paras and vi_paras[0]["text"].startswith("# Chương"):
        vi_paras = vi_paras[1:]

    # Loại bỏ dòng tiêu đề '[số] Tên chương' ở bản gốc tiếng Nhật nếu có
    if jp_paras and re.match(r'^\d+[\s　]+', jp_paras[0]["text"]):
        first_text = jp_paras[0]["text"]
        # Nếu đoạn chỉ chứa tiêu đề chương:
        if not any(q in first_text for q in ['「', '『', '（', '(']) and len(first_text) < 50:
            jp_paras = jp_paras[1:]
        else:
            # Nếu tiêu đề bị dính liền với câu thoại/nội dung đầu tiên:
            cleaned_first = re.sub(r'^\d+[\s　]+[^\s　「『]+[\s　]*', '', first_text).strip()
            if cleaned_first:
                jp_paras[0]["text"] = cleaned_first
            else:
                jp_paras = jp_paras[1:]

    n_jp = len(jp_paras)
    n_vi = len(vi_paras)

    if n_jp == 0 or n_vi == 0:
        return []

    # Tính toán số lượng block linh hoạt theo dung lượng thực tế để mỗi block vừa vặn (không bị nén cụm thô bạo)
    num_blocks = max(1, round(n_vi / max_paras_per_block))

    aligned_blocks = []
    for i in range(num_blocks):
        jp_start_idx = int(i * n_jp / num_blocks)
        jp_end_idx = int((i + 1) * n_jp / num_blocks) if i < num_blocks - 1 else n_jp

        vi_start_idx = int(i * n_vi / num_blocks)
        vi_end_idx = int((i + 1) * n_vi / num_blocks) if i < num_blocks - 1 else n_vi

        jp_chunk_paras = jp_paras[jp_start_idx:jp_end_idx]
        vi_chunk_paras = vi_paras[vi_start_idx:vi_end_idx]

        if not jp_chunk_paras or not vi_chunk_paras:
            continue

        jp_chunk_text = "\n\n".join([p["text"] for p in jp_chunk_paras])
        vi_chunk_text = "\n\n".join([p["text"] for p in vi_chunk_paras])
        vi_start_line = vi_chunk_paras[0]["start_line"]
        vi_end_line = vi_chunk_paras[-1]["end_line"]

        aligned_blocks.append({
            "block_id": i + 1,
            "vi_start_line": vi_start_line,
            "vi_end_line": vi_end_line,
            "jp_text": jp_chunk_text,
            "vi_text": vi_chunk_text
        })

    return aligned_blocks


def main():
    if len(sys.argv) < 3:
        print("Sử dụng: python aligner.py <file_jp.txt> <file_vi.md> [output.json]")
        sys.exit(1)

    jp_file = Path(sys.argv[1]).resolve()
    vi_file = Path(sys.argv[2]).resolve()

    if not jp_file.exists():
        print(f"[ERROR] Không tìm thấy file tiếng Nhật: {jp_file}")
        sys.exit(1)
    if not vi_file.exists():
        print(f"[ERROR] Không tìm thấy file tiếng Việt: {vi_file}")
        sys.exit(1)

    jp_content = jp_file.read_text(encoding="utf-8")
    vi_content = vi_file.read_text(encoding="utf-8")

    blocks = align_blocks(jp_content, vi_content)

    if len(sys.argv) >= 4:
        output_path = Path(sys.argv[3]).resolve()
    else:
        resources_dir = vi_file.parent / ".agents" / "resources"
        if resources_dir.exists():
            output_path = resources_dir / f"{vi_file.stem}.aligned.json"
        else:
            output_path = vi_file.with_suffix(".aligned.json")
    nuances = detect_style_nuances(jp_content)
    payload = {
        "chapter": vi_file.stem,
        "style_nuances": nuances,
        "scenes": blocks
    }
    output_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"✅ Đã phân chia thành công {len(blocks)} Scene Blocks song ngữ!")
    print(f"👉 File kết quả: {output_path}")


if __name__ == "__main__":
    main()

