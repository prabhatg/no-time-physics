from pathlib import Path
import numpy as np
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="440" viewBox="0 0 1000 440"><rect width="1000" height="440" fill="#fbfbf8"/>']
def label(x,y,value,size=15,color='#172f42',anchor='start',weight=400):
    s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{value}</text>')
def line(x1,y1,x2,y2,color='#d0d8dc',w=1):
    s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}"/>')
def curve(x,y,color):
    pts=' '.join(f'{u:.3f},{v:.3f}' for u,v in zip(x,y))
    s.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="3" fill="none"/>')
label(28,36,'Two spectra fit the axial records and predict different pulse responses',23,weight=700)
for x,c,v in [(34,'#006b78','Equal threshold ratio, R = 1'),(398,'#b8461c','Split threshold ratio, R = 0.806')]:
    line(x,66,x+25,66,c,3)
    label(x+35,71,v,16,c)
tab=Path('matrix.log').read_text().split('shell ')[1:3]
for j in [0,1]:
    x0=76+491*j
    scale=[.20,.4][j]
    label(x0-6,111,['Thermal correlator, fitted predictions','Retarded response, unmeasured'][j],17,weight=700)
    for i in range(5):
        y=336-49*i
        line(x0,y,x0+389,y)
        label(x0-10,y+5,f'{i*scale/4:.2f}',14,anchor='end')
    for i in range(7):
        u=x0+389*i/6
        label(u,358,str(i) if not j else f'{i/3:.2f}',13,anchor='middle')
    label(x0+194,387,['Euclidean separation','Real time in assumed transfer units'][j],15,anchor='middle')
    for k,case in enumerate(tab):
        v=np.array([list(map(float,r.split()[4:])) for r in case.splitlines()[2:]])
        E=v[:,0];w=v[:,1]**2*v[:,3]
        t=np.linspace(0,2 if j else 6,401)
        a=2*(w*np.tanh(6*E))@np.sin(np.outer(E,t)) if j else (w/np.cosh(6*E))@np.cosh(np.outer(E,6-t))
        curve(x0+t*389/t[-1],336-a*196/scale,['#006b78','#b8461c'][k])
label(28,423,'Only integer separations were tested. Both curves use the same charged thresholds and different field spectra.',15)
Path('response.svg').write_text('\n'.join(s+['</svg>'])+'\n')
