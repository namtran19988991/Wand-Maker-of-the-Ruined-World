#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Stop Editor Server - Novel Studio Tool
Quét và dừng dứt điểm mọi tiến trình serve_editor.py đang chạy ngầm, giải phóng cổng 3006.
"""

import sys
import os
from pathlib import Path

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

# Import hàm kill_existing_servers trực tiếp từ serve_editor
SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from serve_editor import kill_existing_servers

def main():
    port = 3006
    if len(sys.argv) > 1 and sys.argv[1].isdigit():
        port = int(sys.argv[1])

    print(f"🔍 Đang kiểm tra và dừng toàn bộ tiến trình chiếm cổng {port}...")
    kill_existing_servers(port)
    print(f"✅ Đã dọn dẹp và giải phóng cổng {port} hoàn tất!")

if __name__ == '__main__':
    main()

