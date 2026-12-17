from towers import *
# rows with optional movement of neutralizations from a=8 to a=2
def fit(k,loss,move=0,scale='1'):
 def rows(M,g):
  out=base(M,g)
  for j,remove in [(0,move),(2,loss-move)]:
   a,u,c,d=out[j]
   out[j]=(a,u,c,A(rows0[j][1]-remove)/3)
  out[-1]=(4*M*M,4*M*M+12/g,A(2*k),A(0))
  return out
 def opt(M):
  g=solve(lambda x:B-score(k,M,x,False)[0],1,128,158)
  z=sum(at0(*r) for r in rows(M,g))
  return g,z
 goal=Z*A(scale)
 m=(electron*((opt(electron)[1]-goal)/(4*k)).exp()).mid()
 l=m*(1-A('1e-16'));h=m*(1+A('1e-16'))
 gl,zl=opt(l);gh,zh=opt(h)
 assert zl>goal>zh
 M=l.union(h);g=gl.union(gh)
 assert score(k,M,g,False)[0].overlaps(B)
 return M,g,rows(M,g)
rows0=rows
def current(Q,R):
 # positive Q is spacelike. Stable through GeV and higher with internal 1024-bit evaluation.
 return sum(value(-Q,r) for r in R)/Z
def primitive(a,u):
 y=(1-a/u).sqrt();p=y.atanh();r=(y*u/a+p)/2
 t=(y*(u/a)**2+3*r)/4
 o=[]
 for i in range(3):
  t-=r;r-=p;p-=y**(2*i+1)/(2*i+1)
  o.append(2*a*a*t)
 return o[1:]
def lum(k,M,g):
 v=P/2
 for a,u,c,d in stressrows(k,M,g):
  f,t=primitive(a,u)
  v+=c*f+d*t
 return v
def inputs(k=5,loss=62,move=0):
 M,g,R=fit(k,loss,move)
 A0,A1=map(sum,zip(*(weights(*r) for r in R)))
 assert sum(at0(*r) for r in R).overlaps(Z)
 C0=Z/A0
 return M,g,R,C0,A1*Z/A0**2,A0,A1
def run():
 for k,loss,move in [(5,62,0),(5,0,0),(6,68,0),(6,0,0),(5,62,1),(5,62,2),(5,62,10),(5,62,62)]:
  M,g,R,C0,W,A0,A1=inputs(k,loss,move)
  UV=pi*alpha*W/4
  print('case',k,loss,move,'stable',UV<1)
  assert UV<1 or UV>1
  pr('mass/GeV g M0 M1 C W',M/GeV,g,A0,A1,C0,W)
  pr('UV alpha, ratio, margin, effective eta',W*alpha,UV,1-UV,1/W)
  pk=cross(k,M,g,True);ca=A('.0652038379215')*lum(k,M,g).sqrt().sqrt()/MP
  fk=1/(C0.sqrt()*MP)
  pr('slope, inverse rms, paired, causal in MP',fk,fk/A(6).sqrt(),pk,ca)
  pr('relative to paired: slope, inverse rms, causal',fk/pk-1,fk/(pk*A(6).sqrt())-1,ca/pk-1)
  assert ca*99>101*pk
if __name__=='__main__':run()
