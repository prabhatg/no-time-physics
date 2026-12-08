"""Finite record export, recapture and a separate equilibrium field benchmark."""
import csv
from itertools import product
from math import comb
import numpy as np
from scipy.integrate import solve_ivp
from scipy.sparse import diags
from scipy.sparse.linalg import splu
from numpy.polynomial.legendre import leggauss
from g84_model import DIM,N,INDEX,STATES,minus_h,leads

T=6.
INITIAL=np.array([INDEX["",0],INDEX["F",0]])*2
PACKETS={"reference":(np.pi/2,.07),"held":(np.pi/2-.22,.12)}

def save(name,columns,rows):
    with open(name+".csv","w",newline="") as s:
        w=csv.writer(s)
        w.writerow(columns.split());w.writerows(rows)

def columns(k):
    energy,q,v=leads(k)
    edge=np.r_[0:DIM,(N-1)*DIM:N*DIM]
    d=np.full(N*DIM,energy,dtype=complex)
    d[edge]+=np.tile(np.exp(1j*q),2)
    idx=np.r_[INITIAL,INITIAL+DIM]
    rhs=np.zeros((N*DIM,len(idx)),complex)
    rhs[edge[idx],np.arange(len(idx))]=1
    Green=splu(minus_h("locked")+diags(d,format="csc")).solve(rhs)[edge]
    velocity=np.tile(np.sqrt(v),2)
    value=1j*velocity[:,None]*Green*velocity[idx][None,:]
    value[idx,np.arange(len(idx))]-=1
    return abs(value)**2

def writer(name,points):
    k0,sigma=PACKETS[name]
    x,w=leggauss(points)
    w*=np.exp(-4.5*x*x)
    w/=w.sum()
    result=np.zeros((2,2,len(STATES)))
    for k,probability in zip(k0+3*sigma*x,w):
        all_ports=columns(k).reshape(2,len(STATES),2,4).sum(axis=2)
        for side in (0,1):
            result+=.5*probability*all_ports[[side,1-side],:,2*side:2*side+2].transpose(2,0,1)
    return result

def chain(length,shape):
    strengths=(np.pi/2/T)*np.sqrt(np.arange(1,length+1)*np.arange(length,0,-1))
    if shape=="uniform": strengths[:]=strengths[0]
    if shape=="off": strengths[:]=0
    return np.diag(strengths,1)+np.diag(strengths,-1)

def law(H,t):
    omega,U=np.linalg.eigh(H)
    return U@(U[0]*np.exp(-1j*omega*t))

def audit_line(length,shape):
    H=chain(length,shape)
    initial=np.eye(len(H))[0].astype(complex)
    times=(0.,3.,6.,8.,11.,12.)
    sol=solve_ivp(lambda t,x:-1j*H@x,(0,T*2),initial,t_eval=times,method="DOP853",rtol=2e-13,atol=2e-15)
    assert sol.success
    rows=[]
    for j,t in enumerate(times):
        a=law(H,t)
        p=abs(a)**2
        error=np.max(abs(a-sol.y[:,j]))
        assert error<1e-9 and abs(p.sum()-1)<1e-10
        exact_error=None
        if shape=="mirror":
            q=np.sin(np.pi*t/(2*T))**2
            expected=np.array([comb(length,n)*q**n*(1-q)**(length-n) for n in range(length+1)])
            exact_error=np.max(abs(p-expected))
            assert exact_error<1e-9
            if t==6: assert 1-p[0]>.99
            if t==12: assert 1-p[0]<.20
        if shape=="off": assert 1-p[0]<1e-10
        # Released mode and address energy are complementary in every site basis state.
        drive=.30*p[0]
        stored=.10*(1-p[0])
        outgoing=.20*(1-p[0])
        interaction=np.vdot(a,H@a).real
        shift=np.arange(length+1)*(4/length)
        dip=.20*p@shift
        rate=np.real(2j*(H@a).conj()*a)
        P=-.20*rate@shift
        M=20.
        kinetic=P**2/(2*M)
        displacement=-dip/M
        closure=drive+stored+outgoing+interaction+kinetic+(M-kinetic)-(.30+M)
        assert abs(closure)<1e-10 and abs(dip+M*displacement)<1e-10
        rows.append((length,shape,t,p[0],p[-1],1-p[0],error,exact_error,drive,stored,outgoing,
                     interaction,displacement,P,kinetic,closure))
    return rows

