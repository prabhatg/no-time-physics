from pathlib import Path
rows=[list(map(float,s.split())) for s in Path('limit.log').read_text().splitlines()[11:] if '0.0001 0.0001' in s]
assert len(rows)==5
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 405"><rect width="880" height="405" fill="#f6f8fc"/><g font-family="sans-serif" fill="#162e47">']
def text(x,y,t,size=15):
    s.append(f'<text x="{x}" y="{y}" font-size="{size}">{t}</text>')
text(30,38,"Response to spatial curvature at fixed diamond count",24)
text(30,66,"Expected normalized slope in v    ·    symmetric step 0.0001    ·    no fitted scale")
for b in [.3,.4,.5,.6]:
    y=310-560*(b-.3)
    text(30,y+5,'%.1f'%b)
    col='#698397' if b==.4 else '#dbe4ee'
    s.append(f'<path d="M76 {y}H827" stroke="{col}" stroke-dasharray="5 4"/>')
for j,color,name in [(5,'#ae4824','Edge'),(6,'#126964','Edge with volume correction')]:
    p=[]
    for i,r in enumerate(rows):
        x=103+135*i
        y=310-560*(r[j]-.3)
        p.append(f'{x},{y:.3f}')
        s.append(f'<circle cx="{x}" cy="{y:.3f}" r="4.8" fill="{color}"/>')
        if j==5:text(x-17,345,'%g'%round(r[0],1))
    s.append(f'<polyline points="{" ".join(p)}" fill="none" stroke="{color}" stroke-width="2.5"/>')
    text(662,143 if j==5 else 240,name,14)
text(662,268,'Einstein target 0.4',14)
text(30,384,'Radius in event spacings    ·    five quadratures, categorical positions    ·    LAW-0175',14)
Path('response.svg').write_text(''.join(s)+'</g></svg>\n')
