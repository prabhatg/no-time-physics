rows={2:[],4:[]}
for line in open('coupled.log'):
 if line.startswith('ticks 199'):
  t,j,i,z,_,_,_,_,a,b,*_=map(int,line.split()[1:])
  if i==1:rows[j].append((z*4,a/1e10,b/1e10))
for line in open('window.log'):
 if line.startswith('test 199'):
  w=line.split();rows[int(w[2])].append((round(100*float(w[3][1:])),int(w[-2])/1e10,int(w[-1])/1e10))
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 405" font-family="sans-serif" fill="#172d43">')
print('<rect width="850" height="405" fill="#fafbfe"/>')
def label(x,y,s,size=15,color='#172d43',a='start'):
 print(f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{a}" font-size="{size}">{s}</text>')
def line(x,y,u,v,c='#d4dce4',w=1):
 print(f'<path d="M{x} {y} L{u} {v}" stroke="{c}" stroke-width="{w}"/>')
label(30,34,'Shallow resonance width as a percentage of the binding gap',23)
label(30,62,'Unit Yukawa coupling, U = 20, m = 1.99   •   Elastic and real radiation included',16)
def Y(v):return round(320-450*(v-.8),3)
for k in range(8,14):
 y=Y(k/10);line(95,y,775,y,'#354154' if k==10 else '#d4dce4',2 if k==10 else 1)
 label(78,y+5,'%.1f%%'%(k/10),15,a='end')
label(785,Y(1)+5,'gate',14)
for j,c in [(2,'#005f83'),(4,'#ab4326')]:
 for k,a,b in sorted(rows[j]):
  x=115+k*88
  if j==2:label(x,355,'%.2f'%(k/100),15,a='middle')
  line(x-6,Y(a),x+6,Y(a),c,2);line(x-6,Y(b),x+6,Y(b),c,2)
  line(x,Y(a),x,Y(b),c,3)
  label(x+10,Y((a+b)/2)+4,'%.3f'%((a+b)/2),13,c)
 label(760,Y((a+b)/2)+4,'μ = '+str(1/j),15,c)
label(425,388,'Source kinetic coefficient Z    •    Bars enclose certified model values',16,a='middle')
print('</svg>')
