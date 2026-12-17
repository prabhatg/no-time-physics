"""Central spectra in the two stated approximations. No detector calibration."""
import contextlib,io,math
with contextlib.redirect_stdout(io.StringIO()):
    from tail import *
from pathlib import Path
x=lambda f:85+(math.log10(f)+3)*76
y=lambda a:100+(-21-math.log10(a))*16
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1040 545" font-family="sans-serif"><rect width="100%" height="100%" fill="#fafaf6"/>']
def label(a,b,t,s=14,c='#21334c',anchor='start'):
    out.append(f'<text x="{a}" y="{b}" font-size="{s}" text-anchor="{anchor}" fill="{c}">{t}</text>')
def line(a,b,d,e,c='#d7deda',w=1):
    out.append(f'<path d="M{a} {b} L{d} {e}" stroke="{c}" stroke-width="{w}"/>')
label(36,34,'Two sources of gravitational strain from the same scalar clock',24)
label(36,62,'Conditional one-sided amplitude  ·  Hz⁻¹ᐟ²  ·  incident tensor power before instrument response',16)
for i in range(22,44,4):
    yy=y(10**-i)
    line(85,yy,921,yy)
    label(73,yy+5,'1e−%d'%i,14,anchor='end')
for i in range(-3,9):
    xx=x(10**i)
    line(xx,100,xx,446)
    label(xx,467,'1e%d'%i,13,anchor='middle')
for j,f in enumerate([.003,100,2e6,17.845e6]):
    xx=x(f)
    line(xx,101,xx,446,'#909e9b')
    label(xx+6,111+18*(j%2),['LPF','LIGO','2 MHz','17.845 MHz'][j],13)
for lo,hi,color,width in [(-3,math.log10(124651.5),'#075879',3),(math.log10(124651.5),math.log10(828000),'#8e9eb3',2),(math.log10(1340),8,'#ba501c',3)]:
    pts=[]
    for i in range(221):
        f=10**(lo+i*(hi-lo)/220)
        value=spec(A(str(f)))[2] if width==2 or lo==-3 else shd(A(str(f)))
        pts.append('%.2f,%.2f'%(x(f),y(float(value)**.5)))
    out.append(f'<polyline points="{" ".join(pts)}" stroke="{color}" fill="none" stroke-width="{width}"/>')
label(218,158,'Inflationary exit',16,'#075879')
label(494,388,'Isolated decays',16,'#ba501c')
label(490,494,'Frequency today (Hz)',15,anchor='middle')
label(36,525,'Gray segment beyond the dust consistency screen. Mode exit ends near 0.83 MHz. Plasma effects remain open.',15)
Path('spectra.svg').write_text('\n'.join(out+['</svg>'])+'\n')
