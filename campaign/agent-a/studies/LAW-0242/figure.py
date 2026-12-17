import math
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 470"><rect width="920" height="470" rx="12" fill="#f5f8fa"/><g fill="#122d40" font-family="DejaVu Sans, sans-serif">')
def text(x,y,s,size=15,anchor='start',color='#122d40'):
    print(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}">{s}</text>')
text(37,42,'Same absorption spectrum, different radar response',26)
text(38,72,'Two passive readouts match the static compliance and all line strengths.',17)
X=lambda t:86+555*t/.8
Y=lambda r:392-(r-.25)*315
for r in [.25,.5,.75,1.]:
    y=Y(r)
    text(71,y+5,str(r),15,'end')
    print(f'<path d="M86 {y}h555" stroke="#cad8df"/>')
for i in range(5):text(X(i*.2),416,f'{i*.2:.1f}',15,'middle')
text(86,118,'Mechanical response R',16)
text(355,447,'Drive frequency / lowest mode frequency',16,'middle')
def path(t,a):
    return f'{X(t):.2f},{Y(a/(1-t*t)+(1-a)/(4-t*t)):.2f}'
def pts(a):return [path(k/200,a) for k in range(161)]
print('<polygon points="'+' '.join(pts(.1)+pts(.3)[::-1])+'" fill="#c5e5e3"/>')
for a,name,color in [(.3,'Readout B','#006862'),(.2,'Spectral mean','#516e7e'),(.1,'Readout A','#b05320')]:
    dash='stroke-dasharray="6 5"' if a==.2 else ''
    print('<polyline points="'+' '.join(pts(a))+f'" fill="none" stroke="{color}" stroke-width="3" {dash}/>')
    x,y=path(.8,a).split(',')
    text(float(x)+16,float(y)+5,name,16,'start',color)
    x,y=path(.5,a).split(',')
    print(f'<circle cx="{x}" cy="{y}" r="5" fill="{color}"/>')
text(658,361,'At half frequency',16)
text(658,386,'0.3733 to 0.5867',19)
print('</g></svg>')
