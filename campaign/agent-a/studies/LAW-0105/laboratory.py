"""Static radial geometry, clocks, recoil and finite-precision transport inference."""
import numpy as np,csv
from scipy.integrate import quad,solve_ivp
from scipy.stats import norm
from scipy.optimize import linprog
from scipy.sparse import eye,vstack,hstack,csr_matrix
from math import pi,sin,cos,log,acos,sqrt

def gravity():
    s=11/13
    a=acos(s)
    R=sin(a)/a
    M=(1-s*s)*R/2
    rho=3*M/(4*pi*R**3)
    def star(x):return (3*s-cos(a*x))/(3*s-1)
    def support(x):return a*sin(a*x)/((3*s-1)*star(x))
    def tov(r,y):
        m,p,N,l,t=y
        u=1/sqrt(1-2*m/r)
        h=(m+4*pi*r**3*p)/(r*(r-2*m))
        return [4*pi*r*r*rho,-(rho+p)*h,N*h,u,2*u/N]
    # start just outside the center with the regular series
    eps=1e-7
    sol=solve_ivp(tov,(eps,R),[4*pi*rho*eps**3/3,rho*(1-s)/(3*s-1),1,eps,2*eps],
                  rtol=1.e-12,atol=1.e-14,method='DOP853',dense_output=True,max_step=.01)
    assert sol.success
    x=np.linspace(0,1,257)[1:]
    r=np.sin(a*x)/a
    m,p,N,l,t=sol.sol(r)
    err=max(np.max(abs(l-x)),np.max(abs(N-np.array(list(map(star,x))))),abs(m[-1]-M),
            abs(t[-1]-quad(lambda z:2/star(z),0,1)[0]),abs(p[-1]))
    print('R M rho pressure lapse proper radar TOV error',R,M,rho,p[-1],N[-1],l[-1],t[-1],err)
    assert err<1e-10
    np.savetxt('star.csv',np.stack([r,m,p,N,l,t]).T,delimiter=',',header='r,m,p,N,x,radar',comments='')
    with open('labs.csv','w') as file:
        out=csv.writer(file,lineterminator='\n')
        out.writerow('model,x,N,clock1,clock2,accel,radar,out_ratio,in_ratio,photon,receiver_mass,kinetic,support_to_stop,residual,loop_gain'.split(','))
        for model in ['flat','rindler','universal','clocks_only','star']:
            def rate(x):
                if model=='star':return star(x)
                return 1 if model=='flat' else 1+.1*x
            def work(x):return 1 if model=='clocks_only' else rate(x)
            for u in [0,.25,.5,.75,1]:
                n=rate(u)
                a0=support(u) if model=='star' else (0 if model in ['flat','clocks_only'] else .1/n)
                radar=quad(lambda z:2/work(z),0,u)[0]
                # Free two-body emission and absorption. Compare rest mass, not just photon frequency.
                k=(11**2-10**2)/(2*11)
                q=k/work(u)
                mass=sqrt(100+20*q)
                kinetic=10+q-mass
                residual=k-n*q
                # Braking the free absorber into a local store extracts its kinetic energy.
                # Close using a second return channel obeying the clock weights.
                row=[model,u,n,n,1.7*n,a0,radar,1/work(u),work(u),q,mass,kinetic,q,residual,n/work(u)-1]
                if u in [.5,1]:print(*row)
                out.writerow(row)
                assert abs(sqrt(100+k*k)+k-11)<1e-14
    print('laboratory signed gradient comparison in 1e-19 per mm',-9.81e-3/299792458**2*1e19,
          'difference over reported sigma',(-1.28+9.81e-3/299792458**2*1e19)/.27)

def statistics():
    rng=np.random.default_rng(105)
    with open('precision.csv','w') as file:
        out=csv.writer(file,lineterminator='\n')
        out.writerow('edges,per_edge,minimax,lp,one_null,two_uncertain,stderr,threshold,bias,signal,reject,expected'.split(','))
        for L in [1,4,16,64,128,1024]:
            # Optimize increments with fixed sum using only linear inequalities.
            I=eye(L);T=csr_matrix(-np.ones((L,1)));d=log(1.1)
            fit=linprog(np.r_[np.zeros(L),1],A_ub=vstack([hstack([I,T]),hstack([-I,T])]),
                        b_ub=np.zeros(2*L),A_eq=np.r_[np.ones(L),0][None,:],b_eq=[d],bounds=(None,None))
            assert fit.success and abs(fit.fun-d/L)<1.e-10
            budget=.001*L
            # Exact normal sampling distribution of sum of independent sample means.
            se=.02*L/256
            threshold=budget+3*se
            for bias in [0,-budget,budget]:
                for signal in [0,d]:
                    a=rng.normal(signal+bias,se,4096)
                    score=int((abs(a)>threshold).sum())
                    expected=norm.cdf((-threshold-signal-bias)/se)+norm.sf((threshold-signal-bias)/se)
                    out.writerow([L,65536//L,d/L,fit.fun,int(d<=budget),int(d<=2*budget),se,threshold,bias,signal,score,expected])
                    if not bias:print('samples',L,d/L,se,threshold,signal,score,expected)
    print('loop log bound and hidden supply per unit',log(1.01)/3,.01)
if __name__=='__main__':
    gravity()
    statistics()
