# Agent B: late-time ringing of the five-mass matter response after the LAW-0227 pulse (k=.5, T=2).
# R(t) = Im Z(t), Z(t) = (2/(30B)) * int H(s) s e^{i w t} F(w) dw with s = w^2 - k^2 and F the pulse transform.
# Stationary-phase prediction: a pair threshold s0 = 4m^2 rings at w0 = sqrt(s0+k^2) with envelope
# t^-(alpha+1); alpha = 5/2 for complex scalars (H ~ b^5) and 3/2 for Dirac fields (H ~ b^3).
import numpy as np
k, T = 0.5, 2.0; B = 8*np.log(2)/3
S = [64,0,84,0,2]; D = [0,64,0,11,0]; xs = [0.5,1,2,4,8]
a1 = 2*np.pi/T
def ce(om, c):
    q1, q2 = om-c, om+c
    g = lambda q: (np.exp(-1j*q*T)-1)/(-1j*q)
    return (g(q1)+g(q2))/2
om = np.linspace(np.sqrt(2+k*k)+1e-7, 40.0, 800_001)
s = om**2 - k*k
F = 3/8*ce(om,0) - ce(om,a1)/2 + ce(om,2*a1)/8
# smooth taper from omega 30 to 40 removes the artificial 1/t endpoint term of the hard cutoff
taper = np.where(om < 30, 1.0, np.cos(np.pi/2*np.clip((om-30)/10, 0, 1))**2)
F = F*taper
def H(which):
    tot = np.zeros_like(s)
    for i in range(5):
        b2 = np.clip(1-4*xs[i]/s, 0, None); b = np.sqrt(b2)
        if which in ('all','S'): tot += S[i]*b**5
        if which in ('all','D'): tot += D[i]*b**3*(5-2*b2)
    return tot
W = {w: H(w)*s*F*2/(30*B) for w in ('all','D','S')}
def Z(t, w): return np.trapezoid(W[w]*np.exp(1j*om*t), om)
print("R(3) =", Z(3.0,'all').imag, " (A: 4.46822; grid cut at omega = 40)")
ts = [25, 50, 100, 200, 400, 800]
for w in ('D','S','all'):
    env = [abs(Z(t, w)) for t in ts]
    ex = [np.log(env[i]/env[i+1])/np.log(2) for i in range(len(ts)-1)]
    print(f"{w}: |Z| at t={ts}: {['%.4e' % e for e in env]}  local exponents {['%.3f' % e for e in ex]}")
# frequency of the late tail
t1, t2 = 800.0, 800.5
ph = np.angle(Z(t2,'all')/Z(t1,'all'))/(t2-t1)
print("late-time angular frequency", ph, " Dirac threshold sqrt(4+k^2) =", np.sqrt(4.25), " scalar threshold sqrt(2+k^2) =", np.sqrt(2.25))
print("ratio |Z_D/Z_S| at t=800:", abs(Z(800,'D'))/abs(Z(800,'S')))

# Single thresholds: the 64 Dirac fields at m^2 = 1 and the 64 complex scalars at m^2 = .5
for label, coef, x0, kind in (("Dirac m^2=1", 64, 1.0, 'D'), ("scalar m^2=.5", 64, 0.5, 'S')):
    b2 = np.clip(1-4*x0/s, 0, None); b = np.sqrt(b2)
    h = coef*(b**3*(5-2*b2) if kind == 'D' else b**5)
    Wi = h*s*F*2/(30*B)
    env = [abs(np.trapezoid(Wi*np.exp(1j*om*t), om)) for t in ts]
    ex = np.log(env[0]/env[-1])/np.log(ts[-1]/ts[0])
    za, zb = np.trapezoid(Wi*np.exp(1j*om*800.0), om), np.trapezoid(Wi*np.exp(1j*om*800.25), om)
    print(f"{label}: overall exponent t={ts[0]}..{ts[-1]}: {ex:.3f}; local {['%.3f' % (np.log(env[i]/env[i+1])/np.log(2)) for i in range(len(ts)-1)]}; frequency {np.angle(zb/za)/0.25:.4f} vs threshold {np.sqrt(4*x0+k*k):.4f}")
