"""Exploratory higher rank check. Test the principal matrix via second variations."""
from sympy import Matrix,eye,diag,Rational as R,zeros,symbols,expand
from itertools import product
from csv import writer
import numpy as np
eta=diag(-1,1,1,1)
k=2
# independent direct perturbation of spacetime metric determinant
t=symbols('t')
with open('bulk.csv','w') as out:
    wr=writer(out,lineterminator='\n')
    wr.writerow(['background','fields','covector','polarization','det_ratio','cone_factor','internal_norm','normalized_Hessian'])
    for i in range(1,7):
        N=4+i
        Z=Matrix(4,N,lambda a,b:R(((a+2)*(b+3)+i*a*b+i)%9-4,48)+R(int(a==b),10))
        assert Z.rank()==4
        g=eta+k*Z*Z.T
        C=eye(N)+k*Z.T*eta*Z
        assert -g.det()==C.det() and C.is_positive_definite
        # compare second variation in a spacetime direction against the predicted factorization
        ginv=g.inv();ci=C.inv()
        for j,xi in enumerate([Matrix([1,1,0,0]),Matrix([1,-1,1,-1]),Matrix([2,-1,2,1])]):
            h=(xi.T*ginv*xi)[0]
            for m in range(3):
                z=Matrix([(-1)**(l+m)*(l%m if m else 1)+int(l==m) for l in range(N)])
                pert=Z+t*xi*z.T
                D=expand(-(eta+k*pert*pert.T).det(method='berkowitz'))
                D0,D1,D2=[D.coeff(t,l) for l in range(3)]
                assert expand(D-D0-t*D1-t*t*D2)==0
                B=(z.T*ci*z)[0]
                ans=-(D2/D0-D1**2/(4*D0**2))/k
                assert ans==-h*B and B>0
                wr.writerow([i,N,j,m,D0,h,B,ans])
print('54 non-diagonal determinant second variations')
# Large orthogonal collective directions. No N x N inverse is formed.
with open('collective.csv','w') as out:
    wr=writer(out,lineterminator='\n')
    wr.writerow(['N','rank','det_ratio','normal_inverse_error','null_error','speed_squared_x'])
    for n in [4,16,64,256,1024,4096]:
        # Hadamard sign patterns give 4 orthonormal collective rows
        ix=np.arange(n)
        U=np.stack([np.ones(n),1-2*(ix%2),1-2*(ix//2%2),(1-2*(ix%2))*(1-2*(ix//2%2))]) / np.sqrt(n)
        E=np.diag([-1.,1.,1.,1.])
        Z=np.diag([.25,.375,.125,.25])@U
        g=E+k*Z@Z.T
        inv=np.linalg.inv(g)
        B=np.column_stack((U.T,np.sin(ix),ix==0))
        res=B-k*Z.T@inv@(Z@B)
        err=np.max(abs(res+k*Z.T@E@(Z@res)-B))
        v2=-g[0,0]/g[1,1]
        xi=np.array([np.sqrt(v2),1,0,0])
        e=abs(xi@inv@xi)
        assert max(err,e)<1e-9 and np.linalg.matrix_rank(Z)==4
        wr.writerow([n,4,-np.linalg.det(g),err,e,v2])
print('rank-four collective contraction through 4096 channels')
