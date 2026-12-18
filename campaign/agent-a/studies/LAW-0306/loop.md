# A Bell test with one closed electric loop

[Forecast](forecast.md) · [Transport](transport.py) · [Shells](transport.log) · [Spin probabilities](lab.py) · [Counts](lab.log) · [Arbitrary-state bounds](boundary.log)

## Physical assumptions and causal cut

Supply a Bell pair $(|00\rangle+|11\rangle)/\sqrt2$ of internal states. Charges are fixed independently of the bit. Bob's moving charge is −1. A stationary +1 compensates it at the base vertex. The compensator can be the fixed charge of the other carrier during preparation if the pair separates **after** routing. For remote Alice already in place use a local compensated background and include her balancing charge elsewhere. Her spin does not enter Bob's gate. A second remote link carrying electric flux cannot silently be erased. Assume a tensor factor for these neutral internal variables on the fixed-charge subspace.

On an oriented contractible cycle of L edges put compact U(1) electric variables with integer eigenvalues $E_j$. Units are chosen so the field costs $\epsilon\sum E_j^2/L$. This is an electric truncation of the dynamics with an unbounded integer basis. The conjugate link operator raises one flux quantum. See [lattice gauge background](https://pmc.ncbi.nlm.nih.gov/articles/PMC4263216/). Begin with uniform flux n and carried work B in units $\epsilon/L$. Hold $M=n^2+B/L$ fixed and integer. At the cut, the allowed states are $|n,M-n^2\rangle$ with $-K\le n\le K=\lfloor\sqrt M\rfloor$.

Carrier hop $j\to j+1$ raises $E_j$ and debits $2E_j+1$ from B. The divergence $E_j-E_{j-1}$ changes by +1 at departure and −1 at arrival. This is local gauge-covariant transport, with the matter displacement compensating the two ends. Each allowed forward transition and its inverse can be a swap between labelled arrival and departure modes. Negative debits charge the register. During a lap the field energy interpolates linearly between two integer squares. Convexity along q laps makes $|n+q|\le K$ necessary and sufficient for success. The first unaffordable step sends the carrier back along the inverses with a reflected tag. In particular a blocked trial transfers zero net energy.

Bit 0 bypasses the loop. Bit 1 performs q laps. Both end at the same position. Successful outputs use the clean port, failures use an orthogonal port and keep the original flux. This gives an isometry on the input subspace, extendible to a unitary separately in each energy block. A reversible controller needs a direction, stage labels and padded paths to a common interrogation gate. Clean paths must leave **no** time, phase, motion or switch record distinguishing the alternatives at that gate. Uncompute travel labels by the reversible schedule or include their overlap as additional decoherence. The count of hops in the simulation is an audit trace. A retained copy inside the apparatus could destroy the effect. We specify the scattering map and an energy-conserving sequence of moves. An autonomous Hamiltonian for switches, phase reference, storage, preparation, recoil and transport is open. M excludes those costs and the carriers' constant rest energies.

**Exact integer checks.** For M=0…100, q in {1,2,3,5,2K+1}, L in {3,4,7,16}, all 26,880 distinct cases obey the constraint at 1,035,458 intermediate hops including reversals. There are 9,656 reflections on that grid. The count is unweighted. Wraparound would violate the prescribed winding. A second independently charged output drawing the same entire nonzero budget is impossible. Extra neutral modes or arbitrary copies of classical labels are still available. This construction does not derive the number of emitted Bell pairs.

## The observable

Let $T_q|n\rangle=|n+q\rangle$ inside the interval and zero otherwise. For a shell state ρ the clean overlap is $\Gamma_q=\mathrm{tr}(T_q\rho)=\sum_n \rho_{n,n+q}$. After discarding the apparatus, the 00,11 block has equal populations 1/2 and off-diagonal pair $\Gamma_q/2,\bar\Gamma_q/2$ up to spin phase convention. Logarithmic negativity is $\ln(1+|\Gamma_q|)$. The correlation singular values are $1,V,V$ for $V=|\Gamma_q|$. Bob's sum and difference axes are orthogonal. Optimizing Alice's projections and then their two lengths gives twice the square root of the sum of the two largest squared singular values. In the aligned basis take Alice Z,X and Bob $(Z\pm VX)/\sqrt{1+V^2}$.

Choose settings freely after routing on spacelike separated outputs. Trace-preserving later local actions preserve remote marginals. With independent efficiencies η and +1 on every missing report, the single-click terms vanish and the unconditional optimum for traceless projective spin measurements is

$$S=2\eta^2\sqrt{1+V^2}+2(1-\eta)^2,\qquad S>2\iff \eta^2 V^2>4(1-\eta).$$

Both no-click reports contribute. Constant outputs can always score 2 if allowed. A setting-dependent loss or access to the path tags changes the problem. The channel and every joint outcome probability are checked independently against the scalar formula. The local spin operators commute across labs. A control applied to the environment after routing cancels by partial trace.

## Visibility at fixed cost

A flux-dependent diagonal rephasing makes the expected shift real. For $A=(T_q+T_q^\dagger)/2$, residue classes give open chains of maximum length $\ell=\lfloor2K/q\rfloor+1$. Their sine vectors have entries proportional to $\sin(j\pi/(\ell+1))$, starting at j=1. The recurrence has zero boundary values and eigenvalue $v=\cos(\pi/(\ell+1))$. Weighting $2|x_i x_j|$ by the ratios of adjacent positive sine entries gives the upper bound for all pure states and hence mixed states. Shorter chains give smaller radii. This is the familiar [nilpotent numerical radius bound](https://umj.imath.kiev.ua/index.php/umj/article/view/3536) in this representation. Lean proves the weighted inequality conditional on the incident sums. The sine recurrence is written mathematics. Arb and a separate eigensolver check the grid.

For q=1 and a hidden distribution of shells with only the mean excitation fixed, the sharp upper envelope of visibility joins $(K^2,v_K)$ linearly. The continuous interpolation $\cos[\pi/(2(\sqrt x+1))]$ is increasing concave by two differentiations in $\sqrt x$ and composition with the concave square root. Thus successive chord slopes decrease. Coherences across total energies disappear in the energy-preserving trace. Aligned mixtures of adjacent optimizers attain the chords. No shell-dependent measurement settings. The violation thresholds are M=9 and M=1 at .85 and .90 respectively, or **mean** M strictly above 7.91197623 and .99380799.

## Energy and two windings

Write $e=(\rho_{K,K}+\rho_{-K,-K})/2$ for K≥1. Calibrate forward and reverse separately on identical preparations. Include all attempted windings, even blocked ones. The forward field gain in ε units is $1+2\langle n\rangle-(2K+1)\rho_{K,K}$. Reversing flips the odd term. Their mean is
$$h=1-(2K+1)e,\qquad 4\langle A^2\rangle=2\Re\Gamma_2+2-2e$$
where A now uses q=1 and the second phase is referenced to twice the first. For the maximizing sine wave $(K+1)e=1-v^2$. Hence **$h=\Re\Gamma_2$** exactly. This equality was found in the primary table and then [tested as an exploratory prediction](transfer.md). The unconditioned transfer of the original equally weighted spin branches is h/2. Measure work on separate copies or infer the mean from blocked fractions. Measuring initial n on a Bell trial itself destroys coherence.

If $V\ge v-\delta$, the top eigenvector population is at least $1-\delta/g$ for gap $g=v-\cos(\pi/(K+1))$. In the aligned frame every delayed winding differs by at most $2\sqrt{\delta/g}$ by trace distance. The endpoint projector gives $|\Delta e|\le\sqrt{\delta/g}/2$. Since $V^2\le\langle A^2\rangle\le v^2$, the identity can miss by at most $4v\delta+(K+1)\sqrt{\delta/g}$. For K=3 and δ=.0001 these bounds are .04296 and .08629 rounded upward. The top-two mixture of amplitudes in the test reaches .01812 error in the delayed second winding.

### A sharp witness without assuming the optimizer

[Registered after exploration](boundary.md) · [Rational certificates](boundary.py)

At K=3 choose a positive vector symmetric about zero with entries from center outward
$$x=(1,r,2r^2-1,4r^3-3r),\qquad r>\sqrt3/2.$$
Set $l=x_2/(2x_3)-r$. Then $Ax=(rI+lP)x$ with P the projector onto both ends. The same weighted inequality gives
$$ V\le r+l\,\mathrm{tr}(P\rho)= r+2l(1-h)/7.$$
Equality holds on the normalized vector itself. This supports the entire accessible curve. As r increases, both $x_3/x_1$ and $x_3/x_2$ increase, and h falls continuously from 1 to −2.5. At η=.85 the required $V^2$ exceeds 240/289. Rational bisection produces two trial states just inside the viable region and two planes excluding the outside. Z3 checks incompatibility with violation on each outer half-line. Mixing the two interior states at aligned phase fills the interior. The bracket widths are below $10^{-12}$. The endpoints rounded are

$$0.471392932023 < h < 0.923908233615.$$

Equivalently the mean blocked fraction per attempted orientation must lie between about **1.0870% and 7.5515%**. In addition $\Re\Gamma_2\ge 2V^2-1+e>0.67176$ under the same violation. No heat measurement alone certifies nonlocality. Dephasing leaves all populations, h and e unchanged. The log contains the exact inner and outer rationals for decisions near equality.

## Trials and rivals

| Fixed sine input at M=9 | Visibility | Optimized separately | Reflection | Gain per attempt | S at .85, original axes | Generated S |
|---|---:|---:|---:|---:|---:|---:|
| q=1 | .923880 | .923880 | .036612 | .743718 | 2.012299 | 2.01120 |
| q=2 | .743718 | .809017 | .161612 | 1.914214 | 1.835638 | 1.84618 |
| q=3 | .517982 | .707107 | .375000 | 2.185660 | 1.614287 | 1.61354 |
| q=1 dephased | 0 | — | .036612 | .743718 | 1.106366 | 1.10742 |

All 48 three-by-three tables (ordered +,−,missing on each side) cover 4.8 million synthetic preparations. All 12 comparisons meet the five-standard-error check. The .85 primary sample has theoretical SE .005456. A nominal five-SE separation from 2 requires 491,942 independent trials per setting under those probabilities. This is planning, with no calibration, drift or trials penalty. The .90 case predicts 2.22555 and needs about 1,353 per setting.

A linear rotor $|n|$ with the same first gap and matched accessible interval reproduces the zero-delay coherences. It costs M=3 at its minimum instead of 9. Its h=.213388 and $\Gamma_1(\pi/4)=.653281$ separate it from the quadratic predictions .743718 and 0. A common absolute energy measurement also distinguishes the two specified preparations.

An independent adversarial reviewer pointed out that at M=0 measuring a coherent reflected flag in the ± basis and applying the appropriate local Z restores the Bell pair deterministically. The echo inverse works too. This is a decisive scope limit on any claim of an absolute Bell energy cost. No such readout or inverse is used inside the bound.

