"""Agent B independent checks of LAW-0152 geometry.md items (own code, own conventions)."""
import itertools,random,math,sympy as sp
random.seed(3)
# 1. H^*(B) for B=L3+L4=O(0,0,1,-1) on the (2,2,2,2) hypersurface in (P1)^4: Koszul, ambient Kunneth.
def p1(d):  # (h0,h1) of O(d) on P1
    return (d+1,0) if d>=0 else (0,-d-1)
def amb(D):
    h=[0]*5
    for choice in itertools.product([0,1],repeat=4):
        m=1
        for d,c in zip(D,choice): m*=p1(d)[c]
        h[sum(choice)]+=m
    return h
for name,D in [('B=L3',(0,0,1,-1)),('L3-L1',(-1,0,4,-1)),('L3-L2',(-1,2,-2,-1)),('L3-L5',(2,-2,3,-3))]:
    print(name,'ambient',amb(D),'twisted',amb(tuple(d-2 for d in D)))
# 2. L3-L5: H^1 = ker( H^2(A(-2)) --f--> H^2(A) ), both 24-dim.  Cech monomials.
def basis(D):
    # per factor: list of exponent of x (y exponent = d - a); H^0: 0<=a<=d ; H^1: a<=-1, d-a<=-1
    per=[]
    for d,c in zip(D,(0,1,0,1)):
        per.append(list(range(0,d+1)) if c==0 else list(range(d+1,0)))
    return list(itertools.product(*per))
src=basis((0,-4,1,-5));tgt=basis((2,-2,3,-3))
assert len(src)==len(tgt)==24
f={m:random.randint(-20,20) for m in itertools.product(range(3),repeat=4)}
idx={m:k for k,m in enumerate(tgt)}
M=sp.zeros(24,24)
D0=(0,-4,1,-5)
for c,s in enumerate(src):
    for m,coef in f.items():
        t=tuple(a+b for a,b in zip(s,m))
        if t in idx: M[idx[t],c]+=coef
print('L3-L5 multiplication rank',M.rank(),'of 24 -> H^1 dim',24-M.rank())
# 3. D-slopes at t=(a,a,1,1), a=(sqrt7-2)/3, kappa=12*sum_{i<j<k} t_i t_j t_k
t=sp.symbols('t1:5');a=(sp.sqrt(7)-2)/3
kap=12*sum(t[i]*t[j]*t[k] for i,j,k in itertools.combinations(range(4),3))
grad=[sp.diff(kap,x) for x in t]
L=[(1,0,-3,0),(1,-2,3,0),(0,0,1,-1),(0,0,1,-1),(-2,2,-2,2)]
pt={t[0]:a,t[1]:a,t[2]:1,t[3]:1}
print('slopes',[sp.nsimplify(sp.simplify(sum(l*g for l,g in zip(Li,grad)).subs(pt)/3)) for Li in L])
# 4. finite-mass overlap bound: M=[[t,1],[0,1]] style triangular, check min(p,q)<=sqrt(ml/(ml+mh))
worst=0
for _ in range(20000):
    A=[[random.uniform(-1,1),random.uniform(-3,3)],[0,random.uniform(-1,1)]]
    import numpy as np
    U,s,Vt=np.linalg.svd(np.array(A))
    ml,mh=s[1],s[0]
    p=abs(U[0,1]);q=abs(Vt[1,1])   # light left overlap with row 0 (up label carrying up Yukawas), light right with column 1
    worst=max(worst,min(p,q)/math.sqrt(ml/(ml+mh)))
print('max ratio min(p,q)/sqrt(ml/(ml+mh)) over 20000 triangular samples',round(worst,6))
# 5. one-loop running, closed form
a1,a2,a3=sp.Rational(3,5)*sp.Rational(1),0,0
aem,s2,as_=127.934,0.231,0.118
inv=[3/5*aem*(1-s2),aem*s2,1/as_]
def run(x,b,L):return [x[i]-b[i]/(2*math.pi)*L for i in range(3)]
x1=run(inv,(41/10,-19/6,-7),math.log(1000/91.19))
two=(36/5,2,-3);one=(33/5,1,-3)
# unknowns p=ln(Mx/1TeV), q=ln(MG/Mx): alpha1=alpha2 and alpha3=alpha1 at MG
import numpy as np
A_=np.array([[-(two[0]-two[1]),-(one[0]-one[1])],[-(two[2]-two[0]),-(one[2]-one[0])]])/(2*math.pi)
rhs=-np.array([x1[0]-x1[1],x1[2]-x1[0]])
p,q=np.linalg.solve(A_,rhs)
print('extra doublet threshold GeV %.4e  unification GeV %.4e  alpha^-1 %.3f'%(1e3*math.exp(p),1e3*math.exp(p+q),run(run(x1,two,p),one,q)[0]))
