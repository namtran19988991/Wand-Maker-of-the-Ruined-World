#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Micro Local Server for Light Novel Reader & Studio.
Cung cấp API lưu trực tiếp file Markdown và tự động chạy Linter kiểm tra.
Chỉ sử dụng thư viện chuẩn của Python (không cần pip install).
"""

import sys
import os

# Ngăn chặn tạo bytecode cache (.pyc và __pycache__)
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

import re
import json
import errno
import argparse
import subprocess
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import threading
from urllib.error import URLError
from urllib.request import Request, urlopen
import time

def get_workspace_root() -> Path:
    """
    Tự động tìm thư mục gốc của dự án dựa trên thư mục chứa .agents hoặc .git.
    Tuyệt đối không dùng đường dẫn cố định để bảo đảm tính di động giữa các dự án.
    """
    curr = Path(__file__).resolve()
    for p in [curr] + list(curr.parents):
        if (p / ".agents").is_dir() or (p / ".git").is_dir():
            return p
    return curr.parents[4]

WORKSPACE_ROOT = get_workspace_root()

def get_audit_file(workspace_root: Path, chapter: str) -> Path:
    """
    Tìm file audit.json ưu tiên tại thư mục .agents/resources/,
    nếu không có thì kiểm tra tại thư mục gốc để tương thích ngược.
    """
    res_path = workspace_root / ".agents" / "resources" / f"{chapter}.audit.json"
    if res_path.exists():
        return res_path
    root_path = workspace_root / f"{chapter}.audit.json"
    if root_path.exists():
        return root_path
    return res_path

def scan_project_chapters(workspace_root: Path):
    """
    Quét động danh sách tất cả các chương hiện có trong thư mục gốc dự án.
    Tự động nhận diện các file: [số].md, chuong_[số].md, chapter_[số].md
    hoặc file .md có tiêu đề '# Chương [số]'.
    Luôn được gọi mới theo thời gian thực mỗi khi giao diện yêu cầu danh sách.
    """
    chapters = []
    num_re = re.compile(r'^(\d+)$', re.IGNORECASE)
    prefix_re = re.compile(r'^(?:ch|chap|chapter|chuong)[-_ ]*(\d+)$', re.IGNORECASE)

    try:
        for item in workspace_root.iterdir():
            if not item.is_file() or not item.name.lower().endswith('.md'):
                continue
            stem = item.stem.lower()
            if stem in ['readme', 'characters', 'glossary', 'relationships', 'checklist', 'summary', 'template']:
                continue

            chapter_id = None
            sort_key = 999999

            m_num = num_re.match(item.stem)
            m_prefix = prefix_re.match(item.stem)

            if m_num:
                chapter_id = m_num.group(1)
                sort_key = int(chapter_id)
            elif m_prefix:
                chapter_id = m_prefix.group(1)
                sort_key = int(chapter_id)
            else:
                try:
                    with open(item, 'r', encoding='utf-8') as f:
                        for _ in range(5):
                            line = f.readline()
                            if not line:
                                break
                            line = line.strip()
                            title_m = re.match(r'^#\s*(?:Chương|Chapter)\s*(\d+)', line, re.IGNORECASE)
                            if title_m:
                                chapter_id = title_m.group(1)
                                sort_key = int(chapter_id)
                                break
                except Exception:
                    pass

            if chapter_id is not None:
                title = ""
                try:
                    with open(item, 'r', encoding='utf-8') as f:
                        for line in f:
                            line = line.strip()
                            if line.startswith('#'):
                                title = line.lstrip('#').strip()
                                break
                except Exception:
                    pass

                if not title:
                    title = f"Chương {chapter_id}"

                audit_file = get_audit_file(workspace_root, str(chapter_id))
                has_audit = audit_file.exists()

                chapters.append({
                    "chapter": str(chapter_id),
                    "filename": item.name,
                    "title": title,
                    "has_audit": has_audit,
                    "sort_key": sort_key,
                    "mtime": item.stat().st_mtime
                })
    except Exception as e:
        sys.stderr.write(f"Lỗi scan_project_chapters: {e}\n")

    chapters.sort(key=lambda x: x["sort_key"])
    for c in chapters:
        del c["sort_key"]

    return chapters

def stop_server(port: int = 3006, force: bool = False) -> bool:
    """
    Dừng Studio ở cổng đã chọn.
    Nếu force=True hoặc không thể xác nhận dịch vụ/workspace (hoặc người dùng yêu cầu giải phóng cổng),
    tiến hành cưỡng chế đóng các tiến trình đang chiếm cổng để giải phóng.
    """
    base_url = f"http://127.0.0.1:{port}"
    stopped_cleanly = False
    try:
        with urlopen(f"{base_url}/api/status", timeout=2) as response:
            status = json.load(response)
        
        # Kiểm tra xem có đúng là novel-studio và cùng workspace (so sánh đường dẫn sau khi resolve)
        is_same_ws = False
        if isinstance(status, dict) and status.get("service") == "novel-studio":
            ws_str = status.get("workspace", "")
            try:
                is_same_ws = Path(ws_str).resolve() == WORKSPACE_ROOT.resolve()
            except Exception:
                is_same_ws = (ws_str.lower() == str(WORKSPACE_ROOT).lower())

        if is_same_ws or force:
            request = Request(f"{base_url}/api/shutdown", data=b"", method="POST")
            with urlopen(request, timeout=2) as response:
                response.read()
            print(f"Đã gửi yêu cầu dừng Studio ở cổng {port}.")
            stopped_cleanly = True
            time.sleep(0.5)
        else:
            print(f"Dịch vụ ở cổng {port} không thuộc workspace hiện tại. Tiến hành giải phóng cổng...", file=sys.stderr)
    except Exception as error:
        pass

    if not stopped_cleanly:
        # Giải phóng cổng dứt điểm bằng taskkill / fuser
        current_pid = os.getpid()
        killed = set()
        if sys.platform == 'win32':
            try:
                res = subprocess.run(['netstat', '-ano'], capture_output=True, text=True)
                for line in res.stdout.splitlines():
                    if f':{port}' in line and 'LISTENING' in line:
                        parts = line.strip().split()
                        if parts:
                            try:
                                pid = int(parts[-1])
                                if pid > 0 and pid != current_pid:
                                    subprocess.run(['taskkill', '/F', '/PID', str(pid)], capture_output=True)
                                    killed.add(pid)
                            except ValueError:
                                pass
            except Exception:
                pass
        else:
            try:
                subprocess.run(['fuser', '-k', f'{port}/tcp'], capture_output=True)
                killed.add("fuser")
            except Exception:
                pass

        if killed:
            print(f"✅ Đã cưỡng chế giải phóng cổng {port} (đã dừng các tiến trình: {list(killed)}).")
            return True
        elif stopped_cleanly:
            return True
        else:
            print(f"Cổng {port} không có tiến trình nào đang chiếm hoặc đã được giải phóng.")
            return True
    return True


class EditorRequestHandler(BaseHTTPRequestHandler):
    chapter_num = None
    html_file_path = None
    md_file_path = None

    def log_message(self, format, *args):
        # Concise logging to console
        sys.stderr.write(f"[{time.strftime('%H:%M:%S')}] {args[0]} - {args[1]}\n")

    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Access-Control-Request-Private-Network')
        self.send_header('Access-Control-Allow-Private-Network', 'true')
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        parsed_url = urlparse(self.path)
        parsed_path = parsed_url.path
        query_params = parse_qs(parsed_url.query)

        if parsed_path in ['/', '/index.html']:
            req_ch = query_params.get('chapter', [None])[0]
            if req_ch:
                EditorRequestHandler.chapter_num = str(req_ch)
                EditorRequestHandler.md_file_path = WORKSPACE_ROOT / f"{req_ch}.md"

            if self.html_file_path and self.html_file_path.exists():
                content = self.html_file_path.read_bytes()
                self.send_response(200)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.send_header('Content-Length', str(len(content)))
                self.end_headers()
                self.wfile.write(content)
            else:
                self.send_response(404)
                self.send_header('Content-Type', 'text/plain; charset=utf-8')
                self.end_headers()
                self.wfile.write(b"HTML artifact file not found.")

        elif parsed_path == '/api/status':
            status_data = {
                "service": "novel-studio",
                "workspace": str(WORKSPACE_ROOT),
                "status": "online",
                "chapter": str(self.chapter_num),
                "md_file": str(self.md_file_path),
                "md_exists": self.md_file_path.exists() if self.md_file_path else False
            }
            body = json.dumps(status_data, ensure_ascii=False).encode('utf-8')
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        elif parsed_path == '/api/chapters':
            try:
                # Quét lại danh sách chương trực tiếp từ ổ đĩa mỗi khi được gọi để luôn mới nhất
                chapters_list = scan_project_chapters(WORKSPACE_ROOT)
                res_data = {
                    "success": True,
                    "current_chapter": str(self.chapter_num),
                    "chapters": chapters_list
                }
                status_code = 200
            except Exception as e:
                res_data = {"success": False, "message": str(e), "chapters": []}
                status_code = 500

            body = json.dumps(res_data, ensure_ascii=False).encode('utf-8')
            self.send_response(status_code)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        elif parsed_path == '/api/content':
            try:
                SCRIPTS_DIR = Path(__file__).resolve().parent
                if str(SCRIPTS_DIR) not in sys.path:
                    sys.path.insert(0, str(SCRIPTS_DIR))
                from generate_reader_editor import parse_markdown_blocks, match_proposals_to_blocks

                req_ch = query_params.get('chapter', [None])[0]
                active_ch = str(req_ch) if req_ch else str(self.chapter_num)
                target_md = WORKSPACE_ROOT / f"{active_ch}.md"

                if not target_md.exists():
                    for ch_info in scan_project_chapters(WORKSPACE_ROOT):
                        if str(ch_info["chapter"]) == active_ch:
                            target_md = WORKSPACE_ROOT / ch_info["filename"]
                            break

                EditorRequestHandler.chapter_num = active_ch
                EditorRequestHandler.md_file_path = target_md

                md_text = target_md.read_text(encoding='utf-8') if target_md.exists() else ''
                audit_file = get_audit_file(WORKSPACE_ROOT, active_ch)
                proposals = []
                if audit_file.exists():
                    try:
                        audit_data = json.loads(audit_file.read_text(encoding='utf-8-sig'))
                        proposals = audit_data.get("proposals", [])
                    except Exception:
                        pass

                blocks = parse_markdown_blocks(md_text)
                mapped_proposals = match_proposals_to_blocks(blocks, proposals)

                res_data = {
                    "success": True,
                    "chapter": active_ch,
                    "markdown": md_text,
                    "blocks": blocks,
                    "proposals": mapped_proposals
                }
                status_code = 200
            except Exception as e:
                res_data = {"success": False, "message": str(e)}
                status_code = 500

            body = json.dumps(res_data, ensure_ascii=False).encode('utf-8')
            self.send_response(status_code)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        parsed_path = self.path.split('?')[0]

        if parsed_path == '/api/save':
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length)

            try:
                payload = json.loads(post_data.decode('utf-8'))
                markdown_content = payload.get('markdown', '')
                save_chapter = str(payload.get('chapter') or self.chapter_num)
                target_md = WORKSPACE_ROOT / f"{save_chapter}.md"

                EditorRequestHandler.chapter_num = save_chapter
                EditorRequestHandler.md_file_path = target_md

                if isinstance(markdown_content, dict):
                    markdown_content = markdown_content.get('value', '') or markdown_content.get('text', '') or str(markdown_content)
                elif not isinstance(markdown_content, str):
                    markdown_content = str(markdown_content)

                if not markdown_content.strip():
                    raise ValueError("Nội dung markdown trống!")

                # Chuẩn hóa khoảng cách dòng: Mỗi đoạn cách nhau đúng 1 dòng trống (\n\n)
                clean_text = markdown_content.replace('\r\n', '\n').replace('\r', '\n')
                paragraphs = [p.strip() for p in re.split(r'\n\s*\n', clean_text) if p.strip()]
                normalized_md = '\n\n'.join(paragraphs) + '\n'

                # Ghi nội dung mới đã chuẩn hóa vào file .md
                target_md.write_text(normalized_md, encoding='utf-8')

                # Tự động cập nhật lại file HTML Artifact trên ổ đĩa ngay lập tức
                try:
                    SCRIPTS_DIR = Path(__file__).resolve().parent
                    if str(SCRIPTS_DIR) not in sys.path:
                        sys.path.insert(0, str(SCRIPTS_DIR))
                    from generate_reader_editor import render_html_page
                    audit_file = get_audit_file(WORKSPACE_ROOT, save_chapter)
                    if self.html_file_path:
                        render_html_page(save_chapter, target_md, audit_file, self.html_file_path, server_port=self.server.server_address[1])
                except Exception as e:
                    sys.stderr.write(f"Lỗi tái tạo HTML: {e}\n")

                # Chạy linter tự động
                linter_script = WORKSPACE_ROOT / ".agents" / "skills" / "novel-translator" / "scripts" / "linter.py"
                linter_result = {"errors": -1, "output": "Không tìm thấy linter."}

                if linter_script.exists():
                    try:
                        res = subprocess.run(
                            [sys.executable, str(linter_script), str(target_md)],
                            capture_output=True,
                            text=True,
                            encoding='utf-8',
                            cwd=str(WORKSPACE_ROOT)
                        )
                        output_str = res.stdout + ("\n" + res.stderr if res.stderr else "")
                        error_count = res.returncode
                        linter_result = {
                            "errors": error_count,
                            "output": output_str.strip()
                        }
                    except Exception as e:
                        linter_result = {"errors": -1, "output": f"Lỗi chạy linter: {e}"}

                response_data = {
                    "success": True,
                    "message": f"Đã lưu thành công vào {target_md.name}!",
                    "chapter": save_chapter,
                    "linter": linter_result
                }
                status_code = 200

            except Exception as e:
                response_data = {
                    "success": False,
                    "message": f"Lỗi lưu file: {str(e)}"
                }
                status_code = 500

            body = json.dumps(response_data, ensure_ascii=False).encode('utf-8')
            self.send_response(status_code)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        elif parsed_path == '/api/apply-audit':
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length) if content_length > 0 else b'{}'
            try:
                payload = json.loads(post_data.decode('utf-8')) if post_data.strip() else {}
                target_ch = str(payload.get('chapter') or self.chapter_num)
                force = bool(payload.get('force', False))
                target_md = WORKSPACE_ROOT / f"{target_ch}.md"
                if not target_md.exists():
                    for ch_info in scan_project_chapters(WORKSPACE_ROOT):
                        if str(ch_info["chapter"]) == target_ch:
                            target_md = WORKSPACE_ROOT / ch_info["filename"]
                            break

                audit_file = get_audit_file(WORKSPACE_ROOT, target_ch)
                SCRIPTS_DIR = Path(__file__).resolve().parent
                if str(SCRIPTS_DIR) not in sys.path:
                    sys.path.insert(0, str(SCRIPTS_DIR))
                from generate_reader_editor import apply_audit_proposals_to_markdown, render_html_page

                apply_res = apply_audit_proposals_to_markdown(target_md, audit_file, force=force)

                if self.html_file_path and target_md.exists():
                    try:
                        render_html_page(target_ch, target_md, audit_file, self.html_file_path, server_port=self.server.server_address[1])
                    except Exception as e:
                        sys.stderr.write(f"Lỗi tái tạo HTML sau apply-audit: {e}\n")

                linter_result = {"errors": 0, "output": ""}
                linter_script = WORKSPACE_ROOT / ".agents" / "skills" / "novel-translator" / "scripts" / "linter.py"
                if apply_res.get("applied", 0) > 0 and linter_script.exists() and target_md.exists():
                    try:
                        res = subprocess.run(
                            [sys.executable, "-B", str(linter_script), str(target_md)],
                            capture_output=True,
                            text=True,
                            encoding='utf-8',
                            cwd=str(WORKSPACE_ROOT)
                        )
                        linter_result = {
                            "errors": res.returncode,
                            "output": (res.stdout + ("\n" + res.stderr if res.stderr else "")).strip()
                        }
                    except Exception as e:
                        linter_result = {"errors": -1, "output": f"Lỗi chạy linter: {e}"}

                response_data = {
                    "success": apply_res.get("error") is None,
                    "chapter": target_ch,
                    "applied": apply_res.get("applied", 0),
                    "skipped": apply_res.get("skipped", 0),
                    "already_applied": apply_res.get("already_applied", False),
                    "applied_ids": apply_res.get("applied_ids", []),
                    "skipped_ids": apply_res.get("skipped_ids", []),
                    "error": apply_res.get("error"),
                    "linter": linter_result,
                }
                status_code = 200
            except Exception as e:
                response_data = {"success": False, "message": f"Lỗi apply-audit: {str(e)}"}
                status_code = 500

            body = json.dumps(response_data, ensure_ascii=False).encode('utf-8')
            self.send_response(status_code)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        elif parsed_path == '/api/shutdown':
            body = json.dumps({"message": "Server shutting down cleanly..."}).encode('utf-8')
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)

            def kill_server(server):
                time.sleep(0.5)
                server.shutdown()

            threading.Thread(target=kill_server, args=(self.server,)).start()

        else:
            self.send_response(404)
            self.end_headers()


def run_server(chapter=None, port=None, html_path=None, apply_audit=False, force_apply=False):
    if port is None:
        port = 3006

    if not chapter:
        chapters = scan_project_chapters(WORKSPACE_ROOT)
        if chapters:
            chapter = chapters[-1]["chapter"]
        else:
            chapter = "1"

    md_file = WORKSPACE_ROOT / f"{chapter}.md"

    if html_path:
        html_file = Path(html_path).resolve()
    else:
        # Tự động tìm trong brain artifact hoặc thư mục hiện tại
        html_file = WORKSPACE_ROOT / f"reader_chapter_{chapter}.html"

    EditorRequestHandler.chapter_num = chapter
    EditorRequestHandler.html_file_path = html_file
    EditorRequestHandler.md_file_path = md_file

    # Áp dụng trực tiếp đề xuất audit vào file .md nếu được yêu cầu (idempotent; fallback sang HTML nếu không ghi được file)
    if apply_audit:
        try:
            SCRIPTS_DIR = Path(__file__).resolve().parent
            if str(SCRIPTS_DIR) not in sys.path:
                sys.path.insert(0, str(SCRIPTS_DIR))
            from generate_reader_editor import apply_audit_proposals_to_markdown
            audit_file = get_audit_file(WORKSPACE_ROOT, str(chapter))
            res = apply_audit_proposals_to_markdown(md_file, audit_file, force=force_apply)
            if res.get("error"):
                print(f"⚠️ Tự động áp dụng audit thất bại ({res['error']}). Fallback sang render HTML mặc định.", file=sys.stderr)
            elif res.get("already_applied"):
                print(f"ℹ️ Audit Chương {chapter} đã được áp dụng tự động trước đó ({len(res['applied_ids'])} đề xuất).")
            else:
                print(f"✅ Đã áp dụng trực tiếp {res['applied']} đề xuất audit vào {md_file.name} (bỏ qua: {res['skipped']}).")
                if res.get("applied", 0) > 0:
                    linter_script = WORKSPACE_ROOT / ".agents" / "skills" / "novel-translator" / "scripts" / "linter.py"
                    if linter_script.exists():
                        lres = subprocess.run(
                            [sys.executable, "-B", str(linter_script), str(md_file)],
                            capture_output=True,
                            text=True,
                            encoding='utf-8',
                            cwd=str(WORKSPACE_ROOT),
                        )
                        status_txt = "0 lỗi" if lres.returncode == 0 else f"còn lỗi (exit={lres.returncode})"
                        print(f"🔎 Hậu kiểm Linter trên {md_file.name}: {status_txt}.")
        except Exception as exc:
            print(f"⚠️ Lỗi khi áp dụng tự động audit ({exc}). Fallback sang render HTML mặc định.", file=sys.stderr)

    # Trên Windows tắt reuse_address để tránh tình trạng nhiều tiến trình cùng bind vào 1 cổng
    HTTPServer.allow_reuse_address = (sys.platform != 'win32')
    try:
        server = HTTPServer(('127.0.0.1', port), EditorRequestHandler)
    except OSError as error:
        if error.errno == errno.EADDRINUSE or getattr(error, "winerror", None) == 10048:
            print(f"Cổng {port} đang bận. Dùng lại Studio nếu đúng workspace, hoặc chọn cổng khác.", file=sys.stderr)
            return 1
        raise
    actual_port = server.server_address[1]

    # Đồng bộ khởi tạo: render lại HTML với đúng port thực tế của server
    if html_file and html_file.exists():
        try:
            SCRIPTS_DIR = Path(__file__).resolve().parent
            if str(SCRIPTS_DIR) not in sys.path:
                sys.path.insert(0, str(SCRIPTS_DIR))
            from generate_reader_editor import render_html_page
            audit_file = get_audit_file(WORKSPACE_ROOT, str(chapter))
            render_html_page(chapter, md_file, audit_file, html_file, server_port=actual_port)
        except Exception as e:
            sys.stderr.write(f"Lỗi render khởi tạo HTML: {e}\n")

    print(f"\n=======================================================")
    print(f"🚀 Micro Editor Server đang chạy cho Chương {chapter}!")
    print(f"👉 Mở giao diện tại: http://localhost:{actual_port}")
    print(f"📄 File Markdown đích: {md_file}")
    print(f"🛑 Nhấn Ctrl+C để dừng server.")
    print(f"=======================================================\n")
    sys.stdout.flush()

    while True:
        try:
            server.serve_forever()
            break
        except KeyboardInterrupt:
            print("\nĐã nhận lệnh dừng server.")
            break
        except Exception as e:
            sys.stderr.write(f"Cảnh báo lỗi server: {e}\n")
            time.sleep(0.5)
    server.server_close()
    print("Server đã đóng an toàn.")
    return 0


def main():
    parser = argparse.ArgumentParser(description="Micro Local Server for Light Novel Reader & Studio")
    parser.add_argument("chapter", nargs="?", default=None, help="Số thứ tự chương (vd: 32). Mặc định tự chọn chương mới nhất")
    parser.add_argument("--port", type=int, default=3006, help="Cổng chạy server (mặc định cố định 3006)")
    parser.add_argument("--html-path", default=None, help="Đường dẫn file HTML giao diện")
    parser.add_argument("--stop", action="store_true", help="Dừng server Studio ở cổng chỉ định (giải phóng cổng)")
    parser.add_argument("--force", action="store_true", help="Cưỡng chế dừng server và giải phóng cổng ngay lập tức")
    parser.add_argument("--apply-audit", action="store_true", help="Áp dụng trực tiếp tất cả đề xuất audit hợp lệ vào file [số].md trước khi mở Studio (idempotent, 1 lần/chương)")
    parser.add_argument("--force-apply-audit", action="store_true", help="Ép áp dụng lại đề xuất audit kể cả khi đã có dấu vết auto_applied_ids")
    args = parser.parse_args()

    if args.stop:
        return 0 if stop_server(args.port, force=args.force) else 1
    return run_server(
        args.chapter,
        args.port,
        args.html_path,
        apply_audit=(args.apply_audit or args.force_apply_audit),
        force_apply=args.force_apply_audit,
    )


if __name__ == '__main__':
    sys.exit(main())
