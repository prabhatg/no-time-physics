# A common metric gives a transfer equation

[Protocol](plan.md) · [Lean algebra](Mix.lean) · [Numerical tests](law.py) · [Results](law.log) · [Finite window](window.md) · [Force bound](force.md)

## Physical hypothesis

Fix a flat background, c=ℏ=1 and external mass unit μ. In a physical transverse traceless polarization let q be Euclidean momentum squared in μ². The retarded continuation at spatial k has operator D=∂ₜ²+k². Normalize the massless metric pole to unity. Let bᵢ be independent positive massive modes, squared masses sᵢ, B=Σ√wᵢ bᵢ, O=qB. Use h for the metric sensed by the null meter. A single projected quadratic action with conserved probe insertions is

    S = ½ q(h−gB)² + ½ Σ(q+sᵢ)bᵢ² − J h − f O.

In position space q denotes the local kinetic operator after integration by parts. For a tensor realization at linear order use the quadratic Einstein kinetic form on h−gB and free Fierz–Pauli actions for bᵢ, and couple f to the linearized Einstein tensor of B in the normalization O=qB on this polarization. Its divergence vanishes by the linear Bianchi identity. For example twice the linearized tensor is the symmetrized derivative of the divergence minus □B and the double derivative of the trace, minus η times the double divergence less □trace. Commuting derivatives gives zero. This provides a conserved local tensor insertion even away from the free equations. See [linear spin-two conventions](https://arxiv.org/abs/1105.3735) and [current improvements](https://arxiv.org/abs/2205.01459).

**Limit of the construction.** This O is an improvement, with vanishing integrated translation charge under decaying boundaries. The propagating modes also have an energy tensor quadratic in their fields. A physical source for a nonlinear metric would have to include those stresses, matter and the apparatus. No derivation identifies a meter of one improvement with that complete source. The model is a local, positive linear realization of the desired amplitude relation. It is not a nonlinear completion. External J and f are prescribed, with a separately charged preparation cost in the [recoil](recoil/README.md) and [packet](width/README.md) tests.

Varying h and b gives q(h−gB)=J and (q+sᵢ)bᵢ=√wᵢ(qf+gJ). With C(q)=Σwᵢ/(sᵢ+q), source-only contacts 1+c₁q in the record, and contact-subtracted mixed response, the three responses are

    X = 1+c₁q+q² C,       M = g q C,        Dg = 1/q+g² C.

The contact convention is essential. There is no independent massless contribution in M. The free h−gB linear combination fixes the massless response. This is an invertible change of fields, so positivity at every q>0 follows for finite positive towers. At a fixed cutoff C is the **dressed** matter response divided by the known derivative factors. The kinetic completion also changes the matter block at fixed h. Taking a continuum limit for separated responses is meaningful when C converges. An infinite number of new free particles in each bounded band fails the [thermal test](../LAW-0228/joint.md).

## What a single metric forces, including degeneracy

More generally suppose the actual metric equation at linear order is qh=gT+J and the operator read by f is precisely T, with no independent force, higher-derivative kinetic term or direct feedthrough at separated points. For every nonzero mass shell, every matrix element obeys −s hₙ=g Tₙ. At a degenerate pole let r, m, d be the sums of squared T amplitudes, mixed amplitudes and squared h amplitudes. For real amplitudes

    sm=−gr,   s²d=g²r,    m²=rd.

The phase convention fixes the sign. These equalities follow from the equation for each state, even with many states at the same s. [Lean](Mix.lean) checks the algebra and an integration step. A phase rotation requires the complex conjugate and modulus formulation. A missing source U changes the equation to qh=gT+U+J. Complete mixed cancellation with nonzero T now needs ⟨U,T⟩=−g‖T‖², hence ‖U‖²≥g²‖T‖². A small independent contaminant cannot do it. A sector orthogonal to T instead raises d. This is a quantitative way to price a misleading meter.

Conservation, locality, positive propagation and a common massless pole **alone** allow an explicit rival. Take two identical modes in both devices and use B=√w b₁ in O, replacing B inside the square by √w(cos θ b₁+sin θ b₂). Both tensors are conserved. The two diagonal responses, number of fields, dispersion, thermal pressure and free translation spectrum stay fixed for every θ. The mixed response becomes M cos θ. At θ=π/2 it vanishes. The field equation then couples to another improved stress. Integrated energy does not determine that choice. This construction prices both devices equally, including the spectator in the aligned device. Absolute pressure could still distinguish them from a one-particle theory. Energy emitted by independent single drives is unchanged in the massive channels. The interference term in energy under simultaneous drives is a further mixed measurement.

## Two readings of the parent calibration

Use [the parent](../LAW-0228/transfer.md) w₀=8.6179417323, s₀=13.2910390806844 and W=s₀w₀=114.54140036. Choose **g²=s₀** to match its massive gravitational residue at this one pole. This choice is fitted, independent of Newton normalization.

**Bare matter.** Delete g²qB²/2 while keeping the measured free matter block unchanged. The determinant at one pole is q[(1−g²w)q+s]. The matching value has g²w=114.54, producing a positive Euclidean zero at q=.1170589674. The large-q stability threshold is |g|=.340642, far below the fit. With many modes the Schur complement is q[1−g²qC(q)]. For the five-mass cut the integral of w diverges logarithmically, so monotone convergence forces a zero for any fixed nonzero g absent a cutoff or new kinetic terms.

**Dressed matter.** With the square present, the gravitational residue is g²w instead of the earlier sw. Equality at all occupied s would require g²=s everywhere. At s=2,4,8,16,32 the new-to-old ratios are 6.646, 3.323, 1.661, .831 and .415 respectively. The best constant over the two extreme points still needs relative tolerance ≥30/34=88.24%. These are threshold coefficients, since the density at the threshold itself vanishes. The branch powers 5/2 and 7/2 of [LAW-0228](../LAW-0228/review.md) survive multiplication by analytic nonzero factors at a positive threshold. The mixed/record leading ratio is −g/s. A broad common metric thus makes a different prediction from the parent matching law. The parent conditional theorem stands.

## A direct falsifier over a finite interval

For the parent f(t)=sin⁴(πt/2) during 0≤t≤2, k=.5, the mid-pulse X signal is −102.4077738+c₁(.25−π²) in the atom model. The slope contributes nothing after switch-off. At t=3 the predicted record and mixed values are 155.6807759 and **−42.7027181** for positive g. The sign flips with the coupling orientation. A two-mode rotation can give zero. [Two nondegenerate poles](inverse/README.md) with opposite coupling directions can also give zero at the chosen time. One vanishing value is insufficient to count modes.

Use any compact W with W=W′=0 at the endpoints outside the drive. Then for the calibrated full source

    ∫ (W″+k²W) M(t) dt = g ∫ W X(t) dt.

This follows from D M=g X away from contacts by integrating twice. The massless homogeneous solution cancels on the left. No differentiation of noisy signals is necessary. The test allows any number of resonances, any nonzero continuum thresholds and no spectral fit. It still needs a calibrated k, a clock and relative gain. Overlapping drives within the window reintroduce local terms. An independently injected phase can imitate a mixed measurement.

Let x=(t−t₀)/.25, W dt=15(1−x²)² dx/16 on |x|≤1. Time and k are supplied here. The two columns are independent numerical integrals of the generated signals under the same assumed action.

| Spectrum | Center | Averaged record | Filtered mixed | Prediction at orthogonality |
|---|---:|---:|---:|---:|
| Atom | 3 | 146.4881 | 534.0500 | 0 |
| Five masses | 2.9 | 4.66539 | 17.00855 | 0 |
| Five masses | 3 | 4.46764 | 16.28761 | 0 |
| Five masses | 3.1 | 4.26112 | 15.53470 | 0 |

Use the parent density dν=s dw and the centered pulse transform F. In frequency ω=√(k²+s), the record integrand is 2s(dν/ds)F(ω) sin[ω(t−1)] and the mixed integrand multiplies by −g/s. Product quadratures use upper frequencies 80,160,320, with 28,40,56 Gauss nodes per spectral panel and 48,64,96 nodes in time. Above 320, |F|≤6π⁴/ω⁵. With B₀=8 log(2)/3 the omitted record is bounded by 150π⁴/(2B₀·320²). Windowing multiplies the integrand bound by ‖W″‖₁/ω² with ‖W″‖₁≤92.377. The averaged record tail bound is 1.75×10⁻⁵. The actual mixed value at 3 for the continuum is about −1.09293. The residuals below 10⁻⁹ in [the log](law.log) test the finite quadrature identity. They do not certify the full response to that tolerance.

**Attempt statistics.** With calibrated visibility .65 for the single-pole peak test, efficiency η=.8 independent of sign, and silence scored zero, divide the mean by η. One or two axes have simultaneous 95% radius √(2 log(40K)/n)/η per axis, K=1 or 2. Two hypotheses separate if twice this is below .65/√K. A hundred attempts per axis fail, a thousand suffice. For one known axis selective loss instead admits identical retained sign laws at efficiencies ≤1−.65/2=.675. For the windowed atom, draw x uniformly. With a mixed-only normalized detector of full scale Z/g, Z=176.8544 the atom envelope, the absolute importance weight is bounded by 241. Distinguishing the predicted filtered mean from zero against a known reference at a midpoint threshold needs at most 22,098 attempts by Hoeffding under that same independent efficiency and unit normalized gain. Joint estimation of the record, coherence loss, drift or unknown phase costs more. These are prospective denominators per independent preparation, with no data collected.
