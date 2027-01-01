ink='#112e49'; teal='#007364'; red='#a3341f'; gray='#4c6373'; grid='#ccd8da'
z=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="495" font-family="DejaVu Sans,sans-serif"><title>Recoil visibility and beam speed tests.</title><rect width="1120" height="495" fill="#f9fbfa"/>']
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
label(36,40,'Can the initial recoil determine which charges get counted?',24,ink,b=700)
label(36,70,'Rubidium ion records per electron tag',17,ink,b=700)
label(595,70,'Missing counts at a usable width of 0.48 m',17,ink,b=700)
for i in range(5):
    y=370-60*i
    for x in (88,650):line(x,y,x+408,y)
    label(76,y+5,str(i*25)+'%',13,gray,'end')
    label(640,y+5,'%g%%'%(i*.6),13,gray,'end')
X=lambda p:88+136*(log10(p)-2)
Y=lambda v:370-240*v
for p in [100,1000,10000,100000]:
    label(X(p),391,f'{p:,}',13,gray,'middle')
curve([(X(10**(2+i/100)),Y(1-(1+(10**(2+i/100)/7457.83)**2)**-4)) for i in range(301)],teal)
for v in [.916,.936]:
    line(88,Y(v),496,Y(v),red,1)
label(95,129,'Measured 92.6 ± 1.0%',14,red,b=700)
dot(X(200),Y(.002872),ink,5)
line(X(200),362,X(200),322,ink)
label(98,305,'At 200 eV/c',14,ink,b=700)
label(98,322,'≤ 0.288%',14,ink)
label(387,230,'Model',14,teal,b=700)
label(292,417,'Axial impulse (eV/c, log scale)',14,ink,'middle')
for v in [537,737,937,1137]:
    label(650+(v-537)*.68,391,str(v),13,gray,'middle')
for f,g,c in [(1.15978,1.15978,ink),(1.4497,1.4497,teal),(.973127,2.06042,red)]:
    line(650,370-f*100,1058,370-g*100,c,3)
    for x,y in [(650,f),(1058,g)]:dot(x,370-y*100,c,4)
label(1057,150,'8.698 µs time cut',14,red,'end',700)
label(650,213,'6.959 mm spatial cut',14,teal,b=700)
label(1058,279,'Constant loss',14,ink,'end',700)
label(854,417,'Neutron speed (m/s)',14,ink,'middle')
label(36,456,'Left   The measured band is a count ratio. The initial recoil cap assumes field-free separation.',14,gray)
label(36,479,'Right   Design predictions only. All three controls agree at 800 m/s with a usable width of 0.60 m.',14,gray)
Path("test.svg").write_text(''.join(z)+'</svg>\n')
