"""Exact rational continuum moments. Remove π before the angular integration."""
import sympy as s
u,q,y,z=s.symbols('u q y z')
R=1-u**2
# transverse radius squared R*q; normalized v-location y; maximum affine length 1-q
A=(1-q)*(1-y)
def integral(p):
    # ∫ dτ at τ=z*A. dV/π after azimuthal integration is R*(1-q) du dq dy.
    x=s.expand(p*R*(1-q)*A)
    for v,a in [(z,0),(y,0),(q,0),(u,-1)]:
        x=s.integrate(x,(v,a,1))
    return x
T=(z*A)**2
base=integral(T)
E=integral(T**2*(R*q+u**2)/12)
B=integral(T**2*R*q/12)
print(base,E,B,E/B)
print('relative trace derivatives',-E/base,-B/base)
# H normalized by central slice volume and common amplitude.
v=s.Rational(1,5)
HE=v/2-15*E/base
HB=v-15*B/base
print('stress',HE,HB,HE/HB)
