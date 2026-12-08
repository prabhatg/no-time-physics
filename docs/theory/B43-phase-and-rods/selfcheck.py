"""Independent positive, negative and indistinguishable explicit circular ensembles."""
import cmath
from phase import bounds
from formal import check
def main():
    roots=[cmath.exp(2j*cmath.pi*j/5) for j in range(5)]
    def stats(pairs):
        return [sum(f(a,b) for a,b in pairs)/len(pairs) for f in (
            lambda a,b:a,lambda a,b:b,lambda a,b:a.conjugate()*b,lambda a,b:(a.conjugate()**2)*b)]
    common=stats([(x,x*x) for x in roots]);ind=stats([(x,y) for x in roots for y in roots])
    assert max(abs(x-y) for x,y in zip(common[:3],ind[:3]))<1e-12
    assert abs(common[3]-1)<1e-12 and abs(ind[3])<1e-12
    assert sum(abs(a*a-b)<1e-12 for a in roots for b in roots)==5
    ensembles=([(.35,.19),(.65,2.81)],[(1.,1.1)],[(.25,4.1),(.25,.72),(.5,2.)])
    for case in ensembles:
        a,b=(sum(w*cmath.exp(1j*k*t) for w,t in case) for k in (1,2))
        lo,hi,_,_=bounds(a,b,a)
        assert hi<1e-10
    assert bounds(1,-1,1)[0]>.01
    assert bounds(0,0,.5)[0]>=.25
    print('Three ensembles, two rejecting controls, two indistinguishable five-phase preparations verified.')
    print('Algebra checker:',check())
if __name__=="__main__":main()
