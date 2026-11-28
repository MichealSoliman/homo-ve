import os, re
from bs4 import BeautifulSoup

BLOG_ARTICLES = [
    ("/blog/furniture-moving-prices-in-jeddah/", "أسعار نقل العفش بجدة 2026", "دليل شامل للأسعار والتكاليف"),
    ("/blog/moving-furniture-checklist-jeddah/", "جدول وخطة نقل العفش (Checklist)", "قائمة التحقق الذكية لترتيب الأثاث"),
    ("/blog/how-to-choose-furniture-moving-company-jeddah/", "كيف تختار أفضل شركة نقل عفش", "معايير التعاقد وتفادي الشركات الوهمية"),
    ("/blog/best-furniture-packing-materials-guide/", "أفضل مواد تغليف الأثاث بجدة", "مقارنة مواد التغليف والحماية من الرطوبة"),
    ("/blog/moving-furniture-between-cities-from-jeddah/", "نقل العفش بين المدن من جدة", "دليل الشحن للرياض، مكة، المدينة والدمام"),
    ("/blog/moving-large-heavy-furniture-and-appliances-jeddah/", "نقل الأثاث الثقيل والأجهزة", "طرق التعامل مع الخزائن والسلالم الضيقة"),
    ("/blog/steps-for-safe-furniture-moving-jeddah/", "خطوات نقل العفش بأمان بجدة", "المنهجية الخماسية لنقل الأثاث دون خدش")
]

def update_blog_index():
    path = 'blog/index.html'
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()

    # Ensure all hrefs to blog articles are absolute /blog/.../
    for url, title, desc in BLOG_ARTICLES:
        slug = url.replace('/blog/', '').replace('/', '')
        html = html.replace(f'href="{slug}/"', f'href="{url}"')

    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print("Updated blog/index.html with absolute URLs")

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
    for url, title, desc in other_articles:
        html += f'''                            <div class="col-md-6">
                                <a href="{url}" class="d-block p-3 rounded-3 text-decoration-none border bg-light h-100 transition shadow-sm hover-shadow">
                                    <div class="fw-bold text-dark small mb-1">{title}</div>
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

def update_individual_blog_posts():
    for url, title, desc in BLOG_ARTICLES:
        slug = url.replace('/blog/', '').strip('/')
        post_path = f'blog/{slug}/index.html'
        if not os.path.exists(post_path):
            continue
        with open(post_path, 'r', encoding='utf-8') as f:
            html = f.read()

        if 'class="blog-internal-linking-hub' in html:
            continue

        widget = generate_blog_related_widget(url)

        # Place before footer
        if '<footer' in html:
            idx = html.rfind('<footer')
            html = html[:idx] + widget + '\n' + html[idx:]
            with open(post_path, 'w', encoding='utf-8') as f:
                f.write(html)
            print(f'Updated blog post network in: {post_path}')

update_blog_index()
update_individual_blog_posts()
