with open('assets/index-Cb29INpV.js', 'r', encoding='utf-8') as f:
    js = f.read()

pos = js.find('委外服務契約書')
if pos != -1:
    print(js[max(0, pos-200):min(len(js), pos+1500)])
