"""Generate the comparison chart directly from the force audit's logged bounds."""
import re
from fractions import Fraction as Q
from pathlib import Path
rows=[]
for line in Path('force/audit.log').read_text().splitlines():
 if line.startswith('Be test'):
  m=re.match(r'Be test (\S+) \[(-?\d+),(-?\d+)\]e-(\d+) \[(-?\d+),(-?\d+)\]e-(\d+)',line)
  lim,x,y,d,l,h,b=m.groups()
  rows.append((Q(lim)*10**13,Q(int(l),10**(int(b)-13)),Q(int(h),10**(int(b)-13))))
assert len(rows)==2
def val(x):return 200+round(x*104)
out=['<svg xmlns="http://www.w3.org/2000/svg" width="930" height="330" viewBox="0 0 930 330" role="img" aria-label="Both Earth torsion tests exclude the high r band in the fixed mass model."><rect width="100%" height="100%" fill="#FAF9F5"/><g font-family="sans-serif" fill="#172D44" font-size="16">']
def label(x,y,t,size=16):out.append(f'<text x="{x}" y="{y}" font-size="{size}">{t}</text>')
label(32,42,'Can the second Ti–Pt band survive the torsion tests?',25)
label(32,73,'CONDITIONAL    Earth source    ·    fixed masses    ·    electromagnetic response 1.6 × 10⁻⁵',16)
for j in range(7):
 x=val(j)
 out.append(f'<path d="M{x} 105v141" stroke="#D5D8D5"/>')
 label(x-4,269,j)
for k,(c,l,h) in enumerate(rows):
 y=133+83*k
 label(37,y+6,['Be–Ti','Be–Al'][k],20)
 for low,high,clr in [(0,c,'#227973'),(l,h,'#B64E2F')]:
  out.append(f'<rect x="{val(low)}" y="{y-12}" width="{val(high)-val(low)}" height="24" rx="4" fill="{clr}"/>')
 label(val(c)-11,y-18,f"{int(c)}.{int(10*c)%10}",14)
label(30,308,'|η| in 10⁻¹³')
for x,clr,lab in [(200,'#227973','Conservative data window'),(516,'#B64E2F','High-band prediction')]:
 out.append(f'<rect x="{x}" y="295" width="15" height="15" fill="{clr}"/>')
 label(x+23,308,lab)
Path('force.svg').write_text('\n'.join(out+['</g></svg>'])+'\n')
