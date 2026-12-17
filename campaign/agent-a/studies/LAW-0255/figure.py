import numpy as np
from pathlib import Path
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 425" role="img"><title>First return forecasts and conditional abundance</title><rect width="940" height="425" fill="white"/><g font-family="sans-serif" fill="#152e42">')
def label(x,y,t,s=14,c='#152e42',anchor='start'):
 print(f'<text x="{x}" y="{y}" fill="{c}" font-size="{s}" text-anchor="{anchor}">{t}</text>')
def line(points,c,w=1):
 print('<polyline points="'+' '.join(f'{x:.2f},{y:.2f}' for x,y in points)+f'" fill="none" stroke="{c}" stroke-width="{w}"/>')
teal,orange,blue,grey='#007565','#ad4b17','#44579b','#dae0e4'
label(20,31,'First descent through the well',21)
label(20,56,'Absolute relative error in the local loss (%)')
label(508,31,'Conditional dark matter abundance',21)
label(508,56,'Cold energy per entropy / target at B*')
for a in [0,1,2,3,4]:
 y=310-a*54
 line([(60,y),(417,y)],grey)
 label(50,y+5,str(a),14,anchor='end')
data=[s.split() for s in Path('spread.log').read_text().splitlines()[1:7]]
for i,row in enumerate(data):
 x=91+i*58
 label(x,334,str(262+i),14,anchor='middle')
 if i==5:
  label(x,292,'n/a',14,anchor='middle')
  continue
 for j,(col,c) in enumerate(zip([13,18,23],[orange,blue,teal])):
  h=abs(float(row[col]))*5400
  line([(x+12*(j-1),310),(x+12*(j-1),310-h)],c,10)
label(55,365,'Fixed curvature',14,orange)
label(185,365,'Spherical',14,blue)
label(287,365,'Three axes',14,teal)
label(20,399,'Seed 267 left the patch. Recovery scored separately.')
X=lambda g:556+(np.log10(g)+1)*83
Y=lambda a:310-120*a
for a in [0,.5,1,1.5]:
 line([(556,Y(a)),(888,Y(a))],grey if a!=1 else '#394346',1 if a!=1 else 1.6)
 label(545,Y(a)+5,str(a),14,anchor='end')
for g in [.1,1,10,100,1000]:label(X(g),334,str(g),14,anchor='middle')
for name,sk,c in [('rates',1,teal),('cascade',0,orange)]:
 a=np.loadtxt('life/'+name+'.log',skiprows=sk)
 line([(X(abs(r[1])),Y(r[7])) for r in a if r[0]==1 and abs(r[1])<=1000],c,2.7)
label(559,365,'One stage',14,teal)
label(672,365,'Two stages',14,orange)
label(836,365,'Γ / m',15)
label(508,399,'Equal mean lifetime at each rate. Central plasma model.')
print('</g></svg>')
