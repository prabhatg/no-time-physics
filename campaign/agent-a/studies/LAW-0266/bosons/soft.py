import z3
from flint import arb as A,ctx
ctx.prec=200
M=A('2.435e18'); f2=M*A('.938272'); H=A('1555848.307')**2/(M*A(3).sqrt()); B=16*A.pi()**2
Y=3*H**2*A('.002030978105')*M*A(6).sqrt()/4
eps=Y/200
def logrow(name,*x):
    print(name,*[A(v).str(11) for v in x])
logrow('H Y eps',H,Y,eps)
x,t,u,r=z3.Reals('x t u r')
for title,cond,want in [
    ('lower',[t>0,x>=z3.RealVal('0.02'),t*x*(1+50*t)<t*(x+t)],'unsat'),
    ('uniform',[x>=900000000,t>=0.00000196,3*x*x*t*98<=2*158*15*(x+50*t)*100],'unsat'),
    ('common_null',[t>=0,u>=0,t+u==0,t>0],'unsat'),
    ('opposite_slopes',[t>0,u<0,t+u==0],'sat')]:
    sol=z3.Solver()
    sol.add(*cond)
    ans=sol.check()
    print(title,ans)
    assert str(ans)==want
    if want=='sat':print('example',sol.model())
# slope t−t²log(1+1/t) monotone via the integral representation
def pair(q,u,D):
    R=T=A(0)
    for m,n in [(q,15),(u,6),(1100,2)]:
        t=D/(m*m); c=(1+1/t).log()
        R+=n*m**4/B*(t-t*t*c)
        T-=n*m**4/B*2*t*c
    return R,2*T/(f2*H**2)
def root(q,u,y):
    scale=y*B/(15*q*q+6*u*u+2*1100**2)
    lo=scale;hi=scale*A('1.00000001')
    assert pair(q,u,lo)[0]<y and pair(q,u,hi)[0]>y
    return lo.union(hi)
def l7(q,u,h):
    # formula valid when all extra scalars decouple before the origin scale
    return (A('.30')**27*(A('.00216')*A('.00467')*A('.093'))**2*h**7/(A(q)**5*A(u)**2)**3).root(19)
for Q,U in [(45000,300000),(575000,30000)]:
    q,u=A(Q),A(U)
    lim=root(q,u,eps)
    r,c=pair(q,u,lim)
    logrow('Q U Dmax softMax curvature massgaps Q U L',Q,U,lim,lim.sqrt(),c,*(lim/(m+(m*m+lim).sqrt()) for m in [q,u,A(1100)]))
    assert abs(c)<A('.052662')
    for name,d in [('H',H**2),('limit',lim),('tilt',root(q,u,Y)),('weak',A('100')**2)]:
        r,c=pair(q,u,d)
        scale=l7(Q,U,d.sqrt())
        logrow('case '+name+' shift force/Y curvature scale scale/H',d,r/Y,c,scale,scale/H)
        assert scale<d.sqrt()
        if name=='H':assert r<eps and abs(c)<A('.052662')
        if name=='tilt':assert abs(c)>A('.052662')
    fmax=A('1.96e-6')*f2.sqrt()/(2*A(2).sqrt()*max(Q,U)*A('1555848.307')**2)
    logrow('conditional Fmax/G²',fmax)
    assert fmax<A('2e-15')
# Inherited upper bounds, all unpaired shifts independently allowed.
top=A('.4')**27*(A('.003')*A('.006')*A('.12'))**2/A(30000)**21
limit=(top*A('.0014')**7).root(19)
logrow('Lmax Lmax/H necessary_h_at_H',limit,limit/H,(H**19/top).root(7))
assert limit/H<A('.121') and H<A('.0014') and B<158 and eps<15
# Test individual lower bound at the proposed uniform ceiling.
for m in [30000,300000,4000000]:
    t=A('1.96e-6')/A(m)**2
    logrow('individual test d=3 m soft_ceiling',m,3*A(m)**4/(2*B)*A('.98')*t/(1+50*t))
