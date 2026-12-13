"""Exact dephased right occupation via trace projection onto polynomials."""
import sympy as sp
from fractions import Fraction as F
from shells import table
import csv

def fraction(x):
    # uniform amplitude per word of given weight, NOT normalized Dicke basis
    A=sp.zeros(16)
    for i in range(16):
        j=i%8
        if j>0:A[i,i-1]=-j
        if j<7:A[i,i+1]=j-7
        if i>=8:A[i,i]=sp.Rational(x.numerator,x.denominator)
    A[7,15]=A[15,7]=-1
    M=sp.diag(*([sp.binomial(7,j) for j in range(8)]*2))
    assert M*A==A.T*M
    assert A.charpoly().as_poly().discriminant()!=0
    powers=[sp.eye(16)]
    for j in range(30):powers.append(powers[-1]*A)
    traces=[u.trace() for u in powers]
    gram=sp.Matrix(16,16,lambda i,j:traces[i+j])
    rhs=sp.Matrix([u[8:,8:].trace() for u in powers[:16]])
    coeff=gram.inv(method='DM')*rhs
    q=sum(c*U[0,0] for c,U in zip(coeff,powers))
    return F(int(q.p),int(q.q))

def run():
    p={F(i,4):fraction(F(i,4)) for i in range(7)}
    table('pinch',[dict(offset=k,exact=v,value=float(v)) for k,v in p.items()])
    assert p[0]==F(1,2)
    assert F(1744,10000)<p[1]<F(1745,10000)
    with open('meters.csv') as f:
        for r in csv.DictReader(f):
            if r['t']!='pinch' or r['adj']=='True':continue
            for s,name in [(1,'Rplus'),(-1,'Rminus')]:
                total=sum(p[abs(F(r['beta'])+s*(F(1,2)+int(r['coupled'])*F(k,4)))] for k in (-2,-1,1,2))/4
                assert abs(float(total)-float(r[name]))<1e-10
    print('7 exact spectral measures, 12 sector means checked',float(p[1]))
if __name__=='__main__':run()
