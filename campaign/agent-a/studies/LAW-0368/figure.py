from math import cos,pi
from pathlib import Path
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 455" width="880" height="455" role="img"><title>Static exchange between two light beams versus direction</title><rect width="880" height="455" fill="#f8fafc"/><g font-family="sans-serif" font-size="16" fill="#15283b">']
def label(x,y,t,z=15,anchor="start",color="#15283b"):
    svg.append(f'<text x="{x}" y="{y}" font-size="{z}" text-anchor="{anchor}" fill="{color}">{t}</text>')
label(36,40,'Same static clock reading, different response to moving energy',23)
label(36,68,'Ideal transverse sheet sources  /  Leading static exchange per unit energy modulation')
X=lambda a:88+4*a
Y=lambda q:355-60*q
for q in range(5):
    svg.append(f'<path d="M88 {Y(q)}h720" stroke="#b8cad4"/>')
    label(70,Y(q)+5,str(q),15,"end")
for a in range(0,181,30):
    label(X(a),381,f'{a}°',15,'middle')
label(450,412,'Angle between light beams',16,'middle')
for func,c,title,dy in [(lambda a:2,'#ab4326','Scalar',-12),(lambda a:(1-cos(pi*a/180))**2,'#09686a','Einstein',-11)]:
    pts=' '.join(f'{X(a)},{Y(func(a)):.4f}' for a in range(181))
    svg.append(f'<polyline fill="none" stroke="{c}" stroke-width="4" points="{pts}"/>')
    for a in (0,60,90,180):
        svg.append(f'<circle r="5.5" fill="{c}" cx="{X(a)}" cy="{Y(func(a)):.3f}"/>')
    label(X(21),Y(func(21))+dy,title,17,'start',c)
label(450,443,'The 60° and 180° readings isolate the transverse trace when weighted 2 to 1.',15,'middle')
Path('work.svg').write_text(''.join(svg)+'</g></svg>\n')
