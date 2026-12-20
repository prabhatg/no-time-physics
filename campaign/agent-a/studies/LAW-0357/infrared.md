# Can the correct outgoing momenta give the wrong finite signal?

[Independent forecast](irplan.md) · [Hard-ray evaluator](infrared.py) · [Checks](infrared.log)

**Finding.** A positive-energy, causal cascade preserves the entire incoming and outgoing hard rays of a delayed direct decay. Its early electric impulse can reverse relative to its final value while its early gravitational strain keeps the final sign. The asymptotic relation survives. This physical challenge used the pair-decay premise and the previous [compact source test](../LAW-0356/physical.md). The hard-ray evaluator was written independently of the main study.

## Convention and limiting claim

Use Heaviside–Lorentz units with c=1. Take large radius R at fixed retarded time u before extending the record. Let the decay axis be d, the line of sight n, μ=n·d, and s=√(1−μ²). Orient the first sky vector along the projected positive-charge momentum and take plus strain positive for extension along that axis with $h_+=(h_{11}-h_{22})/2$. The projected vector-potential change is the **negative** of the integrated transverse radiative electric field. A positive test charge feels the opposite impulse. The strain here is twice the fractional length change of an ideal freely floating short arm aligned with the plus axis. Use these reduced readings

$$
 A=-(4πR/e)\int E_1^{\rm rad} du,\qquad H=(R/2G)\Delta h_+.
$$

For a freely moving line with signed momentum p along d, energy E and charge qe, the retarded Green function evaluated on the line gives a factor $1/(1-μp/E)$. At each vertex an outgoing line contributes $(sq p,s^2 p^2)/(E-μp)$ to $(A,H)$ and an incoming line subtracts the same expression. This uses the transverse Maxwell potential sourced by current and the retarded linear metric $4G T_{ij}^{TT}/R$ integrated on the outgoing null plane. For background on the observables see [Bieri and Garfinkle](https://arxiv.org/abs/2401.00234) and [Favata](https://arxiv.org/abs/1003.3486). The formula is classical at leading order with the hard trajectories prescribed.

For the final pair with charges +e and −e, signed momenta ±p and possibly unequal energies, the resting parent contributes zero and
$$
 A=sp\left[(E_+-μp)^{-1}+(E_-+μp)^{-1}\right],\qquad H=sp A.
$$
Both vanish on axis for massive particles. Their ratio is then undefined. An endpoint dependence of this type presupposes that all other relevant asymptotic source contributions are absent or removed.

## A compact change in the hard histories

Normalize energies to one final-particle energy and time to the fusion time. At t=0 the parent (2,0) emits two slow packets with energy 1/2 each at velocities ±1/4. A remnant (1,0) stays put until t=2/3, then emits two fast packets of energy 1/2 at ±3/4. At t=1, packets on each side meet locally at ±1/4. Each pair fuses into a particle of energy one moving at ±1/2. Every energy is positive, each segment timelike, and four-momentum is conserved at every interaction. Direct decay at t=1/2 yields the *same rays*, including their intercepts. On the right choose slow and fast charges $(k,1-k)e$ with k=1,0,−1 respectively. The left has opposite charges. The inverse-sign case requires a doubly charged intermediate. The neutral rest remnant is allowed by this competing matter content. The hard energy and charge records and zero hard momentum before and after the process cannot distinguish the alternatives. No external actuator is used.

The model tests source kinematics. Additional intermediate masses, timing, reaction channels, direction correlations and a coherent decay geometry are supplied. Exact fusion into a single selected mass is a tuned kinematic case. The existence of this network does not establish its branching probability under the proposed action. Imposing a known two-body-only vertex with no cascade rules it out. Even the k=0 and k=1 examples, which need no extra charge magnitudes, have different finite waveforms.

Along μ=.6 all give A=.879120879 and H=.351648352. The right and left fusions arrive at u=.85 and 1.15. Convolve both news signals (derivatives of the reduced readings) with the same causal, unit-area rectangular response of width .1. The readings at u=.25 for k=−1 are **−.465473** and **+.116368** as fractions of their final values. For k=0 the first vanishes and the second is unchanged. For k=1 both are positive with different fractions. At 1.30 both are complete. This finite-duration result concerns the compact hard model. A test that accepts only a time bin selected from one of the two signals is vulnerable to bias.

## Why a frequency bound exists in this comparison

For a news channel with vertex jumps $w_i$ divided by its final reading, define $L(ω)=\sum_i w_i\exp[iω(u_i-1/2)]$ where $u_i=t_i-μx_i$. This is the convolved transform relative to the direct pulse wherever the common transfer is nonzero. The code checks against direct quadrature. All packets obey the endpoint normalization $\sum w_i=1$. In addition to the first centered moment vanishing for both channels, the second vanishes for gravity. These identities are tested exactly using rationals.

The hierarchy also follows from compact support of the difference between histories. A conserved compact current has vanishing spacetime integral by testing against each coordinate. A conserved symmetric compact stress also has vanishing first spacetime moments. In fact the test $x^a x^b$ makes $\int x^a T^{bc}$ antisymmetric in a,b, whereas symmetry in b,c then forces it to vanish. These cancellations apply to the full compact difference including all internal lines. Taking a time derivative to make news adds one power of frequency. This yields the extra suppression relative to a mere cancellation of endpoint jumps.

The exponential Taylor remainder gives $|L_A-1|\le c_2 |ω|^2$ and $|L_H-1|\le c_3 |ω|^3$ where $c_j=\sum_i |w_i| |u_i-1/2|^j/j!$ for the respective channel. Consequently
$$
 |L_H/L_A-1|\le\frac{c_2|ω|^2+c_3|ω|^3}{1-c_2|ω|^2}.
$$
For μ=.6 the three cascades have $c_2<.284673$, $c_3<.008301$. Thus $|ω|\le .185$ suffices for error below 1%. At ω=1 the k=−1 example already gives 15.63% error. Durations here are known background inputs. An arbitrarily prolonged cascade removes any universal nonzero frequency guarantee based solely on the outgoing pair.

## Physical scope

Pointlike impulses are distributions and cannot be used to assign a finite total radiation energy by squaring the fields. The filter is a detector response. For a classical extended hard source a common smooth spacetime convolution with a compact positive kernel preserves the two conservation laws, causal segment velocities, nonnegative energy, and the common transfer cancellation. It prescribes a correlated finite source, without deriving microscopic binding. For actual charged scattering, Coulomb acceleration, field energy, radiation reaction and energy radiated to infinity must be kept at their respective orders. Noncompact tails invalidate the compact Taylor bound, and null energy flux can change the gravitational memory itself. See [Sahoo and Sen](https://arxiv.org/abs/2105.08739) for four-dimensional long-time corrections. The box time, orientation, velocity inference, R, e and G remain supplied. The limit is compatible with a fundamental metric. No absolute metrology or detector sensitivity follows.
