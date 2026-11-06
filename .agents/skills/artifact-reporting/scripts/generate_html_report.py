#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate Native HTML Interactive Artifact Report for Novel Style Audit.
Tạo file báo cáo Native HTML Artifact tương tác có checkbox và tính năng sao chép lệnh duyệt 1 chạm.
Tuân thủ chuẩn Antigravity Generative UI skill.
"""

import sys
import json
import html
from pathlib import Path

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Báo Cáo Nâng Tầm Văn Phong - Chương {chapter}</title>
  <script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>
  <style>
    body {{
      background-color: var(--background, #0f172a);
      color: var(--foreground, #f8fafc);
      font-family: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    }}
    .custom-scrollbar::-webkit-scrollbar {{
      width: 6px;
    }}
    .custom-scrollbar::-webkit-scrollbar-thumb {{
      background-color: var(--border, #334155);
      border-radius: 9999px;
    }}
  </style>
</head>
<body class="p-4 md:p-6 antialiased selection:bg-indigo-500 selection:text-white">

  <!-- Header Container -->
  <div class="max-w-5xl mx-auto space-y-6">

    <!-- Top Hero Card -->
    <div class="bg-[var(--card,#1e293b)] border border-[var(--border,#334155)] rounded-2xl p-6 shadow-lg">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-[var(--border,#334155)] pb-5">
        <div>
          <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs font-semibold bg-indigo-500/10 text-indigo-400 border border-indigo-500/20 mb-2">
            <span>🛡️ Actor-Critic Quality Gate</span>
            <span>•</span>
            <span>Senior Light Novel Editor</span>
          </div>
          <h1 class="text-2xl md:text-3xl font-bold tracking-tight text-[var(--foreground,#f8fafc)]">
            Báo Cáo Nâng Tầm Văn Phong — Chương {chapter}
          </h1>
        </div>
        <div class="flex items-center gap-3">
          <div class="text-right">
            <div class="text-xs text-[var(--muted-foreground,#94a3b8)]">Tổng số đề xuất</div>
            <div class="text-2xl font-bold text-indigo-400" id="total-count">{total_proposals}</div>
          </div>
        </div>
      </div>

      <!-- Editor Summary -->
      <div class="mt-4 p-4 rounded-xl bg-slate-800/40 border border-slate-700/50">
        <div class="text-xs uppercase tracking-wider font-semibold text-indigo-400 mb-1">Đánh giá tổng quan của Biên tập viên:</div>
        <p class="text-sm md:text-base leading-relaxed text-[var(--foreground,#f8fafc)] italic">
          "{summary}"
        </p>
      </div>

      <!-- Stats Pill Bar & Filter Tabs -->
      <div class="mt-5 flex flex-wrap items-center justify-between gap-3 pt-2">
        <div class="flex flex-wrap items-center gap-2">
          <button onclick="filterItems('all')" id="tab-all" class="filter-tab px-3 py-1.5 rounded-lg text-xs font-medium transition bg-indigo-600 text-white shadow-sm">
            Tất cả ({total_proposals})
          </button>
          <button onclick="filterItems('human')" id="tab-human" class="filter-tab px-3 py-1.5 rounded-lg text-xs font-medium transition bg-slate-800 text-[var(--muted-foreground,#94a3b8)] hover:bg-slate-700">
            Học tập human-samples ({human_count})
          </button>
          <button onclick="filterItems('rule')" id="tab-rule" class="filter-tab px-3 py-1.5 rounded-lg text-xs font-medium transition bg-slate-800 text-[var(--muted-foreground,#94a3b8)] hover:bg-slate-700">
            4 Trụ Cột & Anti-AI ({rule_count})
          </button>
        </div>

        <div class="flex items-center gap-2">
          <button onclick="toggleSelectAll(true)" class="text-xs px-2.5 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-700 transition">
            ✓ Chọn tất cả
          </button>
          <button onclick="toggleSelectAll(false)" class="text-xs px-2.5 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-700 transition">
            ✕ Bỏ chọn
          </button>
        </div>
      </div>
    </div>

    <!-- Proposals List Container -->
    <div class="space-y-4" id="proposals-container">
      {cards_html}
    </div>

    <!-- Sticky Bottom Approval Action Bar -->
    <div class="sticky bottom-4 z-50 bg-[var(--card,#1e293b)]/95 backdrop-blur border border-[var(--border,#334155)] rounded-2xl p-4 shadow-2xl flex flex-col sm:flex-row items-center justify-between gap-4">
      <div class="flex items-center gap-3">
        <div class="h-10 w-10 rounded-xl bg-indigo-500/20 border border-indigo-500/30 flex items-center justify-center text-indigo-400 font-bold">
          <span id="selected-count">0</span>
        </div>
        <div>
          <div class="text-sm font-semibold text-[var(--foreground,#f8fafc)]">Mục đã chọn để áp dụng</div>
          <div class="text-xs text-[var(--muted-foreground,#94a3b8)]" id="selected-summary">Chưa chọn mục nào</div>
        </div>
      </div>

      <div class="flex items-center gap-2 w-full sm:w-auto">
        <button onclick="copyApprovalCommand()" class="flex-1 sm:flex-none inline-flex items-center justify-center gap-2 px-4 py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white font-semibold text-sm shadow-lg shadow-indigo-600/30 transition active:scale-95">
          <span>📋 Sao Chép Lệnh Duyệt</span>
        </button>
        <button onclick="copyQuickAction('all')" class="px-3 py-2.5 rounded-xl bg-emerald-600/20 hover:bg-emerald-600/30 text-emerald-400 border border-emerald-500/30 text-xs font-semibold transition" title="Duyệt tất cả các đề xuất">
          ⚡ Duyệt Tất Cả
        </button>
        <button onclick="copyQuickAction('none')" class="px-3 py-2.5 rounded-xl bg-rose-600/20 hover:bg-rose-600/30 text-rose-400 border border-rose-500/30 text-xs font-semibold transition" title="Không áp dụng đề xuất nào">
          ✕ Giữ Nguyên
        </button>
      </div>
    </div>

    <!-- Toast Notification -->
    <div id="toast" class="fixed top-6 right-6 z-50 transform transition-all duration-300 opacity-0 translate-y-[-10px] pointer-events-none bg-emerald-500 text-slate-950 font-semibold px-4 py-2.5 rounded-xl shadow-2xl flex items-center gap-2 text-sm">
      <span>✓</span>
      <span id="toast-message">Đã sao chép vào bộ nhớ tạm!</span>
    </div>

  </div>

  <script>
    const proposals = {proposals_json};

    function updateSelectionState() {{
      const checkboxes = document.querySelectorAll('.proposal-checkbox');
      const selectedIds = [];
      checkboxes.forEach(cb => {{
        const card = document.getElementById(`card-${{cb.value}}`);
        if (cb.checked) {{
          selectedIds.push(cb.value);
          card.classList.add('border-indigo-500/80', 'bg-indigo-950/20');
        }} else {{
          card.classList.remove('border-indigo-500/80', 'bg-indigo-950/20');
        }}
      }});

      document.getElementById('selected-count').innerText = selectedIds.length;
      const summaryText = selectedIds.length === 0 
        ? "Chưa chọn mục nào" 
        : (selectedIds.length === checkboxes.length ? "Đã chọn toàn bộ đề xuất" : `Đã chọn các mục: #${{selectedIds.join(', #')}}`);
      document.getElementById('selected-summary').innerText = summaryText;
    }}

    function toggleSelectAll(select) {{
      const checkboxes = document.querySelectorAll('.proposal-checkbox');
      checkboxes.forEach(cb => {{
        // Only toggle visible cards based on current filter
        const card = document.getElementById(`card-${{cb.value}}`);
        if (card.style.display !== 'none') {{
          cb.checked = select;
        }}
      }});
      updateSelectionState();
    }}

    function filterItems(type) {{
      document.querySelectorAll('.filter-tab').forEach(t => {{
        t.className = "filter-tab px-3 py-1.5 rounded-lg text-xs font-medium transition bg-slate-800 text-slate-400 hover:bg-slate-700";
      }});
      document.getElementById(`tab-${{type}}`).className = "filter-tab px-3 py-1.5 rounded-lg text-xs font-medium transition bg-indigo-600 text-white shadow-sm";

      const cards = document.querySelectorAll('.proposal-card');
      cards.forEach(card => {{
        if (type === 'all') {{
          card.style.display = 'block';
        }} else if (type === 'human') {{
          card.style.display = card.dataset.isHuman === 'true' ? 'block' : 'none';
        }} else if (type === 'rule') {{
          card.style.display = card.dataset.isHuman === 'false' ? 'block' : 'none';
        }}
      }});
    }}

    function showToast(msg) {{
      const toast = document.getElementById('toast');
      document.getElementById('toast-message').innerText = msg;
      toast.classList.remove('opacity-0', 'translate-y-[-10px]');
      toast.classList.add('opacity-100', 'translate-y-0');
      setTimeout(() => {{
        toast.classList.remove('opacity-100', 'translate-y-0');
        toast.classList.add('opacity-0', 'translate-y-[-10px]');
      }}, 2500);
    }}

    function copyApprovalCommand() {{
      const selected = Array.from(document.querySelectorAll('.proposal-checkbox:checked')).map(cb => `#${{cb.value}}`);
      let command = "";
      if (selected.length === 0) {{
        command = "Giữ nguyên";
      }} else if (selected.length === document.querySelectorAll('.proposal-checkbox').length) {{
        command = "Áp dụng tất cả";
      }} else {{
        command = `Áp dụng ${{selected.join(', ')}}`;
      }}

      navigator.clipboard.writeText(command).then(() => {{
        showToast(`Đã sao chép: "${{command}}". Hãy dán vào Chat!`);
      }});
    }}

    function copyQuickAction(action) {{
      let command = action === 'all' ? "Áp dụng tất cả" : "Giữ nguyên";
      navigator.clipboard.writeText(command).then(() => {{
        showToast(`Đã sao chép: "${{command}}". Hãy dán vào Chat!`);
      }});
    }}

    // Auto select all by default for easy review
    window.addEventListener('DOMContentLoaded', () => {{
      toggleSelectAll(true);
    }});
  </script>

</body>
</html>
"""

