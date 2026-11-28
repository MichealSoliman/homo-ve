import re

with open('services/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Add sticky bar style if not present
sticky_style = """
		/* Mobile Sticky Bar & Responsiveness */
		@media (max-width: 991px) {
			.mobile-sticky-bar {
				position: fixed;
				bottom: 0;
				left: 0;
				right: 0;
				z-index: 9999;
				display: flex;
				gap: 8px;
				padding: 10px 14px;
				background: rgba(5, 9, 22, 0.95);
				backdrop-filter: blur(8px);
				box-shadow: 0 -4px 20px rgba(0, 0, 0, 0.3);
				border-top: 1px solid rgba(255, 115, 0, 0.3);
			}
			.mobile-bar-btn {
				flex: 1;
				display: flex;
				align-items: center;
				justify-content: center;
				gap: 8px;
				padding: 12px 14px;
				border-radius: 50px;
				font-weight: 700;
				font-size: 0.95rem;
				text-decoration: none;
				transition: transform 0.2s ease;
			}
			.mobile-bar-btn:active {
				transform: scale(0.98);
			}
			.mobile-bar-btn.call-btn {
				background: #ff7300;
				color: #ffffff !important;
				box-shadow: 0 4px 12px rgba(255, 115, 0, 0.35);
			}
			.mobile-bar-btn.whatsapp-btn {
				background: #25d366;
				color: #ffffff !important;
				box-shadow: 0 4px 12px rgba(37, 211, 102, 0.35);
			}
			.whatsapp-float, .call-float {
				display: none !important;
			}
			body {
				padding-bottom: 72px !important;
			}
		}
"""

if 'mobile-sticky-bar' not in content:
    content = content.replace('</style>', sticky_style + '\n\t</style>')

# Add sticky bar HTML before </body>
sticky_html = """
	<!-- شريط الاتصال والواتساب السفلي الثابت للجوال (Mobile Sticky Action Bar) -->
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
if 'mobile-sticky-bar d-lg-none' not in content:
    content = content.replace('</body>', sticky_html + '\n</body>')

with open('services/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Updated services/index.html successfully')
