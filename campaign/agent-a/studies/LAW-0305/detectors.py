import numpy as np
from flint import arb as A,ctx
from math import ceil
ctx.prec=180
def h(n):return (n+1)*(n+1).log()-n*n.log()
for s in ['.01','.00001']:
    e=A(s)
    for name,x,y in [('both',e,e),('one',e,0)]:
        n=((A(3)/2+x)*(A(3)/2+y)).sqrt()-A(1)/2
        ds=h(n)-h(A(1));dk=A(2).log()*(x+y)/2
        print('modular',s,name,ds.str(11),dk.str(11),(ds/dk).str(12))
        if s=='.00001':assert abs(ds/dk-1)<A('.0001')
    print('displace',s,0,(A(2).log()*e).str(10))
# First root bracket from signed.py. Verify every rank under both endpoints.
t=A('1.510214644222','1e-13')
def budget(n):
    return 2/(9*A.pi())*t**(A(3)/2)*(3*A(n)/(2*A.pi()))**(A(3)/4)
print('rank4',budget(4).str(12))
v=0
for row in open('region.log'):
    a=row.split()
    if a[0] in ['missing','local']:
        p=0 if a[0]=='missing' else int(a[5])
        assert abs(budget(int(a[4]))-p)<A('.5')
        v+=1
assert v==90
print('ranks verified',v)
phi=(1+A(5).sqrt())/2
assert (phi/(phi**2+1))**2>A('.19999')
print('four-event floor leakage',(phi/(phi**2+1)).str(12))
Z=np.loadtxt('parent-records.log',max_rows=256)
for i,j,target in [(8,3,1-2**(-.25)),(10,5,.005),(15,5,.25-.067)]:
    y=Z[:,i]-Z[:,j]
    sd=np.std(y,ddof=1)
    print('instrument',i,'mean sd 5se_runs','%.8g %.8g'%(y.mean(),sd),ceil((5*sd/target)**2))
    if i==10:
        print('pilot offset included',ceil((5*sd/(target-abs(y.mean())))**2))
        print('at 128 runs',abs(y.mean())+5*sd/np.sqrt(128))
# Inherited auxiliary Hamiltonian. Use real couplings and open layer ends.
def model(m,t,s,g,full):
    n=4*m
    start=2*m-int(not full)
    H=np.zeros((2*n-start,)*2)
    idx=np.arange(n-1)
    H[idx,idx+1]=H[idx+1,idx]=np.where(idx%2,-1,t)
    H[np.arange(n),np.arange(n)]=np.tile([s,-s],2*m)
    i=np.arange(start,n)
    H[i,n+i-start]=H[n+i-start,i]=14.5*g
    return np.linalg.eigh(H)
for t in [2,4,6]:
    scores=[]
    for i in range(1,31):
        g=2*i
        last=[]
        for m in [2,4,8,16,32,64]:
            E,V=model(m,t,0,g,False)
            val=(V[2*m-2,abs(E)<=.05]**2).sum()
            b=(1-t**(-2))/(1-t**(-2*m))
            pred=b/(1+t*t*b/(14.5*g)**2)
            assert abs(pred-val)<1e-9
            last.append(val)
        scores.append(last)
        print('interface',t,i,*['%.11g'%a for a in last])
    y=np.array(scores)
    print('corner',t,'min max at 64, largest change 32 to 64','%.10g %.10g %.4g'%(min(y[:,-1]),max(y[:,-1]),abs(y[:,-1]-y[:,-2]).max()))
