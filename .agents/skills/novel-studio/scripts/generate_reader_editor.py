#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate Interactive Light Novel Reader & Studio HTML.
Biến file chương truyện .md và audit.json thành một giao diện Đọc & Biên Tập Trực Quan:
- Typography chuẩn Web Novel dễ đọc.
- Bấm ✏️ sửa trực tiếp từng đoạn văn (Inline Editing).
- Drawer trượt cạnh phải xem gợi ý nâng tầm của Subagent và áp dụng 1 chạm.
- Nút [💾 Lưu vào file .md] kết nối trực tiếp với serve_editor.py.
"""

import sys
import os

# Ngan chan tao bytecode cache (.pyc va __pycache__)
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
import json
import html
import re
from pathlib import Path

HTML_PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang="vi" class="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta http-equiv="Content-Security-Policy" content="default-src 'self' 'unsafe-inline' 'unsafe-eval' * data: blob: http://127.0.0.1:* http://localhost:*; connect-src * http://127.0.0.1:* http://localhost:* https://www.gstatic.com;">
  <title>Chương {chapter} — Studio Đọc & Biên Tập Trực Quan</title>
  <script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>
  <style>
    :root {{
      --bg-reader: #0b0f19;
      --card-reader: #131b2e;
      --border-reader: #1e293b;
      --text-main: #e2e8f0;
      --text-muted: #94a3b8;
    }}
    body {{
      background-color: var(--bg-reader);
      color: var(--text-main);
      font-family: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    }}
    .font-novel-serif {{
      font-family: 'Merriweather', 'Georgia', 'Cambria', serif;
    }}
    .font-novel-sans {{
      font-family: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    }}
    .custom-scroll::-webkit-scrollbar {{
      width: 6px;
    }}
    .custom-scroll::-webkit-scrollbar-thumb {{
      background-color: #334155;
      border-radius: 9999px;
    }}
    @keyframes pulse-subtle {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.6; }}
    }}
    .animate-pulse-subtle {{
      animation: pulse-subtle 2.5s infinite;
    }}
    textarea.block-text-content {{
      field-sizing: content;
      resize: none;
      overflow-y: hidden;
      background: transparent;
      border: none;
      outline: none;
      box-shadow: none;
      width: 100%;
      padding: 0;
      margin: 0;
      display: block;
      line-height: 1.85;
      font-family: inherit;
      color: inherit;
      cursor: text;
    }}
    textarea.block-text-content:focus {{
      outline: none;
      box-shadow: none;
      border: none;
    }}
  </style>
</head>
<body class="min-h-screen antialiased flex flex-col selection:bg-indigo-500 selection:text-white">

  <!-- Sticky Top Navigation & Settings Bar -->
  <header class="sticky top-0 z-40 bg-slate-900/90 backdrop-blur-md border-b border-slate-800 px-4 py-3 shadow-md">
    <div class="max-w-6xl mx-auto flex flex-wrap items-center justify-between gap-3">
      <!-- Title & Chapter Info -->
      <div class="flex items-center gap-3">
        <a href="#top" class="flex items-center gap-2">
          <span class="text-xl">📖</span>
          <span class="text-base md:text-lg font-bold text-white tracking-wide">Studio Đọc & Biên Tập</span>
        </a>
        <!-- Chapter Selector Dropdown Container -->
        <div class="relative inline-block text-left" id="chapter-selector-container">
          <button id="btn-chapter-dropdown" onclick="toggleChapterMenu(event)" class="flex items-center gap-1.5 px-3 py-1.5 rounded-xl text-xs md:text-sm font-semibold bg-slate-800 hover:bg-slate-700/80 text-indigo-300 hover:text-white border border-indigo-500/40 shadow-sm transition active:scale-95" title="Chọn chương để xem và chỉnh sửa (Tự động nạp danh sách mới nhất)">
            <span class="text-sm">📚</span>
            <span id="current-chapter-display">Chương {chapter}</span>
            <svg id="chapter-caret" class="w-3.5 h-3.5 text-slate-400 transition-transform duration-200" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"></path></svg>
          </button>

          <!-- Dropdown Popover -->
          <div id="chapter-menu-dropdown" class="hidden absolute left-0 mt-2 w-80 md:w-96 max-h-[490px] bg-slate-900 border border-slate-700 rounded-2xl shadow-2xl z-50 flex flex-col overflow-hidden backdrop-blur-xl">
            <!-- Header with Search & Live Refresh -->
            <div class="p-3 border-b border-slate-800 bg-slate-950/80 flex items-center gap-2">
              <div class="relative flex-1">
                <span class="absolute inset-y-0 left-0 pl-2.5 flex items-center pointer-events-none text-slate-500 text-xs">🔍</span>
                <input type="text" id="chapter-search-input" oninput="filterChapterList(this.value)" placeholder="Tìm số chương hoặc tiêu đề..." class="w-full pl-8 pr-2 py-1.5 bg-slate-900 border border-slate-700 rounded-lg text-xs text-white placeholder-slate-500 focus:outline-none focus:border-indigo-500">
              </div>
              <button onclick="fetchChaptersList(true)" title="Quét nạp lại danh sách chương từ dự án" class="p-2 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 hover:text-white transition flex items-center justify-center">
                <span id="chapter-refresh-icon" class="text-xs">🔄</span>
              </button>
            </div>

            <!-- Chapter Items List -->
            <div id="chapter-items-list" class="flex-1 overflow-y-auto custom-scroll p-2 space-y-1 max-h-[350px]">
              <div class="py-6 text-center text-xs text-slate-400">
                <span class="animate-spin inline-block mr-1.5">⏳</span> Đang nạp danh sách chương...
              </div>
            </div>

            <!-- Footer summary -->
            <div class="px-3 py-2 border-t border-slate-800 bg-slate-950/90 text-[11px] text-slate-400 flex items-center justify-between">
              <span id="chapter-count-text">0 chương</span>
              <span class="text-slate-500 text-[10px]">Tự động cập nhật thời gian thực</span>
            </div>
          </div>
        </div>
        <div id="server-status-pill" class="flex items-center gap-1.5 text-xs px-2.5 py-0.5 rounded-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
          <span class="h-2 w-2 rounded-full bg-emerald-400 animate-ping"></span>
          <span id="server-status-text">Server: Sẵn sàng</span>
        </div>
      </div>

      <!-- Quick Reader Settings (Font, Size, Width) -->
      <div class="flex items-center gap-2 text-xs">
        <!-- Font Family Toggle -->
        <div class="bg-slate-800 p-0.5 rounded-lg border border-slate-700 flex items-center">
          <button onclick="setFontFamily('serif')" id="btn-font-serif" class="px-2.5 py-1 rounded-md text-slate-400 hover:text-white transition">
            Serif
          </button>
          <button onclick="setFontFamily('sans')" id="btn-font-sans" class="px-2.5 py-1 rounded-md font-sans font-bold text-white bg-indigo-600 transition">
            Sans
          </button>
        </div>

        <!-- Font Size Adjust -->
        <div class="bg-slate-800 p-0.5 rounded-lg border border-slate-700 flex items-center">
          <button onclick="changeFontSize(-1)" class="px-2 py-1 text-slate-300 hover:text-white transition" title="Giảm cỡ chữ">A-</button>
          <span id="font-size-label" class="px-1.5 text-slate-400 font-mono">16px</span>
          <button onclick="changeFontSize(1)" class="px-2 py-1 text-slate-300 hover:text-white transition" title="Tăng cỡ chữ">A+</button>
        </div>

        <!-- Column Width Toggle -->
        <button onclick="toggleReaderWidth()" id="btn-width-toggle" class="bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-700 px-2.5 py-1.5 rounded-lg transition" title="Đổi độ rộng khung đọc">
          ↔ Khung vừa
        </button>

        <!-- Reload from .md file -->
        <button onclick="syncFromDisk(false)" id="btn-sync-disk" class="bg-slate-800 hover:bg-slate-700 text-slate-300 hover:text-white border border-slate-700 px-2.5 py-1.5 rounded-lg transition flex items-center gap-1 font-medium" title="Nạp lại nội dung mới nhất trực tiếp từ file Markdown trên ổ đĩa">
          <span id="sync-icon">🔄</span>
          <span>Nạp từ .md</span>
        </button>
      </div>
    </div>
  </header>

  <!-- Main Novel Reader Container -->
  <main class="flex-1 py-8 px-4" id="top">
    <article id="reader-article" class="max-w-3xl mx-auto transition-all duration-300 space-y-4 font-novel-sans">
      {blocks_html}
    </article>
  </main>

  <!-- Sticky Bottom Save & Action Bar -->
  <footer class="sticky bottom-4 z-30 max-w-4xl mx-auto w-[95%] bg-slate-900/95 backdrop-blur-md border border-slate-700/80 rounded-2xl p-4 shadow-2xl flex flex-col md:flex-row items-center justify-between gap-4">
    <!-- Live Stats -->
    <div class="flex items-center gap-4 text-xs">
      <div class="flex items-center gap-2">
        <span class="text-slate-400">Đã chỉnh sửa:</span>
        <span id="stat-edited-count" class="font-bold text-indigo-400 text-sm">0</span>
        <span class="text-slate-500">đoạn</span>
      </div>
      <div class="h-4 w-px bg-slate-700"></div>
      <div onclick="openDrawerWithTab('all')" class="flex items-center gap-2 cursor-pointer hover:opacity-80 transition" title="Nhấn để mở danh sách toàn bộ đề xuất">
        <span class="text-slate-400">Đề xuất BTV:</span>
        <span id="stat-proposals-applied" class="font-bold text-emerald-400 text-sm">0</span>
        <span class="text-slate-500">/ <span id="stat-proposals-total">{total_proposals}</span> đã duyệt</span>
        <span class="text-indigo-400 underline text-[11px] ml-0.5">📋 Tất cả</span>
      </div>
    </div>

    <!-- Actions -->
    <div class="flex flex-wrap items-center gap-2 w-full md:w-auto justify-end">
      <button onclick="saveAllToMarkdown()" id="btn-save-md" class="inline-flex items-center justify-center gap-2 px-4 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white font-semibold text-xs md:text-sm shadow-lg shadow-indigo-600/30 transition active:scale-95">
        <span id="save-icon">💾</span>
        <span id="save-text">Lưu Vào File {chapter}.md</span>
      </button>

      <button onclick="openLastLinterModal()" id="btn-linter-warnings" class="hidden px-3 py-2 rounded-xl bg-amber-500/20 hover:bg-amber-500/30 text-amber-300 border border-amber-500/40 text-xs font-semibold transition flex items-center gap-1.5" title="Xem chi tiết cảnh báo Linter từ lần lưu gần nhất">
        <span>⚠️</span>
        <span id="linter-warn-btn-text">Lỗi Linter</span>
      </button>

      <button onclick="openDrawerWithTab('all')" class="px-3 py-2 rounded-xl bg-indigo-600/20 hover:bg-indigo-600/30 text-indigo-300 border border-indigo-500/30 text-xs font-semibold transition flex items-center gap-1.5" title="Mở danh sách toàn bộ đề xuất với tính năng chọn hàng loạt">
        <span>📋 Danh Sách Đề Xuất</span>
        <span id="footer-prop-count" class="px-1.5 py-0.2 rounded-full text-[10px] bg-indigo-500/30 text-indigo-200 font-bold">{total_proposals}</span>
      </button>

      <button onclick="applyAllProposals()" class="px-3 py-2 rounded-xl bg-emerald-600/20 hover:bg-emerald-600/30 text-emerald-400 border border-emerald-500/30 text-xs font-semibold transition" title="Áp dụng toàn bộ đề xuất của BTV">
        ⚡ Áp Dụng Tất Cả
      </button>

      <button onclick="resetToOriginal()" class="px-2.5 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-400 hover:text-slate-200 border border-slate-700 text-xs transition" title="Khôi phục nguyên bản">
        ↺ Gốc
      </button>

      <button onclick="manualDownloadBackup()" class="px-2.5 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-400 hover:text-slate-200 border border-slate-700 text-xs transition" title="Tải bản sao Markdown dự phòng về máy (không ghi đè dự án)">
        📥 Bản sao
      </button>

      <button onclick="finishSession()" class="px-3 py-2 rounded-xl bg-slate-800 hover:bg-emerald-600/30 text-slate-300 hover:text-emerald-400 border border-slate-700 text-xs font-semibold transition" title="Xác nhận hoàn tất phiên biên tập">
        ✓ Hoàn Tất
      </button>
    </div>
  </footer>

  <!-- Fixed Side Panel: Critic Proposals Dual-Tab (Tab 1: All & Batch, Tab 2: Single Inspector) -->
  <div id="drawer-backdrop" class="hidden"></div>
  <aside id="critic-drawer" class="fixed top-0 right-0 z-40 h-full w-full sm:w-[520px] md:w-[560px] lg:w-[600px] bg-slate-900/98 backdrop-blur-md border-l border-slate-800 shadow-2xl transform translate-x-full transition-transform duration-300 flex flex-col">
    <!-- Drawer Header & Tabs -->
    <div class="px-4 pt-3.5 pb-0 border-b border-slate-800 bg-slate-900">
      <div class="flex items-center justify-between pb-3">
        <div class="flex items-center gap-2">
          <span class="text-xl">💡</span>
          <div>
            <h2 class="text-sm md:text-base font-bold text-white">Gợi Ý Nâng Tầm (BTV)</h2>
            <div class="text-[11px] text-slate-400" id="drawer-header-subtitle">Danh sách tổng hợp đề xuất cải thiện văn phong</div>
          </div>
        </div>
        <button onclick="closeDrawer()" class="h-8 w-8 rounded-lg bg-slate-800 hover:bg-rose-900/50 text-slate-400 hover:text-rose-300 flex items-center justify-center transition border border-slate-700" title="Đóng bảng gợi ý (✕)">
          ✕
        </button>
      </div>

      <!-- Tab Buttons Navigation -->
      <div class="flex items-center gap-2 border-t border-slate-800/80 pt-2">
        <button id="tab-btn-all" onclick="switchDrawerTab('all')" class="flex-1 py-2 px-3 text-xs font-semibold rounded-t-xl transition border-b-2 border-indigo-500 text-indigo-400 bg-indigo-950/20 flex items-center justify-center gap-1.5">
          <span>📋 Tất Cả Đề Xuất</span>
          <span id="tab-all-count" class="px-1.5 py-0.2 rounded-full text-[10px] bg-indigo-500/20 text-indigo-300 font-bold">{total_proposals}</span>
        </button>
        <button id="tab-btn-single" onclick="switchDrawerTab('single')" class="flex-1 py-2 px-3 text-xs font-medium rounded-t-xl transition border-b-2 border-transparent text-slate-400 hover:text-slate-200 hover:bg-slate-800/40 flex items-center justify-center gap-1.5">
          <span>🔍 Chi Tiết Đề Xuất</span>
          <span id="tab-single-badge" class="px-1.5 py-0.2 rounded-full text-[10px] bg-slate-800 text-slate-400 font-mono">--</span>
        </button>
      </div>
    </div>

    <!-- Tab 1: All Proposals (List + Batch Actions) -->
    <div id="drawer-view-all" class="flex-1 flex flex-col overflow-hidden">
      <!-- Severity Filter Bar (auto-hidden for legacy audits without severity) -->
      <div id="severity-filter-bar" class="hidden px-3 py-2 bg-slate-900/95 border-b border-slate-800 flex flex-wrap items-center gap-1.5 text-[11px]"></div>

      <!-- Sticky Batch Action Bar -->
      <div class="p-3 bg-slate-850 border-b border-slate-800 flex items-center justify-between gap-2 text-xs">
        <label class="flex items-center gap-2 cursor-pointer select-none text-slate-300 hover:text-white font-medium">
          <input type="checkbox" id="checkbox-select-all" onchange="toggleSelectAllProposals(this.checked)" class="w-4 h-4 rounded border-slate-700 bg-slate-900 text-indigo-600 focus:ring-0 focus:ring-offset-0 cursor-pointer">
          <span>Chọn tất cả (<span id="batch-selected-count" class="font-bold text-indigo-400">0</span>/<span id="batch-total-count" class="font-bold text-slate-400">{total_proposals}</span>)</span>
        </label>
        <div class="flex items-center gap-1.5">
          <button onclick="batchApplySelected()" id="btn-batch-apply" class="px-2.5 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white font-semibold text-xs transition shadow-sm disabled:opacity-40 disabled:cursor-not-allowed flex items-center gap-1" title="Áp dụng các đề xuất đã chọn">
            <span>⚡ Áp dụng</span>
          </button>
          <button onclick="batchRevertSelected()" id="btn-batch-revert" class="px-2.5 py-1.5 rounded-lg bg-slate-800 hover:bg-amber-950/60 text-slate-300 hover:text-amber-300 border border-slate-700 font-medium text-xs transition disabled:opacity-40 disabled:cursor-not-allowed flex items-center gap-1" title="Bỏ áp dụng và khôi phục bản ban đầu">
            <span>↺ Bỏ áp dụng</span>
          </button>
        </div>
      </div>

      <!-- Scrollable List of All Proposals -->
      <div id="all-proposals-container" class="flex-1 overflow-y-auto p-4 space-y-3.5 custom-scroll">
        <!-- Dynamically rendered via renderAllProposalsList() -->
      </div>
    </div>

    <!-- Tab 2: Single Proposal Inspector -->
    <div id="drawer-view-single" class="hidden flex-1 flex flex-col overflow-hidden">
      <!-- Scrollable body -->
      <div class="flex-1 overflow-y-auto p-5 space-y-5 custom-scroll">
        <div class="flex items-center justify-between">
          <div class="text-xs text-slate-400" id="drawer-meta">Dòng tham chiếu ~0</div>
          <div id="drawer-badge-container"></div>
        </div>

        <!-- Before / After Diff Cards -->
        <div class="space-y-3 text-sm">
          <div class="p-4 rounded-xl bg-rose-950/20 border border-rose-900/40 space-y-1.5">
            <div class="text-xs font-bold uppercase tracking-wider text-rose-400 flex items-center gap-1.5">
              <span>❌ Bản dịch hiện tại</span>
            </div>
            <div id="drawer-current-text" class="text-slate-300 leading-relaxed font-sans text-[14px] whitespace-pre-line"></div>
          </div>

          <div class="p-4 rounded-xl bg-emerald-950/25 border border-emerald-900/40 space-y-1.5">
            <div class="text-xs font-bold uppercase tracking-wider text-emerald-400 flex items-center gap-1.5">
              <span>✅ Đề xuất nâng tầm (Biên tập viên)</span>
            </div>
            <div id="drawer-proposed-text" class="text-emerald-100 leading-relaxed font-sans text-[14px] font-medium whitespace-pre-line"></div>
          </div>
        </div>

        <!-- Reason & Reference -->
        <div class="p-4 rounded-xl bg-slate-800/40 border border-slate-800 space-y-2 text-xs">
          <div>
            <span class="font-bold text-slate-400 uppercase tracking-wider">Lý do cải thiện:</span>
            <p id="drawer-reason" class="text-slate-300 mt-1 leading-relaxed"></p>
          </div>
          <div class="pt-2 border-t border-slate-800">
            <span class="font-bold text-slate-400 uppercase tracking-wider">Tham chiếu:</span>
            <p id="drawer-reference" class="text-indigo-400 font-mono mt-0.5"></p>
          </div>
        </div>
      </div>

      <!-- Drawer Footer Actions for Tab 2 -->
      <div id="drawer-footer-actions" class="p-4 border-t border-slate-800 bg-slate-900/90 flex items-center gap-2 justify-end">
        <!-- Rendered dynamically -->
      </div>
    </div>
  </aside>

  <!-- Toast Notification -->
  <!-- Linter Warnings Modal -->
  <div id="linter-modal" class="hidden fixed inset-0 z-50 bg-slate-950/75 backdrop-blur-sm flex items-center justify-center p-4" onclick="if(event.target === this) closeLinterModal()">
    <div class="w-full max-w-2xl max-h-[85vh] bg-slate-900 border border-amber-500/40 rounded-2xl shadow-2xl flex flex-col overflow-hidden">
      <div class="px-5 py-4 border-b border-slate-800 bg-amber-950/20 flex items-center justify-between gap-3">
        <div class="flex items-center gap-2.5">
          <span class="text-xl">⚠️</span>
          <div>
            <h3 id="linter-modal-title" class="text-sm md:text-base font-bold text-amber-300">Chi Tiết Cảnh Báo Linter</h3>
            <p id="linter-modal-subtitle" class="text-xs text-slate-400">Đã lưu file nhưng Linter phát hiện một số vị trí cần kiểm tra lại.</p>
          </div>
        </div>
        <button onclick="closeLinterModal()" class="h-8 w-8 rounded-lg bg-slate-800 hover:bg-rose-900/50 text-slate-400 hover:text-rose-300 flex items-center justify-center transition border border-slate-700" title="Đóng">
          ✕
        </button>
      </div>
      <div id="linter-modal-body" class="flex-1 overflow-y-auto p-5 space-y-3 text-xs md:text-sm"></div>
      <div class="px-5 py-3 border-t border-slate-800 bg-slate-900/90 flex items-center justify-end gap-2">
        <button onclick="closeLinterModal()" class="px-4 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 text-xs font-semibold transition">
          Đóng để sửa tiếp
        </button>
      </div>
    </div>
  </div>

  <!-- Toast Notification -->
  <div id="toast" class="fixed top-6 right-6 z-50 transform transition-all duration-300 opacity-0 translate-y-[-10px] pointer-events-none bg-emerald-500 text-slate-950 font-semibold px-4 py-3 rounded-xl shadow-2xl flex items-center gap-2.5 text-sm max-w-md border border-emerald-400">
    <span id="toast-icon">✓</span>
    <span id="toast-message">Đã lưu thành công!</span>
  </div>

  <script>
    // State Management
    let CHAPTER = String({chapter});
    const INITIAL_BLOCKS = {blocks_json};
    let PROPOSALS = {proposals_json};

    let state = {{
      blocks: [...INITIAL_BLOCKS],
      originalTexts: INITIAL_BLOCKS.map(b => (b.type === 'heading' ? (b.text || '').replace(/^#+\s*/, '').trim() : (b.text || '').trim())),
      preProposalTexts: {{}},
      editedIndices: new Set(),
      appliedProposals: new Set(),
      drawerTab: 'all',
      severityFilter: 'all',
      selectedProposalsForBatch: new Set(),
      expandedAccordionIds: new Set(),
      activeDrawerProposalId: null,
      isDrawerOpen: false,
      fontSize: 16,
      fontFamily: 'sans',
      isWide: false,
      serverPort: {server_port}
    }};

    function getCacheKey() {{
      return `novel_studio_ch_${{CHAPTER}}`;
    }}

    // Check LocalStorage cache
    const cached = localStorage.getItem(getCacheKey());
    if (cached) {{
      try {{
        const parsed = JSON.parse(cached);
        if (parsed.blocks && parsed.blocks.length === INITIAL_BLOCKS.length) {{
          state.blocks = parsed.blocks;
          state.editedIndices = new Set(parsed.editedIndices || []);
          state.appliedProposals = new Set(parsed.appliedProposals || []);
          state.preProposalTexts = parsed.preProposalTexts || {{}};
        }}
      }} catch (e) {{
        console.warn('Lỗi đọc cache:', e);
      }}
    }}

    function saveStateToLocal() {{
      localStorage.setItem(getCacheKey(), JSON.stringify({{
        blocks: state.blocks,
        editedIndices: Array.from(state.editedIndices),
        appliedProposals: Array.from(state.appliedProposals),
        preProposalTexts: state.preProposalTexts
      }}));
      updateFooterStats();
    }}

    function updateFooterStats() {{
      const editEl = document.getElementById('stat-edited-count');
      if (editEl) editEl.innerText = state.editedIndices.size;
      const propAppliedEl = document.getElementById('stat-proposals-applied');
      if (propAppliedEl) propAppliedEl.innerText = state.appliedProposals.size;
      const propTotalEl = document.getElementById('stat-proposals-total');
      if (propTotalEl) propTotalEl.innerText = PROPOSALS.length;
    }}

    // Font & Display Controls
    function setFontFamily(type) {{
      state.fontFamily = type;
      const article = document.getElementById('reader-article');
      const btnSerif = document.getElementById('btn-font-serif');
      const btnSans = document.getElementById('btn-font-sans');

      if (type === 'serif') {{
        article.classList.remove('font-novel-sans');
        article.classList.add('font-novel-serif');
        btnSerif.className = "px-2.5 py-1 rounded-md font-serif font-bold text-white bg-indigo-600 transition";
        btnSans.className = "px-2.5 py-1 rounded-md text-slate-400 hover:text-white transition";
        document.querySelectorAll('textarea.block-text-content').forEach(el => {{
          el.classList.remove('font-sans');
          el.classList.add('font-serif');
        }});
      }} else {{
        article.classList.remove('font-novel-serif');
        article.classList.add('font-novel-sans');
        btnSans.className = "px-2.5 py-1 rounded-md font-sans font-bold text-white bg-indigo-600 transition";
        btnSerif.className = "px-2.5 py-1 rounded-md text-slate-400 hover:text-white transition";
        document.querySelectorAll('textarea.block-text-content').forEach(el => {{
          el.classList.remove('font-serif');
          el.classList.add('font-sans');
        }});
      }}
    }}

    function changeFontSize(delta) {{
      state.fontSize = Math.max(14, Math.min(22, state.fontSize + delta));
      document.getElementById('font-size-label').innerText = `${{state.fontSize}}px`;
      document.querySelectorAll('textarea.block-text-content').forEach(el => {{
        const blockEl = el.closest('[data-block-idx]');
        if (blockEl && blockEl.getAttribute('data-block-idx') !== '0') {{
          el.style.fontSize = `${{state.fontSize}}px`;
          autoResizeTextarea(el);
        }}
      }});
    }}

    function toggleReaderWidth() {{
      state.isWide = !state.isWide;
      const article = document.getElementById('reader-article');
      const btn = document.getElementById('btn-width-toggle');
      if (state.isWide) {{
        article.className = "max-w-5xl mx-auto transition-all duration-300 space-y-4";
        btn.innerText = "↔ Khung rộng";
      }} else {{
        article.className = "max-w-3xl mx-auto transition-all duration-300 space-y-4";
        btn.innerText = "↔ Khung vừa";
      }}
    }}

    // Direct Textarea Auto-Resize & Input Controls
    function autoResizeTextarea(el) {{
      if (!el) return;
      el.style.height = 'auto';
      el.style.height = `${{el.scrollHeight}}px`;
    }}

    function autoResizeAllTextareas() {{
      document.querySelectorAll('textarea.block-text-content').forEach(el => autoResizeTextarea(el));
    }}

    function focusBlockTextarea(idx, event) {{
      if (event && (event.target.tagName === 'BUTTON' || event.target.closest('button'))) return;
      const textarea = document.getElementById(`textarea-${{idx}}`);
      if (textarea && (!event || event.target !== textarea)) {{
        textarea.focus();
      }}
    }}

    function handleBlockInput(idx) {{
      const textarea = document.getElementById(`textarea-${{idx}}`);
      if (!textarea) return;

      autoResizeTextarea(textarea);

      const blockEl = document.getElementById(`block-${{idx}}`);
      const badgeEl = document.getElementById(`edited-badge-${{idx}}`);
      const revertBtn = document.getElementById(`btn-revert-${{idx}}`);
      const orig = (state.originalTexts[idx] || '').trim();
      const currentVal = (textarea.value || '').trim();

      const isHeading = state.blocks[idx] && state.blocks[idx].type === 'heading';
      const hasProps = state.blocks[idx] && state.blocks[idx].proposals && state.blocks[idx].proposals.length > 0;

      const isModified = currentVal !== orig;

      if (isModified) {{
        state.editedIndices.add(idx);
        if (blockEl) {{
          blockEl.classList.remove('border-transparent', 'hover:border-slate-700/80', 'hover:bg-slate-850/40', 'border-indigo-500/30', 'bg-indigo-950/10');
          blockEl.classList.add('border-emerald-500/80', 'bg-emerald-950/25', 'hover:border-emerald-400');
        }}
        if (badgeEl) badgeEl.classList.remove('hidden');
        if (revertBtn) revertBtn.classList.remove('hidden');
      }} else {{
        state.editedIndices.delete(idx);
        if (blockEl) {{
          blockEl.classList.remove('border-emerald-500/80', 'bg-emerald-950/25', 'hover:border-emerald-400');
          if (hasProps && !state.appliedProposals.has(idx)) {{
            blockEl.classList.add('border-indigo-500/30', 'bg-indigo-950/10');
          }} else {{
            blockEl.classList.add('border-transparent', 'hover:border-slate-700/80', 'hover:bg-slate-850/40');
          }}
        }}
        if (badgeEl) badgeEl.classList.add('hidden');
        if (revertBtn) revertBtn.classList.add('hidden');
      }}

      // Keep state.blocks[idx].text synchronized
      if (state.blocks[idx]) {{
        state.blocks[idx].text = isHeading ? ('# ' + currentVal) : textarea.value;
      }}

      saveStateToLocal();
    }}

    function handleBlockKeydown(event, idx) {{
      if ((event.ctrlKey || event.metaKey) && event.key === 'Enter') {{
        event.preventDefault();
        saveAllToMarkdown();
      }}
    }}

    function syncInitialEditedUI() {{
      // Đồng bộ đề xuất đã được áp dụng sẵn trong file .md (p.is_applied === true)
      (PROPOSALS || []).forEach(p => {{
        if (p.is_applied) {{
          state.appliedProposals.add(p.id);
        }}
      }});

      state.blocks.forEach((b, idx) => {{
        const textarea = document.getElementById(`textarea-${{idx}}`);
        if (!textarea) return;

        if (b.type === 'heading') {{
          textarea.value = (b.text || '').replace(/^#+\s*/, '').trim();
        }} else if (b.type !== 'separator') {{
          textarea.value = b.text || '';
        }}

        autoResizeTextarea(textarea);

        const orig = (state.originalTexts[idx] || '').trim();
        const curr = (textarea.value || '').trim();
        const appliedPropsInBlock = (b.proposals || []).filter(pr => state.appliedProposals.has(pr.id));
        const hasAppliedProp = appliedPropsInBlock.length > 0;
        const isDiskModified = curr !== orig && curr.length > 0;

        if (isDiskModified) {{
          state.editedIndices.add(idx);
        }}

        if (state.editedIndices.has(idx) || isDiskModified || hasAppliedProp) {{
          const blockEl = document.getElementById(`block-${{idx}}`);
          const badgeEl = document.getElementById(`edited-badge-${{idx}}`);
          const revertBtn = document.getElementById(`btn-revert-${{idx}}`);
          if (blockEl) {{
            blockEl.classList.remove('border-transparent', 'hover:border-slate-700/80', 'hover:bg-slate-850/40', 'border-indigo-500/30', 'bg-indigo-950/10');
            blockEl.classList.add('border-emerald-500/80', 'bg-emerald-950/25', 'hover:border-emerald-400');
          }}
          if (badgeEl) {{
            if (hasAppliedProp) {{
              const idsLabel = appliedPropsInBlock.map(pr => `#${{pr.id}}`).join(', ');
              badgeEl.innerHTML = `✨ Đã áp dụng đề xuất ${{idsLabel}}`;
            }} else {{
              badgeEl.innerHTML = `✏️ Đã sửa`;
            }}
            badgeEl.classList.remove('hidden');
          }}
          if (revertBtn && isDiskModified) revertBtn.classList.remove('hidden');
        }}
      }});

      // Restore proposal pill styling
      state.appliedProposals.forEach(pId => {{
        const btnProposal = document.getElementById(`btn-proposal-${{pId}}`);
        if (btnProposal) {{
          btnProposal.className = "text-xs px-2.5 py-1 rounded-full bg-emerald-500/30 text-emerald-300 border border-emerald-500/60 font-semibold hover:opacity-80 transition flex items-center gap-1 shadow-sm";
          btnProposal.innerHTML = `<span>✓ Đã áp dụng #${{pId}}</span>`;
        }}
        const btnActionProp = document.getElementById(`btn-action-prop-${{pId}}`);
        if (btnActionProp) {{
          btnActionProp.className = "text-xs px-2.5 py-1 rounded-lg bg-emerald-700 hover:bg-emerald-600 text-white font-medium transition shadow-sm";
          btnActionProp.innerHTML = `✓ Gợi ý #${{pId}}`;
        }}
      }});

      updateFooterStats();
    }}

    // Critic Drawer Controls & Dual-Tab System
    function switchDrawerTab(tab) {{
      state.drawerTab = tab;
      const tabBtnAll = document.getElementById('tab-btn-all');
      const tabBtnSingle = document.getElementById('tab-btn-single');
      const viewAll = document.getElementById('drawer-view-all');
      const viewSingle = document.getElementById('drawer-view-single');
      const subTitle = document.getElementById('drawer-header-subtitle');

      if (tab === 'all') {{
        if (tabBtnAll) {{
          tabBtnAll.className = "flex-1 py-2 px-3 text-xs font-semibold rounded-t-xl transition border-b-2 border-indigo-500 text-indigo-400 bg-indigo-950/20 flex items-center justify-center gap-1.5";
        }}
        if (tabBtnSingle) {{
          tabBtnSingle.className = "flex-1 py-2 px-3 text-xs font-medium rounded-t-xl transition border-b-2 border-transparent text-slate-400 hover:text-slate-200 hover:bg-slate-800/40 flex items-center justify-center gap-1.5";
        }}
        if (viewAll) viewAll.classList.remove('hidden');
        if (viewSingle) viewSingle.classList.add('hidden');
        if (subTitle) subTitle.innerText = "Danh sách tổng hợp đề xuất cải thiện văn phong";
        renderAllProposalsList();
      }} else {{
        if (tabBtnSingle) {{
          tabBtnSingle.className = "flex-1 py-2 px-3 text-xs font-semibold rounded-t-xl transition border-b-2 border-indigo-500 text-indigo-400 bg-indigo-950/20 flex items-center justify-center gap-1.5";
        }}
        if (tabBtnAll) {{
          tabBtnAll.className = "flex-1 py-2 px-3 text-xs font-medium rounded-t-xl transition border-b-2 border-transparent text-slate-400 hover:text-slate-200 hover:bg-slate-800/40 flex items-center justify-center gap-1.5";
        }}
        if (viewSingle) viewSingle.classList.remove('hidden');
        if (viewAll) viewAll.classList.add('hidden');

        if (state.activeDrawerProposalId !== null) {{
          populateSingleProposalView(state.activeDrawerProposalId);
        }} else if (PROPOSALS.length > 0) {{
          populateSingleProposalView(PROPOSALS[0].id);
        }}
      }}
    }}

    function openDrawerWithTab(tab) {{
      switchDrawerTab(tab);
      const drawer = document.getElementById('critic-drawer');
      if (drawer) {{
        drawer.classList.remove('translate-x-full');
        drawer.classList.add('translate-x-0');
      }}
      state.isDrawerOpen = true;
      updateLayoutForDrawer(true);
    }}

    function getSeverityMeta(sev) {{
      if (sev === 'high') {{
        return {{
          key: 'high',
          dot: '🔴',
          label: '🔴 Nặng',
          badgeClass: 'bg-rose-500/20 text-rose-300 border-rose-500/40',
          pillClass: 'bg-rose-500/20 text-rose-300 border-rose-500/40'
        }};
      }}
      if (sev === 'medium') {{
        return {{
          key: 'medium',
          dot: '🟠',
          label: '🟠 Vừa',
          badgeClass: 'bg-amber-500/20 text-amber-300 border-amber-500/40',
          pillClass: 'bg-amber-500/20 text-amber-300 border-amber-500/40'
        }};
      }}
      if (sev === 'low') {{
        return {{
          key: 'low',
          dot: '🔵',
          label: '🔵 Nhẹ',
          badgeClass: 'bg-sky-500/20 text-sky-300 border-sky-500/40',
          pillClass: 'bg-sky-500/20 text-sky-300 border-sky-500/40'
        }};
      }}
      return null;
    }}

    function hasAnySeverity() {{
      return (PROPOSALS || []).some(p => getSeverityMeta(p.severity) !== null);
    }}

    function getFilteredProposals() {{
      const list = PROPOSALS || [];
      if (state.severityFilter === 'all' || !hasAnySeverity()) return list;
      return list.filter(p => p.severity === state.severityFilter);
    }}

    function setSeverityFilter(sev) {{
      state.severityFilter = sev;
      renderAllProposalsList();
    }}

    function renderSeverityFilterBar() {{
      const bar = document.getElementById('severity-filter-bar');
      if (!bar) return;
      if (!hasAnySeverity()) {{
        bar.classList.add('hidden');
        bar.innerHTML = '';
        return;
      }}
      bar.classList.remove('hidden');
      const counts = {{ high: 0, medium: 0, low: 0 }};
      (PROPOSALS || []).forEach(p => {{
        if (counts[p.severity] !== undefined) counts[p.severity]++;
      }});
      const buttons = [
        {{ key: 'all', text: `Tất cả (${{(PROPOSALS || []).length}})`, active: 'bg-indigo-600 text-white border-indigo-500', idle: 'bg-slate-800 text-slate-300 border-slate-700 hover:bg-slate-700' }},
        {{ key: 'high', text: `🔴 Nặng (${{counts.high}})`, active: 'bg-rose-600 text-white border-rose-500', idle: 'bg-rose-950/30 text-rose-300 border-rose-500/30 hover:bg-rose-950/60' }},
        {{ key: 'medium', text: `🟠 Vừa (${{counts.medium}})`, active: 'bg-amber-500 text-slate-950 border-amber-400', idle: 'bg-amber-950/30 text-amber-300 border-amber-500/30 hover:bg-amber-950/60' }},
        {{ key: 'low', text: `🔵 Nhẹ (${{counts.low}})`, active: 'bg-sky-600 text-white border-sky-500', idle: 'bg-sky-950/30 text-sky-300 border-sky-500/30 hover:bg-sky-950/60' }}
      ];
      bar.innerHTML = buttons.map(b => {{
        const cls = state.severityFilter === b.key ? b.active : b.idle;
        return `<button onclick="setSeverityFilter('${{b.key}}')" class="px-2.5 py-1 rounded-full border font-semibold transition ${{cls}}">${{b.text}}</button>`;
      }}).join('');
    }}

    function renderAllProposalsList() {{
      const container = document.getElementById('all-proposals-container');
      if (!container) return;

      renderSeverityFilterBar();

      if (!PROPOSALS || PROPOSALS.length === 0) {{
        container.innerHTML = `
          <div class="py-12 text-center text-slate-400 space-y-2">
            <span class="text-3xl block">🎉</span>
            <p class="text-sm font-semibold text-slate-300">Không có đề xuất nào cho chương này!</p>
            <p class="text-xs text-slate-500">Chương hiện tại đã đạt chuẩn văn phong hoặc chưa có file audit.</p>
          </div>
        `;
        updateBatchControlsState();
        return;
      }}

      const filtered = getFilteredProposals();
      if (filtered.length === 0) {{
        container.innerHTML = `
          <div class="py-10 text-center text-slate-400 space-y-2">
            <span class="text-2xl block">🔎</span>
            <p class="text-sm font-semibold text-slate-300">Không có đề xuất nào ở mức độ nặng đang lọc.</p>
            <button onclick="setSeverityFilter('all')" class="text-xs text-indigo-400 hover:text-indigo-300 underline">Xem lại tất cả đề xuất</button>
          </div>
        `;
        updateBatchControlsState();
        return;
      }}

      let html = '';
      filtered.forEach(p => {{
        const isApplied = state.appliedProposals.has(p.id);
        const isSelected = state.selectedProposalsForBatch.has(p.id);
        const isExpanded = state.expandedAccordionIds.has(p.id);
        const isExpr = (p.reference || '').toLowerCase().includes('expression-guide') || (p.reference || '').toLowerCase().includes('human-samples');
        const refBadge = isExpr
          ? '<span class="text-[10px] px-1.5 py-0.5 rounded-full bg-emerald-500/15 text-emerald-400 border border-emerald-500/30">✨ Diễn đạt</span>'
          : '<span class="text-[10px] px-1.5 py-0.5 rounded-full bg-sky-500/15 text-sky-400 border border-sky-500/30">📜 Anti-AI</span>';
        const sevMeta = getSeverityMeta(p.severity);
        const sevBadge = sevMeta
          ? `<span class="text-[10px] px-1.5 py-0.5 rounded-full border font-semibold ${{sevMeta.badgeClass}}">${{sevMeta.label}}</span>`
          : '';

        const cardBorderClass = isApplied
          ? 'bg-emerald-950/15 border-emerald-500/40 shadow-sm'
          : 'bg-slate-850/80 border-slate-800 hover:border-slate-700';

        html += `
          <div class="p-3.5 rounded-xl border transition ${{cardBorderClass}}" id="prop-card-${{p.id}}">
            <!-- Card Header -->
            <div class="flex items-center justify-between gap-2 pb-2 mb-2 border-b border-slate-800/80">
              <label class="flex flex-wrap items-center gap-1.5 cursor-pointer select-none">
                <input type="checkbox"
                  class="prop-batch-checkbox w-4 h-4 rounded border-slate-700 bg-slate-900 text-indigo-600 focus:ring-0 cursor-pointer"
                  data-proposal-id="${{p.id}}"
                  ${{isSelected ? 'checked' : ''}}
                  onchange="toggleProposalSelection(${{p.id}}, this.checked)">
                <span class="font-bold text-xs text-white">Đề xuất #${{p.id}}</span>
                ${{sevBadge}}
                ${{refBadge}}
              </label>
              <div class="flex items-center gap-1.5">
                ${{isApplied
                  ? '<span class="text-[10px] px-2 py-0.5 rounded-full bg-emerald-500/20 text-emerald-300 border border-emerald-500/40 font-semibold">✓ Đã áp dụng</span>'
                  : '<span class="text-[10px] px-2 py-0.5 rounded-full bg-slate-800 text-slate-400 border border-slate-700">Chưa áp dụng</span>'
                }}
              </div>
            </div>

            <!-- Texts: Original & Proposed -->
            <div class="space-y-2 text-xs">
              <div class="p-2.5 rounded-lg bg-rose-950/20 border border-rose-900/30">
                <div class="text-[10px] font-bold uppercase tracking-wider text-rose-400 mb-1 flex items-center gap-1">
                  <span>❌ Bản gốc:</span>
                </div>
                <div class="text-slate-300 leading-relaxed font-sans whitespace-pre-line">${{escapeHtml(p.current_text || p.original_text || '')}}</div>
              </div>

              <div class="p-2.5 rounded-lg bg-emerald-950/25 border border-emerald-900/30">
                <div class="text-[10px] font-bold uppercase tracking-wider text-emerald-400 mb-1 flex items-center gap-1">
                  <span>✅ Bản gợi ý:</span>
                </div>
                <div class="text-emerald-100 font-medium leading-relaxed font-sans whitespace-pre-line">${{escapeHtml(p.proposed_text)}}</div>
              </div>
            </div>

            <!-- Accordion Details (Lý do cải thiện & Căn cứ) -->
            <div id="accordion-detail-${{p.id}}" class="${{isExpanded ? '' : 'hidden'}} mt-2.5 p-3 rounded-lg bg-slate-900/90 border border-slate-750 text-xs space-y-1.5">
              <div>
                <span class="font-bold text-slate-400 uppercase text-[10px] tracking-wider">Lý do cải thiện:</span>
                <p class="text-slate-300 mt-0.5 leading-relaxed">${{escapeHtml(p.reason || 'Nâng tầm nhịp điệu & tự nhiên')}}</p>
              </div>
              <div class="pt-1.5 border-t border-slate-800">
                <span class="font-bold text-slate-400 uppercase text-[10px] tracking-wider">Căn cứ:</span>
                <p class="text-indigo-400 font-mono mt-0.5">${{escapeHtml(p.reference || 'anti-ai-guide')}}</p>
              </div>
            </div>

            <!-- Action Bar at bottom of card -->
            <div class="mt-3 pt-2 border-t border-slate-800/80 flex items-center justify-between gap-2">
              <button onclick="toggleProposalDetailAccordion(${{p.id}})" class="text-xs text-indigo-400 hover:text-indigo-300 font-medium flex items-center gap-1 transition">
                <span>${{isExpanded ? '▴ Ẩn chi tiết' : '▾ Xem chi tiết'}}</span>
              </button>
              <div class="flex items-center gap-1.5">
                <button onclick="inspectSingleProposal(${{p.id}})" class="px-2 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 hover:text-white text-xs transition" title="Mở sang tab xem chi tiết đơn lẻ">
                  🔍 Soi riêng
                </button>
                ${{isApplied
                  ? `<button onclick="revertProposalFromList(${{p.id}})" class="px-2.5 py-1 rounded-lg bg-amber-500/20 hover:bg-amber-500/30 text-amber-300 border border-amber-500/30 text-xs font-semibold transition">↺ Bỏ áp dụng</button>`
                  : `<button onclick="applyProposalFromList(${{p.id}})" class="px-2.5 py-1 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-semibold transition shadow-sm">⚡ Áp dụng</button>`
                }}
              </div>
            </div>
          </div>`;
      }});

      container.innerHTML = html;
      updateBatchControlsState();
    }}

    function toggleProposalDetailAccordion(proposalId) {{
      if (state.expandedAccordionIds.has(proposalId)) {{
        state.expandedAccordionIds.delete(proposalId);
      }} else {{
        state.expandedAccordionIds.add(proposalId);
      }}
      const el = document.getElementById(`accordion-detail-${{proposalId}}`);
      const card = document.getElementById(`prop-card-${{proposalId}}`);
      if (el) {{
        const isExpanded = state.expandedAccordionIds.has(proposalId);
        if (isExpanded) {{
          el.classList.remove('hidden');
        }} else {{
          el.classList.add('hidden');
        }}
        const toggleBtn = card ? card.querySelector('button[onclick*="toggleProposalDetailAccordion"]') : null;
        if (toggleBtn) {{
          toggleBtn.innerHTML = `<span>${{isExpanded ? '▴ Ẩn chi tiết' : '▾ Xem chi tiết'}}</span>`;
        }}
      }}
    }}

    function toggleSelectAllProposals(isChecked) {{
      const visible = getFilteredProposals();
      if (isChecked) {{
        visible.forEach(p => state.selectedProposalsForBatch.add(p.id));
      }} else {{
        visible.forEach(p => state.selectedProposalsForBatch.delete(p.id));
      }}
      document.querySelectorAll('.prop-batch-checkbox').forEach(cb => {{
        cb.checked = isChecked;
      }});
      updateBatchControlsState();
    }}

    function toggleProposalSelection(proposalId, isChecked) {{
      if (isChecked) {{
        state.selectedProposalsForBatch.add(proposalId);
      }} else {{
        state.selectedProposalsForBatch.delete(proposalId);
      }}
      updateBatchControlsState();
    }}

    function updateBatchControlsState() {{
      const visible = getFilteredProposals();
      const visibleIds = new Set(visible.map(p => p.id));
      const total = visible.length;
      const selected = Array.from(state.selectedProposalsForBatch).filter(id => visibleIds.has(id)).length;

      const selCountEl = document.getElementById('batch-selected-count');
      if (selCountEl) selCountEl.innerText = selected;

      const totCountEl = document.getElementById('batch-total-count');
      if (totCountEl) totCountEl.innerText = total;

      const chkAll = document.getElementById('checkbox-select-all');
      if (chkAll) {{
        chkAll.checked = (total > 0 && selected === total);
        chkAll.indeterminate = (selected > 0 && selected < total);
      }}

      const anySelected = state.selectedProposalsForBatch.size > 0;
      const btnApply = document.getElementById('btn-batch-apply');
      if (btnApply) btnApply.disabled = !anySelected;

      const btnRevert = document.getElementById('btn-batch-revert');
      if (btnRevert) btnRevert.disabled = !anySelected;
    }}

    function batchApplySelected() {{
      const selectedIds = Array.from(state.selectedProposalsForBatch);
      if (selectedIds.length === 0) {{
        showToast('⚠️ Vui lòng chọn ít nhất một đề xuất!', 'warning');
        return;
      }}
      let count = 0;
      selectedIds.forEach(pId => {{
        if (!state.appliedProposals.has(pId)) {{
          applyProposal(pId, true);
          count++;
        }}
      }});
      saveStateToLocal();
      renderAllProposalsList();
      showToast(`✓ Đã áp dụng ${{count}} đề xuất đã chọn!`, 'success');
    }}

    function batchRevertSelected() {{
      const selectedIds = Array.from(state.selectedProposalsForBatch);
      if (selectedIds.length === 0) {{
        showToast('⚠️ Vui lòng chọn ít nhất một đề xuất!', 'warning');
        return;
      }}
      let count = 0;
      selectedIds.forEach(pId => {{
        if (state.appliedProposals.has(pId)) {{
          revertProposal(pId, true);
          count++;
        }}
      }});
      saveStateToLocal();
      renderAllProposalsList();
      showToast(`↺ Đã bỏ áp dụng ${{count}} đề xuất đã chọn!`, 'success');
    }}

    function applyProposalFromList(proposalId) {{
      applyProposal(proposalId, false);
      renderAllProposalsList();
    }}

    function revertProposalFromList(proposalId) {{
      revertProposal(proposalId, false);
      renderAllProposalsList();
    }}

    function inspectSingleProposal(proposalId) {{
      openDrawer(proposalId);
    }}

    function updateDrawerTabsUI() {{
      const countAll = document.getElementById('tab-all-count');
      if (countAll) countAll.innerText = PROPOSALS.length;

      const footerPropCount = document.getElementById('footer-prop-count');
      if (footerPropCount) footerPropCount.innerText = PROPOSALS.length;

      const singleBadge = document.getElementById('tab-single-badge');
      if (singleBadge) {{
        singleBadge.innerText = state.activeDrawerProposalId ? `#${{state.activeDrawerProposalId}}` : '--';
      }}

      if (state.isDrawerOpen && state.drawerTab === 'all') {{
        renderAllProposalsList();
      }} else if (state.isDrawerOpen && state.drawerTab === 'single' && state.activeDrawerProposalId) {{
        populateSingleProposalView(state.activeDrawerProposalId);
      }}
      updateFooterStats();
    }}

    function renderDrawerActions(proposalId) {{
      const container = document.getElementById('drawer-footer-actions');
      if (!container) return;
      const isApplied = state.appliedProposals.has(proposalId);
      if (isApplied) {{
        container.innerHTML = `
          <button onclick="closeDrawer()" class="px-4 py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs font-semibold transition">
            ✕ Đóng
          </button>
          <button onclick="applyProposalToEditMode()" class="px-4 py-2.5 rounded-xl bg-sky-600/20 hover:bg-sky-600/30 text-sky-300 border border-sky-500/30 text-xs font-semibold transition">
            ✍️ Chỉnh Sửa Tiếp
          </button>
          <button onclick="revertProposal(${{proposalId}})" class="px-5 py-2.5 rounded-xl bg-amber-500 hover:bg-amber-400 text-slate-950 text-xs font-bold shadow-lg shadow-amber-500/20 transition active:scale-95">
            ↺ Hoàn Tác Đề Xuất
          </button>
        `;
      }} else {{
        container.innerHTML = `
          <button onclick="closeDrawer()" class="px-4 py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs font-semibold transition">
            ✕ Bỏ qua
          </button>
          <button onclick="applyProposalToEditMode()" class="px-4 py-2.5 rounded-xl bg-sky-600/20 hover:bg-sky-600/30 text-sky-300 border border-sky-500/30 text-xs font-semibold transition">
            ✍️ Áp Dụng & Sửa Thêm
          </button>
          <button onclick="applyCurrentDrawerProposal()" class="px-5 py-2.5 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold shadow-lg shadow-emerald-600/20 transition active:scale-95">
            ⚡ Áp Dụng Ngay
          </button>
        `;
      }}
    }}

    function updateLayoutForDrawer(isOpen) {{
      const article = document.getElementById('reader-article');
      const footer = document.querySelector('footer');
      if (!article) return;
      if (isOpen && window.innerWidth >= 1280) {{
        article.style.marginRight = '610px';
        if (footer) footer.style.marginRight = '610px';
      }} else {{
        article.style.marginRight = '';
        if (footer) footer.style.marginRight = '';
      }}
    }}

    function populateSingleProposalView(proposalId) {{
      const p = PROPOSALS.find(x => x.id === proposalId);
      if (!p) return;

      state.activeDrawerProposalId = proposalId;

      const singleBadge = document.getElementById('tab-single-badge');
      if (singleBadge) singleBadge.innerText = `#${{p.id}}`;

      const subTitle = document.getElementById('drawer-header-subtitle');
      if (subTitle) subTitle.innerText = `Chi tiết soi chiếu đề xuất #${{p.id}} (Khối #${{p.block_idx}})`;

      const metaEl = document.getElementById('drawer-meta');
      if (metaEl) metaEl.innerText = `Dòng tham chiếu: ~${{p.line_approx || p.line || ''}} • Khối #${{p.block_idx}}`;

      const currTextEl = document.getElementById('drawer-current-text');
      if (currTextEl) currTextEl.innerText = p.current_text || p.original_text || '';

      const propTextEl = document.getElementById('drawer-proposed-text');
      if (propTextEl) propTextEl.innerText = p.proposed_text;

      const reasonEl = document.getElementById('drawer-reason');
      if (reasonEl) reasonEl.innerText = p.reason;

      const refEl = document.getElementById('drawer-reference');
      if (refEl) refEl.innerText = p.reference;

      const isExpr = (p.reference || '').toLowerCase().includes('expression-guide') || (p.reference || '').toLowerCase().includes('human-samples');
      const sevMeta = getSeverityMeta(p.severity);
      let badgeHtml = sevMeta
        ? `<span class="inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-xs font-semibold border ${{sevMeta.badgeClass}}">${{sevMeta.label}}</span> `
        : '';
      badgeHtml += isExpr
        ? '<span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-emerald-500/15 text-emerald-400 border border-emerald-500/30">✨ Hướng dẫn diễn đạt</span>'
        : '<span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-sky-500/15 text-sky-400 border border-sky-500/30">📜 5 Trụ Cột / Anti-AI</span>';

      if (state.appliedProposals.has(proposalId)) {{
        badgeHtml += ' <span class="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-semibold bg-emerald-500/20 text-emerald-400 border border-emerald-500/40">✓ Đang áp dụng</span>';
      }}
      const badgeCont = document.getElementById('drawer-badge-container');
      if (badgeCont) badgeCont.innerHTML = badgeHtml;

      renderDrawerActions(proposalId);
    }}

    function openDrawer(proposalId) {{
      state.activeDrawerProposalId = proposalId;
      switchDrawerTab('single');
      const drawer = document.getElementById('critic-drawer');
      if (drawer) {{
        drawer.classList.remove('translate-x-full');
        drawer.classList.add('translate-x-0');
      }}
      state.isDrawerOpen = true;
      updateLayoutForDrawer(true);
    }}

    function closeDrawer() {{
      const drawer = document.getElementById('critic-drawer');
      if (drawer) {{
        drawer.classList.remove('translate-x-0');
        drawer.classList.add('translate-x-full');
      }}
      state.isDrawerOpen = false;
      updateLayoutForDrawer(false);
    }}

    function applyCurrentDrawerProposal() {{
      if (state.activeDrawerProposalId === null) return;
      applyProposal(state.activeDrawerProposalId);
    }}

    function applyProposalToEditMode() {{
      if (state.activeDrawerProposalId === null) return;
      const p = PROPOSALS.find(x => x.id === state.activeDrawerProposalId);
      if (!p) return;

      const blockIdx = p.block_idx;
      applyProposal(p.id);

      const textarea = document.getElementById(`textarea-${{blockIdx}}`);
      if (textarea) {{
        textarea.focus();
        textarea.scrollIntoView({{ behavior: 'smooth', block: 'center' }});
      }}
    }}

    function applyProposal(proposalId, silent = false) {{
      const p = PROPOSALS.find(x => x.id === proposalId);
      if (!p) return;

      const blockIdx = p.block_idx;
      if (blockIdx !== undefined && state.blocks[blockIdx]) {{
        const isHeading = state.blocks[blockIdx].type === 'heading';
        const textarea = document.getElementById(`textarea-${{blockIdx}}`);
        const rawCurrent = textarea ? textarea.value : state.blocks[blockIdx].text;
        const currentBlockText = isHeading ? (rawCurrent || '').replace(/^#+\s*/, '').trim() : rawCurrent;

        // 1. Save pre-proposal text for reliable undo
        if (state.preProposalTexts[proposalId] === undefined) {{
          state.preProposalTexts[proposalId] = currentBlockText;
        }}

        // 2. Compute new proposed text
        let newText = currentBlockText;
        let origSnippet = (p.original_text || p.current_text || '').trim();
        let propText = (p.proposed_text || '').trim();
        if (isHeading) {{
          origSnippet = origSnippet.replace(/^#+\s*/, '').trim();
          propText = propText.replace(/^#+\s*/, '').trim();
        }}
        if (origSnippet && currentBlockText.includes(origSnippet)) {{
          newText = currentBlockText.replace(origSnippet, propText);
        }} else {{
          newText = propText;
        }}

        if (textarea) {{
          textarea.value = newText;
          autoResizeTextarea(textarea);
        }}
        state.blocks[blockIdx].text = isHeading ? ('# ' + newText) : newText;

        // 3. Register modified & applied state
        state.appliedProposals.add(proposalId);
        state.editedIndices.add(blockIdx);

        // 4. Force GREEN BORDER on block
        const blockEl = document.getElementById(`block-${{blockIdx}}`);
        if (blockEl) {{
          blockEl.classList.remove('border-transparent', 'hover:border-slate-700/80', 'hover:bg-slate-850/40', 'border-indigo-500/30', 'bg-indigo-950/10');
          blockEl.classList.add('border-emerald-500/80', 'bg-emerald-950/25', 'hover:border-emerald-400');
        }}

        // 5. Show Badge & Revert Button on Block
        const badgeEl = document.getElementById(`edited-badge-${{blockIdx}}`);
        if (badgeEl) {{
          badgeEl.innerHTML = `✨ Đã áp dụng đề xuất #${{proposalId}}`;
          badgeEl.classList.remove('hidden');
        }}
        const revertBtn = document.getElementById(`btn-revert-${{blockIdx}}`);
        if (revertBtn) {{
          revertBtn.classList.remove('hidden');
        }}

        // 6. Update Proposal Pill UI
        const btnProposal = document.getElementById(`btn-proposal-${{proposalId}}`);
        if (btnProposal) {{
          btnProposal.className = "text-xs px-2.5 py-1 rounded-full bg-emerald-500/30 text-emerald-300 border border-emerald-500/60 font-semibold hover:opacity-80 transition flex items-center gap-1 shadow-sm";
          btnProposal.innerHTML = `<span>✓ Đã áp dụng #${{proposalId}}</span>`;
        }}
        const btnActionProp = document.getElementById(`btn-action-prop-${{proposalId}}`);
        if (btnActionProp) {{
          btnActionProp.className = "text-xs px-2.5 py-1 rounded-lg bg-emerald-700 hover:bg-emerald-600 text-white font-medium transition shadow-sm";
          btnActionProp.innerHTML = `✓ Gợi ý #${{proposalId}}`;
        }}

        if (state.activeDrawerProposalId === proposalId) {{
          renderDrawerActions(proposalId);
        }}

        saveStateToLocal();
        if (!silent) {{
          showToast(`✓ Đã áp dụng đề xuất #${{proposalId}}!`);
        }}
        updateDrawerTabsUI();
      }}
    }}

    function revertProposal(proposalId, silent = false) {{
      const p = PROPOSALS.find(x => x.id === proposalId);
      if (!p) return;

      const blockIdx = p.block_idx;
      if (blockIdx === undefined || !state.blocks[blockIdx]) return;

      const isHeading = state.blocks[blockIdx].type === 'heading';
      const textarea = document.getElementById(`textarea-${{blockIdx}}`);
      const rawCurrent = textarea ? textarea.value : (state.blocks[blockIdx].text || '');
      const currentBlockText = isHeading ? (rawCurrent || '').replace(/^#+\s*/, '').trim() : rawCurrent;

      let origSnippet = (p.original_text || p.current_text || '').trim();
      let propSnippet = (p.proposed_text || '').trim();
      if (isHeading) {{
        origSnippet = origSnippet.replace(/^#+\s*/, '').trim();
        propSnippet = propSnippet.replace(/^#+\s*/, '').trim();
      }}

      let prevText;
      if (state.preProposalTexts[proposalId] !== undefined) {{
        prevText = state.preProposalTexts[proposalId];
      }} else if (propSnippet && currentBlockText.includes(propSnippet)) {{
        // Hoàn tác chính xác đề xuất đã được script áp dụng sẵn vào file .md
        prevText = currentBlockText.replace(propSnippet, origSnippet);
      }} else if (origSnippet) {{
        prevText = origSnippet;
      }} else {{
        prevText = state.originalTexts[blockIdx] || currentBlockText;
      }}
      if (isHeading) {{
        prevText = (prevText || '').replace(/^#+\s*/, '').trim();
      }}

      if (textarea) {{
        textarea.value = prevText;
        autoResizeTextarea(textarea);
      }}
      state.blocks[blockIdx].text = isHeading ? ('# ' + prevText) : prevText;
      delete state.preProposalTexts[proposalId];
      state.appliedProposals.delete(proposalId);

      // Check if block has any remaining edits vs disk or remaining applied proposals
      const orig = (state.originalTexts[blockIdx] || '').trim();
      const curr = (prevText || '').trim();
      const remainingApplied = (state.blocks[blockIdx].proposals || []).filter(pr => state.appliedProposals.has(pr.id));
      const isDiskModified = (curr !== orig);
      const hasOtherApplied = remainingApplied.length > 0;

      const blockEl = document.getElementById(`block-${{blockIdx}}`);
      const badgeEl = document.getElementById(`edited-badge-${{blockIdx}}`);
      const revertBtn = document.getElementById(`btn-revert-${{blockIdx}}`);

      if (isDiskModified) {{
        state.editedIndices.add(blockIdx);
      }} else {{
        state.editedIndices.delete(blockIdx);
      }}

      if (isDiskModified || hasOtherApplied) {{
        if (blockEl) {{
          blockEl.classList.remove('border-transparent', 'hover:border-slate-700/80', 'hover:bg-slate-850/40', 'border-indigo-500/30', 'bg-indigo-950/10');
          if (hasOtherApplied) {{
            blockEl.classList.add('border-emerald-500/80', 'bg-emerald-950/25', 'hover:border-emerald-400');
          }} else {{
            blockEl.classList.remove('border-emerald-500/80', 'bg-emerald-950/25', 'hover:border-emerald-400');
            blockEl.classList.add('border-amber-500/60', 'bg-amber-950/15');
          }}
        }}
        if (badgeEl) {{
          if (hasOtherApplied) {{
            const idsLabel = remainingApplied.map(pr => `#${{pr.id}}`).join(', ');
            badgeEl.innerHTML = `✨ Đã áp dụng đề xuất ${{idsLabel}}`;
          }} else {{
            badgeEl.innerHTML = `↺ Đã hoàn tác #${{proposalId}} (chưa lưu)`;
          }}
          badgeEl.classList.remove('hidden');
        }}
        if (revertBtn) {{
          if (isDiskModified) revertBtn.classList.remove('hidden');
          else revertBtn.classList.add('hidden');
        }}
      }} else {{
        if (blockEl) {{
          blockEl.classList.remove('border-emerald-500/80', 'bg-emerald-950/25', 'hover:border-emerald-400', 'border-amber-500/60', 'bg-amber-950/15');
          const hasProps = (state.blocks[blockIdx].proposals || []).some(pr => !state.appliedProposals.has(pr.id));
          if (hasProps) {{
            blockEl.classList.add('border-indigo-500/30', 'bg-indigo-950/10');
          }} else {{
            blockEl.classList.add('border-transparent', 'hover:border-slate-700/80', 'hover:bg-slate-850/40');
          }}
        }}
        if (badgeEl) badgeEl.classList.add('hidden');
        if (revertBtn) revertBtn.classList.add('hidden');
      }}

      // Restore proposal button styling
      const sevMeta = getSeverityMeta(p.severity);
      const isHuman = (p.reference || '').toLowerCase().includes('expression-guide') || (p.reference || '').toLowerCase().includes('human-samples');
      const badgeStyle = sevMeta ? sevMeta.pillClass : (isHuman ? "bg-emerald-500/20 text-emerald-300 border-emerald-500/30" : "bg-indigo-500/20 text-indigo-300 border-indigo-500/30");
      const iconText = sevMeta ? sevMeta.dot : "💡";
      const btnProposal = document.getElementById(`btn-proposal-${{proposalId}}`);
      if (btnProposal) {{
        btnProposal.className = `text-xs px-2.5 py-1 rounded-full ${{badgeStyle}} border font-semibold hover:opacity-80 transition flex items-center gap-1 shadow-sm`;
        btnProposal.innerHTML = `<span>${{iconText}} Đề xuất #${{proposalId}}</span>`;
      }}
      const btnActionProp = document.getElementById(`btn-action-prop-${{proposalId}}`);
      if (btnActionProp) {{
        btnActionProp.className = `text-xs px-2.5 py-1 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-white font-medium transition shadow-sm`;
        btnActionProp.innerHTML = `💡 Gợi ý #${{proposalId}}`;
      }}

      if (state.activeDrawerProposalId === proposalId) {{
        renderDrawerActions(proposalId);
      }}

      updateFooterStats();
      saveStateToLocal();
      if (!silent) {{
        showToast(`↺ Đã hoàn tác đề xuất #${{proposalId}}!`);
      }}
      updateDrawerTabsUI();
    }}

    function applyAllProposals() {{
      PROPOSALS.forEach(p => {{
        applyProposal(p.id, true);
      }});
      saveStateToLocal();
      renderAllProposalsList();
      showToast(`✓ Đã áp dụng toàn bộ ${{PROPOSALS.length}} đề xuất! (Có thể hoàn tác từng đoạn)`, 'success');
    }}
    function revertBlockToOriginal(blockIdx) {{
      const textarea = document.getElementById(`textarea-${{blockIdx}}`);
      if (!textarea) return;

      const origText = state.originalTexts[blockIdx] || '';
      textarea.value = origText;
      autoResizeTextarea(textarea);

      if (state.blocks[blockIdx]) {{
        state.blocks[blockIdx].text = state.blocks[blockIdx].type === 'heading' ? ('# ' + origText) : origText;
      }}

      // Unapply all proposals for this block
      if (state.blocks[blockIdx] && state.blocks[blockIdx].proposals) {{
        state.blocks[blockIdx].proposals.forEach(p => {{
          state.appliedProposals.delete(p.id);
          delete state.preProposalTexts[p.id];
          const isHuman = (p.reference || '').toLowerCase().includes('human-samples');
          const badgeStyle = isHuman ? "bg-emerald-500/20 text-emerald-300 border-emerald-500/30" : "bg-indigo-500/20 text-indigo-300 border-indigo-500/30";
          const btnProposal = document.getElementById(`btn-proposal-${{p.id}}`);
          if (btnProposal) {{
            btnProposal.className = `text-xs px-2.5 py-1 rounded-full ${{badgeStyle}} border font-semibold hover:opacity-80 transition flex items-center gap-1 shadow-sm`;
            btnProposal.innerHTML = `<span>💡 Đề xuất #${{p.id}}</span>`;
          }}
          const btnActionProp = document.getElementById(`btn-action-prop-${{p.id}}`);
          if (btnActionProp) {{
            btnActionProp.className = `text-xs px-2.5 py-1 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-white font-medium transition shadow-sm`;
            btnActionProp.innerHTML = `💡 Gợi ý #${{p.id}}`;
          }}
        }});
      }}

      state.editedIndices.delete(blockIdx);

      const blockEl = document.getElementById(`block-${{blockIdx}}`);
      if (blockEl) {{
        blockEl.classList.remove('border-emerald-500/80', 'bg-emerald-950/25', 'hover:border-emerald-400');
        const hasProps = state.blocks[blockIdx].proposals && state.blocks[blockIdx].proposals.length > 0;
        if (hasProps) {{
          blockEl.classList.add('border-indigo-500/30', 'bg-indigo-950/10');
        }} else {{
          blockEl.classList.add('border-transparent', 'hover:border-slate-700/80', 'hover:bg-slate-850/40');
        }}
      }}

      const badgeEl = document.getElementById(`edited-badge-${{blockIdx}}`);
      if (badgeEl) badgeEl.classList.add('hidden');
      const revertBtn = document.getElementById(`btn-revert-${{blockIdx}}`);
      if (revertBtn) revertBtn.classList.add('hidden');

      if (state.activeDrawerProposalId !== null) {{
        renderDrawerActions(state.activeDrawerProposalId);
      }}

      updateFooterStats();
      saveStateToLocal();
      showToast('↺ Đã khôi phục đoạn ban đầu!', 'success');
    }}

    function resetToOriginal() {{
      if (!confirm('Bạn có chắc muốn khôi phục toàn bộ về bản gốc ban đầu không?')) return;
      state.blocks = JSON.parse(JSON.stringify(INITIAL_BLOCKS));
      state.editedIndices.clear();
      state.appliedProposals.clear();
      state.preProposalTexts = {{}};
      localStorage.removeItem(CACHE_KEY);

      state.blocks.forEach((b, idx) => {{
        const textarea = document.getElementById(`textarea-${{idx}}`);
        if (textarea) {{
          if (b.type === 'heading') {{
            textarea.value = (b.text || '').replace(/^#+\s*/, '').trim();
          }} else if (b.type !== 'separator') {{
            textarea.value = b.text || '';
          }}
          autoResizeTextarea(textarea);
        }}
        const blockEl = document.getElementById(`block-${{idx}}`);
        if (blockEl) {{
          blockEl.classList.remove('border-emerald-500/80', 'bg-emerald-950/25', 'hover:border-emerald-400');
          const hasProps = b.proposals && b.proposals.length > 0;
          if (hasProps) {{
            blockEl.classList.add('border-indigo-500/30', 'bg-indigo-950/10');
          }} else {{
            blockEl.classList.add('border-transparent', 'hover:border-slate-700/80', 'hover:bg-slate-850/40');
          }}
        }}
        const badgeSpan = document.getElementById(`edited-badge-${{idx}}`);
        if (badgeSpan) badgeSpan.classList.add('hidden');
        const revertBtn = document.getElementById(`btn-revert-${{idx}}`);
        if (revertBtn) revertBtn.classList.add('hidden');
      }});

      PROPOSALS.forEach(p => {{
        const btnProposal = document.getElementById(`btn-proposal-${{p.id}}`);
        if (btnProposal) {{
          const isHuman = (p.reference || '').toLowerCase().includes('human-samples');
          const badgeStyle = isHuman ? "bg-emerald-500/20 text-emerald-300 border-emerald-500/30" : "bg-indigo-500/20 text-indigo-300 border-indigo-500/30";
          btnProposal.className = `text-xs px-2.5 py-1 rounded-full ${{badgeStyle}} border font-semibold hover:opacity-80 transition flex items-center gap-1 shadow-sm`;
          btnProposal.innerHTML = `<span>💡 Đề xuất #${{p.id}}</span>`;
        }}
        const btnActionProp = document.getElementById(`btn-action-prop-${{p.id}}`);
        if (btnActionProp) {{
          btnActionProp.className = `text-xs px-2.5 py-1 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-white font-medium transition shadow-sm`;
          btnActionProp.innerHTML = `💡 Gợi ý #${{p.id}}`;
        }}
      }});

      updateFooterStats();
      showToast('↺ Đã khôi phục về bản dịch gốc!');
    }}

    // Reconstruct full Markdown
    function getFullMarkdown() {{
      const lines = [];
      state.blocks.forEach((b, idx) => {{
        if (b.type === 'separator') {{
          lines.push('* * *');
          return;
        }}
        const textarea = document.getElementById(`textarea-${{idx}}`);
        let text = textarea ? textarea.value.trim() : (b.text || '').trim();
        if (b.type === 'heading') {{
          if (!text.startsWith('#')) {{
            text = '# ' + text;
          }}
        }}
        if (text) {{
          lines.push(text);
        }}
      }});
      return lines.join('\\n\\n') + '\\n';
    }}

    // Chapter Selection & Dynamic Real-Time Scanning
    let isChapterMenuOpen = false;
    let allProjectChapters = [];

    async function toggleChapterMenu(e) {{
      if (e) e.stopPropagation();
      if (isChapterMenuOpen) {{
        closeChapterMenu();
      }} else {{
        await openChapterMenu();
      }}
    }}

    async function openChapterMenu() {{
      const menu = document.getElementById('chapter-menu-dropdown');
      const caret = document.getElementById('chapter-caret');
      if (!menu) return;

      isChapterMenuOpen = true;
      menu.classList.remove('hidden');
      if (caret) caret.classList.add('rotate-180');

      // Luôn quét tải lại danh sách mới nhất từ ổ đĩa khi mở
      await fetchChaptersList();

      const searchInput = document.getElementById('chapter-search-input');
      if (searchInput) {{
        searchInput.value = '';
        setTimeout(() => searchInput.focus(), 50);
      }}
    }}

    function closeChapterMenu() {{
      const menu = document.getElementById('chapter-menu-dropdown');
      const caret = document.getElementById('chapter-caret');
      if (menu) menu.classList.add('hidden');
      if (caret) caret.classList.remove('rotate-180');
      isChapterMenuOpen = false;
    }}

    document.addEventListener('click', (e) => {{
      const container = document.getElementById('chapter-selector-container');
      if (container && !container.contains(e.target)) {{
        closeChapterMenu();
      }}
    }});

    async function fetchChaptersList(showSpin = false) {{
      const listEl = document.getElementById('chapter-items-list');
      const refreshIcon = document.getElementById('chapter-refresh-icon');
      if (refreshIcon && showSpin) refreshIcon.classList.add('animate-spin');

      if (!showSpin && listEl && allProjectChapters.length === 0) {{
        listEl.innerHTML = `
          <div class="py-6 text-center text-xs text-slate-400">
            <span class="animate-spin inline-block mr-1.5">⏳</span> Đang nạp danh sách chương từ dự án...
          </div>`;
      }}

      let success = false;
      const ports = [state.serverPort, 3006, 49200, 49201].filter(Boolean);
      const uniquePorts = Array.from(new Set(ports));

      try {{
        const ctrl = new AbortController();
        const tid = setTimeout(() => ctrl.abort(), 1200);
        const res = await fetch(`${{getApiBaseUrl()}}/api/chapters`, {{ signal: ctrl.signal }});
        clearTimeout(tid);
        if (res.ok) {{
          const data = await res.json();
          if (data.success && data.chapters) {{
            allProjectChapters = data.chapters;
            renderChapterDropdownList(allProjectChapters);
            success = true;
          }}
        }}
      }} catch (e) {{}}

      if (!success) {{
        for (const p of uniquePorts) {{
          try {{
            const ctrl = new AbortController();
            const tid = setTimeout(() => ctrl.abort(), 800);
            const probeRes = await fetch(`http://127.0.0.1:${{p}}/api/chapters`, {{ signal: ctrl.signal }});
            clearTimeout(tid);
            if (probeRes.ok) {{
              const data = await probeRes.json();
              if (data.success && data.chapters) {{
                allProjectChapters = data.chapters;
                state.serverPort = p;
                detectServerPort();
                renderChapterDropdownList(allProjectChapters);
                success = true;
                break;
              }}
            }}
          }} catch (err) {{}}
        }}
      }}

      if (refreshIcon) refreshIcon.classList.remove('animate-spin');

      const countEl = document.getElementById('chapter-count-text');
      if (success) {{
        if (countEl) countEl.innerText = `${{allProjectChapters.length}} chương`;
      }} else {{
        if (listEl) {{
          listEl.innerHTML = `
            <div class="py-6 text-center text-xs text-rose-400">
              ❌ Không thể nạp danh sách chương.<br><span class="text-slate-400 text-[11px]">Server chưa chạy hoặc chưa kết nối.</span>
            </div>`;
        }}
        if (countEl) countEl.innerText = `Lỗi kết nối`;
      }}
    }}

    function renderChapterDropdownList(chapters) {{
      const listEl = document.getElementById('chapter-items-list');
      if (!listEl) return;

      if (!chapters || chapters.length === 0) {{
        listEl.innerHTML = `
          <div class="py-8 text-center text-xs text-slate-400">
            Không tìm thấy chương nào phù hợp trong dự án.
          </div>`;
        return;
      }}

      let html = '';
      chapters.forEach(c => {{
        const isCurrent = (String(c.chapter) === String(CHAPTER));
        const activeClass = isCurrent
          ? "bg-indigo-600/25 border-indigo-500/60 text-indigo-200"
          : "bg-slate-850/60 hover:bg-slate-800 border-transparent hover:border-slate-700 text-slate-300";

        const auditBadge = c.has_audit
          ? `<span class="text-[10px] px-1.5 py-0.5 rounded-full bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 flex items-center gap-0.5 font-medium">💡 Gợi ý BTV</span>`
          : '';

        const currentCheck = isCurrent
          ? `<span class="text-indigo-400 font-bold text-xs flex items-center gap-1">✓ Đang mở</span>`
          : '';

        html += `
          <div onclick="selectChapter('${{escapeHtml(String(c.chapter))}}')" class="group px-3 py-2.5 rounded-xl border ${{activeClass}} cursor-pointer transition flex items-center justify-between gap-2.5">
            <div class="flex-1 min-w-0">
              <div class="flex items-center gap-2">
                <span class="font-bold text-xs ${{isCurrent ? 'text-indigo-300' : 'text-white'}}">Chương ${{escapeHtml(String(c.chapter))}}</span>
                ${{auditBadge}}
              </div>
              <div class="text-[11px] text-slate-400 truncate mt-0.5" title="${{escapeHtml(c.title)}}">
                ${{escapeHtml(c.title)}}
              </div>
            </div>
            <div class="flex items-center gap-1.5 shrink-0">
              ${{currentCheck}}
              <span class="text-xs text-slate-500 group-hover:text-slate-300 transition-transform group-hover:translate-x-0.5">›</span>
            </div>
          </div>`;
      }});

      listEl.innerHTML = html;
    }}

    function filterChapterList(query) {{
      const q = (query || '').trim().toLowerCase();
      if (!q) {{
        renderChapterDropdownList(allProjectChapters);
        return;
      }}
      const filtered = allProjectChapters.filter(c => {{
        const chStr = String(c.chapter).toLowerCase();
        const titleStr = (c.title || '').toLowerCase();
        const fileStr = (c.filename || '').toLowerCase();
        return chStr.includes(q) || titleStr.includes(q) || fileStr.includes(q);
      }});
      renderChapterDropdownList(filtered);
    }}

    async function selectChapter(targetChapter) {{
      if (String(targetChapter) === String(CHAPTER)) {{
        closeChapterMenu();
        return;
      }}

      if (state.editedIndices.size > 0) {{
        const ok = confirm(`⚠️ Bạn có ${{state.editedIndices.size}} đoạn văn chưa lưu ở Chương ${{CHAPTER}}.\\n\\nNếu chuyển chương ngay, các sửa đổi này sẽ bị hủy.\\nBạn có chắc muốn chuyển sang Chương ${{targetChapter}} không?`);
        if (!ok) return;
      }}

      closeChapterMenu();
      showToast(`⏳ Đang tải nội dung Chương ${{targetChapter}}...`, 'info');

      let success = false;
      let contentData = null;
      const ports = [state.serverPort, 3006, 49200, 49201].filter(Boolean);
      const uniquePorts = Array.from(new Set(ports));

      try {{
        const ctrl = new AbortController();
        const tid = setTimeout(() => ctrl.abort(), 1500);
        const url = `${{getApiBaseUrl()}}/api/content?chapter=${{encodeURIComponent(targetChapter)}}`;
        const res = await fetch(url, {{ signal: ctrl.signal }});
        clearTimeout(tid);
        if (res.ok) {{
          const d = await res.json();
          if (d.success && d.blocks) {{
            contentData = d;
            success = true;
          }}
        }}
      }} catch (e) {{}}

      if (!success) {{
        for (const p of uniquePorts) {{
          try {{
            const ctrl = new AbortController();
            const tid = setTimeout(() => ctrl.abort(), 1000);
            const probeRes = await fetch(`http://127.0.0.1:${{p}}/api/content?chapter=${{encodeURIComponent(targetChapter)}}`, {{ signal: ctrl.signal }});
            clearTimeout(tid);
            if (probeRes.ok) {{
              const d = await probeRes.json();
              if (d.success && d.blocks) {{
                contentData = d;
                state.serverPort = p;
                detectServerPort();
                success = true;
                break;
              }}
            }}
          }} catch (err) {{}}
        }}
      }}

      if (success && contentData) {{
        CHAPTER = String(contentData.chapter || targetChapter);
        localStorage.removeItem(getCacheKey());

        state.blocks = contentData.blocks;
        PROPOSALS = contentData.proposals || [];
        state.proposals = PROPOSALS;
        state.editedIndices.clear();
        state.appliedProposals = new Set(PROPOSALS.filter(p => p.is_applied).map(p => p.id));
        state.severityFilter = 'all';
        state.preProposalTexts = {{}};
        state.originalTexts = state.blocks.map(b => (b.type === 'heading' ? (b.text || '').replace(/^#+\s*/, '').trim() : (b.text || '').trim()));

        // Cập nhật giao diện
        const currentChapterDisplay = document.getElementById('current-chapter-display');
        if (currentChapterDisplay) currentChapterDisplay.innerText = `Chương ${{CHAPTER}}`;
        document.title = `Chương ${{CHAPTER}} — Studio Đọc & Biên Tập Trực Quan`;

        const saveText = document.getElementById('save-text');
        if (saveText) saveText.innerText = `Lưu Vào File ${{CHAPTER}}.md`;

        // Tái tạo lại toàn bộ blocks của chương mới trong DOM và đồng bộ trạng thái đề xuất đã áp dụng
        rebuildArticleContainer();
        syncInitialEditedUI();

        state.selectedProposalsForBatch.clear();
        state.expandedAccordionIds.clear();
        state.activeDrawerProposalId = null;

        // Đóng Drawer
        closeDrawer();
        updateDrawerTabsUI();

        updateFooterStats();
        window.scrollTo({{ top: 0, behavior: 'smooth' }});

        try {{
          if (window.history && window.history.pushState) {{
            const u = new URL(window.location);
            u.searchParams.set('chapter', CHAPTER);
            window.history.pushState({{}}, '', u);
          }}
        }} catch (e) {{}}

        showToast(`✓ Đã chuyển sang Chương ${{CHAPTER}} thành công!`, 'success');
      }} else {{
        showToast(`❌ Không thể tải Chương ${{targetChapter}}. Kiểm tra server đang chạy!`, 'error');
      }}
    }}

    function getApiBaseUrl() {{
      if (window.location.protocol.startsWith('http') && window.location.port) {{
        return window.location.origin;
      }}
      return `http://127.0.0.1:${{state.serverPort}}`;
    }}

    async function detectServerPort() {{
      const pill = document.getElementById('server-status-pill');
      const txt = document.getElementById('server-status-text');

      // 1. Try current base url first with short timeout
      try {{
        const ctrl = new AbortController();
        const tid = setTimeout(() => ctrl.abort(), 400);
        const res = await fetch(`${{getApiBaseUrl()}}/api/status`, {{ signal: ctrl.signal }});
        clearTimeout(tid);
        if (res.ok) {{
          const data = await res.json();
          if (data.status === 'online') {{
            const p = state.serverPort || window.location.port || '3006';
            txt.innerText = `Server: Đang kết nối (${{p}})`;
            pill.className = "flex items-center gap-1.5 text-xs px-2.5 py-0.5 rounded-full bg-emerald-500/15 text-emerald-400 border border-emerald-500/30";
            return true;
          }}
        }}
      }} catch (e) {{}}

      // 2. Parallel probe candidate ports on 127.0.0.1
      const ports = [state.serverPort, 3006, 49200, 49201].filter(Boolean);
      const uniquePorts = Array.from(new Set(ports));

      const probePromises = uniquePorts.map(async (port) => {{
        try {{
          const ctrl = new AbortController();
          const tid = setTimeout(() => ctrl.abort(), 400);
          const res = await fetch(`http://127.0.0.1:${{port}}/api/status`, {{ signal: ctrl.signal }});
          clearTimeout(tid);
          if (res.ok) {{
            const data = await res.json();
            if (data.status === 'online') {{
              return port;
            }}
          }}
        }} catch (e) {{}}
        return null;
      }});

      const results = await Promise.all(probePromises);
      const foundPort = results.find(p => p !== null);

      if (foundPort) {{
        state.serverPort = foundPort;
        txt.innerText = `Server: Đang kết nối (Cổng ${{foundPort}})`;
        pill.className = "flex items-center gap-1.5 text-xs px-2.5 py-0.5 rounded-full bg-emerald-500/15 text-emerald-400 border border-emerald-500/30";
        return true;
      }}

      txt.innerText = "Server: Chế độ ngoại tuyến";
      pill.className = "flex items-center gap-1.5 text-xs px-2.5 py-0.5 rounded-full bg-slate-800 text-slate-400 border border-slate-700";
      return false;
    }}

    // Save to Disk via Micro Server
    async function saveAllToMarkdown() {{
      const fullMd = getFullMarkdown();
      const btn = document.getElementById('btn-save-md');
      const saveText = document.getElementById('save-text');
      const saveIcon = document.getElementById('save-icon');

      saveIcon.innerText = "⏳";
      saveText.innerText = "Đang lưu & chạy Linter...";
      btn.disabled = true;

      let saved = false;
      let resultData = null;

      // 1. Try current detected port
      try {{
        const ctrl = new AbortController();
        const tid = setTimeout(() => ctrl.abort(), 15000);
        const apiUrl = `${{getApiBaseUrl()}}/api/save`;
        const res = await fetch(apiUrl, {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json' }},
          body: JSON.stringify({{ chapter: CHAPTER, markdown: fullMd }}),
          signal: ctrl.signal
        }});
        clearTimeout(tid);
        if (res.ok) {{
          resultData = await res.json();
          if (resultData.success) saved = true;
        }}
      }} catch (e) {{}}

      // 2. If primary failed, auto-probe candidate ports
      if (!saved) {{
        const ports = [state.serverPort, 3006, 49200, 49201].filter(Boolean);
        const uniquePorts = Array.from(new Set(ports));
        for (const p of uniquePorts) {{
          try {{
            const ctrl = new AbortController();
            const tid = setTimeout(() => ctrl.abort(), 10000);
            const probeRes = await fetch(`http://127.0.0.1:${{p}}/api/save`, {{
              method: 'POST',
              headers: {{ 'Content-Type': 'application/json' }},
              body: JSON.stringify({{ chapter: CHAPTER, markdown: fullMd }}),
              signal: ctrl.signal
            }});
            clearTimeout(tid);
            if (probeRes.ok) {{
              resultData = await probeRes.json();
              if (resultData.success) {{
                state.serverPort = p;
                detectServerPort();
                saved = true;
                break;
              }}
            }}
          }} catch (err) {{}}
        }}
      }}

      btn.disabled = false;
      saveIcon.innerText = "💾";
      saveText.innerText = `Lưu Vào File ${{CHAPTER}}.md`;

      if (saved) {{
        state.originalTexts = state.blocks.map(b => (b.type === 'heading' ? (b.text || '').replace(/^#+\s*/, '').trim() : (b.text || '').trim()));
        state.editedIndices.clear();
        localStorage.removeItem(getCacheKey());
        updateFooterStats();

        // Preserve green highlight for applied proposals, clear unsaved-edit borders
        state.blocks.forEach((b, idx) => {{
          const blockEl = document.getElementById(`block-${{idx}}`);
          const appliedPropsInBlock = (b.proposals || []).filter(pr => state.appliedProposals.has(pr.id));
          const hasApplied = appliedPropsInBlock.length > 0;
          const hasProps = b.proposals && b.proposals.length > 0;
          if (blockEl) {{
            blockEl.classList.remove('border-emerald-500/80', 'bg-emerald-950/25', 'hover:border-emerald-400', 'border-amber-500/60', 'bg-amber-950/15', 'border-indigo-500/30', 'bg-indigo-950/10', 'border-transparent', 'hover:border-slate-700/80', 'hover:bg-slate-850/40');
            if (hasApplied) {{
              blockEl.classList.add('border-emerald-500/80', 'bg-emerald-950/25', 'hover:border-emerald-400');
            }} else if (hasProps) {{
              blockEl.classList.add('border-indigo-500/30', 'bg-indigo-950/10');
            }} else {{
              blockEl.classList.add('border-transparent', 'hover:border-slate-700/80', 'hover:bg-slate-850/40');
            }}
          }}
          const badgeSpan = document.getElementById(`edited-badge-${{idx}}`);
          if (badgeSpan) {{
            if (hasApplied) {{
              const idsLabel = appliedPropsInBlock.map(pr => `#${{pr.id}}`).join(', ');
              badgeSpan.innerHTML = `✨ Đã áp dụng đề xuất ${{idsLabel}}`;
              badgeSpan.classList.remove('hidden');
            }} else {{
              badgeSpan.classList.add('hidden');
            }}
          }}
          const revertBtn = document.getElementById(`btn-revert-${{idx}}`);
          if (revertBtn) revertBtn.classList.add('hidden');
        }});

        const linter = (resultData && resultData.linter) || {{ errors: 0, output: '' }};
        const warnBtn = document.getElementById('btn-linter-warnings');
        const warnBtnText = document.getElementById('linter-warn-btn-text');
        if (linter.errors === 0) {{
          state.lastLinter = null;
          if (warnBtn) warnBtn.classList.add('hidden');
          closeLinterModal();
          showToast(`✓ Đã lưu trực tiếp vào ${{CHAPTER}}.md trong dự án (Linter: 0 lỗi)!`, 'success');
        }} else {{
          state.lastLinter = linter;
          if (warnBtn) warnBtn.classList.remove('hidden');
          if (warnBtnText) warnBtnText.innerText = `${{linter.errors}} cảnh báo Linter`;
          showToast(`⚠️ Đã lưu vào ${{CHAPTER}}.md nhưng Linter còn ${{linter.errors}} cảnh báo!`, 'warning');
          showLinterModal(linter);
        }}
      }} else {{
        showToast(`❌ Không thể lưu vào file! Server chưa được khởi động.`, 'error');
        alert(`⚠️ KHÔNG THỂ LƯU TRỰC TIẾP VÀO FILE ${{CHAPTER}}.md!\n\nLý do: Micro Local Server chưa chạy hoặc đã bị đóng.\n\nCách khắc phục:\n1. Mở lại server bằng lệnh:\n   python .agents/skills/novel-studio/scripts/serve_editor.py ${{CHAPTER}}\n2. Hoặc truy cập trực tiếp bằng trình duyệt qua địa chỉ:\n   http://localhost:3006`);
      }}
    }}

    async function syncFromDisk(silent = false) {{
      const icon = document.getElementById('sync-icon');
      if (icon) icon.classList.add('animate-spin');

      let success = false;
      let contentData = null;

      // 1. Try active base URL first
      try {{
        const ctrl = new AbortController();
        const tid = setTimeout(() => ctrl.abort(), 800);
        const url = `${{getApiBaseUrl()}}/api/content?chapter=${{encodeURIComponent(CHAPTER)}}`;
        const res = await fetch(url, {{ signal: ctrl.signal }});
        clearTimeout(tid);
        if (res.ok) {{
          contentData = await res.json();
          if (contentData.success && contentData.blocks) success = true;
        }}
      }} catch (e) {{}}

      // 2. If primary failed, probe candidate ports on 127.0.0.1
      if (!success) {{
        const ports = [state.serverPort, 3006, 49200, 49201].filter(Boolean);
        const uniquePorts = Array.from(new Set(ports));
        for (const p of uniquePorts) {{
          try {{
            const ctrl = new AbortController();
            const tid = setTimeout(() => ctrl.abort(), 500);
            const probeRes = await fetch(`http://127.0.0.1:${{p}}/api/content?chapter=${{encodeURIComponent(CHAPTER)}}`, {{ signal: ctrl.signal }});
            clearTimeout(tid);
            if (probeRes.ok) {{
              const d = await probeRes.json();
              if (d.success && d.blocks) {{
                contentData = d;
                state.serverPort = p;
                detectServerPort();
                success = true;
                break;
              }}
            }}
          }} catch (err) {{}}
        }}
      }}

      if (icon) icon.classList.remove('animate-spin');

      if (success && contentData && contentData.blocks) {{
        CHAPTER = String(contentData.chapter || CHAPTER);
        PROPOSALS = contentData.proposals || [];
        state.proposals = PROPOSALS;
        state.blocks = contentData.blocks;
        state.severityFilter = 'all';
        state.selectedProposalsForBatch.clear();
        state.appliedProposals = new Set(PROPOSALS.filter(p => p.is_applied).map(p => p.id));
        state.preProposalTexts = {{}};
        state.editedIndices.clear();
        localStorage.removeItem(getCacheKey());

        renderAllBlocksInDOM();
        syncInitialEditedUI();
        updateDrawerTabsUI();
        updateFooterStats();

        if (!silent) {{
          showToast(`✓ Đã nạp lại ${{state.blocks.length}} đoạn văn mới nhất từ ${{CHAPTER}}.md!`, 'success');
        }}
        return true;
      }} else {{
        // Fallback for Artifact IDE tab (file: or vscode-webview:):
        // Reload page to re-read the auto-regenerated HTML artifact from disk!
        if (!window.location.protocol.startsWith('http')) {{
          if (!silent) {{
            showToast('🔄 Đang nạp lại trang từ file trên đĩa...', 'warning');
          }}
          setTimeout(() => {{
            window.location.reload();
          }}, 300);
          return false;
        }}

        if (!silent) {{
          showToast('❌ Không thể nạp từ file .md! Server chưa chạy.', 'error');
        }}
        return false;
      }}
    }}

    function escapeHtml(str) {{
      const map = {{ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#039;' }};
      return (str || '').replace(/[&<>"']/g, m => map[m]);
    }}

    function renderAllBlocksInDOM() {{
      state.originalTexts = state.blocks.map(b => (b.type === 'heading' ? (b.text || '').replace(/^#+\s*/, '').trim() : (b.text || '').trim()));

      state.blocks.forEach((b, idx) => {{
        const isHeading = b.type === 'heading';
        const isSeparator = b.type === 'separator';
        if (isSeparator) return;

        const cleanText = isHeading ? b.text.replace(/^#+\s*/, '') : b.text;

        const textarea = document.getElementById(`textarea-${{idx}}`);
        if (textarea) {{
          textarea.value = cleanText;
          autoResizeTextarea(textarea);
        }}

        const blockEl = document.getElementById(`block-${{idx}}`);
        if (blockEl) {{
          blockEl.classList.remove('border-emerald-500/80', 'bg-emerald-950/25', 'hover:border-emerald-400');
          const hasProps = b.proposals && b.proposals.length > 0;
          if (hasProps && !state.appliedProposals.has(idx)) {{
            blockEl.classList.add('border-indigo-500/30', 'bg-indigo-950/10');
          }} else {{
            blockEl.classList.add('border-transparent', 'hover:border-slate-700/80', 'hover:bg-slate-850/40');
          }}
        }}
        const badgeSpan = document.getElementById(`edited-badge-${{idx}}`);
        if (badgeSpan) badgeSpan.classList.add('hidden');
        const revertBtn = document.getElementById(`btn-revert-${{idx}}`);
        if (revertBtn) revertBtn.classList.add('hidden');
      }});

      const currentCount = document.querySelectorAll('#reader-article > div').length;
      if (currentCount !== state.blocks.length) {{
        rebuildArticleContainer();
      }}
    }}

    function rebuildArticleContainer() {{
      const article = document.getElementById('reader-article');
      if (!article) return;

      function buildProposalPillsHtml(props) {{
        let badgesHtml = '';
        let actionsHtml = '';
        (props || []).forEach(p => {{
          const sevMeta = getSeverityMeta(p.severity);
          const isHuman = (p.reference || '').toLowerCase().includes('expression-guide') || (p.reference || '').toLowerCase().includes('human-samples');
          const badgeStyle = sevMeta ? sevMeta.pillClass : (isHuman ? "bg-emerald-500/20 text-emerald-300 border-emerald-500/30" : "bg-indigo-500/20 text-indigo-300 border-indigo-500/30");
          const iconText = sevMeta ? sevMeta.dot : "💡";
          badgesHtml += `
            <button id="btn-proposal-${{p.id}}" onclick="openDrawer(${{p.id}})" class="text-xs px-2.5 py-1 rounded-full ${{badgeStyle}} border font-semibold hover:opacity-80 transition flex items-center gap-1 shadow-sm">
              <span>${{iconText}} Đề xuất #${{p.id}}</span>
            </button>`;
          actionsHtml += `
            <button id="btn-action-prop-${{p.id}}" onclick="openDrawer(${{p.id}})" class="text-xs px-2.5 py-1 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-white font-medium transition shadow-sm" title="Mở gợi ý của BTV">
              ${{iconText}} Gợi ý #${{p.id}}
            </button>`;
        }});
        return {{ badgesHtml, actionsHtml }};
      }}

      let html = '';
      state.blocks.forEach(b => {{
        const idx = b.idx;
        const text = b.text || '';
        if (b.type === 'heading') {{
          const cleanTitle = text.replace(/^#+\s*/, '').trim();
          const props = b.proposals || [];
          const hasProp = props.length > 0;
          const highlight = hasProp ? "border-indigo-500/30 bg-indigo-950/10" : "border-transparent hover:border-slate-700/80 hover:bg-slate-850/30";
          const {{ badgesHtml, actionsHtml }} = buildProposalPillsHtml(props);
          html += `
            <div id="block-${{idx}}" data-block-idx="${{idx}}" onclick="focusBlockTextarea(${{idx}}, event)" class="group relative my-6 pt-2 pb-4 border-b border-slate-800 rounded-2xl p-4 transition duration-150 border ${{highlight}} cursor-text">
              <div class="relative">
                <textarea id="textarea-${{idx}}"
                  class="block-text-content w-full bg-transparent border-0 outline-none focus:outline-none focus:ring-0 p-0 text-white font-sans text-2xl md:text-3xl font-bold tracking-tight resize-none overflow-hidden"
                  rows="1"
                  placeholder="Nhập tiêu đề chương..."
                  oninput="handleBlockInput(${{idx}})"
                  onkeydown="handleBlockKeydown(event, ${{idx}})">${{escapeHtml(cleanTitle)}}</textarea>
                <div class="mt-2.5 flex flex-wrap items-center justify-between gap-2">
                  <div class="flex flex-wrap items-center gap-2">
                    <span id="edited-badge-${{idx}}" class="hidden text-xs px-2 py-0.5 rounded-md bg-emerald-500/20 text-emerald-400 border border-emerald-500/30 font-mono">
                      ✏️ Đã sửa tiêu đề
                    </span>
                    ${{badgesHtml}}
                  </div>
                  <div id="action-pill-${{idx}}" class="flex items-center gap-1.5 ml-auto">
                    ${{actionsHtml}}
                    <button id="btn-revert-${{idx}}" onclick="revertBlockToOriginal(${{idx}})" class="hidden text-xs px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-rose-950/60 text-slate-300 hover:text-rose-300 border border-slate-700/80 font-medium transition shadow-sm" title="Khôi phục tiêu đề gốc">
                      ↺ Hoàn tác
                    </button>
                  </div>
                </div>
              </div>
            </div>`;
        }} else if (b.type === 'separator') {{
          html += `
            <div id="block-${{idx}}" data-block-idx="${{idx}}" class="my-8 flex items-center justify-center gap-4 text-slate-600 select-none">
              <span class="h-px w-16 bg-slate-800"></span>
              <span class="text-lg tracking-widest text-slate-500">✦ ✦ ✦</span>
              <span class="h-px w-16 bg-slate-800"></span>
            </div>`;
        }} else {{
          const props = b.proposals || [];
          const hasProp = props.length > 0;
          const highlight = hasProp ? "border-indigo-500/30 bg-indigo-950/10" : "";
          const {{ badgesHtml, actionsHtml }} = buildProposalPillsHtml(props);

          html += `
            <div id="block-${{idx}}" data-block-idx="${{idx}}" onclick="focusBlockTextarea(${{idx}}, event)" class="group relative my-3 p-3.5 rounded-2xl transition duration-150 border border-transparent hover:border-slate-700/80 hover:bg-slate-850/40 cursor-text ${{highlight}}">
              <div class="relative">
                <textarea id="textarea-${{idx}}"
                  class="block-text-content w-full bg-transparent border-0 outline-none focus:outline-none focus:ring-0 p-0 text-slate-200 font-sans text-[16px] leading-relaxed resize-none overflow-hidden whitespace-pre-line"
                  rows="1"
                  placeholder="Nội dung đoạn văn..."
                  oninput="handleBlockInput(${{idx}})"
                  onkeydown="handleBlockKeydown(event, ${{idx}})">${{escapeHtml(text)}}</textarea>
                <div class="mt-2.5 flex flex-wrap items-center justify-between gap-2">
                  <div class="flex flex-wrap items-center gap-2">
                    <span id="edited-badge-${{idx}}" class="hidden text-xs px-2 py-0.5 rounded-md bg-emerald-500/20 text-emerald-400 border border-emerald-500/30 font-mono">
                      ✏️ Đã sửa
                    </span>
                    ${{badgesHtml}}
                  </div>
                  <div id="action-pill-${{idx}}" class="flex items-center gap-1.5 ml-auto">
                    <button id="btn-revert-${{idx}}" onclick="revertBlockToOriginal(${{idx}})" class="hidden text-xs px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-rose-950/60 text-slate-300 hover:text-rose-300 border border-slate-700/80 font-medium transition shadow-sm" title="Khôi phục đoạn này về bản gốc">
                      ↺ Hoàn tác
                    </button>
                    ${{actionsHtml}}
                  </div>
                </div>
              </div>
            </div>`;
        }}
      }});
      article.innerHTML = html;
      setTimeout(autoResizeAllTextareas, 50);
    }}

    function manualDownloadBackup() {{
      const fullMd = getFullMarkdown();
      const blob = new Blob([fullMd], {{ type: 'text/markdown;charset=utf-8' }});
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `${{CHAPTER}}.backup.md`;
      a.click();
      URL.revokeObjectURL(url);
      showToast('📥 Đã tải file bản sao dự phòng về máy!', 'success');
    }}

    async function finishSession() {{
      await saveAllToMarkdown();
      setTimeout(() => {{
        alert(`✅ ĐÃ LƯU HOÀN TẤT CHƯƠNG ${{CHAPTER}}!\n\nNội dung đã được cập nhật trực tiếp vào file ${{CHAPTER}}.md trong thư mục dự án.\n\nBạn có thể quay lại khung Chat và tiếp tục làm việc!`);
      }}, 400);
    }}

    function escapeHtmlLinter(str) {{
      return String(str || '')
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
    }}

    function parseLinterOutput(rawOutput) {{
      const lines = String(rawOutput || '').split(/\\r?\\n/);
      const issues = [];
      let current = null;

      for (const rawLine of lines) {{
        const line = rawLine.trim();
        const mHead = line.match(/^[•\\-*]\\s*Dòng\\s+(\\d+)\\s*:\\s*(.+)$/);
        if (mHead) {{
          if (current) issues.push(current);
          current = {{ lineNum: parseInt(mHead[1], 10), title: mHead[2], snippet: '', suggestion: '' }};
          continue;
        }}
        if (current) {{
          const mSnip = line.match(/^Trích đoạn\\s*:\\s*"(.*)"$/);
          if (mSnip) {{
            current.snippet = mSnip[1];
            continue;
          }}
          const mSug = line.match(/^(?:💡\\s*)?Gợi ý sửa\\s*:\\s*(.+)$/);
          if (mSug) {{
            current.suggestion = mSug[1];
            continue;
          }}
        }}
      }}
      if (current) issues.push(current);
      return issues;
    }}

    function openLastLinterModal() {{
      if (state.lastLinter) showLinterModal(state.lastLinter);
    }}

    function closeLinterModal() {{
      const modal = document.getElementById('linter-modal');
      if (modal) modal.classList.add('hidden');
    }}

    function jumpToLinterIssue(issueIdx) {{
      const item = (state.lastLinterIssues || [])[issueIdx];
      if (!item) return;

      const snippetRaw = String(item.snippet || '').replace(/\\.\\.\\.$/, '').replace(/^\\.\\.\\./, '').trim();
      const titleRaw = String(item.title || '');
      const mTerm = titleRaw.match(/'([^']+)'/);
      const badTerm = mTerm ? mTerm[1] : '';

      const getBlockText = (b, idx) => {{
        const ta = document.getElementById(`textarea-${{idx}}`);
        return ta ? ta.value : (b.text || '');
      }};

      let targetIdx = -1;
      if (snippetRaw.length >= 6) {{
        const probe = snippetRaw.slice(0, Math.min(24, snippetRaw.length));
        targetIdx = state.blocks.findIndex((b, idx) => getBlockText(b, idx).includes(probe));
      }}
      if (targetIdx === -1 && badTerm) {{
        targetIdx = state.blocks.findIndex((b, idx) => getBlockText(b, idx).toLowerCase().includes(badTerm.toLowerCase()));
      }}

      closeLinterModal();
      if (targetIdx !== -1) {{
        const el = document.getElementById(`block-${{targetIdx}}`);
        if (el) {{
          el.scrollIntoView({{ behavior: 'smooth', block: 'center' }});
          el.classList.add('ring-2', 'ring-amber-400');
          setTimeout(() => el.classList.remove('ring-2', 'ring-amber-400'), 2800);
          focusBlockTextarea(targetIdx);
          return;
        }}
      }}
      showToast('Không định vị tự động được đoạn văn, vui lòng kiểm tra số dòng trong file .md.', 'warning');
    }}

    function showLinterModal(linter) {{
      const modal = document.getElementById('linter-modal');
      const titleEl = document.getElementById('linter-modal-title');
      const subEl = document.getElementById('linter-modal-subtitle');
      const bodyEl = document.getElementById('linter-modal-body');
      if (!modal || !bodyEl) return;

      const rawOutput = (linter && linter.output) ? linter.output : 'Không có chi tiết đầu ra từ Linter.';
      const errorCount = (linter && typeof linter.errors === 'number') ? linter.errors : '?';
      if (titleEl) titleEl.innerText = `Linter phát hiện ${{errorCount}} cảnh báo trong ${{CHAPTER}}.md`;
      if (subEl) subEl.innerText = `File ${{CHAPTER}}.md đã được lưu. Hãy sửa các vị trí dưới đây rồi bấm Lưu lại.`;

      const issues = parseLinterOutput(rawOutput);
      state.lastLinterIssues = issues;
      let html = '';
      if (issues.length > 0) {{
        html += issues.map((item, idx) => `
            <div class="p-3.5 rounded-xl bg-slate-800/80 border border-amber-500/30 space-y-2">
              <div class="flex items-start justify-between gap-2">
                <div class="font-semibold text-amber-300">
                  <span class="px-2 py-0.5 rounded bg-amber-500/20 text-amber-200 font-mono text-[11px] mr-1.5">Dòng ${{item.lineNum}}</span>
                  ${{escapeHtmlLinter(item.title)}}
                </div>
                <button onclick="jumpToLinterIssue(${{idx}})" class="shrink-0 px-2.5 py-1 rounded-lg bg-indigo-600/30 hover:bg-indigo-600/50 text-indigo-200 border border-indigo-500/40 text-[11px] font-semibold transition">
                  🔍 Tới đoạn này
                </button>
              </div>
              ${{item.snippet ? `<div class="text-xs text-slate-300 bg-slate-900/80 px-3 py-2 rounded-lg border border-slate-700/70 font-mono break-words">${{escapeHtmlLinter(item.snippet)}}</div>` : ''}}
              ${{item.suggestion ? `<div class="text-xs text-emerald-300">💡 ${{escapeHtmlLinter(item.suggestion)}}</div>` : ''}}
            </div>
          `).join('');
      }} else {{
        html += `<pre class="p-3.5 rounded-xl bg-slate-950 text-amber-200 text-xs font-mono whitespace-pre-wrap border border-slate-800">${{escapeHtmlLinter(rawOutput)}}</pre>`;
      }}

      html += `
        <details class="pt-2">
          <summary class="cursor-pointer text-xs text-slate-400 hover:text-slate-200 select-none">Xem toàn bộ log thô từ Linter</summary>
          <pre class="mt-2 p-3 rounded-xl bg-slate-950 text-slate-300 text-[11px] font-mono whitespace-pre-wrap border border-slate-800 max-h-60 overflow-y-auto">${{escapeHtmlLinter(rawOutput)}}</pre>
        </details>
      `;

      bodyEl.innerHTML = html;
      modal.classList.remove('hidden');
    }}

    function showToast(msg, type = "success") {{
      const toast = document.getElementById('toast');
      const toastMsg = document.getElementById('toast-message');
      const toastIcon = document.getElementById('toast-icon');
      toastMsg.innerText = msg;

      if (type === "warning") {{
        toastIcon.innerText = "⚠️";
        toast.className = "fixed top-6 right-6 z-50 transform transition-all duration-300 opacity-100 translate-y-0 pointer-events-none bg-amber-400 text-slate-950 font-semibold px-4 py-3 rounded-xl shadow-2xl flex items-center gap-2.5 text-sm max-w-md border border-amber-300";
      }} else if (type === "error") {{
        toastIcon.innerText = "✕";
        toast.className = "fixed top-6 right-6 z-50 transform transition-all duration-300 opacity-100 translate-y-0 pointer-events-none bg-rose-500 text-white font-semibold px-4 py-3 rounded-xl shadow-2xl flex items-center gap-2.5 text-sm max-w-md border border-rose-400";
      }} else {{
        toastIcon.innerText = "✓";
        toast.className = "fixed top-6 right-6 z-50 transform transition-all duration-300 opacity-100 translate-y-0 pointer-events-none bg-emerald-500 text-slate-950 font-semibold px-4 py-3 rounded-xl shadow-2xl flex items-center gap-2.5 text-sm max-w-md border border-emerald-400";
      }}

      setTimeout(() => {{
        toast.classList.remove('opacity-100', 'translate-y-0');
        toast.classList.add('opacity-0', 'translate-y-[-10px]');
      }}, 3500);
    }}

    // Check Micro server health on load
    window.addEventListener('DOMContentLoaded', async () => {{
      updateFooterStats();
      syncInitialEditedUI();
      renderAllProposalsList();
      updateDrawerTabsUI();
      setTimeout(autoResizeAllTextareas, 50);
      setTimeout(autoResizeAllTextareas, 300);
      if (document.fonts && document.fonts.ready) {{
        document.fonts.ready.then(autoResizeAllTextareas);
      }}
      window.addEventListener('resize', () => {{
        autoResizeAllTextareas();
        updateLayoutForDrawer(state.isDrawerOpen);
      }});

      await detectServerPort();
      await syncFromDisk(true);

      // Tự động chuyển chương nếu trên URL có tham số ?chapter=X
      try {{
        const urlParams = new URLSearchParams(window.location.search);
        const qChapter = urlParams.get('chapter');
        if (qChapter && String(qChapter) !== String(CHAPTER)) {{
          selectChapter(qChapter);
        }}
      }} catch (e) {{}}

      // Close drawer with Escape key
      window.addEventListener('keydown', (e) => {{
        if (e.key === 'Escape') closeDrawer();
      }});
    }});
  </script>

</body>
</html>
"""

