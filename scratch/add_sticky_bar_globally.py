import glob

sticky_html = """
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
"""

# Also ensure style is present for pages that might not load style.css or have standalone styles
sticky_style = """
	<style>
	@media (max-width: 991px) {
		.mobile-sticky-bar {
			position: fixed !important; bottom: 0 !important; left: 0 !important; right: 0 !important; z-index: 99999 !important;
			display: flex !important; gap: 8px !important; padding: 10px 14px !important;
			background: rgba(5, 9, 22, 0.95) !important; backdrop-filter: blur(8px) !important;
			box-shadow: 0 -4px 20px rgba(0, 0, 0, 0.3) !important; border-top: 1px solid rgba(255, 115, 0, 0.3) !important;
		}
		.mobile-bar-btn {
			flex: 1 !important; display: flex !important; align-items: center !important; justify-content: center !important; gap: 8px !important;
			padding: 12px 14px !important; border-radius: 50px !important; font-weight: 700 !important; font-size: 0.95rem !important; text-decoration: none !important;
		}
		.mobile-bar-btn.call-btn { background: #ff7300 !important; color: #ffffff !important; box-shadow: 0 4px 12px rgba(255, 115, 0, 0.35) !important; }
		.mobile-bar-btn.whatsapp-btn { background: #25d366 !important; color: #ffffff !important; box-shadow: 0 4px 12px rgba(37, 211, 102, 0.35) !important; }
		.whatsapp-float, .call-float { display: none !important; }
		body { padding-bottom: 72px !important; }
	}
	</style>
"""

files = glob.glob('**/*.html', recursive=True)
updated = []

for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        content = fp.read()
    
    # Skip redirect pages
    if 'http-equiv="refresh"' in content or '<meta http-equiv="Refresh"' in content or '301 Moved Permanently' in content:
        continue
    
    if '</body>' in content and 'mobile-sticky-bar' not in content:
        # Add style before </head> if not in style.css or to guarantee priority
        if '</head>' in content and '.mobile-sticky-bar' not in content:
            content = content.replace('</head>', sticky_style + '\n</head>')
        content = content.replace('</body>', sticky_html + '\n</body>')
        with open(f, 'w', encoding='utf-8') as fp:
            fp.write(content)
        updated.append(f)

print(f'Successfully added sticky bar to {len(updated)} pages!')
for u in updated:
    print(' +', u)
