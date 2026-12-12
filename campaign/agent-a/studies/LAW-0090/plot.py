import json
a=json.load(open('large-results.json'))
print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 460" role="img">
<title>Only the long serial detector exceeds two, and only in the stationary mean</title>
<rect width="900" height="460" fill="#f8fafc"/><g font-family="sans-serif" fill="#162e48">
<text x="24" y="38" font-size="23" font-weight="bold">How long does the detector keep its record?</text>
<text x="24" y="66" font-size="16">Four-setting correlation M, counting every missing detection as zero</text>''')
for i,(label,col) in enumerate([('Stationary mean','#00695c'),('Window 0–128','#3365aa'),('85% efficiency, stationary','#a25224')]):
    x=24+230*i
    print(f'<rect x="{x}" y="89" width="14" height="14" fill="{col}"/><text x="{x+23}" y="102">{label}</text>')
for tick in [0,0.5,1,1.5,2]:
    y=352-100*tick
    color='#ad2945' if tick==2 else '#c1cdd9'
    print(f'<path d="M52 {y}H880" stroke="{color}" stroke-dasharray="5 3"/><text x="22" y="{y+5}">{tick}</text>')
for i,s in enumerate(a):
    for j,r in enumerate(s['rows']):
        x=62+i*420+j*132
        for k,(key,col) in enumerate([('M','#00695c'),('M128','#3365aa'),('M85','#a25224')]):
            h=r[key]*100
            print(f'<rect x="{x+35*k}" y="{352-h}" width="30" height="{h}" fill="{col}"/>')
        label=['4 serial','8 serial','8 parallel'][j]
        print(f'<text x="{x+50}" y="377" text-anchor="middle">{label}</text>')
        if j==1:print(f'<text x="{x+15}" y="{340-r["M"]*100}" font-weight="bold" text-anchor="middle">{r["M"]:.5f}</text>')
    print(f'<text x="{245+i*420}" y="409" font-weight="bold" text-anchor="middle">{["Turn","Heavier load"][i]}</text>')
print('<text x="24" y="443" font-size="14">Dashed line at 2 is the bound for preassigned local outcomes. Detector sizes count levels per channel.</text></g></svg>')