BLOCK_HEADING_TEMPLATE = """
  <div id="block-{idx}" data-block-idx="{idx}" onclick="focusBlockTextarea({idx}, event)" class="group relative my-6 pt-2 pb-4 border-b border-slate-800 rounded-2xl p-4 transition duration-150 border {highlight_classes} cursor-text">
    <div class="relative">
      <textarea id="textarea-{idx}"
        class="block-text-content w-full bg-transparent border-0 outline-none focus:outline-none focus:ring-0 p-0 text-white font-sans text-2xl md:text-3xl font-bold tracking-tight resize-none overflow-hidden"
        rows="1"
        placeholder="Nhập tiêu đề chương..."
        oninput="handleBlockInput({idx})"
        onkeydown="handleBlockKeydown(event, {idx})">{clean_title}</textarea>
      <div class="mt-2.5 flex flex-wrap items-center justify-between gap-2">
        <div class="flex flex-wrap items-center gap-2">
          <span id="edited-badge-{idx}" class="hidden text-xs px-2 py-0.5 rounded-md bg-emerald-500/20 text-emerald-400 border border-emerald-500/30 font-mono">
            ✏️ Đã sửa tiêu đề
          </span>
          {proposals_badges_html}
        </div>
        <div id="action-pill-{idx}" class="flex items-center gap-1.5 ml-auto">
          {proposals_actions_html}
          <button id="btn-revert-{idx}" onclick="revertBlockToOriginal({idx})" class="hidden text-xs px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-rose-950/60 text-slate-300 hover:text-rose-300 border border-slate-700/80 font-medium transition shadow-sm" title="Khôi phục tiêu đề gốc">
            ↺ Hoàn tác
          </button>
        </div>
      </div>
    </div>
  </div>
"""

