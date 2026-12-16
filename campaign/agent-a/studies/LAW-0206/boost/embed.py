from band import *
I=diag([1,1])
f=M([[r(2).sqrt()],[1]])
def comm(X,Y):return X*Y-Y*X
def anti(X,Y):return X*Y+Y*X
def solve(D,Y):return M([[Y[i,j]/(D[i,i]+D[j,j]) for j in range(2)] for i in range(2)])
def quad(x,A):return real((star(x)*A*x)[0,0])
def low(A):
 a,b,d=real(A[0,0]),A[0,1],real(A[1,1])
 tiny(A-star(A))
 return (a+d-((a-d)*(a-d)+4*b*star(A)[1,0]).sqrt().real)/2
def pole(A,v,cost):
 B=A-v*star(v)/cost
 x=low(B)
 t=(A-I*x).inv()*v
 tiny(quad(v,(A-I*x).inv())-cost)
 return x,1/quad(t,I)
def trial(P,R,D,G,μ,h):
 # R rest tuple, D moving free Hamiltonian, G anti-Hermitian rotation
 d,u,v=R
 for s in (r(1),r('.01')):
  j=real(G[0,1])*s
  U=M([[j.cos(),j.sin()],[-j.sin(),j.cos()]])
  tiny(U*star(U)-I)
  A=d*d+s*anti(d,u)+s*s*(u*u+anti(d,v))
  B=U*A*star(U)
  tiny(low(A)-low(B))
  for mass in [r('1.50'),r('1.99')]:
   x=mass*mass
   tag=['pole',float(h),float(μ),P,float(s),float(mass),tick(low(A))]
   if low(A)<x:
    print(*tag,'below target' if low(A)>0 else 'unstable')
    continue
   assert low(A)>x
   cost=quad(f,(A-x*I).inv())
   assert cost>0
   y,t=pole(A,f,cost)
   tiny(y-x)
   z,w=pole(B,U*f,cost)
   tiny(z-x);tiny(t-w)
   g,j=pole(B,f,cost)
   if g<0 or g>4:
    print(*tag,'naive unbound or unstable',tick(g))
    continue
   ratio=r(4+P*P).sqrt()
   gap=(ratio-(P*P+g).sqrt())/(ratio-(P*P+x).sqrt())
   print(*tag,tick(cost),tick(t),tick(gap),tick(j/t),int(abs(gap-1)<r('.01')),int(abs(j/t-1)<r('.01')))
def main():
 print('units = 1e-10, abs display error below or equal to 1 tick')
 print('z0 e2 sectors',tick(z0),tick(e2),*map(len,shells))
 print('trace h mu P BornChange rawResidual raw1pct X01 delta4_00 _01 _11')
 print('pole h mu P lambda^2 m minMassSquared cost residue naiveGapScore naiveResidueScore gapPass residuePass')
 for h,mu in [(r(1),r('.5')),(r('.5'),r('.5')),(r(1),r('.25')),(r(1),r(0))]:
  d,u,v=R=band(0,h,mu)
  J=anti(d,u)
  L=anti(d,v)+u*u
  for P in range(1,7):
   D,U,V=band(P,h,mu)
   tiny(D*D-d*d-P*P*I)
   A=solve(D,J)
   B=solve(D,L-A*A)
   X=M([[0,(U[0,1]-A[0,1])/(D[1,1]-D[0,0])],[(U[1,0]-A[1,0])/(D[0,0]-D[1,1]),0]])
   tiny(X+star(X));tiny(X[0,1].imag)
   tiny(A+comm(X,D)-U)
   # Check all matrix entries of the transported Casimir through order four.
   T=B+comm(X,A)+comm(X,comm(X,D))/2
   tiny(T-star(T))
   tiny(anti(D,U)-J-comm(X,d*d))
   tiny(anti(D,T)+U*U-L-comm(X,J)-comm(X,comm(X,d*d))/2)
   delta=T-V
   db=real((U*U-u*u).trace())
   residual=real((anti(D,V)+U*U-L).trace())
   tiny(anti(D,delta).trace()+residual)
   assert abs(db)>0 and abs(residual)>0
   print('trace',float(h),float(mu),P,tick(db),tick(residual),int(abs(residual)*100<abs(db)),tick(X[0,1]),tick(delta[0,0]),tick(delta[0,1]),tick(delta[1,1]))
   if P>=5:trial(P,R,D,X,mu,h)
if __name__=='__main__':main()
