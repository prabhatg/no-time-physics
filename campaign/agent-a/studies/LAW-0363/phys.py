"""Finite-window scalar cavity audit. No sampled detector values or hidden clock fits."""
from math import pi,sqrt,sin,sinh,acos,exp
from scipy.integrate import quad
from scipy.optimize import brentq

h=1/6
width=1/12
err=1.e-5
drift=.002
Ks=(0.,-.04,.04,-.25,.25)

def sinc(u):
    return sin(u)/u

def sample(w,j,tri):
    a=w*width/2
    g=sinc(a/2)**2 if tri else sinc(a)
    return g*sinc(a)*sin(w*(h*j+width/2))/w

def direct(w,j,tri):
    def at(t):
        def inj(s):
            drive=2*(1-abs(2*s/width+1)) if tri else 1
            return drive*sin(w*(t-s))/(w*width)
        return quad(inj,-width,0,points=[-width/2])[0]/width
    return quad(at,j*h-width/2,j*h+width/2)[0]

def band(vals,e=err,dr=drift):
    x,y,z=vals
    if abs(y)<=e:return None
    cosines=[(x+z+u*2*e)/(2*(y+v*e)) for u in (-1,1) for v in (-1,1)]
    if min(cosines)<=-1 or max(cosines)>=1:return None
    return (acos(max(cosines))/(h*(1+dr)))**2,(acos(min(cosines))/(h*(1-dr)))**2

def coeff(bands,i,j):
    a,b=bands[i-1],bands[j-1]
    return ((j*j*a[0]-i*i*b[1])/(j*j-i*i),(j*j*a[1]-i*i*b[0])/(j*j-i*i))

def combo(bands):
    # Eliminate both B and n^2 using n^2=1,4,9.
    a,b,c=bands
    return (3*c[0]-8*b[1]+5*a[0])/3,(3*c[1]-8*b[0]+5*a[1])/3

def disjoint(a,b):
    return a[0]>b[1] or b[0]>a[1]

def fmt(a):
    return ' '.join('%.7f'%x for x in a)

def modes(s,tri,rival,dr=drift):
    global errmax
    bb=[]
    for n in [1,2,3]:
        x=n*n
        w2=(pi*pi*x+s if not rival else x*(pi*pi+(5-x)*s/4))
        w=sqrt(w2)
        assert w*h<pi
        ys=[]
        for j in [1,2,3]:
            v=sample(w,j,tri)
            errmax=max(errmax,abs(v-direct(w,j,tri)))
            ys.append(v)
        b=band(ys)
        assert b is not None and b[0]<=w2<=b[1]
        assert band([0,0,0]) is None
        # Worst interval returned for any noisy readings, centered on ideal simulation
        worst=band(ys,2*err,dr)
        assert worst is not None
        bb.append(worst)
    return bb

def radius(r,K):
    if K==0:return r
    a=sqrt(abs(K))
    f=sin if K>0 else sinh
    return f(r*a)/a

def vol(t,K):
    return 8*pi*quad(lambda r:(t/2-r)*radius(r,K)**2,0,t/2)[0]

if __name__=='__main__':
    errmax=0.
    print('launch K conformal_B layer_B disjoint_B layer_mode3_test quartic_mode3_test disjoint_mode3')
    for tri in (False,True):
        c=modes(0.,tri,False)
        for K in Ks:
            s=2*K
            l=modes(s,tri,False)
            q=modes(s,tri,True)
            assert max(abs(l[j][i]-q[j][i]) for j in (0,1) for i in (0,1))<1.e-10
            C=coeff(c,1,2)
            L=coeff(l,1,2)
            Q=combo(q)
            T=combo(l)
            assert L[0]<=s<=L[1] and T[0]<=0<=T[1] and Q[0]<=-10*s<=Q[1]
            print(int(tri),K,fmt(C),fmt(L),int(disjoint(C,L)),fmt(T),fmt(Q),int(disjoint(T,Q)))
    print('shared drift, launch K conformal_B layer_B disjoint_B layer_mode3_test quartic_mode3_test disjoint_mode3')
    def shared(nums):
        tmp=[x/(1+sign*drift)**2 for x in nums for sign in (-1,1)]
        return min(tmp),max(tmp)
    for tri in (False,True):
        c=modes(0.,tri,False,0)
        for K in Ks:
            l=modes(2*K,tri,False,0)
            q=modes(2*K,tri,True,0)
            C=shared(coeff(c,1,2))
            L=shared(coeff(l,1,2))
            Q=shared(combo(q))
            T=shared(combo(l))
            print(int(tri),K,fmt(C),fmt(L),int(disjoint(C,L)),fmt(T),fmt(Q),int(disjoint(T,Q)))
    print('integral error below 1e-10',errmax<1.e-10)
    assert errmax<1.e-10
    print('K span mean_count flat_duration_bias_percent curved_relative_percent_bound tail_bound')
    rho=2.e9
    for K in Ks:
        for t in (h,2.):
            mu=rho*vol(t,K)
            f=(vol(t,K)/vol(t,0))**.25
            # Relative bound for count about expectation. Invert monotonically.
            delta=sqrt(3*6/mu)
            assert delta<1
            times=[brentq(lambda u:vol(u,K)-vol(t,K)*(1+q*delta),0,3) for q in [-1,1]]
            print(K,t,fmt([mu,100*(f-1),100*max(abs(u/t-1) for u in times),2*exp(-6)]))
            a=1.01
            assert abs(rho/a**4*vol(t*a,K/a**2)/mu-1)<1.e-12
    print('radar delay, true radius, fractional enclosed deficit for count at K=0')
    delay=.002
    print(delay,1-delay/2,1-vol(2-delay,0)/vol(2,0))
    # Exploratory massive mediator, static curvature profile of known Laplace eigenvalue.
    print('q/M R=constant-normalized shift direct mediated')
    for r in (0.,.5,1.,2.):
        print(fmt((r,1.,1/(1+r*r))))
    print('normalized independent Gaussian read noise, per-mode coherent excitation bound')
    from scipy.special import ndtri
    z=ndtri(1-.01/18)
    for n in (1,2,3):
        w=sqrt(n*n*pi*pi-.5)
        A=sinc(w*width/2)
        print(n,fmt((z,(z*A/(2*w*err))**2)))
