# A negative probability test with cubic interactions

## Which optical theorem?

Use invariant amplitudes with $2\Im {\cal M}_{ii}=\sum_f\int d\Phi_f |{\cal M}_{if}|^2$ in a positive Hilbert space. A cut with one negative-residue line flips sign in the signed spectral expansion. A cut with two negative lines has positive sign. Neither a positive total in a particular channel nor the positivity of a selected finite detector state proves a positive particle theory. The calculation assumes ordinary Feynman continuation and the same spectrum for sources and cut states. A retarded Green function by itself does not specify a vacuum or a scattering prescription.

We give two comparisons. First we keep the universal local cubic and identify finite terms and its infrared obstruction. Then we compute a complete finite one-loop forward absorptive part for the [specified projection](protocol.md) of the same spectral field. The projection changes the interaction, with external filters and no contact in the projected propagator. All numbers use $L_0=1$, massless external pole residue one, coupling g = 1 in those units and $S=(p_1+p_2)^2=36$ unless stated otherwise. Use timelike-positive scattering invariants and the Euclidean argument $z=-S-i0$.

## Universal interaction $-g\phi^3/3!$

For a continuum field the one-particle channel already opens at order $g^2$. At nonforward, nonbackward angles both crossed terms are real. Thus $\Im{\cal M}^{(2)}=\pi g^2\rho(S)$. At S = 15 this is **−.212549** for five and formally −.149105 on the original BD real cut. The minimal repair has zero there. Avoid interpreting this as a one-loop effect.

At order $g^4$ the massless elastic intermediate pair gives a divergent forward contribution. Near a forward intermediate direction the tree exchange contains $g^2/(-t)$ with $-t=S(1-\cos\theta)/2$. Its squared integral diverges as the inverse angular cutoff. The crossed endpoint has the same problem. A finite, regulator-independent inclusive number would also need the continuum one-state interference at this order, a specification of infrared-safe external states and a renormalization prescription. The bare forward elastic cut is already divergent for the positive model. Assigning the ordinary BD pole pair a stable S matrix would additionally contradict [the pole test](mixtures.md). We give no fictitious finite total for these cases.

**A finite term in the unfiltered one-loop discontinuity.** Resolve the final pair into mass-squared intervals A = [1,1.01], B = [15,15.01]. Let $a\in A$, $b\in B$, $D=S-a-b$, $W=\sqrt{D^2-4ab}$, $\beta=W/S$, $x_\pm=(D\pm Wc)/2$ with $c=\cos\theta$. Both crossed arguments are positive. Including the common contact convention of G, the contribution to Im is

$$\frac{g^4}{32\pi}\int_A da\int_B db\,\rho(a)\rho(b)\beta
\int_{-1}^{1}\left|G(-S-i0)+G(x_+)+G(x_-)\right|^2dc.$$

This includes s, t, u and all their interference on the two-body cut. The bands are distinguishable. With $d\Phi_2=\beta\,dc/(16\pi)$ the extra factor one half converts 2 Im to Im. A positive-state resolution cannot have a negative term of this form. Replacing the signed product by its absolute value reverses the negative contribution, a discrepancy twice its magnitude at the same tree amplitude.

|Rule|AB contribution to Im, universal cubic, units of 10⁻⁸|
|---|---:|
|BD real cut only|[−2.736,−2.607]|
|Five|[−8.731,−8.359]|
|Five, equal endpoints|[−10.734,−10.254]|
|Five, narrow uniform|[−10.965,−9.805]|
|Five, narrow log|[−10.934,−9.777]|
|Five, wide log|[−27.228,−10.878]|
|Minimal repair|0, B has no weight|

[Code](universal.py) · [Bounds for both rules](universal.log). The integrator evaluates 128 angular cells on [0,1] and uses reflection. It encloses spacelike exchange by monotonicity on each scale cell and the 260-term log expansion on positive arguments, all within [.001,512]. It rationalizes the smaller argument as $[4ab+W^2(1-c)(1+c)]/(4x_+)$. Timelike and external-weight averages use direct Arb enclosures. For narrow distributions use u in [1,1.1], for wide log use [1,4]. The positive repair vanishes on B because the parent jump is negative throughout and there are no hidden atoms. The matched rival changes the equation density only below six. For a possible shifted gap pole the same gap bound applies, so its AB term also vanishes.

