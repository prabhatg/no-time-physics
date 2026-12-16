from itertools import combinations
from flint import arb as A
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from bright import delta,target,z0,groups,endpoints,a,us,calc
waves=list(map(A,('0','.25','1','4','16')))
def R(q):
    return z0/(1/(q+A('.25'))+1/(16*(q+1)))
def line(q):
    if q==0:return A(0)
    z=calc(us,lambda t,T,J:J/(t+q))
    for n,r,u in endpoints:
        b=(1-a/u).sqrt()
        h=(1+a/q).sqrt()
        z+=n*4*r*(b.atanh()-h*(b/h).atanh())
    return q*z*delta

def lower(v):
    return int((v*10**10).lower().floor().unique_fmpz())
def run():
    Y=list(map(line,waves))
    print('4Qleft,4Qmid,4Qright,old_mid,old_chord,compulsory_gap,epsilon_min,compulsory_fraction_max_at_1pct')
    scores=[]
    for i,j,k in combinations(range(5),3):
        x,y,z=[waves[h] for h in (i,j,k)]
        l=(z-y)/(z-x)
        old=R(y)
        chord=l*R(x)+(1-l)*R(z)
        gap=Y[j]-l*Y[i]-(1-l)*Y[k]
        assert gap>0 and old>chord
        need=gap+chord-old
        d=old+chord
        eps=2*need/(d+(d*d+4*gap*need).sqrt()) if need>0 else A(0)
        frac=(100*old/99-100*chord/101)/gap
        assert frac>0
        print(*[int((4*q).unique_fmpz()) for q in [x,y,z]],*[lower(v) for v in (old,chord,gap,eps,frac)],sep=',')
        scores.append(eps)
    assert any(v>A('.01') for v in scores)
if __name__=='__main__':run()