def source(total_write):
    rows=[]
    G=.001
    # A single arm closes its leading energy centroid before axial mirroring.
    for gname in ("recoiling","clamped"):
        for label,moved in (("idle",False),("committed",True),("return",False)):
            E=np.array([20.,.1,.2]) if moved else np.array([20.,.3,0.])
            x=np.array([-.04 if moved and gname=="recoiling" else 0.,0.,4.])
            assert abs(sum(E)-20.3)<1e-12
            if gname=="recoiling": assert abs(x@E)<1e-12
            for y in (-24.,24.):
                r=y-2
                # Mirror ±x; differentiate U=2GΣ E/rho.
                exact=2*G*sum(E*(2*r*r-x*x)/(r*r+x*x)**2.5)
                def potential(offset):
                    return 2*G*sum(E/np.hypot(x,r+offset))
                def fd(h):
                    return (potential(h)+potential(-h)-2*potential(0))/h**2
                oracle=(4*fd(.02)-fd(.04))/3
                assert abs(exact-oracle)<2e-12
                rows.append((gname,label,y,exact,oracle,x@E))
    save("heads","mount phase y head independent_curvature first_moment",rows)
    diff=[]
    for gname in ("recoiling","clamped"):
        for y in (-24.,24.):
            q={label:(h,verify) for m,label,z,h,verify,_ in rows if m==gname and y==z}
            d=np.array(q["committed"])-q["idle"]
            assert np.max(abs(np.array(q["return"])-q["idle"]))<1e-13
            for name,wt in total_write.items():
                diff.append((gname,y,name,*d,wt,wt*d[0]))
    save("head_changes","mount y packet conditional_shift metric_shift fed_probability per_launch_shift",diff)

def main():
    starts=[];follow=[];branches=[];weight={}
    lines=[r for length,shape in product((12,24),("mirror","uniform","off")) for r in audit_line(length,shape)]
    save("latch","L design time root far committed ode_error exact_error source_E address_E token_E exchange_E displacement support_p support_kinetic closure",lines)
    for name in PACKETS:
        result=writer(name,96)
        margin=np.max(abs(result-writer(name,192)))
        assert margin<1e-8,margin
        result=writer(name,192)
        assert np.max(abs(result.sum(axis=(1,2))-1))<1e-11
        mask=np.array([bool(word) for word,_ in STATES])
        old_kept=np.array([word.startswith("F") for word,_ in STATES])
        reflected,transmitted=result[0]
        r=sum(reflected[mask]);q=sum(transmitted[mask])
        r_den=sum(reflected)
        exposure=sum(result[1,:,old_kept].ravel())
        weight[name]=q
        for i,label in enumerate(("blank","pending_F")):
            for j,port in enumerate(("reflected","transmitted")):
                branches.extend((name,label,port,word or ".",pointer,v)
                                  for (word,pointer),v in zip(STATES,result[i,j]))
        starts.append((name,sum(transmitted),r_den,q,r,r/r_den,0.,exposure,margin))
        for L,shape,t,p0,far,commit,*_ in lines:
            protected=1-p0*(1-exposure)
            follow.append((name,L,shape,t,commit,q*commit,r*commit,protected,
                           r*commit/r_den if r_den else 0.))
        follow.append((name,0,"exhausted",6.,0.,0.,0.,exposure,0.))
    save("writer_results","packet transmitted reflected fed_pending premature_reflected_commit premature_given_reflected routed_false_commit pending_F_survival quadrature_error",starts)
    save("writer_branches","packet initial port word address probability",branches)
    save("readout","packet L design delay committed true_per_launch early_false_per_launch old_F_survival early_false_given_reflect",follow)
    source(weight)
    print("Finite-chain, writer, seeded-resource, chronology and signed-head controls passed.")

if __name__=="__main__":main()