CARD_TEMPLATE = """
    <div id="card-{id}" data-is-human="{is_human}" class="proposal-card bg-[var(--card,#1e293b)] border border-[var(--border,#334155)] rounded-2xl p-5 transition hover:border-slate-500 shadow-sm space-y-4">
      <!-- Card Header -->
      <div class="flex items-start justify-between gap-4">
        <label class="flex items-center gap-3 cursor-pointer select-none">
          <input type="checkbox" value="{id}" onchange="updateSelectionState()" class="proposal-checkbox h-5 w-5 rounded-md border-slate-600 bg-slate-800 text-indigo-600 focus:ring-indigo-500 focus:ring-offset-slate-900 cursor-pointer">
          <span class="text-base font-bold text-[var(--foreground,#f8fafc)]">Đề xuất #{id}</span>
          <span class="text-xs px-2 py-0.5 rounded-md bg-slate-800 text-slate-400 border border-slate-700">Dòng ~{line_approx}</span>
        </label>
        <div>
          {badge_html}
        </div>
      </div>

      <!-- Before / After Grid -->
      <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-sm">
        <!-- Before -->
        <div class="p-3.5 rounded-xl bg-rose-950/20 border border-rose-900/30 space-y-1.5">
          <div class="text-xs font-semibold uppercase tracking-wider text-rose-400 flex items-center gap-1.5">
            <span>❌ Bản dịch hiện tại</span>
          </div>
          <div class="text-slate-300 leading-relaxed font-serif text-[13.5px] whitespace-pre-line">
            {current_text}
          </div>
        </div>

        <!-- After -->
        <div class="p-3.5 rounded-xl bg-emerald-950/20 border border-emerald-900/30 space-y-1.5">
          <div class="text-xs font-semibold uppercase tracking-wider text-emerald-400 flex items-center gap-1.5">
            <span>✅ Đề xuất nâng tầm (Biên tập viên)</span>
          </div>
          <div class="text-emerald-100 leading-relaxed font-serif text-[13.5px] font-medium whitespace-pre-line">
            {proposed_text}
          </div>
        </div>
      </div>

      <!-- Footer Reason & Ref -->
      <div class="pt-2 border-t border-slate-800/80 text-xs space-y-1">
        <div class="text-slate-300"><span class="font-semibold text-slate-400">Lý do cải thiện:</span> {reason}</div>
        <div class="text-indigo-400/90 font-mono"><span class="font-semibold text-slate-400">Tham chiếu:</span> {reference}</div>
      </div>
    </div>
"""


