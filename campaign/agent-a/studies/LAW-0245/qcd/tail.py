from ripple import *
def hull(P,h):
    a=P(Polynomial([0,h])).coef
    n=len(a)-1
    z=[sum(a[j]*(comb(i,j)/comb(n,j)) for j in range(i+1)) for i in range(n+1)]
    return min(z),max(z)
def bound(row,n,q,start=3):
    m,ri,Fi,p0,v0,k,s,C,dF,q_i,V_i=row
    u_end=n[-1]
    I=J=0.
    limits=[]
    for j in range(start,len(n)-1):
        h=(n[j+1]-n[j])/32
        for a in n[j]+np.arange(32)*h:
            f=Polynomial(q.c[::-1,j]).deriv()(Polynomial([a-n[j],1]))
            g=f.deriv()+(f-4)*f
            D=g.deriv()+(f-3)*g
            fl,fh=hull(f,h)
            G=max(map(abs,hull(g,h)))
            d=max(map(abs,hull(D,h)))
            F=max(abs(fl),abs(fh))
            limits.append((fl,fh,G,d))
            r=np.exp(q(a)-4*a)
            rb=np.exp(q(a+h)-4*(a+h))
            K=.5*G+d*.001
            # |c| <= r K, |d| <= 1.01 r d, |h'| <= 3r+L/2
            coef=(4.5+2.02*(K+1.01*d*.003))/(2*.99*.99)
            I+=h*(coef*np.sqrt(r)+4*k*np.exp(-1.5*a)/np.sqrt(rb))
            J+=h*np.exp(1.5*(a+h))*1.1*(1.001*d+.5*F*G)*r**1.5/k
    l=np.array(limits)
    out('bounds fmin fmax G D I J',l[:,0].min(),*l[:,1:].max(axis=0),I,J)
    return I,J
if __name__=='__main__':
    for row in states:
        n,q=fit(row)
        bound(row,n,q,1)
        I,J=bound(row,n,q)
        pts=np.delete(n,6)
        qr=PPoly.from_bernstein_basis(BPoly.from_derivatives(pts,np.c_[q(pts),q(pts,1),q(pts,2)]))
        bound(row,pts,qr)
        m,ri,Fi,p0,v0,k,s,C,dF,q_i,V_i=row
        a=.02 if m<10 else .12
        u=.02 if m<10 else .096
        amps=[0,a,-a,u]
        phases=[0,np.pi/2,np.pi/2,0]
        _,Y,V=integrate(row,n,q,amps,phases,[1]*4)
        def rhs(x,v):
            y,v=v.reshape(2,-1)
            r=np.exp(q(x)-4*x)
            f=q(x,1)
            h=(np.sqrt(v*v+(1+y)*(4*r+y*y))-v)/(2*(1+y))
            return np.r_[v/h,(r*f-y)/h-3*v]
        def shoot(tol):
            z=solve_ivp(rhs,(n[1],n[3]),np.r_[Y,V],rtol=tol,atol=1e-21,method='DOP853')
            assert z.success
            y,v=z.y[:,-1].reshape(2,-1)
            x=n[3]
            r=np.exp(q(x)-4*x)
            f=q(x,1)
            h=(np.sqrt(v*v+(1+y)*(4*r+y*y))-v)/(2*(1+y))
            w=y-r*f
            t=v-h*r*(q(x,2)+f*(f-4))
            return np.exp(1.5*x)/k*np.sqrt(w*w+t*t+3*h*w*t)
        amp=shoot(5e-11)
        amp2=shoot(2e-12)
        out('max difference at 60',max(abs(amp-amp2)))
        assert max(abs(amp-amp2))<1e-6
        r=np.exp(q(n[-1])-4*n[-1])
        late=4.5*r*np.exp(1.5*n[-1])/k
        correction=.51*r**1.5*np.exp(1.5*n[-1])/k
        for a,p,t in zip(amps,phases,amp2):
            lower=max(0,(t*np.exp(-I)-J)*.99998-late-correction)
            upper=(t+J)*np.exp(I)*1.00002+late+correction
            out('m A phase Q60 lower upper',m,a,p,t,lower,upper)
            assert upper<2
