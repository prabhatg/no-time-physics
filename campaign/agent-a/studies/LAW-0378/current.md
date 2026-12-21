# Can the same energy exchange heat matter and build a positive vacuum?

[Agent B #798](https://github.com/prabhatg/no-time-physics/pull/798) · [Predictions](extension.md) · [Integration](heat.py) · [Enclosures](heat.log) · [Proofs](Work.lean) · [Feasibility tests](gates.log)

**A purely heating current has the wrong sign.** This sign is already explicit in [Josset, Perez and Sudarsky, Eqs. 9–12](https://arxiv.org/pdf/1604.04183). We reproduce their scale, apply later laboratory constraints, and test whether the same current can remain integrable when matter is clumped. A vacuum integration constant, a net loss of matter energy, or additional gravitating stress changes the question.

## What a local scalar can record

Use signature $(-,+,+,+)$, $c=1$, four dimensions, $\kappa=8\pi G$, and matter current $J_b=\nabla^a T_{ab}$. Assume the trace-free field equation
$$R_{ab}-Rg_{ab}/4=\kappa(T_{ab}-Tg_{ab}/4).$$
The contracted Bianchi identity gives $\partial_b(R+\kappa T)/4=\kappa J_b$. Put $\Lambda=(R+\kappa T)/4$. Then $\nabla^a(T_{ab}-\Lambda g_{ab}/\kappa)=0$ and $\Lambda(x)=\Lambda_*+\kappa\int_*^x J$ when the current is exact. A local differential identity does not fix a boundary value. On a non-simply-connected domain closedness alone does not guarantee zero periods.

On an order, place integrated scalar changes w on edges. For all vertices reachable from one reference, equal sums on all directed paths to each endpoint are equivalent to $w_{ij}=f_j-f_i$. For necessity choose one path sum as f at each vertex and extend it by any outgoing edge. For sufficiency telescope. [Lean](Work.lean) proves both directions for arbitrary reachable graphs, the telescoping integral and free offset. This handles shared endpoint readings across overlapping pasts. Integrating a four-volume density over a past cone is a **different** operation. The continuum geometric equations are hypotheses.

### A stronger local obstruction

For homogeneous matter heating $Q=\dot\rho+3H(\rho+p)>0$, $J_0=-Q$, so $\dot\rho_\Lambda=-Q$. For a motionless material with no momentum source set $J=-Q(\mathbf x,t)dt$. A spacetime rectangle with two sites has period proportional to the time integral of their heating difference. An exact current of this form requires spatially uniform Q. In a rest frame with $Q=P\rho_{\rm mass}$ this fails for a sample beside vacuum, even if P is constant per kg. Over one day and density contrast 1000 kg/m³ the frozen CSL choice gives a mismatch of $2.61\times10^{-9}$ J/m³. This is the missing source integral, not a measured pressure. With spatial components allowed the exactness condition becomes $\partial_t J_i=-\partial_i Q$. The integrated spatial edge must change by the difference of the time-edge integrals. [Lean](Work.lean) proves the finite rectangle relation.

More generally for a pure comoving injection $J_b=Q u_b$, the spatial and mixed projections of $dJ=0$ require zero vorticity where Q is nonzero and $D_iQ=-Q\,a_i$ with fluid acceleration a. A rigid static gravitational field can permit a lapse-dependent Q. These conditions expose the cost of using the same white heat term in a laboratory and an FLRW calculation. A compensating spatial stress, an explicit bath, or coarse-graining to a strictly homogeneous current can evade the local obstruction. They change what a lab limit tests. [Inhomogeneous vacuum energy](https://arxiv.org/abs/1203.6776) treats the momentum part of the transfer. The [finite stress example](conserve.md) evolves the homogeneous geometry with feedback and verifies the pressure and reservoir cost of signed transfers.

## Three source rules

Use nonrelativistic matter with ordinary kinetic energy and position-dependent potentials. A Hermitian white-noise generator contributes $-\frac12\sum_\alpha[L_\alpha,[L_\alpha,\cdot]]$ in the Heisenberg equation, with strengths absorbed in L. Commuting charges have zero drift. For a position function the kinetic contribution is $\hbar^2\sum |\nabla_i L_\alpha|^2/(2m_i)$. This is total energy injection. Coherent center-of-mass acceleration, internal excitation and X-rays are different fractions of it. Spin, relativistic corrections and momentum-dependent interactions require a new calculation.

|Source|Specific power P in W/kg|Frozen choice|P at that choice|
|---|---|---|---:|
|Mass-proportional continuous spontaneous localization (CSL)|$3\hbar^2\lambda/(4m_0^2 r_C^2)$|λ=10⁻¹⁶ s⁻¹, $r_C=10^{-7}$ m|3.025 × 10⁻¹⁷|
|Diósi–Penrose (DP) with Gaussian cutoff|$G\hbar/(4\sqrt\pi R^3)$|R=10⁻¹⁰ m|9.928 × 10⁻¹⁶|
|Independent isotropic kicks per nucleon|$3\hbar^2\nu/(4m_0^2 r_C^2)$|ν=10⁻¹⁶ s⁻¹, same width|3.025 × 10⁻¹⁷|

For CSL the one-body off-diagonal damping is $\lambda(m/m_0)^2[1-\exp(-|\Delta x|^2/4r_C^2)]$. Taking its Laplacian at zero gives the table. For DP integrate the Gaussian-smeared Newton kernel as in [the radiation calculation](ge.md). For the kick construction choose a phase gradient with per-axis momentum variance $\hbar^2/(2r_C^2)$, no directional bias and Poisson arrival rate ν. Averaging opposite impulses cancels the cross term in kinetic energy, leaving the positive square. Choosing an rms mark of one radian as in LAW-0377 **does not determine** its spatial derivative, arrival rate on a particle, form factor or correlation between particles. The momentum mapping and length are independent assumptions. A random unitary kick need not reduce an individual wave function.

The mechanical and cosmological comparison uses one atomic mass unit as reference, the radiation reconstruction uses the proton mass. Changing the convention at fixed parameter changes the specific power by about 1.5%. Compare $\lambda/m_0^2$ across conventions. Using the quoted proton-based λ ceiling directly with 1 u in the sky calculation deliberately gives a slightly weaker upper envelope. The kick recasts also have this reference-mass uncertainty. The [solver](gates.py) uses widened reference windows and rounds laboratory bounds outward for vetoes.

A neutral mass density commutes with total electric and baryon charge in these effective models. This does not prove local gauge covariance of an arbitrary relativistic collapse theory. The tritter's rephasing invariant is another test of phase conventions, not a derivation of Maxwell dynamics. A Lorentz-invariant Markovian collapse theory with only conventional local degrees of freedom faces a [vacuum stability obstruction](https://arxiv.org/abs/1709.03219). The calculations here use a rest frame and regulated spatial kernels. No UV completion has been shown.

## Laboratory constraints

|Experiment or assumption|CSL λ at 100 nm|DP width R|Independent rate ν|
|---|---:|---:|---:|
|[XENONnT](https://arxiv.org/pdf/2506.05507), white radiation, 95% CL|<3.7 × 10⁻¹⁷ s⁻¹|>4.5 × 10⁻¹⁰ m|No direct conversion|
|[Majorana Ge](ge.md), 95% CL central limits|<4.94 × 10⁻¹⁵ s⁻¹|>8.67 × 10⁻¹¹ m after conversion|<1.63 or 3.86 × 10⁻¹³ s⁻¹ under two template recasts|
|[Pathfinder](mechanics.md), all assigned noise at 1.84 fm s⁻²/√Hz|≤3.72 × 10⁻⁹ s⁻¹|≥4.9 × 10⁻¹⁴ m under packing assumptions|≤.00488 s⁻¹|
|[Cantilever](mechanics.md), 2.5 mK allowance|≤8.63 × 10⁻⁸ s⁻¹|100 pm passes, no reliable subnuclear bound|≤105.2 s⁻¹|

These are distinct tests with different spectra and geometry. No combination of confidence levels is implied. The two white collapse benchmarks fail xenon. The kick benchmark passes the stated recasts. If the law applies only to free particles in space there is no corresponding bulk bound. A finite pulse width can suppress X-rays at fixed low-frequency diffusion. A bare heating rate is not enough to predict radiation. See [Ge channels](ge.md), [mechanical geometry](mechanics.md) and [clock and bead results](thermal.md). The sign-reversed active-feedback bead control remains separated, but it cannot distinguish the three tiny heating effects.

## Cosmic integration

Take $\xi=P/c^2$ in s⁻¹. For rest densities scaling as $x^3$, $x=1+z$, first evaluate on a supplied flat background $E_0^2=.30 x^3+.00009 x^4+.69991$. The contribution in present critical units over the period from onset $z_i$ to today is
$$
\Delta\Omega_\Lambda=-\sum_j\frac{\Omega_{j0}\xi_j}{H_0}
\int_1^{1+z_i}\frac{x^2\,dx}{E_0(x)} .
$$
Use $H_0=70$ km/s/Mpc. Baryons .05 and dark matter .25 are separate options. Universality of specific heating for a nonrelativistic dark particle is an extra hypothesis. For a fixed kick **per particle** the power per mass instead scales as $m^{-2}$. Different thresholds use different upper limits. Monotone end sums at 8192 subdivisions enclose the integral and a 4096-cell check overlaps. The integrand tends to $1/\sqrt{\Omega_r}$. The onset dominates the estimate. The inputs ignore changes of relativistic degrees of freedom, thermal history and hadronic formation. The $7\times10^{11}$ extension reproduces a literature benchmark and is explicitly an extrapolation of the cold law.

|Onset|CSL or kick, baryons|DP, baryons|CSL or kick, all cold|DP, all cold|
|---|---:|---:|---:|---:|
|1100|−3.02 × 10⁻¹³|−9.91 × 10⁻¹²|−1.81 × 10⁻¹²|−5.95 × 10⁻¹¹|
|10⁹|−7.82 × 10⁻⁷|−2.57 × 10⁻⁵|−4.69 × 10⁻⁶|−1.54 × 10⁻⁴|
|7 × 10¹¹|−.000547|−.01796|−.003284|−.10778|

These are frozen predictions, including experimentally disfavored choices. The adopted positive level corresponds to $1.2023\times10^{-52}$ m⁻². As a separate observational scale, [Planck VI](https://arxiv.org/abs/1807.06209) gives $H_0=67.4\pm.5$, $\Omega_m=.315\pm.007$ in flat ΛCDM. Neglecting present radiation, the corresponding $3H_0^2(1-\Omega_m)/c^2$ is about $1.091\times10^{-52}$ m⁻², with marginal input corners spanning 1.064–1.119 in those units. The corner bracket is not a joint confidence region.

At the early literature onset the baryon value $\xi=4.3\times10^{-31}$ s⁻¹ gives **−.9991** times the reference level, reproducing the sign and approximate magnitude of Josset et al. The modern white xenon ceilings give absolute shifts below .00122 even including dark matter with the same specific power, or under .18% of the reference. In contrast a kick rate near $1.28\times10^{-13}$ s⁻¹ for baryons can reach the magnitude under the Ge recasts and that early onset. It still points the wrong way. For onset 10⁹ even the liberal $4\times10^{-13}$ rate with all matter changes the fraction by less than .019. These comparisons rely on a common mapping from matter heating to gravity. A fully conserved laboratory bath may contribute no net gravitational current.

## What the low-redshift data can reject

For a controlled extension retain today's vacuum and radiation values, deposit the heat in radiation and keep the rest density conserved separately. This is one possible homogeneous completion. Put $K=\sum\Omega_j\xi_j/H_0$. Integrating backward gives vacuum correction $+K\int_1^x t^2/E(t)\,dt$ and radiation correction $-Kx^4\int_1^x t^{-2}/E(t)\,dt$, with source intervals truncated at their thresholds. Their sum is nonpositive. Assuming $E\ge E_0/2$ on the preceding interval and using $E_0\ge\sqrt{\Omega_m}x^{3/2}$ bounds the fractional squared-expansion reduction by
$$\epsilon=2K/[(5/2)\sqrt{\Omega_m}\Omega_r].$$
Since $E_0^2\ge\Omega_r x^4$, this bound also controls fractional depletion of the reference radiation term. At the broad ν ceiling it is below $2.90\times10^{-9}$, closing the premise by continuity and keeping radiation positive. The reference integral then needs at most the factor $1/\sqrt{1-\epsilon}$ in this completion. No extrapolation of its perturbation behavior is implied.

With the offset supplied, a common ruler 29.5 passes all six [DESI radial boxes](bao.dat) for this envelope. The maximum shift is below $3.3\times10^{-8}$ in $D_H/r_d$. A constant Λ passes too. Starting instead from zero vacuum fails the positive-level test before fitting distances. The [rare residual test](bridge.md) uses the parent's separate .30/.70 profile and has no built-in stress conservation. Its high probability cannot repair the sign. Recent [diffusion cosmology](https://arxiv.org/abs/2607.09750), [interacting vacuum](https://arxiv.org/abs/2603.21675) and [DESI comparisons](https://arxiv.org/abs/2609.10574) fit broader effective histories. Their parameters are not measured CSL rates. No independent detection of time-varying vacuum energy is claimed.
