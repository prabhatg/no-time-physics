from boost import *
def props():
 n,N,k,R=10,26,128,2
 Q=ingredients(get(n,N,0,k,R));L=len(orbits(N))
 D0,h0,V0,v0,u0=Q
 masses=[A('1.50'),A('1.99')]
 costs=[susceptibility(h0,get(n,N,0,k,R)[3],m,True) for m in masses]
 for mode in ['lab','both']:
  prior={}
  for P in (0,1,2,3):
   D,H,V,f,u=ingredients(get(n,N,P,k,R))
   if mode=='both':
    for i in range(D.nrows()):
     for j in range(D.ncols()):
      if i//L!=j//L:V[i,j]=V0[i,j]
    u=u0
   X=D*D+V
   for tag,m,c in zip((150,199),masses,costs):
    y=bound(X,f+u,c)
    h=arb_mat(X)
    for j in range(X.nrows()):h[j,j]-=y*y
    t=h.solve(f+u)
    Rb=c*c/(2*(t.transpose()*t)[0,0])
    if P==0:
     assert y.contains(m)
     Rd=2*Rb/(64*m*m)
     work=[1+8*Rd*z/(m*m+z) for z in (1,4)]
     print('partner',mode,tag,*[b for x in [Rb,Rd,*work] for b in tick(x)])
     prior[tag]=(Rb,m*m)
    else:
     rb,z=prior[tag]
     v=(y*y-z)/(2*P-1)
     prior[tag]=rb,y*y
     print('motion',mode,tag,P,*[b for x in (Rb,Rb/rb,v) for b in tick(x)])
if __name__=='__main__':props()
