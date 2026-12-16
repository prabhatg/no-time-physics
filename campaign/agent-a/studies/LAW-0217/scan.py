from flint import arb as A,ctx
from functools import lru_cache
ctx.prec=600
pi=A.pi(); B=8*A(2).log()/3; P=A(1)/3; L=B-P
MP=(B/(2*pi)).sqrt()
GeV=MP/A('1.22089e19')
elec=GeV*A('510998.95069')/10**9
Z=4*pi*A('137.036')
C=A('.0652038379215')
visible=[(4*v*v,A(1),1) for v in (elec,elec*A('206.7682830'),elec*A('3477.23'))]+[(4*(GeV*A(v))**2,A(w)/9,3) for v,w in [('.35',4),('.35',1),('.35',1),('1.5',4),('4.8',1),('173',4)]]
shapes={'G':(A(2),A(0),A(1)/6,A(0)), 'D':(A(2),-A(2)/3,A(1)/6,-A(1)/15),'S':(A(0),A(1),A(0),A(1)/10)}
charges={1:A(1),2:A(2)/3}
def fmt(x):return x.str(12)
def pr(label,*a):print(label,*map(fmt,a))
def rounded(x):return '%.10g'%float(x)
def parts(y,H,j,h):
 a=1-y*y
 f=y**3-3*a*(H-y)
 g=y**5-5*a*(H-y-y**3/3)
 m=y**3/2-3*a*(y-a*H)/4
 n=y**5/2-5*a*f/4
 return j*f+h*g,j*m+h*n
def charge(y,H,c,d):
 return 2*((c+d)*(H-y)-d*y**3/3)
def vis(u):
 b,z,m=A(0),A(0),A(0)
 rows=[]
 for a,r,n in visible:
  v=(1-a/u).sqrt()
  H=v.atanh()
  j=A(n)/6
  f,g=parts(v,H,j,A(0))
  b+=u*f
  m+=u*u*g
  z+=n*r*charge(v,H,*shapes['D'][:2])
  rows.append((a,u,v,H,j,A(0)))
 return b,z,m,rows
def light(y):
 u=6*L*y/21
 l=u;h=u+A('1e-27')
 assert vis(l)[0]<L*y<vis(h)[0]
 return vis(l.union(h))
@lru_cache(None)
def memo(num,den):
 return light(A(num)/den)
def solve_beta(z,c,d):
 # H=atanh beta, exact bracketing after point Newton
 x=(z/(2*(c+d))+1+d/(3*(c+d))).mid()
 for _ in range(6):
  v=x.tanh()
  x=(x-(charge(v,x,c,d)-z.mid())/(2*(c*v*v+d*v**4))).mid()
 eps=A('1e-19')
 for i in range(20):
  l=x-eps;h=x+eps
  if l>0 and charge(l.tanh(),l,c,d)<z<charge(h.tanh(),h,c,d):
   H=l.union(h)
   return H.tanh(),H
  eps*=10
 raise ValueError((z,c,d,x))
def heavy(k,shape,ch,eta,y,old):
 T,z,m,rows=old
 c,d,j,h=shapes[shape]
 unit=charges[ch]
 demand=(Z*(1-A(eta)/100)-z)/(k*unit**2)
 assert demand>0
 v,H=solve_beta(demand,c,d)
 j*=k;h*=k
 b,g=parts(v,H,j,h)
 top=(1-y)*L/b
 a=top*(1-v*v)
 assert a>0 and top>a
 rho=P/2+m+top**2*g
 assert (T+b*top).overlaps(L) and (z+k*unit**2*charge(v,H,c,d)).overlaps(Z*(1-A(eta)/100))
 return a.sqrt()/(2*GeV),top,rho,rows+[(a,top,v,H,j,h)]
def calc(k,shape,ch,eta,num,den):
 return heavy(k,shape,ch,eta,A(num)/den,memo(num,den))
def J(Q,rows):
 out=P*((1+Q)/Q).log()
 for a,u,v,H,j,h in rows:
  b=(1+a/Q).sqrt()
  f=2*H-2*b*(v/b).atanh()
  z=(1+a/Q)*f-2*a/Q*(H-v)
  w=(1+a/Q)*z-2*a/Q*(H-v-v**3/3)
  out+=j*z+h*w
 return out
def X(Q,rows):return 1-Q*J(Q,rows)/B
def diff(p,rows):
 q=p*p
 return 4*q*(J(q,rows)-J(4*q,rows))/B-A('.05')
def pc(data):return C*data[2].sqrt().sqrt()
def gate(data):return diff(pc(data),data[-1])
def crossing(data):
 l=A('.001');h=A('1')
 rows=data[-1]
 for i in range(40):
  x=(l+h)/2
  v=diff(x,rows)
  if v<0:l=x
  elif v>0:h=x
  else:break
 assert diff(l,rows)<0<diff(h,rows)
 return l.union(h)
def candidates():
 print('k,shape,charge_code,eta_percent,y,U,V,mass_GeV,rho,kc_MP,paired_excess,sign')
 for shape in shapes:
  for ch in charges:
   for eta in [0,1]:
    for k in range(5,25):
     for x in range(1,100):
      data=calc(k,shape,ch,eta,x,100)
      v=gate(data)
      m,V,rho,rows=data
      assert v>0 or v<0
      print(k,shape,ch,eta,x/100,*map(rounded,(rows[0][1],V,m,rho,pc(data)/MP,v)),1 if v>0 else -1,sep=',')
if __name__=='__main__':candidates()
