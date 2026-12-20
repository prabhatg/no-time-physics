from pathlib import Path
import math
S=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="440" viewBox="0 0 1000 440" font-family="DejaVu Sans, sans-serif"><rect width="100%" height="100%" fill="#f8fafc"/>']
ink='#152c44'
grey='#53687c'
red='#b03731'
teal='#00786d'
def txt(x,y,s,n=15,color=ink,w=400,anchor='start'):
    S.append(f'<text x="{x}" y="{y}" font-size="{n}" fill="{color}" font-weight="{w}" text-anchor="{anchor}">{s}</text>')
def line(x,y,u,v,c='#ccd7df',k=1):
    S.append(f'<path d="M{x} {y} L{u} {v}" stroke="{c}" stroke-width="{k}"/>')
txt(32,38,'Can a clock tick 32 times?',24,ink,700)
txt(32,67,'Share passing the joint 1% target in a matter universe',15,grey)
txt(531,38,'Does light disappear in transit?',24,ink,700)
txt(531,67,'Pantheon+ and DESI DR2 with full covariance',15,grey)
line(505,25,505,405)
for i,label in enumerate(['Direct links','Relay, sparse','Relay, dense','Optical reference']):
    y=120+64*i
    f=[0,713/2048,1,1][i]
    txt(34,y+5,label,15)
    line(186,y,416,y,'#d9e2eb',20)
    if f:line(186,y,186+230*f,y,teal,20)
    txt(480,y+5,('%.1f%%'%(100*f)),15,ink,700,'end')
txt(32,376,'Direct links fail when intervening marks block a hop.',14,grey)
txt(32,401,'The relay assumes tagged chains and ideal delivery.',14,grey)
txt(533,114,'Fitted photon loss amplitude',17,ink,600)
cx=lambda a:685+240*a
for k in [-.5,0,.5,1]:
    line(cx(k),153,cx(k),290)
    txt(cx(k),310,str(k),14,grey,400,'middle')
line(cx(0),149,cx(0),290,teal,2)
line(cx(1),149,cx(1),290,red,2)
line(cx(-.2843224),220,cx(.0156896),220,ink,4)
S.append(f'<circle cx="{cx(-.13350415)}" cy="220" r="7" fill="{ink}"/>')
txt(cx(-.13350415)-7,204,'−0.134',15,ink,700,'end')
txt(cx(0),142,'Conserved',14,teal,700,'middle')
txt(cx(1),142,'Bare loss',14,red,700,'middle')
txt(533,376,'Horizontal interval shows a rise of one in χ².',14,grey)
txt(533,401,'Flat ΛCDM with the matter fraction fitted.',14,grey)
Path('selection.svg').write_text('\n'.join(S+['</svg>'])+'\n')
