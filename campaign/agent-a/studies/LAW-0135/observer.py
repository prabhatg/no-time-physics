"""An event-driven rule. No time argument, horizon chosen in scalar cycles."""
import csv
from itertools import product
from fractions import Fraction as Q
from profiles import shift_limits,data
from scipy.linalg import eigh
import numpy as np

def arm(profile,n):
    if profile not in (1,2) or n not in (32,64):return None
    lo,hi=shift_limits(profile,n)
    return (25*n//2,n,lo-Q(1,32),hi+Q(1,32))

def finish(record,scalar,turns,start,stop,veto=False):
    if record is None:return 'abstain'
    N,n,lo,hi=record
    if veto:return 'revoke'
    if scalar<N:return 'unresolved'
    if scalar>N or turns is None:return 'missing'
    residual=turns+stop-start-n*N
    return 'hit' if lo<=residual<=hi else 'miss'

def modal(j,n):
    # An independent sparse trigonometric construction of the finite operator.
    M=2*n+16
    m=np.arange(1,M+1)
    diag=m.astype(float)**2+j*j/50
    H=np.diag(diag)
    for h,c in ((2*j,-.4*j*j),(4*j,-.02*j*j)):
        H+=c/2*((abs(m[:,None]-m)==h).astype(float)-(m[:,None]+m==h).astype(float))
    vals,evec=eigh(H,subset_by_index=[n-1,n-1],driver='evr')
    return np.sqrt(vals[0]),abs(evec[:,0]@np.sin(m*np.pi/128))
def main():
    out=[]
    for j,n in product([1,2],[32,64]):
        record=arm(j,n)
        N=record[0]
        f,pickup=modal(j,n)
        assert pickup>.6
        drift=N*(f-n)
        print('profile',j,'mode',n,'drift',format(drift,'.10f'),'test pickup',format(pickup,'.6f'))
        assert record[2]+Q(1,32)<=drift<=record[3]-Q(1,32)
        # Revolutions in the protected interval, offset, orientation, terminal residue.
        for offset,orient,budget in product([0,Q(1,4),Q(127,128)],[-1,1],[-1,0,1]):
            total=orient*(N*n+Q(str(drift))+Q(budget,32))
            raw=offset+total
            # Direction is wired at calibration. Count signed turns, not phase modulo one.
            turns=raw//1
            res=finish(record,N,orient*turns,orient*offset,orient*(raw-turns))
            assert res=='hit' and abs(turns)<65536
            out.append((j,n,offset,orient,budget,'valid',res))
        gain=Q(str(drift))
        for label,expected,args in [
          ('no profile','abstain',(None,N,N*n,0,gain)),
          ('wrong spatial order','miss',(arm(3-j,n),N,N*n,0,gain)),
          ('lost gauge cycle','miss',(record,N,N*n-1,0,gain)),
          ('flagged loss','revoke',(record,N,N*n,0,gain,True)),
          ('stopped','unresolved',(record,N-1,N*n,0,gain)),
          ('lost terminal','missing',(record,N,None,0,gain))]:
            status=finish(*args)
            assert status==expected
            out.append((j,n,0,1,0,label,status))
    with open('attempts.csv','w') as f:
        tab=csv.writer(f,lineterminator='\n')
        tab.writerow('j mode offset direction error_sign case disposition'.split())
        tab.writerows(out)
    from collections import Counter
    print(Counter(row[-1] for row in out))
if __name__=='__main__':main()
