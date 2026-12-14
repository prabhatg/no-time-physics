"""Generate explicit Singular constant matrices from monomial coordinates."""
from geometry import v,w
from bench import *
import subprocess,os
from itertools import chain
def run(q):
 code=[f'ring R={q},(x,y,z),dp;']
 expected=[]
 def test(label,expr,n):
  code.append(f'print({expr});')
  expected.append((label,n))
 def matrix(name,cols,n):
  cols=list(cols)
  keys=sorted(set(chain.from_iterable(cols)))
  index={k:i+1 for i,k in enumerate(keys)}
  code.append(f'matrix {name}[{len(keys)}][{len(cols)}];')
  for j,c in enumerate(cols):
   code.extend(f'{name}[{index[k]},{j+1}]={t%q};' for k,t in c.items() if t%q)
  test(f'{name} {len(keys)}x{len(cols)}',f'rank({name})',n)
 # h0(P2,O(d))=length(R/m^(d+1))-length(R/m^d).
 for i in range(1,10):
  test('ambient cumulative '+str(i),f'vdim(std(maxideal({i})))',i*(i+1)*(i+2)//6)
 p=shape(w)
 def derivative(i,j):
  r={}
  for m,t in p.items():
   if i in m:
    l=list(m);l.remove(i);k=mul(tuple(l),(j,))
    r[k]=r.get(k,0)+t*m.count(i)
  return r
 matrix('ambient',[derivative(i,j) for a in (x,y) for i in a for j in a],17)
 matrix('invshape',[p],1)
 f=monad(v)
 def shift(src,dst):
  return {(dst,k,m):t for k,r in enumerate(f[src]) for m,t in r.items()}
 def diag(k):
  return {(j,k,m):t for j,a in enumerate(f) for m,t in a[k].items()}
 def shear(m):
  return {(j,1,mul(m,k)):t for j,a in enumerate(f) for k,t in a[0].items()}
 def plus(rows):
  r={}
  for a in rows:add(r,a,1,q)
  return r
 matrix('gauge',[shift(i,j) for a in (x,y) for i in a for j in a]+[diag(0),diag(1)]+[shear(m) for m in M(1,1)],28)
 matrix('invgauge',[plus(shift(i,i) for i in a) for a in (x,y)]+[diag(0),diag(1),plus(shear((i,i+3)) for i in x)],4)
 matrix('maps',[{(j,k,m):t for j,a in enumerate(monad([int(i==l) for l in range(14)])) for k,b in enumerate(a) for m,t in b.items() if t} for i in range(14)],14)
 matrix('family',relations(1,v,None),18)
 # Project the full pair map by cyclic coinvariants in each phase.
 z=next(i for i in range(2,q) if pow(i,3,q)==1)
 def block(v,w,h):
  for r in relations(2,v,shape(w) if w else None):
   c={}
   for (k,m),t in r.items():
    if deg(m)[1]!=h[1]:continue
    b=orbit(m)[0]
    if len(orbit(m))==1 and h[0]:continue
    j=next(j for j in range(3) if rot(b,j)==m)
    add(c,{(k,b):t},pow(z,h[0]*j,q),q)
   if c:yield c
 for a,b in product(range(3),repeat=2):
  h=(a,b)
  n=sum(deg(m)[1]==b and m==orbit(m)[0] and (len(orbit(m))==3 or not a) for k,m in basis(2))
  for t,vec,sh in [('on',v,w),('off',v,[w[0]+1]+w[1:])]:
   matrix(f'{t}{a}{b}',block(vec,sh,h),n-int(t=='on' and a==0 and b!=0))
  if a==0 and b:
   matrix(f'weak{b}',block(v,None,h),39)
   matrix(f'move{b}',block(v[:3]+[1]+v[4:],w,h),40)
 # Cotangent of the weak jump by direct differentiation of a selected square minor.
 # Use independent modular elimination and compare to the exact review values below.
 normal=[150133,-43394,12368,-33412,36910,51424,24608,13784,-16066,2426,-61374,-17390]
 mf=[682432021807,-682432021807,-167660775508,-770160537941,337030739589,531636534787,-820684425347,427300294100,258476980338,10570906841,331742686681,-249455105017,19893740769,274893025882]
 for b in (1,2):
  def proj(v,w):
   for r in relations(2,v,shape(w)):
    c={}
    for (k,m),t in r.items():
     if deg(m)[1]==b:add(c,{(k,orbit(m)[0]):t},1,q)
    yield c
  cols=list(proj(v,w))
  piv=[]; R={}
  for j,r in enumerate(cols):
   a=reduce(r.copy(),R,q)
   if a:
    k=max(a)
    R[k]={l:t*pow(a[k],-1,q)%q for l,t in a.items()}
    piv.append(j)
  assert len(piv)==39
  u=next(i for i,l in enumerate(M(1,1)) if deg(l)[1]==b)
  piv.append(len(cols)-9+u)
  keys=sorted({k for j in piv for k in cols[j]})
  assert len(keys)==40
  A=f'jet{b}'
  code.append(f'matrix {A}[40][40];')
  def put(c,j,term):
   for k,t in c.items():
    vref=f'{A}[{keys.index(k)+1},{j+1}]'
    code.append(f'{vref}={vref}+({t%q})*{term};')
  for j,i in enumerate(piv):put(cols[i],j,'1')
  # d(det)/ds via the left and right null vectors, also checked by Singular rank
  import flint
  mat=flint.nmod_mat([[cols[j].get(k,0) for j in piv] for k in keys],q)
  right,d=mat.nullspace();left,e=mat.transpose().nullspace()
  assert d==e==1
  vals=[]
  for i in range(26):
   dvec=[int(i==j) for j in range(26)]
   D=list(proj(dvec[:14],dvec[14:]))
   vals.append(sum(int(left[keys.index(k),0])*t*int(right[j,0]) for j,l in enumerate(piv) for k,t in D[l].items())%q)
  assert vals[14]
  vals=[t*3*normal[0]*pow(vals[14],-1,q)%q for t in vals]
  print(q,'phase',b,'gradient x3',vals)
  assert vals==[t%q for t in mf+[3*j for j in normal]]
  test(A,'rank('+A+')',39)
  matrix('normals'+str(b),[dict(enumerate(vals)),{2:1,8:-1}],2)
 # Koszul source (-5,1),(-7,-1) and targets (-2,4),(-4,2)
 for i,j in [(-5,1),(-7,-1),(-2,4),(-4,2)]:
  a,b=-i-3,j
  def dim(n):
   if n<0:return '0'
   return f'(vdim(std(maxideal({n+1})))-'+(f'vdim(std(maxideal({n})))' if n else '0')+')'
  test(f'H2({i},{j})',dim(a)+'*'+dim(b),18 if i==-5 else 0 if a<0 or b<0 else 18)
 code.append('quit;')
 r=subprocess.run([os.getenv('SINGULAR','Singular'),'-q'],input='\n'.join(code)+'\n',text=True,capture_output=True,check=True)
 lines=[s.strip() for s in r.stdout.splitlines() if s.strip() and not s.startswith('//')]
 for line,(label,n) in zip(lines,expected,strict=True):
  print(q,label,line)
  assert line==str(n),(label,line,n,r.stderr)
for q in (10009,10039):run(q)
