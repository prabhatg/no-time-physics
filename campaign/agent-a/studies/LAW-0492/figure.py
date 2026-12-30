"""Draw the archived late scans and free-quadrature fits in SVG."""
from fringes import *
from score import floor
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 520" font-family="DejaVu Sans, sans-serif" fill="#173349">','<rect width="1080" height="520" fill="#fbfcfe"/>']
def label(x,y,msg,size=15,anchor="start",weight=400,color="#173349"):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{color}">{msg}</text>')
def line(x,y,z,w,col="#cbd9e1",width=1):
    out.append(f'<path d="M{x:.2f},{y:.2f} L{z:.2f},{w:.2f}" stroke="{col}" stroke-width="{width}"/>')
label(36,43,'A fringe at 20 seconds, an uncertain signal at 70 seconds',27,weight=700)
label(36,75,'Cesium output asymmetry   •   points and reported errors   /   equal-weight fit   /   one-channel limit at fitted offset',16)
for i,(name,sets) in enumerate(scans().items()):
    data=sets[-1]
    d,f,L,H,ticks,span=(3.9,12700,-.2,.3,[-.2,-.1,0,.1,.2,.3],100) if not i else (1.9,38700/(2*pi),-.1,.15,[-.1,-.05,0,.05,.1,.15],200)
    mid,C,_,p,_=fit(data,f,False,exp(-floor(d)*min(t[0] for t in data)))
    xs=[(t-mid)*1e6 for t,y,e in data]; ys=[y for t,y,e in data]
    X=lambda t:cos(2*pi*f*t*1e-6)
    Z=lambda t:sin(2*pi*f*t*1e-6)
    x,z,y=[center(a,[1.]*len(data)) for a in [[X(t) for t in xs],[Z(t) for t in xs],ys]]
    a,b,c,d1,d2=dot(x,x),dot(x,z),dot(z,z),dot(x,y),dot(z,y)
    j=(c*d1-b*d2)/(a*c-b*b); k=(a*d2-b*d1)/(a*c-b*b)
    mu=fsum(y-j*X(t)-k*Z(t) for y,t in zip(ys,xs))/len(xs)
    assert abs(hypot(j,k)-C)<1e-9
    left=84+i*528
    xx=lambda v:left+211*(1+v/span)
    yy=lambda v:387-230*(v-L)/(H-L)
    label(left,115,f'{name} et al.   /   {mid:.4f} s   /   {d:.1f} μm',19,weight=700)
    label(left,139,f'Fitted amplitude {C:.4f}     Conditional p ≤ {p:.5f}',15)
    for tick in ticks:
        line(left,yy(tick),left+422,yy(tick));label(left-10,yy(tick)+5,f'{tick:.2f}',13,'end')
    for u in (-span,-span/2,0,span/2,span):
        label(xx(u),409,str(int(u)),13,'middle')
    line(left,yy(mu),left+422,yy(mu),'#c54721',2)
    for u,(_,v,e) in zip(xs,data):
        line(xx(u),yy(v+e),xx(u),yy(v-e),'#748fa3',1.6)
        out.append(f'<circle cx="{xx(u):.2f}" cy="{yy(v):.2f}" r="4" fill="#173349"/>')
    curve=' '.join(f'{xx(u):.2f},{yy(mu+j*X(u)+k*Z(u)):.2f}' for u in (n*span/250 for n in range(-250,251)))
    out.append(f'<polyline points="{curve}" fill="none" stroke="#008279" stroke-width="3"/>')
    label(left+211,436,'Hold offset (μs)',15,'middle')
label(36,471,'The orange envelopes are thinner than a pixel at 90% phase response. Each scan has its own vertical scale.',15)
label(36,497,'Fixed templates, free offset and phase. Sources  •  Zenodo 3451459 and 15227841, CC BY 4.0.',14)
open('fringes.svg','w').write('\n'.join(out+['</svg>'])+'\n')
