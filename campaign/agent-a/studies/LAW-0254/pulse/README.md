# The long modes see the first excursion

[Plan](plan.md) · [Linear sweep](sweep.py) · [Data](sweep.log) · [Validated points and band](certify.py) · [Intervals](certify.log) · [Lean](Pulse.lean) · [Z3](check.py)

**A nearly pure time shift on entry can deliver a large linear energy perturbation on return.** The spatial gradient breaks the exact cancellation. A first-pass long-wave test challenges the use of an almost homogeneous lower turning point before a train of periodic oscillations has even begun.

## What is supplied

Use LAW-0253's late potential with z=mI t_J, y=φ/v, p=y', mI=10.7819495619 GeV and v=1180484.28888 GeV. The reference acts on this prescribed metric and physical wavenumber κ=k_phys/mI. It does not infer either from records. Let f=y³(1−y⁴)/4. The background p'=f−g p has energy e=16p²+(1−y⁴)² in plateau units. Use g=0, constant 3H/mI or 3H/mI+Γ₀ y⁶/mI. Here H=G²/(√3 M) and Γ₀=mI³/(64πv²). Keep physical κ fixed over this short interval, neglecting metric, radiation and gauge perturbations. H/mI≈4.95×10⁻¹⁴. Even the longest launch in this test has fractional expansion of order 10⁻⁸. Constant friction with fixed momentum is a local approximation. Quantum fluctuation and noise accompanying dissipation are absent.

The linear perturbation D obeys D''+gD'+(κ²−f_y+g_y p)D=0. In the small-y conservative tail, y≈−√8/τ in shifted microscopic time τ and the frequency squared is κ²−6/τ². At launch set τ=−√8/y_in and use the exact positive-frequency solution of that **tail**,

    D=(1−3i/q−3/q²)exp(−iq),     q=κτ.

