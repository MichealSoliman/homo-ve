"""One-off sitewide fixes (2026-12-26). Each replacement asserts it matched."""
import re, json, glob, sys
sys.stdout.reconfigure(encoding='utf-8')
rd = lambda f: open(f, encoding='utf-8', newline='').read()
def wr(f, x): open(f, 'w', encoding='utf-8', newline='').write(x)
def sub1(x, a, b, tag=''):
    assert x.count(a) == 1, (tag or a[:60], x.count(a)); return x.replace(a, b)
nl = lambda x: '\r\n' if '\r\n' in x else '\n'

# 1. four near-identical blog posts: drop shared boilerplate, add topic-specific sections
BOX = '<article class="post-card-box">'
def sec(h, *b): return f'{BOX}\n<h2>{h}</h2>\n' + '\n'.join(b) + '\n</article>\n'
def ul(*i): return '<ul>' + ''.join(f'<li>{x}</li>' for x in i) + '</ul>'
def a(u, t): return f'<a href="{u}" class="text-primary fw-bold">{t}</a>'
def tbl(h, *r): return ('<div class="table-responsive"><table class="table table-bordered align-middle bg-white"><thead><tr>' + ''.join(f'<th scope="col">{c}</th>' for c in h)
    + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in q) + '</tr>' for q in r) + '</tbody></table></div>')
