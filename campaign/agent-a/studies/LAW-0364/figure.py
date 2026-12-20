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
txt(32,38,'What the count correction fixes',25,ink,700)
txt(32,67,'Four driven responses per expansion history',16,grey)
txt(534,38,'What reaches a telescope?',25,ink,700)
txt(534,67,'Predicted luminosity distance ratio before calibration',16,grey)
line(505,25,505,407)
for j in range(4):
    y=345-j*76
    line(78,y,472,y)
    txt(69,y+5,str(5*j),13,grey,400,'end')
txt(33,98,'Loss in units of squared 1% errors',14,grey)
for j,(bare,rec) in enumerate([(1.69434,.000326892),(14.32785,.00334518)]):
    x=158+201*j
    for p,l,c in [(x,bare,red),(x+54,rec,teal)]:
        h=max(2,15.2*l)
        S.append(f'<rect x="{p-18}" y="{345-h}" width="36" height="{h}" fill="{c}" rx="1"/>')
        txt(p,333-h,('%.2f'%l if l>1 else '%.5f'%l),13,c,700,'middle')
    txt(x+25,371,['Radiation','Matter'][j],16,ink,600,'middle')
txt(105,408,'Bare links',15,red,700)
txt(244,408,'Count correction at N = 10¹²',15,teal,700)
for j in range(4):
    y=345-j*76
    line(587,y,965,y)
    txt(578,y+5,'%.2f'%(1+.1*j),13,grey,400,'end')
line(587,345,965,345,teal,3)
xs=[0,.5,1,2]
ys=[1,1.022516779,1.080423058,1.249058796]
pts=[(587+x*185,345-760*(y-1)) for x,y in zip(xs,ys)]
for a,b in zip(pts,pts[1:]):line(*a,*b,red,2)
for (x,y),z,v in zip(pts,xs,ys):
    S.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{red}"/>')
    txt(x,369,str(z),14,grey,400,'middle')
    if z:txt(x-6,y-15,'%.3f'%v,14,red,700,'middle')
txt(777,391,'Redshift',14,grey,400,'middle')
txt(565,417,'Conserved flux',15,teal,700)
txt(750,417,'Coherent photon loss',15,red,700)
Path('balance.svg').write_text('\n'.join(S+['</svg>'])+'\n')
