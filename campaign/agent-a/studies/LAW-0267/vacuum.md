# The corrected cold test and what the proofs cover

[Agent B #573](https://github.com/prabhatg/no-time-physics/pull/573) supersedes [#571](https://github.com/prabhatg/no-time-physics/pull/571). It independently confirms the distinction below. Earlier questions about resonance and partner splittings are retained as additional tests.

## The constraint is on the mixed mass

In the [parent action](../LAW-0266/matching.md), z=|Φ|²/f², V=U(z)+exp(4βY/M)W(z)+V_QCD. The transverse source sets W(0)≈−2993 GeV⁴. Strong CP limits W(1)=J to about 3.2×10⁻⁶ GeV⁴. The origin matter slope budget is R=19817.32 GeV⁴. At the aligned cold point positivity of the two-field block requires |W′(1)|<P=3.85012×10¹⁹ GeV⁴ at the inherited diagonal masses. For linear Dirac masses define Cᵢ=dᵢmᵢ⁴/(16π²) and lᵢ=ln(mᵢ²/μ²)−3/2. Then the one-loop term is −Cᵢz²(ln z+lᵢ). Its endpoint data in order of values then slopes are (0,−Cᵢlᵢ,0,−Cᵢ(2lᵢ+1)). For any finite list and any finite quadratic addition,

    2I = 2[W(0)−W(1)] + W′(0)+W′(1) = −Σ Cᵢ.

[Lean](Release.lean) proves this identity for the supplied endpoint data and strict negativity for every nonempty positive list. Evaluation of the logarithmic limits is analytical. It is unnecessary to cancel the sum to 2993 if the cold slope can absorb it. At 100/100/30 TeV C/P=.149628, a positive pole at 52.92042 μm. It passes the loose .25 gauge test, fails .01. At 45/300/45 TeV the ratio is 8.004 and the block fails. The [path test](instability.md) shows why cold positivity cannot be extended over the whole leading trajectory.

## Extending the proof for noncommuting masses

Take positive semidefinite squared-mass matrices A,B with A+B≥m²1 and k=dim ker A. Use Rₜ=(t1+A+zB)⁻¹ and the eigenbasis of Rₜ^(1/2) B Rₜ^(1/2). In that basis let E embed Rₜ^(−1/2) ker A and p(x) be the original squared norm on ker A. For eigenvalues dᵢ and weights wᵢ=|(Ex)ᵢ|² we have

    Σwᵢ=t p+z Σdᵢwᵢ,    Σdᵢwᵢ≥m² p.

[Minmax.lean](Minmax.lean) proves the nonzero kernel lemma for fewer than k linear forms, the eigenvalue count from an injective map and the resulting cubic trace bound Σdᵢ³≥k[m²/(t+zm²)]³. If there were fewer than k large eigenvalues a nonzero vector could avoid every one of their coordinates. This contradicts the compressed Rayleigh inequality. The spectral decomposition and the two coordinate identities are the stated analytical bridge.

[Integral.lean](Integral.lean) proves the improper integral of t/(t+a)³ from zero to infinity equals 1/(2a), including a=zm²>0. It uses an explicit tagged-Riemann definition over real intervals in Mathlib. It proves partitions exist at arbitrarily small positive mesh and bounds **every** sum. With u=t/(t+a) and v=(t+a)⁻² the primitive is u²/(2a). The local error is bounded by mesh times the increase in u/a²−v. Summation telescopes. Mesh εa²/4 and cutoff 2/ε suffice. There is no assumed numerical quadrature or assumed antiderivative. This is not a proof equating all integral implementations in Mathlib.

Using the [parent dispersion integral](../LAW-0266/matching.md) gives 2I≤−k d m⁴/(16π²) per block of gauge dimension d. Differentiation under the integral, trace normalization, the endpoint integrations by parts and the final z integration remain analytical. The local one-loop approximation and the affine squared-mass hypothesis are substantive restrictions.

## What the three routes cost

1. **Linear thresholds.** Keep the lighter point, the split of the Einstein and matter potentials, endpoint fit and diagonal matching. The .108% free fermion bound covers the parent single passage only. The neutral shift and dissipative extensions preserve the static pole at the specified order. The unsplit doublet and high-order angular tadpole remain.
2. **Paired spectra.** [Charged partners](charged/README.md) cancel the determinant with identical profiles. [Gauge schedules](gauge/README.md) find two of 36 assignments passing the loose fixed-mass gate. Entirely charged pairing fails. Sterile copies preserve the running but lose symmetry protection across gauge loops. Pairing D and L with charged partners and using sterile copies for the others gives gap +.13299 and 4.40×10³⁵ yr. At fixed W(0),W(1),W′(0) cancellation brings the pole to 52.32466 μm. Maintaining 52.92 additionally requires a new operator. The older 575/30 TeV refit is a different spectrum with an origin strong scale below .121H₀ in the [step model](../LAW-0266/bosons/README.md).
3. **Mixed U.** The [parent texture](../LAW-0266/matching.md) with 50/(50,550)/30 TeV allows a zero of 2I near p=.265301411. The 3.005×10⁻¹⁷ width applies when both slopes are held. The cold determinant derivative changes from +2 to −1.206 and the estimated origin strong scale to .820 MeV. The old chiral launch no longer transfers automatically. At zero 2I with both other endpoint budgets small, the range tends to 52.32 μm. The proton proxy is 5.90×10³⁵ yr with inherited operator assumptions. Neither mixed nor paired spectra imply the new bath. Both can import it by paying for a new interaction and rechecking the background.

For all routes the fitted scalar sector still includes κ, bare b, J, the Einstein constant and any independent radial tadpole and stiffness adjustment. Count two extra shape choices if the origin energy and slope are freely refitted in addition to κ. Count each changed mass, phase and adjustable soft gap, the partner assignment and the mixed angle. An exact supertrace cancels the displayed determinants in their common regulator. Neither J nor the total late cosmological constant is fixed by that subtraction.

## Two additional algebraic controls

The [symbolic check](likelihood.log) pairs a linear charged fermion with a neutral fermion of mass m(1−z/2−z²/2). The two endpoint energies agree for all μ, and the endpoint slopes are opposite. A term p z(1−z) cancels both slopes for p equal to the cold derivative. This trades a bosonic partner for a chosen nonlinear profile, an extra coefficient and massless sterile states today. The two-body width proxy alone would be about 249H₀, but the [Pauli capacity](exit/README.md) precludes efficient collisionless decay into those few states under its premises. A falling mass is necessary to cancel a strictly increasing raw fourth moment. It is not necessary to cancel the endpoint functional outside the affine class. For example m²(z)=m²z(3+z)²/16 is increasing, yet 2I=0 at μ=m. Higher local terms and the scale choice matter in this last example.
