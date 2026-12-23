from math import sqrt,pi,sin,cos
C='#00766a';P='#534594';I='#132c43';G='#d3dfe9'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1140" height="510" viewBox="0 0 1140 510" role="img" aria-label="Transfer bias after repeated passes over fixed and growing label ranges."><rect width="1140" height="510" fill="#f8fafc"/>']
def line(x,y,X,Y,col=G,width=1):
 s.append(f'<path d="M{x} {y} L{X} {Y}" fill="none" stroke="{col}" stroke-width="{width}"/>')
def dot(x,y,c,r=5):
 s.append(f'<circle cx="{x}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
def txt(x,y,t,n=17,color=I,b=400,anchor='start'):
 s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{n}" font-weight="{b}" text-anchor="{anchor}" fill="{color}">{t}</text>')
txt(40,46,"Why a bounded test range can hide calibration drift",29,I,700)
txt(40,81,"One transfer removes up to half a unit from either end. The same rule runs on every lap.",18)
def fixed(n):
    x=2.
    for _ in range(n):x-=min(x,1)/2
    return 4-2*x
def curve(fn,X,Y,c):
    pts=' '.join(f'{X(j):.3f},{Y(fn(j)):.3f}' for j in range(129))
    s.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="3.6"/>')
for j in (0,1):
    x=92+548*j
    def X(n):return x+420*n/128
    def Y(v):return 411-230*v/(128 if j else 4)
    txt(x-36,130,('Fixed range   |x| ≤ 2','Expanding range   |x| ≤ 2n + 2')[j],21,I,700)
    txt(x-36,157,'Bias spread in calibration units',15)
    for k in range(5):
        v=k*(32 if j else 1)
        line(x,Y(v),x+420,Y(v))
        txt(x-10,Y(v)+5,str(v),15,I,400,'end')
        txt(X(32*k),438,str(32*k),15,I,400,'middle')
    txt(x+210,475,'Completed laps, n',17,I,400,'middle')
    curve((lambda n:n) if j else fixed,X,Y,C if j else P)
    if j:
        curve(lambda n: n-(n-1)**2*.25/(2*n+1) if n else 0,X,Y,'#b5591b')
        txt(x+90,211,'Measured in model',16,C,700)
        txt(x+224,347,'Four-point bound',16,'#9e4613',700)
        line(x+323,329,x+340,254,'#b5591b',1.4)
    else:
        txt(x+124,218,'Saturates at 4',17,P,700)
        txt(x+65,311,'A longer run cannot recover',17)
        txt(x+65,337,'the missing range.',17)
line(573,117,573,475,G,2)
open('drift.svg','w').write(''.join(s)+'</svg>\n')
