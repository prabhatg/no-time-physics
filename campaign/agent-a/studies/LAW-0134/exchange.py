"""Exact simultaneous reduction and event charts. Optical coordinate, tension set to 1."""
import sympy as s
from fractions import Fraction as Q
from itertools import product
import csv
P,R,U,V,b=s.symbols('P R U V b')
m=s.Matrix([P,R,0,0])
M=s.diag(-1,1,1,1)+m*m.T+s.Matrix([[0,0,0,U],[0,0,b,V],[0,-b,0,0],[-U,-V,0,0]])
D=1+b*b
h=s.diag(-1,D)+m[:2,:]*m[:2,:].T+s.Matrix([U,V])*s.Matrix([[U,V]])
assert s.expand(M.det()-h.det())==0
C=M.adjugate()
for j in range(2):
    assert s.expand(C[j,2]+h.adjugate()[j,1]*b)==0
    assert s.expand(C[2,j]+C[j,2])==0
    assert s.expand(C[j,3]+h.adjugate()[j,0]*U+h.adjugate()[j,1]*V)==0
assert C[0,1]==C[1,0]
assert (C[:2,:2]-h.adjugate()).applyfunc(s.expand)==s.zeros(2)
print("Schur determinant, inverse currents, Gauss constraint and normal metric")
# Local overlap charts, both orthogonal and aligned (same or opposite sign)
p,q,Z=s.symbols('p q Z',real=True)
J=1-p*q
du2=(p-2*p*Z+p**2*q)/J**2
dv2=(q-2*q*Z+q**2*p)/J**2
mixed=(Z*(1+p*q)-2*p*q)/J**2
assert s.factor((1-2*mixed)**2-4*du2*dv2-(1+p*q-2*Z)**2/J**2)==0
# independent canonical currents for each polarization from the reduced graph area
A,W=s.symbols('A W')
du=(A-p*W)/J;dv=(W-q*A)/J
root=(1+p*q-2*Z)/J
H=((1-2*mixed)*dv+2*dv2*du)/root
K=((1-2*mixed)*du+2*du2*dv)/root
assert s.factor(p*H-K+A)==s.factor(H-q*K-W)==0
rho=(p+q+2*p*q)/J;pressure=(p+q-2*p*q)/J;flux=(q-p)/J
assert s.factor(rho-pressure-rho*pressure+flux**2)==0
# Integrated energy and momentum one-forms in (s,r) coordinates
assert s.factor((rho*(1-p)-flux*(1+p))/2-p)==0
assert s.factor((rho*(q-1)-flux*(1+q))/2+q)==0
print("graph root, two component currents and energy pullback identities")
with open('exchange.csv','w') as f:
    tab=csv.writer(f,lineterminator='\n')
    tab.writerow("channel incident_R incident_L first_final_left first_final_right restored_left restored_right mutual_R mutual_L calibrated_phase raw_R raw_L raw_phase meter3 meter4 first_pos first_neg second_pos second_neg optical_area local_optical_pressure".split())
    for ch,(R,L) in product(['scalar-gauge','scalar-scalar'],[(Q(1),Q(1,2)),(Q(1,2),Q(1)),(Q(1),Q(1))]):
        p=L/4;q=R/4;J=1-p*q
        assert J>0 and p*q<Q(1,4)
        # endpoints of each packet at meter s=6. First pass L arrives before overlap.
        # On the second pass old R is now left-moving and arrives first.
        # Mirror solution via odd extension. At the wall s=r, u=v=s+A(s)
        # for opposite profiles. The reflected tail is delayed by the isolated energy.
        for energy in (L,R):
            def A(z):return energy*min(4,max(0,z+2))/4
            def wave(z):return max(0,2-abs(z))
            # Check the unique characteristic chart (contraction) in the
            # affine support region at the wall and the free incoming/outgoing ends.
            def check(t,x0,s0,r0):
                assert s0+A(r0)==t+x0 and r0+A(s0)==t-x0
                return wave(s0)-wave(r0)
            assert 1-(energy/4)**2>0
            for j0 in range(-8,9):
                z0=Q(j0,4)
                assert check(z0+A(z0),0,z0,z0)==0
                assert check(z0-10,10,z0,z0-20-A(z0))==wave(z0)
                assert check(z0+10+energy,10,z0+20+energy-A(z0),z0)==-wave(z0)
        windows=[(6,L,-1),(18+L,R,1),(70+L+R,R,-1),(82+2*R+L,L,1)]
        for (t,_,_),(t2,_,_) in zip(windows,windows[1:]):assert t+2<t2-2
        # Verify centers against reflected characteristics with one delay per encounter.
        assert windows[2][0]==12+32+L+R+26 and windows[3][0]==12+32+R+L+38+R
        left,right=R,L
        for j,(_,amt,direction) in enumerate(windows):
            left-=direction*amt; right+=direction*amt
            assert left+right==R+L and min(left,right)>=0
            if j==1: assert (left,right)==(L,R)
        assert (left,right)==(R,L)
        area=4*p*q/J*J/2*16
        assert area==2*R*L
        raw_r=windows[2][0]-70+L
        raw_l=windows[3][0]-82
        assert raw_r-R==2*L and raw_l-L==2*R
        assert (raw_r-raw_l)==L-R
        tab.writerow([ch,R,L,L,R,left,right,2*L,2*R,(2*L-2*R)/4,raw_r,raw_l,(raw_r-raw_l)/4,windows[2][0],windows[3][0],R,L,L,R,area,(p+q-2*p*q)/J])
        print(ch,R,L,'mutual phase',(2*L-2*R)/4,'raw phase',(raw_r-raw_l)/4)
print('six two-pass records, reflected energy and optical pressure')
