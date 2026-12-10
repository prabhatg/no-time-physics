"""Two scales for two independent comparisons. Generated from exact records."""
import csv
from fractions import Fraction
from pathlib import Path
from html import escape

d={r['case']:r for r in csv.DictReader(open('results.csv')) if r['offset']=='0'}
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 494" width="960" height="494">',
     '<title>Equal displayed records can hide different spans. Equal survival can hide different signed coherence.</title>',
     '<rect width="960" height="494" fill="#f5f7f7"/>',
     '<g font-family="DejaVu Sans,sans-serif" fill="#173349">']
def label(x,y,s,size=17,bold=400,anchor='start'):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{bold}" text-anchor="{anchor}">{escape(str(s))}</text>')
def rect(x,y,w,h,c):
    svg.append(f'<rect x="{x:.2f}" y="{y}" width="{w:.2f}" height="{h}" fill="{c}" rx="3"/>')
def row(y,title,case,metric,zero,scale,col):
    val=float(Fraction(d[case][metric]))
    length=scale*val
    label(36,y,title)
    rect(min(zero,zero+length),y-16,abs(length),19,col)
    number=f'{val:.3f}' if metric=='span' else f'{val:+.6f}'
    label(923,y,number,17,600,'end')
navy,blue,orange='#244765','#00847a','#bb4b29'
label(35,43,'The same 48 receipts, two different spans',24,700)
label(35,72,'Position measured on the independent rail, in marks',16)
row(115,'Larger quartet','large','span',228,.65,navy)
row(154,'Delayed imitation','mimic','span',228,.65,orange)
rect(228,175,585,1,navy)
for a in [0,300,600,900]:label(228+a*.65,196,a,14,400,'middle')
label(35,248,'The same survival, three different interference readings',23,700)
label(35,278,'Signed coherence relative to a phase reference. Survival is 0.493886 in all three cases.',16)
for y,name,key,c in [(324,'Passive mixing','prompt',blue),(364,'Phase reversal','phase',orange),(404,'Added record','tag',navy)]:
    row(y,name,key,'visibility',520,510,c)
rect(519,296,2,135,navy)
rect(214,431,612,1,navy)
for a in [-.6,-.3,0,.3,.6]:label(520+a*510,455,a,14,400,'middle')
svg.append('</g></svg>')
Path('records.svg').write_text('\n'.join(svg)+'\n')
