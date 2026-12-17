"""Two scales, reported numbers only. No interpolated uncertainty bands."""
from pathlib import Path
from html import escape
lines=Path('scan/scan.log').read_text().splitlines()
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1050" height="396" viewBox="0 0 1050 396" role="img"><title>Two tests of universality</title><rect width="1050" height="396" fill="#f8fafc"/>']
dark='#142b41';red='#b54121';teal='#00756e';note='#445c72'
def label(x,y,s,n=15,c=dark,weight=400,align='start'):
    svg.append(f'<text x="{x}" y="{y}" fill="{c}" font-size="{n}" font-weight="{weight}" font-family="DejaVu Sans,sans-serif" text-anchor="{align}">{escape(str(s))}</text>')
def line(x,y,X,Y,c='#d5dfe5',w=1):
    svg.append(f'<path d="M{x},{y} L{X},{Y}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c,r=5):
    svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
label(28,36,'Force and curvature separate',22,dark,700)
label(28,65,'Flat reference / measured coefficient on 4⁴',15,note)
Y=lambda r:331-(r-1)*48
X=lambda m:67+(m-.06)*2500
for v in range(1,6):
    label(49,Y(v)+5,v,14,note,400,'end');line(60,Y(v),467,Y(v))
for i in [.08,.14,.2]:label(X(i),353,f'{i:.2f}',14,note,400,'middle')
for i,l in enumerate(lines):
    if 'quadratic fixedZ' not in l or l.startswith('.23'):continue
    x=X(float(l.split()[0]));z=lines[i+3].split()
    for j,c in [(4,red),(8,teal)]:
        y=float(z[j]);d=max(float(lines[i+k].split()[j+1]) for k in [4,5])
        line(x,Y(y-d),x,Y(y+d),c,2);dot(x,Y(y),c)
label(254,381,'Square mass',15,note,400,'middle')
for x,c,t in [(69,red,'Force'),(178,teal,'Curvature insertion')]:
    dot(x,99,c);label(x+14,104,t,15,c,600)
line(501,24,501,373)
label(535,36,'What lag data permit',22,dark,700)
label(535,65,'Axial response at real time one',15,note)
x=lambda q:560+q*1420
for i in range(4):
    j=x(i/10);line(j,98,j,331);label(j,353,'%.1f'%(i/10),14,note,400,'middle')
label(544,119,'Two positive impulse examples',15,dark,600)
for v in [.0701368,.2844388]:
    dot(x(v),153,red,6);label(x(v),178,'%.3f'%v,15,red,600,'middle')
label(544,226,'Filtered pulse bound for all positive spectra',15,dark,600)
line(x(.073046),261,x(.148277),261,teal,10)
for v in [.073046,.148277]:label(x(v),290,'%.3f'%v,15,teal,600,'middle')
label(544,381,'Conditional on the stated moment boxes',14,note)
print(''.join(svg)+'</svg>')
