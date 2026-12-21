# Can a preferred frame coexist with protected matter speeds?

**Conditional yes for the dimension-four test. No such protection follows yet from this order.** A fixed point must damp fresh violations generated on the way down. A supersymmetry must constrain the interactions creating them. Both proposals can fail even when a single ultraviolet mismatch would have disappeared. The distinction is visible with a scalar integral.

[Local design](shieldplan.md) · [Arb calculation](shield.py) · [Enclosures](shield.log). Design SHA-256 774cfa12aee9cd356226a318948417348c4e96ba8d71e1c917942f5aaf610779. The two mechanisms and the initial references were proposed for review. The continuous source and adverse controls are independent modeling choices. All margins are conditional. The numerical enclosures concern rounding alone.

## Fix one observable before choosing protection

Use $c_e-c_\gamma$ at dimension four. Take the alternative linear and exponential prescriptions in [0372](../LAW-0372/frame.md), with $a=10^{-5}$ and illustrative upper scale $M=1.22\times10^{19}$ GeV. The signed inputs at unit shell width are $+7a/(48\pi)$ and $-5a/(48\pi)$. Call the corresponding absolute input D. These are regulator and completion dependent benchmarks. Extrapolating the shell to M defines a stress test, with no claim of perturbative gravity at M. Assume zero independent finite matching and a fixed sign over the interval. The [previous threshold screen](../LAW-0372/audit.md) gives the following requirements.

|Branch|D|Tolerance B|Maximum transfer B/D|
|---|---:|---:|---:|
|Positive, 2.3 PeV Crab electron interpretation|4.6420 × 10⁻⁷|2.5 × 10⁻²⁰|5.386 × 10⁻¹⁴|
|Negative, 1.42 PeV photon survival|3.3157 × 10⁻⁷|2.59 × 10⁻¹⁹|7.811 × 10⁻¹³|

Apply these as separate constant-speed tolerances. A real PeV prediction requires the correct electron and positron dispersion, photon propagation, energy conservation, allowed channels and rates at the observed energies. The low-energy Wilson coefficient alone cannot establish that prediction. This test also leaves the common speed relative to gravity unconstrained.

## Strong dynamics under continuous forcing

At a unitary relativistic fixed point in four dimensions a nonconserved spin-two primary of dimension $4+p$ gives linear damping with $p>0$. A conserved stress tensor instead has $p=0$. A common metric perturbation couples to total stress. Protection of **relative** speeds requires every sourced direction observable in the difference to be sufficiently irrelevant or absent. Separate conserved stresses and nearly decoupled modes are dangerous. A large anomalous dimension for one unrelated operator does not suffice.

Write $t=\log(M/Q)$, $r=\mu/M$ with exit scale μ, and $T=\log(1/r)$. Down to μ, let a single relative eigenmode obey

$$
\dot x=-p x + 2D e^{-2t}, \qquad x(0)=0.
$$

The source differentiates the quadratic shell. Below μ keep its undamped low-energy tail $Dr^2$, neglect additional running and use identity matching. This extrapolation to zero virtual momentum defines the integrated coefficient in the toy model. A finite external momentum calculation would require infrared matching. Integrating with a positive kernel gives

$$
F=\frac{x(T)}{D}+r^2
=r^2+\int_0^T2e^{-2t}e^{-p(T-t)}dt
=r^2+\frac{2(r^p-r^2)}{2-p},
\qquad F(2)=r^2(1+2T).
$$

The integrand proves strict decrease in p for $0<r<1$. The transfer falls from unity to the floor $r^2$. A single initial source gives only $r^p$. Arb bisection solves $F=B/D$ using failed and passing endpoints.

|Exit μ in GeV|Minimum p, positive|Minimum p, negative|
|---:|---:|---:|
|10⁷|1.127643|1.027645|
|10¹⁰|1.529455|1.389157|
|10¹²|2.282215|1.868127|

At $10^{10}$ GeV and $p=1.5$ the positive branch changes from **0.436** times tolerance for one injection to **1.743** for continuous injection. At $10^7$ GeV and $p=1.2$ continuous injection passes both at 0.146 and 0.0100. At that low exit the expansion in external momentum itself needs scrutiny.

