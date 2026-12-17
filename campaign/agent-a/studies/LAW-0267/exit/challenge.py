from math import exp,pi,sqrt,log
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from flint import arb as A,ctx
ctx.prec=160
G=1555848.307
M=2.435e18
m=9059.32
f=sqrt(.938272*M)
H=G**2/(sqrt(3)*M)
g=m**3/(32*pi*f**2)/H
Y=log(1e8)
target=33.0203971-32.9329557
def show(label,*vals):print(label,*['%.10g'%v for v in vals])
def enclose(q,xi,d,count=1024):
    q,xi,d=map(lambda v:A(str(v)),[q,xi,d])
    a=4-xi
    b=a-d
    assert b>=0 and q>=A('.005')
    # Time in units of inverse width. q times minimum H0 t_f exceeds 24.
    assert q*9999/2>24
    h=A(24)/count
    lo=hi=A(0)
    def power(x,den): return (1+den*x/(2*q))**(2*b/den)
    for i in range(count):
        x,y=h*i,h*(i+1)
        # Expectation over a clipped exponential. Growth envelopes monotone.
        w=(-x).exp()-(-y).exp()
        lo+=w*power(x,a)
        hi+=w*power(y,d)
    lo+=(-A(24)).exp()*power(A(24),a)
    # Global upper bound on scale factor at endpoint
    y=A(10**8).log()
    hi+=(-A(24)+b*y/d).exp()
    offset=y*(1/a-A(1)/4)
    return offset+lo.log()/a,offset+hi.log()/a
def evolve(q,xi=0.,d=3.,tol=1e-11):
    a=4-xi
    b=a-d
    def rhs(x,s):
        n,T=s
        r=sqrt(T)*exp(-.5*a*n)/q
        return r,b*exp(b*n-x)*r
    def stop(x,s):return a*s[0]-log(s[1])-Y
    stop.terminal=True
    sol=solve_ivp(rhs,(0.,56.),(0.,1.),method='DOP853',atol=tol*1e-2,rtol=tol,events=stop,max_step=2.)
    assert sol.success
    n,T=sol.y[:,-1]
    nfinal=(Y+log(T))/a
    rem=exp(b*nfinal-sol.t[-1])/T
    return nfinal-Y/4,rem
show('H0 g target',H,g,target)
for q in (.00564,.25,2.,4.):
    for xi in (0.,.03):
        L,U=enclose(q,xi,3)
        n,mleft=evolve(q,xi)
        assert L<n<U and mleft<1e-4
        if q==.00564:assert L>A('.187442')
        if q==4.:assert U<A('.187441') and L>0
        print('q xi bounds',q,xi,L.str(9),U.str(9))
        show('delay remnant',n,mleft)
for d in [3.,3.5,3.9,4.]:
    for xi in [0.,.01,.03]:
        if d>4-xi:continue
        low,rem=evolve(g,xi,d)
        high=evolve(3*g,xi,d)[0]
        show('d xi delay_at_g remnant delay_at_3g',d,xi,low,rem,high)
        for t in (target+.1,target):
            if low<t: continue
            root=brentq(lambda q:evolve(q,xi,d)[0]-t,g,100.)
            dn=(evolve(root*exp(1e-4),xi,d)[0]-evolve(root*exp(-1e-4),xi,d)[0])/2e-4
            assert abs(evolve(root,xi,d,1e-12)[0]-t)<1e-9
            show('target q N_lambda2 dn_dlogq',t,root,root/g,dn)
            if t==target and d==3. and xi==0.:
                qc=root
                for a in (0.,10.,30.,100.):
                    power=[]
                    for pn,s,c in ((2.10255241,2.15763715e-6,.00582439337),(2.09890265,2.15569729e-6,.00580410813),(2.10620581,2.15957432e-6,.00584151396)):
                        power.append(pn+1e9*(2*dn*a*c*s*sqrt(pn*1e-9)+(dn*a*s)**2))
                    show('lograte_slope transfer power ns',a,a*dn,power[0],1+log(power[1]/power[2])/.1)
# Occupation of the daughter shell
def shell(q,N):return 32*pi**2*q*(G/m)**4/N
def temperature(N):return (30/(pi*pi*N))**.25*G
for N in [1,100,10**6,10**12,10**14,10**16]:
    show('N lambda shell_f T_full M_sqrtN',N,sqrt(qc/(g*N)),shell(qc,N),temperature(N),M/sqrt(N))
print('shell factors per q/N and lambda^2')
GA=A('1555848.307')
ma=A('9059.32')
qa=ma**3/(32*A.pi()*A('.938272')*GA**2/A(3).sqrt())
coef=32*A.pi()**2*(GA/ma)**4
print(coef.str(12),(coef*qa).str(12))
assert coef>A('2.74e11')
print('necessary N at q>=.25 for occupancy <= .01', (coef*25).str(12))
show('narrow_resonance_per_lambda_sq',m/H)
