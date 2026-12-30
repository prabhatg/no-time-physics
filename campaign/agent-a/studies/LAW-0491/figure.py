"""Belle Table I against exact envelope, and a distinct unmeasured test."""
from math import cos, exp, sqrt, pi
from pathlib import Path
S=['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="645" viewBox="0 0 1280 645"><rect width="1280" height="645" fill="#fafbf8"/>']
ink='#152e42'; muted='#445e70'; blue='#1568a5'; red='#b84019'; green='#007466'
def txt(x,y,t,n=18,c=ink,b=400,a='start'):
    S.append(f'<text x="{x}" y="{y}" font-size="{n}" fill="{c}" font-family="DejaVu Sans" font-weight="{b}" text-anchor="{a}">{t}</text>')
def line(p,c='#d8dfdf',w=1,fill='none'):
    S.append('<polyline points="'+' '.join('%.3f,%.3f'%pt for pt in p)+f'" stroke="{c}" fill="{fill}" stroke-width="{w}"/>')
def dot(x,y,c=ink,r=5):
    S.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
txt(42,51,'How much coherence can discrete events preserve?',32,ink,700)
txt(44,92,'01    Measured   /   Neutral B mesons',21,blue,700)
txt(697,92,'02    Proposed   /   Three resonant systems',21,green,700)
txt(44,128,'Opposite minus same flavor, divided by total',18,muted)
txt(697,128,'Conversion visibility  •  one gap against two',18,muted)
X=lambda k:98+50*k
Y=lambda a:313-138*a
for v in (-1,-.5,0,.5,1):
    line([(X(0),Y(v)),(X(10),Y(v))])
    txt(81,Y(v)+6,'%g'%v,17,muted,400,'end')
for k in range(0,11,2): txt(X(k),490,str(k),17,muted,400,'middle')
floor=-exp(-3*pi/4)/sqrt(2)
line([(X(0),Y(floor)),(X(10),Y(floor))],red,2.5)
line([(X(i/50),Y(cos(.516*i/50))) for i in range(501)],blue,3)
edges=[0,.5,1,2,3,4,5,6,7,9]
vals=[1.013,.916,.699,.339,-.136,-.634,-.961,-.974,-.675]
err=[.028,.022,.038,.056,.075,.084,.077,.080,.109]
for l,h,v,e in zip(edges,edges[1:],vals,err):
    x=X((l+h)/2)
    line([(x,Y(v-e)),(x,Y(v+e))],ink,2)
    line([(X(l),Y(v)),(X(h),Y(v))],ink,1.6)
    dot(x,Y(v))
txt(349,520,'Absolute decay-time difference (ps)',17,muted,400,'middle')
txt(104,292,'Quarter turns require A ≥ −0.067',17,red,700)
txt(286,182,'Smooth oscillation',17,blue,700)
U=lambda x:762+450*x
V=lambda y:459-290*y
for h in (0,.25,.5,.75,1):
    line([(U(0),V(h)),(U(1),V(h))])
    line([(U(h),V(0)),(U(h),V(1))])
    txt(U(h),490,'%g'%h,17,muted,400,'middle')
    txt(745,V(h)+6,'%g'%h,17,muted,400,'end')
line([(U(5/6+i/600),V((5/6)/(5/6+i/600))) for i in range(101)]+[(U(1),V(1)),(U(5/6),V(1))],red,2,'#f5cdbd')
dot(U(.95),V(.95),green,6)
line([(U(.94),V(.95)),(U(.57),V(.95))],green,1.7)
txt(775,189,'Illustrative target',16,green,700)
txt(785,260,'Above the orange boundary',19,red,700)
txt(785,287,'the fixed-step rule fails for',18,ink)
txt(785,313,'α ≥ 0.001 and ωT = 100.',18,ink)
txt(785,396,'Visibility product ≤ 5/6',21,muted,700)
txt(985,520,'Exchange visibility  •  equal gaps',17,muted,400,'middle')
line([(44,545),(1234,545)],'#b9c5c9')
txt(44,577,'Belle, Table I. First nine corrected bins with total errors.',17,muted)
txt(44,604,'Blue curve uses Belle II frequency. All 11 bins enter the scan.',16,muted)
txt(697,577,'Orange region uses the most permissive stop rule.',17,muted)
txt(697,604,'The green point is a design target. No triple was measured.',16,muted)
Path('order.svg').write_text(''.join(S)+'</svg>\n')
