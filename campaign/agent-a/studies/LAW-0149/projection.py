from data148 import *
# w[0:8] are tangential directions. w[8] is the transverse coefficient.
w=s.Matrix(s.symbols('X0 X1 Y0 Y1 b01 b10 b22 b33 n'))
R=s.zeros(26,1);B=s.zeros(26,1);M=s.zeros(26,1)
for row in open('mixed.dat'):
 t,i,j,k,q,r=map(int,row.split())
 if t==1:R[q]+=r*x[j]*x[k]*w[i]/12**3
 if t==2:B[q]+=r*x[k]*w[i]*w[j]/12**3
 if t==0:M[q]+=s.Rational(r,144)*x[j]
g=M.xreplace(a)
C=R.xreplace(a).jacobian(w)+g*s.eye(9)[8,:]
assert not any(K.T*C)
V=L*C
def pr(t,Y): print(t,Y.applyfunc(s.factor).todok())
pr('C',C);pr('Schur',C.T*V)
r=V*w
U=R.jacobian(x).xreplace(a)*b+M.jacobian(x)*b*w[8]-s.Matrix([(b.T*h*r)[0] for h in H])
pr('quadratic derivative',D.T*U)
pr('pot3',(b.T*U)/2)
with open('columns.txt','w') as f:
 for v in V.T.tolist():
  d=s.ilcm(*(q.q for q in v))
  print(d,*[d*q for q in v],file=f)
