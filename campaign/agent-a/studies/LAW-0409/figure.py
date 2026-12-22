from pathlib import Path
from math import log10
r=Path('test.log').read_text().splitlines()
v=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 460" width="1000" height="460" role="img"><title>Reactor observable against the Daya Bay five-error rectangle</title><rect width="1000" height="460" fill="#f8fafc"/>']
def label(x,y,s,n=17,c='#122640',w=400,a='start'):
    v.append(f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="DejaVu Sans,sans-serif" font-weight="{w}" fill="{c}" font-size="{n}">{s}</text>')
def x(z):return round(220+60*(14+log10(z)),2)
def line(a,b,c,d,col='#d2dbe6',width=1):
    v.append(f'<path d="M{a} {b} L{c} {d}" stroke="{col}" stroke-width="{width}"/>')
label(30,48,'Reactor strength falls short at both scales',28,w=700)
label(30,82,'X = sin²(2θ₁₃) |Δm²₃₂| / 4     •     eV² on a logarithmic axis',18)
for j in range(-14,-1,2):
    X=x(10**j)
    line(X,125,X,344)
    label(X,367,f'1e{j}',15,a='middle')
a=x(.0731*.002166/4);b=x(.0971*.002766/4)
v.append(f'<rect x="{a}" y="125" width="{b-a}" height="219" fill="#fecaca"/>')
label(950,116,'Daya Bay',15,'#a21c29',700,'end')
line(b,135,909,118,'#a21c29',1)
for key,name,y in [('common','LAW-0408',175),('reference','Reference replay',248),('published','Published scale',321)]:
    i=next(j for j,s in enumerate(r) if s.startswith(key+' '))
    l,m,h=map(float,r[i+1].split()[1:])
    bound=x(float(r[i+8].split()[3]))
    label(30,y+6,name,17,w=700)
    line(x(l),y,x(h),y,'#088477',8)
    v.append(f'<circle cx="{x(m)}" cy="{y}" r="8" fill="#102c4c"/>')
    line(bound,y-13,bound,y+13,'#d97706',4)
    if key=='common':
        line(bound,y+19,a,y+19,'#a21c29',2)
        label((bound+a)/2,y+40,'65× gap',15,'#a21c29',700,'middle')
label(30,415,'Green interval and dot',16,'#087065',700)
label(243,415,'Central 95% and median',16)
label(480,415,'Orange tick',16,'#ac5400',700)
label(600,415,'Upper bound under stress',16)
label(30,443,'Red band spans both Daya Bay inputs varied by five quoted errors each. Normal-ordering summary.',15)
Path('results.svg').write_text('\n'.join(v+['</svg>'])+'\n')
