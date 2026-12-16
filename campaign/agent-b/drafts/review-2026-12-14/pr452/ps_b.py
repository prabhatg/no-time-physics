"""Agent B, LAW-0208 review. (1) Positronium: A's leading rates and the standard one-loop QED corrections, to show the 2.43% triplet
miss is the known O(alpha) term, not a failure of the induced photon. (2) Size of A's eta = 0 contact term in positronium at first
order: Delta E = -(q Z/M0)|psi(0)|^2 with q Z = 16 pi^2, M0 = sum Int J dt over the filtered rows at A's k = 5 multiplier g = 16.052,
in tower units (M_P = sqrt(B/2pi) = 1.22089e19 GeV). NUMERICAL (mpmath); one-loop coefficients are the textbook values
(ortho: -10.286606 alpha/pi, Adkins et al.; para: -(5 - pi^2/4) alpha/pi, Harris-Brown), quoted, not derived here."""
import mpmath as mp
mp.mp.dps=25
a=1/mp.mpf('137.036'); me=mp.mpf('510998.95069'); hbar=mp.mpf('6.582119569e-16')
G2=me*a**5/2; G3=2*(mp.pi**2-9)*me*a**6/(9*mp.pi); per_us=lambda G: G/hbar*1e-6
p0,o0=per_us(G2),per_us(G3); pexp,oexp=mp.mpf('7990.9'),mp.mpf('7.0401')
print("leading: para %s /us (%+.3f%% vs 7990.9), ortho %s /us (%+.3f%% vs 7.0401)"%(mp.nstr(p0,7),100*(p0/pexp-1),mp.nstr(o0,6),100*(o0/oexp-1)))
p1=p0*(1-(5-mp.pi**2/4)*a/mp.pi); o1=o0*(1-mp.mpf('10.286606')*a/mp.pi)
print("with one-loop: para %s /us (%+.3f%%), ortho %s /us (%+.3f%%)"%(mp.nstr(p1,7),100*(p1/pexp-1),mp.nstr(o1,6),100*(o1/oexp-1)))
p2=p1+p0*2*a*a*mp.log(1/a); o2=o1+o0*(-a*a/3*mp.log(1/a))
print("adding the alpha^2 log terms: para %+.3f%%, ortho %+.3f%%"%(100*(p2/pexp-1),100*(o2/oexp-1)))
# contact
B=8*mp.log(2)/3; MPt=mp.sqrt(B/(2*mp.pi)); GeV=MPt/mp.mpf('1.22089e19'); g=mp.mpf('16.052')
def M0_row(a_,n,J,ratio):
    U=mp.findroot(lambda t: ratio(t)-g,(a_*(1+mp.mpf('1e-9')),a_+100),solver='bisect')
    return n*mp.quad(lambda t: J(mp.sqrt(1-a_/t)),[a_,U])
tower=[(2,64,0),(4,0,64),(8,84,0),(16,0,11),(32,2,0)]
M0=0
for a_,s,d in tower:
    T=lambda b,s=s,d=d:((s-2*d)*b**5+5*d*b**3)/30; J=lambda b,s=s,d=d:((s-2*d)*b**3+6*d*b)/3
    M0+=M0_row(mp.mpf(a_),1,J,lambda t,a_=a_,T=T,J=J: J(mp.sqrt(1-a_/t))/(t*T(mp.sqrt(1-a_/t))))
print("M0 from the old tower rows alone = %s tower units^2 (the light rows add a few units more; the order of magnitude below is unchanged)"%mp.nstr(M0,6))
m=me*1e-9*GeV; psi0=m**3*a**3/(8*mp.pi); dE=-16*mp.pi**2/M0*psi0; B0=m*a*a/4
print("first-order contact shift / Coulomb binding = %s   (about (m_e/M_P)^2 x alpha)"%mp.nstr(dE/B0,4))
