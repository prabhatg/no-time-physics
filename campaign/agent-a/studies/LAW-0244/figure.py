"""Sampled inverse solutions. Plot linear energy relative to today's target."""
from pathlib import Path
rows=[list(map(float,l.split())) for l in Path('inverse.log').read_text().splitlines()[1:8]]
mins=[float(l.split()[-2]) for l in Path('profile.log').read_text().splitlines() if 'refined_sample' in l]
assert len(rows)==len(mins)==7
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 505" width="940" height="505" role="img"><title>Incoming coherent energy needed to match dark matter</title><rect width="940" height="505" fill="#f8fafc"/>')
def label(x,y,s,size=16,c='#183b51',weight=400,anchor='start'):
    print(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{size}" font-weight="{weight}" fill="{c}" text-anchor="{anchor}">{s}</text>')
label(35,47,'How much dark matter must arrive before the crossover?',26,weight=700)
label(35,82,'Smallest incoming energy found, in units of the cold target after expansion',18)
for tick in range(0,121,20):
    x=185+5.4*tick
    print(f'<path d="M{x} 118 V417" stroke="#cad7df"/>')
    label(x,444,str(tick)+'%',15,anchor='middle')
for i,((m,*_),v) in enumerate(zip(rows,mins)):
    y=137+43*i
    x=185+540*v
    c='#087263' if i==2 else '#b05226' if i==6 else '#32628a'
    label(35,y+6,f'{m:.2f} meV',17,weight=700)
    print(f'<path d="M185 {y} H{x:.2f}" stroke="{c}" stroke-width="12"/><circle cx="{x:.2f}" cy="{y}" r="8" fill="{c}"/>')
    label(x+17,y+6,'≈ 0% (fitted mass)' if i==2 else f'{v*100:.1f}%',17,c,700)
label(35,482,'LAW-0244   /   Coherent phase optimized numerically   /   Baseline plasma and conserved entropy',15)
print('</svg>')