BLOCK_SEPARATOR_TEMPLATE = """
  <div id="block-{idx}" data-block-idx="{idx}" class="my-8 flex items-center justify-center gap-4 text-slate-600 select-none">
    <span class="h-px w-16 bg-slate-800"></span>
    <span class="text-lg tracking-widest text-slate-500">✦ ✦ ✦</span>
    <span class="h-px w-16 bg-slate-800"></span>
  </div>
"""

BLOCK_PARAGRAPH_TEMPLATE = """
  <div id="block-{idx}" data-block-idx="{idx}" onclick="focusBlockTextarea({idx}, event)" class="group relative my-3 p-3.5 rounded-2xl transition duration-150 border border-transparent hover:border-slate-700/80 hover:bg-slate-850/40 cursor-text {highlight_classes}">
    <div class="relative">
      <textarea id="textarea-{idx}"
        class="block-text-content w-full bg-transparent border-0 outline-none focus:outline-none focus:ring-0 p-0 text-slate-200 font-sans text-[16px] leading-relaxed resize-none overflow-hidden whitespace-pre-line"
        rows="1"
        placeholder="Nội dung đoạn văn..."
        oninput="handleBlockInput({idx})"
        onkeydown="handleBlockKeydown(event, {idx})">{escaped_text}</textarea>

      <!-- Pill Badges & Actions below textarea -->
      <div class="mt-2.5 flex flex-wrap items-center justify-between gap-2">
        <div class="flex flex-wrap items-center gap-2">
          <span id="edited-badge-{idx}" class="hidden text-xs px-2 py-0.5 rounded-md bg-emerald-500/20 text-emerald-400 border border-emerald-500/30 font-mono">
            ✏️ Đã sửa
          </span>
          {proposals_badges_html}
        </div>
        <div id="action-pill-{idx}" class="flex items-center gap-1.5 ml-auto">
          <button id="btn-revert-{idx}" onclick="revertBlockToOriginal({idx})" class="hidden text-xs px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-rose-950/60 text-slate-300 hover:text-rose-300 border border-slate-700/80 font-medium transition shadow-sm" title="Khôi phục đoạn này về bản gốc">
            ↺ Hoàn tác
          </button>
          {proposals_actions_html}
        </div>
      </div>
    </div>
  </div>
"""


