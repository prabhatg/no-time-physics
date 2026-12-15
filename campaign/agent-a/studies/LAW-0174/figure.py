from pathlib import Path
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from strain import response,pi
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1020" height="570" viewBox="0 0 1020 570" role="img" aria-label="Differential area-count ruler response to a prescribed weak plane wave">','<rect width="1020" height="570" fill="#f8f8f5"/>']
def text(x,y,s,size=16,color='#163045',bold=400):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-family="sans-serif" font-weight="{bold}" fill="{color}">{s}</text>')
def path(d,col,w=1):
    svg.append(f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none"/>')
def X(x):return 80+218*x
def Y(y):return 291-y*145
text(33,37,'What does a ruler made from common events measure?',27,bold=700)
text(33,68,'Change in the log ratio of orthogonal arms per unit of applied plus strain, separation / duration = 0.4')
for i in [-1,-.5,0,.5,1]:
    text(31,Y(i)+5,str(i))
    path(f'M80 {Y(i)} H952','#c6d0d3' if i else '#53616a',2 if i==0 else 1)
for i in range(5):
    text(X(i)-5,492,str(i))
    path(f'M{X(i)} 120 V466','#d2ddde')
xy=[(i/40,response(i*pi/40,48)) for i in range(161)]
for j,c in enumerate(['#006a61','#ad442b']):
    path('M'+' L'.join('%.2f %.2f'%(X(i),Y(v-j)) for i,v in xy),c,3)
    a=48+440*j
    path(f'M{a} 97 h36',c,4)
    text(a+48,103,['Freely falling marks','Fixed proper separation at the screen'][j],16,c,600)
x=X(1.930124922)
path(f'M{x} 198 V291','#5f487f',1.5)
svg.append(f'<circle cx="{x}" cy="291" r="5" fill="#5f487f"/>')
text(x+12,202,'Zero response at 1.9301 cycles',16,'#5f487f',600)
text(365,523,'Wave cycles across the full diamond duration',16)
text(31,552,'Conditional continuum prediction for this count estimator. The input metric and arm orientations are supplied.',15)
Path('strain.svg').write_text('\n'.join(svg+['</svg>','']))
