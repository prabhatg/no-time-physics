import mpmath as mp
mp.mp.dps=90
N=mp.mpf('4.7647379955e12')
S=mp.mpf('1.6630664179e-17')
eta=S/N
def fmt(*x):return ' '.join(mp.nstr(i,11) for i in x)
# η is sin² of a mixing angle. C and D are amplitude coefficients.
D=mp.sqrt(eta)
C=mp.sqrt(1-eta)
print('eta, neutral loss limit, coherent overlap loss',fmt(eta,(4*S-eta)/(1+4*S-eta),1-mp.exp(-N*(1-C)**2)))
for loss in map(mp.mpf,('0','1e-17','1e-12')):
    u=(4*S-eta-loss/(1-loss))/(1-eta)
    if u<=0:
        print('loss FI ceiling',fmt(loss,4*S/(eta+loss/(1-loss))))
        continue
    r=-mp.log(u)/2
    cost=mp.sinh(r)**2
    # order of components x,p for field, then x,p probe. Input field centered on p axis.
    I=mp.eye(2)
    T=mp.matrix([[C,0,-D,0],[0,C,0,-D],[D,0,C,0],[0,D,0,C]])
    V=T*mp.diag([1,1,u,1/u])*T.T/2
    d=T*mp.matrix([mp.sqrt(2*N),0,0,0])
    info=(1-loss)*d[2]**2/((1-loss)*V[2,2]+loss/2)
    assert abs(info-1)<mp.mpf('1e-65')
    field=(V[0,0]+V[1,1]-1)/2+C*C*N
    probe=(V[2,2]+V[3,3]-1)/2+S
    assert abs(field+probe-N-cost)<mp.mpf('1e-60')
    # field fidelity against incoming pure coherent state (covariance I/2)
    A=V[0:2,0:2]+I/2
    z=mp.matrix([0,(1-C)*mp.sqrt(2*N)])
    F=mp.exp(-(z.T*A**-1*z)[0]/2)/mp.sqrt(mp.det(A))
    print('loss dB quanta J FI emitted field_delta infidelity',fmt(loss,-10*mp.log10(u),cost,cost*mp.mpf('.02')*mp.mpf('1.602176634e-19'),info,eta*cost,field-N,1-F))
