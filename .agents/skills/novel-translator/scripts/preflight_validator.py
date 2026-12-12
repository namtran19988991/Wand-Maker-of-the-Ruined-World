#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pre-Flight Thinking Gate Validator (Schema v2) - Novel Translator Guardrail
Kiểm tra cơ học tính hợp lệ của file .preflight.json trước khi Main Agent được phép dịch:
- Danh sách câu khóa tổng hợp `locked_sentences` (ngưỡng 2/4/5)
- Dẫn chiếu quy chuẩn và kiểm tra từ cấm bằng linter.py
"""

import argparse
import json
import os
import re
import sys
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

STYLE_REFERENCE = re.compile(r"style-guide|expression-guide", re.IGNORECASE)
SECTION_REFERENCE = re.compile(r"mục\s*\d+", re.IGNORECASE)


def find_workspace_root() -> Path:
    current = Path.cwd()
    workspace = current
    while workspace.parent != workspace:
        if (workspace / ".agents").exists():
            return workspace
        workspace = workspace.parent
    return current


def validate_preflight(preflight_path: Path, workspace_root: Path) -> bool:
    """Kiểm tra file tiền kiểm Schema v2 với cơ chế quét bẫy động."""
    if not preflight_path.exists():
        print(f"❌ [ERROR] Không tìm thấy file tiền kiểm tư duy: {preflight_path}")
        print("💡 Main Agent bắt buộc phải tạo file .agents/resources/[số].preflight.json ở cuối Pha 1!")
        return False

    try:
        data = json.loads(preflight_path.read_text(encoding="utf-8-sig"))
        if not isinstance(data, dict):
            raise ValueError("Tiền kiểm phải là một đối tượng JSON.")
    except Exception as e:
        print(f"❌ [ERROR] File preflight không đúng định dạng JSON: {e}")
        return False

    errors = []
    warnings = []

    # 1. Kiểm tra các trường bắt buộc cấp 1 (Schema v2)
    required_fields = ["chapter", "locked_sentences"]
    for f in required_fields:
        if f not in data:
            errors.append(f"Thiếu trường bắt buộc cấp 1: '{f}'")

    chapter = data.get("chapter")
    traps = data.get("anti_ai_traps_identified")
    locked_sentences = data.get("locked_sentences", [])

    # 2. Đọc file nguyên tác tương ứng để xác định ngưỡng động câu khóa
    expected = re.fullmatch(r"(\d+)\.preflight\.json", preflight_path.name)
    if type(chapter) is not int or chapter < 1 or (expected and int(expected[1]) != chapter):
        print("❌ [ERROR] 'chapter' phải là số nguyên dương và khớp tên file tiền kiểm.")
        return False

    jp_path = workspace_root / ".agents" / "resources" / f"{chapter}_jp.txt"
    guide_path = workspace_root / ".agents" / "references" / "anti-ai-guide.md"
    try:
        jp_text = jp_path.read_text(encoding="utf-8-sig")
        if not jp_text.strip():
            raise ValueError("Nguyên tác rỗng.")
    except (OSError, ValueError) as e:
        print(f"❌ [ERROR] Không thể kiểm tra nguồn chương {chapter}: {e}")
        return False

    char_count = len(jp_text)
    if char_count < 2500:
        level_name, lock_target = "Ngắn (<2.5k)", 2
    elif char_count <= 5000:
        level_name, lock_target = "Tiêu chuẩn (2.5k-5k)", 4
    else:
        level_name, lock_target = "Dài (>5k)", 5

    jp_lines = jp_text.splitlines()
    body = re.sub(r"^\s*(?:\d+[^\S\n]+|第\s*\d+\s*[話章])[^\n]*\n", "", jp_text, count=1)
    units = {part.strip() for part in re.split(r"[。！？!?\n]+", body) if re.search(r"\w", part)}
    available = max(1, len(units))
    min_locks_required = min(lock_target, available)

    if not isinstance(locked_sentences, list) or not all(isinstance(entry, dict) for entry in locked_sentences):
        errors.append("'locked_sentences' phải là danh sách đối tượng.")
    if traps is not None and (not isinstance(traps, list) or not all(isinstance(entry, dict) for entry in traps)):
        errors.append("'anti_ai_traps_identified' (nếu có) phải là danh sách đối tượng.")

    if errors:
        for error in errors:
            print(f"❌ [ERROR] {error}")
        return False

    # 4. Kiểm tra danh sách câu khóa tổng hợp (locked_sentences - ngưỡng 2 - 4 - 5)
    seen_positions = set()

    if len(locked_sentences) < min_locks_required:
        errors.append(
            f"Danh sách câu khóa (locked_sentences) phải có ít nhất {min_locks_required} câu "
            f"(hiện có: {len(locked_sentences)})"
        )
    else:
        for idx, item in enumerate(locked_sentences, start=1):
            for subf in ("jp_sentence", "lock_type", "locked_vietnamese", "note"):
                if subf not in item or not str(item[subf]).strip():
                    errors.append(f"Câu khóa #{idx}: Thiếu trường '{subf}' hoặc giá trị rỗng")

            if "jp_start_line" not in item:
                errors.append(f"Câu khóa #{idx}: Thiếu 'jp_start_line'.")
            else:
                line = item["jp_start_line"]
                if type(line) is not int or not 1 <= line <= len(jp_lines):
                    errors.append(f"Câu khóa #{idx}: 'jp_start_line' phải là dòng hợp lệ trong nguyên tác.")
                else:
                    phrase = re.sub(r"\s+", "", str(item.get("jp_sentence", "")))
                    first_line = re.sub(r"\s+", "", jp_lines[line - 1])
                    remaining = re.sub(r"\s+", "", "".join(jp_lines[line - 1:]))
                    if not phrase or remaining.find(phrase, 0, len(first_line) + len(phrase) - 1) == -1:
                        errors.append(f"Câu khóa #{idx}: 'jp_sentence' không bắt đầu tại dòng JP đã ghi.")
                    else:
                        position = (line, phrase)
                        if position in seen_positions:
                            errors.append(f"Câu khóa #{idx}: Trùng câu JP tại dòng {line}.")
                        else:
                            seen_positions.add(position)

            l_type = str(item.get("lock_type", "")).strip()
            note = str(item.get("note", ""))
            ref = str(item.get("reference", "")).strip()
            mentions_ref = STYLE_REFERENCE.search(note) or SECTION_REFERENCE.search(note)

            missing_ref_reported = False
            if l_type == "special_structure_exception":
                if not ref:
                    errors.append(
                        f"Câu khóa #{idx} (special_structure_exception): Bắt buộc phải có trường 'reference' "
                        "dẫn chiếu 'expression-guide.md Mục X.Y' hoặc 'expression-guide.md Mục X' tương ứng."
                    )
                    missing_ref_reported = True
            elif l_type != "clause_parity_lock":
                errors.append(
                    f"Câu khóa #{idx}: 'lock_type' phải là 'clause_parity_lock' hoặc 'special_structure_exception' "
                    f"(hiện là: '{l_type}')"
                )

            if mentions_ref and not ref and not missing_ref_reported:
                errors.append(f"Câu khóa #{idx}: 'note' có tham khảo hướng dẫn hoặc mẫu nhưng thiếu trường 'reference'.")
            if STYLE_REFERENCE.search(ref) and not SECTION_REFERENCE.search(ref):
                errors.append(
                    f"Câu khóa #{idx} (reference): Khi dẫn chiếu hướng dẫn cần ghi rõ số Mục cụ thể "
                    "(dạng: 'expression-guide.md Mục X.Y' hoặc 'expression-guide.md Mục X')."
                )

    # 5. Quét từ cấm trên phương án tiếng Việt
    from linter import check_text_violations, load_rules_from_guide

    context_rules = {}
    guide_rules = load_rules_from_guide(guide_path, context_rules)
    if not guide_rules:
        errors.append(f"Không nạp được quy tắc linter từ {guide_path.name}.")
    lint_targets = [("Câu khóa", locked_sentences, "locked_vietnamese")]
    if isinstance(traps, list):
        lint_targets.append(("Bẫy", traps, "mandatory_plain_vietnamese"))
    for label, entries, field in lint_targets:
        for idx, entry in enumerate(entries, start=1):
            text = str(entry.get(field, ""))
            context_warnings = []
            for reason, fix in check_text_violations(text, guide_rules, context_warnings, context_rules):
                errors.append(f"{label} #{idx} ({field}): {reason} ➔ {fix}")
            for reason, note in context_warnings:
                warnings.append(f"{label} #{idx} ({field}): {reason} ➔ {note}")

    # In báo cáo kết quả
    print("=" * 80)
    print(f"BÁO CÁO KIỂM ĐỊNH TIỀN KIỂM TƯ DUY (PRE-FLIGHT GATE): {preflight_path.name}")
    print(f"Chương: {chapter} | Dung lượng JP: {char_count} ký tự ({level_name})")
    print(f"Số câu khóa (locked_sentences): {len(locked_sentences)}/{min_locks_required} min")
    print("=" * 80)

    if errors:
        print(f"❌ [FAILED] File tiền kiểm tư duy CHƯA ĐẠT CHUẨN ({len(errors)} lỗi phát hiện):\n")
        for err in errors:
            print(f"  • {err}")
        print("\n💡 Main Agent bắt buộc phải bổ sung và sửa toàn bộ lỗi trên trước khi bắt đầu Pha 2!")
        print("=" * 80)
        return False
    else:
        for warning in warnings:
            print(f"⚠️ [WARNING] {warning}")
        status = "PASSED WITH WARNINGS" if warnings else "SUCCESS"
        print(f"✅ [{status}] 0 lỗi cơ học trong tiền kiểm.")
        print("👉 Main Agent được phép tiến hành Pha 2 (Dịch bản thô theo các câu đã khóa).")
        print("=" * 80)
        return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Kiểm định tiền kiểm Schema v2 trước khi dịch.")
    parser.add_argument("preflight", type=Path, help="File .preflight.json")
    args = parser.parse_args()

    workspace = find_workspace_root()
    success = validate_preflight(args.preflight.resolve(), workspace)
    sys.exit(0 if success else 1)
