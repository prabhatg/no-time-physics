"""Order counts only. No contact matrices, event count or trial key."""
from math import gamma
import json,sys

def pair(d):
    return gamma(1+d)*gamma(d/2)/(2*gamma(1.5*d))

def infer(item):
    hits,draws,chains,triples=item
    p=hits/draws
    d=min(range(2,7),key=lambda j:abs(p-pair(j)))
    if abs(p/pair(d)-1)>.25:
        return [None,None]
    return [d,d!=4 or chains/triples<.006]

for line in sys.stdin:
    print(json.dumps(infer(json.loads(line))))
