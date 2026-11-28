# -*- coding: utf-8 -*-
import os, re

# Enrich kitchen
p_kitchen = 'blog/kitchen-moving-marble-cutting-jeddah/index.html'
content_k = open(p_kitchen, 'r', encoding='utf-8').read()
extra_k = '''
            <div style="background:#fff; border-right:4px solid #f59e0b; padding:20px; border-radius:8px; margin:25px 0; box-shadow:0 2px 8px rgba(0,0,0,0.05);">
                <h3 style="color:#1e3a8a; margin-top:0;">إرشادات تفكيك الأجهزة المدمجة (Built-in) وأحواض الجرانيت والستانلس</h3>
                <p>تتطلب المطابخ الحديثة في فلل وشقق جدة عناية استثنائية بالأجهزة المدمجة المسماة بـ (Built-in Appliances) مثل أفران الغاز والكهرباء وغسالات الصحون والميكروويف المدمج. يقدم نجارونا وفنيو السباكة لدينا خطوات تأمينية متقدمة تشمل:</p>
                <ul style="line-height:1.9; color:#475569;">
                    <li><strong>فصل الأمان المزدوج:</strong> عزل خطوط الغاز بمحابس أمان نحاسية وفصل التيار الكهربائي مع تفريغ المياه المتبقية في مواسير تصريف غسالة الصحون لمنع الروائح أو التسريب.</li>
                    <li><strong>فك حوض المطبخ وشفاط الدخان:</strong> إزالة السليكون الحراري بدقة بواسطة مذيبات خاصة دون خدش الرخام أو هيكل المطبخ، وتغليف الشفاط بفوم ممتص للصدمات.</li>
                    <li><strong>ترقيم الكوابل والمفصلات الهيدروليكية:</strong> استخدام شريط ترقيم لاصق وتوثيق أماكن المفصلات لسرعة تركيبها ومطابقتها التامة في المنزل الجديد.</li>
                </ul>
            </div>
'''
if 'إرشادات تفكيك الأجهزة المدمجة' not in content_k:
    content_k = content_k.replace('<h3>الأسئلة الشائعة حول نقل وقص وتعديل المطابخ بجدة</h3>', extra_k + '\n            <h3>الأسئلة الشائعة حول نقل وقص وتعديل المطابخ بجدة</h3>')
    open(p_kitchen, 'w', encoding='utf-8').write(content_k)

# Enrich filipino
p_filipino = 'blog/filipino-furniture-moving-labor-jeddah/index.html'
content_f = open(p_filipino, 'r', encoding='utf-8').read()
extra_f = '''
            <div style="background:#fff; border-right:4px solid #10b981; padding:20px; border-radius:8px; margin:25px 0; box-shadow:0 2px 8px rgba(0,0,0,0.05);">
                <h3 style="color:#1e3a8a; margin-top:0;">بروتوكول السلامة المهنية ومعدات الرفع الميكانيكية للعمالة</h3>
                <p>تعتمد كفاءة العمالة الفلبينية والآسيوية لدينا في جدة على الالتزام الصارم بمعايير الأوشا العالمية للسلامة المهنية ومناولة الأوزان الثقيلة بأمان، حيث يتم تزويد أفراد الطاقم بما يلي:</p>
                <ul style="line-height:1.9; color:#475569;">
                    <li><strong>أحزمة الرفع الكتفية المزدوجة (Forearm and Shoulder Forklift Straps):</strong> تتيح رفع الخزائن الثلاجات والأرائك الضخمة وتوزيع الوزن هندسياً لحماية العمود الفقري وتفادي اصطدام الأثاث بالجدران أو حواف الأبواب.</li>
                    <li><strong>أحذية الأمان المقواة وقفازات القبضة غير القابلة للانزلاق (Nitrile Grip Gloves):</strong> لضمان ثبات الخطوات أثناء النزول عبر السلالم الضيقة أو عند تحميل شاحنات الدينا في أوقات الرطوبة بجدة.</li>
                    <li><strong>عربات الترولي الهيدروليكية ذات العجلات المطاطية الصامتة:</strong> لنقل الكراتين والأجهزة عبر ممرات المجمعات السكنية والأبراج دون إصدار أي ضجيج يزعج الجيران.</li>
                </ul>
            </div>
'''
if 'بروتوكول السلامة المهنية' not in content_f:
    content_f = content_f.replace('<h3>الأسئلة الشائعة حول نقل العفش بالعمالة الفلبينية بجدة</h3>', extra_f + '\n            <h3>الأسئلة الشائعة حول نقل العفش بالعمالة الفلبينية بجدة</h3>')
    open(p_filipino, 'w', encoding='utf-8').write(content_f)

