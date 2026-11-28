# -*- coding: utf-8 -*-
import os, re
from bs4 import BeautifulSoup

# 1. Complete 18 Districts
DISTRICTS = [
    ("/service-areas/moving-furniture-abhor-alshamaliyah/", "نقل عفش أبحر الشمالية", "شمال جدة", "أبحر الشمالية"),
    ("/service-areas/abhor-aljanubiyah/", "نقل عفش أبحر الجنوبية", "شمال جدة", "أبحر الجنوبية"),
    ("/service-areas/hayu-alshaati/", "نقل عفش حي الشاطئ", "شمال جدة", "حي الشاطئ"),
    ("/service-areas/hayu-almohammadiyah/", "نقل عفش حي المحمدية", "شمال جدة", "حي المحمدية"),
    ("/service-areas/hayu-albasateen/", "نقل عفش حي البساتين", "شمال جدة", "حي البساتين"),
    ("/service-areas/hayu-alnaeem/", "نقل عفش حي النعيم", "شمال جدة", "حي النعيم"),
    ("/service-areas/moving-furniture-hayu-alhamdaniyah/", "نقل عفش حي الحمدانية", "شمال جدة", "حي الحمدانية"),
    ("/service-areas/hayu-almurjan/", "نقل عفش حي المرجان", "شمال جدة", "حي المرجان"),
    ("/service-areas/hayu-alsafa/", "نقل عفش حي الصفا", "وسط وشرق جدة", "حي الصفا"),
    ("/service-areas/hayu-almarwah/", "نقل عفش حي المروة", "وسط وشرق جدة", "حي المروة"),
    ("/service-areas/moving-furniture-hayu-alrawdah/", "نقل عفش حي الروضة", "وسط جدة", "حي الروضة"),
    ("/service-areas/hayu-alsalamah/", "نقل عفش حي السلامة", "وسط جدة", "حي السلامة"),
    ("/service-areas/hayu-alzahra/", "نقل عفش حي الزهراء", "وسط وغرب جدة", "حي الزهراء"),
    ("/service-areas/hayu-alsamer/", "نقل عفش حي السامر", "شرق جدة", "حي السامر"),
    ("/service-areas/hayu-alhamra/", "نقل عفش حي الحمراء", "وسط وغرب جدة", "حي الحمراء"),
    ("/service-areas/hayu-alfayhaa/", "نقل عفش حي الفيحاء", "وسط وجنوب جدة", "حي الفيحاء"),
    ("/service-areas/hayu-alnaseem/", "نقل عفش حي النسيم", "وسط وجنوب جدة", "حي النسيم"),
    ("/service-areas/hayu-alsulaimaniyah/", "نقل عفش حي السليمانية", "وسط وجنوب جدة", "حي السليمانية"),
]

# Core services for bridges
CORE_SERVICES = [
    ("/dyna-furniture-moving-jeddah/", "دينا نقل عفش جدة", "fa-truck"),
    ("/services/furniture-disassembly-assembly/", "فك وتركيب مطابخ وعفش", "fa-screwdriver-wrench"),
    ("/bedroom-moving-in-jeddah/", "نقل غرف النوم بجدة", "fa-bed"),
    ("/appliance-moving-in-jeddah/", "نقل المكيفات والأجهزة", "fa-snowflake"),
    ("/furniture-packing-in-jeddah/", "تغليف العفش الاحترافي", "fa-box-open"),
    ("/services/moving-home-furniture/", "نقل عفش المنازل والفلل", "fa-house"),
]

# 11 Blog Articles
BLOG_ARTICLES = [
    ("/blog/steps-for-safe-furniture-moving-jeddah/", "خطوات نقل العفش بأمان في جدة", "المنهجية الخماسية الاحترافية لنقل الأثاث دون خدش واحد", "fa-shield-halved"),
    ("/blog/furniture-moving-prices-in-jeddah/", "أسعار نقل العفش بجدة 2026", "دليل شامل وتفصيل تكلفة الشاحنات والعمالة والفك والتركيب", "fa-calculator"),
    ("/blog/best-furniture-packing-materials-guide/", "أفضل مواد تغليف العفش بجدة", "مقارنة البابلز والكرتون والاسترتش لحماية الأثاث من الرطوبة", "fa-box-open"),
    ("/blog/moving-furniture-checklist-jeddah/", "جدول وخطة نقل العفش (Checklist)", "قائمة تفاعلية ذكية لجدولة مهام النقل أسبوعاً بأسبوع", "fa-list-check"),
    ("/blog/moving-large-heavy-furniture-and-appliances-jeddah/", "نقل الأثاث الثقيل والأجهزة", "طرق التعامل مع الخزائن والسلالم الضيقة وونش الرفع", "fa-dolly"),
    ("/blog/moving-furniture-between-cities-from-jeddah/", "نقل العفش بين المدن من جدة", "دليل الشحن للرياض ومكة والمدينة مع وثيقة الضمان", "fa-truck-fast"),
    ("/blog/how-to-choose-furniture-moving-company-jeddah/", "كيف تختار شركة نقل عفش بجدة؟", "10 معايير أساسية لاختيار الشركات المرخصة وتفادي الاحتيال", "fa-clipboard-check"),
    ("/blog/dyna-furniture-moving-prices-jeddah/", "أسعار دينا نقل العفش بجدة 2026", "دليل تكلفة استئجار دينا صندوق مقفل مجهزة حسب أحياء جدة", "fa-truck"),
    ("/blog/kitchen-moving-marble-cutting-jeddah/", "دليل فك ونقل وتعديل المطابخ وقص الرخام", "إرشادات تفصيل الدواليب وقص الرخام الطبيعي والصناعي بالليزر", "fa-utensils"),
    ("/blog/filipino-furniture-moving-labor-jeddah/", "نقل عفش بجدة عمالة فلبينية محترفة", "مزايا العمالة الفلبينية ومعدات الرفع الميكانيكية للسلامة", "fa-people-carry-box"),
    ("/blog/split-ac-moving-freon-guide-jeddah/", "دليل فك ونقل مكيفات السبلت وحفظ الفريون", "طريقة Pump Down لسحب غاز الفريون وإعادة تمديد النحاس بأمان", "fa-snowflake"),
]