B = {
'dyna-furniture-moving-prices-jeddah': sec('الإجابة المختصرة',
  '<p>يبدأ سعر دينا نقل العفش داخل جدة من <strong>200 ريال</strong> للمشوار والكمية المحدودة. الشقة الكاملة أعلى من ذلك، ويحدد سعرها عدد الرحلات والعمال والفك والتغليف، لا طول الطريق وحده.</p>',
  f'<p>لحجز السيارة مباشرة راجع صفحة {a("/dyna-furniture-moving-jeddah/", "دينا نقل عفش جدة")}، ولأسعار النقل الكامل راجع {a("/blog/furniture-moving-prices-in-jeddah/", "أسعار نقل العفش بجدة")}.</p>')
 + sec('أي مقاس دينا يكفي عفشك؟', '<p>الخطأ الأغلى هو حجز سيارة صغيرة ثم دفع ثمن رحلة ثانية. هذا تقدير عملي قبل المعاينة:</p>',
  tbl(('حجم العفش', 'السيارة المناسبة غالباً', 'ملاحظة'), ('قطعة إلى خمس قطع', 'دينا صغيرة', 'يكفي عامل أو عاملان'), ('شقة غرفة إلى غرفتين', 'دينا متوسطة', 'رحلة واحدة إذا فُكت غرف النوم'),
      ('شقة ثلاث غرف فأكثر', 'دينا كبيرة', 'قد تحتاج رحلة ثانية'), ('فيلا', 'أكثر من سيارة أو رحلة', 'تُحدد بعد المعاينة')))
 + sec('بالمشوار أم باليوم أم بالنقلة؟', ul('<strong>بالمشوار:</strong> مناسب لقطع قليلة جاهزة عند الباب.', '<strong>باليوم:</strong> مفيد عند تعدد مواقع التحميل، لكن التأخير عليك.',
      '<strong>بالنقلة الكاملة:</strong> سعر واحد يشمل السيارة والعمال والخدمات المكتوبة. الأوضح للشقق والفلل.'),
      '<p>عند المقارنة اسأل السؤال نفسه لكل عرض: هل السعر للسيارة وحدها، أم للسيارة مع العمال والتنزيل؟</p>'),
'kitchen-moving-marble-cutting-jeddah': sec('هل ينتقل مطبخك أم يبقى؟',
  '<p>قبل الاتصال بأي نجار، قس ثلاثة أشياء في المطبخ الجديد: طول الجدار، وارتفاع السقف، ومكان ماسورة الماء والصرف. إذا كان الفرق بضعة سنتيمترات فالنقل مجدٍ غالباً. أما إذا تغير شكل المطبخ من مستقيم إلى زاوية فستدفع مقابل دواليب ورخام إضافيين.</p>',
  tbl(('نوع المطبخ', 'قابلية النقل', 'أكبر خطر'), ('ألمنيوم', 'جيدة', 'انثناء القوائم عند الحمل'), ('خشب طبيعي', 'جيدة إذا كان سليماً', 'تخلخل المفصلات'),
      ('خشب مضغوط', 'محدودة', 'تلف مواضع البراغي والقاعدة الرطبة'), ('رخام طبيعي', 'ممكنة بحذر', 'الكسر عند فتحة المجلى')),
  f'<p>التنفيذ ضمن خدمة {a("/services/furniture-disassembly-assembly/", "فك وتركيب العفش والمطابخ")}.</p>')
 + sec('قبل وصول الفني بيوم', ul('أفرغ الدواليب وامسح الدهون عن الأبواب حتى يثبت عليها اللاصق والتغليف.', 'أغلق محبس الماء وتأكد أنه يغلق فعلاً.',
      'أغلق أسطوانة الغاز، واطلب فنياً مختصاً لفصل أي تمديد غاز ثابت.', 'صور كل جدار من المطبخ والأبواب مفتوحة ومغلقة.', 'ضع المقابض والأرفف الصغيرة في كيس واحد عليه اسم المطبخ.')),
'filipino-furniture-moving-labor-jeddah': sec('ما الذي تبحث عنه فعلاً؟',
  '<p>من يطلب «نقل عفش عمالة فلبينية» يريد عادة ثلاثة أشياء: هدوء داخل البيت، وعناية بالتغليف، وتركيباً دقيقاً. هذه صفات تدريب وإشراف قبل أن تكون جنسية، ومن حقك أن تسأل عنها أي فريق يدخل بيتك.</p>',
  f'<p>أخبرنا بتفضيلك عند الحجز لنؤكد المتاح في موعدك. تفاصيل الفرق في صفحة {a("/services/skilled-technical-labor/", "عمال نقل عفش بجدة")}.</p>')
 + sec('أسئلة تكشف خبرة الفريق قبل الحجز', '<ol><li>كم عاملاً سيحضر، ومن المسؤول عنهم؟</li><li>من يفك غرف النوم: نجار أم عامل تحميل؟</li><li>كيف تحفظون المسامير وقطع التثبيت؟</li><li>ما المواد التي تغلفون بها الشاشة والرخام؟</li><li>كيف تحمون المصعد والجدران؟</li><li>ماذا يحدث إذا انكسرت قطعة، وهل هذا مكتوب؟</li></ol>',
  '<p>الفريق المتمرس يجيب مباشرة وبتفاصيل. الإجابات العامة مثل «لا تقلق» علامة تستحق التوقف.</p>')
 + sec('كم عاملاً تحتاج؟', tbl(('النقلة', 'عدد تقريبي'), ('قطع قليلة', '1 – 2'), ('شقة صغيرة مع مصعد', '2 – 3'), ('شقة ثلاث غرف مع فك وتركيب', '3 – 5 بينهم نجار'), ('فيلا أو دور مرتفع دون مصعد', 'يُحدد بعد المعاينة'))),
'split-ac-moving-freon-guide-jeddah': sec('الخلاصة قبل التفاصيل',
  '<p>يمكن نقل مكيف السبلت مع الاحتفاظ بمعظم الفريون إذا سُحب الغاز إلى الوحدة الخارجية قبل فصل المواسير. هذا عمل فني تكييف لديه ساعة قياس، وليس خطوة يجربها عامل النقل.</p>',
  f'<p>إذا أردت نقل المكيف مع بقية الأجهزة، فراجع {a("/appliance-moving-in-jeddah/", "نقل الأجهزة الكهربائية بجدة")}.</p>')
 + sec('متى لا يستحق المكيف النقل؟', ul('الكمبروسر صوته مرتفع أو يفصل باستمرار.', 'الوحدة الخارجية متآكلة من الملوحة، وهذا شائع قرب البحر.', 'المكيف يحتاج شحن فريون كل صيف؛ فيه تسريب لن يحله النقل.', 'قدرته لا تناسب مساحة الغرفة الجديدة.'),
  '<p>اجمع تكلفة الفك والتركيب والمواسير الجديدة وقارنها بسعر مكيف جديد موفر للطاقة.</p>')
 + sec('بعد التركيب: افحص هذه النقاط', tbl(('الفحص', 'العلامة السليمة'), ('الصرف', 'الماء يخرج من الخرطوم لا من الوحدة الداخلية'), ('الوصلات', 'لا فقاعات عند اختبار الصابون'), ('الصوت', 'دون اهتزاز على الجدار'), ('التبريد', 'هواء بارد ثابت بعد ربع ساعة')),
  '<p>يجب أيضاً تفريغ المواسير من الهواء بمضخة تفريغ قبل فتح الفريون. اسأل الفني عنها، فتجاهلها يقصر عمر الكمبروسر.</p>')}
