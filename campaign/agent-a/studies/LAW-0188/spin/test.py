from weyl import *
from scipy.linalg import solve_triangular,svdvals
def spectrum(B):
    # All singular values of finite hD including initial-data rows.
    s=svdvals(B)
    return [s[-1],s[0],(s<.1).sum(),(s<.01).sum(),np.log(s).sum()]
print('kind d N frame ...')
for d in shared.D:
  for n in shared.Ns:
    stats=[[],[]]
    for r in shared.reps:
        P,R=shared.get(d,n,r)
        H=shared.phase(P)
        for f,X in enumerate([countframe(R,d),P]):
            name=['counts','given'][f]
            Q=align(X,P) if f==0 else P
            A=Rule(R,X)
            a=A.waves(Q)
            rmse=np.sqrt(np.mean(np.sum((Q-X)**2,axis=1)))
            stats[f].append([len(A.a),rmse,A.affine,*a])
            if r>1:continue
            B=A.matrix(np.ones_like(H))
            C=A.matrix(np.exp(1j*H))
            assert np.max(np.triu(abs(C),1))==0 and np.all(C.diagonal()==1)
            z=np.sin(np.arange(n))
            g=np.repeat(np.exp(1j*z),A.s)
            G=A.matrix(np.exp(1j*(H+z[None]-z[:,None])))
            assert np.max(abs(G-g[:,None]*C*g.conj()[None]))<1e-8
            I=np.eye(A.s*n)
            K=solve_triangular(C,I,lower=True)
            assert abs(K.reshape(n,A.s,n,A.s).transpose(0,2,1,3)[~(R.T|np.eye(n,dtype=bool))]).max()==0
            assert np.linalg.norm(C@K-I)/np.linalg.norm(K)<1e-8
            K0=solve_triangular(B,I,lower=True)
            change=np.linalg.norm(K-K0)/np.linalg.norm(K0)
            print('response',d,n,name,r,f'{change:.7g}')
            for key,Y in [('zero',B),('field',C)]:
                vals=spectrum(Y)
                print('spectrum',d,n,name,r,key,*[f'{u:.7g}' for u in vals])
    for key,z in zip(['counts','given'],stats):
        A=np.array(z)
        for label,fn in [('min',np.min),('med',np.median),('max',np.max)]:
            print('probe',d,n,key,label,*[f'{v:.6g}' for v in fn(A,axis=0)])
        good=((A[:,3]<.01)&(abs(A[:,4]-1)<.01)&(A[:,5]<.01)&(abs(A[:,6]-1)<.01))
        print('pass',d,n,key,'both',good.sum(),'ultraviolet-warning',(A[:,7]<.1).sum())
