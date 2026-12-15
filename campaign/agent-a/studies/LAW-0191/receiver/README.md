# Can the moving atom report its own cone?

**Conditional receiver test.** Use the shallow electric rival of LAW-0191. Assume a prepared 2p state, a 1s daughter, one emitted photon, a vacuum propagation channel, negligible beam spread and independent preparations. Distinct flavors, unit charges of opposite signs. No evidence here for capture, a resolvable lifetime, the required source flux or either pole in the interacting compact theory. In particular a detected photon travels at the supplied photon speed. The neutral motion enters through recoil.

Run **bash replay.sh** in this directory with Lean 4.19 Std on PATH and the parent Python requirements. The two hashes record the local sequence of design choices. They supply no independent timestamp. See protocol.md and original.csv for the fixed-mass comparison, extension.md and scan.csv for the rest-frequency matched comparison below. The synthetic zero-rest-error condition is exact calibration of the rest line in both. Python floating point scores and bracketed roots are numerical checks. Recoil.lean verifies integer polynomial identities, cleared rational sign and record arithmetic. guard.py checks the real algebra and gives counterexamples. Neither proves the numerical statistics or the dynamics.

## What the endpoints identify

Use units with ℏ and infrared photon speed one. For M=2 asinh m take rest energies A=M(2−α²/16), B=M(2−α²/4) from equal-mass Coulomb binding. Put x=k₀/A=(1−B²/A²)/2 and u=P/A positive. Rest k₀ varies from 4.58×10⁻⁶ to 5.85×10⁻⁴ per face unit. Substituting a hypothetical daughter 1.5M at unchanged A multiplies k₀ by 149 to 2389. This compares scales only. LAW-0190 supplies no such transition.

Let the levels have squared limiting speeds a,b and energies of the form √(mass²+speed² momentum²). With e=√(1+a u²), y=k/A and directional cosine h, exact energy and momentum conservation give

    D − 2(e−bu h)y + (1−b)y² = 0
    D = 2x + (b−1)x² + (a−b)u².

This sets the rival daughter mass squared to A²[1−2x−(b−1)x²] to match measured k₀. The fixed-mass control drops the (b−1)x² term. The code uses the small root and checks the unsquared equation. At a=b=1 write v=√(1+u²). Then r±=k±/k₀=v±u on axis, so r+r−=1 even without a boost label. Reversing the momentum exchanges the lines.

**Two calibrated endpoints force a=b=1 in this family.** Substitute both null endpoints in the matched shell. Subtraction forces e=[1+(b−1)(1−x)]v. Either residual then gives (a−b)u²=2x(b−1)(1−x). Squaring the e relation and eliminating a gives

    (b−1)[(1+b+b u²)(1−x)²−u² x²] = 0.

The bracket is positive for b≥0, 0<x<1/2 and 0<u≤1. This uses a calibrated u. The product alone fails. At α=1/32 and u=.5, take b=1+α²/12 and a−b≈−7.45×10⁻⁹. The product returns to one within 10⁻⁹ while the forward line shifts by 4.09×10⁻⁵. Z3 also finds an exact product mimic at x=1/16.

## Can a counting experiment see a split?

Compare a=b=1 to an **injected** a=b=1+α²/12. For each sign keep a matched fraction η=.05δ per launch within 1−|h|≤δ=α²/1000. Isotropic rest emission after averaging over excited orientations supplies at least η under the null by aberration. Equalized rival yield and known thinning are assumptions. Take symmetric Cauchy meter error of scale .1α³ times the line center. This models a bin response only. Physical photons retain positive finite energy. The loss control divides η by 1000 and increases fractional scale to .1α².

Use a forward cut midway between the null axis and the rival inner rim. Monotonicity follows by differentiating the small root in h. Count above-cut through events per launch, including all losses in the denominator. With extreme Bernoulli rates p,q use midpoint t. Each error is bounded by exp(−N KL(t‖rate)) with strict or non-strict ties as appropriate. A gain error can mimic a rate change.

| Matched scan, 24 settings per row | Frequency bound ≤1% at 10¹⁰ | Both phase errors ≤.05 at 99% confidence | Largest forward silence probability |
|---|---:|---:|---:|
| Ideal | 24 | 0 | <10⁻²¹² |
| Loss | 0 | 0 | .614 |

