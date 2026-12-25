#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pre-Flight Thinking Gate Validator - Novel Translator Guardrail
Kiểm tra cơ học tính hợp lệ của file .preflight.json trước khi Main Agent được phép dịch:
- Tầng 1: Hồ sơ chương `chapter_profile` (`pov_and_tone`, `entity_pronouns`, `chapter_risks`)
  (hỗ trợ tương thích ngược cho file chương cũ dùng `active_guidelines`)
- Tầng 2: Danh sách câu khóa tổng hợp `locked_sentences` (ngưỡng tối thiểu 2/3/3)
- Dẫn chiếu quy chuẩn động từ expression-guide.md và kiểm tra từ cấm bằng linter.py
"""

from __future__ import annotations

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
EXPRESSION_SUBCODE_RE = re.compile(r"\b(\d+\.\d+)\b")
LEGACY_EG_CODES = {
    *{f"1.{i}" for i in range(1, 10)},
    *{f"2.{i}" for i in range(1, 7)},
    *{f"3.{i}" for i in range(1, 10)},
}


def find_workspace_root() -> Path:
    current = Path.cwd()
    workspace = current
    while workspace.parent != workspace:
        if (workspace / ".agents").exists():
            return workspace
        workspace = workspace.parent
    return current


def _locate_jp_sentence_lines(jp_lines: list[str], jp_sentence: str) -> list[int]:
    """Tìm danh sách số dòng (1-indexed) nơi `jp_sentence` bắt đầu trong nguyên tác."""
    phrase = re.sub(r"\s+", "", str(jp_sentence or ""))
    if not phrase:
        return []
    hits: list[int] = []
    for idx in range(len(jp_lines)):
        first_line = re.sub(r"\s+", "", jp_lines[idx])
        if not first_line:
            continue
        remaining = re.sub(r"\s+", "", "".join(jp_lines[idx : idx + 6]))
        if remaining.find(phrase, 0, len(first_line) + len(phrase) - 1) != -1:
            # Đảm bảo vị trí khớp thực sự bắt đầu trên dòng `idx`
            pos = remaining.find(phrase)
            if 0 <= pos < len(first_line):
                hits.append(idx + 1)
    return hits


def _nearest_non_empty_line(jp_lines: list[str], ln: int, max_radius: int = 2) -> int | None:
    """Tìm dòng không trống gần nhất trong bán kính ±max_radius khi sample_lines rơi vào dòng trống cạnh câu."""
    for delta in range(1, max_radius + 1):
        for cand in (ln + delta, ln - delta):
            if 1 <= cand <= len(jp_lines) and jp_lines[cand - 1].strip():
                return cand
    return None


def _validate_sample_lines(
    sample_lines,
    label: str,
    jp_lines: list[str],
    errors: list[str],
    *,
    sync_lines: bool = False,
    synced_notes: list[str] | None = None,
):
    if not isinstance(sample_lines, list) or not (1 <= len(sample_lines) <= 5):
        errors.append(f"{label}: 'sample_lines' phải là danh sách gồm 1–5 số dòng.")
        return
    local_seen_lines: set[int] = set()
    for pos_i, ln in enumerate(sample_lines):
        if type(ln) is not int or not 1 <= ln <= len(jp_lines):
            errors.append(
                f"{label}: Số dòng {ln!r} không hợp lệ trong nguyên tác (1..{len(jp_lines)})."
            )
            continue
        if not jp_lines[ln - 1].strip():
            nearest = _nearest_non_empty_line(jp_lines, ln, max_radius=2)
            if sync_lines and nearest is not None and nearest not in local_seen_lines:
                sample_lines[pos_i] = nearest
                local_seen_lines.add(nearest)
                if synced_notes is not None:
                    synced_notes.append(f"{label}: sample_lines L{ln} (trống) → L{nearest}")
                continue
            hint = f" (dòng gần nhất có chữ: L{nearest}; dùng --sync-lines để tự đồng bộ)" if nearest else ""
            errors.append(f"{label}: Dòng {ln} trong nguyên tác là dòng trống.{hint}")
        elif ln in local_seen_lines:
            errors.append(f"{label}: Trùng số dòng {ln} trong 'sample_lines'.")
        else:
            local_seen_lines.add(ln)


def validate_preflight(preflight_path: Path, workspace_root: Path, *, sync_lines: bool = False) -> bool:
    """Kiểm tra file tiền kiểm hai tầng (chuẩn mới chapter_profile + tương thích ngược legacy)."""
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

    errors: list[str] = []
    warnings: list[str] = []
    synced_notes: list[str] = []
    is_legacy = "active_guidelines" in data and "chapter_profile" not in data

    # 1. Kiểm tra các trường bắt buộc cấp 1
    layer1_key = "active_guidelines" if is_legacy else "chapter_profile"
    for f in ("chapter", layer1_key, "locked_sentences"):
        if f not in data:
            errors.append(f"Thiếu trường bắt buộc cấp 1: '{f}'")

    if not is_legacy:
        allowed_top = {"chapter", "chapter_profile", "locked_sentences"}
        extra_top = set(data.keys()) - allowed_top
        if extra_top:
            errors.append(f"Trường cấp 1 không hợp lệ trong schema mới: {sorted(extra_top)}")

    chapter = data.get("chapter")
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
        level_name, lock_target = "Tiêu chuẩn (2.5k-5k)", 3
    else:
        level_name, lock_target = "Dài (>5k)", 3

    jp_lines = jp_text.splitlines()
    body = re.sub(r"^\s*(?:\d+[^\S\n]+|第\s*\d+\s*[話章])[^\n]*\n", "", jp_text, count=1)
    units = {part.strip() for part in re.split(r"[。！？!?\n]+", body) if re.search(r"\w", part)}
    available = max(1, len(units))
    min_locks_required = min(lock_target, available)

    if not isinstance(locked_sentences, list) or not all(isinstance(entry, dict) for entry in locked_sentences):
        errors.append("'locked_sentences' phải là danh sách đối tượng.")

    if errors:
        for error in errors:
            print(f"❌ [ERROR] {error}")
        return False

    # 3. Nạp động danh mục mã kỹ thuật từ expression-guide.md và kiểm định tầng 1
    script_dir = str(Path(__file__).resolve().parent)
    if script_dir not in sys.path:
        sys.path.insert(0, script_dir)
    from style_extractor import expression_items, load_expression_sections

    eg_sections = load_expression_sections()
    eg_items = expression_items(eg_sections)
    valid_eg_codes = {code for code in eg_items if "." in code}
    valid_eg_groups = {str(num) for num in eg_sections}
    allowed_codes = (valid_eg_codes | LEGACY_EG_CODES) if is_legacy else valid_eg_codes

    seen_codes: set[str] = set()
    seen_groups: set[str] = set()
    risk_count = 0

    if is_legacy:
        active_guidelines = data.get("active_guidelines")
        if not isinstance(active_guidelines, list) or not active_guidelines or not all(
            isinstance(entry, dict) for entry in active_guidelines
        ):
            errors.append("'active_guidelines' phải là danh sách đối tượng không rỗng.")
        else:
            risk_count = len(active_guidelines)
            for idx, item in enumerate(active_guidelines, start=1):
                code = str(item.get("code", "")).strip()
                if not code or code not in allowed_codes:
                    errors.append(
                        f"active_guidelines #{idx}: Mã 'code' ('{code}') không hợp lệ."
                    )
                elif code in seen_codes:
                    errors.append(f"active_guidelines #{idx}: Trùng mã '{code}'.")
                else:
                    seen_codes.add(code)
                    seen_groups.add(code.split(".", 1)[0])

                _validate_sample_lines(
                    item.get("sample_lines"),
                    f"active_guidelines #{idx} ({code or '?'})",
                    jp_lines,
                    errors,
                )
                guardrail = item.get("guardrail")
                if not isinstance(guardrail, str) or not guardrail.strip():
                    errors.append(f"active_guidelines #{idx} ({code or '?'}): Thiếu 'guardrail' hoặc giá trị rỗng.")

            if char_count >= 2500 and len(seen_groups) == 1 and len(valid_eg_groups) >= 2:
                only_group = next(iter(seen_groups))
                warnings.append(
                    f"active_guidelines mới ghi nhận 1 nhóm (Mục {only_group}.x) cho chương {char_count} ký tự."
                )
    else:
        profile = data.get("chapter_profile")
        if not isinstance(profile, dict):
            errors.append("'chapter_profile' phải là đối tượng JSON.")
        else:
            allowed_prof = {"pov_and_tone", "entity_pronouns", "chapter_risks"}
            extra_prof = set(profile.keys()) - allowed_prof
            if extra_prof:
                errors.append(f"chapter_profile chứa trường không hợp lệ: {sorted(extra_prof)}")

            pov = profile.get("pov_and_tone")
            if not isinstance(pov, str) or not pov.strip():
                errors.append("chapter_profile: Thiếu 'pov_and_tone' hoặc giá trị rỗng.")

            pronouns = profile.get("entity_pronouns")
            if not isinstance(pronouns, list) or any(not isinstance(p, str) or not p.strip() for p in pronouns):
                errors.append("chapter_profile: 'entity_pronouns' phải là danh sách chuỗi không rỗng (có thể là []).")

            risks = profile.get("chapter_risks")
            if not isinstance(risks, list) or not (1 <= len(risks) <= 5) or not all(isinstance(r, dict) for r in risks):
                errors.append("chapter_profile: 'chapter_risks' phải gồm 1–5 đối tượng rủi ro đặc thù của chương.")
            else:
                risk_count = len(risks)
                allowed_risk = {"focus", "sample_lines", "guardrail"}
                for idx, item in enumerate(risks, start=1):
                    extra_r = set(item.keys()) - allowed_risk
                    if extra_r:
                        errors.append(f"chapter_risks #{idx}: Trường không hợp lệ {sorted(extra_r)}.")
                    focus = item.get("focus")
                    if not isinstance(focus, str) or not focus.strip():
                        errors.append(f"chapter_risks #{idx}: Thiếu 'focus' hoặc giá trị rỗng.")
                    else:
                        for part in focus.split("|"):
                            if "style-guide" in part.lower():
                                continue
                            for m in EXPRESSION_SUBCODE_RE.finditer(part):
                                subcode = m.group(1)
                                if subcode not in valid_eg_codes:
                                    errors.append(
                                        f"chapter_risks #{idx} (focus): Mã 'Mục {subcode}' không tồn tại trong expression-guide.md."
                                    )
                    _validate_sample_lines(
                        item.get("sample_lines"),
                        f"chapter_risks #{idx}",
                        jp_lines,
                        errors,
                        sync_lines=sync_lines,
                        synced_notes=synced_notes,
                    )
                    guardrail = item.get("guardrail")
                    if not isinstance(guardrail, str) or not guardrail.strip():
                        errors.append(f"chapter_risks #{idx}: Thiếu 'guardrail' hoặc giá trị rỗng.")

    # 4. Kiểm tra danh sách câu khóa tổng hợp (locked_sentences - ngưỡng 2 - 3 - 3)
    seen_positions = set()

    if len(locked_sentences) < min_locks_required:
        errors.append(
            f"Danh sách câu khóa (locked_sentences) phải có ít nhất {min_locks_required} câu "
            f"(hiện có: {len(locked_sentences)})"
        )
    else:
        required_lock_fields = (
            ("jp_sentence", "lock_type", "locked_vietnamese", "note")
            if is_legacy
            else ("jp_sentence", "locked_vietnamese", "note")
        )
        allowed_lock_fields = {"jp_start_line", "jp_sentence", "locked_vietnamese", "note", "reference"}

        for idx, item in enumerate(locked_sentences, start=1):
            for subf in required_lock_fields:
                if subf not in item or not str(item[subf]).strip():
                    errors.append(f"Câu khóa #{idx}: Thiếu trường '{subf}' hoặc giá trị rỗng")

            if not is_legacy:
                if "lock_type" in item:
                    warnings.append(
                        f"Câu khóa #{idx}: Trường 'lock_type' đã bỏ trong chuẩn mới (có thể xóa)."
                    )
                extra_lock = set(item.keys()) - (allowed_lock_fields | {"lock_type"})
                if extra_lock:
                    errors.append(f"Câu khóa #{idx}: Trường không hợp lệ {sorted(extra_lock)}.")

            if "jp_start_line" not in item:
                found_lines = _locate_jp_sentence_lines(jp_lines, item.get("jp_sentence", ""))
                if sync_lines and len(found_lines) == 1:
                    item["jp_start_line"] = found_lines[0]
                    synced_notes.append(f"Câu khóa #{idx}: tự điền jp_start_line = L{found_lines[0]}")
                else:
                    hint = f" (tìm thấy tại dòng {found_lines[0]}; dùng --sync-lines để tự điền)" if len(found_lines) == 1 else ""
                    errors.append(f"Câu khóa #{idx}: Thiếu 'jp_start_line'.{hint}")
            if "jp_start_line" in item:
                line = item["jp_start_line"]
                phrase = re.sub(r"\s+", "", str(item.get("jp_sentence", "")))
                valid_at_line = False
                if type(line) is int and 1 <= line <= len(jp_lines):
                    first_line = re.sub(r"\s+", "", jp_lines[line - 1])
                    remaining = re.sub(r"\s+", "", "".join(jp_lines[line - 1:]))
                    valid_at_line = bool(phrase and remaining.find(phrase, 0, len(first_line) + len(phrase) - 1) != -1)

                if not valid_at_line:
                    found_lines = _locate_jp_sentence_lines(jp_lines, item.get("jp_sentence", ""))
                    if sync_lines and len(found_lines) == 1:
                        old_ln = line
                        line = found_lines[0]
                        item["jp_start_line"] = line
                        valid_at_line = True
                        synced_notes.append(f"Câu khóa #{idx}: jp_start_line L{old_ln} → L{line}")
                    elif type(line) is not int or not 1 <= line <= len(jp_lines):
                        hint = f" (tìm thấy tại dòng {found_lines[0]}; dùng --sync-lines)" if len(found_lines) == 1 else ""
                        errors.append(f"Câu khóa #{idx}: 'jp_start_line' phải là dòng hợp lệ trong nguyên tác.{hint}")
                    else:
                        hint = f" (tìm thấy tại dòng {found_lines[0]}; dùng --sync-lines để tự đồng bộ)" if len(found_lines) == 1 else ""
                        errors.append(f"Câu khóa #{idx}: 'jp_sentence' không bắt đầu tại dòng JP đã ghi.{hint}")

                if valid_at_line:
                    position = (line, phrase)
                    if position in seen_positions:
                        errors.append(f"Câu khóa #{idx}: Trùng câu JP tại dòng {line}.")
                    else:
                        seen_positions.add(position)

            note = str(item.get("note", ""))
            ref = str(item.get("reference", "")).strip()
            mentions_ref = STYLE_REFERENCE.search(note) or SECTION_REFERENCE.search(note)

            if is_legacy:
                l_type = str(item.get("lock_type", "")).strip()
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
            elif mentions_ref and not ref:
                warnings.append(
                    f"Câu khóa #{idx}: 'note' có nhắc hướng dẫn/mục; cân nhắc điền thêm trường 'reference' để tra nhanh."
                )

            if ref and STYLE_REFERENCE.search(ref) and not SECTION_REFERENCE.search(ref):
                errors.append(
                    f"Câu khóa #{idx} (reference): Khi dẫn chiếu hướng dẫn cần ghi rõ số Mục cụ thể "
                    "(dạng: 'expression-guide.md Mục X.Y' hoặc 'expression-guide.md Mục X')."
                )
            eg_ref_part = " ".join(
                part for part in ref.split("|") if "expression-guide" in part.lower()
            )
            if eg_ref_part:
                for match in EXPRESSION_SUBCODE_RE.finditer(eg_ref_part):
                    subcode = match.group(1)
                    if subcode not in allowed_codes:
                        errors.append(
                            f"Câu khóa #{idx} (reference): Mã 'Mục {subcode}' không tồn tại trong expression-guide.md."
                        )
                    elif is_legacy and seen_codes and subcode not in seen_codes:
                        warnings.append(
                            f"Câu khóa #{idx} (reference): Mã 'Mục {subcode}' chưa có trong 'active_guidelines'."
                        )

    # 5. Quét từ cấm trên phương án tiếng Việt
    from linter import check_text_violations, load_rules_from_guide

    context_rules = {}
    guide_rules = load_rules_from_guide(guide_path, context_rules)
    if not guide_rules:
        errors.append(f"Không nạp được quy tắc linter từ {guide_path.name}.")
    lint_targets = [("Câu khóa", locked_sentences, "locked_vietnamese")]
    for label, entries, field in lint_targets:
        for idx, entry in enumerate(entries, start=1):
            text = str(entry.get(field, ""))
            context_warnings = []
            for reason, fix in check_text_violations(text, guide_rules, context_warnings, context_rules):
                errors.append(f"{label} #{idx} ({field}): {reason} ➔ {fix}")
            for reason, note in context_warnings:
                warnings.append(f"{label} #{idx} ({field}): {reason} ➔ {note}")

    # Ghi lại file preflight nếu --sync-lines đã tự đồng bộ số dòng thực tế
    if sync_lines and synced_notes:
        preflight_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # In báo cáo kết quả
    print("=" * 80)
    mode_tag = " [Tương thích ngược legacy]" if is_legacy else ""
    print(f"BÁO CÁO KIỂM ĐỊNH TIỀN KIỂM TƯ DUY (PRE-FLIGHT GATE): {preflight_path.name}{mode_tag}")
    print(f"Chương: {chapter} | Dung lượng JP: {char_count} ký tự ({level_name})")
    if is_legacy:
        grp_text = ", ".join(sorted(seen_groups)) if seen_groups else "—"
        print(f"Hướng dẫn kích hoạt (active_guidelines legacy): {risk_count} mục (nhóm: {grp_text})")
    else:
        print(f"Hồ sơ chương (chapter_profile): {risk_count} rủi ro đặc thù")
    print(f"Số câu khóa (locked_sentences): {len(locked_sentences)}/{min_locks_required} min")
    if synced_notes:
        print(f"🔄 Đã tự đồng bộ số dòng (--sync-lines): {'; '.join(synced_notes)}")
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
        print("👉 Main Agent được phép tiến hành Pha 2 (Dịch tuần tự theo các câu đã khóa).")
        print("=" * 80)
        return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Kiểm định tiền kiểm hai tầng trước khi dịch.")
    parser.add_argument("preflight", type=Path, help="File .preflight.json")
    parser.add_argument(
        "--sync-lines",
        action="store_true",
        help="Tự động đồng bộ jp_start_line (khi jp_sentence khớp duy nhất) và sample_lines rơi vào dòng trống kế cận.",
    )
    args = parser.parse_args()

    workspace = find_workspace_root()
    success = validate_preflight(args.preflight.resolve(), workspace, sync_lines=args.sync_lines)
    sys.exit(0 if success else 1)
