"""One-off (applied 2026-12-26): drop the repeated 18-district block, retire the office-labour page, add prices sections, blog cards, hub cards."""
import glob,re,sys
sys.path.insert(0,'scratch/seo2026')
R=lambda f:open(f,encoding='utf-8',newline='').read()
def W(f,x): open(f,'w',encoding='utf-8',newline='').write(x)
def element(x,i):
    d=0
    for m in re.finditer(r'<div\b|</div>',x[i:]):
        d+=1 if m[0]=='<div' else -1
        if d==0: return i+m.end()
    raise ValueError
n=k=0
for f in glob.glob('**/index.html',recursive=True):
    x=o=R(f)
    m=re.search(r'(?:<!-- شبكة التغطية الجغرافية[^>]*-->\s*)?<div class="service-geo-coverage',x)
    if m:
        e=element(x,x.index('<div class="service-geo',m.start())); x=x[:m.start()]+x[e:]; n+=1
    if 'specialized-office-moving-labor' not in f:
        x=re.sub(r'(?:https://homo-ve\.com|\.\./\.\.|\.\.)?/services/specialized-office-moving-labor/',lambda m:m[0].replace('specialized-office-moving-labor','moving-office-furniture'),x)
    if x!=o: W(f,x);k+=1
print('coverage blocks removed',n,'files',k)

def sub(x,a,b):
    assert x.count(a)==1,(x.count(a),a[:80]); return x.replace(a,b)
