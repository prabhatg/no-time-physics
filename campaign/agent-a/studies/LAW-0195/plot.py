import csv
from html import escape
rows=list(csv.DictReader(open('legs/rescore.csv')))
measure=list(csv.DictReader(open('pole/scores.csv')))
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1060 535" role="img"><title>Two separate tests of the moving gap in periodic volumes</title><rect width="1060" height="535" fill="#f7f8f5"/>')
def text(x,y,s,size=16,weight=400,col='#112f42',align='start'):
 print(f'<text x="{x}" y="{y}" font-family="sans-serif" font-size="{size}" font-weight="{weight}" fill="{col}" text-anchor="{align}">{escape(str(s))}</text>')
def line(x,y,u,v,col='#c6d1d4',w=1):
 print(f'<path d="M{x} {y}L{u} {v}" stroke="{col}" stroke-width="{w}"/>')
text(35,43,'How much binding survives motion?',29,700)
text(35,74,'The scalar test uses a periodic contact reference. The electric test keeps every photon occupation.',17)
line(572,101,572,493)
text(35,127,'Scalar exchange with relativistic legs',21,700)
text(35,154,'Moving gap divided by the regime target',16)
def x(r):return round(165+780*(r-.98),2)
for z in [1,1.1,1.2,1.3,1.4]:
 u=x(z);line(u,209,u,428,'#007a6e' if z==1 else '#dbe1df',2 if z==1 else 1)
 text(u,195,z,15,align='middle')
for j,inv in enumerate([16,4,2,1]):
 y=239+j*53
 group=[r for r in rows if int(r['invH'])==inv and r['weight']=='2']
 text(35,y+5,'h = '+('1/'+str(inv) if inv!=1 else '1'),17,600)
 for k,r in enumerate(group):
  m=(float(r['ratioLo'])+float(r['ratioHi']))/2
  color='#116d85' if r['gapPass']=='1' else '#b74525'
  print(f'<circle cx="{x(m)}" cy="{y+4.6*(k-(len(group)-1)/2)}" r="4" stroke="#fff" stroke-width=".7" fill="{color}"/>')
 text(552,y+5,str(sum(v['gapPass']=='1' for v in group))+'/'+str(len(group)),16,600,align='end')
text(35,469,'●   Within 1%',16,600,'#116d85')
text(210,469,'●   Outside 1%',16,600,'#b74525')
text(601,127,'Maxwell model on the rail',21,700)
text(601,154,'Large boxes only, with κℓ above 13',16)
for i,r in enumerate(measure[-2:]):
 y=210+124*i
 text(601,y,'L = '+r['L'],18,700)
 text(601,y+31,'Speed spread at most',16)
 text(1007,y+31,'%.3f%%'%(int(r['spreadHi'])/10000+.0005),19,700,'#116d85','end')
 text(601,y+64,'Gap excess at least',16)
 text(1007,y+64,'%.2f%%'%((int(r['kineLo'])-10**6)//100/100),19,700,'#b74525','end')
 line(601,y+83,1013,y+83)
text(601,463,'The moving energy has a loose lower bound.',15)
text(601,485,'The size of the excess remains uncertain.',15)
print('</svg>')
