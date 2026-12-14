"""All images are evaluated in the 26 invariant residue rows over Q(theta)."""
from columns import *

from itertools import chain
from z3 import Solver,Reals,sat,unsat
assert __debug__
L148=Path(os.environ["L148"])
def logged(name):
 r=s.zeros(26,3)
 lines=(L148/(name+'.log')).read_text().splitlines()
 assert sum('residual 0' in t for t in lines)==6
 for line in lines:
    if line.startswith('trace '):
        _,n,i,*v=line.split()
        assert n=='7'
        r[int(i),:]=s.Matrix([list(map(int,v))])/(12**7*(275 if name=='rival' else 1))
 return r
def value(v):
 return s.Matrix.hstack(v,s.zeros(v.rows,2))
def times_q(v):
 return s.Matrix.hstack(2*v[:,2],v[:,:2])
def block(v):
 w=times_q(v)
 return s.Matrix.hstack(*(x.reshape(78,1) for x in (v,w,times_q(w))))
def rank(group):
 r=s.Matrix.hstack(*(block(v) for v in group)).rank() if group else 0
 assert r%3==0
 return r//3
def check(name,group,target):
 u=rank(group)
 v=rank([*group,target])
 print(name,'rank',u,'augmented',v)
 assert v==u+1 and all(not any(A.T*f) for f in group)
cols={}
for line in open('response7.log'):
 if line.startswith('col '):
    _,name,o,d=line.split();d=int(d)
    key=(name,int(o))
    assert key not in cols
    cols[key]=s.zeros(26,3)
 else:
    pre,n,i,*v=line.split()
    assert pre=='trace' and n=='7'
    cols[key][int(i),:]=s.Matrix([list(map(int,v))])/(12**7*d)
names=['X0','X1','Y0','Y1','b00','b01','b10','b22','b33']
tang=[name for name in names if name!='b00']
assert len(cols)==50
raw=logged('original')
for name in ('original','transport','rival'):
 v=logged(name)
 print(name,'a.R7',A.T*v)
 assert A.T*v==s.Matrix([[0,0,-162]])
print('nonzero R7 rows (basis 1,q,q^2)',[(i,v) for i,v in enumerate(raw.tolist()) if any(v)])
by_order={o:[cols[k,o] for k in (tang if o==4 else names)] for o in [4,5,6,7]}
assert all(not any(x) for x in by_order[7])
assert all(cols[k,6]==value(g if k=='b00' else s.zeros(26,1)) for k in names)
assert all(cols[k,5]==value(R[:,j]) for j,k in enumerate(tang))
print('g',g.todok(),'a.g',A.dot(g))
print('normal order-five response after Lg',[(i,row)for i,row in enumerate(cols['b00',5].tolist()) if any(row)])
for o in (7,6,5,4):check('shape t^'+str(o),by_order[o],raw)
kern=[cols['K'+str(i),0] for i in range(15)]
bundle=[value(col) for col in J.columnspace()]+kern
G=K.T*F
assert G.rank()==2
for i,u in enumerate(kern):
 assert K.T*u==value(G[:,i])
check('bundle d4 kernel and d5 unrestricted',bundle,raw)
for order in (6,5,4):
 group=bundle+list(chain.from_iterable(by_order[k] for k in range(order,8)))
 check('bundle and shapes >= '+str(order),group,raw)
check('all tangents t^5 plus normal t^6, d4 fixed',by_order[5][:4]+by_order[5][5:]+by_order[6],raw)
assert rank(group+[logged('transport')-raw])==rank(group)
assert rank([value(g),value(J*L*g)])==1
assert rank([value(g),raw])==2
print('control g=JLg accepted, transported-source change absorbed')
# Adversarial linear system projected to a. q is a real or complex cube root.
u,v,dr,di=Reals('u v dr di')
for label,expected,conditions in [('projected image',unsat,[dr==0,di==0]),('extra radial term',sat,[])]:
 s0=Solver();s0.add(u**3-3*u*v*v==2,3*u*u*v-v**3==0,dr==162*(u*u-v*v),di==324*u*v,*conditions)
 print(label,s0.check());assert s0.check()==expected
