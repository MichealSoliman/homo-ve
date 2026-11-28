from bs4 import BeautifulSoup
import re

with open('services/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

soup = BeautifulSoup(html, 'html.parser')
grid = soup.find('main', class_='services-grid')

cards = grid.find_all('div', class_='service-card')
print(f'Found {len(cards)} cards')

# Map cards by their primary link or title
card_map = {}
for c in cards:
    a = c.find('a', class_='read-more')
    href = a['href'] if a and 'href' in a.attrs else ''
    card_map[href] = c

order_group1 = [
    '/best-furniture-moving-company-jeddah/',
    '/services/moving-home-furniture/',
    '/furniture-moving-inside-jeddah/',
    '/services/moving-office-furniture/',
    '/services/instant-furniture-moving/',
    '/services/moving-furniture-between/'
]

order_group2 = [
    '/services/furniture-disassembly-assembly/',
    '/furniture-packing-in-jeddah/',
    '/services/skilled-technical-labor/',
    '/services/specialized-office-moving-labor/'
]

order_group3 = [
    '/dyna-furniture-moving-jeddah/',
    '/bedroom-moving-in-jeddah/',
    '/appliance-moving-in-jeddah/',
    '/heavy-furniture-moving-jeddah/'
]

# Clear grid
grid.clear()

# Helper to create header
def make_header(title, subtitle, color):
    h = soup.new_tag('div', attrs={
        'class': 'service-category-header',
        'style': f'grid-column: 1 / -1; margin: 20px 0 10px; padding: 16px 22px; background: #ffffff; border-right: 5px solid {color}; border-radius: 12px; box-shadow: 0 4px 15px rgba(5,9,22,0.04); border: 1px solid #e2e8f0;'
    })
    h2 = soup.new_tag('h2', attrs={'class': 'h5 fw-bold text-dark mb-1'})
    h2.string = title
    p = soup.new_tag('p', attrs={'class': 'text-muted small mb-0'})
    p.string = subtitle
    h.append(h2)
    h.append(p)
    return h

# Group 1
grid.append(make_header('🚚 خدمات النقل السكني والتجاري الميداني', 'نقل المنازل، الفلل، المكاتب، الشحن بين المدن، والنقل الفوري الشامل داخل وخارج جدة', '#ff7300'))
for href in order_group1:
    if href in card_map:
        grid.append(card_map[href])

# Group 2
grid.append(make_header('📦 خدمات الفك والتركيب والتغليف والأيدي العاملة', 'نجارة فك وتركيب المطابخ وغرف النوم، باقات التغليف 5 طبقات، والكوادر الفنية', '#007bff'))
for href in order_group2:
    if href in card_map:
        grid.append(card_map[href])

# Group 3
grid.append(make_header('🚛 الأسطول والقطع التخصصية الثقيلة', 'سيارات دينا مجهزة ومغلقة، نقل غرف النوم، الأجهزة والمكيفات، والخزائن والبيانو', '#10b981'))
for href in order_group3:
    if href in card_map:
        grid.append(card_map[href])

with open('services/index.html', 'w', encoding='utf-8') as f:
    f.write(str(soup))

print('Services grid successfully reordered into 3 logical categories!')