DROP = ('مقدمة هامة ومعايير العمل', 'الدليل التفصيلي والخطوات الهندسية', 'جدول المقارنة والأسعار التقديرية', 'عوامل المقارنة وتحديد أسعار الدينا', 'نصائح ذهبية لنقل العفش')
for k, new in B.items():
    f = f'blog/{k}/index.html'; x = rd(f); n = 0
    arts = re.findall(r'<article class="post-card-box">.*?</article>', x, re.S)
    for i, art in enumerate(z for z in arts if any(d in z for d in DROP)):
        x = sub1(x, art, new if i == 0 else ''); n += 1
    assert n == 4, (k, n)
    x = re.sub(r'<!-- Section [234]: (Detailed|Pricing|Golden)[^>]*-->\s*', '', x)
    x = re.sub(r'("dateModified": ")[^"]*', r'\g<1>2026-12-26T09:00:00+03:00', x)
    wr(f, x)
f = 'blog/split-ac-moving-freon-guide-jeddah/index.html'; x = rd(f)
x = x.replace('فلن يفقد المكيف غراماً واحداً من غاز الفريون، ويعاد تركيبه وتشغيله في المنزل الجديد بكفاءة تبريد 100% دون الحاجة لدفع أي تكاليف لشحن الفريون.',
              'فغالباً لا يحتاج إلى شحن كامل. قد يلزم تعويض كمية بسيطة إذا كانت المواسير الجديدة أطول، ويحدد الفني ذلك بقياس الضغط بعد التركيب.')
wr(f, x)

# 2. prices article: placeholder column was live
f = 'blog/furniture-moving-prices-in-jeddah/index.html'; x = rd(f)
x = sub1(x, '<th class="py-3">نطاق السعر</th>', '<th class="py-3">أكثر ما يغيّر السعر</th>'); x = sub1(x, '<th class="py-3">ما يشمله السعر</th>', '<th class="py-3">ما يشمله عادة</th>')
for v in ['المسافة وعدد القطع (يبدأ من 200 ريال)', 'الدور ووجود المصعد', 'عدد القطع التي تُفك، ومستوى التغليف', 'حجم الدينا وعدد العمال وغرف النوم', 'عدد الرحلات ومدة الفك والتركيب', 'عدد السيارات والأثاث الثقيل، بعد المعاينة', 'عدد المكاتب والأجهزة وموعد التنفيذ']:
    assert '[السعر الفعلي]' in x; x = x.replace('[السعر الفعلي]', v, 1)
assert '[السعر الفعلي]' not in x
x, n = re.subn(r'الجدول أعلاه استرشادي فقط\. الأسعار الفعلية تُحدد', '<strong>يبدأ نقل العفش داخل جدة من 200 ريال</strong> للكميات المحدودة. أما الشقق والفلل فيُحدد سعرها النهائي', x); assert n == 1
x = re.sub(r'("dateModified": ")[^"]*', r'\g<1>2026-12-26T09:00:00+03:00', x); wr(f, x)

# 3. missing images
for f, o, w in [('blog/how-to-choose-furniture-moving-company-jeddah/index.html', 'furniture-moving-prices-jeddah', 'furniture-moving-with-labor-and-packaging'),
                ('services/moving-office-furniture/index.html', 'home-furniture-service-areas', 'home-furniture-moving'), ('services/moving-office-furniture/index.html', 'office-furniture-service-areas', 'office-furniture-moving')]:
    x = rd(f); wr(f, sub1(x, f'/image/{o}.webp', f'/image/{w}.webp'))

