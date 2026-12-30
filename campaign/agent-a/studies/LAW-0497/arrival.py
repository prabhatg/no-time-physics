"""End-to-end coherent transfer. Linear systems integrate all arrivals, no selected readout time."""
from math import sqrt, atan2, pi
from cmath import exp
def solve(A,b):
    n=len(b)
    a=[list(r)+[v] for r,v in zip(A,b)]
    for k in range(n):
        u=max(range(k,n),key=lambda i:abs(a[i][k]))
        a[k],a[u]=a[u],a[k]
        assert abs(a[k][k])>1e-12
        for i in range(k+1,n):
            if not a[i][k]:continue
            r=a[i][k]/a[k][k]
            for j in range(k,n+1):a[i][j]-=r*a[k][j]
    x=[0]*n
    for i in reversed(range(n)):
        x[i]=(a[i][-1]-sum(a[i][j]*x[j] for j in range(i+1,n)))/a[i][i]
    assert max(abs(sum(r*t for r,t in zip(row,x))-v) for row,v in zip(A,b))<1e-8
    return x
def op(e,t,K):
    n=len(e)
    def elem(i,j):
        if i==j:return -1j*e[i]-K/2*(i==n-1)
        if i==j+1:return 1j*t[j]
        if j==i+1:return 1j*t[i].conjugate()
        return 0
    return [[elem(i,j) for j in range(n)] for i in range(n)]
def generator(A,B):
    n=len(A)
    return [[(A[i][k] if j==l else 0)+(B[j][l].conjugate() if i==k else 0)
        for k in range(n) for l in range(n)] for i in range(n) for j in range(n)]
def source(n):return [-1]+[0]*(n*n-1)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def phase(z):return atan2(z.imag,z.real)
def gram(G):
    # Cholesky to check the tangent metric is nonsingular.
    n=len(G)
    L=[[0.]*n for i in G]
    for i in range(n):
        for j in range(i+1):
            w=G[i][j]-dot(L[i],L[j])
            if i==j:assert w>1e-10
            L[i][j]=sqrt(w) if i==j else w/L[j][j]
    return min(L[i][i] for i in range(n))