def parse_markdown_blocks(md_content):
    md_clean = md_content.replace('\r\n', '\n').replace('\r', '\n')
    raw_blocks = [b.strip() for b in re.split(r'\n\s*\n', md_clean) if b.strip()]
    blocks = []
    current_line = 1

    for idx, raw in enumerate(raw_blocks):
        lines_count = len(raw.splitlines())
        start_line = current_line
        end_line = current_line + lines_count - 1
        current_line = end_line + 2  # account for blank line

        if raw.startswith("# "):
            b_type = "heading"
        elif raw == "* * *":
            b_type = "separator"
        else:
            b_type = "paragraph"

        blocks.append({
            "idx": idx,
            "type": b_type,
            "text": raw,
            "start_line": start_line,
            "end_line": end_line,
            "proposals": []
        })

    return blocks


def match_proposals_to_blocks(blocks, proposals):
    mapped_proposals = []

    for p in proposals:
        p_id = p.get("id", 1)
        curr = (p.get("original_text") or p.get("current_text") or "").strip()
        prop = (p.get("proposed_text") or "").strip()
        line_approx = p.get("line_approx") or p.get("line") or 0

        matched_idx = None

        # 1. Exact match / containment (hỗ trợ cả paragraph và heading)
        curr_clean = re.sub(r'^#+\s*', '', curr).strip()
        prop_clean = re.sub(r'^#+\s*', '', prop).strip()
        for b in blocks:
            if b["type"] not in ("paragraph", "heading"):
                continue
            b_text = b["text"].strip()
            b_clean = re.sub(r'^#+\s*', '', b_text).strip() if b["type"] == "heading" else b_text
            if curr and (curr in b_text or (curr_clean and curr_clean in b_clean)):
                matched_idx = b["idx"]
                break
            if prop and (prop in b_text or (prop_clean and prop_clean in b_clean)):
                matched_idx = b["idx"]
                break

        # 1b. Đoạn văn nằm trọn trong bản gốc đề xuất (chỉ áp dụng khi độ dài đủ lớn >= 15 ký tự)
        if matched_idx is None and curr:
            for b in blocks:
                if b["type"] not in ("paragraph", "heading"):
                    continue
                b_text = b["text"].strip()
                b_clean = re.sub(r'^#+\s*', '', b_text).strip() if b["type"] == "heading" else b_text
                if (len(b_text) >= 15 and b_text in curr) or (len(b_clean) >= 15 and b_clean in curr_clean):
                    matched_idx = b["idx"]
                    break

        # 2. Sentence snippet match (min 15 chars)
        if matched_idx is None and curr:
            sentences = [s.strip() for s in curr.replace('\n', '. ').split('.') if len(s.strip()) >= 15]
            for b in blocks:
                if b["type"] not in ("paragraph", "heading"):
                    continue
                for s in sentences:
                    if s in b["text"]:
                        matched_idx = b["idx"]
                        break
                if matched_idx is not None:
                    break

        # 3. Line proximity fallback (chỉ khi có line hợp lệ > 0)
        if matched_idx is None and line_approx > 0:
            best_dist = float('inf')
            for b in blocks:
                if b["type"] not in ("paragraph", "heading"):
                    continue
                mid_line = (b["start_line"] + b["end_line"]) / 2
                dist = abs(mid_line - line_approx)
                if dist < best_dist:
                    best_dist = dist
                    matched_idx = b["idx"]

        # Chuẩn hóa p_copy để tương thích cả frontend lẫn backend
        p_copy = dict(p)
        p_copy["current_text"] = curr
        p_copy["original_text"] = curr
        p_copy["line_approx"] = line_approx
        p_copy["line"] = line_approx

        is_applied = False
        if matched_idx is not None:
            b = blocks[matched_idx]
            b_text = b["text"].strip()
            b_clean = re.sub(r'^#+\s*', '', b_text).strip() if b["type"] == "heading" else b_text
            if prop and prop != curr:
                if prop in b_text or (prop_clean and prop_clean in b_clean):
                    is_applied = True
            p_copy["is_applied"] = is_applied
            b["proposals"].append(p_copy)
            p_copy["block_idx"] = matched_idx
            mapped_proposals.append(p_copy)
        else:
            p_copy["is_applied"] = False
            mapped_proposals.append(p_copy)

    return mapped_proposals