def render_html(audit_json_path: Path, output_html_path: Path):
    data = json.loads(audit_json_path.read_text(encoding="utf-8"))
    chapter = data.get("chapter", "")
    summary = html.escape(data.get("summary", ""))
    proposals = data.get("proposals", [])

    human_count = 0
    rule_count = 0
    cards_list = []

    for item in proposals:
        p_id = item.get("id", 1)
        line_approx = item.get("line_approx", 0)
        curr = html.escape(item.get("current_text", ""))
        prop = html.escape(item.get("proposed_text", ""))
        reason = html.escape(item.get("reason", ""))
        ref = html.escape(item.get("reference", ""))

        is_human = "human-samples" in ref.lower()
        if is_human:
            human_count += 1
            badge = '<span class="inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-xs font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">✨ Mẫu Vàng human-samples</span>'
        else:
            rule_count += 1
            badge = '<span class="inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-xs font-semibold bg-sky-500/10 text-sky-400 border border-sky-500/20">📜 4 Trụ Cột / Anti-AI</span>'

        card = CARD_TEMPLATE.format(
            id=p_id,
            line_approx=line_approx,
            current_text=curr,
            proposed_text=prop,
            reason=reason,
            reference=ref,
            badge_html=badge,
            is_human="true" if is_human else "false"
        )
        cards_list.append(card)

    rendered = HTML_TEMPLATE.format(
        chapter=chapter,
        summary=summary,
        total_proposals=len(proposals),
        human_count=human_count,
        rule_count=rule_count,
        cards_html="\n".join(cards_list),
        proposals_json=json.dumps(proposals, ensure_ascii=False)
    )

    output_html_path.write_text(rendered, encoding="utf-8")
    print(f"✅ Đã tạo thành công Native HTML Interactive Artifact tại: {output_html_path}")


def main():
    if len(sys.argv) < 3:
        print("Sử dụng: python generate_html_report.py <audit.json> <output.html>")
        sys.exit(1)

    json_path = Path(sys.argv[1]).resolve()
    out_path = Path(sys.argv[2]).resolve()

    if not json_path.exists():
        print(f"[ERROR] Không tìm thấy file JSON: {json_path}")
        sys.exit(1)

    render_html(json_path, out_path)


if __name__ == "__main__":
    main()

