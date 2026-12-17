"""Projection to the complete three-event poset distribution."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from functools import lru_cache
@lru_cache(None)
def nodes(n):
    x,w=leggauss(n)
    return (x+1)/2,w/2
def laws(a,u,n):
    k=u/((1+u)*a*(1-a));W=1+2*a*(1-a)*u
    x,w=nodes(n)
    def wing(t):
        s=t*x
        prob=6*t*s*(1-(1-u*(1-t)/t)*s)*w/W
        # Past endpoint subdiamonds are flat in a left wing, future ones include the lens.
        F=s*s/W
        G=((1-s)**2+2*k*(t-s)**2*(1-t)**2/(1-s-k*(t-s)*(1-t)))/W
        return np.array([prob.sum(),prob@F/3,prob@G/3,prob@(F*F)/15,prob@(G*G)/15,prob@(F*G)/90])
    mass,c,d,P,R,M=wing(a)+wing(1-a)[[0,2,1,4,3,5]]
    assert abs(mass-1)<1e-13 and abs(c-d)<1e-13
    chain=6*M
    high=3*(P-2*M);low=3*(R-2*M)
    one=3*c-2*(high+low)-3*chain
    return np.array([1-chain-high-low-one,one,high,low,chain])
def matrices(a,u,n):
    h=1e-17
    table=np.array([laws(a,u,n),laws(a+1j*h,u,n).imag/h,laws(a,u+1j*h,n).imag/h])
    assert min(table[0])>0
    def fisher(x):
        d=x[1:]
        return (d/x[0])@d.T
    pair=table.copy()
    pair[:,2]+=pair[:,3]
    return fisher(table),fisher(pair[:,[0,1,2,4]])
from flint import arb as A,fmpq as Q,ctx
ctx.prec=200
from flint import arb_series as S
from itertools import product, combinations
ctx.cap=3
def free(l):
    c=S([1,-l*l/2,l**4/24]); s=S([l,-l**3/6,l**5/120])
    return c,s,S([0,-l,l**3/6]),c
def box(w,k):
    if not w:
        return S([1]),S([0]),S([-k]),S([1])
    K=S([k/w,1]).sqrt()
    c=(K*w).cos(); s=(K*w).sin()
    return c,s/K,-s*K,c
def mm(m,n):
    a,b,c,d=m;e,f,g,h=n
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def cell(alpha,w,k):
    l=alpha-w/2;r=1-alpha-w/2
    f,D,g,h=mm(free(r),mm(box(w,k),free(l)))
    assert D[0]>0
    vol=-6*D[1]/D[0]
    c=12*D[2]/(vol**2*D[0])
    L,R=f[0]/D[0],h[0]/D[0]
    b,bb=vol.sqrt()*L,vol.sqrt()*R
    return b,bb,c,vol,L,R,D[0],l,r
from math import sqrt
from scipy.optimize import brentq
def out(*xs):
    print(*(f'{float(z):.9g}' if isinstance(z,(A,float,np.floating)) else z for z in xs))
def joint(a,u,n):
    s=a*(1-a);d=1-2*a
    w=1+2*s*u
    J=np.array([[0,0,1],[-2*(1+u),2*(1+u),-d*(1+u)/s]])
    h=np.array([4-4*s*(1+u)/w,4*s*(1+u)/w,-2*d/w])
    I=w/(1+w)*np.outer(h,h)+w/3*J.T@matrices(a,u,n)[0]@J
    return I[:2,:2]-np.outer(I[:2,2],I[2,:2])/I[2,2]
def fisher():
    print('alpha u Jxx Jxy Jyy corr sd_x*sqrt(lambda) sd_y*sqrt(lambda)')
    for a,u in product([1/3,.4,.5,2/3],[.25,.5,1.5]):
        I=joint(a,u,96)
        assert np.max(abs(I-joint(a,u,48)))<1e-10
        assert np.linalg.det(I)>0
        C=np.linalg.inv(I)
        x,y=np.sqrt(np.diag(C))
        out(a,u,I[0,0],I[0,1],I[1,1],C[0,1]/(x*y),x,y)
def timing():
    print('tips mode delta changed_T changed_D relative_D_error alpha u')
    for j in [1,5,10]:
        for label,sign in [('translate',-1),('expand',1)]:
            t=A(j)/1000
            L=A('.5')+sign*t; R=A('.5')+t; T=L+R
            a=L/T; k=4*T/3; p=k*a*(1-a);u=p/(1-p)
            D=2*T*(a*(1-a)*(1+u)).sqrt()
            out(label,t,T,D,D/A('1.5').sqrt()-1,a,u)
    print('symmetric box tip jitter, conservative joint errors from geometric drift and counting')
    for j in [1,5,10]:
        t=A(j)/1000
        ratio=lambda T:T*(A(2)/(3-T)).sqrt()
        time=(1+2*t)*A('1.000705')-1
        distance=max(ratio(1+2*t)*A('1.00687')-1,1-ratio(1-2*t)*A('.99313'))
        out(t,time,distance,time<A('.01'),distance<A('.01'))
    print('angles in pi/12, delta, naive radius and absolute angle errors, asynchronous errors')
    f=lambda x:(1-x)**2*(1+2*x)/(1+x)**2
    def chord(i,j,a,b):
        U=(sqrt(2)+a)**2-1;V=(sqrt(2)+b)**2-1
        g=4*np.sin(np.pi*(i-j)/24)**2-(a-b)**2
        assert g>0
        z=(U+V+g-sqrt((U+V+g)**2-4*U*V))/2
        H=lambda z:z*z*(1+2*(U-z)*(V-z)/(U*V-z*z))
        m=H(z)
        beta=brentq(lambda t:f(t)-m/U**2,0,1,xtol=1e-15)
        q=brentq(lambda w:H(w)-m,0,min(U,V),xtol=1e-15)
        # Q follows P at rest after .2 time units. Recover elapsed difference by counts.
        X=(sqrt(2)+a-.2)**2-1
        Y=(sqrt(2)+b-.2)**2-1
        dt=(V-U+X-Y)/.4
        assert min(X,Y)>0 and abs(dt-(b-a))<1e-13
        return beta/sqrt(1-beta**2),sqrt((U-q)*(V-q)/q+dt**2)/2
    for j,k in [(4,12),(6,15),(1,2),(6,12)]:
        for t in [.001,.005,.01]:
            vals=[]
            for a,b,c in zip(chord(0,j,0,t),chord(0,k,0,-t),chord(j,k,t,-t)):
                g=(a+b+c)*(a+b-c)*(b+c-a)*(a+c-b)
                if g<=0:vals.extend(['invalid','invalid'])
                else:
                    m=2*a*b*c/sqrt(g)
                    theta=2*np.arcsin(min(1,a/m))
                    vals.extend([abs(m-1),abs(theta-j*np.pi/12)])
            assert max(vals[-2:])<1e-10
            out(j,k,t,*vals[:2],'both <1e-10')
def adaptive():
    T=[]
    for a,w,k in list(product(['.4','.5','.6'],['.01','.1','.25'],['1','2']))+[('.45','.05','.8')]:
        b,c,p,W,L,R,D,l,r=cell(A(a),A(w),A(k))
        assert min(l,r)/W.sqrt()>A('.192')
        T.append((('center' if a=='.5' else ('other' if a=='.45' else 'mirror'),w,k),a,b-c,p))
    gap=min(abs(p-y) for (i,a,d,p),(j,h,e,y) in combinations(T,2) if i!=j)
    orient=min(abs(d) for i,a,d,p in T if i[0]=='mirror')
    for (i,a,d,p),(j,h,e,y) in combinations(T,2):
        if i==j:assert d*e<0 and (p-y).contains(0)
    out('minimum gap, orientation',gap,orient)
    print('power m pair_radius b_radius templates_with_unambiguous_class templates_resolved all_solved')
    for k in [6,9,11,12,15,18]:
        m=10**k//2
        ep=(A(800).log()/(2*(m//2))).sqrt()
        delta=((A(400)*m).log()/(m-1)).sqrt()
        eta=(A(2400).log()/(2*m)).sqrt()
        e=sum(A(v)/81/A('.8')**3*(eta+delta/(2*(A(s)-delta))) for v,s in zip([31250,31250,15625],['.048','.144','.192']))
        n=0;sol=0
        for i,a,d,p in T:
            if min(abs(p-y) for j,h,t,y in T if i!=j)>2*ep:
                n+=1
                if i[0]!='mirror' or abs(d)>2*e:sol+=1
        out(k,m,ep,e,n,sol,sol==len(T))
fisher();timing();adaptive()
