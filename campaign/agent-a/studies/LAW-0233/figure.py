from cert import *
from math import log10
print("""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="455" viewBox="0 0 900 455">
<rect width="900" height="455" fill="#fbfaf5"/>
<g font-family="sans-serif" fill="#173249"><text x="38" y="36" font-size="23" font-weight="bold">Curvature peaks before the long-wave sign change</text>
<text x="38" y="62" font-size="15">Left trace C = R / (3H²)     ·     solid to the kinetic boundary     ·     dashed to the gradient boundary</text>""")
def sx(load):return 80+117*(log10(load)+3)
def sy(t):return 245-123*t
for i in range(-3,4):
    x=sx(10**i)
    print(f'<path d="M{x} 90 V365" stroke="#dde1e1"/><text x="{x}" y="386" text-anchor="middle">{10**i}</text>')
for v in (-.8,-.4,0,.4,.8,1.2):
    y=sy(v)
    print(f'<path d="M80 {y} H865" stroke="{"#748b8c" if v==0 else "#dde1e1"}"/><text x="66" y="{y}" text-anchor="end">{v}</text>')
print('<clipPath id="area"><rect x="80" y="84" width="790" height="280"/></clipPath>')
for ratio,a,b,color,label,x0 in [(parent,3.2950201,4.6778934,'#006b64','Reference split',92),(A(5)/27,1.1603701,4.3529005,'#a24114','27/32 split',307)]:
    print(f'<text x="{x0}" y="424" font-size="17" fill="{color}" font-weight="bold">{label}</text>')
    for lo,hi,style in [(.00005,a,""),(a,b,'stroke-dasharray="5 6"')]:
        pts=[]
        for j in range(401):
            u=lo*(hi/lo)**(j/400)
            r=calc(A(u),ratio)[1]
            x,y=sx(float(r[0])),sy(float(r[2]))
            pts.append(f'{x:.2f},{y:.2f}')
        print(f'<polyline clip-path="url(#area)" fill="none" stroke="{color}" stroke-width="3" {style} points="{" ".join(pts)}"/>')
        if not style:print(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="6" fill="{color}"/>')
print('<text x="585" y="424" font-size="16">Radiation load E/p  (log scale)</text></g></svg>')
