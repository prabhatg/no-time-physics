# Log axes. Panel one shows an actual necessary contribution, panel two a launch lower bound.
import math
print("""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 990 365" role="img">
<title>Noise and sampling costs for the finite ergodic construction</title>
<rect width="990" height="365" fill="#f6f8fb"/>
<g font-family="DejaVu Sans,sans-serif" fill="#102f49">
<text font-size="21" x="25" y="36" font-weight="bold">More resolved chord bins</text>
<text font-size="21" x="510" y="36" font-weight="bold">Shorter observation windows</text>
<text font-size="14" x="25" y="61">Diagonal contribution to absolute noise power</text>
<text font-size="14" x="510" y="61">Necessary launches for a 95% chance of one hit</text>
<path d="M490 22V340" stroke="#c4d1dd"/>""")
K=.30864635111
def line(x,y,u,v,color):
    print(f'<path d="M{x} {y}L{u} {v}" stroke="{color}"/>')
def label(x,y,t,a='middle'):
    print(f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="13">{t}</text>')
for left,low,high,ticks,caption,values,project,fn,col in [
 (80,-2,3,range(-2,4),'Number of octaves n',[1,4,16,64,256],lambda n:math.log2(n)/8,lambda n:math.log(2)**2*n*(n+1)/(16*math.pi**2*K),'#007667'),
 (575,7,18,[7,10,13,16,18],'Squared frequency Q at n = 64',[400,10000,1000000],lambda q:math.log(q/400,2500),lambda q:.95*q**3*(65*math.log(2))/(math.pi**2*K*(392/9-1/32)),'#ac4622')]:
    def y(v):return 285-(v-low)*190/(high-low)
    for tick in ticks:
        line(left,y(tick),left+350,y(tick),'#d1dce5')
        label(left-8,y(tick)+4,'10'+str(tick).translate(str.maketrans('-0123456789','⁻⁰¹²³⁴⁵⁶⁷⁸⁹')),'end')
    pts=[]
    for j in range(101):
        v=values[0]*(values[-1]/values[0])**(j/100)
        pts.append(f'{left+350*project(v):.2f},{y(math.log10(fn(v))):.2f}')
    print(f'<polyline fill="none" stroke="{col}" stroke-width="3" points="{" ".join(pts)}"/>')
    for v in values:
        x=left+350*project(v)
        print(f'<circle cx="{x}" cy="{y(math.log10(fn(v)))}" r="5" fill="{col}"/>')
        label(x,308,f'{v:,}')
    label(left+175,344,caption)
print('</g></svg>')
