"""Draw the Wilson-lattice coefficients from finite grid results."""
from pathlib import Path
rows=[r.split() for r in Path("wilson.log").read_text().splitlines() if r.startswith("numerical") and r.split()[2]=="2"]
assert len(rows)==4
out=['<svg xmlns="http://www.w3.org/2000/svg" width="780" height="304" viewBox="0 0 780 304" role="img" aria-label="One loop anisotropic lattice mismatch across four resolutions">',
'<rect width="780" height="304" fill="#f3f7fa"/>','<g font-family="sans-serif" font-size="14" fill="#12324d">',
'<text x="30" y="36" font-size="21" font-weight="bold">Twice the temporal resolution breaks the speed match</text>',
'<text x="30" y="62">Electron minus photon speed, divided by e²  ·  finite momentum grids</text>']
for i,t in enumerate([.00676,.00678,.00680]):
    y=208-45*i
    out+= [f'<text x="29" y="{y+5}">{t:.5f}</text>',f'<path stroke="#b9c9d8" d="M105 {y} H746"/>']
for row in rows:
    n,v=int(row[1]),float(row[-1])
    x=64+n*6.8
    y=208-2250000*(v-.00676)
    out +=[f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#be4c26"/>',f'<text x="{x:.1f}" y="242" text-anchor="middle">{n}</text>']
out+=['<text x="420" y="271" text-anchor="middle">Points per spatial axis  ·  isotropic result is zero at all sizes (off scale)</text>','</g></svg>']
print('\n'.join(out))
