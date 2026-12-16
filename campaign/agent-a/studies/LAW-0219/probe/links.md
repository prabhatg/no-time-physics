# Fluctuating color and a charge that changes its links

[Agent B #473](https://github.com/prabhatg/no-time-physics/pull/473) · [Forecast](links-plan.md) · [Exact controls](links.py) · [Checks](links.log) · [Magnetic comparison](README.md)

**A/C.** These two extensions address different failures of a fixed external phase. The first tests fluctuations on the same aperture paths. The second implements electric backreaction and exactly conserved charge on a finite interferometer. The models share a relative closed contour, prescribed preparation and coherent recombination. Neither derives nuclear physics or continuum electrodynamics. The finite formulas are checked by symbolic enumeration, Z3 and Arb. Their physical and probability reductions are analytical outside Lean.

## Independent color links

For each distinct forward edge take its reference SU(3) parallel transport with probability h=3/4, replacing it by an independent Haar matrix otherwise. Reverse edges use the inverse. Draw once per held setting. Site frames may be independently rotated, transforming all incident reference links together. Haar invariance and the trace make the rule gauge covariant and the observable invariant. Repeated uses of an edge in one setting must see the same link. In the aperture every segment and the direct return are distinct. Conditional path products need only this finite-dimensional law. A physical field realization on all continuum segments, including consistency under subdivision, is not assumed.

One replacement anywhere makes the ordered product Haar by conditioning on the other links. At zero applied field and m edges, the mean normalized Wilson trace is hᵐ. Its absolute fourth moment is hᵐ+(1−hᵐ)·2/81 by the [earlier Haar calculation](../../LAW-0215/color/README.md). In the rival, either every link retains its reference or every link is independently replaced, with the same single-link probabilities as before and a shared decision. Its mean is h and the fourth moment is h+(1−h)·2/81.

| Edges including return | Independent mean | Independent fourth moment | Shared mean | Shared fourth moment |
|---|---:|---:|---:|---:|
| 3 | 27/64 | 2261/5184 | 3/4 | 245/324 |
| 4 | 81/256 | 6911/20736 | 3/4 | 245/324 |

The direct reference is a separate color route. Applied diagonal holonomy on the reference configuration now competes with genuinely noncommuting random matrices. With an unpolarized triplet the mean real trace on n hops is h^(n+1)(1+2 cos φ)/3 after conditioning on the path. For independent resets divide all interior coefficients by h³ before taking the ratio, leaving n=2 unchanged and multiplying every later coefficient by h^(n−2). For the shared rival the common h cancels. Each hypothesis can separately calibrate its positive scalar amplitude to match the zero-field aperture. The same collection and gain must apply at both held-out fields. Repeating the [bounds](README.md) with a₃ multiplied by h and H replaced by M₅T⁴h²/[192(1−hT²/48)] gives

    D(40)−D(240)/36 ≥ .00448239   resolved independent,
                      ≥ .00513476   resolved shared,
                      ≤ 0           compressed either way.

The minimum gap remains above .00242 allowing ±.001 absolute error in each normalized reading. At h=0 both signals vanish and normalization fails. No angle-independent efficiency lower bound is inferred. Reading the complex trace requires two calibrated quadratures and matched paths. A fourth moment requires repeat probes on the same held links, for instance four conditionally independent amplitude estimates, two conjugated, before averaging the product. Independent redraw on every probe changes that observable. Common scalar loss multiplies both numerator and denominator and reduces precision. Path-length dependent absorption would change the h powers and needs its own calibration. Selective loss or clipping breaks this inference. The finite error budget below applies only to the charged rotor.

## A finite dynamical gauge control

Use a clockwise U(1) square 0→1→2→3→0. A mobile unit charge starts at 0 with an opposite immobile source there. The links have integer electric numbers Eᵢ on edges i→i+1 modulo four. Incoming minus outgoing electric number equals net site charge. A clockwise hop raises that edge by one and the reverse hop lowers it. This is a local gauge-dressed swap between the source and destination modes, conditioned on the selected route, with inverse on the reverse basis state. A Hamiltonian pulse proportional to the swap plus its adjoint on disjoint forward/reverse pairs realizes full exchange with a common phase. [Z3](links.log) verifies Gauss constraints for arbitrary initial circulation integer n after each move. On each route the change of site charge is the discrete divergence of the transferred current.

Prepare the equal coherent superposition of all four links carrying the same n for n=−1,0,1. Split one charge into paths 0→1→2 and 0→3→2 with separate internal ports. Between moves hold the links under H=κΣEᵢ² for phase τ=κΔt/ℏ. Suppress free evolution during ideal swaps. At the output the two electric states from initial n and m have labels

    upper   (n+1,n+1,n,n),       midpoint energy /κ = (n+1)²+3n²,
    lower   (m,m,m−1,m−1),       midpoint energy /κ = (m−1)²+3m².

Overlap requires m=n+1. Their energy difference in units of κ is −4n−2. Summing the two matched alternatives gives I(τ)=(2/3)cos(2τ). Tracing out the links transfers this factor to interference. Orthogonal unmatched electric states retain path information. Omitting the field update would miss this correlation. The pulse source supplies the electric energy changes and switches the couplings. Preparing the initial circulation coherence and resetting it also require external control. A closed work reservoir and its possible path records are absent.

Use the [previous held attenuation law](../../LAW-0216/interference.md) with independent real amplitudes A,B and common receiver C, each with mean m=2/5, second moment s=ln(16)/15 and fourth moment 1/16. Take A,B as diagonal route attenuators after both hops. At site 2 implement all losses by unitary rotations into orthogonal dump modes carrying the same charge there. Gauss law persists on the full system. Recombine at relative phase zero. Per offered preparation

    P±=E[C²(A²+B²±2AB I)]/4 = s(s±m²I)/2,     P_dump=1−s²≈.96583445.

| Hold τ | Electric overlap | Plus | Minus | Difference |
|---|---:|---:|---:|---:|
| 0 | 2/3 | .026941 | .007225 | .019716 |
| π/4 | 0 | .017083 | .017083 | 0 |
| π/2 | −2/3 | .007225 | .026941 | −.019716 |

A static classical phase flip with probability 1/6 reproduces the zero-hold fringe for every input phase but misses both subsequent holds. A hold-dependent phase law can reproduce all three, so a decisive backreaction measurement must read electric numbers as well, on separate sacrificed runs. An incoherent mixture of the same initial circulations has zero overlap on every hold. On held attenuators use separate probes of A² and B² before the common receiver. Their expected product is s²=.03416555 versus 1/16=.0625 for identical marks. These auxiliary tests require non-disturbing access to the held marks or their calibrated replicas. Reusing the rotor after a charge traverses it is not an independent preparation.

## Loss and registration

**A/C, exploratory finite budget.** Register +1, −1 or zero for each offered attempt, including silence as zero. Second moment s² bounds the variance. Classify by thresholds ±.00985809, half the predicted positive difference up to rounding. Allow arbitrary additional deletion of at most .002 of all offers per setting, no fabricated signs, complete attempt ledger. Deletion shifts the mean by at most .002. With five million independent fresh preparations at each setting, Chebyshev and a union bound put the chance of any classification error below .000332 for the three settings. The code uses the exact midpoint. Missing ledgers, larger uncontrolled loss or incomplete runs require no decision. No trials were made. The instrument supplies a hold duration and phase scale. Array connectivity is prescribed and no length follows. A fundamental metric giving these records remains possible.
