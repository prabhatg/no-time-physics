from bounds import init,np
import sys,json
def records(W,L,e=.125,eta=0):
 i,w,light,G,O,J,U=init(W,L,e,eta)
 step=W/L
 q=np.minimum(i,L-i)*step
 for k in (0,L//W):
  P=2*k
  cap=np.minimum(q,P*step)*.706
  v=step*(.25 if P else .60)
  c=np.array([np.sum(g/(o-cap[j]-v)) for j,(g,o) in enumerate(zip(G,O))])
  M=c@J**2
  def current(j,R):
   return np.diag(J[j])[(i+j)%L]-np.diag(J[j,R-i])
  def sector(R):
   A=np.diag(w+w[R-i])-U
   # sum the exact signed Gram by putting in its four entries
   A-=np.diag(M+M[R-i])
   a=i[:,None]
   b=i[None,:]
   j=(b-a)%L
   F=c[j]*J[j,b]*J[j,(R-a)%L]
   return A+F+F.T
  exact=[sector(R) for R in i]
  tail=min(np.linalg.eigvalsh(A)[0]+cap[P-j]+2*v for j,A in enumerate(exact))
  def single(p,low):
   R=M if low else M*0
   l=w[p]-1
   u=min(w[p],min(w[p-i]-R[p-i]+[min(o) for o in O]))
   if low:u=min(u,min(w[p-i]-M[p-i]+cap+2*v))
   D=np.concatenate([o+w[p-j]-R[p-j] for j,o in enumerate(O)])
   g=np.concatenate([J[j,p]**2*G[j] for j in i])
   l=0.
   for _ in range(40):
    x=(l+u)/2
    if w[p]-x>sum_np(g/(D-x)):l=x
    else:u=x
   return l
  sum_np=np.sum
  floor=lambda a:int(np.floor(a*1e8))-2
  ceil=lambda a:int(np.ceil(a*1e8))+2
  one=[floor(single(j,True)) for j in range(L//2+1)]
  up=ceil(single(k,False))
  base=2*up/1e8
  a=np.array(one+one[-2:0:-1])/1e8
  edge=min(a[x]+a[y]+light[P-x-y if P-x-y>=-L else (P-x-y)%L] for x in i for y in i)
  H=np.diag(w+w[P-i])-U
  def pair(low):
   blocks=[]
   for j in i:
    R=(P-j)%L
    D,Q=np.linalg.eigh(exact[R] if low else np.diag(w+w[R-i])-U)
    A=current(j,P)
    blocks.append((Q.T@A,D))
   def root(c):
    z=base
    for _ in range(10):
     mat=H+c/L
     for (A,D),g,o in zip(blocks,G,O):
      mat-=(A.T@((g[:,None]/(o[:,None]+D-z)).sum(axis=0)[:,None]*A))
     z=np.linalg.eigvalsh(mat)[0]
    return z
   return (floor(root(0)),floor(root(.1))) if low else ceil(root(0))
  lo,raised=pair(True);hi=pair(False)
  print(W,L,P,'margin %.5f'% (tail-raised/1e8),'gap %.8f %.8f'%(edge-hi/1e8,base-lo/1e8),'contact %.6f'%((raised-hi)/1e7),file=sys.stderr)
  yield [W,L,P,one,up,lo,hi,raised]
if __name__=='__main__':
 for W in (8,16):
  for L in (16,32,48,64):
   for row in records(W,L):print(json.dumps(row),flush=True)
