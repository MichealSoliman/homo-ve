import re

# 1. Enrich dyna-furniture-moving-jeddah/index.html
def enrich_dyna():
    file_path = 'dyna-furniture-moving-jeddah/index.html'
    with open(file_path, 'r', encoding='utf-8') as f:
        html = f.read()

    dyna_specs_content = '''
                        <!-- High Intent: Dyna Specifications & Pricing Table -->
                        <div id="dyna-specs-and-prices" class="section-target mb-5 p-4 rounded-4 bg-light border" style="border-color: #e2e8f0 !important;">
                            <h2 class="fw-bold mb-3 text-dark d-flex align-items-center gap-2">
                                <i class="fa fa-truck-ramp-box text-primary"></i> أبعاد ومواصفات دينا نقل العفش في جدة وأسعار المشاوير
                            </h2>
                            <p class="section-text text-secondary mb-4">
                                نوفر أسطولاً حديثاً ومجهزاً بالكامل من سيارات الدينا المغلقة لحماية الأثاث من حرارة ورطوبة جدة والأتربة. إليك المواصفات الفنية لكل فئة:
                            </p>
                            <div class="table-responsive mb-4">
                                <table class="table table-bordered table-striped text-center align-middle bg-white shadow-sm">
                                    <thead style="background-color: #0f172a; color: #ffffff;">
                                        <tr>
                                            <th>نوع الدينا</th>
                                            <th>الأبعاد (طول × عرض × ارتفاع)</th>
                                            <th>الحمولة وسعة الاستيعاب</th>
                                            <th>الاستخدام الأمثل</th>
                                            <th>التجهيزات الداخلية</th>
                                        </tr>
                                    </thead>
                                    <tbody>
                                        <tr>
                                            <td class="fw-bold text-primary">دينا صندوق مقفل (قياسية)</td>
                                            <td>4.5 م × 2.2 م × 2.2 م</td>
                                            <td>3.5 طن (شقة 2 إلى 3 غرف)</td>
                                            <td>نقل غرف النوم، الكنب، والأجهزة المنزلية</td>
                                            <td>مبطنة باللباد مع أحزمة تثبيت ومصدات جانبية</td>
                                        </tr>
                                        <tr>
                                            <td class="fw-bold text-primary">دينا جامبو عملاقة</td>
                                            <td>6.0 م × 2.3 م × 2.4 م</td>
                                            <td>5.0 طن (شقة 4-5 غرف أو دور كامل)</td>
                                            <td>نقل الفلل والشركات والمكاتب الكبيرة</td>
                                            <td>أرضية خشبية معالجة، رص هيدروليكي، حواجز أمان</td>
                                        </tr>
                                        <tr>
                                            <td class="fw-bold text-primary">دينا مشمع عازل (مفتوحة/شراع)</td>
                                            <td>4.5 م × 2.2 م</td>
                                            <td>3.5 طن (منقولات مرتفعة)</td>
                                            <td>نقل النباتات الضخمة، والقطع التي تتجاوز الارتفاع</td>
                                            <td>شراع PVC مقوى مقاوم للماء والحرارة 100%</td>
                                        </tr>
                                    </tbody>
                                </table>
                            </div>

                            <h3 class="h5 fw-bold text-dark mt-4 mb-3">📍 دليل أسعار مشاوير دينا نقل العفش بجدة 2026</h3>
                            <div class="row g-3">
                                <div class="col-md-4">
                                    <div class="p-3 bg-white rounded-3 border h-100 shadow-sm text-center">
                                        <h4 class="fs-6 fw-bold text-dark mb-2">مشوار داخل نفس الحي</h4>
                                        <p class="text-secondary small mb-2">مثل التنقل داخل الصفا، أو داخل الروضة، أو أبحر</p>
                                        <span class="badge bg-primary px-3 py-2 fs-6">يبدأ من 150 - 250 ريال</span>
                                    </div>
                                </div>
                                <div class="col-md-4">
                                    <div class="p-3 bg-white rounded-3 border h-100 shadow-sm text-center">
                                        <h4 class="fs-6 fw-bold text-dark mb-2">مشوار بين أحياء جدة</h4>
                                        <p class="text-secondary small mb-2">من شمال جدة (أبحر/الشاطئ) إلى شرق أو وسط جدة</p>
                                        <span class="badge bg-primary px-3 py-2 fs-6">يبدأ من 250 - 400 ريال</span>
                                    </div>
                                </div>
                                <div class="col-md-4">
                                    <div class="p-3 bg-white rounded-3 border h-100 shadow-sm text-center">
                                        <h4 class="fs-6 fw-bold text-dark mb-2">دينا شاملة العمالة والفك</h4>
                                        <p class="text-secondary small mb-2">تشمل دينا مجهزة + نجار فك وتركيب + عمالة تغليف</p>
                                        <span class="badge bg-success px-3 py-2 fs-6">خصم 20% عند الحجز اليوم</span>
                                    </div>
                                </div>
                            </div>

                            <!-- أحياء جدة لطلب الدينا -->
                            <div class="mt-4 pt-3 border-top">
                                <h4 class="fs-6 fw-bold text-dark mb-3">طلب دينا نقل عفش في أحياء جدة:</h4>
                                <div class="d-flex flex-wrap gap-2">
                                    <a href="/service-areas/hayu-alsafa/" class="btn btn-outline-secondary btn-sm rounded-pill">دينا حي الصفا</a>
                                    <a href="/service-areas/moving-furniture-abhor-alshamaliyah/" class="btn btn-outline-secondary btn-sm rounded-pill">دينا أبحر الشمالية</a>
                                    <a href="/service-areas/abhor-aljanubiyah/" class="btn btn-outline-secondary btn-sm rounded-pill">دينا أبحر الجنوبية</a>
                                    <a href="/service-areas/moving-furniture-hayu-alrawdah/" class="btn btn-outline-secondary btn-sm rounded-pill">دينا حي الروضة</a>
                                    <a href="/service-areas/hayu-almarwah/" class="btn btn-outline-secondary btn-sm rounded-pill">دينا حي المروة</a>
                                    <a href="/service-areas/hayu-alsalamah/" class="btn btn-outline-secondary btn-sm rounded-pill">دينا حي السلامة</a>
                                    <a href="/service-areas/hayu-alnaeem/" class="btn btn-outline-secondary btn-sm rounded-pill">دينا حي النعيم</a>
                                    <a href="/service-areas/hayu-alzahra/" class="btn btn-outline-secondary btn-sm rounded-pill">دينا حي الزهراء</a>
                                    <a href="/service-areas/moving-furniture-hayu-alhamdaniyah/" class="btn btn-outline-secondary btn-sm rounded-pill">دينا حي الحمدانية</a>
                                    <a href="/service-areas/hayu-almohammadiyah/" class="btn btn-outline-secondary btn-sm rounded-pill">دينا حي المحمدية</a>
                                </div>
                            </div>
                        </div>
'''
    # Inject before #pricing-factors or #choose-dyna
    if 'id="dyna-specs-and-prices"' not in html:
        target = '<div id="choose-dyna"'
        if target in html:
            html = html.replace(target, dyna_specs_content + '\n' + target)

    # Add sticky bar HTML and CSS if not present
    sticky_html = '''
    <!-- شريط الاتصال والواتساب السفلي الثابت للجوال -->
    <div class="mobile-sticky-bar d-lg-none" role="region" aria-label="أزرار التواصل السريع">
        <a href="tel:0592425757" class="mobile-bar-btn call-btn">
            <i class="fa-solid fa-phone"></i>
            <span>اتصل الآن</span>
        </a>
        <a href="https://wa.me/966592425757" target="_blank" rel="noopener noreferrer" class="mobile-bar-btn whatsapp-btn">
            <i class="fa-brands fa-whatsapp"></i>
            <span>محادثة واتساب</span>
        </a>
    </div>
'''
    if 'mobile-sticky-bar d-lg-none' not in html:
        html = html.replace('</body>', sticky_html + '\n</body>')

    sticky_style = '''
    @media (max-width: 991px) {
        .mobile-sticky-bar {
            position: fixed;
            bottom: 0;
            left: 0;
            right: 0;
            z-index: 9999;
            display: flex;
            gap: 8px;
            padding: 10px 14px;
            background: rgba(5, 9, 22, 0.95);
            backdrop-filter: blur(8px);
            box-shadow: 0 -4px 20px rgba(0, 0, 0, 0.3);
            border-top: 1px solid rgba(255, 115, 0, 0.3);
        }
        .mobile-bar-btn {
            flex: 1;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            padding: 12px 14px;
            border-radius: 50px;
            font-weight: 700;
            font-size: 0.95rem;
            text-decoration: none;
            transition: transform 0.2s ease;
        }
        .mobile-bar-btn.call-btn {
            background: #ff7300;
            color: #ffffff !important;
            box-shadow: 0 4px 12px rgba(255, 115, 0, 0.35);
        }
        .mobile-bar-btn.whatsapp-btn {
            background: #25d366;
            color: #ffffff !important;
            box-shadow: 0 4px 12px rgba(37, 211, 102, 0.35);
        }
        .whatsapp-float, .call-float {
            display: none !important;
        }
        body {
            padding-bottom: 72px !important;
        }
    }
'''
    if 'mobile-sticky-bar' not in html:
        html = html.replace('</style>', sticky_style + '\n</style>')

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(html)
    print('Enriched dyna-furniture-moving-jeddah/index.html')

