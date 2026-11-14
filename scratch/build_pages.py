# -*- coding: utf-8 -*-
import os
import re

pages_data = [
    {
        "slug": "abhor-aljanubiyah",
        "title": "شركة نقل عفش أبحر الجنوبية بجدة | فك وتركيب وتغليف الفلل والشاليهات | هوم موڤ",
        "h1": "شركة نقل عفش أبحر الجنوبية بجدة",
        "meta_desc": "أفضل شركة نقل عفش أبحر الجنوبية بجدة. خدمات راقية لنقل أثاث الفلل والقصور والشاليهات مع الفك والتركيب وتغليف VIP بأحدث شاحنات الدينا وضمان شامل. اتصل الآن 0592425757.",
        "name_ar": "أبحر الجنوبية",
        "lat": "21.7250",
        "lng": "39.1200",
        "postal": "23731",
        "streets": "شارع السلام، طريق الكورنيش الجنوبي، شارع عابر القارات، شارع الأمير نايف، ومحيط مرسى الأحلام وشرم أبحر",
        "property_type": "الفلل الساحلية، الشاليهات والمنتجعات، المجمعات السكنية المغلقة (الكمباوندات)، والشقق الفاخرة المطلة على الشرم",
        "special_focus": "حماية الأثاث من الرطوبة والأملاح البحرية، تغليف أثاث الجلسات الخارجية والحدائق، ونقل التحف والثريات الكريستالية والمعدات البحرية والمسابح",
        "nearby_neighborhoods": [
            ("أبحر الشمالية", "/service-areas/moving-furniture-abhor-alshamaliyah/"),
            ("حي الشاطئ", "/service-areas/hayu-alshaati/"),
            ("حي البساتين", "/service-areas/hayu-albasateen/"),
            ("حي المحمدية", "/service-areas/hayu-almohammadiyah/"),
            ("حي النعيم", "/service-areas/hayu-alnaeem/"),
            ("حي الصفا", "/service-areas/hayu-alsafa/")
        ]
    },
    {
        "slug": "hayu-alsamer",
        "title": "شركة نقل عفش حي السامر بجدة | فك وتركيب وتغليف الأثاث | هوم موڤ",
        "h1": "شركة نقل عفش حي السامر بجدة",
        "meta_desc": "أفضل شركة نقل عفش حي السامر بجدة. خدمات نقل وتغليف وفك وتركيب الأثاث المنزلي والمكتبي بأيدي نجارين محترفين وسيارات دينا مجهزة مع الضمان الشامل. اتصل الآن 0592425757.",
        "name_ar": "حي السامر",
        "lat": "21.5790",
        "lng": "39.2430",
        "postal": "23462",
        "streets": "شارع الأجواد، طريق الحرمين السريع، شارع وهيب بن عمير، شارع أنس بن مالك، ومحيط حي المنار والربيع والتوفيق",
        "property_type": "العمائر السكنية العائلية، الشقق متعددة الغرف، الفلل الدوبلكس، والمكاتب والمحلات التجارية",
        "special_focus": "التعامل مع مداخل المباني وضيق السلالم في الأدوار المرتفعة، توفير أوناش هيدروليكية لرفع الأثاث الثقيل، وسرعة الوصول عبر مخرج طريق الحرمين",
        "nearby_neighborhoods": [
            ("حي الصفا", "/service-areas/hayu-alsafa/"),
            ("حي المروة", "/service-areas/hayu-almarwah/"),
            ("حي الحمدانية", "/service-areas/moving-furniture-hayu-alhamdaniyah/"),
            ("حي الروضة", "/service-areas/moving-furniture-hayu-alrawdah/"),
            ("حي السلامة", "/service-areas/hayu-alsalamah/"),
            ("حي الشاطئ", "/service-areas/hayu-alshaati/")
        ]
    },
    {
        "slug": "hayu-alnaeem",
        "title": "شركة نقل عفش حي النعيم بجدة | فك وتركيب وتغليف الأثاث | هوم موڤ",
        "h1": "شركة نقل عفش حي النعيم بجدة",
        "meta_desc": "أفضل شركة نقل عفش حي النعيم بجدة. خبرة في نقل الأثاث المنزلي والمكتبي، فك وتركيب غرف النوم والمطابخ، وتغليف آمن بسيارات دينا مجهزة مع الضمان. اتصل الآن 0592425757.",
        "name_ar": "حي النعيم",
        "lat": "21.6145",
        "lng": "39.1480",
        "postal": "23621",
        "streets": "شارع الأمير سلطان، طريق المدينة المنورة، شارع حراء، شارع النعيم 1 و 2 و 3، وشارع صفية بنت عبد المطلب",
        "property_type": "المجمعات السكنية الحديثة، الشقق الفاخرة، الفلل المستقلة، والمقرات الإدارية والعيادات الطبية",
        "special_focus": "فك وتركيب أثاث غرف النوم الإيكيا والمستورد، فك ونقل المكيفات السبلت والستائر، وتغليف التحف والأواني الحساسة بالبابلز والكرتون المقوى",
        "nearby_neighborhoods": [
            ("حي الزهراء", "/service-areas/hayu-alzahra/"),
            ("حي السلامة", "/service-areas/hayu-alsalamah/"),
            ("حي البساتين", "/service-areas/hayu-albasateen/"),
            ("حي المحمدية", "/service-areas/hayu-almohammadiyah/"),
            ("حي الشاطئ", "/service-areas/hayu-alshaati/"),
            ("حي الصفا", "/service-areas/hayu-alsafa/")
        ]
    },
    {
        "slug": "hayu-albasateen",
        "title": "شركة نقل عفش حي البساتين بجدة | فك وتركيب وتغليف القصور والفلل | هوم موڤ",
        "h1": "شركة نقل عفش حي البساتين بجدة",
        "meta_desc": "أفضل شركة نقل عفش حي البساتين بجدة. خدمات راقية لنقل أثاث الفلل والقصور، فك وتركيب متقن، تغليف فندقي متعدد الطبقات بأحدث الشاحنات مع الضمان الشامل. اتصل الآن 0592425757.",
        "name_ar": "حي البساتين",
        "lat": "21.6850",
        "lng": "39.1150",
        "postal": "23717",
        "streets": "طريق الملك عبد العزيز، شارع الأمير سلطان، شارع البساتين، ومحيط مجمع البساتين السكني وميدان علوم البحار",
        "property_type": "القصور الملكية، الفلل الفخمة، الشقق البنتهاوس، والكمباوندات المغلقة عالية الخصوصية",
        "special_focus": "نقل الأثاث الكلاسيكي والإيطالي، التحف واللوحات الزيتية، الثريات الكريستالية، أطقم السفرة الرخامية، والتغليف الفندقي خماسي الطبقات مع سيارات دينا VIP",
        "nearby_neighborhoods": [
            ("أبحر الجنوبية", "/service-areas/abhor-aljanubiyah/"),
            ("أبحر الشمالية", "/service-areas/moving-furniture-abhor-alshamaliyah/"),
            ("حي الشاطئ", "/service-areas/hayu-alshaati/"),
            ("حي المحمدية", "/service-areas/hayu-almohammadiyah/"),
            ("حي النعيم", "/service-areas/hayu-alnaeem/"),
            ("حي الزهراء", "/service-areas/hayu-alzahra/")
        ]
    },
    {
        "slug": "hayu-almohammadiyah",
        "title": "شركة نقل عفش حي المحمدية بجدة | فك وتركيب وتغليف الأثاث | هوم موڤ",
        "h1": "شركة نقل عفش حي المحمدية بجدة",
        "meta_desc": "أفضل شركة نقل عفش حي المحمدية بجدة. خدمات نقل وتغليف وفك وتركيب متقن للأثاث المنزلي والمكتبي، شاحنات دينا مجهزة وفريق نجارين محترف مع الضمان الشامل. اتصل الآن 0592425757.",
        "name_ar": "حي المحمدية",
        "lat": "21.6420",
        "lng": "39.1350",
        "postal": "23617",
        "streets": "طريق المدينة المنورة، طريق الملك عبد العزيز، شارع الأمير سلطان، شارع السلام، ومحيط مجمع العرب ومطار الملك عبد العزيز الدولي",
        "property_type": "الشقق السكنية الراقية، الفلل الدوبلكس، مقرات الشركات والمؤسسات، والشقق الفندقية المفروشة",
        "special_focus": "سرعة الاستجابة للطوارئ والنقل الفوري على مدار 24 ساعة، فك وتركيب المكاتب وشبكات العمل والأجهزة المنزلية، والتغليف المتكامل لحماية المنقولات",
        "nearby_neighborhoods": [
            ("حي البساتين", "/service-areas/hayu-albasateen/"),
            ("حي النعيم", "/service-areas/hayu-alnaeem/"),
            ("حي الزهراء", "/service-areas/hayu-alzahra/"),
            ("حي الشاطئ", "/service-areas/hayu-alshaati/"),
            ("أبحر الجنوبية", "/service-areas/abhor-aljanubiyah/"),
            ("أبحر الشمالية", "/service-areas/moving-furniture-abhor-alshamaliyah/")
        ]
    },
    {
        "slug": "hayu-alsafa",
        "title": "شركة نقل عفش حي الصفا بجدة | فك وتركيب وتغليف الأثاث | هوم موڤ",
        "h1": "شركة نقل عفش حي الصفا بجدة",
        "meta_desc": "أفضل شركة نقل عفش حي الصفا بجدة. فك وتركيب وتغليف الأثاث المنزلي والمكتبي بأيدي نجارين محترفين ودينا مجهزة مع الضمان الشامل. اتصل الآن 0592425757.",
        "name_ar": "حي الصفا",
        "lat": "21.5833",
        "lng": "39.1994",
        "postal": "23451",
        "streets": "شارع الأربعين (الأمير متعب)، شارع الشربتلي، شارع أم القرى، شارع التحلية، ومحيط دوار الطيارة وشبك المطار",
        "property_type": "العمائر السكنية الكبيرة، الشقق متعددة الطوابق، المجمعات التجارية، والمنازل العائلية المستقلة",
        "special_focus": "رفع وتنزيل الأثاث بالأدوار المرتفعة، التغليف الكرتوني والفقاعي للأواني والمفروشات، وسرعة حركة الشاحنات في شوارع الصفا الحيوية",
        "nearby_neighborhoods": [
            ("حي المروة", "/service-areas/hayu-almarwah/"),
            ("حي السامر", "/service-areas/hayu-alsamer/"),
            ("حي الروضة", "/service-areas/moving-furniture-hayu-alrawdah/"),
            ("حي السلامة", "/service-areas/hayu-alsalamah/"),
            ("حي الشاطئ", "/service-areas/hayu-alshaati/"),
            ("حي الحمدانية", "/service-areas/moving-furniture-hayu-alhamdaniyah/")
        ]
    },
    {
        "slug": "hayu-alsalamah",
        "title": "شركة نقل عفش حي السلامة بجدة | فك وتركيب وتغليف الأثاث | هوم موڤ",
        "h1": "شركة نقل عفش حي السلامة بجدة",
        "meta_desc": "أفضل شركة نقل عفش حي السلامة بجدة. خبرة في نقل الأثاث المنزلي والمكتبي، فك وتركيب المطابخ وغرف النوم، وتغليف آمن بشاحنات دينا مجهزة. اتصل 0592425757.",
        "name_ar": "حي السلامة",
        "lat": "21.5888",
        "lng": "39.1557",
        "postal": "23436",
        "streets": "شارع صقر قريش، شارع حراء، شارع اليمامة، شارع قريش، وشارع عبد الرحمن الداخل",
        "property_type": "المجمعات السكنية والشقق الفاخرة، الفلل الحديثة، والمكاتب والمقرات الإدارية والعيادات",
        "special_focus": "فك وتركيب أثاث إيكيا والتركي، فك وتركيب المكيفات السبلت، وتغليف الأجهزة الحساسة والأواني بكرتون مقوى وبابلز مزدوج",
        "nearby_neighborhoods": [
            ("حي الزهراء", "/service-areas/hayu-alzahra/"),
            ("حي الصفا", "/service-areas/hayu-alsafa/"),
            ("حي الروضة", "/service-areas/moving-furniture-hayu-alrawdah/"),
            ("حي النعيم", "/service-areas/hayu-alnaeem/"),
            ("حي الشاطئ", "/service-areas/hayu-alshaati/"),
            ("حي المروة", "/service-areas/hayu-almarwah/")
        ]
    },
    {
        "slug": "hayu-almarwah",
        "title": "شركة نقل عفش حي المروة بجدة | فك وتركيب وتغليف الأثاث | هوم موڤ",
        "h1": "شركة نقل عفش حي المروة بجدة",
        "meta_desc": "أفضل شركة نقل عفش حي المروة بجدة (منطقة الحرمين). نقل أثاث المنازل والشقق مع الفك والتركيب والتغليف بأيدي نجارين مهرة وسيارات دينا مجهزة. اتصل الآن 0592425757.",
        "name_ar": "حي المروة",
        "lat": "21.6111",
        "lng": "39.2083",
        "postal": "23545",
        "streets": "طريق الحرمين السريع، شارع حراء، شارع الأمل، شارع بن رجب، ومحيط مستشفى الجدعاني ومطار الملك عبد العزيز",
        "property_type": "الشقق الحديثة الواسعة، الفلل الدوبلكس، والمجمعات السكنية العائلية الراقية",
        "special_focus": "نقل أثاث الشقق الدوبلكس والمطابخ الكبيرة، أوناش رفع الأثاث الهيدروليكية، والربط السريع عبر طريق الحرمين لباقي أحياء جدة ومكة المكرمة",
        "nearby_neighborhoods": [
            ("حي الصفا", "/service-areas/hayu-alsafa/"),
            ("حي السامر", "/service-areas/hayu-alsamer/"),
            ("حي الحمدانية", "/service-areas/moving-furniture-hayu-alhamdaniyah/"),
            ("حي السلامة", "/service-areas/hayu-alsalamah/"),
            ("حي الروضة", "/service-areas/moving-furniture-hayu-alrawdah/"),
            ("حي النعيم", "/service-areas/hayu-alnaeem/")
        ]
    },
    {
        "slug": "hayu-alzahra",
        "title": "شركة نقل عفش حي الزهراء بجدة | فك وتركيب وتغليف VIP | هوم موڤ",
        "h1": "شركة نقل عفش حي الزهراء بجدة",
        "meta_desc": "أفضل شركة نقل عفش حي الزهراء بجدة. خدمات نقل راقية للفلل والشقق الفاخرة، فك وتركيب وتغليف احترافي وضمان شامل. دينا مقفلة وعمالة متخصصة، اتصل 0592425757.",
        "name_ar": "حي الزهراء",
        "lat": "21.5794",
        "lng": "39.1417",
        "postal": "23424",
        "streets": "شارع الأمير سلطان، شارع صاري، شارع البترجي، شارع حلمي كتبي، ومحيط المستشفى السعودي الألماني",
        "property_type": "الفلل الراقية، القصور المصغرة، الشقق الفارهة، والشركات والمؤسسات الدولية",
        "special_focus": "التغليف الفندقي خماسي الطبقات، العناية بالأثاث الإيطالي والأنتيك والرخام، وسيارات دينا VIP المبطنة كلياً",
        "nearby_neighborhoods": [
            ("حي الشاطئ", "/service-areas/hayu-alshaati/"),
            ("حي السلامة", "/service-areas/hayu-alsalamah/"),
            ("حي الروضة", "/service-areas/moving-furniture-hayu-alrawdah/"),
            ("حي النعيم", "/service-areas/hayu-alnaeem/"),
            ("حي البساتين", "/service-areas/hayu-albasateen/"),
            ("حي الصفا", "/service-areas/hayu-alsafa/")
        ]
    }
]

