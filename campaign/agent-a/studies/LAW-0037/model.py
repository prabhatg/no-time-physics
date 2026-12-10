"""Local records and supplied resonances. All arrays act on memory, never on a time coordinate."""
import numpy as np

A = {'0':(0,0),'n':(1,0),'t':(2,0),'p':(1,1)}
B = {'0':(0,0),'r':(1,-1),'u':(2,-1),'v':(3,-1),'d':(2,0)}
train = [('nr','0u'),('nu','0v'),('tr','0v'),('t0','0d'),('pr','0d')]
held = [('pu','nd'),('tu','nv')]
for l,r in train+held:
    assert tuple(np.add(A[l[0]],B[l[1]])) == tuple(np.add(A[r[0]],B[r[1]]))

def local(a,b):
    return {i+j:np.kron(x,y) for i,x in a.items() for j,y in b.items()}

def unitary(rng,dim):
    q,r = np.linalg.qr(rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim)))
    return q*np.sign(r.diagonal().real)

def private(rng,levels,dim,alpha,beta):
    base = unitary(rng,dim)
    ideal,perturbed = {},{}
    for name,(e,c) in levels.items():
        u = np.exp(1j*(alpha*e+beta*c))*base
        v = unitary(rng,dim)
        kick = (v*np.exp(1j*rng.uniform(-.025,.025,size=dim)))@v.conj().T
        ideal[name],perturbed[name] = u,u@kick
    return ideal,perturbed

def binary(levels):
    return {i:np.diag(np.exp(2j*np.pi*e*np.array([1,5])/17)) for i,(e,_) in levels.items()}

def joint(extra):
    return {i+j: np.array([[np.exp(2j*np.pi*(e+f+extra*(e+f==3))/17)]])
            for i,(e,_) in A.items() for j,(f,_) in B.items()}
