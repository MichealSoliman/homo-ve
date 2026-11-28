# -*- coding: utf-8 -*-
import os, re

new_districts = [
    {
        "slug": "hayu-alfayhaa",
        "title": "شركة نقل عفش حي الفيحاء بجدة | فك وتركيب وتغليف الأثاث | هوم موڤ",
        "h1": "شركة نقل عفش حي الفيحاء بجدة",
        "meta_desc": "أفضل شركة نقل عفش حي الفيحاء بجدة. خدمات نقل وتغليف وفك وتركيب أثاث المنازل والشقق والمكاتب بجوار جامعة المؤسس بسيارات دينا مجهزة وضمان شامل. اتصل الآن 0592425757.",
        "name_ar": "حي الفيحاء",
        "lat": "21.5050",
        "lng": "39.2250",
        "postal": "22245",
        "streets": "طريق عبدالله السليمان، طريق باخشب، شارع الأمير ماجد (السبعين)، شارع الفيحاء، ومحيط مستشفى جامعة الملك عبدالعزيز",
        "property_type": "العمائر السكنية الحديثة، شقق العوائل، سكن أعضاء هيئة التدريس والطلاب، والمقرات الإدارية والعيادات",
        "special_focus": "نقل أثاث الشقق والمكاتب بكفاءة وسرعة، فك وتركيب غرف النوم والمطابخ، وتوفير أوناش رفع هيدروليكية للأدوار العليا مع سيارات دينا مقفلة وسريعة",
        "landmarks": "جامعة الملك عبدالعزيز، مستشفى الجامعة، مجمع الأندلس مول، والسلام مول، وحديقة الفيحاء"
    },
    {
        "slug": "hayu-alhamra",
        "title": "شركة نقل عفش حي الحمراء بجدة | نقل أثاث الفلل والشركات الفاخرة | هوم موڤ",
        "h1": "شركة نقل عفش حي الحمراء بجدة",
        "meta_desc": "أفضل شركة نقل عفش حي الحمراء بجدة. خدمات VIP لنقل أثاث الفلل والقصور والقنصليات والشركات بكورنيش جدة مع التغليف الفندقي الشامل والضمان الذهبي. اتصل الآن 0592425757.",
        "name_ar": "حي الحمراء",
        "lat": "21.5200",
        "lng": "39.1550",
        "postal": "23212",
        "streets": "طريق الأندلس، طريق الكورنيش الأوسط، شارع فلسطين، شارع المعادي، شارع عرفات، ومحيط نافورة الملك فهد",
        "property_type": "الفلل الدبلوماسية، القصور الساحلية، الشقق الفندقية الفاخرة، ومقرات القنصليات والشركات الكبرى",
        "special_focus": "نقل الأثاث الفاخر والتحف الكريستالية والمقتنيات الثمينة، التغليف الفندقي خماسي الطبقات المقاوم للأملاح البحرية، والتعامل مع المكاتب الدبلوماسية بأعلى درجات السرية",
        "landmarks": "نافورة الملك فهد، كورنيش الحمراء، فندق بارك حياة، مستشفى المركز الطبي الدولي، والحي القنصلي"
    },
    {
        "slug": "hayu-almurjan",
        "title": "شركة نقل عفش حي المرجان بجدة | فك وتركيب وتغليف القصور والفلل | هوم موڤ",
        "h1": "شركة نقل عفش حي المرجان بجدة",
        "meta_desc": "أفضل شركة نقل عفش حي المرجان بجدة. نقل راقي لأثاث القصور والفلل والشاليهات الساحلية بشمال جدة مع الفك والتركيب والتغليف الاحترافي وسيارات دينا VIP. اتصل الآن 0592425757.",
        "name_ar": "حي المرجان",
        "lat": "21.7050",
        "lng": "39.1050",
        "postal": "23714",
        "streets": "طريق الملك عبد العزيز، شارع الأمير عبد الله الفيصل، شارع المرجان، وطريق الكورنيش الشمالي بمحاذاة خليج سلمان",
        "property_type": "القصور الملكية، الفلل الفاخرة، الشاليهات الساحلية، والمجمعات السكنية المغلقة عالية الخصوصية",
        "special_focus": "فك وتركيب غرف النوم المودرن والأطقم الإيطالية، نقل أثاث الحدائق والمسابح المعالج ضد الرطوبة والحرارة، وتوفير شاحنات دينا مغلقة ومبطنة بالكامل",
        "landmarks": "شاطئ المرجان، مجمع المرجان السكني، شاطئ الإسكندرية، ومرسى اليخوت الشمالي"
    },
    {
        "slug": "hayu-alnaseem",
        "title": "شركة نقل عفش حي النسيم بجدة | فك وتركيب وتغليف الأثاث | هوم موڤ",
        "h1": "شركة نقل عفش حي النسيم بجدة",
        "meta_desc": "أفضل شركة نقل عفش حي النسيم بجدة. خدمات نقل وتغليف وفك وتركيب الأثاث المنزلي والمكتبي بالعمائر والأبراج السكنية بأيدي نجارين محترفين وسيارات دينا مجهزة. اتصل الآن 0592425757.",
        "name_ar": "حي النسيم",
        "lat": "21.5280",
        "lng": "39.2280",
        "postal": "23234",
        "streets": "طريق الملك عبد الله، شارع النسيم الرئيسي، شارع بني مالك، شارع عبد الله الشربتلي، ومحيط حي السليمانية والفيحاء",
        "property_type": "العمائر والأبراج السكنية الحديثة، شقق التمليك متعددة الغرف، والشركات والمؤسسات التجارية",
        "special_focus": "توفير رافعات هيدروليكية للأدوار العليا لتفادي ضيق السلالم، ونقل أثاث الشقق والمطابخ والأجهزة بكفاءة وسرعة فائقة خلال نفس اليوم",
        "landmarks": "حديقة النسيم، مركز النسيم التجاري، مستشفى النسيم، ومحور طريق الملك عبدالله السريع"
    },
    {
        "slug": "hayu-alsulaimaniyah",
        "title": "شركة نقل عفش حي السليمانية بجدة | نقل عفش قرب محطة القطار | هوم موڤ",
        "h1": "شركة نقل عفش حي السليمانية بجدة",
        "meta_desc": "أفضل شركة نقل عفش حي السليمانية بجدة. نقل أثاث شقق العوائل والفلل بمحيط محطة قطار الحرمين ودرب الحرمين مع الفك والتركيب والتغليف والضمان. اتصل الآن 0592425757.",
        "name_ar": "حي السليمانية",
        "lat": "21.5180",
        "lng": "39.2450",
        "postal": "22253",
        "streets": "طريق الحرمين السريع، شارع السليمانية، شارع عبد القدوس الأنصاري، مخطط درب الحرمين، وشارع علي المرتضى",
        "property_type": "المشاريع الإسكانية الحديثة، مخطط درب الحرمين، الأبراج السكنية، والفلل العائلية الراقية",
        "special_focus": "تلبية احتياجات العائلات المنتقلة لشقق درب الحرمين والمشاريع الجديدة، سرعة التحرك عبر مخرج طريق الحرمين، وتوفير باقات فك وتركيب متكاملة مع الضمان",
        "landmarks": "محطة قطار الحرمين السريع، مشروع درب الحرمين السكني، جامعة الملك عبدالعزيز، والمراكز اللوجستية"
    }
]

