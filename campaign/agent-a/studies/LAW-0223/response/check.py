from rows import A,B,P,rows
from flint import ctx
import z3 as z
ctx.prec=192
def show(tag,*vals):
    print(tag,*[v.str(10) if isinstance(v,A) else v for v in vals])

def query(tag,*args,result=z.unsat):
    c=z.SolverFor('QF_NRA')
    c.add(*args)
    assert c.check()==result
    print(tag,result)
u,r,p,m,v,k,a,d,x,y=z.Reals('u r p m v k a d x y')
query('thermal commutator',p>=m,m>=0,m==u*p,p-m==k,(1-u)*(p+m)!=(1+u)*k)
query('Gaussian port unchanged',r>0,u>0,r*u*u==1,r*(u*u*k)!=k)
query('pair occupation factors',0<u,u<1, (1+2*u/(1-u))*(1-2*u/(1+u))!=1)
query('common charge scalar inferred as Dirac',v>0,v<=1,10*v**3-6*v**5<=v**3*(5-2*v**2))
query('thermal separation bound',0<r,r<1,k>0,
      -k<=x,x<=k,-k<=y,y<=k,
      z.Or(r*(y-r*x)>k*(1+r),x-r*y>k*(1+r)))
query('charge ambiguity',a>0,d>0,a==4*d,a!=d,result=z.sat)
query('TT cut vs transformed current',v>=0,v<=1,
      (z.Q(5,12)*4*v**3+z.Q(1,3)*(10*v**3-6*v**5))!=v**3*(5-2*v**2))
query('surviving charge fourth moment',a==4,d==1,a!=16*d,result=z.sat)
# Demonstrate saturation of KMS and the surviving swap.
def value(S,ms,ns,nd):
    cs=cd=ss=sd=A(0)
    for t,i,j in zip(ms,ns,nd):
        if S<4*t or S==4*t:continue
        assert S>4*t, (S,t)
        b=(1-4*t/S).sqrt()
        cs+=i*b**3
        cd+=j*(6*b-2*b**3)
        ss+=i*b**5
        sd+=j*b**3*(5-2*b*b)
    return cs,cd,ss,sd
def swap(S):
    h=[]
    for ns in ([4,1],[1,4]):
        c,_,s,_=value(S,[A(1)/4,A(1)],ns,[0,0])
        u=(S.sqrt()/2).tanh()
        show('swap S, current0, shear0, shearT, sym equiv',S,c,s,s/u,s/u/(S.sqrt().tanh()))
        h.append(s)
    show('ratio',h[0]/h[1])
    return h[0]/h[1]>A('1.1')
assert any([swap(A(q)) for q in (2,6,12)])
mixed=([A(1)/2,A(1),A(2),A(4),A(8)],[64,0,84,0,2],[0,64,0,11,0])
n=4096
eps=A('0.0001')
def mixedgate(S,T):
    r=(S.sqrt()/(4*T)).tanh()
    cs,cd,sh,dh=value(S,*mixed)
    err=eps*(r+A(3)/4)/(1-r)
    mesh=(A(150)+A(3)/4*300)/n
    show('S,T,current0,currentT,shear0,shearT,read bound,mesh bound,total relative',
         S,T,cs+cd,cs/r+cd*r,sh+dh,sh/r+dh*r,err,mesh,(err+mesh)/(sh+dh))
    if S==12 and T==A(1)/2:
        assert (err+mesh)/(sh+dh)<A('.01')
        # Explicit current-only recovery. Even the first two temperatures use the same probe.
        def estimate(i,j):
            total=A(0)
            if i==0 and j==0:return total
            for deg in (2,5):
                x=((A(i)+A(j)/2)/n).root(deg)
                if x==0:continue
                u=x*x*S
                r=(u.sqrt()/(4*T)).tanh()
                c,d,_,_=value(u,*mixed)
                cold=c+d
                warm=c/r+d*r
                cs=r*(warm-r*cold)/(1-r**2)
                cd=(cold-r*warm)/(1-r**2)
                total+=5*cd/12 if deg==2 else cs+cd/3
            return total
        estimates=[estimate(i,0) for i in range(n+1)]
        lo=sum(estimates[:-1])/n
        hi=sum(estimates[1:])/n
        mid=sum(estimate(i,1) for i in range(n))/n
        z=sh+dh
        show('lower,mid,upper,analytic,mid absolute discrepancy',lo,mid,hi,z,abs(z-mid))
        assert lo<z<hi and lo<mid<hi and hi-lo<mesh
