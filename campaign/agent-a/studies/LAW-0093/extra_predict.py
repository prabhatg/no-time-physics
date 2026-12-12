import predict as p, json, cmath, math
from fractions import Fraction as Q
pairs=((Q(1,10),Q(1,10),Q(4,5)),(Q(17,40),Q(19,40),Q(1,10)))
poles=(Q(1,5),Q(1,2),Q(4,5))
def sigma(x,weights):
    return Q(1,4)/x+sum(w*x/(x*x-a*a) for a,w in zip(poles,weights))
def response(x,weights):
    z=cmath.exp(1j*math.acos(-x/2))
    if x==0 or abs(x) in [float(a) for a in poles]:
        return z**-2
    s=float(sigma(Q(str(x)),weights))
    return (1+s/z)/(1+s*z)
def run(weights,width):
    old=p.guide
    p.infer=lambda u,e:u
    p.guide=lambda x,u,d: response(x,weights) if u==2 else old(x,u,d)
    try:
        return p.predict((2,width,'closed',0,1,0))
    finally:
        p.guide=old
if __name__=='__main__':
    print(json.dumps([[j,w,run(q,w).round(13).tolist()] for j,q in enumerate(pairs) for w in (0,.1,.3,.6,1)]))