enrich_dyna()

# 2. Enrich bedroom-moving-in-jeddah/index.html
def enrich_bedroom():
    file_path = 'bedroom-moving-in-jeddah/index.html'
    with open(file_path, 'r', encoding='utf-8') as f:
        html = f.read()

    bedroom_special_content = '''
                        <!-- High Intent: Sliding wardrobes, IKEA & packing protocol -->
                        <div id="bedroom-ikea-and-sliding-protocol" class="section-target mb-5 p-4 rounded-4 bg-light border" style="border-color: #e2e8f0 !important;">
                            <h2 class="fw-bold mb-3 text-dark d-flex align-items-center gap-2">
                                <i class="fa fa-bed text-primary"></i> بروتوكول فك ونقل غرف النوم الإيطالية، دواليب السحاب، وأثاث إيكيا بجدة
                            </h2>
                            <p class="section-text text-secondary mb-4">
                                غرف النوم هي أثمن وأدق محتويات المنزل، وتتطلب مهارات نجارين متخصصين للتعامل مع المفصلات والمجاري الهيدروليكية والأخشاب الحبيبية (MDF). إليك معاييرنا الاحترافية:
                            </p>
                            <div class="row g-3 mb-4">
                                <div class="col-md-6">
                                    <div class="p-3 bg-white rounded-3 border h-100 shadow-sm">
                                        <h3 class="h6 fw-bold text-primary mb-2"><i class="fa fa-sliders me-1"></i> فك دواليب السحاب (Sliding Wardrobes)</h3>
                                        <p class="text-secondary small mb-0">فك الأبواب الزجاجية والمرايا بحذر، ترقيم التروس والمجاري السفلية والعلوية، وفصل الهيكل بدون ضغط على الزوايا لضمان انزلاق سلس 100% بعد إعادة التركيب.</p>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="p-3 bg-white rounded-3 border h-100 shadow-sm">
                                        <h3 class="h6 fw-bold text-primary mb-2"><i class="fa fa-toolbox me-1"></i> غرف نوم إيكيا (IKEA) وميداس</h3>
                                        <p class="text-secondary small mb-0">نستخدم مفاتيح ربط خاصة (Allen keys) وترقيم الألواح والمسامير في أكياس مستقلة مشفرة، وتفادي فك القطع المثبتة بالغراء إلا بحرفية لمنع تآكل فتحات البراغي.</p>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="p-3 bg-white rounded-3 border h-100 shadow-sm">
                                        <h3 class="h6 fw-bold text-primary mb-2"><i class="fa fa-shirt me-1"></i> صناديق تعليق الملابس (Wardrobe Boxes)</h3>
                                        <p class="text-secondary small mb-0">نوفر كراتين تعليق ملابس مزودة بعمود معدني لنقل الفساتين والبدل والملابس الرسمية مباشرة من الدولاب دون الحاجة للطي أو الكي بعد النقل.</p>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="p-3 bg-white rounded-3 border h-100 shadow-sm">
                                        <h3 class="h6 fw-bold text-primary mb-2"><i class="fa fa-shield-halved me-1"></i> أكياس المراتب العازلة المقاومة للرطوبة</h3>
                                        <p class="text-secondary small mb-0">تغليف المراتب الطبية والماستر بأكياس نايلون سميكة (Heavy-duty mattress bags) مع إغلاق حراري محكم لحمايتها من أتربة ورطوبة جدة أثناء النقل.</p>
                                    </div>
                                </div>
                            </div>

                            <!-- روابط أحياء جدة لغرف النوم -->
                            <div class="pt-3 border-top">
                                <h4 class="fs-6 fw-bold text-dark mb-3">طلب نجار ونقل غرف نوم في أحياء جدة:</h4>
                                <div class="d-flex flex-wrap gap-2">
                                    <a href="/service-areas/hayu-alsafa/" class="btn btn-outline-secondary btn-sm rounded-pill">نقل غرف نوم حي الصفا</a>
                                    <a href="/service-areas/moving-furniture-abhor-alshamaliyah/" class="btn btn-outline-secondary btn-sm rounded-pill">نقل غرف نوم أبحر الشمالية</a>
                                    <a href="/service-areas/moving-furniture-hayu-alrawdah/" class="btn btn-outline-secondary btn-sm rounded-pill">نقل غرف نوم حي الروضة</a>
                                    <a href="/service-areas/hayu-almarwah/" class="btn btn-outline-secondary btn-sm rounded-pill">نقل غرف نوم حي المروة</a>
                                    <a href="/service-areas/hayu-alsalamah/" class="btn btn-outline-secondary btn-sm rounded-pill">نقل غرف نوم حي السلامة</a>
                                    <a href="/service-areas/hayu-alzahra/" class="btn btn-outline-secondary btn-sm rounded-pill">نقل غرف نوم حي الزهراء</a>
                                </div>
                            </div>
                        </div>
'''
    if 'id="bedroom-ikea-and-sliding-protocol"' not in html:
        target = '<div id="faq-section"'
        if target in html:
            html = html.replace(target, bedroom_special_content + '\n' + target)

    # Sticky HTML
    sticky_html = '''
    <div class="mobile-sticky-bar d-lg-none" role="region" aria-label="أزرار التواصل السريع">
        <a href="tel:0592425757" class="mobile-bar-btn call-btn"><i class="fa-solid fa-phone"></i><span>اتصل الآن</span></a>
        <a href="https://wa.me/966592425757" target="_blank" rel="noopener noreferrer" class="mobile-bar-btn whatsapp-btn"><i class="fa-brands fa-whatsapp"></i><span>محادثة واتساب</span></a>
    </div>
'''
    if 'mobile-sticky-bar d-lg-none' not in html:
        html = html.replace('</body>', sticky_html + '\n</body>')

    sticky_style = '''
    @media (max-width: 991px) {
        .mobile-sticky-bar {
            position: fixed; bottom: 0; left: 0; right: 0; z-index: 9999;
            display: flex; gap: 8px; padding: 10px 14px;
            background: rgba(5, 9, 22, 0.95); backdrop-filter: blur(8px);
            box-shadow: 0 -4px 20px rgba(0, 0, 0, 0.3); border-top: 1px solid rgba(255, 115, 0, 0.3);
        }
        .mobile-bar-btn {
            flex: 1; display: flex; align-items: center; justify-content: center; gap: 8px;
            padding: 12px 14px; border-radius: 50px; font-weight: 700; font-size: 0.95rem; text-decoration: none;
        }
        .mobile-bar-btn.call-btn { background: #ff7300; color: #ffffff !important; }
        .mobile-bar-btn.whatsapp-btn { background: #25d366; color: #ffffff !important; }
        .whatsapp-float, .call-float { display: none !important; }
        body { padding-bottom: 72px !important; }
    }
'''
    if 'mobile-sticky-bar' not in html:
        html = html.replace('</style>', sticky_style + '\n</style>')

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(html)
    print('Enriched bedroom-moving-in-jeddah/index.html')

