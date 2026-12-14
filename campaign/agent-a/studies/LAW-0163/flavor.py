from pairing import *
v=(1,1,0,0,0,1,2,1,0,1,1,1,2,2)
w=(-1288180,300266,900798,1201064,600532,1351197,300266,600532,-1651463,150133,-1351197,-1050931)
sec=sectors((0,1),(1,0))
fq=[3,4,6,7,8,9,10,11,12,13]
labels=['w'+str(j) for j in range(1,11)]+['c2','c3','c5','c6']+['d'+str(i) for i in range(1,7)]
unit=lambda n,j:tuple(int(i==j) for i in range(n))
base=list(csv.reader(open('dirac.csv')))[1:]
def entries(k,l,q):
 t=plus(k,l)
 def productval(X,Y):
  i,u=X;j,w=Y
  total=zero
  for z,m in enumerate(orbit(w)):
   a,c=project(add(u,m),t)
   if c:total+=phase(-z*l[0])*c*q[i+j,a]
  return total/K(3)
 return dm([[productval(x,y) for y in family(v,l)] for x in family(v,k)])
@cache
def helpers(t):
 R=relations(2,t,v)
 q,=dual(v,t)
 j=next(i for i,e in enumerate(space(2,t)) if q[e])
 rows=list(R.transpose().rref()[1])
 assert len(rows)==39
 T=dm([R.to_list()[l] for l in rows]+[[K(a) for a in unit(40,j)]])
 return R,q,rows,T.inv()
def hyp(t,q,w):return hypersurface(t,q,polynomial(w))[0]
@cache
def tangent(t,j):
 R,q,rows,T=helpers(t)
 qc=dm([[c] for c in q.values()])
 if j<10:
  n={e:zero for e in q};dh=hyp(t,q,unit(12,j+1))
 else:
  # monad is linear in 14 entries. Keep the frame rows even when a coefficient becomes zero.
  M=relations(2,t,unit(14,fq[j-10]))
  rhs=-(M*qc)
  dq=T*dm([rhs.to_list()[i] for i in rows]+[[zero]])
  assert (R*dq-rhs).is_zero_matrix
  n={e:a[0] for e,a in zip(q,dq.to_list())}
  dh=hyp(t,n,w)
 dw=-dh/hyp(t,q,unit(12,0))
 assert not hyp(t,q,w) and not (dh+dw*hyp(t,q,unit(12,0)))
 return n,dw
answers={};data=[];derivatives=[]
for name in blocks[:4]:
 k,l=[opp(sec[h]) for h in name];t=plus(k,l)
 Y=entries(k,l,dual(v,t)[0])
 assert Y==tensor(v,k,l)
 for i,row in enumerate(Y.to_list()):
  for j,e in enumerate(row):assert [name,str(i),str(j),*pair(e)] in base
 assert Y.det()
 print(name,'recovered',pair(Y.det()))
 for j,label in enumerate(labels):
  n,dw=tangent(t,j)
  assert answers.setdefault(j,dw)==dw
  D=entries(k,l,n)
  logdet=sum((a[i] for i,a in enumerate((Y.inv()*D).to_list())),zero)
  data.append([name,label,*pair(dw),-int(label=='d1'),*pair(logdet)])
  derivatives.append([u for row in D.to_list() for u in row])
  if j<10:assert D.is_zero_matrix
assert len(data)==80
for j,label in enumerate(labels):print(label,'dw0',pair(answers[j]),'Delta',-int(label=='d1'))
V=dm([sum([derivatives[20*i+j] for i in range(4)],[]) for j in range(20)])
print('stacked derivative rank',V.rank())
assert V.rank()>0
with open('jets.csv','w') as f:
 out=csv.writer(f,lineterminator='\n')
 out.writerow('block direction dw0_a dw0_b dDelta dlogdet_a dlogdet_b'.split()+['dY'+str(i)+str(j)+'_'+x for i,j,x in product(range(3),range(3),'ab')])
 for row,D in zip(data,derivatives):out.writerow(row+sum([list(pair(u)) for u in D],[]))
