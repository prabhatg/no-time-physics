from pathlib import Path
rows=Path('bound.log').read_text().splitlines()
p=next(i for i,r in enumerate(rows) if 'full cap 3/4 1/2 ' in r)
values=[float(rows[p].split()[-3]),*map(float,rows[p-1].split()[-4:]),float(rows[p].split()[-1])]
print('<svg xmlns="http://www.w3.org/2000/svg" width="920" height="455" viewBox="0 0 920 455" font-family="DejaVu Sans, sans-serif">')
print('<rect width="920" height="455" fill="#f8fafc"/>')
def text(x,y,s,size=16,color='#18334a',align='start'):
    print(f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{align}" font-size="{size}">{s}</text>')
text(29,40,'How much can exact subinterval readings tell us?',26)
text(29,73,'Each bar extends down to arbitrarily small positive K. The right end is an upper bound.',17)
X=lambda x:184+510*x
for i,v in enumerate(values):
    y=114+44*i
    text(160,y+5,['Full pulse','Last half','Last quarter','Last 1/16','Last 1/256','All intervals'][i],16,align='end')
    print(f'<path d="M184 {y}H{X(v)}" stroke="{("#107469" if i==5 else "#447b98")}" stroke-width="16"/>')
    print(f'<circle cx="184" cy="{y}" r="5" fill="white" stroke="#18334a"/>')
    text(X(v)+12,y+5,f'{v:.6f}',15)
for x,label,c in [(.5,'Hidden copy  0.5','#873f8e'),(1,'Input  1','#a33f16')]:
    print(f'<path d="M{X(x)} 96V359" stroke="{c}" stroke-width="3" stroke-dasharray="5,4"/>')
    text(X(x),385,label,16,c,'middle')
text(29,429,'High setting, d = 1/2. Each finite row uses that window alone with the known conformal profile.',15)
print('</svg>')
