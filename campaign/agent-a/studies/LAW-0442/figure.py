"""Diverging log Bayes factors from the recorded search runs."""
from pathlib import Path
import math
s=['<svg xmlns="http://www.w3.org/2000/svg" width="990" height="410" viewBox="0 0 990 410"><rect width="990" height="410" fill="#f5f8fa"/><g font-family="DejaVu Sans,sans-serif">']
navy='#18384b';blue='#23598e';green='#007361'
def text(x,y,t,size=16,color=navy,b=400,anchor='start'):
    s.append(f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{anchor}" font-size="{size}" font-weight="{b}">{t}</text>')
def line(x,y,x2,y2,c,w=1):
    s.append(f'<path d="M{x} {y} L{x2} {y2}" stroke="{c}" stroke-width="{w}"/>')
def read(file):
    return [float(row.split('delta')[1].split()[2]) for row in Path(file+'.log').read_text().splitlines() if row.startswith('case ') and len(row.split('delta')[1].split())>3]
text(32,42,'Three mergers give a mixed result',27,navy,700)
text(32,73,'Relative evidence for standard propagation and the fixed loss-plus-phase prediction',18)
text(480,118,'Favors standard propagation',16,blue,700,'end')
text(608,118,'Favors paired memory',16,green,700)
for x in [1,3,10,100]:
    for sign in ([-1,1] if x>1 else [1]):
        j=545+sign*170*math.log10(x)
        line(j,139,j,310,'#a2b5c2' if x!=1 else navy,2 if x==1 else 1)
        text(j,334,'Equal' if x==1 else f'{x} to 1',14,navy,400,'middle')
vals=[read('event')[0]]+read('extra')[:2]
for i,(name,v) in enumerate(zip(['GW150914','GW170814','GW170817'],vals)):
    y=165+58*i
    text(32,y+6,name,18,navy,700)
    j=545+170*v/math.log(10)
    c=blue if v<0 else green
    line(545,y,j,y,c,22)
    text(j+(10 if v>0 else -10),y+6,f'{math.exp(abs(v)):.2f} to 1',16,c,700,'start' if v>0 else 'end')
text(32,378,'Logarithmic scale. No event reached 100 to 1. Results depend on waveform, distance and detector assumptions.',15)
Path('evidence.svg').write_text(''.join(s)+'</g></svg>\n')