def generate_page_html(d):
    name = d["name_ar"]
    slug = d["slug"]
    title = d["title"]
    h1 = d["h1"]
    meta_desc = d["meta_desc"]
    lat = d["lat"]
    lng = d["lng"]
    postal = d["postal"]
    streets = d["streets"]
    prop_type = d["property_type"]
    focus = d["special_focus"]

    nearby_html = ""
    for nb_name, nb_url in d["nearby_neighborhoods"]:
        nearby_html += f'<div class="col-md-4 col-sm-6"><a href="{nb_url}" class="text-decoration-none fw-bold text-dark"><i class="fa-solid fa-angle-left text-accent me-1"></i> نقل عفش {nb_name}</a></div>\n'

    html = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
    <title>{title}</title>
    <meta name="description" content="{meta_desc}">
    <link rel="canonical" href="https://homo-ve.com/service-areas/{slug}/">
    <meta http-equiv="content-language" content="ar">
    <meta name="author" content="شركة هوم موڤ لنقل العفش">

    <!-- Geo Tags for Jeddah - {name} -->
    <meta name="geo.region" content="SA-02">
    <meta name="geo.placename" content="{name}, Jeddah, Saudi Arabia">
    <meta name="geo.position" content="{lat};{lng}">
    <meta name="ICBM" content="{lat}, {lng}">

    <!-- Twitter Card -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="نقل عفش {name} بجدة | هوم موڤ">
    <meta name="twitter:description" content="{meta_desc}">
    <meta name="twitter:image" content="https://homo-ve.com/image/logoo.webp">
    <meta name="theme-color" content="#020617">

    <!-- Open Graph -->
    <meta property="og:type" content="service">
    <meta property="og:locale" content="ar_SA">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{meta_desc}">
    <meta property="og:url" content="https://homo-ve.com/service-areas/{slug}/">
    <meta property="og:site_name" content="شركة هوم موڤ لنقل العفش">
    <meta property="og:image" content="https://homo-ve.com/image/logoo.webp">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">

    <!-- CSS & Fonts -->
    <link rel="dns-prefetch" href="https://cdn.jsdelivr.net">
    <link rel="dns-prefetch" href="https://cdnjs.cloudflare.com">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    <link rel="stylesheet" href="../../css/style.css">

    <!-- Favicon -->
    <link rel="icon" type="image/png" sizes="32x32" href="/image/logoo.webp">

    <!-- Structured Data (JSON-LD) -->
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
          "isPartOf": {{
            "@type": "WebSite",
            "@id": "https://homo-ve.com/#website",
            "url": "https://homo-ve.com/",
            "name": "شركة هوم موڤ لنقل العفش"
          }},
          "speakable": {{
            "@type": "SpeakableSpecification",
            "cssSelector": [".ai-summary-box", "#service-definition", "#pricing-table", "#faq-section"]
          }}
        }},
        {{
          "@type": "MovingCompany",
          "@id": "https://homo-ve.com/#moving-company",
          "name": "شركة هوم موڤ لنقل العفش بـ {name} جدة",
          "url": "https://homo-ve.com/",
          "logo": "https://homo-ve.com/image/logoo.webp",
          "image": "https://homo-ve.com/image/logoo.webp",
          "telephone": "+966592425757",
          "priceRange": "$$",
          "paymentAccepted": "Cash, Mada, Apple Pay, Bank Transfer",
          "currenciesAccepted": "SAR",
          "address": {{
            "@type": "PostalAddress",
            "streetAddress": "{name}",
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
            "@type": "AdministrativeArea",
            "name": "{name} بجدة"
          }}
        }},
        {{
          "@type": "BreadcrumbList",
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
              "name": "نطاق الخدمة والأحياء",
              "item": "https://homo-ve.com/service-areas/"
            }},
            {{
              "@type": "ListItem",
              "position": 3,
              "name": "{name}",
              "item": "https://homo-ve.com/service-areas/{slug}/"
            }}
          ]
        }},
        {{
          "@type": "FAQPage",
          "mainEntity": [
            {{
              "@type": "Question",
              "name": "كم يستغرق وصول دينا نقل العفش إلى {name} بجدة؟",
              "acceptedAnswer": {{
                "@type": "Answer",
                "text": "تتواجد شاحناتنا بالقرب من الميادين والشوارع الرئيسية لـ {name}، ونصل في غضون 20 إلى 30 دقيقة فقط من لحظة تأكيد الحجز مع العميل."
              }}
            }},
            {{
              "@type": "Question",
              "name": "هل تقدمون خدمات الفك والتركيب والتغليف الشامل في {name}؟",
              "acceptedAnswer": {{
                "@type": "Answer",
                "text": "نعم، يشمل طاقمنا نجارين محترفين لفك وتركيب كافة غرف النوم والمطابخ والستائر، مع فنيي تكييف ومواد تغليف خماسية الطبقات لضمان حماية المنقولات 100%."
              }}
            }},
            {{
              "@type": "Question",
              "name": "ما هي تكلفة وأسعار نقل العفش في {name} بجدة؟",
              "acceptedAnswer": {{
                "@type": "Answer",
                "text": "تبدأ الأسعار من باقات اقتصادية تعتمد على حجم الأثاث وعدد الغرف ورقم الدور ونوع التغليف المطلوب، مع تقديم عروض أسعار شفافة بدون أي رسوم خفية."
              }}
            }},
            {{
              "@type": "Question",
              "name": "هل توفرون ضماناً معتمداً ضد الكسر والخدوش أثناء النقل؟",
              "acceptedAnswer": {{
                "@type": "Answer",
                "text": "بالتأكيد، نوفر وثيقة ضمان شاملة ومكتوبة تعوض العميل فورياً عن أي تلفيات غير مقصودة، مما يمنحكم راحة بال مطلقة."
              }}
            }}
          ]
        }}
      ]
    }}
    </script>

    <style>
        .page-hero {{
            padding: 140px 0 70px;
            background: #050816;
            color: #fff;
            position: relative;
        }}
        .content-box {{
            background: #fff;
            border-radius: 16px;
            border: 1px solid #e2e8f0;
            padding: 35px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.03);
            margin-bottom: 30px;
        }}
        .content-box h2 {{
            font-size: 1.45rem;
            font-weight: 800;
            color: #0f172a;
            margin-bottom: 20px;
            display: flex;
            align-items: center;
            gap: 12px;
            border-bottom: 2px solid #f1f5f9;
            padding-bottom: 12px;
        }}
        .content-box h2 i {{
            color: var(--accent);
            font-size: 1.35rem;
        }}
        .content-box h3 {{
            font-size: 1.2rem;
            font-weight: 700;
            color: #1e293b;
            margin-top: 25px;
            margin-bottom: 15px;
        }}
        .content-box p, .content-box li {{
            color: #475569;
            line-height: 1.9;
            font-size: 1rem;
        }}
        .toc-card {{
            position: sticky;
            top: 100px;
            background: #fff;
            border: 1px solid #e2e8f0;
            border-radius: 16px;
            padding: 25px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.04);
        }}
        .toc-list {{
            list-style: none;
            padding: 0;
            margin: 0;
        }}
        .toc-list li {{
            margin-bottom: 12px;
        }}
        .toc-list a {{
            color: #334155;
            text-decoration: none;
            font-size: 0.92rem;
            display: flex;
            align-items: center;
            gap: 8px;
            transition: all 0.2s ease;
        }}
        .toc-list a:hover {{
            color: var(--accent);
            transform: translateX(-5px);
        }}
        .table-custom {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
            font-size: 0.95rem;
        }}
        .table-custom th {{
            background: #050816;
            color: #fff;
            padding: 14px;
            text-align: right;
            border: 1px solid #1e293b;
        }}
        .table-custom td {{
            padding: 14px;
            border: 1px solid #e2e8f0;
            color: #334155;
        }}
        .table-custom tr:nth-child(even) {{
            background: #f8fafc;
        }}
        .step-badge {{
            width: 32px;
            height: 32px;
            background: var(--accent);
            color: #fff;
            border-radius: 50%;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-weight: 700;
            margin-left: 10px;
            font-size: 0.9rem;
        }}
    </style>
