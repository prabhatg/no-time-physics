"""Table 3 third-order summaries and bias sensitivity, deterministic SVG."""
from score import eta,bf
from math import sqrt,log
import csv
rows=[a for a in csv.DictReader(open('table3.csv')) if a['order']=='3']
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="515" viewBox="0 0 1120 515">',
   '<rect width="1120" height="515" fill="#f7f9fc"/>']
ink='#19344d';green='#007565';red='#b04220'
def label(x,y,t,size=16,c=ink,bold=400):
    s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans" font-weight="{bold}" font-size="{size}" fill="{c}">{t}</text>')
def path(xy,c,width=1):
    d=' L'.join('%.3f %.3f'%pt for pt in xy)
    s.append(f'<path d="M{d}" fill="none" stroke="{c}" stroke-width="{width}"/>')
def line(x,y,a,b,c='#d4e0ea',width=1):path([(x,y),(a,b)],c,width)
label(30,44,'Opening a third path   /   predicted and observed interference',25,ink,700)
label(30,80,'Kauten et al. (2017), Table 3    •    corrected means with one standard error    •    no pooling',17)
label(34,135,'Third-order contrast  (× 10⁻³)',20,ink,700)
X=lambda x:397+90*x
for x in [-2,-1,0,1,2]:
    line(X(x),175,X(x),370,ink if x==0 else '#d4e0ea')
    label(X(x)-7,394,str(x))
line(X(-eta*1000),175,X(-eta*1000),370,red,2)
label(147,163,'Fixed rule',15,red,700);label(373,163,'Zero',15)
for i,t in enumerate(['Laser','Unheralded','Heralded']):
    y=212+65*i
    label(32,y+5,t,16)
    r=rows[i];m=float(r['corrected_kappa'])*1000;d=float(r['standard_error'])*1000
    line(X(m-d),y,X(m+d),y,green,4)
    for v in [m-d,m+d]:line(X(v),y-10,X(v),y+10,green,2)
    s.append(f'<circle cx="{X(m):.3f}" cy="{y}" r="5" fill="{green}"/>')
label(646,135,'How much additional bias matters?',19,ink,700)
Y=lambda d:369-92*log(d,10)
U=lambda d:695+12*d
for j in [1,2,5,10,20,50,100]:
    line(695,Y(j),1055,Y(j))
    label(655,Y(j)+5,str(j))
for k in [0,5,10,15,20,25,30]:label(U(k)-6,394,str(k),14)
line(695,Y(2.576),1055,Y(2.576),red,1.8)
label(732,Y(2.576)-5,'1% cutoff',14,red,700)
label(651,161,'Distance from prediction (standard errors)',15)
path([(U(t/10),Y(eta/3.1e-5/sqrt(1+(t/10)**2))) for t in range(301)],green,3)
# Label the primary comparison.
label(825,208,'67.8 at zero',15,green,700)
label(825,228,'extra bias',15,green,700)

label(673,423,'Extra bias SD / reported laser error',15)
label(34,462,'The laser measurement rejects the fixed rule under the stated transfer. Heralded photons alone have low power.',16,ink)
label(34,491,'The right panel adds a zero-mean Gaussian offset. This is a sensitivity check, not a measured error budget.',15)
open('load.svg','w').write('\n'.join(s+['</svg>'])+'\n')
