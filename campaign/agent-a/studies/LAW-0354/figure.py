"""Display stored bounds and separate order tests. No smoothing of data."""
import csv,math
s=['<svg xmlns="http://www.w3.org/2000/svg" width="984" height="462" viewBox="0 0 984 462" font-family="DejaVu Sans, sans-serif" fill="#15334b"><rect width="100%" height="100%" fill="#fafbf8"/>']
def text(x,y,t,f=14,a='start',c='#15334b',b=400):
    s.append(f'<text x="{x}" y="{y}" font-size="{f}" text-anchor="{a}" font-weight="{b}" fill="{c}">{t}</text>')
def line(x,y,X,Y,c='#d6dfde',w=1):
    s.append(f'<path d="M{x} {y}L{X} {Y}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):
    s.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}"/>')
teal='#087669';red='#ac4422'
text(34,40,'Two ways to test the same vacuum',26,b=700)
text(34,71,'Source fluctuations depend on the state. Spectral bounds also depend on the measurement range.',15)
text(34,119,'RMS after doubling both windows',18,b=700)
text(34,144,'Fraction of the initial reading',14)
for q in [0,.125,.25]:
    x=231+840*q
    line(x,178,x,341)
    text(x,364,str(q),13,'middle')
for i,(label,q) in enumerate([('Conformal vacuum',1/16),('Null improvement',1/8),('Scalar gradient',1/4),('White source',1/4)]):
    y=190+i*44
    text(34,y+5,label)
    line(231,y,q*840+231,y,teal if i<2 else red,8)
    dot(q*840+231,y,teal if i<2 else red)
text(34,407,'The lower two tie here. Doubling only time gives',14)
text(34,429,'RMS ratios 0.40 and 0.71, respectively.',14)
line(488,108,488,435)
text(520,119,'Finite range and the vacuum difference',18,b=700)
text(520,144,'Uniform three-site cycle, divided by exact energy',14)
X=lambda v:round(674+940*(v-.8),2)
for t in [.8,.9,1,1.05]:
    line(X(t),178,X(t),341,teal if t==1 else '#d6dfde')
    text(X(t),364,str(t),13,'middle')
for i,r in enumerate(list(csv.DictReader(open('bands.csv')))[:3]):
    y=198+i*63
    a,b=[X(float(r[k])/float(r['rho_log'])) for k in ['low','high']]
    text(521,y+5,r['factor']+' × threshold')
    line(a,y,b,y,teal,4);line(a,y-9,a,y+9,teal,2);line(b,y-9,b,y+9,teal,2)
text(520,407,'Intervals bound the omitted spectral tail. They',14)
text(520,429,'assume exact gains and a complete list of fields.',14)
open('tests.svg','w').write('\n'.join(s+['</svg>'])+'\n')
