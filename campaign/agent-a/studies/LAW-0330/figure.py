import math
def x(t):return 94+1000*(t-.4)
def y(g):return 350-260*g
def line(a,b,c,d,col='#d7e1e9',style=''):
 print(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{col}" {style}/>')
def text(a,b,s,sz=15,anchor='start',col='#132f46'):
 print(f'<text x="{a}" y="{b}" font-size="{sz}" text-anchor="{anchor}" fill="{col}">{s}</text>')
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 670" font-family="sans-serif"><rect width="800" height="670" fill="white"/>')
text(42,43,'Where does the curvature triangle change sign?',26)
text(42,73,'3 + 1 dimensional scalar vacuum    /    128³ periodic sites    /    minimal coupling',16)
colors=['#253e56','#c45218','#7950a3','#008473']
for i,name in enumerate(['Continuum','k = 5','k = 10','k = 20']):
 a=105+157*i
 line(a,111,a+26,111,colors[i],'stroke-width="3"')
 text(a+34,116,name)
for i in range(-4,4):
 b=y(i/5)
 line(94,b,694,b,'#44566a' if not i else '#d7e1e9')
 text(77,b+5,f'{i/5:.1f}',15,'end')
for i in range(4,11):
 a=x(i/10)
 line(a,157,a,574)
 text(a,606,f'{i/10:.1f}',15,'middle')
text(395,645,'Apex height / half base   (ℓ / k)',18,'middle')
print('<g transform="translate(23,365) rotate(-90)">')
text(0,0,'Normalized third moment Γ',17,'middle')
print('</g>')
a=x(math.sqrt(2*math.sqrt(3)-3))
line(a,155,a,574,'#435867','stroke-dasharray="5 5"')
text(a+10,557,'Continuum zero  0.68125')
D=[list(map(float,s.split())) for s in open('angles.dat')]
for i,k in enumerate([0,5,10,20]):
 points=[(t,g) for r,_,t,g,_ in D if r==k] if k else [(t,math.sqrt(2/3)*2/3*(1-4*(1-t*t)/(1+t*t)**2)) for t in (j/1000 for j in range(400,1001))]
 coords=' '.join(f'{x(t):.2f},{y(g):.2f}' for t,g in points)
 print(f'<polyline points="{coords}" fill="none" stroke="{colors[i]}" stroke-width="2.6"/>')
 if k:
  for t,g in points:print(f'<circle cx="{x(t):.2f}" cy="{y(g):.2f}" r="{7-i}" fill="{colors[i]}"/>')
print('</svg>')
