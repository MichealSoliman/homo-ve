"""Page builder shared by the content files in this folder. Run build.py from the site root."""
import json, os, re, html

SITE = 'https://homo-ve.com'
TODAY = '2026-12-26'
SRC = open('service-areas/hayu-alfayhaa/index.html', encoding='utf-8').read()
HEADER = SRC[SRC.index('<!-- Header / Navbar -->'):SRC.index('<!-- Hero Section -->')]
FOOTER = SRC[SRC.index('<!-- Footer -->'):]
FOOTER = re.sub(r'<span>جدة – [^<]*</span>', '<span>جدة – المملكة العربية السعودية</span>', FOOTER)
CSS = re.search(r'<style>(.*?)</style>', SRC, re.S)
ANALYTICS = re.search(r'<script src="https://stats[^\n]*</script>', SRC).group(0)

def esc(s): return html.escape(s, quote=True)
def strip(s): return re.sub(r'<[^>]+>', '', s)
def link(url, text): return f'<a href="{url}" class="text-primary fw-bold">{text}</a>'

def inline(s):
    s = re.sub(r'\[([^\]]+)\]\((/[^)]*)\)', lambda m: link(m[2], m[1]), s)
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)

def block(b):
    if isinstance(b, str):
        if b.startswith('### '): return f'<h3>{inline(b[4:])}</h3>'
        return f'<p>{inline(b)}</p>'
    if isinstance(b, list):
        return '<ul>' + ''.join(f'<li>{inline(i)}</li>' for i in b) + '</ul>'
    if isinstance(b, tuple) and b[0] == 'ol':
        return '<ol>' + ''.join(f'<li class="mb-2">{inline(i)}</li>' for i in b[1:]) + '</ol>'
    head, *rows = b  # table
    return ('<div class="table-responsive"><table class="table table-bordered table-custom bg-white"><thead><tr>'
            + ''.join(f'<th scope="col">{h}</th>' for h in head) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in rows)
            + '</tbody></table></div>')

def faq_html(faq):
    out = ''
    for i, (q, a) in enumerate(faq, 1):
        out += f'''<div class="accordion-item mb-2">
<h3 class="accordion-header"><button class="accordion-button{'' if i == 1 else ' collapsed'} fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#q{i}" aria-expanded="{'true' if i == 1 else 'false'}" aria-controls="q{i}">{q}</button></h3>
<div id="q{i}" class="accordion-collapse collapse{' show' if i == 1 else ''}" data-bs-parent="#faqAcc"><div class="accordion-body">{inline(a)}</div></div>
</div>'''
    return f'<section id="faq" class="content-box"><h2>أسئلة شائعة</h2><div class="accordion" id="faqAcc">{out}</div></section>'

def header(p):
    """Highlight the menu item of the page's own section."""
    h = HEADER.replace('nav-link text-primary', 'nav-link text-dark')
    top = p['parent'][0] if p.get('parent') else p['url']
    return h.replace(f'href="{top}" class="nav-link text-dark', f'href="{top}" class="nav-link text-primary')

