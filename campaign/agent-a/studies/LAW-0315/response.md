# A current can survive equal-history normalization

This comparison uses real Abelian faces, not the color scattering ansatz. Here later events index rows. Put $K=C/2$ for strict incidence and $J=K-K^\top$. Assume a centered Gaussian field with $[\phi_i,\phi_j]=-iJ_{ij}$ and symmetrized covariance V, so $V-iJ/2\succeq0$. Fix a common input state and ordered kicks $U(x)$ with factors $\exp(-ix_i\phi_i)$, latest left, $x=gE/\rho$. Incomparable factors commute. The central commutator makes the Baker–Campbell–Hausdorff expansion terminate. With $d=x-y,s=(x+y)/2$ cyclically move the backward branch first to obtain
$$
\mathrm{Tr}(U(x)\rho_0 U(y)^\dagger)
=\exp(i d^\top K s-d^\top Vd/2).
$$
The phase contribution for each ordered pair is the Lean identity phase. Normalization on $d=0$ is exact, while the difference derivative gives $iKs$. This explains why the current survives and why this object cannot simply reweight a diagonal ensemble. A centered classical Gaussian seed ξ with that covariance yields the identical functional by averaging $\exp(i d^\top(Ks-\xi))$. The specified records cannot identify quantum origins.

### Conservation and boundary

Take real equal-area face fields $E=DA$ with oriented curl D, gradient B and $DB=0$. The link current proportional to $D^\top K E$ is conserved since $B^\top D^\top=0$. The input gauge variation drops out too. The quadratic Maxwell phase $\sum(E_i^2/2-h_i E_i)/\rho$ gives stationarity
$$
D^\top(E-h+g^2 K E/\rho)=0.
$$
For a boundary allowing independent face variations the solution is $E=Lh$, $L=(I+g^2K/\rho)^{-1}$. Two triangles with shared edge pass both Ward checks. The shared edge has diagonal response −1/2 in the example, so face causality alone does not give independent time labels to links. A closed two-face curl with opposite rows forces $E=(v,-v)$ for $h=(u,-u)$. For $K_{21}=1/2$, $b=g^2/(2\rho)$ the actual solution is $(2-b)v=2u$, singular at b=2. A boundary or harmonic prescription matters. The cell incidence D and its alignment with events are extra inputs.

### Exact oscillator feedback

For independent real face integrals, complete the square on each time branch with the usual oscillatory Gaussian regulator. Normalizing the field-independent Fresnel constant yields an ordered product of unitary gates
$$
\exp[-i(h_i+g\phi_i)^2/(2\rho)].
$$
This is also a direct finite definition. In Heisenberg order the pre-gate field at i shifts by $-gK_{ij}E_j/\rho$ from each earlier j, with $E_j=h_j+g\phi_j^{\rm pre}$. Higher commutators with that generator vanish. Recursion gives the exact operator $E=L(h+g\phi)$. Thus the neutral screening mass in the [314 comparison](../LAW-0314/rigidity.md) is g when taking the Poisson mean in 1+1. With forced endpoints the same chain counting gives $J_0(g\tau)$ for the normalized kernel. This conditional identification requires the prescribed massless commutator and Maxwell normalization. No fermion anomaly was derived.

**Gain fixes a noise floor.** Put $K_m=LK$. Direct multiplication gives $K_m-K_m^\top=LJL^\top$ and $L=I-g^2K_m/\rho$. Consequently
$$
N=g^2LVL^\top,\quad [E_i,E_j]=i\rho(L-L^\top)_{ij},\qquad
N_{uu}N_{vv}-N_{uv}^2\ge \rho^2[u^\top(L-L^\top)v]^2/4
$$
for real detector rows u,v with $N_{uv}=u^\top Nv$. Use positivity of the two-observable Gram form. These are intrinsic variances of separately readable quadratures. A common sharp joint measurement is not assumed. Lean proves the ring congruence, elimination and real positivity implication for positive leading variance. At zero variance the mixed terms vanish by positivity on all lines.

A state rival on a pair uses $L_{21}=-b$. Initial $V=I/4$ gives $N/g^2$ with rows $(1,-b)/4$ and $(-b,1+b^2)/4$. Initial $L^{-1}L^{-\top}/4$ gives $N/g^2=I/4$. Both pure Gaussian states saturate the same bound and agree on gain and early variance. A single held-out sum quadrature separates them except b=0,2.

### A microscopic rival with the same incoming calibration

Assign each site independent canonical vacuum quadratures of variance 1/2 and let $\phi=(Q+CP)/\sqrt2$. This realizes $V=(I+CC^\top)/4$ without future input. Replace it by one negative-Y Pauli eigenstate per site and
$$
\phi_i=(X_i+\sum_{j\prec i}Z_j)/2 .
$$
The spin has the same incoming second moments including mean commutators but a noncentral commutator. A prescribed drive gives $-K\sin x$ in place of $-Kx$. With feedback, the square gate rotates spin i around X by $f_i=h_i+\sum_{j\prec i}z_j/2$ at $g=\rho=1$. Later gates preserve its Z populations. Thus $P(z_i\mid z_{\rm past})=(1-z_i\sin f_i)/2$ and the mean pre-gate field is the conditional average of $f_i$. This statement concerns diagonal records. The unitary still has phases.

On three ordered sites the first-to-last gain is $-(1-\sin(1/2))/2=-0.26028723$ rather than −0.25. With k incomparable roots, one middle event and one last event, the middle-to-last gain is $-\cos(1/2)^k/2$ from averaging the independent root Z signs at zero drive. The Gaussian result is −1/2. At k=8 the spin gives −0.175903. This is a discriminator available after matching the entire free two-point calibration.

[history.py](history.py) compares full matrix exponentials to conditional probabilities and free Weyl products to the compact formula on all 50 naturally labeled transitive orders through size four, with alternative extensions, Gram positivity, latest-common cancellation and shared links. [spectral.py](spectral.py) checks order covariance and a second evaluator of the mean of the uniform drive. Given n points the latter is $\sum_{k=0}^{n-1}(-1/2n)^k(n-1)_{\underline k}/((k+1)!)^2$ by counting chains. The test truncates after 25 terms if necessary, with next absolute term below $10^{-55}$ and decreasing. At density 128 the independent unit-area endpoint means at boosts 1,4,16 are 0.56069 ± 0.00146, 0.55779 ± 0.00151 and 0.55744 ± 0.00155 against 0.55913 (512 hosts each). These are synthetic response tests.
