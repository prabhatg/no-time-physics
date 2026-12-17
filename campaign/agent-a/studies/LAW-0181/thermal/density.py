from gas import np,pi,expit,fermion,combinations_with_replacement
import z3 as z
def grid(L):
    j=np.array(list(combinations_with_replacement(range(L//2+1),3)))
    a,b,c=j.T
    w=np.where(a==c,1,np.where((a==b)|(b==c),3,6))*np.prod(1+((j>0)&(j<L//2)),axis=1)
    assert w.sum()==L**3
    k=j*(2*pi/L)
    return (4*np.sin(k/2)**2).sum(-1),(np.sin(k)**2).sum(-1),2*w/L**3
def bath(E,w,t,mu):
    def occ(mu):
        return expit(t*(mu-E)),expit(t*(-mu-E))
    def rho(mu):
        p,h=occ(mu)
        return w@(p-h)
    p,h=occ(mu)
    chi=t*(w@(p*(1-p)+h*(1-h)))
    step=1.e-5
    delta=abs(chi-(rho(mu+step)-rho(mu-step))/(2*step))
    assert delta<1.e-7 and chi>0
    return w@(p+h),w@(p-h),chi,delta
print('L m Nt mu total net chi chi/T² md xi_axis md/qmin finite_difference_error')
cache={}
for L in (32,64,128,256):
    d,s,w=grid(L)
    for m in (.1,.001):
        E=fermion(m,d,s)
        invbeta=2*np.sinh(4*np.arcsinh(m/2))**2
        for t in (16,32,64):
            for mu in (0,.05,.2):
                if m==.001 and (mu or t==16):continue
                n,r,chi,delta=bath(E,w,t,mu)
                md=np.sqrt(invbeta*chi)
                cache[L,m,t,mu]=chi
                print(L,m,t,mu,'%.9g %.9g %.9g %.9g %.9g %.9g %.9g %.2g'%(n,r,chi,chi*t*t,md,.5/np.arcsinh(md/2),md/(2*np.sin(pi/L)),delta))
for m in (.1,.001):
    for t in (16,32,64):
        for u in (0,.05,.2):
            if (256,m,t,u) in cache:
                diff=cache[128,m,t,u]/cache[256,m,t,u]-1
                print('refinement',m,t,u,'%.7g'%diff)
                if t==16:assert abs(diff)<.01
print('light benchmark',abs(3*cache[256,.001,64,0]*64**2-1)<.05)
q,g,x,a=z.Reals('q g x a')
def test(name,want,*conds):
    s=z.SolverFor('QF_NRA')
    s.add(*conds)
    assert s.check()==want
    print(name,want)
test('static suppression',z.unsat,q>0,g>0,x>0,a*(g*q+x)==g*q,z.Or(a<=0,a>=1))
test('finite neutral susceptibility',z.unsat,q>0,q<1,2*q*(1-q)<=0)
test('canonical zero mode',z.unsat,q==0,x==q*q,x>0)
test('pair locked',z.sat,q>0,q<1,q-q==0,2*q>0)
# Exploratory refinement after the 6.6% shift in the light check. Direct octant sum.
L=512
k=np.arange(L//2+1)*2*pi/L
r=np.full(len(k),2); r[[0,-1]]=1
dx=4*np.sin(k/2)**2; sx=np.sin(k)**2
dense=0.
for i in range(len(k)):
    E=fermion(.001,dx[i]+dx[:,None]+dx[None,:],sx[i]+sx[:,None]+sx[None,:])
    F=expit(-64*E)
    dense+=r[i]*(r@(F*(1-F))@r)
print('L512 light chi/T² %.10f'%(dense*4*64**3/L**3))
