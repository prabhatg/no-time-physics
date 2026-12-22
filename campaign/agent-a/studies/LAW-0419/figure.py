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
label(35,46,'The effect of a pulse after the fluctuations stop overlapping',27,ink,700)
label(35,83,'Vacuum predictions for a reciprocal oscillator bath',19,muted)
label(35,135,'1   Drive and read the same filter',21,ink,700)
label(35,167,'Response divided by the phase scale K',17,muted)
label(35,218,'Through probe',18,blue,700)
line(43,250,457,250,blue,14)
label(43,284,'+0.326737',21,blue,700)
label(35,346,'Long minus two fresh probes',18,rust,700)
line(39.55,379,43,379,rust,14)
label(43,415,'−0.002720',21,rust,700)
line(43,235,43,265,ink,1);line(43,364,43,394,ink,1)
label(35,474,'Delay 2T, birth window 0.05T, midpoint split',16,muted)
line(505,115,505,478,'#cedae4')
label(545,135,'2   Limit on shared fluctuations',21,ink,700)
label(545,167,'Upper bound on absolute correlation',17,muted)
X=lambda r:635+400*log(r/2,2)/3
Y=lambda x:200-49*log10(x)
def limit(r):
 u=.85*(r-1)
 a=sqrt(2/5)/(6*pi*u**2.5)
 b=a/(r-1-u)+sqrt(2/7)/(2*pi*u**3.5)
 return sqrt(a*b)
for i in range(5):
 y=Y(10**(-i)); line(635,y,1035,y,'#cedae4',1)
 label(622,y+6,str(10**(-i)),15,muted,400,'end')
for r in [2,4,8,16]:
 x=X(r); label(x,444,str(r),16,ink,400,'middle')
pts=' '.join('%.2f,%.2f'%(X(2+i*.1),Y(limit(2+i*.1))) for i in range(141))
out.append(f'<polyline points="{pts}" stroke="{teal}" stroke-width="4" fill="none"/>')
dot(X(4),Y(limit(4)),teal)
label(X(4)+14,Y(limit(4))-8,'0.00580 at 4',17,teal,700)
label(832,477,'Clock separation R / (cT)',17,muted,400,'middle')
out.append('</svg>')
open('response.svg','w').write('\n'.join(out)+'\n')
