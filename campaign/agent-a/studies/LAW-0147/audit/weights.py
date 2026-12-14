"""Which shape derivatives can survive the residue selection rule?"""
from itertools import product
from variation import Base
from obstruction import phase,G
def analysis(f):
    z=f.index('0')
    base=Base(f)
    def wt(u):
        i,j,k,x=u[:4]
        return phase(u[:4])+((x[z]+G[i][3][z]-G[j][3][z])%3,)
    shapes={name:wt((-1,10,0,next(iter(op.eq.values()))[0][0])) for name,op in base.pars.items()}
    E=(0,0,0,0,2)
    cases=[[16],[24],[25],[16,24]] if f=='0111' else [[22],[23]]
    for ids in cases:
        W=[]
        for i in ids:
            w,=set(map(wt,base.A[i]))
            W.append(w)
        print(f,ids,W)
        for n in range(2,8):
            mask={tuple(sum(m*d for m,d in zip(row,j))%3 for row in zip(*W)) for j in product(range(n+1),repeat=len(W)) if sum(j)==n}
            print(n,[name for name,s in shapes.items() if tuple((a-b)%3 for a,b in zip(E,s)) in mask])
if __name__=='__main__':
    for f in ['0111','1110']:analysis(f)
