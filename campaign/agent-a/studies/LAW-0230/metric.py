"""Symbolic check of null field equations on the full metric ansatz."""
from sympy import Matrix,symbols,Function,eye,zeros,diff,simplify,trace
u,v,x,y=symbols('u v x y')
q=[u,v,x,y]
H=Function('H')(u,x,y)
F=Function('F')(u,x,y)
def g(f):return Matrix([[f,-1,0,0],[-1,0,0,0],[0,0,1,0],[0,0,0,1]])
G=g(H);J=G.inv();I=eye(4);N=J*(g(F)-G)
assert N*N==zeros(4) and G.det()==-1
S=I+N/2
assert S*S==J*g(F) and S.det()==1
V=G*((trace(S)-3)*I-S)
W=g(F)*(S/S.det()-I)
assert V+W==zeros(4) and V[0,0]==(H-F)/2
print('interaction uu',V[0,0],W[0,0])
idx=range(4)
def ch(a,b,c):
    return sum(J[a,d]*(diff(G[d,b],q[c])+diff(G[d,c],q[b])-diff(G[b,c],q[d])) for d in idx)/2
T=[[[ch(i,j,k) for k in idx] for j in idx] for i in idx]
def Ric(a,b):
    return simplify(sum(diff(T[i][a][b],q[i])-diff(T[i][a][i],q[b])+
           sum(T[i][i][j]*T[j][a][b]-T[i][b][j]*T[j][a][i] for j in idx) for i in idx))
R=Matrix(4,4,Ric)
assert trace(J*R)==0
assert R==Matrix.diag(-(diff(H,x,2)+diff(H,y,2))/2,0,0,0)
print('Einstein uu',R[0,0])
# Mixed index of covariant null stress
E=J*Matrix.diag(F,0,0,0)
for b in idx:
    assert simplify(sum(diff(E[i,b],q[i])+sum(T[i][i][j]*E[j,b]-T[j][i][b]*E[i,j] for j in idx) for i in idx))==0
print('all four divergence components vanish')
