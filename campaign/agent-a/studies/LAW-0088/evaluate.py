"""Direct arm propagation and independent projective measurements."""
import numpy as np
import cases as c
import json,math
I=np.eye(2,dtype=complex)
X=I[::-1]
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
R=(I+1j*X)/np.sqrt(2)
def pulse(H,t):
    eig,U=np.linalg.eigh(H)
    return (U*np.exp(-1j*t*eig))@U.conj().T
def arms(j,g,law,w,remote=False,wait=0):
    m=I/np.sqrt(2) if law=='mixed' else np.diag([1.,0.])
    ref=np.kron(I/np.sqrt(2),m)
    if remote:ref=ref@np.kron(R,R)
    sig=ref.copy()
    for letter in w:
        if letter=='_':
            free=pulse(np.kron(I,np.diag([0,1])),wait)
            sig=free@sig
            ref=free@ref
            continue
        k='ABC'.index(letter.upper())
        P=np.kron([X,Y,Z][k],X if k<2 else (Z if law in ['memory','mixed'] else I))
        assert np.allclose(np.linalg.eigvalsh(P),[-1,-1,1,1])
        U=pulse(P,g*np.arccos(c.angles[j][k]))
        if (letter.islower())!=(law=='opposite'):U=U.conj().T
        # Ket update transposed for the registered row convention.
        sig=U.T@sig
    out=[]
    for z in (1,1j,-1,-1j):
        a,b=[np.linalg.norm((ref+s*z*sig)/2)**2 for s in [1,-1]]
        assert abs(a+b-1)<1e-12
        out.append(float(a))
    return np.array(out)
def fringe(p):return complex(p[0]-p[2],p[3]-p[1])
def witness(t,rate):
    v=pulse(np.diag([0,rate]),t)@np.ones(2)/np.sqrt(2)
    return np.array([[abs(v[0]+s*z*v[1])**2/2 for s in (1,-1)] for z in (1,1j)])
def pairs(win):
    # Joint effects on independently prepared witnesses sharing this particular draw.
    return sum(p*np.einsum('ia,jb->ijab',witness(t,1),witness(t,1.5)) for t,p in win)
def extract(prob):
    scores=np.array([1,-1])
    w=prob[:,0].sum(axis=2)@scores
    v=prob[0].sum(axis=1)@scores
    cor=np.einsum('ijab,a,b->ij',prob,scores,scores)
    signs=np.array([1,-1])
    return [list(w*signs),list(v*signs),list((cor*np.outer(signs,signs)).flatten())]
def compare(port,z):
    truth=fringe(port)
    forecast=np.array([(1+(q*z).real)/2 for q in [1,1j,-1,-1j]])
    return [abs(truth-z),max(abs(port-forecast))]
def clean(x):
    if isinstance(x,dict):return {k:clean(v) for k,v in x.items()}
    if isinstance(x,list):return list(map(clean,x))
    return round(float(x),12) if isinstance(x,(float,np.floating)) else x
def run():
    A,ports,B=json.load(open('locked.json'))
    arows=[]
    for j,g,w,forecasts in A:
        for i,law in enumerate(c.laws):
            p=arms(j,g,law,w)
            assert max(abs(p-arms(j,g,law,w,True)))<1e-10
            errors=[compare(p,complex(*z)) for z in forecasts+[[1,0]]]
            assert errors[i][0]<1e-10
            arows.append(dict(fixture=j,gap=g,word=w,law=law,plus=list(p),errors=errors))
    rng=np.random.default_rng(8801)
    brows=[]
    for i,win in enumerate(c.windows):
        prob=pairs(win)
        assert np.max(abs(prob.sum(axis=(2,3))-1))<1e-12
        measured=extract(prob)
        for x,y in zip(measured,ports[i]):assert max(abs(np.array(x)-y))<1e-10
        counts=np.array([rng.multinomial(c.N,q.flatten()/q.sum()) for q in prob.reshape(4,2,2)]).reshape(prob.shape)
        xx,xy,yx,yy=extract(counts/c.N)[2]
        fit=.36+.64*complex(xx+yy,xy-yx)
        independent=np.einsum('ia,jb->ijab',prob[:,0].sum(axis=2),prob[0].sum(axis=1))
        xx,xy,yx,yy=extract(independent)[2]
        shuffled=.36+.64*complex(xx+yy,xy-yx)
        assert abs(shuffled-complex(*B[i][1]))<1e-10
        for n in [1,9]:
            p=sum(q*arms(0,1,'memory','A_a',wait=t*n/2) for t,q in win)
            errors=[compare(p,complex(*z)) for z in B[i]]+[compare(p,fit),compare(p,shuffled)]
            assert errors[3+(n==9)][0]<1e-10
            brows.append(dict(row=i,n=n,plus=list(p),errors=errors,counts=counts.tolist(),joint=prob.tolist()))
    return clean([arows,brows])
if __name__=='__main__':print(json.dumps(run(),separators=(',',':')))
