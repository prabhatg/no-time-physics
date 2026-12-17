import numpy as np
from scipy.special import roots_legendre
from flint import arb as A,ctx
ctx.prec=160
L=A(2).log()
for name,a in [('radial_null',12*L),('aligned',90-24*L),('dephased',A(30))]:
    print(name,a.str(15),(a/30).str(15))
# brute directional average in lab frame with weights normalized to 4pi
def average(N):
    z,w=roots_legendre(N)
    a=np.pi*(np.arange(2*N)+.5)/N
    r=np.sqrt(1-z*z)[:,None]
    d=np.stack([r*np.cos(a),r*np.sin(a),np.broadcast_to(z[:,None],(N,2*N))],axis=-1)
    P=np.eye(3)-d[:,:,:,None]*d[:,:,None,:]
    # Each column of P is the projected incoming momentum axis
    matrix=[]
    for i in range(3):
        v=P[:,:,:,i];v=v/np.linalg.norm(v,axis=-1)[:,:,None]
        m=2*v[:,:,:,None]*v[:,:,None,:]-3*P
        assert np.max(abs((m*d[:,:,None,:]).sum(axis=-1)))<1e-8
        matrix.append(m)
    m=np.array(matrix)
    G=np.einsum('aijkr,bijkr,i->ab',m,m,w)/(4*N)
    coeff=np.exp(2j*np.pi*np.arange(3)/3)
    return [np.vdot(coeff,G@coeff).real,G.sum(),np.trace(G)]
for n in (24,64,128,256):
    t=average(n)
    print('polar_nodes',n,*['%.10g'%a for a in t])
assert max(abs(np.array(t)-[12*np.log(2),90-24*np.log(2),30]))<.001
for g in ['106.75','207.25','124.52493']:
    q=A('10.75')/A(g)
    delta=4*q**(A(4)/3)/7
    coef=43*q**(A(1)/3)/7
    print('g thermal free60 maxFreeAt.226',g,*[x.str(12) for x in [delta,coef*3/2,A('.226')/(A('.226')+coef)]])