# 4. districts hub: keep one linking block, add region cards
f = 'service-areas/index.html'; x = rd(f)
bl = re.findall(r'<section class="internal-linking-network.*?</section>', x, re.S); assert len(bl) == 3
i = x.index(bl[0]) + len(bl[0]); j = x.rindex('</section>', 0, x.index('<footer')) + 10
assert '<h2' not in re.sub(r'<section class="internal-linking-network.*?</section>', '', x[i:j], flags=re.S); x = x[:i] + x[j:]
R = [('north-jeddah', 'شمال جدة', 'اللؤلؤ، الياقوت، النهضة، المرجان، البساتين وأبحر'), ('east-jeddah', 'شرق جدة', 'أم السلم، الصالحية، الأجواد، الواحة، السامر والحمدانية'),
     ('central-west-jeddah', 'وسط وغرب جدة', 'الأندلس، البلد، الكندرة، البغدادية، الفيصلية ومشرفة'), ('south-jeddah', 'جنوب جدة', 'غليل، الخمرة، السروات، السنابل، الجامعة والنزلة اليمانية')]
cards = ''.join(f'<div class="col-lg-3 col-md-6"><a href="/service-areas/{s}/" class="d-block h-100 p-4 rounded-4 border bg-white text-decoration-none shadow-sm"><h3 class="h5 fw-bold text-dark">نقل عفش {n}</h3><p class="small text-secondary mb-0">{d}</p></a></div>' for s, n, d in R)
x = sub1(x, '    <!-- Neighborhoods Listing Section -->', f'    <section class="section-padding" id="regions"><div class="container"><h2 class="section-title text-center mb-4">نقل العفش حسب مناطق جدة</h2><div class="row g-3">{cards}</div></div></section>\n\n    <!-- Neighborhoods Listing Section -->'); wr(f, x)

# 5. homepage
f = 'index.html'; x = rd(f)
x = sub1(x, '<title>شركة نقل عفش بجدة | نقل عفش جدة مع الفك والتغليف بضمان مكتوب 0592425757 - هوم موڤ</title>', '<title>شركة نقل عفش بجدة | فك وتركيب وتغليف بضمان مكتوب - هوم موڤ</title>')
x, n = re.subn(r'<meta name="description" content="أفضل شركة نقل عفش بجدة[^"]*"', '<meta name="description" content="شركة نقل عفش بجدة: فك وتركيب وتغليف ودينا مغلقة بضمان مكتوب. يبدأ من 200 ريال، والسعر النهائي بعد المعاينة أو صور العفش. اتصل 0592425757"', x); assert n == 1
i = x.index('<h3>تخزين العفش في جدة</h3>'); j = x.index('</a>', i) + 4
x = x[:j] + '\n                <a href="/furniture-storage-jeddah/" class="btn btn-sm btn-outline-secondary">تفاصيل تخزين العفش</a>' + x[j:]
SE = '<h3 class="h5 mt-4 fw-bold text-dark border-start border-primary border-3 ps-3">'; P = '<p class="section-text mb-4" style="max-width: 100%;">'
new = f'''{SE}كيف تعرف أفضل شركة نقل عفش بجدة؟</h3>
            {P}لا تكفي عبارة «الأفضل» في إعلان. قارن بين العروض بأربعة أشياء: عرض سعر مكتوب يذكر الخدمات المشمولة، وسيارة مغلقة، ونجار مختص بالفك والتركيب، و{a("/guarantee/", "ضمان مكتوب")} يوضح طريقة التعويض. شرحنا المعايير كاملة في {a("/blog/how-to-choose-furniture-moving-company-jeddah/", "دليل اختيار شركة نقل العفش")}.</p>
            {SE}كم تكلفة نقل العفش في جدة؟</h3>
            {P}يبدأ النقل داخل جدة من 200 ريال للكميات المحدودة. تكلفة الشقة أو الفيلا تعتمد على كمية العفش والدور والمصعد والمسافة وخدمات الفك والتغليف. اقرأ {a("/blog/furniture-moving-prices-in-jeddah/", "أسعار نقل العفش بجدة")}، أو أرسل صور الغرف على واتساب لتصلك تسعيرة.</p>
            {SE}ونش رفع وتخزين للحالات الخاصة</h3>
            {P}إذا كانت القطع لا تمر من المصعد أو الدرج فاقرأ متى تحتاج إلى {a("/furniture-lifting-crane-jeddah/", "ونش رفع عفش بجدة")}، وإذا تأخر استلام بيتك فراجع خيارات {a("/furniture-storage-jeddah/", "تخزين العفش بجدة")}. وللانتقال خارج المدينة اطلع على {a("/cities/", "نقل العفش من جدة إلى المدن")}.</p>
            '''
