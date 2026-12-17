from math import log10
import re
def scores():
    for line in open('score.log'):
        if line.startswith('pooled '):
            base=float(re.findall(r'\[([\d.]+) ',line)[-1])
        if line.startswith('unique finite'):
            v=list(map(float,re.findall(r'\[([\d.]+) ',line)))
            yield base,sum(v)/2
def label(x,y,s,size=16,color='#1c3549',pos='start',w=400):
    print(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{size}" font-weight="{w}" text-anchor="{pos}" fill="{color}">{s}</text>')
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 465"><rect width="940" height="465" fill="#f8fbfa"/>')
label(28,39,'Curvature from two counts in a de Sitter diamond',25,w=700)
label(28,69,'Absolute error in H², pooled synthetic records. The axis is logarithmic.',17)
def x(y):return 207+154*log10(y/.5)
label(28,110,'ρ/H⁴',16,w=700)
label(125,110,'Age × H',16,w=700)
for v in (1,10,100,1000):
    print(f'<path d="M{x(v)} 121v234" stroke="#9ab1b6" stroke-dasharray="3 3"/>')
    label(x(v),110,f'{v}%',16,pos='middle')
for i,(a,b) in enumerate(scores()):
    y=145+38*i
    label(28,y+6,'100' if i<3 else '10,000')
    label(155,y+6,[1,3,6][i%3])
    m,n=[x(100*abs(t-1)) for t in (a,b)]
    print(f'<path d="M{m} {y}H{n}" stroke="#9ab1b6" stroke-width="2"/><circle cx="{m}" cy="{y}" r="7" fill="#bd5220"/><rect x="{n-6}" y="{y-6}" width="12" height="12" fill="#00675f"/>')
print('<circle cx="37" cy="389" r="7" fill="#bd5220"/><rect x="388" y="383" width="12" height="12" fill="#00675f"/>')
label(55,395,'Continuum inversion')
label(411,395,'Finite-density inversion (exploratory)')
label(28,436,'Only one finite-density estimate clears 1%. Markers show point estimates, without sampling intervals.',16)
print('</svg>')
