"""No live dependencies beyond the likelihood inputs. Two panels, distinct tests."""
from match import sd,score,A
from math import log10
out=['<svg xmlns="http://www.w3.org/2000/svg" width="920" height="525" viewBox="0 0 920 525" role="img" aria-label="Scalar index and sensitivity of the direct matching check">','<rect width="920" height="525" fill="#f5f6f4"/>']
ink='#142e45'
red='#ae421f'
green='#006960'
def text(x,y,s,size=15,col=ink,bold=0,anchor='start'):
    out.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans" font-size="{size}" fill="{col}" font-weight="{700 if bold else 400}" text-anchor="{anchor}">{s}</text>')
def line(x,y,t,u,c=ink,w=1):
    out.append(f'<line x1="{x}" y1="{y}" x2="{t}" y2="{u}" stroke="{c}" stroke-width="{w}"/>')
text(30,42,'Two different tests of a unified force',26,ink,1)
text(30,74,'A    Which scalar sectors fit under the one-loop limit?',18,ink,1)
def scale(v): return round(296+210*log10(v/10),2)
for i,(name,s) in enumerate([('External symmetry + 10',13),('Extra reflection + 10',79),('Shifted charge, lower bound',232),('Original center, minimum',3704)]):
    y=110+32*i
    c=green if s<152 else red
    text(30,y+5,name)
    line(296,y,scale(s),y,c,11)
    text(scale(s)+9,y+5,str(s),15,c,1)
x=scale(152)
line(x,86,x,222)
text(x+8,102,'152',14,ink,1)
text(296,246,'Real scalar index (log scale). Last two rows omit a light Higgs.',14)
line(30,265,890,265,'#a0afb8')
text(30,296,'B    Does an extra matching correction help?',18,ink,1)
text(30,326,'Theory SD',15,ink,1)
text(203,326,'Odds for one correction relative to direct matching',15,ink,1)
for i,h in enumerate([0.5,1,2,5]):
    y=351+31*i
    gain=float(score((sd**2+A(h)**2).sqrt(),5))
    text(30,y+5,f'{h:.1f}')
    line(205,y,round(205+gain*21,2),y,red,10)
    text(round(205+max(gain,0)*21+11,2),y+5,(f'10^{gain:.1f}' if gain>3 else f'{10**gain:.2f}')+' to 1')
text(30,495,'Gaussian widths in inverse coupling units. Correction prior SD 5. Both symmetries give the same score.',14)
open('results.svg','w').write('\n'.join(out+['</svg>','']))
