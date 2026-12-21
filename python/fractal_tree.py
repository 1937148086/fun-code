#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""递归分形树：用 turtle 画一棵会分叉的树。

运行后会自动弹出窗口绘制，画完保持窗口不关。
需要系统自带的 tkinter（Windows 版 Python 默认已包含）。

用法：
    python fractal_tree.py
"""

import colorsys
import random
import turtle


def draw_branch(t: turtle.Turtle, length: float, depth: int, max_depth: int) -> None:
    if depth == 0 or length < 2:
        return
    # 颜色：越往上越亮、越绿；根部偏深
    value = 0.35 + 0.65 * (depth / max_depth)
    r, g, b = colorsys.hsv_to_rgb(0.36, 0.55, value)
    t.pencolor(r, g, b)
    t.pensize(max(1.0, depth * 0.9))
    t.forward(length)

    if depth > 1:
        angle = random.uniform(16, 30)
        shrink = random.uniform(0.62, 0.78)
        t.right(angle)
        draw_branch(t, length * shrink, depth - 1, max_depth)
        t.left(angle * 2)
        draw_branch(t, length * shrink, depth - 1, max_depth)
        t.right(angle)
        # 偶尔多一根小枝，让树更自然
        if depth >= 4 and random.random() < 0.18:
            t.left(angle * 0.5)
            draw_branch(t, length * shrink * 0.8, depth - 2, max_depth)
            t.right(angle * 0.5)
    t.backward(length)


def main() -> None:
    random.seed()  # 每次打开都是一棵不一样的树
    turtle.setup(900, 700)
    turtle.title("分形树 · Fractal Tree")
    turtle.bgcolor("#0c1712")
    turtle.tracer(0, 0)
    t = turtle.Turtle()
    t.hideturtle()
    t.penup()
    t.goto(0, -300)
    t.left(90)
    t.pendown()
    draw_branch(t, 140, 11, 11)
    turtle.update()
    turtle.done()


if __name__ == "__main__":
    main()
