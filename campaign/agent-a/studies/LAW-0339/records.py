"""Independent transfer from response, exact squared-modulus and complex determinants."""
from fractions import Fraction as F
from flint import fmpq_mat,fmpq
from itertools import permutations,combinations_with_replacement
from math import prod
import numpy as np
from scipy.linalg import eigvalsh
from collections import Counter
I=lambda n:fmpq_mat([[int(i==j) for i in range(n)] for j in range(n)])
Q=fmpq
def D(p,mu=Q(1,16)):
    n=len(p);A=I(n)
    for i,x in enumerate(p):
        for j in range(i):
            if p[j]<x:
                k=sum(p[j]<w<x for w in p[j+1:i])
                A[i,j]=-Q(1-2*k+k*(k-1)//2,2**k)/(1+2*mu)
    return A
def arr(A):
    return np.array([[float(F(str(x))) for x in row] for row in A.tolist()])
def det_i(A,B):
    # Exact interpolation of det(A+t B) at i by evaluating at 0,...,n
    n=A.nrows()
    out=[Q(0),Q(0)]
    for j in range(n+1):
        u,v=1,0
        for k in range(n+1):
            if j!=k:u,v=-k*u-v,u-k*v
        c=(A+B*j).det()/prod(j-k for k in range(n+1) if j!=k)
        out[0]+=c*u;out[1]+=c*v
    return tuple(out)
def overlap(P,T,small=True):
    n=P.nrows()
    a=(P.transpose()*P+T.transpose()*T)/2
    b=(P+P.transpose()-T-T.transpose())/4
    aa,bb=arr(a),arr(b)
    # Follow the analytic branch using the real generalized eigenvalues.
    z=np.exp(-.5*(np.linalg.slogdet(aa)[1]+np.log(1+1j*eigvalsh(bb,aa)).sum()))
    if small:
        u,v=det_i(a,b);w=u*u+v*v
        assert abs(z**(-2)/complex(float(F(str(u))),float(F(str(v))))-1)<1e-9
    else:
        M=fmpq_mat(2*n,2*n)
        for i in range(n):
            for j in range(n):
                M[i,j]=M[i+n,j+n]=a[i,j]
                M[i+n,j]=b[i,j];M[i,j+n]=-b[i,j]
        w=M.det()
        assert abs(abs(z)**(-4)/float(F(str(w)))-1)<1e-9
    assert w>=1 and (w==1)==(P==T)
    return (z,u,v) if small else (z,w)
def pairs(f):
    for a,b in [('025413','134052'),('410352','315024'),('50476213','46072513'),('56104732','52607413')]:
        for m in ([Q(1,16)] if len(a)==6 or a[0]!='5' or a[1]!='6' else [Q(0),Q(1,16),Q(1,15),Q(1,4)]):
            P,T=[D(list(map(int,p)),m) for p in [a,b]]
            z,u,v=overlap(P,T);zz,_,_=overlap(T,P)
            assert abs(zz-z.conjugate())<1e-12
            p,q=[abs(overlap(I(len(a)),U)[0])**2 for U in (P,T)]
            print('pair',a,b,m,'z %.10g %+.10gi projection P Q %.10g %.10g'%(z.real,z.imag,p,q))
            print('dark',*[format((1-(z**s).real)/2,'.10g') for s in (0,1,2,4,8)])
            for s in [0,1,2,4,8]:
                for theta in [0,np.pi/2,np.pi]:
                    y=(1+(z**s*np.exp(1j*theta)).real)/2
                    assert -1e-12<=y<=1+1e-12
                    print('pair',a,b,m,u,v,s,'%.10g %.10g %.10g %.10g %.10g %.10g %.10g'%(theta,y,1-y,p**s,1-p**s,q**s,1-q**s),file=f)
def extensions(f):
    for n in range(1,6):
        count=Counter()
        for p in permutations(range(n)):
            A=D(p);G=A.inv();L=[]
            for j in range(n+1):
                R=D([x+(x>=j) for x in p]+[j])
                row=fmpq_mat([[-R[n,i] for i in range(n)]])*G
                assert all(row[0,i]==R.inv()[n,i] for i in range(n))
                L.append((R,row))
            for j,k in combinations_with_replacement(range(n+1),2):
                P,x=L[j];T,y=L[k];d=x-y;b=x+y
                dot=lambda l,r:(l*r.transpose())[0,0]/2
                V=dot(d,d);B=dot(b,b);H=dot(d,b)
                assert V*B>=H*H
                z,u,v=overlap(P,T)
                assert u==1+5*V/8+(V*B-H*H)/16 and v==-H/2
                count['pairs']+=1;count['phase']+=int(v!=0)
                if not j:
                    W=5*V/8
                    assert u==1+W and v==4*W/5
                    count['isolated']+=1
                print('ext',''.join(map(str,p)),j,k,V,B,H,u,v,file=f)
        print(n,'extensions',dict(count))
def poles(f):
    block=[*range(8,-1,-1),11,10,9,*range(20,11,-1)]
    for n in (21,43,50,80):
        r=(n-1)//21
        p=block if n==21 else [t+n-1-21*(i+1) for i in range(r) for t in block]+list(range(n-2-21*r,-1,-1))+[n-1]
        A=D(p)
        z,w=overlap(I(n),A,False)
        assert A.det()==1 and (A+A.transpose()).det()==0
        print('pole',n,'rank symmetric',(A+A.transpose()).rank(),'visibility %.9g dark %.10g'%(abs(z),(1-z.real)/2))
        print('pole',n,w,file=f)
if __name__=='__main__':
    with open('records.dat','w') as f:
        pairs(f);extensions(f);poles(f)
