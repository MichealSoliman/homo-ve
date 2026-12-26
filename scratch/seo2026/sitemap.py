"""Rebuild sitemap.xml from the pages on disk. lastmod = today for pages whose text changed vs HEAD, else last commit date."""
import glob, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
SKIP = {'services/specialized-office-moving-labor', 'best-furniture-moving-company-jeddah', 'furniture-moving-inside-jeddah', 'service-areas/al-malqa', 'service-areas/al-narjis', 'service-areas/al-yasmin', 'service-areas/moving-furniture-al-rimal-district'}
TODAY = '2026-12-26'
git = lambda *a: subprocess.run(['git', *a], capture_output=True, encoding='utf-8').stdout
def text(x):
    x = re.sub(r'<(script|style)\b.*?</\1>', '', x[x.find('<body'):], flags=re.S)
    return ' '.join(re.sub(r'<[^>]+>', ' ', x).split()).replace('هوم موف', 'هوم موڤ')
def entry(f):
    f = f.replace('\\', '/'); d = f[:-len('index.html')].strip('/')
    if d in SKIP: return None
    old = git('show', 'HEAD:' + f)
    mod = TODAY if not old or text(old) != text(open(f, encoding='utf-8').read()) else git('log', '-1', '--format=%cs', '--', f).strip()
    return ('https://homo-ve.com/' + (d + '/' if d else ''), mod)
with ThreadPoolExecutor(6) as ex: E = sorted(e for e in ex.map(entry, glob.glob('**/index.html', recursive=True)) if e)
open('sitemap.xml', 'w', encoding='utf-8', newline='\n').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{u}</loc><lastmod>{m}</lastmod></url>\n' for u, m in E) + '</urlset>\n')
print(len(E), 'urls', sum(m == TODAY for _, m in E), 'updated today')