</head>

<body>

    <!-- أزرار اتصال عائمة -->
    <a href="https://wa.me/966592425757" class="whatsapp-float" target="_blank" aria-label="تواصل واتساب" style="text-decoration: none;">
        <i class="fab fa-whatsapp"></i>
    </a>
    <a href="tel:0592425757" class="call-float" target="_blank" aria-label="اتصال هاتفي" style="text-decoration: none;">
        <i class="fa-solid fa-phone"></i>
    </a>

    <!-- Navbar -->
    <nav class="navbar navbar-expand-lg main-navbar fixed-top">
        <div class="container">
            <a class="navbar-brand d-flex flex-column align-items-start gap-1" href="/">
                <div class="d-flex align-items-center gap-2">
                    <img src="/image/logoo.webp" alt="شعار شركة هوم موڤ" width="50" height="50" class="logo-img">
                    <span class="fw-bold text-dark fs-7">هوم موڤ <br>
                        <small class="fw-normal text-muted">شركة نقل عفش وأثاث بجدة</small>
                    </span>
                </div>
            </a>

            <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#mainNavbar"
                aria-controls="mainNavbar" aria-expanded="false" aria-label="تبديل القائمة">
                <span class="navbar-toggler-icon"></span>
            </button>

            <div class="collapse navbar-collapse justify-content-end" id="mainNavbar">
                <ul class="navbar-nav align-items-lg-center">
                    <li class="nav-item mx-1"><a class="nav-link" href="/">الرئيسية</a></li>
                    <li class="nav-item mx-1"><a class="nav-link" href="/services/">خدماتنا</a></li>
                    <li class="nav-item mx-1"><a class="nav-link" href="/about-us/">من نحن</a></li>
                    <li class="nav-item mx-1"><a class="nav-link active text-accent" href="/service-areas/">نطاق الخدمة</a></li>
                    <li class="nav-item mx-1"><a class="nav-link" href="/guarantee/">الضمان</a></li>
                    <li class="nav-item mx-1"><a class="nav-link" href="/contact-us/">اتصل بنا</a></li>
                    <li class="nav-item ms-lg-3 mx-1">
                        <a href="tel:0592425757" class="btn btn-main btn-sm">0592425757</a>
                    </li>
                </ul>
            </div>
        </div>
    </nav>

    <!-- Page Hero -->
    <header class="page-hero">
        <div class="container">
            <nav aria-label="breadcrumb">
                <ol class="breadcrumb mb-3">
                    <li class="breadcrumb-item"><a href="/" class="text-white opacity-75 text-decoration-none">الرئيسية</a></li>
                    <li class="breadcrumb-item"><a href="/service-areas/" class="text-white opacity-75 text-decoration-none">نطاق الخدمة والأحياء</a></li>
                    <li class="breadcrumb-item active text-white" aria-current="page">{name} جدة</li>
                </ol>
            </nav>
            <h1 class="fw-bold display-6 mb-3">{h1}</h1>
            <p class="text-light opacity-75 max-w-700 fs-5 mb-4">
                دليلك الشامل لخدمات نقل الأثاث وتغليفه وفكه وتركيبه في {name} بجدة. نوفر أسطول شاحنات دينا مقفلة، نجارين محترفين، كراتين ومواد تغليف مستوردة مع ضمان شامل 100%.
            </p>
            <div class="d-flex flex-wrap gap-3">
                <a href="tel:0592425757" class="btn btn-main px-4 py-2 fs-6"><i class="fa-solid fa-phone me-2"></i> اتصل للحجز 0592425757</a>
                <a href="https://wa.me/966592425757" target="_blank" class="btn btn-success px-4 py-2 fs-6"><i class="fa-brands fa-whatsapp me-2"></i> استفسار واتساب فوري</a>
            </div>
        </div>
    </header>

    <main class="py-5" style="background-color: #f8fafc;">
        <div class="container">
            <div class="row g-4">

                <!-- القائمة الجانبية: جدول المحتويات الفهرسي -->
                <div class="col-lg-3">
                    <div class="toc-card">
                        <h4 class="fw-bold fs-6 mb-3 pb-2 border-bottom text-dark">
                            <i class="fa-solid fa-list-check text-accent me-2"></i> محتويات الدليل
                        </h4>
                        <ul class="toc-list">
                            <li><a href="#quick-facts"><i class="fa-solid fa-circle-info text-accent"></i> حقائق سريعة عن الخدمة</a></li>
                            <li><a href="#district-overview"><i class="fa-solid fa-map-location-dot text-accent"></i> موقع ونطاق {name}</a></li>
                            <li><a href="#why-homemove"><i class="fa-solid fa-star text-accent"></i> لماذا تختار هوم موڤ؟</a></li>
                            <li><a href="#property-services"><i class="fa-solid fa-house-chimney text-accent"></i> خدمات النقل حسب العقار</a></li>
                            <li><a href="#disassembly-assembly"><i class="fa-solid fa-screwdriver-wrench text-accent"></i> الفك والتركيب التخصصي</a></li>
                            <li><a href="#packing-system"><i class="fa-solid fa-boxes-packing text-accent"></i> منظومة التغليف خماسية الطبقات</a></li>
                            <li><a href="#heavy-handling"><i class="fa-solid fa-truck-ramp-box text-accent"></i> نقل الأجهزة والقطع الثقيلة</a></li>
                            <li><a href="#workflow-steps"><i class="fa-solid fa-diagram-project text-accent"></i> خطوات تنفيذ عملية النقل</a></li>
                            <li><a href="#trucks-equipment"><i class="fa-solid fa-truck text-accent"></i> شاحنات الدينا والأوناش</a></li>
                            <li><a href="#comparison-table"><i class="fa-solid fa-scale-balanced text-accent"></i> مقارنة النقل الذاتي vs هوم موڤ</a></li>
                            <li><a href="#pricing-table"><i class="fa-solid fa-tags text-accent"></i> أسعار وتكلفة النقل</a></li>
                            <li><a href="#tips-before-move"><i class="fa-solid fa-lightbulb text-accent"></i> نصائح هامة قبل يوم النقل</a></li>
                            <li><a href="#guarantee-policy"><i class="fa-solid fa-award text-accent"></i> وثيقة الضمان الذهبي</a></li>
                            <li><a href="#faq-section"><i class="fa-solid fa-circle-question text-accent"></i> الأسئلة الشائعة</a></li>
                            <li><a href="#nearby-links"><i class="fa-solid fa-arrows-split-up-and-left text-accent"></i> أحياء جدة المجاورة</a></li>
                        </ul>
                        <div class="mt-4 pt-3 border-top text-center">
                            <span class="d-block text-muted small mb-2">خدمة عملاء على مدار 24 ساعة</span>
                            <a href="tel:0592425757" class="btn btn-main w-100 fw-bold py-2">اتصل الآن: 0592425757</a>
                        </div>
                    </div>
                </div>

                <!-- العمود الرئيسي: المحتوى الموسع المتكامل -->
                <div class="col-lg-9">

                    <!-- 1. حقائق سريعة عن الخدمة -->
                    <div class="content-box ai-summary-box" id="quick-facts" style="border-right: 5px solid var(--accent);">
                        <h2><i class="fa-solid fa-bolt text-accent"></i> حقائق ومعلومات سريعة حول نقل عفش {name}</h2>
                        <p class="lead text-dark fw-bold mb-3">
                            كل ما تحتاج لمعرفته حول خدمات نقل الأثاث في {name} بمدينة جدة من شركة هوم موڤ في نقاط مباشرة:
                        </p>
                        <div class="row g-3">
                            <div class="col-md-6">
                                <ul class="list-unstyled mb-0">
                                    <li class="mb-2"><i class="fa-solid fa-clock text-accent me-2"></i> <strong>زمن الاستجابة:</strong> الوصول إلى موقعك في {name} خلال 20 إلى 30 دقيقة.</li>
                                    <li class="mb-2"><i class="fa-solid fa-truck text-accent me-2"></i> <strong>نوع الشاحنات:</strong> أسطول دينا مغلق ومبطن (صندوق أمان 4.5 إلى 6 أمتار).</li>
                                    <li class="mb-2"><i class="fa-solid fa-user-shield text-accent me-2"></i> <strong>العمالة والفنيون:</strong> نجارون متخصصون، فنيو تكييف، وعمالة تحميل مدربة.</li>
                                </ul>
                            </div>
                            <div class="col-md-6">
                                <ul class="list-unstyled mb-0">
                                    <li class="mb-2"><i class="fa-solid fa-box text-accent me-2"></i> <strong>مواد التغليف:</strong> بابلز هوائي مزدوج، كرتون مقوى، واسترتش حراري عازل.</li>
                                    <li class="mb-2"><i class="fa-solid fa-certificate text-accent me-2"></i> <strong>مستوى الأمان:</strong> ضمان شامل مكتوب 100% ضد الكسر والخدوش والضياع.</li>
                                    <li class="mb-2"><i class="fa-solid fa-calendar-check text-accent me-2"></i> <strong>أوقات العمل:</strong> متواجدون على مدار 24 ساعة طوال أيام الأسبوع بلا توقف.</li>
                                </ul>
                            </div>
                        </div>
                    </div>

                    <!-- 2. موقع ونطاق الحي والتغطية الميدانية -->
                    <div class="content-box" id="district-overview">
                        <h2><i class="fa-solid fa-map-location-dot"></i> الموقع الجغرافي ونطاق تغطية {name} بجدة</h2>
                        <p>
                            يحتل <strong>{name}</strong> مكانة بارزة في الخريطة العمرانية لمدينة جدة؛ نظراً لتنوعه السكاني وموقعه الحيوي وشوارعه الرئيسية الفسيحة. يغطي فريق العمل لدينا في {name} كافة الطرق والشوارع الرئيسية والفرعية بما فيها: <strong>{streets}</strong>، مما يتيح لنا سرعة الوصول الاستثنائية دون أي تأخير ناتج عن الازدحامات المرورية.
                        </p>
                        <p>
                            يمتاز النسيج المعماري لـ {name} بتنوع فريد يجمع بين <strong>{prop_type}</strong>. هذا التنوع يتطلب خبرة لوجستية خاصة ومعدات مرنة للتعامل مع كل نوع من العقارات السكنية أو التجارية؛ فنقل أثاث الفلل الكبيرة يختلف جذرياً عن نقل شقق المجمعات السكنية أو المقرات الإدارية، وهو ما تتقنه هوم موڤ بفضل خبرتها الطويلة الممتدة لأكثر من 15 عاماً في شوارع جدة.
                        </p>
                        <p>
                            كما نولي اهتماماً فائقاً لخصائص الحي المميزة، مثل: <strong>{focus}</strong>، لضمان وصول كافة القطع والأجهزة والمفروشات إلى وجهتها الجديدة بنفس حالتها الممتازة دون أي تغيير.
                        </p>
                    </div>

                    <!-- 3. لماذا تختار هوم موڤ في هذا الحي؟ -->
                    <div class="content-box" id="why-homemove">
                        <h2><i class="fa-solid fa-star"></i> لماذا تُعد هوم موڤ الخيار الأول لسكان {name}؟</h2>
                        <p>
                            الانتقال إلى منزل جديد يُعد تجربة مهمة ومحطة فارقة في حياة أي أسرة، ولكنها قد تتحول إلى مصدر توتر شديد إذا تمت الاستعانة بأفراد غير مؤهلين أو شاحنات متهالكة غير مجهزة. إليك أبرز المزايا التي تجعل شركة <strong>هوم موڤ</strong> تتفوق على كافة المنافسين في {name}:
                        </p>
                        <div class="row g-3 mt-1">
                            <div class="col-md-6">
                                <div class="p-3 bg-light rounded-3 h-100 border">
                                    <h3 class="h6 fw-bold text-dark"><i class="fa-solid fa-shield-halved text-accent me-2"></i> التزام تعاقدي وضمان حقيقي</h3>
                                    <p class="small text-muted mb-0">نحن لا نكتفي بالوعود الشفهية، بل نقدم للعميل وثيقة ضمان قانونية واضحة تضمن سلامة كل قطعة عفش وتعويضاً نقدياً فورياً في حال حدوث أي ضرر.</p>
                                </div>
                            </div>
                            <div class="col-md-6">
                                <div class="p-3 bg-light rounded-3 h-100 border">
                                    <h3 class="h6 fw-bold text-dark"><i class="fa-solid fa-users-gear text-accent me-2"></i> طاقم فني محترف ومدرب</h3>
                                    <p class="small text-muted mb-0">فريق عمل نظامي مدرب على التعامل اللائق والمهني، واحترام خصوصية المنازل والعائلات، وتطبيق أعلى معايير السلامة المهنية أثناء التحميل والتنزيل.</p>
                                </div>
                            </div>
                            <div class="col-md-6">
                                <div class="p-3 bg-light rounded-3 h-100 border">
                                    <h3 class="h6 fw-bold text-dark"><i class="fa-solid fa-truck-ramp-box text-accent me-2"></i> أسطول شاحنات دينا مجهزة</h3>
                                    <p class="small text-muted mb-0">سيارات حديثة ذات صناديق مغلقة ومبطنة لمنع دخول ذرات الغبار وحرارة الجو الشديدة، ومجهزة بأحزمة داخلية لتثبيت الدواليب والمجالس بإحكام.</p>
                                </div>
                            </div>
                            <div class="col-md-6">
                                <div class="p-3 bg-light rounded-3 h-100 border">
                                    <h3 class="h6 fw-bold text-dark"><i class="fa-solid fa-coins text-accent me-2"></i> أسعار عادلة وشفافة</h3>
                                    <p class="small text-muted mb-0">نقدم عرض سعر نهائي ومفصل ومكتوب قبل بدء العمل، دون أي زيادات مفاجئة أو تكاليف غير معلنة أثناء أو بعد إتمام عملية النقل.</p>
                                </div>
                            </div>
                        </div>
                    </div>

                    <!-- 4. خدمات النقل حسب نوع العقار -->
                    <div class="content-box" id="property-services">
                        <h2><i class="fa-solid fa-house-chimney"></i> خدمات نقل العفش المتخصصة حسب نوع العقار في {name}</h2>
                        <p>
                            تختلف متطلبات عملية النقل بحسب مساحة وطبيعة العقار المنقول منه وإليه داخل {name}، ونحن نوفر باقات مخصصة تناسب كل قطاع:
                        </p>
                        
                        <h3>1. نقل عفش الشقق السكنية والعائلية</h3>
                        <p>
                            نوفر حلولاً مثالية لنقل الشقق المكونة من غرفتين إلى 6 غرف نوم وصالات ومطابخ ومجالس. يتولى فريقنا تفكيك غرف النوم بالكامل، ترقيم القطع والمسامير، تغليف المجالس والصالونات لمنع اتساخ أقمشتها، وتعبئة كافة مستلزمات المطبخ في كراتين مقواة سميكة، مع استخدام تروليات خفيفة لنقل الأثاث عبر ممرات العمارة دون إحداث أي ضوضاء للجيران.
                        </p>

                        <h3>2. نقل أثاث الفلل والقصور والشاليهات</h3>
                        <p>
                            تمتلك هوم موڤ قسماً متخصصاً لنقل الفلل الكبيرة والدوبلكس في {name}. يشمل هذا القسم خطة لوجستية متقدمة يعمل عليها فريق متعدد التخصصات: مشرف عام لتنظيم العمل، نجارون لفك غرف النوم الإيطالية والكلاسيكية الكبيرة، فنيو تكييف لفصل وصيانة المكيفات، وعمالة تعبئة وتغليف للأنتيكات واللوحات الفنية والثريات الكريستالية.
                        </p>

                        <h3>3. نقل مكاتب الشركات والمؤسسات والعيادات</h3>
                        <p>
                            ندرك في هوم موڤ أن عنصر الوقت يمثل رأس المال الحقيقي للشركات؛ لذا نوفر خدمات نقل مكاتب سريعة وخارج أوقات الدوام الرسمي في {name}. نقوم بنقل غرف الاجتماعات، المكاتب الإدارية، الخزائن الحديدية (Safes)، الأجهزة والكمبيوترات، والأرشيفات الورقية بدقة متناهية مع إعادة تنظيمها وتركيبها في المقر الجديد لتبدأ عملك في صباح اليوم التالي مباشرة.
                        </p>
                    </div>

                    <!-- 5. الفك والتركيب التخصصي -->
                    <div class="content-box" id="disassembly-assembly">
                        <h2><i class="fa-solid fa-screwdriver-wrench"></i> خدمات الفك والتركيب التخصصية بأيدي نجارين مهرة</h2>
                        <p>
                            أحد أكبر المخاطر التي يتعرض لها الأثاث المنزلي عند الاستعانة بعمالة غير متخصصة هو كسر المفصلات، تلف الأخشاب المضغوطة (MDF)، أو فقدان المسامير والمقابض الأصلية. في هوم موڤ، نعتمد على كوادر فنية تملك خبرة طويلة في فك وتركيب شتى موديلات الأثاث:
                        </p>
                        <ul>
                            <li><strong>غرف نوم إيكيا (IKEA) وغرف الماستر الحديثة:</strong> فك احترافي باستخدام دريلات ومفكات عزم مخصصة تحافظ على ثقوب ومفاصل الخشب، مع ترقيم كل لوح لتركيبه بنفس المتانة الأصلية.</li>
                            <li><strong>غرف النوم الكلاسيكية والتركية والوطنية:</strong> التعامل مع الدواليب الجرارة المعقدة، السرائر الهيدروليكية ذات التخزين الداخلي، والتسريحات ذات المرايا الكبيرة.</li>
                            <li><strong>مطابخ الصاج والألمنيوم والخشب:</strong> فك المطابخ الجاهزة والتفصيل، تعديل وقص الرخام الطبيعي والصناعي ليتناسب مع قياسات المطبخ الجديد في {name}.</li>
                            <li><strong>فك وإعادة تركيب المكيفات والأجهزة:</strong> فنيون متخصصون لفصل المكيفات السبلت والشباك مع حفظ غاز الفريون، وإعادة تثبيتها وتوصيلها، بالإضافة لفك الشاشات الجدارية والستائر والنجف.</li>
                        </ul>
                    </div>

                    <!-- 6. منظومة التغليف خماسية الطبقات -->
                    <div class="content-box" id="packing-system">
                        <h2><i class="fa-solid fa-boxes-packing"></i> منظومة التغليف خماسية الطبقات (5-Layer Protection System)</h2>
                        <p>
                            يعتمد نجاح أي عملية نقل على دقة وجودة التغليف؛ فالمسافة مهما قصرت داخل {name}، تظل المنقولات عرضة للمطبات والاهتزازات. لذلك نستخدم باقة تغليف متطورة تتألف من خامات عالمية معتمدة:
                        </p>
                        <div class="table-responsive">
                            <table class="table-custom">
                                <thead>
                                    <tr>
                                        <th>نوع مادة التغليف</th>
                                        <th>الاستخدام المخصص</th>
                                        <th>فائدة وميزة الحماية</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr>
                                        <td><strong>البابلز الفقاعي المزدوج (Bubble Wrap)</strong></td>
                                        <td>الشاشات، الزجاج، المرايا، التحف، والأجهزة الإلكترونية</td>
                                        <td>امتصاص الصدمات والاهتزازات العنيفة ومنع الكسر بنسبة 100%</td>
                                    </tr>
                                    <tr>
                                        <td><strong>الكرتون المقوى متعدد الطبقات (Heavy Duty)</strong></td>
                                        <td>أدوات المطبخ، الأواني الصينية، والكتب والملابس المعلقة</td>
                                        <td>حماية الأغراض من الضغط وتسهيل رص الصناديق داخل الشاحنة</td>
                                    </tr>
                                    <tr>
                                        <td><strong>الاسترتش المطاطي الحراري (Stretch Film)</strong></td>
                                        <td>المفروشات، الكنب، المجالس، المراتب، والقطع الخشبية</td>
                                        <td>عزل الأتربة والغبار والأمطار وحماية الأقمشة من التمزق والاتساخ</td>
                                    </tr>
                                    <tr>
                                        <td><strong>الفوم الرغوي والزوايا الكرتونية</strong></td>
                                        <td>حواف الدواليب، طاولات السفرة، واللوحات الفنية</td>
                                        <td>منع احتكاك الأطراف الحادة وتفادي تشقق الدهانات والخدوش</td>
                                    </tr>
                                    <tr>
                                        <td><strong>البطانيات اللوجستية السميكة</strong></td>
                                        <td>فصل القطع الخشبية الثقيلة داخل الشاحنة</td>
                                        <td>منع تلامس واحتكاك الأخشاب أثناء سير الدينا على الطرق</td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                    </div>

                    <!-- 7. نقل الأجهزة والقطع الثقيلة -->
                    <div class="content-box" id="heavy-handling">
                        <h2><i class="fa-solid fa-truck-ramp-box"></i> نقل الأثاث الثقيل والأجهزة الحساسة في {name}</h2>
                        <p>
                            تحتاج بعض المنقولات إلى عناية فائقة وتقنيات نقل غير تقليدية، ومنها:
                        </p>
                        <ul>
                            <li><strong>الثلاجات الكبيرة ومجمدات الأطعمة (Deep Freezers):</strong> نقلها في وضع رأسي دائم لحماية كمبروسر التبريد من تسرب الزيوت والغازات.</li>
                            <li><strong>الغسالات الأوتوماتيكية وغسالات الصحون:</strong> تثبيت حلة الغسيل بمسامير الأمان الأصلية وفصل الخراطيم بطريقة آمنة تمنع تسرب المياه.</li>
                            <li><strong>طاولات السفرة الرخامية الثقيلة:</strong> رفعها بأحزمة حمل أكتاف خاصة يقودها فريق عمالة متناسق لمنع تصدع الرخام.</li>
                            <li><strong>الخزائن الفولاذية والحديدية والبيانو:</strong> استخدام تروليات هيدروليكية ذات عجلات مطاطية تحافظ على أرضيات الباركيه والسيراميك من الخدش.</li>
                        </ul>
                    </div>

                    <!-- 8. خطوات العمل -->
                    <div class="content-box" id="workflow-steps">
                        <h2><i class="fa-solid fa-diagram-project"></i> خطوات تنفيذ عملية نقل العفش في {name} خطوة بخطوة</h2>
                        <p>
                            تتبع هوم موڤ بروتوكول عمل منظم يبدأ من اتصالك وحتى استقرارك التام في منزلك الجديد:
                        </p>
                        <div class="mb-3">
                            <p class="mb-2"><span class="step-badge">1</span> <strong>المعاينة وتقديم عرض السعر:</strong> يتم التواصل عبر الهاتف أو الواتساب، والاطلاع على حجم المنقولات والعناوين وتحديد موعد دقيق لبدء العمل.</p>
                            <p class="mb-2"><span class="step-badge">2</span> <strong>وصول الشاحنة وفريق العمل:</strong> نصل في الموعد المحدد ومجهزة بكافة كراتين التغليف وأدوات النجارة الحديثة.</p>
                            <p class="mb-2"><span class="step-badge">3</span> <strong>الفك والترقيم المنظم:</strong> فك الغرف والمطابخ والستائر ووضع كل ملحقات ومسامير كل قطعة في أكياس مخصصة وملصق عليها كود الغرفة.</p>
                            <p class="mb-2"><span class="step-badge">4</span> <strong>التغليف والحماية الشاملة:</strong> تغليف كل قطعة بالبابلز والاسترتش والكرتون المقوى وتصنيف المحتويات الحساسة.</p>
                            <p class="mb-2"><span class="step-badge">5</span> <strong>التحميل والرص الذكي:</strong> رص القطع الثقيلة في الأسفل وتثبيت الأثاث بأحزمة قوية داخل دينا النقل المقفلة.</p>
                            <p class="mb-2"><span class="step-badge">6</span> <strong>النقل الآمن والتفريغ:</strong> قيادة متزنة وهادئة للوصول إلى الوجهة الجديدة في {name} وتفريغ الأثاث بدقة.</p>
                            <p class="mb-0"><span class="step-badge">7</span> <strong>إعادة التركيب والفحص النهائي:</strong> تجميع غرف النوم والمطابخ والمكيفات في أماكنها، ومراجعة العميل للتأكد من سلامة كامل العفش بنسبة 100%.</p>
                        </div>
                    </div>

                    <!-- 9. شاحنات الدينا والأوناش -->
                    <div class="content-box" id="trucks-equipment">
                        <h2><i class="fa-solid fa-truck"></i> أسطول سيارات دينا نقل عفش وأوناش الرفع في {name}</h2>
                        <p>
                            تعتمد شركة هوم موڤ على أحدث أسطول دينا مجهز في جدة، والذي يتميز بالمواصفات التالية:
                        </p>
                        <ul>
                            <li><strong>صناديق مقفلة بإحكام:</strong> تحجب أشعة الشمس المباشرة، عواصف الغبار، والأمطار الشتوية بنسبة 100%.</li>
                            <li><strong>تبطنين داخلي للألواح الجانبية:</strong> طبقات من الفوم والخشب المبطن بالقماش السميك لامتصاص أي حركة ناتجة عن مطبات الشوارع.</li>
                            <li><strong>أوناش رفع هيدروليكية خارجية:</strong> لحل مشكلات السلالم الضيقة والأدوار العليا في عمائر وفلل {name}، حيث يمكن رفع العفش عبر البلكونات والنوافذ الكبيرة بأمان وسرعة فائقة.</li>
                        </ul>
                    </div>

                    <!-- 10. جدول المقارنة -->
                    <div class="content-box" id="comparison-table">
                        <h2><i class="fa-solid fa-scale-balanced"></i> مقارنة: النقل الذاتي والعشوائي مقابل النقل الاحترافي مع هوم موڤ</h2>
                        <div class="table-responsive">
                            <table class="table-custom">
                                <thead>
                                    <tr>
                                        <th>وجه المقارنة</th>
                                        <th>النقل الذاتي / العمالة العشوائية</th>
                                        <th>شركة هوم موڤ لنقل العفش</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr>
                                        <td><strong>سلامة الأثاث والأجهزة</strong></td>
                                        <td>احتمالية كسر وخدوش عالية جداً لغياب التغليف والخبرة</td>
                                        <td>حماية بنسبة 100% بفضل التغليف خماسي الطبقات</td>
                                    </tr>
                                    <tr>
                                        <td><strong>الضمان والتعويض</strong></td>
                                        <td>لا يوجد أي ضمان، ولا يتحمل العامل أي مسؤولية عن التلف</td>
                                        <td>وثيقة ضمان مكتوبة والتزام بالتعويض المالي الفوري</td>
                                    </tr>
                                    <tr>
                                        <td><strong>تجهيز الشاحنات</strong></td>
                                        <td>سيارات دينا مفتوحة مكشوفة للغبار والشمس وبدون تثبيت</td>
                                        <td>دينا مقفلة كلياً، مبطنة ومجهزة بأحزمة ربط قوية</td>
                                    </tr>
                                    <tr>
                                        <td><strong>احترافية الفك والتركيب</strong></td>
                                        <td>تلف المسامير والمفصلات وضياع قطع التركيب الأصلية</td>
                                        <td>نجارون محترفون لفك وتركيب إيكيا والتركي والمطابخ</td>
                                    </tr>
                                    <tr>
                                        <td><strong>الجهد والوقت</strong></td>
                                        <td>إرهاق شديد يستغرق أياماً متواصلة وفوضى عارمة</td>
                                        <td>إنجاز كامل عملية النقل والتركيب في ساعات معدودة</td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                    </div>

                    <!-- 11. جدول الأسعار -->
                    <div class="content-box" id="pricing-table">
                        <h2><i class="fa-solid fa-tags"></i> أسعار نقل العفش في {name} بجدة لعام 2026</h2>
                        <p>
                            تتميز أسعار هوم موڤ بأنها أسعار تنافسية ومدروسة تناسب مختلف الميزانيات، ونوضح فيما يلي جدولاً استرشادياً للأسعار في {name}:
                        </p>
                        <div class="table-responsive">
                            <table class="table-custom">
                                <thead>
                                    <tr>
                                        <th>نوع وحجم الشحنة</th>
                                        <th>نطاق السعر التقديري (ريال)</th>
                                        <th>الخدمات المشمولة بالباقة</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr>
                                        <td><strong>نقل غرفة نوم فردية أو أغراض محددة</strong></td>
                                        <td>350 - 550 ريال</td>
                                        <td>فك وتركيب الغرفة + دينا نقل + تغليف القطع الحساسة</td>
                                    </tr>
                                    <tr>
                                        <td><strong>نقل شقة صغيرة (2 إلى 3 غرف)</strong></td>
                                        <td>650 - 950 ريال</td>
                                        <td>فك وتركيب الغرف + دينا مقفلة + تغليف المجالس والصالون</td>
                                    </tr>
                                    <tr>
                                        <td><strong>نقل شقة متوسطة / كبيرة (4 إلى 6 غرف)</strong></td>
                                        <td>1,100 - 1,700 ريال</td>
                                        <td>فك وتركيب شامل للغرف والمطبخ + تغليف متكامل + دينا كبيرة</td>
                                    </tr>
                                    <tr>
                                        <td><strong>نقل فيلا كاملة أو دوبلكس</strong></td>
                                        <td>1,800 - 3,200 ريال</td>
                                        <td>أسطول دينا + طاقم نجارين وفنيين + كراتين وتغليف VIP شامل</td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                        <p class="small text-muted mb-0">
                            * ملاحظة: تختلف التكلفة النهائية بدقة وفق عدد الأدوار، وجود مصعد كهربائي واسع، والحاجة إلى أوناش رفع خارجية. اتصل بنا على <a href="tel:0592425757" class="text-accent fw-bold">0592425757</a> لمعاينة سريعة وسعر نهائي محدد.
                        </p>
                    </div>

                    <!-- 12. نصائح ذهبية قبل النقل -->
                    <div class="content-box" id="tips-before-move">
                        <h2><i class="fa-solid fa-lightbulb"></i> إرشادات ونصائح ذهبية من خبراء هوم موڤ قبل يوم النقل</h2>
                        <p>
                            لضمان تجربة انتقال سهلة ومريحة في {name}، نوصيك باتباع النصائح التالية:
                        </p>
                        <ul>
                            <li><strong>عزل المقتنيات الثمينة والأوراق الرسمية:</strong> احتفظ بالذهب، الأموال، بطاقات الهوية، وجوازات السفر، والأجهزة اللوحية الشخصية في حقيبتك الخاصة ولا تتركها داخل أدراج الأثاث.</li>
                            <li><strong>إفراغ وتذويب الثلاجة والمجمدات:</strong> قم بفصل الثلاجة وتفريغها من الأطعمة قبل موعد النقل بـ 6 ساعات على الأقل وتنظيفها من الداخل لتفادي انبعاث الروائح أو تسرب المياه.</li>
                            <li><strong>فرز الأغراض والتخلص من الزوائد:</strong> استغل فرصة الانتقال للتخلص من الأدوات القديمة والملابس التي لم تعد بحاجة إليها لتقليل حجم المنقولات والتكلفة.</li>
                            <li><strong>تجهيز حقيبة اليوم الأول:</strong> ضع مستلزمات اليوم الأول (ملابس مريحة، شواحن الجوالات، أدوات العناية الشخصية، ومياه للشرب) في حقيبة سهلة الوصول.</li>
                            <li><strong>استخراج تصاريح الدخول:</strong> إذا كنت تقيم في مجمع سكني أو برج يتطلب إذناً لوقوف الشاحنات واستخدام المصعد، احرص على التنسيق المسبق مع إدارة المبنى.</li>
                        </ul>
                    </div>

                    <!-- 13. وثيقة الضمان الذهبي -->
                    <div class="content-box border-warning" id="guarantee-policy" style="background: linear-gradient(180deg, #fff 0%, #fffbf5 100%);">
                        <h2><i class="fa-solid fa-award text-warning"></i> وثيقة الضمان الذهبي وسلامة المنقولات 100%</h2>
                        <p>
                            نحن في <strong>شركة هوم موڤ</strong> لا نعتبر نقل العفش مجرد تحميل وتنزيل، بل هو أمانة نلتزم بها أمام الله ثم أمام عملائنا في {name}. نضمن لك:
                        </p>
                        <ul>
                            <li>سلامة تامة لكافة القطع الخشبية والزجاجية والأجهزة الكهربائية من أي شروخ أو خدوش.</li>
                            <li>إصلاح فوري لأي قطعة تتعرض لضرر مثبت أثناء النقل في ورش متخصصة على نفقتنا الكاملة.</li>
                            <li>تعويض مالي فوري وعادل في حال تعذر إصلاح القطعة المتضررة.</li>
                        </ul>
                        <div class="mt-3">
                            <a href="/guarantee/" class="btn btn-outline-dark btn-sm fw-bold">اقرأ البنود الكاملة لضمان الخدمة والتعويض ←</a>
                        </div>
                    </div>

                    <!-- 14. الأسئلة الشائعة -->
                    <div class="content-box" id="faq-section">
                        <h2><i class="fa-solid fa-circle-question"></i> الأسئلة الشائعة حول نقل عفش {name} بجدة</h2>
                        <div class="accordion" id="faqAccordion">

                            <div class="accordion-item mb-2">
                                <h3 class="accordion-header" id="headingOne">
                                    <button class="accordion-button fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#collapseOne" aria-expanded="true" aria-controls="collapseOne">
                                        هل توفرون خدمة نقل عفش فوري وعاجل داخل {name} في نفس اليوم؟
                                    </button>
                                </h3>
                                <div id="collapseOne" class="accordion-collapse collapse show" aria-labelledby="headingOne" data-bs-parent="#faqAccordion">
                                    <div class="accordion-body">
                                        نعم بالتأكيد، لدينا شاحنات دينا وفرق عمل متمركزة بالقرب من {name} على مدار الساعة، ويمكننا تلبية طلبات النقل الفوري العاجل والوصول إليك خلال 25 دقيقة فقط من تأكيد الطلب.
                                    </div>
                                </div>
                            </div>

                            <div class="accordion-item mb-2">
                                <h3 class="accordion-header" id="headingTwo">
                                    <button class="accordion-button collapsed fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#collapseTwo" aria-expanded="false" aria-controls="collapseTwo">
                                        هل نجارو الشركة قادرون على التعامل مع أثاث إيكيا وغرف النوم التركية؟
                                    </button>
                                </h3>
                                <div id="collapseTwo" class="accordion-collapse collapse" aria-labelledby="headingTwo" data-bs-parent="#faqAccordion">
                                    <div class="accordion-body">
                                        نعم، يضم فريقنا نجارين متخصصين ذوي دراية عميقة بكتالوجات وأنظمة تركيب أثاث إيكيا، وغرف النوم الإيطالية والتركية المعقدة، مع حفظ المسامير والمفصلات وضبطها بدقة متناهية.
                                    </div>
                                </div>
                            </div>

                            <div class="accordion-item mb-2">
                                <h3 class="accordion-header" id="headingThree">
                                    <button class="accordion-button collapsed fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#collapseThree" aria-expanded="false" aria-controls="collapseThree">
                                        هل تنقلون الأثاث من {name} إلى مدن المملكة الأخرى؟
                                    </button>
                                </h3>
                                <div id="collapseThree" class="accordion-collapse collapse" aria-labelledby="headingThree" data-bs-parent="#faqAccordion">
                                    <div class="accordion-body">
                                        نعم، نوفر رحلات نقل عفش منتظمة من {name} بجدة إلى مكة المكرمة، المدينة المنورة، الرياض، الطائف، ينبع، الدمام، وكافة مناطق ومدن المملكة بشاحنات دينا مجهزة للسفر الطويل.
                                    </div>
                                </div>
                            </div>

                            <div class="accordion-item mb-2">
                                <h3 class="accordion-header" id="headingFour">
                                    <button class="accordion-button collapsed fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#collapseFour" aria-expanded="false" aria-controls="collapseFour">
                                        هل توفرون كراتين فارغة ومواد تغليف إذا أردت تعبئة الأغراض بنفسي؟
                                    </button>
                                </h3>
                                <div id="collapseFour" class="accordion-collapse collapse" aria-labelledby="headingFour" data-bs-parent="#faqAccordion">
                                    <div class="accordion-body">
                                        نعم، نوفر خدمة بيع وتوصيل كراتين نقل العفش بمقاسات متعددة، ورولات البابلز والاسترتش، واللاصق السميك إلى باب منزلك في {name} قبل موعد النقل بيوم أو يومين.
                                    </div>
                                </div>
                            </div>

                            <div class="accordion-item">
                                <h3 class="accordion-header" id="headingFive">
                                    <button class="accordion-button collapsed fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#collapseFive" aria-expanded="false" aria-controls="collapseFive">
                                        كيف يمكنني حجز موعد نقل عفش في {name}؟
                                    </button>
                                </h3>
                                <div id="collapseFive" class="accordion-collapse collapse" aria-labelledby="headingFive" data-bs-parent="#faqAccordion">
                                    <div class="accordion-body">
                                        الحجز بسيط للغاية؛ يمكنك الاتصال مباشرة على الرقم <strong>0592425757</strong> أو مراسلتنا عبر الواتساب، وسيقوم ممثل خدمة العملاء بتحديد التفاصيل وحجز الشاحنة والفريق المناسب لك فوراً.
                                    </div>
                                </div>
                            </div>

                        </div>
                    </div>

                    <!-- 15. شبكة الروابط الداخلية للأحياء المجاورة -->
                    <div class="content-box bg-light border-primary" id="nearby-links">
                        <h2><i class="fa-solid fa-arrows-split-up-and-left"></i> تغطية واسعة لكافة أحياء جدة المجاورة لـ {name}</h2>
                        <p class="small text-muted mb-3">
                            إذا كنت تنتقل من أو إلى أحياء أخرى داخل مدينة جدة، فنحن نغطي كافة المناطق المحيطة بشبكة نقل يومية سريعة:
                        </p>
                        <div class="row g-2">
                            {nearby_html}
                        </div>
                    </div>

                    <!-- بنر تواصل سريع في نهاية الصفحة -->
                    <div class="p-4 rounded-4 text-center text-white" style="background: linear-gradient(135deg, #050816 0%, #1e293b 100%); border: 2px solid var(--accent);">
                        <h3 class="h4 fw-bold text-white mb-2">جاهز للانتقال دون عناء في {name}؟</h3>
                        <p class="text-light opacity-75 max-w-700 mx-auto mb-3">
                            اتصل بنا اليوم واستمتع بتجربة نقل أثاث احترافية، سريعة، ومضمونة 100% مع هوم موڤ.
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
    <footer class="footer-section pt-5 pb-4">
        <div class="container">
            <div class="row gy-4 justify-content-between">
                <div class="col-lg-3 col-md-6">
                    <div class="footer-logo mb-3">
                        <img src="/image/logoo.webp" alt="شركة هوم موڤ" width="100" height="100" loading="lazy">
                    </div>
                    <p class="footer-text" style="color: #94a3b8; line-height: 1.8;">
                        شركة هوم موڤ لخدمات نقل العفش والأثاث بجدة. فك، تركيب، تغليف، وضمان شامل بأعلى معايير الجودة والأمان في كافة أحياء جدة.
                    </p>
                </div>

                <div class="col-lg-2 col-md-6">
                    <h5 class="footer-title mb-4" style="color: #fff; font-weight: 800;">روابط سريعة</h5>
                    <ul class="footer-links list-unstyled">
                        <li class="mb-2"><a href="/" style="color: #94a3b8; text-decoration: none;">الرئيسية</a></li>
                        <li class="mb-2"><a href="/services/" style="color: #94a3b8; text-decoration: none;">خدماتنا</a></li>
                        <li class="mb-2"><a href="/about-us/" style="color: #94a3b8; text-decoration: none;">من نحن</a></li>
                        <li class="mb-2"><a href="/service-areas/" style="color: #94a3b8; text-decoration: none;">نطاق الخدمة</a></li>
                        <li class="mb-2"><a href="/contact-us/" style="color: #94a3b8; text-decoration: none;">اتصل بنا</a></li>
                        <li class="mb-2"><a href="/guarantee/" style="color: #ff7300; text-decoration: none; font-weight: 600;">ضمان الخدمة</a></li>
                    </ul>
                </div>

                <div class="col-lg-3 col-md-6">
                    <h5 class="footer-title mb-4" style="color: #fff; font-weight: 800;">أحياء جدة</h5>
                    <ul class="footer-links list-unstyled">
                        <li class="mb-2"><a href="/service-areas/hayu-alsafa/" style="color: #94a3b8; text-decoration: none;">نقل عفش حي الصفا</a></li>
                        <li class="mb-2"><a href="/service-areas/hayu-alsalamah/" style="color: #94a3b8; text-decoration: none;">نقل عفش حي السلامة</a></li>
                        <li class="mb-2"><a href="/service-areas/hayu-almarwah/" style="color: #94a3b8; text-decoration: none;">نقل عفش حي المروة</a></li>
                        <li class="mb-2"><a href="/service-areas/hayu-alzahra/" style="color: #94a3b8; text-decoration: none;">نقل عفش حي الزهراء</a></li>
                        <li class="mb-2"><a href="/service-areas/{slug}/" style="color: #ff7300; text-decoration: none; font-weight: 700;">نقل عفش {name}</a></li>
                    </ul>
                </div>

                <div class="col-lg-3 col-md-6">
                    <h5 class="footer-title mb-4" style="color: #fff; font-weight: 800;">تواصل معنا</h5>
                    <div class="mb-2"><i class="fa fa-phone text-accent me-2"></i> <a href="tel:0592425757" style="color: #94a3b8; text-decoration: none;">0592425757</a></div>
                    <div class="mb-2"><i class="fab fa-whatsapp text-success me-2"></i> <a href="https://wa.me/966592425757" target="_blank" style="color: #94a3b8; text-decoration: none;">واتساب مباشر</a></div>
                    <div class="mb-2"><i class="fa fa-envelope text-primary me-2"></i> <a href="mailto:info@homo-ve.com" style="color: #94a3b8; text-decoration: none;">info@homo-ve.com</a></div>
                    <div class="mb-2"><i class="fa fa-location-dot text-danger me-2"></i> <span style="color: #94a3b8;">جدة - {name}</span></div>
                </div>
            </div>

            <div class="footer-bottom text-center mt-4 pt-3 border-top border-secondary border-opacity-25">
                <p class="mb-0 text-secondary">
                    © <span id="year"></span> جميع الحقوق محفوظة | شركة هوم موڤ لنقل العفش بجدة
                </p>
            </div>
        </div>
    </footer>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js" defer></script>
    <script>
        document.getElementById('year').textContent = new Date().getFullYear();
    </script>
</body>

</html>"""
    return html

def count_words(html_str):
    clean = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', html_str, flags=re.DOTALL)
    clean = re.sub(r'<[^>]+>', ' ', clean)
    words = [w for w in clean.split() if w.strip()]
    return len(words)

for page in pages_data:
    out_dir = os.path.join("service-areas", page["slug"])
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, "index.html")
    html_content = generate_page_html(page)
    w_count = count_words(html_content)
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Generated {page['slug']}/index.html -> Pure Prose Word Count: {w_count}")
