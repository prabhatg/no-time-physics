import json
rows=[r for r in json.load(open('results.json'))[0] if r['gap']==2]
print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 335" role="img">
<title>Held double-clock forecasts after each calibration</title>
<rect width="780" height="335" fill="#f8fafc"/>
<g font-family="sans-serif" fill="#142d43">
<text x="24" y="36" font-size="21" font-weight="bold">Which clock forecasts survive each check?</text>''')
for i,(label,color) in enumerate([('Within 0.01','#127369'),('Missed','#c64427'),('Refused','#c8d4df')]):
    x=24+i*183
    print(f'<rect x="{x}" y="58" width="14" height="14" fill="{color}"/><text x="{x+22}" y="71">{label}</text>')
for i,label in enumerate(['Empty route','+ Singles, pairs','+ ABC','+ ABab','+ Inverse echoes']):
    y=93+i*43
    n=sum(r['accepted'][i] for r in rows)
    m=sum(r['accepted'][i] and r['errors'][0]>.01 for r in rows)
    print(f'<text x="24" y="{y+21}">{label}</text>')
    x=180
    for k,color in zip([n-m,m,256-n],['#127369','#c64427','#c8d4df']):
        w=k*2.2
        if w:print(f'<rect x="{x}" y="{y}" width="{w}" height="31" fill="{color}"/><text x="{x+w/2}" y="{y+21}" fill="{"#142d43" if color=="#c8d4df" else "white"}" text-anchor="middle">{k}</text>')
        x+=w
print('</g></svg>')
