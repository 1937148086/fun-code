#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""终端里的曼德博集合（Mandelbrot set）。

用法：
    python mandelbrot.py            # 默认 100 列
    python mandelbrot.py 140        # 自定义宽度（高度自动按比例）
    python mandelbrot.py 140 100    # 宽度 140、迭代上限 100

只用标准库，无需安装任何依赖。
"""

import sys


def mandelbrot(width: int = 100, height: int = 40, max_iter: int = 100) -> str:
    """把复数平面上的曼德博集合画成字符画。"""
    palette = " .,:;-=+*#%@"
    x_min, x_max = -2.2, 1.0
    y_min, y_max = -1.25, 1.25
    rows = []
    for row in range(height):
        cy = y_max - (y_max - y_min) * row / (height - 1)
        line = []
        for col in range(width):
            cx = x_min + (x_max - x_min) * col / (width - 1)
            x = y = 0.0
            i = 0
            while x * x + y * y <= 4.0 and i < max_iter:
                x, y = x * x - y * y + cx, 2.0 * x * y + cy
                i += 1
            if i == max_iter:
                line.append("@")  # 没有逃逸：在集合内部
            else:
                # 逃逸越慢，字符越“密”，视觉上越亮
                line.append(palette[min(len(palette) - 1,
                                        int((i / max_iter) ** 0.5 * len(palette)))])
        rows.append("".join(line))
    return "\n".join(rows)


def main() -> None:
    width = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    max_iter = int(sys.argv[2]) if len(sys.argv) > 2 else 100
    width = max(20, min(width, 240))
    height = max(12, int(width * 0.42))
    print(mandelbrot(width, height, max_iter))


if __name__ == "__main__":
    main()
