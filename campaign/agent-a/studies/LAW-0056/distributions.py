"""Small public table of conditional reading summaries and unconditional tail weights."""
from collections import defaultdict
import csv
rows=defaultdict(list)
for r in csv.DictReader(open('raw.csv')):
    if r['variable']=='reading':
        rows[r['route'],r['clock']].append(tuple(int(r[k]) for k in ['hit','value','integer_mass']))
with open('distributions.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('route clock leg_status probability mean min q10 median q90 max'.split())
    for (route,kind),vals in rows.items():
        total=sum(n for _,_,n in vals)
        for flag in (0,1):
            pairs=sorted((x,n) for h,x,n in vals if h==flag)
            mass=sum(n for x,n in pairs)
            def q(t):
                acc=0
                for x,n in pairs:
                    acc+=n
                    if acc*10>=mass*t: return x
            w.writerow([route,kind,['exhausted','delivered'][flag],format(mass/total,'.12g'),format(sum(n*x for x,n in pairs)/mass,'.12g'),q(0),q(1),q(5),q(9),q(10)])
