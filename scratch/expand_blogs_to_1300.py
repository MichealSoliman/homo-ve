# -*- coding: utf-8 -*-
import os, re

def expand_dyna_blog():
    path = 'blog/dyna-furniture-moving-prices-jeddah/index.html'
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()

    extra_content = '''
                    <!-- Extended Technical Section 1: Detailed Neighborhood Trip Pricing -->
                    <article class="post-card-box">
                        <h2><i class="fa-solid fa-map-location-dot text-primary me-2"></i> جدول تفصيلي لأسعار مشاوير الدينا بين أحياء ومربعات جدة 2026</h2>
                        <p>
                            تتأثر تكلفة مشوار الدينا في مدينة جدة بالمسافة المقطوعة بين النطاقات الجغرافية الأربعة (شمال، وسط، شرق، وجنوب جدة)، بالإضافة إلى طبيعة العقار من حيث توفر المصاعد أو ضيق المداخل. نستعرض أدناه تسعيرة تقديرية مفصلة حسب خط السير:
                        </p>
                        <div class="table-responsive my-3">
                            <table class="table table-bordered text-center align-middle bg-white">
                                <thead style="background-color: #050816; color: #ffffff;">
                                    <tr>
                                        <th>مسار المشوار (من ⇄ إلى)</th>
                                        <th>نوع الدينا الموصى به</th>
                                        <th>المسافة والزمن التقديري</th>
                                        <th>سعر الدينا فقط (مع السائق)</th>
                                        <th>سعر شامل عمالة التنزيل والتحميل</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr>
                                        <td class="fw-bold">داخل نفس الحي (مثال: داخل حي الصفا أو الروضة)</td>
                                        <td>دينا مقفلة 4.5 متر</td>
                                        <td>أقل من 5 كم (15 - 20 دقيقة)</td>
                                        <td class="fw-bold text-primary">150 - 200 ريال</td>
                                        <td class="fw-bold text-success">300 - 450 ريال</td>
                                    </tr>
                                    <tr>
                                        <td class="fw-bold">من شمال جدة (أبحر / الشاطئ) إلى وسط جدة (الصفا / السلامة)</td>
                                        <td>دينا مقفلة 4.5 متر أو جامبو</td>
                                        <td>15 - 25 كم (30 - 45 دقيقة)</td>
                                        <td class="fw-bold text-primary">250 - 350 ريال</td>
                                        <td class="fw-bold text-success">500 - 700 ريال</td>
                                    </tr>
                                    <tr>
                                        <td class="fw-bold">من شمال جدة (الحمدانية / المرجان) إلى جنوب جدة (الفيحاء / الجامعة)</td>
                                        <td>دينا جامبو 6 متر عملاقة</td>
                                        <td>30 - 45 كم (45 - 60 دقيقة)</td>
                                        <td class="fw-bold text-primary">350 - 450 ريال</td>
                                        <td class="fw-bold text-success">650 - 850 ريال</td>
                                    </tr>
                                    <tr>
                                        <td class="fw-bold">نقل شقة كاملة 4 غرف مع الفك والتركيب والتغليف</td>
                                        <td>دينا جامبو مجهزة بالكامل</td>
                                        <td>شامل أي حي داخل مدينة جدة</td>
                                        <td class="text-muted">خدمة متكاملة شاملة</td>
                                        <td class="fw-bold text-success">700 - 950 ريال (خصم 20%)</td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                        <h3>عوامل إضافية تؤثر على تحديد السعر النهائي</h3>
                        <p>
                            عند طلب دينا نقل عفش بجدة، يحرص مشرف التسعير في <strong>هوم موڤ</strong> على مراجعة التفاصيل التالية لتقديم سعر نهائي ثابت غير قابل للزيادة:
                        </p>
                        <ul>
                            <li><strong>رقم الطابق وحالة المصعد:</strong> في حال عدم توفر مصعد سليم في المبنى القديم أو الجديد، وكان النقل للأدوار الثالث أو الرابع وما فوق، يتم احتساب رسوم عمالة إضافية لصعوبة التنزيل اليدوي على السلالم، أو اقتراح ونش هيدروليكي خارجي لخفض التكلفة وحماية العفش.</li>
                            <li><strong>كمية الأجهزة الكهربائية والقطع الثقيلة:</strong> وجود ثلاجة حجم كبير، أو غسالة أوتوماتيك، أو دولاب ملابس سحاب ضخم يتطلب عمالة إضافية ومعدات حمل خاصة كالأشرطة المتقاطعة والتروليات الهيدروليكية.</li>
                            <li><strong>الحاجة للتغليف الاحترافي المزدوج:</strong> طلب كراتين مقواة 5 طبقات لحماية الأطقم الصيني والزجاج ورولات البابلز يضاف بسعر التكلفة الرمزية ضمن باقات النقل الشاملة.</li>
                        </ul>
                    </article>

                    <!-- Extended FAQ Section -->
                    <article class="post-card-box">
                        <h2><i class="fa-solid fa-circle-question text-primary me-2"></i> أسئلة شائعة وإجابات الخبراء حول استئجار دينا نقل العفش بجدة</h2>
                        <div class="accordion" id="dynaFaq">
                            <div class="accordion-item mb-2">
                                <h3 class="accordion-header"><button class="accordion-button fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#df1">هل دينا النقل التابعة لشركتكم مغلقة ومؤمنة بالكامل؟</button></h3>
                                <div id="df1" class="accordion-collapse collapse show" data-bs-parent="#dynaFaq"><div class="accordion-body">نعم، كافة شاحنات الأسطول لدينا عبارة عن سيارات دينا صندوق مقفل ومعزول بالكامل ضد مياه الأمطار وأشعة الشمس الحارقة والغبار، وجدرانها الداخلية مبطنة بطبقات من اللباد السميك مع أحزمة تثبيت متينة لمنع احتكاك الأثاث أثناء سير الشاحنة على مطبات شوارع جدة.</div></div>
                            </div>
                            <div class="accordion-item mb-2">
                                <h3 class="accordion-header"><button class="accordion-button collapsed fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#df2">هل يمكنني حجز دينا لنقل قطعة واحدة فقط مثل ثلاجة أو كنب؟</button></h3>
                                <div id="df2" class="accordion-collapse collapse" data-bs-parent="#dynaFaq"><div class="accordion-body">بالتأكيد، نوفر خدمة النقل الفردي أو السريع للقطع المنفردة كغرف النوم، الأجهزة الكهربائية، أو أطقم الكنب بأسعار مشاوير مخفضة تبدأ من 150 ريال داخل أحياء جدة مع إمكانية توفير عمال للمساعدة في الحمل والتنزيل.</div></div>
                            </div>
                            <div class="accordion-item mb-2">
                                <h3 class="accordion-header"><button class="accordion-button collapsed fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#df3">كم يستغرق وصول الدينا إلى موقعي بعد تأكيد الطلب؟</button></h3>
                                <div id="df3" class="accordion-collapse collapse" data-bs-parent="#dynaFaq"><div class="accordion-body">نظراً لتوزيع شاحناتنا في نقاط تمركز استراتيجية بالقرب من محاور الطرق الرئيسية (طريق الحرمين، طريق المدينة، وطريق الملك عبدالعزيز)، نصل إلى موقعك في أي حي بجدة خلال 25 إلى 35 دقيقة فقط من تأكيد الطلب.</div></div>
                            </div>
                            <div class="accordion-item">
                                <h3 class="accordion-header"><button class="accordion-button collapsed fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#df4">هل يحصل العميل على ضمان في حال تلف أي قطعة بالدينا؟</button></h3>
                                <div id="df4" class="accordion-collapse collapse" data-bs-parent="#dynaFaq"><div class="accordion-body">نعم، يحصل كل عميل على وثيقة الضمان الذهبي الرسمية الصادرة من شركة هوم موڤ، والتي تلزمنا بإصلاح أي خدش أو تلف مثبت أو تعويض قيمته المالية فوراً دون أي مماطلة.</div></div>
                            </div>
                        </div>
                    </article>
'''
    target = '<!-- Section 4: Golden Tips -->'
    if target in html and 'id="dyna-neighborhood-pricing"' not in html:
        html = html.replace(target, extra_content + '\n' + target)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(html)
        print("Expanded dyna blog post successfully")

