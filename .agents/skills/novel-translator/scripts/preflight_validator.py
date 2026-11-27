#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pre-Flight Thinking Gate Validator - Novel Translator Guardrail
Kiểm tra cơ học tính hợp lệ của file .preflight.json trước khi Main Agent được phép dịch.
Đảm bảo 100% LLM đã thực hiện phẫu thuật tư duy, quét sạch bẫy thực tế và khóa trước câu then chốt.
Tích hợp Trap Scanner (Hướng 2): Quét bẫy thực tế trong nguyên tác và bắt buộc AI giải trình.
"""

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


def validate_preflight(preflight_path: Path, workspace_root: Path) -> bool:
    """Kiểm tra toàn diện file preflight JSON với cơ chế quét bẫy động (Hướng 2)."""
    if not preflight_path.exists():
        print(f"❌ [ERROR] Không tìm thấy file tiền kiểm tư duy: {preflight_path}")
        print("💡 Main Agent bắt buộc phải tạo file .agents/resources/[số].preflight.json ở cuối Pha 1!")
        return False

    try:
        data = json.loads(preflight_path.read_text(encoding="utf-8"))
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
    jp_path = workspace_root / ".agents" / "resources" / f"{chapter}_jp.txt"
    char_count = 0
    detected_real_traps = []

    guide_path = workspace_root / ".agents" / "references" / "anti-ai-guide.md"

    if jp_path.exists():
        jp_text = jp_path.read_text(encoding="utf-8")
        char_count = len(jp_text)
        detected_real_traps = scan_chapter_traps(jp_text, guide_path)
    else:
        warnings.append(f"Không tìm thấy file nguyên tác {jp_path.name}, áp dụng ngưỡng mặc định.")

    # Xác định ngưỡng linh hoạt theo 3 cấp độ dung lượng và bẫy thực tế
    if char_count > 0 and char_count < 2500:
        # Cấp độ 1: Chương ngắn (< 2.500 ký tự JP)
        level_name = "Ngắn (<2.5k)"
        min_drills_required = 2
        min_traps_required = max(1, min(len(detected_real_traps), 3))
        min_syntax_locks_required = 2
    elif char_count >= 2500 and char_count <= 5000:
        # Cấp độ 2: Chương tiêu chuẩn (2.500 - 5.000 ký tự JP)
        level_name = "Tiêu chuẩn (2.5k-5k)"
        min_drills_required = 3
        min_traps_required = max(3, min(len(detected_real_traps), 5))
        min_syntax_locks_required = 4
    else:
        # Cấp độ 3: Chương dài (> 5.000 ký tự JP)
        level_name = "Dài (>5k)"
        min_drills_required = 3
        min_traps_required = max(5, min(len(detected_real_traps), 7))
        min_syntax_locks_required = 6

    # 3. Kiểm tra số lượng & chất lượng bẫy từ cấm (anti_ai_traps_identified)
    if not isinstance(traps, list) or len(traps) < min_traps_required:
        errors.append(f"Danh sách bẫy từ cấm (anti_ai_traps_identified) phải có ít nhất {min_traps_required} bẫy (hiện có: {len(traps) if isinstance(traps, list) else 0})")
    else:
        for idx, t in enumerate(traps, start=1):
            for subf in ["jp_phrase", "ai_risk_escalation", "mandatory_plain_vietnamese", "rule_reference"]:
                if subf not in t or not str(t[subf]).strip():
                    errors.append(f"Bẫy #{idx}: Thiếu trường '{subf}' hoặc giá trị rỗng")

    # 4. Kiểm tra độ khớp với bẫy thực tế trong chương (Hướng 2: Real Traps Matching)
    if detected_real_traps and isinstance(traps, list):
        # Thu thập các từ JP được AI khai báo
        declared_jp = []
        for t in traps:
            p = str(t.get("jp_phrase", "")).strip()
            if p:
                declared_jp.append(p)

        matched_real_traps = []
        for rt in detected_real_traps:
            for dec in declared_jp:
                if rt["primary_jp"] in dec or any(v in dec for v in rt["matched_variants"]):
                    matched_real_traps.append(rt["primary_jp"])
                    break

        matched_real_traps = list(dict.fromkeys(matched_real_traps))
        required_matches = min(len(detected_real_traps), min_traps_required)

        if len(matched_real_traps) < required_matches:
            top_suggestions = [f"`{t['primary_jp']}` ({t['section']})" for t in detected_real_traps[:8]]
            errors.append(
                f"Độ bao phủ bẫy thực tế chưa đạt: Chương này thực tế chứa {len(detected_real_traps)} bẫy từ cấm, "
                f"nhưng preflight mới chỉ khớp {len(matched_real_traps)}/{required_matches} bẫy thực tế. "
                f"Gợi ý các bẫy thực tế cần đưa vào: {', '.join(top_suggestions)}"
            )

    # 5. Kiểm tra danh mục khóa nhịp cú pháp (syntactic_rhythm_locks - ngưỡng 2 - 4 - 6)
    if not isinstance(syntax_locks, list) or len(syntax_locks) < min_syntax_locks_required:
        errors.append(f"Danh sách khóa nhịp cú pháp (syntactic_rhythm_locks) phải có ít nhất {min_syntax_locks_required} câu (hiện có: {len(syntax_locks) if isinstance(syntax_locks, list) else 0})")
    else:
        clause_parity_count = 0
        for idx, sl in enumerate(syntax_locks, start=1):
            for subf in ["jp_sentence", "lock_type", "syntax_rationale", "locked_vietnamese"]:
                if subf not in sl or not str(sl[subf]).strip():
                    errors.append(f"Khóa cú pháp #{idx}: Thiếu trường '{subf}' hoặc giá trị rỗng")

            l_type = str(sl.get("lock_type", "")).strip()
            rationale = str(sl.get("syntax_rationale", ""))
            ref = str(sl.get("reference", "")).strip()
            mentions_ref = bool(re.search(r"human-samples|style-guide|mục\s*\d+", rationale, re.IGNORECASE))

            missing_ref_reported = False
            if l_type == "clause_parity_lock":
                clause_parity_count += 1
            elif l_type == "special_structure_exception":
                if not ref:
                    errors.append(
                        f"Khóa cú pháp #{idx} (special_structure_exception): Bắt buộc phải có trường 'reference' "
                        f"dẫn chiếu rõ 'style-guide.md Mục 11.x' và/hoặc 'human-samples.md Mục X.Y' (tương tự audit.json)."
                    )
                    missing_ref_reported = True
            else:
                errors.append(f"Khóa cú pháp #{idx}: 'lock_type' phải là 'clause_parity_lock' hoặc 'special_structure_exception' (hiện là: '{l_type}')")

            if mentions_ref and not ref and not missing_ref_reported:
                errors.append(f"Khóa cú pháp #{idx}: 'syntax_rationale' có tham khảo style-guide/human-samples nhưng thiếu trường 'reference'.")
            if ref and ("human-samples" in ref.lower() or "style-guide" in ref.lower()):
                if not re.search(r"mục\s*\d+", ref, re.IGNORECASE):
                    errors.append(f"Khóa cú pháp #{idx} (reference): Khi dẫn chiếu style-guide.md hoặc human-samples.md cần ghi rõ số Mục cụ thể (ví dụ: 'style-guide.md Mục 11.2 | human-samples.md Mục 17A.2').")

        if clause_parity_count < 1:
            errors.append("Trong danh sách 'syntactic_rhythm_locks' bắt buộc phải có ít nhất 1 câu khóa không đổi cú pháp ('clause_parity_lock' - giữ nguyên số mệnh đề 1:1, cấm chèn liên từ).")

    # 6. Kiểm tra số lượng câu phẫu thuật then chốt (Key Sentences Drill)
    if not isinstance(drills, list) or len(drills) < min_drills_required:
        errors.append(f"Danh sách câu phẫu thuật (key_sentences_drill) phải có ít nhất {min_drills_required} câu (hiện có: {len(drills) if isinstance(drills, list) else 0})")
    else:
        for idx, d in enumerate(drills, start=1):
            req_subfields = ["scene_block_id", "jp_sentence", "zero_padding_check", "plain_verb_check", "length_ceiling_target", "locked_vietnamese"]
            if isinstance(chapter, int) and chapter >= 71:
                req_subfields.append("semantic_completeness_check")
            for subf in req_subfields:
                if subf not in d or not str(d[subf]).strip():
                    errors.append(f"Câu phẫu thuật #{idx}: Thiếu trường '{subf}' hoặc giá trị rỗng")

            drill_notes = f"{d.get('zero_padding_check', '')} {d.get('plain_verb_check', '')}"
            ref = str(d.get("reference", "")).strip()
            if re.search(r"human-samples|style-guide|mục\s*\d+", drill_notes, re.IGNORECASE) and not ref:
                errors.append(f"Câu phẫu thuật #{idx}: Có tham khảo style-guide/human-samples trong phần phân tích nhưng thiếu trường 'reference'.")
            if ref and ("human-samples" in ref.lower() or "style-guide" in ref.lower()):
                if not re.search(r"mục\s*\d+", ref, re.IGNORECASE):
                    errors.append(f"Câu phẫu thuật #{idx} (reference): Khi dẫn chiếu style-guide.md hoặc human-samples.md cần ghi rõ số Mục cụ thể (ví dụ: 'human-samples.md Mục 8.1').")

    # 7. Kiểm tra các cam kết cấu trúc (structural_parity_commitments)
    if not isinstance(commitments, dict):
        errors.append("Trường 'structural_parity_commitments' phải là một đối tượng JSON (dict)")
    else:
        for c_field in ["no_implicit_exposition", "no_melodrama", "no_onomatopoeia_invention"]:
            if commitments.get(c_field) is not True:
                errors.append(f"Cam kết cấu trúc '{c_field}' phải được đặt là `true`")

    # 7. Nạp linter để kiểm tra sạch từ cấm cho các câu tiếng Việt trong preflight
    sys.path.insert(0, str(workspace_root / ".agents" / "skills" / "novel-translator" / "scripts"))
    try:
        from linter import load_rules_from_guide, check_text_violations
        guide_rules = load_rules_from_guide(guide_path)

        # Quét các câu mandatory_plain_vietnamese
        if isinstance(traps, list):
            for idx, t in enumerate(traps, start=1):
                vi_cand = str(t.get("mandatory_plain_vietnamese", ""))
                v_list = check_text_violations(vi_cand, guide_rules)
                for reason, fix in v_list:
                    errors.append(f"Bẫy #{idx} (mandatory_plain_vietnamese): {reason} ➔ Gợi ý: {fix}")

        # Quét các câu locked_vietnamese trong drills
        if isinstance(drills, list):
            for idx, d in enumerate(drills, start=1):
                vi_cand = str(d.get("locked_vietnamese", ""))
                v_list = check_text_violations(vi_cand, guide_rules)
                for reason, fix in v_list:
                    errors.append(f"Câu phẫu thuật #{idx} (locked_vietnamese): {reason} ➔ Gợi ý: {fix}")

        # Quét các câu locked_vietnamese trong syntax_locks
        if isinstance(syntax_locks, list):
            for idx, sl in enumerate(syntax_locks, start=1):
                vi_cand = str(sl.get("locked_vietnamese", ""))
                v_list = check_text_violations(vi_cand, guide_rules)
                for reason, fix in v_list:
                    errors.append(f"Khóa cú pháp #{idx} (locked_vietnamese): {reason} ➔ Gợi ý: {fix}")

    except Exception as e:
        warnings.append(f"Không thể chạy quét từ cấm qua linter.py: {e}")

    # In báo cáo kết quả
    print("=" * 80)
    print(f"BÁO CÁO KIỂM ĐỊNH TIỀN KIỂM TƯ DUY (PRE-FLIGHT GATE): {preflight_path.name}")
    print(f"Chương: {chapter} | Dung lượng JP: {char_count} ký tự ({level_name}) | Bẫy thực tế phát hiện: {len(detected_real_traps)}")
    print(f"Số bẫy từ cấm đã khóa: {len(traps) if isinstance(traps, list) else 0} (Khớp thực tế: {len(matched_real_traps) if detected_real_traps else 'N/A'}/{min_traps_required} min)")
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
        if warnings:
            print("⚠️ Cảnh báo:")
            for w in warnings:
                print(f"  • {w}")
        print("✅ [SUCCESS] 0 lỗi! File tiền kiểm tư duy hoàn toàn hợp lệ và đạt chuẩn nghiêm ngặt!")
        print("👉 Main Agent được phép tiến hành Pha 2 (Dịch bản thô theo các câu đã khóa).")
        print("=" * 80)
        return True


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Sử dụng: python preflight_validator.py <file.preflight.json>")
        sys.exit(1)

    workspace = find_workspace_root()
    target_path = Path(sys.argv[1]).resolve()
    success = validate_preflight(target_path, workspace)
    sys.exit(0 if success else 1)
