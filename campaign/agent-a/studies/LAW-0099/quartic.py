"""Independent high precision test of the proposed higher-order stabilization."""
import mpmath as mp
mp.mp.dps=75
def value(S,u,d):
    r=sum(abs(s)**2 for s in S);y=1+2*u.real
    K=-3*mp.log(y)-mp.mpf('.75')*abs(u)**4+r/y+abs(u)**2*(r-d*r*r)
    W=1+sum(s*s for s in S)/2
    z=1/y+abs(u)**2*(1-2*d*r)
    b=-1/y**2+u.conjugate()*(1-2*d*r)
    # Direct metric in the three-complex-field sample
    G=mp.matrix(3);F=mp.matrix(3,1)
    for i,s in enumerate(S):
        F[i]=s+z*s.conjugate()*W
        for j,t in enumerate(S):
            G[i,j]=z*(i==j)-2*d*abs(u)**2*s*t.conjugate()
        G[i,2]=b*s;G[2,i]=G[i,2].conjugate()
    G[2,2]=3/y**2-3*abs(u)**2+2*r/y**3+r-d*r*r
    F[2]=W*(-3/y-mp.mpf('1.5')*u.conjugate()*abs(u)**2-r/y**2+u.conjugate()*(r-d*r*r))
    return mp.exp(K)*((F.T*mp.lu_solve(G,F.conjugate()))[0].real-3*abs(W)**2)
for d in [0,2]:
    for h in [mp.mpf('1e-4'),mp.mpf('1e-8')]:
        errors=[];actual=[]
        for j in range(9):
            for k in range(9):
                theta=mp.pi*j/16;delta=mp.pi*k/8
                z=[mp.cos(theta),mp.sin(theta)*mp.exp(mp.j*delta)]
                t=sum(s*s for s in z)
                for v in [(2-t)/3,mp.mpc('.1','-.4'),mp.mpc(0)]:
                    c=value([s*h for s in z],v*h*h,d)/h**4
                    pred=d+5*t.real/3+3*abs(v-(2-t)/3)**2
                    errors.append(abs(c-pred));actual.append(c)
        print('d h count min max_error',d,h,len(actual),mp.nstr(min(actual),15),mp.nstr(max(errors),8))
        assert max(errors)<50*h*h
