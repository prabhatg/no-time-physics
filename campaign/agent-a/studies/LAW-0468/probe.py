"""Leading coherent and linearized inclusive neutron strengths in the transparent limit."""
from states import *
from scipy.special import spherical_jn
from scipy.linalg import eig_banded,cholesky_banded

def probe(q,k,h,L,cap):
    r,u,z,w,E=state(q,k,h,L)
    f,s=u/r,z/r
    W=2.4+2*w
    n=len(u)
    O=2*pi*h*(z@z)
    amp=2*pi*h*((u*u*s)@np.sinc(W*r/pi))
    coherent=W**2/(4*pi)*amp**2
    strength=np.zeros(4)
    for l in range(cap+1):
        m=1/h**2
        lm=2*m+1.5-2*f**2+1.5*f**4-s*s-w*w+l*(l+1)/r**2
        ls=2*m+1-f*f+s*s+l*(l+1)/r**2
        if l==0:
            R=np.r_[np.sqrt(m*u[1:]/u[:-1]),0.]
            T=-m/R[:-1]
        else:
            R,t=cholesky_banded(np.array([lm,np.r_[np.full(n-1,-m),0]]),lower=True)
            T=t[:-1]
        assert max(abs(R**2+np.r_[0,T*T]-lm))<1.e-4
        # Order (a_i, (R y)_i, d_i) with R.T R = Lminus
        M=np.zeros((4,3*n))
        M[0,::3]=lm-4*f**2+6*f**4+4*w*w
        M[0,1::3]=R**2+np.r_[T*T,0]
        M[0,2::3]=ls
        M[1,::3]=-2*w*R
        M[2,1:-2:3]=-2*w*T
        M[2,::3]=-2*f*s
        M[3,:-3:3]=M[3,2:-3:3]=-m
        M[3,1:-3:3]=T*R[1:]
        val,VV=eig_banded(M,lower=True,select='v',select_range=(-2.,W*W))
        if not len(val):continue
        # Exclude redundant phase coordinate and centre motion
        if l<=1:
            assert abs(val[0])<.0005
            val,VV=val[1:],VV[:,1:]
        if not len(val):continue
        assert val[0]>1e-5
        nu=np.sqrt(val)
        a,t,d=VV[::3],VV[1::3],VV[2::3]
        y=(R[:,None]*t-2*w*a)
        y[1:]+=T[:,None]*t[:-1]
        y/=val
        if l==0:
            res=4*pi*h*(d.T@z)**2
            out('O first frequency residue static susceptibility',O,nu[0],res[0],sum(res/val))
        p=W-nu
        j=spherical_jn(l,p[:,None]*r)
        for sign in [1,-1]:
            src=(f*s)[:,None]*(a-sign*nu*y)+.5*(f*f)[:,None]*d
            ff=np.sum(j.T*r[:,None]*src,axis=0)
            weight=h*(2*l+1)*.5*p*p*ff**2/nu
            if sign==1:
                strength[0]+=sum(weight)
                strength[1]+=sum(weight[nu<sqrt(1.5)-w])
                if l>cap-6:strength[2]+=sum(weight)
            else:strength[3]+=sum(weight)
    assert strength[2]<1.e-4*strength[0]
    out('W coherent coefficient one mode sum below charged threshold tail opposite sign',W,coherent,*strength)
    rho=131.7/(2*sqrt(12))/(.93956542194/2.4)
    total=strength[0]+rho**2*coherent
    rate=8.72e-15*total/10.3122*1284000/(E*rho**2*.93956542194/2.4)
    out('illustrative strength water year',total,rate)
    return total

if __name__=='__main__':
    for q in [2153.8051,3000,10000]:
        for k in 'AB':
            for h,L,cap in [(.2,28,44),(.125,32,48),(.09,34,54)]:
                out(q,k,h,L,cap)
                probe(q,k,h,L,cap)
