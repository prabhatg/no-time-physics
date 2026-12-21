from pathlib import Path
a=[l.split() for l in Path('cut.log').read_text().splitlines()[1:4]]
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 910 398" width="910" height="398">','<rect width="910" height="398" fill="#f8fafb"/>']
def label(x,y,t,z=15,c="#173149",anchor="start"):
    s.append(f'<text x="{x}" y="{y}" fill="{c}" font-family="DejaVu Sans" font-size="{z}" text-anchor="{anchor}">{t}</text>')
def line(x,y,u,v,c='#ccd6dd'):
    s.append(f'<path d="M{x} {y}L{u} {v}" stroke="{c}" />')
label(32,39,"Dirac minus photon contributions to the loop",25)
label(32,68,"Both particles start with the same speed. The difference is positive throughout the interior.",16)
label(64,115,"Difference at each momentum fraction",17)
label(525,115,"Integrated difference",17)
for j in range(4):
    y=320-60*j
    line(65,y,459,y)
    label(52,y+5,format(j*.2,'.1f'),14,anchor="end")
for i in range(5):label(65+i*98.5,343,'%g'%(i/4),14,anchor="middle")
points=' '.join('%.2f,%.2f'%(65+394*x,320-1200*x*(1-x)**2) for x in [i/200 for i in range(201)])
s.append(f'<polygon points="{points}" fill="#d8edea"/><polyline points="{points}" fill="none" stroke="#00746a" stroke-width="3"/>')
label(178,248,"4x(1 − x)²",18,"#00746a")
label(260,375,"Matter momentum fraction x",15,anchor="middle")
for i,(n,value) in enumerate([(r[0],float(r[6])) for r in a]+[('limit',1/3)]):
    y=145+44*i
    label(587,y+15,'1/'+n if i<3 else '0',14,anchor="end")
    w=value*375
    c="#426589" if i<3 else "#00746a"
    s.append(f'<rect x="601" y="{y}" width="{w:.4f}" height="21" fill="{c}"/>')
    label(608+w,y+16,'%.4f'%value if i<3 else "1/3",14,c)
label(526,346,"Rows give virtuality p²/E².",15)
label(526,372,"Common coupling and loop factor removed.",14)
Path('cut.svg').write_text('\n'.join(s+['</svg>'])+'\n')
