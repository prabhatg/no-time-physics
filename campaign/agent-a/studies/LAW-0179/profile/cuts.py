"""Extra gates see only old measurements and old reader decisions."""
import json,sys
for line in sys.stdin:
    (n,chains,hist),(_,a,b,c)=json.loads(line)
    h=[v for k,v in hist.items() if int(k)>0]
    d=c and 3*max(h)<=sum(h)
    print(json.dumps([[a,b,c,d,d and 10*len(h)>=n],max(h)/sum(h) if h else 1,len(h)]))
