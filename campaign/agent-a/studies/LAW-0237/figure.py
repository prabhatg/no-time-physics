from pathlib import Path
print('''<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="510" viewBox="0 0 1040 510">
<title>Static compact star with externally prescribed clock ratios</title>
<rect width="1040" height="510" fill="#fafaf7"/>
<g font-family="DejaVu Sans,sans-serif" fill="#102b41">''')
def label(x,y,t,size=15,anchor='start',color='#102b41',bold=400):
    print(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{bold}" fill="{color}">{t}</text>')
def line(x,y,X,Y,c,w=1):
    print(f'<path d="M{x},{y} L{X},{Y}" stroke="{c}" stroke-width="{w}" />')
label(40,41,'The angular response fails inside the star’s outer 1%',25,bold=700)
label(41,71,'Weak static profile   /   A = 1, B = −1   /   surface load 1,000   /   positive sign required for each determinant',16)
data=sorted((float(p[0]),*map(float,p[-3:])) for s in Path('exterior/profile.log').read_text().splitlines() if 'time radial angular determinant' in s for p in [s.split()])
assert len(data)==102
x=lambda a: 94+715*a
y=lambda d: 294-147*d
print(f'<rect x="{x(.61462884)}" y="133" width="{715*(1-.61462884)}" height="257" fill="#fcebe4"/>')
for d in [-.5,0,.5,1]:
    line(94,y(d),809,y(d),'#a9b9c1' if d else '#102b41',1 if d else 1.5)
    label(78,y(d)+5,str(d),14,'end')
for i in range(6):
    X=x(i/5)
    line(X,390,X,396,'#8d9ba3')
    label(X,416,f'{.99+i/500:.3f}',14,'middle')
for j,c,t,ty in [(1,'#3367a2','Time',281),(2,'#007c69','Radial',161),(3,'#bc4529','Angular',369)]:
    coords=' '.join(f'{x(row[0]):.3f},{y(row[j]/data[0][j]):.3f}' for row in data)
    print(f'<polyline points="{coords}" stroke="{c}" stroke-width="3.5" fill="none"/>')
    label(827,ty,t,17,color=c,bold=700)
for X,c in [(x(.61462884),'#bc4529'),(x(.9965381),'#3367a2')]:
    print(f'<circle cx="{X}" cy="294" r="5" fill="{c}"/>')
label(94,115,'Determinant / value at start of layer',15)
label(579,200,'Angular sign failure',15,color='#bc4529',bold=700)
label(451,449,'Visible radius / surface radius',16,'middle')
label(40,487,'At radius 0.997 the angular growth rate is 0.69986 × hub wave number. The time determinant crosses zero later.',15)
print('</g></svg>')