# Enrich AC
p_ac = 'blog/split-ac-moving-freon-guide-jeddah/index.html'
content_a = open(p_ac, 'r', encoding='utf-8').read()
extra_a = '''
            <div style="background:#fff; border-right:4px solid #0284c7; padding:20px; border-radius:8px; margin:25px 0; box-shadow:0 2px 8px rgba(0,0,0,0.05);">
                <h3 style="color:#1e3a8a; margin-top:0;">مقارنة فنية: متطلبات نقل مكيفات السبلت مقابل مكيفات الكاسيت والدولابي</h3>
                <p>تختلف مكيفات الهواء في منازل جدة بحسب التصميم والمساحة، ويوضح الجدول التالي متطلبات النقل الفني المتخصص لكل نوع لضمان كفاءة التبريد:</p>
                <div style="overflow-x:auto;">
                    <table style="width:100%; border-collapse:collapse; margin:15px 0; text-align:right;">
                        <thead>
                            <tr style="background:#0284c7; color:#fff;">
                                <th style="padding:12px; border:1px solid #cbd5e1;">نوع المكيف</th>
                                <th style="padding:12px; border:1px solid #cbd5e1;">طريقة سحب الفريون</th>
                                <th style="padding:12px; border:1px solid #cbd5e1;">طول مواسير النحاس الموصى به</th>
                                <th style="padding:12px; border:1px solid #cbd5e1;">فترة التهدئة قبل التشغيل</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td style="padding:10px; border:1px solid #cbd5e1;"><strong>سبلت جداري (18 - 30 ألف وحدة)</strong></td>
                                <td style="padding:10px; border:1px solid #cbd5e1;">Pump Down بالكمبروسر</td>
                                <td style="padding:10px; border:1px solid #cbd5e1;">من 3 إلى 5 أمتار أمريكي</td>
                                <td style="padding:10px; border:1px solid #cbd5e1;">ساعتان على الأقل</td>
                            </tr>
                            <tr style="background:#f8fafc;">
                                <td style="padding:10px; border:1px solid #cbd5e1;"><strong>دولابي / عمودي للمجالس</strong></td>
                                <td style="padding:10px; border:1px solid #cbd5e1;">Pump Down ثلاثي المراحل</td>
                                <td style="padding:10px; border:1px solid #cbd5e1;">من 4 إلى 8 أمتار أصلي</td>
                                <td style="padding:10px; border:1px solid #cbd5e1;">3 إلى 4 ساعات</td>
                            </tr>
                            <tr>
                                <td style="padding:10px; border:1px solid #cbd5e1;"><strong>كاسيت سقفي للفلل والمكاتب</strong></td>
                                <td style="padding:10px; border:1px solid #cbd5e1;">محطة استرجاع وفحص درين الصرف</td>
                                <td style="padding:10px; border:1px solid #cbd5e1;">حسب مخطط الدكت والجبس</td>
                                <td style="padding:10px; border:1px solid #cbd5e1;">4 ساعات مع فحص العزل</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>
'''
if 'مقارنة فنية: متطلبات نقل مكيفات السبلت' not in content_a:
    content_a = content_a.replace('<h3>الأسئلة الأكثر تكراراً حول فك ونقل مكيفات السبلت بجدة</h3>', extra_a + '\n            <h3>الأسئلة الأكثر تكراراً حول فك ونقل مكيفات السبلت بجدة</h3>')
    open(p_ac, 'w', encoding='utf-8').write(content_a)

print("Enrichment completed successfully!")
