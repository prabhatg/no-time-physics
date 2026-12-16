# A hidden light state and a replacement force bound

[Protocol](slope.md) · [Lean](Bound.lean) · [Arb calculations](slope.py) · [Results](slope.log) · [Dynamics](action.md)

With a positive dressed response C(q)=∫dw/(s+q), one-metric exchange predicts the extra inward deflection fraction

    A(b)−1=g²∫k(b√s) dw,    k(z)=z K₁(z).

The old matching law weighted each mode with s instead of g². The five-mass numerical fractions at b=10 are 8.56×10⁻⁸ in the new model versus 1.91×10⁻⁸ previously. Their difference is too small for the [packet design](width/README.md). At large b the ratio tends to g²/2 for this cut as its lowest threshold dominates.

**A failure of identifiability.** Add a positive state of w=1, s=10⁻⁸ to the five-mass spectrum. All three dimensionless paired responses change by at most 1.59×10⁻⁵ relative. Yet the additional predicted kick at b=20 is **13.29086 times the massless one**. This comparison concerns a ratio in a linearized model. Absolute source strength can be reduced to keep the kick small. The exact massless residue is unchanged in the limit q→0 at fixed s. A finite-baseline determination of that residue can absorb a very light mode. A thermal or independent gravity calibration can also exclude this example.

Even raw X at positive q can be hidden by reducing c₁ by one. The net change is −sq/(s+q), strictly below s in magnitude. Scale the added w up and s down to evade any finite absolute tolerance in these record data. The limit is nonuniform in the **derivative** at zero. A true slope reading or an independent contact calibration therefore matters. The parent in-pulse slope fit assumes a known spectrum. It is not an independent measurement against this extra mode. A bound on X″(0)/2=∫dw/s also helps, giving A−1≤2g²/b² if that integral is ≤1, by the [earlier Bessel estimate](../LAW-0228/transfer.md). This is a weaker fallback.

## Four readings and a finite aperture

Supply c₁ independently and allow no unmeasured higher contacts. Define P,H,J₃ from p(k)=X(4k²)−4X(k²)+3 at .5,.25,.125, and measure C₃=C(1/64). The following positive residual restores a bound without any required lower mass gap.

    E = (−P + 332H − 20176J₃)/2835 + C₃/64
      = ∫ dw / [(1+s)(1+4s)(1+16s)(1+64s)].
    0 ≤ A(b)−1 ≤ g² E   for b≥20.

[Lean](Bound.lean) verifies the rational identity at every s≥0 and an integral comparison given the envelope. For that envelope write z=b√s. The [previous Bessel proof](../LAW-0228/transfer.md) gives (log k)′≤−z/(z+.5). The derivative of the log of the four factors is at most z/(z+.5) times 15/b+85/b²≤.9625 at b≥20. The product with k decreases from one. Only integrability of the indicated responses is required. The bound also applies outside bounded positive sources with minimum clearance 20, using each actual point separation in the logarithmic derivative.

Arb expands each five-mass C(q) in v=√(1−4x/s) using the geometric series of 1/[1+q(1−v²)/(4x)]. The ratio is ≤1/2. After 100 terms the absolute remainder before division by 80 log 2 is below 10⁻²⁶ from the summed positive prefactors. The five-mass E is 2.44128584×10⁻⁷. At fixed g²=13.29103908 the nominal cap is .000003245. The single-pole cap is .000000814 rounded up.

| Independent fractional ranges on P,H,J₃,C₃ | Maximum extra fraction | Added four-ray phase allowance |
|---|---:|---:|
| exact | .000003245 | .0000271 |
| .01% | .00003942 | .0003283 |
| .1% | .00036499 | .003039 |
| 1% | .003621 | .03015 |

The last column uses a conservative path distance ratio 8, power 4.004, the [quadrupole normalization](recoil/README.md), and clearance ≥20 in μ units. Integrate the relative radial bound on each point's log difference, then sum absolute errors. A .01 radian budget passes the .1% case only if other effects fit the remaining allowance. A 1% range fails certification. A common fractional gain on all four **reduced** inputs scales E by the same factor. Uncertainty in c₁ alone shifts E by exactly its negative. With ideal other inputs its absolute tolerance must be below 9.012×10⁻⁵ for that phase budget. An unresolved normalization of X(0) is another confounder. This cancellation amplifies independent measurement errors.

For direct bounded, unbiased independent readings after normalization to ±1, simultaneous Hoeffding radii are √(2 log(8/δ)/n) for four panels of n trials. Propagate through the sum with absolute coefficients and actual calibration scales, or use the full covariance for a Gaussian instrument. With mean vector v and fixed covariance Σ the Fisher matrix is nΣ⁻¹. Before independent slope calibration the added-state direction can approach a contact shift at arbitrary precision. A finite-noise measurement of raw X alone supplies no uniform upper bound.
