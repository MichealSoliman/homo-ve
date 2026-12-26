"""Repairs: footer div split by an injected block, dead TOC anchors, layout details, one misleading sentence."""
import re, glob, sys
sys.stdout.reconfigure(encoding='utf-8')
rd = lambda f: open(f, encoding='utf-8', newline='').read()
def wr(f, x): open(f, 'w', encoding='utf-8', newline='').write(x)
for f in glob.glob('**/*.html', recursive=True):
    x = o = rd(f)
    x = re.sub(r'<div class="footer-bottom\s*(<div class="footer-trust-links.*?</div>)\s*text-center mt-5 pt-4" style="([^"]*)">', r'\1\n<div class="footer-bottom text-center mt-5 pt-4" style="\2">', x, flags=re.S)
    ids = set(re.findall(r'\bid="([^"]+)"', x))
    m = re.search(r'<ul class="toc-list">(.*?)</ul>', x, re.S)
    if m and any(h not in ids for h in re.findall(r'href="#([^"]+)"', m[1])):
        i = x.index('<ul', m.start()); a, b = m.span()
        area = x[b:x.index('أحياء قريبة وخدمات تفيدك')] ; n = [0]; items = []
        def h2(q):
            n[0] += 1; t = ' '.join(re.sub(r'<[^>]+>', '', q[2]).split()); items.append((f'sec-{n[0]}', t))
            assert ' id=' not in q[1]; return f'<h2 id="sec-{n[0]}"{q[1]}>{q[2]}</h2>'
        new = re.sub(r'<h2([^>]*)>(.*?)</h2>', h2, area, flags=re.S)
        x = x[:a] + '<ul class="toc-list">' + ''.join(f'<li><a href="#{k}" class="toc-link"><i class="fa-solid fa-chevron-left"></i> <span>{t}</span></a></li>' for k, t in items) + '</ul>' + new + x[b + len(area):]
        x = re.sub(r',\s*"#(service-definition|moving-steps|faq-section)"', lambda q: q[0] if q[1] in set(re.findall(r'\bid="([^"]+)"', x)) else '', x)
        print(f, 'toc', len(items))
    if x != o: wr(f, x)
f = 'blog/dyna-furniture-moving-prices-jeddah/index.html'; x = rd(f)
assert 'نستعرض أدناه تسعيرة تقديرية مفصلة حسب خط السير:' in x
wr(f, x.replace('نستعرض أدناه تسعيرة تقديرية مفصلة حسب خط السير:', 'هذه هي العوامل التي نبني عليها السعر:'))
f = 'css/style.css'; x = rd(f)
wr(f, x.rstrip() + '\n\n/* Pages with the sticky header do not need the fixed-navbar offset */\nbody:has(> .main-header) { padding-top: 0; }\n.fw-black { font-weight: 800 !important; }\n.accordion-item .accordion-header { margin: 0; }\n')
