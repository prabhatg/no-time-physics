from common import *
from scipy.linalg import expm
RULES=[('three_flavor','CP_even'),('three_flavor','CP_even'),('three_flavor','vacuum'),('three_flavor','CP_even'),('RENO_transfer','zero_mixing')]
def run(i,rule):
    if i==4:
        y=.0851 if rule=='observe' else (.0896 if rule=='RENO_transfer' else 0.)
        yield 'two_reactors','sin2_2theta13',y,2*math.sqrt(.0024**2+.0048**2+.0047**2)
        return
    for X,mat,delta in product((1.1,2.4,4.1),(0.,.45),(-1.25,1.25)):
        result=[]
        for sign in (1,-1):
            a,b,c=.59,.149,.83
            cp=0. if rule=='CP_even' else sign*delta
            # PMNS product, angles in radians, scaled illustrative mass gaps.
            def mix(u,v,th,phase=0.):
                R=np.eye(3,dtype=complex)
                R[u,u]=R[v,v]=math.cos(th);R[u,v]=math.sin(th)*np.exp(-1j*phase);R[v,u]=-R[u,v].conjugate()
                return R
            U=mix(1,2,c)@mix(0,2,b,cp)@mix(0,1,a)
            h=(U*np.array([0.,.24,1.83]))@U.conj().T+np.diag([0 if rule=='vacuum' else sign*mat,0,0])
            if rule=='observe':col=advance(lambda _,s:-1j*h@s,X,np.array([0,1,0],complex))
            else:col=expm(-1j*X*h)[:,1]
            result.append(abs(col)**2)
        nu,anti=result
        vals=[{'appearance_quadrature_probability':nu[0]},
              {'nu_minus_anti':nu[0]-anti[0]},{'muon_survival_in_medium':nu[1]},
              {'tau_appearance_difference':nu[2]-anti[2]}][i]
        yield from yield_values(name(X,mat,delta),vals)
