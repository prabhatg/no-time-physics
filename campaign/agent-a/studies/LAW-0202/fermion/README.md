# A charged overlap pair tests how the interaction transforms

**Certified finite counterexample to identifying a boost from the charge and the rest pole.** Keep the charged dispersion, soft electric work, both alternative rest fits and every freely on-shell first-order exchange matrix element. Changing only how the off-shell exchange and the composite source transform can move the shallow deficit through the 1% gate. The speed alone misses this discrepancy.

[Plan](plan.md) · [Boost extension](extension.md) · [Source test](source.md) · [Vertex test](vertex.md) · [Action and projection](interaction.md) · [Threshold](threshold.md) · [Lean](Pair.lean) · [Z3](guards.py) · [Initial table](scores.csv) · [Paired table](boost.csv) · [Replay](replay.sh)

The input from the [mass reviewer](../spin/README.md) was the free Neuberger pole and the Gaussian Maxwell normalization. The independent reduction uses two distinguishable equal-charge Dirac flavors so the off-diagonal flavor cannot annihilate. It projects onto the pseudoscalar pair, uses a measured one-body band and keeps a Hermitian one-photon exchange with recoil. It requires a fitted rank-one interaction at either mass. It does **not** derive the dressed one-body band from a fully gauged overlap determinant. The transverse vertex, equal-time reduction, momentum quadrature, rest contact, and interacting boost are model inputs. No rigorous uncertainty on discarded states or removed momentum cutoffs is claimed.

## Results at fixed calibration

The separated edge T is measured in the model by minimizing the independent matched one-particle energies with optional free radiation. Define the deficit score S and phase speed diagnostic v by

    S = [T(P)−E(P)] / [√(4+P²)−√(m²+P²)],     v² = [E(P)²−m²]/P².

T(0)=2, the fitted neutral m is 1.50 or 1.99. Use 1% around one for each. With pitch 1/128, 10 radial nodes, 26 directions, radial limit 2, q=e²=1/8, P=2, T≈2.828370, the [Arb enclosures](boost.csv) give the following rounded diagnostics.

| Interaction | S at 1.50 | S at 1.99 | v at 1.99 |
|---|---:|---:|---:|
| Lab exchange | 1.003602 | 1.027237 | .999824 |
| Change unequal radii only | 1.005494 | 1.048574 | .999718 |
| Change source only | .998394 | .981952 | 1.000049 |
| Both changes | 1.000283 | 1.002874 | .999945 |
| Transport all radii and source | 1.000278 | 1.002810 | .999945 |

Both changes together pass at the held-out P=1,3 with shallow S in [1.00062,1.00063] and [1.00800,1.00801]. With 14 radial nodes and radial limit 3 at P=2 the shallow score lies in [1.00492,1.00493]. **Failure retained.** At pitch 1/64 with 10 nodes and radial limit 2 it is 1.01131 at P=2 and 1.03189 at P=3. Transporting the entire interaction is a kinematic control. It enforces S=1 at a=0. The two-change model leaves the within-radius interaction untouched and makes no exact all-order promise.

**Controls.** With six nodes and 14 directions in the a=0 band, P=2 and the shallow fit, S is 1 in the zero-charge model, 1.13738 with only Gauss exchange, 3.41960 without the backward pair term, and 1.02130 for full projected lab exchange. Retardation helps. Even at zero pitch merely varying angular resolution can change a pass into a failure. At 14 radial nodes the shallow lab scores are 1.00980, 1.01085, 1.02148 for 6,14,26 directions. None of these three is a certified continuum result. The source and boost analysis is a response to the initial failure.

**Transverse current challenge.** The [prescribed multiplier](vertex.md) leaves q and all static photon propagators unchanged. [Certified](vertex.log) at pitch 1/128 in the reference lab setting, S at m=1.99 increases from 1.02724 to 1.06835. This fails the exploratory hope that this multiplier would reverse the decision. The rest cost also changes from .28691329 to .28592189 after matching the mass. In contrast, keeping the complete lattice photon frequency denominator instead of the single-pole form changes S by less than 0.000001 here. This sensitivity test does not include other gauge-vertex corrections.

## A second discriminator and a conditional photon partner

For z=E² and the [squared-frequency data](interaction.md) let B=2uᵀ(X−z)⁻¹u. The connected response B/(1−B/c) has residue R=c²/[2‖(X−z)⁻¹u‖²] at the positive pole, in the 1/(z_pole−z) convention. **Certified** in [source.log](source.log), for the shallow mass at P=2 the ratio R(P)/R(0) lies in [1.0132357,1.0132363] for the lab model and [1.0013303,1.0013309] for both changes. A local relativistic scalar would give one. A simple unitary basis rotation applied to both the source and denominator could not change either the location or residue.

**Stress control.** With a uniform lapse N and longitudinal scale b set the integrated energy to N E(P/b), holding the physical cutoff and pole fits fixed. The lapse derivative is E and the negative log-scale derivative is P E′. In the relativistic case E E′/P=1. Between neighboring integer momenta 0 through 3, the [finite-difference test](source.py) uses ΔE²/ΔP² as a secant of this ratio. Every tested secant lies between .9980 and 1.0001 for the two alternatives even when the shallow gap fails. This is an integrated stress prescription. Pressure from varying the cutoff, local metric vertices and a stress-conserving microscopic completion remain open.

**Conditional rejection.** The overlap pseudoscalar is not automatically a supersymmetric moment map. To test that identification, divide by the unit mass to give the moment-map dimension and impose the normalized [previous shift identity](../../LAW-0201/ward/source.md) with bare coefficient a₀=8. A pole of residue R would require photon residue D=2R/(a₀²m²). Under a positive spectral sum without extra local terms the work at momentum squared z relative to q/z is then at least 1+Dz/[q(m²+z)]. At z=4 this exceeds 1.10185 or 1.01168, respectively. This contradicts the 1% pure Maxwell control even before more massive positive contributions. It constrains that joint normalization and operator identification.

## Reading and scope

The [scores](scores.csv) and [boost table](boost.csv) give n, direction count, inverse pitch k (0 for the exact continuum band), radial cutoff, variant and mass (in hundredths in the boost table). P=2 unless specified. Endpoint pairs for inverse cost c, energy, edge where present, S and v are in 10⁻⁹ units. Last two columns are the gap and speed flags. [Source records](source.log) give endpoints in the same units for R,D and work ratios at z=1,4 on partner rows, or R, R/R₀ and the secant on motion rows. [Vertex data](vertex.log) give c,E,S,R. All reported positions are stable poles in the stated finite symmetric subspace. [Threshold proof and verification](threshold.md) describe the analytical and formal split. The clocks, frame, pitch, source and state are supplied. A fundamental metric with those records is allowed.
