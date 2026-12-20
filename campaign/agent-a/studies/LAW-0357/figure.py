"""Side-on branching vs conditional soft ratio and a missing-energy disk."""
import csv,math
from pathlib import Path
rows=list(csv.DictReader(open('sky.csv')))
data=[r for r in rows if float(r['k'])==.25 and float(r['phi'])==0 and (r['i'],r['j'])==('0','1')]
P,E,F=[float(data[0][k]) for k in ('p','Epos','Eneg')]
br=[float(s.split()[11]) for s in Path('decay.log').read_text().splitlines()[2:7]]
S=['<svg xmlns="http://www.w3.org/2000/svg" width="1140" height="480" viewBox="0 0 1140 480"><rect width="1140" height="480" fill="#f5f7fa" rx="12"/>']
def txt(x,y,t,n=15,a='start',b=400,color='#11283c'):
    S.append(f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="DejaVu Sans,sans-serif" font-size="{n}" font-weight="{b}" fill="{color}">{t}</text>')
def line(x,y,z,w,c='#b4c4d2',l=1):
    S.append(f'<path d="M{x:.2f} {y:.2f} L{z:.2f} {w:.2f}" stroke-width="{l}" stroke="{c}"/>')
def pt(x,y,r,c,d):
    S.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{c}" stroke="{d}" stroke-width="2"/>')
blue='#096a88'; red='#bd4c27'
txt(30,40,'Which predictions survive a change of source?',25,b=700)
for j,t in enumerate(['1   Primary decays','2   Two outgoing tracks','3   Unseen energy']):
    txt(30+j*370,87,t,19,b=700)
for i in [380,755]:line(i,70,i,445)
txt(30,113,'Same two masses, different mixed fraction',14)
for j,(i,c) in enumerate([(1,blue),(4,red)]):
    y=200+j*98
    txt(45,y-29,('κ = 0.25','κ = 1.73660')[j],17)
    line(45,y,340,y,'#d6e1eb',32)
    line(45,y,45+295*br[i],y,c,32)
    txt(53,y+5,f'{100*br[i]:.2f}%',16,b=700,color='white')
txt(45,366,'Conditional on primary two-body decay.',14)
txt(45,389,'The heavier daughter can decay again.',14)
txt(400,113,'Reduced ratio H / A² in the mixed channel',14)
for y in [0,.25,.5]:
    line(452,338-365*y,715,338-365*y)
    txt(443,343-365*y,str(y),13,'end')
for c in [-1,0,1]:
    txt(583.5+131.5*c,359,str(c),13,'middle')
for s,c in [(1,blue),(-1,red)]:
    pts=[]
    for i in range(199):
        t=(i-99)/100
        pts.append('%.2f,%.2f'%(583.5+131.5*t,338-365*(E-P*s*t)*(F+P*s*t)/2))
    S.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{c}" stroke-width="3"/>')
for r in data:
    pt(583.5+131.5*float(r['cos']),338-365*float(r['H_over_A2']),3,'white',blue)
txt(582,382,'cos θ to the positive track',14,'middle')
txt(586,411,'Light charge +     /     heavy charge +',14,'middle')
line(450,420,566,420,blue,3);line(592,420,714,420,red,3)
txt(780,113,'Allowed tensor signal with 4 missing units',14)
pt(946,249,109,'#e2f0f4',blue)
line(804,249,1085,249);line(946,129,946,367)
for x,t,c in [(837,'−0.4',red),(946,'3.6',blue),(1055,'7.6',blue)]:
    pt(x,249,5,c,c);txt(x,276,t,15,'middle',600)
line(848,217,848,255,red,1)
txt(948,391,'Both signs of plus strain are possible.',14,'middle')
txt(948,416,'Vertical axis is cross polarization.',14,'middle')
txt(30,457,'LAW-0357     •     Dimensionless synthetic predictions     •     Panels 1–2 use M = 2. Panel 3 uses the separate M = 14 control.',14)
Path('tests.svg').write_text(''.join(S)+'</svg>\n')
