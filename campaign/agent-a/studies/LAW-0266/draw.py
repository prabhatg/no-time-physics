from pathlib import Path
# Rounded labels from frontier/bounds.log and endpoint.log
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 412" width="920" height="412">',
   '<rect width="920" height="412" fill="#f7f9fb"/>',
   '<g font-family="DejaVu Sans, sans-serif" fill="#152943">']
def label(x,y,msg,size=16,color='#152943',weight=400,anchor='start'):
    s.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{color}">{msg}</text>')
label(26,40,'Can the charged spectrum keep the light force in range?',24,weight=700)
label(26,73,'Minimum charged cost  C  in 10¹⁸ GeV⁴    •    Linear masses, two-loop gauge model',17)
X=lambda v:246+42*v
u=X(9.607)
s.append(f'<rect x="246" y="123" width="{u-246}" height="198" fill="#e0efec"/>')
for n in range(0,15,2):
    x=X(n)
    s.append(f'<path d="M{x} 123V321" stroke="#c4cfd6"/>')
    label(x,344,n,14,anchor='middle')
for i,(name,n) in enumerate([('Central   /   gap &lt; .25',2.841),('Central   /   gap &lt; .01',12.654),('Input A   /   gap &lt; .25',11.399),('Input B   /   gap &lt; .01',3.146)]):
    x=X(n);y=147+50*i
    color='#08716e' if n<9.607 else '#ad412d'
    s.append(f'<path d="M246 {y} H{x}" stroke="{color}" stroke-width="6"/><circle cx="{x}" cy="{y}" r="8" fill="{color}"/>')
    label(26,y+6,name)
    label(x+15,y+6,f'{n:.2f}',16,color,700)
s.append(f'<path d="M{u} 114V324" stroke="#152943" stroke-width="2" stroke-dasharray="6 4"/>')
label(u,106,'Nominal range cap  9.607',15,weight=700,anchor='middle')
label(26,380,'A and B vary the starting inverse couplings. Dots show approximate infima under each gap limit.',15)
label(26,400,'The shaded side passes the nominal force screen. The 300 TeV case lies off scale at 308.15.',15)
Path('frontier.svg').write_text('\n'.join(s+['</g></svg>','']))