def generate_district_page(d):
    slug = d["slug"]
    name_ar = d["name_ar"]
    title = d["title"]
    h1 = d["h1"]
    meta_desc = d["meta_desc"]
    lat = d["lat"]
    lng = d["lng"]
    postal = d["postal"]
    streets = d["streets"]
    property_type = d["property_type"]
    special_focus = d["special_focus"]
    landmarks = d["landmarks"]

    content = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <meta name="description" content="{meta_desc}">
    <link rel="canonical" href="https://homo-ve.com/service-areas/{slug}/">
    <meta name="robots" content="index, follow">

    <!-- Open Graph -->
    <meta property="og:type" content="article">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{meta_desc}">
    <meta property="og:url" content="https://homo-ve.com/service-areas/{slug}/">
    <meta property="og:image" content="https://homo-ve.com/image/logoo.webp">
    <meta property="og:locale" content="ar_SA">

    <!-- Geo Tags -->
    <meta name="geo.region" content="SA-02">
    <meta name="geo.placename" content="Jeddah">
    <meta name="geo.position" content="{lat};{lng}">
    <meta name="ICBM" content="{lat}, {lng}">

    <!-- Fonts & CSS -->
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.rtl.min.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    <link rel="stylesheet" href="/css/style.css">

    <style>
        :root {{
            --primary: #050816;
            --secondary: #1e293b;
            --accent: #ff7300;
            --text-dark: #0f172a;
            --text-muted: #475569;
            --bg-light: #f8fafc;
        }}
        body {{
            font-family: 'Cairo', system-ui, -apple-system, sans-serif;
            background-color: var(--bg-light);
            color: var(--text-dark);
            line-height: 1.85;
        }}
        .hero-district {{
            background: linear-gradient(135deg, rgba(5,8,22,0.95) 0%, rgba(30,41,59,0.92) 100%), url('/image/moving-home-furniture.webp') center/cover no-repeat;
            color: #ffffff;
            padding: 90px 0 60px;
        }}
        .badge-verified {{
            background: rgba(255,115,0,0.15);
            color: var(--accent);
            border: 1px solid var(--accent);
            font-weight: 700;
            border-radius: 50px;
            padding: 6px 18px;
            display: inline-block;
        }}
        .content-box {{
            background: #ffffff;
            border-radius: 16px;
            padding: 35px;
            margin-bottom: 30px;
            border: 1px solid #e2e8f0;
            box-shadow: 0 4px 20px rgba(0,0,0,0.03);
        }}
        .content-box h2 {{
            color: var(--primary);
            font-size: 1.6rem;
            font-weight: 800;
            margin-bottom: 20px;
            border-right: 4px solid var(--accent);
            padding-right: 15px;
        }}
        .content-box h3 {{
            color: var(--secondary);
            font-size: 1.25rem;
            font-weight: 700;
            margin-top: 25px;
            margin-bottom: 12px;
        }}
        .feature-card {{
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 12px;
            padding: 22px;
            transition: all 0.3s ease;
            height: 100%;
        }}
        .feature-card:hover {{
            transform: translateY(-4px);
            border-color: var(--accent);
            box-shadow: 0 10px 25px rgba(255,115,0,0.1);
        }}
        .feature-icon {{
            width: 48px;
            height: 48px;
            background: rgba(255,115,0,0.1);
            color: var(--accent);
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 10px;
            font-size: 22px;
            margin-bottom: 15px;
        }}
        .toc-box {{
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 16px;
            padding: 25px;
            position: sticky;
            top: 100px;
        }}
        .toc-list {{
            list-style: none;
            padding: 0;
            margin: 0;
        }}
        .toc-list li {{
            margin-bottom: 10px;
        }}
        .toc-list a {{
            color: var(--text-muted);
            text-decoration: none;
            font-size: 0.95rem;
            display: flex;
            align-items: center;
            gap: 8px;
            transition: color 0.2s;
        }}
        .toc-list a:hover {{
            color: var(--accent);
            font-weight: 700;
        }}
        .table-custom th {{
            background-color: var(--primary);
            color: #ffffff;
            text-align: center;
        }}
        .table-custom td {{
            text-align: center;
            vertical-align: middle;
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

    <!-- Schema.org Markup -->
    <script type="application/ld+json">
    {{
      "@context": "https://schema.org",
      "@graph": [
        {{
          "@type": "WebPage",
          "@id": "https://homo-ve.com/service-areas/{slug}/#webpage",
          "url": "https://homo-ve.com/service-areas/{slug}/",
          "name": "{title}",
          "description": "{meta_desc}",
          "inLanguage": "ar-SA",
          "breadcrumb": {{ "@id": "https://homo-ve.com/service-areas/{slug}/#breadcrumb" }}
        }},
        {{
          "@type": "BreadcrumbList",
          "@id": "https://homo-ve.com/service-areas/{slug}/#breadcrumb",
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
              "name": "نطاق الخدمة في أحياء جدة",
              "item": "https://homo-ve.com/service-areas/"
            }},
            {{
              "@type": "ListItem",
              "position": 3,
              "name": "{name_ar}",
              "item": "https://homo-ve.com/service-areas/{slug}/"
            }}
          ]
        }},
        {{
          "@type": ["MovingCompany", "LocalBusiness"],
          "@id": "https://homo-ve.com/service-areas/{slug}/#localbusiness",
          "name": "شركة هوم موڤ لنقل العفش {name_ar} بجدة",
          "image": "https://homo-ve.com/image/logoo.webp",
          "url": "https://homo-ve.com/service-areas/{slug}/",
          "telephone": "+966592425757",
          "priceRange": "$$",
          "address": {{
            "@type": "PostalAddress",
            "streetAddress": "{streets}",
            "addressLocality": "Jeddah",
            "addressRegion": "Makkah Province",
            "postalCode": "{postal}",
            "addressCountry": "SA"
          }},
          "geo": {{
            "@type": "GeoCoordinates",
            "latitude": {lat},
            "longitude": {lng}
          }},
          "areaServed": {{
            "@type": "Place",
            "name": "{name_ar}"
          }},
          "aggregateRating": {{
            "@type": "AggregateRating",
            "ratingValue": "4.9",
            "reviewCount": "325",
            "bestRating": "5",
            "worstRating": "1"
          }}
        }},
        {{
          "@type": "FAQPage",
          "@id": "https://homo-ve.com/service-areas/{slug}/#faq",
          "mainEntity": [
            {{
              "@type": "Question",
              "name": "كم سعر نقل العفش في {name_ar} بجدة؟",
              "acceptedAnswer": {{
                "@type": "Answer",
                "text": "يبدأ سعر دينا نقل العفش في {name_ar} من 150 إلى 250 ريال للمشاوير السريعة، بينما تبدأ تكلفة النقل المتكامل (شامل دينا مغلقة، نجار فك وتركيب، تغليف حراري وكرتوني، وعمالة محترفة) من 400 إلى 800 ريال حسب عدد الغرف ومستوى الدور وتوفر المصعد."
              }}
            }},
            {{
              "@type": "Question",
              "name": "هل توفرون خدمة نقل عفش فوري وعاجل في {name_ar} بنفس اليوم؟",
              "acceptedAnswer": {{
                "@type": "Answer",
                "text": "نعم بالتأكيد، نملك أسطول سيارات دينا وفرق عمل فنية متمركزة بالقرب من {name_ar} على مدار 24 ساعة، ونصل إليك خلال 20 إلى 30 دقيقة من تأكيد الطلب للحالات الطارئة والمستعجلة."
              }}
            }},
            {{
              "@type": "Question",
              "name": "هل تشمل الخدمة فك وتركيب غرف النوم والمطابخ والمكيفات؟",
              "acceptedAnswer": {{
                "@type": "Answer",
                "text": "نعم، يتولى فريقنا المحترف فك وتركيب كافة أنواع غرف النوم (إيكيا، تركي، إيطالي، كلاسيك)، وتعديل وقص رخام ودواليب المطابخ، وفك ونقل مكيفات السبلت مع حفظ شحنة الفريون وضمان التركيب السليم."
              }}
            }},
            {{
              "@type": "Question",
              "name": "هل تقدم شركة هوم موڤ ضماناً شاملاً ضد الكسر أو الخدش في {name_ar}؟",
              "acceptedAnswer": {{
                "@type": "Answer",
                "text": "نعم، يحصل كل عميل على وثيقة الضمان الذهبي الرسمية التي تضمن سلامة كافة المنقولات 100%، مع التزامنا بالإصلاح الفوري أو التعويض المالي المباشر في حال حدوث أي تلف مثبت أثناء النقل."
              }}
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
                <a href="/service-areas/" class="nav-link text-primary fw-bold">أحياء جدة</a>
                <a href="/blog/" class="nav-link text-dark fw-bold">المدونة والأسعار</a>
                <a href="/guarantee/" class="nav-link text-dark fw-bold">الضمان الذهبي</a>
                <a href="/contact-us/" class="nav-link text-dark fw-bold">اتصل بنا</a>
            </nav>
            <div class="d-flex gap-2">
                <a href="tel:0592425757" class="btn btn-main btn-sm px-3 fw-bold rounded-pill"><i class="fa fa-phone me-1"></i> 0592425757</a>
            </div>
        </div>
    </header>

    <!-- Hero Section -->
    <section class="hero-district text-center">
        <div class="container">
            <div class="mb-3">
                <span class="badge-verified"><i class="fa-solid fa-certificate me-1"></i> التغطية الرسمية المعتمدة بجدة</span>
            </div>
            <h1 class="display-5 fw-black mb-3">{h1}</h1>
            <p class="lead max-w-750 mx-auto opacity-90 mb-4" style="max-width: 780px;">
                خدمات نقل وتغليف وفك وتركيب احترافية متكاملة في {name_ar}. شاحنات دينا مقفلة ومجهزة، أوناش رفع هيدروليكية، نجارون محترفون، وضمان ذهبي شامل لكافة محتويات منزلك ومكتبك.
            </p>
            <div class="d-flex flex-wrap justify-content-center gap-3">
                <a href="tel:0592425757" class="btn btn-main btn-lg px-4 py-2 rounded-pill fw-bold"><i class="fa-solid fa-phone me-2"></i> اطلب الخدمة الآن: 0592425757</a>
                <a href="https://wa.me/966592425757" target="_blank" class="btn btn-success btn-lg px-4 py-2 rounded-pill fw-bold"><i class="fa-brands fa-whatsapp me-2"></i> استفسار واتساب فوري</a>
            </div>
        </div>
    </section>

    <!-- Breadcrumb -->
    <div class="bg-white py-2 border-bottom">
        <div class="container">
            <nav aria-label="breadcrumb">
                <ol class="breadcrumb mb-0 small">
                    <li class="breadcrumb-item"><a href="/" class="text-decoration-none text-secondary">الرئيسية</a></li>
                    <li class="breadcrumb-item"><a href="/service-areas/" class="text-decoration-none text-secondary">أحياء جدة</a></li>
                    <li class="breadcrumb-item active text-primary fw-bold" aria-current="page">{name_ar}</li>
                </ol>
            </nav>
        </div>
    </div>

    <!-- Main Content Area -->
    <main class="py-5">
        <div class="container">
            <div class="row g-4">

                <!-- Sidebar (TOC & Quick Contacts) -->
                <aside class="col-lg-4 col-xl-3">
                    <div class="toc-box shadow-sm mb-4">
                        <h4 class="fs-6 fw-bold text-dark border-bottom pb-2 mb-3"><i class="fa-solid fa-list-ol text-primary me-2"></i> محتويات الدليل</h4>
                        <ul class="toc-list">
                            <li><a href="#about-district"><i class="fa-solid fa-chevron-left text-muted"></i> طبيعة النقل في {name_ar}</a></li>
                            <li><a href="#our-services"><i class="fa-solid fa-chevron-left text-muted"></i> الخدمات الميدانية الشاملة</a></li>
                            <li><a href="#packing-tech"><i class="fa-solid fa-chevron-left text-muted"></i> تقنيات التغليف خماسي الطبقات</a></li>
                            <li><a href="#disassembly-kitchens"><i class="fa-solid fa-chevron-left text-muted"></i> فك غرف النوم وتعديل المطابخ</a></li>
                            <li><a href="#pricing-table"><i class="fa-solid fa-chevron-left text-muted"></i> جدول أسعار النقل التقديري</a></li>
                            <li><a href="#moving-steps"><i class="fa-solid fa-chevron-left text-muted"></i> مراحل وخطة العمل الميدانية</a></li>
                            <li><a href="#fleet-equipment"><i class="fa-solid fa-chevron-left text-muted"></i> شاحنات الدينا والأوناش</a></li>
                            <li><a href="#faq-section"><i class="fa-solid fa-chevron-left text-muted"></i> الأسئلة الشائعة والأجوبة</a></li>
                            <li><a href="#internal-mesh"><i class="fa-solid fa-chevron-left text-muted"></i> شبكة الأحياء والخدمات المتصلة</a></li>
                        </ul>
                        <div class="mt-4 pt-3 border-top text-center">
                            <a href="tel:0592425757" class="btn btn-main w-100 fw-bold py-2 mb-2"><i class="fa-solid fa-phone me-1"></i> اتصل: 0592425757</a>
                            <a href="https://wa.me/966592425757" target="_blank" class="btn btn-outline-success w-100 fw-bold py-2"><i class="fa-brands fa-whatsapp me-1"></i> واتساب فوري</a>
                        </div>
                    </div>
                </aside>

                <!-- Articles Body -->
                <div class="col-lg-8 col-xl-9">

                    <!-- AI Speakable Box -->
                    <div class="ai-summary-box mb-4 p-4 rounded-4 shadow-sm border bg-white" style="border-right: 5px solid var(--accent) !important;">
                        <div class="d-flex align-items-center gap-2 mb-3">
                            <i class="fa-solid fa-robot text-primary fs-4"></i>
                            <h3 class="fs-5 fw-bold mb-0 text-dark">حقائق ومعلومات سريعة حول نقل العفش في {name_ar} بجدة</h3>
                        </div>
                        <ul class="text-secondary small lh-lg mb-0 ps-3">
                            <li><strong>📍 النطاق الجغرافي:</strong> يشمل كافة شوارع ومربعات {name_ar} الرئيسية ({streets}) والمعالم المجاورة ({landmarks}).</li>
                            <li><strong>🚚 شاحنات مجهزة:</strong> أسطول سيارات دينا مقفلة مبطنة باللباد لحماية الأثاث من حرارة ورطوبة جدة، مجهزة بأحزمة ربط ومصدات هيدروليكية.</li>
                            <li><strong>🛠️ الكوادر الفنية:</strong> نجارون متخصصون في فك وتركيب غرف نوم إيكيا والمطابخ والرخام، وفنيو تكييف لحفظ فريون السبلت، وعمالة مدربة لنقل التحف الثقيلة.</li>
                            <li><strong>⚡ سرعة الاستجابة:</strong> إمكانية النقل الفوري العاجل في نفس اليوم والوصول خلال 25 دقيقة من تأكيد الحجز مع توثيق <a href="/guarantee/" class="fw-bold text-primary text-decoration-none">الضمان الذهبي</a>.</li>
                        </ul>
                    </div>

                    <!-- Section 1: About District -->
                    <section id="about-district" class="content-box">
                        <h2><i class="fa-solid fa-city text-primary me-2"></i> مميزات وطبيعة نقل العفش في {name_ar} بجدة</h2>
                        <p>
                            يعتبر <strong>{name_ar}</strong> من أكثر أحياء مدينة جدة حيوية واستراتيجية، حيث يمتاز بتنوع عقاري فريد يجمع بين {property_type}. هذا التنوع العمراني يتطلب خبرة ميدانية عميقة للتعامل مع مختلف المداخل والشوارع ({streets}).
                        </p>
                        <p>
                            إن الانتقال من أو إلى {name_ar} يتطلب تخطيطاً دقيقاً؛ فالشوارع الحيوية مثل {streets} تشهد حركة مرورية تتطلب اختيار التوقيت الأنسب لتحرك شاحنات النقل (الدينا). ونحن في شركة <strong>هوم موڤ</strong> نمتلك دراية تامة بمداخل ومخارج الحي، مما يمكننا من الوصول السريع وتفادي أي اختناقات مرورية.
                        </p>
                        <p>
                            {special_focus}. ندرك تماماً القيمة المادية والمعنوية لمنقولاتك، لذلك نضع بين يديك أحدث المعدات والرافعات التي تحافظ على كل قطعة من الخدش أو التلف.
                        </p>
                    </section>

                    <!-- Section 2: Services in District -->
                    <section id="our-services" class="content-box">
                        <h2><i class="fa-solid fa-truck-ramp-box text-primary me-2"></i> باقة خدمات نقل الأثاث المتكاملة في {name_ar}</h2>
                        <p>
                            نقدم في {name_ar} منظومة خدمية شاملة لا تقتصر على مجرد التحميل والتفريغ، بل تمتد لتشمل كافة تفاصيل تجهيز المسكن الجديد:
                        </p>
                        <div class="row g-3 mt-2">
                            <div class="col-md-6">
                                <div class="feature-card">
                                    <div class="feature-icon"><i class="fa-solid fa-house"></i></div>
                                    <h3 class="fs-6 fw-bold text-dark mb-2">نقل عفش الشقق والفلل</h3>
                                    <p class="small text-secondary mb-0">نقل المنازل بالكامل مع الفك والتغليف وإعادة الترتيب في موقعك الجديد بـ {name_ar} بكل يسر وأمان.</p>
                                </div>
                            </div>
                            <div class="col-md-6">
                                <div class="feature-card">
                                    <div class="feature-icon"><i class="fa-solid fa-briefcase"></i></div>
                                    <h3 class="fs-6 fw-bold text-dark mb-2">نقل المكاتب والشركات</h3>
                                    <p class="small text-secondary mb-0">نقل المقرات الإدارية والشركات والعيادات في {name_ar} مع تنظيم الوثائق والأجهزة دون تعطيل سير العمل.</p>
                                </div>
                            </div>
                            <div class="col-md-6">
                                <div class="feature-card">
                                    <div class="feature-icon"><i class="fa-solid fa-screwdriver-wrench"></i></div>
                                    <h3 class="fs-6 fw-bold text-dark mb-2">نجارة فك وتركيب الأثاث</h3>
                                    <p class="small text-secondary mb-0">نجارون متخصصون لفك وتركيب غرف النوم المودرن والكلاسيك ودواليب السحاب والمطابخ بكل احترافية.</p>
                                </div>
                            </div>
                            <div class="col-md-6">
                                <div class="feature-card">
                                    <div class="feature-icon"><i class="fa-solid fa-box-open"></i></div>
                                    <h3 class="fs-6 fw-bold text-dark mb-2">التغليف الاحترافي الشامل</h3>
                                    <p class="small text-secondary mb-0">استخدام خامات تغليف عالمية تشمل البابلز الهوائي، الكرتون المقوى 5 طبقات، والرول الحراري العازل.</p>
                                </div>
                            </div>
                        </div>
                    </section>

                    <!-- Section 3: Packing Technology -->
                    <section id="packing-tech" class="content-box">
                        <h2><i class="fa-solid fa-shield-halved text-primary me-2"></i> تقنيات التغليف خماسي الطبقات لحماية المنقولات</h2>
                        <p>
                            نظراً لظروف طقس مدينة جدة الساحلية التي تتميز بارتفاع درجات الحرارة ونسب الرطوبة العالية، نعتمد في <strong>هوم موڤ</strong> استراتيجية تغليف متعددة الطبقات تضمن عزل الأثاث تماماً عن العوامل الجوية:
                        </p>
                        <div class="row g-3">
                            <div class="col-md-4">
                                <div class="p-3 rounded-3 border bg-light h-100 text-center">
                                    <i class="fa-solid fa-cubes text-primary fs-3 mb-2"></i>
                                    <h4 class="fs-6 fw-bold text-dark mb-1">طبقة الفوم والبابلز</h4>
                                    <p class="small text-secondary mb-0">تغليف الزجاج، الشاشات، والمرايا بفقاعات هوائية تمتص الصدمات والارتجاجات أثناء السير.</p>
                                </div>
                            </div>
                            <div class="col-md-4">
                                <div class="p-3 rounded-3 border bg-light h-100 text-center">
                                    <i class="fa-solid fa-box text-primary fs-3 mb-2"></i>
                                    <h4 class="fs-6 fw-bold text-dark mb-1">كرتون مقوى 5 طبقات</h4>
                                    <p class="small text-secondary mb-0">صناديق متينة للأواني المنزلية، الكتب، والتحف مع فواصل كرتونية تمنع احتكاك القطع.</p>
                                </div>
                            </div>
                            <div class="col-md-4">
                                <div class="p-3 rounded-3 border bg-light h-100 text-center">
                                    <i class="fa-solid fa-scroll text-primary fs-3 mb-2"></i>
                                    <h4 class="fs-6 fw-bold text-dark mb-1">الاسترتش الحراري العازل</h4>
                                    <p class="small text-secondary mb-0">تغليف خارجي محكم يمنع تسرب الأتربة والغبار ويحمي الكنب والمفروشات والجلد من الرطوبة.</p>
                                </div>
                            </div>
                        </div>
                    </section>

                    <!-- Section 4: Disassembly & Kitchens -->
                    <section id="disassembly-kitchens" class="content-box">
                        <h2><i class="fa-solid fa-kitchen-set text-primary me-2"></i> فك غرف النوم وتعديل وقص رخام المطابخ في {name_ar}</h2>
                        <p>
                            أحد أكبر التحديات التي تواجه العائلات عند الانتقال هو فك وإعادة تركيب غرف النوم الكبيرة والمطابخ. نوفر في {name_ar} طاقم نجارة متخصصاً يمتلك المهارات التالية:
                        </p>
                        <ul>
                            <li><strong>دواليب السحاب وغرف نوم إيكيا:</strong> فك التروس والمجاري الهيدروليكية بعناية فائقة وترقيم المسامير والمفصلات لضمان عودتها متماسكة كأنها جديدة دون أي تخلخل في المسامير أو الألواح الخشبية.</li>
                            <li><strong>قص وتعديل المطابخ:</strong> تعديل زوايا المطبخ لتناسب مساحة ومخطط المطبخ الجديد في {name_ar}، مع قص الرخام الطبيعي والصناعي بقرص مائي ليزري يمنع تشقق الرخام أو فقدان بريقه.</li>
                            <li><strong>تجهيز تمديدات السباكة والشفاط:</strong> ضبط فتحات حوض الغسيل (المجلى) ومواسير تصريف المياه وتثبيت السيليكون الألماني المانع لتسرب المياه خلف الدواليب.</li>
                            <li><strong>فك ونقل مكيفات السبلت:</strong> التعاون مع فنيي تبريد وتكييف لإغلاق محابس الفريون وسحب كامل الغاز داخل الوحدة الخارجية قبل الفك لتفادي أي تكلفة إضافية لشحن الفريون.</li>
                        </ul>
                    </section>

                    <!-- Section 5: Pricing Table -->
                    <section id="pricing-table" class="content-box">
                        <h2><i class="fa-solid fa-tags text-primary me-2"></i> جدول أسعار نقل العفش في {name_ar} بجدة 2026</h2>
                        <p class="text-secondary small mb-3">
                            نعتمد سياسة تسعير شفافة وعادلة خالية من أي رسوم خفية. الأسعار أدناه تقريبية وتعتمد على حجم العفش والدور وتوفر المصعد:
                        </p>
                        <div class="table-responsive">
                            <table class="table table-bordered table-custom align-middle">
                                <thead>
                                    <tr>
                                        <th>نوع الخدمة / حجم المسكن</th>
                                        <th>التجهيزات المضمنة</th>
                                        <th>العمالة والنجارون</th>
                                        <th>السعر التقديري</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr>
                                        <td class="fw-bold">مشوار دينا سريع داخل {name_ar}</td>
                                        <td>دينا مقفلة 4.5م + سائق محترف</td>
                                        <td>تحميل وتنزيل أساسي</td>
                                        <td class="fw-bold text-primary">150 - 250 ريال</td>
                                    </tr>
                                    <tr>
                                        <td class="fw-bold">نقل شقة صغيرة (غرفة أو غرفتين)</td>
                                        <td>دينا مجهزة + تغليف أساسي</td>
                                        <td>نجار فك وتركيب + طاقم عمال</td>
                                        <td class="fw-bold text-primary">350 - 550 ريال</td>
                                    </tr>
                                    <tr>
                                        <td class="fw-bold">نقل شقة عائلية (3 إلى 4 غرف)</td>
                                        <td>دينا جامبو 6م + كراتين وبابلز</td>
                                        <td>نجار دواليب ومطابخ + 4 عمال</td>
                                        <td class="fw-bold text-primary">550 - 850 ريال</td>
                                    </tr>
                                    <tr>
                                        <td class="fw-bold">نقل فيلا كاملة أو دور مستقل</td>
                                        <td>شاحنتان دينا + تغليف VIP فندقي</td>
                                        <td>فريق متكامل (نجارون وفنيو تكييف)</td>
                                        <td class="fw-bold text-primary">950 - 1600 ريال</td>
                                    </tr>
                                    <tr>
                                        <td class="fw-bold">ونش رفع هيدروليكي للأدوار العليا</td>
                                        <td>رفع وإنزال الأثاث الثقيل والواجهات</td>
                                        <td>مشغل ونش معتمد</td>
                                        <td class="fw-bold text-success">يبدأ من 250 ريال</td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                    </section>

                    <!-- Section 6: Moving Steps -->
                    <section id="moving-steps" class="content-box">
                        <h2><i class="fa-solid fa-list-check text-primary me-2"></i> مراحل وخطة العمل لنقل الأثاث في {name_ar}</h2>
                        <div class="row g-3">
                            <div class="col-md-3">
                                <div class="p-3 rounded-3 border bg-light text-center h-100">
                                    <span class="badge bg-primary rounded-circle mb-2" style="width: 32px; height: 32px; line-height: 22px;">1</span>
                                    <h4 class="fs-6 fw-bold text-dark">المعاينة وتحديد السعر</h4>
                                    <p class="small text-secondary mb-0">دراسة حجم الأثاث وعدد الغرف وتقديم تسعيرة نهائية ملزمة.</p>
                                </div>
                            </div>
                            <div class="col-md-3">
                                <div class="p-3 rounded-3 border bg-light text-center h-100">
                                    <span class="badge bg-primary rounded-circle mb-2" style="width: 32px; height: 32px; line-height: 22px;">2</span>
                                    <h4 class="fs-6 fw-bold text-dark">الفك والتغليف المتقن</h4>
                                    <p class="small text-secondary mb-0">فك غرف النوم والمطابخ وتغليف كل قطعة بمواد الحماية المناسبة.</p>
                                </div>
                            </div>
                            <div class="col-md-3">
                                <div class="p-3 rounded-3 border bg-light text-center h-100">
                                    <span class="badge bg-primary rounded-circle mb-2" style="width: 32px; height: 32px; line-height: 22px;">3</span>
                                    <h4 class="fs-6 fw-bold text-dark">التحميل والنقل الآمن</h4>
                                    <p class="small text-secondary mb-0">رص الأثاث هندسياً داخل الدينا وتثبيته بأحزمة الأمان والانطلاق.</p>
                                </div>
                            </div>
                            <div class="col-md-3">
                                <div class="p-3 rounded-3 border bg-light text-center h-100">
                                    <span class="badge bg-primary rounded-circle mb-2" style="width: 32px; height: 32px; line-height: 22px;">4</span>
                                    <h4 class="fs-6 fw-bold text-dark">إعادة التركيب والتسليم</h4>
                                    <p class="small text-secondary mb-0">تركيب الأثاث وترتيب الغرف وتسليمك المسكن جاهزاً بالكامل.</p>
                                </div>
                            </div>
                        </div>
                    </section>

                    <!-- Section 7: Fleet & Equipment -->
                    <section id="fleet-equipment" class="content-box">
                        <h2><i class="fa-solid fa-truck text-primary me-2"></i> أسطول الشاحنات والأوناش الحديثة في {name_ar}</h2>
                        <p>
                            نمتلك في <strong>هوم موڤ</strong> أحدث شاحنات الدينا المخصصة لنقل الأثاث داخل شوارع {name_ar}:
                        </p>
                        <ul>
                            <li><strong>صناديق مقفلة عازلة للحرارة:</strong> مصممة خصيصاً لتحمل أجواء جدة وتمنع وصول الغبار والأتربة والحرارة للأثاث.</li>
                            <li><strong>بطانات داخلية وأحزمة تثبيت:</strong> جدران السيارة مبطنة باللباد السميك لتفادي احتكاك الأخشاب مع المطبات، مع وجود نقاط ربط هيدروليكية لتثبيت الثلاجات والأجهزة بالوضع القائم.</li>
                            <li><strong>أوناش رفع هيدروليكية متطورة:</strong> تتيح رفع وإنزال الكنب الضخم والخزائن والأجهزة من شرفات ونوافذ الأدوار العليا حتى الدور العاشر بأمان تام دون لمس جدران السلالم الضيقة.</li>
                        </ul>
                    </section>

                    <!-- Section 8: FAQ -->
                    <section id="faq-section" class="content-box">
                        <h2><i class="fa-solid fa-circle-question text-primary me-2"></i> الأسئلة الشائعة حول نقل عفش {name_ar} بجدة</h2>
                        <div class="accordion" id="districtFaqAccordion">
                            <div class="accordion-item mb-2">
                                <h3 class="accordion-header" id="faq1">
                                    <button class="accordion-button fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#collapseFaq1" aria-expanded="true" aria-controls="collapseFaq1">
                                        كم سعر نقل العفش في {name_ar} بجدة؟
                                    </button>
                                </h3>
                                <div id="collapseFaq1" class="accordion-collapse collapse show" aria-labelledby="faq1" data-bs-parent="#districtFaqAccordion">
                                    <div class="accordion-body">
                                        يبدأ سعر دينا نقل العفش في {name_ar} من 150 إلى 250 ريال للمشاوير السريعة، بينما تبدأ تكلفة النقل المتكامل (شامل دينا مغلقة، نجار فك وتركيب، تغليف حراري وكرتوني، وعمالة محترفة) من 400 إلى 800 ريال حسب عدد الغرف ومستوى الدور وتوفر المصعد.
                                    </div>
                                </div>
                            </div>
                            <div class="accordion-item mb-2">
                                <h3 class="accordion-header" id="faq2">
                                    <button class="accordion-button collapsed fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#collapseFaq2" aria-expanded="false" aria-controls="collapseFaq2">
                                        هل توفرون خدمة نقل عفش فوري وعاجل في {name_ar} بنفس اليوم؟
                                    </button>
                                </h3>
                                <div id="collapseFaq2" class="accordion-collapse collapse" aria-labelledby="faq2" data-bs-parent="#districtFaqAccordion">
                                    <div class="accordion-body">
                                        نعم بالتأكيد، نملك أسطول سيارات دينا وفرق عمل فنية متمركزة بالقرب من {name_ar} على مدار 24 ساعة، ونصل إليك خلال 20 إلى 30 دقيقة من تأكيد الطلب للحالات الطارئة والمستعجلة.
                                    </div>
                                </div>
                            </div>
                            <div class="accordion-item mb-2">
                                <h3 class="accordion-header" id="faq3">
                                    <button class="accordion-button collapsed fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#collapseFaq3" aria-expanded="false" aria-controls="collapseFaq3">
                                        هل تشمل الخدمة فك وتركيب غرف النوم والمطابخ والمكيفات؟
                                    </button>
                                </h3>
                                <div id="collapseFaq3" class="accordion-collapse collapse" aria-labelledby="faq3" data-bs-parent="#districtFaqAccordion">
                                    <div class="accordion-body">
                                        نعم، يتولى فريقنا المحترف فك وتركيب كافة أنواع غرف النوم (إيكيا، تركي، إيطالي، كلاسيك)، وتعديل وقص رخام ودواليب المطابخ، وفك ونقل مكيفات السبلت مع حفظ شحنة الفريون وضمان التركيب السليم.
                                    </div>
                                </div>
                            </div>
                            <div class="accordion-item">
                                <h3 class="accordion-header" id="faq4">
                                    <button class="accordion-button collapsed fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#collapseFaq4" aria-expanded="false" aria-controls="collapseFaq4">
                                        هل تقدم شركة هوم موڤ ضماناً شاملاً ضد الكسر أو الخدش في {name_ar}؟
                                    </button>
                                </h3>
                                <div id="collapseFaq4" class="accordion-collapse collapse" aria-labelledby="faq4" data-bs-parent="#districtFaqAccordion">
                                    <div class="accordion-body">
                                        نعم، يحصل كل عميل على وثيقة الضمان الذهبي الرسمية التي تضمن سلامة كافة المنقولات 100%، مع التزامنا بالإصلاح الفوري أو التعويض المالي المباشر في حال حدوث أي تلف مثبت أثناء النقل.
                                    </div>
                                </div>
                            </div>
                        </div>
                    </section>

                    <!-- Section 9: CTA Banner -->
                    <div class="p-4 rounded-4 text-center text-white my-4 shadow-sm" style="background: linear-gradient(135deg, #050816 0%, #1e293b 100%); border: 2px solid var(--accent);">
                        <h3 class="h4 fw-bold text-white mb-2">جاهز للانتقال دون عناء في {name_ar}؟</h3>
                        <p class="text-light opacity-75 max-w-700 mx-auto mb-3" style="max-width: 680px;">
                            تواصل مع فريق هوم موڤ اليوم واحصل على معاينة مجانية وخصم 20% على باقات النقل الشامل مع الضمان المعتمد.
                        </p>
                        <div class="d-flex justify-content-center gap-3">
                            <a href="tel:0592425757" class="btn btn-main px-4 py-2 fw-bold"><i class="fa-solid fa-phone me-2"></i> اتصل الآن 0592425757</a>
                            <a href="https://wa.me/966592425757" target="_blank" class="btn btn-success px-4 py-2 fw-bold"><i class="fa-brands fa-whatsapp me-2"></i> واتساب فوري</a>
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
                        شركة هوم موڤ الخيار الأول لخدمات نقل العفش والأثاث بجدة. فك، تركيب، تغليف فندقي، وشاحنات دينا مجهزة في كافة أحياء جدة مع الضمان الشامل.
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
                    <div class="mb-2 small text-secondary"><i class="fa fa-location-dot text-danger me-2"></i> <span>جدة – {name_ar}</span></div>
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
    target_dir = f'service-areas/{slug}'
    os.makedirs(target_dir, exist_ok=True)
    target_file = f'{target_dir}/index.html'
    with open(target_file, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Generated: {target_file}')

for d in new_districts:
    generate_district_page(d)
