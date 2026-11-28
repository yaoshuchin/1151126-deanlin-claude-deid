import urllib.request
import re
import os

base_url = 'https://deanlin.net/data-deidentification/assets/'
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

seen = set()
to_check = ['ocr-BnnpooOb.js', 'src-SuYvKHvm.js']

for f in os.listdir('assets'):
    if f.endswith('.js'):
        to_check.append(f)

while to_check:
    current = to_check.pop(0)
    if current in seen:
        continue
    seen.add(current)
    
    file_path = os.path.join('assets', current)
    if not os.path.exists(file_path):
        url = base_url + current
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req) as resp:
                data = resp.read()
            with open(file_path, 'wb') as f:
                f.write(data)
            with open(os.path.join('assets/deid', current), 'wb') as f:
                f.write(data)
            print(f"[DOWNLOADED] {url} -> {file_path} ({len(data):,} bytes)")
        except Exception as e:
            print(f"[FAIL] {url}: {e}")
            continue

    if current.endswith('.js'):
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        matches = re.findall(r'["\'](?:\./)?([a-zA-Z0-9_\-]+\.(?:js|wasm|worker|png|svg|json|bin|data|css))["\']', content)
        for m in matches:
            if m not in seen and m not in to_check:
                to_check.append(m)

print("Finished scanning and downloading all assets! Total assets seen:", len(seen))
