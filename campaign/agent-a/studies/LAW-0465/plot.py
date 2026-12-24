"""Plot from rounded tables only. Axis units are dimensionless."""
from pathlib import Path
lines=Path('birth.log').read_text().splitlines()
Q,h,E,crit=[float(lines[1].split()[i]) for i in (3,4,5,8)]
i=next(s for s in lines if s.startswith('integrated')).split()
hist,cost=map(float,[i[-3],i[-2]])
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 430" role="img" aria-label="Charge per wavelength cube compared with isolated droplet threshold"><rect width="900" height="430" fill="#f5f8fb"/>']
def label(x,y,text,size=18,color='#162e48',weight=400,anchor='start'):
    svg.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}">{text}</text>')
def X(q):return round(66+.55*q,1)
label(44,47,'Can a single wavelength supply one isolated droplet?',27,weight=700)
label(44,80,'Same endpoint   x = 0.382      |      Available energy per charge = 1.0980',19)
for j,(q,e,c,n) in enumerate([(Q,E,'#a74024','Fastest at breakup'),(hist,cost,'#086859','Largest integrated gain in radiation')]):
    y=142+120*j
    label(66,y,n,19,weight=600)
    svg.append(f'<rect x="66" y="{y+13}" width="{X(q)-66:.1f}" height="43" rx="4" fill="{c}"/>')
    label(X(q)-14,y+42,f'{q:,.1f}',22,'white',700,'end')
    label(66,y+80,f'Cost per charge  {e:.4f}    ({(e/h-1)*100:+.2f}%)',17,c,600)
a=X(crit)
svg.append(f'<path d="M{a} 129 V332" stroke="#162e48" stroke-width="2" stroke-dasharray="6 4"/>')
label(a,119,f'Threshold  {crit:.1f}',18,weight=700,anchor='middle')
for q in [0,250,500,750,1000,1250]:
    label(X(q),382,str(q),16,anchor='middle')
label(450,414,'Normalized charge in a wavelength cube',17,anchor='middle')
Path('response.svg').write_text(''.join(svg)+'</svg>\n')