# 14 Service Pages
SERVICES_LIST = [
    ("best-furniture-moving-company-jeddah/index.html", "أفضل شركة نقل عفش بجدة"),
    ("services/moving-home-furniture/index.html", "نقل عفش المنازل والفلل بجدة"),
    ("furniture-moving-inside-jeddah/index.html", "نقل العفش داخل أحياء جدة"),
    ("services/moving-office-furniture/index.html", "نقل أثاث المكاتب والشركات بجدة"),
    ("services/instant-furniture-moving/index.html", "نقل عفش فوري وسريع اليوم بجدة"),
    ("services/moving-furniture-between/index.html", "نقل العفش بين المدن من جدة"),
    ("services/furniture-disassembly-assembly/index.html", "فك وتركيب العفش والمطابخ بجدة"),
    ("furniture-packing-in-jeddah/index.html", "تغليف العفش الاحترافي بجدة"),
    ("services/skilled-technical-labor/index.html", "عمالة فنية مدربة لنقل العفش بجدة"),
    ("services/specialized-office-moving-labor/index.html", "عمالة متخصصة لنقل وتجهيز المكاتب"),
    ("dyna-furniture-moving-jeddah/index.html", "دينا نقل عفش جدة مجهزة"),
    ("bedroom-moving-in-jeddah/index.html", "نقل غرف النوم والمجالس بجدة"),
    ("appliance-moving-in-jeddah/index.html", "نقل الأجهزة الكهربائية والمكيفات"),
    ("heavy-furniture-moving-jeddah/index.html", "نقل الأثاث الثقيل والخزائن بجدة")
]

def generate_district_mesh_html(current_url):
    other_districts = [d for d in DISTRICTS if d[0] != current_url]
    html = f'''
                    <!-- شبكة الربط الداخلي العنكبوتية المتقدمة (SEO Geo-Mesh & Service Bridge) -->
                    <div class="content-box internal-linking-network my-5 p-4 rounded-4 shadow-sm border" style="background: #ffffff; border-color: #e2e8f0 !important;">
                        <div class="d-flex align-items-center gap-2 mb-3">
                            <i class="fa-solid fa-network-wired fs-4 text-primary"></i>
                            <h3 class="fs-5 fw-bold mb-0 text-dark">الخدمات المتاحة وشبكة الأحياء المتصلة بجدة</h3>
                        </div>
                        <p class="text-secondary small mb-4">
                            نوفر تغطية لوجستية متكاملة تربط هذا الحي بكافة أحياء جدة الـ 18 مع باقة خدمات فك، تغليف، ونقل متخصصة بضمان شامل:
                        </p>

                        <!-- جسر الخدمات الأساسية -->
                        <h4 class="h6 fw-bold text-dark mb-3"><i class="fa-solid fa-truck-ramp-box text-primary me-1"></i> خدمات نقل العفش المتاحة في الحي:</h4>
                        <div class="row g-2 mb-4">
    '''
    for s_url, s_name, s_icon in CORE_SERVICES:
        html += f'''                            <div class="col-md-4 col-sm-6">
                                <a href="{s_url}" class="d-flex align-items-center gap-2 p-2 px-3 rounded-3 text-decoration-none border bg-light text-dark h-100 transition shadow-sm hover-shadow">
                                    <i class="fa {s_icon} text-primary"></i>
                                    <span class="small fw-bold">{s_name}</span>
                                </a>
                            </div>
    '''
    html += '''                        </div>

                        <!-- شبكة الأحياء الـ 18 المخدومة -->
                        <h4 class="h6 fw-bold text-dark mb-3"><i class="fa-solid fa-map-location-dot text-primary me-1"></i> تغطية النقل لكافة أحياء جدة المتصلة (18 حياً):</h4>
                        <div class="row g-2 mb-4">
    '''
    for d_url, d_name, d_region, _ in other_districts:
        html += f'''                            <div class="col-lg-3 col-md-4 col-sm-6">
                                <a href="{d_url}" class="d-flex align-items-center justify-content-between p-2 px-3 rounded-3 text-decoration-none border bg-white text-dark h-100 shadow-sm transition hover-shadow">
                                    <span class="small fw-bold">{d_name}</span>
                                    <span class="badge bg-secondary-subtle text-secondary-emphasis" style="font-size: 0.7rem;">{d_region}</span>
                                </a>
                            </div>
    '''
    html += '''                        </div>

                        <!-- روابط الثقة والأسعار -->
                        <div class="p-3 rounded-3 border bg-light d-flex flex-wrap justify-content-between align-items-center gap-2">
                            <span class="small text-secondary"><i class="fa-solid fa-shield-halved text-success me-1"></i> جميع الخدمات مشمولة بـ <a href="/guarantee/" class="fw-bold text-primary text-decoration-none">الضمان الذهبي والتعويض المالي</a></span>
                            <div class="d-flex gap-2">
                                <a href="/blog/furniture-moving-prices-in-jeddah/" class="btn btn-outline-dark btn-sm rounded-pill px-3">دليل أسعار النقل 2026</a>
                                <a href="/contact-us/" class="btn btn-main btn-sm rounded-pill px-3">احجز موعدك الآن</a>
                            </div>
                        </div>
                    </div>
    '''
    return html

