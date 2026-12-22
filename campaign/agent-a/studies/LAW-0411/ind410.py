"""Run with path to repair.txt. Uses supplied gauge point and table, no fit."""
import sys
from mpmath import mp as m
m.dps=60
mi=m.mpf('513974356.2636227')
x=m.mpf('2.679619152712922e16')/m.mpf('2.435e18')
def table(a,b):
    p=(m.log10(mi)-7)/2
    return m.matrix([m.mpf(c)*(1-p)+m.mpf(d)*p for c,d in zip(a.split(),b.split())])
target=table('4.39e-6 9.7e-6 1.93e-4 2.22e-3 .00961 .6462 .22706 .04486 .00396 1.139 2.8681e-6 6.0421e-4 .010264',
             '3.9e-6 8.7e-6 1.72e-4 1.98e-3 .00844 .5838 .22706 .0456 .00403 1.139 2.8508e-6 6.0056e-4 .010201')
sigma=table('1e-7 1e-7 3e-6 4e-5 8e-5 .0047 .00082 .00044 .00009 .023 3.9e-9 8.3e-7 .000014',
            '9e-8 1e-7 2e-6 4e-5 7e-5 .0048 .00082 .00045 .00009 .023 5.4e-9 1.13e-6 .000019')
def out(label,*v):print(label,*[m.nstr(w,12) for w in v])
def calc(z,report=False):
    P=m.diag([m.exp(z[j]) for j in range(3)])
    B=m.zeros(3)
    for k,(i,j) in enumerate(((0,1),(0,2),(1,2))):
        B[i,j]=m.exp(z[3+k]+1j*z[6+k])
        B[j,i]=-B[i,j]
    y=m.matrix([m.mpf('.04')*(z[9+j]+1j*z[12+j]) for j in range(3)])
    T=y*y.T
    U,D,E=[M/m.sqrt(1+x*x) for M in [P+x*(B+T),x*P+B+T,x*P-3*(B+T)]]
    Hu=U*U.H
    Hd=D*D.H
    f,L=m.eighe(Hu)
    g,R=m.eighe(Hd)
    h=m.eighe(E*E.H,eigvals_only=True)
    V=L.H*R
    c13=m.sqrt(1-abs(V[0,2])**2)
    s13=abs(V[0,2]); s12=abs(V[0,1])/c13; s23=abs(V[1,2])/c13
    c12=abs(V[0,0])/c13; c23=abs(V[2,2])/c13
    def vand(w): return (w[2]-w[1])*(w[2]-w[0])*(w[1]-w[0])
    J=m.im(m.det(Hu*Hd-Hd*Hu))/(2*vand(f)*vand(g))
    assert abs(J-m.im(V[0,0]*V[1,1]*V[0,1].conjugate()*V[1,0].conjugate()))<1e-42
    sd=J/(s12*c12*s23*c23*s13*c13**2)
    cd=(abs(V[2,1])**2-(c12*s23)**2-(s12*c23*s13)**2)/(2*s12*c12*s23*c23*s13)
    delta=m.atan2(sd,cd)
    yval=m.matrix([m.sqrt(v) for v in [f[0],g[0],g[1],f[1],g[2],f[2]]]+[m.asin(s12),m.asin(s23),m.asin(s13),delta]+[m.sqrt(v) for v in h])
    res=m.matrix([(a-b)/s for a,b,s in zip(yval,target,sigma)])
    Rr=m.eighe(U.H*U)[1].H*m.eighe(D.H*D)[1]
    if report:
        out('prediction',*yval)
        out('pulls',*res)
        out('chi2, J, norm T',m.norm(res)**2,J,m.norm(T))
        assert m.norm(res)<m.mpf('1e-6')
        assert m.norm(T-T.T)<1e-52
        assert max(abs(T[i,j]*T[k,l]-T[i,l]*T[k,j]) for i in range(3) for j in range(3) for k in range(3) for l in range(3))<1e-52
        out('|VRub|,|VRcb|,|VRus|',abs(Rr[0,2]),abs(Rr[1,2]),abs(Rr[0,1]))
    return m.matrix(list(res)+[abs(Rr[0,1]),abs(Rr[1,2])])
for idx in [4,8]:
    z=m.matrix([m.mpf(a) for a in open(sys.argv[1]).read().splitlines()[idx-1].split()])
    print('row',idx)
    calc(z,True)
    old=None
    for eps in [m.mpf('1e-11'),m.mpf('1e-17')]:
        Jac=m.zeros(15,15)
        for j in range(15):
            dz=m.eye(15)[:,j]*eps
            Jac[:,j]=(calc(z+dz)-calc(z-dz))/(2*eps)
        sv=m.svd_r(Jac[:13,:],compute_uv=False)
        aug=m.svd_r(Jac,compute_uv=False)
        if old is not None:
            out('step-change norm',m.norm(Jac-old))
            assert m.norm(Jac-old)<aug[14]/1000
        old=Jac
    out('pull Jacobian singulars',*sv)
    out('augmented 15x15 smallest singular',aug[14])
