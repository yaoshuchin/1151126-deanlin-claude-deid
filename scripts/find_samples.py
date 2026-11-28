import re

with open('assets/index-Cb29INpV.js', 'r', encoding='utf-8') as f:
    js = f.read()

# find all string literals that look like paths, URLs or filenames
strings = set(re.findall(r'["\']([^"\']{3,100})["\']', js))
interesting = [s for s in strings if any(ext in s.lower() for ext in ['.js', '.css', '.pdf', '.docx', '.xlsx', '.md', '.json', '.wasm', 'assets/', 'samples/', 'examples/'])]
for s in sorted(interesting):
    print(s)
