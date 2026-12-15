# A physical neutral projector, a winding filter and a clock

**Global charge neutrality does not remove the backward thermal signal.** In the free face model with two mobile flavors, a physically projected ensemble retains a difference-frequency contribution that the uniform valence twist removes. A detector can separate creation from scattering if it has the requisite mode access. But its energy-conserving implementation supplies no ticking phase without a reference.

[Protocol](protocol.md) · [main windows](cohort.md) · [finite-coupling extension](sea.md) · [free scores](free.log) · [orbit scores](orbit.log). This is an independent measurement and statistical mechanics audit. It uses the main center symbol, m=.1, h=.25, two unit-charge complex flavors. Its first calculation retains all free thermal oscillators. It then examines actual link snapshots. The free detector has no claim to be a controllable detector of interacting asymptotic charges.

## Why the thermal projection leaves a second frequency

For the free inverse put $B_k=\prod_{i=1}^3(2+\cos k_i)/3$. In coarse transfer units
$$
E_k=\operatorname{acosh}\left[1+\frac{.01+1.5(1-B_k)}{.5B_k}\right].
$$
For total momentum P select a partition k, P−k. Use a flavor exchange carrying a particle of flavor one and an antiparticle of flavor two. Both are mobile. Its creation, annihilation and scattering terms all translate with P when removing an oscillator of momentum −k counts as an insertion of momentum k. The distinct flavors remove a disconnected contraction. Write $a=E_k$, $b=E_{P-k}$, $z=e^{iu}$ and $r_x=e^{-Nx}$ for temporal period N. The two lines have opposite twists. Up to a positive constant residue the first is
$$
L_a(t,z)=\frac{e^{-at}}{1-r_a z}+\frac{e^{-a(N-t)}z^{-1}}{1-r_a/z}.
$$
This sums the winding images with weights $z^n$ for $0≤t≤N$. The second line is $L_b(t,z^{-1})$.

The unrestricted free Gibbs state evaluates the product at z=1. A common **valence** twist averages the product with uniform Haar measure. The canonical total-charge-zero ensemble inserts $\int du\,e^{iu Q}/(2π)$ in the trace including the other modes. Thus its normalized weight is proportional to
$$
Z(z)=\prod_k |1-e^{-NE_k} z|^{-4}.
$$
The exponent counts two flavors, particles and antiparticles. The vacuum energy is removed. This enforces total neutrality on the trivial background, without imposing the local gauge dynamics of the finite-coupling theory.

For any of those normalized symmetric averages write
$$
A=\left\langle\frac{1}{(1-r_a z)(1-r_b/z)}\right\rangle,\qquad
D=\left\langle\frac{z}{(1-r_a z)(1-r_b z)}\right\rangle .
$$
Then the selected correlator is
$$
C_t=A(e^{-(a+b)t}+e^{-(a+b)(N-t)})
 + D(e^{-at-b(N-t)}+e^{-bt-a(N-t)}).
$$
Unrestricted gives D=A. Uniform valence gives $A=1/(1-r_a r_b)$ and D=0. The canonical average gives D>0 at finite temperature. The power series of Z has positive Fourier coefficients at every integer. A spectator can cancel a winding imbalance of the two lines. Equivalently a thermal antiparticle elsewhere can balance a charge already present in the measured modes. Projecting the whole ensemble to Q=0 and projecting the two selected lines to equal winding are distinct operations.

At the midpoint the one-step effective cosh is
$$
\cosh E_{eff}=\frac{A\cosh(a+b)+D\cosh(a-b)}{A+D}.
$$
The second term lowers the estimated energy even in this exactly unbound model. The unrestricted ratio D/A stays one as N grows at the midpoint. The neutral ratio falls as spectator excitations become scarce. [Free enumeration](free.py) checks 128 and 256 temporal phases and minimizes over all periodic spatial partitions. The reference labeled uniform is the exact sum-frequency **midpoint** value. At earlier windows it still includes the backward pair.

