from flint import arb as R,ctx
ctx.prec=110
for W in [8,12,16,24,32,48,64]:
 a=2*R.pi()/W
 # diagonal speed squared as function of u=1-cos(t)
 b=a.cosh()+2
 def val(u):
  z=3*b/(3-u)
  h=(z-2).acosh()
  return h*h*z*z*u*(2-u)/((3-u)**2*(z-1)*(z-3)*(h*h-2*a*a/3))
 best=max(val(R(i)/500) for i in range(1,1000))
 m=int(float(best.sqrt())*10000)
 while not best>(R(m)/10**4)**2:m-=1
 for upper in range(m+2,10100):
  count=[0]
  def split(x=0,n=1):
   count[0]+=1
   u=(R(2*x+1)+R(0,1))/n
   if val(u)<(R(upper)/10**4)**2:return True
   if n>2**25:return False
   return split(x*2,n*2) and split(x*2+1,n*2)
  if split():
   print(W,m,upper,count[0],flush=True)
   break
 else:raise AssertionError
