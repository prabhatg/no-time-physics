"""Ungauged Hamiltonian on 50 positions x 256 signal words x 9 load levels.
The cursor, rotor and selector charges are fixed by position on this sector.
Compare with scalar factorization without inserting a measurement."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from rail import *
b=20;L=25;n=2*L;D=256*9
# Each copy has one A register and one B qubit. A controlled phase on a
# real B superposition realizes the real-axis contrast V. Its final
# probabilities are checked against the finite ladders in instrument.py.
def build(parities,policy):
    i=np.arange(D);z=i//9;load=i%9
    blocks=[];ii=[];jj=[];vv=[]
    for site in range(n-1):
        entries=[]
        if site<4:
            a=site
            for out in (0,1):
                target=(((z&~(1<<a))|(out<<a))*9+load)
                sign=(-1.)**(out*(((z>>a)&1)+((z>>(4+a))&1)))
                entries.append((target,i,sign/np.sqrt(2)))
        elif site<b:
            a=(site-4)//4;phase=parities[a][(site-4)%4]**((z>>(4+a))&1)
            if (site-4)%4==3:
                sigma=(-1)**((z>>a)&1) if policy=='copy' else np.ones(D,dtype=int)
                for out in (0,1):
                    k=load+sigma*(1-2*out)
                    target=(((z&~(1<<(a+4)))|(out<<(a+4)))*9+k)
                    keep=(k>=0)&(k<=8)
                    sign=phase*(-1.)**(out*((z>>(4+a))&1))
                    entries.append((target[keep],i[keep],sign[keep]/np.sqrt(2)))
            else:entries.append((i,i,phase))
        elif site==b:
            src=i[load>=5]
            entries.append((src-1,src,np.ones(len(src))))
        else:entries.append((i,i,np.ones(D)))
        for dst,src,weights in entries:
            ii.append((site+1)*D+dst);jj.append(site*D+src);vv.append(-weights)
    H=coo_matrix((np.concatenate(vv),(np.concatenate(ii),np.concatenate(jj))),shape=(n*D,n*D)).tocsr()
    return H+H.T

def run():
    # The B state has 2αβ=V; A starts in zero. No scalar path entered here.
    init=np.zeros(n*D)
    for bits in range(16):
        w=bits.bit_count()
        init[16*bits*9+4]=np.cos(3*np.pi/20)**(4-w)*np.sin(3*np.pi/20)**w
    check(norm(init),1)
    # 2cos(3π/20)sin(3π/20) = cos(π/5)
    rows=[]
    for model in ('copy','constant'):
        for count in (0,2,4):
            tags=[(-1,-1,-1,(-1 if j<count else 1)) for j in range(4)]
            H=build(tags,model)
            u=(1+float(V))/2 if model=='copy' else .5
            probs=np.convolve([binom(count,j,u) for j in range(count+1)],
                [binom(4-count,j,1-u) for j in range(5-count)])
            passprob=sum(probs[3:])
            prev=0;psi=init.astype(complex)
            for t in times:
                if t:psi=expm_multiply((-1j*(t-prev))*H,psi,traceA=0)
                prev=t
                pos=np.abs(psi.reshape(n,256,9))**2
                mu=pos.sum(axis=(1,2))
                rotor=mu[L:].sum();charge=mu[b+1:L].sum()
                vel=2*np.vdot(psi[L*D:],(-1j*(H@psi))[L*D:]).real
                def walk(N):
                    e,x=uniform(N)
                    return abs(x@(np.exp(-1j*t*e)*x[0]))**2
                active=walk(n);inactive=np.pad(walk(b+1),(0,n-b-1))
                err=max(check(norm(psi),1),check(np.vdot(psi,H@psi)),check(max(abs(mu-passprob*active-(1-passprob)*inactive))))
                for load,pk in [(5,probs[3]),(7,probs[4])]:
                    err=max(err,check(pos[L:,:,load].sum(),pk*active[L:].sum()))
                rows.append(dict(policy=model,positive=count,t=t,eligible=passprob,receiver=charge,task=rotor,current=vel,err=err))
    table('lifted',rows)
    print('sparse dimension',n*D,'max difference',max(q['err'] for q in rows))
if __name__=='__main__':run()
