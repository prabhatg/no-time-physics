from pathlib import Path
# Header ends at sharpScaled. Read the seven numeric columns from the right.
data=[list(map(float,line.split()[-8:])) for line in Path('wall.log').read_text().splitlines() if line.startswith('soft M')]
ink='#152e48';blue='#1267aa';red='#b24624';gray='#556675'
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 390" width="980" height="390" font-family="DejaVu Sans,sans-serif">','<rect width="980" height="390" fill="white"/>']
def label(x,y,t,size=14,anchor='start',color=ink):
    s.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" text-anchor="{anchor}">{t}</text>')
def line(x,y,a,b,color='#d2dbe2',width=1):
    s.append(f'<line x1="{x}" y1="{y}" x2="{a}" y2="{b}" stroke="{color}" stroke-width="{width}"/>')
label(24,35,'Boundary response at equal gaps',23)
label(24,62,'Scalar pin   /   spin up, positive partner',15,'start',gray)
label(531,35,'Where the support acts',23)
label(531,62,'Thin wall   /   response relative to scalar pin',15,'start',gray)
line(496,15,496,352)
def X(m):return 80+18*(m-4)
def Y(k):return 310-9000*(k-.332)
for k in [.335,.340,.345,.350,.355]:
    label(71,Y(k)+4,f'{k:.3f}',13,'end')
    line(80,Y(k),447,Y(k))
for m in (4,6,10,16,24):label(X(m),330,m,13,'middle')
label(258,353,'bulk mass × radius   (natural units)',14,'middle')
line(80,Y(1/3),447,Y(1/3),gray,1)
label(450,Y(1/3)+5,'⅓')
for p,c in [(0,blue),(1,red)]:
    pts=[(X(m),Y(l*I/3)) for soft,m,l,B,I,J,r,d in data if soft==p]
    for a,b in zip(pts,pts[1:]):line(*a,*b,c,2)
    for x,y in pts:s.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{c}"/>')
label(268,110,'●  sharp wall',15,'start',blue)
label(268,134,'●  smooth wall',15,'start',red)
for j,(t,val) in enumerate([('Wall center',1),('Energy center',0),('Carrier center',-.25)]):
    y=132+j*78
    label(531,y+5,t)
    line(752,y,752+153*val,y,blue if val>=0 else red,21)
    label(752+153*val+(12 if val>=0 else -9),y+5,['+1','0','−¼'][j],15,'start' if val>=0 else 'end')
line(752,95,752,323,gray,2)
label(531,354,'A change of support reverses the measured sign.',14)
label(24,380,'LAW-0457     •     Model calculations only. The vertical scale on the left is expanded.',13,'start',gray)
Path('response.svg').write_text('\n'.join(s+['</svg>'])+'\n')
