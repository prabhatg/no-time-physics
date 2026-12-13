"""Exploratory load-only work capacity, with a sharp two-moment certificate."""
from action import *
from math import log2
from itertools import permutations
import sympy as sp
def passive(p):return sum(i*x for i,x in enumerate(sorted(p,reverse=True)))
def write_case(label,b,rows):
    n=len(b)-1;mass=sum(b);close(mass,1)
    assert min(b)>=-1e-12
    mean=sum(i*x for i,x in enumerate(b))
    second=sum(i*(i-1)*x for i,x in enumerate(b))
    floor=passive(b)
    gain=2*mean-n
    bound=(19*mean-34)/3-second if n==4 else None
    if n==4:
        assert gain-floor>=bound-1e-10
        close(floor,min(sum(a*u for a,u in zip(perm,b)) for perm in permutations(range(5))))
    rows.append(dict(case=label,r=n,meanK=mean,second=second,gain=gain,passive=floor,
       workDelta=gain-floor,stakeDelta=-gain-floor,sumLocalDelta=-2*floor,evenOnlyDelta=(gain-2*floor if n%2==0 else None),pairFloor=bound,bits=-sum(x*log2(x) for x in b if x>0),
       weights=' '.join(f'{x:.14g}' for x in b)))
def run():
    p=(1+V*.36)/2
    rows=[]
    for n in (*range(1,11),20,50,100):
        w=[comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]
        write_case('independent',w,rows)
        assert passive(w)<=2*np.sqrt(n*p*(1-p))+1
    # Independently verified exact signs at n=1..4 using algebraic order comparisons
    a=(1+sp.Rational(9,25)*(1+sp.sqrt(5))/4)/2
    for n in range(1,5):
        w=[comb(n,k)*a**k*(1-a)**(n-k) for k in range(n+1)]
        ranked=sorted(w,key=float,reverse=True)
        for x,y in zip(ranked,ranked[1:]):assert sp.simplify(x-y).is_positive
        diff=sp.simplify(n*(2*a-1)-sum(i*y for i,y in enumerate(ranked)))
        assert diff.is_positive==(n==4)
        print('r, exact change',n,diff,float(diff))
    # Tight extremizer over exchangeable correct-sign laws with the same pair tables.
    # p0=0, p2=p3. E K=4p, E K(K-1)=12p^2.
    v=np.linalg.solve([[1,2,1],[1,5,4],[0,8,12]],[1,4*p,12*p*p])
    pair=[0,v[0],v[1],v[1],v[2]]
    write_case('pair_extremum',pair,rows)
    close(rows[-1]['workDelta'],rows[-1]['pairFloor'])
    # Extra physical rival. Choose number of positive word parities,
    # then uniformly assign their locations and draw each word from
    # the genuine Markov law conditioned on its parity. Same single-word law.
    # q=(0,.28,.175,.09,.455) has mean 2.72.
    q=[0,.28,.175,.09,.455]
    close(np.dot(q,np.arange(5)),2.72)
    def law(k):
        t=(1+V)/2
        return np.convolve([comb(k,j)*t**j*(1-t)**(k-j) for j in range(k+1)],
              [comb(4-k,j)*(1-t)**j*t**(4-k-j) for j in range(5-k)])
    corr=sum(y*law(j) for j,y in enumerate(q))
    write_case('correlated_tags',corr,rows)
    close(rows[-1]['meanK'],4*p)
    assert rows[-1]['workDelta']<0
    # Independent amplitudes on all 2^4 input parities and all measured sign outcomes.
    check=np.zeros(5)
    for z in product([-1,1],repeat=4):
        k=z.count(1)
        for result in product([-1,1],repeat=4):
            check[result.count(1)]+=q[k]/comb(4,k)*np.prod([(1+t*u*V)/2 for t,u in zip(z,result)])
    close(corr,check)
    for r in rows[-2:]:print(r)
    table('work',rows)
if __name__=='__main__':run()
