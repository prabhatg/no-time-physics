# Transport, scattering, recoil and active stress

[Probe tests](probes.py) · [Results](probes.log) · [Finite detector data](channels.csv) · [Rival checks](gates.log)

## One body and two independent readings

Use the nonrelativistic relative Hamiltonian $p^2/(2\mu)-g/r$ with $\mu=mM/(m+M)$ and $g=Z\alpha=.02$, $Z=2$. Assume a point nucleus, fixed charges and universal Jordan coupling. The rest mass is $M_g=m+M-\mu g^2/2$, the gap $\Delta=3\mu g^2/8$ (angular frequency in natural units), and $M_x=M_g+\Delta$. Ground-state recoil gives photon absorption $P=(M_x^2-M_g^2)/(2M_g)$, excited-state emission $Q=(M_x^2-M_g^2)/(2M_x)$, each starting at rest. Thus $\Delta=2PQ/(P+Q)$ and $M_g=\Delta/(P/Q-1)$. A single photon 1s–2p line is available in this ideal ion. Widths, external trapping and relativistic corrections are omitted.

The charge reading comes from elastic scattering. With $a=1/(mg)$ and $b=1/(Mg)$ the center-of-mass exponential lengths are a and b, with rms radii $\sqrt3$ times these. Integrating the 1s density gives
$$
F(q)=Z(1+q^2b^2/4)^{-2}-(1+q^2a^2/4)^{-2}.
$$
The coefficients of $q^2/2,-3q^4/16$ are $A=a^2-Zb^2,B=a^4-Zb^4$. Infer the unique nonnegative $y=b^2$ from $B-A^2=2ZAy+Z(Z-1)y^2$ when $A>0$ and $Z>1$, then $a^2=A+Zy$. No spectroscopic masses enter that inversion.

**Prediction held out across the two readings**
$$
\Delta(M_g+4\Delta/3)ab=3/8,\quad
\Delta(a+b)=3g/8,\quad
\frac{E_{\rm bind}}{m+M}=\frac{g^2 mM}{2(m+M)^2}.
$$
The first removes both masses and g. The last two require public calibrations. At $M/m=100,1000$ the angular gap times size is .0075 and binding fractions are $1.96059\,10^{-6},1.99601\,10^{-7}$. Size over spacing is $(1+m/M)/(gm\ell)$, still free. A 1% change of α changes the gap-size product by 1%. The exact 3/8 survives all eight trials, including doubling only m. It checks Coulomb structure and cannot establish universal scaling. The dimensionless transfer passes in the supplied theory. No new fundamental number follows.

**Finite failure.** Use the first two nonconstant elastic terms determined at q and 2q. At $qa=.01$ the radius product is low by 23.6% for mass ratio 100 and has no real positive solution for 1000. At .0001 the errors remain about .0021% and .209%. The fourth-moment margin is only four ppm at mass ratio 1000. An unmodeled nuclear moment can produce a different radius with the same data. These tests have exact rational input, so noise can only add risk. No strong binding prediction.

## What moving the apparatus decides

In the [six-event array](../LAW-0350/array.md), move adiabatically, preserve charge, return to rest and assume negligible tidal distortion. For a stationary trajectory with lapse L relative to a common Killing coordinate, phase accrues as $\Delta L\,dt$. The flat conformal replica takes $L'=L/u$, $m'=um$, $M'=uM$, $a'=a/u$, $b'=b/u$. All four products, the phase along a moving path with $d\tau'=d\tau/u$ and the rest Killing energy $L'M_g'$ are unchanged. At equal initial and final lapse the minimum net Killing-energy change vanishes. Local doubling requires rest work $M_g$ in a fixed local energy unit. A changing mass term exchanges $dM'$ with its source, and a stationary worldline requires support. On a reversible static transfer $d(L'M')=M'dL'+L'dM'$ includes both terms. One may distinguish a fixed independent work unit, but it explicitly breaks universal rescaling. An internal excitation debits a battery by the excitation plus any retained or lost recoil and support energy. A closed relaxed box has no gain of total mass. An externally loaded rested box gains the delivered net energy. No finite-time trajectory, drive loss or microscopic scalar source is inferred from these endpoint statements.

**Smaller calibration test, exploratory.** For positive constant inverse gain factors, the signed flat rank condition is $7(\sum u_i)^2=25\sum u_i^2$. At spread at most two the previous proof forces exactly one doubled station. One equal-gain pair still allows it. Two disjoint equalities force pairs $(a,a,b,b)$, needing $11r^2-28r+11=0$ for $r=b/a$. The larger root is 2.060023. Thus two such checks are minimal among pairwise equality tests with the factor-two cap. The larger root passes the determinant only. A transported common reference which itself rescales supplies neither equality. More generally a known spread below two already excludes the replica. The [dynamical restriction](gravity.md) on positive-energy scalar compensation is independent of this instrument test.

## A signed gravitational test and its counterexample

