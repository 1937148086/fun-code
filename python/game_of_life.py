#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""康威生命游戏（Conway's Game of Life）终端版。

规则（每个格子看周围 8 个邻居）：
    活细胞：邻居 2 或 3 个 -> 继续活，否则死亡
    死细胞：邻居正好 3 个 -> 复活，否则保持死亡

用法：
    python game_of_life.py                    # 默认 60x30、300 代
    python game_of_life.py --generations 0    # 一直跑（Ctrl+C 退出）
    python game_of_life.py --interval 0.05    # 加快速度
"""

import argparse
import os
import random
import sys
import time


def new_grid(width: int, height: int, density: float) -> list:
    return [[1 if random.random() < density else 0 for _ in range(width)]
            for _ in range(height)]


def step(grid: list) -> list:
    height, width = len(grid), len(grid[0])
    nxt = [[0] * width for _ in range(height)]
    for y in range(height):
        up, mid, down = grid[(y - 1) % height], grid[y], grid[(y + 1) % height]
        for x in range(width):
            left, right = (x - 1) % width, (x + 1) % width
            n = (up[left] + up[x] + up[right]
                 + mid[left] + mid[right]
                 + down[left] + down[x] + down[right])
            nxt[y][x] = 1 if (n == 3 or (grid[y][x] and n == 2)) else 0
    return nxt


def render(grid: list, generation: int) -> str:
    body = "\n".join("".join("█" if cell else " " for cell in row) for row in grid)
    return f"\033[H\033[1;36m康威生命游戏 · 第 {generation} 代\033[0m\n{body}\033[0m"


def enable_windows_ansi() -> None:
    """让老版 Windows 控制台也认识 ANSI 转义序列。"""
    if os.name != "nt":
        return
    try:
        import ctypes
        kernel32 = ctypes.windll.kernel32
        handle = kernel32.GetStdHandle(-11)
        mode = ctypes.c_uint32()
        if kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
            kernel32.SetConsoleMode(handle, mode.value | 0x0004)
    except Exception:
        pass


def main() -> None:
    parser = argparse.ArgumentParser(description="终端版康威生命游戏")
    parser.add_argument("--width", type=int, default=60)
    parser.add_argument("--height", type=int, default=30)
    parser.add_argument("--generations", type=int, default=300,
                        help="运行代数，0 表示一直运行")
    parser.add_argument("--interval", type=float, default=0.08,
                        help="每代之间的间隔秒数")
    parser.add_argument("--density", type=float, default=0.28,
                        help="初始活细胞比例")
    parser.add_argument("--seed", type=int, default=None)
    args = parser.parse_args()

    if args.seed is not None:
        random.seed(args.seed)
    enable_windows_ansi()
    grid = new_grid(args.width, args.height, args.density)

    # 隐藏光标 + 清屏
    sys.stdout.write("\033[?25l\033[2J")
    sys.stdout.flush()
    gen = 0
    try:
        while args.generations == 0 or gen < args.generations:
            sys.stdout.write(render(grid, gen))
            sys.stdout.flush()
            grid = step(grid)
            gen += 1
            time.sleep(max(0.0, args.interval))
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\033[?25h\033[0m\n")
        sys.stdout.flush()
        print("已退出生命游戏。")


if __name__ == "__main__":
    main()
