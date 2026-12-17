from late import *
from scipy.integrate import solve_ivp

def evolve(w,u,ref,fine=False):
    degrees,temp=eos(n=8001 if fine else 4001)
    x=w**.25 if w else 1.
    m=2 if w else 1
    roots=[1.,x][:m]
    qa=120/x
    A=u/gh**(1/3)
    init=[]
    for r in roots:
        b=nu/degrees(temp(qa*r))[0]
        init.extend([1-b,b])
    def system(N,y,observe=False):
        q=qa*exp(-N)
        R=A
        s=[]
        for i,r in enumerate(roots):
            p=q*r
            t=temp(p*max(y[2*i],.05)**(1/3),True)
            n=p*(max(y[2*i+1],.01)/nu)**(1/3)
            g,rho=degrees(t)
            R+=(rho-nu)*(t/q)**4+nu*(n/q)**4
            s.append((t,n,p,min(1.,max(0.,(g-nu-2)/3.5))))
        H=q*q*sqrt(R/10.75)
        if observe:return s
        dy=[]
        for t,n,p,f in s:
            J=.75*nu*(t-n)*(t+n)*(t*t+n*n)/p**3*f*t**5/(ref**3*H)
            dy.extend([-J/t,J/n])
        return dy
    end=log(qa/.012)
    sol=solve_ivp(system,(0,end),init,method='Radau',atol=1e-10 if fine else 2e-8,
                  rtol=1e-8 if fine else 1e-6,max_step=.07 if fine else .16)
    assert sol.success and sol.y[::2].min()>.05 and sol.y[1::2].min()>.01
    y=sol.y[:,-1]
    S=system(end,y,True)
    t,n,p,_=S[0]
    nv=cy*nu/2*(n/t)**4
    assert all(y[2*i]+y[2*i+1]>=1-1e-7 for i in range(m))
    if not w:return nv
    g,h,_,_=S[1]
    ax=cy*A/2*(p/t)**4
    mi=cy/2*(2*(g/t)**4+nu*(h/t)**4)
    return [ax+mi,ax,mi,nv-3.044,ax+mi+nv-3.044,y[0]+y[1]-1,y[2]+y[3]-1]

if __name__=='__main__':
    ref=brentq(lambda a:evolve(0,0,a,True)-3.044,.5,5.,xtol=1e-6)
    print('reference_MeV %.8f'%ref)
    print('w fine extra axion mirror Nv_change net Sv_gain Sm_gain')
    for w in [1e-6,.0032,.004,.02]:
        for f in [False,True]:
            v=evolve(w,.0094,ref,f)
            print(w,f,*['%.8g'%i for i in v],flush=True)
            if f:assert abs(v[0]-coarse)<1e-4
            coarse=v[0]
