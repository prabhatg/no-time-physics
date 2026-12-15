from z3 import *
def guard(desc,*bad):
    s=SolverFor('QF_NRA')
    s.set(timeout=5000)
    s.add(*bad)
    status=s.check()
    print(desc,status)
    assert status==unsat

u,x,y,p,q,f,g,h,r,o,l,d,j,k,z,b,t,e = Reals("u x y p q f g h r o l d j k z b t e")
guard('radial impulse conserves charge',x*(q-u*y)-y*(p-u*x)!=x*q-y*p)
guard('work at unit pulse', ((p-x)**2+(q-y)**2-p*p-q*q)/2 !=
      (x*x+y*y)/2-p*x-q*y)
guard('cross term', (x-f*z)*(p-l*z)!=x*p-f*z*p-l*z*x+f*l*z*z)
guard('opposite impulse',g>0,f!=0,g-2*f*h+g*f*f==g,g+2*f*h+g*f*f==g)
guard('common gain cancels',g>0,r>0,k>0,(k*r)*(g+r)!=r*(k*g+k*r))
guard('differential gain rival and swap',g>0,r>0,r!=g,k*g==r,
      Or(k<=0, k*g*(g+r)!=r*(g+k*g), g*(g+r)==r*(g+k*g)))
guard('pulse probability',g>0,r>0,p*(g+r)==r,(2*p-1)*(g+r)!=r-g)
guard('two-outcome affinity',p>0,p<1,p!=Q(1,2),q>=0,r>=0,
      2*q*q==p,2*r*r==1-p,Or(q+r<=0,q+r>=1))
guard('TV upper from Cauchy',t>=0, b>=0,4*t*t<=(2+2*b)*(2-2*b),b*b>Q(19,100),
      t>=Q(9,10))
guard('TV lower via record overlap',x>=0,y>=0,x<=y,z*z==x*y,z>=0,x>z)
guard('squeezed kernel',g>0,j>0,4*g*j>1, k>0,4*g*j*k*k==1,Or(k>=1,4*(g*k)*(j*k)!=1))
guard('sum of inverses determinant',d==x*y-z*z,
      (d+g*y)*(d+j*x)-g*j*z*z!=d*((g+x)*(j+y)-z*z))
guard('affinity numerator',x>0,y>0,g>0,j>0,x*y-z*z>0,
      (g+x)*(j+y)-z*z<=(g*j)+(x*y-z*z))
guard('positive energy increment factor',x>=1,d>=0,y>=1,y*y==x*x+d,Or(y<x,(y-x)*(x+y)!=d))
guard('stress at isotropic strain',x==y,y==z,x+y-2*z!=0)
guard('stress shear freedom',x==1,y==1,z==-2,g>0,g*(x+y-2*z)<=0)
guard('half thermal variance', x>0,x<1,2*u*(1-x)==1+x,
      2*g*(1-x*x)==1+x*x,Or(u<=g,4*(u-g)**2!=4*g*g-1))
guard('half thermal trace', x>0,x<1,2*u*(1-x)==1+x,2*u*(1-x)**2!=1-x*x)
guard('lifted determinant',k*l==1,z*x-y*y==1,
      (p*k+q*z)*(p*l+q*x)-(q*y)**2!=p*p+q*q+p*q*(x*k+z*l))
guard('comparator optimum',p>0,q>p,r>=p,r<=q,
      x*(1+p)==p,y*(1+q)==q,z*(1+r)==r,Or(z<x,z>y))