enrich_bedroom()

# 3. Enrich services/furniture-disassembly-assembly/index.html
def enrich_disassembly():
    file_path = 'services/furniture-disassembly-assembly/index.html'
    with open(file_path, 'r', encoding='utf-8') as f:
        html = f.read()

    kitchen_special_content = '''
                        <!-- High Intent: Kitchen Disassembly, Marble Cutting & Modification -->
                        <div id="kitchen-disassembly-and-marble-cutting" class="section-target mb-5 p-4 rounded-4 bg-light border" style="border-color: #e2e8f0 !important;">
                            <h2 class="fw-bold mb-3 text-dark d-flex align-items-center gap-2">
                                <i class="fa fa-kitchen-set text-primary"></i> فك وتركيب وتعديل المطابخ وقص الرخام الطبيعي والصناعي بجدة
                            </h2>
                            <p class="section-text text-secondary mb-4">
                                انتقال المطبخ إلى مسكن جديد يتطلب تعديل المقاسات لتناسب أبعاد الجدران وتمديدات السباكة والغاز والكهرباء. نوفر فريقاً متخصصاً من فنيي المطابخ والرخام:
                            </p>
                            <div class="row g-3 mb-4">
                                <div class="col-md-4">
                                    <div class="p-3 bg-white rounded-3 border h-100 shadow-sm text-center">
                                        <h3 class="h6 fw-bold text-primary mb-2">قص وتعديل الرخام بالليزر</h3>
                                        <p class="text-secondary small mb-0">قص الرخام الطبيعي والصناعي بواسطة مقصات مائية ليزرية لمنع تشقق الرخام أو فقدان لمعانه، مع معالجة وتلميع الحواف المقصوصة باحترافية.</p>
                                    </div>
                                </div>
                                <div class="col-md-4">
                                    <div class="p-3 bg-white rounded-3 border h-100 shadow-sm text-center">
                                        <h3 class="h6 fw-bold text-primary mb-2">تعديل مقاسات الصاج والألمنيوم</h3>
                                        <p class="text-secondary small mb-0">إعادة تشكيل زوايا المطبخ (L-Shape أو U-Shape)، تصغير أو تكبير الوحدات، وتثبيت قواعد الأرجل المقاومة للرطوبة والمياه.</p>
                                    </div>
                                </div>
                                <div class="col-md-4">
                                    <div class="p-3 bg-white rounded-3 border h-100 shadow-sm text-center">
                                        <h3 class="h6 fw-bold text-primary mb-2">تعديل المجلى وفتحات الشفاط</h3>
                                        <p class="text-secondary small mb-0">تجهيز فتحات حوض الغسيل والفلتر وماسورة الشفاط الهوائي بإتقان تام مع عزل السيليكون الألماني لمنع أي تسريب مياه خلف الدواليب.</p>
                                    </div>
                                </div>
                            </div>

                            <!-- روابط أحياء جدة لفك وتركيب المطابخ -->
                            <div class="pt-3 border-top">
                                <h4 class="fs-6 fw-bold text-dark mb-3">طلب نجار فك وتركيب مطابخ وعفش بأحياء جدة:</h4>
                                <div class="d-flex flex-wrap gap-2">
                                    <a href="/service-areas/hayu-alsafa/" class="btn btn-outline-secondary btn-sm rounded-pill">نجار حي الصفا</a>
                                    <a href="/service-areas/moving-furniture-abhor-alshamaliyah/" class="btn btn-outline-secondary btn-sm rounded-pill">نجار مطابخ أبحر</a>
                                    <a href="/service-areas/moving-furniture-hayu-alrawdah/" class="btn btn-outline-secondary btn-sm rounded-pill">نجار حي الروضة</a>
                                    <a href="/service-areas/hayu-alsalamah/" class="btn btn-outline-secondary btn-sm rounded-pill">نجار حي السلامة</a>
                                    <a href="/service-areas/hayu-almarwah/" class="btn btn-outline-secondary btn-sm rounded-pill">نجار حي المروة</a>
                                    <a href="/service-areas/hayu-alnaeem/" class="btn btn-outline-secondary btn-sm rounded-pill">نجار حي النعيم</a>
                                </div>
                            </div>
                        </div>
'''
    if 'id="kitchen-disassembly-and-marble-cutting"' not in html:
        target = '<div id="faq-section"'
        if target in html:
            html = html.replace(target, kitchen_special_content + '\n' + target)
        else:
            # fallback before related services
            html = html.replace('<div class="container py-5 mt-5"', kitchen_special_content + '\n<div class="container py-5 mt-5"')

    # Sticky HTML & CSS
    sticky_html = '''
    <div class="mobile-sticky-bar d-lg-none" role="region" aria-label="أزرار التواصل السريع">
        <a href="tel:0592425757" class="mobile-bar-btn call-btn"><i class="fa-solid fa-phone"></i><span>اتصل الآن</span></a>
        <a href="https://wa.me/966592425757" target="_blank" rel="noopener noreferrer" class="mobile-bar-btn whatsapp-btn"><i class="fa-brands fa-whatsapp"></i><span>محادثة واتساب</span></a>
    </div>
'''
    if 'mobile-sticky-bar d-lg-none' not in html:
        html = html.replace('</body>', sticky_html + '\n</body>')

    sticky_style = '''
    @media (max-width: 991px) {
        .mobile-sticky-bar {
            position: fixed; bottom: 0; left: 0; right: 0; z-index: 9999;
            display: flex; gap: 8px; padding: 10px 14px;
            background: rgba(5, 9, 22, 0.95); backdrop-filter: blur(8px);
            box-shadow: 0 -4px 20px rgba(0, 0, 0, 0.3); border-top: 1px solid rgba(255, 115, 0, 0.3);
        }
        .mobile-bar-btn {
            flex: 1; display: flex; align-items: center; justify-content: center; gap: 8px;
            padding: 12px 14px; border-radius: 50px; font-weight: 700; font-size: 0.95rem; text-decoration: none;
        }
        .mobile-bar-btn.call-btn { background: #ff7300; color: #ffffff !important; }
        .mobile-bar-btn.whatsapp-btn { background: #25d366; color: #ffffff !important; }
        .whatsapp-float, .call-float { display: none !important; }
        body { padding-bottom: 72px !important; }
    }
'''
    if 'mobile-sticky-bar' not in html:
        html = html.replace('</style>', sticky_style + '\n</style>')

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(html)
    print('Enriched services/furniture-disassembly-assembly/index.html')

