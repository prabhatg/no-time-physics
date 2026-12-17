import numpy as np,csv,sys
from flint import arb as A,ctx
ctx.prec=160
def read(name):return [{k:v if k=='mode' else int(v) for k,v in r.items()} for r in csv.DictReader(open(name))]
def margin(a,b):
    err=abs(a/b-1)
    assert err>A('.1') or err<A('.1')
    return int(err<A('.1'))
def one(q):
    args=[q['key'],q['mass'],q['window']]
    down=int(np.random.default_rng([209]+args).integers(32)==0)
    rng=np.random.default_rng([210]+args)
    def thin(n,k):return int(rng.binomial(n,0 if down else .875**k))
    s,y,w,z=[thin(n,4) for n in [q['s'],q['S']-q['s'],q['w'],q['M']-q['w']]]
    S=s+y;M=w+z
    k=thin(q['k'],5);R=k+thin(q['R']-q['k'],5)
    t=arm=single=-1
    if min(s,y,w,z)>0:
        t=margin((A(z)/M).log()/(A(y)/S).log(),1/A(2).sqrt())
    n=int(rng.binomial(k,.5))
    L=A('.24');b=A('.35')
    u=int(rng.binomial(n,float((1+(5*L+b).cos())/2)))
    v=int(rng.binomial(k-n,float((1+(5*L-b).cos())/2)))
    if n:
        a=(2*A(u)/n-1).acos()
        single=margin(a/5,L)
        if n<k:
            g=(2*A(v)/(k-n)-1).acos()
            arm=margin((a+g)/10,L)
    N=q['S']+q['M']+q['R']
    return [q[k] for k in 'key mode b r mass window'.split()]+[down,S,M,R,s,w,n,k-n,u,v,t,arm,single,min(t,arm),N,4*N+q['R'],2*N+2*q['R'],q['high']]
if __name__=='__main__':
    c=csv.writer(sys.stdout,lineterminator='\n')
    c.writerow('key mode b r mass window down S M R s w positive negative plusA plusB time arm naive joint N slots bits energyTicks'.split())
    for q in read('panel.csv'):c.writerow(one(q))