## What the speed measurement would say

Define $v=\sqrt{E(P)^2-E(0)^2}/|P|$. The L=8 midpoint results at N=16 are

|P in Fourier units|Neutral D/A|Unrestricted v|Neutral v|Uniform v|Neutral energy|Sum energy|
|---|---:|---:|---:|---:|---:|---:|
|100|.08178|1.00634|1.15716|1.18129|.98670|1.01007|
|110|.08178|1.00711|1.12285|1.14152|1.30500|1.32931|
|200|.08185|.74368|.96824|1.00003|1.56868|1.62081|
|220|.08185|.77012|.97327|1.00102|2.19592|2.25928|

Neutral rest energy is .38417 versus the exact .39934. The 100 and 110 minima have one leg at rest. An unrestricted apparent speed near one can be an accidental cancellation. Equal sharing at L=8 gives the even minima. On L=4 the prescribed equal split and the minimum are separate rows. At 200 the neutral midpoint speed changes from .93342 at N=12 to .99866 at N=32 at fixed L=8. The corresponding unrestricted number stays .74368.

For the main N=16 test substitute $\log(C_t/C_{t+1})$ at both P and zero. Compare to the exact low-branch photon $E_γ(p)=4\operatorname{asinh}\sqrt{\sum_i\sin^2(p_i/4)}$. With P=2p, L=8, the neutral 200 speed is 1.00268 then 1.00480 and the 220 speed is 1.00236 then 1.00346 at t=2,3. Ratios to $E_γ(p)/|p|$ are 1.01548, 1.01763 and 1.02136, 1.02249. At photon momentum 2p they are still larger. **Zero of the twelve neutral ratios to the constituent-momentum photon** across L=4,6,8, two windows and two rays lie inside 1±.01. This failure already occurs with supplied common leading units. Finite-momentum curvature, thermal contamination and quantized sharing cannot be equated with a continuum speed mismatch.

## Signed data processing versus physical selection

On the two-frequency model the signed operation
$$
C_{t+1}+C_{t-1}-2\cosh(a-b)C_t
$$
kills the difference term exactly. It multiplies the sum term by $2[\cosh(a+b)-\cosh(a-b)]$. It uses a known difference, and need not be a nonnegative response on an enlarged spectrum. A lower transition at $|ω|<|a-b|$ contributes negatively. When a=b that counterexample is absent, but the weight still grows unboundedly with energy. Neither case is automatically an acceptance probability. Uniform phase averaging also does not inherently imply a negative result. In the free example it admits a pure sum-frequency description. Its value alone supplies no physical instrument that acts on the canonical ensemble.

Here is a bounded instrument in that free model. Work with occupations of four distinct oscillators, particle and antiparticle for each leg, at opposite momenta. For leg one choose particle creation (+) or antiparticle destruction (−). For leg two choose antiparticle creation (+) or particle destruction (−). Each product conserves total charge. Project all four occupations to 0 through M=8 on input and output. Give each product a separate orthogonal flag and divide each ladder product by 2M. On a number state the two factors have squared magnitudes at most M each. The four success effects sum to at most one, diagonally. Reject with the positive square root of the remaining effect. This includes every aborted attempt and extends to a unitary with a blank register.

The same signs give the two pair transitions at energies ±(a+b). Opposite signs are actual scattering detections at ±(a−b), recorded separately. The flags provide a physical way to sort the transitions, requiring exact oscillator identification. They change the operator, its normalization and the high-occupation response. They do not implement a universal winding deletion. The [calculation](free.py) contracts the truncated factors exactly by replacing each measured geometric oscillator sum with $ (1-x)\sum_{n=0}^M x^n f(n)$ in the projected average. Here x is the twisted Boltzmann weight and f is n, $(n+1)\mathbf 1_{n<M}$ or one. Opposite channels obey thermal detailed balance. The overall strength is a chosen apparatus setting.

