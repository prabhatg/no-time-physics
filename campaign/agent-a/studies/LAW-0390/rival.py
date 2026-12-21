import mpmath as m
m.mp.dps=60
a=m.mpf('.25');b=m.mpf('2.25'); eps=m.mpf('.001')
ds=[5*eps,10*eps,20*eps]
def show(*arg):
 print(*(m.nstr(x,18) for x in arg))
def rho(t): return m.sqrt((t-a)*(b-t))/(1.5*m.pi*t)
def kern(t,d):
 l=max(t,a+d-eps);h=a+d+eps
 return 0 if t>=h else (h-l-t*m.log(h/l))/eps
X=[]
for d in ds:
 l,h=a+d-eps,a+d+eps
 x=m.quad(lambda u: rho(u)*kern(u,d),[a,l,h])
 X.append(x)
 show(d,kern(a,d),x, x/d**m.mpf('2.5'))
X=m.matrix(X); K=m.matrix([kern(a,d) for d in ds]); sigma=m.mpf('1.e-6')
w=X[1]/K[1]
show('asymptotic',8*8*m.sqrt(2)/(3*m.pi*15*a),'weight',w)
for i in range(3):
 err=X[i]-K[i]*w
 show('d=',ds[i],'err',err,'significance',err/(sigma*m.sqrt(1+(K[i]/K[1])**2)))
wb=m.fdot(K,X)/m.fdot(K,K)
sw=sigma/m.norm(K)
chi=m.norm(X-wb*K)**2/sigma**2
lz=-chi/2+m.log(sw*m.sqrt(2*m.pi)*3*(m.erf((1/m.mpf(3)-wb)/(sw*m.sqrt(2)))+m.erf(wb/(sw*m.sqrt(2))))/2)
show('chi null',m.norm(X)**2/sigma**2, 'bestweight',wb,'sw',sw,'chi3',chi,'logZ',lz)
w0=X[0]/K[0]
R2=X[1]-w0*K[1];R3=X[2]-w0*K[2]
t2=2*(R3-R2)/(R3*(2-K[1])/a-R2*(2-K[2])/a)
w2=R2/kern(t2,ds[1])
show('new',w0,t2,w2)
t=[a,t2];h=[w0,w2]
for i in range(3): show(i,X[i]-sum(w*kern(u,ds[i]) for u,w in zip(t,h)))
def residual(f):
 return m.quad(lambda s:rho(s)*f(s),[a,b])-sum(w*f(u) for u,w in zip(t,h))
for zz in [False,True]:
 def q(s):return (s+1)*(s+2 if zz else 1)
 I=[residual(lambda s:s**n/q(s)*(b-s if zz else 1)) for n in range(4)]
 C,D=m.lu_solve(m.matrix([[I[0],I[1]],[I[1],I[2]]]),m.matrix([-I[2],-I[3]]))
 u,v=m.polyroots([1,D,C])
 j=[u,v,b] if zz else [u,v]
 H=m.lu_solve(m.matrix([[u**n/q(u) for u in j] for n in range(len(j))]),m.matrix([residual(lambda s:s**n/q(s)) for n in range(len(j))]))
 for u0,h0 in zip(j,H): show('heavy',u0,h0); assert h0>0 and u0>.271
 for z in [0,1,2,-1,-2]:
  f=(lambda s:s**z) if z>=0 else (lambda s:1/(s-z))
  err=abs(residual(f)-sum(w*f(u) for u,w in zip(j,H)))
  if zz or z!=-2: assert err<1e-52
  else: show('G2 difference absolute',err)