def update_all_district_pages():
    print("Updating 18 district pages with 18-district geo mesh...")
    for d_url, d_name, d_reg, _ in DISTRICTS:
        file_path = d_url.strip('/') + '/index.html'
        if not os.path.exists(file_path):
            print(f"Warning: {file_path} not found!")
            continue
        with open(file_path, 'r', encoding='utf-8') as f:
            html = f.read()

        mesh_block = generate_district_mesh_html(d_url)

        # Replace existing mesh if present, else insert
        if 'class="content-box internal-linking-network' in html:
            html = re.sub(r'<!-- شبكة الربط الداخلي العنكبوتية المتقدمة.*?</div>\s*</div>\s*</div>', mesh_block.strip(), html, flags=re.DOTALL)
        else:
            target = '<!-- بنر تواصل سريع في نهاية الصفحة -->'
            if target in html:
                html = html.replace(target, mesh_block + '\n' + target)
            else:
                target2 = '<!-- Footer -->'
                if target2 in html:
                    html = html.replace(target2, mesh_block + '\n' + target2)
                else:
                    idx = html.rfind('<footer')
                    if idx != -1:
                        html = html[:idx] + mesh_block + '\n' + html[idx:]

        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(html)
        print(f" -> Updated mesh in: {file_path}")

def generate_service_geo_mesh_html(service_name):
    html = f'''
                    <!-- شبكة التغطية الجغرافية للأحياء لخدمة {service_name} -->
                    <div class="service-geo-coverage my-5 p-4 rounded-4 shadow-sm border bg-white" style="border-color: #e2e8f0 !important;">
                        <div class="d-flex align-items-center gap-2 mb-3">
                            <i class="fa-solid fa-map-location-dot fs-4 text-primary"></i>
                            <h3 class="fs-5 fw-bold mb-0 text-dark">نطاق تغطية {service_name} في كافة أحياء جدة الـ 18</h3>
                        </div>
                        <p class="text-secondary small mb-4">
                            نوفر شاحناتنا وكوادرنا الفنية لتقديم هذه الخدمة في كافة نطاقات وأحياء جدة بسرعة استجابة فائقة وضمان سلامة المنقولات 100%:
                        </p>
                        <div class="row g-2 mb-4">
    '''
    for d_url, d_name, d_region, _ in DISTRICTS:
        html += f'''                            <div class="col-lg-3 col-md-4 col-sm-6">
                                <a href="{d_url}" class="d-flex align-items-center justify-content-between p-2 px-3 rounded-3 text-decoration-none border bg-light text-dark h-100 shadow-sm transition hover-shadow">
                                    <span class="small fw-bold">{d_name}</span>
                                    <span class="badge bg-white text-secondary border" style="font-size: 0.7rem;">{d_region}</span>
                                </a>
                            </div>
    '''
    html += f'''                        </div>
                        <div class="p-3 rounded-3 border bg-light d-flex flex-wrap justify-content-between align-items-center gap-2">
                            <span class="small text-secondary"><i class="fa-solid fa-file-shield text-success me-1"></i> احصل على تسعيرة فورية مخصصة لحيّك السكني مع خصم الحجز المسبق</span>
                            <div class="d-flex gap-2">
                                <a href="/service-areas/" class="btn btn-outline-dark btn-sm rounded-pill px-3">خريطة أحياء جدة الكاملة</a>
                                <a href="tel:0592425757" class="btn btn-main btn-sm rounded-pill px-3"><i class="fa fa-phone me-1"></i> اتصل للحجز</a>
                            </div>
                        </div>
                    </div>
    '''
    return html

