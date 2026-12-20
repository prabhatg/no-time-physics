"""Render tabulated errors and all-trial success from replay logs."""
from pathlib import Path
v=Path('cones.log').read_text().splitlines()
w=Path('nested.log').read_text().splitlines()
def series(mark):
    return [float(a.split()[3])*100 for a in v if a.startswith(mark)]
doses=['384','1,536','6,144','24,576']
rows=[('Duration  O → X',series('0 TX'),'#087b70'),
      ('Separation  XY  from O',series('0 DXY'),'#b4462a'),
      ('Separation  XY  from earlier O′',series('-0.2 DXY'),'#38569a')]
S=['<svg xmlns="http://www.w3.org/2000/svg" width="950" height="550" viewBox="0 0 950 550" font-family="DejaVu Sans,sans-serif" fill="#172942"><rect width="950" height="550" fill="#f7fafb"/>']
def text(x,y,t,size=15,c='#172942'):
    S.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}">{t}</text>')
def rect(x,y,w,h,c):
    S.append(f'<rect x="{x}" y="{y}" width="{w:.2f}" height="{h}" rx="2" fill="{c}"/>')
text(30,42,'LAW-0349    How far do the same counts take us?',26)
text(30,79,'Flat model    •    Relative RMS error among defined readings',19)
for j,d in enumerate(doses):
    text(311+155*j,115,d)
for i,(name,errors,c) in enumerate(rows):
    y=155+55*i
    text(30,y,name,15,c)
    for j,e in enumerate(errors):
        x=311+155*j
        rect(x,y-11,2.2*e,11,c)
        text(4+x+2.2*e,y,f'{e:.1f}%',14,c)
text(30,308,'At dose 384 the XY reader at O lost 821 of 2,048 trials. At 6,144 and 24,576 none were lost.',15)
rect(30,329,886,1,'#afc0ca')
text(30,366,'Curved model    •    Fraction within 15% of H, including missing trials in the denominator',18)
for j,(label,line) in enumerate(zip(['24,576','1 million','1 billion'],w)):
    p=float(line.split()[-1])
    y=404+j*39
    text(30,y,label)
    rect(145,y-14,547,15,'#e0e6eb')
    rect(145,y-14,547*p,15,'#38569a')
    text(709,y,'%.1f%%'% (100*p))
    text(790,y,line.split()[2]+' lost')
text(30,529,'2,048 trials per dose   •   synthetic data   •   calibrated intensity and geometry family',14)
Path('precision.svg').write_text(''.join(S)+'</svg>\n')
