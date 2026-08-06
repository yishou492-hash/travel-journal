import os, re

root = os.path.dirname(os.path.abspath(__file__))
placeholder = ' · 图片为占位示意，可替换为真实照片'

for dirpath, dirnames, filenames in os.walk(root):
    # skip assets and hidden dirs
    dirnames[:] = [d for d in dirnames if not d.startswith('.') and d not in ('assets',)]
    for fn in filenames:
        if not fn.endswith('.html'):
            continue
        path = os.path.join(dirpath, fn)
        with open(path, 'r', encoding='utf-8') as f:
            text = f.read()
        if placeholder in text:
            new_text = text.replace(placeholder, '')
            with open(path, 'w', encoding='utf-8') as f:
                f.write(new_text)
            print(f'Updated: {os.path.relpath(path, root)}')

print('Done.')