def update_all_service_pages():
    print("\nUpdating 14 service pages with 18-district geo coverage...")
    for rel_path, s_name in SERVICES_LIST:
        if not os.path.exists(rel_path):
            continue
        with open(rel_path, 'r', encoding='utf-8') as f:
            html = f.read()

        geo_block = generate_service_geo_mesh_html(s_name)

        if 'class="service-geo-coverage' in html:
            html = re.sub(r'<!-- شبكة التغطية الجغرافية للأحياء.*?</div>\s*</div>\s*</div>', geo_block.strip(), html, flags=re.DOTALL)
        else:
            idx = html.rfind('<footer')
            if idx != -1:
                html = html[:idx] + geo_block + '\n' + html[idx:]

        with open(rel_path, 'w', encoding='utf-8') as f:
            f.write(html)
        print(f" -> Updated geo coverage in: {rel_path}")

def generate_blog_related_widget(current_url):
    other_articles = [b for b in BLOG_ARTICLES if b[0] != current_url]
    html = f'''
                    <!-- شبكة الربط الداخلي الذكية للمدونة (Related Articles & Service Hub) -->
                    <div class="blog-internal-linking-hub my-5 p-4 rounded-4 shadow-sm border bg-white" style="border-color: #e2e8f0 !important;">
                        <div class="d-flex align-items-center gap-2 mb-3">
                            <i class="fa-solid fa-book-bookmark fs-4 text-primary"></i>
                            <h3 class="fs-5 fw-bold mb-0 text-dark">أدلة ومقالات إرشادية ذات صلة لنقل العفش بجدة</h3>
                        </div>
                        <p class="text-secondary small mb-4">
                            استكشف المزيد من الإرشادات التخصصية وخطط الأسعار المحدثة لضمان انتقال آمن لمنزلك أو مكتبك:
                        </p>
                        <div class="row g-3 mb-4">
    '''
    for url, title, desc, icon in other_articles:
        html += f'''                            <div class="col-md-6">
                                <a href="{url}" class="d-block p-3 rounded-3 text-decoration-none border bg-light h-100 transition shadow-sm hover-shadow">
                                    <div class="fw-bold text-dark small mb-1"><i class="fa-solid {icon} text-primary me-1"></i> {title}</div>
                                    <div class="text-secondary" style="font-size: 0.78rem;">{desc}</div>
                                </a>
                            </div>
    '''
    html += '''                        </div>

                        <!-- جسر الخدمات المرتبطة بالمقال -->
                        <div class="p-3 rounded-3 border bg-light d-flex flex-wrap justify-content-between align-items-center gap-2">
                            <div>
                                <span class="fw-bold text-dark small d-block mb-1"><i class="fa-solid fa-truck text-primary me-1"></i> جاهز للانتقال في جدة؟</span>
                                <span class="text-secondary" style="font-size: 0.8rem;">نوفر سيارات دينا مجهزة، فنيي فك وتركيب مطابخ، وتغليفاً شاملاً مع وثيقة <a href="/guarantee/" class="fw-bold text-primary text-decoration-none">الضمان الذهبي</a>.</span>
                            </div>
                            <div class="d-flex gap-2">
                                <a href="/services/" class="btn btn-outline-dark btn-sm rounded-pill px-3">تصفح الخدمات</a>
                                <a href="tel:0592425757" class="btn btn-main btn-sm rounded-pill px-3"><i class="fa fa-phone me-1"></i> 0592425757</a>
                            </div>
                        </div>
                    </div>
    '''
    return html

def update_all_blog_posts():
    print("\nUpdating all 11 blog posts with 11-blog mesh...")
    for url, title, desc, icon in BLOG_ARTICLES:
        slug = url.replace('/blog/', '').strip('/')
        post_path = f'blog/{slug}/index.html'
        if not os.path.exists(post_path):
            print(f"Warning: {post_path} not found!")
            continue
        with open(post_path, 'r', encoding='utf-8') as f:
            html = f.read()

        widget = generate_blog_related_widget(url)

        if 'class="blog-internal-linking-hub' in html:
            html = re.sub(r'<!-- شبكة الربط الداخلي الذكية للمدونة.*?</div>\s*</div>\s*</div>', widget.strip(), html, flags=re.DOTALL)
        else:
            idx = html.rfind('<footer')
            if idx != -1:
                html = html[:idx] + widget + '\n' + html[idx:]

        with open(post_path, 'w', encoding='utf-8') as f:
            f.write(html)
        print(f" -> Updated blog hub in: {post_path}")