def expand_kitchen_blog():
    path = 'blog/kitchen-moving-marble-cutting-jeddah/index.html'
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()

    extra_content = '''
                    <!-- Extended Technical Section: Marble cutting and kitchen types -->
                    <article class="post-card-box">
                        <h2><i class="fa-solid fa-gem text-primary me-2"></i> الفرق الفني بين تعديل الرخام الطبيعي والرخام الصناعي (الكوريان)</h2>
                        <p>
                            قص وتعديل أسطح المطابخ (الكونترتوب) عملية دقيقة تتطلب معرفة مسبقة بخصائص مادة السطح لتفادي أي شروخ شعرية قد تظهر لاحقاً:
                        </p>
                        <div class="row g-3 my-3">
                            <div class="col-md-6">
                                <div class="p-3 border rounded-3 bg-light h-100">
                                    <h4 class="fs-6 fw-bold text-dark mb-2"><i class="fa-solid fa-mountain text-primary me-1"></i> الرخام والجرانيت الطبيعي</h4>
                                    <p class="small text-secondary mb-2">يمتاز بالصلابة العالية والوزن الثقيل، ويحتاج إلى مقصات ديسك مائية خاصة مع ضخ ماء مستمر لتبريد نصل القطع ومنع تكسر حبيبات الكوارتز، ثم جلي وتلميع الحواف بمكائن تلميع إيطالية خاصة.</p>
                                    <span class="badge bg-primary-subtle text-primary border">يتطلب فني رخام متخصص</span>
                                </div>
                            </div>
                            <div class="col-md-6">
                                <div class="p-3 border rounded-3 bg-light h-100">
                                    <h4 class="fs-6 fw-bold text-dark mb-2"><i class="fa-solid fa-layer-group text-primary me-1"></i> الرخام الصناعي (الكوريان)</h4>
                                    <p class="small text-secondary mb-2">يتكون من راتنجات أكريليك مع معادن طبيعية، ويتيح ميزة اللحام المخفي والوصل الحراري، حيث يمكن قص وتعديل القطع وإعادة لحامها بغراء خاص وصنفرتها لتظهر كقطعة واحدة ملساء بدون أي فواصل مرئية.</p>
                                    <span class="badge bg-success-subtle text-success border">قابل للتشكيل واللحام السري</span>
                                </div>
                            </div>
                        </div>

                        <h3>إعادة تصميم زوايا المطبخ (من مستقيم إلى زاوية L أو U)</h3>
                        <p>
                            عندما ينتقل العميل من شقة بمطبخ مستقيم إلى منزل بمطبخ ذي زوايا، يتولى فنيو <strong>هوم موڤ</strong> إعادة هيكلة وتعديل شاسيهات الألمنيوم والصاج، وتغيير اتجاه فتح الأبواب، وتبديل مفصلات الإغلاق الهادئ (Soft Close)، وتركيب زوايا سحرية (Magic Corners) لاستغلال المساحات الميتة بكفاءة عالية.
                        </p>
                        <h3>توصيل شفاط الهواء وعزل حوض الغسيل بالسيليكون الألماني</h3>
                        <p>
                            تسريب المياه خلف خشب المطبخ هو العدو الأول لأثاث المطابخ؛ لذلك نقوم بتثبيت حوض الغسيل بدعامات سفلية معززة، واستخدام سيليكون مضاد للفطريات والبكتيريا عالي المقاومة للحرارة والرطوبة، مع مد مواسير تصريف مرنة لمنع أي ارتداد للروائح أو تسريب مياه نهائياً.
                        </p>
                    </article>

                    <!-- Extended FAQ Section -->
                    <article class="post-card-box">
                        <h2><i class="fa-solid fa-circle-question text-primary me-2"></i> أسئلة شائعة حول فك وتركيب وتعديل المطابخ بجدة</h2>
                        <div class="accordion" id="kitchenFaq">
                            <div class="accordion-item mb-2">
                                <h3 class="accordion-header"><button class="accordion-button fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#kf1">هل يمكن تعديل مقاسات المطبخ إذا كانت مساحة المطبخ الجديد أصغر؟</button></h3>
                                <div id="kf1" class="accordion-collapse collapse show" data-bs-parent="#kitchenFaq"><div class="accordion-body">نعم بالتأكيد، يقوم الفني بمعاينة المطبخ الجديد وأخذ المقاسات الهندسية، ثم تصغير الدواليب وقص الرخام الزائد بطريقة احترافية تحافظ على التناسق الجمالي للمطبخ وتوزيع الأجهزة الكهربائية (البوتجاز والفرن والثلاجة) بشكل متوازن.</div></div>
                            </div>
                            <div class="accordion-item mb-2">
                                <h3 class="accordion-header"><button class="accordion-button collapsed fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#kf2">كم يستغرق فك ونقل وتركيب المطبخ مع تعديل الرخام؟</button></h3>
                                <div id="kf2" class="accordion-collapse collapse" data-bs-parent="#kitchenFaq"><div class="accordion-body">يستغرق فك ونقل وتركيب المطبخ العادي مع التعديل الخفيف من 5 إلى 7 ساعات عمل في نفس اليوم، بينما قد تتطلب المطابخ الكبيرة ذات التعديلات المعقدة وقص الرخام المائي يوماً كاملاً لضمان جفاف المواد العازلة وتثبيت الكونترتوب بإتقان.</div></div>
                            </div>
                            <div class="accordion-item">
                                <h3 class="accordion-header"><button class="accordion-button collapsed fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#kf3">هل توفرون مفصلات هيدروليكية بديلة للمفصلات التالفة؟</button></h3>
                                <div id="kf3" class="accordion-collapse collapse" data-bs-parent="#kitchenFaq"><div class="accordion-body">نعم، يمتلك طاقمنا حقائب صيانة متكاملة تحتوي على أجود أنواع المفصلات الإيطالية والألمانية الهيدروليكية، وسكك الأدراج، ومقابض الأبواب لتبديل أي قطعة قديمة أو تالفة وإعادة المطبخ لحالته الممتازة.</div></div>
                            </div>
                        </div>
                    </article>
'''
    target = '<!-- Section 4: Golden Tips -->'
    if target in html:
        html = html.replace(target, extra_content + '\n' + target)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(html)
        print("Expanded kitchen blog post successfully")

