from decay import *
from scipy.optimize import brentq
print('Gaussian outside-box union bounds log10')
for s in (5,45,53):
    from scipy.special import log_ndtr
    print(s,round((log(6)+log_ndtr(-s))/log(10),3))
# Calibration-blind charged lepton rotation with fixed CKM and PMNS (co-rotate neutrinos).
d=np.sqrt(1-v*v)
row=np.array([1+v*v,v*d])
r=np.array([[row[1],row[0]],[-row[0],row[1]]])/np.linalg.norm(row)
assert np.allclose(r.T@r,np.eye(2)) and abs((row@r)[0])<1e-14
print('rotation first column',*np.round(r[:,0],7),'e zero, mu amplitude',round((row@r)[1],7))
print('fractional e amplitude needed to hit SK for 421 %.6f'%np.sqrt(7.0525e28/bound))
for name in ['3221','421']:
    m=Spec(name)
    print(name)
    for k in (.5,1,2):
        U,I=m.thresh(np.array([[log(k)]]))
        w=m.check(obs(np.zeros((1,3)))[0],U[0],I[0])
        MI,MU,A,g=display(w)
        print('k',k,'MI MU inverse coupling lifetime central H,R',*(f'{x:.6g}' for x in (MI,MU,A,life(A,MU,.159,2.726))))
        if k==1:
            print('dim6 |delta A| unit fractional coefficient at MU %.6g'%(A*(MU/PL)**2))
            print('required suppression M_D/100 %.5g'%((MI*np.sqrt(.002509)*1e-9)**.5/100))
            print('aligned tree top-Dirac estimate mnu[eV] %.6g'%(1e13/MI))
    print('slope d ln MU/d ln k at one loop %.8f'%((m.inv[0]+m.inv[1])@np.array([70.4,72.,74.])/6))
for m1 in (0.,):
    a=.978*.3036*np.sqrt(7.388e-5+m1*m1)
    b2=.022*np.sqrt(.002509+m1*m1)
    print('m_bb meV normal m1=0',round(1000*abs(a-b2),4),round(1000*(a+b2),4))
    print('Gaussian amplitude SD meV 3 sigma 90 percent',round(1000*abs(a-b2)/(3+ndtri(.9)),4))
    print('Gaussian rate SD meV^2 3 sigma 90 percent',round(1e6*abs(a-b2)**2/(3+ndtri(.9)),4))
print('HK ten years signal and probability of at least one signal for central 3221')
for N,bg in [HK,(HK[0]*190/187,HK[1]*190/187)]:
    print('signal %.7g chance %.7g power %.7g reach %.7g'%(N/5.6785e38,-np.expm1(-N/5.6785e38),det(N,bg)[2](5.6785e38),det(N,bg)[1]))
# Even with no backgrounds, require at least one event.
print('ideal background-free exposure multiplier HK %.5g'%(log(10)*5.6785e38/HK[0]))
