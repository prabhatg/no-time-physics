from dual import *
def part(q,l,r):
    return 4*q*((r+q)*(l+4*q)/((l+q)*(r+4*q))).log()
def test(M,k,w):
    q=(k*MP)**2
    g=A('16.052')
    out=P*part(q,0,1)
    excess=g*(B-P)-Z
    for a,c,d,j,h in atoms(M):
        def f(t):
            v=1-a/t
            return g*(t-a)*(j+h*v)-c-d*v
        l=a+A('1e-8');u=a+10
        for i in range(80):
            t=(l+u)/2
            if f(t)>0:u=t
            elif f(t)<0:l=t
            else:break
        assert f(l)<0<f(u)
        z,b,_=integrate(a,c,d,j,h,l.union(u))
        excess+=z-g*b
        if a<1:
            assert j>0 and h==0 and d<=0
            # r(t) >= (c+d)/(tj)
            hi=(c+d)/(j*(g+3/w))
            lo=A('1e-15')
            assert hi>lo>a
            out+=j*(1-a/lo)**2*part(q,lo,hi)
    return excess,out,(out-w*excess)/B
if __name__=='__main__':
    M,*_=inputs()
    for k in ['.114','.116','.118','.12','.125','.129']:
        for w in ['.1','.25','.5','1']:
            pr('k w delta raw ratio',A(k),A(w),*test(M,A(k),A(w)))
    lo=P/2+8*(Z-A('16.052')*(B-P))-sum(row(*r,A(8),A('16.052')) for r in atoms(M))
    assert lo>A('1.45159812') and causal(lo)>A('.13195553')
    assert test(M,A('.118'),A('.25'))[2]>A('.05')
    pr('minimum causal/paired ratio',causal(lo)/A('.118'))
