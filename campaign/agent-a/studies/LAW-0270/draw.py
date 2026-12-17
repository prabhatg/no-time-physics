import numpy as np
from math import log
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 642" width="1000" height="642" font-family="DejaVu Sans,sans-serif" fill="#18304c"><rect width="1000" height="642" fill="#f7fafc"/>')
def text(x,y,t,size=16,color='#18304c',anchor='start',weight=400):
    print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{t}</text>')
def line(x,y,x2,y2,col='#d1dde8',w=1,dash='none'):
    print(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
def curve(x,y,color,width=2):
    pts=' '.join(f'{a:.2f},{b:.2f}' for a,b in zip(x,y))
    print(f'<polyline points="{pts}" stroke="{color}" stroke-width="{width}" fill="none"/>')
def X(t):return 82+(t-480)*888/4320
def Y(j):return 352-250*(j-.16)/.16
def Z(p):return 553-128*(p-.3)/1.25
blue='#215c9e';green='#087f70';red='#b34227';gray='#9bafc3'
text(42,38,'Can the massive population thin out before it delays expansion?',24,weight=700)
for x,c,n in [(54,blue,'48³, box 32'),(246,green,'56³, box 40'),(445,gray,'32³, box 32'),(642,red,'With light pressure, γ = .0091')]:
    line(x,73,x+25,73,c,4);text(x+33,79,n)
for j in [.16,.20,.24,.28,.32]:
    line(82,Y(j),970,Y(j));text(70,Y(j)+5,f'{j:.2f}',14,anchor='end')
for p in [.5,1,1.5]:
    line(82,Z(p),970,Z(p));text(70,Z(p)+5,f'{p:.1f}',14,anchor='end')
for t in [480,1200,2400,3600,4800]:
    line(X(t),102,X(t),353);line(X(t),424,X(t),553);text(X(t),578,str(t),15,anchor='middle')
text(95,125,'Radial rest energy / total energy, omitting the zero mode',16,weight=700)
text(83,393,'Two angular momentum scales on the 48³ grid',19,weight=700)
for tag,c in [('base',gray),('fine',blue),('larger',green),('late',blue)]:
    t,uv,j,*rest=np.loadtxt('waves/'+tag+'.num').T
    curve(X(t),Y(j),c,2.2)
line(82,Y(.22736056),970,Y(.22736056),'#825d26',1.7,'4 4')
line(82,Y(.17457157),970,Y(.17457157),red,2.5,"8 4")
text(100,Y(.22736)+19,"Weak bound",14,"#825d26")
text(100,Y(.17457)-8,"Light gas included",14,red)
t,*_=np.loadtxt('waves/fine.evo').T
s=np.loadtxt('waves/fine.evo').T
curve(X(t),Z(s[7]),blue,3);curve(X(t),Z(s[11]),green,3)
text(360,457,'Energy median',16,blue);text(290,512,'Energy per quantum',16,green)
text(535,466,'The fine count continues to 4800.',15)
text(535,495,'The coarse grid exceeds 5% ultraviolet energy',15)
text(535,517,'after 1240. Its late decline is unreliable.',15)
text(526,611,'Elapsed model time  m t',17,anchor='middle',weight=700)
print('</svg>')
