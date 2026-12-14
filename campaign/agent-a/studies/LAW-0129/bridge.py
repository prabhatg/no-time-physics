"""Independent constitutive and many-cycle checks. No time stepping."""
from law import *
from scipy.integrate import quad
from itertools import product
from scipy import sparse
def material():
    rows=[]
    for label in ('quadratic','BI','theta','bump'):
        # theta is a parity-violating counterexample (shift D by theta B).
        for r in (1,2,3,4):
            def beta(x):
                if label=='BI':return sqrt(1+2*x)
                if label=='bump':return 1/(1+.2*sin(4*pi*x))
                if label=='theta':return 1+.5**2
                return 1
            z=-.5 if label=='theta' else 0.
            def integral(x):return quad(lambda u:(1+z*z)/beta(u),0,x,epsabs=1e-12)[0]
            lo=(r-1)**2/2;hi=r*r/2
            u=integral(hi);w=integral(hi)-integral(lo)
            target=(sqrt(1+2*hi)-1 if label=='BI' else hi)
            check(u,target)
            if label=='BI':check(u/integral(.5),laws['subordinated'](r))
            # transverse magnetic probe: second derivative by finite differences
            if label in ('quadratic','BI','theta'):
                B=.001
                def h(x,y):
                    if label=='BI':return sqrt((1+2*x)*(1+2*y))-1
                    return x+(1+z*z)*y
                est=2*(h(hi,B*B/2)-h(hi,0))/B**2
                # keep the raw finite step and extrapolate in B² with stable differences
                def stable(b):
                    return (2*sqrt(1+2*hi)/(sqrt(1+b*b)+1) if label=='BI' else 1+z*z)
                check((4*stable(B/2)-stable(B))/3,beta(hi))
            else:est=None
            rows.append(dict(case=label,n=r,betaAtFlux=beta(hi),betaInside=beta(lo+.125),
                finiteProbe=est,electric=u,increment=w,ratio=w/integral(.5),mixed=z))
    save('response',rows)
    # Coupled BI invariant determinant and canonical energy flow at oblique angles.
    err=0
    for i,j,k in product(range(-3,4),repeat=3):
        D=np.array([i,j,0.]);B=np.array([0.,j,k])
        F=sqrt(1+D@D+B@B+np.cross(D,B)@np.cross(D,B))
        a,b,z=(1+B@B)/F,(1+D@D)/F,-(D@B)/F
        err=max(err,check(a*b-z*z,1),check(np.cross(a*D+z*B,b*B+z*D),np.cross(D,B)))
    print('343 oblique BI cases max error',err)
def cone():
    out=[]
    for x in (0,.125,.5,1.,2.,4.,8.):
        for label in ('Maxwell','BornInfeld','gamma'):
            gamma=1/40 if label=='gamma' else 0
            beta=sqrt(1+2*x) if label=='BornInfeld' else 1.
            slope=1/beta if label=='BornInfeld' else 0.
            hzz=-1/beta if label=='BornInfeld' else -2*gamma
            parallel=beta+2*x*hzz
            speed1=1-2*x*slope/beta;speed2=parallel/beta
            if label=='BornInfeld':check([speed1,speed2],1/(1+2*x))
            if label=='gamma':check(speed2,1-4*gamma*x)
            out.append(dict(x=x,model=label,beta=beta,parallel=parallel,v1sq=speed1,v2sq=speed2))
    save('cone',out)
def grid(shape):
    # Positive coordinate orientation. Potential drop 1 on each directed step.
    points=list(np.ndindex(shape));idx={v:i for i,v in enumerate(points)}
    edges=[];L=len(shape)
    def nxt(v,i):return v[:i]+(v[i]+1,)+v[i+1:]
    for v in points:
        for i in range(L):
            if v[i]+1<shape[i]:edges.append((v,nxt(v,i)))
    E=len(edges);V=len(points)
    lookup={e:k for k,e in enumerate(edges)}
    I=[];J=[];values=[]
    for n,(s,t) in enumerate(edges):
        I.extend([idx[s],idx[t]]);J.extend([n,n]);values.extend([1,-1])
    A=sparse.csr_matrix((values,(I,J)),shape=(V,E))
    faces=[]
    for v in points:
        for i in range(L):
            if v[i]+1>=shape[i]:continue
            for j in range(i+1,L):
                if v[j]+1>=shape[j]:continue
                a,b=nxt(v,i),nxt(v,j);c=nxt(a,j)
                faces.append([lookup[w] for w in [(v,a),(a,c),(v,b),(b,c)]])
    P=len(faces)
    C=sparse.csr_matrix((np.tile([1,1,-1,-1],P),(np.repeat(np.arange(P),4),np.ravel(faces))),shape=(P,E))
    phi=np.array([-sum(v) for v in points]);j=A.T@phi
    assert not (C@A.T).nnz and not np.any(C@j) and np.all(j==1)
    curl=C.T@((np.arange(P)%7)-3)
    assert not np.any(A@curl)
    assert (j+curl)@(j+curl)-curl@curl==E
    # integer projection response to one extra plaquette and a defect
    defect=j.copy();defect[0]+=1
    assert np.max(abs(C@defect))==1
    return dict(shape='x'.join(map(str,shape)),sites=V,links=E,cycleRank=E-V+1,
        plaquettes=P,pairs=sum(abs(A@j))//2,shift=E,defectWorkRange=4)
def matrices():
    rows=[]
    for b,c in product((-.25,0,.25),repeat=2):
        d=b+c
        M=np.array([[1,b,c],[b,1,d],[c,d,1]])
        assert min(np.linalg.eigvalsh(M))>0
        def u(m,n):
            w=np.array([m+n,-n,-n])
            return w@M@w
        for n in range(-3,4):
            check(u(0,n),3*n*n)
            check(u(3,n-1)-u(0,n),6+6*d*(1-n))
        rows.append(dict(b=b,c=c,d=d,odd=u(1,1)-u(1,-1),gap=u(3,-1)))
    save('covariance',rows)
if __name__=='__main__':
    material();matrices();cone()
    g=[grid(s) for s in ((3,4),(10,12),(5,6,7),(12,13,14),(16,17,18),(32,33,34))]
    save('mesh',g);print(g[-1])
