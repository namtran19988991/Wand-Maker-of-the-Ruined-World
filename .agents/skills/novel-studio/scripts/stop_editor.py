#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Stop Editor Server - Novel Studio Tool
Dừng Studio của workspace hiện tại ở cổng đã chọn.
"""

import sys
import os
from pathlib import Path

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

# Dùng cùng quy trình dừng với serve_editor.
SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from serve_editor import stop_server

def main():
    port = 3006
    if len(sys.argv) > 1 and sys.argv[1].isdigit():
        port = int(sys.argv[1])

    return 0 if stop_server(port) else 1

if __name__ == '__main__':
    sys.exit(main())

