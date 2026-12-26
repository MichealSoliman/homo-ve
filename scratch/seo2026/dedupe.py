"""Remove repeated copies of the internal linking block; keeps the first. Every link in a removed copy must survive elsewhere on the page."""
import re, glob, sys
sys.stdout.reconfigure(encoding='utf-8')
def element(x, i, tag):
    d = 0
    for m in re.finditer(rf'<(/?){tag}\b', x[i:]):
        d += -1 if m[1] else 1
        if d == 0: return i + x.index('>', i + m.start()) + 1 - i
for f in glob.glob('**/index.html', recursive=True):
    x = open(f, encoding='utf-8', newline='').read(); spans = []
    for m in re.finditer(r'<(section|div) class="[^"]*internal-linking-network', x):
        spans.append((m.start(), element(x, m.start(), m[1])))
    if len(spans) < 2: continue
    keep = x; removed = 0
    for s, e in reversed(spans[1:]):
        lost = set(re.findall(r'href="([^"]+)"', x[s:e])) - set(re.findall(r'href="([^"]+)"', keep[:s] + keep[e:]))
        if lost: print('  kept a copy, unique links', f, lost); continue
        keep = keep[:s] + keep[e:]; removed += 1
    open(f, 'w', encoding='utf-8', newline='').write(keep); print(f, 'blocks', len(spans), 'removed', removed)
