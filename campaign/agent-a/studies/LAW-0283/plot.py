from pathlib import Path
from fractions import Fraction
rows=Path('ensemble.log').read_text().split('old 8\n')[1]
v=[[float(Fraction(s.split()[0])) for s in rows.split(k+'\n')[1].splitlines()[:4]] for k in ['uniform','first']]
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 370" width="920" height="370"><rect width="920" height="370" fill="#f8fafc"/><g font-family="sans-serif" fill="#1c3447">')
def label(x,y,s,size=14,c='#152940',anchor='start'):
    print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{anchor}">{s}</text>')
def line(x,y,u,w,c,t=1):
    print(f'<line x1="{x:.3f}" x2="{u:.3f}" y1="{y}" y2="{w}" stroke="{c}" stroke-width="{t}"/>')
blue='#205eaf';red='#a93619';gray='#546779'
label(26,34,'The two shears separate at the first lattice momentum',23)
label(26,63,'Eight old sites   ·   fixed curvature coupling   ·   connected response multiplied by t⁸',16,gray)
for t in range(-350,51,50):
    x=770+t*1.59
    line(x,94,x,279,'#8298ab' if t==0 else '#d5dfe6')
    label(x,302,str(t),14,gray,'middle')
for j,s in enumerate(['Axis cross','Axis plus','Diagonal cross','Diagonal plus']):
    y=114+j*47
    label(26,y+6,s,17)
    a,b=[770+u[j]*1.59 for u in v]
    line(a,y,b,y,'#8da4b6',3)
    for x,c,r in [(a,blue,9),(b,red,5)]:
        print(f'<circle cx="{x:.3f}" cy="{y}" r="{r}" fill="{c}"/>')
label(26,344,'●  Uniform',16,blue)
label(180,344,'●  First mode',16,red)
label(384,344,'Contact terms included. These values are not pole residues.',15,gray)
print('</g></svg>')
