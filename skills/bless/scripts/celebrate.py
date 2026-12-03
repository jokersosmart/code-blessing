#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""celebrate.py — 任務完成時，把護符請上畫面，按任意鍵關閉。

掃描 → 抽籤 → 全螢幕顯示護符、籤詩與功德 → 等一個按鍵 → 還原畫面。

    python3 celebrate.py .                 # 完成後慶祝一下
    python3 celebrate.py src/ --fast       # 不做逐行浮現
    python3 celebrate.py . --no-wait       # 不等待（CI、測試用）
    python3 celebrate.py . --plain         # 不上色
    python3 celebrate.py . --message "修好了"

非互動環境（stdin 不是終端機）會自動退回「印出一次就結束」，
所以放在 CI 或聊天型的代理裡也不會卡住。
"""

from __future__ import annotations

import argparse
import math
import os
import shutil
import sys
import time
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bless as B  # noqa: E402

VERSION = "0.3.0"

RAMP = " .:-=+*#%@"
# 由暗到亮的紫，讓護符有遠近感
PALETTE = [
    (0x6B, 0x4E, 0xA8),
    (0x7B, 0x5C, 0xBC),
    (0x8C, 0x6B, 0xCE),
    (0x9D, 0x7B, 0xDC),
    (0xAF, 0x8C, 0xE8),
    (0xC0, 0x9D, 0xF1),
    (0xD1, 0xAF, 0xF7),
    (0xDF, 0xC2, 0xFA),
    (0xEC, 0xD8, 0xFD),
    (0xF8, 0xEF, 0xFF),
]


def enable_windows_ansi() -> bool:
    """開啟 Windows 主控台的 ANSI 處理；開不起來就回 False，改用素面輸出。"""
    if os.name != "nt":
        return True
    try:
        import ctypes
        from ctypes import wintypes

        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel32.GetStdHandle.argtypes = [wintypes.DWORD]
        kernel32.GetStdHandle.restype = wintypes.HANDLE
        kernel32.GetConsoleMode.argtypes = [wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD)]
        kernel32.GetConsoleMode.restype = wintypes.BOOL
        kernel32.SetConsoleMode.argtypes = [wintypes.HANDLE, wintypes.DWORD]
        kernel32.SetConsoleMode.restype = wintypes.BOOL

        handle = kernel32.GetStdHandle(-11)  # STD_OUTPUT_HANDLE
        mode = wintypes.DWORD()
        if not kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
            return False
        return bool(kernel32.SetConsoleMode(handle, mode.value | 0x0004))  # ENABLE_VIRTUAL_TERMINAL_PROCESSING
    except Exception:
        return False


def fit(lines, width, height):
    """終端機太小時按比例抽樣，保住整體輪廓。"""
    if not lines:
        return lines
    step = max(
        1,
        math.ceil(len(lines[0]) / max(width, 1)),
        math.ceil(len(lines) / max(height, 1)),
    )
    if step == 1:
        return lines
    return [line[::step] for line in lines[::step]]


def paint(line: str, color: bool) -> str:
    if not color:
        return line
    out = []
    for ch in line:
        if ch == " ":
            out.append(ch)
            continue
        idx = RAMP.index(ch) if ch in RAMP else 5
        r, g, b = PALETTE[min(len(PALETTE) - 1, idx)]
        out.append(f"\x1b[38;2;{r};{g};{b}m{ch}")
    out.append("\x1b[0m")
    return "".join(out)


def disp_width(text: str) -> int:
    """中日韓全形字佔兩格，置中時要照終端機的算法。"""
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in text)


def centre(text: str, width: int) -> str:
    pad = max(0, (width - disp_width(text)) // 2)
    return " " * pad + text


def build_frame(stats, merit, grade, poem, art, cols, rows, message, color):
    art_lines = [line for line in art.splitlines() if line.strip()]
    art_lines = fit(art_lines, cols - 2, max(rows - 12, 8))
    width = max(disp_width(line) for line in art_lines)
    frame = []

    if message:
        frame.append(centre(message, width))
        frame.append("")

    frame.append(centre(f"第 {poem['no']:02d} 籤 · {grade} · {poem['title']}", width))
    frame.append(centre(f"功德 {merit}/100 · {stats['files']} 檔 / {stats['lines']:,} 行", width))
    frame.append("")
    for line in art_lines:
        frame.append(paint(centre(line, width), color))
    frame.append("")
    for line in poem["lines"]:
        frame.append(centre(line, width))
    frame.append("")
    frame.append(centre("按任意鍵關閉 · press any key", width))
    return frame


def wait_for_key() -> bool:
    """等一個按鍵；不是終端機就立刻返回 False。"""
    if not sys.stdin.isatty():
        return False
    try:
        if os.name == "nt":
            import msvcrt

            msvcrt.getwch()
            return True
        import termios
        import tty

        fd = sys.stdin.fileno()
        old = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old)
        return True
    except Exception:
        try:
            input()
            return True
        except Exception:
            return False


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="任務完成時，把護符請上畫面（按任意鍵關閉）。")
    ap.add_argument("paths", nargs="*", default=["."], help="要祝福的檔案或資料夾（預設：目前目錄）")
    ap.add_argument("--message", help="畫面上方的一句話，例如「任務完成」")
    ap.add_argument("--no-wait", action="store_true", help="顯示後立即結束，不等按鍵")
    ap.add_argument("--plain", action="store_true", help="不上色")
    ap.add_argument("--fast", action="store_true", help="不做逐行浮現")
    ap.add_argument("--art", default=str(B.DEFAULT_ART), help="護符檔案路徑")
    ap.add_argument("--version", action="version", version=f"celebrate.py {VERSION}")
    args = ap.parse_args(argv)

    files = list(B.iter_files(args.paths or ["."]))
    if not files:
        print("找不到可掃描的程式碼檔案，儀式未進行。", file=sys.stderr)
        return 2

    stats = B.analyse(files)
    merit, grade = B.score(stats)
    poem = B.pick_poem(stats, grade)
    art = B.load_art(args.art)
    if not art:
        print(f"找不到護符檔案：{args.art}", file=sys.stderr)
        return 2

    cols, rows = shutil.get_terminal_size((100, 40))
    vt = enable_windows_ansi()  # 非 Windows 一律為 True
    color = not args.plain and os.environ.get("NO_COLOR") is None and vt
    can_wait = sys.stdin.isatty() and not args.no_wait
    use_screen = can_wait and sys.stdout.isatty() and vt
    frame = build_frame(stats, merit, grade, poem, art, cols, rows, args.message, color)

    if not use_screen:
        print("\n".join(frame))
        if can_wait:
            wait_for_key()
        return 0

    sys.stdout.write("\x1b[?1049h\x1b[?25l")
    try:
        if args.fast:
            sys.stdout.write("\x1b[H\x1b[2J" + "\n".join(frame) + "\n")
            sys.stdout.flush()
        else:
            for n in range(1, len(frame) + 1):
                sys.stdout.write("\x1b[H\x1b[2J" + "\n".join(frame[:n]) + "\n")
                sys.stdout.flush()
                time.sleep(0.025)
        wait_for_key()
    finally:
        sys.stdout.write("\x1b[?25h\x1b[?1049l")
        sys.stdout.flush()
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        sys.stdout.write("\x1b[?25h\x1b[?1049l")
        raise SystemExit(130)
