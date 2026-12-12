import json,settings as cfg
from fractions import Fraction as Q
from functools import cache
def fringe(p):
    a,b,c,d=map(Q,p)
    return a-c,d-b
def mul(z,t):return [str(x*t) for x in z]
def predict(inputs):
    u,d=inputs
    a,b=fringe(u[''])
    e=fringe(d[''])
    t={'':Q(1)}
    for w,p in u.items():
        x,y=fringe(p)
        assert a*y==b*x and a*a+b*b==1
        t[w]=a*x+b*y
    @cache
    def tr(w):
        if w in t:return t[w]
        for i,c in enumerate(w):
            l,r=w[:i],w[i+1:]
            if c.islower():return 2*t[c.upper()]*tr(l+r)-tr(l+c.upper()+r)
        for i,(x,y) in enumerate(zip(w,w[1:])):
            l,r=w[:i],w[i+2:]
            if x==y:return 2*t[x]*tr(l+x+r)-tr(l+r)
            if x>y:
                return (2*t[x]*tr(l+y+r)+2*t[y]*tr(l+x+r)
                       +(2*t[y+x]-4*t[x]*t[y])*tr(l+r)-tr(l+y+x+r))
        raise ValueError(w)
    rows={}
    for w in sum(cfg.steps,[])+cfg.held:
        v=''.join(c*2 for c in w)
        rows[w]=[mul((a,b),tr(w)),mul(e,tr(v)),mul(e,tr(w)**2),mul(e,tr(v.swapcase()))]
    checks=[max(sum((Q(x)-y)**2 for x,y in zip(rows[w][1],fringe(d[w]))) for w in group) for group in cfg.steps]
    return rows,list(map(str,checks))
if __name__=='__main__':
    print(json.dumps(list(map(predict,json.load(open('ports.json'))))))
