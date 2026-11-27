import re

SRC = '/dev/shm/braves/'
DST = '/root/braves-v4/'

def fix_nein(html):
    # виправляє: варіант «Nein / No / Ні» мав value="1", а не "3"
    pat = re.compile(r'(name="q\d+"\s+value=")(\d)("[^>]*>(?:(?!</label>).)*?<span>Nein)', re.S)
    def rep(m):
        return m.group(1) + ('1' if m.group(2) == '3' else m.group(2)) + m.group(3)
    out, n = pat.subn(rep, html)
    return out, n

for src, dst in [('discover.html', 'test-ua.html'), ('discover_de_en.html', 'test-de-en.html')]:
    h = open(SRC + src, encoding='utf-8').read()
    h, n = fix_nein(h)
    assert 'advice-engine.js' not in h
    if dst == 'test-de-en.html':
        h = h.replace('<html lang="uk">', '<html lang="de">', 1)
    h = h.replace('</body>', '<script src="assets/advice-engine.js"></script>\n</body>')
    open(DST + dst, 'w', encoding='utf-8').write(h)
    print(dst, 'fixed Nein values:', n, 'size', len(h))