enrich_disassembly()

# 4. Enrich appliance-moving-in-jeddah/index.html
def enrich_appliances():
    file_path = 'appliance-moving-in-jeddah/index.html'
    with open(file_path, 'r', encoding='utf-8') as f:
        html = f.read()

    appliance_special_content = '''
                        <!-- High Intent: AC Split Freon Protocol & Vertical Fridge Transport -->
                        <div id="appliances-split-ac-and-fridge-protocol" class="section-target mb-5 p-4 rounded-4 bg-light border" style="border-color: #e2e8f0 !important;">
                            <h2 class="fw-bold mb-3 text-dark d-flex align-items-center gap-2">
                                <i class="fa fa-fan text-primary"></i> بروتوكول فك ونقل مكيفات السبلت وحفظ الفريون ونقل الثلاجات رأسياً
                            </h2>
                            <p class="section-text text-secondary mb-4">
                                الأجهزة الكهربائية والمكيفات حساسة للغاية لأي اهتزاز أو ميل خاطئ أثناء النقل. نتبع المعايير الهندسية المصنعية الصارمة:
                            </p>
                            <div class="row g-3 mb-4">
                                <div class="col-md-4">
                                    <div class="p-3 bg-white rounded-3 border h-100 shadow-sm">
                                        <h3 class="h6 fw-bold text-primary mb-2"><i class="fa fa-wind me-1"></i> حفظ فريون مكيفات السبلت (Pump Down)</h3>
                                        <p class="text-secondary small mb-0">يقوم فني التكييف بتشغيل المكيف وإغلاق محبس الضغط العالي ثم سحب كامل غاز الفريون وتخزينه داخل الوحدة الخارجية (الكمبروسر) قبل الفك، لتجنب تكلفة إعادة شحن الفريون في المنزل الجديد.</p>
                                    </div>
                                </div>
                                <div class="col-md-4">
                                    <div class="p-3 bg-white rounded-3 border h-100 shadow-sm">
                                        <h3 class="h6 fw-bold text-primary mb-2"><i class="fa fa-snowflake me-1"></i> نقل الثلاجات والفريزر بالوضع الرأسي</h3>
                                        <p class="text-secondary small mb-0">نقل الثلاجة دائماً في وضع عمودي قائم وتثبيتها بأحزمة أمان مبطنة لمنع تسرب زيت الضاغط إلى مواسير التبريد، مع توجيه العميل بتركها من 2 إلى 4 ساعات قبل تشغيلها.</p>
                                    </div>
                                </div>
                                <div class="col-md-4">
                                    <div class="p-3 bg-white rounded-3 border h-100 shadow-sm">
                                        <h3 class="h6 fw-bold text-primary mb-2"><i class="fa fa-tv me-1"></i> صناديق الشاشات الكبيرة (OLED/QLED)</h3>
                                        <p class="text-secondary small mb-0">تثبيت فوم هوائي على زوايا الشاشة وتغليفها برول بابلز ثم وضعها داخل صناديق كرتونية مقواة أو خشبية مخصصة تمنع أي ضغط مباشر على البلورات السائلة أو اللوحة الزجاجية.</p>
                                    </div>
                                </div>
                            </div>

                            <!-- روابط أحياء جدة لنقل المكيفات والأجهزة -->
                            <div class="pt-3 border-top">
                                <h4 class="fs-6 fw-bold text-dark mb-3">طلب فني تكييف ونقل أجهزة بأحياء جدة:</h4>
                                <div class="d-flex flex-wrap gap-2">
                                    <a href="/service-areas/hayu-alsafa/" class="btn btn-outline-secondary btn-sm rounded-pill">نقل مكيفات حي الصفا</a>
                                    <a href="/service-areas/moving-furniture-abhor-alshamaliyah/" class="btn btn-outline-secondary btn-sm rounded-pill">نقل أجهزة أبحر الشمالية</a>
                                    <a href="/service-areas/moving-furniture-hayu-alrawdah/" class="btn btn-outline-secondary btn-sm rounded-pill">نقل مكيفات حي الروضة</a>
                                    <a href="/service-areas/hayu-alsalamah/" class="btn btn-outline-secondary btn-sm rounded-pill">نقل أجهزة حي السلامة</a>
                                    <a href="/service-areas/hayu-almarwah/" class="btn btn-outline-secondary btn-sm rounded-pill">نقل مكيفات حي المروة</a>
                                    <a href="/service-areas/moving-furniture-hayu-alhamdaniyah/" class="btn btn-outline-secondary btn-sm rounded-pill">نقل أجهزة حي الحمدانية</a>
                                </div>
                            </div>
                        </div>
'''
    if 'id="appliances-split-ac-and-fridge-protocol"' not in html:
        target = '<div id="faq-section"'
        if target in html:
            html = html.replace(target, appliance_special_content + '\n' + target)

    # Sticky HTML & CSS
    sticky_html = '''
    <div class="mobile-sticky-bar d-lg-none" role="region" aria-label="أزرار التواصل السريع">
        <a href="tel:0592425757" class="mobile-bar-btn call-btn"><i class="fa-solid fa-phone"></i><span>اتصل الآن</span></a>
        <a href="https://wa.me/966592425757" target="_blank" rel="noopener noreferrer" class="mobile-bar-btn whatsapp-btn"><i class="fa-brands fa-whatsapp"></i><span>محادثة واتساب</span></a>
    </div>
'''
    if 'mobile-sticky-bar d-lg-none' not in html:
        html = html.replace('</body>', sticky_html + '\n</body>')

    sticky_style = '''
    @media (max-width: 991px) {
        .mobile-sticky-bar {
            position: fixed; bottom: 0; left: 0; right: 0; z-index: 9999;
            display: flex; gap: 8px; padding: 10px 14px;
            background: rgba(5, 9, 22, 0.95); backdrop-filter: blur(8px);
            box-shadow: 0 -4px 20px rgba(0, 0, 0, 0.3); border-top: 1px solid rgba(255, 115, 0, 0.3);
        }
        .mobile-bar-btn {
            flex: 1; display: flex; align-items: center; justify-content: center; gap: 8px;
            padding: 12px 14px; border-radius: 50px; font-weight: 700; font-size: 0.95rem; text-decoration: none;
        }
        .mobile-bar-btn.call-btn { background: #ff7300; color: #ffffff !important; }
        .mobile-bar-btn.whatsapp-btn { background: #25d366; color: #ffffff !important; }
        .whatsapp-float, .call-float { display: none !important; }
        body { padding-bottom: 72px !important; }
    }
'''
    if 'mobile-sticky-bar' not in html:
        html = html.replace('</style>', sticky_style + '\n</style>')

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(html)
    print('Enriched appliance-moving-in-jeddah/index.html')

enrich_appliances()
