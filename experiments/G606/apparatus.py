"""Global SU(3) singlet contact toy. The Casimir Hamiltonian is supplied."""
import itertools
from math import sin,cos,sqrt
import numpy as np
from scipy.linalg import expm


def pair_op(theta):
    # Basis A, D=(B-A/3)/sqrt(8/9). Quark-quark swap has matrix [[s,u],[u,-s]].
    s=1/3; u=sqrt(1-s*s)
    swap=np.array([[s,u],[u,-s]])
    return np.exp(1j*theta/6)*(np.eye(2)*cos(theta/2)-1j*swap*sin(theta/2))


def forecast(study,x):
    a,b,l=x["a"],x["b"],x["l"]
    s=1/3; u=sqrt(1-s*s); A=np.array([1,0],dtype=complex)
    B=np.array([s,u]); U=pair_op(a)
    if study=="T543":
        return [abs((U@A)[0])**2,abs(B@U@A)**2],[1.,s*s]
    if study=="T544":
        # The 13 pair is singlet/octet in A,D with Tq.Tbar=-4/3,1/6.
        V=np.diag(np.exp(-1j*b*np.array([-4/3,1/6])))
        analyzer=np.array([1,1j])/sqrt(2)
        return [abs(analyzer.conj()@V@U@A)**2,abs(analyzer.conj()@U@V@A)**2],[abs(analyzer.conj()@U@V@A)**2]*2
    if study=="G605":
        # Pair-antisymmetric probability before crossed-meson projection.
        antisym=(1-s)/2
        joint=(cos(l)*(1-s)-sin(l)*u)**2/4
        plus_joint=(cos(l)*(1+s)+sin(l)*u)**2/4
        # The projective representation reader dephases the two sectors.
        marginal=joint+plus_joint
        return [antisym,joint,joint-antisym*marginal],[antisym,antisym*marginal,0.]
    if study=="G606":
        # An unread environment tag has real overlap cos(b) between qq irreps.
        repair=1-(1-s*s)*(1-cos(b))/2
        return [repair],[1.]
    # Calibrated radial potential derivative v'(r) in force units, force =
    # -v'(r)*<T_i.T_j>. Held geometry is prescribed independently.
    return [2*l/3,4*l/3],[4*l/3,4*l/3]


def generators():
    out=[]
    for i,j in ((0,1),(0,2),(1,2)):
        m=np.zeros((3,3),complex);m[i,j]=m[j,i]=.5;out.append(m)
        m=np.zeros((3,3),complex);m[i,j]=-.5j;m[j,i]=.5j;out.append(m)
    return out+[np.diag([1.,-1.,0])/2,np.diag([1.,1.,-2.])/(2*sqrt(3))]


def matrix(n,i,j,anti):
    H=np.zeros((3**n,3**n),complex)
    for t in generators():
        pair=np.array([[1.]])
        for slot in range(n):
            q=(-t.conj() if slot in anti else t) if slot in (i,j) else np.eye(3)
            pair=np.kron(pair,q)
        H+=pair
    return H


def observe(study,x):
    a,b,l=x["a"],x["b"],x["l"]
    if study=="G607":
        meson=np.eye(3).flatten()/sqrt(3)
        baryon=np.zeros((3,3,3))
        for perm in itertools.permutations(range(3)):
            inversions=sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
            baryon[perm]=(-1)**inversions/sqrt(6)
        baryon=baryon.flatten()
        energy=lambda h,y,r: (y.conj()@((r*l)*h)@y).real
        forces=[];readings=[]
        for h,y in [(matrix(3,0,1,()),baryon),(matrix(2,0,1,(1,)),meson)]:
            minus,plus=[energy(h,y,r) for r in (-.025,.025)]
            forces.append(-(plus-minus)/.05);readings.append([minus,plus])
        return forces,{"separations_relative_to_pilot":[-.025,.025],"pair_energy_readings":readings}
    A=np.einsum("ik,jl->ijkl",np.eye(3),np.eye(3)).flatten()/3
    B=np.einsum("il,jk->ijkl",np.eye(3),np.eye(3)).flatten()/3
    H=matrix(4,0,1,(2,3))
    # Diagonalize the full tensor operator once per gate (Gram checks in raw).
    eig,vec=np.linalg.eigh(H)
    apply=lambda k,theta:vec@(np.exp(-1j*theta*eig)*(vec.conj().T@k))
    psi=apply(A,a)
    if study=="T543":
        y=[abs(A@psi)**2,abs(B@psi)**2];raw={"amplitudes_real_imag":[[float(z.real),float(z.imag)] for z in [A@psi,B@psi]]}
    if study=="T544":
        D=(B-A/3)/sqrt(8/9); Y=(A+1j*D)/sqrt(2)
        h2=matrix(4,0,2,(2,3))
        gate=expm(-1j*b*h2)
        y=[abs(Y.conj()@gate@psi)**2,abs(Y.conj()@apply(gate@A,a))**2]
        raw={"singlet_analyzer_orthogonality":float(A@D),"ordered_Y_plus":y}
    if study in ("G605","G606"):
        neg=vec[:,eig<0];sector=neg@(neg.conj().T@psi);other=psi-sector
        if study=="G605":
            D=(B-A/3)/sqrt(8/9)
            analyzer=cos(l)*A+sin(l)*D
            joint=abs(analyzer@sector)**2
            p=np.linalg.norm(sector)**2
            marginal=joint+abs(analyzer@other)**2
            y=[p,joint,joint-p*marginal]
            raw={"rows_antisym_symmetric_cols_analyzer_yes_no":[[joint,p-joint],[marginal-joint,1-p-(marginal-joint)]]}
        else:
            # Attach a two-state meter to the negative eigenspace, undo only
            # the matter contact, then read the direct meson singlet.
            same=apply(other+cos(b)*sector,-a)
            orth=apply(sin(b)*sector,-a)
            weights=[abs(A@same)**2,abs(A@orth)**2]
            y=[sum(weights)];raw={"restored_direct_singlet_by_meter":weights}
    raw["state_norm"]=float(np.linalg.norm(psi))
    return y,raw
