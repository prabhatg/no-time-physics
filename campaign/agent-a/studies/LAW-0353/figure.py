"""The two costs, from stored replay outputs."""
import math
rows=[list(map(float,r.split()[:4])) for r in open("cone.log") if r.startswith("8 ")]
scale=[list(map(float,r.split())) for r in open("joint.log") if len(r.split())==7 and r[0].isdigit()][:7]
assert len(rows)==len(scale)==7
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 482" font-family="DejaVu Sans, sans-serif" fill="#162e44"><rect width="100%" height="100%" fill="#fcfcfa"/>']
def txt(x,y,v,size=14,anchor='start',color='#162e44',bold=400):
    s.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{bold}" fill="{color}">{v}</text>')
def line(x,y,X,Y,c):
    s.append(f'<path d="M{x} {y} L{X} {Y}" stroke="{c}"/>')
txt(36,40,'Can the same fluctuations explain today and the expansion history?',23,bold=700)
txt(36,69,'Eight intervals in log(1 + redshift)   /   Signed events in nested past cones   /   Flat reference',15)
for j,(title,ticks) in enumerate([('Distance penalty',[0,10,20,30,40]),('Today in standard deviations',[1,2,5,10,20,40])]):
    x=72+451*j
    y=lambda v:345-(v*5.3 if not j else 210*math.log(v/.6)/math.log(40/.6))
    txt(x,110,title,18,bold=700)
    for h in ticks:
        txt(x-12,y(h)+5,h,13,'end')
        line(x,y(h),x+337,y(h),'#d6dcdf')
    limit=6 if not j else 2
    line(x,y(limit),x+337,y(limit),'#a5452b')
    txt(x+346,y(limit)+4,str(limit),14,color='#a5452b')
    for i,(r,q) in enumerate(zip(rows,scale)):
        u=x+56*i
        v=r[3] if not j else q[1]
        c='#00776d' if v<=limit else '#b1442c'
        s.append(f'<circle cx="{u}" cy="{y(v):.2f}" r="6" fill="{c}"/>')
        txt(u,381,('%g'%r[1]).lstrip('0'),13,'middle')
    txt(x+168,405,'RMS amplitude α',14,'middle')
txt(36,440,'Lower is better. The lines mark a descriptive loss of 6 and a two-standard-deviation check.',14)
txt(36,462,'No tested amplitude clears both. The right panel uses a log scale and assumes zero mean.',14)
open('tests.svg','w').write('\n'.join(s+['</svg>'])+'\n')
