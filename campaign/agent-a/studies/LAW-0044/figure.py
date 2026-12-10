"""Rebuild the conditional probability chart using only the standard library."""
import csv
from fractions import Fraction as F
from html import escape
from pathlib import Path

with open('inference.csv') as stream:
    cohorts={r['world']:r for r in csv.DictReader(stream)}
with open('graded_transfer.csv') as stream:
    rates={r['law']:r for r in csv.DictReader(stream)}

ink,muted='#132e47','#415f75'
blue,red,gray='#007669','#b83f21','#dbe5ea'
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="580" viewBox="0 0 1000 580">',
     '<title>Equal label frequencies can conceal different error rates</title>',
     '<desc>The reference distinguishes two populations only when its calibration responds to damage.</desc>']
def rect(x,y,w,h,c):
    svg.append(f'<rect x="{x}" y="{y}" width="{float(w):.4f}" height="{h}" fill="{c}"/>')
def label(x,y,s,k=17,color=ink,bold=False,anchor='start'):
    svg.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" fill="{color}" font-size="{k}" font-weight="{700 if bold else 400}" text-anchor="{anchor}">{escape(s)}</text>')
def bar(x,y,w,v,c):
    rect(x,y,w,18,gray)
    rect(x,y,w*F(v),18,c)
    label(x+w+12,y+15,v,17,c,True)
rect(0,0,1000,580,'#f7fafb')
label(35,46,'Identical reports can conceal very different risks',29,ink,True)
r=cohorts['clear']
assert all([row[f]==r[f] for f in ['I_seen','S_seen','D_seen','abstain']] == [True]*4
           for row in list(cohorts.values())[:4])
label(35,80,f"The first four populations each report I, S and D with probability {r['I_seen']} apiece and abstain on {r['abstain']}.",17,muted)
label(35,126,'Population',17,ink,True)
label(222,126,'Reference singlets per admission',17,ink,True)
label(620,126,'Wrong labels per reported call',17,ink,True)
for i,(example,name) in enumerate([('clear','Clear'),('masked','Masked'),('flat_clear','Clear'),('flat_masked','Masked')]):
    row=cohorts[example]
    y=176+i*42+(42 if i>=2 else 0)
    if not i%2:
        rect(35,y-35,930,26,'#e9eff3')
        label(44,y-16,('Responsive' if not i else 'Flat')+' control    ·    C = '+row['control'],15,muted,True)
    label(45,y+15,name)
    bar(222,y,260,row['W_pool'],blue)
    bar(620,y,260,row['wrong_among_calls'],red)
label(35,388,'Each track spans 0 to 1. The error rate is known to the simulator. The reader sees only reports and singlet rates.',15,muted)
rect(35,410,930,1,'#b8c9d2')
label(35,448,'Probing first changes the errors on damaged records',22,ink,True)
label(35,477,'Wrong labels per admitted damaged specimen, before any loss of reports',16,muted)
for i,(case,name) in enumerate([('clean','Correct socket'),('damage_only','Spare socket')]):
    row=rates[case]
    label(35,516+36*i,name,17,ink,True)
    label(261,516+36*i,'Reader alone',17,muted)
    label(399,516+36*i,row['actual'],17,ink,True)
    label(509,516+36*i,'Probe first',17,muted)
    label(622,516+36*i,row['before'],17,red,True)
    label(739,516+36*i,'Probe last',17,muted)
    label(852,516+36*i,row['after'],17,ink,True)
Path('reference.svg').write_text('\n'.join(svg+['</svg>','']))
