"""Neutral estimator receives only final survivor count and preparation denominator."""
import sys,math,json
def estimate(k,N):
    ll=[0 if k==N else -math.inf]
    for n in range(1,9):
        p=16.**(-n)
        ll.append(k*math.log(p)+(N-k)*math.log1p(-p))
    return max(range(9),key=ll.__getitem__)
for line in sys.stdin:
    print(estimate(*json.loads(line)))
