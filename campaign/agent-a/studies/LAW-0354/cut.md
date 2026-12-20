# Can charge and stress spectroscopy reconstruct a vacuum difference?

[Direct spinors and two-body quadrature](cut.py) · [Results](cut.log) · [Earlier cyclic action](../LAW-0353/ring.md)

This independent physical check uses the free theory, unit absolute charges and the same masses as the cyclic model. The spectral integral below is exploratory. A finite **difference** of determinants can be recovered from fluctuations even when a constant added to the action is invisible. Its interpretation as a gravitating density requires further assumptions.

## Normalization and conservation

Use four-dimensional Minkowski signature $(+---)$, $\hbar=c=1$, relativistic one-particle normalization $2E(2\pi)^3\delta^3$, and connected Wightman transform $W(q)=\int d^4x\, e^{iqx}\langle O(x)O(0)\rangle_c$. A constant shift drops out. Use the ordinary positive-energy vacuum and normal order bilinears. For comparison see [Karateev on current and stress spectral representations](https://arxiv.org/abs/2012.08538) and [Martín and Verdaguer on the scalar noise kernel](https://arxiv.org/abs/gr-qc/0001098). The factors here follow directly from forward pair phase space. With the definition $\langle\{\delta O(x),\delta O(0)\}\rangle/2$ the symmetrized spectrum is half the forward weight plus half its reflected transpose. A real variance uses both signs of frequency.

Set $s=q^2$, $\beta=\sqrt{1-4m^2/s}$ on $q^0>0,\ s>4m^2$. Each listed weight vanishes off this support. Use $P_{\mu\nu}=-\eta_{\mu\nu}+q_\mu q_\nu/s$, $\Pi_0=P_{\mu\nu}P_{\rho\sigma}/3$ and $\Pi_2=(P_{\mu\rho}P_{\nu\sigma}+P_{\mu\sigma}P_{\nu\rho})/2-\Pi_0$. Write the stress weight as $A\Pi_2+B\Pi_0$ and the conserved current weight as $JP$. Both legs are transverse. In particular $W_{0000}=|\mathbf q|^4(2A+B)/(3s^2)$. A spatially homogeneous finite-frequency energy fluctuation has zero support in this vacuum.

|Species|A|B|J|
|---|---|---|---|
|One real scalar|$s^2\beta^5/(480\pi)$|$s^2\beta(1-6\xi+2m^2/s)^2/(48\pi)$|0|
|One charged complex scalar|twice real|twice real|$s\beta^3/(24\pi)$|
|One Dirac|$s^2\beta^3(5-2\beta^2)/(240\pi)$|$m^2s\beta^3/(12\pi)$|$s\beta(3-\beta^2)/(12\pi)$|

Minimal kinetic terms, scalar improvement $\xi(\eta_{\mu\nu}\Box-\partial_\mu\partial_\nu)\phi^2$, the symmetric Dirac stress and a common vector charge are supplied. The common global current stays diagonal after independent unitary rotations of fields carrying the same charge. The conjugate charge sign matters in the current matrix element and disappears on squaring it. Coupling a source with strength e multiplies J by $e^2$. One must divide this out before the comparison.

For outgoing momenta $p,r$ with $q=p+r$, the real scalar vertex is
$$
-p_\mu r_\nu-r_\mu p_\nu+\eta_{\mu\nu}s/2+
2\xi(q_\mu q_\nu-\eta_{\mu\nu}s).
$$
The complex scalar current is $p-r$. For Dirac particles write $j^\mu=\bar u(p)\gamma^\mu v(r)$ and use $[j^\mu(p-r)^\nu+j^\nu(p-r)^\mu]/4$ for the stress. Conservation follows from equal masses and the Dirac equations. In the pair rest frame the scalar spatial stress is $2p_i p_j+(2\xi-1/2)s\delta_{ij}$ and $\sum j^i j^{j*}=2s\delta_{ij}-8p_i p_j$. Average the squared matrix elements over angles. The squared trace divided by 3 yields the scalar projector coefficient, the squared traceless norm divided by 5 yields the spin-two coefficient, and the squared vector norm divided by 3 yields J. Multiply by $\beta/(8\pi)$, with an additional factor 1/2 for identical real bosons. This yields the table. Every cut is positive. The fermion sign of a vacuum determinant does not subtract a physical production probability. Polynomial contact terms of the time-ordered response do not have a pair cut. In contrast, changing the improvement changes B physically.

## A matched test and a mass-splitting test

Put $\xi=1/6$. A mass-degenerate set of two complex scalars and one Dirac fermion has
$$
A=\frac{s^2\beta^3}{48\pi},\qquad B=\frac{m^2s\beta}{12\pi},\qquad J=\frac{s\beta}{4\pi}.
$$
Thus $D(s)=12(A+B)-sJ$ vanishes at every energy, for any mass distribution of these complete sets. Two complex scalars alone contribute $+s^2 f(4m^2/s)/(60\pi)$ to D. A Dirac particle contributes its negative. Here
$$
f(u)=\sqrt{1-u}\,(1-7u+21u^2),\qquad 0\le u<1
$$
and f is zero above threshold in u. The quadratic has discriminant −35. For a finite collection, D vanishes identically only if the multiplicities match at every mass, since the lowest unmatched threshold would give a nonzero interval. This conclusion requires the stated field inventory, known probe gains and conformal improvement. Unrelated fields, nonunit charges or interactions can fake or spoil it. D is a difference of calibrated auto-spectra. Charge conjugation can make the stress-current cross spectrum zero.

For the twisted cycle one massless Dirac particle is the only contribution below the first massive pair threshold. The ratio $12(A+B)/(sJ)$ there is **9/10** against **1** for an equal-twist cycle with massless pairs. A Gaussian measurement of this ratio needs a combined error of at most .0355 for a two-sided 5% test with about 80% power under ideal coverage. No laboratory coupling to this sector is known. A free relative gain can erase a single-bin difference.

## A dispersive identity for the cycle

Use the sign + on each two-complex-scalar block and − on each Dirac block. For $x=m^2$, let $M_j=\sum\pm x^j$. The ring with $n\ge3$ has $M_0=M_1=M_2=0$. This removes power and logarithmic divergences in the difference of determinants, giving
$$
\rho_{\rm twist}=\frac1{16\pi^2}\sum\pm x^2\log(x/\mu^2),\qquad
\boxed{\int_0^\infty\frac{D(s)}s\,ds=-104\pi\,\rho_{\rm twist}.}
$$
To see the first equation, integrate $2\sum\pm\log(p_E^2+x)$ over Euclidean four-momentum with a common cutoff. Only the displayed log survives the moment cancellations. For the second, integrate every contribution to a **common** upper endpoint S and then sum. Substituting $u=4x/s$ gives $(4x)^2/(60\pi)$ times the integral of $f(u)/u^3$ from $4x/S$ to 1. The first three Taylor coefficients are $1,-15/2,195/8$. The terms proportional to $S^2$, $Sx$, and $x^2$ times any common constant or $\log S$ drop out. The remaining coefficient on $x^2\log x$ is $-16(195/8)/(60\pi)=-13/(2\pi)$. At x=0 use the continuous limit. There is no independent contact normalization in this cut integral. An independent additive vacuum term can change the gravitational source without appearing here. This is a statement about the specified free determinant and common matching, with no general reconstruction of an absolute cosmological constant.

## Finite bandwidth and numerical attack

For a positive weighted nearest-neighbor ring the trace difference $M_j=\operatorname{tr}(B_\pi^j-B_0^j)$ selects closed walks of odd net winding. Their number of off-diagonal hops has the parity of n. Positive diagonal waits are allowed, so every surviving term has sign $(-1)^{n+1}$ for j≥n and there are none at lower orders. The Taylor coefficients of $\sqrt{1-u}$ are $b_0=1$ and $b_j=b_{j-1}(2j-3)/(2j)$, negative with decreasing magnitude from j=1. Thus $c_j=b_j-7b_{j-1}+21b_{j-2}$ satisfies $-11\le c_j<0$ for j≥3. Above the largest threshold $U=4\max x$, D has sign $(-1)^n$. The missing signed integral after S>U is
$$
\frac{S^2}{60\pi}\sum_{j\ge n}\frac{c_j M_j}{j-2}\left(\frac4S\right)^j .
$$
Its absolute value is at most $22nS^2(U/S)^n/[60\pi(n-2)(1-U/S)]$ by a geometric tail. This conservative bound can be loose. The sign alone gives a one-sided constraint on the spectral reconstruction. Unknown heavier charged states invalidate a claimed bandwidth bound.

The [script](cut.py) builds the four spinor pairs explicitly using Pauli matrices. It checks the full tensor and Ward contractions under a longitudinal boost (speeds 0 and .6), 5×12 angular quadrature, four masses and three improvements, with maximum component error below $2\times10^{-11}$ times the largest predicted component. It then integrates the cut through twice the highest threshold with 64 and 128 Gauss nodes per threshold interval, using a sine-squared variable and the tail through j=90. The omitted analytic tail bound is below $10^{-16}$ in the tested units. Both resolutions agree with the signed logarithms within relative $10^{-7}$ for all eight cycles. The calculation above threshold shares analytic moment identities with the proof. Floating-point quadrature and spectral diagonalization are numerical checks. Runs use $k_i=w_i=1$ or $k_i=1+.25\sin i,\ w_i=1+.2\cos i$ for i=1 through n. No observational data enter.
