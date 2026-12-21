from pathlib import Path
import re
log=Path('optical.log').read_text()
def at(key):
    return float(re.search(r'plus \('+key+r'\).*?\[([.0-9]+)',log).group(1))
low=at('2, 1, 0')
high=at('2, 0, 1')
assert 7389<3*(high-low)<7391
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="365" viewBox="0 0 900 365" role="img" aria-labelledby="title desc">',
'<title id="title">Three-photon outcome forecasts</title>',
'<desc id="desc">The two preparations have the same pair overlaps. Reversing one internal phase swaps which cyclic group is more likely.</desc>',
'<rect width="900" height="365" rx="12" fill="#f6f8fa"/>','<g font-family="DejaVu Sans, sans-serif" fill="#17354b">']
def label(x,y,t,size=15,anchor='start',w=400):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{w}">{t}</text>')
label(26,39,'Three photons reveal a phase that pairs miss',25,w=700)
label(26,68,'Expected decoded counts per 100,000 heralded trials at each phase setting')
for i in range(6):
    x=245+110*i
    svg.append(f'<path d="M{x} 107V280" stroke="#cfdae2"/>')
    label(x,101,f'{i*5}k' if i else '0',13,'middle')
for i,(name,colors) in enumerate([('Phase +π/2',[low,high]),('Phase −π/2',[high,low])]):
    y=125+i*92
    label(26,y+30,name,17,w=700)
    for j,(n,c) in enumerate(zip(colors,['#bb562d','#00766f'])):
        w=3*n*.022
        svg.append(f'<rect x="245" y="{y+32*j}" width="{w:.3f}" height="25" rx="2" fill="{c}"/>')
        label(226,y+18+32*j,['210 group','201 group'][j],14,'end')
        label(round(255+w),y+18+32*j,f'{3*n:,.0f}',15,w=700)
label(26,313,'Each group includes all three cyclic rotations. The predicted difference reverses by changing the phase.',14)
label(26,340,'Other triples and incomplete detections remain in the trial total. No hardware data were collected.',14)
svg.append('</g></svg>')
Path('results.svg').write_text('\n'.join(svg)+'\n')
