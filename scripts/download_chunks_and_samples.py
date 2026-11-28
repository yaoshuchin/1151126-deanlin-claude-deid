import urllib.request
import os

base_url = 'https://deanlin.net/data-deidentification/'
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

def dl(rel_url, dest_path):
    url = base_url + rel_url
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req) as resp, open(dest_path, 'wb') as f:
            f.write(resp.read())
        print(f"[OK] {url} -> {dest_path} ({os.path.getsize(dest_path):,} bytes)")
        return True
    except Exception as e:
        print(f"[FAIL] {url}: {e}")
        return False

# Chunks
chunks = [
    'assets/docx-BG4iIfK2.js',
    'assets/xlsx-C76AYTAA.js',
    'assets/pdf-CTF11YNX.js',
    'assets/rolldown-runtime-C0FnF6B9.js',
    'assets/segments-KzavIU6p.js'
]

for c in chunks:
    dl(c, c)
    # also copy to assets/deid/
    dl(c, os.path.join('assets/deid', os.path.basename(c)))

# Samples
samples = [
    'samples/contract.docx',
    'samples/quotation.pdf',
    'samples/scanned.pdf',
    'samples/customers.xlsx',
    'samples/meeting-notes.md',
    'samples/contract.deid.docx',
    'samples/contract.mapping.csv'
]

for s in samples:
    dl(s, s)
