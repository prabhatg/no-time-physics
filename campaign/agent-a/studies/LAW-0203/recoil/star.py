"""Finite recoil Hamiltonian. Logs in lower decimal ticks certified by Arb."""
from flint import arb as A, ctx
from functools import lru_cache
from itertools import product,combinations_with_replacement
ctx.prec=128
zero=(0,0,0)
def dot(u,v):return sum(x*y for x,y in zip(u,v))
def tick(x,n=10**9):
    f=(x*n).floor().unique_fmpz()
    assert f is not None,x
    return int(f)
def grid(m):return range(-m,m+1)
def trial(n,R,N,number=False,full=False):
    a=A(1)/N if N else A(0)
    h=A(1)/n
    d=a.tanh()**2
    M=n*R
    @lru_cache(None)
    def band(t):
        e=(1+h*h*dot(t,t)).sqrt()
        if N:
            b=sum(1-(h*a*z).cos() for z in t)
            s=sum((h*a*z).sin()**2 for z in t)
            c=(((1-d)*(1+s)+d*b*b).sqrt()-d*b)/(1-d)
            assert c>b
            w=c.acosh()/a
        else:w=e
        return e,w,w/e,A(1) if number else 1/e
    modes=[]
    for k in product(grid(M),repeat=3):
        if not 0<dot(k,k)<=M*M:continue
        t=tuple(2*(a*h*z/2).sin()/a if N else h*z for z in k)
        ds=dot(t,t)
        om=2*(a*ds.sqrt()/2).asinh()/a if N else ds.sqrt()
        Z=a*om/(a*om).sinh() if N else A(1)
        modes.append((k,t,ds,om,Z/(16*om)*(h/(2*A.pi()))**3))
    def get(r):return band(tuple(sorted(map(abs,r))))
    def star(p):
        e,w,u,g=get(p)
        rows=[]
        for k,t,ds,om,q in modes:
            r=(p[0]-k[0],p[1]-k[1],p[2]-k[2])
            l,x,y,v=get(r)
            S=1-(1+h*h*dot(p,t)*dot(r,t)/ds)/(e*l)
            # The spin square is strictly positive for these nonzero momenta.
            assert S>0
            rows.append((x+om,v,q*S*((u+y)/2)**2))
        def test(b,E,res=False):
            F=w+g*b-E
            slope=A(1)
            low=A(100)
            for X,v,W in rows:
                D=X+v*b-E
                assert D>0
                F-=W/D
                if res:
                    slope+=W/(D*D)
                    low=low.min(D)
            return (1/slope,low) if res else F
        return test
    def root(fn,l,r,turns=60):
        assert fn(l)<0 and fn(r)>0
        for j in range(turns):
            t=(l+r)/2
            F=fn(t)
            if F>0:r=t
            elif F<0:l=t
            else:raise ArithmeticError(F)
        return l.union(r)
    rest=star(zero)
    b=root(lambda t:rest(t,A(1)),A(0),A(1)/8,84)
    assert rest(b,A(1)).contains(0)
    print("config",n,R,N,int(number),len(modes),tick(b),tick(rest(b,A(1),True)[0]))
    tang=[]
    for P in (1,2,3):
        p=(0,0,P*n//2)
        e,w,u,g=get(p)
        test=star(p)
        # bracket dressed level strictly below bare level
        L=w+g*b
        if N:
            assert 2*(a*A.pi()/2).sin().asinh()/a>3 # cutoff check
        E=root(lambda t:-test(b,t),w/2,L)
        Z,D=test(b,E,True)
        assert 0<Z<1
        v=p[-1]*h/e
        tang.append((v,E-v*p[-1]*h,p[-1]))
        row=[]
        for m in (150,199):
            gap=A(4+P*P).sqrt()-((A(m)/100)**2+P*P).sqrt()
            shift=2*(E-w)/gap
            assert abs(shift)<A(1)/100 or abs(shift)>A(1)/100
            row.extend((tick(shift),int(abs(shift)<A(1)/100)))
        print('edge',P,tick(2*w),tick(2*E),tick(Z),tick(D),tick(((4*E*E-4)/(P*P)).sqrt()),*row)
    if full:
        # Cubic symmetry. Maximize each supporting line over each signed orbit.
        # Check strict inequalities except at the exact points of support.
        tang.append((A(0),A(1),0))
        count=0
        for p in combinations_with_replacement(range(4*n+1),3):
            if dot(p,p)>(4*n)**2:continue
            lines=[v*p[-1]*h+c for v,c,k in tang if p!=(0,0,k)]
            target=lines[0]
            for line in lines[1:]:target=target.max(line)
            val=star(p)(b,target)
            assert val>0,(p,val)
            count+=1
        assert all(v<A(9)/10 for v,c,k in tang)
        assert 2*(a*4/2).sin().asinh()/a>A(38)/10
        assert 8+4<2*A.pi()/a-3
        assert all(2*(c+v*k*h)<A(37)/10 for v,c,k in tang)
        print('supports',count,len(tang))
if __name__=='__main__':
    trial(4,2,128,full=True)
    for config in [(4,1,128),(4,3,128),(2,2,128),(8,2,128),(4,2,0),(4,2,128,True)]:trial(*config)