[Bednik, Pujolàs and Sibiryakov](https://arxiv.org/abs/1305.0011) already showed power-law recovery. Their specific four-dimensional Lifshitz examples with exponent α up to about 0.35 and quadratic response motivate an optimistic trial $p=2\alpha=0.70$. Even that trial misses by factors 98,947 and 6,822 at the lowest exit tested. This translation is illustrative. Their deformation need not be this stress eigenmode. [Holographic Lifshitz flows](https://arxiv.org/abs/2407.11552) finds faster recovery with a modified vector potential, including order-one irrelevance exponents. A vector exponent cannot simply be assigned to all species and their matching coefficients. These examples leave open the possibility of a sufficiently fast common flow.

**Can ordinary QCD do it?** [0372's gauge calculation](../LAW-0372/rg.md) gives the exact leading-order difference equation in its active intervals,

$$
\frac{d(d_e-d_\mu)}{dt}=-\frac{4\alpha}{3\pi}(d_e-d_\mu).
$$

No strong coupling enters this mode directly. With electromagnetism off, changing QCD alone leaves an independent lepton speed untouched. From 80 to 2 GeV the tested lepton mode retains 0.988 of its amplitude and even the down–strange difference retains about 0.696. Asymptotic freedom gives logarithmic running in the weak ultraviolet regime. Confinement needs new hadron matrix elements and cannot by itself align colorless spectators. Neither the short interval nor this argument constitutes a full Standard Model extrapolation. A common strongly coupled phase engaging leptons and gauge fields before exit would be extra physics. See also [Anber and Donoghue](https://arxiv.org/abs/1102.0789).

## Supersymmetry with soft breaking

[Groot Nibbelink and Pospelov](https://arxiv.org/abs/hep-ph/0404271) obtain dimension five as the lowest Lorentz-violating operator dimension in their supersymmetric Standard Model setting with conventional supercharges and gauge invariance. In [supersymmetric QED](https://arxiv.org/abs/hep-ph/0505029) CPT removes the dimension-five terms in the studied basis. With suitable soft breaking, dimension-six violations can feed dimension four with a soft mass squared over the high scale squared and logarithms. Without CPT, induced lower-dimension operators require separate tests. [Supersymmetric aether](https://arxiv.org/abs/1109.4495) supplies precedent for a preferred vector compatible with residual supersymmetry. [Lifshitz-sector mediated SUSY breaking](https://doi.org/10.1007/JHEP01(2014)048) examines the extra hierarchy needed when gravity breaks matter supersymmetry.

[Marakulin and Sibiryakov, Eq. 6.6](https://arxiv.org/pdf/1610.07805) construct a linearized supergravity realization with a superluminal gravity multiplet. Their GW170817 translation gives $C<1.4\times10^{-15}$ in their conventions. Their parameter C has no established identification with a here. This example is a direct warning that a successful matter symmetry can coexist with a severely constrained gravitational speed.

Assume paired shell integrands cancel up to $\min(1,\mu^2/Q^2)$ for soft scale μ. For example a simple propagator difference gives residual $\mu^2/(Q^2+\mu^2)$ bounded by this envelope. Vertex and contact terms must separately respect the symmetry. Integrating the envelope against $2Q\,dQ/M^2$ gives $r^2+2r^2T$, algebraically identical to the $p=2$ transfer above. The following values treat the envelope as saturated.

|Soft scale in GeV|Positive / tolerance|Negative / tolerance|
|---:|---:|---:|
|10³|9.37 × 10⁻¹⁸|6.46 × 10⁻¹⁹|
|2.8 × 10⁵|6.24 × 10⁻¹³|4.30 × 10⁻¹⁴|
|10¹⁰|0.000534|0.0000369|
|10¹²|4.20|0.289|

The two lowest scales sit below the PeV probes. They test a low-energy coefficient only. [LAW 0273](../LAW-0273/README.md) used supersymmetry to match a quartic and studied a heavy gauge spectrum. Its 280 TeV benchmark for a wino or gluino in the fixed model motivates the second row. It supplies neither a universal soft scale nor the cancellation of preferred gravitational loops. Its vacuum sensitivity problem remains. Likewise a discrete axis symmetry such as [0184](../LAW-0184/README.md) supplies no demonstrated fermionic charge algebra for these interactions.

## Three ways to defeat a passing score

1. **Unpaired gravity.** If a fraction η of shell weight escapes the cancellation with the same sign, replace F by $(1-\eta)F+\eta$. Even $\eta=10^{-10}$ fails both tests at every listed soft scale. Derive the Ward identities of the complete preferred-frame interaction including contact terms, regulator and thresholds. A surviving independent dimension-four coefficient in the exact symmetry limit would defeat this mechanism.
2. **Dark matter.** A disconnected massive stable spectator has an independent stress in the decoupled limit. Its relative speed need never converge. At zero portal this is invisible here. If matching instead transfers a fraction η of an undamped same-sign mismatch D into the visible mode through a convex mixture, the same failure follows. η denotes a matching weight, with no assumed relation to a microscopic coupling or cosmic abundance. A dark multiplet or a shared interacting fixed point would need its own matching calculation. Stability, cold production and relic density remain inputs.
3. **Higher derivatives.** Define an adverse extra *threshold-equivalent* signed displacement of magnitude $b(E/\mu)^2$ in the same direction. Absorb all kinematic factors into $b\ge0$ for each process. Then
$$
B\ \ge\ DF+b(E/\mu)^2\ \ge\ Dr^2+b(E/(Mr))^2\ \ge\ 2\sqrt{Db}\,E/M .
$$
Hence $b\le B^2M^2/(4DE^2)$ is necessary. The two ceilings are $9.47\times10^{-9}$ and $3.73\times10^{-6}$. Even optimizing the exit cannot rescue unit b in this toy residual. A specific dispersion law may have a different sign, threshold configuration or scale. In particular the logarithm in [0372](../LAW-0372/loop.md) does not prescribe unit b. This control challenges proposals which suppress the constant speed while leaving higher derivatives free.

**Decision test.** Compute the sourced relative spectrum and exit matching, or demonstrate full supersymmetric pairing with sufficiently soft breaking. Then predict both threshold displacements and independent clock and hadron responses with the same coefficients. The transfer and residual bounds above reject specified branches when those assumptions apply. They do not exclude the entire symmetry classes. Durations and lengths here both rely on background kinematics and input scales. A fundamental metric with identical record statistics remains allowed.
