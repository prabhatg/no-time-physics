from math import log
from scipy.special import spence
out=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="510" viewBox="0 0 1100 510"><rect width="1100" height="510" fill="#f7fafc"/>']
ink='#132f49';teal='#00766e';blue='#2869b2';muted='#536780';rust='#bc5127'
def label(x,y,s,n=19,col=ink,b=400,anchor='start'):
 out.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{n}" font-weight="{b}" fill="{col}" text-anchor="{anchor}">{s}</text>')
def line(x,y,X,Y,col=muted,w=2):
 out.append(f'<path d="M{x} {y}L{X} {Y}" stroke="{col}" stroke-width="{w}"/>')
def dot(x,y,c=ink,r=6):
 out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
label(35,47,'Does the probe remember its launch?',29,ink,700)
label(35,83,'Compare the same events with and without a fresh preparation.',20,muted)
for x,s in [(165,'A   0'),(345,'B   pT'),(525,'C   T')]:
 label(x,141,s,17,muted,700,'middle');line(x,155,x,406,'#cfdae3')
for i,(s,a,b,col) in enumerate([('Through',165,525,blue),('Relay',165,345,teal),('Ramsey 1',165,525,blue),('Ramsey 2',165,345,teal),('Ramsey 3',345,525,teal)]):
 y=[187,237,307,347,387][i];label(35,y+6,s,18,col,700)
 line(a,y,b,y,col,5);dot(a,y,col);dot(b,y,col)
 if i==1:line(355,y,525,y,teal,5);dot(355,y,rust);dot(525,y,teal)
line(34,270,550,270,'#cfdae3')
label(35,448,'Link residual = through − both relay legs',18,ink,700)
label(35,479,'Clock residual = Ramsey 1 − 2 − 3',18,ink,700)
line(586,120,586,478,'#cfdae3')
label(630,140,'Predicted contrast variance',21,ink,700)
label(630,171,'Running mean, full bandwidth',18,muted)
for k in [0,.5,1]:
 y=410-190*k;line(673,y,1043,y,'#cfdae3');label(660,y+6,str(k),16,muted,400,'end')
for k in [0,.25,.5,.75,1]:
 x=673+370*k;label(x,436,str(k),16,muted,400,'middle')
label(860,478,'Fraction p before reset',18,ink,700,'middle')
def point(p):
 v=p*(log(p)**2+2*spence(p)) if p else 0.
 return (round(673+p*370,3),round(410-190*v,3))
pts=' '.join('%s,%s'%point(i/400) for i in range(401))
out.append(f'<polyline points="{pts}" stroke="{teal}" stroke-width="4" fill="none"/>')
for p in [.25,.5,.75]:dot(*point(p),blue)
label(771,208,'0.970',16,ink,700,'middle');label(872,243,'0.822',16,ink,700);label(965,313,'0.464',16,ink,700)
out.append('</svg>')
open('reset.svg','w').write('\n'.join(out)+'\n')