def update_blog_index_page():
    print("\nUpdating blog/index.html with all 11 articles & schema...")
    path = 'blog/index.html'
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()

    # The 4 new blog cards to append if not present
    new_cards_html = '''
                    <!-- Article 8: Dyna Prices 2026 -->
                    <div class="col-md-6 col-lg-4" data-aos="fade-up" data-aos-delay="100">
                        <div class="blog-card">
                            <div class="blog-card-header">
                                <div class="blog-card-icon" style="background: rgba(16, 185, 129, 0.1); color: #10b981;">
                                    <i class="fa-solid fa-truck"></i>
                                </div>
                                <span class="blog-card-badge" style="background: #d1fae5; color: #065f46;">أسعار وأسطول</span>
                            </div>
                            <div class="blog-card-body">
                                <h3 class="blog-card-title">
                                    <a href="/blog/dyna-furniture-moving-prices-jeddah/" class="text-decoration-none text-dark">
                                        أسعار دينا نقل عفش بجدة 2026 | تكلفة استئجار دينا مجهزة بالأحياء
                                    </a>
                                </h3>
                                <p class="blog-card-desc">
                                    دليل تفصيلي لأسعار تأجير شاحنات الدينا المقفلة والمفتوحة بجدة مع أجور العمالة والمسافات وضمان حماية العفش.
                                </p>
                            </div>
                            <div class="blog-card-footer">
                                <a href="/blog/dyna-furniture-moving-prices-jeddah/" class="blog-card-link">
                                    <span>قراءة المقال</span>
                                    <i class="fa-solid fa-arrow-left"></i>
                                </a>
                                <span class="blog-card-time">
                                    <i class="fa-regular fa-clock"></i> 9 دقائق قراءة
                                </span>
                            </div>
                        </div>
                    </div>

                    <!-- Article 9: Kitchen Moving & Marble Cutting -->
                    <div class="col-md-6 col-lg-4" data-aos="fade-up" data-aos-delay="150">
                        <div class="blog-card">
                            <div class="blog-card-header">
                                <div class="blog-card-icon" style="background: rgba(245, 158, 11, 0.1); color: #f59e0b;">
                                    <i class="fa-solid fa-utensils"></i>
                                </div>
                                <span class="blog-card-badge" style="background: #fef3c7; color: #92400e;">مطابخ وتعديل</span>
                            </div>
                            <div class="blog-card-body">
                                <h3 class="blog-card-title">
                                    <a href="/blog/kitchen-moving-marble-cutting-jeddah/" class="text-decoration-none text-dark">
                                        دليل فك ونقل وتعديل المطابخ وقص الرخام بجدة | نجارين وفنيين محترفين
                                    </a>
                                </h3>
                                <p class="blog-card-desc">
                                    خطوات تفكيك وتعديل خزائن المطبخ، قص الرخام الطبيعي والصناعي بأجهزة الليزر وتمديد شبكات السباكة والغاز.
                                </p>
                            </div>
                            <div class="blog-card-footer">
                                <a href="/blog/kitchen-moving-marble-cutting-jeddah/" class="blog-card-link">
                                    <span>قراءة المقال</span>
                                    <i class="fa-solid fa-arrow-left"></i>
                                </a>
                                <span class="blog-card-time">
                                    <i class="fa-regular fa-clock"></i> 10 دقائق قراءة
                                </span>
                            </div>
                        </div>
                    </div>

                    <!-- Article 10: Filipino Labor -->
                    <div class="col-md-6 col-lg-4" data-aos="fade-up" data-aos-delay="200">
                        <div class="blog-card">
                            <div class="blog-card-header">
                                <div class="blog-card-icon" style="background: rgba(59, 130, 246, 0.1); color: #3b82f6;">
                                    <i class="fa-solid fa-people-carry-box"></i>
                                </div>
                                <span class="blog-card-badge" style="background: #dbeafe; color: #1e40af;">عمالة ماهرة</span>
                            </div>
                            <div class="blog-card-body">
                                <h3 class="blog-card-title">
                                    <a href="/blog/filipino-furniture-moving-labor-jeddah/" class="text-decoration-none text-dark">
                                        نقل عفش بجدة عمالة فلبينية محترفة | سرعة ودقة وأعلى معايير الأمان
                                    </a>
                                </h3>
                                <p class="blog-card-desc">
                                    لماذا يفضل أهالي جدة العمالة الفلبينية لنقل العفش؟ تدريب احترافي، سرعة إنجاز، ومناولة ذكية للأثاث الفاخر والتحف.
                                </p>
                            </div>
                            <div class="blog-card-footer">
                                <a href="/blog/filipino-furniture-moving-labor-jeddah/" class="blog-card-link">
                                    <span>قراءة المقال</span>
                                    <i class="fa-solid fa-arrow-left"></i>
                                </a>
                                <span class="blog-card-time">
                                    <i class="fa-regular fa-clock"></i> 8 دقائق قراءة
                                </span>
                            </div>
                        </div>
                    </div>

                    <!-- Article 11: Split AC Moving -->
                    <div class="col-md-6 col-lg-4" data-aos="fade-up" data-aos-delay="250">
                        <div class="blog-card">
                            <div class="blog-card-header">
                                <div class="blog-card-icon" style="background: rgba(2, 132, 199, 0.1); color: #0284c7;">
                                    <i class="fa-solid fa-snowflake"></i>
                                </div>
                                <span class="blog-card-badge" style="background: #e0f2fe; color: #0369a1;">تكييف وتبريد</span>
                            </div>
                            <div class="blog-card-body">
                                <h3 class="blog-card-title">
                                    <a href="/blog/split-ac-moving-freon-guide-jeddah/" class="text-decoration-none text-dark">
                                        دليل فك ونقل مكيفات السبلت وحفظ الفريون بجدة | فنيين تكييف معتمدين
                                    </a>
                                </h3>
                                <p class="blog-card-desc">
                                    بروتوكول حبس غاز الفريون داخل الكمبروسر بتقنية Pump Down، فك وتمديد مواسير النحاس وتركيب الوحدات بضمان التبريد.
                                </p>
                            </div>
                            <div class="blog-card-footer">
                                <a href="/blog/split-ac-moving-freon-guide-jeddah/" class="blog-card-link">
                                    <span>قراءة المقال</span>
                                    <i class="fa-solid fa-arrow-left"></i>
                                </a>
                                <span class="blog-card-time">
                                    <i class="fa-regular fa-clock"></i> 9 دقائق قراءة
                                </span>
                            </div>
                        </div>
                    </div>
    '''

    if '/blog/dyna-furniture-moving-prices-jeddah/' not in html:
        # Find closing of the article cards row before </section>
        # In blog/index.html, articles are inside <div class="row g-4">
        target_close = '<!-- Article 7: How to Choose Moving Company -->'
        idx = html.find(target_close)
        if idx != -1:
            end_card_7 = html.find('</div>\n                    </div>\n\n                </div>', idx)
            if end_card_7 != -1:
                html = html[:end_card_7 + 27] + new_cards_html + html[end_card_7 + 27:]
            else:
                # fallback
                end_div = html.find('</div>\n                </div>\n            </div>\n        </section>')
                if end_div != -1:
                    html = html[:end_div] + new_cards_html + html[end_div:]

    # Also update blogPost array in Schema JSON-LD
    schema_posts_json = '''
        {
          "@type": "BlogPosting",
          "headline": "خطوات نقل العفش بأمان في جدة | الدليل الشامل من الفك والتغليف حتى الترتيب",
          "url": "https://homo-ve.com/blog/steps-for-safe-furniture-moving-jeddah/"
        },
        {
          "@type": "BlogPosting",
          "headline": "أسعار نقل العفش بجدة 2026 | تكلفة نقل الأثاث والعوامل المؤثرة",
          "url": "https://homo-ve.com/blog/furniture-moving-prices-in-jeddah/"
        },
        {
          "@type": "BlogPosting",
          "headline": "أفضل مواد تغليف العفش لحماية الأثاث أثناء النقل في جدة",
          "url": "https://homo-ve.com/blog/best-furniture-packing-materials-guide/"
        },
        {
          "@type": "BlogPosting",
          "headline": "جدول وخطة نقل العفش في جدة خطوة بخطوة | قائمة التحقق الذكية (Checklist)",
          "url": "https://homo-ve.com/blog/moving-furniture-checklist-jeddah/"
        },
        {
          "@type": "BlogPosting",
          "headline": "كيفية نقل الأثاث الثقيل والأجهزة الكهربائية بأمان في عماير وأبراج جدة",
          "url": "https://homo-ve.com/blog/moving-large-heavy-furniture-and-appliances-jeddah/"
        },
        {
          "@type": "BlogPosting",
          "headline": "نقل العفش بين المدن من جدة إلى الرياض، مكة، المدينة والدمام | الدليل الكامل",
          "url": "https://homo-ve.com/blog/moving-furniture-between-cities-from-jeddah/"
        },
        {
          "@type": "BlogPosting",
          "headline": "كيف تختار شركة نقل عفش بجدة؟ 10 معايير مهمة قبل التعاقد",
          "url": "https://homo-ve.com/blog/how-to-choose-furniture-moving-company-jeddah/"
        },
        {
          "@type": "BlogPosting",
          "headline": "أسعار دينا نقل عفش بجدة 2026 | تكلفة استئجار دينا مجهزة بالأحياء",
          "url": "https://homo-ve.com/blog/dyna-furniture-moving-prices-jeddah/"
        },
        {
          "@type": "BlogPosting",
          "headline": "دليل فك ونقل وتعديل المطابخ وقص الرخام بجدة | نجارين وفنيين محترفين",
          "url": "https://homo-ve.com/blog/kitchen-moving-marble-cutting-jeddah/"
        },
        {
          "@type": "BlogPosting",
          "headline": "نقل عفش بجدة عمالة فلبينية محترفة | سرعة ودقة وأعلى معايير الأمان",
          "url": "https://homo-ve.com/blog/filipino-furniture-moving-labor-jeddah/"
        },
        {
          "@type": "BlogPosting",
          "headline": "دليل فك ونقل مكيفات السبلت وحفظ الفريون بجدة | فنيين تكييف معتمدين",
          "url": "https://homo-ve.com/blog/split-ac-moving-freon-guide-jeddah/"
        }'''

    # Replace schema blogPost array
    html = re.sub(r'"blogPost":\s*\[.*?\]\s*}', f'"blogPost": [\n{schema_posts_json}\n      ]\n    }}', html, flags=re.DOTALL)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(" -> Updated blog/index.html successfully!")

