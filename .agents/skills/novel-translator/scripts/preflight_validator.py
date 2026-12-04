#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pre-Flight Thinking Gate Validator (Schema v2) - Novel Translator Guardrail
Kiểm tra cơ học tính hợp lệ của file .preflight.json trước khi Main Agent được phép dịch:
- Bẫy thực tế khớp nguyên tác (ngưỡng động min(phát hiện, 3/5/7))
- Danh sách câu khóa tổng hợp `locked_sentences` (ngưỡng 2/4/5)
- Dẫn chiếu bắt buộc tới human-samples.md và kiểm tra từ cấm bằng linter.py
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

STYLE_REFERENCE = re.compile(r"human-samples|style-guide|expression-guide", re.IGNORECASE)
SECTION_REFERENCE = re.compile(r"mục\s*\d+", re.IGNORECASE)
HUMAN_SAMPLE_NAME = re.compile(r"human-samples(?:\.md)?", re.IGNORECASE)
HUMAN_SAMPLE_SECTION = re.compile(r"human-samples(?:\.md)?[^\n|;]*?mục\s*\d+(?:[a-z])?(?:\.\d+)?", re.IGNORECASE)

try:
    from trap_scanner import find_phrase_positions, scan_chapter_traps
except ImportError:
    script_dir = Path(__file__).resolve().parent
    sys.path.insert(0, str(script_dir))
    from trap_scanner import find_phrase_positions, scan_chapter_traps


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
    required_fields = ["chapter", "anti_ai_traps_identified", "locked_sentences"]
    for f in required_fields:
        if f not in data:
            errors.append(f"Thiếu trường bắt buộc cấp 1: '{f}'")

    chapter = data.get("chapter")
    traps = data.get("anti_ai_traps_identified", [])
    locked_sentences = data.get("locked_sentences", [])

    # 2. Đọc file nguyên tác tương ứng để xác định ngưỡng động & bẫy thực tế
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
        detected_real_traps = scan_chapter_traps(jp_text, guide_path)
    except (OSError, ValueError) as e:
        print(f"❌ [ERROR] Không thể kiểm tra nguồn chương {chapter}: {e}")
        return False

    char_count = len(jp_text)
    if char_count < 2500:
        level_name, trap_cap, lock_target = "Ngắn (<2.5k)", 3, 2
    elif char_count <= 5000:
        level_name, trap_cap, lock_target = "Tiêu chuẩn (2.5k-5k)", 5, 4
    else:
        level_name, trap_cap, lock_target = "Dài (>5k)", 7, 5

    jp_lines = jp_text.splitlines()
    body = re.sub(r"^\s*(?:\d+[^\S\n]+|第\s*\d+\s*[話章])[^\n]*\n", "", jp_text, count=1)
    units = {part.strip() for part in re.split(r"[。！？!?\n]+", body) if re.search(r"\w", part)}
    available = max(1, len(units))
    min_locks_required = min(lock_target, available)
    min_traps_required = min(len(detected_real_traps), trap_cap)

    for label, entries in (
        ("anti_ai_traps_identified", traps),
        ("locked_sentences", locked_sentences),
    ):
        if not isinstance(entries, list) or not all(isinstance(entry, dict) for entry in entries):
            errors.append(f"'{label}' phải là danh sách đối tượng.")

    if errors:
        for error in errors:
            print(f"❌ [ERROR] {error}")
        return False

    # 3. Kiểm tra danh mục bẫy từ cấm
    matches_by_phrase = {}
    for trap in detected_real_traps:
        for variant in trap["matched_variants"]:
            matches_by_phrase.setdefault(variant, trap["primary_jp"])
    matches_by_phrase.update((trap["primary_jp"], trap["primary_jp"]) for trap in detected_real_traps)

    matched_traps = set()
    for idx, trap in enumerate(traps, start=1):
        for field in ("jp_phrase", "ai_risk_escalation", "mandatory_plain_vietnamese", "rule_reference"):
            if not isinstance(trap.get(field), str) or not trap[field].strip():
                errors.append(f"Bẫy #{idx}: Thiếu trường '{field}' hoặc giá trị rỗng.")
        phrase = str(trap.get("jp_phrase", "")).strip()
        if "jp_start_line" not in trap:
            errors.append(f"Bẫy #{idx}: Thiếu 'jp_start_line'.")
        else:
            line = trap["jp_start_line"]
            if type(line) is not int or not 1 <= line <= len(jp_lines):
                errors.append(f"Bẫy #{idx}: 'jp_start_line' ({line}) không hợp lệ.")
            elif phrase not in jp_lines[line - 1]:
                primary_guess = matches_by_phrase.get(phrase)
                alts = []
                if primary_guess:
                    for t in detected_real_traps:
                        if t["primary_jp"] == primary_guess:
                            alts = [v for v in t["matched_variants"] if find_phrase_positions(jp_lines[line - 1], v)]
                            break
                if alts:
                    errors.append(
                        f"Bẫy #{idx}: 'jp_phrase' ({phrase!r}) không xuất hiện nguyên văn tại dòng {line}. "
                        f"Dòng này khớp biến thể: {', '.join(repr(a) for a in alts)} — hãy điền đúng cụm khớp trên dòng đó."
                    )
                else:
                    errors.append(f"Bẫy #{idx}: 'jp_phrase' không khớp dòng JP tại 'jp_start_line'.")
            elif phrase in matches_by_phrase and not find_phrase_positions(jp_lines[line - 1], phrase):
                errors.append(
                    f"Bẫy #{idx}: Cụm {phrase!r} tại dòng {line} đã bị bộ lọc ngữ cảnh loại trừ (dương tính giả/bán giả); "
                    "hãy chọn dòng khớp hợp lệ từ context_matcher.py hoặc trap_scanner.py."
                )

        primary = matches_by_phrase.get(phrase)
        if primary is None:
            errors.append(f"Bẫy #{idx}: {phrase!r} không khớp với bảng bẫy của chương (Mục 4 của context_matcher.py).")
        elif primary in matched_traps:
            errors.append(f"Bẫy #{idx}: Trùng bẫy {primary!r}.")
        else:
            matched_traps.add(primary)

    if len(matched_traps) < min_traps_required:
        examples = ", ".join(trap["primary_jp"] for trap in detected_real_traps[:8])
        errors.append(f"Chỉ khớp {len(matched_traps)}/{min_traps_required} bẫy thực tế. Có thể chọn: {examples}.")

    # 4. Kiểm tra danh sách câu khóa tổng hợp (locked_sentences - ngưỡng 2 - 4 - 5)
    human_sample_refs_count = 0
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
                        "dẫn chiếu 'expression-guide.md Mục 1' hoặc mục cụ thể đã dùng."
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
                    f"Câu khóa #{idx} (reference): Khi dẫn chiếu hướng dẫn hoặc mẫu cần ghi rõ số Mục cụ thể "
                    "(ví dụ: 'expression-guide.md Mục 1.2 | human-samples.md Mục 17A.2')."
                )
            if HUMAN_SAMPLE_NAME.search(ref):
                if HUMAN_SAMPLE_SECTION.search(ref):
                    human_sample_refs_count += 1
                else:
                    errors.append(
                        f"Câu khóa #{idx} (reference): Đã nhắc tới 'human-samples.md' nhưng thiếu mã Mục cụ thể "
                        "(ví dụ: 'human-samples.md Mục 17A.2')."
                    )

    if human_sample_refs_count == 0:
        errors.append(
            "Hồ sơ tiền kiểm bắt buộc có ít nhất 1 dẫn chiếu mã mẫu cụ thể từ human-samples.md "
            "(ví dụ: 'human-samples.md Mục 17A.2') trong trường 'reference' của 'locked_sentences' "
            "sau khi tra cứu qua sample_extractor.py."
        )

    # 5. Quét từ cấm trên phương án tiếng Việt
    from linter import check_text_violations, load_rules_from_guide

    context_rules = {}
    guide_rules = load_rules_from_guide(guide_path, context_rules)
    if not guide_rules:
        errors.append(f"Không nạp được quy tắc linter từ {guide_path.name}.")
    for label, entries, field in (
        ("Bẫy", traps, "mandatory_plain_vietnamese"),
        ("Câu khóa", locked_sentences, "locked_vietnamese"),
    ):
        for idx, entry in enumerate(entries, start=1):
            text = str(entry.get(field, ""))
            context_warnings = []
            for reason, fix in check_text_violations(text, guide_rules, context_warnings, context_rules):
                errors.append(f"{label} #{idx} ({field}): {reason} ➔ {fix}")
            for reason, note in context_warnings:
                warnings.append(f"{label} #{idx} ({field}): {reason} ➔ {note}")

    # In báo cáo kết quả
    trap_cap_note = f"; hạ động từ trần {trap_cap}" if len(detected_real_traps) < trap_cap else f"; trần {trap_cap}"
    print("=" * 80)
    print(f"BÁO CÁO KIỂM ĐỊNH TIỀN KIỂM TƯ DUY (PRE-FLIGHT GATE): {preflight_path.name}")
    print(f"Chương: {chapter} | Dung lượng JP: {char_count} ký tự ({level_name}) | Bẫy thực tế phát hiện: {len(detected_real_traps)}")
    print(f"Số bẫy từ cấm đã khóa: {len(traps)} (Khớp thực tế: {len(matched_traps)}/{min_traps_required} min{trap_cap_note})")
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
