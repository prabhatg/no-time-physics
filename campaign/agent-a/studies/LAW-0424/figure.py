from circuit import *
from switch import calibrated
from pathlib import Path
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="615" viewBox="0 0 960 615" font-family="DejaVu Sans, sans-serif"><rect width="960" height="615" fill="#f6f8fa"/>']
ink='#142e47'
def text(x,y,s,size=15,c=ink,align='start',bold=400):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{align}" font-weight="{bold}" fill="{c}">{s}</text>')
def stroke(x,y,u,v,col='#d8dfe7',w=1):
    svg.append(f'<path d="M{x} {y} L{u} {v}" stroke="{col}" stroke-width="{w}"/>')
blue='#1560a5'
red='#b74321'
text(38,40,'When a microwave switch reveals the wiring',25,bold=700)
text(38,69,'Synthetic network with measured 200 mm lines and modeled junctions',16)
text(38,104,'Separation in complex transmission magnitude  |S₂₁(crossed) − S₂₁(straight)|',16,bold=700)
p=line(200)
t=templates(p,True)
h=calibrated(p,1000/3)
for i in range(5):
    stroke(92,326-49*i,900,326-49*i)
    text(80,331-49*i,'%.2f'%(.05*i),14,align='end')
    text(92+202*i,348,'%.1f'%(.5+.5*i),14,align='middle')
for a,col in [(t,blue),(h,red)]:
    y=abs(a[1]-a[0])
    assert max(y)<.20
    points=' '.join(f'{92+i*4.04:.2f},{326-980*v:.2f}' for i,v in enumerate(y))
    svg.append(f'<polyline points="{points}" fill="none" stroke="{col}" stroke-width="2.5"/>')
text(495,369,'Frequency (GHz)',14,align='middle')
for x,col,label in [(86,blue,'Ideal sign switch'),(310,red,'333 ps extra line'),(555,ink,'Passive pair coincides at zero')]:
    stroke(x,394,x+34,394,col,3)
    text(x+43,399,label,15)
stroke(92,326,900,326,ink,2)
text(38,439,'Mean score for a crossed circuit  ·  positive calls crossed',17,bold=700)
for k,(label,tpl,obs) in enumerate([('Extra line, correct model',h,h),('Extra line, ideal sign model',t,h),('Ideal sign, junctions omitted',templates(p),t)]):
    x=projection(obs[1],tpl)
    y=467+35*k
    text(42,y+5,label)
    stroke(612,y,round(612+760*x,2),y,blue if x>0 else red,14)
    text(round(612+760*x,2)+(12 if x>0 else -12),y+5,'%.3f'%x,15,ink,'start' if x>0 else 'end')
stroke(612,450,612,555,ink,1.5)
text(612,570,'0',13,align='middle')
text(38,596,'Computed scores use the full band. Assumed noise SD along the score direction is 0.01.',14)
Path('response.svg').write_text('\n'.join(svg+['</svg>'])+'\n')
