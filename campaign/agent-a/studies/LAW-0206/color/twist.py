from tests import w,Y
from itertools import product
def charge(v):
    if len(set(v[:3]))>1:return 0
    return -3 if Y[w.index(v)]==0 else 1
Q=[charge(v) for v in w]
assert sorted(Q)==[-3]+[0]*12+[1]*3
assert sum(Q)==0 and sum(a**3 for a in Q)==-24
# singular twists in thirds of a period. Full 4^3 grid, all q != 0.
total=0
for j in product(range(3),repeat=3):
    modes=[(q,p) for q in Q if q for p in product(range(4),repeat=3)
           if all((3*k+q*l)%12==0 for k,l in zip(p,j))]
    assert len(modes)==(4 if not any(j) else 1)
    orient=sum(1 if q>0 else -1 for q,p in modes)
    total+=orient
    print('theta/2pi in thirds',*j,'active',len(modes),'orientation',orient,'min degeneracy',4**len(modes))
assert total==-24 and sum(a**3 for a in [1,-1,1,-1])==0
print('visible total',total,'required compensation',-total)
# Clifford generators using signs -1 empty, +1 occupied, even sector
def gamma(i,v):
    a=i//2
    sign=(-1)**v[:a].count(1)
    factor=1 if i%2==0 else -1j*v[a]
    return sign*factor, v[:a]+(-v[a],)+v[a+1:]
def gen(i,j,v):
    a,r=gamma(j,v);b,t=gamma(i,r)
    return 1j*a*b,t # 2M
for v in w:
    for i,j in product(range(10),repeat=2):
        a,x=gamma(i,v); b,y=gamma(j,x)
        c,X=gamma(j,v); d,Yy=gamma(i,X)
        assert y==Yy and a*b+c*d==2*(i==j)
bad=[]
for a,b in product(w,repeat=2):
    row={}
    for i in range(10):
        for j in range(i):
            s,u=gen(i,j,a);t,v=gen(i,j,b)
            row[u,v]=row.get((u,v),0)+s*t
    for (u,v),h in row.items():
        assert h.imag==0 and h.real==int(h.real)
        if h and charge(a)+charge(b)!=charge(u)+charge(v):
            bad.append((a,b,u,v,int(h.real)))
assert bad
print('4 sum M tensor M, directed charge-changing entries',len(bad))
a,b,u,v,h=bad[0]
print('witness',a,b,'->',u,v,'amplitude',h,'q',charge(a)+charge(b),'->',charge(u)+charge(v))
