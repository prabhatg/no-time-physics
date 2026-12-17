from flint import arb as A, arb_mat, ctx
from itertools import product
from z3 import Reals, SolverFor, unsat, sat
def test(name,goal,*eqs):
    s=SolverFor('QF_NRA')
    s.add(*eqs)
    assert s.check()==goal
    print(name,goal)
r,t,b,c,g,i,j,h,e,p,q,x,y,w=Reals("r t b c g i j h e p q x y w")
test('matching',unsat,23*i==21*r+2*t,25*j==23*i+2*b,27*g==25*j+2*c,27*g!=21*r+2*(t+b+c))
test('flat',unsat,g==r,h==r,e==0,g+(h-g)*p+e*q!=r)
test('single_cancel',sat,p<0,q<0,e<0,p+e*q==0)
test('second',unsat,p+e*q==0,x+e*y==0,x*q-p*y>0)
test('at_width',unsat,h>0,g>0,h<g,h-g<=-g/20000,h*h>g*g*99991/100000)
test('ratio_sign',sat,x+y==0,x!=0,x*x==y*y)
test('mass_null',unsat,r>0,t>0,x+2*y==1,r*x+2*r*y!=r)
test('mass_break',sat,x+2*y==1,p+2*q==1,r>0,t>r,r*x+2*r*y!=t*p+2*t*q)
test('norm',sat,r>0,t>0,r!=t,p!=0,q!=0,r*p==t*q)
test('photon_blind',unsat,h>0,y!=0,-695*h*y==0)
test('mass_ratio_hidden',sat,x>0,g>0,r>0,x>1000,g<3,e==0,x-g>900)
test('atom_recoil',unsat,e==0,y==0,x!=r,x-r+e==y)
masses=[(22,48,'47.94794198 +/- 3.8e-7'),(78,195,'194.9647917 +/- 1e-6'),(74,184,'183.95093092 +/- 9.4e-7'),(20,40,'39.962590863 +/- 2.2e-8'),(20,48,'47.95252276 +/- 1.3e-7')]
def basis(Z,a,m,weighted):
    F=a/A(m) if weighted else A(1)
    z=A(Z)/a
    n=1-2*z
    u=1/A(a).root(3)
    return [F*t for t in (1,u,n*n,z*(Z-1)*u,n,z)]
def sub(a,b):return [x-y for x,y in zip(a,b)]
def charges(B,C):
    f,u,s,v,n,z=B
    return (f*C[0]+u*C[1]+s*C[2]+v*C[3],n*C[4],z*C[5],f*C[6]+z*C[7]+v*C[8])
def coeffs():
    return list(map(A,['.093','-.036','-.020','-.00014','.0017','.00055','-.00014','.00082','.00077']))
def show(label,*vals): print(label,*[v.str(10) for v in vals])
def ends(label,v): show(label,v.lower(),v.upper())
def hull(xs):
    val=xs[0]
    for x in xs[1:]: val=val.union(x)
    return val
