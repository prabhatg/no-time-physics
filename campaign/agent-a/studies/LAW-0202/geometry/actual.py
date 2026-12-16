from heat import A,lo,hi
from flint import arb_mat as M,ctx
from dec import finite
ctx.prec=115
L=8

p=A.pi()
degree=700
tail=(A(15)/16)**degree*16
def graph(n,half,mode):
 S=[(p*(2*j+half)*n/L).cos() for j in range(L)]
 mid=[(p*(2*j+1+half)*n/L).cos() for j in range(L)]
 if mode=='shear':
  x=[(-2*h*s).exp() for s in S]
  return x,[1/a for a in x],[A(1)]*L,S
 r=[(-3*h*s).exp() for s in mid]
 v=[(r[j]+r[j-1])/2 for j in range(L)]
 a=[y**(A(2)/3) for y in v]
 z=[y**(-A(4)/3) for y in r]
 assert all(abs(v[j]*(a[j]**(-A(3)/2))-1)<A('1e-25') for j in range(L))
 return a,a,z,S
def read(n,half,mode):
 x,y,z,s=graph(n,half,mode)
 g=[z[i]*(s[i]-s[(i+1)%L])+z[i-1]*(s[i]-s[i-1]) for i in range(L)]
 f=[4*(p*i/L).sin()**2 for i in range(1,L//2+1)]
 f=[A(0),*f]
 weights=[1,2,2,2,1]
 total=A(0)
 for i,u in enumerate(f):
  for j,v in enumerate(f):
   d=[1-(1+x[l]*u+y[l]*v+z[l]+z[l-1])/16 for l in range(L)]
   assert all(y>0 for y in d)
   R=M(L,L)
   for l in range(L):
    R[l,l]=d[l]
    R[l,(l+1)%L]=R[(l+1)%L,l]=z[l]/16
   # Compute coefficients with Horner recursion using nonnegative R.
   E=M(L,L)
   w=A(1)
   for k in range(1,degree+1):w*=(A(2)*k-1)/(2*k)
   for k in range(degree,0,-1):
    for l in range(L):
     if mode=='shear':E[l,l]-=w*4/(2*k-1)
     else:E[l,l]-=w*(4*s[l]/(2*k-1)+g[l]/16)
    E=R*E
    w*=A(2*k)/(2*k-1)
   result=sum(E[l,l]+(A(4) if mode=='shear' else 4*s[l]-g[l]/16) for l in range(L))
   total+=weights[i]*weights[j]*result
 assert sum(abs(v) for v in g)<16*L
 return total/L**3+A(0,(5*tail).upper())
def bounds(x):return lo(x),hi(x)
_,_,e=finite(1,A(1),L,1)
record={}
for amplitude in [128,1024]:
 h=A(1)/amplitude
 print("amplitude denominator",amplitude)
 e0=read(0,0,'shear')
 print('n half A_min A_max B_min B_max fractional_shift_A_min max B_min max')
 for n in [1,2]:
  a0,b0,_=finite(1,A(1),L,n)
  Q=4*(p*n/L).sin()**2
  for half in [0,1]:
   a=4*(read(n,half,'shear')-(e0+e)/2)/(Q*h*h)
   b=2*read(n,half,'lapse')/(Q*h)
   print(n,half,*[k for x in [a,b,a/a0-1,b/b0-1] for k in bounds(x)],flush=True)
   print("gates",int(abs(a/a0-1)<A(".01")),int(abs(b/b0-1)<A(".01")))
   for ix,v in enumerate([a/a0-1,b/b0-1]):
    key=n,half,ix
    if amplitude==128:record[key]=v
    else:
     ratio=record[key]/v
     print("shrink",*bounds(ratio))
     assert abs(ratio/64-1)<A(".02") and abs(v)<A(".01")
