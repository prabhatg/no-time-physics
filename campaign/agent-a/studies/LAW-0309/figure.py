"""Scaling and order of projection from saved seeded runs."""
from math import sqrt,log10,log2
s=[l.split() for l in open('sprinkle.log') if l.startswith('summary')]
p=[l.split() for l in open('projection.log') if l.startswith('average')]
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1020 424" width="1020" height="424"><rect width="1020" height="424" fill="#f6f9fc"/>')
ink='#172e49';a='#007667';b='#b4461a'
def txt(x,y,t,size=14,c=ink,w=400,align='start'):
    print(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{size}" fill="{c}" font-weight="{w}" text-anchor="{align}">{t}</text>')
def path(points,c,w=1):
    print('<polyline points="'+' '.join("%.2f,%.2f"%(x,y) for x,y in points)+f'" stroke="{c}" stroke-width="{w}" fill="none"/>')
def dots(points,c):
    for x,y in points:print(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5" fill="{c}"/>')
txt(30,36,'One massless branch still leaves a positivity problem',25,w=700)
txt(30,64,'Averaging over sources reduces disorder. The order of averaging and removing negative eigenvalues matters.',15)
txt(30,104,'Response standard deviation',17,w=700)
txt(530,104,'Signal on a continuum null test',17,w=700)
for x,z,t,c in [(30,127,'One source',b),(185,127,'Both ends averaged',a),(530,127,'Clip first',b),(655,127,'Average first',a)]:
    path([(x,z-5),(x+22,z-5)],c,3);txt(x+28,z,t,14,c)
def Y(y):return 151-95*log10(y)
def V(y):return 337-1850*y
for t in [1,.3,.1,.03,.01]:
    path([(77,Y(t)),(450,Y(t))],'#c4d0db')
    txt(68,Y(t)+4,t,13,align='end')
for t in [0,.025,.05,.075,.1]:
    path([(590,V(t)),(970,V(t))],'#c4d0db');txt(580,V(t)+4,t,13,align='end')
for j,c in [(8,b),(12,a)]:
    pts=[(77+93*i,Y(sqrt(float(z[j])))) for i,z in enumerate(s)]
    path(pts,c,3);dots(pts,c)
for j,c in [(5,b),(6,a)]:
    pts=[(590+76*(log2(int(z[1]))-5),V(float(z[j]))) for z in p]
    path(pts,c,3);dots(pts,c)
for i,r in enumerate(s):txt(77+93*i,361,r[1],13,align='middle')
for r in p:txt(590+76*(log2(int(r[1]))-5),361,r[1],13,align='middle')
txt(265,383,'Mean event count',14,w=700,align='middle')
txt(780,383,'Fixed event count',14,w=700,align='middle')
txt(30,410,'Seeded 1+1 orders   /   256 trials per mean on the left, 8 trials per size on the right. Lines connect sample statistics.',13)
print('</svg>')
