"""Exhaustive affine charts of the P1 bundle after eliminating P2 and P4."""
from model import *
import subprocess,os,sys
import sympy as sp
def simplify(seed):
 a,b,c,d,e,f,g,h,u,v=sp.symbols('a b c d e f g h u v')
 C=[a,b,c,d,e,f,g,h,b*u,d*v,-a*u,-c*v]
 F=[sum(w*sp.prod(x**m for x,m in zip(C,t)) for t,w in poly.items()).expand() for poly in eqs(seed)]
 assert F[1]==F[3]==0
 return F[0],F[2],[(a,b),(c,d),(e,f),(g,h),(u,v)]
def run(seed,p):
 A,B,Y=simplify(seed)
 verts=0;commands=['ring R='+str(p)+',(x,y,z,w,t),dp;','option(redSB);','poly F,G; ideal I; matrix J[2][5];']
 X=sp.symbols('x y z w t')
 for bit in product(range(2),repeat=4):
  spec={q:int(i==j) for i,pair in zip(bit,Y) for j,q in enumerate(pair)}
  a,b=[q.subs(spec) for q in [A,B]]
  u,v=Y[-1]
  assert int(a.coeff(u)*b.coeff(v)-a.coeff(v)*b.coeff(u))%p
  verts+=1
 for bit in product(range(2),repeat=5):
  spec={q:(1 if i==j else x) for i,pair,x in zip(bit,Y,X) for j,q in enumerate(pair)}
  for k,q in zip('FG',[A,B]):
   commands.append(k+'='+str(q.subs(spec,simultaneous=True)).replace('**','^')+';')
  commands+=['J=jacob(ideal(F,G));','I=std(ideal(F,G)+minor(J,2));','if (I[1]==1) {print("pass");} else {print("FAIL'+str(bit)+'");}']
 commands.append('quit;')
 r=subprocess.run([os.environ.get('SINGULAR','Singular'),'-q'],input='\n'.join(commands)+'\n',capture_output=True,text=True,check=True)
 assert [x.strip() for x in r.stdout.splitlines() if x.strip() and not x.startswith('//')]==['pass']*32,(seed,r.stdout[:1500],r.stderr[:200])
 print('seed',seed,'prime',p,'unit ideals 32/32, base vertex determinants',verts,'/16',flush=True)
if __name__=='__main__':
 for seed in seeds:run(seed,int(sys.argv[1]) if len(sys.argv)>1 else 10007)
