"""Deterministic vector summary of the two distinct tests."""
from exchange import *
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 480" role="img" aria-label="Stable mass edge is below the one-direction abundance requirement. Reverse conversion changes the ratio."><rect width="960" height="480" fill="#f6f9fa"/>']
ink='#142f46'
blue='#136975'
red='#a34325'
def txt(x,y,a,size=16,color=ink,align='start',w=400):
    s.append(f'<text x="{x:.2f}" y="{y:.2f}" fill="{color}" font-size="{size}" font-weight="{w}" font-family="sans-serif" text-anchor="{align}">{a}</text>')
def line(x,y,a,b,color=ink,w=1):
    s.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{a:.1f}" y2="{b:.1f}" stroke="{color}" stroke-width="{w}"/>')
txt(38,43,'One rotational exchange faces two tests',29,w=700)
txt(38,79,'A. Free-pair threshold',21,w=700)
txt(510,79,'B. Reversing part of the transfer',21,w=700)
txt(38,110,'One direction, all allowed plasma histories')
txt(510,110,'Early conversion 28/79, marginal bulk energy')
X=lambda m:68+(m-900)*.39
for y,title,a,b,color in [(180,'Isolated stability',mn,mn*g,blue),(298,'Required for a ratio of at least 5.26',5.26*mp*12/37,1840,red)]:
    txt(43,y-25,title,17,color,w=600)
    line(X(a),y,X(b),y,color,13)
    txt(X(a),y+33,f'{a:.0f}',16,color,'middle')
    if color==blue:txt(X(b),y+33,f'{b:.0f}',16,color,'middle')
    else:txt(X(b),y+7,'❯',20,color)
line(68,360,439,360)
for m in [900,1200,1500,1800]:
    line(X(m),360,X(m),367)
    txt(X(m),388,str(m),15,align='middle')
txt(252,418,'Missing mass at onset (MeV)',16,align='middle')
x=lambda r:548+368*r/.25
y=lambda R:360-(R-2)*40
for j in [2,3,4,5,6,7]:
    line(548,y(j),916,y(j),'#ced9de')
    txt(538,y(j)+5,j,14,align='end')
line(548,y(5.36),916,y(5.36),'#e7ae7f',8)
for i in range(6):txt(x(i*.05),388,str(i*5),15,align='middle')
for j in range(125):
    a=j/500
    line(x(a),y(ratio(a)),x(a+.002),y(ratio(a+.002)),blue,3)
r=reversal(5.36)
line(x(r),y(5.36),x(r),360,red,1.5)
txt(559,212,'Ratio 5.36',15,red)
txt(836,170,'20.6% reversed',16,red,'end',600)
txt(730,418,'Late reverse / early forward (%)',16,align='middle')
txt(38,459,'The reverse fraction is inferred from the target. The microscopic law does not select it.',17,w=600)
from pathlib import Path
Path("response.svg").write_text("".join(s)+"</svg>"+chr(10))
