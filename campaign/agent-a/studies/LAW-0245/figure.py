from pathlib import Path
from math import floor,ceil
cert=[list(map(float,row.split()[-2:])) for row in Path('tube.log').read_text().splitlines() if row.startswith('final')]
trial=[list(map(float,row.split()[3:])) for row in Path('hot.log').read_text().splitlines() if ' 1 10000 ' in row]
assert len(cert)==len(trial)==2
print('<svg xmlns="http://www.w3.org/2000/svg" width="940" height="440" viewBox="0 0 940 440" role="img"><title>Backward evolution requires negative scalar velocity at 10 TeV for this thermal model</title><rect width="940" height="440" fill="#f6f9fc"/>')
def label(x,y,t,size=16,col='#163957',w=400,align='start'):
    print(f'<text x="{x}" y="{y}" text-anchor="{align}" font-family="DejaVu Sans,sans-serif" font-size="{size}" font-weight="{w}" fill="{col}">{t}</text>')
def line(x,y,u,v,col,width):
    print(f'<path d="M{x:.2f} {y} L{u:.2f} {v}" stroke="{col}" stroke-width="{width}"/>')
label(36,48,'Can the scalar start at rest at 10 TeV?',29,w=700)
label(36,82,'Required velocity V in the baseline plasma model   /   Each mass uses a different scale',18)
for i,((l,h),p) in enumerate(zip(cert,trial)):
    y=167+i*137
    mult=1000 if i else 100
    X=lambda v:870+v*mult*86
    label(35,y+6,['5.43 meV','20 meV'][i],20,w=700)
    for j in range(-8,1,2):
        x=X(j/mult)
        line(x,y-23,x,y+21,'#b84532' if not j else '#c7d4de',3 if not j else 1)
        label(x,y+44,f'{j/mult:g}',16,align='middle')
    line(X(l),y,X(h),y,'#368398',18)
    for x in (X(l),X(h)):line(x,y-14,x,y+14,'#216679',3)
    assert l<p[2]<p[3]<h
    for v in p[2:4]:line(X(v),y-13,X(v),y+13,'#162f59',4)
    label(870,y-33,'Rest',16,'#b84532',700,'middle')
    label((X(l)+X(h))/2,y-26,f'[{floor(l*1e5)/1e5:.5f}, {ceil(h*1e5)/1e5:.5f}]',16,'#216679',700,'middle')
line(40,395,76,395,'#368398',14)
label(90,401,'Arb enclosure of the full 170 GeV box',16)
line(502,385,502,405,'#162f59',6)
label(518,401,'Range from 128 target phases',16)
print('</svg>')
