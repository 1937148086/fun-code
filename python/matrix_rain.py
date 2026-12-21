#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""终端字符雨（Matrix 风格）。

按终端窗口大小自适应，每个列由一串字符向下流动，头部最亮、尾部渐暗。

用法：
    python matrix_rain.py                  # 默认 20 秒
    python matrix_rain.py --seconds 0      # 一直下（Ctrl+C 退出）
    python matrix_rain.py --fps 30         # 更丝滑

只用标准库，无需任何依赖。
"""

import argparse
import os
import random
import shutil
import sys
import time

# 从深绿到亮绿再到近白的 256 色渐变
RAMP = [22, 28, 34, 40, 46, 82, 118, 154, 190, 226, 231]
CHARS = ("0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
         "@#$%&*+=<>?/\\|")


def enable_windows_ansi() -> None:
    if os.name != "nt":
        return
    try:
        import ctypes
        k = ctypes.windll.kernel32
        h = k.GetStdHandle(-11)
        mode = ctypes.c_uint32()
        if k.GetConsoleMode(h, ctypes.byref(mode)):
            k.SetConsoleMode(h, mode.value | 0x0004)
    except Exception:
        pass


class Rain:
    def __init__(self, cols: int, rows: int) -> None:
        self.cols, self.rows = cols, rows
        self.grid = [[" "] * cols for _ in range(rows)]
        self.bright = [[0.0] * cols for _ in range(rows)]
        self.drops = []
        for c in range(cols):
            self.drops.append(self._new_drop(c, initial=True))

    def _new_drop(self, col: int, initial: bool = False) -> dict:
        return {
            "col": col,
            "y": random.uniform(-self.rows, 0) if initial else random.uniform(-12, -1),
            "speed": random.uniform(0.35, 1.15),
            "length": random.randint(6, 22),
        }

    def update(self) -> str:
        cols, rows = self.cols, self.rows
        # 整体衰减
        for y in range(rows):
            brow, grow = self.bright[y], self.grid[y]
            for x in range(cols):
                b = brow[x] * 0.88
                if b < 0.03:
                    brow[x] = 0.0
                    grow[x] = " "
                else:
                    brow[x] = b
                    if random.random() < 0.003:  # 偶发字符跳动
                        grow[x] = random.choice(CHARS)

        # 推进每一滴雨
        for d in self.drops:
            d["y"] += d["speed"]
            head = int(d["y"])
            if head - d["length"] > rows:
                self.drops[d["col"]] = self._new_drop(d["col"])
                continue
            col = d["col"]
            for k in range(d["length"]):
                r = head - k
                if 0 <= r < rows:
                    if k == 0 or self.grid[r][col] == " ":
                        self.grid[r][col] = random.choice(CHARS)
                    self.bright[r][col] = max(self.bright[r][col],
                                              1.0 - k / d["length"])

        # 拼帧
        out = ["\033[H"]
        for y in range(rows):
            line = []
            for x in range(cols):
                b = self.bright[y][x]
                if b < 0.04:
                    line.append(" ")
                else:
                    idx = RAMP[min(len(RAMP) - 1, int(b * len(RAMP)))]
                    line.append(f"\033[38;5;{idx}m{self.grid[y][x]}")
            out.append("".join(line) + "\033[0m")
        return "\n".join(out)


def main() -> None:
    parser = argparse.ArgumentParser(description="终端字符雨")
    parser.add_argument("--seconds", type=float, default=20.0,
                        help="运行秒数，0 表示一直运行")
    parser.add_argument("--fps", type=float, default=24.0)
    args = parser.parse_args()

    enable_windows_ansi()
    size = shutil.get_terminal_size((90, 28))
    cols, rows = max(20, size.columns - 1), max(10, size.lines - 1)
    rain = Rain(cols, rows)
    interval = 1.0 / max(1.0, min(args.fps, 60.0))
    start = time.time()

    # 清屏、黑底、隐藏光标
    sys.stdout.write("\033[2J\033[?25l\033[40m")
    sys.stdout.flush()
    try:
        while True:
            sys.stdout.write(rain.update())
            sys.stdout.flush()
            if args.seconds > 0 and time.time() - start >= args.seconds:
                break
            time.sleep(interval)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\033[0m\033[?25h\033[2J\033[H")
        sys.stdout.flush()
        print("字符雨已停。")


if __name__ == "__main__":
    main()
