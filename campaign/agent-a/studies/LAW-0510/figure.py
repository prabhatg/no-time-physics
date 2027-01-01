ink='#112e49'; teal='#007364'; red='#a3341f'; gray='#4c6373'; grid='#ccd8da'
z=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="495" font-family="DejaVu Sans,sans-serif"><title>The cost of delaying charge transport.</title><rect width="1120" height="495" fill="#f9fbfa"/>']
def line(x,y,u,v,c=grid,w=1):
    z.append(f'<path d="M{x:.3f} {y:.3f}L{u:.3f} {v:.3f}" stroke="{c}" stroke-width="{w}"/>')
def label(x,y,s,size=14,c=ink,a='start',b=400):
    z.append(f'<text x="{x:.3f}" y="{y:.3f}" fill="{c}" font-size="{size}" font-weight="{b}" text-anchor="{a}">{s}</text>')
def dot(x,y,c,r):
    z.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
def curve(vals,c):
    pts=' '.join('%.3f,%.3f'%xy for xy in vals)
    z.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="3"/>')
from math import log10
from pathlib import Path
label(34,43,'How much does interference buy?',27,ink,b=700)
label(35,78,'Each comparison uses the measured electromagnetic coupling.',16,gray)
line(555,103,555,454)
label(35,128,'Inertial mass × light speed² / rest energy',18,ink,b=700)
label(35,157,'A value of 1 would match the observed scales.',14,gray)
label(583,128,'Muonic hydrogen, first threshold interval',18,ink,b=700)
label(583,157,'Scalar contribution alone, assuming point charges.',14,gray)
X=lambda v:195+305*v
for v in [0,.25,.5,.75,1]:
    line(X(v),185,X(v),382)
    label(X(v),407,f'{v:g}',14,gray,'middle')
for i,(name,v,c) in enumerate([('Recoil data',.999991881,teal),('Eight steps',.51297,red),('Charge eight',.000941,red),('Earlier rotor',2.63e-8,red)]):
    y=205+53*i
    label(35,y+5,name,15)
    line(X(0),y,X(v),y,c,4)
    dot(X(v),y,c,6)
    label(X(v)+13 if v<.9 else X(v)-9,y-9,['0.999992','0.513','below 0.001','below 0.000001'][i],14,c,'start' if v<.9 else 'end',700)
Y=lambda v:725+v*326/5500
for v in [0,2000,4000]:
    line(Y(v),185,Y(v),382)
    label(Y(v),407,str(v),14,gray,'middle')
for i,(name,v) in enumerate([('Total observed',202.3706),('128 copies',1284.88),('256 copies',2569.76),('512 copies',5139.51)]):
    y=205+i*53
    label(583,y+5,name,15)
    c=teal if i==0 else red
    line(Y(0),y,Y(v),y,c,6)
    label(Y(v)+9,y+5,f'{v:,.0f}',14,c,b=700)
label(1057,407,'meV',14,gray,'end')
label(35,452,'Leading predictions in the weak, harmonic regime.',15,gray)
label(583,452,'Separate test granting a relativistic completion.',15,gray)
z.append('</svg>')
Path('test.svg').write_text('\n'.join(z)+'\n')
