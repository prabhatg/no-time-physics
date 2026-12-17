from pathlib import Path
from xml.etree.ElementTree import fromstring
data=Path('pulse.log').read_text().splitlines()[1:]
p={(int(r[0]),float(r[4])):float(r[6]) for r in map(str.split,data) if r[1:4]==['80','200','320']}
for j in (0,1,2,3,4):
    q=[float(r[6]) for r in map(str.split,data) if int(r[0])==j and r[4]=='2.6']
    print(j,'shell/linear %.8f max_fractional_change %.4g'%(q[-1]/p[0,2.6],max(abs(i/q[-1]-1) for i in q)))
assert p[2,2.6]/p[0,2.6]>1.1
records=Path('return/results.log').read_text().splitlines()
lines={}
for r in map(str.split,records):
    if not r or r[1] in ("seed","offset"):continue
    if r[0]=='run':n=int(r[2]);fine=r[6]=='.29' or r[6]=='0.29'
    if r[0]=='sample' and fine:lines[n,int(float(r[1]))]=float(r[5])
s=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="440" viewBox="0 0 960 440"><rect width="960" height="440" fill="#f7f9fc"/>']
def txt(x,y,v,size=15,color='#17344e',weight='normal',align='start'):
    s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{align}" fill="{color}">{v}</text>')
def line(x,y,u,v,c,w=1):
    s.append(f'<path d="M{x} {y} L{u} {v}" stroke="{c}" stroke-width="{w}"/>')
txt(28,38,'One return, two tests of the early state',26,weight='bold')
txt(28,69,'A   Energy in the half-mass shell',18,weight='bold')
txt(515,69,'B   Apparent winding density on five grids',18,weight='bold')
txt(28,95,'Homogeneous pulse  ·  units of 10⁻¹⁴ G⁴')
txt(515,95,'3D seed 21  ·  units of 10⁻³ W²')
for i,(j,label) in enumerate([(0,'Linear'),(2,'Soft S₁'),(4,'Soft S₂'),(1,'Cubic')]):
    y=143+53*i;x=127+p[j,2.6]*1e14*13
    txt(28,y+5,label);line(127,y,x,y,'#158274' if j in [2,4] else '#385778',20)
    txt(x+8,y+5,'%.2f'%(p[j,2.6]*1e14))
for y in range(5):
    line(555,326-y*50,887,326-y*50,'#c6d1dc')
    txt(544,331-y*50,y,13,align='end')
for t,c in [(121,'#158274'),(241,'#bb561e')]:
    pts=[]
    for n in [10,14,16,18,20]:
        x=555+32*(n-10);y=326-50000*lines[n,t]
        if pts:line(*pts[-1],x,y,c,2.5)
        pts.append((x,y));s.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{c}"/>')
        if t==121:txt(x,348,n,14,align='middle')
    txt(890,y+5,'+'+str(t),14,c,'bold')
txt(555,371,'Cells per side at fixed volume')
line(28,385,932,385,'#c6d1dc')
txt(28,414,'S₁ and S₂ preserve the cold mass and first derivative. Later winding fails the 10% refinement test.',16)
s.append('</svg>')
doc='\n'.join(s);fromstring(doc);Path('return.svg').write_text(doc)