def update_service_areas_index_page():
    print("\nUpdating service-areas/index.html with all 18 districts & schema...")
    path = 'service-areas/index.html'
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()

    # Update Schema areaServed to include all 18 districts
    schema_areas = ',\n'.join([f'            {{"@type": "AdministrativeArea", "name": "{d[1]} {d[2]}"}}' for d in DISTRICTS])
    html = re.sub(r'"areaServed":\s*\[.*?\]', f'"areaServed": [\n{schema_areas}\n          ]', html, flags=re.DOTALL)

    # In service-areas/index.html, build a clean, unified grid of all 18 districts
    # Let's inspect the cards container
    # We can replace the cards grid or update the dummy cards
    # Let's replace the cards container with all 18 cards!
    grid_cards_html = ''
    images = [
        "../image/moving-furniture-abhor-alshamaliyah.webp",
        "../image/abhor-aljanubiyah.webp",
        "../image/hayu-alshaati.webp",
        "../image/hayu-almohammadiyah.webp",
        "../image/hayu-albasateen.webp",
        "../image/hayu-alnaeem.webp",
        "../image/moving-furniture-hayu-alhamdaniyah.webp",
        "../image/hayu-almurjan.webp",
        "../image/hayu-alsafa.webp",
        "../image/hayu-almarwah.webp",
        "../image/moving-furniture-hayu-alrawdah.webp",
        "../image/hayu-alsalamah.webp",
        "../image/hayu-alzahra.webp",
        "../image/hayu-alsamer.webp",
        "../image/hayu-alhamra.webp",
        "../image/hayu-alfayhaa.webp",
        "../image/hayu-alnaseem.webp",
        "../image/hayu-alsulaimaniyah.webp",
    ]

    for i, (d_url, d_name, d_reg, d_short) in enumerate(DISTRICTS):
        img_src = images[i] if i < len(images) else "../image/logoo.webp"
        grid_cards_html += f'''
                <!-- District Card {i+1}: {d_name} -->
                <div class="col-lg-4 col-md-6" data-aos="fade-up" data-aos-delay="{50 * (i % 6)}">
                    <div class="area-card">
                        <div class="area-img-wrapper">
                            <img src="../image/logoo.webp" alt="{d_name}" class="area-img" loading="lazy">
                            <span class="area-badge">{d_reg}</span>
                            <span class="area-time-badge"><i class="fa-solid fa-bolt me-1"></i> استجابة 20 دقيقة</span>
                        </div>
                        <div class="area-content">
                            <h3 class="area-title">{d_name}</h3>
                            <div class="area-features">
                                <span class="area-feature-tag"><i class="fa-solid fa-truck text-warning me-1"></i>دينا مقفلة</span>
                                <span class="area-feature-tag"><i class="fa-solid fa-shield text-success me-1"></i>ضمان شامل</span>
                                <span class="area-feature-tag"><i class="fa-solid fa-screwdriver-wrench text-info me-1"></i>فك وتركيب</span>
                            </div>
                            <p class="area-desc">
                                خدمات نقل وتغليف العفش التخصصية في {d_short} بجدة مع أحدث شاحنات الدينا، فنيي فك غرف النوم والمطابخ، وتأمين كامل للمنقولات.
                            </p>
                            <div class="area-footer">
                                <a href="{d_url}" class="area-link">
                                    <span>تفاصيل تغطية الحي</span>
                                    <i class="fa-solid fa-arrow-left"></i>
                                </a>
                                <a href="tel:0592425757" class="area-call-btn">
                                    <i class="fa-solid fa-phone me-1"></i> طلب الخدمة
                                </a>
                            </div>
                        </div>
                    </div>
                </div>
'''

    # Replace the existing area-cards row
    # The row starts after `<div class="row g-4" id="areas-grid">` or similar
    # Let's inspect where area-card starts and ends in service-areas/index.html
    card_start = html.find('<div class="col-lg-4 col-md-6" data-aos="fade-up"')
    if card_start == -1:
        card_start = html.find('<div class="col-lg-4 col-md-6"')
    
    # Find closing before </section> or next section
    # Let's check what comes after the last card
    last_card_end = html.rfind('class="area-card"')
    if last_card_end != -1:
        # Find closing of col-lg-4
        col_end = html.find('</div>\n            </div>', last_card_end)
        if col_end != -1:
            col_end = html.find('</div>', col_end + 15)
            # Replace from card_start to col_end with grid_cards_html
            # Let's verify cleanly
            # Using regex to replace the row content
            row_start = html.rfind('<div class="row g-4', 0, card_start)
            row_end = html.find('</div>\n        </div>\n    </section>', row_start)
            if row_start != -1 and row_end != -1:
                row_opening = html[row_start:html.find('>', row_start) + 1]
                html = html[:row_start] + row_opening + '\n' + grid_cards_html + '\n            </div>' + html[row_end + 6:]
                print(" -> Replaced district cards grid with all 18 districts!")

    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(" -> Updated service-areas/index.html successfully!")

