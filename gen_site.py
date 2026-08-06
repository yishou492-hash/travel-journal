#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成行旅志网站全部 HTML 页面：
   index.html / works/*.html / destinations/*.html
   数据内嵌；跨页链接与图片引用自动生成。"""
import os

BASE = os.path.dirname(os.path.abspath(__file__))
WORKS = os.path.join(BASE, "works")
DEST = os.path.join(BASE, "destinations")
os.makedirs(WORKS, exist_ok=True)
os.makedirs(DEST, exist_ok=True)

# ---------------- 数据 ----------------
AUTHORS = {
    "me":       {"zh": "我的作品", "en": "MY WORKS",        "cls": "sec-me",       "role": "我", "initial": "我",
                 "intro": "我自己走过的地方。不追求打卡，只想把每一处山海、每一段黄昏，原样收进这册子里。"},
    "friend":   {"zh": "朋友的作品", "en": "FRIEND'S WORKS", "cls": "sec-friend",   "role": "友", "initial": "友",
                 "intro": "朋友们寄来的远方。他们比我走得更野，镜头里多了些我到不了的温度与险情。"},
    "together": {"zh": "共同的目的地", "en": "OUR DESTINATIONS", "cls": "sec-together", "role": "共", "initial": "共",
                 "intro": "我们一起出发的旅程。同一片风景，两个人看，便多出一倍的故事。"},
}

DESTS = [
    {"id": "montenegro", "name": "黑山", "sub": "山海之间", "author": "me",
     "lead": "在亚得里亚海的尽头，群山直接坠入海水。黑山用一种近乎沉默的壮美，教会我什么是「地老天荒」。",
     "body": [
        "从科托尔湾出发，盘山公路在断崖与海面之间反复折返。每一次转弯，海的颜色都被重新调过一遍——从墨蓝到松石绿，再到落日下融化的金。",
        "布德瓦的老城墙还留着威尼斯人的砖石，海风把盐粒吹进每一道砖缝。城后的山脊上，野橄榄树在风里站着，像在等一封永远不会到的信。",
        "我们在佩拉斯特的小码头停下。对岸的两座小岛，一座是教堂，一座是修道院，都是先人从海里一点点填出来的——黑山人用几百年，只为在海上留一个祈祷的位置。",
        "离开那晚，湾里起了雾，灯塔的光被揉成毛边。我突然明白，所谓山海之间，不是山与海相接，而是人站在中间，被两边都轻轻接住。"
     ],
     "side": {"国家": "黑山", "最佳季节": "5–9 月", "关键词": "峡湾 · 古城 · 自驾"}},
    {"id": "egypt", "name": "埃及", "sub": "尼罗河畔的黄金时代", "author": "me",
     "lead": "金字塔不是被建造的，是被时间允许留下的。站在吉萨的沙丘上，你会怀疑地平线本身也是人工的。",
     "body": [
        "清晨的尼罗河还在睡，芦苇丛里有鹭鸟起落。沿着河岸往南，神庙的柱廊把阳光切成一道道金色的缝隙，落下几千年的尘埃。",
        "卢克索的西岸，法老的墓室里蓝金两色仍未褪。向导说，最好的旅行不是看尽一切，而是学会在热风里发一会儿呆，让历史从指缝漏过去。",
        "在阿斯旺，努比亚人把房子刷成蓝与橙，屋顶上画着鳄鱼。他们递来一杯加了肉桂的茶，说：『沙漠教会我们的，是等。』",
        "夜里我们坐船回酒店，河面静得能听见桨声的回声。对岸城市的灯一盏盏熄了，只有星空不肯退场——那才是埃及真正的穹顶。"
     ],
     "side": {"国家": "埃及", "最佳季节": "10–4 月", "关键词": "金字塔 · 尼罗河 · 神庙"}},
    {"id": "indonesia", "name": "印尼", "sub": "众神之岛", "author": "me",
     "lead": "巴厘不是岛屿，是一整套活着的世界观。寺庙的香灰、稻田的阶梯、海浪的节拍，都按神的日程运转。",
     "body": [
        "乌布的梯田在晨雾里泛着青绿，农人赤脚走过，把供品摆上田埂。他们相信，稻米是有灵魂的，收割之前，要先以歌舞道歉。",
        "往北到罗威纳，黑色的沙滩上，海龟在月光里上岸。向导关掉头灯，世界只剩浪声和龟甲摩擦沙子的细响。",
        "阿贡火山在云后呼吸。当地人说，这座山不能直视——不是因为它太高，而是因为它在看你。我们绕着山脚走，把敬畏留在身后。",
        "离开前夜，村口庙会。锣鼓声里，孩子们戴着面具跳舞，香灰落满肩头。我忽然觉得，所谓众神之岛，神其实一直坐在人群里。"
     ],
     "side": {"国家": "印度尼西亚", "最佳季节": "4–10 月", "关键词": "梯田 · 火山 · 海岛"}},
    {"id": "damascus", "name": "大马士革", "sub": "时光之城", "author": "friend",
     "lead": "朋友从叙利亚寄来一张明信片，背面只写：『这里的时间，是叠在一起的。』",
     "body": [
        "大马士革的哈米迪耶市集仍是那个样子：黄铜灯、玫瑰水、杏仁糖的甜香，在拱廊下挤成一股暖流。讨价还价声里，时间被拉得很慢。",
        "倭马亚清真寺的庭院里，鸽子落满大理石，孩子们在喷泉边追逐。宗教与日常在这里不打架，只是并排坐在同一张长椅上。",
        "直街（Straight Street）从罗马一直通到今天。朋友说，最动人的不是建筑，是废墟旁边照常营业的咖啡馆——生活从不为灾难暂停。",
        "离开时天快黑了，朋友在老城门按下快门。他说，大马士革见过太多兴衰，所以它不慌，也不解释，只是把每一层时光都好好收着。"
     ],
     "side": {"国家": "叙利亚", "最佳季节": "3–5 月", "关键词": "市集 · 清真寺 · 老城"}},
    {"id": "maldives", "name": "马尔代夫", "sub": "蓝色之上", "author": "friend",
     "lead": "朋友说，马尔代夫教会她一件事——海可以蓝到让人忘记语言。",
     "body": [
        "水飞降落在环礁中央，舷窗外是一片被珊瑚圈住的泻湖。住进水上屋的当晚，潮水就在脚下一米处呼吸，像睡在浪的胸口。",
        "浮潜时遇见海龟，它不躲，只是慢悠悠地看你一眼，然后把整片蓝都让给你。珊瑚丛里，小丑鱼在海葵中进进出出，像在串门。",
        "傍晚的沙洲上，只够摆两张椅子看日落。朋友说，这里没有信号，也没有日程，只有潮水替你记着时间。",
        "最后一晚我们夜泳。手电光下，浮游生物在指间炸开成蓝色的星点。原来大海的浪漫是会发光的——只是平时不肯给你看。"
     ],
     "side": {"国家": "马尔代夫", "最佳季节": "11–4 月", "关键词": "泻湖 · 浮潜 · 日落"}},
    {"id": "iran", "name": "伊朗", "sub": "波斯之蓝", "author": "friend",
     "lead": "伊斯法罕半天下。朋友用这句古谚，把我骗去了一整个秋天。",
     "body": [
        "伊玛目广场大到能装下一座城市。清真寺的穹顶铺满蓝釉，阳光打上去，整面墙像一片流动的海洋，连影子都带着弧度。",
        "巴扎里，铜匠敲打的声音从清晨响到黄昏。一盏茶、一块馕，店主能跟你聊一下午——伊朗人的好客，是不让你有付钱的机会。",
        "设拉子的夜，诗人哈菲兹的墓园里有人低声念诗。朋友说，伊朗的蓝不是颜色，是一种教养——对陌生人，也对手艺，都留着余地。",
        "离开那天又下起雨。朋友撑着伞送我到车站，说：『你记住的伊朗，会比新闻里的真。』车开远了，他还站在蓝瓷砖的拱门底下。"
     ],
     "side": {"国家": "伊朗", "最佳季节": "3–5 月, 9–11 月", "关键词": "清真寺 · 穹顶 · 诗歌"}},
    {"id": "uk", "name": "英国", "sub": "雾与绿", "author": "together",
     "lead": "和友人同行的英国，是雾里的一抹绿，和永不结束的下午茶。",
     "body": [
        "伦敦的雾散得很慢，泰晤士河两岸的石头因此显得更旧、也更温柔。我们沿着南岸走到塔桥，雨说下就下，说停就停。",
        "大英博物馆里，友人停在罗塞塔石碑前良久。她说，看别人的历史，最怕的不是惊叹，而是忽然想起自己的来处。",
        "往北到湖区，华兹华斯的山毛榉还在。友人说，英国的绿不是一种，是一百种——每一种都刚好够你想起一句诗。",
        "归程的火车上，窗外是连绵的矮丘和羊群。我们谁也没说话，只是把热茶递过去又递回来。英国的安静，原来是可以分享的。"
     ],
     "side": {"国家": "英国", "最佳季节": "5–9 月", "关键词": "雾都 · 湖区 · 庄园"}},
    {"id": "iceland", "name": "冰岛", "sub": "与风同行", "author": "together",
     "lead": "在冰岛，风是第四个旅伴——它不商量，也不告别。",
     "body": [
        "从雷克雅未克往东，公路两边是黑曜石般的熔岩原，上面覆着一层薄薄的苔藓，绿得近乎不真实。",
        "间歇泉准时喷起，像大地在深呼吸。我们站在安全距离外，看那柱热水升到半空，又散成一片彩虹般的雾。",
        "维克镇的黑沙滩上，玄武岩柱像被谁整齐码好。海浪拍上来，碎成白色的沫——大西洋在这头，显得格外用力。",
        "我们在镇外等了一场北极光。绿光在头顶扭动时，友人说，原来『壮观』这个词，是用来堵住话头的。那一晚，我们谁都没再说话。"
     ],
     "side": {"国家": "冰岛", "最佳季节": "6–8 月(极昼) / 9–3 月(极光)", "关键词": "火山 · 冰川 · 极光"}},
    {"id": "switzerland", "name": "瑞士", "sub": "阿尔卑斯来信", "author": "together",
     "lead": "瑞士把山整理得像一封措辞得体的信：每个转弯都给你留好惊叹的空行。",
     "body": [
        "少女峰的齿轨火车攀过雪线，车窗外的云从脚下漫上来。车厢里有人轻声惊叹，又很快安静——美到一定程度，是会让人屏息的。",
        "山间小村的钟声，按着和牛奶一样准时的节奏敲。奶牛脖上的铃铛，在草坡上叮当成一首没有乐谱的歌。",
        "因特拉肯的湖边，我们坐了一下午。湖水绿得像被过滤过，倒映的雪山一动不动，仿佛连时间也愿意在此停泊。",
        "归途的金色山口列车，把湖泊、峡谷、小镇一一串起。友人说，瑞士的美有点不好意思——它太完美了，完美到让人想道歉。"
     ],
     "side": {"国家": "瑞士", "最佳季节": "6–9 月(徒步) / 12–3 月(滑雪)", "关键词": "阿尔卑斯 · 湖泊 · 火车"}},
]
BY_ID = {d["id"]: d for d in DESTS}
ORDER = [d["id"] for d in DESTS]

# ---------------- 通用片段 ----------------
FONT_LINK = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
             '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
             '<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@400;600;700&family=Noto+Sans+SC:wght@400;500&display=swap" rel="stylesheet">')

def head(title, css, js):
    return (f'<!DOCTYPE html>\n<html lang="zh-CN">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>{title}</title>\n{FONT_LINK}\n'
            f'<link rel="stylesheet" href="{css}">\n</head>\n')

def topnav(css_rel):
    sub = css_rel == "../assets/css/style.css"
    home = "../index.html" if sub else "index.html"
    w = "../works/" if sub else "works/"
    return (f'<div class="topnav"><div class="wrap"><a class="brand" href="{home}">行旅志</a>'
            f'<nav><a href="{home}">首页</a>'
            f'<a href="{w}me.html">我的作品</a>'
            f'<a href="{w}friend.html">朋友的作品</a>'
            f'<a href="{w}together.html">共同的目的地</a></nav></div></div>')

def foot():
    return ('<footer class="foot"><div class="wrap"><div class="zh">行旅志</div>'
            'TRAVEL JOURNAL · 一本关于远方的册子 · 图片为占位示意，可替换为真实照片</div></footer>')

def card(d, num, rel):
    return (f'<a class="card reveal" href="{rel}destinations/{d["id"]}.html">'
            f'<div class="thumb"><img loading="lazy" src="{rel}assets/covers/{d["id"]}-2.svg" alt="{d["name"]}">'
            f'<span class="num">{num:02d}</span></div>'
            f'<h3>{d["name"]}</h3>'
            f'<div class="sub">{d["sub"]}</div>'
            f'<p>{d["lead"]}</p></a>')

# ---------------- 首页 ----------------
def render_index():
    secs = ""
    for key in ("me", "friend", "together"):
        a = AUTHORS[key]
        ids = [d["id"] for d in DESTS if d["author"] == key]
        cards = "".join(card(BY_ID[i], n+1, "") for n, i in enumerate(ids))
        secs += (f'<section class="section {a["cls"]} reveal"><div class="wrap">'
                 f'<div class="head"><div><div class="eyebrow">{a["en"]}</div>'
                 f'<h2>{a["zh"]}</h2></div>'
                 f'<a class="more" href="works/{key}.html">全部 →</a></div>'
                 f'<div class="grid">{cards}</div></div></section>')

    # 目录
    toc = ""
    for key in ("me", "friend", "together"):
        a = AUTHORS[key]
        items = "".join(f'<li><a href="destinations/{i}.html">{BY_ID[i]["name"]} · {BY_ID[i]["sub"]}</a><span class="pg">{n+1:02d}</span></li>'
                        for n, i in enumerate([d["id"] for d in DESTS if d["author"] == key]))
        toc += f'<div><div class="col-title" style="color:var(--c)">{a["zh"]}</div><ul>{items}</ul></div>'

    cov = BY_ID["montenegro"]
    html = (head("行旅志 · 旅行合集", "assets/css/style.css", "assets/js/main.js")
            + '<body>\n'
            + topnav("assets/css/style.css")
            + '<header class="masthead"><div class="wrap">'
            + '<div class="eyebrow">旅行合集 · TRAVEL JOURNAL</div>'
            + '<div class="zh">行旅志</div>'
            + '<div class="en">A Collection of Journeys, Near and Far</div>'
            + '<div class="meta"><span>VOL.07</span><span>2026 夏</span><span>第 9 处远方</span></div>'
            + '</div></header>\n'
            # 封面主打
            + '<div class="wrap"><div class="cover reveal">'
            + f'<div class="frame"><span class="tag">本期主打 · COVER</span>'
            + f'<img loading="lazy" src="assets/covers/{cov["id"]}-1.svg" alt="{cov["name"]}"></div>'
            + '<div><div class="eyebrow" style="color:var(--accent)">'+cov["sub"]+'</div>'
            + f'<h2>{cov["name"]}</h2>'
            + f'<p>{cov["lead"]}</p>'
            + f'<a class="read" href="destinations/{cov["id"]}.html">阅读手记 →</a></div></div></div>\n'
            # 目录
            + '<div class="wrap"><div class="toc reveal"><h3>目录 · CONTENTS</h3>'
            + f'<div class="cols">{toc}</div></div></div>\n'
            + secs
            # 关于
            + '<div class="wrap"><div class="about reveal"><div class="eyebrow">关于 · ABOUT</div>'
            + '<h2>三个人，一本册子</h2><div class="authors">'
            + ''.join(f'<div class="author a-{k}"><div class="avatar">{AUTHORS[k]["initial"]}</div>'
                      f'<div class="role">{AUTHORS[k]["role"]}</div><h4>{AUTHORS[k]["zh"]}</h4>'
                      f'<p>{AUTHORS[k]["intro"]}</p></div>' for k in ("me","friend","together"))
            + '</div></div></div>\n'
            + foot()
            + '<script src="assets/js/main.js"></script>\n</body></html>')
    with open(os.path.join(BASE, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)

# ---------------- 作者页 ----------------
def render_works(key):
    a = AUTHORS[key]
    ids = [d["id"] for d in DESTS if d["author"] == key]
    cards = "".join(card(BY_ID[i], n+1, "../") for n, i in enumerate(ids))
    html = (head(f'行旅志 · {a["zh"]}', "../assets/css/style.css", "../assets/js/main.js")
            + '<body>\n' + topnav("../assets/css/style.css")
            + f'<div class="wrap"><div class="works-hero {a["cls"]} reveal">'
            + f'<div class="eyebrow">{a["en"]}</div><h1>{a["zh"]}</h1><p>{a["intro"]}</p></div></div>'
            + f'<div class="wrap"><section class="section {a["cls"]}" style="border:0;padding-top:30px">'
            + f'<div class="grid">{cards}</div></section></div>'
            + foot() + '<script src="../assets/js/main.js"></script>\n</body></html>')
    with open(os.path.join(WORKS, f"{key}.html"), "w", encoding="utf-8") as f:
        f.write(html)

# ---------------- 目的地详情页 ----------------
def render_dest(d):
    a = AUTHORS[d["author"]]
    nxt = BY_ID[ORDER[(ORDER.index(d["id"]) + 1) % len(ORDER)]]
    body_html = "".join(f"<p>{p}</p>" for p in d["body"])
    side_html = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in d["side"].items())
    def gallery(gtag, gno, nums):
        figs = "".join(
            f'<figure><div class="ph"><img loading="lazy" src="../assets/covers/{d["id"]}-{n}.svg" alt="{d["name"]} 图集{n}"></div>'
            f'<figcaption>{d["name"]} · 图 {n}</figcaption></figure>' for n in nums)
        return (f'<div class="gallery-section reveal"><div class="ghead">'
                f'<span class="no">{gtag}</span><h3>图集 {gtag}</h3></div>'
                f'<div class="gallery">{figs}</div></div>')
    html = (head(f'行旅志 · {d["name"]} · {d["sub"]}', "../assets/css/style.css", "../assets/js/main.js")
            + '<body class="'+a["cls"]+'">\n' + topnav("../assets/css/style.css")
            + f'<div class="wrap"><div class="dest-hero {a["cls"]} reveal">'
            + f'<div class="crumb"><a href="../index.html">首页</a> / <a href="../works/{d["author"]}.html">{a["zh"]}</a> / {d["name"]}</div>'
            + f'<div class="eyebrow">{a["zh"]} · {a["en"]}</div>'
            + f'<h1>{d["name"]}</h1><div class="subtitle">{d["sub"]}</div>'
            + f'<div class="coverimg"><img loading="lazy" src="../assets/covers/{d["id"]}-1.svg" alt="{d["name"]} 封面"></div></div></div>'
            + f'<div class="wrap"><div class="dest-body {a["cls"]} reveal">'
            + f'<div><p class="lead">{d["lead"]}</p>{body_html}</div>'
            + f'<dl class="side"><dt>档案</dt><dd></dd>{side_html}</dl></div></div>'
            + f'<div class="wrap">'
            + gallery("A", "A", [2,3,4])
            + gallery("B", "B", [5,6,7])
            + '</div>'
            + f'<div class="wrap"><div class="next-dest {a["cls"]} reveal">下一段旅程 · '
            + f'<a href="{nxt["id"]}.html">{nxt["name"]} · {nxt["sub"]} →</a></div></div>'
            + foot() + '<script src="../assets/js/main.js"></script>\n</body></html>')
    with open(os.path.join(DEST, f'{d["id"]}.html'), "w", encoding="utf-8") as f:
        f.write(html)

# ---------------- 执行 ----------------
render_index()
for k in AUTHORS:
    render_works(k)
for d in DESTS:
    render_dest(d)
print("HTML 页面生成完成：index + 3 works + 9 destinations")
