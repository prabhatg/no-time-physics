"""Post-primary local test. Recover both quadratures for a spanning input set."""
import numpy as np
import csv
from model import A,B,train,joint,local,binary
from readout import compare,tol

def parity():
    k=np.array([1,5,5,1])
    return {i+j:np.diag(np.exp(2j*np.pi*(e+f)*k/17))
            for i,(e,_) in A.items() for j,(f,_) in B.items()}

def lift(extra):
    return {k:v[0,0]*np.eye(4) for k,v in joint(extra).items()}

states=np.array([[1,0],[0,1],[1,1],[1,1j]],complex)
states/=np.linalg.norm(states,axis=1)[:,None]
inputs=[np.kron(a,b) for a in states for b in states]
rho=[np.outer(x,x.conj()) for x in inputs]
assert np.linalg.matrix_rank(np.array(rho).reshape(16,16))==16
def expect(l,r,s):
    d,_,q=compare(l,r,s)
    return 1-2*d+1j*q

def fmt(x):
    return format(x,'.11g') if abs(x)>1e-14 else '0'

def spread(v):
    return max(abs(x-y) for row in v for x in row for y in row)
summary={}
with open('neutral.csv','w') as out:
    rec=csv.writer(out,lineterminator='\n')
    rec.writerow(['case','A','B']+[k+t for k in ['x0','xr','xu','y','z'] for t in ['_re','_im']])
    for name,w in [('linear',lift(0)),('energy3',lift(4)),('binary',local(binary(A),binary(B))),('parity',parity())]:
        pairs=[('n0','00'),('nr','0r'),('nu','0u'),('0u','0r'),('0v','0u')]
        vals=np.array([[expect(w[l],w[r],s) for l,r in pairs] for s in rho])
        for k,row in enumerate(vals):
            rec.writerow([name,k//4,k%4,*[fmt(x) for z in row for x in [z.real,z.imag]]])
        x0,xr,xu,y,z=vals.T.reshape(5,4,4)
        metrics=[max(abs(xr-y).max(),abs(xu-z).max()),
                 max(abs(xr-x0).max(),abs(xu-x0).max()),
                 max(spread(x0),spread(y.T))]
        bad=[bool(m>tol) for m in metrics]
        summary[name]=bad
        print(name,'exchange / setting / remote defects',*[fmt(m) for m in metrics])
        if name=='energy3':
            assert np.max(abs(xu/x0-np.exp(2j*np.pi*4/17)))<tol
assert summary=={'linear':[False]*3,'energy3':[False,True,False],
                 'binary':[True,False,False],'parity':[False,False,True]}
