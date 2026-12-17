"""Plot the finite compressible example and two distinct scalar tests."""
import math
rows=[row.split() for row in open('core.log') if row.startswith('k T b,')]
central=[(float(e[8]),float(e[11])) for e in rows if e[7]=='4']
pole=[(float(e[2]),float(e[-2])) for e in map(str.split,open('tide/tide.log')) if e[:2]==['poles','4']]
assert len(central)==5 and len(pole)==4 and central[2][1]<0
print('<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="440" viewBox="0 0 1000 440"><title>Quartic repair fails two scalar tests</title><rect width="100%" height="100%" fill="#f8faf8"/><g font-family="DejaVu Sans, sans-serif" fill="#142f40">')
def txt(x,y,msg,size=15,align='start',fill='#142f40',weight='normal'):
    print(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{align}" fill="{fill}" font-weight="{weight}">{msg}</text>')
def line(x,y,z,w,color='#dae1e1'):
    print(f'<path d="M{x},{y} L{z},{w}" fill="none" stroke="{color}"/>')
txt(43,43,'A radial force fit misses two failures',27,weight='bold')
txt(43,74,'Quartic interaction (k = 4)    /    leading weak-field limit    /    separate local backgrounds',16)
for i in range(2):
    x0=88+i*485
    txt(x0-45,116,['Inside a smooth core','Outside the source'][i],18,weight='bold')
    txt(x0-45,141,['Minimum kinetic eigenvalue divided by 1 + T','Angular growth rate divided by hub wave number'][i],14)
    def X(t):return x0+365*(math.log10(t)+1)/4
    def Y(y):return 332-166*(y+100)/110 if not i else 332-166*y/4.3
    for u in ([-100,-75,-50,-25,0] if not i else [0,1,2,3,4]):
        line(x0,Y(u),x0+365,Y(u),'#667a84' if not u else '#d9e3e4')
        txt(x0-12,Y(u)+5,u,13,'end')
    for t in [.1,1,10,100,1000]:txt(X(t),355,t,14,'middle')
    for t,z in (central if not i else pole):
        value=z if i else z/(1+t)
        xx,yy=X(t),Y(value)
        color='#b34329' if i or value<0 else '#006c67'
        line(xx,yy,xx,Y(0),color)
        print(f'<circle cx="{xx}" cy="{yy}" r="5" fill="{color}"/>')
        txt(xx+(0 if not i else -6),yy+(-10 if i==0 and value<0 or i and t<1000 else 20),f'{value:.3g}',13,'end' if t==1000 else 'middle',color)
    txt(x0+182,384,'Mean load T   ·   log scale',14,'middle')
txt(43,419,'Red points indicate negative kinetic energy or a growing mode. The numerical tests sample different loads.',14)
print('</g></svg>')
