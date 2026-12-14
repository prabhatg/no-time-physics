"""Generate the comparison directly from the interval log. Pixel positions rounded."""
from fractions import Fraction as F
import re
from pathlib import Path
def get(field):
 l=next(line for line in Path('roll.log').read_text().split('cells,iterations')[-1].splitlines() if line.startswith(field+' ['))
 a,b,e=map(int,re.findall(r'\[(\d+),(\d+)\]e-(\d+)',l)[0])
 return F(a+b,2*10**e)
blue='#172e45';green='#007569';orange='#a44325';gray='#516378'
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 485" width="1000" height="485" role="img" aria-label="Retrospective polarization comparisons and trial redshift predictions"><rect width="100%" height="100%" fill="#faf9f5"/><g font-family="sans-serif">']
def text(x,y,s,c=blue,size=16,weight=400):
 svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{c}">{s}</text>')
def line(x,y,u,v,c=gray,w=1):
 svg.append(f'<path d="M{x} {y}L{u} {v}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):
 svg.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>')
text(30,39,'Rotation depends on the calibration',blue,25,700)
text(30,69,'Reported central values and quoted errors in degrees. The two analyses share data.',gray)
def X(b):return 410+round(1000*b)
for i in range(-1,6):
 x=X(F(i,10));line(x,93,x,210,blue if i==0 else '#c6cfd1')
 text(x-13,235,['−0.1','0','0.1','0.2','0.3','0.4','0.5'][i+1],gray)
for i,(n,b,e) in enumerate([('Minami &amp; Komatsu','0.35','0.14'),('ACT transfer to Planck','0.05','0.12')]):
 y=123+i*60;text(30,y+6,n)
 a,l,r=X(F(b)),X(F(b)-F(e)),X(F(b)+F(e))
 line(l,y,r,y,orange,3);dot(a,y,orange)
 for j in [l,r]:line(j,y-7,j,y+7,orange,2)
j=X(get('beta degrees z=1099'))
line(j,93,j,210,green,3)
text(30,276,'Aligned bicubic ≈ 0°',blue,16,600)
text(322,276,'Photon-only trial ≈ 0.00950°',green,16,600)
line(30,298,970,298,'#c6cfd1')
text(30,333,'Conditional trial by emission redshift',blue,21,700)
for i,z in enumerate([1,7,1099]):
 f=get('beta degrees z='+str(z))
 y=365+40*i
 text(30,y+5,'z = '+str(z));end=150+round(f*68000)
 line(150,y,end,y,green,14)
 text(end+15,y+5,'0.'+str(round(f*10**6)).zfill(6)+'°',blue,16,600)
Path('angle.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n')
