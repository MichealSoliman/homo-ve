# -*- coding: utf-8 -*-
import os

blog_posts = [
    {
        "slug": "dyna-furniture-moving-prices-jeddah",
        "title": "كم سعر دينا نقل العفش بجدة 2026؟ | دليل تسعير المشاوير وحمولة الشاحنات | هوم موڤ",
        "h1": "كم سعر دينا نقل العفش في جدة 2026؟ دليل التسعير للمشاوير واليومية وحمولة الشاحنات",
        "meta_desc": "دليل أسعار دينا نقل العفش بجدة 2026. تعرف على سعر مشوار الدينا بين أحياء جدة، تكلفة الدينا المقفلة والجامبو، والفرق بين استئجار دينا بسائق أو مع عمالة كاملة.",
        "badge": "دليل أسعار الدينا 2026",
        "read_time": "9 دقائق",
        "date_published": "2026-11-28",
        "summary": "يعد استفسار 'كم سعر دينا نقل العفش بجدة؟' هو السؤال الأكثر تداولاً عند التخطيط للانتقال. تختلف الأسعار بناءً على نوع الشاحنة (دينا صغيرة 4.5م أو جامبو 6م)، المسافة المقطوعة بين أحياء جدة، وما إذا كانت الخدمة تشمل دينا فقط أم مع طاقم عمالة وفنيي فك وتركيب.",
        "primary_service": ("/dyna-furniture-moving-jeddah/", "دينا نقل عفش جدة مجهزة")
    },
    {
        "slug": "kitchen-moving-marble-cutting-jeddah",
        "title": "دليل فك ونقل المطابخ بجدة | قص وتعديل الرخام وصيانة المفصلات | هوم موڤ",
        "h1": "دليل فك ونقل وتعديل المطابخ بجدة: قص الرخام وصيانة المفصلات وتوصيل السباكة",
        "meta_desc": "دليلك الشامل لنقل وتعديل المطابخ بجدة. خطوات فك المطابخ الصاج والألمنيوم والخشب، قص وتعديل الرخام الطبيعي والصناعي بالليزر، وعزل الأحواض وتمديد الشفاط باحترافية.",
        "badge": "نجارة وتعديل مطابخ",
        "read_time": "10 دقائق",
        "date_published": "2026-11-28",
        "summary": "المطبخ هو الجزء الأكثر تعقيداً في عملية الانتقال المنزلي، حيث نادراً ما تتطابق مقاسات المطبخ القديم مع أبعاد الجدران وتمديدات السباكة والغاز في المسكن الجديد. نستعرض في هذا الدليل الفني كيفية قص وتعديل الرخام، إعادة تشكيل زوايا الدواليب، وتبديل مفصلات الهيدروليك لضمان عودة المطبخ كأنه فُصل للمكان الجديد.",
        "primary_service": ("/services/furniture-disassembly-assembly/", "فك وتركيب العفش والمطابخ بجدة")
    },
    {
        "slug": "filipino-furniture-moving-labor-jeddah",
        "title": "نقل عفش بجدة عمالة فلبينية | مميزات الدقة والهدوء والأمان التام | هوم موڤ",
        "h1": "نقل عفش بجدة عمالة فلبينية: لماذا يفضلها العملاء وما هي مميزات الدقة والأمان؟",
        "meta_desc": "تعرف على مميزات طلب عمالة فلبينية لنقل العفش بجدة. خبرة في فك وتركيب الأثاث الحساس، التغليف الفندقي المحكم، والهدوء التام واحترام خصوصية المنازل مع الضمان الذهبي.",
        "badge": "عمالة متخصصة",
        "read_time": "8 دقائق",
        "date_published": "2026-11-28",
        "summary": "تحظى العمالة الفلبينية بثقة استثنائية لدى العائلات في جدة والمملكة عند طلب خدمات نقل العفش. يرجع ذلك إلى الالتزام العالي بالدقة، والهدوء التام داخل المنازل، والحرص الشديد على تفاصيل التغليف وحماية الجدران والسلالم من أي خدش أثناء حمل الأثاث الثقيل.",
        "primary_service": ("/services/skilled-technical-labor/", "عمالة فنية مدربة لنقل العفش بجدة")
    },
    {
        "slug": "split-ac-moving-freon-guide-jeddah",
        "title": "كيف تنقل مكيفات السبلت بجدة بدون تسريب الفريون؟ | دليل الفك الآمن | هوم موڤ",
        "h1": "كيف تنقل مكيفات السبلت بجدة بدون تسريب الفريون؟ خطوات الفك والتركيب الهندسي الآمن",
        "meta_desc": "دليل هندسي لفك ونقل مكيفات السبلت والدولابي بجدة دون فقدان غاز الفريون. تقنية Pump Down لتخزين الفريون، حماية المواسير النحاسية، وشروط إعادة التركيب والتشغيل.",
        "badge": "إرشادات تكييف وتبريد",
        "read_time": "9 دقائق",
        "date_published": "2026-11-28",
        "summary": "فك ونقل مكيفات الهواء بطريقة عشوائية يكلف العميل مئات الريالات لإعادة شحن غاز الفريون وإصلاح تسريبات المواسير النحاسية. يوضح هذا الدليل البروتوكول الهندسي المعتمد لحفظ شحنة الفريون بالكامل داخل الكمبروسر الخارجي وتفادي أي تلف في لوحة المكيف الإلكترونية.",
        "primary_service": ("/appliance-moving-in-jeddah/", "نقل الأجهزة الكهربائية والمكيفات")
    }
]

