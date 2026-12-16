from pair import *
import pair
import sympy as sy
x,r=sy.symbols('x r')
expr=2*(2-1/(1+r))-2-(4*r-x)/(2*(1+r))
assert sy.cancel(expr-x/(2*(1+r)))==0
print('exact on-shell Gordon contraction')
# Cache a representative ball for each exact transfer by rounding
# and verifying subsequent arguments lie in it.
@lru_cache(None)
def F2(t,M):
    if not t:return 8*q*static(M)[1]
    Q=A(t,1)/10**43
    def integrand(v,a):
        k=v*v+(1-v)/(M*M)+Q*v*v/4
        b=Q.sqrt()/2
        d=k.sqrt(analytic=a)
        z=b*v/d
        return v*(1-v)*((1+z)/(1-z)).log(analytic=a)/(2*b*d)
    from flint import acb
    val=acb.integral(integrand,0,1)
    assert val.imag.contains(0) and val.real.rad()<A('1e-29'),val
    return q*val.real/(4*A.pi()**2)
def val(Q,M):
    t=int((Q*10**43).mid().floor().unique_fmpz())
    assert A(t,1).contains(Q*10**43)
    f=F2(t,M)+F2(t,1)/16
    assert f>0 and f<F2(0,M)+F2(0,1)/16
    return f
@lru_cache(None)
def shell(n,N,M):
    states=modes(n,N,A(0),A(0),A(2))
    size=len(states)
    width=size//n
    out=arb_mat(size,size)
    for i,si in enumerate(states):
        p,e,*_=si[0]
        wi=si[0][7]
        for j in range((i//width)*width,i+1):
            sj=states[j]
            a=A(0)
            for mode in sj:
                if mode is si[0]:continue
                Q=norm(sub(p,mode[0]))
                a-=q*wi*mode[7]*val(Q,M)*prop(Q,M,False)[0]*Q/(2*e*e)
            out[i,j]=out[j,i]=a*(A(len(si))/len(sj)).sqrt()
    print('Pauli norm',M,*ticks(norm2(out).sqrt()))
    return out
def attach(n,N,M,P):
    D,V,W,f=build(n,N,M,P)
    B=shell(n,N,M)
    for i in range(D.nrows()):
        scale=(1-A(P*P)/D[i,i]**2).sqrt()
        for j in range(D.nrows()):
            W[i,j]+=B[i,j]*scale
    return D,V,W,f
pair.build=attach
for M in (2,4):pair.test(10,26,M,[6])
