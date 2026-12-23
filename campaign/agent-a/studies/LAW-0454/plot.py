"""Replot the bare signed frequency combinations at k=1/2."""
from pathlib import Path
r=[s.split() for s in Path('bench.log').read_text().splitlines() if s.startswith('Xe Dn')]
data=[((float(s[4])+float(s[5]))*5.2061910866,float(s[-1])*5.2061910866) for s in r]
assert len(data)==5 and 1.69<data[0][0]<1.70
p=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="506" viewBox="0 0 1000 506">',
   '<rect width="1000" height="506" fill="#f6f8fa"/>']
def label(x,y,s,n=18,col='#173049',bold=400):
    p.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{n}" font-weight="{bold}" fill="{col}">{s}</text>')
def rect(x,y,w,h,color):
    p.append(f'<rect x="{x}" y="{y}" width="{w:.2f}" height="{h}" rx="2" fill="{color}"/>')
label(36,45,'Nuclear structure changes the predicted signal',30,bold=700)
label(36,80,'Vertical, field-cancelled frequency at k = +½   ·   common neutron and proton coupling   ·   nHz',18)
cols=['#b45224','#006e72']
for x,c,t in zip((235,515),cols,['Xe-129  /  Xe-131','Xe-129  /  He-3']):
    rect(x,106,22,14,c)
    label(x+31,120,t,18,c,700)
for j in range(5):
    x=235+166*j
    rect(x,150,1,289,'#cbd4dd')
    label(x-4,145,str(j),15)
for i,(name,vals) in enumerate(zip(['Schmidt','Bonn A','Nijmegen II','Shell [62]','Shell [63–65]'],data)):
    y=157+58*i
    label(36,y+24,name,18)
    for j,(v,c) in enumerate(zip(vals,cols)):
        rect(235,y+j*20,166*v,15,c)
        label(244+166*v,y+13+j*20,f'{v:.2f}',15,c,700)
label(36,465,'Same Xe-129 readout in both pairs. The second gas sets how much signal cancels.',17,bold=700)
label(36,490,'Spin fractions from Kimball, Table IV and Eq. 48. Model scenarios only. Instrument noise is separate.',16)
Path('response.svg').write_text('\n'.join(p+['</svg>'])+'\n')
