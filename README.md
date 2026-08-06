# 行旅志 · 旅行合集网站

一个中文杂志风格的旅行合集网站，展示「我的作品」「朋友的作品」与「共同的目的地」，每篇目的地手记都配有两组图集。

## 文件结构

```text
travel-journal/
├─ index.html             首页(刊头、封面主打、目录、三个栏目、关于)
├─ works/
│  ├─ me.html             我的作品(黑山 · 埃及 · 印尼)
│  ├─ friend.html         朋友的作品(大马士革 · 马尔代夫 · 伊朗)
│  └─ together.html       共同的目的地(英国 · 冰岛 · 瑞士)
├─ destinations/          目的地详情页(正文 + 两组图集)
│  ├─ montenegro.html     黑山 · 山海之间
│  ├─ egypt.html          埃及 · 尼罗河畔的黄金时代
│  ├─ indonesia.html      印尼 · 众神之岛
│  ├─ damascus.html       大马士革 · 时光之城
│  ├─ maldives.html       马尔代夫 · 蓝色之上
│  ├─ iran.html           伊朗 · 波斯之蓝
│  ├─ uk.html             英国 · 雾与绿
│  ├─ iceland.html        冰岛 · 与风同行
│  └─ switzerland.html    瑞士 · 阿尔卑斯来信
├─ assets/
│  ├─ css/style.css       杂志风视觉系统
│  ├─ js/main.js          滚动渐现 + 图集灯箱
│  └─ covers/             目的地素材(每个目的地 7 张 SVG：封面1 + 图集A 3 + 图集B 3)
├─ gen_covers.py          生成 SVG 占位图的脚本
├─ gen_site.py            生成全部 HTML 页面的脚本
└─ README.md
```

## 如何预览

直接用浏览器打开 `index.html` 即可，无需安装任何东西。

若想用本地服务器预览（避免某些浏览器对 `file://` 的限制）：

```bash
cd travel-journal
python -m http.server 8099
# 然后浏览器访问 http://localhost:8099
```

## 说明

- 标题与正文字体使用 Google Fonts 的 Noto Serif SC / Noto Sans SC；若离线或网络受限，会自动回退到系统的中文衬线 / 黑体，不影响阅读。
- 封面与图集目前为**抽象风格 SVG 占位图**（按每个目的地的调色板生成），可直接替换为真实照片，见下文。

## 如何换成你的真实内容

### 1. 替换照片

每个目的地的封面与图集对应 `assets/covers/` 下的一组文件，例如黑山对应：

- `montenegro-1.svg` — 详情页大封面(宽幅)
- `montenegro-2.svg` ~ `montenegro-4.svg` — 图集 A(三张)
- `montenegro-5.svg` ~ `montenegro-7.svg` — 图集 B(三张)

把同名图片(JPG / PNG 均可)覆盖进去即可，文件名保持不变，网站会自动使用新图片。图片建议比例：

- 封面:约 16:9(如 1600×900)
- 图集:约 4:3(如 1200×900)

> 提示：替换时请保留原文件名（连同 `.svg` 扩展名也一并改为 `.jpg` / `.png` 的话，需同步修改 HTML 里的引用；最简单的方式是仍用 `.svg` 文件名，但把文件换成你的 JPG/PNG——这不行，扩展名需匹配。建议直接改 HTML 引用的扩展名，或用同名 `.jpg` 并改引用）。

### 2. 修改名字与介绍

打开 `index.html`，搜索「我的作品」「朋友的作品」「共同的目的地」：

- 头像旁的名字(「我」「友」「共」)可改为真实姓名；
- 「关于」栏目的作者一栏可改为真实名字；
- 三个作者页 `works/me.html`、`works/friend.html`、`works/together.html` 里的介绍文字可自由改写。

### 3. 增加或删减目的地

- 新目的地:复制 `destinations/` 下任意一个页面，修改正文、图片链接与标题，再在首页目录与对应作者页加入卡片链接；
- 删减目的地:删除页面文件，并在首页目录、作者页中移除对应卡片。
- 每个详情页有两组图集(「图集 A」「图集 B」)，每组三张；想再加一组，复制一组 `<section class="gallery-section">` 即可。

## 风格调整

杂志的主色调在 `assets/css/style.css` 顶部的 `:root` 中定义，可以修改：

- `--paper` 纸张底色
- `--ink` 文字墨色
- `--accent` 强调红(我的作品)
- `--green` 朋友栏目的强调绿
- `--blue` 共同目的地的强调蓝
- `--serif` 标题衬线字体
