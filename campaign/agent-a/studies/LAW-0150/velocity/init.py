import sympy as s
x=s.symbols('s0:26')
p=s.zeros(26,1)
for line in open('cubic0111.csv'):
    i,j,k,l,c=map(s.Rational,line.split())
    p[i]+=c*x[j]*x[k]*x[l]
a={u:{16:1,21:3,24:1}.get(j,0) for j,u in enumerate(x)}
J=p.jacobian(x).subs(a)
K=s.Matrix.hstack(*J.nullspace())
assert J==J.T and K.shape==(26,15)
A=s.Matrix(list(a.values()))
assert not any(A.T*J)
H=[s.hessian(f,x).subs(a) for f in p]
assert not any(K.T*s.hessian(A.dot(p),x).subs(a)*K)
Piv=list(J.rref()[1])
L=s.eye(26)[:,Piv]*J.extract(Piv,Piv).inv()*s.eye(26)[Piv,:]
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
E=s.zeros(26,1)
for line in open('order4.dat'):
 *m,i,r=map(int,line.split())
 E[i]-=s.Rational(r,12**4)*s.prod(A[j] if j<100 else w[j-100] for j in m)
h=s.symbols('h0:15')
u=tuple(w)+h
b=L*(E+R.xreplace(a))+K*s.Matrix(h)
assert J*b==E+R.xreplace(a) and g.dot(b)==-w[1]/3
def dump(vec,params,file):
 data={}
 for i,v in enumerate(vec):
  for t,c in s.Poly(v,*params).terms():
   if not c:continue
   m=tuple(j for j,n in enumerate(t) for _ in range(n))
   data.setdefault(m,[0]*26)[i]=c
 with open(file,'w') as f:
  print(len(data),file=f)
  for m,V0 in sorted(data.items()):
   d=s.ilcm(*(v.q if v else 1 for v in V0))
   print(len(m),*m,d,*[d*r for r in V0],file=f)
if __name__=='__main__':
 print('second',b.todok())
 dump(b,u,'b.txt')
