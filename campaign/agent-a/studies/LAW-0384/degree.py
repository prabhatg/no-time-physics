"""Certificate of at least one growing mode on the entire normalized degree-four line."""
from zeros import A,E,R,C,Q,ctx,tail
# For each t in [-1,1], enclose an upper-half-plane zero of
# (1-t)d(z)+2t z d'(z) via Rouche on a circle. Newton only suggests centers.
def parts(z):
 h=z.log()
 a=A(z)+h*E(z)
 b=z*A.derivative()(z)+z*h*E.derivative()(z)+E(z)
 e=A.derivative()(z)+h*E.derivative()(z)+2*E.derivative()(z)+z*(A.derivative().derivative()(z)+h*E.derivative().derivative()(z))
 return a,b,e
def new(z,t):
 for _ in range(9):
  a,b,e=parts(z)
  z=(z-((1-t)*a+2*t*b)/((1-t)*b/z+2*t*e)).mid()
 return z
def poly(z):
 # bound on circle radius 2 around z, error in both log and 0362 truncation
 assert z.imag>2 and abs(z)>12 and abs(z)<85
 x=Q([z,1])
 G=E(x)
 p=2/abs(z)
 n=90
 logerr=sum(abs(v)*2**j for j,v in enumerate(G.coeffs()))*p**(n+1)/(1-p)
 assert logerr+tail<R('1e-35')
 L=Q([z.log()]+[(-1)**(j+1)/(j*z**j) for j in range(1,n+1)])
 U=A(x)+G*L
 V=x*U.derivative()*2-U
 return U,V
def verify(z,center,radius):
 U,V=poly(z)
 P=U+V*center
 # bound deviation from P[1]*delta on unit circle, Cauchy bound on derivative
 den=abs(P[1])
 err=abs(P[0])+sum(abs(x) for x in P.coeffs()[2:])+radius*sum(abs(x) for x in V.coeffs())+R('1e-31')
 return err/den
if __name__=='__main__':
 rows=[]
 for a,b,z in [(0,-100,C(-25,4)),(0,30,C(-25,4)),(30,100,C(-54,6))]:
  step=1 if b>a else -1
  for i in range(a,b,step):
   n=16 if i>=96 else 1
   for l in range(n):
    lo=min(i,i+step)*16+l*(16//n)
    hi=lo+16//n
    t=R(lo+hi)/3200
    z=new(z,t)
    c=C('%.10f'%float(z.real),'%.10f'%float(z.imag))
    v=verify(c,t,R(hi-lo)/3200)
    assert v<1,(i,l,c,v)
    rows.append([lo,hi,float(c.real),float(c.imag),float(v)])
 print('closed cells',len(rows),'unit radius','max ratio %.7f'%max(x[4] for x in rows))
 assert sorted(j for a,b,*_ in rows for j in range(a,b))==list(range(-1600,1600))
 print('smallest center height %.6f'%min(x[3] for x in rows))
 with open('disks.tsv','w') as f:
  print('left1600\tright1600\tx\ty\tboundRatioApprox',file=f)
  for row in sorted(rows):print('%d\t%d\t%.10f\t%.10f\t%.8f'%tuple(row),file=f)
