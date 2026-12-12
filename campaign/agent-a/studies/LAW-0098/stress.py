from search import L,c,kernel,solve
from scipy.special import kv
from scipy.optimize import root
import numpy as np,json
D=json.load(open('candidate64.json'))
a,w1,w2=D['coeff']
vals=np.array(D['eig']); axes=np.array(D['axes'])
# Symmetry plane. Cache winding vectors and pair signs by reflection.
def lattice(n):
    i,j=np.mgrid[0:n+1:3,0:n+1]
    sel=i+j>0
    return i[sel]**2/L,L*j[sel]**2,(1+(i[sel]>0).astype(int))*(1+(j[sel]>0).astype(int))
def energy(p,s,grid,nb=-D['nb'],nf=D['nf'],mf=3.):
    a1,a2,K=grid
    x=np.exp(p);y=np.exp(s)
    R=a1/y+a2*y
    t=np.sqrt(R/x)
    def evalF(m):
        q=m*t
        return q**3*kv(3,q)/8
    den=K/(np.pi*R)**3
    return a*x+x*x*(w1*y+w2/y)+c*x**3+x**4*(den@(nb*evalF(.3)+nf*evalF(mf)))
def build(n,order,scale):
    # Use a high-order local fit on the s,p symmetry plane and exact shear derivative integrated on it.
    grid=lattice(n)
    i,j,weight=grid
    def f(p,s):
        x=np.exp(p);y=np.exp(s)
        R=i/y+j*y
        t=np.sqrt(R/x)
        def terms(m):
            q=m*t
            F=q**3*kv(3,q)/8
            B=-q**4*kv(2,q)/8
            C=2*B+q**5*kv(1,q)/8
            G=-3*F+.5*B
            H=9*F-3*B+.25*C-G
            return np.array([F, H*4*i*j/(y*y*R*R)+G*2*j/(y*R)])
        d=(D['nf']*terms(3)-D['nb']*terms(.3))@(weight/(np.pi*R)**3)*x**4
        d[0]+=a*x+x*x*(w1*y+w2/y)+c*x**3
        d[1]+=2*w1*x*x/y
        return d
    nodes=np.cos((np.arange(order)+.5)*np.pi/order)
    V=np.polynomial.polynomial.polyvander(nodes,order-1)
    inv=np.linalg.inv(V)
    W=np.array([[f(p*scale,s*scale) for s in nodes] for p in nodes]).transpose(2,0,1)
    return (inv@W@inv.T)/scale**np.add.outer(np.arange(order),np.arange(order))
if __name__=='__main__':
    grid=lattice(96)
    for title,extras in [('base',{}),('one set of three complex scalars removed',{'nb':-D['nb']+6}),
       ('one complete Dirac set removed',{'nf':D['nf']-24}),('mass left',{'mf':2.97}),('mass right',{'mf':3.03})]:
        e=lambda p,s:energy(p,s,grid,**extras)
        print(title,'V at target',e(0,0),'grad',[(e(p,s)-e(-p,-s))/2.e-5 for p,s in [(1.e-5,0),(0,1.e-5)]])
    print('one extra real periodic massless boson',-kernel(1.e-6,1,0,128))
    # Large volume, axial and diagonal cuts. Print all samples for reproducing the finite test.
    r=np.linspace(-3,3,121)
    table=[]
    for slope in [(1,0),(0,1),(1,1),(1,-1)]:
        W=[energy(slope[0]*v,slope[1]*v,grid) for v in r]
        print('cut',slope,'minimum',min(W),'at',r[np.argmin(W)])
        table.append(W)
    np.savetxt('landscape.csv',np.array([r]+table).T,delimiter=',',header='coordinate,area,aspect,aligned,opposed',comments='')
    # a volume path from p=0 toward p=-infinity. At very small x the negative linear term wins.
    from scipy.optimize import minimize_scalar
    maxv=minimize_scalar(lambda p:-energy(p,0,grid),bounds=(-4,-.001),method='bounded')
    print('escape witness p=-5',energy(-5,0,grid),'path maximum',maxv.x,-maxv.fun)
    for n in [64,96,128]:
        P,Z=build(n,9,.025)
        print('local fit',n,P[0,0],P[1,0],P[0,1],Z[0,0])
        np.savez('poly%d.npz'%n,P=P,Z=Z)