def report(weighted):
    C=coeffs()
    g=A(2)/9
    k=1-g
    d=2/(3*A.pi()*A('137.036'))*(6+2*g)
    def response(row,dh=k,di=k,dl=k,da=d):
        return g+sum(t*j for t,j in zip(row,[dh,di,dl,da]))
    Bs=[basis(*m,weighted) for m in masses]
    B1=sub(Bs[0],Bs[1]); B2=sub(Bs[3],Bs[4])
    rows=[charges(z,C) for z in Bs]
    U=charges(B1,C); V=charges(B2,C)
    print('F measured',weighted)
    for m,z in zip(masses,rows):show(str(m[:2]),*z)
    def results(label,**kw):
        ti,pt,w,ca,ca8=[response(z,**kw) for z in rows]
        dd=kw.get('da',d)
        scale=1/w
        show(label+' charges',ti,pt,w,ca,ca8)
        show(label+' Rti Rca Rw clockSlope clockShift normalizedClock normalizedTiPt differential',
             (ti/pt)**2,(ca/ca8)**2,w*w/3,-A('6.95')*dd,
             -A('6.95')*dd*w*A('7.286e-33'),-A('6.95')*dd*scale,
             (ti-pt)*scale,A('2.0592e-11')*w*(ti-pt))
        if dd.is_zero():show(label+' 40Ca atomic recoil to optical normalized slope at zero alpha slope (only shield valid)',(g+kw['dl']-ca)/w)
        assert min(ti,pt,w,ca,ca8)>0
    show('g k d',g,k,d)
    results('fixed')
    results('flipped',dh=-k,di=-k,dl=-k,da=-d)
    D=-k*sum(U[:3])/U[3]
    show('single D',D)
    results('single',da=D)
    det=U[1]*V[3]-U[3]*V[1]
    I=-k*((U[0]+U[2])*V[3]-(V[0]+V[2])*U[3])/det
    E=-k*(U[1]*(V[0]+V[2])-V[1]*(U[0]+U[2]))/det
    show('double I E',I,E)
    results('double',di=I,da=E)
    # Fixed d_alpha=0. The two remaining columns would have to cancel
    # a nonzero Qhat. With F=1 they are collinear, so only dh=0 works.
    dI=U[1]*V[2]-U[2]*V[1]
    show('isovector-electron minor',dI)
    if weighted:
        I=-k*(U[0]*V[2]-U[2]*V[0])/dI
        L=-k*(U[1]*V[0]-U[0]*V[1])/dI
        show('shield I L',I,L)
        results('shield',di=I,dl=L,da=A(0))
    A4=arb_mat([sub(z,rows[2]) for z in (rows[0],rows[1],rows[3],rows[4])])
    show('four-force determinant',A4.det())
    for width in [0,10,20,40]:
        # Multiaffine orientation. Global coefficient factors, not per-isotope noise.
        vals=[[],[],[],[]]; ratios=[]; signsOK=True
        for signs in product([-1,1],repeat=9) if width else [[0]*9]:
            CC=[a*(100+width*b)/100 for a,b in zip(C,signs)]
            t=charges(B1,CC); c=charges(B2,CC)
            P,Q=sum(t[:3]),t[3]
            R,S=sum(c[:3]),c[3]
            for l,val in zip(vals,[P,Q,R*Q-P*S,k*P+d*Q]): l.append(val)
            F8=charges(Bs[4],CC)
            Den=(g+k*sum(F8[:3]))*Q-k*P*F8[3]
            Num=Den+k*(R*Q-P*S)
            signsOK=signsOK and Q<0 and Den<0 and Num<0
            ratios.append((Num/Den)**2)
        P,Q,O,G=map(hull,vals)
        a=-k*P/Q
        jump=k*O/Q
        # Joint convex hull for Cramer numerators and denominators
        # enclosed separately, interval evaluation for absolute denominator.
        boxes=[x*A('1 +/- '+str(width/100)) for x in C]
        ca8=response(charges(Bs[4],boxes),da=a)
        rr=(1+jump/ca8)**2
        show(str(width)+'% P Q orientation rawGap D heldGap ca8 Rca',P,Q,O,G,a,jump,ca8,rr)
        if signsOK:
            # Numerator and denominator multiaffine separately. Squaring is monotone here.
            rbox=hull(ratios)
            ends("vertex Rca",rbox)
            ends("rawGap",G)
            ends("orientation",O)
        if width<=20:
            assert signsOK and rbox<A('.9999')
            assert Q<0 and O>0 and ca8>0 and ca8+jump>0
            assert rr<A('.9999')
            assert G<0
        if weighted:
            # Determinant factors dIcol * dLcol * dCoul * det with
            # columns [s_C*deltaU + a_C*deltaS, deltaF*n,deltaF*z,deltaF*v]
            def coeff(j):
                ds=[sub(Bs[l],Bs[2]) for l in (0,1,3,4)]
                return arb_mat([[r[k] for k in [j,4,5,3]] for r in ds]).det()
            d4=boxes[4]*boxes[5]*boxes[8]*(boxes[1]*coeff(1)+boxes[2]*coeff(2))
            ends('four-force determinant box',d4)
            if width==0: assert (A4.det()-d4).contains(0)
            ns=[C[4]*C[5]*C[8]*C[j]*coeff(j) for j in (1,2)]
            a,b=ns
            if width==0: show('det terms x, y, stress crossing signed',a,b,(b+a)/(a-b))
            vv=[(a*(100+i*width)/100+b*(100+j*width)/100)*(100+k*width)**3/100**3 for i,j,k in product([-1,1],repeat=3)]
            ends('factorized vertex determinant',hull(vv))
            if width<=20:assert hull(vv)<0
            if width==40:assert hull(vv).contains(0)
            if width==0: assert A('.2')<(a+b)/(a-b)<A('.22')
    # blind direction in the F=1 truncation
    values=[z[1]+2*C[4]/C[5]*z[2] for z in rows]
    show('blind relative W',*[v-values[2] for v in values])
for ctx.prec in (128,192):
    print('bits',ctx.prec)
    for flag in (False,True):report(flag)

def panels():
    C=coeffs()
    box=[x*A('1 +/- .40') for x in C]
    for m in [(13,27,'26.98153853 +/- 1.1e-7'),(14,28,'27.97692653465 +/- 4.4e-10'),(29,63,'62.92959772 +/- 5.6e-7')]:
        B=[basis(*t,True) for t in masses+[m]]
        # z=Z/A. Independent F, F*u, F*n^2, F*v, F*z.
        L=arb_mat([[d[j] for j in [0,1,2,3,5]] for d in (sub(B[i],B[2]) for i in [0,1,3,4,5])])
        print('six-species',m[:2]); show('basis determinant',L.det())
        assert not L.det().contains(0)
        H=L.inv()
        a,u,n,v,z=[sum(abs(H[i,j]) for j in range(5))*A('1e-6') for i in range(5)]
        lo=lambda j:abs(box[j]).lower()
        hi=lambda j:abs(box[j]).upper()
        h=min(u.upper()/lo(1),n.upper()/lo(2))
        # q differences divided by qW. Solve h first, then photon, isovector, electron.
        e=(v.upper()+h*hi(3))/lo(8)
        i=(a.upper()+h*hi(0)+e*hi(6))/lo(4)
        l=(z.upper()+2*i*hi(4)+e*hi(7))/lo(5)
        show('one ppm conservative slope ceilings H E I L',*[w.upper() for w in [h,e,i,l]])
for ctx.prec in (128,192):panels()
