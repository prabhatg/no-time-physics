"""Four normalized channels, rotating polarization and a separation test."""
import math, csv, itertools
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad

def H(r):
    def th(t):
        if t<2:
            z=math.exp(-2*math.pi/t)
            return (64/t**2)*z*sum(z**(j*(j+1)) for j in range(6))**4
        return (1+2*sum((-1)**j*math.exp(-math.pi*j*j*t/2) for j in range(1,9)))**4
    fun=lambda x:x*math.exp(-x)*th(x/r)
    return sum(quad(fun,l,h,epsabs=1e-13,epsrel=1e-13)[0] for l,h in ((0,2*r),(2*r,np.inf)))
def F(r):return 2+4*H(r)
def matrix(vec,a,c):
    x,y=vec
    G=np.array([[x,y],[-y,x]])
    d=np.array([-y,x])
    phase=a*np.outer(vec,vec)+c*np.outer(d,d)
    return np.block([[1j*phase,G],[-G.T,np.zeros((2,2))]])
def propagate(seq,a,c):
    U=np.eye(4)
    for vec in seq: U=expm(matrix(vec,a,c)/len(seq))@U
    return U
def exterior(U):
    # Explicit action on the 4-fold antisymmetric wedge, independent of det.
    ans=0j
    for order in itertools.permutations(range(4)):
        inv=sum(j>k for i,j in enumerate(order) for k in order[i+1:])
        ans+=(-1)**inv*math.prod(U[i,j] for i,j in enumerate(order))
    return ans
G=.8
h=(G,0)
v=(0,G)
schedules={'fixed':[h,h,(-G,0),(-G,0)],'turn':[h,v,(-G,0),(0,-G)],
           'pair':[h,(-G,0),v,(0,-G)]}
r0=.01
alpha=8*math.pi*r0*r0/F(r0)
q2=4*math.pi*alpha
M=1.e13
omega=.001
invT=q2*r0*r0
L=2*omega*M*M*invT
print('alpha q² omega L and |qf|/m²',alpha,q2,omega*L,G/(r0*math.sqrt(omega*L)))
with open('rotation.csv','w') as fp:
    wr=csv.writer(fp,lineterminator='\n')
    wr.writerow(['mass','extra','shape','order','a','b','c','x_to_tensor','y_to_tensor','phase_lift','residual'])
    for mass,extra,shape in itertools.product((1.,2.),(0.,.25),('common','offset')):
        # A matched residual at r0 and its mass transfer from the LAW-0137 local table.
        a0=1+4*F(r0*mass*mass)/(mass**4*F(r0))
        a=a0+4*extra
        b=1+2*extra*(1 if shape=='common' else .5)
        c=a
        for name,seq in schedules.items():
            U=propagate(seq,a,c)
            theta=(a+c-4*b)*G**2
            observed=exterior(U)*np.exp(-4j*b*G**2)
            err=max(abs(np.exp(1j*theta)-observed),np.max(abs(U.conj().T@U-np.eye(4))))
            assert err<1e-11
            if shape=='common':assert abs(theta-2*(a0-2)*G**2)<1e-12
            P=np.sum(abs(U[2:,:2])**2,axis=0)
            row=[mass,extra,shape,name,a,b,c,*P,theta,err]
            if name=='turn':print(*row)
            wr.writerow(row)
# The determinant recovers the sum even if the quartics differ.
U=propagate(schedules['turn'],5,4)
assert abs(exterior(U)-np.exp(9j*G**2))<1e-12
print('rotating unequal-quartic control ok')
