"""Thickened radial antichain as compressed shadows, with angular and matter marks."""
from source import *
from scipy.stats import sem,poisson
from scipy.linalg import solve_banded
from scipy.optimize import minimize_scalar
rng=np.random.default_rng(32720)
Nref=np.sqrt(1-C)
def solve(r,h,S):
    w=(r[:-1]+r[1:])**2/(4*h)
    # linearly partition exact r^2-weighted element volume over both nodes
    a,b=r[:-1],r[1:]
    V=np.r_[h*(3*a*a+2*a*b+b*b)/12,0]+np.r_[0,h*(a*a+2*a*b+3*b*b)/12]
    k=3*C/(2*R**2)*S*V
    J=np.cumsum(k*0)
    n=np.ones_like(r)
    for i in range(len(w)):
        J[i]=J[i-1]+k[i]*n[i]
        n[i+1]=n[i]+J[i]/w[i]
    J[-1]=J[-2]+k[-1]*n[-1]
    # independent minimization via normal equation
    W=w.copy();diag=(W+np.r_[0,W[:-1]]+k[:-1])
    u=solve_banded((1,1),np.array([np.r_[0,-W[:-1]],diag,np.r_[-W[:-1],0]]),np.r_[np.zeros(len(W)-1),W[-1]*Nref])
    ns=n*Nref/n[-1]
    assert abs(u-ns[:-1]).max()<1e-9
    # exterior impedance terminal condition N_s + R_ext J_s = 1, independent of fixed surface N
    ext=2*(1-Nref)/(C*R)
    return ns[0],J[-1]*Nref/n[-1],n[-1]/(n[-1]+ext*J[-1])
def slice(n):
    r=np.linspace(0,R,n+1);l=R*np.arcsin(np.sqrt(C)*r/R)/np.sqrt(C)
    # consecutive nodes share a random number of distinct future links
    hits=rng.poisson(4000*np.diff(l));assert hits.min()>0
    nodes=rng.permutation(n+1)
    order=np.c_[nodes[:-1],nodes[1:],hits];rng.shuffle(order)
    label=np.zeros_like(r);label[nodes]=r
    adj=[{} for _ in label]
    for a,b,num in order:adj[a][b]=num;adj[b][a]=num
    ix=[label.argmin()];steps=[]
    while len(ix)<=n:
        prev=ix[-2] if len(ix)>1 else -1
        ((j,k),)=[(j,k) for j,k in adj[ix[-1]].items() if j!=prev]
        steps.append(k/4000);ix.append(j)
    u=label[ix]/R;h=np.array(steps)
    f,a,A,B,I,m=fields(u)
    out=[sum(h)]
    for x in [1,-1]:
        S=1+a*(1-x)+2*tang(u,x)
        out.extend(solve(label[ix],h,S))
    out.extend(solve(label[ix],h,np.ones_like(u)))
    return out
rows=[]
for n in [16,64,256]:
    q=np.array([slice(n) for i in range(128)])
    d=np.c_[q,q[:,4]/q[:,1]-1,q[:,6]-q[:,3]]
    rows.append(d)
    print('n length N0 flux0 outside0 N1 flux1 outside1 density N flux outside relative exteriorDelta',n)
    print('mean',*d.mean(0))
    print('SE',*sem(d))
    assert abs(d.mean(0)[0]-10.36748)<.02 and abs(d.mean(0)[-2]+.00402036)<.0001
np.savetxt('slice.dat',np.vstack(rows),fmt='%.13g')
rng=np.random.default_rng(32721)
y0,y1=rows[-1][:,[1,4]].mean(0)
Y=rng.poisson(np.array([y0,.98*y1,.98*y0,y1])*2**20,size=(256,4)).astype(float)
np.savetxt('swap.dat',Y,fmt='%d')
a,b,c,d=Y.T
ratio=np.sqrt((b/a)*(d/c))
print('raw swapped SE',np.mean(b/a),ratio.mean(),sem(ratio))
assert abs(ratio.mean()-.9959796361)<.0003
def aic(g):
    vals=2**20*np.array([y0,.98*(y0+g*(y1-y0)),.98*y0,y0+g*(y1-y0)])
    return -2*poisson.logpmf(Y,vals).sum()
z=minimize_scalar(aic,bounds=(-1,3),method='bounded')
print('fixed energyOnly fitted + penalty slope',aic(1),aic(0),z.fun+2,z.x)
for name,N in [('low',y0),('high',y1)]:
    e=np.array([0,1,2]);beta=2
    p=np.exp(-beta*N*e);p/=p.sum()
    temp=1/np.log(p[0]/p[1])
    print('Gibbs T,TN,uniform product',name,temp,temp*N,.5*N)
# fixed shell RHS redistributions, not identical raw potentials
for flux in [np.array([1.,0,0]),np.array([.2,.8,0]),np.array([.2,.9,0])]:
    j=np.cumsum(flux);print('enclosed, exterior',j[-1],1-.03*j[-1])
# zero-sum rearrangement with two exits to grounded terminals
for rhs in [[1.,0.],[0.,1.]]:
    print('branch flux',*np.linalg.solve([[2.,-1.],[-1.,2.]],rhs))
