import re, sys
sys.path.insert(0, 'scratch/seo2026'); from dedupe_lib import element
rd = lambda f: open(f, encoding='utf-8', newline='').read()
def wr(f, x): open(f, 'w', encoding='utf-8', newline='').write(x)
N = lambda u, t: f'<li class="mb-2"><a href="{u}" class="text-primary fw-bold">{t}</a></li>'
H = '/service-areas/'
AREA = {
 'hayu-alshaati': [('hayu-alzahra', 'نقل عفش حي الزهراء'), ('hayu-alnaeem', 'نقل عفش حي النعيم'), ('hayu-alhamra', 'نقل عفش حي الحمراء'), ('north-jeddah', 'كل أحياء شمال جدة')],
 'moving-furniture-abhor-alshamaliyah': [('abhor-aljanubiyah', 'نقل عفش أبحر الجنوبية'), ('hayu-almurjan', 'نقل عفش حي المرجان'), ('hayu-albasateen', 'نقل عفش حي البساتين'), ('north-jeddah', 'كل أحياء شمال جدة')],
 'moving-furniture-hayu-alhamdaniyah': [('hayu-alsamer', 'نقل عفش حي السامر'), ('hayu-almarwah', 'نقل عفش حي المروة'), ('east-jeddah', 'أم السلم والصالحية وبقية شرق جدة')],
 'moving-furniture-hayu-alrawdah': [('hayu-alsalamah', 'نقل عفش حي السلامة'), ('hayu-alsafa', 'نقل عفش حي الصفا'), ('hayu-alhamra', 'نقل عفش حي الحمراء'), ('central-west-jeddah', 'أحياء وسط وغرب جدة')],
 'hayu-alfayhaa': [('hayu-alnaseem', 'نقل عفش حي النسيم'), ('hayu-alsulaimaniyah', 'نقل عفش حي السليمانية'), ('south-jeddah', 'غليل والجامعة وبقية جنوب جدة')],
 'hayu-alsulaimaniyah': [('hayu-alnaseem', 'نقل عفش حي النسيم'), ('hayu-alfayhaa', 'نقل عفش حي الفيحاء'), ('south-jeddah', 'غليل والجامعة وبقية جنوب جدة')],
 'hayu-almurjan': [('abhor-aljanubiyah', 'نقل عفش أبحر الجنوبية'), ('hayu-albasateen', 'نقل عفش حي البساتين'), ('hayu-almohammadiyah', 'نقل عفش حي المحمدية'), ('north-jeddah', 'اللؤلؤ والياقوت وبقية شمال جدة')]}
SV = [('/services/furniture-disassembly-assembly/', 'فك وتركيب العفش بجدة'), ('/furniture-packing-in-jeddah/', 'تغليف العفش بجدة'), ('/dyna-furniture-moving-jeddah/', 'دينا نقل عفش جدة'), ('/blog/furniture-moving-prices-in-jeddah/', 'أسعار نقل العفش بجدة')]
for d, near in AREA.items():
    f = f'service-areas/{d}/index.html'; x = rd(f)
    sp = [(m.start(), element(x, m.start(), m[1])) for m in re.finditer(r'<(section|div) class="[^"]*internal-linking-network', x)]
    assert sp, d
    new = ('<section class="container my-5"><div class="p-4 rounded-4 border bg-white"><h2 class="h5 fw-bold mb-3">أحياء قريبة وخدمات تفيدك</h2><div class="row"><ul class="col-md-6 mb-0">'
           + ''.join(N(H + s + '/', t) for s, t in near) + N(H, 'دليل أحياء جدة') + '</ul><ul class="col-md-6 mb-0">' + ''.join(N(*s) for s in SV) + '</ul></div></div></section>')
    for i, (s, e) in reversed(list(enumerate(sp))): x = x[:s] + (new if i == 0 else '') + x[e:]
    wr(f, x)
f = 'services/index.html'; x = rd(f)
x, n = re.subn(r'<title>.*?</title>', '<title>خدمات نقل العفش بجدة | فك وتركيب وتغليف وتخزين - هوم موڤ</title>', x, flags=re.S); assert n == 1
m = re.search(r'<h1[^>]*>(.*?)</h1>', x, re.S)
x = x[:m.start(1)] + 'خدمات نقل العفش والأثاث بجدة' + x[m.end(1):]
x, n = re.subn(r'<meta content="هل تبحث عن أفضل خدمات[^"]*" name="description"/>', '<meta content="كل خدمات نقل العفش بجدة في صفحة واحدة: نقل منازل ومكاتب، فك وتركيب، تغليف، دينا، ونش رفع، تخزين، ونقل بين المدن. اختر الخدمة واطلب السعر." name="description"/>', x); assert n == 1
wr(f, x)
