"""Generate the prospective plot from analytic curves, no measurements."""
from math import expm1
from pathlib import Path
S=['<svg xmlns="http://www.w3.org/2000/svg" width="980" height="530" viewBox="0 0 980 530"><rect width="980" height="530" fill="#f8fafc"/>']
def txt(x,y,t,n=17,c='#16324a',weight=400,anchor='start'):
    S.append(f'<text x="{x}" y="{y}" fill="{c}" font-family="DejaVu Sans,sans-serif" font-size="{n}" font-weight="{weight}" text-anchor="{anchor}">{t}</text>')
def line(points,c='#d8e0e9',w=1):
    S.append('<polyline points="'+' '.join('%.2f,%.2f'%p for p in points)+f'" stroke="{c}" fill="none" stroke-width="{w}"/>')
txt(45,48,'Which decay wins as the ion moves faster?',29,weight=700)
txt(46,82,'Predicted electron capture / positron odds, relative to the same ion at γ = 1.10',19)
X=lambda g:110+(g-1.10)*540/.33
Y=lambda q:130+(1-q)*1100
for q in [1,.95,.90,.85,.80,.75]:
    txt(89,Y(q)+5,f'{q:.2f}',16,anchor='end')
    line([(110,Y(q)),(650,Y(q))])
for g in [1.10,1.21,1.32,1.43]:
    txt(X(g),434,f'{g:.2f}',16,anchor='middle')
    line([(X(g),130),(X(g),405)])
txt(380,466,'Laboratory Lorentz factor γ',17,anchor='middle')
for fun,name,c,adj in [(lambda g:1,'Shared slowdown','#08735b',0),(lambda g:2.1/(1+g),'Random window, x = 1','#3750a1',-5),(lambda g:expm1(-1/g)/expm1(-1/1.1),'Fixed window, x = 1','#92498e',5),(lambda g:1.10/g,'Rare pair','#b24a14',0)]:
    line([(X(g),Y(fun(g))) for g in [1.10+i*.0033 for i in range(101)]],c,3)
    y=Y(fun(1.43))
    S.append(f'<circle cx="650" cy="{y}" r="5" fill="{c}"/>')
    txt(668,y+adj+6,name,16,c,700)
    txt(935,y+adj+6,'%.3f'%fun(1.43),16,c,700,'end')
txt(46,506,'Design only   •   x is the mean second-arrival count per rest window. No two-speed data are plotted.',16,'#435977')
Path('branching.svg').write_text(''.join(S)+'</svg>\n')
