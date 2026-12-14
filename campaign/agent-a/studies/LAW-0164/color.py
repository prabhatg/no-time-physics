from pairing import *
v=(1,1,0,0,0,1,2,1,0,1,1,1,2,2)
w=(-1288180,300266,900798,1201064,600532,1351197,300266,600532,-1651463,150133,-1351197,-1050931)
sec=sectors((0,1),(1,0))
fq=[3,4,6,7,8,9,10,11,12,13]
labels=['w'+str(j) for j in range(1,11)]+['c2','c3','c5','c6']+['d'+str(i) for i in range(1,7)]
unit=lambda n,j:tuple(int(i==j) for i in range(n))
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
tt=(1,0);hh=(0,1)
def form(t):
 q,=dual(v,t)
 return [hyp(t,q,unit(12,j)) for j in range(12)]
H,T=form(hh),form(tt)
for t in chars:
 print(t,len(dual(v,t)),restriction(v,t,polynomial(w)))
 if t!=(0,0):print('normal',list(map(pair,form(t))))
def dot(f,w):return sum((a*b for a,b in zip(f,w)),zero)
print('h,t',pair(dot(H,w)),pair(dot(T,w)))
assert T==form(opp(tt))==[one]+[zero]*11
with open('threshold.csv','w') as file:
 out=csv.writer(file,lineterminator='\n')
 out.writerow(['motion','dDelta','dw0','dT_real_basis','dT_zeta','dlogT_a','dlogT_b'])
 for j,label in enumerate(labels):
  _,dw=tangent(hh,j)
  assert dw==tangent(opp(hh),j)[1]
  def dT(t):
   R,q,rows,M=helpers(t)
   dq=dict.fromkeys(q,zero)
   if j>=10:
    D=relations(2,t,unit(14,fq[j-10]))
    rhs=-(D*dm([[x] for x in q.values()]))
    dy=M*dm([rhs.to_list()[i] for i in rows]+[[zero]])
    assert (R*dy-rhs).is_zero_matrix
    dq={e:y[0] for e,y in zip(q,dy.to_list())}
   return dw+hyp(t,dq,w)-K(w[0])*hyp(t,dq,unit(12,0))
  u=dT(tt);assert u==dT(opp(tt))
  print(label,pair(dw),pair(u-dw))
  if label!='d1':assert u==dw
  out.writerow([label,-int(label=='d1'),pair(dw)[0],*pair(u),*pair(u/K(w[0]))])
