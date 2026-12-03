#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pre-Flight Thinking Gate Validator - Novel Translator Guardrail
Kiểm tra cơ học tính hợp lệ của file .preflight.json trước khi Main Agent được phép dịch.
Kiểm tra cấu trúc, vị trí câu và bẫy đã khai báo so với nguồn.
Tích hợp Trap Scanner (Hướng 2): Quét bẫy thực tế trong nguyên tác và bắt buộc AI giải trình.
"""

import argparse
import sys
import os
import re
import json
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


# Nạp module trap_scanner cùng thư mục
try:
    from trap_scanner import scan_chapter_traps
except ImportError:
    script_dir = Path(__file__).resolve().parent
    sys.path.insert(0, str(script_dir))
    from trap_scanner import scan_chapter_traps


def find_workspace_root() -> Path:
    current = Path.cwd()
    workspace = current
    while workspace.parent != workspace:
        if (workspace / ".agents").exists():
            return workspace
        workspace = workspace.parent
    return current


def validate_preflight(preflight_path: Path, workspace_root: Path, *, allow_legacy: bool = False) -> bool:
    """Kiểm tra toàn diện file preflight JSON với cơ chế quét bẫy động (Hướng 2)."""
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

    # 1. Kiểm tra các trường bắt buộc cấp 1
    required_fields = ["chapter", "anti_ai_traps_identified", "syntactic_rhythm_locks", "key_sentences_drill", "structural_parity_commitments"]
    for f in required_fields:
        if f not in data:
            errors.append(f"Thiếu trường bắt buộc cấp 1: '{f}'")

    chapter = data.get("chapter")
    traps = data.get("anti_ai_traps_identified", [])
    syntax_locks = data.get("syntactic_rhythm_locks", [])
    drills = data.get("key_sentences_drill", [])
    commitments = data.get("structural_parity_commitments", {})

    # 2. Đọc file nguyên tác tương ứng để xác định ngưỡng động & bẫy thực tế (Hướng 2)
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
        level_name, trap_cap, syntax_target, drill_target = "Ngắn (<2.5k)", 3, 2, 2
    elif char_count <= 5000:
        level_name, trap_cap, syntax_target, drill_target = "Tiêu chuẩn (2.5k-5k)", 5, 4, 3
    else:
        level_name, trap_cap, syntax_target, drill_target = "Dài (>5k)", 7, 6, 3

    # Ước lượng số đơn vị nguồn khác nhau để chương rất ngắn vẫn đủ mẫu.
    jp_lines = jp_text.splitlines()
    body = re.sub(r"^\s*(?:\d+[^\S\n]+|第\s*\d+\s*[話章])[^\n]*\n", "", jp_text, count=1)
    units = {part.strip() for part in re.split(r"[。！？!?\n]+", body) if re.search(r"\w", part)}
    available = max(1, len(units))
    min_syntax_locks_required = min(syntax_target, available)
    min_drills_required = min(drill_target, available)
    min_traps_required = min(len(detected_real_traps), trap_cap)

    for label, entries in (
        ("anti_ai_traps_identified", traps),
        ("syntactic_rhythm_locks", syntax_locks),
        ("key_sentences_drill", drills),
    ):
        if not isinstance(entries, list) or not all(isinstance(entry, dict) for entry in entries):
            errors.append(f"'{label}' phải là danh sách đối tượng.")

    if errors:
        for error in errors:
            print(f"❌ [ERROR] {error}")
        return False

    matches_by_phrase = {}
    for trap in detected_real_traps:
        for variant in trap["matched_variants"]:
            matches_by_phrase.setdefault(variant, trap["primary_jp"])
    matches_by_phrase.update((trap["primary_jp"], trap["primary_jp"]) for trap in detected_real_traps)

    legacy_positions = allow_legacy and all("jp_start_line" not in entry for entry in syntax_locks + drills)
    matched_traps = set()
    for idx, trap in enumerate(traps, start=1):
        for field in ("jp_phrase", "ai_risk_escalation", "mandatory_plain_vietnamese", "rule_reference"):
            if not isinstance(trap.get(field), str) or not trap[field].strip():
                errors.append(f"Bẫy #{idx}: Thiếu trường '{field}' hoặc giá trị rỗng.")
        phrase = str(trap.get("jp_phrase", "")).strip()
        if legacy_positions:
            phrase = re.sub(r"\s*\([^()]*\)$", "", phrase)
        if "jp_start_line" not in trap:
            if not allow_legacy:
                errors.append(f"Bẫy #{idx}: Thiếu 'jp_start_line'.")
        elif "jp_start_line" in trap:
            line = trap["jp_start_line"]
            if type(line) is not int or not 1 <= line <= len(jp_lines):
                errors.append(f"Bẫy #{idx}: 'jp_start_line' ({line}) không hợp lệ.")
            elif phrase not in jp_lines[line - 1]:
                primary_guess = matches_by_phrase.get(phrase)
                alts = []
                if primary_guess:
                    for t in detected_real_traps:
                        if t["primary_jp"] == primary_guess:
                            alts = [v for v in t["matched_variants"] if v in jp_lines[line - 1]]
                            break
                if alts:
                    errors.append(
                        f"Bẫy #{idx}: 'jp_phrase' ({phrase!r}) không xuất hiện nguyên văn tại dòng {line}. "
                        f"Dòng này khớp biến thể: {', '.join(repr(a) for a in alts)} — hãy điền đúng cụm khớp trên dòng đó."
                    )
                else:
                    errors.append(f"Bẫy #{idx}: 'jp_phrase' không khớp dòng JP tại 'jp_start_line'.")
        primary = matches_by_phrase.get(phrase)
        if primary is None and legacy_positions and phrase and phrase in jp_text:
            warnings.append(f"Bẫy cũ #{idx}: {phrase!r} có trong nguồn nhưng không còn trong bảng bẫy của chương (Mục 4 của context_matcher.py).")
            continue
        if primary is None:
            errors.append(f"Bẫy #{idx}: {phrase!r} không khớp với bảng bẫy của chương (Mục 4 của context_matcher.py).")
        elif primary in matched_traps:
            errors.append(f"Bẫy #{idx}: Trùng bẫy {primary!r}.")
        else:
            matched_traps.add(primary)
    if len(matched_traps) < min_traps_required:
        examples = ", ".join(trap["primary_jp"] for trap in detected_real_traps[:8])
        errors.append(f"Chỉ khớp {len(matched_traps)}/{min_traps_required} bẫy thực tế. Có thể chọn: {examples}.")

    locked_by_source = {}
    for label, entries in (("Khóa cú pháp", syntax_locks), ("Câu đối chiếu", drills)):
        seen_positions = set()
        for idx, entry in enumerate(entries, start=1):
            if "jp_start_line" not in entry:
                if not legacy_positions:
                    errors.append(f"{label} #{idx}: Thiếu 'jp_start_line'.")
                continue
            line = entry["jp_start_line"]
            if type(line) is not int or not 1 <= line <= len(jp_lines):
                errors.append(f"{label} #{idx}: 'jp_start_line' phải là dòng hợp lệ trong nguyên tác.")
                continue
            phrase = re.sub(r"\s+", "", str(entry.get("jp_sentence", "")))
            first_line = re.sub(r"\s+", "", jp_lines[line - 1])
            remaining = re.sub(r"\s+", "", "".join(jp_lines[line - 1:]))
            # Giới hạn vị trí bắt đầu vào dòng đã ghi, kể cả khi cụm xuất hiện lặp lại.
            if not phrase or remaining.find(phrase, 0, len(first_line) + len(phrase) - 1) == -1:
                errors.append(f"{label} #{idx}: 'jp_sentence' không bắt đầu tại dòng JP đã ghi.")
                continue

            position = (line, phrase)
            if position in seen_positions:
                errors.append(f"{label} #{idx}: Trùng câu JP tại dòng {line} trong cùng danh sách.")
                continue
            seen_positions.add(position)
            locked_vietnamese = str(entry.get("locked_vietnamese", "")).strip()
            previous = locked_by_source.setdefault(position, locked_vietnamese)
            if previous != locked_vietnamese:
                errors.append(f"{label} #{idx}: 'locked_vietnamese' khác giữa hai danh sách cho cùng câu JP tại dòng {line}.")

    human_sample_refs_count = 0

    # 5. Kiểm tra danh mục khóa nhịp cú pháp (syntactic_rhythm_locks - ngưỡng 2 - 4 - 6)
    if not isinstance(syntax_locks, list) or len(syntax_locks) < min_syntax_locks_required:
        errors.append(f"Danh sách khóa nhịp cú pháp (syntactic_rhythm_locks) phải có ít nhất {min_syntax_locks_required} câu (hiện có: {len(syntax_locks) if isinstance(syntax_locks, list) else 0})")
    else:
        for idx, sl in enumerate(syntax_locks, start=1):
            for subf in ["jp_sentence", "lock_type", "syntax_rationale", "locked_vietnamese"]:
                if subf not in sl or not str(sl[subf]).strip():
                    errors.append(f"Khóa cú pháp #{idx}: Thiếu trường '{subf}' hoặc giá trị rỗng")

            l_type = str(sl.get("lock_type", "")).strip()
            rationale = str(sl.get("syntax_rationale", ""))
            ref = str(sl.get("reference", "")).strip()
            mentions_ref = STYLE_REFERENCE.search(rationale) or SECTION_REFERENCE.search(rationale)

            missing_ref_reported = False
            if l_type == "special_structure_exception":
                if not ref:
                    errors.append(
                        f"Khóa cú pháp #{idx} (special_structure_exception): Bắt buộc phải có trường 'reference' "
                        f"dẫn chiếu 'expression-guide.md Mục 1' hoặc mục cụ thể đã dùng trong cẩm nang hoặc bài mẫu."
                    )
                    missing_ref_reported = True
            elif l_type != "clause_parity_lock":
                errors.append(f"Khóa cú pháp #{idx}: 'lock_type' phải là 'clause_parity_lock' hoặc 'special_structure_exception' (hiện là: '{l_type}')")

            if mentions_ref and not ref and not missing_ref_reported:
                errors.append(f"Khóa cú pháp #{idx}: 'syntax_rationale' có tham khảo hướng dẫn hoặc mẫu nhưng thiếu trường 'reference'.")
            if STYLE_REFERENCE.search(ref) and not SECTION_REFERENCE.search(ref):
                errors.append(f"Khóa cú pháp #{idx} (reference): Khi dẫn chiếu hướng dẫn hoặc mẫu cần ghi rõ số Mục cụ thể (ví dụ: 'expression-guide.md Mục 1.2 | human-samples.md Mục 17A.2').")
            if HUMAN_SAMPLE_NAME.search(ref):
                if HUMAN_SAMPLE_SECTION.search(ref):
                    human_sample_refs_count += 1
                else:
                    errors.append(f"Khóa cú pháp #{idx} (reference): Đã nhắc tới 'human-samples.md' nhưng thiếu mã Mục cụ thể (ví dụ: 'human-samples.md Mục 17A.2').")

    # 6. Kiểm tra số lượng câu phẫu thuật then chốt (Key Sentences Drill)
    if not isinstance(drills, list) or len(drills) < min_drills_required:
        errors.append(f"Danh sách câu phẫu thuật (key_sentences_drill) phải có ít nhất {min_drills_required} câu (hiện có: {len(drills) if isinstance(drills, list) else 0})")
    else:
        for idx, d in enumerate(drills, start=1):
            req_subfields = ["jp_sentence", "zero_padding_check", "plain_verb_check", "length_ceiling_target", "locked_vietnamese"]
            if legacy_positions and (type(d.get("scene_block_id")) is not int or d["scene_block_id"] < 0):
                errors.append(f"Câu đối chiếu #{idx}: Thiếu 'jp_start_line' hoặc chỉ mục 'scene_block_id' của tiền kiểm cũ.")
            if chapter >= 71 or "jp_start_line" in d:
                req_subfields.append("semantic_completeness_check")
            for subf in req_subfields:
                if subf not in d or not str(d[subf]).strip():
                    errors.append(f"Câu phẫu thuật #{idx}: Thiếu trường '{subf}' hoặc giá trị rỗng")

            drill_notes = f"{d.get('zero_padding_check', '')} {d.get('plain_verb_check', '')}"
            ref = str(d.get("reference", "")).strip()
            if (STYLE_REFERENCE.search(drill_notes) or SECTION_REFERENCE.search(drill_notes)) and not ref:
                errors.append(f"Câu phẫu thuật #{idx}: Có tham khảo hướng dẫn hoặc mẫu trong phần phân tích nhưng thiếu trường 'reference'.")
            if STYLE_REFERENCE.search(ref) and not SECTION_REFERENCE.search(ref):
                errors.append(f"Câu phẫu thuật #{idx} (reference): Khi dẫn chiếu hướng dẫn hoặc mẫu cần ghi rõ số Mục cụ thể (ví dụ: 'human-samples.md Mục 8.1').")
            if HUMAN_SAMPLE_NAME.search(ref):
                if HUMAN_SAMPLE_SECTION.search(ref):
                    human_sample_refs_count += 1
                else:
                    errors.append(f"Câu phẫu thuật #{idx} (reference): Đã nhắc tới 'human-samples.md' nhưng thiếu mã Mục cụ thể (ví dụ: 'human-samples.md Mục 8.1').")

    if not allow_legacy and human_sample_refs_count == 0:
        errors.append(
            "Hồ sơ tiền kiểm mới bắt buộc có ít nhất 1 dẫn chiếu mã mẫu cụ thể từ human-samples.md "
            "(ví dụ: 'human-samples.md Mục 17A.2') trong trường 'reference' của 'syntactic_rhythm_locks' "
            "hoặc 'key_sentences_drill' sau khi tra cứu qua sample_extractor.py."
        )

    # 7. Kiểm tra các cam kết cấu trúc (structural_parity_commitments)
    if not isinstance(commitments, dict):
        errors.append("Trường 'structural_parity_commitments' phải là một đối tượng JSON (dict)")
    else:
        for c_field in ["no_implicit_exposition", "no_melodrama", "no_onomatopoeia_invention"]:
            if commitments.get(c_field) is not True:
                errors.append(f"Cam kết cấu trúc '{c_field}' phải được đặt là `true`")

    from linter import check_text_violations, load_rules_from_guide

    context_rules = {}
    guide_rules = load_rules_from_guide(guide_path, context_rules)
    if not guide_rules:
        errors.append(f"Không nạp được quy tắc linter từ {guide_path.name}.")
    for label, entries, field in (
        ("Bẫy", traps, "mandatory_plain_vietnamese"),
        ("Khóa cú pháp", syntax_locks, "locked_vietnamese"),
        ("Câu đối chiếu", drills, "locked_vietnamese"),
    ):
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
    print(f"Chương: {chapter} | Dung lượng JP: {char_count} ký tự ({level_name}) | Bẫy thực tế phát hiện: {len(detected_real_traps)}")
    print(f"Số bẫy từ cấm đã khóa: {len(traps) if isinstance(traps, list) else 0} (Khớp thực tế: {len(matched_traps)}/{min_traps_required} min)")
    print(f"Số câu khóa nhịp cú pháp: {len(syntax_locks) if isinstance(syntax_locks, list) else 0}/{min_syntax_locks_required} min")
    print(f"Số câu phẫu thuật: {len(drills) if isinstance(drills, list) else 0}/{min_drills_required} min")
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
    parser = argparse.ArgumentParser(description="Kiểm định tiền kiểm trước khi dịch.")
    parser.add_argument("preflight", type=Path, help="File .preflight.json")
    parser.add_argument("--legacy", action="store_true", help="Cho phép hồ sơ cũ chưa ghi vị trí dòng JP.")
    args = parser.parse_args()

    workspace = find_workspace_root()
    success = validate_preflight(args.preflight.resolve(), workspace, allow_legacy=args.legacy)
    sys.exit(0 if success else 1)
