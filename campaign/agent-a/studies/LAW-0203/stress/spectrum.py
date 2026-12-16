from model import *
ctx.prec=180
def mid(M):
    return np.array([[float(M[i,j]) for j in range(M.ncols())] for i in range(M.nrows())])
def dotm(x,y):
    return (x.transpose()*y)[0,0]
def fro(M):
    return sum(abs(x).upper()**2 for x in M.entries()).sqrt()
def eye(H):
    return arb_mat(np.eye(H.nrows()).astype(int).tolist())
def outer(x):
    return x*x.transpose()
def basis(H):
    # Approximate eigendecomposition and full Frobenius residual, no assumed level spacing.
    lam,P=np.linalg.eigh(mid(H))
    V=arb_mat(P.tolist())
    D=arb_mat(np.diag(lam).tolist())
    eps=A('1e-12')
    assert fro(V.transpose()*V-eye(H))<eps
    assert fro(H-V*D*V.transpose())<A("8e-10")
    assert min(lam)>1.1 and max(lam)<25
    return V,list(map(A,lam.tolist()))
def square(H):
    Y=eye(H)
    for step in range(10):
        Y=(Y+Y.solve(H))*(A(1)/2)
        Y=(Y+Y.transpose())*(A(1)/2)
    for M in [Y,H]:
        for i in range(M.nrows()):
            assert M[i,i]>1+sum(abs(M[i,j]) for j in range(M.ncols()) if i!=j)
    assert fro(H-Y*Y)<A('2e-25')
    for j in range(H.nrows()):
        for i in range(H.nrows()):
            Y[i,j]+=A(0,A('1e-25'))
    return Y
def ball(x,y):return x+A(0,y)
def integrate(V,e,t,w):
    # Weyl or Duhamel bounds applied with ||H-O D O^T|| < 1e-9, ||V-O|| <1e-12.
    h=1/A(t)**2

    err=A('1e-9')
    trace2,trace3,weight=0,0,0
    for val,x in zip(e,(V.transpose()*w).entries()):
        y=h*val
        j=y.expint(2)/h
        trace2+=j
        trace3+=y.expint(3)/h**2
        weight+=j*x*x
    return (ball(trace2,len(e)*err*h.expint(1)),
            ball(trace3,len(e)*err/h),
            ball(weight,err*h.expint(1)+A('3e-12')/h))
def bracket(x,k=10**6):
    return [int((x*k).lower().floor().unique_fmpz()),int((x*k).upper().ceil().unique_fmpz())]
def solve(R,n):
    D,C,T,f=construct(n,26,A(0),A(0),A(R))
    H=D+C+T
    u=square(H)*f
    U=dotm(u,u)
    H2=H*H
    I=eye(H)
    v=[]
    masses=[A('1.50'),A('1.99')]
    for m in masses:
        A0=H2-I*(m*m)
        # verify SPD by transformed dominance
        W=arb_mat(np.linalg.inv(np.linalg.cholesky(mid(A0))).tolist())
        M=W*A0*W.transpose()
        for j in range(H.nrows()):
            assert M[j,j]>sum(abs(M[j,k]) for k in range(H.nrows()) if j!=k)
        v.append(A0.solve(u))
    x,y=v
    a=x*(1/dotm(x,x).sqrt())
    b=y-a*dotm(a,y)
    b=b*(1/dotm(b,b).sqrt())
    w0=u-a*dotm(u,a)-b*dotm(u,b)
    assert dotm(w0,w0)>0
    w=w0*(1/dotm(w0,w0).sqrt())
    assert dotm(w,w).contains(1)
    def shell(j):
        h=arb_mat(u)
        for i in range(H.nrows()):
            if i//8!=j:h[i,0]=0
        p=h-a*dotm(a,h)-b*dotm(b,h)
        assert dotm(p,p)>0
        z=p*(1/dotm(p,p).sqrt())
        assert dotm(z,z).contains(1)
        assert all(dotm(z,t).contains(0) for t in v)
        return z
    inner,outermost=shell(0),shell(n-1)
    base=basis(H2)
    def fields(*names):
        return ','.join(w+s for w in names for s in ('Lo','Hi'))
    print("R,n,N,"+fields('U','projected_fraction'))
    print(R,n,H.nrows(),*bracket(U),*bracket(dotm(w0,w0)/U),sep=',')
    print("R,n,100m,t,"+fields(*"c g vol dirac pole shift total plus minus critical_xi".split())+",one_percent,reversal,"+fields("tracefree","relative","DeltaMass2")+",tracefree_separated")
    for mass,x in zip(masses,v):
        c=2*dotm(u,x)
        g=2*U/c
        X=H2-outer(u)*(2/c)
        assert dotm(w,x).contains(0)
        assert all(z.contains(0) for z in ((X-I*(mass*mass))*x).entries())
        eig=basis(X)
        for t in [4,8,16,64,128]:
            h=1/A(t)**2
            J,B,weight=integrate(*eig,t,w)
            J0,B0,_=integrate(*base,t,w)
            volume=4*h.expint(3)/h**2-(B-B0)
            charged=2*h.expint(2)/h
            one=(mass*mass*h).expint(2)/h
            shift=J-J0
            response=charged+shift
            change=6*g*weight
            for r in (volume,charged,one,shift,response,change):
                assert r>0
            assert abs(change/response)>A('.01') or abs(change/response)<A('.01')
            assert response>change or response<change
            weight1=integrate(*eig,t,inner)[-1]
            weight2=integrate(*eig,t,outermost)[-1]
            deviation=6*g*(weight1-weight2)
            rel=deviation/response
            delta=dotm(outermost,X*outermost)-dotm(inner,X*inner)
            assert delta>0 and deviation>0
            assert rel>A('.01') or rel<A('.01')
            print(R,n,round(100*float(mass)),t,*[v for a in (c,g,volume,charged,one,shift,response,response-change,response+change,response/change) for v in bracket(a)],int(abs(change/response)>A('.01')),int(change>response),*[v for a in (response+deviation,rel,delta) for v in bracket(a)],int(rel>A('.01')),sep=',',flush=True)
if __name__=='__main__':
    solve(2,10)
