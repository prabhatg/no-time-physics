import re
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 436" fill="#112c40" font-family="sans-serif">')
def txt(x,y,s,size=15,c='#112c40',a='start'):
 print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{a}">{s}</text>')
def line(x,y,X,Y,c='#d4dde3',w=1):
 print(f'<path d="M{x} {y} L{X} {Y}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):
 print(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}"/>')
print('<rect width="900" height="436" fill="#f8fafc"/>')
txt(28,36,'How much of the photon kinetic term must come from elsewhere?',23)
txt(28,63,'Five extra unit-charge multiplets with a common mass and a fixed photon stress budget',16)
cols=['#04667a','#ac481c']
for i,s in enumerate(['Charge calibration only','Magnetic log also matched']):
 x=110+i*310
 dot(x,99,cols[i]);txt(x+12,105,s,16,cols[i])
def X(x):return 87+715*x
def Y(y):return 342-(y-50)*2.68
for v in [50,75,100,125]:
 line(87,Y(v),813,Y(v),'#97a7b0' if v==100 else '#d5dfe6',1.6 if v==100 else 1)
 txt(72,Y(v)+5,v,15,a='end')
txt(24,128,'GeV',14)
for v in [0,.2,.4,.6,.8,1]:
 line(X(v),Y(50),X(v),Y(50)+6,'#556477')
 txt(X(v),Y(50)+24,'%.1f%%'%v,14,a='middle')
vals=[[],[]]
for s in open('stability.log'):
 if s.startswith('case 5'):
  i=int(s.split()[2])
  v,m=[float(x) for x in re.findall(r'\[([0-9.e+-]+) ',s)[:2]]
  vals[i].append((v*100,m))
for j,c in enumerate(cols):
 a=sorted(vals[j])
 for i,(v,m) in enumerate(a):
  x=X(v);y=Y(m)
  if i:line(X(a[i-1][0]),Y(a[i-1][1]),x,y,c,2 if j else 6)
  dot(x,y,c)
  if j and i:txt(x+8,y-12,'%.2f'%m,15,c)
txt(100,284,'54.40 at 0.01%',15,cols[1])
line(118,288,95,Y(54.4)-8,cols[1])
txt(447,398,'Independently supplied fraction of the soft kinetic coefficient',17,a='middle')
txt(447,422,'Points are certified fits. Lines guide the eye. The two charge assignments nearly coincide.',14,'#42596c','middle')
print('</svg>')
