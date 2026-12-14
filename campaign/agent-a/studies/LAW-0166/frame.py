"""Real tangent calculation over rational pairs x+yJ, J²=-3. No metric fitted."""
from csv import DictReader
from sympy import Matrix as M, Rational as R, zeros, eye
def read(s):
 with open(s+'.csv') as f:return list(DictReader(f))
Y=read('dirac');jets=read('jets');thr=read('threshold')
blocks=('Qu','Qd','Le','LN')
names=[t['motion'] for t in thr if t['dDelta']=='0']
assert len(names)==19
def pair(a,b):return (R(a)-R(b)/2,R(b)/2)
def field(t,k):return pair(t[k+'a'],t[k+'b'])
def matrix(pairs):
 a,b=map(lambda s:M(3,3,s),zip(*pairs))
 return a.row_join(-3*b).col_join(b.row_join(a))
def vec(m):return m[:,:3].reshape(18,1)
J=zeros(3).row_join(-3*eye(3)).col_join(eye(3).row_join(zeros(3)))
gens=[]
for i in range(3):
 for j in range(i,3):
  for w in range(1+(j!=i)):
   g=zeros(6)
   g[i+3*w,j]=1;g[j+3*w,i]=(-1)**w
   g[:,3:]=J*g[:,:3]
   gens.append(g)
assert len(gens)==9
y={};dy={};ph={}
for k in blocks:
 t=[t for t in Y if t['tensor']==k]
 assert [(int(u['row']),int(u['col'])) for u in t]==[(i,j) for i in range(3) for j in range(3)]
 A=y[k]=matrix([field(u,'') for u in t])
 inv=A.inv()
 for d in names:
  t,=[t for t in jets if (t['direction'],t['block'])==(d,k)]
  D=dy[k,d]=matrix([field(t,f'dY{i}{j}_') for i in range(3) for j in range(3)])
  h=inv*D
  a,b=field(t,'dlogdet_')
  assert (h[:3,:3].trace(),h[3:,:3].trace())==(a,b)
  assert not d.startswith('w') or D==zeros(6)
  ph[k,d]=(b,a) # arg / sqrt3 for path q=xi, J*xi respectively
for t in thr:
 if t['motion'] in names:
  a,b=field(t,'dlogT_')
  assert b==0 and a==R(t['dw0'])/(-1288180)
  ph['T',t['motion']]=(b,a)
def stack(a):return M.vstack(*a)
def cols(a):return M.hstack(*a)
def action(k,s,g):
 A=y[k]
 return J*g*A if k[0]==s else A*J*g if k[1]==s else zeros(6)
def rank(A):return A.to_DM().rank()
dirs=[(d,j) for d in names[10:] for j in (0,1)]
B=cols([stack([vec(action(k,s,g)) for k in blocks]) for s in 'QudLeN' for g in gens])
T=cols([stack([vec((J if j else eye(6))*dy[k,d]) for k in blocks]) for d,j in dirs])
for label,rows in [('quark',slice(0,36)),('lepton',slice(36,72)),('joint',slice(0,72))]:
 b,t=B[rows,:],T[rows,:]
 r,s,h=map(rank,(b,t,b.row_join(t)))
 print(label,'unitary rank, bundle rank, joined rank, surviving real dimensions',r,s,h,18-h+r)
# Verify an integer minor rank lower bound independently modulo two primes
from sympy.polys.matrices import DomainMatrix
from sympy import GF
for p in (1000003,1000033):
 for mat in (B,T,B.row_join(T)):
  m=mat.to_DM().clear_denoms()[1].convert_to(GF(p))
  assert m.rank()==rank(mat)
 print('rank verified mod',p)
ker=B.row_join(T).to_DM().to_field().nullspace().to_Matrix()[:,54:]
assert rank(ker)==18-h+r
def row(k):return M([[ph[k,d][j] for d,j in dirs]])
u,d,l,t=map(row,['Qu','Qd','Le','T'])
for w in (0,1):
 N=u+d+w*t
 E=(8*u+2*d+6*l+2*w*t)/3
 assert E-8*N/3==2*(l-d-w*t)
 P=N.col_join(E)
 print('triplet weight',w,'N,E rank before and on unitary solutions',rank(P),rank(P*ker.T))
 for i in range(18):
  for j in range(i+1,18):
   det=N[i]*E[j]-N[j]*E[i]
   if det:
    v=eye(18)[:,j]-N[j]/N[i]*eye(18)[:,i] if N[i] else eye(18)[:,i]
    assert (N*v)[0]==0 and (E*v)[0]!=0
    print('frame-only color null',[(dirs[k],str(x)) for k,x in enumerate(v) if x],
          'photon/sqrt3',(E*v)[0],'adds rank',rank(B.row_join(T*v))-r)
    break
  else:continue
  break
# Arbitrary four real normalizations. Also relax sharing of each left unitary.
C=cols([stack([vec(y[k]) if k==l else zeros(18,1) for k in blocks]) for l in blocks])
A=cols([stack([vec(J*g*y[k]) if k==l else zeros(18,1) for k in blocks])
        for l in ('Qd','LN') for g in gens])
for label,M0 in [('four scales',B.row_join(C)),('no mixing constraints',B.row_join(A)),
                 ('free scales and independent left rotations',B.row_join(C).row_join(A))]:
 print(label,'rank and surviving dimensions',rank(M0),18+rank(M0)-rank(M0.row_join(T)))
assert rank(B)==52 and rank(B.row_join(T))==70
for label,C0 in [('one scale',C*M([1]*4)),('two Higgs',C*M([[1,0],[0,1],[0,1],[1,0]])),
                 ('four scales',C)]:
 Z=B.row_join(C0).row_join(T).to_DM().to_field().nullspace().to_Matrix()
 V=Z[:,-18:].T
 print(label,'solutions and N,E rank, w=0,1',rank(V),*[rank((u+d+i*t).col_join(l-d-i*t)*V) for i in (0,1)])
# Exploratory existence witness, allowing four independent real log rescalings.
# Choose the free complex shape w1 to set dT=dw0=0, in either matching convention.
from csv import writer
P=(u+d).col_join((8*u+2*d+6*l)/3)
ii=(P*V).rref()[1]
assert len(ii)==2
W=Z[list(ii),:].T
x=W*(P*W[-18:,:]).inv()*M([0,1])
assert B.row_join(C).row_join(T)*x==zeros(72,1) and P*x[-18:,:]==M([0,1])
weight={t['motion']:R(t['dw0']) for t in thr}
fix=[-sum(weight[d]*x[i-18] for i,(d,k) in enumerate(dirs) if k==j)/weight['w1'] for j in range(2)]
with open('witness.csv','w') as out:
 wr=writer(out,lineterminator='\n')
 wr.writerow(['component','value'])
 for k,q in zip([s+str(i) for s in 'QudLeN' for i in range(9)]+list(blocks)+[d+'_'+str(j) for d,j in dirs]+['w1_0','w1_1'],list(x)+fix):wr.writerow([k,q])
 print('E/sqrt3=1, N=0, dT=0. entries below show signed scale corrections in 1e-6 bins')
 for k,a in zip(blocks,x[54:58]):print(k,a*10**6//1,-(-a*10**6//1))
