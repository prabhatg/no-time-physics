from math import log
from math import pi,sqrt,log10
out=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="510" viewBox="0 0 1100 510"><rect width="1100" height="510" fill="#f7fafc"/>']
ink='#132f49';teal='#00766e';blue='#2869b2';muted='#536780';rust='#bc5127'
def label(x,y,s,n=19,col=ink,b=400,anchor='start'):
 out.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{n}" font-weight="{b}" fill="{col}" text-anchor="{anchor}">{s}</text>')
def line(x,y,X,Y,col=muted,w=2):
 out.append(f'<path d="M{x} {y}L{X} {Y}" stroke="{col}" stroke-width="{w}"/>')
def dot(x,y,c=ink,r=6):
 out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
from math import exp
label(34,48,'Can two clocks predict a gravitational force difference?',29,ink,700)
label(34,86,'Matched scalar response in vacuum   /   synthetic tests with the same short-range calibration',18,muted)
line(498,115,498,478,'#cfdae3')
label(34,141,'1   Compare the same sites',21,ink,700)
label(34,177,'Read fluctuations with the source away.',17,muted)
line(92,386,351,386,muted);line(92,386,351,215,muted)
line(351,215,351,386,teal,3)
for y,t,w in [(215,'B',48),(386,'A',111)]:
 dot(351,y,teal,9);label(373,y+7,t,20,teal,700)
 x=330-w;line(330,y-19,x,y-19,blue,4)
 line(x,y-19,x+9,y-12,blue,4);line(x,y-19,x+9,y-26,blue,4)
dot(92,386,ink,13)
label(57,427,'Source',18,ink,700)
label(211,413,'r',19,muted)
label(368,307,'s = r',17,teal)
label(35,471,'Then compare the two inward x forces.',17,muted)
label(535,141,'2   Double the geometry and subtract',21,ink,700)
label(535,177,'Force change after inverse-square rescaling',17,muted)
for i in range(4):
 y=398-i*63;line(605,y,1054,y,'#cfdae3',1);label(594,y+6,'%.1f'%(i/10),15,muted,400,'end')
def X(t):return 605+449*t/10
def Y(v):return 398-630*v
def f(u):return (1+u)*exp(-u)
def force(t):return (f(t)-f(t*sqrt(2))/sqrt(8))
pts=' '.join('%.2f,%.2f'%(X(t),Y((force(t)-force(2*t))/f(t/2))) for t in [i/50 for i in range(501)])
out.append(f'<polyline points="{pts}" stroke="{blue}" stroke-width="3" fill="none"/>')
for row in open('reader.log').readlines()[1:6]:
 t,_,_,delta=map(float,row.split()[:4]);dot(X(t),Y(delta),rust,5)
for i in [0,2,4,6,8,10]:label(X(i),422,str(i),15,muted,400,'middle')
label(814,448,'Inverse range × near distance',16,ink,400,'middle')
line(588,478,620,478,blue,3);label(628,484,'Static force law',16,ink)
dot(786,478,rust,5);label(800,484,'Clock spectrum prediction',16,ink)
out.append('</svg>')
open('transfer.svg','w').write('\n'.join(out)+'\n')
