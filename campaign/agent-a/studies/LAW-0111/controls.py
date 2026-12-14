"""Blind and split controls with the same full readout and initial coherence."""
from window import *
def matrix(rule):
    (om,J,_,_),_=line_data(512)
    i,a,j,b=np.indices((2,9,2,9)).reshape(4,-1)
    k,u,v,w,M,D,N=sector(9)
    r=np.zeros((324,324),complex)
    s=(1.-2*i)*fA*(gap[0]/large if rule=='gap' else 1)
    l=(1.-2*j)*fB
    if rule=='plus':l[:]=fB
    if rule=='minus':l[:]=-fB
    for m in range(34):
        ix=100*m+10*(i+a)+j+b
        P=om[None,:]*D[ix,None]*T
        C=(1-np.exp(-1j*P))/np.sqrt(2*h*om**3)/D[ix,None]
        A=(s*N[ix,0])[:,None]*J[0]
        B=(l*N[ix,1])[:,None]*J[1]
        G=np.zeros_like(r)
        phi=(1.3-M[ix])*T/h
        for drive in ([A,B] if rule=='split' else [A+B]):
            shift=drive*C
            G+=shift@shift.conj().T
            phi+=np.sum((drive/D[ix,None])**2*(P-np.sin(P))/(2*h*om**3),axis=1)
        z=w[ix,2*i+j]*np.exp(1j*phi-G.diagonal().real/2)
        r+=np.outer(z,z.conj())*np.exp(G)
    assert abs(np.trace(r)-1)<1e-10 and np.linalg.eigvalsh(r).min()>-1e-11
    return r
def apparatus(filtered):
    e.steps=128
    op=np.empty((2,2,3,18,18),complex)
    for j,l in product(range(2),repeat=2):
        op[j,l]=e.square(j,l,4,4,True) if filtered else e.shaped(j,l,7.5*[NA,NB][j],8,False)
    return op
def score(r,ops):
    ma=np.einsum('ijkj->ik',r);mb=np.einsum('ijil->jl',r)
    E=np.einsum('ijkl,aki,blj->ab',r,ops[0,:,0],ops[1,:,0]).real
    S=E[0,0]+E[1,0]+E[0,1]-E[1,1]
    data=np.einsum('sij,saxji->xsa',np.stack([ma,mb]),ops).real
    p=(1+data[0,0,:,None,None]*(1-2*x)+data[0,1,None,:,None]*(1-2*y)+E[:,:,None]*(1-2*x)*(1-2*y))/4
    assert np.min(p)>-1e-10
    H=lambda p:-np.sum(p*np.log2(np.maximum(p,1e-30)))
    return [*E.flat,S,*data.flat,(H((1+data[0])/2)+H((1-data[0])/2))/2,H(p)/4]
if __name__=='__main__':
    import csv
    raw=list(csv.DictReader(open('measure.csv')))
    p=next(float(q['pPlus']) for q in csv.DictReader(open('line.csv')) if q['L']=='512' and q['rule']=='active')
    names=['active','plus','minus','split','gap']
    with Pool(4) as pool:
        cells=dict(zip(names,pool.map(matrix,names)))
    cells['blind']=p*cells['plus']+(1-p)*cells['minus']
    i,a,j,b=np.indices((2,9,2,9)).reshape(4,-1)
    cells['erased']=cells['active']*((a[:,None]==a[None,:])&(b[:,None]==b[None,:]))
    for z in [-.1,.1,-.7]:
        cells[str(z)]=cells['active']*np.exp(-1j*z*(b[:,None]-b[None,:]))
    f,put=table('controls','rule filtered E00 E01 E10 E11 S A0 A1 B0 B1 leakA0 leakA1 leakB0 leakB1 workA0 workA1 workB0 workB1 localBits jointBits')
    for filtered in [True,False]:
        ops=apparatus(filtered)
        for name,r in cells.items():
            vals=score(r.reshape(18,18,18,18),ops)
            put([name,int(filtered),*vals])
            print(int(filtered),name,vals[4],max(vals[9:13]),flush=True)
            if filtered and name not in ('-0.1','0.1'):
                row=next(z for z in raw if z['L']=='512' and z['rule']==('active' if name=='-0.7' else name) and z['port']=='X' and float(z['phase'])==(.7 if name=='-0.7' else 0))
                assert abs(float(row['S'])-vals[4])<1e-10
    f.close()
