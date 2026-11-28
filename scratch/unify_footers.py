import glob, re
from bs4 import BeautifulSoup

trust_html_snippet = '''
					<div class="footer-trust-links mt-3 pt-3 border-top border-secondary border-opacity-25 text-center text-md-start">
						<span class="small text-secondary me-2">روابط الأمان والاعتماد:</span>
						<a href="/guarantee/" class="small text-decoration-none me-3" style="color: #ff7300; font-weight: 700;">الضمان الذهبي</a>
						<a href="/terms-conditions/" class="small text-decoration-none me-3 text-secondary">الشروط والأحكام</a>
						<a href="/privacy-policy/" class="small text-decoration-none text-secondary">سياسة الخصوصية</a>
					</div>
'''

files = glob.glob('**/*.html', recursive=True)
updated_footers = []

for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        html = fp.read()

    # Skip redirects
    if 'http-equiv="refresh"' in html or '<meta http-equiv="Refresh"' in html:
        continue

    # Check if footer exists
    if '<footer' in html:
        # Check if terms-conditions or privacy-policy are linked
        if '/terms-conditions/' not in html or '/privacy-policy/' not in html:
            # Inject trust links inside footer before the final closing tag or copyright
            if 'class="footer-bottom' in html:
                html = html.replace('class="footer-bottom', 'class="footer-bottom ' + trust_html_snippet, 1)
                with open(f, 'w', encoding='utf-8') as fp:
                    fp.write(html)
                updated_footers.append(f)
            elif '</footer>' in html:
                html = html.replace('</footer>', trust_html_snippet + '\n</footer>', 1)
                with open(f, 'w', encoding='utf-8') as fp:
                    fp.write(html)
                updated_footers.append(f)

print(f'Successfully updated footers in {len(updated_footers)} pages with Trust & Legal links!')
