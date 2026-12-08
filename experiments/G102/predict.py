"""Gaussian fermion covariance on an open nearest-neighbor exchange chain."""
from util import *
def main():
    a=args()
    c,s=[float(load(ROOT/'G101_calibration.csv')[0][k]) for k in ('cos','sin')]
    ps={r['bath']:float(r['p']) for r in load(ROOT/'T38_bath_calibration.csv')}
    warm,cold=ps['warm'],ps['cold']
    # Independent one-bond specimen: mix the thermal |10> and |01> input weights.
    both=warm*cold
    right=both+c*c*(1-warm)*cold+s*s*warm*(1-cold)
    save(a.out/'bond_calibration.csv',[dict(left=warm,right=cold,right_after=right,transfer=(right-cold)/(warm-cold))])
    rows=[]; bonds=[tuple(range(0,5,2)),tuple(range(1,5,2))]*4
    for name,init in (('gradient',[warm]*3+[cold]*3),('reversed',[cold]*3+[warm]*3),('equilibrium',[warm]*6)):
        C=np.diag(init).astype(complex); classic=np.array(init)
        S0=sum(binary_entropy(p) for p in init)
        for n in range(17):
            pops=C.diagonal().real
            S=[sum(binary_entropy(min(1.,max(0.,x))) for x in np.linalg.eigvalsh(block)) for block in (C[:3,:3],C[3:,3:])]
            right_now=sum(pops[3:])
            J=0. if n==0 else right_now-old_right
            rows.append(dict(prep=name,n=n,**{f"p{i}":x for i,x in enumerate(pops)},
                             **{f"mix{i}":x for i,x in enumerate(classic)},E=sum(pops),Q_right=right_now-sum(init[3:]),
                             cut_current=J,S_left=S[0],S_right=S[1],S_full=S0,I=S[0]+S[1]-S0))
            old_right=right_now
            if n==16: break
            layer=bonds[n] if n<8 else bonds[15-n]
            U=np.eye(6,dtype=complex)
            for j in layer:
                sign=1 if n<8 else -1
                U[j,j]=U[j+1,j+1]=c
                U[j,j+1]=U[j+1,j]=-1j*sign*s
                l,r=classic[j:j+2].copy()
                classic[j:j+2]=[c*c*l+s*s*r,s*s*l+c*c*r]
            C=U@C@U.conj().T
    save(a.out/'forecast.csv',rows)
if __name__=='__main__':main()
