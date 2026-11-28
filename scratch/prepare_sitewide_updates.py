# -*- coding: utf-8 -*-
import os, re
from bs4 import BeautifulSoup

def inspect_service_areas():
    with open('service-areas/index.html', 'r', encoding='utf-8') as f:
        html = f.read()
    soup = BeautifulSoup(html, 'html.parser')
    cards = soup.find_all(class_='area-card')
    print(f"Service areas currently has {len(cards)} area cards.")
    for c in cards:
        link = c.find('a', class_='area-link')
        title = c.find(class_='area-title')
        print(f" - {title.get_text(strip=True) if title else 'No title'}: {link['href'] if link else 'No link'}")

def inspect_blog_index():
    with open('blog/index.html', 'r', encoding='utf-8') as f:
        html = f.read()
    soup = BeautifulSoup(html, 'html.parser')
    cards = soup.find_all(class_='blog-card')
    print(f"\nBlog index currently has {len(cards)} blog cards.")
    for c in cards:
        title = c.find(class_='blog-card-title')
        link = c.find('a', class_='blog-card-link')
        print(f" - {title.get_text(strip=True) if title else 'No title'}: {link['href'] if link else 'No link'}")

def inspect_homepage():
    with open('index.html', 'r', encoding='utf-8') as f:
        html = f.read()
    soup = BeautifulSoup(html, 'html.parser')
    cov = soup.find(id='coverage')
    if cov:
        links = cov.find_all('a')
        print(f"\nHomepage coverage has {len(links)} links.")
        for a in links[:5]:
            print(f" - {a.get_text(strip=True)}: {a['href']}")

inspect_service_areas()
inspect_blog_index()
inspect_homepage()
