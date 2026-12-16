"""Agent B, LAW-0202 review. Independent check of A's one-loop self-energy coefficients against closed forms.
G_d(0) = int_0^inf exp(-2 d t) I0(2t)^d dt is the d-dimensional lattice Green function at the origin."""
import mpmath as mp
mp.mp.dps=30
G=lambda d: mp.quad(lambda t: mp.e**(-2*d*t)*mp.besseli(0,2*t)**d,[0,1,10,100,mp.inf])
G3,G4=G(3),G(4)
print("G3(0) =",mp.nstr(G3,12),"  (static charge: a*delta = q*G3/2 =",mp.nstr(G3/16,10),"at q=1/8; A: .01579569)")
print("G4(0) =",mp.nstr(G4,12))
print("3*G4(0) =",mp.nstr(3*G4,10),"  (A's scalar coefficient .46480017)")
print("Wilson r=1: 51.43471/(16 pi^2) =",mp.nstr(mp.mpf('51.43471')/(16*mp.pi**2),8),"  (A's Wilson coefficient .32571412; 51.43471 is the standard Feynman-gauge value)")
print("Overlap log: 3/(8 pi^2) =",mp.nstr(3/(8*mp.pi**2),8)," = 3 alpha/(2 pi) with alpha=q/(4 pi): Weisskopf")
s=mp.mpf('1.01122'); f=mp.mpf('1.002801')
print("Richardson (shallow, corrected, a=1/64,1/128):",mp.nstr(f-(s-f)/3,6),"  ratio of excesses:",mp.nstr((s-1)/(f-1),4))