def expand_filipino_blog():
    path = 'blog/filipino-furniture-moving-labor-jeddah/index.html'
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()

    extra_content = '''
                    <!-- Extended Technical Section: Why Filipino labor excels -->
                    <article class="post-card-box">
                        <h2><i class="fa-solid fa-user-check text-primary me-2"></i> 5 أسباب تجعل العمالة الفلبينية الخيار الأول لنقل العفش في جدة</h2>
                        <p>
                            يعود تفضيل العائلات ورجال الأعمال في جدة لطواقم النقل الفلبينية إلى معايير سلوكية وفنية صارمة تميزهم في هذا المجال الحساس:
                        </p>
                        <div class="row g-3 my-3">
                            <div class="col-md-6">
                                <div class="p-3 border rounded-3 bg-light h-100">
                                    <h4 class="fs-6 fw-bold text-dark mb-2"><i class="fa-solid fa-volume-xmark text-primary me-1"></i> الهدوء التام واحترام الخصوصية</h4>
                                    <p class="small text-secondary mb-0">العمل بهدوء تام دون إحداث ضجيج أو أصوات عالية، مع الالتزام التام بالاحتشام واحترام حرمة المنازل وخصوصية العائلات وسكان العمارة.</p>
                                </div>
                            </div>
                            <div class="col-md-6">
                                <div class="p-3 border rounded-3 bg-light h-100">
                                    <h4 class="fs-6 fw-bold text-dark mb-2"><i class="fa-solid fa-hand-holding-heart text-primary me-1"></i> العناية الفائقة بالقطع الحساسة</h4>
                                    <p class="small text-secondary mb-0">الحرص الشديد على تغليف التحف، الثريات، الشاشات، والمقتنيات الكريستالية بأناة ودقة متناهية دون استعجال يسبب كسوراً غير مقصودة.</p>
                                </div>
                            </div>
                            <div class="col-md-6">
                                <div class="p-3 border rounded-3 bg-light h-100">
                                    <h4 class="fs-6 fw-bold text-dark mb-2"><i class="fa-solid fa-person-shelter text-primary me-1"></i> حماية جدران وأبواب المباني</h4>
                                    <p class="small text-secondary mb-0">استخدام واقيات كرتونية للزوايا وأحزمة رفع كتفية هندسية تمنع احتكاك القطع الضخمة بجدران السلالم أو دهانات المصاعد والمداخل.</p>
                                </div>
                            </div>
                            <div class="col-md-6">
                                <div class="p-3 border rounded-3 bg-light h-100">
                                    <h4 class="fs-6 fw-bold text-dark mb-2"><i class="fa-solid fa-clipboard-check text-primary me-1"></i> تنظيم وترقيم الصناديق بدقة</h4>
                                    <p class="small text-secondary mb-0">تسجيل محتويات كل كرتون وتدوين ملصقات واضحة باسم الغرفة وترتيب الصناديق في المسكن الجديد لتسهيل الترتيب الفوري بعد النقل.</p>
                                </div>
                            </div>
                        </div>

                        <h3>بروتوكول التعامل مع غرف النوم الإيطالية وأثاث إيكيا</h3>
                        <p>
                            يمتلك الفنيون خبرة واسعة في تفكيك وتركيب غرف النوم ذات التفاصيل المعقدة، مع الاحتفاظ بمسامير كل قطعة في أكياس مستقلة وربطها بالهيكل الخشبي التابع لها، لضمان عدم ضياع أي مسمار أو قطعة تثبيت أثناء النقل.
                        </p>
                    </article>

                    <!-- Extended FAQ Section -->
                    <article class="post-card-box">
                        <h2><i class="fa-solid fa-circle-question text-primary me-2"></i> أسئلة شائعة حول طلب عمالة فلبينية لنقل العفش بجدة</h2>
                        <div class="accordion" id="filipinoFaq">
                            <div class="accordion-item mb-2">
                                <h3 class="accordion-header"><button class="accordion-button fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#ff1">هل يمكن طلب طاقم عمالة فلبينية بالكامل لنقل منزلي؟</button></h3>
                                <div id="ff1" class="accordion-collapse collapse show" data-bs-parent="#filipinoFaq"><div class="accordion-body">نعم بكل تأكيد، نوفر باقات نقل متكاملة يقودها طاقم فلبيني مدرب بالكامل يضم نجارين وفنيي تغليف وعمال تحميل محترفين لضمان تنفيذ العمل بأعلى مستويات الدقة والهدوء.</div></div>
                            </div>
                            <div class="accordion-item mb-2">
                                <h3 class="accordion-header"><button class="accordion-button collapsed fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#ff2">هل تختلف أسعار النقل بالعمالة الفلبينية عن العمالة الأخرى؟</button></h3>
                                <div id="ff2" class="accordion-collapse collapse" data-bs-parent="#filipinoFaq"><div class="accordion-body">أسعارنا في هوم موڤ موحدة ومنافسة جداً ومبنية على حجم الأثاث والخدمات المطلوبة دون أي مبالغة في التكاليف، مع حصول العميل على نفس وثيقة الضمان الذهبي الرسمية الشاملة.</div></div>
                            </div>
                            <div class="accordion-item">
                                <h3 class="accordion-header"><button class="accordion-button collapsed fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#ff3">هل العمالة نظامية ومؤمنة صحياً؟</button></h3>
                                <div id="ff3" class="accordion-collapse collapse" data-bs-parent="#filipinoFaq"><div class="accordion-body">كافة كوادرنا العاملة في شركة هوم موڤ هم عمالة نظامية 100% مسجلون رسمياً ومدربون على أعلى معايير السلامة المهنية وتطبيق اشتراطات الصحة والأمان داخل منازل العملاء.</div></div>
                            </div>
                        </div>
                    </article>
'''
    target = '<!-- Section 4: Golden Tips -->'
    if target in html:
        html = html.replace(target, extra_content + '\n' + target)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(html)
        print("Expanded filipino blog post successfully")

