from heat import A,gate,tick
def finite(t,m,L,n):
 # pair a homogeneous wave p and a shifted wave p+q.
 c=(A.pi()*n/L).cos(); Q=(A.pi()*n/L).sin()**2*4*t*t
 f=[(A.pi()*i/L).sin()**2*4*t*t for i in range(L)]
 # sin of pi may enclose 0. Set the zero mode exactly.
 f[0]=A(0)
 z=[(A.pi()*i/L).sin()*(A.pi()*(i+n)/L).sin()*4*t*t for i in range(L)]
 s=b=e=A(0)
 for i in range(L//2+1):
  for j in range(i+1):
   mult=(1 if i==j else 2)*(1 if i% (L//2)==0 else 2)*(1 if j%(L//2)==0 else 2)
   h=f[i]+f[j];V=(f[i]-f[j])*2
   X=[(m*m+h+u).sqrt() for u in f]
   e+=mult*sum(X)
   for l,x in enumerate(X):
    y=X[(l+n)%L]
    s+=mult*V*V*(x-y)*(x-y)*((x+y)**2+x*y)/(8*(x*y)**3*(x+y))
    b+=mult*(4*z[l]-2*h*c)*(1+Q/(4*x*y))/(x+y)
 a=s/(L**3*Q)*t**3
 g=b/(L**3*Q)*t**3
 return a,g,e/L**3
if __name__=='__main__':
 print('t,m100,L,cycles,A,B,BoverA,energy,pass')
 for t in [1,2,4]:
  for m in [100,150,199]:
   for L in [16,32,64]:
    for n in [1,2]:
     a,b,e=finite(t,A(m)/100,L,n)
     print(t,m,L,n,*(tick(v) for v in [a,b,b/a,e]),gate(-b/a),sep=',',flush=True)
