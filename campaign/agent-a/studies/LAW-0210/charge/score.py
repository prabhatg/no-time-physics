from flint import arb as A,ctx
ctx.prec=384
B=(8*A(2).log()-1)/3
Z=4*A.pi()*A('137.036')
GeV=((B+A(1)/3)/(2*A.pi())).sqrt()/A('1.22089e19')
electron=A('.00051099895069')
visible=[(electron*A(f),9,1) for f in ('1','206.7682830','3477.23')]+[(A(m),r,3) for m,r in [('.35',4),('.35',1),('.35',1),('1.5',4),('4.8',1),('173',4)]]
def pr(label,*args):print(label,*[x.str(14) for x in args])
def row(a,U,s,d,J1,J3,n=1):
 # T=(d b^3 + s b^5)/30 ; J=J1 b + J3 b^3
 b=(1-a/U).sqrt()
 h=b.atanh()
 p=h-b;y=p-b**3/3
 r=b*U/(2*a)-3*h/2+b
 assert p>0 and y>0 and r>0
 return n*a*(d*r+s*(r-y))/15,2*n*(J1*p+J3*y)
def fixed(g):
 C,T=A(0),A(0)
 for a,n in [(2,64),(8,84),(32,2)]:
  t,c=row(A(a),a+10/g,1,0,0,A(1)/3,n)
  C+=c;T+=t
 for a,n in [(4,64),(16,11)]:
  # g(t-a)(3t+2a)=40t+20a
  h=a*g+40
  u=(h+(h*h+12*g*(2*g*a*a+20*a)).sqrt())/(6*g)
  t,c=row(A(a),u,-2,5,2,-A(2)/3,n)
  C+=c;T+=t
 for m,r,n in visible:
  h=g*9/r
  a=4*(m*GeV)**2
  u=(8+h*a+((8+h*a)**2+16*h*a).sqrt())/(2*h)
  t,c=row(a,u,0,5,A(2*r)/9,-A(2*r)/27,n)
  C+=c;T+=t
 return T,C
def group(M,g,k):
 a=4*(M*GeV)**2
 return row(a,a+12/g,0,5,2,0,k)
def best(k,M):
 l=A(1);h=A(128)
 def fit(g):
  t,c=fixed(g);s,v=group(M,g,k)
  return t+s,c+v
 for _ in range(109):
  m=(l+h)/2
  if fit(m)[0]>B:l=m
  else:h=m
 assert fit(l)[0]>B>fit(h)[0]
 return l.union(h),fit(l.union(h))[1]
def bound(M,g,k):
 t,c=fixed(g)
 V=4/g;Q=(M*GeV)**2
 assert Q<V
 return (c+g*(B-t)+k*(2*(V/Q).log()+2+g*Q/6))
if __name__=="__main__":
 for k in [5,6]:
  for mass in (100,102,320,400,520,1140):
   pr('k '+str(k)+' M '+str(mass)+' eta minimum raw',1-best(k,A(mass))[1]/Z)
  for eta in (A(0),A('.01')):
   goal=Z*(1-eta)
   g,w=best(k,A(100))
   m=(100*((w-goal)/(4*k)).exp()).mid()
   low=m*(1-A('1e-17'));high=m*(1+A('1e-17'))
   l,lz=best(k,low);h,hz=best(k,high)
   assert lz>goal>hz
   G=l.union(h);M=low.union(high)
   pr('k '+str(k)+' eta M g margins',eta,M,G,lz-goal,hz-goal)
   for E in [130,207,365,500,1000,100000,200000]:
    d=goal-bound(A(E),G.mid(),k)
    pr('E '+str(E)+' integral and delta raw floors',3*d/4,d/Z)
