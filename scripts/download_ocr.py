import urllib.request
import re

url = 'https://deanlin.net/data-deidentification/assets/ocr-BnnpooOb.js'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req) as resp:
    content = resp.read()

with open('assets/ocr-BnnpooOb.js', 'wb') as f:
    f.write(content)
with open('assets/deid/ocr-BnnpooOb.js', 'wb') as f:
    f.write(content)

print(f"[OK] Downloaded ocr-BnnpooOb.js ({len(content):,} bytes)")

text = content.decode('utf-8', errors='ignore')
matches = set(re.findall(r'["\']([^"\']+\.(?:wasm|worker|js|bin|data|gz))["\']', text))
print("OCR matches:", matches)