def update_homepage_coverage():
    print("\nUpdating index.html coverage section with all 18 districts...")
    path = 'index.html'
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()

    # Build coverage links for all 18 districts
    cov_links_html = ''
    for d_url, d_name, d_reg, d_short in DISTRICTS:
        cov_links_html += f'''            <div class="col-6 col-md-4 col-lg-3">
              <a href="{d_url}" class="coverage-card d-block p-3 rounded-3 text-decoration-none bg-white border h-100 shadow-sm transition hover-shadow">
                <div class="d-flex align-items-center justify-content-between mb-1">
                  <div class="fw-bold text-dark fs-6"><i class="fa-solid fa-location-dot text-danger me-1"></i> {d_name}</div>
                  <span class="badge bg-light text-secondary border" style="font-size: 0.68rem;">{d_reg}</span>
                </div>
                <small class="text-muted d-block">خدمة سريعة في {d_short} دينا وعمالة وضمان</small>
              </a>
            </div>\n'''

    cov_links_html += '''            <div class="col-12 col-md-8 col-lg-6 mx-auto mt-3 text-center">
              <a href="/service-areas/" class="btn btn-outline-primary btn-sm rounded-pill px-4 py-2 fw-bold">
                <i class="fa-solid fa-map-location-dot me-2"></i> استكشف خريطة كافة أحياء ومناطق جدة الـ 18 المخدومة
              </a>
            </div>\n'''

    # Find coverage section row
    cov_start = html.find('id="coverage"')
    if cov_start != -1:
        row_start = html.find('<div class="row g-3">', cov_start)
        if row_start == -1:
            row_start = html.find('<div class="row g-3', cov_start)
        row_end = html.find('</div>\n      </div>\n    </section>', row_start)
        if row_start != -1 and row_end != -1:
            row_opening = html[row_start:html.find('>', row_start) + 1]
            html = html[:row_start] + row_opening + '\n' + cov_links_html + '          </div>' + html[row_end + 6:]
            print(" -> Updated coverage section in index.html with all 18 districts!")

    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)