def build(p):
    """p: url,title,desc,h1,lead,name,parent(url,name)|None,place,sections[(h2,blocks)],faq,links[(url,text)]"""
    url = SITE + p['url']
    crumbs = [('/', 'الرئيسية')] + ([p['parent']] if p.get('parent') else []) + [(p['url'], p['name'])]
    graph = [
        {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': p['title'], 'description': p['desc'],
         'inLanguage': 'ar-SA', 'dateModified': TODAY, 'isPartOf': {'@id': SITE + '/#website'}, 'breadcrumb': {'@id': url + '#breadcrumb'}},
        {'@type': 'BreadcrumbList', '@id': url + '#breadcrumb', 'itemListElement': [
            {'@type': 'ListItem', 'position': i, 'name': n, 'item': SITE + u} for i, (u, n) in enumerate(crumbs, 1)]},
        {'@type': 'Service', '@id': url + '#service', 'name': p['h1'], 'serviceType': p.get('type', 'نقل عفش وأثاث'), 'url': url,
         'description': p['desc'],
         'provider': {'@type': 'MovingCompany', '@id': SITE + '/#organization', 'name': 'شركة هوم موڤ لنقل العفش بجدة',
                      'url': SITE + '/', 'telephone': '+966592425757', 'image': SITE + '/image/logoo.webp',
                      'address': {'@type': 'PostalAddress', 'addressLocality': 'Jeddah', 'addressRegion': 'Makkah Province', 'addressCountry': 'SA'}},
         'areaServed': [{'@type': 'Place', 'name': n} for n in p['place']]},
        {'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip(inline(a))}} for q, a in p['faq']]}]
    if p.get('article'):
        graph[2] = {'@type': 'BlogPosting', '@id': url + '#article', 'headline': p['h1'], 'description': p['desc'], 'url': url, 'inLanguage': 'ar-SA',
                    'datePublished': TODAY, 'dateModified': TODAY, 'image': SITE + '/image/' + p.get('img', 'moving-home-furniture.webp'),
                    'author': {'@id': SITE + '/#organization'}, 'publisher': {'@type': 'Organization', '@id': SITE + '/#organization', 'name': 'شركة هوم موڤ لنقل العفش بجدة',
                    'url': SITE + '/', 'logo': {'@type': 'ImageObject', 'url': SITE + '/image/logoo.webp'}}, 'mainEntityOfPage': url}
    schema = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, indent=1)
    toc = ''.join(f'<li><a href="#s{i}"><i class="fa-solid fa-chevron-left"></i> {h}</a></li>' for i, (h, _) in enumerate(p['sections'], 1))
    body = ''.join(f'<section id="s{i}" class="content-box"><h2>{h}</h2>{"".join(block(b) for b in bl)}</section>\n'
                   for i, (h, bl) in enumerate(p['sections'], 1))
    links = ''.join(f'<div class="col-md-4 col-sm-6"><a href="{u}" class="d-block p-2 px-3 rounded-3 text-decoration-none border bg-light text-dark h-100 small fw-bold">{t}</a></div>' for u, t in p['links'])
    bc = ''.join(f'<li class="breadcrumb-item"><a href="{u}" class="text-decoration-none text-secondary">{n}</a></li>' for u, n in crumbs[:-1])
    out = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{esc(p['title'])}</title>
    <meta name="description" content="{esc(p['desc'])}">
    <link rel="canonical" href="{url}">
    <meta name="robots" content="index, follow, max-image-preview:large">
    <meta property="og:type" content="{'article' if p.get('article') else 'website'}">
    <meta property="og:title" content="{esc(p['title'])}">
    <meta property="og:description" content="{esc(p['desc'])}">
    <meta property="og:url" content="{url}">
    <meta property="og:image" content="{SITE}/image/{p.get('img', 'moving-home-furniture.webp')}">
    <meta property="og:locale" content="ar_SA">
    <link rel="icon" type="image/webp" href="/image/logoo.webp">
    <link rel="preload" as="font" href="/fonts/Cairo-Bold.woff2" type="font/woff2" crossorigin>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.rtl.min.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    <link rel="stylesheet" href="/css/style.css?v=20261226">
    <link rel="stylesheet" href="/css/area.css">
    <script type="application/ld+json">
{schema}
    </script>
{ANALYTICS}
</head>
<body>
    {header(p)}
    <section class="hero-district text-center">
        <div class="container">
            <h1 class="display-5 fw-black mb-3">{p['h1']}</h1>
            <p class="lead mx-auto mb-4" style="max-width: 780px;">{p['lead']}</p>
            <div class="d-flex flex-wrap justify-content-center gap-3">
                <a href="tel:0592425757" class="btn btn-main btn-lg px-4 py-2 rounded-pill fw-bold"><i class="fa-solid fa-phone me-2"></i> اتصل: 0592425757</a>
                <a href="https://wa.me/966592425757" target="_blank" rel="noopener" class="btn btn-success btn-lg px-4 py-2 rounded-pill fw-bold"><i class="fa-brands fa-whatsapp me-2"></i> أرسل صور العفش واتساب</a>
            </div>
        </div>
    </section>
    <div class="bg-white py-2 border-bottom"><div class="container"><nav aria-label="breadcrumb"><ol class="breadcrumb mb-0 small">{bc}<li class="breadcrumb-item active fw-bold" aria-current="page">{p['name']}</li></ol></nav></div></div>
    <main class="py-5"><div class="container"><div class="row g-4">
        <aside class="col-lg-4 col-xl-3"><div class="toc-box shadow-sm mb-4"><p class="fw-bold text-dark border-bottom pb-2 mb-3">في هذه الصفحة</p><ul class="toc-list">{toc}<li><a href="#faq"><i class="fa-solid fa-chevron-left"></i> أسئلة شائعة</a></li></ul></div></aside>
        <div class="col-lg-8 col-xl-9">
{body}{faq_html(p['faq'])}
            <nav class="content-box" aria-label="صفحات ذات صلة"><h2>صفحات تفيدك</h2><div class="row g-2">{links}</div></nav>
        </div>
    </div></div></main>
{FOOTER}'''
    path = '.' + p['url'] + 'index.html'
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8', newline='\n').write(out)
