"""Log scale of trace upper bounds and sensitivity, last nuclear map."""
from math import log10,pi,exp
from model import pref,terms,alpha,ns,rs,hc,ga,mn,F,P,np
a=np.array([-.9,-.638,.175])
d=.07
C=(ga*mn*hc/(F*P))**2/(4*pi)
ub=abs(pref(a))*2*C*(4/d)**4*exp(-4)/d
bound=abs(pref(a))*alpha*3/rs**3
sig=abs(terms(.1,.1,1e-10,a)[2])
data=[('Any phase scale, 7 cm gap',ub,'4.41 × 10⁻¹⁷'),
      ('Fixed scale, density ceiling',bound,'1.29 × 10⁻⁹'),
      ('Solar cap at 10 cm range',sig*1.89e-6**2/(4*pi*1e-10),'2.88 × 10⁻⁵'),
      ('Artificial test at 10 cm range',sig,'0.0101'),
      ('99% detection target',.550234787,'0.5502')]
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="435" viewBox="0 0 1000 435">',
   '<rect width="1000" height="435" fill="#f6f8fc"/>']
def label(x,y,t,size=17,c='#182f46',bold=400):
    s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans" font-weight="{bold}" font-size="{size}" fill="{c}">{t}</text>')
def line(x,y,xx,yy,c,width=1):
    s.append(f'<path d="M{x} {y} L{xx} {yy}" stroke="{c}" stroke-width="{width}"/>')
label(26,39,'Which three-species signals could be detected?',26,bold=700)
label(26,70,'Absolute trace in nHz    /    logarithmic axis    /    assumed 0.1 nHz standard error',17)
for i in range(-18,1,3):
    x=307+29*(18+i)
    line(x,92,x,348,'#d5dee7')
    label(x-15,374,'1' if i==0 else f'1e{i}',14)
for i,(title,value,num) in enumerate(data):
    y=119+52*i
    color=['#006b71','#006b71','#54648c','#54648c','#ab4413'][i]
    label(26,y+6,title,17)
    x=307+29*(18+log10(value))
    line(307,y,round(x,3),y,color,4)
    s.append(f'<circle cx="{x:.3f}" cy="{y}" r="7" fill="{color}"/>')
    label(853,y+6,num,17,color,700)
label(26,413,'The first three rows are bounds under different assumptions. No measured signal is plotted.',16)
open('load.svg','w').write('\n'.join(s+['</svg>'])+'\n')
