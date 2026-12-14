"""Agent B: is the sigma = 24 order-five class (joint7b5_24.out) in the image of J at the balanced point,
and what are its kernel (K^T) projections?"""
import sympy as s
R=s.Rational; X=s.symbols('s0:26'); pc=s.zeros(26,1)
for line in open('cubic0111.csv'):
    i,j,k,l,c=map(R,line.split()); pc[i]+=c*X[j]*X[k]*X[l]
cs=s.symbols('u0 u6 u8 W r k x v y'); u0,u6,u8,W,r,k,x,v,y=cs
asym=s.zeros(26,1)
for sl,e in {0:u0,6:u6,8:u8,10:-u8,11:W,9:-W,12:r,14:k,16:x,18:v,20:4*x*v/(3*y),21:3*y,24:y}.items(): asym[sl]=e
pt={u0:0,u6:0,u8:0,W:0,r:6,k:3,x:1,v:3,y:1}
av=list(asym.subs(pt)); J=pc.jacobian(X).subs(dict(zip(X,av)))
R5=s.zeros(26,1)
for i,e in {3:16,5:-32,21:R(16,3),24:-16}.items(): R5[i]=e
print('rank J =',J.rank(),' rank [J | R5] =',J.row_join(R5).rank())
Piv=[1,3,5,7,9,13,15,19,22,23,25]; free=[n for n in range(26) if n not in Piv]
I=s.eye(26)[:,Piv]; L=I*J.extract(Piv,Piv).inv()*I.T; K=(s.eye(26)-L*J)[:,free]
print('K^T R5 =',list(K.T*R5))
