"""Plot outward enclosures of D at the two lower fields."""
from pathlib import Path
import re
raw=Path('magnet.log').read_text()
def ends(b):
    row=next(l for l in raw.splitlines() if l.startswith(f'b and finite aperture D lower and upper {b} '))
    low,high=map(float,re.findall(r'\[(-?[.0-9]+) ',row))
    return low-1e-9,high+1e-9
def x(d):return round(552+16*d,3)
print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 328" role="img">
<title>Signed magnetic response over the finite aperture</title>
<desc>At field 20 the minimal response is above 13, at 40 below minus 14. Both older models stay within 2.458 of zero.</desc>
<rect width="880" height="328" rx="14" fill="#f5f8fa"/>
<g font-family="Arial, sans-serif" fill="#142d42">
<text x="26" y="39" font-size="23" font-weight="bold">Signed response D across the detector aperture</text>
<text x="26" y="68" font-size="16">Minimal scalar coupling and the two earlier phase rules in tower units</text>''')
for d in range(-20,16,5):
    col='#587082' if not d else '#c9d4da'
    print(f'<path d="M{x(d)} 90v168" stroke="{col}"/><text x="{x(d)}" y="280" text-anchor="middle" font-size="15">{d}</text>')
for l,y,c,(a,b),txt in [('Minimal, b = 20',112,'#116f6d',ends(20),'13.258 to 13.483'),('Minimal, b = 40',172,'#116f6d',ends(40),'−19.618 to −14.709'),('Both phase rules',232,'#a65521',(-2.458,2.458),'−2.458 to 2.458')]:
    q=x(b)+13 if b<5 else x(a)-13
    align='start' if b<5 else 'end'
    print(f'<text x="26" y="{y+5}" font-size="17">{l}</text><path d="M{x(a)} {y}H{x(b)}" stroke-width="15" stroke="{c}"/><text x="{q}" y="{y+5}" text-anchor="{align}" fill="{c}" font-size="16" font-weight="bold">{txt}</text>')
print('<text x="26" y="311" font-size="15">Bounds on amplitudes, no measurement data. The wider b = 240 interval is tabulated separately.</text></g></svg>')