k = SE + 'نقل الأثاث خارج جدة</h3>'; x = sub1(x, k, new + k)
x = sub1(x, '            <div class="col-12 col-md-8 col-lg-6 mx-auto mt-3 text-center">\n'.replace('\n', nl(x)), ('            <div class="col-12 text-center mt-3">' + ' · '.join(a(f'/service-areas/{s}/', f'نقل عفش {n}') for s, n, _ in R) + '</div>\n            <div class="col-12 col-md-8 col-lg-6 mx-auto mt-3 text-center">\n').replace('\n', nl(x)))
wr(f, x)

# 6. links to the new service pages from related pages
def related(f, items):
    x = rd(f); h = '<section class="container my-5"><div class="p-4 rounded-4 border bg-white"><h2 class="h5 fw-bold mb-3">خدمات مرتبطة</h2><ul class="mb-0">' + ''.join(f'<li class="mb-2">{a(u, t)}: {d}</li>' for u, t, d in items) + '</ul></div></section>\n'
    i = x.rindex('<footer'); wr(f, x[:i] + h + x[i:])
CR = ('/furniture-lifting-crane-jeddah/', 'ونش رفع عفش بجدة'); ST = ('/furniture-storage-jeddah/', 'تخزين عفش بجدة'); CT = ('/cities/', 'نقل عفش بين المدن من جدة')
related('services/index.html', [(*CR, 'للقطع التي لا تمر من المصعد أو الدرج.'), (*ST, 'عند السفر أو تأخر استلام البيت الجديد.'), (*CT, 'الرياض ومكة والمدينة والدمام والطائف.')])
related('heavy-furniture-moving-jeddah/index.html', [(*CR, 'شروط الموقع وما يحدد السعر.')])
related('services/moving-home-furniture/index.html', [(*ST, 'كيف نجهز العفش لجو جدة الرطب.'), (*CR, 'للأدوار العليا دون مصعد مناسب.')])
related('services/moving-furniture-between/index.html', [(*CT, 'جدول المسافات والمدد لكل مدينة.'), (*ST, 'إذا لم يجهز المسكن في المدينة الأخرى.')])
related('services/moving-office-furniture/index.html', [(*ST, 'لأثاث المكتب بين مقرين.')])

# 7. brand spelling + one business entity in schema + one address
ORG = {'@type': ['MovingCompany', 'LocalBusiness'], '@id': 'https://homo-ve.com/#organization'}
for f in glob.glob('**/*.html', recursive=True):
    x = o = rd(f); x = x.replace('هوم موف', 'هوم موڤ')
    x = re.sub(r'<span>جدة – حي [^<]*</span>', '<span>جدة – المملكة العربية السعودية</span>', x)
    x = x.replace('https://homo-ve.com/#moving-company', 'https://homo-ve.com/#organization')
    x = re.sub(r'https://homo-ve\.com/service-areas/[\w-]+/#localbusiness', 'https://homo-ve.com/#organization', x)
    def fix(m):
        d = json.loads(m[2]); ch = False
        for g in (d.get('@graph', [d]) if isinstance(d, dict) else d):
            t = g.get('@type'); t = [t] if isinstance(t, str) else (t or [])
            if 'MovingCompany' in t:
                ch = True; g['@id'] = ORG['@id']; g['name'] = 'شركة هوم موڤ لنقل العفش بجدة'; g['url'] = 'https://homo-ve.com/'; g['telephone'] = '+966592425757'
                g['address'] = {'@type': 'PostalAddress', 'addressLocality': 'Jeddah', 'addressRegion': 'Makkah Province', 'addressCountry': 'SA'}
                g.pop('geo', None)
                if 'service-areas' in f and f.replace('\\', '/') != 'service-areas/index.html': g.pop('description', None)
                if f == 'index.html': g['alternateName'] = ['هوم موڤ', 'هوم موف', 'Home Move']; g['areaServed'] = {'@type': 'City', 'name': 'Jeddah'}
        return m[1] + '\n' + json.dumps(d, ensure_ascii=False, indent=1) + '\n' + m[3] if ch else m[0]
    x = re.sub(r'(<script[^>]*ld\+json[^>]*>)(.*?)(</script>)', fix, x, flags=re.S)
    if x != o: wr(f, x)
print('done')