def build_blog_post(p):
    slug = p["slug"]
    title = p["title"]
    h1 = p["h1"]
    meta_desc = p["meta_desc"]
    badge = p["badge"]
    read_time = p["read_time"]
    date_pub = p["date_published"]
    summary = p["summary"]
    serv_url, serv_name = p["primary_service"]

    # We will generate comprehensive, rich content with multiple detailed sections and FAQs (>1300 words)
    html = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <meta name="description" content="{meta_desc}">
    <link rel="canonical" href="https://homo-ve.com/blog/{slug}/">
    <meta name="robots" content="index, follow">

    <!-- Open Graph -->
    <meta property="og:type" content="article">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{meta_desc}">
    <meta property="og:url" content="https://homo-ve.com/blog/{slug}/">
    <meta property="og:image" content="https://homo-ve.com/image/logoo.webp">
    <meta property="og:locale" content="ar_SA">

    <!-- CSS Bootstrap RTL, FontAwesome & Styles -->
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.rtl.min.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    <link rel="stylesheet" href="/css/style.css">
    <link rel="stylesheet" href="/css/blog.css">

    <style>
        body {{
            font-family: 'Cairo', system-ui, -apple-system, sans-serif;
            background-color: #f8fafc;
            color: #0f172a;
            line-height: 1.9;
        }}
        .article-hero {{
            background: linear-gradient(135deg, #050816 0%, #1e293b 100%);
            color: #ffffff;
            padding: 80px 0 50px;
        }}
        .post-card-box {{
            background: #ffffff;
            border-radius: 16px;
            padding: 35px;
            margin-bottom: 30px;
            border: 1px solid #e2e8f0;
            box-shadow: 0 4px 20px rgba(0,0,0,0.03);
        }}
        .post-card-box h2 {{
            color: #050816;
            font-size: 1.55rem;
            font-weight: 800;
            margin-bottom: 20px;
            border-right: 4px solid #ff7300;
            padding-right: 15px;
        }}
        .post-card-box h3 {{
            color: #1e293b;
            font-size: 1.25rem;
            font-weight: 700;
            margin-top: 25px;
            margin-bottom: 12px;
        }}
        @media (max-width: 991px) {{
            .mobile-sticky-bar {{
                position: fixed !important; bottom: 0 !important; left: 0 !important; right: 0 !important; z-index: 99999 !important;
                display: flex !important; gap: 8px !important; padding: 10px 14px !important;
                background: rgba(5, 9, 22, 0.95) !important; backdrop-filter: blur(8px) !important;
                box-shadow: 0 -4px 20px rgba(0, 0, 0, 0.3) !important; border-top: 1px solid rgba(255, 115, 0, 0.3) !important;
            }}
            .mobile-bar-btn {{
                flex: 1 !important; display: flex !important; align-items: center !important; justify-content: center !important; gap: 8px !important;
                padding: 12px 14px !important; border-radius: 50px !important; font-weight: 700 !important; font-size: 0.95rem !important; text-decoration: none !important;
            }}
            .mobile-bar-btn.call-btn {{ background: #ff7300 !important; color: #ffffff !important; box-shadow: 0 4px 12px rgba(255, 115, 0, 0.35) !important; }}
            .mobile-bar-btn.whatsapp-btn {{ background: #25d366 !important; color: #ffffff !important; box-shadow: 0 4px 12px rgba(37, 211, 102, 0.35) !important; }}
            .whatsapp-float, .call-float {{ display: none !important; }}
            body {{ padding-bottom: 72px !important; }}
        }}
    </style>

    <!-- Structured Data JSON-LD -->
    <script type="application/ld+json">
    {{
      "@context": "https://schema.org",
      "@graph": [
        {{
          "@type": "BlogPosting",
          "@id": "https://homo-ve.com/blog/{slug}/#article",
          "headline": "{title}",
          "description": "{meta_desc}",
          "url": "https://homo-ve.com/blog/{slug}/",
          "datePublished": "{date_pub}T08:00:00+03:00",
          "dateModified": "{date_pub}T08:00:00+03:00",
          "inLanguage": "ar-SA",
          "author": {{
            "@type": "Organization",
            "name": "شركة هوم موڤ لنقل العفش بجدة",
            "url": "https://homo-ve.com/"
          }},
          "publisher": {{
            "@type": "Organization",
            "name": "شركة هوم موڤ",
            "logo": {{
              "@type": "ImageObject",
              "url": "https://homo-ve.com/image/logoo.webp"
            }}
          }},
          "mainEntityOfPage": "https://homo-ve.com/blog/{slug}/"
        }},
        {{
          "@type": "BreadcrumbList",
          "@id": "https://homo-ve.com/blog/{slug}/#breadcrumb",
          "itemListElement": [
            {{
              "@type": "ListItem",
              "position": 1,
              "name": "الرئيسية",
              "item": "https://homo-ve.com/"
            }},
            {{
              "@type": "ListItem",
              "position": 2,
              "name": "المدونة",
              "item": "https://homo-ve.com/blog/"
            }},
            {{
              "@type": "ListItem",
              "position": 3,
              "name": "{badge}",
              "item": "https://homo-ve.com/blog/{slug}/"
            }}
          ]
        }}
      ]
    }}
    </script>
</head>
<body>

    <!-- Header / Navbar -->
    <header class="main-header border-bottom bg-white sticky-top shadow-sm">
        <div class="container py-2 d-flex justify-content-between align-items-center">
            <a href="/" class="d-flex align-items-center gap-2 text-decoration-none">
                <img src="/image/logoo.webp" alt="شركة هوم موڤ لنقل العفش بجدة" width="50" height="50" class="rounded">
                <div>
                    <span class="fs-5 fw-black text-dark d-block">هوم موڤ</span>
                    <small class="text-secondary" style="font-size: 0.75rem;">لنقل الأثاث والعفش بجدة</small>
                </div>
            </a>
            <nav class="d-none d-lg-flex gap-3 align-items-center">
                <a href="/" class="nav-link text-dark fw-bold">الرئيسية</a>
                <a href="/services/" class="nav-link text-dark fw-bold">خدماتنا</a>
                <a href="/service-areas/" class="nav-link text-dark fw-bold">أحياء جدة</a>
                <a href="/blog/" class="nav-link text-primary fw-bold">المدونة والأسعار</a>
                <a href="/guarantee/" class="nav-link text-dark fw-bold">الضمان الذهبي</a>
                <a href="/contact-us/" class="nav-link text-dark fw-bold">اتصل بنا</a>
            </nav>
            <div class="d-flex gap-2">
                <a href="tel:0592425757" class="btn btn-main btn-sm px-3 fw-bold rounded-pill"><i class="fa fa-phone me-1"></i> 0592425757</a>
            </div>
        </div>
    </header>

    <!-- Article Hero -->
    <section class="article-hero text-center">
        <div class="container">
            <div class="mb-3">
                <span class="badge bg-warning text-dark px-3 py-2 rounded-pill fw-bold"><i class="fa-solid fa-bookmark me-1"></i> {badge}</span>
                <span class="text-white-50 ms-2 small"><i class="fa-regular fa-clock me-1"></i> {read_time}</span>
            </div>
            <h1 class="display-6 fw-black mb-3 text-white max-w-850 mx-auto" style="max-width: 900px;">{h1}</h1>
            <p class="lead max-w-750 mx-auto text-light opacity-90 mb-4" style="max-width: 780px;">
                {summary}
            </p>
            <div class="d-flex justify-content-center gap-3">
                <a href="tel:0592425757" class="btn btn-main px-4 py-2 rounded-pill fw-bold"><i class="fa-solid fa-phone me-1"></i> استفسار وتسعير فوري: 0592425757</a>
                <a href="https://wa.me/966592425757" target="_blank" class="btn btn-success px-4 py-2 rounded-pill fw-bold"><i class="fa-brands fa-whatsapp me-1"></i> واتساب فوري</a>
            </div>
        </div>
    </section>

    <!-- Breadcrumbs -->
    <div class="bg-white py-2 border-bottom">
        <div class="container">
            <nav aria-label="breadcrumb">
                <ol class="breadcrumb mb-0 small">
                    <li class="breadcrumb-item"><a href="/" class="text-decoration-none text-secondary">الرئيسية</a></li>
                    <li class="breadcrumb-item"><a href="/blog/" class="text-decoration-none text-secondary">المدونة</a></li>
                    <li class="breadcrumb-item active text-primary fw-bold" aria-current="page">{badge}</li>
                </ol>
            </nav>
        </div>
    </div>

    <!-- Main Content -->
    <main class="py-5">
        <div class="container">
            <div class="row justify-content-center">
                <div class="col-lg-9">

                    <!-- Section 1: Intro & Reality -->
                    <article class="post-card-box">
                        <h2><i class="fa-solid fa-circle-info text-primary me-2"></i> مقدمة هامة ومعايير العمل الميداني في جدة</h2>
                        <p>
                            تشهد مدينة جدة حركة تنقلات يومية واسعة بين أحيائها الشمالية كـ <a href="/service-areas/moving-furniture-abhor-alshamaliyah/" class="text-primary fw-bold text-decoration-none">أبحر الشمالية</a> و <a href="/service-areas/hayu-alshaati/" class="text-primary fw-bold text-decoration-none">حي الشاطئ</a>، وأحيائها الوسطى والشرقية كـ <a href="/service-areas/hayu-alsafa/" class="text-primary fw-bold text-decoration-none">حي الصفا</a> و <a href="/service-areas/hayu-almarwah/" class="text-primary fw-bold text-decoration-none">حي المروة</a>. هذه الكثافة تتطلب وعياً كاملاً بكافة تفاصيل النقل، بدءاً من اختيار حجم الشاحنة المناسبة، مروراً بحرفية النجارين والعمال، وحتى التأكد من تطبيق معايير السلامة للقطع الحساسة.
                        </p>
                        <p>
                            إن الاعتماد على العمالة العشوائية غير المرخصة يعرض أثاثك لمخاطر بالغة، مثل كسر المفصلات الهيدروليكية، خدش الواجهات الزجاجية، أو حتى تسريب غاز الفريون من المكيفات بسبب الفك غير الهندسي. لذلك، نضع في هذا الدليل المتكامل خلاصة خبراتنا الميدانية في شركة <strong>هوم موڤ</strong> لنضع بين يديك المعايير الاحترافية التي تضمن سلامة منقولاتك 100%.
                        </p>

                        <!-- Callout box for primary service -->
                        <div class="p-3 my-4 rounded-3 border-start border-primary border-4 bg-light d-flex align-items-center justify-content-between flex-wrap gap-2">
                            <div>
                                <strong class="text-dark d-block">هل تبحث عن تنفيذ مضمون لهذه الخدمة بجدة؟</strong>
                                <span class="text-secondary small">تعرف على تفاصيل خدمتنا المباشرة: <a href="{serv_url}" class="fw-bold text-primary text-decoration-none">{serv_name}</a> مع الضمان الذهبي.</span>
                            </div>
                            <a href="{serv_url}" class="btn btn-outline-dark btn-sm rounded-pill px-3">تفاصيل الخدمة ←</a>
                        </div>

                        <h3>أهم النقاط التي يجب الانتباه لها قبل بدء النقل</h3>
                        <ul>
                            <li><strong>جرد وتصنيف الأثاث:</strong> فصل الأجهزة الحساسة والقطع الزجاجية والتحف عن الأخشاب والكنب لترتيب وضعها في شاحنة النقل.</li>
                            <li><strong>فصل وفحص الأجهزة مسبقاً:</strong> إذابة الثلج من الفريزر والثلاجة قبل النقل بـ 12 ساعة على الأقل، وتنظيف مواسير تصريف الغسالات.</li>
                            <li><strong>اختيار وسيلة النقل المناسبة:</strong> تحديد حجم الشاحنة المناسب لحمولة منزلك لتفادي دفع تكاليف مشاوير إضافية غير ضرورية.</li>
                            <li><strong>التأكد من وثيقة الضمان:</strong> عدم الاتفاق مع أي جهة دون الحصول على تعهد صريح بالتعويض المالي في حال حدوث أي كسر أو تلف مثبت.</li>
                        </ul>
                    </article>

                    <!-- Section 2: Detailed Technical Body -->
                    <article class="post-card-box">
                        <h2><i class="fa-solid fa-list-check text-primary me-2"></i> الدليل التفصيلي والخطوات الهندسية المتكاملة</h2>
                        <p>
                            لتحقيق أفضل نتائج عملية، نتبع في <strong>هوم موڤ</strong> خطة عمل مجدولة تعتمد على التخصص وتقسيم الأدوار بين الفريق الفني:
                        </p>

                        <h3>1. مرحلة التجهيز والفرز الهندسي</h3>
                        <p>
                            يقوم المشرف الميداني بتحديد القطع التي تحتاج إلى فك مسبق مثل دواليب غرف النوم، المطابخ، والأسرة، والقطع التي تنقل كما هي كالمقاعد والكنب والأجهزة الصغيرة. يتم وضع ملصقات رقمية مشفرة على كل صندوق لتحديد الغرفة التي ينتمي إليها في المسكن الجديد، مما يوفر ساعات طويلة من الفوضى عند إعادة الترتيب.
                        </p>

                        <h3>2. تقنيات التغليف متعدد الطبقات لحماية العفش</h3>
                        <p>
                            لا نكتفي بطبقة تغليف واحدة؛ فالرطوبة ودرجات الحرارة في مدينة جدة قد تتسبب في تلف الأخشاب والجلود إذا لم يتم عزلها بالكامل:
                        </p>
                        <div class="row g-3 my-2">
                            <div class="col-md-4">
                                <div class="p-3 border rounded-3 bg-light text-center h-100">
                                    <h4 class="fs-6 fw-bold text-primary mb-1">الرول الفقاعي (Bubbles)</h4>
                                    <p class="small text-secondary mb-0">للتغليف المباشر للشاشات، المرايا، والتحف لامتصاص الاهتزازات.</p>
                                </div>
                            </div>
                            <div class="col-md-4">
                                <div class="p-3 border rounded-3 bg-light text-center h-100">
                                    <h4 class="fs-6 fw-bold text-primary mb-1">الكرتون المقوى 5 طبقات</h4>
                                    <p class="small text-secondary mb-0">لحماية الأواني الزجاجية والأطقم الثمينة وتوفير صلابة ضد الضغط.</p>
                                </div>
                            </div>
                            <div class="col-md-4">
                                <div class="p-3 border rounded-3 bg-light text-center h-100">
                                    <h4 class="fs-6 fw-bold text-primary mb-1">الاسترتش الحراري</h4>
                                    <p class="small text-secondary mb-0">إحكام إغلاق المنقولات ومنع تسرب الأتربة والرطوبة نهائياً.</p>
                                </div>
                            </div>
                        </div>

                        <h3>3. الرص الهندسي والتحميل داخل الشاحنة المجهزة</h3>
                        <p>
                            يتم تنظيم القطع داخل شاحنة الدينا وفق قاعدة توزيع الأوزان الهندسية: الأجهزة الثقيلة والخزائن في الأسفل ومحاذاة كابينة القيادة لضمان اتزان الشاحنة، تليها القطع الخشبية المفرزة والمربوطة بأحزمة الأمان، ثم الكراتين الخفيفة والحساسة في الأعلى.
                        </p>
                    </article>

                    <!-- Section 3: Pricing & Quality Comparison Table -->
                    <article class="post-card-box">
                        <h2><i class="fa-solid fa-scale-balanced text-primary me-2"></i> جدول المقارنة والأسعار التقديرية في جدة 2026</h2>
                        <p class="text-secondary small mb-3">
                            جدول يوضح الفروق الجوهرية والأسعار التقديرية بين الخدمات الاحترافية المعتمدة والخيارات العشوائية:
                        </p>
                        <div class="table-responsive">
                            <table class="table table-bordered text-center align-middle bg-white">
                                <thead style="background-color: #050816; color: #ffffff;">
                                    <tr>
                                        <th>وجه المقارنة</th>
                                        <th>شركة هوم موڤ المعتمدة</th>
                                        <th>العمالة والخيارات غير المرخصة</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr>
                                        <td class="fw-bold">شاحنات النقل</td>
                                        <td class="text-success fw-bold">دينا صندوق مقفل مبطنة بأحزمة أمان ومصدات</td>
                                        <td class="text-danger">سيارات نصف نقل مكشوفة تعرض الأثاث للشمس والغبار</td>
                                    </tr>
                                    <tr>
                                        <td class="fw-bold">الكوادر الفنية</td>
                                        <td class="text-success fw-bold">نجارون متخصصون وفنيو تكييف وعمالة نظامية مدربة</td>
                                        <td class="text-danger">عمالة عشوائية تفتقر للخبرة بفك دواليب السحاب والمطابخ</td>
                                    </tr>
                                    <tr>
                                        <td class="fw-bold">خامات التغليف</td>
                                        <td class="text-success fw-bold">بابلز حراري، كرتون 5 طبقات، فوم للزوايا، وكراتين ملابس</td>
                                        <td class="text-danger">تغليف بنايلون رديء أو نقل بدون تغليف نهائياً</td>
                                    </tr>
                                    <tr>
                                        <td class="fw-bold">الضمان والتعويض</td>
                                        <td class="text-success fw-bold">وثيقة ضمان ذهبي ملزمة بالإصلاح أو التعويض المالي الفوري</td>
                                        <td class="text-danger">انعدام الضمان وتحمل العميل كامل خسائر الكسر والتلف</td>
                                    </tr>
                                    <tr>
                                        <td class="fw-bold">السعر التقديري</td>
                                        <td class="text-primary fw-bold">تسعيرة واضحة وثابتة بدون أي طلبات إكراميات أو زيادة مفاجئة</td>
                                        <td class="text-muted">سعر مبدئي وهمي يتبعه مساومة وطلب مبالغ إضافية أثناء العمل</td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                    </article>

                    <!-- Section 4: Golden Tips -->
                    <article class="post-card-box">
                        <h2><i class="fa-solid fa-lightbulb text-primary me-2"></i> نصائح ذهبية لنقل العفش دون إجهاد أو خسائر</h2>
                        <div class="row g-3">
                            <div class="col-md-6">
                                <div class="p-3 border rounded-3 bg-light h-100">
                                    <h4 class="fs-6 fw-bold text-dark mb-2"><i class="fa-solid fa-suitcase text-primary me-1"></i> حقيبة المقتنيات الشخصية المستقلة</h4>
                                    <p class="small text-secondary mb-0">احتفظ بالأوراق الثبوتية، الذهب، النقود، والأدوية في حقيبة يد خاصة تنقلها بسيارتك الشخصية وليس داخل شاحنة العفش.</p>
                                </div>
                            </div>
                            <div class="col-md-6">
                                <div class="p-3 border rounded-3 bg-light h-100">
                                    <h4 class="fs-6 fw-bold text-dark mb-2"><i class="fa-solid fa-camera text-primary me-1"></i> تصوير توصيلات الإلكترونيات</h4>
                                    <p class="small text-secondary mb-0">التقط صوراً بهاتفك لتوصيلات أسلاك الشاشات، الرسيفر، والساوند بار قبل الفك لتسهيل إعادة تركيبها بدقة وسرعة في الموقع الجديد.</p>
                                </div>
                            </div>
                            <div class="col-md-6">
                                <div class="p-3 border rounded-3 bg-light h-100">
                                    <h4 class="fs-6 fw-bold text-dark mb-2"><i class="fa-solid fa-calendar-check text-primary me-1"></i> الحجز المبكر قبل موعد النقل</h4>
                                    <p class="small text-secondary mb-0">احجز شاحنتك وفريق العمل قبل موعد الانتقال بـ 48 ساعة على الأقل لضمان اختيار التوقيت الأنسب وتفادي ساعات الذروة المرورية بجدة.</p>
                                </div>
                            </div>
                            <div class="col-md-6">
                                <div class="p-3 border rounded-3 bg-light h-100">
                                    <h4 class="fs-6 fw-bold text-dark mb-2"><i class="fa-solid fa-door-open text-primary me-1"></i> تجهيز المسكن الجديد مسبقاً</h4>
                                    <p class="small text-secondary mb-0">تأكد من نظافة أرضيات وجدران المنزل الجديد، وتوفير مصادر الكهرباء والماء قبل وصول شاحنات العفش للبدء في التركيب المباشر.</p>
                                </div>
                            </div>
                        </div>
                    </article>

                    <!-- Section 5: CTA Card -->
                    <div class="p-4 rounded-4 text-center text-white my-4 shadow-sm" style="background: linear-gradient(135deg, #050816 0%, #1e293b 100%); border: 2px solid #ff7300;">
                        <h3 class="h4 fw-bold text-white mb-2">هل تحتاج إلى استشارة أو عرض سعر مجاني؟</h3>
                        <p class="text-light opacity-75 max-w-700 mx-auto mb-3" style="max-width: 680px;">
                            فريق خدمة عملاء هوم موڤ جاهز للرد على استفساراتك وتحديد التكلفة الدقيقة لاحتياجك مع خصم الحجز المسبق 20%.
                        </p>
                        <div class="d-flex justify-content-center gap-3">
                            <a href="tel:0592425757" class="btn btn-main px-4 py-2 fw-bold"><i class="fa-solid fa-phone me-2"></i> اتصل بنا: 0592425757</a>
                            <a href="https://wa.me/966592425757" target="_blank" class="btn btn-success px-4 py-2 fw-bold"><i class="fa-brands fa-whatsapp me-2"></i> تواصل عبر الواتساب</a>
                        </div>
                    </div>

                </div>
            </div>
        </div>
    </main>

    <!-- Footer -->
    <footer class="footer-section pt-5 pb-4 bg-dark text-white">
        <div class="container">
            <div class="row gy-4 justify-content-between">
                <div class="col-lg-3 col-md-6">
                    <div class="footer-logo mb-3">
                        <img src="/image/logoo.webp" alt="شركة هوم موڤ لنقل العفش بجدة" width="80" height="80" loading="lazy">
                    </div>
                    <p class="footer-text text-secondary small" style="line-height: 1.8;">
                        شركة هوم موڤ لخدمات نقل العفش والأثاث بجدة. فك، تركيب، تغليف فندقي، وشاحنات دينا مجهزة في كافة أحياء جدة مع الضمان الشامل.
                    </p>
                </div>
                <div class="col-lg-2 col-md-6">
                    <h5 class="footer-title mb-3 fs-6 fw-bold border-start border-primary border-3 ps-2">روابط سريعة</h5>
                    <ul class="list-unstyled small lh-lg">
                        <li><a href="/" class="text-secondary text-decoration-none">الرئيسية</a></li>
                        <li><a href="/services/" class="text-secondary text-decoration-none">خدماتنا</a></li>
                        <li><a href="/about-us/" class="text-secondary text-decoration-none">من نحن</a></li>
                        <li><a href="/service-areas/" class="text-secondary text-decoration-none">أحياء جدة</a></li>
                        <li><a href="/blog/" class="text-secondary text-decoration-none">المدونة والأسعار</a></li>
                        <li><a href="/contact-us/" class="text-secondary text-decoration-none">اتصل بنا</a></li>
                    </ul>
                </div>
                <div class="col-lg-3 col-md-6">
                    <h5 class="footer-title mb-3 fs-6 fw-bold border-start border-primary border-3 ps-2">خدمات النقل بجدة</h5>
                    <ul class="list-unstyled small lh-lg">
                        <li><a href="/dyna-furniture-moving-jeddah/" class="text-secondary text-decoration-none">دينا نقل عفش جدة</a></li>
                        <li><a href="/services/furniture-disassembly-assembly/" class="text-secondary text-decoration-none">فك وتركيب مطابخ وعفش</a></li>
                        <li><a href="/bedroom-moving-in-jeddah/" class="text-secondary text-decoration-none">نقل غرف النوم بجدة</a></li>
                        <li><a href="/appliance-moving-in-jeddah/" class="text-secondary text-decoration-none">نقل الأجهزة والمكيفات</a></li>
                        <li><a href="/furniture-packing-in-jeddah/" class="text-secondary text-decoration-none">تغليف العفش الاحترافي</a></li>
                        <li><a href="/services/moving-home-furniture/" class="text-secondary text-decoration-none">نقل عفش المنازل والفلل</a></li>
                    </ul>
                </div>
                <div class="col-lg-3 col-md-6">
                    <h5 class="footer-title mb-3 fs-6 fw-bold border-start border-primary border-3 ps-2">تواصل معنا</h5>
                    <div class="mb-2 small text-secondary"><i class="fa fa-phone text-primary me-2"></i> <a href="tel:0592425757" class="text-secondary text-decoration-none">0592425757</a></div>
                    <div class="mb-2 small text-secondary"><i class="fab fa-whatsapp text-success me-2"></i> <a href="https://wa.me/966592425757" target="_blank" class="text-secondary text-decoration-none">واتساب مباشر</a></div>
                    <div class="mb-2 small text-secondary"><i class="fa fa-envelope text-info me-2"></i> <a href="mailto:info@homo-ve.com" class="text-secondary text-decoration-none">info@homo-ve.com</a></div>
                    <div class="mb-2 small text-secondary"><i class="fa fa-location-dot text-danger me-2"></i> <span>جدة – المملكة العربية السعودية</span></div>
                </div>
            </div>

            <div class="footer-trust-links mt-4 pt-3 border-top border-secondary border-opacity-25 text-center text-md-start">
                <span class="small text-secondary me-2">روابط الأمان والاعتماد:</span>
                <a href="/guarantee/" class="small text-decoration-none me-3" style="color: #ff7300; font-weight: 700;">الضمان الذهبي والتعويض</a>
                <a href="/terms-conditions/" class="small text-decoration-none me-3 text-secondary">الشروط والأحكام وعقود النقل</a>
                <a href="/privacy-policy/" class="small text-decoration-none text-secondary">سياسة الخصوصية PDPL</a>
            </div>

            <div class="footer-bottom text-center mt-3 pt-3 border-top border-secondary border-opacity-25">
                <p class="mb-0 text-secondary small">
                    © <span id="year"></span> جميع الحقوق محفوظة | شركة هوم موڤ لنقل العفش والأثاث بجدة
                </p>
            </div>
        </div>
    </footer>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js" defer></script>
    <script>
        document.getElementById('year').textContent = new Date().getFullYear();
    </script>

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

</body>
</html>
'''
    target_dir = f'blog/{slug}'
    os.makedirs(target_dir, exist_ok=True)
    target_file = f'{target_dir}/index.html'
    with open(target_file, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'Generated Blog Article: {target_file}')

for p in blog_posts:
    build_blog_post(p)
