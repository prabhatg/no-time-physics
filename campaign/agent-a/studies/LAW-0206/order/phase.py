from counter import *
def measurement(q,g,path):
    b=q['b'];r=q['r']
    B=128*b
    rng=np.random.default_rng([206,b,r,g,path,1])
    visibility=A(98)/100
    tau=A(24)/25/(A(2).sqrt() if path else 1)
    phase=g*tau/100
    assert 0<phase<A.pi()/2
    reads=[]
    for sign in [1,-1]:
        mu=B*(1+sign*visibility*phase.sin())
        p=1-(-mu/(2*B)).exp()
        reads.append(min(3*B//4,rng.binomial(B,float(p))))
    def score(cal):
        a,z=[invert(w,B,cal) for w in reads]
        if not a or not z:return -1
        x=(a-z)/(visibility*(a+z))
        if abs(x)>1:return -1
        err=abs(x.asin()/phase-1)
        assert err>A('.1') or err<A('.1')
        return int(err<A('.1'))
    return [b,r,g,path,B,*reads,score(0),score(1)]
out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow('b r gapTimes100 moving B plus minus raw inverse'.split())
for q in source('ladder.csv'):
    for g in [50,1]:
        for path in [0,1]:out.writerow(measurement(q,g,path))
