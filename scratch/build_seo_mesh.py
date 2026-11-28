import os, re
from bs4 import BeautifulSoup

# Define all 13 Jeddah districts
DISTRICTS = [
    ("/service-areas/moving-furniture-abhor-alshamaliyah/", "نقل عفش أبحر الشمالية", "شمال جدة"),
    ("/service-areas/abhor-aljanubiyah/", "نقل عفش أبحر الجنوبية", "شمال جدة"),
    ("/service-areas/hayu-alshaati/", "نقل عفش حي الشاطئ", "شمال جدة"),
    ("/service-areas/hayu-almohammadiyah/", "نقل عفش حي المحمدية", "شمال جدة"),
    ("/service-areas/hayu-albasateen/", "نقل عفش حي البساتين", "شمال جدة"),
    ("/service-areas/hayu-alnaeem/", "نقل عفش حي النعيم", "شمال جدة"),
    ("/service-areas/moving-furniture-hayu-alhamdaniyah/", "نقل عفش حي الحمدانية", "شمال جدة"),
    ("/service-areas/hayu-alsafa/", "نقل عفش حي الصفا", "وسط وشرق جدة"),
    ("/service-areas/hayu-almarwah/", "نقل عفش حي المروة", "وسط وشرق جدة"),
    ("/service-areas/moving-furniture-hayu-alrawdah/", "نقل عفش حي الروضة", "وسط وشرق جدة"),
    ("/service-areas/hayu-alsalamah/", "نقل عفش حي السلامة", "وسط وشرق جدة"),
    ("/service-areas/hayu-alzahra/", "نقل عفش حي الزهراء", "وسط وشرق جدة"),
    ("/service-areas/hayu-alsamer/", "نقل عفش حي السامر", "وسط وشرق جدة"),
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

# Blog articles
BLOG_ARTICLES = [
    ("/blog/furniture-moving-prices-in-jeddah/", "أسعار نقل العفش بجدة 2026"),
    ("/blog/moving-furniture-checklist-jeddah/", "قائمة التحقق وخطوات النقل"),
    ("/blog/how-to-choose-furniture-moving-company-jeddah/", "كيف تختار أفضل شركة نقل عفش"),
    ("/blog/best-furniture-packing-materials-guide/", "دليل مواد التغليف الاحترافية"),
    ("/blog/moving-furniture-between-cities-from-jeddah/", "نقل العفش بين المدن من جدة"),
    ("/blog/moving-large-heavy-furniture-and-appliances-jeddah/", "نقل الأثاث الثقيل والأجهزة"),
    ("/blog/steps-for-safe-furniture-moving-jeddah/", "خطوات نقل العفش بأمان تام"),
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
                            نوفر تغطية لوجستية متكاملة تربط هذا الحي بكافة أحياء جدة مع باقة خدمات فك، تغليف، ونقل متخصصة بضمان شامل:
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

                        <!-- شبكة الأحياء المجاورة المخدومة -->
                        <h4 class="h6 fw-bold text-dark mb-3"><i class="fa-solid fa-map-location-dot text-primary me-1"></i> تغطية النقل لكافة أحياء جدة المتصلة:</h4>
                        <div class="row g-2 mb-4">
    '''
    for d_url, d_name, d_region in other_districts:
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

def update_district_pages():
    for d_url, d_name, d_reg in DISTRICTS:
        file_path = d_url.strip('/') + '/index.html'
        if not os.path.exists(file_path):
            continue
        with open(file_path, 'r', encoding='utf-8') as f:
            html = f.read()

        mesh_block = generate_district_mesh_html(d_url)

        # Remove existing #nearby-links if present
        if 'id="nearby-links"' in html:
            html = re.sub(r'<div class="content-box[^>]*id="nearby-links".*?</div>\s*</div>', '', html, flags=re.DOTALL)

        if 'class="content-box internal-linking-network' not in html:
            # Inject before the final call banner in content
            target = '<!-- بنر تواصل سريع في نهاية الصفحة -->'
            if target in html:
                html = html.replace(target, mesh_block + '\n' + target)
            else:
                target2 = '<!-- Footer -->'
                html = html.replace(target2, mesh_block + '\n' + target2)

        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(html)
        print(f'Updated district mesh in: {file_path}')

update_district_pages()

# 14 Service pages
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

def generate_service_geo_mesh_html(service_name):
    html = f'''
                    <!-- شبكة التغطية الجغرافية للأحياء لخدمة {service_name} -->
                    <div class="service-geo-coverage my-5 p-4 rounded-4 shadow-sm border bg-white" style="border-color: #e2e8f0 !important;">
                        <div class="d-flex align-items-center gap-2 mb-3">
                            <i class="fa-solid fa-map-location-dot fs-4 text-primary"></i>
                            <h3 class="fs-5 fw-bold mb-0 text-dark">نطاق تغطية {service_name} في أحياء جدة</h3>
                        </div>
                        <p class="text-secondary small mb-4">
                            نوفر شاحناتنا وكوادرنا الفنية لتقديم هذه الخدمة في كافة نطاقات وأحياء جدة بسرعة استجابة فائقة وضمان سلامة المنقولات 100%:
                        </p>
                        <div class="row g-2 mb-4">
    '''
    for d_url, d_name, d_region in DISTRICTS:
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

def update_service_pages():
    for rel_path, s_name in SERVICES_LIST:
        if not os.path.exists(rel_path):
            continue
        with open(rel_path, 'r', encoding='utf-8') as f:
            html = f.read()

        if 'class="service-geo-coverage' in html:
            continue

        geo_block = generate_service_geo_mesh_html(s_name)

        # Place before footer or related services
        if '<footer' in html:
            # find location before footer
            idx = html.rfind('<footer')
            html = html[:idx] + geo_block + '\n' + html[idx:]
            with open(rel_path, 'w', encoding='utf-8') as f:
                f.write(html)
            print(f'Updated service geo coverage in: {rel_path}')

update_service_pages()
