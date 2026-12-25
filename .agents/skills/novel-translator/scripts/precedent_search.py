#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bilingual Precedent Search - Novel Translator
Tra cứu tiền lệ song ngữ trực tiếp từ các cặp `[số]_jp.txt` và `[số].md` mới nhất
(không phụ thuộc `.aligned.json`), hỗ trợ tìm hai chiều JP ↔ VI, lọc nhiễu phân cảnh/Note,
căn chỉnh DP khi lệch số đoạn và trích nhanh các đoạn cuối chương (`--tail`).
"""

from __future__ import annotations

import os
import sys

# Ngăn chặn tạo bytecode cache (.pyc và __pycache__)
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

import argparse
import json
import re
from pathlib import Path

try:
    from aligner import clean_paragraphs, extract_and_strip_header, find_workspace_root
    from context_matcher import (
        GENERIC_STOPWORDS,
        declared_names,
        generate_hierarchical_variants,
        has_meaningful_chars,
        match_context,
        term_matches_text,
    )
except ImportError:
    sys.path.append(str(Path(__file__).parent))
    from aligner import clean_paragraphs, extract_and_strip_header, find_workspace_root
    from context_matcher import (
        GENERIC_STOPWORDS,
        declared_names,
        generate_hierarchical_variants,
        has_meaningful_chars,
        match_context,
        term_matches_text,
    )


JP_CHAR_RE = re.compile(r"[\u3040-\u309f\u30a0-\u30ff\u4e00-\u9fff]")
DIVIDER_RE = re.compile(
    r"^(?:\*\s*\*\s*\*|-{3,}|—{2,}|―{2,}|◇|◆|＊[\s　]*＊[\s　]*＊|・{3,})$"
)
NOTE_RE = re.compile(r"^(?:\(?\s*Note\s*:|Lời\s+người\s+dịch\s*:)", re.IGNORECASE)
NUMBER_RE = re.compile(r"\d+(?:[.,]\d+)?")


def detect_query_lang(query: str, forced_lang: str) -> str:
    """Xác định ngôn ngữ tìm kiếm (jp hoặc vi) cho từng từ khóa."""
    if forced_lang in ("jp", "vi"):
        return forced_lang
    return "jp" if JP_CHAR_RE.search(query) else "vi"


def parse_chapter_specs(specs: list[str] | None) -> set[int] | None:
    """Phân tích danh sách số chương hoặc khoảng (ví dụ: '90-92', '87')."""
    if not specs:
        return None
    result: set[int] = set()
    for raw in specs:
        for part in raw.split(","):
            token = part.strip()
            if not token:
                continue
            m = re.fullmatch(r"(\d+)\s*-\s*(\d+)", token)
            if m:
                lo, hi = int(m.group(1)), int(m.group(2))
                if lo > hi:
                    lo, hi = hi, lo
                result.update(range(lo, hi + 1))
            elif token.isdigit():
                result.add(int(token))
            else:
                raise ValueError(f"Định dạng số chương không hợp lệ: '{raw}'")
    return result


def discover_chapters(
    root: Path,
    before: int | None = None,
    only_chapters: set[int] | None = None,
    recent: int | None = None,
) -> list[dict]:
    """Quét toàn bộ `[số].md` ở gốc workspace, ghép với `.agents/resources/[số]_jp.txt`."""
    chapters: list[dict] = []
    resources_dir = root / ".agents" / "resources"

    for md_path in root.iterdir():
        if not md_path.is_file():
            continue
        m = re.fullmatch(r"(\d+)\.md", md_path.name)
        if not m:
            continue
        ch_num = int(m.group(1))
        if before is not None and ch_num >= before:
            continue
        if only_chapters is not None and ch_num not in only_chapters:
            continue
        jp_path = resources_dir / f"{ch_num}_jp.txt"
        chapters.append(
            {
                "chapter": ch_num,
                "md_path": md_path,
                "jp_path": jp_path if jp_path.exists() else None,
            }
        )

    chapters.sort(key=lambda item: item["chapter"], reverse=True)
    if recent is not None and recent > 0:
        chapters = chapters[:recent]
    return chapters


def normalize_paragraphs(text: str, is_jp: bool) -> tuple[dict | None, list[dict]]:
    """Tách tiêu đề và chuẩn hóa danh sách đoạn thân bài (lọc dòng phân cảnh và Note)."""
    title, title_line, _ = extract_and_strip_header(text, is_jp=is_jp)
    title_item = (
        {"start_line": title_line, "end_line": title_line, "text": title}
        if title and title_line is not None
        else None
    )

    raw_paras = clean_paragraphs(text, is_jp=is_jp)
    filtered: list[dict] = []
    for p in raw_paras:
        t = p["text"].strip()
        if not t or DIVIDER_RE.match(t):
            continue
        if not is_jp and NOTE_RE.match(t):
            continue
        filtered.append(p)
    return title_item, filtered


def _extract_features(text: str, is_jp: bool) -> dict:
    """Trích xuất đặc trưng cấu trúc (thoại, chữ số, dấu kết câu, độ dài) để căn chỉnh."""
    s = text.strip()
    if is_jp:
        is_dialogue = s.startswith(("「", "『")) or s.endswith(("」", "』"))
        length = float(len(re.sub(r"\s+", "", s)))
    else:
        is_dialogue = s.startswith('"') or s.endswith('"')
        length = float(len(s.split()))

    nums = {n.replace(",", ".") for n in NUMBER_RE.findall(s)}
    multi_nums = {n for n in nums if len(re.sub(r"[.,]", "", n)) >= 2}
    has_q = ("?" in s) or ("？" in s)
    has_ex = ("!" in s) or ("！" in s)
    return {
        "is_dialogue": is_dialogue,
        "nums": nums,
        "multi_nums": multi_nums,
        "has_q": has_q,
        "has_ex": has_ex,
        "length": max(1.0, length),
    }


def _pair_cost(jp_feats: list[dict], vi_feats: list[dict]) -> float:
    """Tính chi phí ghép cụm đoạn JP với cụm đoạn VI."""
    jp_dlg = any(f["is_dialogue"] for f in jp_feats)
    vi_dlg = any(f["is_dialogue"] for f in vi_feats)
    cost = 2.5 if jp_dlg != vi_dlg else -0.3

    jp_nums = set().union(*(f["nums"] for f in jp_feats))
    vi_nums = set().union(*(f["nums"] for f in vi_feats))
    if jp_nums and vi_nums:
        if jp_nums & vi_nums:
            cost -= 2.0
    else:
        jp_multi = set().union(*(f["multi_nums"] for f in jp_feats))
        vi_multi = set().union(*(f["multi_nums"] for f in vi_feats))
        if bool(jp_multi) != bool(vi_multi):
            cost += 1.0

    jp_q = any(f["has_q"] for f in jp_feats)
    vi_q = any(f["has_q"] for f in vi_feats)
    if jp_q != vi_q:
        cost += 0.35

    jp_ex = any(f["has_ex"] for f in jp_feats)
    vi_ex = any(f["has_ex"] for f in vi_feats)
    if jp_ex != vi_ex:
        cost += 0.25

    jp_len = sum(f["length"] for f in jp_feats)
    vi_len = sum(f["length"] for f in vi_feats)
    expected_vi = max(1.0, 0.65 * jp_len)
    ratio_diff = abs(vi_len - expected_vi) / max(expected_vi, vi_len, 4.0)
    cost += min(1.5, ratio_diff * 1.1)
    return cost


def align_paragraphs(
    jp_paras: list[dict], vi_paras: list[dict]
) -> tuple[list[list[int]], list[list[int]], bool]:
    """
    Căn chỉnh đoạn JP ↔ VI:
    - Nếu số đoạn bằng nhau: ánh xạ 1:1 trực tiếp (`is_exact = True`).
    - Nếu lệch đoạn: quy hoạch động có băng thông (`1:1`, `1:2`, `2:1`, `1:0`, `0:1`).
    """
    n_jp, n_vi = len(jp_paras), len(vi_paras)
    if n_jp == 0 or n_vi == 0:
        return ([[] for _ in range(n_jp)], [[] for _ in range(n_vi)], False)

    if n_jp == n_vi:
        jp_to_vi = [[i] for i in range(n_jp)]
        vi_to_jp = [[i] for i in range(n_vi)]
        return jp_to_vi, vi_to_jp, True

    jp_feats = [_extract_features(p["text"], is_jp=True) for p in jp_paras]
    vi_feats = [_extract_features(p["text"], is_jp=False) for p in vi_paras]

    band = max(12, abs(n_jp - n_vi) * 2 + 8)
    inf = 1e9
    skip_cost = 2.6
    split_penalty = 0.45

    dp: dict[tuple[int, int], float] = {(0, 0): 0.0}
    back: dict[tuple[int, int], tuple[int, int]] = {}

    for i in range(n_jp + 1):
        center_j = round(i * n_vi / n_jp)
        j_lo = max(0, center_j - band)
        j_hi = min(n_vi, center_j + band)

        for j in range(j_lo, j_hi + 1):
            cur = dp.get((i, j), inf)
            if cur >= inf:
                continue

            # 1:1
            if i < n_jp and j < n_vi:
                nxt = (i + 1, j + 1)
                val = cur + _pair_cost([jp_feats[i]], [vi_feats[j]])
                if val < dp.get(nxt, inf):
                    dp[nxt] = val
                    back[nxt] = (i, j)

            # 1:2 (1 JP tách thành 2 VI)
            if i < n_jp and j + 1 < n_vi:
                nxt = (i + 1, j + 2)
                val = cur + split_penalty + _pair_cost([jp_feats[i]], [vi_feats[j], vi_feats[j + 1]])
                if val < dp.get(nxt, inf):
                    dp[nxt] = val
                    back[nxt] = (i, j)

            # 2:1 (2 JP gộp thành 1 VI)
            if i + 1 < n_jp and j < n_vi:
                nxt = (i + 2, j + 1)
                val = cur + split_penalty + _pair_cost([jp_feats[i], jp_feats[i + 1]], [vi_feats[j]])
                if val < dp.get(nxt, inf):
                    dp[nxt] = val
                    back[nxt] = (i, j)

            # 1:0 (JP thừa)
            if i < n_jp:
                nxt = (i + 1, j)
                val = cur + skip_cost
                if val < dp.get(nxt, inf):
                    dp[nxt] = val
                    back[nxt] = (i, j)

            # 0:1 (VI thừa)
            if j < n_vi:
                nxt = (i, j + 1)
                val = cur + skip_cost
                if val < dp.get(nxt, inf):
                    dp[nxt] = val
                    back[nxt] = (i, j)

    jp_to_vi: list[list[int]] = [[] for _ in range(n_jp)]
    vi_to_jp: list[list[int]] = [[] for _ in range(n_vi)]

    if (n_jp, n_vi) not in back:
        # Dự phòng nếu vượt băng thông (hiếm gặp)
        for i in range(n_jp):
            j = min(n_vi - 1, round(i * (n_vi - 1) / max(1, n_jp - 1)))
            jp_to_vi[i].append(j)
            vi_to_jp[j].append(i)
        return jp_to_vi, vi_to_jp, False

    ci, cj = n_jp, n_vi
    while (ci, cj) != (0, 0):
        pi, pj = back[(ci, cj)]
        di, dj = ci - pi, cj - pj
        if di > 0 and dj > 0:
            for ii in range(pi, ci):
                for jj in range(pj, cj):
                    jp_to_vi[ii].append(jj)
                    vi_to_jp[jj].append(ii)
        ci, cj = pi, pj

    for ii in range(n_jp):
        jp_to_vi[ii].sort()
    for jj in range(n_vi):
        vi_to_jp[jj].sort()
    return jp_to_vi, vi_to_jp, False


def _compile_matcher(query: str, use_regex: bool):
    """Tạo hàm so khớp văn bản theo regex hoặc substring không phân biệt hoa/thường."""
    if use_regex:
        pattern = re.compile(query, re.IGNORECASE)
        return lambda text: bool(pattern.search(text))
    q_low = query.lower()
    return lambda text: q_low in text.lower()


def _expand_indices(indices: list[int], total: int, radius: int, fallback_ratio_pos: int) -> list[int]:
    """Mở rộng danh sách chỉ số đoạn theo bán kính an toàn."""
    if total <= 0:
        return []
    if not indices:
        center = max(0, min(total - 1, fallback_ratio_pos))
        lo = max(0, center - max(1, radius))
        hi = min(total - 1, center + max(1, radius))
        return list(range(lo, hi + 1))
    lo = max(0, min(indices) - radius)
    hi = min(total - 1, max(indices) + radius)
    return list(range(lo, hi + 1))


def load_chapter_data(ch_info: dict, cache: dict[int, dict]) -> dict:
    """Đọc và căn chỉnh lười (lazy) cho từng chương chỉ khi cần."""
    ch = ch_info["chapter"]
    if ch in cache:
        return cache[ch]

    vi_raw = ch_info["md_path"].read_text(encoding="utf-8-sig")
    vi_title, vi_paras = normalize_paragraphs(vi_raw, is_jp=False)

    jp_raw = None
    jp_title = None
    jp_paras: list[dict] = []
    jp_to_vi: list[list[int]] = []
    vi_to_jp: list[list[int]] = []
    is_exact = False

    if ch_info["jp_path"] is not None:
        jp_raw = ch_info["jp_path"].read_text(encoding="utf-8-sig")
        jp_title, jp_paras = normalize_paragraphs(jp_raw, is_jp=True)
        jp_to_vi, vi_to_jp, is_exact = align_paragraphs(jp_paras, vi_paras)

    data = {
        "chapter": ch,
        "has_jp": ch_info["jp_path"] is not None,
        "jp_title": jp_title,
        "vi_title": vi_title,
        "jp_paras": jp_paras,
        "vi_paras": vi_paras,
        "jp_to_vi": jp_to_vi,
        "vi_to_jp": vi_to_jp,
        "is_exact": is_exact,
    }
    cache[ch] = data
    return data


def search_query(
    query: str,
    lang: str,
    chapters: list[dict],
    cache: dict[int, dict],
    use_regex: bool,
    limit: int,
    max_per_chapter: int,
    forced_radius: int | None,
) -> tuple[list[dict], int]:
    """Tìm kiếm một từ khóa qua các chương và trả về danh sách cặp song ngữ."""
    matcher = _compile_matcher(query, use_regex=use_regex)
    hits: list[dict] = []
    scanned = 0

    for ch_info in chapters:
        if len(hits) >= limit:
            break
        if lang == "jp" and ch_info["jp_path"] is None:
            continue

        scanned += 1
        # Lọc nhanh trên văn bản thô trước khi tách đoạn & chạy DP
        raw_path = ch_info["jp_path"] if lang == "jp" else ch_info["md_path"]
        raw_text = raw_path.read_text(encoding="utf-8-sig")
        if not matcher(raw_text):
            continue

        data = load_chapter_data(ch_info, cache)
        ch = data["chapter"]
        ch_hits = 0

        if lang == "jp":
            if data["jp_title"] and matcher(data["jp_title"]["text"]):
                hits.append(
                    {
                        "chapter": ch,
                        "status": "khớp 1:1" if data["is_exact"] else f"lệch JP {len(data['jp_paras'])}/VI {len(data['vi_paras'])}",
                        "is_title": True,
                        "jp_items": [data["jp_title"]],
                        "vi_items": [data["vi_title"]] if data["vi_title"] else [],
                    }
                )
                ch_hits += 1

            n_jp, n_vi = len(data["jp_paras"]), len(data["vi_paras"])
            radius = forced_radius if forced_radius is not None else 0

            for idx, jp_p in enumerate(data["jp_paras"]):
                if len(hits) >= limit or ch_hits >= max_per_chapter:
                    break
                if not matcher(jp_p["text"]):
                    continue
                mapped = data["jp_to_vi"][idx] if idx < len(data["jp_to_vi"]) else []
                est = round(idx * n_vi / max(1, n_jp))
                vi_idxs = _expand_indices(mapped, n_vi, radius, est)
                hits.append(
                    {
                        "chapter": ch,
                        "status": "khớp 1:1" if data["is_exact"] else f"lệch JP {n_jp}/VI {n_vi}",
                        "is_title": False,
                        "jp_items": [jp_p],
                        "vi_items": [data["vi_paras"][j] for j in vi_idxs],
                    }
                )
                ch_hits += 1
        else:
            if data["vi_title"] and matcher(data["vi_title"]["text"]):
                status = (
                    "chỉ có VI"
                    if not data["has_jp"]
                    else ("khớp 1:1" if data["is_exact"] else f"lệch JP {len(data['jp_paras'])}/VI {len(data['vi_paras'])}")
                )
                hits.append(
                    {
                        "chapter": ch,
                        "status": status,
                        "is_title": True,
                        "jp_items": [data["jp_title"]] if data["jp_title"] else [],
                        "vi_items": [data["vi_title"]],
                    }
                )
                ch_hits += 1

            n_jp, n_vi = len(data["jp_paras"]), len(data["vi_paras"])
            radius = forced_radius if forced_radius is not None else 0
            status = (
                "chỉ có VI"
                if not data["has_jp"]
                else ("khớp 1:1" if data["is_exact"] else f"lệch JP {n_jp}/VI {n_vi}")
            )

            for idx, vi_p in enumerate(data["vi_paras"]):
                if len(hits) >= limit or ch_hits >= max_per_chapter:
                    break
                if not matcher(vi_p["text"]):
                    continue
                if data["has_jp"]:
                    mapped = data["vi_to_jp"][idx] if idx < len(data["vi_to_jp"]) else []
                    est = round(idx * n_jp / max(1, n_vi))
                    jp_idxs = _expand_indices(mapped, n_jp, radius, est)
                    jp_items = [data["jp_paras"][i] for i in jp_idxs]
                else:
                    jp_items = []
                hits.append(
                    {
                        "chapter": ch,
                        "status": status,
                        "is_title": False,
                        "jp_items": jp_items,
                        "vi_items": [vi_p],
                    }
                )
                ch_hits += 1

    return hits, scanned


def extract_tail(
    ch_info: dict, tail_count: int, cache: dict[int, dict], bilingual: bool = False
) -> dict:
    """Trích xuất `tail_count` đoạn cuối của chương chỉ định (mặc định chỉ bản VI)."""
    data = load_chapter_data(ch_info, cache)
    vi_paras = data["vi_paras"]
    jp_paras = data["jp_paras"]
    n_vi = len(vi_paras)
    n_jp = len(jp_paras)

    if n_vi == 0:
        return {"chapter": data["chapter"], "status": "rỗng", "pairs": []}

    start_vi = max(0, n_vi - tail_count)
    pairs: list[dict] = []

    if not bilingual:
        for idx in range(start_vi, n_vi):
            pairs.append({"jp": [], "vi": [vi_paras[idx]]})
        return {"chapter": data["chapter"], "status": "VI", "pairs": pairs}

    status = (
        "chỉ có VI"
        if not data["has_jp"]
        else ("khớp 1:1" if data["is_exact"] else f"lệch JP {n_jp}/VI {n_vi}")
    )

    if data["has_jp"] and data["is_exact"]:
        for idx in range(start_vi, n_vi):
            pairs.append({"jp": [jp_paras[idx]], "vi": [vi_paras[idx]]})
    elif data["has_jp"]:
        jp_indices: set[int] = set()
        for j in range(start_vi, n_vi):
            if j < len(data["vi_to_jp"]) and data["vi_to_jp"][j]:
                jp_indices.update(data["vi_to_jp"][j])
        if not jp_indices and n_jp > 0:
            est_start = max(0, n_jp - tail_count - 1)
            jp_indices.update(range(est_start, n_jp))
        jp_sorted = sorted(jp_indices)
        pairs.append(
            {
                "jp": [jp_paras[i] for i in jp_sorted],
                "vi": [vi_paras[j] for j in range(start_vi, n_vi)],
            }
        )
    else:
        for idx in range(start_vi, n_vi):
            pairs.append({"jp": [], "vi": [vi_paras[idx]]})

    return {"chapter": data["chapter"], "status": status, "pairs": pairs}


def _truncate_text(text: str, max_chars: int) -> str:
    """Rút gọn chuỗi vượt quá `max_chars` ký tự kèm dấu `…`."""
    if len(text) <= max_chars:
        return text
    return text[: max(1, max_chars - 1)].rstrip() + "…"


def _snippet_matching_sentence(text: str, query: str, max_chars: int, use_regex: bool = False) -> str:
    """Trích gọn câu/đoạn quanh vị trí khớp từ khóa để tránh làm phình stdout."""
    if len(text) <= max_chars:
        return text
    if use_regex:
        m = re.search(query, text, re.IGNORECASE)
        pos = m.start() if m else -1
    else:
        pos = text.lower().find(query.lower())
    if pos == -1:
        return _truncate_text(text, max_chars)
    half = max(20, (max_chars - len(query)) // 2)
    start = max(0, pos - half)
    end = min(len(text), start + max_chars)
    if end - start < max_chars and start > 0:
        start = max(0, end - max_chars)
    prefix = "…" if start > 0 else ""
    suffix = "…" if end < len(text) else ""
    return f"{prefix}{text[start:end].strip()}{suffix}"


def print_search_results(
    query: str,
    lang: str,
    hits: list[dict],
    scanned: int,
    *,
    full: bool = False,
    use_regex: bool = False,
):
    print(f"[TIỀN LỆ '{query}' | {lang.upper()} | quét {scanned} ch]")
    if not hits:
        print("  (Không tìm thấy)")
        return

    for idx, h in enumerate(hits, start=1):
        meta_parts: list[str] = []
        if h["status"] != "khớp 1:1":
            meta_parts.append(h["status"])
        if h["is_title"]:
            meta_parts.append("Tiêu đề")
        meta = f" ({' | '.join(meta_parts)})" if meta_parts else ""
        print(f"[{idx}] Ch {h['chapter']}{meta}")
        for jp in h["jp_items"]:
            txt = jp["text"] if full else (
                _snippet_matching_sentence(jp["text"], query, 150, use_regex=use_regex)
                if lang == "jp" else _truncate_text(jp["text"], 150)
            )
            print(f"  JP ({jp['start_line']}): {txt}")
        for vi in h["vi_items"]:
            txt = vi["text"] if full else (
                _snippet_matching_sentence(vi["text"], query, 220, use_regex=use_regex)
                if lang == "vi" else _truncate_text(vi["text"], 220)
            )
            print(f"  VI ({vi['start_line']}): {txt}")


def _build_expected_vi_tokens(vi_raw: str, is_char: bool) -> list[str]:
    """Trích xuất các chuỗi tiếng Việt hợp lệ từ cột VI để đối chiếu chống dương tính giả."""
    cleaned = vi_raw.replace("**", "").strip()
    tokens: list[str] = []
    seen: set[str] = set()

    def add_tok(val: str):
        v = val.strip(" *`\"'()（）")
        if len(v) < 2:
            return
        low = v.casefold()
        if low in ("nhân vật chính", "tôi", "anh", "cô", "em", "ông", "bà"):
            return
        if low not in seen:
            seen.add(low)
            tokens.append(v)

    for seg in re.split(r"[/,、;；]", cleaned):
        seg = seg.strip()
        if not seg:
            continue
        # Lấy cả phần ngoài ngoặc và phần trong ngoặc đơn (vd: 'Kỳ giông lửa (Salamander)')
        outer = re.sub(r"\s*[（(][^()（）]+[）)]", "", seg).strip()
        if outer:
            add_tok(outer)
        for inner in re.findall(r"[（(]([^()（）]+)[）)]", seg):
            if len(inner.split()) <= 3:
                add_tok(inner)

        base = outer or seg
        if is_char:
            # Chấp nhận gọi tắt theo họ/tên (vd 'Hiyori', 'Kenshi') hoặc bỏ danh xưng ('Phù Thủy', 'Giáo sư')
            for word in base.split():
                w = word.strip(" *`\"'")
                if len(w) >= 3 and w.casefold() not in {"phù", "thủy", "pháp", "sư", "giáo", "đời", "thứ", "tư", "vùng", "xứ", "nhà", "tiểu", "đại"}:
                    add_tok(w)
            stripped_title = re.sub(r"^(?:Giáo sư|Phù Thủy|Pháp Sư|Đội trưởng)\s+", "", base, flags=re.IGNORECASE).strip()
            if len(stripped_title) >= 4:
                add_tok(stripped_title)
        else:
            # Bỏ tiền tố hành chính phổ biến nếu xuất hiện trong văn bản đời thường (vd 'Quận Shinagawa' -> 'Shinagawa')
            stripped_admin = re.sub(r"^(?:Quận|Thành phố|Tỉnh|Hồ)\s+", "", base, flags=re.IGNORECASE).strip()
            if len(stripped_admin) >= 4:
                add_tok(stripped_admin)

    tokens.sort(key=lambda s: len(s), reverse=True)
    return tokens


def _collect_conflict_entries(
    jp_text: str,
    root: Path,
    precomputed_context: tuple[list[dict], list[dict]] | None = None,
) -> list[dict]:
    """Thu thập danh sách thuật ngữ và nhân vật xuất hiện trong chương mới cần đối chiếu tiền lệ."""
    if precomputed_context is not None:
        found_chars, found_terms = precomputed_context
    else:
        found_chars, _, found_terms, _ = match_context(jp_text, root)
    entries: list[dict] = []

    for term in found_terms:
        cat = term.get("category", "")
        if "3." in cat or "Thần Chú" in cat:
            continue
        raw_jp = term["jp"]
        raw_vi = term["vi"]
        desc = term.get("desc", "")
        variants = [
            v for v in generate_hierarchical_variants(raw_jp, split_no=False, is_chant=False)
            if JP_CHAR_RE.search(v) and len(v) >= 2 and v.lower() not in GENERIC_STOPWORDS and term_matches_text(v, jp_text)
        ]
        vi_tokens = _build_expected_vi_tokens(raw_vi, is_char=False)
        if not variants or not vi_tokens:
            continue
        entries.append(
            {
                "source_file": "glossary.md",
                "jp_raw": raw_jp,
                "vi_raw": raw_vi.replace("**", "").strip(),
                "variants": variants,
                "vi_tokens": vi_tokens,
                "pending_review": "chờ duyệt" in desc.lower(),
                "is_char": False,
            }
        )

    for ch in found_chars:
        if ch.get("needs_review"):
            continue
        raw_jp = ch["jp_raw"]
        raw_vi = ch["vi_name"]
        role = ch.get("role", "")
        if "nhân vật chính" in f"{raw_jp} {raw_vi} {role}".lower():
            continue
        variants = [
            v for v in declared_names(raw_jp)
            if JP_CHAR_RE.search(v)
            and has_meaningful_chars(v, 2)
            and v not in ("俺", "私", "僕")
            and v.lower() not in GENERIC_STOPWORDS
            and v in jp_text
        ]
        variants.sort(key=len, reverse=True)
        vi_tokens = _build_expected_vi_tokens(raw_vi, is_char=True)
        if not variants or not vi_tokens:
            continue
        entries.append(
            {
                "source_file": "characters.md",
                "jp_raw": raw_jp,
                "vi_raw": raw_vi.replace("**", "").strip(),
                "variants": variants,
                "vi_tokens": vi_tokens,
                "pending_review": "chờ duyệt" in role.lower(),
                "is_char": True,
            }
        )

    return entries


def check_conflicts(
    jp_file: Path,
    chapters: list[dict],
    cache: dict[int, dict],
    root: Path,
    precomputed_context: tuple[list[dict], list[dict]] | None = None,
    jp_text: str | None = None,
) -> dict:
    """
    Đối chiếu các mục đã khớp trong `jp_file` với các chương `.md` gần nhất
    để phát hiện xung đột giữa tài liệu tham chiếu và tiền lệ thực tế.
    """
    if jp_text is None:
        jp_text = jp_file.read_text(encoding="utf-8-sig")
    entries = _collect_conflict_entries(jp_text, root, precomputed_context=precomputed_context)
    paired_chapters = [c for c in chapters if c["jp_path"] is not None]

    # Chỉ load dữ liệu các chương thực sự có khớp ít nhất 1 biến thể
    chapter_raw_jp: dict[int, str] = {
        c["chapter"]: c["jp_path"].read_text(encoding="utf-8-sig")
        for c in paired_chapters
    }

    results: list[dict] = []
    for entry in entries:
        total_hits = 0
        matched_hits = 0
        mismatched_samples: list[dict] = []
        matched_samples: list[dict] = []

        for c in paired_chapters:
            ch_num = c["chapter"]
            raw_jp_text = chapter_raw_jp[ch_num]
            if not any(term_matches_text(v, raw_jp_text) for v in entry["variants"]):
                continue

            data = load_chapter_data(c, cache)
            n_jp, n_vi = len(data["jp_paras"]), len(data["vi_paras"])
            radius = 0 if data["is_exact"] else 1

            for idx, jp_p in enumerate(data["jp_paras"]):
                hit_variant = next((v for v in entry["variants"] if term_matches_text(v, jp_p["text"])), None)
                if not hit_variant:
                    continue
                mapped = data["jp_to_vi"][idx] if idx < len(data["jp_to_vi"]) else []
                est = round(idx * n_vi / max(1, n_jp))
                vi_idxs = _expand_indices(mapped, n_vi, radius, est)
                vi_items = [data["vi_paras"][j] for j in vi_idxs]
                vi_joined = " ".join(p["text"] for p in vi_items)
                vi_low = vi_joined.casefold()

                total_hits += 1
                if any(tok.casefold() in vi_low for tok in entry["vi_tokens"]):
                    matched_hits += 1
                    if len(matched_samples) < 1:
                        matched_samples.append(
                            {
                                "chapter": ch_num,
                                "jp_line": jp_p["start_line"],
                                "vi_line": vi_items[0]["start_line"] if vi_items else 0,
                                "jp_text": jp_p["text"],
                                "vi_text": vi_joined,
                            }
                        )
                elif len(mismatched_samples) < 2:
                    primary_vi_idxs = _expand_indices(mapped, n_vi, 0, est)
                    primary_vi_items = [data["vi_paras"][j] for j in primary_vi_idxs]
                    primary_vi_joined = " ".join(p["text"] for p in primary_vi_items)
                    mismatched_samples.append(
                        {
                            "chapter": ch_num,
                            "jp_line": jp_p["start_line"],
                            "vi_line": primary_vi_items[0]["start_line"] if primary_vi_items else 0,
                            "jp_text": jp_p["text"],
                            "vi_text": primary_vi_joined,
                            "hit_variant": hit_variant,
                        }
                    )

        if total_hits == 0:
            continue

        if matched_hits == 0:
            status = "conflict"
        elif (not entry["is_char"]) and total_hits >= 2 and (matched_hits / total_hits) < 0.5:
            status = "mixed"
        elif entry["pending_review"]:
            status = "pending_review"
        else:
            status = "consistent"

        results.append(
            {
                "source_file": entry["source_file"],
                "jp_raw": entry["jp_raw"],
                "vi_raw": entry["vi_raw"],
                "status": status,
                "total_hits": total_hits,
                "matched_hits": matched_hits,
                "mismatched_samples": mismatched_samples,
                "matched_samples": matched_samples,
            }
        )

    return {
        "jp_file": str(jp_file),
        "checked_chapters": [c["chapter"] for c in paired_chapters],
        "checked_entries": len(entries),
        "items": results,
    }


def format_conflict_report(report: dict, verbose: bool = False) -> str:
    lines: list[str] = []
    chs = report["checked_chapters"]
    ch_label = f"Ch {min(chs)}–{max(chs)}" if chs else "không có chương nào"
    lines.append(f"[RÀ XUNG ĐỘT {Path(report['jp_file']).name} | {ch_label} | {report['checked_entries']} mục]")

    conflicts = [x for x in report["items"] if x["status"] in ("conflict", "mixed")]
    pending = [x for x in report["items"] if x["status"] == "pending_review"]
    consistent = [x for x in report["items"] if x["status"] == "consistent"]

    if not conflicts:
        lines.append(f"✅ Không phát hiện xung đột tiền lệ ({len(chs)} chương gần nhất).")
    else:
        for item in conflicts:
            tag = "⚠️ XUNG ĐỘT TIỀN LỆ" if item["status"] == "conflict" else "🔎 KHÔNG ĐỒNG NHẤT"
            lines.append(
                f"{tag} [{item['source_file']}] {item['jp_raw']} ➔ '{item['vi_raw']}' "
                f"(khớp {item['matched_hits']}/{item['total_hits']} lần)"
            )
            for s in item["mismatched_samples"]:
                jp_disp = s["jp_text"] if verbose else _truncate_text(s["jp_text"], 140)
                vi_disp = s["vi_text"] if verbose else _truncate_text(s["vi_text"], 180)
                lines.append(f"  Ch {s['chapter']} (JP:{s['jp_line']} ↔ VI:{s['vi_line']}):")
                lines.append(f"    JP: {jp_disp}")
                lines.append(f"    VI: {vi_disp}")

    if pending:
        lines.append("")
        lines.append("📌 Mục ghi chú 'chờ duyệt' có xuất hiện ở các chương gần nhất:")
        for item in pending:
            sample = item["matched_samples"][0] if item["matched_samples"] else None
            loc = f" | vd Ch {sample['chapter']} VI:{sample['vi_line']}" if sample else ""
            lines.append(f"  • [{item['source_file']}] {item['jp_raw']} ➔ '{item['vi_raw']}' ({item['matched_hits']}/{item['total_hits']} lần{loc})")

    if verbose and consistent:
        lines.append("")
        lines.append(f"✓ Đã đối chiếu khớp tiền lệ ({len(consistent)} mục):")
        for item in consistent:
            lines.append(f"  • [{item['source_file']}] {item['jp_raw']} ➔ '{item['vi_raw']}' ({item['matched_hits']}/{item['total_hits']})")

    return "\n".join(lines)


def print_conflict_report(report: dict, verbose: bool = False):
    print(format_conflict_report(report, verbose=verbose))


def format_tail_result(tail_data: dict, bilingual: bool = False) -> str:
    lines: list[str] = []
    if bilingual:
        lines.append(f"[NỐI MẠCH CH {tail_data['chapter']} | song ngữ | {tail_data['status']}]")
    else:
        lines.append(f"[NỐI MẠCH CH {tail_data['chapter']} | VI]")
    if not tail_data["pairs"]:
        lines.append("❌ Chương không có nội dung thân bài.")
        return "\n".join(lines)
    for pair in tail_data["pairs"]:
        for jp in pair["jp"]:
            lines.append(f"  JP ({jp['start_line']}): {jp['text']}")
        for vi in pair["vi"]:
            lines.append(f"  VI ({vi['start_line']}): {vi['text']}")
    return "\n".join(lines)


def print_tail_result(tail_data: dict, bilingual: bool = False):
    print(format_tail_result(tail_data, bilingual=bilingual))


def main():
    parser = argparse.ArgumentParser(
        description="Tra cứu tiền lệ song ngữ trực tiếp từ `[số]_jp.txt` và `[số].md`."
    )
    parser.add_argument("queries", nargs="*", help="Từ khóa hoặc cụm từ cần tra (JP hoặc VI).")
    parser.add_argument("--before", type=int, default=None, help="Chỉ tra các chương nhỏ hơn số này.")
    parser.add_argument(
        "--chapter",
        action="append",
        default=None,
        help="Chỉ định chương hoặc khoảng chương (vd: --chapter 92, --chapter 88-92, hoặc --chapter 87,88).",
    )
    parser.add_argument("--recent", type=int, default=None, help="Giới hạn trong N chương mới nhất.")
    parser.add_argument(
        "--lang",
        choices=["auto", "jp", "vi"],
        default="auto",
        help="Chiều tìm kiếm (mặc định: auto nhận diện theo ký tự).",
    )
    parser.add_argument("--regex", action="store_true", help="Xem từ khóa là biểu thức chính quy.")
    parser.add_argument("--limit", type=int, default=3, help="Số kết quả tối đa cho mỗi từ khóa (mặc định: 3).")
    parser.add_argument(
        "--max-per-chapter",
        type=int,
        default=2,
        help="Số kết quả tối đa trong cùng 1 chương cho mỗi từ khóa (mặc định: 2).",
    )
    parser.add_argument(
        "--radius",
        type=int,
        default=None,
        help="Mở rộng ±R đoạn ở phía đích (mặc định: 0 nếu ánh xạ được, tự mở ±1 khi ánh xạ rỗng).",
    )
    parser.add_argument(
        "--tail",
        type=int,
        default=0,
        help="Trích N đoạn cuối của chương mới nhất trong phạm vi lọc (mặc định chỉ in VI).",
    )
    parser.add_argument(
        "--bilingual",
        action="store_true",
        help="In kèm đoạn JP khi dùng --tail (mặc định --tail chỉ in bản VI).",
    )
    parser.add_argument(
        "--check-conflicts",
        type=Path,
        default=None,
        help="Tự động rà xung đột tiền lệ giữa tài liệu tham chiếu và các chương gần nhất cho file JP này.",
    )
    parser.add_argument("--verbose", action="store_true", help="Hiện thêm các mục khớp khi dùng `--check-conflicts`.")
    parser.add_argument("--full", action="store_true", help="In nguyên văn cả đoạn JP/VI thay vì trích đoạn gọn quanh từ khóa.")
    parser.add_argument("--json", action="store_true", help="Xuất kết quả dạng JSON.")

    args = parser.parse_args()
    if not args.queries and args.tail <= 0 and args.check_conflicts is None:
        parser.error("Cần truyền ít nhất 1 từ khóa, `--tail N` hoặc `--check-conflicts <file_jp.txt>`.")

    root = find_workspace_root()
    try:
        only_chapters = parse_chapter_specs(args.chapter)
    except ValueError as e:
        print(f"[ERROR] {e}", file=sys.stderr)
        sys.exit(1)

    inferred_before = args.before
    if inferred_before is None and args.check_conflicts is not None:
        m_ch = re.search(r"(\d+)_jp\.txt$", args.check_conflicts.name)
        if m_ch:
            inferred_before = int(m_ch.group(1))

    effective_recent = args.recent
    if effective_recent is None and args.check_conflicts is not None and not args.queries and only_chapters is None:
        effective_recent = 5

    chapters = discover_chapters(
        root,
        before=inferred_before,
        only_chapters=only_chapters,
        recent=effective_recent,
    )
    if not chapters:
        print("❌ Không tìm thấy chương nào phù hợp với bộ lọc.", file=sys.stderr)
        sys.exit(1)

    cache: dict[int, dict] = {}
    json_payload: dict = {"queries": [], "tail": None, "conflicts": None}

    if args.check_conflicts is not None:
        conflict_jp = args.check_conflicts if args.check_conflicts.is_absolute() else (root / args.check_conflicts)
        if not conflict_jp.exists():
            print(f"[ERROR] Không tìm thấy file nguồn JP: {conflict_jp}", file=sys.stderr)
            sys.exit(1)
        conflict_chapters = chapters[:5] if (args.recent is None and only_chapters is None) else chapters
        conflict_report = check_conflicts(conflict_jp, conflict_chapters, cache, root)
        if args.json:
            json_payload["conflicts"] = conflict_report
        else:
            print_conflict_report(conflict_report, verbose=args.verbose)

    for q in args.queries:
        lang = detect_query_lang(q, args.lang)
        hits, scanned = search_query(
            query=q,
            lang=lang,
            chapters=chapters,
            cache=cache,
            use_regex=args.regex,
            limit=max(1, args.limit),
            max_per_chapter=max(1, args.max_per_chapter),
            forced_radius=args.radius,
        )
        if args.json:
            json_payload["queries"].append(
                {"query": q, "lang": lang, "scanned_chapters": scanned, "hits": hits}
            )
        else:
            print_search_results(q, lang, hits, scanned, full=args.full, use_regex=args.regex)

    if args.tail > 0:
        tail_data = extract_tail(chapters[0], args.tail, cache, bilingual=args.bilingual)
        if args.json:
            json_payload["tail"] = tail_data
        else:
            print_tail_result(tail_data, bilingual=args.bilingual)

    if args.json:
        print(json.dumps(json_payload, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
