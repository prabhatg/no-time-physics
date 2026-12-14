import numpy as np,json,itertools
from math import pi
data=json.load(open('inputs.json'))
d=data['NuFIT_6.0_IC19_NO']
s,t=np.sqrt([d['s12'][0],d['s13'][0]])
c,k=np.sqrt([1-s*s,1-t*t])
v=np.array([-s,c,0])+1j*np.array([-c*t,-s*t,k])
U=np.stack([[c*k,s*k,t],v/np.sqrt(2),v.conjugate()/np.sqrt(2)])
m=np.array([1.,data['NIST_2022']['mu_e'][0],data['NIST_2022']['tau_e'][0]])
# Static flux basis. Use left-handed squared mass matrices normalized to largest eigenvalue.
E=np.diag((m/m.max())**2)
F=U@np.diag([0,d['d21'][0]/d['d31'][0],1])@U.conjugate().T
I=np.eye(3)
X=np.roll(I,1,axis=0)
Z=np.diag(np.exp(2j*pi*np.arange(3)/3))
S=np.exp(2j*pi*np.outer(np.arange(3),np.arange(3))/3)/np.sqrt(3)
def residual(A,B):
    return np.linalg.norm(A@B-B@A)
def testfamily():
    print('electron data U abs',abs(U),'min',np.min(abs(U)))
    for a in [Z,X,S,S@S]:
        print('commutator',residual(a,E),residual(a,F))
    for b in [F,np.diag([0,.03,1])]:
        K=np.vstack([np.kron(I,A)-np.kron(A.T,I) for A in [E,b]])
        sv=np.linalg.svd(K,compute_uv=False)
        print('joint singular values',sv,'kernel',sum(sv<1e-9))
    # Reduce finite Clifford representatives up to a central phase by their adjoint on X,Z.
    todo=[I];seen={};line=np.exp(1j*pi*np.array([0,0,2])/3)
    while todo:
        G=todo.pop()
        key=tuple(np.round(np.stack([G@A@G.conj().T for A in [X,Z]]).ravel(),8))
        if key in seen:continue
        seen[key]=max(residual(G,E),residual(G,F))
        todo.extend([A@G for A in [X,Z,S,np.diag(line)]])
    print('projective representatives',len(seen),'pass',sum(z<1e-9 for z in seen.values()),
      'first nontrivial residual',sorted(seen.values())[1])
    assert len(seen)==216 and sum(z<1.e-9 for z in seen.values())==1
def mixed(n,q,l,extra,sing):
    # multiplicity, 6Y, fermion charge. Signed representatives.
    a=q-1;b=l-1
    matter=[(18,1,a),(9,-4,-a),(9,2,-a),(6,-3,b),(3,6,-b),(3,0,-b)]
    fields=matter+[(2*(1+extra),3,-1),(2*(1+extra),-3,-1),(12,0,1),
               (3,0,n//2-1),(3,0,1-n//2),(sing,0,-1)]
    return [6+6*a-3*a-3*a,4-2*(1+extra)+9*a+3*b,
            sum(d*y*y*r for d,y,r in fields),sum(d*y*r*r for d,y,r in fields),
            sum(d*r for d,y,r in fields)-21,sum(d*r**3 for d,y,r in fields)+3]
def scan():
    out=[]
    for n in range(4,49,2):
        for e in (0,1):
            rows=[]
            for q,l in itertools.product(range(n),repeat=2):
                A=mixed(n,q,l,e,0)
                if A[0]%n==A[1]%n==0: rows.append([q,l,*A])
            out.append([n,e,n*n,len(rows)])
            if rows: print('nonabelian',n,e,len(rows))
    np.savetxt('scan.csv',out,delimiter=',',header='order,extra_pairs,total,instantons_clear',comments='',fmt='%d')
    for sing in range(10):print('N=6 extra=1 q=l=1 singlets',sing,'raw',mixed(6,1,1,1,sing))
    print('candidate mixed sums',mixed(6,1,1,1,0))
    print('Z4 example',mixed(4,1,1,0,0))
    assert sum(r[-1] for r in out if r[1]==0)==0
    print('total charge assignments',sum(r[2] for r in out))
    # All full rank Yukawa permutation terms for arbitrary left-family charges.
    for n in (4,6,8):
        r=np.indices((n,n,n)).reshape(3,-1).T
        modes=0
        for y in r:
            target=tuple(sorted((2-y)%n))
            p=len(set(itertools.permutations(target)))
            assert (2*sum(y-1)+2*sum(z-1 for z in target))%n==0
            modes+=p*p
        print('nonuniversal full rank quark assignments',n,modes,'residue',6%n)
if __name__=='__main__':testfamily();scan()