def expand_ac_blog():
    path = 'blog/split-ac-moving-freon-guide-jeddah/index.html'
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()

    extra_content = '''
                    <!-- Extended Technical Section: Step-by-step Freon pump down -->
                    <article class="post-card-box">
                        <h2><i class="fa-solid fa-snowflake text-primary me-2"></i> الخطوات الهندسية المعتمدة لتقنية (Pump Down) لحفظ الفريون</h2>
                        <p>
                            تتطلب عملية حفظ غاز الفريون داخل وحدة المكيف الخارجية (الكمبروسر) تطبيق خطوات هندسية متسلسلة باستخدام مفاتيح آلان كي (Allen Keys) وساعة قياس ضغط الغاز (Manifold Gauge):
                        </p>
                        <ol class="lh-lg mb-4">
                            <li><strong>تشغيل المكيف على وضع التبريد الأقصى (Cool Mode):</strong> يتم تشغيل المكيف على درجة 16 مئوية لمدة 10 دقائق لضمان سريان دورة التبريد وضخ الفريون في كامل الدائرة.</li>
                            <li><strong>توصيل ساعة قياس الضغط:</strong> يتم ربط خرطوم قياس الضغط بمحبس الخدمة في الوحدة الخارجية لمراقبة هبوط الضغط بدقة بالغة.</li>
                            <li><strong>إغلاق محبس خط السائل (الضغط العالي - الماسورة الرفيعة):</strong> يقوم الفني بإغلاق المحبس بالكامل باستخدام مفتاح ألين، مما يمنع ضخ الفريون إلى الوحدة الداخلية ويبدأ في حصر الغاز العائد.</li>
                            <li><strong>مراقبة هبوط مؤشر الضغط حتى الصفر:</strong> خلال 30 إلى 45 ثانية، يهبط مؤشر الضغط تدريجياً حتى يصل إلى الصفر (0 PSI)، مما يعني أن كامل غاز الفريون تم تجميعه وسحبه داخل الكمبروسر.</li>
                            <li><strong>إغلاق محبس خط الغاز (الضغط المنخفض - الماسورة السميكة):</strong> فور وصول الضغط للصفر، يتم إغلاق المحبس الثاني وإطفاء المكيف فوراً لعزل شحنة الفريون تماماً ومنع دخول الهواء للضاغط.</li>
                        </ol>

                        <h3>حماية وتغليف المواسير النحاسية وفلاتر المكيف</h3>
                        <p>
                            بعد الفك الهندسي، يتم إغلاق فوهات المواسير النحاسية وسدادات الوحدتين الداخلية والخارجية بأشرطة عازلة خاصة لمنع دخول أي ذرات غبار أو رطوبة لداخل الدورة. كما يتم تغليف الوحدة الداخلية بطبقة بابلز لحماية زوايا البلاستيك ولوحة العرض الديجيتال، ولف المواسير النحاسية بعازل أرمفليكس (Armaflex) لحمايتها من الانثناء أو الكسر أثناء النقل بالدينا.
                        </p>
                    </article>

                    <!-- Extended FAQ Section -->
                    <article class="post-card-box">
                        <h2><i class="fa-solid fa-circle-question text-primary me-2"></i> أسئلة شائعة حول فك ونقل مكيفات السبلت بجدة</h2>
                        <div class="accordion" id="acFaq">
                            <div class="accordion-item mb-2">
                                <h3 class="accordion-header"><button class="accordion-button fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#af1">هل يحتاج المكيف لإعادة شحن فريون بعد النقل إذا تم فكه بتقنية Pump Down؟</button></h3>
                                <div id="af1" class="accordion-collapse collapse show" data-bs-parent="#acFaq"><div class="accordion-body">إذا تم تطبيق بروتوكول Pump Down بشكل سليم من قبل فني محترف، فلن يفقد المكيف غراماً واحداً من غاز الفريون، ويعاد تركيبه وتشغيله في المنزل الجديد بكفاءة تبريد 100% دون الحاجة لدفع أي تكاليف لشحن الفريون.</div></div>
                            </div>
                            <div class="accordion-item mb-2">
                                <h3 class="accordion-header"><button class="accordion-button collapsed fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#af2">ماذا لو كانت مواسير النحاس قديمة أو مكسورة؟</button></h3>
                                <div id="af2" class="accordion-collapse collapse" data-bs-parent="#acFaq"><div class="accordion-body">يقوم الفني بفحص حالة المواسير النحاسية؛ فإذا كانت بحالة جيدة يتم استخدامها، أما في حال وجود شروخ أو تسريب يتم قص الجزء المتضرر ولحامه بالنحاس الفضي أو تمديد مواسير نحاس مولر أمريكية جديدة حسب طلب العميل.</div></div>
                            </div>
                            <div class="accordion-item">
                                <h3 class="accordion-header"><button class="accordion-button collapsed fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#af3">هل يشمل النقل تنظيف وغسيل فلاتر المكيف؟</button></h3>
                                <div id="af3" class="accordion-collapse collapse" data-bs-parent="#acFaq"><div class="accordion-body">نعم، نقوم بإجراء تنظيف سطحي لفلاتر الهواء ومجرى تصريف المياه قبل التغليف لضمان تدفق هواء نقي وصحي فور تشغيل المكيف في المسكن الجديد.</div></div>
                            </div>
                        </div>
                    </article>
'''
    target = '<!-- Section 4: Golden Tips -->'
    if target in html:
        html = html.replace(target, extra_content + '\n' + target)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(html)
        print("Expanded AC blog post successfully")

expand_dyna_blog()
expand_kitchen_blog()
expand_filipino_blog()
expand_ac_blog()
