from fresh_device import fixtures,apparatus,unit,order,ops,product
from issue import convert
import numpy as np,json
def choose(z):
    B=sum(x*P.reshape(2,2,2,2)[:,0,:,0] for x,P in zip(z,ops))/2
    u,s,vh=np.linalg.svd(B)
    return np.kron(vh.conj().T@u.conj().T,np.eye(2)),s.sum()
def estimates():
    for case in fixtures():
        p,w,D=apparatus(case)
        inputs=[unit(p,w,T) for T in ops[:4]]
        T,ceiling=choose(inputs)
        assert np.max(abs(T@T.conj().T-np.eye(4)))<1e-11
        h=unit(p,w,T)
        assert abs(h-ceiling)<1e-11
        C=order(p,D,T)
        C0=order(p,D,ops[0])
        for k,l in product((0,1),repeat=2):
            q=1/6 if k==l else -.5
            def rad(x,y):
                return abs(q)*np.sqrt(max(0,1-abs(x)**2)*max(0,1-abs(y)**2))
            yield dict(case=case,bits=[k,l],inputs=inputs,h=h,C=C,
                       center=q*h*C,radius=rad(h,C),identity=rad(inputs[0],C0))
if __name__=='__main__':
    print(json.dumps(list(estimates()),default=convert,separators=(',',':')))
