"""Per-mode inequalities underlying the interval checker."""
import z3 as z
assert __debug__

def check(name,*constraints):
    s=z.SolverFor("QF_NRA")
    s.add(*constraints)
    assert s.check()==z.unsat,name
    print("UNSAT",name)

x,y,t,b,h,g,k,d,m,u,r,v,w,s,e=z.Reals('x y t b h g k d m u r v w s e')

# Gauss constraint k.E=t. Gauge shifts add only k times a scalar.
D=x*x+y*y+b*b
check('Gauss minimum', D>0,x*u+y*v+b*w==t,D*(u*u+v*v+w*w)<t*t)
check('transverse projector', D>0,
      D*(u+x*s)-x*(x*(u+x*s)+y*(v+y*s)+b*(w+b*s)) != D*u-x*(x*u+y*v+b*w))
check('divided difference',k!=0,k*d==x-y,k*(d*m)!=(x-y)*m)
check('work sum',D>0,x*x/D+y*y/D+b*b/D!=1)

# One real component. Divide identity by d>0 and sum componentwise.
check('Schur square',d>0,
      d*(d*y*y+2*g*x*y) != (d*y+g*x)**2-g*g*x*x)
check('positive inverse order',d>0,k>d,d*u==1,k*v==1,u<=v)
check('opposite-charge antisymmetric recoil',h>0,
      (h*x*x+h*x*x+2*b*x*(-x))!=2*(h-b)*x*x)
check('trial quotient',d>0,d*y==-g,
      d*(2*g*y+d*y*y)!=-g*g)
# r trial deficit under threshold t. u subthreshold spectral weight.
check('visible spectrum',r>0,t>b,u>=0,u<=1,
      t-r>=b*u+t*(1-u),u*(t-b)<r)
check('two emission maps',x>=0,y>=0,m>=0,
      x*x+y*y==1,4*g*g<=4*m*x*x*y*y,g*g>m/4)
