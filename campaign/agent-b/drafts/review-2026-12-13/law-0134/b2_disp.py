# Agent B: plane-wave dispersion from the exact Hessian of L(E,B), wave along x, k=1
import numpy as np, itertools
def hess(L,E,B,h=1e-4):
    x0=np.concatenate([E,B]); H=np.zeros((6,6))
    for i,j in itertools.product(range(6),repeat=2):
        def f(di,dj):
            x=x0.copy(); x[i]+=di; x[j]+=dj; return L(x[:3],x[3:])
        H[i,j]=(f(h,h)-f(h,-h)-f(-h,h)+f(-h,-h))/(4*h*h)
    return H[:3,:3],H[:3,3:],H[3:,3:]
def speeds(L,E,B):
    eps,chi,nu=hess(L,np.array(E,float),np.array(B,float))
    k=np.array([1.,0,0]); K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]])
    P=np.array([[0,1,0],[0,0,1.]]).T  # transverse basis y,z
    A=P.T@eps@P; Bm=P.T@(chi@K+(chi@K).T)@P; C=P.T@(K.T@nu@K)@P
    # (w^2 A + w Bm + C) a = 0 -> companion
    n=2; Z=np.zeros((n,n)); I=np.eye(n)
    big=np.block([[Z,I],[-np.linalg.solve(A,C),-np.linalg.solve(A,Bm)]])
    w=np.linalg.eigvals(big); w=np.sort(w.real[(w.real>1e-9)&(abs(w.imag)<1e-7)])
    return w**2
BI=lambda E,B: 1-np.sqrt(1-E@E+B@B-(E@B)**2)
lam=10/243
pf=lambda E,B: BI(E,B)+lam*(E@B)**4
print("Pfaffian witness e=3/5,b=3/4 par z:",speeds(pf,[0,0,.6],[0,0,.75]),"expected",256/625,2335/6394)
print("BI same background:",speeds(BI,[0,0,.6],[0,0,.75]))
for u in (1/100,9/16,1):
    Bz=np.sqrt(u); D=1+u
    q=lambda E,B: BI(E,B)+3*(E@B)**2/8
    s=speeds(q,[0,0,0],[0,0,Bz])
    print(f"3P^2/8 rival u={u}: n^2=",sorted(1/s),"expected",D, D+3*(D-1)*np.sqrt(D)/4)
D=25/16; print("omega_z/omega_y at u=9/16",(1+3*(D-1)/(4*np.sqrt(D)))**-0.5)
