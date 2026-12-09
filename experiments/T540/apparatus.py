"""One oriented compact electric link between two matter configurations."""
import numpy as np
from math import sin, cos, sqrt, exp, pi
from scipy.integrate import solve_ivp


def analytic(case,m,v,t):
    g,k=case["electric"],case["hop"]
    det=v+g*(m+.5)
    om=sqrt(det*det+4*k*k)
    K=np.array([[-det/2,-k],[-k,det/2]])
    return np.eye(2)*cos(om*t/2)-2j*sin(om*t/2)/om*K


def exact(case,m,v,t,initial):
    # Work in the full matter x seven-link-level basis. Transfer preserves
    # E-n_R; endpoint truncation is never reached by a populated sector.
    g,k=case["electric"],case["hop"]
    levels=np.arange(-4,6); d=len(levels)
    H=np.kron(np.eye(2),np.diag(g*levels**2/2))
    H[d:,d:]+=np.eye(d)*v
    for j in range(d-1): H[j,d+j+1]=H[d+j+1,j]=-k
    vec=np.zeros(2*d,dtype=complex)
    ix=np.array([m-int(levels[0]), d+m+1-int(levels[0])])
    vec[ix]=initial
    if t: vec=solve_ivp(lambda _,y:-1j*(H@y),(0,t),vec,method="DOP853",rtol=1e-12,atol=1e-14).y[:,-1]
    return vec[ix]


def forecast(study,x):
    m,v,t,b=x["m"],x["bias"],x["t"],x["b"]
    if study=="G604":
        # Adjacent sectors interfere with overlap cos(u)sin(u).
        w=cos(b)*sin(b)
        return [(.5+.5*w*cos(v)),w*sin(v)],[(.5+.5*cos(v)),sin(v)]
    U=analytic(x,m,v,t)
    p=abs(U[1,0])**2
    if study=="T540":
        return [p],[abs(analytic(x,0,v,t)[1,0])**2]
    if study=="T541":
        V=analytic(x,m,-v,b)
        out=(V@U)[:,0]
        approx=analytic(x,m,v*(t-b)/(t+b) if t+b else 0.,t+b)[:,0]
        # Read site occupation and coherence with an addressable reference
        # hop across the same oriented link.
        ev=lambda ket:[abs(ket[1])**2,2*(ket[0].conjugate()*ket[1]).real]
        return ev(out),ev(approx)
    if study=="T542":
        high=abs(analytic(x,m+1,v,b)[1,0])**2
        low=abs(analytic(x,m,v,b)[1,0])**2
        q=p*high+(1-p)*low
        return [q,p*(high-q)],[low,0.]
    if study=="G603":
        de=x["electric"]*(m+.5)
        return [p*de,p*de*(1-p)], [p*x["electric"]/2,p*(1-p)*x["electric"]/2]


def observe(study,x):
    m,v,t,b=x["m"],x["bias"],x["t"],x["b"]
    if study=="G604":
        ref=np.array([cos(b),sin(b),0],dtype=complex)
        route=np.array([0,cos(b),sin(b)],dtype=complex)*np.exp(1j*v)
        p0=np.abs((ref+route)/2)**2
        pq=np.abs((ref-1j*route)/2)**2
        return [p0.sum(),2*pq.sum()-1], {"bright_by_flux":p0.tolist(),"quarter_turn_by_flux":pq.tolist()}
    ket=exact(x,m,v,t,[1,0])
    prob=abs(ket)**2
    p=prob[1]
    if study=="T540":
        return [p], {"left_right_probability":prob.tolist()}
    if study=="T541":
        ket=exact(x,m,-v,b,ket)
        fringe=abs((ket[0]+ket[1])/sqrt(2))**2
        return [abs(ket[1])**2,2*fringe-1], {"site_probabilities":(abs(ket)**2).tolist(),"joint_dressed_hop_plus":fringe}
    if study=="T542":
        ledger=[]
        for first in (0,1):
            q=abs(exact(x,m+first,v,b,[1,0]))**2
            for second in (0,1): ledger.append([first,second,prob[first]*q[second]])
        q=sum(w*j for i,j,w in ledger)
        return [q,sum(i*j*w for i,j,w in ledger)-p*q], {"first_second_weight":ledger}
    marks=x["electric"]*np.array([m*m,(m+1)**2])/2
    delta=marks-marks[0]; mean=prob@delta
    return [mean,p*(delta[1]-mean)], {"calorimeter_marks":marks.tolist(),"bin_probabilities":prob.tolist()}
