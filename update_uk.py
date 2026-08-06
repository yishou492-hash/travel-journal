import os, shutil, re

root = r"C:\Users\15870\WorkBuddy\2026-08-05-10-36-12\travel-journal"
src_dir = r"D:\新建文件夹\xwechat_files\wxid_kzn82m6m8nvc22_5662\temp\RWTemp\2026-08\ede60040c07763cf05a91231fb765f4b"
dst_dir = os.path.join(root, "assets", "covers")

mapping = [
    ("d2beb869866cded96111b7f7d1c02dc7.jpg", "uk-real-1.jpg"),
    ("51c9fd025800005b7681df1111e09514.jpg", "uk-real-2.jpg"),
    ("09799490752a5bf271ac850dfc03492b.jpg", "uk-real-3.jpg"),
    ("32141843506ad829e4f9097fb8ea1ece.jpg", "uk-real-4.jpg"),
    ("23fe0ec320a8150234ac3632dabd165c.jpg", "uk-real-5.jpg"),
    ("f8c37629a29145bd725ee66322970e69.jpg", "uk-real-6.jpg"),
    ("b4b11dcd2107a65d58d31c8378f73f6a.jpg", "uk-real-7.jpg"),
    ("d03a62b9641b9a953077ae94de8c639d.jpg", "uk-real-8.jpg"),
]
print("=== 复制英国照片 ===")
for src, dst in mapping:
    s = os.path.join(src_dir, src)
    d = os.path.join(dst_dir, dst)
    if os.path.exists(s):
        shutil.copy2(s, d)
        print(f"  {dst}  {os.path.getsize(d)/1024:.0f}KB")
    else:
        print(f"  MISSING {src}")

# 修改 uk.html
uk_path = os.path.join(root, "destinations", "uk.html")
html = open(uk_path, encoding="utf-8").read()

old_a = '<div class="gallery-section reveal"><div class="ghead"><span class="no">A</span><h3>图集 A</h3></div><div class="gallery"><figure><div class="ph"><img loading="lazy" src="../assets/covers/uk-2.svg" alt="英国 图集2"></div><figcaption>英国 · 图 2</figcaption></figure><figure><div class="ph"><img loading="lazy" src="../assets/covers/uk-3.svg" alt="英国 图集3"></div><figcaption>英国 · 图 3</figcaption></figure><figure><div class="ph"><img loading="lazy" src="../assets/covers/uk-4.svg" alt="英国 图集4"></div><figcaption>英国 · 图 4</figcaption></figure></div></div>'
new_a = '<div class="gallery-section reveal"><div class="ghead"><span class="no">A</span><h3>城与海</h3></div><div class="gallery"><figure><div class="ph"><img loading="lazy" src="../assets/covers/uk-real-1.jpg" alt="伦敦眼下"></div><figcaption>伦敦眼 · 四人同行</figcaption></figure><figure><div class="ph"><img loading="lazy" src="../assets/covers/uk-real-2.jpg" alt="海岸悬崖"></div><figcaption>北爱尔兰 · 海岸悬崖</figcaption></figure><figure><div class="ph"><img loading="lazy" src="../assets/covers/uk-real-3.jpg" alt="海边合影"></div><figcaption>海边 · 与风合影</figcaption></figure></div></div>'
html = html.replace(old_a, new_a)

old_b = '<div class="gallery-section reveal"><div class="ghead"><span class="no">B</span><h3>图集 B</h3></div><div class="gallery"><figure><div class="ph"><img loading="lazy" src="../assets/covers/uk-5.svg" alt="英国 图集5"></div><figcaption>英国 · 图 5</figcaption></figure><figure><div class="ph"><img loading="lazy" src="../assets/covers/uk-6.svg" alt="英国 图集6"></div><figcaption>英国 · 图 6</figcaption></figure><figure><div class="ph"><img loading="lazy" src="../assets/covers/uk-7.svg" alt="英国 图集7"></div><figcaption>英国 · 图 7</figcaption></figure></div></div>'
new_b = '<div class="gallery-section reveal"><div class="ghead"><span class="no">B</span><h3>山与夜</h3></div><div class="gallery"><figure><div class="ph"><img loading="lazy" src="../assets/covers/uk-real-5.jpg" alt="登山"></div><figcaption>湖区 · 手脚并用的山</figcaption></figure><figure><div class="ph"><img loading="lazy" src="../assets/covers/uk-real-4.jpg" alt="演唱会"></div><figcaption>伦敦 · 嘉年华灯海</figcaption></figure><figure><div class="ph"><img loading="lazy" src="../assets/covers/uk-real-6.jpg" alt="酒吧夜晚"></div><figcaption>伦敦夜 · 霓虹与舞步</figcaption></figure></div></div>'
html = html.replace(old_b, new_b)

new_c = '<div class="gallery-section reveal"><div class="ghead"><span class="no">C</span><h3>那些奇怪的瞬间</h3></div><div class="gallery"><figure><div class="ph"><img loading="lazy" src="../assets/covers/uk-real-7.jpg" alt="万圣节面具"></div><figcaption>超市 · 万圣节预演</figcaption></figure><figure><div class="ph"><img loading="lazy" src="../assets/covers/uk-real-8.jpg" alt="反光背心"></div><figcaption>工地参观 · 三人组</figcaption></figure></div></div>'
insert_marker = '</div></div><div class="wrap"><div class="next-dest sec-together reveal">'
html = html.replace(insert_marker, new_c + insert_marker)

# 去掉 footer 占位提示
html = html.replace(' · 图片为占位示意，可替换为真实照片', '')

open(uk_path, "w", encoding="utf-8").write(html)
print("\n=== uk.html 已更新 ===")

refs = re.findall(r'uk-real-\d+\.jpg', html)
print("uk-real 引用:", sorted(set(refs)))
