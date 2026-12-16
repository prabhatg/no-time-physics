from scan import *
def balance(k,U,spec):
 b,z,m,rows=vis(U)
 j=A(k)/6
 if spec is not None:
  H=spec
  v=H.tanh()
  f,g=parts(v,H,A(1)/6,A(0))
  z+=charge(v,H,A(2),A(0))
  b+=f*U
  m+=U**2*g
  rows.append((U*(1-v*v),U,v,H,A(1)/6,A(0)))
 v,H=solve_beta((Z*A('.99')-z)/k,A(2),A(0))
 F,G=parts(v,H,j,A(0))
 a=U*(1-v*v)
 rows.append((a,U,v,H,j,A(0)))
 assert H>8 or spec is None
 return b+U*F-L,(a.sqrt()/(2*GeV),U,m+P/2+U*U*G,rows)
def one(k,spec=None):
 l=A('.01');h=A('.5')
 assert balance(k,l,spec)[0]<0<balance(k,h,spec)[0]
 for i in range(64):
  x=(l+h)/2
  f=balance(k,x,spec)[0]
  if f>0:h=x
  elif f<0:l=x
  else:break
 assert balance(k,l,spec)[0]<0<balance(k,h,spec)[0]
 u=l.union(h)
 # use full interval, or monotone endpoint estimates on calibrated H
 data=balance(k,u,spec)
 assert data[0].contains(0)
 return data[1]
if __name__=='__main__':
 l=A('.01');h=A('6')
 for k in [17,18,19,256]:
  x=one(k)
  pr('equal edge k='+str(k)+' M_GeV, U, rho, kc, kg, excess',x[0],x[1],x[2],pc(x)/MP,crossing(x)/MP,pc(x)/crossing(x)-1)
 # stress, charge constraints pass throughout the split interval
 for u in [A('.2'),A('.3')]:
  for s in [l,h]:
   f,d=balance(18,u,s)
   pr('u,H,shear margin,charged rapidity',u,s,f,d[-1][-1][3])
 for s in [l,h]:
  f=one(18,s)
  pr('H,gap',s,gate(f))
 assert gate(one(18,l))<0<gate(one(18,h))
 for i in range(42):
  x=(l+h)/2;g=gate(one(18,x))
  if g<0:l=x
  elif g>0:h=x
  else:break
 a=one(18,l);b=one(18,h)
 assert gate(a)<0<gate(b)
 pr('split rapidities, signs',l,h,gate(a),gate(b))
 for data in [a,b]:
  M,U,rho,rows=data
  pr('M_GeV, M2_GeV, U, rho, kc/MP, kg/MP, density/MP^4, Xg(4)',M,rows[-2][0].sqrt()/(2*GeV),U,rho,pc(data)/MP,crossing(data)/MP,rho/MP**4,X(A(4),rows))
