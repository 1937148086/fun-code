# 有趣的代码合集

几个可以直接运行的趣味小项目。**全部零第三方依赖**：Python 只用标准库，网页是单文件 HTML，双击就能看。

![诗雨](docs/poem_rain.png)

![星河](docs/starfield.png)

## 目录

| 名称 | 文件 | 效果 | 玩法 |
|---|---|---|---|
| 🌧️ **诗雨** | [`web/poem_rain.html`](web/poem_rain.html) | 古风诗词像雨一样落下 | 移动鼠标可以“引风”，点击画面暂停／继续 |
| 🌌 **星河** | [`web/starfield.html`](web/starfield.html) | 3D 星空穿梭 | 点击画面跃迁，滚轮调速，移动鼠标有视差 |
| 🌿 **分形树** | [`python/fractal_tree.py`](python/fractal_tree.py) | 递归分形树 | 运行后自动画一棵随机的树，窗口保留 |
| 🧬 **曼德博集合** | [`python/mandelbrot.py`](python/mandelbrot.py) | 终端字符画分形 | `python mandelbrot.py 120` |
| 🎲 **生命游戏** | [`python/game_of_life.py`](python/game_of_life.py) | 康威生命游戏（终端动画） | `python game_of_life.py --generations 0` |
| ☔ **字符雨** | [`python/matrix_rain.py`](python/matrix_rain.py) | 终端 Matrix 风格字符雨 | `python matrix_rain.py --seconds 30` |

## 直接运行

### 网页（最简单）

用浏览器打开 `web/poem_rain.html` 或 `web/starfield.html` 即可，不用装任何东西。

### Python

需要 Python 3.9 及以上，不需要 `pip install`：

```bash
# 终端分形（参数：宽度、迭代次数，默认 100 列 100 次）
python python/mandelbrot.py 120 120

# 康威生命游戏（--generations 0 表示一直运行，Ctrl+C 退出）
python python/game_of_life.py --generations 0 --interval 0.08

# 字符雨（默认运行 20 秒，--seconds 0 表示一直下）
python python/matrix_rain.py --seconds 30

# 递归分形树（会弹出一个 turtle 窗口）
python python/fractal_tree.py
```

> Windows 用户建议在 **Windows Terminal** 或新版 PowerShell 里运行终端动画；脚本已内置 ANSI 转义序列支持，老版控制台也能显示。

## 在线预览（GitHub Pages）

已开启 GitHub Pages，可以直接在线打开：

- 首页：`https://1937148086.github.io/fun-code/`
- 诗雨：`https://1937148086.github.io/fun-code/web/poem_rain.html`
- 星河：`https://1937148086.github.io/fun-code/web/starfield.html`

也可以下载到本地用浏览器打开，效果相同。

## 想自己改

- **换诗句**：`web/poem_rain.html` 顶部 `POEMS` 数组里随便加
- **调颜色**：`COLORS` 数组（RGB 值）
- **星空密度/速度**：`STAR_COUNT`、`baseSpeed`
- **生命游戏规则**：`game_of_life.py` 的 `step()` 函数
- **分形树形状**：`angle`（分叉角度）、`shrink`（枝干缩短比例）、`depth`（深度）

## 许可

MIT License，随意使用。
