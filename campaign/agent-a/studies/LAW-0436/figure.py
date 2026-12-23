from math import sqrt,pi,sin,cos
C='#00766a';P='#534594';I='#132c43';G='#d3dfe9'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1140" height="510" viewBox="0 0 1140 510" role="img" aria-label="Design information per budget and per week for eight trials."><rect width="1140" height="510" fill="#f8fafc"/>']
def line(x,y,X,Y,col=G,width=1):
 s.append(f'<path d="M{x} {y} L{X} {Y}" fill="none" stroke="{col}" stroke-width="{width}"/>')
def dot(x,y,c,r=5):
 s.append(f'<circle cx="{x}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
def txt(x,y,t,n=17,color=I,b=400,anchor='start'):
 s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{n}" font-weight="{b}" text-anchor="{anchor}" fill="{color}">{t}</text>')
txt(32,43,'Which experiment gives the clearest decision for the budget?',26,I,700)
txt(32,75,'One binary verdict per project, equal prior odds. Each column has its own scale.',18)
txt(32,119,'Design',17,I,700)
txt(355,119,'Bits per $1,000',17,C,700)
txt(760,119,'Bits per week',17,P,700)
names=['0430   Polarization order','0424   Hidden wiring','0427   Bypass','0434   Drift range','0432   Record relay','0433   Isolation','0429   Pair escape','0435   Exchange']
data={r[0]:[float(x) for x in r[-2:]] for r in (l.split() for l in open('rank.log').readlines()[1:9])}
for i,name in enumerate(names):
 y=153+40*i
 txt(32,y,name,17)
 for j,(x,c) in enumerate([(355,C),(760,P)]):
    v=data[name[:4]][j]
    line(x,y-6,x+260,y-6,G,12)
    line(x,y-6,round(x+260*v/[.35,.50][j],3),y-6,c,12)
    txt(x+273,y,f'{v:.3f}',17,c,700)
txt(32,487,'Planning estimates for equipped labs. No measured outcomes or vendor quotes.',16)
open('portfolio.svg','w').write(''.join(s)+'</svg>\n')
