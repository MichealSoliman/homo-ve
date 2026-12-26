import sys, os
sys.path.insert(0, os.path.dirname(__file__)); sys.dont_write_bytecode = True
import engine, districts, regions, cities_services, wave2, wave3
open('css/area.css', 'w', encoding='utf-8', newline='\n').write(engine.CSS.group(1).strip().replace('.content-box h3 {', '.content-box h3:not(.accordion-header) {') + '\n')
pages = districts.PAGES + regions.PAGES + cities_services.PAGES + wave2.PAGES + wave3.PAGES
for p in pages:
    engine.build(p)
    if len(p['title']) > 68 or not 110 <= len(p['desc']) <= 165: print('len', p['url'], len(p['title']), len(p['desc']))
print(len(pages), 'pages')
