"""Independent discretizations of the mean Volterra inverse and continuum repair."""
from bulk import scale,kernel,gl,measures,limit,np
from scipy.integrate import solve_ivp
from scipy.interpolate import BarycentricInterpolator
def resolvent(i,n,k,o,L=None,weight=True):
    # Chebyshev-Lobatto interpolation, integration ends at each observation node
    x=(np.cos(np.arange(o+1)*np.pi/o)-1)/2
    w=(-1.)**np.arange(o+1);w[[0,-1]]*=.5
    t=x[:,None]
    u,b=gl(o+3)
    T=(1+t)*u
    s=t-T
    src=(1+x)**n
    if L is not None:
        Z=kernel(i,t,T,k,L,True,o+6)/L**4
        rhs=L**2*np.sqrt(6)/4*src
    else:
        Z=T*np.sinc(k*T/np.pi)*scale(i,s)**3/scale(i,t)
        if not weight:
            v,d=gl(30)
            W=scale(i,s[...,None]+v*T[...,None])**4@(6*d*v*(1-v))
            Z*=scale(i,t)*scale(i,s)/np.sqrt(W)
        a=scale(i,x)
        V=2*[0,.72*a**3,0,-.5][i]/a**3
    basis=BarycentricInterpolator(x,np.eye(len(x)),wi=w)(s)
    P=np.einsum('ij,ijk->ik',Z*(1+t)*b,basis)
    if L is None:
        rhs=P@src
        P=-P*V
    return np.linalg.solve(np.eye(len(x))-P.astype(float),rhs)[0]
def ode(i,n,k):
    def eq(t,y):
        a=scale(i,t)
        return [y[1],a**3*(1+t)**n-(k*k+2*[0,.72*a**3,0,-.5][i]/a)*y[0]]
    return solve_ivp(eq,(-1,0),[0.,0.],rtol=2e-12,atol=1e-15,method='DOP853').y[0,-1]
if __name__=='__main__':
    # Fixed independent simulation summaries. No fitted scale.
    mc=[[(.008216207126,.00002465906),(.1313647917,.0004049641),(.07332785861,.00006203236)],
        [(.004177086273,.00001781225),(.07245417903,.0003068692),(.06519369,.00003880745)]]
    print('finite L=.30 ell=.15 n=6 k=0 P DP inverse z_P z_DP z_inverse')
    for i,row in zip([0,2],mc):
        q=resolvent(i,6,0,48,.30)
        assert abs(q-resolvent(i,6,0,32,.30))<1e-10
        vals=[*measures(i,.3,.15,6,0,48),q]
        z=[(a-m)/s for a,(m,s) in zip(vals,row)]
        assert max(map(abs,z))<5
        print(i,*('%.9g'%a for a in vals),*('%.4f'%a for a in z))
    print('i n k direct unweighted_volterra corrected independent_ode')
    for i in range(4):
        for n,k in [(6,0),(8,4)]:
            q=resolvent(i,n,k,36)
            exact=ode(i,n,k)
            assert abs(q-exact)<1e-11
            print(i,n,k,*('%.10f'%a for a in (limit(i,n,k)[0],resolvent(i,n,k,36,weight=False),q,exact)))
