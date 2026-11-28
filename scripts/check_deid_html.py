with open('deid.html', 'r', encoding='utf-8') as f:
    html = f.read()

print("HTML length:", len(html))
print("Head:", html[:500])
print("App div:", html[html.find('<div id=\"app\">'):html.find('<div id=\"app\">')+600])