def test(n,K=2.):
    a=[1]*(n-1)
    f=[0]*n
    A=op(f,a,K)
    M=generator(A,A)
    X=solve(M,source(n))
    def overlap(e,t=a):
        return K*solve(generator(op(e,t,K),A),source(n))[-1]
    diag=lambda x:[x[i*(n+1)] for i in range(n)]
    tau=[v.real for v in diag(X)]
    assert abs(K*X[-1]-1)<1e-10 and abs(sum(tau)-n/K-(n-1)*K/4)<1e-9
    for i in range(n):
        for j in range(n):
            y=(1/K+(i<n-1)*K/4) if i==j else .5j*(i-j) if abs(i-j)==1 else 0
            assert abs(X[i*n+j]-y)<1e-10
    Y=solve(M,[-x for x in X])
    var=2*sum(diag(Y)).real-sum(tau)**2
    B=[]
    for i in range(n):
        z=solve(M,[1j*x*(r//n==i) for r,x in enumerate(X)])
        B.append([v.imag for v in diag(z)])
        assert abs(K*z[-1]+1j*tau[i])<1e-10
    G=[[-B[i][j]-B[j][i]-tau[i]*tau[j] for j in range(n)] for i in range(n)]
    assert abs(sum(map(sum,G))-var)<1e-9
    gram(G)
    w=solve(G,tau)
    cost=1/dot(w,tau)
    w=[v*cost for v in w]
    assert abs(dot(w,tau)-1)<1e-11
    def response(h):
        z=overlap([h*x for x in w])
        return -phase(z)/h,(1-abs(z)**2)/h**2
    def refine(h):
        return [(4*x-y)/3 for x,y in zip(response(h/2),response(h))]
    for h in (.004,.002):
        r,s=refine(h)
        assert abs(r-1)<1e-8 and abs(s-cost)<1e-8,(r,s,cost)
    r=1/K
    T=r+K/4
    assert max(abs(x-y) for x,y in zip(G[0],[T*T-.5]*(n-1)+[r*r-.25]))<1e-9
    assert max(abs(x-y) for x,y in zip(G[-1],[r*r-.25]*(n-1)+[r*r]))<1e-9
    assert abs(cost-2/(K*K+2))<1e-10
    assert max(abs(x-y) for x,y in zip(w,[K*cost]+[0]*(n-2)+[K**3*cost/4]))<1e-9
    one=overlap([.15*u for u in w])
    print('%d %.4g %.9g %.9g %.9g %.9g %.9g %.9g'%(n,K,sum(tau),var,var/sum(tau)**2,cost,phase(one),abs(one)))
    if n in (4,8) and K==2:print('unit slope profile',*['%.8g'%(v if abs(v)>1e-10 else 0) for v in w])
    twist=[1]*(n-1)
    twist[(n-1)//2]=exp(.83j)
    assert abs(overlap(f,twist)-exp(.83j))<1e-10
    if n==6 and K==2:
        # Kinetic changes: four intervening sites +q,+q,-q,-q. hbar=j=1.
        q=.25
        for p in (0.,.3,1.0):
            for fraction in (0,.5,1):
                e=[0]+[(1-fraction)*(s*q*p+.5*q*q) for s in (1,1,-1,-1)]+[0]
                c=overlap(e)
                print('p %.2g compensated %.2g phase %.9g visibility %.10g'%(p,fraction,phase(c),abs(c)))
                if fraction==1:assert abs(c-1)<1e-11
                else:assert abs(c)<1
def short():
    # Two sites, j=1 K=2. rho(t)=K e^-t (sin(sqrt(3)t/2)/(sqrt(3)/2))^2
    from math import sin,exp
    def integrate(t,n):
        dt=t/n
        return sum((1 if i in (0,n) else 4 if i%2 else 2)*2*exp(-dt*i)*sin(sqrt(3)*dt*i/2)**2/.75 for i in range(n+1))*dt/3
    for t in (.3,.6,1.,2.,4.,6.):
        v=integrate(t,2000)
        assert abs(v-integrate(t,1000))<1e-10
        print('two-site t %.6g arrival %.9g matched exponential %.9g'%(t,v,1-exp(-t/1.5)))
if __name__=='__main__':
    print('N K mean variance uniform_cost optimal_cost phase(.15) visibility(.15)')
    for n in range(2,11):test(n)
    for k in (.5,1.,3.,5.):test(5,k)
    short()
def counter(x):
    # Independent reviewer's four-site nonuniform control. x is middle hopping.
    A=op([0]*4,[1,x,1],2)
    M=generator(A,A)
    X=solve(M,source(4))
    z=x*x
    cost=1/(1+z+1/z)
    tau=[(z+1/z)/2,(1+1/z)/2,1,.5]
    w=[cost*v for v in (2,z-1,1-z,z+1/z)]
    assert abs(dot(w,tau)-1)<1e-10
    assert max(abs(X[5*i]-tau[i]) for i in range(4))<1e-9
    B=[]
    for i in range(4):
        Y=solve(M,[1j*v*(r//4==i) for r,v in enumerate(X)])
        B.append([Y[5*k].imag for k in range(4)])
    G=[[-B[i][j]-B[j][i]-tau[i]*tau[j] for j in range(4)] for i in range(4)]
    gram(G)
    assert max(abs(dot(row,w)-cost*v) for row,v in zip(G,tau))<1e-8
    print('nonuniform x %.7g mean %.8g cost %.9g'%(x,sum(tau),cost))
if __name__=='__main__':
    for x in (.125,.25,.5,1.,sqrt(2),2.,3.):counter(x)
