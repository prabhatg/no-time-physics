import itertools as I
import sympy as s
from sympy.polys.matrices import DomainMatrix as DM
axes=range(3)
pairs=list(I.combinations_with_replacement(axes,2))
def system(d,trace=True,div=True,reverse=False):
    rows={}
    col=0
    for a,b in I.combinations_with_replacement(range(6),2):
        if (d+int(reverse))%2 and a==b:continue
        for x in range(d+1):
            for y in range(d-x+1):
                m=(x,y,d-x-y)
                for i,j in sorted({(a,b),(b,a)}):
                    sign=1 if i<=j else (-1)**(d+int(reverse))
                    def add(r):
                        row=rows.setdefault(r,{})
                        row[col]=s.ZZ(sign)
                    p,q=pairs[i]
                    if p==q and trace:add(('T',j,m))
                    if div:
                        for h,l in sorted({(p,q),(q,p)}):
                            r=list(m)
                            r[h]+=1
                            add(('D',l,j,tuple(r)))
                col+=1
    M=DM(dict(enumerate(rows.values())),(len(rows),col),s.ZZ)
    r=M.rank()
    print(d,int(trace),int(div),len(rows),col,r,col-r)
    return col-r
print("d trace div rows columns rank nullity")
for d in [0,1,2,3,4,6]:system(d)
for d in (0,2,4):
    system(d,False)
    system(d,True,False)
print('equal-time antisymmetric kernel')
for d in range(6):system(d,reverse=True)
