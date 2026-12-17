import math as m
import numpy as np
def omega(q):return 2*m.pi*29979245800*q
u=1.66053906660e-27
for name,a,M,c11,c12,zeta,q in [('C',3.536,12.011,1155.3,149.1,.137,1385.4),('Si',5.415,28.085,172.6,66.8,.523,532.3),('Ge',5.655,72.630,132.7,49.8,.509,308.5)]:
    rho=8*M*u/(a*1e-10)**3
    B=3*(c11+2*c12)*1e9/rho
    shear=(omega(q)*a*1e-10*zeta/8)**2
    print(name,'density B_over_M shear_over_M trace_over_M',rho,B,shear,0)
rho=2*(65.38+16)*u/(m.sqrt(3)/2*3.197**2*5.166*1e-30)
t,s,K,d=-.01,-.05,5.12*8.8541878128e-12,(10.27-5.12)*8.8541878128e-12
print('ZnO density E D',rho,s*s/d/rho,(s*K-t*d)**2/(d*K*(K+d))/rho)
print('Bi2Se3 pressure path only',*((omega(q)*2.44e-10)**2 for q in [73,173]))
q0=5.43157422e-3*1.602176634e-19/(6.62607015e-34*29979245800)
print('target cm^-1, width, detuning at 44',q0,q0*5e-7,(44/q0-1)*2e6)
d=6.15e-10
for q in (40.1,44):
    print('bilayer center, eV, isolated, transferred PBE-D3 and Feldman',q,6.62607015e-34*29979245800*q/1.602176634e-19,*[(omega(q)*d*(1+2*c13/c33)/2)**2 for c13,c33 in [(0,1),(10.63,63.47),(23,52)]])
    lines=[]
    for n in range(2,20):
        D=np.diff(np.eye(n),axis=0)
        K=D.T@D/2
        x=(np.arange(n)-(n-1)/2)*d
        vals,V=np.linalg.eigh(K)
        rates=[]
        for j in range(1,n):
            w=q*m.sqrt(vals[j])
            f=omega(w)**2*(V[:,j]@x)**2/n
            fref=omega(q)**2*d*d*(V[-1,j]-V[0,j])**2/(4*n*vals[j])
            if j%2:
                assert m.isclose(f,fref,rel_tol=1e-9)
                lines.append((abs(w-q0),n,j,w,f))
            else: assert f/(omega(q)*d)**2<1e-15
            rates.append(f)
        total=(n-1)/n*(omega(q)*d)**2/2
        assert m.isclose(sum(rates),total,rel_tol=1e-9)
        if n in (2,3,4,19): print('N, fundamental, fractional weight',n,format(q*m.sqrt(vals[1]),".10g"),format(float(rates[0]/total),".10g"))
    dist,n,j,w,f=min(lines,key=lambda item:(round(item[0],9),-item[4]))
    print("closest N j q b/M widths",n,j,format(w,".10g"),format(float(f),".10g"),format(dist/(5e-7*q0),".10g"))
