"""Agent B checks for LAW-0393 (#831). Independent code; mpmath."""
import mpmath as mp
mp.mp.dps=25
def stats(pop):
    N=sum(n for n,g in pop); E=sum(n*g for n,g in pop); I=sum(n/g for n,g in pop)
    return N,E,I,(E-I)/(3*E)   # p/rho = (sum(g-1/g))/(3 sum g)
def R(pop,th):
    E=sum(n*g for n,g in pop)
    return sum(n*g*(mp.sinc(th*mp.sqrt(1-1/mp.mpf(g)**2)) if g!=1 else 1) for n,g in pop)/E
A=[(15,mp.mpf(1)),(6,mp.mpf(2))]; B=[(20,mp.mpf(9)/8),(1,mp.mpf(9)/2)]
for lab,pop in (('A',A),('B',B)):
    N,E,I,pr=stats(pop)
    print('1 %s: count %d x 6 = %d, sum gamma %s, sum 1/gamma %s, p/rho %s, R(3 pi) %s'%(lab,N,6*N,mp.nstr(E,6),mp.nstr(I,6),mp.nstr(pr,6),mp.nstr(R(pop,3*mp.pi),9)))
# 2. counting inertia: W = D/d0 - 1 with d_j = 1, a^2 = 1/b
for b in (2,3,4,5):
    print('2 b=%d: W = %s = 1/(b-1)'%(b,mp.nstr(1/(1-mp.mpf(1)/b)-1,8)))