for s in [3,6,12,20,40]:
    mixedgate(A(s),A('.5'))
mixedgate(A(12),A('.05'))

# Split at thresholds to bound the continuum shear cut. All terms positive.
def moments():
    m=[P/(k+1) for k in range(4)]
    for a,U,y,H,j,h in rows:
        assert h==0 and 0<a<U<1
        C=2*H
        D=2*(H-y)
        for k in range(4):
            m[k]+=j*(U**(k+1)*y**3-3*a*D/2)/(k+1)
            D=(U**(k+1)*y-a*C/2)/(k+1)
            C=D+a*C
    return [v/B for v in m]
m0,m1,m2,m3=moments()
tilt=m3/m2
assert 0<tilt<1 and m0.contains(1)
show('M2 r',m2,tilt)
def segment(S,N,h,lo=A(0),hi=A(1)):
    stop=min(S/4,hi)
    if stop<=lo:return A(0),A(0)
    step=(stop-lo)/N
    bl,bu,tl,tu=[A(0)]*4
    for i in range(N):
        a=lo+i*step
        b=lo+(i+1)*step
        lower=a.sqrt()*(a-lo).sqrt()**3*(1-4*b/S).sqrt()**5 if 0<i<N-1 else A(0)
        upper=b.sqrt()*(b-lo).sqrt()**3*(1-4*a/S).sqrt()**5
        bl+=lower
        bu+=upper
        tl+=lower*(1+a-tilt)
        tu+=upper*(1+b-tilt)
    return tuple(v*step*h/B for v in (bl.union(bu),tl.union(tu)))
def panel(S,N):
    result=list(segment(S,N,P))
    for a,U,y,H,j,h in rows:
        b,t=segment(S,N,j,a,U)
        result[0]+=b
        result[1]+=t
    return result
for N in (128,1024):
    for s in (1,2,3,8):
        a,c=panel(A(s)*99/100,N)
        b,d=panel(A(s)*101/100,N)
        show('cells,S,base and tilt envelopes, gap lower',N,s,a.lower(),b.upper(),c.lower(),d.upper(),a.lower()-d.upper())
        if N==1024:assert a-d>2*eps
from fractions import Fraction as F
from math import factorial
def closure(i):
    # beta-integrals in v and ideal thermal pressure
    def integral(k):
        z=F(1,k+2)
        if i==2:z-=F(1,k+4)
        return z*F(2,4**i)
    rs=integral(3)
    rd=6*integral(1)-2*integral(3)
    hs=integral(5)
    hd=5*integral(3)-2*integral(5)
    # Pressure T exponent 2i+5. Gamma(2i+3) radial y²(1-y²)^(i-1).
    ts=factorial(2*i+2)*(F(1,3)-(i-1)*F(1,5))
    td=ts*2*(1-F(1,2**(2*i+3)))
    w=(hd/hs-td/ts)/(rd/rs-td/ts)
    print('p, current, pressure, TT factors, weight',i,rs,rd,ts,td,hs,hd,w)
    assert 0<w<1
    ms,ns,nd=mixed
    si=sum(F(n,1)*(F(2)**(-i*(j-1))) for j,n in enumerate(ns))
    di=sum(F(n,1)*(F(2)**(-i*(j-1))) for j,n in enumerate(nd))
    X=si+(rd/rs)*di
    Y=si+(td/ts)*di
    Z=si+(hd/hs)*di
    assert Z==w*X+(1-w)*Y
    print('X,Y,Z',X,Y,Z)
    if i==1:
        c=A(str(Z))/(35*B)
        show('historical shear k^4 coefficient',c)
        assert abs(c/A('7.79055322')-1)<A('1e-6')
for i in (1,2):closure(i)
# Neutral pressure challenge, t=1/4 and 1
a=value(A(2),[A(1)/4,A(1)],[0,1],[4,0])
b=value(A(2),[A(1)/4,A(1)],[8,0],[0,0])
show('neutral-only shear A, B, ratio',sum(a[2:]),sum(b[2:]),sum(a[2:])/sum(b[2:]))
assert (sum(a[2:])/sum(b[2:])).contains(4)
assert 4*4*5+1==81 and 8*4==32
