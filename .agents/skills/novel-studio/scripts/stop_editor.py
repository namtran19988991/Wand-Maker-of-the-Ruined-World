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
    force = False
    for arg in sys.argv[1:]:
        if arg.isdigit():
            port = int(arg)
        elif arg in ['--force', '-f']:
            force = True

    return 0 if stop_server(port, force=force) else 1

if __name__ == '__main__':
    sys.exit(main())

