import re

with open('assets/index-Cb29INpV.js', 'r', encoding='utf-8') as f:
    js = f.read()

print("JS Length:", len(js))

# Dynamic imports
dynamic_imports = re.findall(r'import\s*\((.*?)\)', js)
print("Dynamic imports:", len(dynamic_imports), dynamic_imports[:10])

# Fetches
fetches = set(re.findall(r'fetch\s*\((.*?)\)', js))
print("Fetches:", len(fetches), list(fetches)[:10])

# Workers
workers = set(re.findall(r'new\s+Worker\s*\((.*?)\)', js))
print("Workers:", len(workers), list(workers))

# String literals ending in .js, .wasm, .json, .worker, .pdf, .docx, .xlsx
ext_matches = set(re.findall(r'["\']([^"\']+\.(?:js|wasm|worker|json|docx|pdf|xlsx|md))["\']', js))
print("Extensions found:", ext_matches)

# Check samples mentioned in screenshot: 委外服務契約書, 報價單, 掃描文件, 客戶資料, 專案會議紀錄
samples = ["委外服務契約書", "報價單", "掃描文件", "客戶資料", "專案會議紀錄"]
for s in samples:
    print(f"Contains '{s}':", s in js)
