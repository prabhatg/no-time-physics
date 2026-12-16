from pathlib import Path
import re
import math
raw=Path('verify.log').read_text()
a,b=map(float,re.findall(r'\[([0-9.]+) \+/',next(s for s in raw.splitlines() if s.startswith('untapered')))[:2])
T=b+(a*a-b*b)/2
print("""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 418" role="img" aria-label="Adding the required second-order matching term moves the attraction from below the critical line to above it.">
<rect width="920" height="418" rx="12" fill="#f4f6f8"/>
<g font-family="system-ui,sans-serif" fill="#142d40">
<text x="36" y="45" font-size="23" font-weight="700">Matching restores the high-momentum instability</text>
<text x="36" y="78" font-size="16">Singlet attraction divided by free energy on broad log-momentum packets</text>""")
def X(val):return 239+val*283
for i,(tag,v) in enumerate([('Original exchange',a),('Taper alone',b),('Taper + correction',T)]):
 y=134+i*69
 col='#006d72' if v<1 else '#a04124'
 print(f'<text x="36" y="{y+21}" font-size="16">{tag}</text><rect x="239" y="{y}" width="{v*283:.2f}" height="31" rx="3" fill="{col}"/><text x="{X(v)+10:.2f}" y="{y+22}" font-size="17" font-weight="600">{v:.4f}</text>')
for v in [0,0.5,1,1.5,2]:
 print(f'<path d="M{X(v)} 315v6" stroke="#738397"/><text text-anchor="middle" x="{X(v)}" y="343" font-size="14">{v:g}</text>')
print("""<path d="M239 315 H805" stroke="#738397"/>
<path d="M522 118V314" stroke="#142d40" stroke-width="2" stroke-dasharray="4 4"/>
<text x="522" y="109" text-anchor="middle" font-size="14" font-weight="600">Instability above 1</text>
<text x="36" y="386" font-size="15">Unbounded momentum, fixed projected photon, no independent repulsive kernel.</text></g></svg>""")