def update_sitemap():
    print("\nUpdating sitemap.xml with 9 new URLs...")
    path = 'sitemap.xml'
    with open(path, 'r', encoding='utf-8') as f:
        xml = f.read()

    new_urls = [
        ("https://homo-ve.com/service-areas/hayu-alfayhaa/", "0.80"),
        ("https://homo-ve.com/service-areas/hayu-alhamra/", "0.80"),
        ("https://homo-ve.com/service-areas/hayu-almurjan/", "0.80"),
        ("https://homo-ve.com/service-areas/hayu-alnaseem/", "0.80"),
        ("https://homo-ve.com/service-areas/hayu-alsulaimaniyah/", "0.80"),
        ("https://homo-ve.com/blog/dyna-furniture-moving-prices-jeddah/", "0.75"),
        ("https://homo-ve.com/blog/kitchen-moving-marble-cutting-jeddah/", "0.75"),
        ("https://homo-ve.com/blog/filipino-furniture-moving-labor-jeddah/", "0.75"),
        ("https://homo-ve.com/blog/split-ac-moving-freon-guide-jeddah/", "0.75"),
    ]

    additions = ""
    for url, prio in new_urls:
        if f"<ns0:loc>{url}</ns0:loc>" not in xml and f"<loc>{url}</loc>" not in xml:
            additions += f'''  <ns0:url>
    <ns0:loc>{url}</ns0:loc>
    <ns0:lastmod>2026-11-28</ns0:lastmod>
    <ns0:changefreq>monthly</ns0:changefreq>
    <ns0:priority>{prio}</ns0:priority>
  </ns0:url>\n'''

    if additions:
        xml = xml.replace('</ns0:urlset>', additions + '</ns0:urlset>')
        with open(path, 'w', encoding='utf-8') as f:
            f.write(xml)
        print(f" -> Added {len(new_urls)} URLs to sitemap.xml")
    else:
        print(" -> All URLs already present in sitemap.xml")

if __name__ == '__main__':
    update_all_district_pages()
    update_all_service_pages()
    update_all_blog_posts()
    update_blog_index_page()
    update_service_areas_index_page()
    update_homepage_coverage()
    update_sitemap()
    print("\n=== All sitewide updates completed successfully! ===")
