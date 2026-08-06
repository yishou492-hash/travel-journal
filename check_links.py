import os, re, sys

root = os.path.dirname(os.path.abspath(__file__))
href_pat = re.compile(r'href="([^"]+)"')
src_pat = re.compile(r'src="([^"]+)"')
broken = 0
checked = 0

for dp, dn, fn in os.walk(root):
    dn[:] = [d for d in dn if d not in ('assets', '.git', '.workbuddy') and not d.startswith('.')]
    for f in fn:
        if not f.endswith('.html'):
            continue
        p = os.path.join(dp, f)
        with open(p, encoding='utf-8') as fh:
            txt = fh.read()
        for m in href_pat.finditer(txt):
            tgt = m.group(1)
            if tgt.startswith('http') or tgt.startswith('#') or tgt.startswith('mailto'):
                continue
            rel = os.path.normpath(os.path.join(dp, tgt))
            checked += 1
            if not os.path.exists(rel):
                print('BROKEN LINK', p, '->', tgt)
                broken += 1
        for m in src_pat.finditer(txt):
            tgt = m.group(1)
            if tgt.startswith('http') or tgt.startswith('data:'):
                continue
            rel = os.path.normpath(os.path.join(dp, tgt))
            checked += 1
            if not os.path.exists(rel):
                print('BROKEN IMG', p, '->', tgt)
                broken += 1

print(f'Checked {checked} refs, {broken} broken.')
sys.exit(1 if broken else 0)
