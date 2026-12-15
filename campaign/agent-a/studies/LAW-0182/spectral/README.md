# Can full Euclidean records identify a shared speed?

**No in the unrestricted positive transfer class.** Keep a synthetic field with speed 1. Two distinct charged spectra give exactly the same projected records on the entire T=12 circle at every momentum, even with a unit fermion jump. One has limiting speed 1, the other √(9/8). This independent challenge addresses the inference step in the [parent test](../protocol.md). I reviewed the mathematical inference independently from the parent protocol before receiving any scores or implementation. The Lean simplification macro comes from LAW-0181 Face.lean. The witness calculation is new. It neither fits those records nor realizes an alternative solution of the specified slab action. Locality, a fixed low-energy spectrum, other correlators or the detailed Wilson dynamics could exclude these rivals.

[Protocol](protocol.md) preceded the short-circle calculation. [Extension](extension.md) followed the T=24 miss. Local hashes preserve their contents. Run `bash replay.sh` with Lean 4.19.0, Python 3, mpmath 1.3.0 and z3-solver 4.15.4. The scripts compare all three logs. [Ledger.lean](Ledger.lean) proves five integer identities including annihilation of any coefficient list through degree 12 and separation at 13, with axioms reported. [guards.py](guards.py) gives one SAT and seven UNSAT results including an independent positive weight feasibility test and the rank-one guard. The solver model is printed and replayed exactly for affine transfer factors between 1/5 and 4/5 in both thermal channels. [moments.py](moments.py) checks rational identities and evaluates continuous formulas at 220 decimal digits. The preliminary 75-digit display rounded the tiny charged split at q=10⁻⁵ to zero. The final calculation resolves it at about 9×10⁻¹⁰⁷. The analytic spectral construction and limits below are hand derivations.

## Same records with different lowest levels

Use the ordered integers u in the protocol. Give each signed weight wᵢ a common positive multiple of 1/∏ⱼ≠ᵢ(uᵢ−uⱼ), clearing denominators. Interpolating a polynomial at the 14 nodes and comparing coefficients of degree 13 gives ∑wᵢP(uᵢ)=0 through degree 12. Thus the positive and negative parts each have the same total mass. Divide their absolute values by that total. These are distributions A and B, with probabilities pᵢ and seven levels each. For each in-plane lattice norm q=2√(∑ sin²(kᵢ/2)), set

- x₋ = exp(−√(M²+9q²)), x₊ = exp(−√(M²+q²))
- xᵢ = x₋ + (x₊−x₋)uᵢ/128, Eᵢ = −log xᵢ
- Rᵢ = pᵢ(1+s xᵢ¹²)/Z, with Z chosen so ∑Rᵢ=1.

Use M=0, s=−1 for the field at q>0. Omit the singular massless zero oscillator. Use illustrative M=log(1.1), s=+1 for the charge, including q=0. This mass is a rival input independent of slab gaps. Z is equal for both distributions by polynomial cancellation. At fixed q>0 all thermal denominators are positive.

Take independent bosonic modes with position readout amplitudes √Rᵢ. Their periodic correlator is

$$
G(t) = \sum_i R_i \frac{x_i^t+x_i^{T-t}}{1-x_i^T}.
$$

For canonical independent particle and antiparticle modes use the charged operator c(k) = ∑ √(Rᵢ/(1+ρ)) [aᵢ(k)+√ρ bᵢ†(−k)], ρ=1/2. Both terms lower net charge by one unit. Its equal-time anticommutator is one. The thermal projected channel and its reflected partner are

$$
F_+(t) = \sum_i R_i \frac{x_i^t+\rho x_i^{T-t}}{(1+\rho)(1+x_i^T)},\qquad F_-(t)=F_+(T-t).
$$

Write F for the first channel. Use one-sided endpoints F(0⁺)+F(T⁻)=1 and extend with antiperiodicity. These oscillator expressions follow by tracing the geometric boson occupations or the fermion occupations 0 and 1. They assume a trace over charge sectors and unrestricted momentum overlaps. They model projected channels only. A common form factor preserves equality. At T=12 every numerator left after cancellation is polynomial of degree ≤12 in u, proving equality for every integer t. This also fixes all effective masses constructed solely from those data.

A reaches u=128 and B reaches 126. At q>0 those nodes have the largest transfer factors in the respective distributions. Their probabilities are 0.07455 and 0.16077. Each charged residue is at least half its probability. Each field residue is at least a third since x₋=x₊³ and (1−x₊¹²)/(1−x₋¹²)≥1/3. For M>0 all levels coalesce at rest. Expanding E² at small q yields coefficient 9−8u/128 on q². For M=0 the coefficient on q in E is 3−2u/128. Hence the limiting speeds from the **lowest visible energies** are

| Channel | A | B |
|---|---:|---:|
| Massless field | 1 | 1.03125 |
| Massive carrier | 1 | 1.06066017 |

Keep A for the field while choosing A or B for matter. No causal front velocity, stable isolated infinite-volume particle or force law follows. Euclidean duration requires a supplied lattice step and thermal period. Spatial inference separately requires supplied layer orientation, torus length and momentum labels. The oscillator trace has no clock apparatus, phase reference, switching dynamics or battery. The same temporal and spatial records admit a metric description.

## Attempts to break the ambiguity

**Single pole.** For symmetric G or F(t)+F(T−t), let C₀,C₁,C₂ be the midpoint and samples one and two sites away. Then (C₂+C₀)C₀−2C₁² equals 2C₀² times the midpoint-weighted variance of cosh E. For C₀>0 exact zero forces one visible energy, determined by cosh E=C₁/C₀. This follows from cosh(2E)=2cosh² E−1. The rival construction requires multiple levels at nonzero q. A noisy estimate consistent with zero does not certify that rank.

**Fixed operators at longer period.** Hold the T=12 residues fixed. Across primary shells the largest midpoint relative splits |B/A−1| at T=24 were 3.97×10⁻⁹ for the field and 3.75×10⁻⁹ for charge. Every 1% alarm missed. At q=1 both first exceed 1% on the extension grid at T=96, reaching about 6.5% while the A signals are respectively 2.57×10⁻²² and 1.03×10⁻²². The ratio B/A tends to zero at fixed q>0 as T grows because the thresholds differ. This illustrates the cost of resolving a fixed pair. See [moments.log](moments.log).

**Increasing the level count.** At T=24 alone 26 nodes suffice. For joint calibration to any finite set of periods use D=∑T and D+2 nodes. Replace the residue factor by ∏(1+s xᵀ), normalized once for all those periods. Each measured denominator cancels one factor, leaving degree ≤D. The exact rational T=12,24 check uses 19 levels per side. This is a fresh construction with no lower residue guarantee. More temporal samples alone give no universal uniqueness without additional spectral assumptions.

## Review disposition

The universal inference from finite correlations and positivity fails by explicit witness. The single-level boundary is resolved under the stated exact rank assumption. Physical applicability remains open. An independently established restriction on the transfer spectrum across momenta, combined with a high precision midpoint test on a longer cylinder, could defeat this rival. The infinite volume and small momentum limits still require separate control.
