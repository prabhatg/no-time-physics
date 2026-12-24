"""Leading thermal mass, exact massless classical phase-space and illustrative depth."""
from base import *
from fractions import Fraction as F
from math import factorial,log,expm1
from itertools import product
mp,mn,md=.93827208943,.93956542194,1.875612945
c=28/79
a=(3+sqrt(33))/4
b=sqrt(1+.5*(a-1)**2*(1-3/a))
Ts=131.7
M=1.22089e19/(1.66*sqrt(106.75))
# In units s=1. Legs 0..3 are (12)(34). All crossings counted per signed event.
def invariant(labels,n,m):
    counts=(sum(labels[:2]),sum(labels[2:4]))
    def pair(k):return F(1,k*(k-1))
    if counts==(2,2):return pair(n)*pair(n+1)
    if counts==(0,0):return pair(m)*pair(m+1)
    if sum(counts)==3:return pair(n)/((n+1)*m)
    if sum(counts)==1:return pair(m)/((m+1)*n)
    if counts!=(1,1):return pair(n)*pair(m)
    A=lambda k:F(1,2*k*(k*k-1))
    B=lambda k:F(1,k*(k+1))
    return 4*A(n)*A(m)+A(n)*B(m)+A(m)*B(n)+B(n)*B(m)
def coef(N,verbose=False):
    # Phi_n(s)=s^(n-2)/(pi^(2n-3)*den(n))
    def den(n):return 2*4**(2*n-3)*factorial(n-1)*factorial(n-2)
    tot=0
    for n in range(2,N-1):
        m=N-n
        t=sum(invariant(v,n,m) for v in product((0,1),repeat=N) if sum(v)==n)
        y=72*t*F(den(N),den(n)*den(m)*4**N)
        tot+=y
        if verbose:out('N n sum coeff_without_pi',N,n,str(t),str(y))
    if verbose:out('total and pi exponent',str(tot),3-2*N)
    return float(tot)*pi**(3-2*N)
C6,C7=coef(6),coef(7)
def terms(t): # t=Tc/Ts
    return C6*(7-9*t*t+2*t**9)/252 if t<1 else 0., C7/9
def scale(t,extra=0):
    return (165+72*extra)/12*M*Ts**9*sum(terms(t))
def reverse(tau,extra=0):
    return (1-17*(1-c)/(165+72*extra))*(-expm1(-tau))
def depth(R,u=mn/mp,extra=0):
    r=(c*R-u)/(R-u)
    return -log(1-r/reverse(100.,extra))
def eqrate(T,tc,L):
    return (165/12)*M*T**7*(C6*max(0.,T*T-tc*tc)/4+C7*T*T)/L**10
if __name__=='__main__':
    out('bulk x,s2,omega,ratio of Tc to v',a,3*(a-1),b,sqrt(12))
    for N in (6,7):out('classical rate',N,coef(N,True))
    out('incoherent floor fraction',C7/9/sum(terms(0)))
    for t in [0,.25,.5,.75,1,1.5]:
        I,J=terms(t)
        check=quad(lambda x:C6*x**6*max(x*x-t*t,0.)/4+C7*x**8,0,1,points=[min(t,1)],epsabs=1e-20)[0]
        assert abs(check/(I+J)-1)<1e-10
        out('Tc/Ts coherent real-S depth coefficient',t,I,J,scale(t))
        for L in [2000.,4000.,8000.]:
            T=brentq(lambda temp:eqrate(temp,t*Ts,L)-1,1,10000)
            out('supplied cutoff T_rate depth r',L,T,scale(t)/L**10,reverse(scale(t)/L**10))
    for extra in (0,1):
        for name,u in [('marginal',mn/mp),('changed',b*mn/mp)]:
            for R in [5.26,5.36,5.46]:
                tau=depth(R,u,extra)
                out('inverse only extra branch R required depth; cutoff at Tc/Ts .5 and 1',
                    extra,name,R,tau,*[(scale(t,extra)/tau)**.1 for t in [.5,1]])
    # Number of optical depths accumulated above the sphaleron switch.
    for ratio in [1.1,1.5,2.]:
        for t in [.5,1.]:
            g=(148+17*c)/165
            ahead=g*depth(5.36)*(ratio**9*scale(t/ratio)/scale(t)-1)
            out('inferred history Ti/Ts Tc/Ts optical loss',ratio,t,ahead)
    out('depth endpoints 0466 corrected w mass fixed',depth(5.26,b*mn/mp),depth(5.46,b*mn/mp))
    out('dimensionless rate shape inverse limits',sum(terms(0)),sum(terms(1)))
    from scipy.special import k1
    # fraction of instant collision density above the EFT energy at Ts
    for N in (6,7):
        def weight(y):return y**(2*N-2)*k1(y)
        norm=quad(weight,0,np.inf)[0]
        for L in (2000.,3163.,4000.):
            out('N cutoff high-s tail at Ts',N,L,quad(weight,L/Ts,np.inf)[0]/norm)
