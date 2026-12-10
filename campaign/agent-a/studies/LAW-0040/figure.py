"""Render the supported cells from the issued probabilities."""
from fractions import Fraction as Q
import csv
with open('raw.csv') as f: data=list(csv.DictReader(f))
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="415" viewBox="0 0 1080 415"><rect width="1080" height="415" fill="#f6f8fa"/><g font-family="DejaVu Sans,sans-serif" fill="#15364c">']
def label(x,y,t,size=16,weight=400,anchor='middle'):
    s.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}">{t}</text>')
label(35,42,'Which clock pairs can reach the recorded sample?',26,700,'start')
label(35,73,'A runs down the rows. B runs across the columns. Each square is one possible pair of local readings.',17,400,'start')
for l,(d,name) in enumerate([('ideal','Both arrive'),('ideal','Singlet recorded'),('swap','After one exchange')]):
    left=60+350*l
    label(left+138,121,name,19,700)
    for k in range(1,9):
        label(left+(k-1)*35+15,156,f'{k/2:g}',14)
    for n in range(1,5):
        label(left-18,187+(n-1)*38,n,15)
        for k in range(1,9):
            row=next(x for x in data if x['design']==d and x['n']==str(n) and x['k']==str(k))
            on=Q(row['hit' if l else 'arrived'])
            color=('#00786c' if 2*n==k else '#c85227') if on else '#dce5eb'
            s.append(f'<rect x="{left+(k-1)*35}" y="{167+(n-1)*38}" width="31" height="33" rx="3" fill="{color}"/>')
    label(left+138,345,['32 pairs possible','4 pairs possible','7 pairs possible'][l],16,700)
for i,(name,c) in enumerate([('Equal readings','#00786c'),('Unequal readings','#c85227'),('No events','#dce5eb')]):
    x=195+258*i
    s.append(f'<rect x="{x}" y="373" width="16" height="16" fill="{c}"/>')
    label(x+24,387,name,15,400,'start')
open('support.svg','w').write(''.join(s)+'</g></svg>\n')
