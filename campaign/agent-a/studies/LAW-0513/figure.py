ink='#112e49'; teal='#007364'; red='#a3341f'; gray='#4c6373'; grid='#ccd8da'
z=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="570" font-family="DejaVu Sans,sans-serif"><title>Hubble-rate forecasts and residuals of 70 measured Cepheids.</title><rect width="1120" height="570" fill="#f9fbfa"/>']
def line(x,y,u,v,c=grid,w=1):
    z.append(f'<path d="M{x:.3f} {y:.3f}L{u:.3f} {v:.3f}" stroke="{c}" stroke-width="{w}"/>')
def label(x,y,s,size=14,c=ink,a='start',b=400):
    z.append(f'<text x="{x:.3f}" y="{y:.3f}" fill="{c}" font-size="{size}" font-weight="{b}" text-anchor="{a}">{s}</text>')
def dot(x,y,c,r):
    z.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
def curve(vals,c):
    pts=' '.join('%.3f,%.3f'%xy for xy in vals)
    z.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="3"/>')
from math import log10
from pathlib import Path
import numpy as np
from forecast import rows,rate,m
from math import hypot,sqrt
from scipy.special import polygamma
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from stellar import x,y,a
label(28,42,'Two tests of the predicted Hubble shift',26,b=700)
label(28,73,'The predicted rates sit low, and the same model broadens the stellar relation far too much.',17,gray)
line(634,100,634,526)
label(27,121,'Hubble rate by method',21,b=700)
label(660,121,'Cepheid brightness residuals',21,b=700)
dot(41,152,teal,5)
label(54,157,'Published central value ± 1 SE',14)
dot(355,152,red,5)
label(368,157,'Ideal model ± input SE',14)
label(660,157,'70 stars in the Large Magellanic Cloud',15,teal)
X=lambda h:193+(h-64)*38
for k in range(64,75,2):
    line(X(k),179,X(k),467)
    label(X(k),489,str(k),14,gray,'middle')
h,s=rate(.02166,hypot(.00015,.00011))
for i,(_,obs,e,bias) in enumerate(rows[:7]):
    name=['Ladder','Combined SHF','Local ΛCDM','Pure local','CMB–SHF','CMB','DESI + BBN'][i]
    Y=193+i*42
    label(27,Y+7,name,15)
    for val,se,hgt,c in [(obs,e,Y-5,teal),(h*m**bias,s*m**bias,Y+9,red)]:
        line(X(val-se),hgt,X(val+se),hgt,c,2.3)
        dot(X(val),hgt,c,4.6)
label(385,516,'km/s/Mpc',15,ink,'middle')
Y=lambda v:323-240*v
X=lambda p:723+(p+.25)*345
for t in [-.5,-.25,0,.25,.5]:
    line(718,Y(t),1078,Y(t),grid if t else gray)
    label(709,Y(t)+5,'%g'%t,14,gray,'end')
sd=a*sqrt(polygamma(1,6))
for t in [-sd,sd]:
    line(718,Y(t),1078,Y(t),red,2)
for i in range(5):
    label(X(.25*i-.25),489,'%g'%(.25*i+.75),14,gray,'middle')
for p,r in zip(x,y-y.mean()):dot(X(p),Y(r),teal,3.5)
label(896,516,'log₁₀ (period in days)',15,ink,'middle')
label(730,228,'Predicted ±1 SD   0.462 mag',14,red,b=700)
label(730,431,'Observed SD   0.086 mag',14,teal,b=700)
label(27,552,'SHF = sound-horizon-free. Summaries overlap. Model bands omit estimator errors. Stellar residuals use a fixed slope.',14,gray)
z.append('</svg>')
Path('test.svg').write_text('\n'.join(z)+'\n')
