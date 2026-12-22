"""Plot central 95% prior predictive intervals from the checked run."""
from pathlib import Path
from math import log10
data={}
for row in Path("decay.log").read_text().splitlines():
    if "accepted" in row: key=" ".join(row.split()[:2])
    if row.startswith("16384 tau"): data[key]=list(map(float,row.split()[2:5]))
assert len(data)==4
ink="#153751"
ok="#006b62"
fail="#ac491f"
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="408" viewBox="0 0 960 408" role="img" aria-label="Proton partial lifetime predictions on a logarithmic scale">','<rect width="960" height="408" fill="#f8faf9"/>']
def txt(x,y,s,col=ink,size=15,bold=False,anchor="start"):
    svg.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{col}" font-family="DejaVu Sans" font-size="{size}" font-weight="{700 if bold else 400}">{s}</text>')
def line(x,y,a,b,c,w):
    svg.append(f'<line x1="{x}" x2="{a}" y1="{y}" y2="{b}" stroke="{c}" stroke-width="{w}"/>')
def X(v):return round(217+48*(v-27),2)
txt(26,39,"Proton decay to a positron and a neutral pion",ink,25,True)
txt(26,69,"Gauge exchange only   /   dot = median   /   bar = central 95%   /   each tick spans a factor of 100")
for i in range(28,42,2):
    line(X(i),118,X(i),316,"#d5e1e6",1)
    txt(X(i),342,str(i),anchor='middle')
p=X(log10(2.4e34))
line(p,112,p,318,ink,2)
txt(p,102,'Super-K lower limit',ink,14,True,'middle')
for i,(key,values) in enumerate(data.items()):
    c=ok if '3221' in key else fail
    y=142+47*i
    a,b,d=[X(log10(v)) for v in values]
    txt(27,y+5,key.replace('common','shared ratio').replace('free','free ratios'),c,16,True)
    line(a,y,d,y,c,6)
    svg.append(f'<circle cx="{b}" cy="{y}" r="8" stroke="white" stroke-width="2" fill="{c}"/>')
    txt(934,y+5,f'{values[1]:.2e}',c,14,False,'end')
txt(553,380,"log₁₀ (partial lifetime in years)",ink,16,True,"middle")
txt(27,380,"LAW-0408",ink,14,True)
Path("results.svg").write_text("\n".join(svg+["</svg>",""]))
