# Agent B: arithmetic and table checks of LAW-0179 headline numbers.
import numpy as np, scipy.linalg as sl, sys, os
TSV=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../../agent-a/studies/LAW-0179/clocks/distance.tsv')
from scipy.special import exp1
from scipy.integrate import quad
# clock: count bias and fourth-root estimator
kept,total=1180550,1572864
r=kept/total; print("count ratio",r,"linear bias %",100*(r-1),"fourth-root %",100*(r**0.25-1),"ideal %",100*(0.75**0.25-1))
print("tag back-projection (3/4)^2+(1/4)^2 =",0.75**2+0.25**2)
# distance table
rows=[l.split() for l in open(TSV).read().split('\n')[1:] if l.strip()]
import collections
by=collections.defaultdict(list)
for L,x,y,z,E,rr,rh,rel in [r for r in rows if r[0].isdigit()]: by[int(L)].append((int(x),int(y),int(z),float(rr),float(rh),float(rel)))
for L in sorted(by):
    held=[abs(t[5]) for t in by[L] if t[3]>=4.99]
    print("L",L,"max |rel%| over spans>=5:",max(held),"n",len(held))
for t in by[256]:
    if (t[0],t[1],t[2]) in [(1,1,0),(1,0,0),(4,4,2)]: print("L256",t[:3],"true",t[3],"read",t[4],"rel%",t[5])
G=np.array([[1,.5,0],[.5,1,0],[0,0,1]])
for v in [(4,4,2),(4,-4,2)]: v=np.array(v); print("shear Gram |v|^2",v,v@G@v,"Euclid",v@v)
# heat contact: continuum target and W arithmetic
s0=1/(4*np.pi)
Cc=-0.5*quad(lambda l: exp1(s0*l)/(4*np.pi),0,np.inf)[0]
print("continuum D(s0)",quad(lambda l: np.exp(-s0*l)/(4*np.pi),0,np.inf)[0],"D(2s0)",quad(lambda l: np.exp(-2*s0*l)/(4*np.pi),0,np.inf)[0],"C",Cc,"W",2+12*Cc)
print("W from C=-2.15983046:",2+12*(-2.15983046))
D0,D2,L=.99199730,.98412251,128
print("Cauchy-Schwarz D0^2 <= d D(2s0), d=1-1/L^2:",D0**2,"<=",(1-1/L**2)*D2, D0**2<=(1-1/L**2)*D2)
print("target needs d >=",1/0.5,"; 1% tolerance needs d >=",0.99**2/0.505)
# exchange splitting and swap junction
print("exchange sqrt(U^2+4J^2)-U at U=16:",np.sqrt(16**2+4)-16)
M=-np.sqrt(2)*np.array([[4,1,1],[1,5,0],[1,0,5.]]); w,V=np.linalg.eigh(M); g=V[:,0]
print("junction eigenvalues",w,"ground |g|^2",np.round(g**2,12))
f=g*np.array([1,-1,1]); print("sign flip cost",f@M@f-w[0],"; P(y) at Jt=1",abs(sl.expm(-1j*M)@f)[2]**2)
