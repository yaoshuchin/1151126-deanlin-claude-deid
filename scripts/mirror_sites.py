import os
import urllib.request
import re
from bs4 import BeautifulSoup
from urllib.parse import urljoin

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}

def download_file(url, local_path):
    os.makedirs(os.path.dirname(local_path), exist_ok=True)
    if os.path.exists(local_path) and os.path.getsize(local_path) > 0:
        print(f"[EXISTS] {local_path}")
        return True
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req) as resp, open(local_path, 'wb') as f:
            f.write(resp.read())
        print(f"[DOWNLOADED] {url} -> {local_path} ({os.path.getsize(local_path):,} bytes)")
        return True
    except Exception as e:
        print(f"[ERR] Failed to download {url}: {e}")
        return False

# 1. Download course/tschool/claude/
url1 = 'https://deanlin.net/course/tschool/claude/'
req = urllib.request.Request(url1, headers=headers)
with urllib.request.urlopen(req) as resp:
    html1 = resp.read().decode('utf-8')

os.makedirs('mirrored/claude', exist_ok=True)
with open('mirrored/claude/index_raw.html', 'w', encoding='utf-8') as f:
    f.write(html1)

soup1 = BeautifulSoup(html1, 'html.parser')
for img in soup1.find_all('img'):
    src = img.get('src', '')
    if src and not src.startswith('data:'):
        img_url = urljoin(url1, src)
        local_img = os.path.join('mirrored/claude', src.replace('/', os.sep))
        download_file(img_url, local_img)

# 2. Download data-deidentification/
url2 = 'https://deanlin.net/data-deidentification/'
req2 = urllib.request.Request(url2, headers=headers)
with urllib.request.urlopen(req2) as resp:
    html2 = resp.read().decode('utf-8')

os.makedirs('mirrored/deid', exist_ok=True)
with open('mirrored/deid/index_raw.html', 'w', encoding='utf-8') as f:
    f.write(html2)

soup2 = BeautifulSoup(html2, 'html.parser')
for link in soup2.find_all('link', rel='stylesheet'):
    href = link.get('href', '')
    if href:
        css_url = urljoin(url2, href)
        local_css = os.path.join('mirrored/deid', href.replace('/', os.sep))
        download_file(css_url, local_css)

for script in soup2.find_all('script'):
    src = script.get('src', '')
    if src:
        js_url = urljoin(url2, src)
        local_js = os.path.join('mirrored/deid', src.replace('/', os.sep))
        download_file(js_url, local_js)

download_file('https://deanlin.net/data-deidentification/llms-full.txt', 'mirrored/deid/llms-full.txt')
download_file('https://deanlin.net/data-deidentification/og.png', 'mirrored/deid/og.png')

print("All mirroring steps completed!")
