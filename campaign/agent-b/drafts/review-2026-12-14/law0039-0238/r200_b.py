# Agent B independent checks for the 200-LAW review
import sympy as sp, mpmath as mp
m,mu,R,M=sp.symbols('m mu R M',positive=True)
# 1. LAW-0096 thin dust shell: sqrt(1-2m/R)-sqrt(1-2M/R)=mu/R  =>  M = m + mu sqrt(1-2m/R) - mu^2/(2R) exactly
Mexpr=m+mu*sp.sqrt(1-2*m/R)-mu**2/(2*R)
lhs=sp.sqrt(1-2*m/R)-mu/R
print("0096 shell exact:", sp.simplify(lhs**2-(1-2*Mexpr/R))==0)
# 2. LAW-0120 Pr=[1+cos(pi/(D+1))]/2 at D=4
print("0120 Pr(D=4) =", mp.nstr((1+mp.cos(mp.pi/5))/2,8))
# 3. LAW-0167 rms 3.31e-11 eV^4 against observed dark energy and the everpresent-Lambda scale
H0=mp.mpf('1.4385e-33')  # eV, h=0.674
MP=mp.mpf('2.435e27')    # reduced Planck mass, eV
rho_c=3*MP**2*H0**2; rho_L=mp.mpf('0.685')*rho_c
print("rho_crit =",mp.nstr(rho_c,4),"eV^4; rho_Lambda =",mp.nstr(rho_L,4),"eV^4; 0167/rho_Lambda =",mp.nstr(mp.mpf('3.31e-11')/rho_L,4))
print("Lambda energy scale rho_L^(1/4) =",mp.nstr(rho_L**0.25*1e3,4),"meV")
# 4. LAW-0238 Cassini p bound 3/159998
print("3/159998 =",mp.nstr(mp.mpf(3)/159998,6))
