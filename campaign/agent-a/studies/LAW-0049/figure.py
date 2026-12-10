"""Read the scored table directly and draw the registered contrasts."""
from pathlib import Path
import csv
from html import escape
d={r['case']:r for r in csv.DictReader(open('results.csv'))}
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="556" viewBox="0 0 1000 556">',
   '<title>Identical survival can hide opposite interference readings</title>',
   '<rect width="1000" height="556" fill="#f6f8f9"/>','<g font-family="DejaVu Sans,sans-serif" fill="#17344b">']
def text(x,y,m,size=16,w=400,anchor='start'):
    s.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}">{escape(str(m))}</text>')
def rect(x,y,w,h,color):
    s.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="1.5" fill="{color}"/>')
text(34,44,'One device reverses the fringe. Two hide it.',27,700)
text(34,78,'Each row uses a fresh preparation. The sign is measured against a finite reference.',17)
text(34,125,'Internal wiring',16,700)
text(492,125,'Signed contrast',16,700,'middle')
text(805,125,'Survival',16,700,'middle')
text(918,125,'Bound',16,700,'middle')
rect(34,140,932,1,'#c3cdd4')
for i,(name,k) in enumerate([('Passive coupler','bypass'),('One crossing','one'),('Two crossings','two'),('Three crossings','three'),('Middle left straight','middle'),('Path recorded','record'),('Two complete devices','twice'),('Two passive couplers','bypass2')]):
    y=177+43*i
    v=float(d[k]['corr'])
    b=700 if k in ('three','twice') else 400
    text(34,y,name,16,b)
    rect(492+min(0,v*305),y-14,abs(v*305),18,'#11766b' if v>0 else '#b24626')
    text(492+305*v+(10 if v>0 else -10),y,f'{v:+.2f}',15,600,'start' if v>0 else 'end')
    text(805,y,format(float(d[k]['survival']),'.2f'),16,b,'middle')
    text(918,y,format(float(d[k]['bound']),'.4f').rstrip('0').rstrip('.'),16,b,'middle')
rect(491.5,146,1,347,'#617385')
rect(34,414,932,1,'#c3cdd4')
text(34,532,'Survival uses a separate single excitation. Bound probability is per interference trial.',15)
s.append('</g></svg>')
Path('junction.svg').write_text('\n'.join(s)+'\n')
