from collision import *
from passage import rates,eventual

def inverse_hold(M,rho):
    # Two total-energy matched alternative arms. Read plus and minus of the rail pair.
    F,G=M
    plus=(F+G)/2;minus=(F-G)/2
    a=np.trace(plus@rho@plus.conj().T).real
    b=np.trace(minus@rho@minus.conj().T).real
    return a+b,a-b

def test():
    L=4;R=1/3;chi=.6;rho=gibbs(R)
    out=[];tests=[];survival=[];ratescan=[]
    for t in np.arange(1,11)/10:
        row=dict(t=t)
        for phi,tag in [(0.,'primary'),(pi,'rival')]:
            u,v,h,h2=rates(R,t,chi,phi)
            z,coh=eventual(L,R,t,chi,phi)
            M=blocks(L,t,chi,phi,1,1)
            pop,obs=inverse_hold(M,rho)
            check(pop,h);check(obs,h2)
            results=direct(L,t,chi,phi,rho,L+1)
            hit0=results[-2]['coherence']
            hit1=results[-1]['coherence']-hit0
            check(hit1/((L-1)*hit0),h2)
            # Sum the infinite transient law using a matrix inverse, independently of D_k.
            for k in [0,1]:
                T=np.zeros((L-1,L-1),complex);b=np.zeros(L-1,complex)
                for i in range(1,L):
                    for j in range(max(1,i-1),i+2):
                        val=gram(blocks(L,t,chi,phi,i,j),rho)[0,k]
                        if j==L:b[i-1]=val
                        else:T[i-1,j-1]=val
                f=np.linalg.solve(np.eye(L-1)-T,b)[0]
                check(f*(chi if k else 1),z*(coh if k else 1))
            row[tag]=(1+cos(pi/5)*coh)/2
            row['hold_'+tag]=obs/pop
        row['given_launch']=z
        if t==1:check(row['primary'],row['rival'])
        if ratescan:
            assert row['primary']<ratescan[-1]['primary'] and row['rival']>ratescan[-1]['rival']
        ratescan.append(row)
    write('sweep',ratescan)
    print('eventual',ratescan[0],ratescan[-1])
    for phi in [0.,pi/3,pi/2,2*pi/3,pi]:
        t=.36
        u,v,h,h2=rates(R,t,chi,phi)
        M=blocks(L,t,chi,phi,1,1)
        pop,obs=inverse_hold(M,rho)
        check([pop,obs],[h,h2])
        entry=direct(L,t,chi,phi,rho,32)[-1]
        c=scored(entry,.5)/entry['success']
        if tests:assert abs(c)<=tests[0]['C']+1e-10
        # Explicit trace over a purifying reference.
        ket=np.diag(np.sqrt(rho.diagonal())).flatten()
        y=[np.kron(a,np.eye(3))@ket for a in M]
        check(np.vdot(y[1],y[0]),obs)
        tests.append(dict(phi=phi,C=c,holdProbability=pop,holdContrast=obs/pop,
            holdingPlus=(pop+obs)/2,holdingMinus=(pop-obs)/2))
    write('probe',tests)
    # A coherent state among degenerate directions with the same diagonal thermal law.
    for name,phase in [('thermal',None),('real',0.),('imaginary',pi/2)]:
        tau=rho.astype(complex)
        if phase is not None:tau[1,2]=rho[1,1]*np.exp(1j*phase);tau[2,1]=tau[1,2].conjugate()
        vals=np.linalg.eigvalsh(tau);assert min(vals)>-1e-12
        entropy=-sum(x*log(x) for x in vals if x>1e-12)
        M=blocks(L,.36,chi,0.,1,0)
        g=gram(M,tau)
        end=direct(4,.36,chi,0.,tau,32)[-1]
        out.append(dict(lead=name,completion=end['success'],meanNet=end['cellEnergy'],accuracy=(1+scored(end,.5)/end['success'])/2,inputEnergy=6*(tau[1,1]+tau[2,2]).real,entropy=entropy,
            reverse=g[0,0].real,crossRe=g[0,1].real,crossIm=g[0,1].imag))
    check(out[0]['reverse'],out[2]['reverse'])
    assert abs(out[2]['crossIm'])>.01
    write('coherent',out)
    print(out)
    # A ungated record remains valid only if the program has not visited 0.
    for temp,t in [(0.,.36),(1/3,.36),(1.,.36),(1/3,0.)]:
        live=np.zeros(L+1);live[L]=1.
        for i in range(1,129):
            nex=np.zeros_like(live)
            for j in range(1,L+1):
                for k in range(max(j-1,1),min(L,j+1)+1):
                    x=gram(blocks(L,t,chi,0.,j,k),gibbs(temp))
                    check(x[0,0],x[1,1])
                    nex[k]+=live[j]*x[0,0].real
            live=nex
            if i in (1,8,32,128):
                if not temp or not t:check(sum(live),1)
                survival.append(dict(R=temp,t=t,extra=i,notYetRevoked=sum(live)))
    write('survival',survival)

def wave():
    # Complete one-cell collision on program, cell and the two branch labels.
    # Operations of A and B are linked by the position-dependent basis in the report.
    from scipy.linalg import block_diag
    S=block_diag(*[scattering(4,.36,.6,0.,i) for i in range(2)])
    energy=np.tile([6*(4-j)+w for j in range(5) for w in (0,6,6)],2)
    I=np.eye(len(S));rows=[]
    for k in [.17,.9,1.8,2.55]:
        # Free link left, S across origin, free link right. Check every column.
        left=np.exp(-1j*k)*I;zero=I;one=np.exp(1j*k)*S;right=np.exp(2j*k)*S
        err0=check(energy[:,None]*zero-left-S.conj().T@one,zero*(energy-2*cos(k)))
        err1=check(energy[:,None]*one-S@zero-right,one*(energy-2*cos(k)))
        rows.append(dict(k=k,left=err0,right=err1,reverse=check(S.conj().T@S,I)))
    write('wave',rows)
if __name__=='__main__':test();wave()
