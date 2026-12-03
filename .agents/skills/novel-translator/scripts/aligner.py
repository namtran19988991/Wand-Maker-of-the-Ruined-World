#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bilingual Scene Aligner - Novel Translator
Chia văn bản gốc tiếng Nhật và bản dịch tiếng Việt thành các Scene Blocks tương ứng
(gồm Block #0 cho tiêu đề chương và Block #1..N cho thân bài),
hỗ trợ trích xuất cửa sổ hẹp (--peek) để đối chiếu khi có lệch đoạn.
"""

from __future__ import annotations

import sys
import os

# Ngan chan tao bytecode cache (.pyc va __pycache__)
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
import argparse
import json
import re
import tempfile
from pathlib import Path

try:
    from context_matcher import detect_style_nuances
except ImportError:
    sys.path.append(str(Path(__file__).parent))
    from context_matcher import detect_style_nuances


def find_workspace_root() -> Path:
    """Tìm thư mục gốc workspace chứa `.agents/resources`."""
    cwd = Path.cwd()
    if (cwd / ".agents" / "resources").exists():
        return cwd
    script_path = Path(__file__).resolve()
    for parent in script_path.parents:
        if (parent / ".agents" / "resources").exists():
            return parent
    return cwd


def extract_and_strip_header(text: str, is_jp: bool) -> tuple[str | None, int | None, list[str]]:
    """
    Trích xuất tiêu đề chương ở đầu file và trả về phần thân đã thay dòng tiêu đề bằng dòng trống
    để bảo toàn chính xác chỉ số dòng (1-based) của toàn bộ phần thân văn bản.
    """
    lines = text.splitlines()
    first_idx = next((i for i, line in enumerate(lines) if line.strip()), None)
    if first_idx is None:
        return None, None, lines

    first_text = lines[first_idx].strip()
    line_no = first_idx + 1

    if not is_jp:
        if first_text.startswith("# Chương") or first_text.startswith("# "):
            lines[first_idx] = ""
            return first_text, line_no, lines
        return None, None, lines

    if re.match(r"^第\s*\d+\s*[話章](?:[\s　:：]|$)", first_text):
        lines[first_idx] = ""
        return first_text, line_no, lines

    if re.match(r"^\d+[\s\u3000]+", first_text):
        next_has_text = (first_idx + 1 < len(lines)) and bool(lines[first_idx + 1].strip())
        if next_has_text or (not any(q in first_text for q in ["「", "『", "（", "("]) and len(first_text) < 80):
            lines[first_idx] = ""
            return first_text, line_no, lines

        m = re.match(r"^(\d+[\s\u3000]+[^\s\u3000「『]+)[\s\u3000]*(.*)$", first_text)
        if m and m.group(2).strip():
            lines[first_idx] = m.group(2).strip()
            return m.group(1).strip(), line_no, lines
        lines[first_idx] = ""
        return first_text, line_no, lines

    return None, None, lines


def clean_paragraphs(text: str, is_jp: bool | None = None):
    """Tách văn bản thành danh sách các đoạn không rỗng kèm số dòng ước tính."""
    if is_jp is not None:
        _, _, raw_lines = extract_and_strip_header(text, is_jp=is_jp)
    else:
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
    Nhóm các đoạn văn thành các Scene Blocks song ngữ tương ứng đầy đủ 100% nội dung:
    - Block #0: Tiêu đề chương (nếu có cả tiêu đề JP và tiêu đề VI).
    - Block #1..N: Các đoạn thân bài (3–5 đoạn mỗi block).
    """
    jp_title, _, _ = extract_and_strip_header(jp_text, is_jp=True)
    vi_title, vi_title_line, _ = extract_and_strip_header(vi_text, is_jp=False)

    jp_paras = clean_paragraphs(jp_text, is_jp=True)
    vi_paras = clean_paragraphs(vi_text, is_jp=False)

    n_jp = len(jp_paras)
    n_vi = len(vi_paras)

    if n_jp == 0 or n_vi == 0:
        return []

    aligned_blocks = []
    if jp_title and vi_title and vi_title_line is not None:
        aligned_blocks.append({
            "block_id": 0,
            "vi_start_line": vi_title_line,
            "vi_end_line": vi_title_line,
            "jp_text": jp_title,
            "vi_text": vi_title,
        })

    # Tính toán số lượng block linh hoạt theo dung lượng thực tế để mỗi block vừa vặn
    num_blocks = min(n_jp, n_vi, max(1, round(n_vi / max_paras_per_block)))

    for i in range(num_blocks):
        jp_start_idx = int(i * n_jp / num_blocks)
        jp_end_idx = int((i + 1) * n_jp / num_blocks) if i < num_blocks - 1 else n_jp

        vi_start_idx = int(i * n_vi / num_blocks)
        vi_end_idx = int((i + 1) * n_vi / num_blocks) if i < num_blocks - 1 else n_vi

        jp_chunk_paras = jp_paras[jp_start_idx:jp_end_idx]
        vi_chunk_paras = vi_paras[vi_start_idx:vi_end_idx]

        jp_chunk_text = "\n\n".join([p["text"] for p in jp_chunk_paras])
        vi_chunk_text = "\n\n".join([p["text"] for p in vi_chunk_paras])
        vi_start_line = vi_chunk_paras[0]["start_line"]
        vi_end_line = vi_chunk_paras[-1]["end_line"]

        aligned_blocks.append({
            "block_id": i + 1,
            "vi_start_line": vi_start_line,
            "vi_end_line": vi_end_line,
            "vi_paragraph_start_lines": [p["start_line"] for p in vi_chunk_paras],
            "jp_text": jp_chunk_text,
            "vi_text": vi_chunk_text
        })

    return aligned_blocks


def run_peek(chapter: str, block_id: int | None, line_num: int | None, radius: int):
    """Trích xuất cửa sổ hẹp (±radius đoạn) quanh block hoặc dòng bị lệch để đối chiếu."""
    root = find_workspace_root()
    chapter_clean = re.sub(r"(\.aligned\.json|_jp\.txt|\.md)$", "", Path(chapter).name)

    jp_file = root / ".agents" / "resources" / f"{chapter_clean}_jp.txt"
    vi_file = root / f"{chapter_clean}.md"
    aligned_file = root / ".agents" / "resources" / f"{chapter_clean}.aligned.json"

    if not jp_file.exists():
        print(f"[ERROR] Không tìm thấy file tiếng Nhật: {jp_file}")
        sys.exit(1)
    if not vi_file.exists():
        print(f"[ERROR] Không tìm thấy file tiếng Việt: {vi_file}")
        sys.exit(1)

    radius = max(1, min(radius, 5))
    jp_content = jp_file.read_text(encoding="utf-8-sig")
    vi_content = vi_file.read_text(encoding="utf-8-sig")

    jp_title, jp_title_line, _ = extract_and_strip_header(jp_content, is_jp=True)
    vi_title, vi_title_line, _ = extract_and_strip_header(vi_content, is_jp=False)
    jp_paras = clean_paragraphs(jp_content, is_jp=True)
    vi_paras = clean_paragraphs(vi_content, is_jp=False)
    n_jp, n_vi = len(jp_paras), len(vi_paras)

    if n_jp == 0 or n_vi == 0:
        print("[ERROR] File đầu vào không có đoạn văn nào sau khi tách tiêu đề.")
        sys.exit(1)

    vi_lo, vi_hi = 0, min(4, n_vi - 1)
    block_note = ""
    include_title = False

    if line_num is not None:
        if vi_title_line is not None and line_num <= vi_title_line:
            include_title = True
            vi_lo, vi_hi = 0, -1
        else:
            matched = [
                idx for idx, p in enumerate(vi_paras)
                if p["start_line"] <= line_num <= p["end_line"]
            ]
            if matched:
                vi_lo = vi_hi = matched[0]
            else:
                closest = min(range(n_vi), key=lambda idx: abs(vi_paras[idx]["start_line"] - line_num))
                vi_lo = vi_hi = closest
        block_note = f"Tâm cửa sổ theo dòng VI: {line_num}"
    else:
        target_block_id = block_id if block_id is not None else 1
        if target_block_id == 0:
            include_title = True
            vi_lo, vi_hi = 0, -1
            block_note = "Block #0 (Tiêu đề chương)"
        else:
            target_block = None
            if aligned_file.exists():
                try:
                    aligned_data = json.loads(aligned_file.read_text(encoding="utf-8"))
                    scenes = aligned_data.get("scenes", []) if isinstance(aligned_data, dict) else aligned_data
                    target_block = next((b for b in scenes if b.get("block_id") == target_block_id), None)
                except Exception:
                    target_block = None

            if target_block is not None:
                b_start = target_block.get("vi_start_line", 1)
                b_end = target_block.get("vi_end_line", b_start)
                in_block = [
                    idx for idx, p in enumerate(vi_paras)
                    if not (p["end_line"] < b_start or p["start_line"] > b_end)
                ]
                if in_block:
                    vi_lo, vi_hi = in_block[0], in_block[-1]
                b_jp_cnt = len([p for p in target_block.get("jp_text", "").split("\n\n") if p.strip()])
                b_vi_cnt = len([p for p in target_block.get("vi_text", "").split("\n\n") if p.strip()])
                block_note = (
                    f"Block #{target_block_id} (dòng {b_start}-{b_end} | "
                    f"trong aligned.json: JP={b_jp_cnt} đoạn, VI={b_vi_cnt} đoạn)"
                )
            else:
                vi_lo = min(max(0, (target_block_id - 1) * 5), n_vi - 1)
                vi_hi = min(vi_lo + 4, n_vi - 1)
                block_note = f"Block #{target_block_id} (ước lượng theo chỉ số đoạn)"

    drift_margin = min(3, abs(n_jp - n_vi))
    if vi_hi < vi_lo:
        jp_lo, jp_hi = 0, -1
        vi_win_start, vi_win_end = 0, min(n_vi, radius)
        jp_win_start, jp_win_end = 0, min(n_jp, radius)
    else:
        jp_lo = min(vi_lo, n_jp - 1)
        jp_hi = min(vi_hi, n_jp - 1)
        vi_win_start = max(0, vi_lo - radius)
        vi_win_end = min(n_vi, vi_hi + 1 + radius)
        jp_win_start = max(0, jp_lo - radius - drift_margin)
        jp_win_end = min(n_jp, jp_hi + 1 + radius + drift_margin)
        if vi_win_start == 0:
            include_title = True

    print("=" * 80)
    print(f"CỬA SỔ ĐỐI CHIẾU HẸP (--peek): Chương {chapter_clean} | Bán kính ±{radius} đoạn (tối đa 5)")
    print(f"Tổng số đoạn thân bài thực tế: JP = {n_jp} đoạn | VI = {n_vi} đoạn", end="")
    if n_jp != n_vi:
        print(f"  ⚠️ [LỆCH {abs(n_jp - n_vi)} ĐOẠN]")
    else:
        print("  ✅ [KHỚP TỔNG ĐOẠN]")
    print(f"Vị trí soi: {block_note}")
    print("=" * 80)

    print(f"\n--- [NGUỒN JP] Đoạn #{jp_win_start + 1} -> #{jp_win_end} ---")
    if include_title and jp_title:
        marker = ">>>" if vi_hi < vi_lo else "   "
        print(f"{marker} [JP #0 (Tiêu đề) | Dòng {jp_title_line}] {jp_title}")
    for idx in range(jp_win_start, jp_win_end):
        p = jp_paras[idx]
        marker = ">>>" if jp_lo <= idx <= jp_hi else "   "
        print(f"{marker} [JP #{idx + 1} | Dòng {p['start_line']}] {p['text']}")

    print(f"\n--- [BẢN DỊCH VI] Đoạn #{vi_win_start + 1} -> #{vi_win_end} ---")
    if include_title and vi_title:
        marker = ">>>" if vi_hi < vi_lo else "   "
        print(f"{marker} [VI #0 (Tiêu đề) | Dòng {vi_title_line}] {vi_title}")
    for idx in range(vi_win_start, vi_win_end):
        p = vi_paras[idx]
        marker = ">>>" if vi_lo <= idx <= vi_hi else "   "
        print(f"{marker} [VI #{idx + 1} | Dòng {p['start_line']}] {p['text']}")
    print("=" * 80)


def main():
    parser = argparse.ArgumentParser(
        description="Căn chỉnh Scene Blocks song ngữ hoặc soi cửa sổ hẹp (--peek) khi lệch đoạn."
    )
    parser.add_argument("paths", nargs="*", help="<file_jp.txt> <file_vi.md> [output.json]")
    parser.add_argument("--check", action="store_true", help="Đối chiếu file aligned hiện có với hai file đầu vào, chỉ đọc.")
    parser.add_argument("--peek", metavar="CHƯƠNG", help="Soi cửa sổ hẹp cho số chương (ví dụ: --peek 63)")
    parser.add_argument("--block", type=int, default=None, help="Block ID cần soi (dùng cùng --peek)")
    parser.add_argument("--line", type=int, default=None, help="Số dòng VI cần soi (dùng cùng --peek)")
    parser.add_argument("--radius", type=int, default=3, help="Số đoạn mở rộng mỗi phía (mặc định 3, tối đa 5)")

    args = parser.parse_args()

    if args.peek:
        if args.check:
            parser.error("--peek và --check dùng riêng.")
        run_peek(args.peek, args.block, args.line, args.radius)
        return

    if not 2 <= len(args.paths) <= 3:
        print("Sử dụng: python aligner.py <file_jp.txt> <file_vi.md> [output.json]")
        print("Hoặc soi cửa sổ hẹp: python aligner.py --peek <số_chương> --block <id> [--radius 3]")
        sys.exit(1)

    jp_file = Path(args.paths[0]).resolve()
    vi_file = Path(args.paths[1]).resolve()

    if not jp_file.exists():
        print(f"[ERROR] Không tìm thấy file tiếng Nhật: {jp_file}")
        sys.exit(1)
    if not vi_file.exists():
        print(f"[ERROR] Không tìm thấy file tiếng Việt: {vi_file}")
        sys.exit(1)

    jp_content = jp_file.read_text(encoding="utf-8-sig")
    vi_content = vi_file.read_text(encoding="utf-8-sig")

    blocks = align_blocks(jp_content, vi_content)

    if len(args.paths) >= 3:
        output_path = Path(args.paths[2]).resolve()
    else:
        resources_dir = vi_file.parent / ".agents" / "resources"
        if resources_dir.exists():
            output_path = resources_dir / f"{vi_file.stem}.aligned.json"
        else:
            output_path = vi_file.with_suffix(".aligned.json")
    if not blocks:
        parser.error("Cần có thân bài ở cả nguyên tác JP và bản Việt.")

    for key, content, is_jp in (("jp_text", jp_content, True), ("vi_text", vi_content, False)):
        expected = "\n\n".join(paragraph["text"] for paragraph in clean_paragraphs(content, is_jp=is_jp))
        covered = "\n\n".join(block[key] for block in blocks if block["block_id"] != 0)
        if expected != covered:
            parser.error(f"Căn chỉnh không bao phủ đầy đủ thân bài {key}.")

    payload = {
        "chapter": vi_file.stem,
        "style_nuances": detect_style_nuances(jp_content),
        "scenes": blocks,
    }
    if args.check:
        try:
            saved = json.loads(output_path.read_text(encoding="utf-8-sig"))
        except (OSError, ValueError) as error:
            parser.error(f"Không đọc được {output_path.name}: {error}")
        if isinstance(saved, dict) and isinstance(saved.get("scenes"), list):
            # Giữ khả năng kiểm tra các file căn chỉnh cũ chưa lưu vị trí từng đoạn.
            for saved_block, block in zip(saved["scenes"], blocks):
                if isinstance(saved_block, dict) and "vi_paragraph_start_lines" not in saved_block:
                    block.pop("vi_paragraph_start_lines", None)
        is_valid_shape = (
            isinstance(saved, dict)
            and saved.get("chapter") == payload["chapter"]
            and isinstance(saved.get("style_nuances"), list)
            and saved.get("scenes") == payload["scenes"]
        )
        if not is_valid_shape:
            parser.error(f"{output_path.name} không khớp với đầu vào hiện tại. Tạo lại file căn chỉnh và audit.")
        if saved.get("style_nuances") != payload["style_nuances"]:
            print("ℹ️ Lưu ý: heuristic style_nuances đã cập nhật so với lúc tạo file aligned cũ; nội dung song ngữ JP–VI vẫn khớp 100%.")
        print(f"✅ {output_path.name} khớp với hai file đầu vào hiện tại.")
        return

    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=output_path.parent, delete=False
    ) as output:
        temporary_path = Path(output.name)
        try:
            json.dump(payload, output, ensure_ascii=False, indent=2)
            output.close()
            temporary_path.replace(output_path)
        finally:
            output.close()
            temporary_path.unlink(missing_ok=True)

    mismatched = []
    total_jp = 0
    total_vi = 0
    has_title_block = any(b["block_id"] == 0 for b in blocks)
    for b in blocks:
        if b["block_id"] == 0:
            continue
        c_jp = len([p for p in b["jp_text"].split("\n\n") if p.strip()])
        c_vi = len([p for p in b["vi_text"].split("\n\n") if p.strip()])
        total_jp += c_jp
        total_vi += c_vi
        if c_jp != c_vi:
            mismatched.append(f"Block #{b['block_id']} (JP:{c_jp} vs VI:{c_vi})")

    title_note = " + Block #0 (Tiêu đề)" if has_title_block else ""
    print(f"✅ Đã phân chia thành công {len(blocks)} Scene Blocks song ngữ{title_note}! (Thân bài: JP {total_jp} đoạn | VI {total_vi} đoạn)")
    if not has_title_block:
        print("⚠️ Không có tiêu đề ở cả hai đầu vào để tạo Block #0. Kiểm tra tiêu đề theo nguồn trước khi audit.")
    if mismatched:
        print(f"⚠️ [CẢNH BÁO LỆCH ĐOẠN] Phát hiện {len(mismatched)} block lệch số đoạn: {', '.join(mismatched)}")
        print("   👉 Nếu lệch hàng loạt, hãy kiểm tra phân đoạn \\n\\n trong file .md; nếu lệch cục bộ, có thể dùng `aligner.py --peek`.")
    print(f"👉 File kết quả: {output_path}")


if __name__ == "__main__":
    main()
