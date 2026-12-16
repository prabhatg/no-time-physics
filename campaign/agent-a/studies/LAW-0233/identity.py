from aux import *
from pencil import pencil
for F in [1,1000,1e4,5e4,1e5]:
 B,H,_,ls,sol=bg(-m.log(F)/4,m.dps)
 X,u,v,n,l=sol[:5]
 Q,W=pencil(m.matrix,[u,v],[n,l],X/3,p/r)
 print('loading, quartic ascending',F,fmt(m.lu_solve(m.matrix([[m.mpf(i)**j for j in range(5)]for i in range(5)]),m.matrix([m.det(Q+i*W) for i in range(5)]))))
 for k in map(z,['.01','1','10']):
    A=aux(F,k)
    R=m.eye(8)
    R[3,5]=1;R[4,5]=1
    A=R.T*A*R
    ix=[0,1,6,7,2,3,4,5]
    A=m.matrix([[A[i,j] for j in ix] for i in ix])
    L=m.diag([u/H,v/H,1,1])
    M=L*(A[:4,:4]-A[:4,4:]*A[4:,4:]**-1*A[4:,:4])*L/p
    print(F,k,m.nstr(m.norm(M-Q-W*k*k),4),m.nstr(m.det(M),5))
    assert m.norm(M-Q-W*k*k)<z('1e-50')