# --- appliance: merge the two identical H2s
f='appliance-moving-in-jeddah/index.html'; x=R(f)
i=x.index('id="moving-services"'); j=x.index('خدمة نقل الأجهزة بجدة</h2>',i)
x=x[:j]+'أنواع خدمات نقل الأجهزة</h2>'+x[j+len('خدمة نقل الأجهزة بجدة</h2>'):]; W(f,x)
# --- prices article
f='blog/furniture-moving-prices-in-jeddah/index.html'; x=R(f); nl='\r\n' if '\r\n' in x else '\n'
P='<p class="section-text lh-lg mb-4 text-secondary">%s</p>'; H='<h3 class="fw-bold text-dark fs-5 mb-3">%s</h3>'
A=lambda u,t:f'<a href="{u}" class="text-primary fw-bold">{t}</a>'
def tbl(rows): return '<div class="table-responsive mb-4"><table class="table table-bordered bg-white align-middle"><thead><tr>'+''.join(f'<th scope="col">{c}</th>' for c in rows[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows[1:])+'</tbody></table></div>'
new=nl.join([
 H%'تكلفة نقل شقة غرفتين أو ثلاث غرف بجدة',
 P%'لا يوجد رقم واحد صادق لكل شقة، لكن يمكنك توقع حجم العمل الذي ستدفع مقابله. الجدول تقديري لعمارة فيها مصعد:',
 tbl([('السكن','العمال','السيارة','المدة','أكثر ما يرفع السعر'),('غرفة أو استوديو','2','صغيرة','2 – 4 ساعات','رحلة مستقلة لكمية قليلة'),('شقة غرفتين','3','متوسطة','4 – 6 ساعات','مطبخ غير معبأ'),('شقة ثلاث غرف','3 – 4','كبيرة','6 – 9 ساعات','دولاب سحاب، ودور مرتفع دون مصعد'),('فيلا','5 فأكثر','أكثر من رحلة','1 – 3 أيام','القطع الثقيلة والتغليف الكامل')]),
 P%('التفاصيل حسب عدد الغرف في '+A('/apartment-moving-jeddah/','نقل عفش الشقق بجدة')+'، وللبيوت الكبيرة راجع '+A('/services/moving-home-furniture/','نقل المنازل والفلل')+'.'),
 H%'سعر نقل غرفة نوم أو قطع محددة',
 P%('الغرفة الواحدة تكلف أكثر نسبياً من الغرفة نفسها ضمن بيت كامل، لأن السيارة والعمال يتحركون من أجلها وحدها. ما يحدد سعرها هو نوع الدولاب أولاً. راجع '+A('/bedroom-moving-in-jeddah/','تكلفة نقل غرفة النوم')+' و'+A('/services/furniture-disassembly-assembly/','سعر فك وتركيب الأثاث')+' و'+A('/ikea-furniture-assembly-jeddah/','أثاث ايكيا')+'.'),
 H%'ميزانيتك محدودة؟',
 P%('ابدأ بتقليل العمل المطلوب قبل المساومة على السعر. جمعنا الطرق العملية في مقال '+A('/blog/cheap-furniture-moving-jeddah/','نقل عفش رخيص بجدة')+'.'),''])
i=x.index('<!-- Prices by districts -->'); i=x.rindex('</div>',0,i); W(f,x[:i]+new+x[i:])
# --- blog cards
f='blog/index.html'; x=R(f)
def card(u,icon,bg,fg,badge,t,d,m): return f'''
                    <div class="col-md-6 col-lg-4" data-aos="fade-up">
                        <div class="blog-card">
                            <div class="blog-card-header">
                                <div class="blog-card-icon" style="background: {bg}; color: {fg};"><i class="fa-solid {icon}"></i></div>
                                <span class="blog-card-badge" style="background: {bg}; color: {fg};">{badge}</span>
                            </div>
                            <div class="blog-card-body">
                                <h3 class="blog-card-title"><a href="{u}" class="text-decoration-none text-dark">{t}</a></h3>
                                <p class="blog-card-desc">{d}</p>
                            </div>
                            <div class="blog-card-footer">
                                <a href="{u}" class="blog-card-link"><span>قراءة المقال</span> <i class="fa-solid fa-arrow-left"></i></a>
                                <span class="blog-card-time"><i class="fa-regular fa-clock"></i> {m} دقائق قراءة</span>
                            </div>
                        </div>
                    </div>'''
cards=(card('/blog/cheap-furniture-moving-jeddah/','fa-piggy-bank','#dcfce7','#166534','توفير','نقل عفش رخيص بجدة: كيف توفر دون أن تخسر عفشك؟','تسع طرق تخفض السعر فعلاً، وبنود تكشف العرض الناقص قبل الاتفاق.',3)
 +card('/blog/furniture-moving-contract-guarantee-jeddah/','fa-file-signature','#e0f2fe','#075985','حقوق العميل','نقل عفش مضمون بجدة: ماذا يجب أن يُكتب في الاتفاق؟','بنود العقد، ورسالة تأكيد جاهزة للنسخ، وما تفعله إذا وجدت كسراً.',3)
 +card('/blog/how-to-pack-glass-mirrors-screens/','fa-wine-glass','#fef3c7','#92400e','تغليف','تغليف الأثاث الزجاجي والمرايا والشاشات قبل النقل','المواد والبدائل المنزلية وخطوات التغليف وأخطاء تكسر القطع.',3)).replace('\n','\r\n' if '\r\n' in x else '\n')
i=x.index('<!-- Article 11: Split AC Moving -->'); i=x.index('<div class="col-md-6',i); e=element(x,i); W(f,x[:e]+cards+x[e:])
# --- hub
f='service-areas/index.html'; x=R(f)
t=[('hayu-ghulail','غليل','سيارات تناسب الشوارع الضيقة'),('hayu-umm-alsalam','أم السلم','بيوت مستقلة وأحواش وفلل'),('hayu-alandalus','الأندلس','فلل ومكاتب وأثاث ثقيل'),('hayu-aljamiah','الجامعة','غرف طلاب وشقق صغيرة'),('hayu-alkhumrah','الخمرة','سكن ومحتويات مستودعات'),('hayu-albalad','البلد','أزقة ومحلات وعمائر قديمة')]
h='<h3 class="h4 fw-bold text-center mt-5 mb-4">أحياء أخرى نخدمها</h3><div class="row g-3">'+''.join(f'<div class="col-lg-4 col-md-6"><a href="/service-areas/{s}/" class="d-block h-100 p-4 rounded-4 border bg-white text-decoration-none shadow-sm"><strong class="d-block fs-5 text-dark">نقل عفش حي {n}</strong><span class="small text-secondary">{d}</span></a></div>' for s,n,d in t)+'</div>'
i=x.index('id="regions"'); i=x.index('<div class="row g-3">',i); e=element(x,i); W(f,x[:e]+h+x[e:])
# --- home + services links
f='index.html'; x=R(f)
x=sub(x,'<p class="section-text mb-4" style="max-width: 100%;">إذا كانت القطع لا تمر',f'<p class="section-text mb-4" style="max-width: 100%;">اعرف عدد العمال والمدة المناسبة لبيتك في {A("/apartment-moving-jeddah/","نقل عفش الشقق بجدة")}، ولتركيب الأثاث الجاهز راجع {A("/ikea-furniture-assembly-jeddah/","فك وتركيب أثاث ايكيا")}. وقبل الاتفاق اقرأ {A("/blog/furniture-moving-contract-guarantee-jeddah/","بنود عقد نقل العفش المضمون")}.</p>\n            <p class="section-text mb-4" style="max-width: 100%;">إذا كانت القطع لا تمر'); W(f,x)
f='services/index.html'; x=R(f)
x=sub(x,'خدمات مرتبطة</h2><ul class="mb-0">',f'خدمات مرتبطة</h2><ul class="mb-0"><li class="mb-2">{A("/apartment-moving-jeddah/","نقل عفش شقق بجدة")}: العمال والسيارة والمدة حسب عدد الغرف.</li><li class="mb-2">{A("/ikea-furniture-assembly-jeddah/","فك وتركيب أثاث ايكيا بجدة")}: تركيب جديد أو فك ونقل وإعادة تركيب.</li>'); W(f,x)
# --- packing -> glass guide
f='furniture-packing-in-jeddah/index.html'; x=R(f)
i=x.index('تغليف أثاث زجاجي بجدة'); i=x.index('</p>',i); W(f,x[:i]+' '+A('/blog/how-to-pack-glass-mirrors-screens/','خطوات تغليف الزجاج والمرايا')+'.'+x[i:])
# --- htaccess
f='.htaccess'; x=R(f); a='RewriteRule ^office-furniture-moving/?$ /services/moving-office-furniture/ [R=301,L]'; nl='\r\n' if '\r\n' in x else '\n'
W(f,sub(x,a,a+nl+'RewriteRule ^services/specialized-office-moving-labor/?$ /services/moving-office-furniture/ [R=301,L]'))
f='scratch/seo2026/sitemap.py'; x=R(f); W(f,sub(x,"SKIP = {","SKIP = {'services/specialized-office-moving-labor', "))
