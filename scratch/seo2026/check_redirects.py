"""Simulates the plain RewriteRule redirects in .htaccess for the URLs Search Console lists."""
import re, csv, os, sys
R = [(re.compile(m[0]), m[1]) for m in re.findall(r'^RewriteRule (\^\S+) (/\S*) \[R=301,L\]', open('.htaccess', encoding='utf-8').read(), re.M) if '$1' not in m[1]]
exists = lambda p: os.path.isfile('.' + p + 'index.html')
def resolve(p):
    hops = 0
    while hops < 5:
        t = next((t for r, t in R if r.search(p.lstrip('/'))), None)
        if not t: return p, hops
        p = t; hops += 1
    return 'LOOP', hops
bad = 0
for u in [r['Top pages'] for r in csv.DictReader(open(sys.argv[1], encoding='utf-8-sig'))] + ['https://homo-ve.com' + p for p in re.findall(r'loc>https://homo-ve.com([^<]*)', open('sitemap.xml', encoding='utf-8').read())]:
    p = u.replace('https://homo-ve.com', ''); t, h = resolve(p)
    if h > 1 or not exists(t if t.endswith('/') else t + '/'): bad += 1; print('BAD', p, t, h)
    if u in open('sitemap.xml').read() and h: print('sitemap URL redirects', p)
print(len(R), 'rules, bad:', bad)
