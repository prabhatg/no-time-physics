from geometry import v,w
from bench import shape,monad
import sympy as s
import os, subprocess
a,b,c,d,u,t=s.symbols('a b c d u t')
variables=a,b,c,d
def chart(axis,i=2,j=0,edge=0):
 # equation x_i = a*x_r + b*x_s on dual patch i, and y_j=1
 X=[u,t];X.insert(i,a*u+b*t)
 Y=[c,d];Y.insert(j,s.Integer(1))
 if edge==1:X[i]=(a*u+b*t).subs(b,0)
 if edge==2:Y[0]=s.Integer(0)
 Z=X+Y if axis=='x' else Y+X
 def subst(poly):
  return s.expand(sum(x*s.prod(Z[l] for l in m) for m,x in poly.items()))
 eq=s.Poly(subst(shape(w)),u,t)
 r=[eq.coeff_monomial(u**(3-i)*t**i) for i in range(4)]
 if edge:return r
 block=monad(v)[:3] if axis=='x' else monad(v)[3:]
 top=[subst(F) for F,G in block]
 bot=[subst(G) for F,G in block]
 pf=s.expand(s.Matrix([top,[p.coeff(u) for p in bot],[p.coeff(t) for p in bot]]).det())
 return r,pf
def fmt(f):return str(f).replace('**','^').replace(' ','')
def singular(code):
 z=subprocess.run([os.getenv('SINGULAR','Singular'),'-q'],input=code+'\nquit;\n',text=True,capture_output=True,check=True)
 lines=[l.strip() for l in z.stdout.splitlines() if l.strip() and not l.startswith('//')]
 assert not any('?' in x for x in lines),lines[:15]
 return lines
def script(axis,p):
 code=[f'ring R={p},(a,b,c,d),dp; option(redSB); ideal I,J;']
 for i in [0,1]:
  for j in range(3):
   r=chart(axis,i,j,1)
   code.append('I='+','.join(map(fmt,r))+',b;print(std(I)[1]);')
 for j in [1,2]:
  r=chart(axis,2,j,2)
  code.append('I='+','.join(map(fmt,r))+',c;print(std(I)[1]);')
 r,f=chart(axis)
 code.append('I='+','.join(map(fmt,r))+';J=std(I);print(vdim(J));')
 code.append(f'poly Pf={fmt(f)};poly Jac=det(jacob(I));print(std(J+ideal(Jac))[1]);print(std(J+ideal(Pf))[1]);')
 return '\n'.join(code)
if __name__=='__main__':
 for axis in 'xy':
  for p in [10009,10039]:
   print(axis,p, singular(script(axis,p)),flush=True)
