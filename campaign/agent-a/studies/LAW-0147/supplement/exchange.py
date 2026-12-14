"""Exchange the two cubic surfaces. Keep both Cech and Koszul signs."""
from obstruction import *
from cubic import lift
import sympy as s
from witness import W,U,point
M=Model((0,1,1,1))
E,dec=compute(M,True)
B=[u for u in E[1] if char(u)==0]
A=[lift(M,E[1][u]) for u in B]
P=[1,0,6,7,8,9,2,3,4,5,11,10,12]
def swap(v):
    return {(P[i],P[j],(k&4)+2*(k&1)+(k&2)//2,x[4:]+x[:4],b,a):
            sign((a.bit_count()-1)*(b.bit_count()-1)+int((k&3)==3))*c
            for (i,j,k,x,a,b),c in v.items()}
T=s.zeros(26)
for i,a in enumerate(A):
    v=swap(a)
    assert swap(v)==a
    closed(M,v)
    r,d=dec[1].reduce(M.retract(v),{})
    assert not r and set(d)<=set(B)
    for u,c in d.items():T[B.index(u),i]=c
assert T*T==s.eye(26)
Y=T*s.Matrix(U)
print('active outputs',[(i,str(Y[i])) for i in (16,23,17,22,24,25)])
print('image of witness',[(i,str(c)) for i,c in enumerate(Y.subs(point)) if c])
V=s.expand(W.xreplace(dict(zip(U,Y))))
assert V==W or V==-W
print('quartic sign',1 if V==W else -1)
assert V==W and [Y[k] for k in (16,23,17,22,24,25)]==[U[k] for k in (23,16,22,17,25,24)]