## Timing, erasure and work

Use a balanced external path register. The arms apply the same instrument at two times separated by τ. Write a degenerate neutral which-arm bit on the charged detector's first arm and deliver it with the flags to a common receiver. Keep the flags identical across paths for the same transition. A complementary read of the bit and balanced path interference give port and bit signs e,j. The successful pair probabilities summed over these signs are S. With a field-only delay the unattenuated pair amplitude is $C(τ)=\sum_{i=++,--}p_i e^{-iτΔ_i}$, with $Δ_i=±(a+b)$ and transition probabilities $p_i$. At τ=8 its real part divided by pair probability is exactly $\cos[8(a+b)]$. This is a calibrated frequency response with phase aliases.

There is an important **closed clock control**. Attach a common supply initially at energy a+b with capacity 2(a+b) and the required intermediate levels. Shift the supply by $-Δ_i$ for each accepted transition including scattering. The reject carries zero shift. The isometry can be extended on each total-energy shell. After a delay with both field and battery evolving, the relative phase of each success is
$$
e^{-iτ[(E_f-E_i)+(J_f-J_i)]}=1.
$$
Equivalently an energy-conserving instrument commutes with total free evolution when all flags are degenerate. The phase oscillation requires an extra differential reference, for example a programmed cancellation of the battery phase on one arm. It is not a reading of an autonomous closed thermal clock. An extra uncontrolled arm copy blocks even the erasure. Access to exact momentum oscillators is a spatially extended operation. The local receiver alone cannot provide it.

As in [LAW-0188](../../LAW-0188/records/README.md), use normalized packet amplitudes proportional to $e^{-m/4}$ for nonnegative integer bins m, waits 4,12 and survivals $s_i=e^{-t_i/16}$. Set $P=p_{++}+p_{--}$, $S=P(s_1+s_2)/2$ and $Y=\sqrt{s_1s_2}e^{-2} C(8)$. With analyzer angle θ the Born probabilities are $[S+ej\,\mathrm{Re}(e^{iθ}Y)]/4$. Forgetting j removes interference, sorting by ej recovers incident modulation $|Y|$ and conditional visibility $|Y|/S$. These predictions assume the probability rule and external timing.

For L=8, N=16, the equal-sharing 200 detector gives pair probability .00390625, scattering probability $1.49×10^{-9}$, accepted detections .00244369 per launch and conditional visibility .13121. The incident modulation is only .00032064. The field-only real pair return at delay 8 is .92103 at 200, .71419 at 220 and −.99859 at rest. All closed returns before attenuation are one. The strength depends on M and would vanish at this normalization as M increases without bound.

Use the accounting of [LAW-0187](../../LAW-0187/records/README.md). The register distribution is rejection, scattering, pair packet loss and the four detected outcomes. The flag register distinguishing opposite signs can require additional storage. At θ=0 this coarse record costs .03151 nats per launch at 200. It is small because almost every attempt fails. Mean field work is $\sum_i p_i Δ_i$, including scattering and all later packet losses, .006331 at 200 and .008825 at 220 in coarse energy units. Rejection is diagonal and costs zero field work. The battery experiences the opposite change. Routing, actual oscillator control, packet sources and resetting the flags remain added resources. Ideal degenerate memory reset without side information requires heat at least bath temperature times the stored entropy, in units $k_B=1$.

The full projected thermal partition function is $Z_0=\int Z(e^{iu})du/(2π)$. Its excitation energy is $-\partial_N\log Z_0$ and entropy $\log Z_0+N E$. L=8 gives

|N|Neutral probability in unrestricted bath|Neutral energy|Neutral entropy|Unrestricted entropy|Binary selection entropy|
|---:|---:|---:|---:|---:|---:|
|12|.70471|.013584|.19653|1.35872|.60682|
|16|.85155|.002689|.04975|.71421|.42002|
|18|.89720|.001208|.02477|.51799|.33119|
|32|.99331|.00000450|.000155|.04971|.04016|

