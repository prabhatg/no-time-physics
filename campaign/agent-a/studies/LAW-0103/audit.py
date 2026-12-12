from model import make
import numpy as np,json
from decimal import Decimal as D,getcontext
getcontext().prec=40
j=json.load(open('recoil.json'))
def datum(name,key):return list(map(D,j[name][key]))
q1,s1=datum('Rb87','q')
q2,s2=datum('Cs133','q')
a,u=datum('Rb87','Ar')
b,v=datum('Cs133','Ar')
r=q1*a/(q2*b)
variance=(u/a)**2+(v/b)**2-2*D(j['rho'])*u*v/(a*b)
sig=r*(variance+(s1/q1)**2+(s2/q2)**2).sqrt()
print('ratio residual ppb, sigma ppb, raw and expanded z',*(str(value) for value in ((r-1)*10**9,sig*10**9,(r-1)/sig,(r-1)/sig/D(j['expansion']))))
print('fractional multiplier on Rb to restore equality',1/r-1)

def small():
    # Independent real dense construction, MSB first.
    x,z,e=make(9)
    E=np.eye(2)
    X=np.array([[0,1],[1,0]])
    Z=np.diag([1,-1])
    def term(ops):
        y=[[1]]
        for i in reversed(range(9)):y=np.kron(y,ops.get(i,E))
        return y
    H=sum(x[i]*term({i:X})+z[i]*term({i:Z}) for i in range(9))
    H=(H+sum(w*term({i:Z,k:Z}) for i,k,w in e))/100
    lam,U=np.linalg.eigh(H)
    l0,l1=lam[:2]
    rival=lam+.03*(lam-l0)*(lam-l1)
    print('gap 01',l1-l0,'calibration error',rival[1]-rival[0]-(l1-l0),'last relative error',(rival[-1]-rival[0])/(lam[-1]-l0)-1)
    raw=np.loadtxt('small.csv',delimiter=',').reshape(5,2,512,5)
    for idx,sign in enumerate([1,-1]):
        v=np.zeros(512,complex)
        v[0]=1/np.sqrt(2);v[256]=1j*sign/np.sqrt(2)
        def go(g):return (np.exp(-.5j*np.outer(np.arange(5),g))*(U.T@v))@U.T
        w=go(lam)
        z=raw[:,idx,:,3]+1j*raw[:,idx,:,4]
        err=abs(w-z).max()
        assert err<1e-9 and abs(go((lam*7)/7)-w).max()<1e-12
        p=lambda state:(abs(state[:,1::2])**2).sum(1)
        print('9 spins sign, amplitude error, max rival site 0',sign,err,abs(p(w)-p(go(rival))).max())
        print('relative conserved H drift',abs((abs(go(rival)@U)**2@lam)/(abs(U.T@v)**2@lam)-1).max())
small()
def read(name):return np.loadtxt(name+'.csv',delimiter=',',skiprows=1).reshape(25,2,-1)
a=read('joint')
for case in ['joint','refine','cut','pin']:
    z=read(case)
    drift=abs(z[:,:,2:4]-z[0,:,2:4]).max(0)
    assert drift.max()<1e-8
    print(case,'norm and energy error',drift.max(0),'peak response XA XB wave connected',abs(z[:,0,4:8]-z[:,1,4:8]).max(0))
    print('max coherence, P15, battery excursion',np.hypot(z[:,:,12],z[:,:,13]).max(),z[:,:,11].max(),abs(z[:,:,8]).max())
    if case=='refine':
        print('all observable change',abs(a-z).max())
        assert abs(a-z).max()<1e-8
    if case=='cut':assert abs(z[:,0,4:8]-z[:,1,4:8]).max()<1e-9
    if case=='pin':assert z[:,:,11].max()==0
print('peak records register',abs(a[:,0,16:19]-a[:,1,16:19]).max(0))
print('acceptance excluding t=0',a[1:,:,15].min(),a[1:,:,15].max())
for z in a[:,0]:
    if z[0] in [1,3,6,9,12]:print('time, trigger, XA conditional, coherence, overlap',z[0],z[15],z[16],np.hypot(*z[12:14]),z[14])
