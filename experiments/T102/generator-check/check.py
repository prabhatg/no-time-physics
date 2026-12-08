"""Independent small-specimen joint classical-quantum generator integration."""
import csv
from pathlib import Path
import numpy as np
from scipy.linalg import expm
h=np.array([[0.,.4,0],[.4,.6,.2],[0.,.2,-.3]],complex)
ident=np.eye(3)
state=np.outer([1,0,0],[1,0,0]).astype(complex)
q=np.zeros((5,5))
for x in range(4):
    forward=(12-x)/16
    reverse=(4+x)/16 if x else 0
    q[x,x]=-forward-reverse
    q[x+1,x]=forward
    if x: q[x-1,x]=reverse
projectors=[np.diag([0,1,0]),np.diag([0,0,1])]
operators=[np.sqrt(.7)*p for p in projectors]+[ident-(1-np.sqrt(.3))*sum(projectors)]
liouv=-1j*(np.kron(ident,h)-np.kron(h.T,ident))
joint=np.zeros((63,63),complex)
joint[:36,:36]=np.kron(q[:4,:4],np.eye(9))+np.kron(np.eye(4),liouv)
for i,k in enumerate(operators):
    joint[(4+i)*9:(5+i)*9,27:36]=q[4,3]*np.kron(k.conj(),k)
initial=np.zeros(63,complex)
initial[:9]=state.ravel(order='F')
rows=[]
for end in (4,12,40):
    exact=(expm(end*joint)@initial).reshape(7,9)
    accum=np.zeros((3,3,3),complex)
    nodes,w=np.polynomial.legendre.leggauss(100)
    for t,weight in zip(end*(1+nodes)/2,end*w/2):
        dens=q[4,3]*expm(q*t)[3,0]
        u=expm(-1j*t*h)
        for i,k in enumerate(operators):
            v=k@u
            accum[i]+=weight*dens*v@state@v.conj().T
    error=max(np.max(abs(exact[4+i].reshape(3,3,order='F')-accum[i])) for i in range(3))
    assert error<1e-11
    rows.append([end,format(error,'.10g')]+[format(np.trace(a).real,'.12g') for a in accum])
with (Path(__file__).with_name('results.csv')).open('w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['deadline','max_density_matrix_error','toy_home','toy_bypass','toy_blank'])
    w.writerows(rows)
