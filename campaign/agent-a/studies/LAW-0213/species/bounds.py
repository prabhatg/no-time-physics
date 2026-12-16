from scan import *
import magnetic,single
def certificate(engine,n,Lh,Uh,Lu,Uu):
 # Check both U bounds throughout H interval, enclosing charge by separate monotonicity.
 a,b,u,v=map(A,(Lh,Uh,Lu,Uu))
 def at(x,y):
  return engine.balance(18,x,y)[1][-1][-1][3]
 def mk(H,k,U):
  beta=H.lower().tanh().union(H.upper().tanh())
  f,g=parts(beta,H,A(k)/6,A(0))
  return (U*f,U*U*g,(U*(1-beta**2),U,beta,H,A(k)/6,A(0)))
 def combined(x,y):
  w=x.union(y)
  base=vis(x);top=vis(y)
  H=at(x,a).union(at(y,b))
  T,M,R=mk(H,18,w)
  S,N,Q=mk(a.union(b),n,w)
  return base[0].union(top[0])+T+S-L, (R[0].sqrt()/(2*GeV),w,P/2+base[2].union(top[2])+M+N,vis((x+y)/2)[3]+[Q,R])
 right=combined(v,v)[0]; left=combined(u,u)[0]
 pr('n='+str(n)+' lower & upper stress margins',left.upper(),right.lower())
 assert left<0<right
 f,d=combined(u,v)
 assert f.contains(0)
 q=pc(d)**2
 def bounds(Q):
  # Exact known normalization B. Bound integral by U monotonicity at fixed Q
  upper=J(Q.lower(),vis(v)[3]+d[-1][-2:])
  lower=J(Q.upper(),vis(u)[3]+d[-1][-2:])
  return 1-Q*upper.union(lower)/B
 old=A('0.1255112985611','3e-13')
 r=d[-1][-2][0].sqrt()/(2*GeV)
 assert d[0]>10**4 and r>d[0] and bounds(A(4))/old<A('.99')
 pr('M1,M2 GeV; k/MP; rho; rho/MP^4; Xg(4); rel excess',d[0],r,pc(d)/MP,d[2],d[2]/MP**4,bounds(A(4)),bounds(A(4))/old-1)
 pr('H2 with half intensity, k/MP, fractional excess',pc(d)/MP*(A(1)/2).sqrt().sqrt(),(A(1)/2).sqrt().sqrt()-1)
 # Cross-check direct beta functions, extra VP and loop bound.
 vp=pi**-1/A('137.036')/Z*(elec*A('206.7682830'))**2*(18+n)/(9*(d[0]*GeV)**2)
 box=(18+n)/(pi*A('137.036'))*(elec/(d[0]*GeV))**4*(pi**2-A(29)/3)/(3*(pi**2-9))
 assert vp<A('1e-12') and box<A('1e-50')
 pr('upper extra muon VP, absolute heavy box fraction at leading order',vp,box)
certificate(single,1,'2.65380113412','2.65380113414','.22798391939','.22798391940')
certificate(magnetic,52,'1.90506925657','1.90506925659','.12628076171','.12628076172')
