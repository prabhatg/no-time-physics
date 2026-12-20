"""Finite rational checks for the Gaussian stress-noise comparison."""
from fractions import Fraction as F
from itertools import combinations_with_replacement as pairs

def rank(M):
    M=[list(map(F,row)) for row in M]
    r=0
    for j in range(len(M[0])):
        i=next((i for i in range(r,len(M)) if M[i][j]),None)
        if i is None:continue
        M[i],M[r]=M[r],M[i]
        M[r]=[a/M[r][j] for a in M[r]]
        for i in range(r+1,len(M)):
            M[i]=[a-M[i][j]*b for a,b in zip(M[i],M[r])]
        r+=1
    return r

# Symmetric transverse tensors in the (null k, e1, e2) basis.
# Null rotations send e_i to e_i + k. Test both unit translations.
indices=list(pairs(range(3),2))
constraints=[]
for h in (1,2):
    D=[[int(i==j)+int(i==0 and j==h) for j in range(3)] for i in range(3)]
    for i,j in indices:
        constraints.append([D[i][a]*D[j][b]+int(a!=b)*D[i][b]*D[j][a]
                            -int((i,j)==(a,b)) for a,b in indices])
assert rank(constraints)==5 and all(row[0]==0 for row in constraints)
print('null transverse dimension, independent conditions, surviving dimension',6,rank(constraints),1)

# Signature +---, contravariant momenta and tensors.
eta=(1,-1,-1,-1)
D=range(4)
def g(i,j):return eta[i]*int(i==j)
def check(A,p):
    assert all(A[i][j]==A[j][i] for i in D for j in D)
    assert all(sum(p[i]*eta[i]*A[i][j] for i in D)==0 for j in D)

# A boost of the normalized spatial scalar and traceless projectors.
for E,a,b,c in [(5,3,0,0),(7,2,3,6),(13,0,5,0),(6,1,3,1)]:
    p=(E,a,b,c)
    k2=a*a+b*b+c*c
    s=E*E-k2
    if s:
        Q=[[F(p[i]*p[j],s)-g(i,j) for j in D] for i in D]
        check(Q,p)
        for A in (F(1,3),F(2,3)):
            def P(i,j,k,l):
                tr=Q[i][j]*Q[k][l]/3
                return tr if A==F(1,3) else (Q[i][k]*Q[j][l]+Q[i][l]*Q[j][k])/2-tr
            assert P(0,0,0,0)==A*F(k2,s)**2
            for k in D:
                for l in D:
                    check([[P(i,j,k,l) for j in D] for i in D],p)
        print('positive s, k2, spin-0 and spin-2 0000',s,k2,F(k2,s)**2/3,2*F(k2,s)**2/3)
    else:
        A=[[p[i]*p[j] for j in D] for i in D]
        B=[[int(i==0)*p[j]+int(j==0)*p[i]-g(i,j)*E for j in D] for i in D]
        check(A,p)
        check(B,p)
        assert A[0][0]**2==E**4 and B[0][0]**2==E**2
        print('null k2, improvement and preferred 0000',k2,A[0][0]**2,B[0][0]**2)

print('model rms2/rms1 corr12 timeVarianceRatio spaceVarianceRatio')
for name,d in [('nullImprovement',3),('preferredGradient',2),('white',2)]:
    t,r=(F(1,2),F(1,8)) if name=='white' else (F(2,5)**d,)*2
    print(name,F(1,2)**d,F(4,5)**d,t,r)
assert F(1,8)<F(1,4) and F(64,125)<F(16,25)
# V_linear / rho_crit^2 in units H^2/(pi^2 Mred^2) at maximal v^2.
assert F(6,32*9)==F(1,48)
print('critical squared coefficient',F(6,32*9))
