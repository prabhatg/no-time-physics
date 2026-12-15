from csv import DictReader
r=list(DictReader(open('pair/scores.csv')))
print('<svg xmlns="http://www.w3.org/2000/svg" width="960" height="460" viewBox="0 0 960 460" role="img" aria-label="The projected electromagnetic gap exceeds target by about thirteen percent across the coupling scan">')
print('<rect width="960" height="460" fill="#f8fafb"/><g font-family="DejaVu Sans, sans-serif" fill="#132f43">')
def text(x,y,s,size=15,style=''):
 print(f'<text x="{x}" y="{y}" font-size="{size}" {style}>{s}</text>')
text(40,43,'Does the missing backward process explain the gap?',25,'font-weight="bold"')
text(40,74,'384 sites per side   /   Projected model with face vertices   /   P = 2',17)
text(40,112,'Excess over target',16)
x=lambda k:100+810*(k-.02)/.065
y=lambda v:373-8*v
for v in range(0,31,5):
 print(f'<path d="M100 {y(v)} H910" stroke="#d3dfe3"/>')
 text(46,y(v)+5,str(v)+'%')
print(f'<rect x="100" y="{y(1)}" width="810" height="16" fill="#bedcc9"/>')
s=[a for a in r if a['scheme']=='face' and a['L']=='384' and a['back']=='1']
k0=int(s[1]['kLo'])/1e8
z0=(int(s[1]['S2lo'])/1e8-1)*100
for color,f in [('#a24626',lambda t:z0*t/k0),('#3567aa',lambda t:z0*k0/t)]:
 pts=' '.join(f'{x(j/10000):.2f},{y(f(j/10000)):.2f}' for j in range(245,805,5))
 print(f'<polyline stroke="{color}" fill="none" stroke-width="2.5" stroke-dasharray="6 5" points="{pts}"/>')
text(120,153,'Inverse κ',15,'fill="#3567aa"')
text(770,157,'Linear κ',15,'fill="#a24626"')
for j,a in enumerate(s):
 k=int(a['kLo'])/1e8;v=(int(a['S2lo'])/1e8-1)*100
 print(f'<circle cx="{x(k)}" cy="{y(v)}" r="6" fill="#08675c"/>')
 text(x(k),y(v)-17 if j!=1 else y(v)-32,'%.2f%%'%v,16,'text-anchor="middle" font-weight="bold"')
 text(x(k),407,'%.4f'%k,15,'text-anchor="middle"')
text(134,368,'1% tolerance',13)
text(40,443,'κ from rest binding. Both dashed predictions are matched at the middle strength.',16)
print('</g></svg>')
