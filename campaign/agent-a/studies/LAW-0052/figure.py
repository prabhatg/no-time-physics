"""Build the comparison figure from the central registered cases."""
import csv
from pathlib import Path
from html import escape
with open('cases.csv') as f, open('results.csv') as g:
    rows = [(c,r) for c,r in zip(csv.DictReader(f),csv.DictReader(g),strict=True)
            if c['d']=='24' and c['ta']==c['ea']==c['lost']=='0' and c['linked']=='100']
assert len(rows)==4 and all(c['id']==r['id'] for c,r in rows)
ink, grey, teal, red = '#123146','#516979','#086960','#a23e20'
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="554" viewBox="0 0 1120 554">',
       '<title>Three identical readings can conceal a half turn on every register.</title>',
       '<desc>Follower and masked reference show the same D, R and L. All three unwrapped registers differ by 1,200 marks. The masked reserve holds 3,600 fewer units.</desc>',
       '<rect width="1120" height="554" fill="#fcfdfd"/>',
       '<g font-family="DejaVu Sans, sans-serif">']


def label(x,y,s,size=19,col=ink,bold=False,align='start'):
    svg.append(f'<text x="{x}" y="{y}" fill="{col}" font-weight="{700 if bold else 400}" font-size="{size}" text-anchor="{align}">{escape(str(s))}</text>')


def bar(x,y,w,h,col):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{col}"/>')


label(32,37,'T614    /    +1% DETUNING    /    100 LINKED PAIRS',15,teal,True)
label(32,83,'The same three readings can hide half a turn',35,ink,True)
label(32,121,'The first and last rows agree on both clock differences and excess heat. Their reserves differ.',19,grey)
label(32,174,'Coupling',17,grey,True)
label(365,174,'D',17,grey,True,'end')
label(485,174,'R',17,grey,True,'end')
label(602,174,'Heat L',17,grey,True,'end')
label(674,174,'Remaining load energy',17,grey,True)
bar(31,189,1054,2,'#cbd6dc')
for i, ((case,row),name) in enumerate(zip(rows,['B alone','A and B share','Reference follows','Reference + load'])):
    y = 227 + 59*i
    if i in (0,3):
        bar(22,y-31,1076,51,'#e5f3f1')
    label(33,y,name,19,ink,i in (0,3))
    for x,field in [(365,'D'),(485,'R'),(602,'L')]:
        label(x,y,f'{int(row[field]):,}'.replace('-','−'),20,ink,True,'end')
    val = int(row['reserve'])
    bar(675,y-17,280,19,'#d9e4e7')
    bar(675,y-17,val*280/10000,19,red if i==3 else teal)
    label(1066,y,f'{val:,}',20,red if i==3 else ink,True,'end')
bar(31,443,1054,2,'#cbd6dc')
label(32,480,'D measures how far B moved toward A, compared with free drives. R compares A with the reference.',18,grey)
label(32,515,'Both use 2,400 marks per turn. Heat and reserve are in model energy units.',18,grey)
svg += ['</g>','</svg>']
Path('comparison.svg').write_text('\n'.join(svg)+'\n')
