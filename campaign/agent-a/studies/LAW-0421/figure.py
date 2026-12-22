"""Summary figure from the reproduced isotope and stress calculations."""
from pathlib import Path
from math import log10
rows=Path("closure.log").read_text().splitlines()
r=[r.split() for r in rows if r.startswith("scan pairs")]
v=[float(r.split()[-2]) for r in rows if r.startswith("k_alpha weights")]
v0=float(rows[2].split()[-2])
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="578" viewBox="0 0 1040 578">',
'<rect width="1040" height="578" fill="#f5f8fa"/>']
ink='#122e40'; grey='#416070'; green='#00695f'; clay='#9b4114'
def label(x,y,msg,size=16,col=ink,bold=0):
    svg.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{size}" fill="{col}" font-weight="{700 if bold else 400}">{msg}</text>')
def line(x,y,b,z,color='#d1dee5',w=1):
    svg.append(f'<path d="M{x} {y}L{b} {z}" stroke="{color}" stroke-width="{w}"/>')
label(30,43,'How well can free fall predict a clock signal?',29,ink,1)
label(30,75,'Uncertainty in the response of α to Earth’s potential, per unit Φ/c². Smaller is better.',18,grey)
label(30,116,'Using published measurements',18,ink,1)
def X(a):return round(346+(log10(a)+10)*156,1)
for i in range(-10,-5):
    x=X(10**i)
    for y,z in [(153,246),(342,486)]:line(x,y,x,z)
    label(x-23,143,'10'+['⁻¹⁰','⁻⁹','⁻⁸','⁻⁷','⁻⁶'][10+i],16,grey)
def row(y,title,n,col):
    label(30,y+6,title,16)
    line(346,y,X(n),y,col,4)
    svg.append(f'<circle cx="{X(n)}" cy="{y}" r="6" fill="{col}"/>')
    label(X(n)+13,y+6,'%.2g'%n,16,col,1)
row(175,'Three pairs, equal mass factors',v0,green)
row(221,'Four pairs, isotope masses',v[0],clay)
label(30,276,'Measured masses remove an exact cancellation. The four-pair estimate relies on the noisy Rb pair.',16,grey)
label(30,318,'Design study with a fourth pair measured to 10⁻¹⁵',18,ink,1)
row(365,'Rb-85 and Rb-87',float(r[1][-1]),clay)
row(420,'Rb-85 and Ti-49',float(r[1][-3]),green)
label(30,473,'The second pair minimizes the largest propagated error in a 105-pair scan.',16,grey)
line(30,498,1010,498)
label(30,528,'Top uses independent statistical errors. Bottom allows arbitrary error correlations and three nuclear models.',15,grey)
label(30,553,'Each design assumes its specified charges are correct. The comparison excludes apparatus and theory bias.',15,grey)
Path('isotopes.svg').write_text('\n'.join(svg+['</svg>','']))
