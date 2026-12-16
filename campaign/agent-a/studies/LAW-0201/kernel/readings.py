from integrals import *
def B(L,j,q):return integral(L,j,q)/(16*A.pi()**2)
def continuum(q):
 # ∫ log(1+q x(1-x)) dx/(16π²)
 r=(q/(4+q)).sqrt()
 return (r.atanh()/r-1)/(8*A.pi()**2)
print('L,j,N,Q2,work,kernel,change,workRatio,runRatio,work1,run1')
for j in [5,6,8]:
 for L in [8,16,64]:
  n,k=norm(L,j)
  for z in ['0.0625','0.25','1','4']:
   q=A(z);b=B(L,j,z)
   C=continuum(q)
   v=1/(4*n*q*b)
   wr=(k-C)/b
   rr=(k-b)/C
   assert b>0 and k>b and v>0
   print(L,j,n,z,*(out(x) for x in [v,2*b,2*(k-b),wr,rr]),gates(wr),gates(rr),sep=',')
