from fractions import Fraction as Q
from itertools import product
import sympy as sp
import csv

def probe(H,x):
    answer=Q(0)
    for i,width in enumerate([4,2+6*H]):
        shift=Q(4,3)*(Q(1,4)-2*(x-16)+4*i)
        answer+=max(0,min(width,9-shift)-max(0,-shift))*Q(1,6)
    return answer

with open('transfer.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow("r d H J r_after gross packet residual return_net dump work_ticks support_x area probe18 G_minus_F arrival_bound".split())
    for r,d in product(range(8),range(4,7)):
        s=(r+d)%8
        J=s-r
        H=int(J<0)
        F=Q(4+2+6*H,8)
        G=Q(9,8)
        packet=F+G+G/8
        gross=abs(J)*3
        line=gross-packet
        lossy=(F+G)*Q(7,8)+line
        loss=G/8+(F+G)/8
        work=loss+Q(1,64)
        assert gross==(lossy+work-Q(1,64)) and work*64==25+6*H and line>=Q(207,64)
        assert min(s,7-s,r,7-r)>=0
        assert (3*r+(-1 if H else 1)*gross)==3*s
        area=2*F*2*G
        assert area==Q(27,8)*(1+H)
        assert probe(H,18)==Q(1,3)+H
        # On this fixed gap and small region the second support remains inside G.
        for x in [18-Q(1,16),18+Q(1,16)]:assert probe(H,x)==probe(H,18)
        delta=(32+2*F)-(32+Q(1,4)+2*G)
        for err in [-Q(1,4),0,Q(1,4)]:
            for sign in [1,-1]:
                assert (sign*(delta+err)>0)==bool(H if sign>0 else 1-H)
        bound=max(Q(1,4)+4+1+(2+6*H)+32+2*G,9+32+2*F)
        assert bound<=Q(95,2)<64
        out.writerow([r,d,H,J,s,gross,packet,line,lossy,loss,work*64,F-G-G/8,area,probe(H,18),delta,bound])
print("24 edges, energy, impulse, timing, local trace, reflection, terminal margin")
a,b,m=sp.symbols('a b m',real=True)
z=(a*b*m)**2
D=(1-sp.sqrt((1-2*a*a)*(1+2*b*b)*(1+2*m*m)))/2
laws={'guide':0*z,'mixed':z,'mask':z*(1-64*z)**2/100}
def response(L):
    density=a*sp.diff(L,a)-L
    pressure=L-b*sp.diff(L,b)
    intensity=-sp.diff(L,m)
    return [L,density,pressure,intensity,density-pressure,sp.diff(intensity,m)]
base=response(D)
with open('bias.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow('H divisor m model L density pressure intensity trace slope delta_energy delta_trace'.split())
    for name,c in laws.items():
        r=response(D+c)
        diff=[sp.factor(x-y) for x,y in zip(r,base)]
        assert sp.simplify(diff[1]+diff[2])==sp.simplify(diff[4]+2*m*diff[3]+2*c)==0
        for H,k in product(range(2),[2,4]):
            inputs={a:sp.Rational(1,2),b:sp.Rational(1,2),m:sp.Rational(H,k)}
            at=lambda x:sp.simplify(x.subs(inputs))
            extra=at(diff[4])
            if name=='mask':assert extra==(0 if k==2 else -sp.Rational(3*H,204800))
            if name=='mixed':assert extra==sp.Rational(H,8*k*k)
            assert at(r[-1])>0
            out.writerow([H,k,inputs[m],name,*map(at,r),at(diff[1]),extra])
            if H:print(name,k,'delta energy',at(diff[1]),'delta stress',extra,'delta intensity',at(diff[3]))
# Counterfactual weak-field endpoint and a coherent transfer test at d=4
assert [6*j for j in (4,-4)]==[24,-24]
V=sp.Matrix([[1,1],[1,-1]])/sp.sqrt(2)
shake=sp.Matrix([[0,1],[1,0]])
rho=sp.diag(sp.Rational(1,2),sp.Rational(1,2))
assert V*shake*V==sp.diag(1,-1) and V*shake*rho*shake*V==rho
print('coherent d=4 Hadamard-swap-Hadamard vs dephasing verified')
