from fractions import Fraction as F
from leakage import data
for d in (2,3):
    V=2**d
    a,D,L=data(d)
    _,_,M=data(d,2)
    # coefficientwise domination, evaluation of both time integrals
    from flint import fmpz_poly as poly
    X=poly([0,1]);Y=X**(32*d+1)
    def term(P):
        return sum(F(int(v),i*j) for n,v in enumerate((P**32).coeffs()) if (i:=n%(32*d+1)) and (j:=n//(32*d+1)))
    J=F(V**3,V**16*(2*V)**32)*(term((1+X)**d+(1+Y)**d)+2*term((1+X)**d+(1+X*Y)**d-2))
    print("J cubic",float(J))
    for u in [F(1,4),F(1)]:
        m=1-u*D
        A=u*a
        nlo=-A-u*u*(L[0]+u*J+u*u*V*D*M[0]/m)
        odd=(A-u*u*L[0]+u**3*J)/(1+u*u*M[0])
        even=(-A-u*u*L[0]+u**3*J)/(1+u*u*M[0])
        clo= -u*u*(L[1]+u*u*V*D*M[1]/(1-u*u*D*D))
        chi= -u*u*L[1]/(1+u*u*M[1])
        assert even<odd<clo<chi<0
        assert nlo<even and m>0
        # neutral transfer argument in positive.py also computed independently
        T={(2,F(1,4)):46881,(2,1):28640,(3,F(1,4)):9095151,(3,1):6611130}[d,u]
        eps=u*u*L[0]/(m-A)**2
        pos=2*A*(1-(A+u*u*L[0]/m)*T)-eps/T
        # norm of perturbation after changing both cap projectors on V sites
        tilt=pos/(4*u*V)
        def out(l,h):
            return (l*10**20).__floor__(),(h*10**20).__ceil__()
        lo=clo-even
        print('common energy comparison, odd upper and mixed lower, units 1e-20', (odd*10**20).__ceil__(),(clo*10**20).__floor__())
        hi=chi-nlo
        print('V u',V,u,'neutral and charged gaps in units 1e-20',out(pos,odd-nlo),out(lo,hi))
        print('sufficient sin(angle), below which > half gap remains',format(float(tilt),'.8g'))
        # PH odd local occupation matrix element (d mode, spatially extended)
        assert (1-3*eps)**2>F(99999,100000)
        print('d occupancy odd weight lower',format(float((1-3*eps)**2),'.12g'))
