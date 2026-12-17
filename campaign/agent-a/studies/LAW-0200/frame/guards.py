from z3 import Reals, SolverFor, Or, unsat
def guard(name,*hyp):
    s=SolverFor('QF_NRA');s.set(timeout=12000)
    s.add(*hyp)
    answer=s.check()
    print(name,answer)
    assert answer==unsat

x,y,z,q,k,M,D,s,t,m,h,g,r,b,v,w,c=Reals('x y z q k M D s t m h g r b v w c')
guard('volume tadpoles', x>0,y>=0,x+c==0,-y+3*c==0)
guard('shear floor', x>=0,y>=0,z>=1,r==x+y+z,(x-y)**2>r*(x+y))
guard('shear no soft pole',x>=0,y>=0,z>=1,r==x+y+z,
      k>=0,k<2,2*r*(x-y)**2>=(4*r-k)*r*(x+y),x+y>0)
guard('adjacent covariant Laplacian transfer',M==(x*x+y*y-q)/2,(2*M-2*x*y)!=(x-y)**2-q)
guard('no quadratic lapse response',q>=0,(x-y)**2<=q,
      (x*x+y*y-q-2*x*y)**2>q*q)
guard('local times global',x>0,y>0,g>0,h>0,x*g==y*h,
      x/y!=h/g)
guard('detailed balance clock',x>0,g>0,b>0,h>0,x*g==q,b*q*h==g,x*h*b!=1)
guard('fixed coordinate gap rival',q>0,x>0,y>0,x!=y,g*x==q,g*y==q)
guard('uniform rest redshift',g==b,m+3*b== -t,g-4*b-m!=t)
guard('homogeneous bubble rescaling',x>0,y>0,g>0,
      (g*x+g*y)**2-z!=g*g*((x+y)**2-z/(g*g)))
guard('off-forward vertex',M==x*x+y*y-q/2,x==y,x>0,4*x*x-M*2!=q)
guard('divided difference',
      s==(x+r)**2-z,t==(y+r)**2-z,
      (x+r)*y*t-(y+r)*x*s!=(y-x)*(r*t+(y+r)*x*(x+y+2*r)))
guard('photon color mixed trace',x+y+z==0,g*x+g*y+g*z!=0)
guard('positive color response',x+y+z==0, Or(x!=0,y!=0,z!=0),x*x+y*y+z*z<=0)
guard('redshift source splitting',s>0,t>0,q>0,h>0,q==s*h,t==s*h/2,2*t!=q)
guard('curvature mixed sign',x>0,y>0,q>0,q<=1,(x-y)**2<q,
      (x*x+y*y-q-2*x*y)*(x*x+y*y-q+4+6*x*y)>=0)
guard('Einstein obstruction',x>0,y>0,k==x,k== -y)
guard('traceless Ricci',x== -y,z== -w,-2*(z+w+x*x+y*y+x*y)!= -2*x*x)
guard('trace partial integration',4*(x+y)*y-2*y*y!=4*x*y+2*y*y)
