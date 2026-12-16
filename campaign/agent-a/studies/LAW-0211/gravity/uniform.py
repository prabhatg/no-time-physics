from trial import *
from flint import arb_poly
from ceiling import cost
from budget import cap
def up(Q,X,D,eps,L,U):
    # p(t)=t² gives t - p²/P = c + sum a_i/(t+Q_i)
    a=[-q**4/prod((r-q for r in Q if q!=r),start=A(1)) for q in Q]
    k=A(9)/8
    c=sum(Q)
    o=A(1).union(1+eps).union(1-eps)
    G=[B-P]+[B*(1-x*o)/q-P*((1+q)/q).log() for q,x in zip(Q,X)]
    fixed=P/2+dot([c]+a,G)
    x=arb_poly([0,1]);f=1+x;s=L+U*x
    b=[s*d*(1-eps if z<0 else 1+eps)+f*q*Z for q,d,z in zip(Q,D,a)]
    w=prod(b)
    H=k*(s*s*(1/pi**2)-c*s*f)*w + fixed*f*f*w
    for j in range(len(Q)):
        H-=k*a[j]*Z*s*f*f*prod(b[:j]+b[j+1:])
    assert len(H.coeffs())==len((f*f*w).coeffs())==6 and all(t>0 for t in (f*f*w).coeffs())
    return max((n/d).upper() for n,d in zip(H.coeffs(),(f*f*w).coeffs()))
def main():
    R,m0,truth,pk=panels()
    M,*_=inputs()
    assert cost(M,A(40))<111
    assert cap(M,A('16.052')*128+32,A(128))<A('41.02')
    for i in [1,2,4,6,8,10]:
        F,D=R[i]
        q=A(2)**i
        x=F*A('.99')
        l=B*q*x/(1-x)
        pr('Q rho-min causal-min',q,l,causal(l))
    for E in [[4,6,8],[6,8,10],[5,6,7],[6,7,8],[7,8,10]]:
        print('Q exponents',*E)
        X,D=map(list,zip(*(R[i] for i in E)))
        Q=[A(2)**i for i in E]
        g=lower(Q,[B-P]+[B*(1-x)/q-P*((1+q)/q).log() for x,q in zip(X,Q)])
        for i in [0,2,4,6,8]:
            e=A(10)**(-i) if i else A(0)
            o=A(1).union(1+e).union(1-e)
            lo=P/2+dot(g,[B-P]+[B*(1-x*o)/q-P*((1+q)/q).log() for x,q in zip(X,Q)])
            assert lo.lower()<truth
            high=[up(Q,X,D,e,A(0),v) for v in [A(111),A('41.02')]]
            assert all(t>truth for t in high)
            if E==[6,8,10] and i==4:
                assert lo.lower()>A("1.572084") and high[1]<A("1.627714")
            pr('box '+str(i),lo.lower(),*high)
    # Assertions for the final reported cases.
    R,_,truth,pk=panels()
    assert 99*causal(B*2*R[1][0]*A('.99')/(1-R[1][0]*A('.99')))>101*pk
    a,b=A('1.572084'),A('1.627714')
    assert 99*causal(b)<101*causal(a)
    pr('three-reading band and harmonic estimator',causal(a),causal(b),2/(1/causal(a)+1/causal(b)))
if __name__=='__main__':main()
