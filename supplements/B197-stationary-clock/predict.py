import csv
import math
from pathlib import Path

root=Path(__file__).resolve().parent
with (root/'cases.csv').open() as src,(root/'forecasts.csv').open('w') as dst:
    out=csv.writer(dst)
    out.writerow(['case','negative_probability','rival_negative','nullity','rival_nullity_at_least','span','rival_span'])
    for row in csv.DictReader(src):
        a,b=[4*math.sin(math.pi*float(row[k])/2)**2 for k in ('a_over_pi','b_over_pi')]
        s=float(row['s'])
        bright_overlap_squared=1/(1+s*s)
        discriminant=math.sqrt((a-b)**2+4*a*b*bright_overlap_squared)
        leak=(a+b-discriminant)/16
        dim=2 if a+b==0 else int(a*b==0 or s==0)
        k,f=float(row['stiffness']),float(row['load'])
        out.writerow([row['case'],format(leak,'.16g'),0,dim,1,format(2+(f+.4*leak)/k,'.16g'),format(2+f/k,'.16g')])
