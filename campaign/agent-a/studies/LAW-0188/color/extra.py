from repeated import *
import influence as z
from su import get,build
def check(d,n,r):
    X,R=get(d,n,r)
    E,F,size,sel,small,S,H=build(R,np.random.default_rng([1885,d,n,r]))
    use=np.zeros(len(E),bool);use[S[:,1]]=True
    # Independent word construction, root cancellation and parity.
    byhead=[set() for t in R]
    words=[[q+1] for q in range(len(E))]
    for i,j,k,l in S:
        words[j]=reduceword(inverse(words[i])+words[k]+words[l]+words[j])
        byhead[E[j,1]].add(int(j+1))
    past=[set().union(*(byhead[i] for i in np.where(R[:,t])[0])) for t in range(n)]
    for row,(i,j,k,l) in enumerate(F):
        x,y=E[i,0],E[j,1]
        if not past[y]:continue
        w=reduceword(words[i]+words[j]+inverse(words[l])+inverse(words[k]))
        odd={j for j,m in Counter(map(abs,w)).items() if m%2}
        if not odd&past[y] or not all(use[j-1] for j in odd):continue
        if z.testword(w,use) is not None:continue
        try:
            v=integrate(w,use)
            assert v>0 or v<0
            msg='%.10g'%float(v)
        except ValueError:msg='unresolved'
        print(d,n,r,row,len(odd&past[y]),len(odd&past[x]),msg)
if __name__=='__main__':
    print('d n r face later inside mean')
    t=np.genfromtxt('influence.log',names=True)
    for row in t[t['unknown']>0]:
        check(*map(int,list(row)[:3]))
