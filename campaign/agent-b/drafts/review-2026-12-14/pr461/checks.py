"""Agent B, LAW-0212 review. Arithmetic checks of A's stability numbers and of the paired-count rate map.
Output in checks.out."""
import mpmath as mp
mp.mp.dps=30
a=mp.mpf('1.702558044136'); b=mp.mpf('0.9170273266334')
T=b+(a*a-b*b)/2
print("T = b+(a^2-b^2)/2 =", mp.nstr(T,13), " A: 1.945909714563")
print("ln 7 =", mp.nstr(mp.log(7),13), " T - ln7 =", mp.nstr(T-mp.log(7),4), "(A's enclosure +/-2.2e-13: not ln 7)")
print("a^2/2 =", mp.nstr(a*a/2,10), " sqrt2 =", mp.nstr(mp.sqrt(2),10))
print("exact limiting energy (1-a)exp(a-b) =", mp.nstr((1-a)*mp.e**(a-b),13), " A: -1.541110809714")
c=a-b
print("coeffs n=1..5:", [mp.nstr(-((n-1)*a+b)*c**(n-1)/mp.factorial(n),6) for n in range(1,6)])
print("partial sums of attraction:", [mp.nstr(sum(((n-1)*a+b)*c**(n-1)/mp.factorial(n) for n in range(1,N+1)),8) for N in range(1,6)])
old=mp.mpf('0.1346190173'); new=mp.mpf('0.1132006491')
print("paired/old =", mp.nstr(new/old,12), " 2^(-1/4) =", mp.nstr(2**mp.mpf(-0.25),12))
for k in [2,3,4]:
    print(f" k={k} marks per event: {mp.nstr(old*k**mp.mpf(-0.25),9)}  vs gravity .113423346 -> {mp.nstr((old*k**mp.mpf(-0.25)/mp.mpf('.113423346')-1)*100,5)}%")
for r in ['1.16902','1.169200231']: print("events-per-mark factor needed at ratio", r, ":", mp.nstr(mp.mpf(r)**4,8))
print("sharp example needs", mp.nstr((old/mp.mpf('.113423346'))**4,8))
