import os, math

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "assets", "covers")
os.makedirs(OUT, exist_ok=True)

PAL = {
    "australia": ("澳大利亚", dict(sky1="#d9f1f6", sky2="#7fcbd6", sun="#ffe9a8", far="#c45c3e", mid="#a04025", near="#6e2c1a", water="#1f6b8a", ac="#2e7d5b")),
}

def mountains(w, h, base_y, color, peaks, seed=0):
    pts = ["M0,%d" % h]
    n = peaks
    for i in range(n + 1):
        x = w * i / n
        hh = base_y - (0.25 + 0.6 * abs(math.sin(seed * 1.7 + i * 2.3))) * (h - base_y) * 0.9
        pts.append("L%d,%.0f" % (x, hh))
    pts.append("L%d,%d" % (w, h))
    return '<path d="%s Z" fill="%s"/>' % (" ".join(pts), color)

def svg(dest_id, idx, kind, wide):
    zh, p = PAL[dest_id]
    w, h = (1600, 900) if wide else (1200, 900)
    horizon = int(h * 0.62)
    s = []
    s.append('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">' % (w, h, w, h))
    s.append('<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
             '<stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>' % (p["sky1"], p["sky2"]))
    s.append('<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">'
             '<stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs>' % (p["water"], p["mid"]))
    s.append('<rect width="%d" height="%d" fill="url(#sky)"/>' % (w, h))

    if kind == "horizon":
        sx, sy = int(w*0.72), int(h*0.30)
        s.append('<circle cx="%d" cy="%d" r="%d" fill="%s" opacity="0.92"/>' % (sx, sy, int(h*0.11), p["sun"]))
        s.append('<rect y="%d" width="%d" height="%d" fill="url(#sea)"/>' % (horizon, w, h-horizon))
        s.append('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s" opacity="0.25"/>' % (sx, horizon+int((h-horizon)*0.18), int(w*0.05), int((h-horizon)*0.10), p["sun"]))
        s.append(mountains(w, h, int(horizon*0.98), p["far"], 5, seed=idx+1))
    elif kind == "arch":
        s.append('<rect y="%d" width="%d" height="%d" fill="url(#sea)"/>' % (horizon, w, h-horizon))
        base = horizon
        cx = int(w*0.5)
        dome_w = int(w*0.22); dome_h = int(h*0.30)
        s.append('<path d="M%d,%d a%d,%d 0 0 1 %d,0 Z" fill="%s"/>' % (cx-dome_w, base, dome_w, dome_h, dome_w*2, p["near"]))
        s.append('<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (cx-int(dome_w*0.6), base, int(dome_w*1.2), int(h*0.12), p["mid"]))
        for tx in (int(w*0.20), int(w*0.80)):
            s.append('<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (tx-int(w*0.025), int(base-h*0.22), int(w*0.05), int(h*0.22), p["far"]))
            s.append('<polygon points="%d,%d %d,%d %d,%d" fill="%s"/>' % (tx-int(w*0.025), int(base-h*0.22), tx+int(w*0.025), int(base-h*0.22), tx, int(base-h*0.30), p["ac"]))
        s.append('<path d="M%d,%d v-%d a%d,%d 0 0 1 %d,0 v%d Z" fill="%s" opacity="0.85"/>' % (int(w*0.30), base, int(h*0.18), int(w*0.05), int(h*0.09), int(w*0.10), int(h*0.18), p["near"]))
    else:
        s.append('<rect y="%d" width="%d" height="%d" fill="url(#sea)"/>' % (horizon, w, h-horizon))
        s.append(mountains(w, h, int(horizon*1.02), p["far"], 4, seed=idx+3))
        s.append(mountains(w, h, int(horizon*1.12), p["mid"], 5, seed=idx+7))
        s.append(mountains(w, h, int(horizon*1.02), p["near"], 4, seed=idx+3).replace(p["far"], p["near"]))
        s.append(mountains(w, h, int(horizon*1.20), p["near"], 6, seed=idx+11))

    s.append('<rect x="14" y="14" width="%d" height="%d" fill="none" stroke="#ffffff" stroke-opacity="0.35" stroke-width="2"/>' % (w-28, h-28))
    s.append('<text x="34" y="%d" font-family="\'Noto Serif SC\',serif" font-size="%d" fill="#ffffff" opacity="0.9">%s · %02d</text>' % (h-34, int(h*0.05), zh, idx))
    s.append('</svg>')
    return "".join(s)

ORDER = {1: "horizon", 2: "mountain", 3: "horizon", 4: "arch",
         5: "horizon", 6: "arch", 7: "mountain"}

for dest_id, (zh, _) in PAL.items():
    for idx in range(1, 8):
        kind = ORDER[idx]
        wide = (idx == 1)
        svg_text = svg(dest_id, idx, kind, wide)
        fn = "%s-%d.svg" % (dest_id, idx)
        with open(os.path.join(OUT, fn), "w", encoding="utf-8") as f:
            f.write(svg_text)
        print("Generated", fn)
