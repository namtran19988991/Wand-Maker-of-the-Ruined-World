#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Negative Linter Pass - Novel Translator Guardrail
Tự động trích xuất 100% từ cấm & giải pháp thay thế từ anti-ai-guide.md.
Kiểm tra tự động, báo cáo số dòng vi phạm kèm gợi ý sửa đổi trực tiếp.
"""

import sys
import os

# Ngan chan tao bytecode cache (.pyc va __pycache__)
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
import os
import re
from pathlib import Path

# Ký tự dấu câu cấm tuyệt đối theo rule 01 & style-guide
BANNED_PUNCTUATION = [
    ("「", "Dấu ngoặc kép mở tiếng Nhật (phải đổi thành \"\")", "\""),
    ("」", "Dấu ngoặc kép đóng tiếng Nhật (phải đổi thành \"\")", "\""),
    ("『", "Dấu ngoặc kép đôi tiếng Nhật 『 (phải bỏ hoặc đổi thành \"\" theo style-guide)", "\" hoặc bỏ"),
    ("』", "Dấu ngoặc kép đôi tiếng Nhật 』 (phải bỏ hoặc đổi thành \"\" theo style-guide)", "\" hoặc bỏ"),
    ("……", "Dấu ba chấm tiếng Nhật …… (phải đổi thành ... tiếng Việt)", "..."),
    ("—", "Dấu gạch ngang dài em-dash — (cấm dùng bừa bãi theo rule 01)", "ngắt câu tự nhiên hoặc dùng dấu phẩy/chấm lửng"),
    ("―", "Dấu gạch ngang dài horizontal bar ― (cấm dùng bừa bãi)", "ngắt câu tự nhiên hoặc dùng dấu phẩy/chấm lửng")
]

# Các pattern regex đặc thù (như "toan + động từ", "lũ + danh từ")
SPECIAL_PATTERNS = [
    (r'\btoan\s+(?:nói|làm|bước|đi|đứng|chạy|vươn|nôn|hỏi|nhìn|quay|ngồi|rời)\b',
     "toan + động từ",
     "Thay bằng khẩu ngữ đời thường: 'định...', 'chuẩn bị...', 'tính...'"),
    (r'\blũ\s+(?:người|trẻ|ma vật|quái vật|quái thú|thú|súc sinh|bạn|đó|chúng)\b',
     "lũ + danh từ chỉ nhóm",
     "Thay bằng từ tự nhiên: 'đám...', 'bọn...', 'những...'"),
    (r'\bthật\s+.*?\s+biết\s+bao\b',
     "thật... biết bao",
     "Thay bằng lối diễn đạt gãy gọn: 'vô cùng...', 'rất...'"),
    (r'\bkhác\s+nhau\s+một\s+trời\s+một\s+vực\b',
     "khác nhau một trời một vực",
     "Thay bằng lối so sánh khách quan: 'khác nhau giữa một bên là... còn bên kia...'")
]


def clean_phrase(text: str) -> str:
    """Làm sạch cụm từ trích xuất từ bảng markdown, tự động loại bỏ chú thích ngoặc đơn."""
    text = text.strip()
    # Loại bỏ chú thích trong ngoặc đơn như (cho 結婚の約束), (nảy ra ý tưởng)...
    text = re.sub(r'\(.*?\)', '', text)
    text = text.strip('"\'*`.,…: ')
    text = re.sub(r'^\.{2,}', '', text)
    text = re.sub(r'\.{2,}$', '', text)
    return text.strip()


def load_rules_from_guide(guide_path: Path):
    """
    Trích xuất toàn bộ từ cấm và gợi ý thay thế trực tiếp từ Mục 1 và Mục 2 của anti-ai-guide.md.
    Mỗi khi người dùng hoặc translation-learner cập nhật guide, script sẽ tự nhận diện ngay.
    """
    rules = {}
    if not guide_path.exists():
        print(f"[WARN] Không tìm thấy cẩm nang: {guide_path}")
        return rules

    try:
        content = guide_path.read_text(encoding="utf-8")
        lines = content.splitlines()
        current_section = ""

        for line in lines:
            line_str = line.strip()
            if line_str.startswith("## "):
                current_section = line_str
                continue

            # Chỉ trích xuất từ Mục 1 (Bảng bài trừ văn dịch máy) và Mục 2 (Bảng chuyển đổi kiếm hiệp/cổ trang)
            if not ("1. Bảng Bài Trừ" in current_section or "2. Bảng Chuyển Đổi" in current_section):
                continue

            # Bỏ qua các dòng không phải hàng của bảng markdown hoặc là header
            if not line_str.startswith('|') or line_str.startswith('|---') or 'CẤM DÙNG' in line_str:
                continue

            cols = [c.strip() for c in line_str.split('|')[1:-1]]
            if len(cols) >= 2:
                col_banned = cols[0]
                col_suggest = cols[1]

                # Làm sạch gợi ý sửa (cột 2)
                clean_sugg = re.sub(r'^[A-Za-zÀ-ỹ\s,./-]+:\s*', '', col_suggest)
                clean_sugg = clean_sugg.strip('*').strip()

                # Trích xuất các từ trong dấu *...* ở cột 1
                matches = re.findall(r'\*([^*]+)\*', col_banned)
                if not matches:
                    candidate = clean_phrase(col_banned)
                    if candidate and len(candidate) <= 35:
                        matches = [candidate]

                for m in matches:
                    # Tách cả dấu phẩy lẫn dấu gạch chéo /
                    parts = re.split(r'[,/]', m)
                    for p in parts:
                        clean_p = clean_phrase(p)
                        p_lower = clean_p.lower()
                        # Lọc các placeholder không phải từ cấm thực sự
                        if not p_lower or len(p_lower) < 2:
                            continue
                        if any(token in p_lower for token in ["a,", "b", "a mà", "tùy ngữ cảnh", "ngắt dấu phẩy"]):
                            continue
                        # Bỏ qua nếu là từ ngắn trùng với từ thông dụng trừ khi có quy định
                        if p_lower in ["lũ", "toan"]:
                            continue  # đã xử lý bằng SPECIAL_PATTERNS

                        rules[p_lower] = clean_sugg
    except Exception as e:
        print(f"[WARN] Lỗi khi đọc anti-ai-guide.md: {e}")

    return rules


def lint_file(file_path: Path, workspace_root: Path):
    if not file_path.exists():
        print(f"[ERROR] File không tồn tại: {file_path}")
        return False

    guide_path = workspace_root / ".agents" / "references" / "anti-ai-guide.md"
    guide_rules = load_rules_from_guide(guide_path)

    lines = file_path.read_text(encoding="utf-8").splitlines()
    errors = []

    # 1. Kiểm tra tiêu đề chương đầu file
    if len(lines) > 0:
        first_line = lines[0].strip()
        if not re.match(r"^#\s*Chương\s+\d+:\s*.+", first_line):
            errors.append((
                1, first_line,
                "Tiêu đề đầu file sai format chuẩn",
                "Đổi thành format: `# Chương [số]: [Tên chương]` (chỉ viết hoa đầu câu/tên riêng)"
            ))

    # 2. Duyệt từng dòng trong file
    for idx, line in enumerate(lines, start=1):
        line_clean = line.strip()
        if not line_clean:
            continue

        # a) Kiểm tra ký tự / dấu câu cấm
        for char, reason, fix in BANNED_PUNCTUATION:
            if char in line:
                errors.append((idx, line_clean, f"Ký tự cấm '{char}' ({reason})", fix))

        # b) Kiểm tra các pattern regex đặc thù (toan làm, lũ người...)
        for pattern, label, fix in SPECIAL_PATTERNS:
            match = re.search(pattern, line_clean, re.IGNORECASE)
            if match:
                errors.append((
                    idx, line_clean,
                    f"Cấu trúc cấm: '{match.group(0)}' ({label})",
                    fix
                ))

        # c) Kiểm tra từ cấm lấy động trực tiếp từ anti-ai-guide.md
        line_lower = line.lower()
        for banned_word, suggest_fix in guide_rules.items():
            # Xử lý linh hoạt cụm từ cấm có chứa dấu ba chấm (ví dụ: "thoăn thoắt... ra cái rụp")
            if "..." in banned_word or "…" in banned_word:
                escaped_parts = [re.escape(part.strip()) for part in re.split(r'\.{2,}|…', banned_word) if part.strip()]
                word_pattern = r'(?<!\w)' + r'\s+.*?\s+'.join(escaped_parts) + r'(?!\w)'
            else:
                word_pattern = r'(?<!\w)' + re.escape(banned_word) + r'(?!\w)'

            if re.search(word_pattern, line_lower):
                errors.append((
                    idx, line_clean,
                    f"Từ cấm trong anti-ai-guide.md: '{banned_word}'",
                    f"Thay bằng: {suggest_fix}"
                ))

        # d) Kiểm tra định dạng đầu câu thoại không chuẩn (- "...)
        if line_clean.startswith("- \"") or line_clean.startswith("— \""):
            errors.append((
                idx, line_clean,
                "Thoại trực tiếp có gạch đầu dòng thừa thãi",
                "Bỏ dấu gạch đầu dòng, chỉ giữ ngoặc kép `\"...\"`"
            ))

    # In kết quả kiểm định
    print("=" * 80)
    print(f"BÁO CÁO KIỂM ĐỊNH LINTER TỰ ĐỘNG: {file_path.name}")
    print(f"Nguồn quy tắc: anti-ai-guide.md ({len(guide_rules)} quy tắc động được nạp)")
    print("=" * 80)

    if not errors:
        print(f"✅ [SUCCESS] 0 lỗi! File {file_path.name} hoàn toàn vượt qua bài kiểm tra!")
        print("=" * 80)
        return True
    else:
        print(f"❌ [FAILED] Phát hiện {len(errors)} vi phạm quy chuẩn! AI bắt buộc phải sửa trước khi xuất file:\n")
        for line_no, text, reason, suggestion in errors:
            snippet = text if len(text) <= 65 else text[:62] + "..."
            print(f"  • Dòng {line_no:4d}: {reason}")
            print(f"    Trích đoạn : \"{snippet}\"")
            print(f"    💡 Gợi ý sửa: {suggestion}\n")
        print("=" * 80)
        return False


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Sử dụng: python linter.py <đường_dẫn_file_chuong.md>")
        sys.exit(1)

    target_file = Path(sys.argv[1]).resolve()
    # Tìm workspace root chứa thư mục .agents
    current = Path.cwd()
    workspace = current
    while workspace.parent != workspace:
        if (workspace / ".agents").exists():
            break
        workspace = workspace.parent

    success = lint_file(target_file, workspace)
    sys.exit(0 if success else 1)
