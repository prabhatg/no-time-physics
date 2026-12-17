from pathlib import Path
from math import log10,sqrt,pi
import xml.etree.ElementTree as ET
a=['<svg width="1160" height="510" viewBox="0 0 1160 510" xmlns="http://www.w3.org/2000/svg"><rect width="1160" height="510" fill="#f9f9f6"/>']
ink='#142f42';sea='#007565';err='#b5462b';muted='#536778'
def label(x,y,s,t=15,c=ink,anchor='start',weight=400):
 a.append(f'<text x="{x}" y="{y}" fill="{c}" font-family="DejaVu Sans,sans-serif" font-size="{t}" font-weight="{weight}" text-anchor="{anchor}">{s}</text>')
def line(x,y,z,w,c='#cdd5d8',width=1):
 a.append(f'<path d="M {x} {y} L {z} {w}" stroke-width="{width}" stroke="{c}"/>')
def dot(x,y,c):
 a.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}"/>')
label(40,45,'LAW-0170    /    What a single calibration leaves open',25,ink,weight=700)
label(40,76,'Conditional tests of conserved stress and transverse photons',16,muted)
line(40,95,1110,95)
label(35,135,'Gravity across two scales',20,ink,weight=700)
label(35,162,'Lower bound on rms potential for one band of count power',14,muted)
label(622,135,'Two probes at half a wavelength',20,ink,weight=700)
label(622,162,'Normalized cross spectrum at 17.845 MHz and 8.40 m',14,muted)
X=lambda r:103+142*log10(r)
Y=lambda v:399-65*(log10(v)+2)
c=1/(sqrt(2)*pi*8*sqrt(54))
assert abs(c-.003828672885)<1e-12
for y in [.01,.1,1,10]:
 line(110,Y(y),535,Y(y),err if y==1 else '#cdd5d8')
 label(95,Y(y)+5,str(y),14,ink,'end')
line(X(2),Y(c*2),X(1000),Y(c*1000),sea,3)
for r in (2,10,100,1000):
 dot(X(r),Y(c*r),sea);label(X(r),438,str(r),15,ink,'middle')
dot(X(1/c),Y(1),err)
label(122,Y(1)-10,'Unity at Q/K = 261.2',15,err)
label(308,469,'Wavenumber ratio Q/K',15,muted,'middle')
Y=lambda v:364-155*v
for y in [-.25,0,.25,.5,.75,1]:
 line(686,Y(y),1110,Y(y),ink if y==0 else '#cdd5d8')
 label(671,Y(y)+5,str(y),14,ink,'end')
for x,s,r,q in [(793,'Longitudinal',3/pi**2,1),(1002,'Transverse',-3/(2*pi**2),0)]:
 for dx,v,col in [(-22,r,sea),(22,q,err)]:
  line(x+dx,Y(0),x+dx,Y(v),col,14);dot(x+dx,Y(v),col)
 label(x,436,s,14,ink,'middle')
label(737,471,'Isotropic',15,sea,weight=700)
label(913,471,'Six directions',15,err,weight=700)
a.append('</svg>')
ET.fromstring(''.join(a))
Path('bands.svg').write_text('\n'.join(a)+'\n')
