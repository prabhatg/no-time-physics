from math import sqrt,cos,pi
print('<svg xmlns="http://www.w3.org/2000/svg" width="950" height="420" viewBox="0 0 950 420" font-family="sans-serif"><rect width="950" height="420" fill="#fafafa"/>')
def text(x,y,t,size=14,c="#19304a",align="middle"):
    print(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" fill="{c}">{t}</text>')
def line(x,y,X,Y,c="#d2dadf",width=1):
    print(f'<path d="M{x} {y} L{X} {Y}" stroke="{c}" stroke-width="{width}"/>')
def trace(data,c):
    pts=" ".join("%.3f,%.3f"%p for p in data)
    print(f'<polyline fill="none" stroke="{c}" stroke-width="3" points="{pts}"/>')
blue="#106581";red="#ae481b"
text(475,30,'One electric loop   /   seven flux states',22)
text(241,64,'Best spin-only CHSH at 85% efficiency',17)
text(714,64,'Storage before a winding',17)
X=lambda h:66+h*362
Y=lambda s:333-2400*(s-1.92)
def S(v):return 2*.85**2*sqrt(1+v*v)+.045
lo=.471392932023;hi=.923908233615
print(f'<rect x="{X(lo)}" width="{X(hi)-X(lo)}" y="85" height="248" fill="#dbefe8"/>')
for i in range(6):
    s=1.92+.02*i
    line(66,Y(s),428,Y(s),red if i==4 else "#d2dadf")
    text(57,Y(s)+5,"%.2f"%s,13,align="end")
    h=i/5
    text(X(h),355,"%.1f"%h)
line(66,85,66,333)
pts=[]
for i in range(3001):
    r=sqrt(.75)+i*.17/3000
    a,b,c=r,2*r*r-1,4*r**3-3*r
    n=1+2*(a*a+b*b+c*c)
    h=1-7*c*c/n
    if h>=0:pts.append((X(h),Y(S(2*(a+a*b+b*c)/n))))
trace(pts,blue)
text(316,261,'Violation possible',14,blue)
text(316,281,'0.4714 to 0.9239',14,blue)
text(244,390,'Mean field gain per attempt, in units of ε',15)
for j in range(5):
    y=209-62*(j-2)
    line(539,y,905,y)
    text(526,y+5,"%g"%((j-2)/2),align="end")
    text(539+j*91.5,355,['0','π/4','π/2','3π/4','π'][j])
line(539,85,539,333)
p=[cos(n*pi/8)/2 for n in range(-3,4)]
for q,c in [(1,blue),(2,red)]:
    trace([(539+366*j/500,209-124*sum(p[i]*p[i+q]*cos((2*(i-3)*q+q*q)*pi*j/500) for i in range(7-q))) for j in range(501)],c)
text(624,311,'One winding',14,blue)
text(727,100,'Two windings',14,red)
text(719,390,'Signed coherence vs differential phase (radians)',15)
print('</svg>')
