#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成统一的暖色编辑风占位封面 SVG（4:3）。
所有占位共享同一套暖色语言：暖象牙天空渐变 + 金线地平 + 栏目标志色剪影。
用于没有真实照片的 6 个目的地画廊（黑山/印尼=陶土；大马士革/马尔代夫/伊朗/澳洲=橄榄）。
"""
import os, glob, math

OUT = "assets/covers"
W, H = 800, 600
HORIZON = 392

# 栏目协调暖色
HUE = {
    "montenegro": "#b15a3c",   # 陶土
    "indonesia":  "#b15a3c",
    "damascus":   "#6f7d45",   # 橄榄
    "maldives":   "#6f7d45",
    "iran":       "#6f7d45",
    "australia":  "#6f7d45",
}

def silhouette(variant, hue):
    """返回 6 种剪影的内层 SVG。"""
    s = []
    if variant == 1:  # 山峦
        s.append(f'<polygon points="0,{HORIZON} 150,{HORIZON-150} 300,{HORIZON} 460,{HORIZON-205} 640,{HORIZON} 800,{HORIZON-120} 800,{H} 0,{H}" fill="{hue}" opacity="0.9"/>')
        s.append(f'<polygon points="0,{HORIZON} 230,{HORIZON-90} 470,{HORIZON} 660,{HORIZON-130} 800,{HORIZON} 800,{H} 0,{H}" fill="{hue}" opacity="0.55"/>')
    elif variant == 2:  # 沙丘
        s.append(f'<path d="M0,{HORIZON} C180,{HORIZON-120} 320,{HORIZON-30} 520,{HORIZON-150} C650,{HORIZON-220} 740,{HORIZON-120} 800,{HORIZON-170} L800,{H} L0,{H} Z" fill="{hue}" opacity="0.85"/>')
        s.append(f'<path d="M0,{HORIZON+30} C200,{HORIZON-40} 380,{HORIZON+40} 560,{HORIZON-30} C700,{HORIZON-80} 760,{HORIZON+10} 800,{HORIZON-20} L800,{H} L0,{H} Z" fill="{hue}" opacity="0.5"/>')
    elif variant == 3:  # 穹顶 / 拱
        for i,(cx,r) in enumerate([(150,90),(340,120),(560,80),(720,100)]):
            base = HORIZON + 70
            s.append(f'<path d="M{cx-r},{base} A{r},{r} 0 0 1 {cx+r},{base} Z" fill="{hue}" opacity="0.9"/>')
            s.append(f'<rect x="{cx-r}" y="{base}" width="{2*r}" height="40" fill="{hue}" opacity="0.9"/>')
        s.append(f'<rect x="0" y="{HORIZON+110}" width="800" height="{H-(HORIZON+110)}" fill="{hue}" opacity="0.45"/>')
    elif variant == 4:  # 棕榈 + 小岛
        s.append(f'<ellipse cx="400" cy="{HORIZON+60}" rx="360" ry="70" fill="{hue}" opacity="0.85"/>')
        for tx in (300, 520):
            s.append(f'<rect x="{tx-5}" y="{HORIZON-110}" width="10" height="170" fill="{hue}" opacity="0.95"/>')
            for a in range(-60, 61, 30):
                rad = math.radians(a)
                ex = tx + 95*math.sin(rad); ey = HORIZON-110 - 70*math.cos(rad)
                s.append(f'<path d="M{tx},{HORIZON-110} Q{(tx+ex)/2},{HORIZON-180} {ex:.0f},{ey:.0f}" stroke="{hue}" stroke-width="9" fill="none" opacity="0.95" stroke-linecap="round"/>')
    elif variant == 5:  # 波纹
        for i,y in enumerate((HORIZON, HORIZON+45, HORIZON+95)):
            s.append(f'<path d="M0,{y} C160,{y-34} 300,{y+34} 460,{y} C620,{y-34} 760,{y+34} 800,{y}" stroke="{hue}" stroke-width="10" fill="none" opacity="{0.9-0.18*i}"/>')
        s.append(f'<rect x="0" y="{HORIZON+150}" width="800" height="{H-(HORIZON+150)}" fill="{hue}" opacity="0.4"/>')
    else:  # 6: 山脊 + 金色落日
        s.append(f'<circle cx="540" cy="{HORIZON-60}" r="62" fill="#cda35c"/>')
        s.append(f'<polygon points="0,{HORIZON} 180,{HORIZON-110} 360,{HORIZON-40} 540,{HORIZON-150} 720,{HORIZON-50} 800,{HORIZON-110} 800,{H} 0,{H}" fill="{hue}" opacity="0.9"/>')
    return "".join(s)

def make_svg(hue, variant):
    sky1, sky2 = "#efe7d6", "#e3d6bd"
    inner = silhouette(variant, hue)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="placeholder">
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="{sky1}"/><stop offset="1" stop-color="{sky2}"/>
</linearGradient></defs>
<rect width="{W}" height="{H}" fill="url(#sky)"/>
<circle cx="200" cy="140" r="46" fill="#cda35c" opacity="0.5"/>
<rect x="0" y="{HORIZON}" width="{W}" height="{H-HORIZON}" fill="#d8c9ac"/>
<rect x="0" y="{HORIZON}" width="{W}" height="4" fill="#b0823c" opacity="0.7"/>
{inner}
</svg>'''

def main():
    # 仅覆盖 rewriting 6 个目的地画廊引用的 -2..-7（不批量删文件）
    count = 0
    for dest, hue in HUE.items():
        for v in range(1, 7):
            fn = os.path.join(OUT, f"{dest}-{v+1}.svg")  # 画廊引用 -2..-7
            with open(fn, "w", encoding="utf-8") as fh:
                fh.write(make_svg(hue, v))
            count += 1
    print(f"generated {count} warm placeholders")

if __name__ == "__main__":
    main()
