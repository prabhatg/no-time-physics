import numpy as np,json
from math import sqrt,pi
from stress import L
from charges import y,ratios
from scipy.integrate import simpson
D=json.load(open('inputs.json'))['NuFIT_6.0_IC19_NO']
s12,s13=sqrt(D['s12'][0]),sqrt(D['s13'][0])
c12,c13=sqrt(1-s12**2),sqrt(1-s13**2)
u=np.array([-s12,c12,0])+1j*np.array([-c12*s13,-s12*s13,c13])
U=np.array([[c12*c13,s12*c13,s13],u/sqrt(2),u.conj()/sqrt(2)])
H=(U*np.sqrt([0,D['d21'][0],D['d31'][0]]))@U.conj().T
def coeff(p,s):
    R=L*np.exp(s)
    x=4*pi*pi*np.exp(p)
    return np.array([1,1+x/R,1+x*R,1+x*(R+1/R)])
def factors(s):
    R=L*np.exp(s)
    return np.exp(-pi*R/6),np.exp(-pi/(6*R))
X,Y=factors(0)
C=H.trace().real/3
B=(H[0,0].real-C)/Y
P=(2*H[1,0]+H[2,1])/(3*X)
Q=2*(H[1,0]-H[2,1])/(3*X*Y)
J=coeff(0,0)*[C,B,P,Q]
def mass(p,s,respond=True):
    c,b,k,q=J/(coeff(p,s) if respond else coeff(0,0))
    fx,fy=factors(s)
    G=np.diag(c+b*fy*np.cos(2*pi*np.arange(3)/3)).astype(complex)
    for j in range(3):
        v=(j+1)%3
        G[v,j]=fx*(k+q*fy*np.cos(2*pi*(j+.5)/3))
        G[j,v]=G[v,j].conjugate()
    return G*np.exp(.5*p)
def prob(M):
    _,V=np.linalg.eigh(M.conj().T@M)
    return abs(V)**2
print('axion source coefficients',J)
assert abs(mass(0,0)-H).max()<1.e-10
assert abs(prob(H)-abs(U)**2).max()<1.e-10
for n in ['start','aligned','opposed','gas']:
    A=np.load('history.npz')[n] if n!='gas' else np.loadtxt('gas.csv',skiprows=1,delimiter=',')
    t=A[:,0];p=A[:,1];s=A[:,2]
    trial=A[::4] if n!='gas' else A
    ss=[];phase=0.
    for _,r,b,*_ in trial:
        G=mass(r,b);F=prob(G)
        ss.append([F[0,2],prob(mass(r,b,False))[0,2],prob(.5*(G+mass(-r,-b)))[0,2],max(abs(F[1]-F[2])),
                   max(np.linalg.eigvalsh(G.conj().T@G))])
    q=np.array(ss)
    assert q[:,3].max()<1e-8
    # norm bound for a 1 GeV local test mode. Includes time unit conversion eV^-2 to GeV^-2.
    bound=q[:,4].max()*1e-18*2.435e18/1.e12*20/2
    print(n,'max changes Ue3sq, fixed, mirrored',abs(q[:,:3]-D['s13'][0]).max(0),
         'reflection',max(q[:,3]),'1 GeV amplitude bound',bound)
    print('max rate / first neutral gap',max(abs(A[:,3:5]).flatten())*(1.e6/2.435e18)*sqrt(L)/(2*pi))
    if n=='gas':continue
    # Low-energy extrapolation of clock sensitivities, external Ramsey calibration only.
    shifts=ratios(p,s,1.)
    angles=simpson(shifts,x=t,axis=1)
    print('integrated log sensitivities',angles)
    # A finite three-qubit readout. Detector starts in thermal mixture, bath is one fresh qubit.
    # Each |10>,|01> rotation is energy conserving. Input occupation encodes the calibrated fringes.
    for angle in angles:
        h=(1+np.sin(angle))/2
        init=[h,.08,.02]
        def state(q):return np.diag([1-q,q])
        rho=np.kron(np.kron(state(h),state(.08)),state(.02))
        def gate(a):
            c,s=np.cos(a),np.sin(a)
            return np.array([[1,0,0,0],[0,c,-s,0],[0,s,c,0],[0,0,0,1]])
        W=np.kron(gate(1.1),np.eye(2))
        R=np.kron(np.eye(2),gate(.95))
        def means(x):
            return [np.diag(x)@((np.arange(8)>>k)%2) for k in (2,1,0)]
        rho=W@rho@W.T
        pre=means(rho)
        after=means(R@rho@R.T)
        pfalse=.08*np.cos(1.1)**2
        pmiss=.92*np.cos(1.1)**2
        assert abs(sum(init)-sum(after))<1.e-13 and abs(pre[1]-((1-pmiss)*h+pfalse*(1-h)))<1.e-12
        print('input, registered, false|0, miss|1, bath gain, residual',h,pre[1],pfalse,pmiss,after[2]-.02,after[1])