For the two-sided log laws a signed test is still possible without a contact choice. At S in a negative open interval the one-state coefficient is negative. On AB the symmetric five mixture has two negative legs and the asymmetric five mixture has one. The s-wave contact can be removed by projecting the exchange on the second Legendre polynomial. The remaining $G(x_+)+G(x_-)$ is strictly increasing on $0<c<1$ by convexity, so it has strictly positive covariance with that increasing polynomial of zero mean. Hence a truly mixed-sign pair contributes strictly negatively even in this partial wave.

## A complete finite one-loop amplitude

Work in the local continuum representation with a massless component $\phi_0$ and spectral projections $\phi_A,\phi_B$ of this field. Their contractions use the signed measure in each band. Switch on $-g\phi_0 C^2/2$, $C=.01\phi_A+\phi_B$. The form factors are imposed controls. They remove the universal elastic infrared obstruction. Define

$$d\nu(a)=\rho(a)[10^{-4}1_A(a)+1_B(a)]\,da,\qquad
D_C(x)=\int\frac{d\nu(a)}{x+a}.$$

Each cubic vertex has exactly one massless leg. A tree starting with two massless particles can only make two C components through t and u exchange. There is no one-state s process, no elastic tree, no mixed zero and C pair, and BB is closed. The absorptive contribution comes from the box cuts, with no tree interference from an elastic counterterm at this order. At S = 36 the complete forward result through order $g^4$ is

$$\Im{\cal M}^{(4)}_{00\to00}=
\frac{g^4}{64\pi}\int_{\rm open}d\nu(a)d\nu(b)\,\beta
\int_{-1}^1 [D_C(x_+)+D_C(x_-)]^2\,dc.$$

The pair sum is ordered with symmetry factor 1/2. Thus AA occurs once and AB twice. Each external spectral weight occurs once. [Arb integrator](cuts.py) · [All channels and signs](cuts.log). Enclose each band density, then enclose both resolvents over the two bands and 256 angular cells. The code also averages at fixed common u on 64 narrow scale intervals with 64 angles. These bounds are deliberately wider than point quadratures.

|Model|Total Im, outward-rounded enclosure|Positive probability reading|
|---|---:|---|
|Original BD, projected real sector|[−1.215,−1.140] × 10⁻²¹|Fails. The full original also grows.|
|Five|[−3.768,−3.482] × 10⁻²¹|Fails even inclusively in this interaction|
|Five, equal endpoints|[−7.495,−6.862] × 10⁻²¹|Fails|
|Five, narrow uniform|[−7.302,−6.609] × 10⁻²¹|Fails|
|Five, narrow log|[−7.236,−6.539] × 10⁻²¹|Fails|
|Five, wide log|[−1.986,−.602] × 10⁻²¹|Fails|
|Five, symmetric log tails|[5.35,11.51] × 10⁻³¹|Two negative legs hide the one-state problem|
|Five, asymmetric log tails|[−2.913,−2.268] × 10⁻²⁵|Fails|
|Minimal repair|[3.63,4.91] × 10⁻³¹|Passes here, AA only|

The tiny magnitudes depend on the coupling and the narrow bands. The sign is the important test. For the unscaled five, the AA term is below $5.89\times10^{-25}$ while AB is below $-3.48\times10^{-21}$. This tests the standard positive-metric optical theorem. The signed algebra can obey a different identity with indefinite norm. A positive spectral theory satisfies these cuts in ordinary perturbation theory with Hermitian vertices. This calculation supplies neither nonperturbative stability of a cubic potential nor a proof for arbitrary interactions or time orderings.

**Mix before or after interaction.** Rows above use one generalized field with propagator $E[G_u]$ on each internal line. Drawing one resolution for an entire order gives $E[\Im{\cal M}_u]$ instead. Under shared narrow uniform u the five result is in [−7.885,−6.657] × 10⁻²¹ and under shared narrow log u it is in [−7.815,−6.588] × 10⁻²¹. The negativity holds for every u in that band. For wider global laws the single-order AB sign need not persist, and an average cannot restore a positive one-state resolution for five. No factorization of multi-chain averages was assumed.

**Laboratory analogue.** A programmable passive oscillator network coupled to two filtered sidebands could compare dissipated power to the sum of independently measured positive conversion powers. A negative component would first indicate drive work, gain, phase errors, subtraction or an omitted channel. A passive device cannot literally realize negative probabilities. The calculation gives a consistency test of proposed mode weights and a reason to measure the pump, losses and both quadratures. It supplies no direct microscopic detector sensitivity.