The ideal frequency test needs at most 700,722,768 launches by this bound. It tests the **specified rival** with one bin. It does not verify two exact endpoints. Under loss even the Pinsker upper bound on total variation is ≤.684 for the closest endpoint Bernoulli laws at the budget. For uniform 1% errors one needs ≥.98. This impossibility applies to that single statistic with unknown angular mix allowing those extremes.

**Systematics overwhelm a simple interpretation.** challenge.py adds the on-axis free threshold defect 2Eface(P/2)−√(4M²+P²) to both levels and uses photon energy 4 asinh(sin(q/4)) for positive momentum magnitude q. Here Eface(k)=2 asinh √[(m²+sin²(k/2))/(1−2sin²(k/2)/3)]. The forward ratio shifts by up to 5.25×10⁻⁵ after rest calibration. Independently, an upper energy correction c Mα⁴ u² with c between .01724 and .03513 can counterfeit the entire rival forward shift point by point. A constant c does not fit both boosts. Dependence on u remains a live confounder. Missing binding orders matter because the line itself scales as α².

## Time and distance separately

A distinct null calibration uses two paths per accepted photon, with axial rerouting into calibrated opposite delay arms, an external phase origin and no unknown tag phase. Define φ±=k±(T∓L). For an erasing tag readout with binary signs j,d, use joint probabilities (1+jd V cos φ)/4 or the sine setting, V=.8. A uniformly mixed phase offset destroys the signal. Marginals alone carry no fringe. Joint parities recover the phasor. Assume stationary, common angular sampling between settings and coherence over the delay.

* **Time** is half the sum of the two phases divided individually by their frequencies.
* **Distance** is half their difference, reverse minus forward, after the same division. It uses photon speed one. A single direction admits simultaneous shifts of T,L.
* Use the prior in protocol.md to avoid wrapped aliases. Rescaling both intervals and inversely rescaling all frequencies leaves records unchanged. Source preparation, delay geometry, phase standards, direction, and the conversion to a length are supplied. Neither emergence claim follows. A metric with identical records survives.

Per setting μ=Nη. For four accepted counts require μ≥8 ln 800, bounding any count below μ/2 by a combined .005. Hoeffding for the four conditional sign averages with combined failure .005 gives complex radius R=2√(ln(1600)/(μ/2))/V. The code requires R<1. Put f±=v±u. Within each aperture the frequency relative to its axial value is 1/(1±f±uε) with 0≤ε≤δ. For the prior in protocol.md both frequency biases are bounded by (v+u)uδ in absolute fractional units. The phase biases are bounded by .75 f± times that fractional bound. Averages of phasors stay in the convex hull of this arc. Enlarging the arc by asin R at each edge contains the measured angle, by projecting onto each edge normal, as long as the enlarged half-angle is below π/2. This holds at the reported finite scores. Dividing by f± before averaging or differencing then bounds each recovered rest-phase error by v asin R + .75 (v+u)uδ. With 5×10⁹ launches per setting even the ideal bound fails. Sufficient ideal budgets range from 5.91×10¹⁰ to 1.51×10¹² each. A failed sufficient bound leaves better estimators open.

## What resetting costs

For the axial null launch the daughter takes energy Av−k₊ and longitudinal momentum P−k₊. The accepted forward port takes mean energy ηk₊ under the centerline convention. Rejected photons, daughter recoil and routing hardware carry the remainder. Restoring the beam also requires impulse. No free repetition is assumed. The frequency record has probabilities (1−η,η−p,p) with p the through probability above cut. Ideal centerline record entropy spans roughly 8.75×10⁻⁷ to 1.21×10⁻⁵ nats per launch. For the two-sign phase meter, retaining both labels costs H(1−2η,η,η) plus η times the sum over arms of [ln 2 + binary entropy of the positive-parity probability]. For independent records and a degenerate memory without side information the reversible isothermal erasure floor is bath temperature times entropy in kB=1 units. This heat is a separate work cost. The figures exclude source recovery, calibration storage and autonomous triggering.

