import os

root = r"C:\Users\15870\WorkBuddy\2026-08-05-10-36-12\travel-journal"

# 1) CSS
css_path = os.path.join(root, "assets", "css", "style.css")
css = open(css_path, encoding="utf-8").read()
if "--gold" not in css:
    css = css.replace(
        "  --blue:       #2b5d8a;  /* 共同的目的地 · 强调蓝 */",
        "  --blue:       #2b5d8a;  /* 共同的目的地 · 强调蓝 */\n  --gold:       #b88a53;  /* 致意 · 记忆金 */",
    )
tribute_css = """
.sec-tribute { --c: var(--gold); background: var(--paper-2); text-align: center; }
.sec-tribute .head { justify-content: center; }
.sec-tribute .head h2 { margin-bottom: 4px; }
.tribute-lead { color: var(--muted); font-size: 18px; font-family: var(--serif); margin: 0 0 42px; }
.tribute-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 50px; max-width: 860px; margin: 0 auto; }
.tribute-card { cursor: default; }
.tribute-card .portrait {
  width: 168px; height: 168px; margin: 0 auto 20px;
  border-radius: 50%; overflow: hidden;
  border: 7px solid var(--paper);
  box-shadow: 0 10px 32px rgba(0,0,0,.12);
  transition: transform .5s ease, box-shadow .5s ease;
}
.tribute-card:hover .portrait { transform: translateY(-4px); box-shadow: 0 16px 42px rgba(0,0,0,.16); }
.tribute-card .portrait img { width: 100%; height: 100%; object-fit: cover; }
.tribute-card h4 { font-family: var(--serif); font-size: 23px; margin: 0 0 6px; letter-spacing: .04em; }
.tribute-card p { color: var(--muted); font-size: 14.5px; margin: 0; }
"""
if ".sec-tribute" not in css:
    css = css.replace(
        ".section.sec-friend, .section.sec-together { background: var(--paper-2); }",
        ".section.sec-friend, .section.sec-together { background: var(--paper-2); }" + tribute_css,
    )
media_tail = css.split("@media (max-width: 880px)", 1)[1]
if ".tribute-grid" not in media_tail:
    css = css.replace(
        "  .about .authors { grid-template-columns: 1fr; gap: 30px; }",
        "  .about .authors { grid-template-columns: 1fr; gap: 30px; }\n  .tribute-grid { grid-template-columns: 1fr; gap: 36px; }",
    )
open(css_path, "w", encoding="utf-8").write(css)
print("CSS updated")

# 2) index.html
idx_path = os.path.join(root, "index.html")
idx = open(idx_path, encoding="utf-8").read()
if "#tribute" not in idx:
    idx = idx.replace(
        '<a href="works/together.html">共同定格</a></nav>',
        '<a href="works/together.html">共同定格</a><a href="#tribute">致意</a></nav>',
    )
if 'id="tribute"' not in idx:
    tribute_html = (
        '<section id="tribute" class="section sec-tribute reveal">'
        '<div class="wrap">'
        '<div class="head"><div><div class="eyebrow">TRIBUTE</div><h2>致意</h2></div></div>'
        '<p class="tribute-lead">致意我的朋友</p>'
        '<div class="tribute-grid">'
        '<div class="tribute-card reveal"><div class="portrait"><img loading="lazy" src="assets/friends/jiyao.jpg" alt="继尧"></div><h4>继尧</h4><p>一起走过山与湖</p></div>'
        '<div class="tribute-card reveal"><div class="portrait"><img loading="lazy" src="assets/friends/zhe.jpg" alt="哲"></div><h4>哲</h4><p>把风装进相册的人</p></div>'
        '<div class="tribute-card reveal"><div class="portrait"><img loading="lazy" src="assets/friends/laochen.jpg" alt="老陈"></div><h4>老陈</h4><p>海边长椅上的黄昏</p></div>'
        '</div>'
        '</div>'
        '</section>'
    )
    idx = idx.replace('<footer class="foot">', tribute_html + '<footer class="foot">')
open(idx_path, "w", encoding="utf-8").write(idx)
print("index.html updated")

# 3) verify
missing = []
for p in ["assets/friends/jiyao.jpg", "assets/friends/zhe.jpg", "assets/friends/laochen.jpg"]:
    if not os.path.exists(os.path.join(root, p)):
        missing.append(p)
print("missing friend imgs:", missing or "none")
