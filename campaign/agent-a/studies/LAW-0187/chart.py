from pathlib import Path
import re
lines=Path('mobile/splits.log').read_text().splitlines()
rows=[]
for i,s in enumerate(lines):
    if s.startswith('beta L T start') and '8 12' in s:
        y=[tuple(map(float,t)) for t in re.findall(r'([-0-9.]+)\(([-0-9.]+)\)',lines[i+5])]
        assert len(y)==17
        rows.append((s.split()[4],['ordered','random'][int(s[-1])],y))
assert len(rows)==4
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 495" font-family="sans-serif" fill="#172b41"><rect width="880" height="495" fill="#fafbfd"/>')
def label(x,y,s,size=15,b='normal',a='start'):
    print(f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{size}" font-weight="{b}">{s}</text>')
label(25,36,'Momentum sharing changes the apparent pair speed',24,'bold')
label(25,66,'Face centers  ·  L = 8, T = 12  ·  lag 2  ·  48 fields per start  ·  one block jackknife error')
for j,(name,col) in enumerate(zip(['Pair 110 (0 + 110)','Pair 220 (110 + 110)','Dressed 110'],['#ab4921','#006e70','#5c45b4'])):
    print(f'<circle cx="{36+j*265}" cy="100" r="6" fill="{col}"/>')
    label(50+j*265,105,name)
def x(v):return round(200+(v-.9)*1080,2)
for i in range(6):
    v=.9+.1*i
    print(f'<path d="M{x(v)} 122v282" stroke="{("#435769" if i==1 else "#ccd4db")}" stroke-dasharray="4 3"/>')
    label(x(v),426,f'{v:.1f}',14,a='middle')
for i,(b,h,y) in enumerate(rows):
    yy=157+i*70
    label(25,yy+6,'β '+b+'  ·  '+h,16,'bold')
    for j,(idx,col) in enumerate(zip([10,12,14],['#ab4921','#006e70','#5c45b4'])):
        t=yy+17*(j-1)
        v,e=y[idx]
        print(f'<path d="M{x(v-e)} {t}H{x(v+e)}" stroke="{col}" stroke-width="3"/><circle cx="{x(v)}" cy="{t}" r="5" fill="{col}"/>')
        label(x(v+e)+9,t+5,f'{v:.3f}',13)
label(25,464,'Different total momenta. The 220 pair and the charge use the same constituent momentum.',15)
label(25,485,'These finite-window ratios do not establish a shared limiting speed.',15)
print('</svg>')
