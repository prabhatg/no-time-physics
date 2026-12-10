import csv
rows=list(csv.DictReader(open('links.csv')))
svg=['''<svg xmlns="http://www.w3.org/2000/svg" width="830" height="310" viewBox="0 0 830 310">
<title>The two-unit prefix exposes memory</title>
<rect width="830" height="310" fill="#f5f8fb"/>
<g font-family="DejaVu Sans,sans-serif" fill="#142c46">
<text x="30" y="40" font-size="22" font-weight="bold">A prefix reveals what the reset test misses</text>
<text x="30" y="71" font-size="15">Clock A · compare [0,2] with [1,1] on the same device · dark-port probability</text>''']
for i,(rule,m) in enumerate([('linear',0),('linear',2),('kick',0),('kick',2)]):
    r,=[r for r in rows if r['rule']==rule and r['q']=='1' and int(r['memory'])==m and r['N']=='2' and r['x']=='0']
    y=114+i*42
    p=float(r['dark'])
    label=('Linear' if rule=='linear' else 'Memory kick')+('  /  prefix [2]' if m else '  /  reset')
    svg.append(f'<text x="30" y="{y}" font-size="16">{label}</text><path d="M260 {y-6}h440" stroke="#d5e1eb" stroke-width="14"/><path d="M260 {y-6}h{p*440:.5f}" stroke="#087c77" stroke-width="14"/><text x="720" y="{y}" font-size="16">{p:.4f}</text>')
svg.append('<text x="260" y="281" font-size="14">0</text><text x="690" y="281" font-size="14">1</text></g></svg>')
open('prefix.svg','w').write('\n'.join(svg)+'\n')
