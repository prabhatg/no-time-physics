from certify import *
from math import factorial
def phase(c):
    # y=t². Bound normalized series on [0,.617].
    b=R(617,1000)
    assert (A.pi()/4)**2<arb(b)
    m=32
    est=sum(sum(v*k**(2*j) for k,v in enumerate(c,1))*(-1)**(j+1)*u**(j-1)/factorial(2*j) for j in range(1,m+1))
    tail=sum(abs(v)*k**(2*m+2) for k,v in enumerate(c,1))*b**m/factorial(2*m+2)
    assert tail<R(1,10**12)
    p=S.expand(est.subs(u,b*(u+1)/2))
    return positive(p-R(99,100)**2-tail),positive(R(101,100)**2-p-tail)
def fitted(kind):
    return coeff(open(kind+'.log').readlines()[7])
def box(c):
    return [arb(x).union(arb(y)) for x,y in zip(move(c,R(-1,10**12)),move(c,R(1,10**12)))]
def lr(d,b):
    a=A.pi()/8
    n=len(d)
    Q=sum(abs(v)*(1+(A(i)/n).exp()) for i,v in enumerate(d,1))
    return a*n*(1+(3*Q+12*b)/(a*a)).sqrt()
if __name__=='__main__':
    for kind in ['points','phase']:
        c=fitted(kind)
        signs=[]
        for q in [R(-1,10**12),R(1,10**12)]:
            z=move(c,q)
            print(kind,'leaves',*charged(z,R(99,100),False))
            if kind=='phase':
                print('phase leaves',*phase(z))
            K,H,*_=soft(list(map(arb,z)))
            assert K>0 and (K>H or K<H)
            signs.append(K>H)
        assert signs[0]!=signs[1]
        print('bracket K>H',*signs)
        d=box(c)
        K,H,U,jets,a=soft(d)
        print('phases',*(tick(jets[p][0].sqrt()*4/p) for p in [1,4,6,8,12]),'edge energy',tick((1+jets[-1][0]).sqrt()))
        K,H,*_=soft(d,32)
        print('W32 soft',tick((H/K).sqrt()))
        if kind=='phase':assert lr(d,0)<62
        print('LR',int(float(lr(d,0))*1000))
    K,H,U,jets,a=soft([A(2)])
    b=(K-H)/(U*a*a)
    print('elementary LR',int(float(lr([A(2)],b))*1000))
    assert lr([A(2)],b)<5
