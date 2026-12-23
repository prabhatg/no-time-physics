"""SVG drawn from the frozen inputs and the two analytic histories."""
from fit import systems
import math
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 425" width="1080" height="425" font-family="sans-serif" fill="#172e43">','<rect width="1080" height="425" fill="#fbfaf7"/>']
ink='#172e43'
teal='#007264'
rust='#b43e15'
def label(x,y,s,n=15,c=ink,a='start'):
    out.append(f'<text x="{x}" y="{y}" font-size="{n}" fill="{c}" text-anchor="{a}">{s}</text>')
def bar(x,y,X,Y,c='#d6d9d9',w=1):
    out.append(f'<path d="M{x:.2f},{y:.2f} L{X:.2f},{Y:.2f}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):
    out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" fill="{c}" r="6"/>')
label(26,35,'LAW-0449    /    Optical clocks retain coherence far longer than predicted',24)
label(26,76,'Measured 1/e time and model ceiling',18)
label(604,76,'Proposed phase reversal',18)
def ax(t):
    return 90+59*(math.log10(t)+5)
for i in range(-5,3):
    x=ax(10**i)
    bar(x,108,x,308)
    label(x,330,['10 µs','0.1 ms','1 ms','10 ms','0.1 s','1 s','10 s','100 s'][i+5],12,ink,'middle')
for j,(_,E,B,nu,u,g,m,y,s) in enumerate(systems()):
    yy=164+j*100
    label(20,yy+6,['Sr','Al⁺ pair'][j])
    xx=ax(1/(m*g))
    bar(xx,yy,ax(y),yy,ink,1.6)
    bar(ax(y-s),yy,ax(y+s),yy,teal,4)
    for pt in [y+s,y-s]:
        bar(ax(pt),yy-7,ax(pt),yy+7,teal,2)
    dot(xx,yy,rust)
    dot(ax(y),yy,teal)
    label(xx,yy-18,['3.62 ms','86 µs'][j],15,rust,'middle')
    label(ax(y),yy-18,['13 ± 1 s','19 ± 11 s'][j],15,teal,'middle')
label(58,377,'Model ceiling',15,rust)
label(228,377,'Reported fit ± uncertainty',15,teal)
for i in range(5):
    yy=308-i*50
    bar(634,yy,1034,yy)
    label(624,yy+5,str(i/4),13,ink,'end')
    xx=634+i*100
    label(xx,330,str(i/2),13,ink,'middle')
for r,c in [(1,rust),(3-2*math.sqrt(2),teal)]:
    pts=' '.join('%.2f,%.2f'%(634+4*i,308-200*math.exp(-r*i/50)) for i in range(101))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="3"/>')
    y=308-200*math.exp(-r)
    dot(834,y,c)
    label(840,y-11,'%.3f'%math.exp(-r),14,c)
label(835,351,'Unpulsed decay exponent ΓT',14,ink,'middle')
label(615,377,'Independent increments',15,rust)
label(835,377,'Preparation memory',15,teal)
label(26,410,'Left  ·  time on a logarithmic scale.     Right  ·  predicted echo contrast at equal Ramsey decay, with ideal readout.',15)
out.append('</svg>')
open('response.svg','w').write('\n'.join(out)+'\n')
