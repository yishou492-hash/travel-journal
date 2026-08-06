#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 9 个目的地 x 7 张 = 63 张 SVG 占位封面图到 assets/covers/。
   每张为抽象风景（按目的地调色板），含地名标注，便于预览；用户可同名覆盖为真实照片。"""
import os, math

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "assets", "covers")
os.makedirs(OUT, exist_ok=True)

# 目的地 id -> (中文名, 调色板)
# 调色板: sky_top, sky_bot, sun, far, mid, near, accent, water
PAL = {
    "montenegro": ("黑山",  dict(sky1="#b9c7d6", sky2="#6f8aa3", sun="#e8eef3", far="#41566b", mid="#2b3a4a", near="#1b2733", water="#2f6d7a", ac="#c0392b")),
    "egypt":      ("埃及",  dict(sky1="#f6e2a8", sky2="#e0a84e", sun="#f6c453", far="#caa15a", mid="#97672e", near="#6e4a1f", water="#cf9a4a", ac="#c0392b")),
    "indonesia":  ("印尼",  dict(sky1="#cdeede", sky2="#5bb39a", sun="#f3e6a8", far="#2f8f86", mid="#1f6b5f", near="#134b43", water="#1f8f86", ac="#c0392b")),
    "damascus":   ("大马士革", dict(sky1="#ecd9b6", sky2="#cf9b6a", sun="#f0d9a8", far="#b07a4c", mid="#9c6b43", near="#6f4a2c", water="#caa46f", ac="#2e7d5b")),
    "maldives":   ("马尔代夫", dict(sky1="#d6f1fb", sky2="#7fd0e6", sun="#fff3c4", far="#1fa9c9", mid="#0e7fa6", near="#0a5f80", water="#16a3c8", ac="#2e7d5b")),
    "iran":       ("伊朗",  dict(sky1="#d4e3f1", sky2="#6fa3cf", sun="#e0b34a", far="#2b6fb0", mid="#1f5fa8", near="#143f72", water="#3a78b0", ac="#2e7d5b")),
    "uk":         ("英国",  dict(sky1="#dde2da", sky2="#9aa79a", sun="#eef1ea", far="#8a978a", mid="#6f7d68", near="#525e4d", water="#9aa79a", ac="#2b5d8a")),
    "iceland":    ("冰岛",  dict(sky1="#d2dcd8", sky2="#8aa0a0", sun="#9be7c4", far="#5d6f69", mid="#4f5d57", near="#37443f", water="#3a6b78", ac="#2b5d8a")),
    "switzerland":("瑞士",  dict(sky1="#d6e6f6", sky2="#7fa8d6", sun="#eaf3fb", far="#7d9cbb", mid="#5b7a99", near="#3e5a76", water="#9cc0e0", ac="#2b5d8a")),
    "australia":  ("澳大利亚", dict(sky1="#d9f1f6", sky2="#7fcbd6", sun="#ffe9a8", far="#c45c3e", mid="#a04025", near="#6e2c1a", water="#1f6b8a", ac="#2e7d5b")),
}

def mountains(w, h, base_y, color, peaks, seed=0):
    """生成一层山脊波浪路径"""
    pts = ["M0,%d" % h]
    n = peaks
    for i in range(n + 1):
        x = w * i / n
        # 用确定性的伪随机高度
        hh = base_y - (0.25 + 0.6 * abs(math.sin(seed * 1.7 + i * 2.3))) * (h - base_y) * 0.9
        pts.append("L%d,%.0f" % (x, hh))
    pts.append("L%d,%d" % (w, h))
    return '<path d="%s Z" fill="%s"/>' % (" ".join(pts), color)

def svg(dest_id, idx, kind, wide):
    zh, p = PAL[dest_id]
    if wide:
        w, h = 1600, 900
    else:
        w, h = 1200, 900
    horizon = int(h * 0.62)
    s = []
    s.append('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">' % (w, h, w, h))
    # 天空渐变
    s.append('<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
             '<stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>' % (p["sky1"], p["sky2"]))
    s.append('<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">'
             '<stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs>' % (p["water"], p["mid"]))
    s.append('<rect width="%d" height="%d" fill="url(#sky)"/>' % (w, h))

    if kind == "horizon":
        # 太阳/月亮
        sx, sy = int(w*0.72), int(h*0.30)
        s.append('<circle cx="%d" cy="%d" r="%d" fill="%s" opacity="0.92"/>' % (sx, sy, int(h*0.11), p["sun"]))
        # 水面
        s.append('<rect y="%d" width="%d" height="%d" fill="url(#sea)"/>' % (horizon, w, h-horizon))
        # 倒影
        s.append('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s" opacity="0.25"/>' % (sx, horizon+int((h-horizon)*0.18), int(w*0.05), int((h-horizon)*0.10), p["sun"]))
        # 远处低丘
        s.append(mountains(w, h, int(horizon*0.98), p["far"], 5, seed=idx+1))
    elif kind == "arch":
        # 几何建筑剪影（穹顶 + 尖塔）
        s.append('<rect y="%d" width="%d" height="%d" fill="url(#sea)"/>' % (horizon, w, h-horizon))
        base = horizon
        # 主穹顶
        cx = int(w*0.5)
        dome_w = int(w*0.22); dome_h = int(h*0.30)
        s.append('<path d="M%d,%d a%d,%d 0 0 1 %d,0 Z" fill="%s"/>' % (cx-dome_w, base, dome_w, dome_h, dome_w*2, p["near"]))
        s.append('<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (cx-int(dome_w*0.6), base, int(dome_w*1.2), int(h*0.12), p["mid"]))
        # 两侧尖塔
        for tx in (int(w*0.20), int(w*0.80)):
            s.append('<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (tx-int(w*0.025), int(base-h*0.22), int(w*0.05), int(h*0.22), p["far"]))
            s.append('<polygon points="%d,%d %d,%d %d,%d" fill="%s"/>' % (tx-int(w*0.025), int(base-h*0.22), tx+int(w*0.025), int(base-h*0.22), tx, int(base-h*0.30), p["ac"]))
        # 拱门
        s.append('<path d="M%d,%d v-%d a%d,%d 0 0 1 %d,0 v%d Z" fill="%s" opacity="0.85"/>' % (int(w*0.30), base, int(h*0.18), int(w*0.05), int(h*0.09), int(w*0.10), int(h*0.18), p["near"]))
    else:  # mountain
        s.append('<rect y="%d" width="%d" height="%d" fill="url(#sea)"/>' % (horizon, w, h-horizon))
        s.append(mountains(w, h, int(horizon*1.02), p["far"], 4, seed=idx+3))
        s.append(mountains(w, h, int(horizon*1.12), p["mid"], 5, seed=idx+7))
        # 雪顶高光
        s.append(mountains(w, h, int(horizon*1.02), p["near"], 4, seed=idx+3).replace(p["far"], p["near"]))
        s.append(mountains(w, h, int(horizon*1.20), p["near"], 6, seed=idx+11))

    # 内框
    s.append('<rect x="14" y="14" width="%d" height="%d" fill="none" stroke="#ffffff" stroke-opacity="0.35" stroke-width="2"/>' % (w-28, h-28))
    # 标注
    s.append('<text x="34" y="%d" font-family="\'Noto Serif SC\',serif" font-size="%d" fill="#ffffff" opacity="0.9">%s · %02d</text>' % (h-34, int(h*0.05), zh, idx))
    s.append('</svg>')
    return "".join(s)

# 每张图的类型编排：封面=综合(horizon+山)，图集A=山/水平/建筑，图集B=水平/建筑/山
ORDER = {1: "horizon", 2: "mountain", 3: "horizon", 4: "arch",
         5: "horizon", 6: "arch", 7: "mountain"}

count = 0
for dest_id, (zh, _) in PAL.items():
    for idx in range(1, 8):
        kind = ORDER[idx]
        wide = (idx == 1)
        svg_text = svg(dest_id, idx, kind, wide)
        fn = "%s-%d.svg" % (dest_id, idx)
        with open(os.path.join(OUT, fn), "w", encoding="utf-8") as f:
            f.write(svg_text)
        count += 1
print("生成完成：%d 张 SVG -> %s" % (count, OUT))
