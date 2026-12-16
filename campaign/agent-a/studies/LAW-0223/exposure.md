# When does a dimensionless gravity–charge test resolve its own signal?

[Forecast after the local test](exposure-plan.md) · [Exact rational, Z3 and Arb code](exposure.py) · [Scores](exposure.log) · [Physical derivation](matter/README.md)

**A/P/C.** In a pure null Einstein–Maxwell wave, compare the fraction c of comparable pairs with the fractional charged-versus-neutral change R in the gauge-closed tail of equal-mass waves. In natural units, for nonzero visible flux and a sufficiently short null span d,

    c = 1/10 − (2/525)(b″/b)d² + o(d²),            b=1/a,
    R = q² b² |B′|² d²/(12m²) + o(d²),
    (175/(32π))(1/10−c)/R  →  Gm²/q².

Here q is the electric charge, B the transverse potential, m the mass. The ratio cancels d and the event density. Einstein's equation b″=4πG b³|B′|² is an input. This compares two readings of the same radiation. A second invisible beam providing half the total stress doubles the inferred coupling. A purely geometric determination of Newton's constant is not obtained.

## Dependence among overlapping pairs

**A/C.** To isolate the cost of the order measurement, treat R as exact, fix the number of interior events at M≥2 and average over every unordered pair. In the [scaled diamond](inverse.md), conditional on x, let Z and Y be the relative lower and upper squared flat chords divided by x and 1−x respectively. The map from t and r² has constant Jacobian x(1−x) and fills Z,Y≥0, Z+Y≤1 uniformly. Consequently E Z⁴=E Y⁴=1/15 and E Z²Y²=1/90. Write f=F(x) and g=F_reversed(1−x) for the profile reflected about the midpoint. The probability a second event compares with this one is Z²f+Y²g. Disjoint edges are independent. Two edges sharing one vertex have covariance

    k = ∫ p(x) [(f²+g²)/15 + fg/45] dx − c².
    Var(ĉ) = [2c(1−c)+4(M−2)k]/[M(M−1)].

The factor comes from six ordered distinct pairs of edges on each triple. Z3 verifies the reduction, and exact polynomial integration gives k=.01 for flat space. Thus Var(ĉ)=(.04M+.10)/[M(M−1)]. The effective scaling for large M is inverse event count, even though the number of pairs grows quadratically.

**C.** For the two [equal-stress waves](matter/README.md), a=1−x/2, 8πG=m=|q|=1, use h(x)=(1−dx/2)⁴ on each unit calibration chart. Set L=175/(4R). The squared relative error in the inferred coupling, averaged over orders, is [L(.1−c)−1]² + L² Var(ĉ). The first term is finite-span bias. The table minimizes the larger root mean squared error across the two pulse variants over the eight tested dyadic spans. This is an oracle design comparison with no extra shots.

| M | Best d | Larger relative RMSE | 1% |
|---:|---:|---:|---|
| 10⁶ | 1/4 | 536.32% | Fail |
| 10¹² | 1/16 | 8.962% | Fail |
| 10¹⁵ | 1/64 | 1.450% | Fail |
| 10¹⁸ | 1/128 | .214% | Pass |
| 10²¹ | 1/256 | .0387% | Pass |

The table has no density-to-metre map. At a fixed density shrinking a diamond reduces the available events, so M and d cannot in general be independently chosen. An unknown homogeneous event rate cancels conditional on count, under the complete visibility hypothesis. A fractional error ε on R rescales the entire estimate by 1/(1+ε), so a deterministic tolerance |ε|≤u<1 adds an error bounded by u/(1−u) times its absolute value. Correlated pulse noise requires a joint law. The order reader has no direct observation of R, which needs a calibrated phase and matched charged and neutral probes. No observation of this effect is claimed.
