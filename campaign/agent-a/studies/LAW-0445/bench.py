"""Exploratory averaged pump reaction and visualization of fixed predictions."""
import numpy as np
from scipy.integrate import solve_ivp
from pathlib import Path
def speeds(x):
    R=np.sqrt(1+.25*x*x)
    K=1-.25*x/R
    T=K-.5*x/R**3
    return np.sqrt(np.array([K/T,(2-K)/K]))
def deriv(x): return speeds(x+1j*1e-20).imag/1e-20
for i in range(2):
    # Average over the fast carrier. Action times bare mode frequency = .02.
    def ode(t,Y):
        x,v=Y
        return v,-(x-.25)-.02*deriv(x)[i]
    sol=solve_ivp(ode,[0,2*np.pi],[.25,0.],rtol=1e-12,atol=1e-14,max_step=.03,dense_output=True)
    x,v=sol.sol(np.linspace(0,2*np.pi,1001))
    H=.5*(x-.25)**2+.5*v*v+.02*speeds(x)[i]
    assert sol.success and np.ptp(H)<1e-10
    print('mode, initial acceleration, x(pi), energy range below 1e-10',i,
          f'{ode(0,[.25,0])[1]:.9g}',f'{x[500]:.9g}')
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 362" font-family="sans-serif" font-size="14" fill="#122a42"><title>Transit and reciprocal force for the two-channel analogue</title><rect width="840" height="362" fill="white"/>']
def text(x,y,label,size=14,color='#122a42'):
    s.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="middle" fill="{color}">{label}</text>')
x=np.linspace(0,.5,101)
for j,(title,low,high,arr) in enumerate([('Transit time / baseline',.84,1,1/speeds(x)),('Reaction magnitude / action scale',0,.5,deriv(x))]):
    a=65+j*410
    text(a+158,29,title,18)
    for y in np.linspace(low,high,5):
        Y=258-200*(y-low)/(high-low)
        s.append(f'<path d="M{a} {Y}h310" stroke="#c2cfdc"/>')
        text(a-30,Y+5,f'{y:.3f}')
    for p in [0,.125,.25,.375,.5]: text(a+p*620,281,f'{p:g}')
    text(a+155,303,'Pump X / V')
    s.append(f'<path d="M{a+155} 51v207" stroke="#879bae" stroke-dasharray="3,4"/>')
    for i,(col,dash) in enumerate([('#006b71','none'),('#b33b18','6,4')]):
        pts=' '.join(f'{a+620*p:.2f},{258-200*(y-low)/(high-low):.2f}' for p,y in zip(x,arr[i]))
        s.append(f'<polyline fill="none" points="{pts}" stroke="{col}" stroke-width="2.8" stroke-dasharray="{dash}"/><circle cx="{a+155}" cy="{258-200*(arr[i,50]-low)/(high-low):.2f}" r="4.2" fill="{col}"/>')
text(230,340,'Longitudinal (solid)',15,'#006b71')
text(585,340,'Transverse in field space (dashed)',15,'#b33b18')
Path('response.svg').write_text('\n'.join(s+['</svg>','']))
