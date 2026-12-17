"""Independent unbroken-EW step running in the LAW-0267 D + L hybrid."""
from math import pi, log, sqrt
import numpy as np
from scipy.integrate import solve_ivp

N = 9059.320649
T = .02549897756**2

def meeting(threshold, mode, tol, scalars='DL'):
    b = np.array([4.1, -19/6, -7.])
    B = np.array([[199/50, 27/10, 44/5], [.9, 35/6, 12], [1.1, 4.5, -26]])
    # Inverse alphas, 1/top^2, singlet Yukawa norm squared, log short factors
    u = np.array([59, 29.57, 8.47, 1., 0., 0., 0.])
    start = 91.19
    def rhs(t, state):
        a = 1/state[:3]
        z, v = state[3:5]
        dx = -b/(2*pi) - B@a/(8*pi**2)
        dx += (np.array([1.7, 1.5, 2])/z + np.array([.3, .5, 0])*v)/(32*pi**3)
        dz = z*(np.array([.85, 2.25, 8])@a)/(2*pi) - (9+2*z*v)/(16*pi**2)
        dv = v*(6/z/(16*pi**2)-(.45*a[0]+2.25*a[1])/(2*pi)) if mode=='linear' else 0
        ds = np.array([[.55, 2.25, 2], [1.15, 2.25, 2]])@a/(2*pi)
        return [*dx, dz, dv, *ds]
    def event(t, state):
        return state[0]-state[1]
    event.terminal = True
    for end, tags in [(1100,'L'),(threshold,'N'),(3e4,'QQ'),(1e5,'DUU'),(2.435e18,'')]:
        result = solve_ivp(rhs, (log(start),log(end)), u, method='DOP853',
                           events=event, rtol=tol, atol=tol*1e-3)
        assert result.success and np.min(result.y[:3])>5
        u = result.y[:,-1]
        if result.status == 1:
            assert tags==''
            mu = np.exp(result.t[-1])
            x = u[0]
            gap = u[2]-x
            A, A2 = np.exp(u[5:])
            p = .938272
            width = p/(32*pi)*(1-(.134977/p)**2)**2*(4*pi/x)**2/mu**4
            width *= (1.247*.159/sqrt(2))**2*(A*A+(1+.974**2)**2*A2*A2)
            tau = 6.582119569e-25/(365.25*86400*width)
            if scalars=='DL': assert mu>10**15.5 and abs(gap)<.25
            return np.array([mu,x,gap,A,A2,tau])
        for key in tags:
            if key=='N':
                if mode!='off':
                    u[4] = T
                continue
            c,w,y = dict(D=(3,1,-2),U=(3,1,4),Q=(3,2,1),L=(1,2,-3))[key]
            C = np.array([y*y/60,(w*w-1)/4,4/3 if c==3 else 0.])
            indices = c*w*C/[1,3,8]
            adj = np.diag([0,2,3])
            b += indices*4/3
            B += indices[:,None]*(4*C+20/3*adj)
            if key in scalars:
                b += indices*2/3
                B += indices[:,None]*(8*C+4/3*adj)
        start = end
    if 'Q' in scalars: return np.array([-1.,u[0],u[0]-u[1]])
    raise AssertionError('no crossing')

print('mode threshold_factor mu_GeV x gap A A2 tau_y')
for mode,k in [('off',1),('fixed',1),('fixed',.5),('fixed',2),('linear',1)]:
    row = meeting(k*N,mode,2e-12)
    other = meeting(k*N,mode,1e-10)
    assert np.max(abs(row/other-1)) < 5e-9
    if mode=='off':
        baseline = row
        assert 1.55189e16<row[0]<1.55193e16 and .13297<row[2]<.13301
        assert abs(row[-1]/4.40352e35-1)<2e-6
    print(mode,k,*['%.10g'%v for v in row])
    print('delta_gap delta_tau_ppm','%.6g'%(row[2]-baseline[2]),'%.6g'%((row[-1]/baseline[-1]-1)*1e6))
for scalars in ['DLU','DLQ','DLUQ']:
    row=meeting(N,'fixed',2e-12,scalars)
    other=meeting(N,'fixed',1e-10,scalars)
    assert np.max(abs(row/other-1))<5e-9
    print('scalar_reps',scalars,*['%.10g'%v for v in row])
