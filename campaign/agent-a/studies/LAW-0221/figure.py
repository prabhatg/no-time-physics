"""Audited outward intervals from current/check.log at the three finite settings."""
import re
from pathlib import Path
def values(s):return [float(x) for x in re.findall(r'\[([.0-9]+) ',s)]
data=[values(s) for s in Path("current/check.log").read_text().splitlines() if s.startswith('base bounds')]
assert len(data)==3
print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 388" role="img">
<title>Identical linear response, distinct current absorption</title>
<desc>Base and tilted scalar determinants separate at all three timelike settings including read errors. Another compensated rival overlaps the base.</desc>
<rect width="900" height="388" rx="15" fill="#f4f7fa"/>
<g font-family="Arial,sans-serif" fill="#172e42">
<text x="32" y="40" font-size="25" font-weight="bold">What a reciprocal source misses</text>
<text x="32" y="72" font-size="17">Normalized current absorption R(S) × 1000, with ±1% bandwidth and ±0.1 read error on this scale</text>
<rect x="34" y="98" width="19" height="13" rx="2" fill="#0a7371"/><text x="64" y="111" font-size="16">Base and two-window rival</text>
<rect x="335" y="98" width="19" height="13" rx="2" fill="#ac4e1b"/><text x="364" y="111" font-size="16">Tilted determinant</text>''')
for i in range(10):
    x=125+i*80
    print(f'<path d="M{x} 133v175" stroke="#cbd6dc"/><text x="{x}" y="331" font-size="16" text-anchor="middle">{i}</text>')
for j,row in enumerate(data):
    y=156+j*63
    print(f'<text x="32" y="{y+6}" font-size="17" font-weight="bold">S = {j+1}</text>')
    for k,col in enumerate(['#0a7371','#ac4e1b']):
        l,r=row[2*k:2*k+2]
        print(f'<rect x="{125+(l-.000100001)*80000:.2f}" y="{y-9}" width="{(r-l+.000200002)*80000:.2f}" height="18" rx="3" fill="{col}"/>')
print('<text x="32" y="367" font-size="16">Conditional predictions in tower units. No experimental data. A fourth setting at S = 8 tests the remaining rival.</text></g></svg>')
