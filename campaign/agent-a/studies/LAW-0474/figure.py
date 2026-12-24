"""Analytic curves only. No measured points."""
from pathlib import Path
o=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 396" font-family="system-ui,sans-serif" fill="#122d45"><rect width="960" height="396" rx="14" fill="#f8fafb"/>']
def label(x,y,t,h=13,c="#122d45",a="start",w=400):
    o.append(f'<text x="{x}" y="{y}" font-size="{h}" text-anchor="{a}" fill="{c}" font-weight="{w}">{t}</text>')
def path(points,c="#dce4eb",w=1):
    p=" ".join("%.3f,%.3f"%t for t in points)
    o.append(f'<polyline points="{p}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linejoin="round"/>')
def score(n,e):
    return min(2*(1+2*e)/3,2/3+2*(1-2*e)/(3*(2*n-1)),4*(1-e)/3)
colors=["#07796f","#b64d16","#5445ac"]
label(24,33,"Maximum majority score",19,w=650)
label(505,33,"Minimum exceptional fraction at the optimum",18,w=650)
label(24,57,"Incoming flags, with every subset removable")
label(505,57,"Components may have different empty rates")
def x(e):return 66+384*e
def y(p):return 308-218*p
def u(n):return 544+(n-1)*34
for k in [0,.25,.5,.75,1]:
    for x0 in (66,544):
        path([(x0,y(k)),(x0+384,y(k))])
        label(x0-9,y(k)+4,"%g"%k,a="end")
    label(x(k),329,"%g"%k,a="middle")
path([(x(0),y(2/3)),(x(1),y(2/3))],"#8499a7",1.6)
label(449,y(2/3)-6,"2/3",13,"#46677d","end")
for j,(n,c) in enumerate(zip([1,2,4],colors)):
    path([(x(e),y(score(n,e))) for e in [0,1/(4*n),.5,1]],c,3)
    label(82+120*j,359,f"N = {n}",14,c,w=650)
for n in [1,2,4,6,8,10,12]:label(u(n),329,n,a="middle")
for j,(d,c) in enumerate(zip([16,4,8],colors)):
    i=[1,1,3][j]
    pts=[(u(n),y(max(0,3*n*(score(n,i/d)-2/3)))) for n in range(1,13)]
    path(pts,c,2)
    for a,b in pts:o.append(f'<circle cx="{a:.3f}" cy="{b:.3f}" r="3.4" fill="{c}"/>')
    label(552+137*j,359,f"e = {i}/{d}",14,c,w=650)
label(258,384,"Empty probability e",14,a="middle")
label(731,384,"Jointly accessible slots N",14,a="middle")
Path("frontier.svg").write_text("\n".join(o+["</svg>"])+"\n")