def apply_audit_proposals_to_markdown(md_path: Path, audit_json_path: Path, force: bool = False) -> dict:
    """
    Áp dụng trực tiếp toàn bộ đề xuất hợp lệ (Phương án A) từ audit.json vào file Markdown.
    - Idempotent: nếu audit.json đã có dấu vết 'auto_applied_ids' và không bật force -> bỏ qua để không ghi đè công sửa/hoàn tác của người dùng.
    - Bỏ qua các đề xuất xóa trắng đoạn (proposed_text == "") hoặc không khớp chuỗi an toàn.
    - Nếu lỗi ghi file -> trả về error và không làm gián đoạn luồng fallback render HTML.
    """
    result = {
        "applied": 0,
        "skipped": 0,
        "already_applied": False,
        "applied_ids": [],
        "skipped_ids": [],
        "error": None,
    }
    if not md_path.exists() or not audit_json_path.exists():
        result["error"] = "Thiếu file Markdown hoặc file audit JSON."
        return result

    try:
        audit_data = json.loads(audit_json_path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        result["error"] = f"Không đọc được file audit: {exc}"
        return result

    proposals = audit_data.get("proposals", [])
    if not isinstance(proposals, list) or not proposals:
        return result

    if "auto_applied_ids" in audit_data and not force:
        result["already_applied"] = True
        result["applied_ids"] = list(audit_data.get("auto_applied_ids") or [])
        return result

    try:
        md_content = md_path.read_text(encoding="utf-8")
    except Exception as exc:
        result["error"] = f"Không đọc được file Markdown: {exc}"
        return result

    blocks = parse_markdown_blocks(md_content)
    mapped_proposals = match_proposals_to_blocks(blocks, proposals)

    changed = False
    for p in mapped_proposals:
        p_id = p.get("id")
        block_idx = p.get("block_idx")
        curr = (p.get("current_text") or p.get("original_text") or "").strip()
        prop = (p.get("proposed_text") or "").strip()

        # Bỏ qua đề xuất xóa trắng đoạn hoặc thiếu dữ liệu khớp
        if block_idx is None or not curr or not prop or curr == prop:
            result["skipped"] += 1
            if p_id is not None:
                result["skipped_ids"].append(p_id)
            continue

        block = blocks[block_idx]
        if block["type"] not in ("paragraph", "heading"):
            result["skipped"] += 1
            if p_id is not None:
                result["skipped_ids"].append(p_id)
            continue

        is_heading = block["type"] == "heading"
        raw_text = block["text"]
        work_text = re.sub(r'^#+\s*', '', raw_text).strip() if is_heading else raw_text
        curr_cmp = re.sub(r'^#+\s*', '', curr).strip() if is_heading else curr
        prop_cmp = re.sub(r'^#+\s*', '', prop).strip() if is_heading else prop

        if curr_cmp in work_text:
            new_text = work_text.replace(curr_cmp, prop_cmp, 1)
            block["text"] = f"# {new_text}" if is_heading else new_text
            changed = True
            result["applied"] += 1
            if p_id is not None:
                result["applied_ids"].append(p_id)
        elif prop_cmp in work_text:
            # Đã được áp dụng sẵn trong file .md
            if p_id is not None:
                result["applied_ids"].append(p_id)
        else:
            result["skipped"] += 1
            if p_id is not None:
                result["skipped_ids"].append(p_id)

    if changed:
        normalized_md = "\n\n".join(b["text"].strip() for b in blocks if b["text"].strip()) + "\n"
        try:
            md_path.write_text(normalized_md, encoding="utf-8")
        except Exception as exc:
            result["error"] = f"Không thể ghi vào {md_path.name} (fallback sang HTML): {exc}"
            result["applied"] = 0
            result["applied_ids"] = []
            return result

    # Lưu dấu vết đã tự động áp dụng vào audit.json để tránh ghi đè lại nếu người dùng hoàn tác sau này
    try:
        audit_data["auto_applied_ids"] = result["applied_ids"]
        audit_json_path.write_text(json.dumps(audit_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    except Exception:
        pass

    return result


SEVERITY_PILL_META = {
    "high": ("🔴", "bg-rose-500/20 text-rose-300 border-rose-500/40"),
    "medium": ("🟠", "bg-amber-500/20 text-amber-300 border-amber-500/40"),
    "low": ("🔵", "bg-sky-500/20 text-sky-300 border-sky-500/40"),
}


def build_proposal_pills_html(proposals):
    """Tạo HTML cho badge và nút action của các đề xuất gắn vào block."""
    badges = []
    actions = []
    for p in proposals:
        p_id = p.get("id", 1)
        sev_info = SEVERITY_PILL_META.get(p.get("severity"))
        is_human = any(k in p.get("reference", "").lower() for k in ("expression-guide", "human-samples"))
        if sev_info:
            icon_text, badge_style = sev_info
        else:
            icon_text = "💡"
            badge_style = "bg-emerald-500/20 text-emerald-300 border-emerald-500/30" if is_human else "bg-indigo-500/20 text-indigo-300 border-indigo-500/30"
        badges.append(f"""
          <button id="btn-proposal-{p_id}" onclick="openDrawer({p_id})" class="text-xs px-2.5 py-1 rounded-full {badge_style} border font-semibold hover:opacity-80 transition flex items-center gap-1 shadow-sm">
            <span>{icon_text} Đề xuất #{p_id}</span>
          </button>
        """)
        actions.append(f"""
          <button id="btn-action-prop-{p_id}" onclick="openDrawer({p_id})" class="text-xs px-2.5 py-1 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-white font-medium transition shadow-sm" title="Mở gợi ý của BTV">
            {icon_text} Gợi ý #{p_id}
          </button>
        """)
    return "".join(badges), "".join(actions)


def render_html_page(chapter_num, md_path: Path, audit_json_path: Path, output_html_path: Path, server_port: int = 3006):
    md_content = md_path.read_text(encoding="utf-8")
    audit_data = json.loads(audit_json_path.read_text(encoding="utf-8-sig")) if audit_json_path.exists() else {}
    proposals = audit_data.get("proposals", [])

    blocks = parse_markdown_blocks(md_content)
    mapped_proposals = match_proposals_to_blocks(blocks, proposals)

    rendered_blocks_html = []
    for b in blocks:
        idx = b["idx"]
        b_type = b["type"]
        text = b["text"]

        if b_type == "heading":
            clean_title = text.replace("#", "").strip()
            has_prop = len(b["proposals"]) > 0
            highlight = "border-indigo-500/30 bg-indigo-950/10" if has_prop else "border-transparent hover:border-slate-700/80 hover:bg-slate-850/30"
            badges_html, actions_html = build_proposal_pills_html(b["proposals"])
            rendered_blocks_html.append(BLOCK_HEADING_TEMPLATE.format(
                idx=idx,
                clean_title=html.escape(clean_title),
                highlight_classes=highlight,
                proposals_badges_html=badges_html,
                proposals_actions_html=actions_html,
            ))
        elif b_type == "separator":
            rendered_blocks_html.append(BLOCK_SEPARATOR_TEMPLATE.format(idx=idx))
        else:
            has_prop = len(b["proposals"]) > 0
            highlight = "border-indigo-500/30 bg-indigo-950/10" if has_prop else ""
            badges_html, actions_html = build_proposal_pills_html(b["proposals"])

            rendered_blocks_html.append(BLOCK_PARAGRAPH_TEMPLATE.format(
                idx=idx,
                escaped_text=html.escape(text),
                highlight_classes=highlight,
                proposals_badges_html=badges_html,
                proposals_actions_html=actions_html
            ))

    rendered_html = HTML_PAGE_TEMPLATE.format(
        chapter=chapter_num,
        total_proposals=len(proposals),
        server_port=server_port,
        blocks_html="\n".join(rendered_blocks_html),
        blocks_json=json.dumps(blocks, ensure_ascii=False),
        proposals_json=json.dumps(mapped_proposals, ensure_ascii=False)
    )

    output_html_path.write_text(rendered_html, encoding="utf-8")
    print(f"✅ Đã tạo thành công Interactive Light Novel Studio tại: {output_html_path}")


def main():
    args = [a for a in sys.argv[1:] if a not in ("--apply-audit", "--force-apply-audit")]
    apply_audit = "--apply-audit" in sys.argv[1:] or "--force-apply-audit" in sys.argv[1:]
    force_apply = "--force-apply-audit" in sys.argv[1:]

    if len(args) < 4:
        print("Sử dụng: python generate_reader_editor.py <chapter> <markdown_file> <audit_json> <output_html> [server_port] [--apply-audit]")
        sys.exit(1)

    chapter = args[0]
    md_file = Path(args[1]).resolve()
    audit_file = Path(args[2]).resolve()
    out_html = Path(args[3]).resolve()
    server_port = int(args[4]) if len(args) >= 5 else 3006

    if not audit_file.exists():
        fallback_audit = md_file.parent / ".agents" / "resources" / audit_file.name
        if fallback_audit.exists():
            audit_file = fallback_audit

    if not md_file.exists():
        print(f"[ERROR] Không tìm thấy file markdown: {md_file}")
        sys.exit(1)

    if apply_audit and audit_file.exists():
        res = apply_audit_proposals_to_markdown(md_file, audit_file, force=force_apply)
        if res.get("error"):
            print(f"⚠️ Tự động áp dụng audit thất bại ({res['error']}). Tiếp tục render HTML theo hành vi mặc định.")
        elif res.get("already_applied"):
            print(f"ℹ️ Audit Chương {chapter} đã được áp dụng tự động trước đó ({len(res['applied_ids'])} đề xuất), giữ nguyên file hiện tại.")
        else:
            print(f"✅ Đã áp dụng trực tiếp {res['applied']} đề xuất audit vào {md_file.name} (bỏ qua: {res['skipped']}).")

    render_html_page(chapter, md_file, audit_file, out_html, server_port=server_port)


if __name__ == '__main__':
    main()
