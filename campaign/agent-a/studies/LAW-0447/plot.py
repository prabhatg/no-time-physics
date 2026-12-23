from pathlib import Path
import numpy as np
a=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 894 359" font-family="sans-serif" fill="#102c42"><title>Unwanted wave survival and the reciprocal coupling test</title><rect width="894" height="359" fill="#fff"/>']
def label(x,y,s,size=13,color='#102c42'):
    a.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" fill="{color}">{s}</text>')
def line(pts,col,dash='none'):
    a.append(f'<polyline fill="none" stroke-width="2.6" stroke="{col}" stroke-dasharray="{dash}" points="{" ".join(f"{x:.2f},{y:.2f}" for x,y in pts)}"/>')
blue,red='#056873','#b44318'
for j,t in enumerate(['Intensity after one wavelength','Resonance splitting / calibration']):
    L=61+440*j
    label(L+163,30,t,17)
    for i in range(5):
        y=247-i*47
        a.append(f'<path d="M{L} {y}h334" stroke="#cbd6df"/>')
        label(L-27,y+5,f'{i*25}%' if not j else f'{.5+i*.5:.1f}')
    for i in range(4):label(L+334*i/3,270,str(8*4**i) if not j else f'{1+.5*i:.1f}')
    label(L+166,297,'Wavelength in hops (log scale)' if not j else 'Wave number / reference')
    for m,col in enumerate([blue,red]):
        u=np.linspace(0,1,121)
        w=8*64**u
        val=247-188*(1-(1-m*.25)*np.sin(2*np.pi/w)**2)**w if not j else 247-94*(.5+1.5*m*u)
        line(zip(L+334*u,val),col,'6,4' if not m else 'none')
        for x,y in zip(L+334*u[::40],val[::40]):
            a.append(f'<circle cx="{x}" cy="{y}" r="3.7" fill="{col}"/>')
label(146,332,'Helicity 0',15,blue);label(301,332,'Helicity ±1',15,red)
label(579,332,'Metric work',15,blue);label(756,332,'Local curvature',15,red)
Path('response.svg').write_text('\n'.join(a+['</svg>','']))