Take its derivative too. Remove one constant overall phase per mode. Im(D conjugate(D'))=κ initially. At κ fixed and y_in very small this is the freely oscillating vacuum. Supply Gaussian vacuum covariance via the usual power per log physical wavenumber k³|D|²/(2π² × 2k v²). Thus the dimensionless rms per log is a κ |D|, a=mI/(2πv). There is no extrapolation to arbitrarily large k, subtraction of a vacuum stress tensor, identification of fluctuations with particles or inferred thermal entropy.

## Transfer and asymptotics

Set W=pD'−p'D. Then

    e'=−32g p²,    W'=−κ²pD−gW,    δe=32(W−gpD).

The last expression is per unit mode before multiplication by aκ. A common time shift D=p gives W=0 at zero momentum. In the damped case its remaining δe is exactly the time derivative of the background energy. For the conservative separatrix, a long wave entering the pulse behaves as κ²D→−3p/√8. Hence at a fixed section on the way back the limiting energy rms per log, divided by κ, is

    32 a (3/√8) ∫ p² dz,

with the integral up to that section. The limiting full pulse coefficient as the outgoing y approaches zero is 1.40597825×10⁻⁵. Indeed ∫p² dz=2∫₀^(2^¼) y²√(2−y⁴) dy/4=2^¼ Beta(3/4,3/2)/4. The finite .05 readout omits the small final tail.

One precise matched limit for this statement uses the given tail data at y_in=√κ on the growing branch. Write R=κ²D/p. Direct substitution gives R_in→−3/√8, p²R'_in=O(y_in⁹+κ² y_in³). The latter follows by cancellation of the terms proportional to y_in⁵, expanding the incoming exponential and keeping p=y²/√8+O(y⁶). For fixed 0<y₀<1, integrate (p²R')'=−κ²p²R to y₀. The initial Wronskian contribution to R is bounded by O(y_in⁻⁵)|p²R'_in|. The double integral multiplying the supremum of |R| is O(κ²/y_in²) because p scales as y² and dz=dy/p. Both vanish. Integrating the Wronskian and dividing by κ² now gives the stated limit on that part. Beyond y₀ evolve κ²D itself on the fixed finite interval through the upper turn by continuous dependence. No division by p at the turn is needed. This matching argument assumes the tail state at the matching section. It is not a bound on changing initial states in an inflationary spacetime or on a simultaneous infinite outgoing-time limit.

## Actual first excursion in the linear model

Use 1−y⁴=√e cos θ, 4p=√e sin θ. Evolve loss 1−e and time with θ=4 atan(exp u), using θ'=y³−g sin θ cos θ. This resolves both ends without subtracting almost equal energies. A leading incoming estimate of the Hubble loss initializes the sweep. The numerical modes start at y_in=3×10⁻⁵ or 2×10⁻⁵ for κ≤.003. Multiply those by 25 for .01,.03 and 150 for .1,.3. Halve the launch scale again to 10⁻⁵ for band integration. Section times subtract the first rising y=1 time. The smaller turn is evaluated at u=30, extremely close to θ=2π. For g=0 there is no finite lower turn.

| Friction | Late loss | Lower y | z from y=1 to lower turn |
|---|---:|---:|---:|
| Expansion only | 1.3536×10⁻¹² | .0009070 | 4088 |
| Expansion and c=1 | 3.8881×10⁻¹² | .0011808 | 3140 |

The nominal .00085 estimate used a smaller assumed loss. For c=1 and κ in [.001,.003], integrating the positive power across log κ (65 nodes) gives rms field .000257 at rising y=1. On return at y=.05, field rms .00001050 and local linear energy rms 2.8075×10⁻⁸, about 7221 times the homogeneous loss. This is an equal-time spatial fluctuation with zero spatial mean to linear order. It is not a positive net transfer. The extrapolated field rms divided by y crosses .01,.1,1 at z≈146.06,261.02,470.78 after the first minimum. The formal value at the lower turn is 222. Refining from 33 to 65 nodes changes that value by .02% and the energy estimate by .015%. Joint launch and solver refinements of the .001 and .003 points meet the 1% plan threshold.

Once perturbations are large, nonlinear stress, mode coupling and gradient transport matter. Even earlier, second-order terms can exceed the tiny background loss. A local excess does not ensure passage into the opposite well. These results flag a failure of uniform perturbative control under the supplied seed model. They do not give a nonlinear outcome. A box excluding the band (e.g. side <2π/.003 in mI⁻¹ units) cannot test this particular contribution.

Sweep rows give κ, rms per log at rising y=1 and falling y=.05, energy rms per log at the latter, two signed energy quadratures divided by the asymptotic full-pulse value and formal late field rms per log divided by y. The last column is zero as a sentinel for conservative or κ≥.01 truncated sweeps. Case headers give model, base launch, tolerance, step cap, loss and time at readout, late y, loss and time (u=8 for conservative). Band rows give count, those five section diagnostics and componentwise integrated rms of the seven columns, then ratio to loss. Columns for κ and phase components are bookkeeping without physical inference.

An adversary can rotate the initial state per k to squeeze exactly the measured energy quadrature by exp(−r), preserving canonical area with reciprocal stretching. At r=10 the band rms would fall to 1.27×10⁻¹² for that reading, at cost sinh²r≈1.21×10⁸ incoming quanta per mode and poorly controlled earlier displacements. This is a k-dependent preparation with a different state and incomparable energy cost. It shows why the vacuum hypothesis matters.

## Independent interval attack

For the ideal separatrix use θ as above and y⁴=2 sech²u, p=−sech u tanh u/2, dz/du=√2/y. The exact scalar equation becomes

    D_u=L
    L_u=[3/2−7 sech²u−√2 κ² cosh u]D + tanh(u)L/2.

Arb evaluates real and imaginary columns independently. The Taylor coefficients use (tanh u)'=1−tanh²u and cosh''=cosh. On each complex disk of radius 1/2 about an integration center the coefficient matrix has infinity norm below B=50. Indeed |tanh|≤1 there, |sech|≤1/cos(.5) and |cosh|≤cosh(|u_start|+.5). The solution along any radius is bounded by its initial norm times exp(B/2). Cauchy's estimate bounds the Taylor tail at step h by that product times (2h)^(n+1)/(1−2h). All steps include this error. At 192 and 256 bits the outgoing .05 section yields a certified energy rms per log 1.40545893865×10⁻⁸ at κ=.001 for launch .0003.

A separate exploratory continuum test uses κ₀=.03, y_in=.01. The center result is 3.12793246677×10⁻⁷. To avoid assigning finite power to one point, enclose κ/κ₀ in 1±δ, δ=10⁻⁸. Use X=(D,4(L−tanh(u)D/4)/5). The largest eigenvalue of the Hermitian part of its generator is

    tanh(u)/4 + |5/2−117 sech²u/20−4√2 κ² cosh u/5|/2.

Bound the integrated value A over all κ using 2048 interval cells. With J bounding the integrated generator difference by integrating 4√2 |κ²−κ₀²| cosh u/5, variation of constants on complementary intervals yields

    ‖ΔX_f‖ ≤ exp(A) [‖ΔX_i‖ + J ‖X_i(center)‖].

The outgoing W functional has norm ≤|p| y_f(1.5)/√2+|f| in these coordinates. Use the reverse triangle inequality and log band width ≥2δ. **The linear energy rms from this band alone exceeds 2.8×10⁻¹¹** for the stated tail launch and conservative separatrix. That exceeds the separate numerical damped loss scale, without certifying the damped trajectory or its nonlinear fate.

Run bash replay.sh or bash replay.sh --skip-lean. Ten Lean lemmas verify algebra including the Wronskian source, symplectic transformation and incoming normalization. Four UNSAT queries and two SAT controls test signs, contrast and squeezing cost. The interval claims use Arb with analytical differential bounds outside Lean. The general sweep and crossings are numerical.