If the neutral input is prepared by measuring and retaining Q=0 in the unrestricted free bath, the binary entropy is incurred per attempt and P per neutral preparation must also be multiplied by that preparation success for the per-attempt detector rate. A Hilbert space constrained from the outset has no such postselection flag. No thermodynamic entropy was assigned to a signed correlator difference.

## Finite-coupling challenge

[Orbit calculation](orbit.py) reproduces the first two L=4 snapshots of each start. The N=12 β=2 baseline uses the earlier sampler. The N=16 β=2,4 samples use the current streams including harmonic moves. These twelve frames are an algebraic diagnostic. The free oscillator instrument cannot be inferred to exist in this gauge theory.

On each link field reconstruct the exact single-flavor face quadratic form H after integrating centers. Its twist adds $D=(e^{iu}-1)J+(e^{-iu}-1)J^{\dagger}$ between the last and first coarse slices. J is the directed seam block. With B the two boundary slices and $F=(H^{-1})_{BB}$, the determinant ratio is $\det(I+DF)$ and the inverse follows by the finite-rank inverse identity. Test against direct rephasing of all final fine temporal links and full reinversion on each first snapshot. Also test the trivial-link Fourier symbol. These checks include the physical half-links.

At each of 16 phases compute the real, spatially projected local exchange correlator
$$
C_P(t;u)=L^{-3}\sum_{xy}\cos[P·(x-y)]\, |H(u)^{-1}_{xt,y0}|^2.
$$
The two propagators are mobile. This local source sums relative momenta, unlike the mode-resolved free test or the main dressed-leg analysis. The three rays 000,200,220 are separately recorded at lags 2,3,4,N/2. A common temporal link shift leaves the pure Wilson measure invariant. For an equilibrated two-flavor ensemble, the correct conditional average along this orbit uses weights $w(u)=\det(I+DF)^{-2}$ normalized separately on each orbit. It preserves the ensemble expectation. An equal valence average generally does not, since it drops the covariance with w. The twist weights are positive on these orbits.

For N=16 the largest discrepancy between the uniform and conditional values relative to the conditional zero-momentum value at the same lag was $1.65×10^{-8}$ at β=2 and $5.01×10^{-7}$ at β=4. The baseline maximum was $2.86×10^{-6}$. The eight-to-sixteen phase difference on this scale was below $2×10^{-15}$ across the samples. These small differences have no demonstrated statistical significance and the finite quadrature is not certified. They do not make the two functionals identical.

For example the N=16 β=4 conditional **squared** speed estimates at 200,220 from lags 2→3 are .99870,1.04524 on the flat start and .94277,.94298 on the random start. Lags 3→4 on the flat start give 1.00331,1.13447. No squaring of a negative velocity estimate is used. The entries are differences of squared log slopes divided by momentum squared. Signals on a single field need not obey thermal positivity. The code records unresolved windows when signs or monotonicity fail. Four frames per parameter set cannot test equilibration, isolate a level, establish binding or pass a one-percent speed criterion.

## Emergence and verification

**Time.** A period N, a transfer unit, the mode decomposition and a programmed differential wait enter from outside. A thermal state does not supply its own start event. The stationary closed comparison and the oscillating referenced comparison use the same thresholds.

**Distance.** P uses the periodic grid length and assigned lattice step. Spatial summation and mode addressing require that calibration. No independent rod is obtained. Both sectors admit a fundamental metric producing these records.

Run `bash records/replay.sh` from LAW-0189 with Lean 4.19 on PATH, g++, NumPy, SciPy and z3-solver. [Lean](Detector.lean) checks the spectator, shell, weighting, charge and record identities. [Z3](guards.py) checks scalar inequalities, a negative filtered rival and clock alternatives. They do not certify the bath integrals, numerical samples or a physical realization of the detector. The replay regenerates only the short sampler prefixes used here, with paired starts and one BLAS thread.
