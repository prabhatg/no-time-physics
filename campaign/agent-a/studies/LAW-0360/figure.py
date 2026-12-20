from pathlib import Path
from math import asin
from cmath import exp
import csv
def H(t):return 1-9*t+8*t*t-4*t**3/3
def C(t,s):
    q=1+s*(exp(1j*asin(3/64))-1)
    return (exp(-t*(q-1))*H(t*q)/H(t)).imag
def mark(d):
    return sum(float(row[4])*float(row[6]) for row in csv.reader(open('joint.dat'),delimiter=' ') if int(row[0])==d and float(row[1])==.08)
def point(x,y):return f'{x:.2f},{y:.2f}'
ink='#142d41';muted='#486071'; teal='#00746a'; red='#ad3c1c'; g='#d7e0e5'
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="463" viewBox="0 0 1080 463" font-family="DejaVu Sans, sans-serif"><rect width="1080" height="463" fill="#fafbf9"/>']
def text(x,y,s,size=15,c=ink,w=400,a='start'):
    svg.append(f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" font-weight="{w}" text-anchor="{a}">{s}</text>')
def line(x,y,u,v,c=g,w=1):
    svg.append(f'<path d="M{point(x,y)} L{point(u,v)}" stroke="{c}" stroke-width="{w}" fill="none"/>')
def dot(x,y,c):
    svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5" fill="{c}"/>')
text(30,36,'LAW-0360     /     TWO CONDITIONAL SIGN TESTS',15,muted,700)
text(30,77,'Outgoing stress per pair',24,ink,700)
text(565,77,'Clock and scalar response',24,ink,700)
text(30,104,'Reduced plus memory at pulse area 0.08',15,muted)
text(565,104,'Imaginary part of the normalized joint signal',15,muted)
line(537,57,537,404)
x=lambda t:261+620*t
for t in [-.1,0,.1,.2,.3]:
    line(x(t),133,x(t),350,ink if t==0 else g)
    text(x(t),374,f'{t:.1f}',14,muted,400,'middle')
for i,(name,t,lo,hi) in enumerate([('Single pair',.298438,.277,.31988),('Two, 1 label',mark(1),-.05962,-.02017),('Two, 3 labels',mark(3),.19038,.24474)]):
    y=177+i*78
    text(30,y+5,name,16)
    c=teal if t>0 else red
    line(x(lo),y,x(hi),y,c,3)
    for r in (lo,hi):line(x(r),y-7,x(r),y+7,c,2)
    dot(x(t),y,c)
    text(x(t),y-15,f'{t:+.4f}',15,c,700,'middle')
text(30,412,'Whiskers include path and stress error budgets.',14,muted)
u=lambda s:626+306*s
v=lambda r:199-866*r
for r in [.05,0,-.05,-.10,-.15]:
    line(u(0),v(r),u(1),v(r),ink if r==0 else g)
    text(613,v(r)+5,f'{r:.2f}',14,muted,400,'end')
for t,c in [(.25,teal),(1,red)]:
    s=' '.join(point(u(i/100),v(C(t,i/100))) for i in range(101))
    svg.append(f'<polyline points="{s}" fill="none" stroke="{c}" stroke-width="3"/>')
    for i in [0,.5,1]:dot(u(i),v(C(t,i)),c)
    text(947,v(C(t,1))+6,'ξ = '+str(t),17,c,700)
for i in [0,.25,.5,.75,1]:text(u(i),374,f'{i:g}',14,muted,400,'middle')
text(565,412,'Shared fraction of the two regions at mean count 64',14,muted)
text(30,447,'Model predictions only. The two tests use different apparatus and neither establishes a microscopic origin of spacetime.',14,ink)
Path('exchange.svg').write_text(''.join(svg)+'</svg>'+chr(10))
