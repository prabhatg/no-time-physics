from pathlib import Path
from decimal import Decimal
import sys
for k in ('base','fine','other','box','larger'):
    rows=[]
    for tag in [k]+(['late'] if k=='fine' else []):
        for s in (Path(sys.argv[1])/(tag+'.num')).read_text().splitlines()[1:]:
            rows.append(list(map(Decimal,s.split())))
    print(k,*[max(r[i] for r in rows) for i in range(2,6)])
