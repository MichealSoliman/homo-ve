# -*- coding: utf-8 -*-
import os, re, json
from bs4 import BeautifulSoup

def validate_word_counts():
    print("=== 1. Validating Word Counts of 9 New Pages ===")
    targets = [
        ('service-areas/hayu-alfayhaa/index.html', 'حي الفيحاء'),
        ('service-areas/hayu-alhamra/index.html', 'حي الحمراء'),
        ('service-areas/hayu-almurjan/index.html', 'حي المرجان'),
        ('service-areas/hayu-alnaseem/index.html', 'حي النسيم'),
        ('service-areas/hayu-alsulaimaniyah/index.html', 'حي السليمانية'),
        ('blog/dyna-furniture-moving-prices-jeddah/index.html', 'مقال أسعار الدينا'),
        ('blog/kitchen-moving-marble-cutting-jeddah/index.html', 'مقال نقل وقص المطابخ'),
        ('blog/filipino-furniture-moving-labor-jeddah/index.html', 'مقال العمالة الفلبينية'),
        ('blog/split-ac-moving-freon-guide-jeddah/index.html', 'مقال نقل مكيفات السبلت')
    ]
    all_pass = True
    for path, label in targets:
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
        text = re.sub(r'<script.*?</script>', ' ', content, flags=re.DOTALL)
        text = re.sub(r'<style.*?</style>', ' ', text, flags=re.DOTALL)
        text = re.sub(r'<[^>]+>', ' ', text)
        words = [w for w in text.split() if len(w) > 1]
        cnt = len(words)
        status = "PASS" if cnt >= 1250 else "WARN"
        if cnt < 1250:
            all_pass = False
        print(f"[{status}] {label} ({path}): {cnt} words")
    return all_pass

def validate_json_ld():
    print("\n=== 2. Validating JSON-LD across all HTML files ===")
    error_count = 0
    total_schemas = 0
    for root, dirs, files in os.walk('.'):
        if any(ignored in root for ignored in ['scratch', '.git', 'node_modules', '.gemini']):
            continue
        for file in files:
            if file.endswith('.html'):
                fpath = os.path.join(root, file)
                with open(fpath, 'r', encoding='utf-8') as f:
                    content = f.read()
                schemas = re.findall(r'<script\s+type="application/ld\+json">(.*?)</script>', content, flags=re.DOTALL)
                for s in schemas:
                    total_schemas += 1
                    try:
                        json.loads(s.strip())
                    except Exception as e:
                        print(f"JSON-LD Error in {fpath}: {e}")
                        error_count += 1
    print(f"Checked {total_schemas} JSON-LD schemas. Errors found: {error_count}")
    return error_count == 0

def validate_inbound_links():
    print("\n=== 3. Validating Inbound Links for New Pages ===")
    targets = [
        '/service-areas/hayu-alfayhaa/',
        '/service-areas/hayu-alhamra/',
        '/service-areas/hayu-almurjan/',
        '/service-areas/hayu-alnaseem/',
        '/service-areas/hayu-alsulaimaniyah/',
        '/blog/dyna-furniture-moving-prices-jeddah/',
        '/blog/kitchen-moving-marble-cutting-jeddah/',
        '/blog/filipino-furniture-moving-labor-jeddah/',
        '/blog/split-ac-moving-freon-guide-jeddah/',
    ]
    inbound_counts = {t: 0 for t in targets}
    
    for root, dirs, files in os.walk('.'):
        if any(ignored in root for ignored in ['scratch', '.git', 'node_modules', '.gemini']):
            continue
        for file in files:
            if file.endswith('.html'):
                fpath = os.path.join(root, file)
                with open(fpath, 'r', encoding='utf-8') as f:
                    content = f.read()
                for t in targets:
                    if f'href="{t}"' in content or f"href='{t}'" in content:
                        inbound_counts[t] += 1

    for t, cnt in inbound_counts.items():
        print(f"URL: {t} -> Inbound Links: {cnt}")
    
    zero_inbound = [t for t, cnt in inbound_counts.items() if cnt == 0]
    if zero_inbound:
        print(f"WARNING: Orphan pages detected: {zero_inbound}")
        return False
    else:
        print("ALL NEW PAGES ARE DEEPLY LINKED INTO THE SPIDERWEB MESH!")
        return True

if __name__ == '__main__':
    p1 = validate_word_counts()
    p2 = validate_json_ld()
    p3 = validate_inbound_links()
    if p1 and p2 and p3:
        print("\nALL VERIFICATIONS PASSED 100%!")
    else:
        print("\nSOME CHECKS REQUIRE ATTENTION.")
