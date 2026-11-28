import re

for chunk in ['assets/pdf-CTF11YNX.js', 'assets/docx-BG4iIfK2.js', 'assets/xlsx-C76AYTAA.js']:
    with open(chunk, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    print(f"=== {chunk} ({len(content):,} bytes) ===")
    matches = set(re.findall(r'["\']([^"\']+\.(?:wasm|worker|js|bin|data))["\']', content))
    print("Matches:", matches)