Take a weak localized perturbation in a nearly flat region, using a slowly varying background and $(-+++)$. Let $\psi=\psi_0(1-r^2/L^2)_+^3\cos\omega t$,
$$
\delta T^{00}=\nabla^2\psi,\quad \delta T^{0i}=-\partial_i\dot\psi,\quad
\delta T^{ij}=\delta^{ij}\ddot\psi+c_s(\partial_i\partial_j-\delta^{ij}\nabla^2)\psi.
$$
Here $c_s$ is a stress coefficient. Divergence vanishes component by component, $\int\delta T^{00}=0$ and $I=\int r^2\delta T^{00}=6\int\psi$. Small perturbations can ride on a larger positive static density. This is prescribed conserved stress, with no derivation of its material stability. The source has no transverse traceless quadrupole. On the outgoing shell $k=\omega$, the trace T is $-2(1-c_s)\omega^2\tilde\psi$. The Lean lemma traceWave uses **minus** T. For $\Box\delta\phi=-\beta T$ the outgoing amplitude at radius R is $\beta\tilde T/(4\pi R)$. Thus for $c_s=0$ the scalar clock perturbation $\delta\log A$ is $\beta^2 I'' F(\omega L)/(12\pi R)$ at retarded time, neglecting near fields and higher orders. The GR null is zero. Transduction into a differential strain measurement would require a specified detector.

Radial averaging of sinc gives $F(x)={}_0F_1(11/2,-x^2/4)$. For $0\le x\le3$ the alternating series gives $0\le F-1+x^2/22\le x^4/1144$. Direct trace quadrature gives .99954554 at .1 and .65508000 at 3. The stipulated 1% test passes at .1. The independent reviewer supplied the divergence-free stress above. Taking $c_s=2x^2$ drops .99955 to .97955 at .1 despite low-frequency stress scaling. At $c_s=1$ the scalar radiation vanishes exactly. A density history, even with the complete energy flux, cannot fix the amplitude. Constrain the stress independently. For a static isolated object $\int T^{ij}=0$ follows by integrating $\partial_k(x^i T^{kj})$. Trapped radiation has zero bulk trace, yet its walls transmit pressure and restore the total static mass charge. An isolated ion line and this prescribed spherical stress are separate tests sharing a coupling. There is no demonstrated single driven radiating ion.

## A fourth channel and a way to check the switch

On a comoving geodesic of the de Sitter calibration patch use conformal time η, $\chi=a_J\phi_{\rm probe}$ for the free conformal charged scalar, and
$$
O_5=i a_J^{-5}\sum_{j=0}^3 c_j :(\partial_\eta^j\chi^\dagger)
 (\partial_\eta^{3-j}\chi):,\qquad c=(1,-6,6,-1).
$$
This specifies a detector coupled linearly to a neutral Hermitian bilinear in a chosen conformal frame. Use covariant derivatives if a source is present and evaluate at zero source. Normal ordering uses the conformal vacuum. Curvature counterterms and operator mixing are fixed by this prescription. On the line $W=-C/(\eta-\eta'-i0)^2$, $C=1/(4\pi^2)$. Wick's rule gives $\sum c_jc_k(j+4-k)!(4-j+k)!=-2016$. The factors of a turn the correlator into $2016 C^2(-D)^5$, with $D=H^2\operatorname{csch}^2[H(\tau-i0)/2]/4$. This tests a specified operator without postulating extra free species.

The [previous recursion](../LAW-0350/response.md) multiplies the odd spectrum successively by $\omega^2+j^2H^2$. After gain normalization the next coefficient is $(n-1)(2n-1)(nH^2/6+v_n)$ from the sum of squares and the second moment of switching power. This needs finite response integrals, in particular a finite absolute ninth moment for n=5, supplied by Gaussian gates. For common variance, $b_5=30H^2+36v$ and $5b_5=54b_3-120b_2$. For the two earlier H and widths 5 and 20 the largest coefficient error was below $5\,10^{-10}$ and the held-out gap 2 relative error below $4\,10^{-13}$. These are numerical checks on synthetic spectra.

**Exploratory remedy.** At every order $v_n=v+(n-2)d$ passes the leading test with $H'^2=H^2+6d,v'=v-2d$ when admissible. Instead use the normalized current difference $E^4+b_3 E^2+c_3$. With $h=H^2$, $c_3=4h^2+15hv_3+15v_3^2+5\kappa_4$ where $\kappa_4$ is the fourth cumulant of its own spectral power. Hence
$$
4c_3-\tfrac35 b_3^2=H^4+20\kappa_4 .
$$
A Gaussian current gate identifies $H^2$ independently of its width and the other gates. A calibrated gate monitor can instead measure $\kappa_4$. A rival with $h=1,v_3=1,\kappa_4=.15$ matches $h=2,v_3=.5,\kappa_4=0$ in both coefficients. A 50:50 mixture of centered Gaussian powers with variances $1\pm\sqrt{.05}$ realizes the former. Require independent gap ratios, stable gain and a calibrated waveform. The geodesic result can still be mimicked by an accelerated line. No observed detector data.
