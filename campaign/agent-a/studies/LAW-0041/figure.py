"""Exact end-to-end stage histograms and contrasting hit expectations."""
import csv
from fractions import Fraction as Q
with open('stage.csv') as f:
    h={(x['arm'],int(x['mark'])):Q(x['mass']) for x in csv.DictReader(f) if x['reader']=='fine' and x['offset']=='0' and x['n']=='1'}
with open('results.csv') as f:
    y={(x['arm'],int(x['n'])):Q(x['hit'])*18432 for x in csv.DictReader(f)}
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1050" height="430" viewBox="0 0 1050 430"><rect width="1050" height="430" fill="#f6f8fa"/><g font-family="DejaVu Sans,sans-serif" fill="#15364c">']
def lab(x,y,t,size=16,weight=400,anchor='middle'):
    s.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}">{t}</text>')
lab(34,45,'Same average span, different clock records',26,700,'start')
lab(34,78,'Only the distribution of lengths separates the two assemblies. A slipping clutch leaves that distribution intact.',16,400,'start')
lab(252,130,'Span distribution at zero offset',18,700)
lab(763,130,'Expected hits per 18,432 launches',18,700)
for i,mark in enumerate(range(40,53,3)):
    x=72+i*90
    value=h.get(('even',mark),0)+h.get(('odd',mark),0)
    bar=float(value)*218
    color=['#08689a','#ac4e15'][i%2]
    s.append(f'<rect x="{x-25}" y="{331-bar}" width="50" height="{bar}" fill="{color}" rx="3"/>')
    lab(x,321-bar,f'{100*float(value):g}%',15,700)
    lab(x,357,mark)
lab(252,395,'End-to-end distance in stage marks',15)
for j,(arm,t) in enumerate([('even','Even'),('odd','Odd'),('even_slip','Even, slip'),('odd_slip','Odd, slip')]):
    u=219+43*j
    s.append(f'<rect x="554" y="{u-14}" width="14" height="14" fill="{["#08689a","#ac4e15"][j%2]}"/>')
    lab(582,u,t,17,400,'start')
    for n in (1,2):lab(660+135*n,u,y[arm,n],19,700)
for i,t in enumerate(['A=1, B=2','A=2, B=2']):lab(795+135*i,173,t,16,700)
lab(763,395,'B always reads 2. A and B count local reactions.',15)
open('stage.svg','w').write(''.join(s)+'</g></svg>\n')
