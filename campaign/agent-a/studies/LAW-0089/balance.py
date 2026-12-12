"""Predict via local bond and source modes without coordinate-time stepping."""
import numpy as np
import cases as c
import json,cmath
def kernel(i,case,m,r,variant,straight=False):
    g,o,b,_=case
    co,area,u,v,l,h=c.geometry[g]
    q,M=c.q[i],c.mass[i]
    p=np.array([0,q*o,q,-q*o],float)
    kinetic=.75*p*p/M
    H=np.diag(kinetic+[0,.17+.41*g,0,-.31+.27*g]).astype(complex)
    theta=cmath.phase(complex(*c.pilot)) if variant!='null' else 0
    z=cmath.exp(1j*(o*area*r*q*theta+(0 if variant=='plain' else m*b)))
    alt=cmath.exp(.35j) if variant=='offset' and i==1 and r else 1
    for a,d,t in [(0,1,u),(1,2,v*z),(0,3,l),(3,2,h*alt)][:2 if straight else 4]:
        H[d,a]=c.hopping[i]*t
        H[a,d]=H[d,a].conjugate()
    G=np.full(4,c.loss[i])
    G[2]+=c.capture[i]
    return H,G,p,kinetic
def modes(i,case,variant='full',scale=1,straight=False):
    ratios,pilot=c.pilots(case[3] if variant!='slow' else 1)
    fire=ratios[i]*c.loss[2]*pilot/(1-pilot)*scale
    spectrum=[]
    for m in (1,-1):
        rails=[]
        for r in [0,1]:
            H,G,p,k=kernel(i,case,m,r,variant,straight)
            roots,B=np.linalg.eig(scale*(1j*H+np.diag(G/2)))
            V=B*np.linalg.inv(B)[:,0]
            rails.append((roots,V,H))
        for r,s in ((0,0),(1,1),(1,0)):
            x,A,H=rails[r]
            y,B,_=rails[s]
            rates=(x[:,None]+y.conj()).flatten()
            P=np.einsum('ij,ik->jki',A,B.conj()).reshape(-1,4)
            E=np.einsum('ij,ik->jki',H@A,B.conj()).reshape(-1,4)
            # coefficients for receiver, complex cross flux, site losses, excess energy, D excess
            out=np.zeros((16,11),complex)
            if r==s:
                out[:,0]=P[:,2]*c.capture[i]
                out[:,2:6]=P*c.loss[i]
                out[:,6:10]=E*c.loss[i]
                out[:,10]=E[:,2]*c.capture[i]
                out/=4
            else:out[:,1]=P[:,2]*c.capture[i]/2
            out*=scale*fire/(fire-rates[:,None])
            spectrum.extend(zip(rates,out))
    a,d=map(np.array,zip(*spectrum))
    return np.r_[a,fire],np.vstack([d,-d.sum(axis=0)]),H,p,k
def isolated(i,state):
    a,d,H,p,k=state
    val=(d/a[:,None]).sum(axis=0)
    hit=val[0].real
    F=val[1]
    loss=val[2:6].real
    site=loss.copy()
    site[2]+=hit
    q=c.q[i]
    excess=val[6:].real
    return dict(hit=hit,F=[F.real,F.imag],loss=list(loss),impulse=p@site,kinetic=k@site,
                store=4*q*hit,heat=8*q*sum(site)-4*q*hit-k@site,work_deficit=list(excess),
                onsite=H.diagonal().real@site,ports=[(hit+(F*z).real)/2 for z in (1,1j,-1,-1j)])
def contract(x,y,z):
    # Sum coefficient products / total decay. Remove inactive modes first.
    a,d=x;b,e=y;f,h=z
    base=(b[:,None]+f).ravel()
    v=np.outer(e,h).ravel()
    return sum(t*np.sum(v/(u+base)) for u,t in zip(a,d))
def pooled(states):
    rows=[isolated(i,s) for i,s in enumerate(states)]
    for k in [0,1]:
        dens=[];tails=[]
        for a,d,*_ in states:
            idx=abs(d[:,k])>1e-15
            r,t=a[idx],d[idx,k]
            dens.append((r,t))
            tails.append((r,t/r) if k else (np.r_[r,0],np.r_[t/r,1-sum(t/r)]))
        for i in range(3):
            v=contract(dens[i],tails[(i+1)%3],tails[(i+2)%3])
            if k:rows[i]['ordered']=[v.real,v.imag]
            else:rows[i]['first']=v.real
    return rows
if __name__=='__main__':
    result=[]
    for case in c.fixtures:
        result.append({v:pooled([modes(i,case,v) for i in range(3)]) for v in ['full','slow','plain','offset']})
    print(json.dumps(result,separators=(',',':')))
