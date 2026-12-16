"""Panel figure generated solely from archived tables."""
from pathlib import Path
def rows(name):
 return [s.split() for s in Path(name).read_text().splitlines()]
def text(x,y,v,n=16,c='#20394b',a='start',b=400):
 print(f'<text x="{x}" y="{y}" font-size="{n}" fill="{c}" text-anchor="{a}" font-weight="{b}">{v}</text>')
def line(x,y,u,v,c='#dce5e9',w=1):
 print(f'<path d="M{x} {y}L{u} {v}" stroke="{c}" stroke-width="{w}"/>')
def curve(pts,c):
 print('<polyline points="'+' '.join(f'{x:.2f},{y:.2f}' for x,y in pts)+f'" fill="none" stroke="{c}" stroke-width="3"/>')
 for x,y in pts:print(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4.5" fill="{c}"/>')
blue='#204763';red='#be5128';green='#008275'
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1240 480" font-family="DejaVu Sans, sans-serif"><rect width="1240" height="480" fill="#fbfcfa"/>')
text(30,41,'LAW-0206    /    What the same spectrum predicts',26,blue,b=700)
line(30,59,1210,59)
for i,(head,sub) in enumerate([('Induced electric term','Capacity relative to the old target'),('Shallow state','Error or width as % of the gap'),('Radiation scan','Maximum relative truncation error')]):
 x=35+410*i
 text(x,99,head,22,b=700);text(x,127,sub)
for x in [412,822]:line(x,84,x,450)
from math import log10
hs=[s.split('[') for s in Path('hierarchy.log').read_text().splitlines() if s.startswith('K,m,g,z,fraction,slope 8.')]
for j,h in enumerate(hs):
 p=float(h[4].split()[0])*100
 y=188+j*51
 text(35,y+5,['0.1','0.01','10⁻⁴','10⁻⁸'][j])
 line(105,y,105+p*1.15,y,blue,16)
 text(388,y+5,f'{p:.1f}%',15,blue,'end',700)
line(220,161,220,360,green,2)
text(220,151,'100%',14,green,'middle')
text(35,410,'Eight unit-charge multiplets',16,blue,b=700)
text(35,436,'Mass in tower units',15)
v=[];g=[]
for s in Path('scan.log').read_text().splitlines():
 if s.startswith('width fractions'):v.append(float(s.split()[-1])*100)
 if s.startswith('P,m,n 6 199 10'):g.append(float(s.split('[')[1].split()[0])*100)
g=[next(int(s[9])/1e7 for s in rows('pair/pair.log') if s[:7]==['score','10','26',n,'6','rad','199']) for n in ['4','2']]+g
px=lambda j:490+j*54
py=lambda v:369-88*v
for t in [0,.5,1,1.5,2]:
 y=py(t);line(480,y,784,y,green if t==1 else '#dce5e9');text(468,y+4,str(t),13,a='end')
for vs,col,label,x in [(v,blue,'Width',472),(g,red,'Gap error at P=6',590)]:
 curve([(px(j),py(t)) for j,t in enumerate(vs)],col)
 line(x,151,x+20,151,col,3);text(x+28,156,label,14)
for j,s in enumerate(['¼','½','⅔','¾','⅘','⅞']):text(px(j),394,s,17,a='middle')
text(630,435,'Light vector mass',16,blue,'middle',700)
xs=[s for s in rows('line.log') if s[0]=='gap,max'][:7]
xx=lambda j:900+j*46
yy=lambda t:189-31*log10(t)
for j in range(0,7,2):
 y=yy(10**(-j));line(884,y,1190,y,green if j==2 else '#dce5e9');text(876,y+4,['100%','1%','.01%','.0001%'][j//2],12,a='end')
for idx,col,label,x in [(-4,blue,'Propagator',863),(-2,red,'Stress',1042)]:
 curve([(xx(j),yy(float(s[idx]))) for j,s in enumerate(xs)],col)
 line(x,151,x+20,151,col,3);text(x+28,156,label,14)
for j in range(7):text(xx(j),402,str(2**(j+1)),13,a='middle')
text(1034,435,'Maximum scan gap',16,blue,'middle',700)
print('</svg>')
