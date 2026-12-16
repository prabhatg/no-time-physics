from line import *
alpha=1/A('137.036')
me=A('510998.95069')
electron=me*MP/A('1.22089e28')
pi=A.pi()
hbar=A('6.582119569e-16')
def atom(k,M,g):
 e=4*electron**2
 u=(g*e+8+((g*e+8)**2+16*g*e).sqrt())/(2*g)
 u0=4*M*M
 return [(e,u,A(2),-A(2)/3)]+[(u0,u0+12*r/g,2*i*r,A(0)) for i,r in ((2+k,A(1)),(9,A(4)/9),(9,A(1)/9))]
def metrics(k,M,g):
 R=atom(k,M,g)
 U=cut(top,g)
 T,D=totals(U)
 for num,(a,b,c,d) in zip((1,2+k,9,9),R):
  v=(1-a/b).sqrt()
  T+=num*(b*v**3-3*a*(v.atanh()-v))/6
  D+=at0(a,b,c,d)
 return T,D
def opt(k,M):
 x=solve(lambda x:B-metrics(k,M,x)[0],1,128,130)
 return x,metrics(k,M,x)[1]
def moment(spec):
 a,u,c,d=spec
 v=(1-a/u).sqrt()
 return 2*(c*v**3/3+d*v**5/5)/a
def hard(Q,R,g):
 c=calc(cut(top,g),lambda t,T,J:J/(t+Q))
 return Z/(c+sum(value(-Q,k) for k in R))-1
def scores(tag,R,g):
 # tiny high-mode slope upper via threshold >=2
 L=sum(moment(v) for v in R)
 old=totals(cut(top,g))[1]
 lp=(L+old/2)/(N if tag=='prior' else Z)
 E=electron**2
 bnd=2*lp*E*alpha**2
 assert bnd<A('.01')
 # Monotone magnetic integral over x, with closed form moment
 # for ratio t/(t+Q) bounded by a/(a+Q), a=minimum threshold.
 new=R if tag=='prior' else R[1:]
 a=new[0][0];ln=sum(moment(v) for v in new)
 lo=alpha/pi*E*ln/Z/24*a/(a+E/2)
 hi=alpha/pi*E*(ln+old/2)/Z/3
 pr('1s frac upper and extra magnetic lo hi '+tag,bnd,lo,hi)
 assert lo>A('1e-11') or hi<A('1e-11')
 pr('running '+tag,*[(1+hard(x,R,g))*(N/Z if tag=='prior' else 1)-1 for x in (E*alpha**2/4,E,4*E,MP**2)])
def run():
 h=me*alpha**2/4
 Gp=me*alpha**5/2
 Go=me*2*(pi*pi-9)*alpha**6/(9*pi)
 pr('electron units, binding eV',electron,h)
 for name,V,data in [('para',Gp,'7990.9'),('ortho',Go,'7.0401')]:
  rate=V/hbar/10**6
  pr(name+' eV fraction ps rate ratio-1',V,V/h,10**12*hbar/V,rate,rate/A(data)-1)
 scores('prior',rho[:3],g)
 for k in range(7):
  v,j=opt(k,electron)
  pr('cap M>=me '+str(k),v,j,j/Z)
  # anchor of each optimum, then certified opposite signs
  a=electron
  mid=(a*((j-Z)/(4*(7+k))).exp()).mid()
  lo=mid*(1-A('1e-13'));hi=mid*(1+A('1e-13'))
  gl,zl=opt(k,lo);gh,zh=opt(k,hi)
  assert zl>Z>zh
  # analytic monotonicity of stress at fixed g for light rows
  G=gl.union(gh);mu=lo.union(hi)
  pr('root '+str(k)+' M/me M/MP g bracket',mu/electron,mu/MP,G,zl-Z,zh-Z)
  T,zz=metrics(k,mu,G)
  assert T.overlaps(B) and zz.overlaps(Z)
  scores(str(k),atom(k,mu,G),G)
if __name__=='__main__':run()
