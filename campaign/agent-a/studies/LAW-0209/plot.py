from math import log
import re
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 425" font-family="sans-serif"><rect width="920" height="425" fill="#f7fafb"/>')
def txt(x,y,s,size=15,c='#142f42',a='start'):
 print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{a}">{s}</text>')
def line(x,y,X,Y,c='#d2dfe5',w=1):
 print(f'<path d="M{x} {y} L{X} {Y}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):
 print(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5.6" fill="{c}"/>')
txt(30,36,'How much binding do three scattering readings determine?',24)
txt(30,64,'Same scattering at energies 1 and 4. The third reading at energy 2 fixes a mean over hidden levels.',16)
x=lambda v: 205+(v-.98)*14700
for tick in [.98,.99,1.,1.01]:
 line(x(tick),92,x(tick),325,'#647882' if tick==1 else '#cfdae1',2 if tick==1 else 1)
 txt(x(tick),350,f'{tick:.2f}%',15,a='middle')
txt(x(1.)+7,105,'gate',14)
vals=[float(row.split('[')[1].split()[0]) for row in open('boundary.log') if row.startswith('binding residue')][:3]
mix=float(next(row for row in open('third.log') if row.startswith('one level')).split('[')[2].split()[0])
for i,(v,t) in enumerate(zip([vals[0],vals[1],mix,vals[2]],['Level 9','Level 16','Mixture 9 and 64','Level 64'])):
 y=137+i*55;u=100*(v-1)
 c='#006e67' if u<=1 else '#ac4718'
 txt(30,y+5,t,16)
 line(205,y,700,y)
 line(x(1),y,x(u),y,c,3);dot(x(u),y,c)
 txt(718,y+5,f'{u:.6f}%  '+('pass' if u<=1 else 'miss'),16,c)
line(180,192,180,247,'#42769a',2)
for y in [192,247]:line(172,y,180,y,'#42769a',2)
txt(30,386,'Increase over Coulomb binding. The two middle rows agree at all three energies.',17)
txt(30,411,'Synthetic elastic inputs in Coulomb energy units. The mixture assigns weight 24/55 to level 9.',14,'#4b606c')
print('</svg>')
