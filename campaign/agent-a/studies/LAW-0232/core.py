from evolve import m,p,r,state
s=m.mpf('13.1779289617')
t=s/r
A=t/(t-s)
B=A-1
def center(C):
 def Y(z,v):
    k=m.sqrt(z)
    return -3*C*(1-(1+k)*m.exp(-k)*(m.sinh(k*v)/(k*v) if v else 1))/z
 def potential(v):
    return C*(v*v-3)/2+4*(A*Y(s,v)+B*Y(t,v))/3
 pc=potential(1)-potential(0)
 D=3*C-4*(3*C+t*Y(t,0))/3
 T=6*C
 a=[];b=[];diff=[];vol=[];e2=[]
 for sign in [1,-1]:
    # hub minus i. Hub residues 0 and -1
    u=-2*A*(sign*Y(s,0)+Y(t,0))/3
    v=-2*A*(sign*(3*C+s*Y(s,0))/s+(3*C+t*Y(t,0))/t)/3
    a.append(2*u)
    b.append(-u+v/3)
    diff.append(2*((a[-1]-b[-1])*D-b[-1]*T))
    vol.append(-a[-1]-3*b[-1])
    e2.append(3*a[-1]*b[-1]+3*b[-1]**2)
    assert abs(3*s*(a[-1]+3*b[-1])+T*(int(sign==1)/p-1))<m.mpf('1e-55')
 avg=T*(1-3*pc)+T*(vol[0]*(1-p)-vol[1]*p)-4*p*s*sum(e2)
 Rc=avg+p*sum(diff)
 series=[Rc-q for q in diff]
 # Exact local center equations for an illustrative central lapse from leading order
 def exact(scale):
    U=[1+scale*v for v in a]
    def solve(y,z):
        V=[y,z]
        R=p*s/r*sum(j**-3+3/(i*j*j)-4 for i,j in zip(U,V))
        d=p*s/r*sum(j**-3-1 for j in V)-R/2
        L=[3*s*(i+3*j-4) for i,j in zip(U,V)]
        L[0]+=T*(1-3*pc)/p
        return [u-j*j*R+2*j*(i-j)*d for u,i,j in zip(L,U,V)],L,R,d
    V=m.findroot(lambda y,z:solve(y,z)[0],(1+b[0],1+b[1]))
    g,L,R,d=solve(*V)
    assert max(map(abs,g)) < m.mpf('1e-40')
    return L,R,d
 L,R,d=exact(1)
 print('C pc/rho max_strain deltaDhub/3C',*[float(v) for v in (C,pc,max(map(abs,a+b)),(d-D)/(3*C))])
 print('relative trace corrections series, local, lapse variation (factor .5)',*[float(u/T-1) for u in series+L+exact(m.mpf('.5'))[0]])
 print('relative truncation',float(max(abs(u-v)/T for u,v in zip(series,L))))
for k in [9,8,7,6,5,4]:center(m.mpf(10)**(-k))
e=state(m.mpf('.0001'),m.mpf(1),4)
x,u,v,N,H,R,L,Z=e[:8]
d=x-R/2
print('nonstatic residual',float(L-R/u**2+2/u*(1/N-1/u)*d))
