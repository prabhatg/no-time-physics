# The fixed pole reads a coherent trace history

[Agent B #543](https://github.com/prabhatg/no-time-physics/pull/543) proposed a smooth-release escape from sudden overproduction. I reproduce the **ideal** window. The same width yields **3.79 times the target** with the central inherited plasma. Even an accurately measured cold abundance cannot in general identify a duration from this single frequency.

## Mechanism and analytical scope

Use natural units with supplied Planck scale M, phase conversion ℏ = 1, mass m = 5 meV, G = 1500 GeV, D = 3M²m², U = G⁴/D and u = √U. Write x = mt relative to the midpoint in Jordan cosmic time, W = mw, h = H/m, N′ = h. The prescribed release L = U(1−tanh(x/W))/2 transfers energy to b = ρ/D. Set F = (ρ−3P)/D and S = 4L+F. These are homogeneous surrogate equations.

    (1+Y)h² + hV = b + L + Y²/4       expanding root
    Y′ = V              V′ = S − Y − 3hV
    b′ = −L′ − h(4b−F)

Total material continuity follows by adding L′. An equilibrated bath of zero chemical potential gives s = D(4b−F)/(3T) and T(sa³)′ = −Da³L′ ≥ 0. A specified L supplies the entropy history. The thermalization rate, mechanism of energy release and end of inflation remain independent problems.

Let d = Y−S and A = exp(3N/2+ix)(d+iV). Direct differentiation yields

    A′ = −exp(3N/2+ix) S′ + (3h/2) exp(2ix) conjugate(A)
    (|A|²)′ = 2 exp(3N) [(3h/2)(d²−V²) − d S′].

Thus a cosmological response contains both weighted forcing and mixing. On a finite interval the difference of ΔA from the integrated first term has modulus at most ∫(3h/2)|A|dx. This estimate alone gives no small relative error near cancellation. Entropy normalization adds another dependence. B's Z exp(3N) column also compares differing initial-to-center expansions, so compare yield per entropy directly.

For h = 0, F = 0 and equilibrium at −∞, A(+∞)/(4U) is the characteristic function at unit frequency of −L′/U. Integrate exp(iWz)/cosh²z on the strip of height iπ. The vertical edges vanish, the reversed upper edge contributes −exp(−πW) times the lower one, and the double pole at iπ/2 has residue −iW exp(−πW/2). Including the factor 1/2 gives z₀/sinh z₀ with z₀ = πW/2. Flat power decreases strictly for W > 0 since z₀ cosh z₀ − sinh z₀ has positive derivative. The sudden quadratic proxy gives (D/4)(4U)² divided by 4DU/(3T) = 3UT. With constant g and instantaneous conversion T scales as √u for fixed m and M. This explains the conditional u^(5/2) law.

### Duration rivals

In the flat limit an exponential probability density starting at zero with mean W has transform 1/(1−iW). A uniform density on [−W,W] gives sin(W)/W. Both can match any interior tanh power. Even smooth monotone releases are degenerate. Two equally shaped normalized smooth pulses separated by (2n+1)π, with weights (1±r)/2, give r² times one-pulse power independent of n. Center the pair to preserve the same mean. The variance increases by (1−r²)(2n+1)²π²/4 over the individual pulse. In the impulse limit the heavier weight 0.500002268046 already gives the target on the flat normalization. Equal weights give zero. These are shape counterexamples within a prescribed class. Their exact phase degeneracy need not survive expansion.

At W = 10.06 the width corresponds to 1.60110 cycles, or 1.07337 initial Hubble times. The count is a model interpretation using a supplied metric clock and pole. The observable is only an abundance ratio. No independent propagation length is measured. Time and distance both permit a fundamental metric with identical records.

## Arithmetic and numerical results

Arb at 128 and 192 bits encloses flat arithmetic with the exact decimal baseline 4.86×10¹⁰. The flat unit crossing is between 10.029094559026357 and 10.029094559026358. At W = 10.06 the logarithmic slope is −29.6044. For B's rerun divided by its first row times the analytic suppression, excess over unity reaches 10.43% at W = 10 and 13.36% at W = 12. “About 10%” is a useful scale. A strict 10% bound fails. See check.log for all seven printed comparisons and level enclosures. These are arithmetic certificates conditional on decimal inputs.

The independent integrator uses fixed steps of at most .2 in x, capped at .12W before 25W, with SciPy DOP853 coefficients and stable exponentials. Launch at −22W with (Y,V,b,N) = (4U,0,0,0). No reset. Integrate to x = 3000. Use the [same pressure family](../eos/flow.py) for heating and cooling, with zero trace below the low table. Plus and minus co-vary EW heat capacity and hot trace, wide doubles the hot blend width. These are systematic alternatives without probability weights. All peak samples exceed 170 GeV and endpoints are below 80 GeV. This comparison stops before QCD cooling. It measures an endpoint proxy, with p = Y−F,

    j = 1−p/2−3F/4
    Z = j p² + V² + 3h p V
    C = 3T Z / [4(4b−F) × 0.4374643e−9 GeV].

| Pressure | C at W = 10.06 | local d ln C/d ln W | min on grid | C = 1 bracket | total width within 1% |
|---|---:|---:|---:|---|---:|
| Ideal | 1.00837 | −29.48 | .003318 | 10.06–10.07 | .006854 |
| Central | 3.79144 | −3.98 | 1.50877 | none | 0 |
| Plus | 5.12377 | −2.39 | 2.35155 | none | 0 |
| Minus | 2.57486 | −6.39 | .82575 | 11.47–11.48 | .043181 |
| Wide | 4.39634 | −7.21 | 1.69706 | none | 0 |

Widths use exact rational arithmetic on piecewise linear interpolants of rounded grid values from 8 to 12 by .01. Slopes use centered .01 steps. The ideal and low widths occupy 0.1713% and 1.0795% of that interval. No common width survives on those interpolants. There is no interval enclosure of the ODE, no exclusion between grid points or beyond this domain, and no empirical or synthetic likelihood.

### Why adding a thermal yield fails

After the primary scan I integrated another equation along each identical history, Yf″+3hYf′+Yf = F with zero initial data. Subtract to obtain the vacuum-driven part. At the common endpoint split (p,V) into (Yf−F,Yf′) and the remainder. Holding the total j fixed, polarize the quadratic expression for Z. This is an exact accounting identity in the chosen proxy. Neither component represents a separate self-consistent cosmology.

| W | Pressure | Vacuum | Thermal | Interference | Total |
|---:|---|---:|---:|---:|---:|
| 10.06 | Central | 1.01402 | 1.62330 | +1.15412 | 3.79144 |
| 10.06 | Wide | 1.01454 | 1.62049 | +1.76131 | 4.39634 |
| 12 | Central | .00331 | 1.55572 | −.05025 | 1.50877 |

Broadening a pressure join barely changes either individual power at 10.06, yet shifts the cross term by 0.607. This identifies a need to constrain phase and interpolation independently before using a putative floor. A better thermal reconstruction could move the window. The shift is a systematic sensitivity of this model.

## Reproduction and checks

Run `bash replay.sh` or `bash replay.sh --skip-lean` with the parent environment, g++ and MATHLIB_ROOT for full mode. The plan and [unchanged B source](https://github.com/prabhatg/no-time-physics/blob/d0ff3427e0e7ec229814c86151a4d192d92fd008/campaign/agent-b/drafts/review-2026-12-14/pr542/release_b.py) hashes precede local scoring. B's original run emits square-root and overflow warnings and lacks an endpoint-success assertion. Preserve b.warnings and check independently at the same endpoints. The seven ratios agree to <10⁻⁴ relative. The scale scan is outside this comparison.

Seven Lean polynomial identities verify the frame algebra, norm, rate, sudden normalization, cancellation and splitting after supplying the calculus rules. Eight real-arithmetic Z3 queries cover signed growth and loss, mixing, phasors, pulse rivals, entropy and norm. The strip integral is a paper derivation. No kernel proof of thermodynamics or cosmological dynamics is claimed.

scores.log contains 2,214 trajectories. Columns specify W, maximum step, launch magnitude in widths, final x, proxy, sampled peak and final temperatures in GeV, p, V, F, b, h, N, step count and secondary displacement and velocity. The primary columns keep their initial hash. At refinement spots including unit brackets, .1 and selected .05 steps change C by <2.14×10⁻⁶ in units of 1+C. Changing launch from B's setting to −22W changes the early endpoint by <7×10⁻⁸ on this scale. Changing that endpoint from 400+6W to 3000 shifts some thermal cases by up to .01864 on the same scale. Thus early readout alone is inadequate at percent precision. The explicit equilibrium and pressure assumptions and late proxy error still need testing independently.
