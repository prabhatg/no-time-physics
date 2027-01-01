"""Loop prediction as wavelength is scanned. No observed points."""
from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):
    from law import closure,x
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 704" width="960" height="704"><rect width="960" height="704" fill="#f6f9fb"/><g font-family="Arial,sans-serif" fill="#193347">']
def label(u,v,t,size=15,anchor='start',fill='#193347'):
    out.append(f'<text x="{u}" y="{v}" font-size="{size}" text-anchor="{anchor}" fill="{fill}">{t}</text>')
def line(u,v,r,s,color='#d3dee5'):
    out.append(f'<path d="M{u} {v} L{r} {s}" stroke="{color}" stroke-width="1.5"/>')
X=lambda w:85+4*(w-8040)
Y=lambda y:214-400*y
label(45,36,'What a temperature-dependent cutoff would do to four line ratios',24)
label(45,65,'Predicted log contrast D   •   A fixed edge with an epoch-dependent rate stays at zero.',16)
for y in [-.3,-.15,0,.15,.3]:
    label(72,Y(y)+5,'%g'%y,14,'end')
    line(85,Y(y),885,Y(y),'#899eae' if y==0 else '#d3dee5')
for w in range(8040,8241,40):
    label(X(w),359,str(w),14,'middle')
for v,color in [(100,'#006e76'),(300,'#bd5d29')]:
    points=' '.join('%.1f,%.2f'%(X(8040+i/4),Y(closure(8040+i/4,v))) for i in range(801))
    out.append(f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="3"/>')
    label(710,109 if v==100 else 132,f'σ = {v} km/s',16,'start',color)
out.append(f'<circle cx="{X(x):.2f}" cy="{Y(closure(x,100)):.2f}" r="5" fill="#006e76"/>')
label(45,398,'Observed short wavelength x (Å)   •   Marker at 8185.90 Å is the frozen test location. Curves show predictions only.',15)
import json, numpy as np
label(45,452,'DESI DR1  /  Observed change in log blue-to-red ratio',22)
label(45,479,'Dots are individual sky regions. Bars are 99% Student intervals for each mean.',15)
def U(t):return 230+(t+.2)*1680
for v in [-.2,-.1,0,.1,.2]:
    line(U(v),502,U(v),627,'#718695' if not v else '#d3dee5')
    label(U(v),647,'%g'%v,14,'middle')
line(U(.15950688),504,U(.15950688),626,'#bd5d29')
label(U(.15950688)-8,518,'Predicted minimum +0.160',14,'end','#a44720')
records=[json.loads(r) for r in open('plates.jsonl')]
from scipy.stats import t as student
for j,name in enumerate(['Development','Validation']):
    y=545+60*j
    label(45,y+5,name,16)
    vals=[np.log(b[2]*a[5]/(b[5]*a[2])) for _,i,_,_,(a,b),_ in records if i%2==j]
    err=student.ppf(.995,len(vals)-1)*np.std(vals,ddof=1)/np.sqrt(len(vals))
    lo,hi=(round(np.mean(vals)-err,7),round(np.mean(vals)+err,7))
    for v in vals:
        out.append(f'<circle cx="{U(v):.2f}" cy="{y-13}" r="4" fill="#598499"/>')
    line(U(lo),y,U(hi),y,'#006e76')
    for v in [lo,hi]:line(U(v),y-6,U(v),y+6,'#006e76')
    out.append(f'<circle cx="{U(np.mean(vals)):.2f}" cy="{y}" r="6" fill="#006e76"/>')
label(45,683,'Conditional on independent regions and smooth continua. Shared survey or population biases are excluded from the bars.',14)
print('\n'.join(out+['</g></svg>']),file=open('test.svg','w'))
