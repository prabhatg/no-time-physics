"""Two positive outcomes with matching public records."""
import csv
rows=list(csv.DictReader(open('ledger.csv')))
svg=['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 410" width="880" height="410">
<title>Two runs with the same fuel and final carrier inventories disagree on B</title>
<rect width="880" height="410" fill="#f6fafc"/>
<g font-family="DejaVu Sans,sans-serif" fill="#18364e">
<text x="32" y="45" font-size="24" font-weight="bold">Same final inventories, different signed readings</text>
<text x="32" y="78" font-size="16">Both runs use 2 A, 3 B, 2 R and 4 bypass fuel tokens. All transfers succeed.</text>
<text x="292" y="118" font-size="14">−4</text><text x="481" y="118" font-size="14">0</text><text x="756" y="118" font-size="14">+6</text>
<path d="M300 130H763 M300 128V339 M486 128V339 M762 128V339" fill="none" stroke="#b6c9d5"/>
''']
for i,key in enumerate(['A','B','S']):
    y=165+69*i
    label=['Clock A','Clock B','Bypass S'][i]
    svg.append(f'<text x="34" y="{y+5}" font-size="17" font-weight="bold">{label}</text>')
    for j,color in enumerate(['#007369','#974102']):
        r,=[r for r in rows if r['comparison']=='positive_min' and int(r['id'])==j and r['event']=='11']
        v=int(r[key])
        end=486+46*v
        z=y-10+21*j
        svg.append(f'<path d="M486 {z}H{end}" stroke="{color}" stroke-width="12"/><circle cx="{end}" cy="{z}" r="6" fill="{color}"/><text x="{end+14 if v>=0 else end-33}" y="{z+5}" font-size="15" fill="{color}">{v}</text>')
svg.append('''<text x="32" y="379" fill="#007369" font-size="17">Run 1</text><text x="116" y="379" fill="#974102" font-size="17">Run 2</text><text x="282" y="379" font-size="17">Both satisfy A = B + S, in carrier units.</text></g></svg>''')
open('return.svg','w').write('\n'.join(svg)+'\n')
