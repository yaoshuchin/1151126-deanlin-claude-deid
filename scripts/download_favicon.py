import urllib.request
import os

os.makedirs('images', exist_ok=True)
url = 'https://deanlin.net/images/favicon.png'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as resp, open('images/favicon.png', 'wb') as f:
        f.write(resp.read())
    print("[OK] Downloaded images/favicon.png")
except Exception as e:
    print("[WARN] favicon:", e)
