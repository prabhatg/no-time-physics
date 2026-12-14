from census import *
def ambient(w,phase):
 k,Q=basis(w)
 assert k==1 and all(x>=0 for x in w[1:])
 assert basis(tuple(x-2 for x in w))[0]==3
 cols=[q for q in Q if sum(q)%2==phase]
 print(w,cols)
 return len(cols)
U=sumv(A,B)
pairs=4*4*ambient(U,1)
quad=ambient(sumv(U,U),0)
assert (pairs,quad)==(32,7)
I=s.eye(2); X=s.Matrix([[0,1],[1,0]]);Z=s.diag(1,-1)
# Bifundamental coefficient matrices. Complexified spectator generators.
v=s.symbols('a:9')
g=[s.Matrix([[a,b],[c,-a]]) for a,b,c in (v[:3],v[3:6],v[6:])]
f=[]
for j,H in ((1,I),(1,Z),(2,I),(2,X)):
 assert H*H.H==H.H*H==I
 f+=list(g[0]*H+H*g[j].T)
D=s.Matrix(f).jacobian(v)
assert D.rank()==9
for p in (10009,10039):
 assert nmod_mat([list(map(int,row)) for row in D.tolist()],p).rank()==9
print('moment traceless zero, stabilizer rank',D.rank())
print('before and after quotient, plus geometric K and S',23+4+pairs+quad,23+4+pairs+quad-9,23+4+pairs+quad-9+5)
